"""Türkçe ön işleme, cümle bölücü ve BM25."""

import math
from collections import Counter

import numpy as np

from qrag.bm25 import BM25
from qrag.sentences import span_of, split_spans
from qrag.text import tokenize, tr_lower


def test_turkish_lowercase():
    assert tr_lower("İSTANBUL'DA IŞIK") == "istanbul'da ışık"
    assert tr_lower("Çağrı ŞÜKRÜ") == "çağrı şükrü"


def test_tokenize_drops_apostrophe_suffix_and_stopwords():
    assert tokenize("Yunus'un ve Ali’nin kitabı", stem="none") == ["yunus", "ali", "kitabı"]
    assert tokenize("Matematikçiler geldi", stem="f5") == ["matem", "geldi"]


def _sents(text):
    return [text[s:e] for s, e in split_spans(text)]


def test_sentence_splitter_rules():
    assert _sents("Ölüm: 1241 Musul).Astronom ve bilgin.Tam adı Musa'dır.") == [
        "Ölüm: 1241 Musul).", "Astronom ve bilgin.", "Tam adı Musa'dır."]
    assert _sents("2. Dünya Savaşı başladı. M.Ö. 1200 yılında. A. Adnan yazdı.") == [
        "2. Dünya Savaşı başladı.", "M.Ö. 1200 yılında.", "A. Adnan yazdı."]
    assert _sents("Prof. Dr. Ahmet geldi. III. Mustafa tahta çıktı. Hz. Ali.") == [
        "Prof. Dr. Ahmet geldi.", "III. Mustafa tahta çıktı.", "Hz. Ali."]


def test_span_of():
    spans = [(0, 10), (11, 20)]
    assert span_of(spans, 3) == 0 and span_of(spans, 10) == 1 and span_of(spans, 15) == 1


def _naive_bm25(docs, query, k1, b):
    toks = [tokenize(d) for d in docs]
    n, avgdl = len(docs), np.mean([len(t) for t in toks])
    out = []
    for t in toks:
        tf, s = Counter(t), 0.0
        for term, qc in Counter(tokenize(query)).items():
            df = sum(term in x for x in toks)
            if df == 0 or term not in tf:
                continue
            idf = math.log(1 + (n - df + 0.5) / (df + 0.5))
            s += qc * idf * tf[term] * (k1 + 1) / (tf[term] + k1 * (1 - b + b * len(t) / avgdl))
        out.append(s)
    return np.array(out)


def test_bm25_matches_naive_implementation():
    docs = ["İbn Yunus astronom ve matematikçiydi.", "Uluğ Bey Semerkant'ta rasathane kurdu.",
            "Astronomi rasathanesi ve gözlem aletleri.", "Matematik ve astronomi birlikte gelişti, astronom çoktu."]
    query = "astronom rasathane matematik"
    bm = BM25(k1=0.9, b=0.4).fit(docs)
    assert np.allclose(bm.score([query])[0], _naive_bm25(docs, query, 0.9, 0.4), atol=1e-5)


def test_bm25_unknown_terms_score_zero():
    bm = BM25().fit(["bir iki üç", "dört beş"])
    assert np.all(bm.score(["zzzzz"]) == 0)
