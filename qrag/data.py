"""Veri katmanı: Türkçe soru-cevap setlerini erişim (retrieval) görevine çevirir.

Setler (``load_named`` adlarıyla):
    tquad-s   TQuAD, CÜMLE düzeyi (ReQA tarzı "cevap cümlesi erişimi"). Ana set.
    tquad-p   TQuAD, PARAGRAF düzeyi.
    xquad-r   XQuAD-R (tr): LAReQA'nın yayımladığı cümle sınırlı XQuAD; alan dışı test.
    xquad-p   XQuAD-tr, paragraf düzeyi; alan dışı test.

Adın sonuna ``+baslik`` eklenirse (ör. ``tquad-s+baslik``) her cümlenin başına ait olduğu makalenin
başlığı yazılır. Cevap cümlesi çoğu zaman kimden söz ettiğini belirtmediği için bu bağlam çok şey değiştirir
(bkz. rapor, Bölüm 3.7).

TQuAD'ın resmi train ve dev bölümleri birebir aynı paragrafları paylaştığı için
iki bölüm birleştirilir, tekrar eden ve neredeyse aynı paragraflar tek kümede
toplanır ve BAŞLIK grupları üzerinden sızıntısız train/val/test bölmesi yapılır.
"""

from __future__ import annotations

import hashlib
import json
import random
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field, replace
from pathlib import Path

from .sentences import span_of, split_spans
from .text import normalize, tr_lower

URLS = {
    "tquad_train": "https://raw.githubusercontent.com/TQuad/turkish-nlp-qa-dataset/master/train-v0.1.json",
    "tquad_dev": "https://raw.githubusercontent.com/TQuad/turkish-nlp-qa-dataset/master/dev-v0.1.json",
    "xquad_tr": "https://raw.githubusercontent.com/google-deepmind/xquad/master/xquad.tr.json",
    "xquad_r_tr": "https://raw.githubusercontent.com/google-research-datasets/lareqa/master/xquad-r/tr.json",
}
FILENAMES = {
    "tquad_train": "tquad_train.json",
    "tquad_dev": "tquad_dev.json",
    "xquad_tr": "xquad.tr.json",
    "xquad_r_tr": "xquadr_tr.json",
}


@dataclass
class QuerySet:
    """Bir bölmedeki sorular ve her sorunun ilgili (altın) belge indeksleri."""

    ids: list[str]
    texts: list[str]
    gold: list[list[int]]

    def __len__(self) -> int:
        return len(self.ids)


@dataclass
class RetrievalDataset:
    """Belge koleksiyonu + bölmelere ayrılmış sorgular."""

    name: str
    doc_ids: list[str]
    doc_texts: list[str]
    doc_titles: list[str]
    doc_split: list[str]
    queries: dict[str, QuerySet]
    info: dict = field(default_factory=dict)

    @property
    def n_docs(self) -> int:
        return len(self.doc_ids)

    def docs_in_split(self, split: str) -> list[int]:
        return [i for i, s in enumerate(self.doc_split) if s == split]

    def summary(self) -> str:
        parts = [f"{self.name}: {self.n_docs} belge"]
        parts += [f"{split}={len(qs)} soru" for split, qs in self.queries.items()]
        return ", ".join(parts)


# ---------------------------------------------------------------------------
# İndirme ve okuma
# ---------------------------------------------------------------------------

def download(data_dir: str | Path, keys: tuple[str, ...] = tuple(URLS)) -> dict[str, Path]:
    """Ham JSON dosyalarını (yoksa) GitHub'dan indirir ve yollarını döndürür."""
    data_dir = Path(data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)
    paths = {}
    for key in keys:
        path = data_dir / FILENAMES[key]
        if not path.exists():
            print(f"İndiriliyor: {URLS[key]}")
            urllib.request.urlretrieve(URLS[key], path)
        paths[key] = path
    return paths


