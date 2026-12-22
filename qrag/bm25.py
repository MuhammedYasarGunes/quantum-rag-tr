"""Seyrek erişim: BM25 (Lucene idf varyantı), scipy seyrek matrisleriyle."""

from __future__ import annotations

from collections import Counter

import numpy as np
import scipy.sparse as sp

from .text import tokenize


class BM25:
    """Okapi BM25.

    skor(q, d) = Σ_t  idf(t) · tf(t,d)·(k1+1) / (tf(t,d) + k1·(1 − b + b·|d|/avgdl))
    idf(t)     = ln(1 + (N − df + 0.5) / (df + 0.5))
    """

    def __init__(self, k1: float = 1.2, b: float = 0.75, stem: str = "f5"):
        self.k1, self.b, self.stem = k1, b, stem
        self.vocab: dict[str, int] = {}
        self.W: sp.csr_matrix | None = None

    def fit(self, texts: list[str]) -> "BM25":
        rows, cols, vals = [], [], []
        for i, text in enumerate(texts):
            for term, count in Counter(tokenize(text, stem=self.stem)).items():
                j = self.vocab.setdefault(term, len(self.vocab))
                rows.append(i)
                cols.append(j)
                vals.append(count)
        n_docs, n_terms = len(texts), len(self.vocab)
        tf = sp.coo_matrix((vals, (rows, cols)), shape=(n_docs, n_terms), dtype=np.float64)
        doc_len = np.asarray(tf.sum(axis=1)).ravel()
        avgdl = max(doc_len.mean(), 1e-9)
        df = np.bincount(tf.col, minlength=n_terms)
        self.idf = np.log1p((n_docs - df + 0.5) / (df + 0.5))
        denom = tf.data + self.k1 * (1.0 - self.b + self.b * doc_len[tf.row] / avgdl)
        weights = self.idf[tf.col] * tf.data * (self.k1 + 1.0) / denom
        self.W = sp.csr_matrix((weights, (tf.row, tf.col)), shape=tf.shape)
        return self

    def _query_matrix(self, texts: list[str]) -> sp.csr_matrix:
        rows, cols, vals = [], [], []
        for i, text in enumerate(texts):
            for term, count in Counter(tokenize(text, stem=self.stem)).items():
                j = self.vocab.get(term)
                if j is not None:
                    rows.append(i)
                    cols.append(j)
                    vals.append(count)
        return sp.csr_matrix((vals, (rows, cols)), shape=(len(texts), len(self.vocab)), dtype=np.float64)

    def score(self, texts: list[str], chunk: int = 1024) -> np.ndarray:
        """(sorgu sayısı × belge sayısı) skor matrisi (bellek için parça parça hesaplanır)."""
        if self.W is None:
            raise RuntimeError("Önce fit() çağrılmalı.")
        out = np.empty((len(texts), self.W.shape[0]), dtype=np.float32)
        WT = self.W.T.tocsc()
        for i in range(0, len(texts), chunk):
            out[i:i + chunk] = (self._query_matrix(texts[i:i + chunk]) @ WT).toarray()
        return out
