"""Web arayüzünün (demo/) veri dosyalarını üretir.

Arayüz bütün hesabı tarayıcıda yapar; bu betik ona gerekenleri hazırlar:
    docs.json      TQuAD-S'in cümleleri
    test.json      test soruları ve doğru cümlenin sırası: [{"q": ..., "g": ...}]
    model.json     LSA sözlüğü, IDF değerleri, eğitilmiş fazlar, BM25 ayarları ve füzyon ağırlıkları
    comp.b64.txt   LSA izdüşüm matrisi (terim × 256), float16, base64

Kullanım:  python scripts/build_demo.py            (önce results/lsa bulunmalı)
           python -m http.server 8000 --directory demo   →   http://localhost:8000
"""

from __future__ import annotations

import base64
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qrag.data import load_named  # noqa: E402
from qrag.encoders import LSAEncoder  # noqa: E402
from qrag.text import STOPWORDS  # noqa: E402

DIM, K1, B = 256, 0.9, 0.4


def dump(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def main() -> None:
    out = ROOT / "demo"
    out.mkdir(exist_ok=True)
    tq, xq = load_named("tquad-s", ROOT / "data"), load_named("xquad-r", ROOT / "data")
    enc = LSAEncoder(dim=DIM).fit(tq.doc_texts + xq.doc_texts)  # deneylerdekiyle aynı kurulum

    run = json.loads((ROOT / "results" / "lsa" / "run_info.json").read_text(encoding="utf-8"))
    theta = np.load(ROOT / "results" / "lsa" / "phases.npz")["phase/0|theta"]
    weights = run["fusion_weights"]
    terms = [t for t, _ in sorted(enc.vectorizer.vocabulary_.items(), key=lambda kv: kv[1])]

    dump(out / "docs.json", tq.doc_texts)
    test = tq.queries["test"]
    dump(out / "test.json", [{"q": q, "g": int(g[0])} for q, g in zip(test.texts, test.gold)])
    dump(out / "model.json", {
        "vocab": terms, "idf": [float(f"{x:.8g}") for x in enc.vectorizer.idf_],
        "theta": [float(f"{x:.8g}") for x in theta], "dim": DIM, "k1": K1, "b": B,
        "w_hyb": weights["hyb_cos"]["0"], "w_hybK": weights["hyb_phase"]["0"], "stop": sorted(STOPWORDS),
    })
    comp = enc.svd.components_.T.astype("<f2")  # terim öncelikli: vocab × dim
    (out / "comp.b64.txt").write_text(base64.b64encode(comp.tobytes()).decode("ascii"), encoding="ascii")
    print(f"{len(tq.doc_texts)} cümle, {len(test.texts)} test sorusu, {len(terms)} terim → {out}")


if __name__ == "__main__":
    main()
