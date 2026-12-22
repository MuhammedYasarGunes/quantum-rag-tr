"""Metrikler ve füzyon: elle hesaplanmış örneklerle doğrulama."""

import math

import numpy as np

from qrag.fusion import fuse, rrf, simplex_grid, tune_weights, znorm
from qrag.metrics import evaluate, gold_ranks, paired_test, summarize


def test_single_gold_rank_and_metrics():
    pq = evaluate(np.array([[0.9, 0.5, 0.7]]), [[2]])
    assert pq["R@1"][0] == 0 and pq["R@5"][0] == 1
    assert pq["MRR@10"][0] == 0.5
    assert math.isclose(pq["nDCG@10"][0], 1 / math.log2(3))


def test_ties_are_broken_pessimistically():
    ranks = gold_ranks(np.zeros((1, 5)), [[0]])
    assert ranks[0].tolist() == [5]


def test_multiple_gold_documents():
    pq = evaluate(np.array([[0.9, 0.8, 0.1, 0.7]]), [[1, 2]])
    assert pq["R@1"][0] == 0 and pq["R@5"][0] == 1
    assert pq["MRR@10"][0] == 0.5
    dcg = 1 / math.log2(3) + 1 / math.log2(5)
    idcg = 1 + 1 / math.log2(3)
    assert math.isclose(pq["nDCG@10"][0], dcg / idcg)


def test_mrr_at_10_is_zero_beyond_rank_10():
    s = np.arange(20, 0, -1, dtype=float)[None]  # belge 0 en yüksek
    assert evaluate(s, [[11]])["MRR@10"][0] == 0.0


def test_summarize_returns_percentages():
    assert summarize({"R@1": np.array([1.0, 0.0])})["R@1"] == 50.0


def test_paired_test_identical_and_different():
    a = np.random.default_rng(0).random(300)
    same = paired_test(a, a, n_resamples=2000)
    assert same["delta"] == 0 and same["p"] == 1.0
    diff = paired_test(a + 0.2, a, n_resamples=2000)
    assert diff["p"] < 0.001 and diff["ci_low"] > 0


def test_simplex_grid():
    grid = simplex_grid(3, 0.5)
    assert len(grid) == 6 and all(math.isclose(sum(w), 1) for w in grid)
    assert len(simplex_grid(3, 0.1)) == 66


def test_znorm_rows():
    z = znorm(np.random.default_rng(0).random((4, 50)) * 30)
    assert np.allclose(z.mean(1), 0, atol=1e-5) and np.allclose(z.std(1), 1, atol=1e-3)


def test_rrf_hand_example():
    a = np.array([[3.0, 2.0, 1.0]])
    b = np.array([[1.0, 3.0, 2.0]])
    r = rrf([a, b], k=60)
    expected = [1 / 61 + 1 / 63, 1 / 62 + 1 / 61, 1 / 63 + 1 / 62]
    assert np.allclose(r[0], expected)


def test_tune_weights_finds_the_informative_component():
    rng = np.random.default_rng(0)
    n, d = 40, 30
    gold = [[int(g)] for g in rng.integers(0, d, n)]
    good = rng.random((n, d))
    for q, (g,) in enumerate(gold):
        good[q, g] += 2.0
    noise = rng.random((n, d))
    w, v = tune_weights([znorm(noise), znorm(good)], gold, step=0.1)
    assert w[1] > w[0] and v == 1.0
    assert np.allclose(fuse([znorm(noise), znorm(good)], (0.0, 1.0)), znorm(good))
