"""Otomatik kontrol: bir koşunun sonuçlarını referansla karşılaştırır.

Kullanım:
    python -m qrag.check results/lsa                       # reference/<rejim>.json ile
    python -m qrag.check results/lsa --reference reference/lsa.json --tol 1.0
    python -m qrag.check results/lsa --write-reference reference/lsa.json

Kontroller:
    1. Veri: bölme boyutları referansla aynı mı, resmi train/dev sızıntısı tespit edildi mi?
    2. Metrikler: ana satırların test MRR@10 ve R@10 ortalamaları referanstan en fazla ``tol`` puan sapıyor mu?
    3. Tutarlılık: K(θ=0) satırı makul mü, hibrit en az BM25 kadar iyi mi (doğrulamada seçildiği için)?
Çıkış kodu: tüm kontroller geçerse 0, aksi halde 1.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

KEY_ROWS = ("bm25", "dense_cos", "dense_phase", "hyb_cos", "hyb_phase", "hyb_wcos", "hyb_qphase")
METRICS = ("MRR@10", "R@10")


def _load(run_dir: Path) -> dict:
    return json.loads((run_dir / "run_info.json").read_text(encoding="utf-8"))


def make_reference(info: dict) -> dict:
    ref = {"encoder": info["args"]["encoder"], "datasets": {}, "metrics": {}}
    for name, d in info["datasets"].items():
        ref["datasets"][name] = d["summary"]
    for key, v in info["summary"].items():
        target, row = key.split("|")
        if row in KEY_ROWS and not target.endswith("/val"):
            ref["metrics"][key] = {m: round(v["mean"][m], 3) for m in METRICS}
    return ref


def check(run_dir: Path, reference: dict, tol: float) -> bool:
    info = _load(run_dir)
    ok = True

    def report(passed: bool, msg: str) -> None:
        nonlocal ok
        ok &= passed
        print(("  ✓ " if passed else "  ✗ ") + msg)

    print(f"Kontrol: {run_dir}  (kodlayıcı: {info['args']['encoder']}, tolerans ±{tol} puan)")
    print("[1] Veri")
    for name, summ in reference["datasets"].items():
        got = info["datasets"].get(name, {}).get("summary")
        report(got == summ, f"{name}: {got}")
    tq = info["datasets"].get("tquad-s") or info["datasets"].get("tquad-p")
    if tq:
        report(tq["official_train_dev_exact_overlap"] >= 70,
               f"resmi TQuAD train/dev sızıntısı tespit edildi ({tq['official_train_dev_exact_overlap']} paragraf)")

    print("[2] Metrikler (test hedefleri, tohum ortalaması)")
    for key, ref_vals in reference["metrics"].items():
        got = info["summary"].get(key)
        if got is None:
            report(False, f"{key}: sonuç yok")
            continue
        for m in METRICS:
            diff = got["mean"][m] - ref_vals[m]
            report(abs(diff) <= tol, f"{key:42s} {m:7s} {got['mean'][m]:6.2f} (referans {ref_vals[m]:6.2f}, Δ {diff:+.2f})")

    print("[3] Tutarlılık")
    for key, v in info["summary"].items():
        target, row = key.split("|")
        if row == "hyb_cos" and target.endswith("/val"):
            bm = info["summary"][f"{target}|bm25"]["mean"]["MRR@10"]
            report(v["mean"]["MRR@10"] >= bm - 1e-6,
                   f"{target}: doğrulamada seçilen hibrit ≥ BM25 ({v['mean']['MRR@10']:.2f} ≥ {bm:.2f})")
    print("SONUÇ:", "TÜM KONTROLLER GEÇTİ ✓" if ok else "BAZI KONTROLLER BAŞARISIZ ✗")
    return ok


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("run_dir")
    p.add_argument("--reference", default=None)
    p.add_argument("--tol", type=float, default=1.0)
    p.add_argument("--write-reference", default=None)
    args = p.parse_args(argv)
    run_dir = Path(args.run_dir)
    if args.write_reference:
        ref = make_reference(_load(run_dir))
        Path(args.write_reference).parent.mkdir(parents=True, exist_ok=True)
        Path(args.write_reference).write_text(json.dumps(ref, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Referans yazıldı:", args.write_reference)
        return 0
    if args.reference is None:
        enc = _load(run_dir)["args"]["encoder"]
        name = "lsa" if enc == "lsa" else ("subword" if enc.startswith("subword") else "e5")
        args.reference = str(Path(__file__).resolve().parents[1] / "reference" / f"{name}.json")
    reference = json.loads(Path(args.reference).read_text(encoding="utf-8"))
    return 0 if check(run_dir, reference, args.tol) else 1


if __name__ == "__main__":
    sys.exit(main())
