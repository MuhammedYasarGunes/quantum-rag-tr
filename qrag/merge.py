"""Aynı rejimin farklı süreçlerde (ya da oturumlarda) koşulan parçalarını birleştirir.

Örnek: yöntemleri iki sürece bölüp sonra birleştirmek
    python -m qrag.run --encoder subword --methods cos phase wcos qphase --out results/sub_a
    python -m qrag.run --encoder subword --methods phase0 signed multiphase --out results/sub_b
    python -m qrag.merge results/sub_a results/sub_b --out results/subword
"""

from __future__ import annotations

import argparse
import pickle
from pathlib import Path

from .run import write_outputs


def merge_states(states: list[dict]) -> dict:
    base = states[0]
    for st in states[1:]:
        if st["targets"] != base["targets"] or st["args"]["encoder"] != base["args"]["encoder"]:
            raise ValueError("Birleştirilen koşular aynı kodlayıcı ve hedef setlerine sahip olmalı.")
    merged = {**base, "pq": {}, "weights": {}, "training": {}, "chosen": {}, "phases": {}, "latency": {}}
    for st in states:
        for row, seeds in st["pq"].items():
            merged["pq"].setdefault(row, {}).update(seeds)
        for row, w in st["weights"].items():
            merged["weights"].setdefault(row, {}).update(w)
        for key in ("training", "chosen", "phases", "latency"):
            merged[key].update(st[key])
    merged["args"] = {**base["args"], "methods": sorted({m for st in states for m in st["args"]["methods"]}),
                      "merged_from": [str(st.get("_path", "")) for st in states]}
    merged["seconds"] = sum(st["seconds"] for st in states)
    return merged


def main(argv=None) -> None:
    p = argparse.ArgumentParser()
    p.add_argument("runs", nargs="+")
    p.add_argument("--out", required=True)
    p.add_argument("--resamples", type=int, default=10000)
    args = p.parse_args(argv)
    states = []
    for r in args.runs:
        with open(Path(r) / "state.pkl", "rb") as f:
            st = pickle.load(f)
        st["_path"] = r
        states.append(st)
    merged = merge_states(states)
    merged.pop("_path", None)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "state.pkl", "wb") as f:
        pickle.dump(merged, f)
    write_outputs(out, merged, args.resamples)
    print(f"Birleştirildi → {out}")


if __name__ == "__main__":
    main()
