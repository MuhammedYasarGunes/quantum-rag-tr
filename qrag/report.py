"""Koşuların sonuçlarını tek yerde toplar: grafikler ve Markdown tabloları.

Kullanım:
    python -m qrag.report results/lsa results/subword [results/e5] --out results/rapor
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from .metrics import paired_test  # noqa: E402
from .run import COMPARISONS, ROW_LABEL  # noqa: E402

# Doğrulanmış kategorik palet (slot 1–4) ve metin renkleri
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600"]
TEXT, TEXT2, GRID, ZERO = "#191919", "#666666", "#e9e9e9", "#9c9c9c"

ADDED = [  # BM25+cos'a eklenen üçüncü bileşen
    ("hyb_phase0", "cos² (faz yok)"),
    ("hyb_phase", "K (faz çekirdeği)"),
    ("hyb_wcos", "ağırlıklı cos"),
    ("hyb_multiphase", "çok başlı K"),
    ("hyb_qphase", "sorguya bağlı K"),
    ("hyb_signed", "işaretli K"),
]
KEY_ROWS = ["bm25", "dense_cos", "dense_phase", "hyb_cos", "hyb_phase", "hyb_qphase"]
TARGET_LABEL = {"tquad-s/test": "TQuAD-S test (alan içi)", "xquad-r/test": "XQuAD-R (alan dışı)",
                "tquad-s+baslik/test": "TQuAD-S test, başlıklı", "xquad-r+baslik/test": "XQuAD-R, başlıklı",
                "tquad-s/val": "TQuAD-S doğrulama"}


def _tr_num(x, pos=None):
    s = f"{x:g}" if abs(x - round(x)) > 1e-9 else f"{int(round(x))}"
    return s.replace(".", ",").replace("-", "−")


def _style(ax):
    from matplotlib.ticker import FuncFormatter

    ax.xaxis.set_major_formatter(FuncFormatter(_tr_num))
    ax.yaxis.set_major_formatter(FuncFormatter(_tr_num))
    ax.set_facecolor("white")
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(ZERO)
    ax.tick_params(colors=TEXT2, labelsize=8.5, length=0)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def regime_label(enc: str) -> str:
    if enc == "lsa":
        return "LSA · zayıf, dondurulmuş"
    if enc.startswith("subword"):
        return "Alt-kelime · sıfırdan, birlikte eğitilmiş"
    if enc.startswith("st:"):
        return enc[3:].split("/")[-1] + " · güçlü, dondurulmuş"
    return enc


class Run:
    def __init__(self, path: Path):
        self.path = path
        self.info = json.loads((path / "run_info.json").read_text(encoding="utf-8"))
        self.pq = dict(np.load(path / "per_query.npz"))
        ph = np.load(path / "phases.npz")
        self.phases = {k: ph[k] for k in ph.files}
        self.encoder = self.info["args"]["encoder"]
        self.label = regime_label(self.encoder)
        self.summary = self.info["summary"]

    def targets(self) -> list[str]:
        return sorted({k.split("|")[0] for k in self.summary if not k.split("|")[0].endswith("/val")},
                      key=lambda t: (not t.startswith("tquad"), t))

    def has(self, target: str, row: str) -> bool:
        return f"{target}|{row}" in self.summary

    def mean(self, target, row, metric="MRR@10"):
        return self.summary[f"{target}|{row}"]["mean"][metric]

    def std(self, target, row, metric="MRR@10"):
        return self.summary[f"{target}|{row}"]["std"][metric]

    def per_query(self, target, row, metric="MRR@10"):
        return self.pq[f"{target}|{row}|{metric}"]


def fig_contribution(runs: list[Run], out: Path, metric: str = "MRR@10") -> Path:
    """BM25+cos'a eklenen bileşenin katkısı (Δ, %95 bootstrap GA)."""
    targets = [t for t in runs[0].targets()]
    fig, axes = plt.subplots(1, len(targets), figsize=(4.6 * len(targets) + 1.6, 4.4), sharey=True)
    axes = np.atleast_1d(axes)
    n = len(runs)
    h = 0.8 / n
    for ax, t in zip(axes, targets):
        _style(ax)
        for j, run in enumerate(runs):
            ys, deltas, lo, hi = [], [], [], []
            for i, (row, _) in enumerate(ADDED):
                if not (run.has(t, row) and run.has(t, "hyb_cos")):
                    continue
                r = paired_test(run.per_query(t, row, metric), run.per_query(t, "hyb_cos", metric), 4000, seed=1)
                ys.append(i + (j - (n - 1) / 2) * h)
                deltas.append(r["delta"])
                lo.append(r["delta"] - r["ci_low"])
                hi.append(r["ci_high"] - r["delta"])
            ax.barh(ys, deltas, height=h * 0.92, color=SERIES[j], edgecolor="white", linewidth=1.0,
                    xerr=[lo, hi], error_kw={"ecolor": TEXT2, "elinewidth": 0.9, "capsize": 2},
                    label=run.label, zorder=3)
            for k, (y, d) in enumerate(zip(ys, deltas)):
                x = d + hi[k] + 0.08 if d >= 0 else d - lo[k] - 0.08
                ax.text(x, y, f"{d:+.2f}".replace(".", ",").replace("-", "−"), va="center", ha="left" if d >= 0 else "right", fontsize=7.5, color=TEXT)
        ax.axvline(0, color=ZERO, linewidth=1.0, zorder=2)
        ax.set_title(TARGET_LABEL.get(t, t), fontsize=10, color=TEXT, loc="left", pad=8)
        ax.set_xlabel(f"Δ {metric} (yüzde puan), BM25+cos'a göre", fontsize=8.5, color=TEXT2)
        xmin, xmax = ax.get_xlim()
        ax.set_xlim(min(xmin, -1.0) - 0.6, max(xmax, 1.0) + 0.9)
    axes[0].set_yticks(range(len(ADDED)))
    axes[0].set_yticklabels([lbl for _, lbl in ADDED], color=TEXT, fontsize=9)
    axes[0].invert_yaxis()
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=n, frameon=False, fontsize=8.5,
               bbox_to_anchor=(0.55, 1.0), labelcolor=TEXT)
    fig.suptitle("Hibrite eklenen üçüncü bileşenin katkısı", x=0.01, ha="left", y=1.08, fontsize=12,
                 color=TEXT, fontweight="bold")
    fig.tight_layout()
    fig.text(0.01, -0.03, "Hata çubukları: %95 bootstrap güven aralığı (tohum ortalamalı, eşleştirilmiş sorgular). "
             "Boş satır: yöntem o rejimde koşulmadı.", fontsize=7.5, color=TEXT2, ha="left")
    path = out / "sekil1_katki.png"
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def fig_overview(runs: list[Run], out: Path, metric: str = "MRR@10") -> Path:
    targets = runs[0].targets()
    fig, axes = plt.subplots(1, len(targets), figsize=(4.4 * len(targets) + 1.8, 4.2), sharey=True)
    axes = np.atleast_1d(axes)
    n = len(runs)
    h = 0.8 / n
    for ax, t in zip(axes, targets):
        _style(ax)
        for j, run in enumerate(runs):
            rows = [(i, r) for i, r in enumerate(KEY_ROWS) if run.has(t, r)]
            ys = [i + (j - (n - 1) / 2) * h for i, _ in rows]
            vals = [run.mean(t, r, metric) for _, r in rows]
            errs = [run.std(t, r, metric) for _, r in rows]
            ax.barh(ys, vals, height=h * 0.92, color=SERIES[j], edgecolor="white", linewidth=1.0, xerr=errs,
                    error_kw={"ecolor": TEXT2, "elinewidth": 0.9, "capsize": 2}, label=run.label, zorder=3)
            for y, v, e in zip(ys, vals, errs):
                ax.text(v + e + 1.0, y, f"{v:.1f}".replace(".", ","), va="center", fontsize=7.5, color=TEXT)
        ax.set_xlim(0, 100)
        ax.set_title(TARGET_LABEL.get(t, t), fontsize=10, color=TEXT, loc="left", pad=8)
        ax.set_xlabel(f"{metric} (%)", fontsize=8.5, color=TEXT2)
    axes[0].set_yticks(range(len(KEY_ROWS)))
    axes[0].set_yticklabels([ROW_LABEL[r] for r in KEY_ROWS], color=TEXT, fontsize=8.5)
    axes[0].invert_yaxis()
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=n, frameon=False, fontsize=8.5,
               bbox_to_anchor=(0.6, 1.0), labelcolor=TEXT)
    fig.suptitle(f"Temel yöntemler — {metric}", x=0.01, ha="left", y=1.08, fontsize=12, color=TEXT,
                 fontweight="bold")
    fig.tight_layout()
    path = out / "sekil2_ozet.png"
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def phase_stats(theta: np.ndarray) -> dict:
    """Faz yoğunlaşması R̄ = |ortalama e^{jθ}|: 1'e yakınsa K ≈ cos² (tüm fazlar eşit)."""
    z = np.exp(1j * theta)
    mean = z.mean()
    centered = np.angle(z * np.conj(mean / abs(mean))) if abs(mean) > 1e-12 else np.angle(z)
    return {"R": float(abs(mean)), "frac_destructive": float(np.mean(np.abs(centered) > np.pi / 2)),
            "std_centered": float(centered.std()), "centered": centered}


