"""Yoğun puanlama gecikmesini yüksüz ortamda, tek iş parçacığıyla, tekrarlı ölçer.

Deney koşularındaki gecikme değerleri koşu sırasındaki CPU yüküne bağlıdır; rapordaki karşılaştırma için
bu betiğin çıktısı kullanılır. Kodlama (embedding) süresi hariçtir: test sorguları × tüm belgeler.

Kullanım:  python scripts/latency_bench.py [--dim 256] [--repeats 15]
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qrag.bm25 import BM25  # noqa: E402
from qrag.data import load_named  # noqa: E402
from qrag.encoders import LSAEncoder  # noqa: E402
from qrag.kernels import SCORERS, make_scorer  # noqa: E402


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--dim", type=int, default=256)
    p.add_argument("--repeats", type=int, default=15)
    p.add_argument("--data-dir", default=str(ROOT / "data"))
    args = p.parse_args()
    torch.set_num_threads(1)
    ds = load_named("tquad-s", args.data_dir)
    enc = LSAEncoder(dim=args.dim).fit(ds.doc_texts)
    D = torch.from_numpy(enc.encode(ds.doc_texts))
    Q = torch.from_numpy(enc.encode(ds.queries["test"].texts, "query"))
    out = {"queries": Q.shape[0], "docs": D.shape[0], "dim": args.dim, "threads": 1, "ms_per_query": {}}
    with torch.no_grad():
        for key in SCORERS:
            sc = make_scorer(key, args.dim, seed=0).eval()
            sc.full_scores(Q[:64], D)  # ısınma
            times = []
            for _ in range(args.repeats):
                t = time.perf_counter()
                sc.full_scores(Q, D)
                times.append(time.perf_counter() - t)
            out["ms_per_query"][key] = 1000 * float(np.median(times)) / Q.shape[0]
    bm = BM25(k1=0.9, b=0.4).fit(ds.doc_texts)
    times = []
    for _ in range(max(3, args.repeats // 3)):
        t = time.perf_counter()
        bm.score(ds.queries["test"].texts)
        times.append(time.perf_counter() - t)
    out["bm25_ms_per_query"] = 1000 * float(np.median(times)) / Q.shape[0]
    base = out["ms_per_query"]["cos"]
    out["ratio_to_cos"] = {k: v / base for k, v in out["ms_per_query"].items()}
    (ROOT / "results" / "gecikme.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    lines = ["# Yoğun puanlama gecikmesi (yüksüz ölçüm)", "",
             f"TQuAD-S test: {out['queries']} sorgu × {out['docs']} belge, d = {args.dim}, 1 iş parçacığı, "
             f"{args.repeats} tekrarın medyanı; kodlama hariç.", "",
             "| Puanlayıcı | ms/sorgu | cos'a göre |", "|---|---:|---:|"]
    for k, v in out["ms_per_query"].items():
        lines.append(f"| {k} | {v:.4f} | {out['ratio_to_cos'][k]:.2f}× |")
    lines += ["", f"BM25 (sorgu başına, tüm koleksiyon): {out['bm25_ms_per_query']:.3f} ms"]
    (ROOT / "results" / "gecikme.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
