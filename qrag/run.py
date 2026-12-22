"""Deney koşucusu: tüm tabloyu (yöntem × tohum × değerlendirme seti) üretir.

Örnekler:
    python -m qrag.run --encoder lsa --out results/lsa
    python -m qrag.run --encoder subword --out results/subword
    python -m qrag.run --encoder st:intfloat/multilingual-e5-base --out results/e5      # GPU önerilir
    python -m qrag.run --encoder lsa --train-set tquad-s+baslik --eval-sets xquad-r+baslik \
        --methods cos phase0 phase --out results/lsa_baslik

Akış:
    1. Eğitim seti (varsayılan tquad-s) ve alan dışı test setleri yüklenir.
    2. Her set için BM25 kurulur; eğitim soruları için zor negatif havuzu çıkarılır.
    3. Kodlayıcı rejimi kurulur (lsa / subword / st:<model>).
    4. Her puanlayıcı ve tohum için eğitim (gerekiyorsa) → yoğun skorlar.
    5. Füzyon ağırlıkları DOĞRULAMA setinde seçilir, test setlerine aynen uygulanır.
    6. Sonuçlar, anlamlılık testleri, öğrenilen fazlar ve gecikme ölçümleri yazılır.
"""

from __future__ import annotations

import argparse
import gc
import json
import pickle
import platform
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch

from . import __version__
from .bm25 import BM25
from .data import RetrievalDataset, load_named
from .encoders import (FrozenSpace, HashedSubwordEncoder, LSAEncoder, PackedFeatures,
                       SentenceTransformerEncoder, TrainableSpace, featurize)
from .fusion import fuse, rrf, tune_weights, znorm
from .kernels import SCORERS, Cosine, make_scorer
from .metrics import METRICS, evaluate, paired_test, summarize
from .train import TrainConfig, hard_negative_pool, train_scorer

ROWS = [
    ("bm25", "BM25"),
    ("dense_cos", "Anlamsal · cos"),
    ("dense_phase0", "Anlamsal · cos² (faz yok)"),
    ("dense_phase", "Anlamsal · faz çekirdeği K"),
    ("dense_wcos", "Anlamsal · ağırlıklı cos"),
    ("dense_multiphase", "Anlamsal · çok başlı K (H = 4)"),
    ("dense_qphase", "Anlamsal · sorguya bağlı K"),
    ("dense_signed", "Anlamsal · işaretli K"),
    ("hyb_cos", "Hibrit · BM25 + cos"),
    ("hyb_phase0", "Hibrit · BM25 + cos + cos²"),
    ("hyb_phase", "Hibrit · BM25 + cos + K"),
    ("hyb_wcos", "Hibrit · BM25 + cos + ağırlıklı cos"),
    ("hyb_multiphase", "Hibrit · BM25 + cos + çok başlı K"),
    ("hyb_qphase", "Hibrit · BM25 + cos + sorguya bağlı K"),
    ("hyb_signed", "Hibrit · BM25 + cos + işaretli K"),
    ("rrf_cos", "RRF · BM25 + cos"),
    ("rrf_phase", "RRF · BM25 + cos + K"),
]
ROW_LABEL = dict(ROWS)

COMPARISONS = [
    ("hyb_phase", "dense_cos", "Tam sistem − yalnız anlamsal arama"),
    ("hyb_phase", "hyb_cos", "Faz çekirdeğinin hibrite katkısı"),
    ("hyb_phase", "hyb_phase0", "Öğrenilen fazların katkısı (K − cos²)"),
    ("hyb_phase", "hyb_wcos", "Faz çekirdeği − ağırlıklı cos"),
    ("dense_phase", "dense_cos", "Tek başına K − cos"),
    ("hyb_multiphase", "hyb_phase", "Çok başlı K − temel K"),
    ("hyb_qphase", "hyb_phase", "Sorguya bağlı K − temel K"),
    ("hyb_signed", "hyb_phase", "İşaretli K − temel K"),
    ("hyb_cos", "bm25", "Anlamsal aramanın BM25'e katkısı"),
]

PHASE_FAMILY = ("phase", "multiphase", "qphase", "signed")


class Logger:
    def __init__(self, path: Path):
        self.f = open(path, "a", encoding="utf-8")

    def __call__(self, msg: str) -> None:
        print(msg, flush=True)
        self.f.write(msg + "\n")
        self.f.flush()


