"""Basit, kural tabanlı Türkçe cümle bölücü.

Ham metindeki karakter aralıklarını (başlangıç, bitiş) döndürür; böylece
SQuAD'daki ``answer_start`` konumu doğrudan bir cümleye eşlenebilir.

Kurallar:
    * . ! ? … karakterlerinden sonra boşluk + büyük harf/rakam/tırnak gelirse sınır.
    * TQuAD'da sık görülen boşluksuz durum ("Musul).Astronom") da sınır sayılır.
    * Kısaltmalar (Hz., Dr., M.Ö., vb.), tek harfli baş harfler (A.) ve
      1–2 basamaklı sıra sayıları ("2. Dünya Savaşı") sınır sayılmaz.
"""

from __future__ import annotations

import re

from .text import tr_lower

ABBREVIATIONS = frozenset(
    """
    hz dr prof doç yrd av st vb vs bkz örn yy no çev haz ed vd sn mah cad sok ltd şti tic san
    ünv üniv md gen alb org tuğg korg orgl yzb bnb öğr gör uzm op mr mrs jr sr ca bk ss sf
    ii iii iv vi vii viii ix xi xii xiii xiv xv xvi xvii xviii xix xx
    """.split()
)
_UPPER = "A-ZÇĞİÖŞÜÂÎÛ"
_END = re.compile(r"[.!?…]+")
_WORD_BEFORE = re.compile(r"([\w.]+)$", re.UNICODE)


def _is_boundary(text: str, end: int, nxt: int) -> bool:
    """``end`` sınır karakterinin bittiği, ``nxt`` sonraki görünür karakterin konumu."""
    if nxt >= len(text):
        return True
    ch = text[nxt]
    if not (ch.isdigit() or re.match(f"[{_UPPER}\"“'‘(«]", ch)):
        return False
    m = _WORD_BEFORE.search(text[:end].rstrip(".!?…"))
    word = m.group(1).strip(".") if m else ""
    core = tr_lower(word)
    if not core:
        return True
    if re.fullmatch(r"[IVXLC]+", word):  # Roma rakamı: "III. Mustafa"
        return False
    if core in ABBREVIATIONS or word.lower() in ABBREVIATIONS or core.replace(".", "") in {"mö", "ms", "aş"}:
        return False
    if len(core) == 1 and core.isalpha():  # baş harf: "A. Adnan"
        return False
    if core.isdigit() and len(core) <= 2:  # sıra sayısı: "2. Dünya"
        return False
    if "." in core and all(len(p) <= 2 for p in core.split(".")):  # "M.Ö", "a.ş"
        return False
    no_space = nxt == end
    if no_space:
        prev = text[end - 2] if end >= 2 else ""
        # boşluksuz sınır: önceki karakter küçük harf ya da kapanış işareti olmalı
        if not (prev.islower() or prev in ")]\"”’'"):
            return False
    return True


def split_spans(text: str, min_chars: int = 3) -> list[tuple[int, int]]:
    """Ham metni cümle aralıklarına böler. Çok kısa parçalar öncekiyle birleştirilir."""
    spans: list[tuple[int, int]] = []
    start = 0
    for m in _END.finditer(text):
        end = m.end()
        nxt = end
        while nxt < len(text) and text[nxt].isspace():
            nxt += 1
        if _is_boundary(text, end, nxt):
            if end > start:
                spans.append((start, end))
            start = nxt
    if start < len(text) and text[start:].strip():
        spans.append((start, len(text)))
    merged: list[tuple[int, int]] = []
    for s, e in spans:
        if merged and len(text[s:e].strip()) < min_chars:
            merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return merged


def span_of(spans: list[tuple[int, int]], offset: int) -> int | None:
    """``offset`` karakterini içeren cümlenin indeksi."""
    for i, (s, e) in enumerate(spans):
        if s <= offset < e:
            return i
    # cümleler arası boşluğa düşerse bir sonraki cümle
    for i, (s, _) in enumerate(spans):
        if offset < s:
            return i
    return None
