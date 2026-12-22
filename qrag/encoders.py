"""Yoğun kodlayıcılar ve "gömme uzayı" (embedding space) sarmalayıcıları.

Üç rejim:
    lsa       TF-IDF + kesik SVD (LSA). Az veriyle, denetimsiz kurulan ZAYIF bir
              gömme uzayı; düşük kaynaklı dil senaryosunu taklit eder. Dondurulmuş.
    subword   Hash'lenmiş karakter n-gram torbası (fastText benzeri). SIFIRDAN
              ve puanlayıcıyla BİRLİKTE eğitilir; kodlayıcı ile fazlar aynı kayıptan öğrenir.
    st:<ad>   sentence-transformers modeli (ör. intfloat/multilingual-e5-base).
              GÜÇLÜ, önceden eğitilmiş uzay; dondurulmuş. İnternet/GPU gerekir (Colab).
"""

from __future__ import annotations

import hashlib
import zlib
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from .text import tokenize


def l2_normalize(x: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(x, axis=1, keepdims=True)
    return (x / np.maximum(norm, 1e-12)).astype(np.float32)


# ---------------------------------------------------------------------------
# LSA
# ---------------------------------------------------------------------------

class LSAEncoder:
    """TF-IDF (F5 kökleri) + TruncatedSVD; çıktı L2-normalize edilir."""

    def __init__(self, dim: int = 256, stem: str = "f5", min_df: int = 2, seed: int = 0):
        self.dim, self.stem, self.min_df, self.seed = dim, stem, min_df, seed

    def _analyze(self, text: str) -> list[str]:
        return tokenize(text, stem=self.stem)

    def fit(self, texts: list[str]) -> "LSAEncoder":
        from sklearn.decomposition import TruncatedSVD
        from sklearn.feature_extraction.text import TfidfVectorizer

        self.vectorizer = TfidfVectorizer(analyzer=self._analyze, min_df=self.min_df, sublinear_tf=True)
        tfidf = self.vectorizer.fit_transform(texts)
        self.svd = TruncatedSVD(n_components=self.dim, random_state=self.seed, n_iter=10)
        self.svd.fit(tfidf)
        return self

    def encode(self, texts: list[str], kind: str = "doc") -> np.ndarray:
        return l2_normalize(self.svd.transform(self.vectorizer.transform(texts)))


# ---------------------------------------------------------------------------
# Hash'li alt-kelime kodlayıcı (sıfırdan eğitilir)
# ---------------------------------------------------------------------------

def featurize(text: str, n_buckets: int, n_min: int = 3, n_max: int = 5, max_words: int = 128) -> list[int]:
    """Kelime + karakter n-gram kimliklerini (deterministik crc32 hash) üretir."""
    ids = []
    for w in tokenize(text, stem="none", remove_stopwords=False)[:max_words]:
        ids.append(zlib.crc32(("w:" + w).encode("utf-8")) % n_buckets)
        ww = f"<{w}>"
        for n in range(n_min, n_max + 1):
            for i in range(len(ww) - n + 1):
                ids.append(zlib.crc32(ww[i:i + n].encode("utf-8")) % n_buckets)
    return ids or [0]


class HashedSubwordEncoder(nn.Module):
    """EmbeddingBag (ortalama) + L2 normalizasyonu. Sorgu ve belge aynı kuleyi paylaşır."""

    def __init__(self, n_buckets: int = 2 ** 18, dim: int = 256, seed: int = 0):
        super().__init__()
        self.n_buckets, self.dim = n_buckets, dim
        self.emb = nn.EmbeddingBag(n_buckets, dim, mode="mean", sparse=True)
        g = torch.Generator().manual_seed(20_000 + seed)
        with torch.no_grad():
            self.emb.weight.copy_(torch.randn(n_buckets, dim, generator=g) * 0.1)

    def forward(self, batch: list[list[int]]) -> torch.Tensor:
        lengths = torch.tensor([len(b) for b in batch])
        flat = torch.tensor([i for b in batch for i in b], dtype=torch.long)
        offsets = torch.cat([torch.zeros(1, dtype=torch.long), lengths.cumsum(0)[:-1]])
        return F.normalize(self.emb(flat, offsets), dim=-1)


# ---------------------------------------------------------------------------
# sentence-transformers (Colab)
# ---------------------------------------------------------------------------

class SentenceTransformerEncoder:
    """Önceden eğitilmiş çok dilli model. e5 ailesi için önekler otomatik eklenir."""

    def __init__(self, model_name: str = "intfloat/multilingual-e5-base", batch_size: int = 64,
                 cache_dir: str | Path = "cache", device: str | None = None):
        from sentence_transformers import SentenceTransformer

        self.model_name = model_name
        self.model = SentenceTransformer(model_name, device=device)
        self.batch_size = batch_size
        self.cache_dir = Path(cache_dir)
        e5 = "e5" in model_name.lower()
        self.prefix = {"query": "query: " if e5 else "", "doc": "passage: " if e5 else ""}

    def encode(self, texts: list[str], kind: str = "doc") -> np.ndarray:
        key = hashlib.sha1(("\n".join(texts) + self.model_name + kind).encode("utf-8")).hexdigest()[:16]
        path = self.cache_dir / f"{self.model_name.replace('/', '_')}_{kind}_{key}.npy"
        if path.exists():
            return np.load(path)
        emb = self.model.encode([self.prefix[kind] + t for t in texts], batch_size=self.batch_size,
                                normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=True)
        emb = l2_normalize(np.asarray(emb, dtype=np.float32))
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        np.save(path, emb)
        return emb


# ---------------------------------------------------------------------------
# Gömme uzayları: eğitim döngüsünün gördüğü arayüz
# ---------------------------------------------------------------------------

class FrozenSpace:
    """Önceden hesaplanmış (dondurulmuş) vektörler."""

    trainable = False

    def __init__(self, doc_vecs: np.ndarray, query_vecs: dict[str, np.ndarray]):
        self.D = torch.from_numpy(np.ascontiguousarray(doc_vecs, dtype=np.float32))
        self.Q = {k: torch.from_numpy(np.ascontiguousarray(v, dtype=np.float32)) for k, v in query_vecs.items()}
        self.dim = self.D.shape[1]

    def docs(self, idx) -> torch.Tensor:
        return self.D[torch.as_tensor(np.asarray(idx), dtype=torch.long)]

    def queries(self, split: str, idx) -> torch.Tensor:
        return self.Q[split][torch.as_tensor(np.asarray(idx), dtype=torch.long)]

    def all_docs(self) -> torch.Tensor:
        return self.D

    def all_queries(self, split: str) -> torch.Tensor:
        return self.Q[split]

    def train(self, mode: bool = True) -> None:  # arayüz uyumu
        pass


class PackedFeatures:
    """Değişken uzunluklu kimlik listelerini tek tensörde tutar; toplu seçim vektörel yapılır."""

    def __init__(self, feats: list[list[int]]):
        self.lens = torch.tensor([len(f) for f in feats], dtype=torch.long)
        self.starts = torch.cat([torch.zeros(1, dtype=torch.long), self.lens.cumsum(0)[:-1]])
        self.flat = torch.tensor([i for f in feats for i in f], dtype=torch.long)

    def __len__(self) -> int:
        return len(self.lens)

    def gather(self, idx: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        lens = self.lens[idx]
        offsets = torch.cat([torch.zeros(1, dtype=torch.long), lens.cumsum(0)[:-1]])
        pos = torch.arange(int(lens.sum())) - torch.repeat_interleave(offsets, lens) \
            + torch.repeat_interleave(self.starts[idx], lens)
        return self.flat[pos], offsets


class TrainableSpace:
    """Eğitilebilir kodlayıcıyla anlık hesaplanan vektörler."""

    trainable = True

    def __init__(self, encoder: HashedSubwordEncoder, doc_feats: PackedFeatures,
                 query_feats: dict[str, PackedFeatures]):
        self.encoder = encoder
        self.doc_feats = doc_feats
        self.query_feats = query_feats
        self.dim = encoder.dim

    def _encode(self, packed: PackedFeatures, idx) -> torch.Tensor:
        flat, offsets = packed.gather(torch.as_tensor(np.asarray(idx).ravel(), dtype=torch.long))
        return F.normalize(self.encoder.emb(flat, offsets), dim=-1)

    def docs(self, idx) -> torch.Tensor:
        idx = np.asarray(idx)
        return self._encode(self.doc_feats, idx).view(*idx.shape, -1)

    def queries(self, split: str, idx) -> torch.Tensor:
        return self._encode(self.query_feats[split], idx)

    @torch.no_grad()
    def _encode_all(self, packed: PackedFeatures, chunk: int = 4096) -> torch.Tensor:
        n = len(packed)
        return torch.cat([self._encode(packed, np.arange(i, min(i + chunk, n))) for i in range(0, n, chunk)])

    def all_docs(self) -> torch.Tensor:
        return self._encode_all(self.doc_feats)

    def all_queries(self, split: str) -> torch.Tensor:
        return self._encode_all(self.query_feats[split])

    def train(self, mode: bool = True) -> None:
        self.encoder.train(mode)
