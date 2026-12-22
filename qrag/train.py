"""Marj tabanlı sıralama kaybıyla eğitim.

    L = max(0, m − s(q, d⁺) + s(q, d⁻)),  m = 0.2

Negatifler:
    * zor negatifler: eğitim belgeleri içinde BM25'in en üst sıralarından (altın hariç)
    * rastgele negatifler: eğitim belgelerinden
    * batch içi negatifler: aynı batch'teki diğer soruların altın belgeleri

Eğitim yalnızca eğitim bölmesinin soru ve belgelerini görür. Erken durdurma,
doğrulama bölmesinde (tam koleksiyon üzerinde) yoğun skorun MRR@10 değerine göre yapılır.
"""

from __future__ import annotations

import copy
import time
from dataclasses import asdict, dataclass
from typing import Callable

import numpy as np
import torch
import torch.nn.functional as F

from .data import QuerySet
from .kernels import Scorer


@dataclass
class TrainConfig:
    epochs: int = 20
    batch_size: int = 64
    lr: float = 0.01          # puanlayıcı parametreleri (θ, w, MLP) — Adam
    enc_lr: float = 0.01      # eğitilebilir kodlayıcı — SparseAdam
    margin: float = 0.2
    n_hard: int = 4
    n_rand: int = 3
    hard_pool: int = 30
    in_batch: bool = True
    patience: int = 3
    seed: int = 0

    def as_dict(self) -> dict:
        return asdict(self)


def hard_negative_pool(bm25_scores: np.ndarray, gold: list[list[int]], doc_ids: np.ndarray, pool: int) -> np.ndarray:
    """Her eğitim sorusu için BM25'e göre en yüksek ``pool`` ilgisiz belge (global indeks).

    Args:
        bm25_scores: (soru × eğitim belgesi) skorları; sütunlar ``doc_ids`` sırasında.
        gold: global altın belge indeksleri.
        doc_ids: sütunların global belge indeksleri.
    """
    order = np.concatenate([np.argsort(-bm25_scores[i:i + 512], axis=1, kind="stable")[:, : pool + 8]
                            for i in range(0, len(gold), 512)]) if len(gold) else np.empty((0, 0), np.int64)
    out = np.full((len(gold), pool), -1, dtype=np.int64)
    for q, g in enumerate(gold):
        cand = [d for d in doc_ids[order[q]] if d not in set(g)][:pool]
        out[q, : len(cand)] = cand
    return out


def _sample_negatives(rng: np.random.Generator, batch: np.ndarray, pool: np.ndarray, gold_sets: list[set],
                      train_docs: np.ndarray, n_hard: int, n_rand: int) -> np.ndarray:
    rows = []
    for q in batch:
        valid = pool[q][pool[q] >= 0]
        hard = rng.choice(valid, size=n_hard, replace=len(valid) < n_hard) if len(valid) else np.empty(0, np.int64)
        rand = []
        while len(rand) < n_rand + (n_hard - len(hard)):
            d = int(train_docs[rng.integers(len(train_docs))])
            if d not in gold_sets[q]:
                rand.append(d)
        rows.append(np.concatenate([hard, np.asarray(rand, dtype=np.int64)]))
    return np.stack(rows)


def train_scorer(
    scorer: Scorer,
    space,
    train_qs: QuerySet,
    train_docs: np.ndarray,
    pool: np.ndarray,
    val_metric: Callable[[], float],
    cfg: TrainConfig,
    log: Callable[[str], None] = print,
) -> dict:
    """Puanlayıcıyı (ve eğitilebilirse kodlayıcıyı) eğitir; en iyi duruma geri döner."""
    torch.manual_seed(cfg.seed)
    rng = np.random.default_rng(cfg.seed)
    dense_params = [p for p in scorer.parameters() if p.requires_grad]
    opt = torch.optim.Adam(dense_params, lr=cfg.lr) if dense_params else None
    opt_enc = torch.optim.SparseAdam(list(space.encoder.parameters()), lr=cfg.enc_lr) if space.trainable else None
    if opt is None and opt_enc is None:
        return {"trained": False, "best_val": val_metric(), "history": [], "seconds": 0.0}

    gold_first = np.array([g[0] for g in train_qs.gold], dtype=np.int64)
    gold_sets = [set(g) for g in train_qs.gold]
    n = len(train_qs)

    def snapshot():
        state = {"scorer": copy.deepcopy(scorer.state_dict())}
        if space.trainable:
            state["encoder"] = copy.deepcopy(space.encoder.state_dict())
        return state

    best_val, best_state, best_epoch, bad = val_metric(), snapshot(), 0, 0
    history = [{"epoch": 0, "loss": None, "val": best_val}]
    t0 = time.time()
    for epoch in range(1, cfg.epochs + 1):
        scorer.train()
        space.train(True)
        perm = rng.permutation(n)
        losses = []
        for b0 in range(0, n, cfg.batch_size):
            batch = perm[b0:b0 + cfg.batch_size]
            negs = _sample_negatives(rng, batch, pool, gold_sets, train_docs, cfg.n_hard, cfg.n_rand)
            cand = np.concatenate([gold_first[batch][:, None], negs], axis=1)
            x = space.queries("train", batch)
            docs = space.docs(cand)
            s = scorer.pair_scores(x, docs)
            loss = F.relu(cfg.margin - s[:, :1] + s[:, 1:]).mean()
            if cfg.in_batch and len(batch) > 1:
                sib = scorer.full_scores(x, docs[:, 0, :])
                g = gold_first[batch]
                mask = torch.from_numpy(g[:, None] != g[None, :])
                loss = loss + F.relu(cfg.margin - sib.diagonal().unsqueeze(1) + sib)[mask].mean()
            if opt:
                opt.zero_grad()
            if opt_enc:
                opt_enc.zero_grad()
            loss.backward()
            if opt:
                opt.step()
            if opt_enc:
                opt_enc.step()
            losses.append(float(loss.detach()))
        scorer.eval()
        space.train(False)
        val = val_metric()
        history.append({"epoch": epoch, "loss": float(np.mean(losses)), "val": val})
        if val > best_val + 1e-6:
            best_val, best_state, best_epoch, bad = val, snapshot(), epoch, 0
        else:
            bad += 1
        log(f"    epoch {epoch:2d}  loss={np.mean(losses):.4f}  val MRR@10={100 * val:.2f}"
            + ("  *" if best_epoch == epoch else ""))
        if bad >= cfg.patience:
            break
    scorer.load_state_dict(best_state["scorer"])
    if space.trainable:
        space.encoder.load_state_dict(best_state["encoder"])
    scorer.eval()
    space.train(False)
    return {"trained": True, "best_val": best_val, "best_epoch": best_epoch, "history": history,
            "seconds": time.time() - t0}
