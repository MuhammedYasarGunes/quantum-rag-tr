"""Önceden eğitilmiş kodlayıcı (sentence-transformers) yolu için uçtan uca test.

Gerçek model yerine sahte bir modül kullanılır; amaç, kodun bu yolunun (önekler, önbellek, alan dışı test)
Colab'a gitmeden çalıştığını doğrulamaktır.
"""

import json
import sys
import types
import zlib
from pathlib import Path

import numpy as np
import pytest

DATA = Path(__file__).resolve().parents[1] / "data"


class _FakeST:
    def __init__(self, name, device=None):
        self.name = name

    def encode(self, texts, batch_size=64, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False):
        assert all(t.startswith(("query: ", "passage: ")) for t in texts), "e5 önekleri eksik"
        out = np.zeros((len(texts), 32), dtype=np.float32)
        for i, t in enumerate(texts):
            for w in t.lower().split()[1:]:
                out[i, zlib.crc32(w[:5].encode()) % 32] += 1.0
        return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)


@pytest.mark.skipif(not (DATA / "tquad_train.json").exists(), reason="TQuAD dosyaları yok")
def test_sentence_transformer_path(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "sentence_transformers", types.SimpleNamespace(SentenceTransformer=_FakeST))
    from qrag.run import main

    out = main(["--encoder", "st:fake/multilingual-e5-test", "--eval-sets", "xquad-r",
                "--methods", "cos", "phase", "--seeds", "0", "--epochs", "1", "--no-grid",
                "--resamples", "200", "--threads", "1", "--data-dir", str(DATA), "--out", str(tmp_path / "e5")])
    info = json.loads((out / "run_info.json").read_text(encoding="utf-8"))
    assert info["datasets"]["xquad-r"]["docs"] == 1166
    for row in ("bm25", "dense_cos", "hyb_cos", "hyb_phase"):
        assert f"xquad-r/test|{row}" in info["summary"]
    # önbellek: ikinci çalıştırma aynı vektörleri diskten okur
    assert any((tmp_path / "cache").glob("fake_multilingual-e5-test_doc_*.npy"))