def _read_squad(path: str | Path, source: str) -> list[dict]:
    """SQuAD biçimli JSON'u paragraf kayıtlarına çevirir (ham metin korunur)."""
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    records = []
    for article in raw["data"]:
        title = normalize(article.get("title", ""))
        for para in article["paragraphs"]:
            qas = []
            for qa in para["qas"]:
                answers = [a for a in qa.get("answers", []) if a.get("text")]
                start = int(answers[0]["answer_start"]) if answers else None
                qas.append({
                    "id": str(qa["id"]),
                    "question": normalize(qa["question"]),
                    "answers": [normalize(a["text"]) for a in answers],
                    "answer_raw": answers[0]["text"] if answers else "",
                    "start": start,
                })
            records.append({
                "source": source,
                "title": title,
                "raw": para["context"],
                "context": normalize(para["context"]),
                "breaks": para.get("sentence_breaks"),
                "qas": qas,
            })
    return records


class _UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))

    def find(self, i: int) -> int:
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[max(ra, rb)] = min(ra, rb)


def _doc_id(prefix: str, text: str) -> str:
    return prefix + hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def _answer_in(answers: list[str], text_lower: str) -> bool:
    return any(tr_lower(a) in text_lower for a in answers) if answers else True


class _DocTable:
    """Belgeleri metne göre tekilleştirerek biriktirir."""

    def __init__(self, prefix: str):
        self.prefix = prefix
        self.index: dict[str, int] = {}
        self.ids: list[str] = []
        self.texts: list[str] = []
        self.titles: list[str] = []
        self.split: list[str] = []
        self.cross_split_duplicates = 0

    def add(self, text: str, title: str, split: str) -> int:
        key = tr_lower(text)
        if key in self.index:
            d = self.index[key]
            if self.split[d] != split:
                self.cross_split_duplicates += 1
            return d
        d = len(self.ids)
        self.index[key] = d
        self.ids.append(_doc_id(self.prefix, text))
        self.texts.append(text)
        self.titles.append(title)
        self.split.append(split)
        return d


class _QueryTable:
    def __init__(self, splits: tuple[str, ...]):
        self.sets = {s: QuerySet([], [], []) for s in splits}
        self.seen: set[tuple[str, tuple[int, ...]]] = set()
        self.duplicates = 0

    def add(self, split: str, qid: str, text: str, gold: list[int]) -> None:
        key = (tr_lower(text), tuple(sorted(gold)))
        if key in self.seen:
            self.duplicates += 1
            return
        self.seen.add(key)
        qs = self.sets[split]
        qs.ids.append(qid)
        qs.texts.append(text)
        qs.gold.append(sorted(set(gold)))


# ---------------------------------------------------------------------------
# TQuAD
# ---------------------------------------------------------------------------