def fig_phases(runs: list[Run], out: Path) -> Path | None:
    panels = [(run, [v for k, v in run.phases.items() if k.startswith("phase/") and k.endswith("|theta")])
              for run in runs]
    panels = [(r, th) for r, th in panels if th]
    if not panels:
        return None
    fig, axes = plt.subplots(1, len(panels), figsize=(4.2 * len(panels), 3.2), sharey=False)
    axes = np.atleast_1d(axes)
    for ax, (run, thetas) in zip(axes, panels):
        _style(ax)
        ax.grid(axis="y", color=GRID, linewidth=0.8)
        ax.grid(axis="x", visible=False)
        cs = np.concatenate([phase_stats(t)["centered"] for t in thetas])
        rbar = np.mean([phase_stats(t)["R"] for t in thetas])
        ax.hist(cs, bins=np.linspace(-np.pi, np.pi, 37), color=SERIES[0], edgecolor="white", linewidth=1.0,
                zorder=3)
        ax.set_xlim(-np.pi, np.pi)
        ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
        ax.set_xticklabels(["−π", "−π/2", "0", "π/2", "π"])
        ax.set_title(run.label, fontsize=9.5, color=TEXT, loc="left")
        ax.text(0.02, 0.95, f"R̄ = {rbar:.2f}".replace(".", ","), transform=ax.transAxes, fontsize=9, color=TEXT, va="top")
        ax.set_xlabel("θᵢ − ortalama faz (radyan)", fontsize=8.5, color=TEXT2)
    axes[0].set_ylabel("boyut sayısı", fontsize=8.5, color=TEXT2)
    fig.suptitle("Öğrenilen fazların dağılımı (faz çekirdeği K, bütün tohumlar)", x=0.01, ha="left", y=1.04,
                 fontsize=11, color=TEXT, fontweight="bold")
    fig.tight_layout()
    path = out / "sekil3_fazlar.png"
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def fig_training(run: Run, out: Path, methods=("cos", "phase0", "phase", "qphase")) -> Path | None:
    hist = run.info["training"]
    curves = [(m, hist.get(f"{m}/0", {}).get("history", [])) for m in methods]
    curves = [(m, h) for m, h in curves if h]
    if not curves:
        return None
    names = {"cos": "cos", "phase0": "cos²", "phase": "K", "qphase": "sorguya bağlı K"}
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    _style(ax)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    for j, (m, h) in enumerate(curves):
        ep = [x["epoch"] for x in h]
        val = [100 * x["val"] for x in h]
        ax.plot(ep, val, color=SERIES[j], linewidth=2, marker="o", markersize=5, label=names.get(m, m), zorder=3)
    ax.set_xlabel("epoch (0 = eğitim öncesi)", fontsize=8.5, color=TEXT2)
    ax.set_ylabel("doğrulama MRR@10 (%)", fontsize=8.5, color=TEXT2)
    ax.legend(frameon=False, fontsize=8, labelcolor=TEXT, loc="lower right")
    ax.set_title(f"Eğitim eğrileri — {run.label} (tohum 0)", fontsize=10, color=TEXT, loc="left")
    fig.tight_layout()
    path = out / "sekil4_egitim.png"
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def tables(runs: list[Run]) -> str:
    md = ["# Sonuç tabloları", "", "Tüm değerler yüzde (×100); ortalama ± standart sapma (tohumlar arası).", ""]
    ds = runs[0].info["datasets"]
    md += ["## Veri setleri", "", "| Set | Belge | Eğitim | Doğrulama | Test | Not |",
           "|---|---:|---:|---:|---:|---|"]
    for name, d in ds.items():
        s = d["summary"]
        get = lambda key: (s.split(f"{key}=")[1].split(" ")[0] if f"{key}=" in s else "–")  # noqa: E731
        note = ""
        if name.startswith("tquad"):
            note = (f"resmi train/dev ortak paragraf: {d['official_train_dev_exact_overlap']}; "
                    f"birleştirilen tekrar: {d['paragraphs_raw'] - d['paragraph_clusters']}")
        md.append(f"| {name} | {d['docs']} | {get('train')} | {get('val')} | {get('test')} | {note} |")
    md.append("")
    for run in runs:
        for t in run.targets():
            md += [f"## {run.label} — {TARGET_LABEL.get(t, t)}", "",
                   "| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |", "|---|---:|---:|---:|---:|"]
            for row, label in ROW_LABEL.items():
                if run.has(t, row):
                    cells = [f"{run.mean(t, row, k):.1f} ± {run.std(t, row, k):.1f}"
                             for k in ("R@1", "R@10", "MRR@10", "nDCG@10")]
                    md.append(f"| {label} | " + " | ".join(cells) + " |")
            md.append("")
    md += ["## Anlamlılık testleri", "", "Tohum ortalamalı sorgu başına metrikler; Δ = A − B; "
           "%95 bootstrap güven aralığı; işaret-çevirme permütasyon testi; Holm düzeltmesi.", "",
           "| Rejim | Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |", "|---|---|---|---|---:|---|---:|"]
    for run in runs:
        for x in run.info["significance"]:
            md.append(f"| {run.label} | {TARGET_LABEL.get(x['target'], x['target'])} | {x['metric']} | "
                      f"{x['description']} | {x['delta']:+.2f} | [{x['ci_low']:+.2f}, {x['ci_high']:+.2f}] | "
                      f"{x['p_holm']:.4f} |")
    md.append("")
    md += ["## Öğrenilen fazlar", "", "R̄ = |ortalama e^{jθ}|. R̄ ≈ 1 ise tüm fazlar aynı yöndedir ve "
           "K pratikte cos²'ye eşittir (global faz kayması skoru değiştirmez).", "",
           "| Rejim | Yöntem | R̄ (ort.) | yıkıcı boyut oranı (|Δθ| > π/2) |", "|---|---|---:|---:|"]
    for run in runs:
        for m in ("phase", "signed", "qphase", "multiphase"):
            th = [v for k, v in run.phases.items() if k.startswith(f"{m}/") and k.endswith("|theta")]
            if not th:
                continue
            flat = [t.reshape(-1, t.shape[-1]) for t in th]
            stats = [phase_stats(row) for t in flat for row in t]
            md.append(f"| {run.label} | {m} | {np.mean([s['R'] for s in stats]):.3f} | "
                      f"{np.mean([s['frac_destructive'] for s in stats]):.3f} |")
    md.append("")
    md += ["## Füzyon ağırlıkları (α BM25, β cos, γ üçüncü bileşen; tohum ortalaması)", "",
           "| Rejim | Hibrit | α | β | γ |", "|---|---|---:|---:|---:|"]
    for run in runs:
        for row, ws in run.info["fusion_weights"].items():
            w = np.mean(np.asarray(list(ws.values()), dtype=float), axis=0)
            cells = [f"{x:.2f}" for x in w] + ([""] if len(w) == 2 else [])
            md.append(f"| {run.label} | {ROW_LABEL.get(row, row)} | " + " | ".join(cells) + " |")
    md.append("")
    bench = runs[0].path.parent / "gecikme.json"
    if bench.exists():
        g = json.loads(bench.read_text(encoding="utf-8"))
        md += ["## Puanlama gecikmesi (yüksüz ölçüm, kodlama hariç)", "",
               f"`scripts/latency_bench.py`: {g['queries']} soru × {g['docs']} cümle, d = {g['dim']}, "
               f"1 iş parçacığı, tekrarların medyanı. BM25: {g['bm25_ms_per_query']:.3f} ms/soru.", "",
               "| Puanlayıcı | ms/soru | cos'a göre |", "|---|---:|---:|"]
        for k, v in g["ms_per_query"].items():
            md.append(f"| {k} | {v:.4f} | {g['ratio_to_cos'][k]:.2f}× |")
    else:
        md += ["## Puanlama gecikmesi (koşu sırasında ölçülen, kodlama hariç)", "",
               "Not: değerler koşu sırasındaki CPU yüküne bağlıdır; `scripts/latency_bench.py` ile yüksüz ölçün.", "",
               "| Rejim | Puanlayıcı | ms/soru | cos'a göre |", "|---|---|---:|---:|"]
        for run in runs:
            lat = run.info["latency_ms_per_query"]
            base = lat.get("cos")
            for m, v in lat.items():
                md.append(f"| {run.label} | {m} | {v:.3f} | {v / base:.2f}× |" if base
                          else f"| {run.label} | {m} | {v:.3f} | – |")
    md.append("")
    return "\n".join(md)


def main(argv=None) -> None:
    p = argparse.ArgumentParser()
    p.add_argument("runs", nargs="+")
    p.add_argument("--out", default="results/rapor")
    args = p.parse_args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    runs = [Run(Path(r)) for r in args.runs]
    made = [fig_contribution(runs, out), fig_overview(runs, out), fig_phases(runs, out)]
    sub = [r for r in runs if r.encoder.startswith("subword")]
    made.append(fig_training(sub[0] if sub else runs[0], out))
    (out / "tablolar.md").write_text(tables(runs), encoding="utf-8")
    for m in made:
        if m:
            print("yazıldı:", m)
    print("yazıldı:", out / "tablolar.md")


if __name__ == "__main__":
    main()