def parse_args(argv=None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Quantum-RAG Türkçe deneyleri")
    p.add_argument("--encoder", default="lsa", help="lsa | subword | st:<sentence-transformers modeli>")
    p.add_argument("--train-set", default="tquad-s")
    p.add_argument("--eval-sets", nargs="*", default=["xquad-r"])
    p.add_argument("--methods", nargs="*", default=list(SCORERS))
    p.add_argument("--seeds", nargs="*", type=int, default=[0, 1, 2])
    p.add_argument("--out", default="results/run")
    p.add_argument("--data-dir", default="data")
    p.add_argument("--dim", type=int, default=256, help="LSA / subword boyutu")
    p.add_argument("--buckets", type=int, default=2 ** 18, help="subword hash kova sayısı")
    p.add_argument("--epochs", type=int, default=None)
    p.add_argument("--patience", type=int, default=3)
    p.add_argument("--lr", type=float, default=0.01)
    p.add_argument("--enc-lr", type=float, default=0.003)
    p.add_argument("--margin", type=float, default=0.2)
    p.add_argument("--heads", type=int, default=4)
    p.add_argument("--phase-init", default="normal", choices=["normal", "uniform", "zero"],
                   help="Izgara kapalıyken fazların nasıl başlatılacağı")
    p.add_argument("--phase-std", type=float, default=0.1)
    p.add_argument("--grid", action=argparse.BooleanOptionalAction, default=None,
                   help="Dondurulmuş rejimde her yöntem için lr × faz başlatma ızgarası (doğrulamada)")
    p.add_argument("--fusion-step", type=float, default=0.1)
    p.add_argument("--bm25-k1", type=float, default=0.9)
    p.add_argument("--bm25-b", type=float, default=0.4)
    p.add_argument("--threads", type=int, default=0)
    p.add_argument("--resamples", type=int, default=10000)
    args = p.parse_args(argv)
    frozen = not args.encoder.startswith("subword")
    if args.epochs is None:
        args.epochs = 20 if frozen else 10
    if args.grid is None:
        args.grid = frozen
    return args


def _dense(scorer, space, splits: list[str]) -> dict[str, np.ndarray]:
    with torch.no_grad():
        docs = space.all_docs()
        return {s: scorer.full_scores(space.all_queries(s), docs).numpy().astype(np.float32) for s in splits}


def holm(pvals: list[float]) -> list[float]:
    order = np.argsort(pvals)
    adj = np.empty(len(pvals))
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvals) - rank) * pvals[i]))
        adj[i] = running
    return adj.tolist()


