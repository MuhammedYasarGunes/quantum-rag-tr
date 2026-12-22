"""Raporun 2.2 ve 3. bölümlerindeki ek analizler: ön işleme adımları, kelime örtüşmesi, koleksiyon boyutu,
hata analizi, başlık bağlamı ve yazımı farklı başlıkların etkisi.

Kullanım:  python scripts/ek_analizler.py          (önce results/lsa, results/subword, results/e5 bulunmalı)
Çıktı:     results/ek_analizler.json ve results/ek_analizler.md
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import qrag.bm25 as bm25_module  # noqa: E402
from qrag import text as T  # noqa: E402
from qrag.bm25 import BM25  # noqa: E402
from qrag.data import load_named  # noqa: E402
from qrag.metrics import evaluate, paired_test, summarize  # noqa: E402

DATA, RESULTS = ROOT / "data", ROOT / "results"
TARGETS = (("tquad-s", "val"), ("tquad-s", "test"), ("xquad-r", "test"))
BINS = ((-0.01, 0.25, "%0–25"), (0.25, 0.50, "%25–50"), (0.50, 0.75, "%50–75"), (0.75, 1.00, "%75–100"))


def tr(x: float, d: int = 1, sign: bool = False) -> str:
    return (f"{x:+.{d}f}" if sign else f"{x:.{d}f}").replace(".", ",").replace("-", "−")


def tr_p(p: float) -> str:
    return "p < 0,001" if p < 0.001 else f"p = {tr(p, 3)}"


def variant(lower=True, apostrophe=True, stop=True, prefix: int | None = 5):
    """Ön işleme adımları tek tek kapatılabilen bir belirteçleyici."""
    def tok(text: str) -> list[str]:
        low = T.tr_lower(text) if lower else T.normalize(text).lower().replace("\u0307", "")
        if apostrophe:
            low = T._APOSTROPHE_SUFFIX.sub("", low)
        words = T._TOKEN.findall(low)
        if stop:
            words = [w for w in words if w not in T.STOPWORDS]
        return [w[:prefix] for w in words] if prefix else words
    return tok


def bm25_scores(ds, tok, k1=0.9, b=0.4) -> dict:
    original = bm25_module.tokenize
    bm25_module.tokenize = lambda text, stem="f5": tok(text)
    try:
        out = {}
        for name, split in TARGETS:
            out[f"{name}/{split}"] = evaluate(BM25(k1, b).fit(ds[name].doc_texts).score(ds[name].queries[split].texts),
                                              ds[name].queries[split].gold)
        return out
    finally:
        bm25_module.tokenize = original


def preprocessing(ds) -> list[dict]:
    rows = [("Seçilen düzen", {}, 0.9, 0.4), ("F5 kök bulma olmadan", {"prefix": None}, 0.9, 0.4),
            ("Kesme işareti temizliği olmadan", {"apostrophe": False}, 0.9, 0.4),
            ("Durak kelimeler çıkarılmadan", {"stop": False}, 0.9, 0.4),
            ("Türkçe küçük harf kuralı olmadan", {"lower": False}, 0.9, 0.4),
            ("k1 = 1,2 ve b = 0,75 ile", {}, 1.2, 0.75)]
    out, base = [], None
    for label, kw, k1, b in rows:
        res = bm25_scores(ds, variant(**kw), k1, b)
        base = base or res
        row = {"label": label}
        for t, pq in res.items():
            test = paired_test(pq["MRR@10"], base[t]["MRR@10"])
            row[t] = {"MRR@10": summarize(pq)["MRR@10"], "delta": test["delta"], "p": test["p"]}
        out.append(row)
    return out


def overlap(d, split="test") -> np.ndarray:
    """Sorudaki köklerin kaçta kaçı doğru cümlede geçiyor?"""
    vals = []
    for q, gold in zip(d.queries[split].texts, d.queries[split].gold):
        roots = set(T.tokenize(q))
        vals.append(max(len(roots & set(T.tokenize(d.doc_texts[g]))) / max(len(roots), 1) for g in gold))
    return np.array(vals)


def overlap_table(ds, pq) -> dict:
    out = {}
    for name in ("tquad-s", "xquad-r"):
        o, rows = overlap(ds[name]), []
        for lo, hi, label in BINS:
            m = (o > lo) & (o <= hi)
            rows.append({"label": label, "n": int(m.sum()),
                         **{r: 100 * float(pq[f"{name}/test|{r}|MRR@10"][m].mean()) for r in ("bm25", "dense_cos", "hyb_cos")}})
        out[name] = {"mean_overlap": float(o.mean()), "rows": rows}
    return out


def collection_size(d, sizes=(1166, 2500, 5000), draws: int = 5) -> list[dict]:
    """Bütün doğru cümleler korunup diğerleri rastgele elenince BM25 ne kadar kolaylanıyor?"""
    q = d.queries["test"]
    gold = np.array([g[0] for g in q.gold])
    keep_always = np.unique(gold)
    rest = np.setdiff1d(np.arange(len(d.doc_texts)), keep_always)
    out = []
    for size in (*sizes, len(d.doc_texts)):
        vals = []
        for seed in range(draws if size < len(d.doc_texts) else 1):
            extra = np.random.default_rng(seed).choice(rest, size - len(keep_always), replace=False)
            keep = np.sort(np.concatenate([keep_always, extra]))
            pos = {k: i for i, k in enumerate(keep)}
            scores = BM25(0.9, 0.4).fit([d.doc_texts[i] for i in keep]).score(q.texts)
            vals.append(summarize(evaluate(scores, [[pos[g]] for g in gold]))["MRR@10"])
        out.append({"docs": int(size), "MRR@10": float(np.mean(vals)), "std": float(np.std(vals)), "draws": len(vals)})
    return out


def title_key(title: str) -> str:
    """Şapka, noktalama ve büyük harf farklarını yok sayan başlık anahtarı."""
    t = unicodedata.normalize("NFD", T.tr_lower(title).replace("_", " "))
    t = "".join(c for c in t if not unicodedata.combining(c)).replace("ı", "i")
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def spelling_variants(d, runs: dict) -> dict:
    """Başlığı farklı yazıldığı için ayrı kümelere düşen makaleler çıkarılınca sonuçlar değişiyor mu?"""
    others = {title_key(t) for t, s in zip(d.doc_titles, d.doc_split) if s != "test"}
    other_gold = {g for s in ("train", "val") for gs in d.queries[s].gold for g in gs}
    flag = np.array([title_key(d.doc_titles[g[0]]) in others or g[0] in other_gold for g in d.queries["test"].gold])
    rows = {}
    for enc, pq in runs.items():
        for r in ("bm25", "dense_cos", "dense_phase", "hyb_cos", "hyb_phase0", "hyb_phase"):
            v = pq[f"tquad-s/test|{r}|MRR@10"]
            rows[f"{enc}|{r}"] = {"all": 100 * float(v.mean()), "without": 100 * float(v[~flag].mean())}
    return {"n": int(flag.sum()), "share": float(flag.mean()), "rows": rows,
            "max_change": max(abs(v["all"] - v["without"]) for v in rows.values())}


def missing_subject(d, split="test") -> np.ndarray:
    """Soru makale başlığındaki bir kelimeyi içeriyor, doğru cümle ise başlıktan hiçbir kelime içermiyor mu?"""
    flags = []
    for q, gold in zip(d.queries[split].texts, d.queries[split].gold):
        g = gold[0]
        title = set(T.tokenize(d.doc_titles[g]))
        flags.append(bool(title & set(T.tokenize(q))) and not title & set(T.tokenize(d.doc_texts[g])))
    return np.array(flags)


def errors(ds, pq) -> dict:
    d, key = ds["tquad-s"], "tquad-s/test"
    hit = {r: pq[f"{key}|{r}|MRR@10"] > 0 for r in ("bm25", "dense_cos", "hyb_cos")}
    lost = ~(hit["bm25"] | hit["dense_cos"])
    miss = missing_subject(d)
    return {"n": len(lost), "both": int((hit["bm25"] & hit["dense_cos"]).sum()),
            "only_bm25": int((hit["bm25"] & ~hit["dense_cos"]).sum()),
            "only_dense": int((~hit["bm25"] & hit["dense_cos"]).sum()), "neither": int(lost.sum()),
            "missing_subject_all": float(miss.mean()), "missing_subject_neither": float(miss[lost].mean()),
            "missing_subject_found": float(miss[~lost].mean()),
            "bm25_mrr_missing": 100 * float(pq[f"{key}|bm25|MRR@10"][miss].mean()),
            "bm25_mrr_present": 100 * float(pq[f"{key}|bm25|MRR@10"][~miss].mean())}


def title_context(ds) -> dict:
    out = {}
    for name, split in TARGETS:
        titled = load_named(f"{name}+baslik", DATA)
        q = ds[name].queries[split]
        a = evaluate(BM25(0.9, 0.4).fit(ds[name].doc_texts).score(q.texts), q.gold)
        b = evaluate(BM25(0.9, 0.4).fit(titled.doc_texts).score(q.texts), q.gold)
        test = paired_test(b["MRR@10"], a["MRR@10"])
        out[f"{name}/{split}"] = {"plain": summarize(a), "titled": summarize(b), "delta": test["delta"], "p": test["p"]}
    return out


def main() -> None:
    ds = {n: load_named(n, DATA) for n in ("tquad-s", "xquad-r")}
    runs = {e: np.load(RESULTS / e / "per_query.npz") for e in ("lsa", "subword", "e5")}
    out = {"preprocessing": preprocessing(ds), "overlap_e5": overlap_table(ds, runs["e5"]),
           "overlap_subword": overlap_table(ds, runs["subword"]), "collection_size": collection_size(ds["tquad-s"]),
           "errors_e5": errors(ds, runs["e5"]), "title_context_bm25": title_context(ds),
           "spelling_variants": spelling_variants(ds["tquad-s"], runs)}
    (RESULTS / "ek_analizler.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    md = ["# Ek analizler", "", "## Ön işleme adımlarının BM25'e etkisi (MRR@10)", "",
          "| Düzen | TQuAD-S doğrulama | TQuAD-S test | XQuAD-R |", "|---|---:|---:|---:|"]
    for r in out["preprocessing"]:
        cells = [tr(r[f"{n}/{s}"]["MRR@10"]) + ("" if r["label"] == "Seçilen düzen" else
                 f" ({tr(r[f'{n}/{s}']['delta'], 1, True)}; {tr_p(r[f'{n}/{s}']['p'])})") for n, s in TARGETS]
        md.append(f"| {r['label']} | " + " | ".join(cells) + " |")
    for enc, title in (("overlap_e5", "e5"), ("overlap_subword", "alt-kelime")):
        md += ["", f"## Kelime örtüşmesine göre MRR@10 ({title} kodlayıcısı)", "",
               "| Set | Örtüşme | Soru | BM25 | Anlamsal | Hibrit (BM25 + cos) |", "|---|---|---:|---:|---:|---:|"]
        for name, v in out[enc].items():
            for r in v["rows"]:
                md.append(f"| {name} | {r['label']} | {r['n']} | {tr(r['bm25'])} | {tr(r['dense_cos'])} | {tr(r['hyb_cos'])} |")
            md.append(f"| {name} | ortalama örtüşme | | %{tr(100 * v['mean_overlap'])} | | |")
    md += ["", "## Koleksiyon boyutunun BM25'e etkisi (TQuAD-S test)", "",
           "Doğru cümleler korunmuş, diğerleri rastgele elenmiştir.", "", "| Cümle | MRR@10 | Tekrar |", "|---:|---:|---:|"]
    md += [f"| {r['docs']} | {tr(r['MRR@10'])} | {r['draws']} |" for r in out["collection_size"]]
    e = out["errors_e5"]
    md += ["", "## Hata analizi (TQuAD-S test, e5 kodlayıcısı, ilk 10 sonuç)", "",
           f"- İki yöntem de buluyor: {e['both']}, yalnız BM25: {e['only_bm25']}, yalnız anlamsal: {e['only_dense']}, "
           f"hiçbiri: {e['neither']} (toplam {e['n']})",
           f"- Konunun adı doğru cümlede geçmiyor: bütün sorularda %{tr(100 * e['missing_subject_all'])}, "
           f"bulunamayanlarda %{tr(100 * e['missing_subject_neither'])}, bulunanlarda %{tr(100 * e['missing_subject_found'])}",
           f"- BM25 MRR@10: konu adı geçmiyorsa {tr(e['bm25_mrr_missing'])}, geçiyorsa {tr(e['bm25_mrr_present'])}",
           "", "## Cümleye makale başlığını eklemek (BM25)", "",
           "| Set | R@1 | R@10 | MRR@10 | MRR@10 farkı |", "|---|---:|---:|---:|---:|"]
    for t, v in out["title_context_bm25"].items():
        a, b = v["plain"], v["titled"]
        md.append(f"| {t} | {tr(a['R@1'])} → {tr(b['R@1'])} | {tr(a['R@10'])} → {tr(b['R@10'])} | "
                  f"{tr(a['MRR@10'])} → {tr(b['MRR@10'])} | {tr(v['delta'], 1, True)} ({tr_p(v['p'])}) |")
    v = out["spelling_variants"]
    md += ["", "## Başlığı farklı yazılmış makaleler", "",
           f"Başlığı farklı yazıldığı ya da aynı cümleyi paylaştığı için başka bir kümeyle ilişkili test sorusu: {v['n']} "
           f"(%{tr(100 * v['share'])}). Bunlar çıkarılınca MRR@10 en fazla {tr(v['max_change'])} puan değişir.", "",
           "| Kodlayıcı | Yöntem | Bütün sorular | Bunlar olmadan |", "|---|---|---:|---:|"]
    md += [f"| {k.split('|')[0]} | {k.split('|')[1]} | {tr(r['all'])} | {tr(r['without'])} |" for k, r in v["rows"].items()]
    (RESULTS / "ek_analizler.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