def build_tquad(
    train_path: str | Path,
    dev_path: str | Path,
    granularity: str = "sentence",
    split_seed: int = 13,
    ratios: tuple[float, float, float] = (0.7, 0.1, 0.2),
    prefix_chars: int = 80,
) -> RetrievalDataset:
    """TQuAD'ı temizler, başlık grupları üzerinden sızıntısız böler.

    Adımlar:
        1. train + dev birleştirilir.
        2. Aynı metne ya da aynı ilk ``prefix_chars`` karaktere sahip paragraflar
           tek kümede toplanır; kümenin en uzun paragrafı "kanonik" metindir.
        3. Ortak paragraf ya da aynı başlığı paylaşan kümeler aynı gruba girer.
        4. Gruplar karıştırılır, soru sayısına göre train/val/test'e atanır.
        5. granularity="paragraph": belge = kanonik paragraf.
           granularity="sentence":  belge = kanonik paragrafın cümleleri;
           altın belge = cevabın başladığı cümle (LAReQA/XQuAD-R ile aynı kural).
    """
    if granularity not in ("sentence", "paragraph"):
        raise ValueError("granularity 'sentence' ya da 'paragraph' olmalı")
    records = _read_squad(train_path, "train") + _read_squad(dev_path, "dev")
    n = len(records)
    lowered = [tr_lower(r["context"]) for r in records]

    # 2) Paragraf kümeleri
    uf = _UnionFind(n)
    first_seen: dict[tuple[str, str], int] = {}
    for i, low in enumerate(lowered):
        for key in (("exact", low), ("prefix", low[:prefix_chars])):
            if key in first_seen:
                uf.union(i, first_seen[key])
            else:
                first_seen[key] = i
    clusters: dict[int, list[int]] = defaultdict(list)
    for i in range(n):
        clusters[uf.find(i)].append(i)
    roots = sorted(clusters)

    # 3) Başlık grupları
    uf2 = _UnionFind(len(roots))
    pos = {root: k for k, root in enumerate(roots)}
    first_title: dict[str, int] = {}
    for root in roots:
        for i in clusters[root]:
            t = tr_lower(records[i]["title"])
            if t in first_title:
                uf2.union(pos[root], first_title[t])
            else:
                first_title[t] = pos[root]
    groups: dict[int, list[int]] = defaultdict(list)
    for root in roots:
        groups[uf2.find(pos[root])].append(root)

    # 4) Grupları bölmelere ata (soru sayısına göre)
    group_keys = sorted(groups)
    random.Random(split_seed).shuffle(group_keys)
    q_count = {g: sum(len(records[i]["qas"]) for r in groups[g] for i in clusters[r]) for g in group_keys}
    total = sum(q_count.values())
    bounds = (ratios[0] * total, (ratios[0] + ratios[1]) * total)
    split_of_group, cum = {}, 0
    for g in group_keys:
        split_of_group[g] = "train" if cum < bounds[0] else ("val" if cum < bounds[1] else "test")
        cum += q_count[g]

    # 5) Belgeler ve sorular
    docs = _DocTable("tq-")
    queries = _QueryTable(("train", "val", "test"))
    dropped = defaultdict(int)
    spans_cache: dict[int, list[tuple[int, int]]] = {}

    def spans(i: int) -> list[tuple[int, int]]:
        if i not in spans_cache:
            spans_cache[i] = split_spans(records[i]["raw"])
        return spans_cache[i]

    for g in sorted(group_keys, key=lambda k: min(groups[k])):
        split = split_of_group[g]
        for root in sorted(groups[g]):
            members = clusters[root]
            canon = max(members, key=lambda i: (len(records[i]["context"]), -i))
            title = records[canon]["title"]
            if granularity == "paragraph":
                d = docs.add(records[canon]["context"], title, split)
                for i in members:
                    for qa in records[i]["qas"]:
                        if not _answer_in(qa["answers"], lowered[canon]):
                            dropped["no_answer"] += 1
                            continue
                        queries.add(split, f"tq-{records[i]['source']}-{qa['id']}", qa["question"], [d])
                continue

            raw_c = records[canon]["raw"]
            canon_sents = [normalize(raw_c[s:e]) for s, e in spans(canon)]
            canon_docs = [docs.add(t, title, split) for t in canon_sents if t]
            canon_lower = [tr_lower(t) for t in canon_sents if t]
            for i in members:
                raw_m = records[i]["raw"]
                for qa in records[i]["qas"]:
                    st, ans = qa["start"], qa["answer_raw"]
                    gold = None
                    if st is not None and raw_m[st:st + len(ans)] == ans:
                        k = span_of(spans(i), st)
                        if k is not None:
                            sent_lower = tr_lower(normalize(raw_m[slice(*spans(i)[k])]))
                            if sent_lower in canon_lower:
                                gold = canon_docs[canon_lower.index(sent_lower)]
                    if gold is None:  # ofset kullanılamadı → cevabı içeren tek cümle
                        hits = [canon_docs[j] for j, t in enumerate(canon_lower) if _answer_in(qa["answers"], t)]
                        if len(hits) == 1:
                            gold = hits[0]
                    if gold is None:
                        dropped["unmapped"] += 1
                        continue
                    queries.add(split, f"tq-{records[i]['source']}-{qa['id']}", qa["question"], [gold])

    info = {
        "granularity": granularity,
        "paragraphs_raw": n,
        "paragraph_clusters": len(roots),
        "title_groups": len(groups),
        "docs": len(docs.ids),
        "dropped_questions": dict(dropped),
        "duplicate_questions_removed": queries.duplicates,
        "cross_split_duplicate_docs": docs.cross_split_duplicates,
        "official_train_dev_exact_overlap": len(
            {lowered[i] for i in range(n) if records[i]["source"] == "train"}
            & {lowered[i] for i in range(n) if records[i]["source"] == "dev"}
        ),
        "split_seed": split_seed,
    }
    name = "tquad-s" if granularity == "sentence" else "tquad-p"
    return RetrievalDataset(name, docs.ids, docs.texts, docs.titles, docs.split, queries.sets, info)


