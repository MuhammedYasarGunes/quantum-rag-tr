"""Türkçe metin ön işleme.

- ``tr_lower``: Türkçe kurallarıyla küçük harf (I → ı, İ → i).
- ``tokenize``: kesme işaretinden sonraki ekleri atar ("Yunus'un" → "yunus"),
  durak kelimeleri çıkarır, isteğe bağlı olarak F5 kökü uygular.

F5 (kelimenin ilk 5 harfi), Türkçe bilgi erişiminde basit ama etkili bilinen
bir kök bulma yöntemidir (Can vd., 2008, JASIST).
"""

from __future__ import annotations

import re
import unicodedata

_TR_UPPER = str.maketrans({"I": "ı", "İ": "i"})
_LETTERS = "0-9a-zçğıöşüâîû"
_APOSTROPHE_SUFFIX = re.compile(rf"[’'`´][{_LETTERS}]+")
_TOKEN = re.compile(rf"[{_LETTERS}]+")

STOPWORDS = frozenset(
    """
    acaba ama ancak artık aslında az bazı belki bile bir biri birkaç birçok biz bu buna bunda
    bundan bunu bunun çok çünkü da daha dahi de defa diye eğer en gibi hem hep hepsi her hiç
    için ile ise kez ki kim mı mi mu mü nasıl ne neden nerde nerede nereye niçin niye o olan
    olarak olup sanki şey siz şu tüm ve veya ya yani hangi kaç nedir kimdir midir mıdır
    """.split()
)


def normalize(text: str) -> str:
    """BOM ve fazla boşlukları temizler, Unicode'u NFC biçimine getirir."""
    text = unicodedata.normalize("NFC", text.replace("﻿", ""))
    return " ".join(text.split())


def tr_lower(text: str) -> str:
    """Türkçe'ye uygun küçük harfe çevirme."""
    lowered = normalize(text).translate(_TR_UPPER).lower()
    # Ayrışık biçimde gelen "i̇" (i + U+0307) karakterlerini düzelt.
    return lowered.replace("̇", "")


def tokenize(text: str, stem: str = "f5", remove_stopwords: bool = True) -> list[str]:
    """Metni token listesine çevirir.

    Args:
        text: Ham metin.
        stem: "f5" (ilk 5 harf) ya da "none".
        remove_stopwords: Durak kelimeleri çıkar.
    """
    if stem not in ("f5", "none"):
        raise ValueError(f"Bilinmeyen kök bulma yöntemi: {stem!r}")
    lowered = _APOSTROPHE_SUFFIX.sub("", tr_lower(text))
    tokens = _TOKEN.findall(lowered)
    if remove_stopwords:
        tokens = [t for t in tokens if t not in STOPWORDS]
    if stem == "f5":
        tokens = [t[:5] for t in tokens]
    return tokens
