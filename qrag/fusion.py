"""Skor füzyonu.

Hibrit skor:  S = α·BM25 + β·cos + γ·K
BM25 sınırsız, cos [-1, 1], K [0, 1] aralığında olduğu için her bileşen önce
sorgu başına z-skoruna çevrilir; ağırlıklar doğrulama kümesinde ızgara aramasıyla
seçilir.

RRF (Reciprocal Rank Fusion) parametresiz bir karşılaştırma noktası sağlar.
"""

from __future__ import annotations

import itertools

import numpy as np

from .metrics import evaluate


def znorm(scores: np.ndarray) -> np.ndarray:
    """Satır (sorgu) başına z-skoru."""
    mu = scores.mean(axis=1, keepdims=True)
    sd = scores.std(axis=1, keepdims=True)
    return ((scores - mu) / (sd + 1e-9)).astype(np.float32)


def simplex_grid(n_components: int, step: float = 0.1) -> list[tuple[float, ...]]:
    """Toplamı 1 olan, adımı ``step`` olan negatif olmayan ağırlık vektörleri."""
    units = int(round(1.0 / step))
    grid = []
    for combo in itertools.product(range(units + 1), repeat=n_components):
        if sum(combo) == units:
            grid.append(tuple(c / units for c in combo))
    return grid


def fuse(znormed: list[np.ndarray], weights: tuple[float, ...]) -> np.ndarray:
    out = np.zeros_like(znormed[0])
    for w, comp in zip(weights, znormed):
        if w:
            out += np.float32(w) * comp
    return out


def tune_weights(
    znormed_val: list[np.ndarray],
    gold_val: list[list[int]],
    step: float = 0.1,
    metric: str = "MRR@10",
) -> tuple[tuple[float, ...], float]:
    """Doğrulama setinde en iyi füzyon ağırlıkları (eşitlikte ızgaradaki ilk aday)."""
    best_w, best_v = None, -1.0
    for w in simplex_grid(len(znormed_val), step):
        v = float(evaluate(fuse(znormed_val, w), gold_val)[metric].mean())
        if v > best_v + 1e-12:
            best_w, best_v = w, v
    return best_w, best_v


def rrf(components: list[np.ndarray], k: int = 60) -> np.ndarray:
    """Reciprocal Rank Fusion: Σ 1 / (k + sıra)."""
    out = np.zeros_like(components[0], dtype=np.float64)
    for comp in components:
        order = np.argsort(-comp, axis=1, kind="stable")
        ranks = np.empty_like(order)
        rows = np.arange(comp.shape[0])[:, None]
        ranks[rows, order] = np.arange(1, comp.shape[1] + 1)[None, :]
        out += 1.0 / (k + ranks)
    return out.astype(np.float32)