# ---------------------------------------------------------------------------
# XQuAD (alan dışı test)
# ---------------------------------------------------------------------------

def build_xquad_paragraph(path: str | Path) -> RetrievalDataset:
    """XQuAD-tr paragraf düzeyi; tüm sorular 'test' bölmesinde."""
    docs = _DocTable("xq-")
    queries = _QueryTable(("test",))
    for r in _read_squad(path, "xquad"):
        d = docs.add(r["context"], r["title"], "test")
        for qa in r["qas"]:
            queries.add("test", f"xq-{qa['id']}", qa["question"], [d])
    info = {"granularity": "paragraph", "docs": len(docs.ids)}
    return RetrievalDataset("xquad-p", docs.ids, docs.texts, docs.titles, docs.split, queries.sets, info)


def build_xquad_r(path: str | Path) -> RetrievalDataset:
    """XQuAD-R (tr): LAReQA'nın verdiği cümle sınırları kullanılır."""
    docs = _DocTable("xr-")
    queries = _QueryTable(("test",))
    dropped = 0
    for r in _read_squad(path, "xquad-r"):
        breaks = [tuple(b) for b in (r["breaks"] or [])]
        sent_docs = [docs.add(normalize(r["raw"][s:e]), r["title"], "test") for s, e in breaks]
        for qa in r["qas"]:
            # LAReQA aralıklarında bitiş indeksi dahil değildir: metin = raw[s:e]
            k = span_of(breaks, qa["start"]) if qa["start"] is not None else None
            if k is None:
                dropped += 1
                continue
            queries.add("test", f"xr-{qa['id']}", qa["question"], [sent_docs[k]])
    info = {"granularity": "sentence", "docs": len(docs.ids), "dropped_questions": dropped}
    return RetrievalDataset("xquad-r", docs.ids, docs.texts, docs.titles, docs.split, queries.sets, info)


def with_titles(ds: RetrievalDataset) -> RetrievalDataset:
    """Her belgenin başına makale başlığını ekler: "Rauf Saygın. 1939'da ... mezun olmuştur."

    Belge sırası, kimlikler, bölmeler ve sorular değişmez; yalnızca aranan metin zenginleşir.
    """
    texts = [f"{t}. {x}" if t else x for t, x in zip(ds.doc_titles, ds.doc_texts)]
    return replace(ds, name=ds.name + "+baslik", doc_texts=texts, info={**ds.info, "context": "title"})


def load_named(name: str, data_dir: str | Path = "data") -> RetrievalDataset:
    """Adıyla bir set yükler: tquad-s, tquad-p, xquad-r, xquad-p; ``+baslik`` eki isteğe bağlı."""
    if name.endswith("+baslik"):
        return with_titles(load_named(name[: -len("+baslik")], data_dir))
    if name in ("tquad-s", "tquad-p"):
        p = download(data_dir, ("tquad_train", "tquad_dev"))
        gran = "sentence" if name == "tquad-s" else "paragraph"
        return build_tquad(p["tquad_train"], p["tquad_dev"], granularity=gran)
    if name == "xquad-r":
        return build_xquad_r(download(data_dir, ("xquad_r_tr",))["xquad_r_tr"])
    if name == "xquad-p":
        return build_xquad_paragraph(download(data_dir, ("xquad_tr",))["xquad_tr"])
    raise ValueError(f"Bilinmeyen veri seti: {name}")
