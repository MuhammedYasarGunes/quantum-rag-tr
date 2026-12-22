"""Veri bölmelerinin sızıntısızlığı ve etiket kalitesi (gerçek veriyle; dosyalar yoksa atlanır)."""

from pathlib import Path

import pytest

from qrag.data import build_tquad, build_xquad_r, load_named
from qrag.text import tr_lower

DATA = Path(__file__).resolve().parents[1] / "data"
HAS_TQUAD = (DATA / "tquad_train.json").exists() and (DATA / "tquad_dev.json").exists()
HAS_XQR = (DATA / "xquadr_tr.json").exists()


@pytest.fixture(scope="module", params=["sentence", "paragraph"])
def tquad(request):
    if not HAS_TQUAD:
        pytest.skip("TQuAD dosyaları yok (python -m qrag.download çalıştırın)")
    return build_tquad(DATA / "tquad_train.json", DATA / "tquad_dev.json", granularity=request.param)


def test_official_split_leak_is_detected(tquad):
    """Resmi train/dev bölümleri birebir aynı paragrafları paylaşıyor."""
    assert tquad.info["official_train_dev_exact_overlap"] >= 70


def test_no_title_shared_between_splits(tquad):
    titles = {s: {tr_lower(t) for t, sp in zip(tquad.doc_titles, tquad.doc_split) if sp == s}
              for s in ("train", "val", "test")}
    assert not titles["train"] & titles["test"]
    assert not titles["train"] & titles["val"]
    assert not titles["val"] & titles["test"]


def test_gold_documents_live_in_the_same_split(tquad):
    for split, qs in tquad.queries.items():
        same = sum(all(tquad.doc_split[d] == split for d in g) for g in qs.gold)
        assert same / len(qs) > 0.99, split


def test_split_sizes_are_reasonable(tquad):
    sizes = {s: len(q) for s, q in tquad.queries.items()}
    total = sum(sizes.values())
    assert 0.65 < sizes["train"] / total < 0.75 and 0.15 < sizes["test"] / total < 0.25


def test_answers_appear_in_gold_documents(tquad):
    import json
    answers = {}
    for f, src in (("tquad_train.json", "train"), ("tquad_dev.json", "dev")):
        for a in json.load(open(DATA / f, encoding="utf-8"))["data"]:
            for p in a["paragraphs"]:
                for qa in p["qas"]:
                    answers[f"tq-{src}-{qa['id']}"] = qa["answers"][0]["text"]
    hits = total = 0
    for qs in tquad.queries.values():
        for qid, g in zip(qs.ids, qs.gold):
            total += 1
            hits += any(tr_lower(answers[qid])[:15] in tr_lower(tquad.doc_texts[d]) for d in g)
    assert hits / total > 0.97


@pytest.mark.skipif(not HAS_XQR, reason="XQuAD-R dosyası yok")
def test_title_context_changes_only_the_searched_text():
    """``+baslik`` seçeneği soruları, doğru cevapları ve cümle sırasını değiştirmemeli."""
    plain, titled = load_named("xquad-r", DATA), load_named("xquad-r+baslik", DATA)
    assert titled.name == "xquad-r+baslik" and titled.doc_ids == plain.doc_ids
    assert titled.queries["test"].gold == plain.queries["test"].gold
    assert all(t.endswith(p) and t.startswith(b) for t, p, b in zip(titled.doc_texts, plain.doc_texts, plain.doc_titles))


@pytest.mark.skipif(not HAS_XQR, reason="XQuAD-R dosyası yok")
def test_xquad_r_matches_lareqa_statistics():
    ds = build_xquad_r(DATA / "xquadr_tr.json")
    assert 1160 <= ds.n_docs <= 1167          # LAReQA: 1167 aday cümle (birkaç tekrar birleşir)
    assert 1180 <= len(ds.queries["test"]) <= 1190
