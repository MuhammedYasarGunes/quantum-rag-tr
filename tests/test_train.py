"""Eğitim döngüsü: küçük sentetik problemle uçtan uca kontrol."""

import numpy as np
import torch

from qrag.data import QuerySet
from qrag.encoders import FrozenSpace
from qrag.kernels import make_scorer
from qrag.metrics import evaluate
from qrag.train import TrainConfig, hard_negative_pool, train_scorer


def _toy(seed=0, n_docs=60, d=8):
    """Sorgular kendi belgelerinin gürültülü kopyası; 0. boyut yanıltıcı (ters işaretli)."""
    rng = np.random.default_rng(seed)
    docs = rng.normal(size=(n_docs, d))
    docs /= np.linalg.norm(docs, axis=1, keepdims=True)
    gold = rng.integers(0, n_docs, 200)
    q = docs[gold] + 0.6 * rng.normal(size=(200, d))
    q[:, 0] = -3 * docs[gold, 0]
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    return docs.astype(np.float32), q.astype(np.float32), gold


def test_training_improves_weighted_cosine_and_restores_best_state():
    docs, q, gold = _toy()
    qs = QuerySet([str(i) for i in range(150)], [""] * 150, [[int(g)] for g in gold[:150]])
    val_gold = [[int(g)] for g in gold[150:]]
    space = FrozenSpace(docs, {"train": q[:150], "val": q[150:]})
    train_docs = np.arange(len(docs))
    pool = hard_negative_pool(q[:150] @ docs.T, qs.gold, train_docs, 10)
    sc = make_scorer("wcos", docs.shape[1])

    def val():
        with torch.no_grad():
            s = sc.full_scores(space.all_queries("val"), space.all_docs()).numpy()
        return float(evaluate(s, val_gold)["MRR@10"].mean())

    before = val()
    res = train_scorer(sc, space, qs, train_docs, pool, val, TrainConfig(epochs=15, lr=0.05, patience=15),
                       log=lambda m: None)
    assert res["best_val"] > before
    assert abs(val() - res["best_val"]) < 1e-9          # en iyi duruma geri dönüldü
    assert sc.weights()[0] < 1.0                        # yanıltıcı boyutun ağırlığı azaldı


def test_zero_initialised_phases_never_move_during_training():
    docs, q, gold = _toy(1)
    qs = QuerySet([str(i) for i in range(150)], [""] * 150, [[int(g)] for g in gold[:150]])
    space = FrozenSpace(docs, {"train": q[:150], "val": q[150:]})
    train_docs = np.arange(len(docs))
    pool = hard_negative_pool(q[:150] @ docs.T, qs.gold, train_docs, 10)
    sc = make_scorer("phase", docs.shape[1], init="zero")
    train_scorer(sc, space, qs, train_docs, pool, lambda: 0.0, TrainConfig(epochs=3, lr=0.1, patience=5),
                 log=lambda m: None)
    assert torch.count_nonzero(sc.theta).item() == 0
