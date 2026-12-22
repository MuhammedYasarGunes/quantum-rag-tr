"""qrag — Türkçe sorulara cevap cümlesi bulan hibrit erişim sistemi (Quantum-RAG-TR).

Modüller:
    text        Türkçe ön işleme (küçük harf, tokenizasyon, F5 kök bulma)
    data        SQuAD formatındaki soru-cevap setlerini erişim görevine çevirme
    bm25        Seyrek erişim (BM25)
    encoders    Yoğun kodlayıcılar (LSA, hash'li alt-kelime, sentence-transformers)
    kernels     Benzerlik fonksiyonları (cos, faz çekirdeği ve genişletmeleri)
    fusion      Skor füzyonu (ağırlıklı, RRF)
    train       Marj tabanlı sıralama kaybıyla eğitim
    metrics     Recall@k, MRR@10, nDCG@10 ve eşleştirilmiş anlamlılık testi
    run         Tüm deney tablosunu çalıştıran komut satırı aracı
"""

__version__ = "1.0.0"