def write_outputs(out: Path, st: dict, resamples: int = 10000) -> None:
    """Ham durumdan (state) tüm çıktı dosyalarını üretir. ``qrag.merge`` da bunu kullanır."""
    pq, latency = st["pq"], st["latency"]
    rows_present = [r for r, _ in ROWS if r in pq]
    target_keys = st["targets"]
    seeds = sorted({s for r in pq.values() for s in r})
    lines = ["target,row,seed," + ",".join(METRICS)]
    summary = {}
    for t in target_keys:
        for r in rows_present:
            vals = []
            for seed in sorted(pq[r]):
                m = summarize(pq[r][seed][t])
                vals.append([m[k] for k in METRICS])
                lines.append(f"{t},{r},{seed}," + ",".join(f"{x:.4f}" for x in vals[-1]))
            arr = np.asarray(vals)
            summary[f"{t}|{r}"] = {"mean": dict(zip(METRICS, arr.mean(0).tolist())),
                                   "std": dict(zip(METRICS, arr.std(0).tolist())), "n_seeds": len(vals)}
    (out / "results.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Tohum ortalamalı sorgu başına metrikler + anlamlılık testleri
    avg = {}
    for t in target_keys:
        for r in rows_present:
            for k in METRICS:
                avg[f"{t}|{r}|{k}"] = np.mean([pq[r][s][t][k] for s in sorted(pq[r])], axis=0)
    np.savez_compressed(out / "per_query.npz", **avg)
    sig_rows = ["target,metric,a,b,description,delta,ci_low,ci_high,p,p_holm"]
    sig = []
    for t in target_keys:
        if t.endswith("/val"):
            continue
        for k in ("MRR@10", "R@10"):
            tests = [(a, b, desc) for a, b, desc in COMPARISONS if a in pq and b in pq]
            res = [paired_test(avg[f"{t}|{a}|{k}"], avg[f"{t}|{b}|{k}"], resamples) for a, b, _ in tests]
            adj = holm([x["p"] for x in res]) if res else []
            for (a, b, desc), x, pa in zip(tests, res, adj):
                sig.append({"target": t, "metric": k, "a": a, "b": b, "description": desc, **x, "p_holm": pa})
                sig_rows.append(f"{t},{k},{a},{b},\"{desc}\",{x['delta']:.3f},{x['ci_low']:.3f},"
                                f"{x['ci_high']:.3f},{x['p']:.5f},{pa:.5f}")
    (out / "significance.csv").write_text("\n".join(sig_rows) + "\n", encoding="utf-8")

    # Markdown özet
    md = [f"# Sonuçlar — kodlayıcı: `{st['args']['encoder']}`", "",
          f"Tohumlar: {seeds}. Değerler: ortalama ± std (tohumlar arası), yüzde. "
          f"Füzyon ağırlıkları `{st['train_set']}/val` üzerinde seçildi.", ""]
    for t in target_keys:
        md += [f"## {t}", "", "| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |", "|---|---:|---:|---:|---:|"]
        for r in rows_present:
            s = summary[f"{t}|{r}"]
            cells = [f"{s['mean'][k]:.1f} ± {s['std'][k]:.1f}" for k in ("R@1", "R@10", "MRR@10", "nDCG@10")]
            md.append(f"| {ROW_LABEL[r]} | " + " | ".join(cells) + " |")
        md.append("")
    md += ["## Anlamlılık testleri (tohum ortalamalı, eşleştirilmiş)", "",
           "Δ = A − B (yüzde puan), %95 bootstrap GA, işaret-çevirme permütasyon p, Holm düzeltmeli p.", "",
           "| Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |", "|---|---|---|---:|---|---:|"]
    for x in sig:
        md.append(f"| {x['target']} | {x['metric']} | {x['description']} | {x['delta']:+.2f} | "
                  f"[{x['ci_low']:+.2f}, {x['ci_high']:+.2f}] | {x['p_holm']:.4f} |")
    md += ["", "## Puanlama gecikmesi (kodlama hariç, ms/soru)", "",
           "| Puanlayıcı | ms/soru | cos'a göre |", "|---|---:|---:|"]
    base = latency.get("cos")
    for mth, ms in latency.items():
        md.append(f"| {mth} | {ms:.4f} | {ms / base:.2f}× |" if base else f"| {mth} | {ms:.4f} | – |")
    (out / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    np.savez_compressed(out / "phases.npz",
                        **{f"{k}|{kk}": vv for k, v in st["phases"].items() for kk, vv in v.items()})
    run_info = {
        "version": st["version"], "args": st["args"], "python": st["python"], "torch": st["torch"],
        "datasets": st["datasets"], "chosen_configs": st["chosen"], "fusion_weights": st["weights"],
        "training": st["training"], "latency_ms_per_query": latency, "bm25_ms_per_query": st["bm25_ms"],
        "summary": summary, "significance": sig, "seconds": st["seconds"],
    }
    (out / "run_info.json").write_text(json.dumps(run_info, ensure_ascii=False, indent=1, default=float),
                                       encoding="utf-8")


def main(argv=None) -> Path:
    args = parse_args(argv)
    if args.threads:
        torch.set_num_threads(args.threads)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    log = Logger(out / "log.txt")
    t_start = time.time()
    frozen = not args.encoder.startswith("subword")
    log(f"=== qrag {__version__} | kodlayıcı={args.encoder} | tohumlar={args.seeds} | yöntemler={args.methods}")

    # 1) Veri ------------------------------------------------------------------
    train_ds = load_named(args.train_set, args.data_dir)
    eval_dss = [load_named(n, args.data_dir) for n in args.eval_sets]
    datasets: dict[str, RetrievalDataset] = {train_ds.name: train_ds, **{d.name: d for d in eval_dss}}
    splits_of = {train_ds.name: ["train", "val", "test"], **{d.name: ["test"] for d in eval_dss}}
    targets = [(train_ds.name, "val"), (train_ds.name, "test")] + [(d.name, "test") for d in eval_dss]
    gold = {(n, s): datasets[n].queries[s].gold for n, s in targets}
    for ds in datasets.values():
        log(f"  {ds.summary()}  {ds.info}")

    # 2) BM25 ------------------------------------------------------------------
    t0 = time.time()
    bm25_raw, bm25_z, bm25_ms = {}, {}, {}
    for name, ds in datasets.items():
        bm = BM25(k1=args.bm25_k1, b=args.bm25_b).fit(ds.doc_texts)
        for s in splits_of[name]:
            tq = time.perf_counter()
            S = bm.score(ds.queries[s].texts)
            if (name, s) in gold:
                bm25_ms[f"{name}/{s}"] = 1000 * (time.perf_counter() - tq) / max(len(S), 1)
                bm25_raw[(name, s)] = S
                bm25_z[(name, s)] = znorm(S)
            if name == train_ds.name and s == "train":
                train_docs = np.asarray(ds.docs_in_split("train"), dtype=np.int64)
                pool = hard_negative_pool(S[:, train_docs], ds.queries["train"].gold, train_docs, 30)
            del S
    log(f"  BM25 hazır ({time.time() - t0:.1f} sn)")

    # 3) Kodlayıcı ---------------------------------------------------------------
    t0 = time.time()
    frozen_spaces, feats = {}, {}
    if args.encoder == "lsa":
        enc = LSAEncoder(dim=args.dim).fit([t for ds in datasets.values() for t in ds.doc_texts])
    elif args.encoder.startswith("st:"):
        enc = SentenceTransformerEncoder(args.encoder[3:], cache_dir=out.parent / "cache")
    if frozen:
        for name, ds in datasets.items():
            frozen_spaces[name] = FrozenSpace(
                enc.encode(ds.doc_texts, "doc"),
                {s: enc.encode(ds.queries[s].texts, "query") for s in splits_of[name]},
            )
    else:
        for name, ds in datasets.items():
            feats[name] = (
                PackedFeatures([featurize(t, args.buckets) for t in ds.doc_texts]),
                {s: PackedFeatures([featurize(t, args.buckets) for t in ds.queries[s].texts]) for s in splits_of[name]},
            )
    log(f"  Kodlayıcı hazır ({time.time() - t0:.1f} sn)")

    # 4-5) Yöntemler -------------------------------------------------------------
    pq: dict[str, dict[int, dict]] = defaultdict(dict)   # satır → tohum → hedef → metrik dizileri
    weights: dict[str, dict[int, list]] = defaultdict(dict)
    training, chosen, phases, latency = {}, {}, {}, {}
    seeds = args.seeds

    def record(row: str, seed: int, mats: dict) -> None:
        pq[row][seed] = {f"{n}/{s}": evaluate(mats[(n, s)], gold[(n, s)]) for n, s in targets}

    for seed in seeds:  # BM25 tohumdan bağımsızdır; her tohum için aynı değer yazılır
        record("bm25", seed, bm25_raw)

    def make_spaces(seed: int):
        if frozen:
            return frozen_spaces
        encoder = HashedSubwordEncoder(args.buckets, args.dim, seed=seed)
        return {name: TrainableSpace(encoder, d, q) for name, (d, q) in feats.items()}

    def run_one(method: str, seed: int, lr: float, init: str, std: float):
        spaces = make_spaces(seed)
        tr = spaces[train_ds.name]
        scorer = make_scorer(method, tr.dim, seed=seed, init=init, std=std, heads=args.heads)

        def val_metric() -> float:
            S = _dense(scorer, tr, ["val"])["val"]
            return float(evaluate(S, gold[(train_ds.name, "val")])["MRR@10"].mean())

        cfg = TrainConfig(epochs=args.epochs, lr=lr, enc_lr=args.enc_lr, margin=args.margin,
                          patience=args.patience, seed=seed)
        info = train_scorer(scorer, tr, train_ds.queries["train"], train_docs, pool, val_metric, cfg,
                            log=lambda m: log(m))
        return scorer, spaces, info

    def checkpoint() -> dict:
        """O ana kadarki ham durumu state.pkl'ye yazar (süreç yarıda kesilirse qrag.merge ile kurtarılır)."""
        state = {
            "version": __version__, "args": vars(args), "python": platform.python_version(),
            "torch": torch.__version__,
            "datasets": {n: {**d.info, "summary": d.summary()} for n, d in datasets.items()},
            "train_set": train_ds.name, "targets": [f"{n}/{s}" for n, s in targets],
            "pq": {r: dict(v) for r, v in pq.items()}, "weights": {r: dict(v) for r, v in weights.items()},
            "training": training, "chosen": chosen, "phases": phases, "latency": latency,
            "bm25_ms": bm25_ms, "seconds": time.time() - t_start,
        }
        with open(out / "state.pkl", "wb") as f:
            pickle.dump(state, f)
        return state

    for method in args.methods:
        deterministic = frozen and method in ("cos", "phase0")
        # Izgara: yalnızca dondurulmuş rejimde ve parametreli yöntemlerde
        configs = [(args.lr, args.phase_init, args.phase_std)]
        if args.grid and not deterministic:
            lrs = (0.01, 0.05)
            inits = (("normal", 0.1), ("uniform", 0.0)) if method in PHASE_FAMILY else (("normal", 0.1),)
            configs = [(lr, i, s) for lr in lrs for (i, s) in inits]
        if len(configs) > 1:
            log(f"\n--- {method}: ızgara araması (tohum {seeds[0]}, doğrulama MRR@10)")
            scores = []
            for c in configs:
                _, _, info = run_one(method, seeds[0], *c)
                gc.collect()
                scores.append(info["best_val"])
                log(f"  lr={c[0]} init={c[1]} std={c[2]} → {100 * info['best_val']:.2f}")
            best_cfg = configs[int(np.argmax(scores))]
        else:
            best_cfg = configs[0]
        chosen[method] = {"lr": best_cfg[0], "init": best_cfg[1], "std": best_cfg[2]}

        for seed in seeds[:1] if deterministic else seeds:
            log(f"\n--- {method} | tohum {seed} | {chosen[method]}")
            scorer, spaces, info = run_one(method, seed, *best_cfg)
            training[f"{method}/{seed}"] = {k: v for k, v in info.items()}
            dense, cos = {}, {}
            for name, space in spaces.items():
                d = _dense(scorer, space, splits_of[name])
                c = d if method == "cos" else _dense(Cosine(), space, splits_of[name])
                for s in splits_of[name]:
                    if (name, s) in gold:
                        dense[(name, s)], cos[(name, s)] = d[s], c[s]
            extra = scorer.extra_state()
            if extra:
                phases[f"{method}/{seed}"] = extra
            if seed == seeds[0]:  # gecikme: test sorguları × tüm belgeler, kodlama hariç
                tr = spaces[train_ds.name]
                with torch.no_grad():
                    Q, D = tr.all_queries("test"), tr.all_docs()
                    times = []
                    for _ in range(3):
                        tq = time.perf_counter()
                        scorer.full_scores(Q, D)
                        times.append(time.perf_counter() - tq)
                latency[method] = 1000 * float(np.median(times)) / Q.shape[0]

            replicate = seeds if deterministic else [seed]
            zc = {t: znorm(cos[t]) for t in cos}
            val_key = (train_ds.name, "val")
            if method == "cos":
                for r in replicate:
                    record("dense_cos", r, dense)
                w, _ = tune_weights([bm25_z[val_key], zc[val_key]], gold[val_key], args.fusion_step)
                hyb = {t: fuse([bm25_z[t], zc[t]], w) for t in cos}
                rr = {t: rrf([bm25_raw[t], cos[t]]) for t in cos}
                for r in replicate:
                    record("hyb_cos", r, hyb)
                    record("rrf_cos", r, rr)
                    weights["hyb_cos"][r] = list(w)
            else:
                zd = {t: znorm(dense[t]) for t in dense}
                w, _ = tune_weights([bm25_z[val_key], zc[val_key], zd[val_key]], gold[val_key], args.fusion_step)
                hyb = {t: fuse([bm25_z[t], zc[t], zd[t]], w) for t in dense}
                for r in replicate:
                    record(f"dense_{method}", r, dense)
                    record(f"hyb_{method}", r, hyb)
                    weights[f"hyb_{method}"][r] = list(w)
                if method == "phase":
                    rr = {t: rrf([bm25_raw[t], cos[t], dense[t]]) for t in dense}
                    for r in replicate:
                        record("rrf_phase", r, rr)
            v = summarize(pq[f"dense_{method}"][seed][f"{train_ds.name}/val"])
            h = summarize(pq["hyb_cos" if method == "cos" else f"hyb_{method}"][seed][f"{train_ds.name}/val"])
            log(f"  doğrulama: yoğun MRR@10={v['MRR@10']:.2f} | hibrit MRR@10={h['MRR@10']:.2f} | ağırlıklar={w}")
            del dense, cos, zc, scorer, spaces
            gc.collect()  # önceki kodlayıcıyı ve optimizasyon durumunu bellekten at
            checkpoint()

    # 6) Çıktılar ---------------------------------------------------------------
    state = checkpoint()
    write_outputs(out, state, args.resamples)
    log(f"\nBitti: {out}  ({(time.time() - t_start) / 60:.1f} dk)")
    return out


if __name__ == "__main__":
    main()
