"""Erişim metrikleri ve eşleştirilmiş anlamlılık testi.

Bağlar (eşit skorlar) karamsar biçimde çözülür: altın belgeyle aynı skoru alan
ilgisiz belgeler altın belgenin ÖNÜNE yazılır. Böylece tüm belgelere aynı skoru
veren bir yöntem yapay olarak iyi görünmez.
"""

from __future__ import annotations

import numpy as np

KS = (1, 5, 10, 100)
METRICS = ("R@1", "R@5", "R@10", "R@100", "MRR@10", "nDCG@10")


def gold_ranks(scores: np.ndarray, gold: list[list[int]]) -> list[np.ndarray]:
    """Her sorgu için altın belgelerin 1'den başlayan sıraları."""
    if scores.shape[0] != len(gold):
        raise ValueError("Skor satırı sayısı ile sorgu sayısı uyuşmuyor.")
    ranks = []
    for q, g in enumerate(gold):
        s = scores[q]
        g = np.asarray(g, dtype=np.int64)
        sg = s[g]
        greater = (s[None, :] > sg[:, None]).sum(axis=1)
        others = np.ones(s.shape[0], dtype=bool)
        others[g] = False
        ties = (s[None, others] == sg[:, None]).sum(axis=1)
        ranks.append(np.sort(1 + greater + ties))
    return ranks


def per_query(ranks: list[np.ndarray]) -> dict[str, np.ndarray]:
    """Sorgu başına metrikler (0–1 arası)."""
    out: dict[str, list[float]] = {m: [] for m in METRICS}
    for r in ranks:
        n_rel = len(r)
        for k in KS:
            out[f"R@{k}"].append(float((r <= k).sum()) / n_rel)
        out["MRR@10"].append(1.0 / r[0] if r[0] <= 10 else 0.0)
        top = r[r <= 10]
        dcg = float((1.0 / np.log2(top + 1)).sum())
        idcg = float((1.0 / np.log2(np.arange(1, min(n_rel, 10) + 1) + 1)).sum())
        out["nDCG@10"].append(dcg / idcg)
    return {m: np.asarray(v) for m, v in out.items()}


def evaluate(scores: np.ndarray, gold: list[list[int]]) -> dict[str, np.ndarray]:
    """Skor matrisinden sorgu başına metrikler."""
    return per_query(gold_ranks(scores, gold))


def summarize(pq: dict[str, np.ndarray]) -> dict[str, float]:
    """Sorgu başına metriklerin ortalaması, yüzde (×100) olarak."""
    return {m: 100.0 * float(v.mean()) for m, v in pq.items()}


def paired_test(a: np.ndarray, b: np.ndarray, n_resamples: int = 10000, seed: int = 0) -> dict[str, float]:
    """a − b farkı için eşleştirilmiş test (aynı sorgular).

    - Fark ortalaması ve %95 bootstrap güven aralığı (sorgular yeniden örneklenir)
    - İşaret-çevirme permütasyon testi ile iki yönlü p değeri
    """
    d = np.asarray(a, dtype=np.float64) - np.asarray(b, dtype=np.float64)
    n = len(d)
    rng = np.random.default_rng(seed)
    obs = d.mean()
    boots = np.empty(n_resamples)
    perms = np.empty(n_resamples)
    chunk = 1000
    for start in range(0, n_resamples, chunk):
        m = min(chunk, n_resamples - start)
        boots[start:start + m] = d[rng.integers(0, n, size=(m, n))].mean(axis=1)
        perms[start:start + m] = (d * rng.choice((-1.0, 1.0), size=(m, n))).mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    p = (np.sum(np.abs(perms) >= abs(obs) - 1e-12) + 1) / (n_resamples + 1)
    return {"delta": 100.0 * obs, "ci_low": 100.0 * lo, "ci_high": 100.0 * hi, "p": float(p)}
