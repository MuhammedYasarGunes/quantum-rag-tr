# Sonuç tabloları

Tüm değerler yüzde (×100); ortalama ± standart sapma (tohumlar arası).

## Veri setleri

| Set | Belge | Eğitim | Doğrulama | Test | Not |
|---|---:|---:|---:|---:|---|
| tquad-s | 9222 | 5780 | 928 | 1619 | resmi train/dev ortak paragraf: 75; birleştirilen tekrar: 504 |
| xquad-r | 1166 | – | – | 1184 |  |

## LSA · zayıf, dondurulmuş — TQuAD-S test (alan içi)

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 45.0 ± 0.0 | 75.8 ± 0.0 | 54.8 ± 0.0 | 59.9 ± 0.0 |
| Anlamsal · cos | 20.8 ± 0.0 | 46.3 ± 0.0 | 27.9 ± 0.0 | 32.3 ± 0.0 |
| Anlamsal · cos² (faz yok) | 20.8 ± 0.0 | 46.3 ± 0.0 | 27.9 ± 0.0 | 32.3 ± 0.0 |
| Anlamsal · faz çekirdeği K | 21.0 ± 0.2 | 46.2 ± 0.3 | 27.9 ± 0.2 | 32.2 ± 0.2 |
| Anlamsal · ağırlıklı cos | 21.6 ± 0.1 | 47.8 ± 0.1 | 28.8 ± 0.1 | 33.2 ± 0.1 |
| Anlamsal · çok başlı K (H = 4) | 20.7 ± 0.4 | 46.0 ± 0.2 | 27.8 ± 0.3 | 32.1 ± 0.3 |
| Anlamsal · sorguya bağlı K | 21.8 ± 0.2 | 48.0 ± 0.3 | 29.1 ± 0.2 | 33.6 ± 0.2 |
| Anlamsal · işaretli K | 21.2 ± 0.2 | 46.4 ± 0.1 | 28.2 ± 0.2 | 32.5 ± 0.2 |
| Hibrit · BM25 + cos | 45.5 ± 0.0 | 75.7 ± 0.0 | 55.2 ± 0.0 | 60.1 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 46.1 ± 0.0 | 75.4 ± 0.0 | 55.5 ± 0.0 | 60.3 ± 0.0 |
| Hibrit · BM25 + cos + K | 46.2 ± 0.1 | 75.4 ± 0.1 | 55.6 ± 0.0 | 60.4 ± 0.0 |
| Hibrit · BM25 + cos + ağırlıklı cos | 45.5 ± 0.0 | 75.7 ± 0.0 | 55.2 ± 0.0 | 60.1 ± 0.0 |
| Hibrit · BM25 + cos + çok başlı K | 46.1 ± 0.1 | 75.4 ± 0.1 | 55.6 ± 0.0 | 60.3 ± 0.0 |
| Hibrit · BM25 + cos + sorguya bağlı K | 46.2 ± 0.1 | 75.9 ± 0.1 | 55.8 ± 0.0 | 60.6 ± 0.0 |
| Hibrit · BM25 + cos + işaretli K | 46.1 ± 0.0 | 75.3 ± 0.1 | 55.5 ± 0.0 | 60.3 ± 0.0 |
| RRF · BM25 + cos | 33.0 ± 0.0 | 61.1 ± 0.0 | 41.9 ± 0.0 | 46.5 ± 0.0 |
| RRF · BM25 + cos + K | 30.0 ± 0.1 | 55.7 ± 0.1 | 38.1 ± 0.0 | 42.3 ± 0.0 |

## LSA · zayıf, dondurulmuş — XQuAD-R (alan dışı)

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 70.9 ± 0.0 | 91.4 ± 0.0 | 78.4 ± 0.0 | 81.6 ± 0.0 |
| Anlamsal · cos | 25.1 ± 0.0 | 54.8 ± 0.0 | 33.8 ± 0.0 | 38.8 ± 0.0 |
| Anlamsal · cos² (faz yok) | 25.1 ± 0.0 | 54.8 ± 0.0 | 33.8 ± 0.0 | 38.8 ± 0.0 |
| Anlamsal · faz çekirdeği K | 25.1 ± 0.2 | 54.7 ± 0.8 | 33.8 ± 0.2 | 38.8 ± 0.3 |
| Anlamsal · ağırlıklı cos | 25.7 ± 0.1 | 55.9 ± 0.2 | 34.6 ± 0.1 | 39.7 ± 0.1 |
| Anlamsal · çok başlı K (H = 4) | 25.1 ± 0.1 | 55.0 ± 0.3 | 33.8 ± 0.0 | 38.8 ± 0.1 |
| Anlamsal · sorguya bağlı K | 25.1 ± 0.0 | 55.9 ± 0.3 | 34.2 ± 0.1 | 39.3 ± 0.1 |
| Anlamsal · işaretli K | 25.3 ± 0.1 | 55.1 ± 0.1 | 33.9 ± 0.1 | 39.0 ± 0.1 |
| Hibrit · BM25 + cos | 70.4 ± 0.0 | 91.6 ± 0.0 | 78.1 ± 0.0 | 81.4 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 69.3 ± 0.0 | 91.2 ± 0.0 | 77.4 ± 0.0 | 80.8 ± 0.0 |
| Hibrit · BM25 + cos + K | 69.3 ± 0.0 | 91.3 ± 0.1 | 77.4 ± 0.0 | 80.8 ± 0.0 |
| Hibrit · BM25 + cos + ağırlıklı cos | 70.4 ± 0.0 | 91.6 ± 0.0 | 78.1 ± 0.0 | 81.4 ± 0.0 |
| Hibrit · BM25 + cos + çok başlı K | 69.3 ± 0.1 | 91.3 ± 0.1 | 77.4 ± 0.0 | 80.8 ± 0.0 |
| Hibrit · BM25 + cos + sorguya bağlı K | 69.5 ± 0.1 | 91.4 ± 0.0 | 77.5 ± 0.0 | 80.9 ± 0.0 |
| Hibrit · BM25 + cos + işaretli K | 69.3 ± 0.1 | 91.2 ± 0.0 | 77.4 ± 0.0 | 80.8 ± 0.0 |
| RRF · BM25 + cos | 40.1 ± 0.0 | 73.6 ± 0.0 | 50.6 ± 0.0 | 56.1 ± 0.0 |
| RRF · BM25 + cos + K | 35.9 ± 0.1 | 65.9 ± 0.3 | 45.2 ± 0.2 | 50.2 ± 0.2 |

## Alt-kelime · sıfırdan, birlikte eğitilmiş — TQuAD-S test (alan içi)

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 45.0 ± 0.0 | 75.8 ± 0.0 | 54.8 ± 0.0 | 59.9 ± 0.0 |
| Anlamsal · cos | 38.1 ± 0.2 | 64.4 ± 0.2 | 46.4 ± 0.1 | 50.7 ± 0.1 |
| Anlamsal · cos² (faz yok) | 38.5 ± 0.7 | 65.3 ± 0.7 | 47.0 ± 0.6 | 51.4 ± 0.6 |
| Anlamsal · faz çekirdeği K | 38.7 ± 0.6 | 65.5 ± 0.7 | 47.1 ± 0.6 | 51.5 ± 0.6 |
| Anlamsal · ağırlıklı cos | 37.8 ± 0.5 | 64.2 ± 0.5 | 46.2 ± 0.3 | 50.5 ± 0.3 |
| Anlamsal · sorguya bağlı K | 38.7 ± 0.7 | 65.4 ± 0.4 | 47.1 ± 0.6 | 51.5 ± 0.5 |
| Anlamsal · işaretli K | 38.5 ± 0.5 | 65.6 ± 0.5 | 47.1 ± 0.4 | 51.5 ± 0.3 |
| Hibrit · BM25 + cos | 49.0 ± 0.4 | 78.6 ± 0.5 | 58.6 ± 0.4 | 63.5 ± 0.4 |
| Hibrit · BM25 + cos + cos² | 49.6 ± 0.5 | 79.1 ± 0.3 | 59.4 ± 0.4 | 64.2 ± 0.3 |
| Hibrit · BM25 + cos + K | 49.7 ± 0.4 | 79.2 ± 0.3 | 59.5 ± 0.3 | 64.3 ± 0.2 |
| Hibrit · BM25 + cos + ağırlıklı cos | 49.1 ± 0.4 | 78.6 ± 0.5 | 58.8 ± 0.3 | 63.6 ± 0.3 |
| Hibrit · BM25 + cos + sorguya bağlı K | 49.6 ± 0.4 | 79.2 ± 0.3 | 59.4 ± 0.3 | 64.2 ± 0.2 |
| Hibrit · BM25 + cos + işaretli K | 49.6 ± 0.2 | 79.4 ± 0.3 | 59.5 ± 0.1 | 64.3 ± 0.1 |
| RRF · BM25 + cos | 44.0 ± 0.1 | 75.4 ± 0.9 | 54.3 ± 0.2 | 59.4 ± 0.3 |
| RRF · BM25 + cos + K | 45.8 ± 0.3 | 73.8 ± 0.4 | 55.0 ± 0.4 | 59.5 ± 0.4 |

## Alt-kelime · sıfırdan, birlikte eğitilmiş — XQuAD-R (alan dışı)

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 70.9 ± 0.0 | 91.4 ± 0.0 | 78.4 ± 0.0 | 81.6 ± 0.0 |
| Anlamsal · cos | 50.8 ± 0.7 | 75.8 ± 0.6 | 59.0 ± 0.7 | 63.0 ± 0.6 |
| Anlamsal · cos² (faz yok) | 49.7 ± 0.6 | 72.8 ± 0.7 | 57.3 ± 0.7 | 61.0 ± 0.7 |
| Anlamsal · faz çekirdeği K | 49.7 ± 0.5 | 72.9 ± 0.8 | 57.3 ± 0.7 | 61.0 ± 0.6 |
| Anlamsal · ağırlıklı cos | 50.4 ± 0.6 | 75.2 ± 0.7 | 58.5 ± 0.8 | 62.5 ± 0.8 |
| Anlamsal · sorguya bağlı K | 49.7 ± 0.3 | 72.9 ± 0.7 | 57.2 ± 0.5 | 61.0 ± 0.5 |
| Anlamsal · işaretli K | 50.0 ± 0.5 | 73.1 ± 0.7 | 57.5 ± 0.7 | 61.3 ± 0.6 |
| Hibrit · BM25 + cos | 70.8 ± 0.8 | 91.0 ± 0.7 | 77.9 ± 0.7 | 81.1 ± 0.6 |
| Hibrit · BM25 + cos + cos² | 70.8 ± 0.3 | 91.6 ± 0.2 | 78.1 ± 0.3 | 81.4 ± 0.3 |
| Hibrit · BM25 + cos + K | 70.8 ± 0.1 | 91.3 ± 0.1 | 77.9 ± 0.1 | 81.2 ± 0.1 |
| Hibrit · BM25 + cos + ağırlıklı cos | 70.3 ± 0.4 | 90.6 ± 0.5 | 77.4 ± 0.3 | 80.6 ± 0.3 |
| Hibrit · BM25 + cos + sorguya bağlı K | 70.9 ± 0.1 | 91.5 ± 0.3 | 78.1 ± 0.2 | 81.4 ± 0.2 |
| Hibrit · BM25 + cos + işaretli K | 70.8 ± 0.5 | 91.0 ± 0.4 | 77.9 ± 0.4 | 81.1 ± 0.4 |
| RRF · BM25 + cos | 60.2 ± 1.1 | 86.9 ± 0.3 | 69.3 ± 0.7 | 73.6 ± 0.6 |
| RRF · BM25 + cos + K | 57.9 ± 0.7 | 81.8 ± 0.4 | 66.2 ± 0.5 | 70.0 ± 0.4 |

## multilingual-e5-base · güçlü, dondurulmuş — TQuAD-S test (alan içi)

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 45.0 ± 0.0 | 75.8 ± 0.0 | 54.8 ± 0.0 | 59.9 ± 0.0 |
| Anlamsal · cos | 41.2 ± 0.0 | 77.4 ± 0.0 | 52.7 ± 0.0 | 58.6 ± 0.0 |
| Anlamsal · cos² (faz yok) | 41.2 ± 0.0 | 77.4 ± 0.0 | 52.7 ± 0.0 | 58.6 ± 0.0 |
| Anlamsal · faz çekirdeği K | 41.1 ± 0.2 | 77.5 ± 0.2 | 52.7 ± 0.1 | 58.6 ± 0.1 |
| Anlamsal · ağırlıklı cos | 41.5 ± 0.1 | 77.8 ± 0.1 | 53.1 ± 0.1 | 59.0 ± 0.0 |
| Anlamsal · çok başlı K (H = 4) | 41.3 ± 0.1 | 77.6 ± 0.1 | 52.8 ± 0.1 | 58.7 ± 0.1 |
| Anlamsal · sorguya bağlı K | 41.4 ± 0.3 | 77.3 ± 0.1 | 52.9 ± 0.3 | 58.7 ± 0.2 |
| Anlamsal · işaretli K | 41.2 ± 0.0 | 77.4 ± 0.0 | 52.7 ± 0.0 | 58.6 ± 0.0 |
| Hibrit · BM25 + cos | 47.7 ± 0.0 | 81.4 ± 0.0 | 58.6 ± 0.0 | 64.1 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 47.7 ± 0.0 | 81.7 ± 0.0 | 58.7 ± 0.0 | 64.2 ± 0.0 |
| Hibrit · BM25 + cos + K | 47.7 ± 0.1 | 81.6 ± 0.0 | 58.7 ± 0.1 | 64.2 ± 0.1 |
| Hibrit · BM25 + cos + ağırlıklı cos | 48.1 ± 0.1 | 81.4 ± 0.1 | 58.9 ± 0.0 | 64.4 ± 0.1 |
| Hibrit · BM25 + cos + çok başlı K | 47.7 ± 0.1 | 81.6 ± 0.0 | 58.7 ± 0.1 | 64.2 ± 0.0 |
| Hibrit · BM25 + cos + sorguya bağlı K | 47.9 ± 0.3 | 81.7 ± 0.1 | 58.8 ± 0.2 | 64.3 ± 0.2 |
| Hibrit · BM25 + cos + işaretli K | 47.7 ± 0.0 | 81.7 ± 0.0 | 58.7 ± 0.0 | 64.2 ± 0.0 |
| RRF · BM25 + cos | 42.2 ± 0.0 | 80.2 ± 0.0 | 54.8 ± 0.0 | 61.0 ± 0.0 |
| RRF · BM25 + cos + K | 43.1 ± 0.1 | 81.1 ± 0.1 | 55.4 ± 0.0 | 61.6 ± 0.0 |

## multilingual-e5-base · güçlü, dondurulmuş — XQuAD-R (alan dışı)

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 70.9 ± 0.0 | 91.4 ± 0.0 | 78.4 ± 0.0 | 81.6 ± 0.0 |
| Anlamsal · cos | 74.2 ± 0.0 | 95.6 ± 0.0 | 82.1 ± 0.0 | 85.4 ± 0.0 |
| Anlamsal · cos² (faz yok) | 74.2 ± 0.0 | 95.6 ± 0.0 | 82.1 ± 0.0 | 85.4 ± 0.0 |
| Anlamsal · faz çekirdeği K | 74.1 ± 0.1 | 95.7 ± 0.1 | 82.1 ± 0.0 | 85.4 ± 0.0 |
| Anlamsal · ağırlıklı cos | 74.6 ± 0.1 | 95.6 ± 0.0 | 82.4 ± 0.1 | 85.7 ± 0.1 |
| Anlamsal · çok başlı K (H = 4) | 74.2 ± 0.1 | 95.6 ± 0.0 | 82.1 ± 0.1 | 85.4 ± 0.1 |
| Anlamsal · sorguya bağlı K | 74.2 ± 0.0 | 95.6 ± 0.0 | 82.1 ± 0.0 | 85.5 ± 0.0 |
| Anlamsal · işaretli K | 74.2 ± 0.0 | 95.6 ± 0.0 | 82.1 ± 0.0 | 85.4 ± 0.0 |
| Hibrit · BM25 + cos | 77.2 ± 0.0 | 95.8 ± 0.0 | 83.9 ± 0.0 | 86.8 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 77.4 ± 0.0 | 95.9 ± 0.0 | 84.0 ± 0.0 | 86.9 ± 0.0 |
| Hibrit · BM25 + cos + K | 77.4 ± 0.1 | 95.9 ± 0.1 | 84.0 ± 0.1 | 86.9 ± 0.1 |
| Hibrit · BM25 + cos + ağırlıklı cos | 77.1 ± 0.1 | 95.9 ± 0.0 | 83.8 ± 0.0 | 86.8 ± 0.0 |
| Hibrit · BM25 + cos + çok başlı K | 77.6 ± 0.0 | 95.9 ± 0.1 | 84.1 ± 0.0 | 87.0 ± 0.0 |
| Hibrit · BM25 + cos + sorguya bağlı K | 77.5 ± 0.0 | 95.9 ± 0.0 | 84.0 ± 0.0 | 87.0 ± 0.0 |
| Hibrit · BM25 + cos + işaretli K | 77.4 ± 0.0 | 95.9 ± 0.0 | 84.0 ± 0.0 | 86.9 ± 0.0 |
| RRF · BM25 + cos | 71.7 ± 0.0 | 94.8 ± 0.0 | 80.7 ± 0.0 | 84.2 ± 0.0 |
| RRF · BM25 + cos + K | 75.9 ± 0.1 | 96.0 ± 0.0 | 83.0 ± 0.0 | 86.2 ± 0.0 |

## Anlamlılık testleri

Tohum ortalamalı sorgu başına metrikler; Δ = A − B; %95 bootstrap güven aralığı; işaret-çevirme permütasyon testi; Holm düzeltmesi.

| Rejim | Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |
|---|---|---|---|---:|---|---:|
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Tam sistem − yalnız anlamsal arama | +27.67 | [+25.67, +29.69] | 0.0009 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.39 | [+0.01, +0.79] | 0.3276 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.07 | [+0.01, +0.16] | 0.3276 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.39 | [+0.01, +0.79] | 0.3276 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Tek başına K − cos | -0.02 | [-0.27, +0.23] | 0.8621 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Çok başlı K − temel K | -0.04 | [-0.10, +0.02] | 0.6410 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Sorguya bağlı K − temel K | +0.15 | [-0.09, +0.39] | 0.6410 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | İşaretli K − temel K | -0.07 | [-0.16, +0.00] | 0.3580 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Anlamsal aramanın BM25'e katkısı | +0.38 | [+0.07, +0.71] | 0.1376 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Tam sistem − yalnız anlamsal arama | +29.07 | [+26.70, +31.50] | 0.0009 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Faz çekirdeğinin hibrite katkısı | -0.27 | [-0.76, +0.21] | 1.0000 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.02 | [-0.19, +0.16] | 1.0000 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Faz çekirdeği − ağırlıklı cos | -0.27 | [-0.76, +0.21] | 1.0000 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Tek başına K − cos | -0.16 | [-0.64, +0.31] | 1.0000 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Çok başlı K − temel K | -0.04 | [-0.19, +0.08] | 1.0000 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Sorguya bağlı K − temel K | +0.54 | [+0.19, +0.95] | 0.0344 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | İşaretli K − temel K | -0.06 | [-0.16, +0.02] | 1.0000 |
| LSA · zayıf, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Anlamsal aramanın BM25'e katkısı | -0.12 | [-0.62, +0.37] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Tam sistem − yalnız anlamsal arama | +43.57 | [+41.17, +45.92] | 0.0009 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Faz çekirdeğinin hibrite katkısı | -0.78 | [-1.17, -0.42] | 0.0016 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | -0.01 | [-0.09, +0.07] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Faz çekirdeği − ağırlıklı cos | -0.78 | [-1.17, -0.42] | 0.0016 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Tek başına K − cos | +0.03 | [-0.30, +0.36] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Çok başlı K − temel K | +0.03 | [-0.01, +0.08] | 0.9195 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Sorguya bağlı K − temel K | +0.12 | [-0.03, +0.29] | 0.6634 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | İşaretli K − temel K | -0.01 | [-0.07, +0.05] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Anlamsal aramanın BM25'e katkısı | -0.29 | [-0.61, +0.02] | 0.4110 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Tam sistem − yalnız anlamsal arama | +36.46 | [+33.64, +39.25] | 0.0009 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Faz çekirdeğinin hibrite katkısı | -0.28 | [-0.59, -0.06] | 0.9751 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Öğrenilen fazların katkısı (K − cos²) | +0.06 | [+0.00, +0.14] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Faz çekirdeği − ağırlıklı cos | -0.28 | [-0.59, -0.06] | 0.9751 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Tek başına K − cos | -0.14 | [-0.73, +0.48] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Çok başlı K − temel K | +0.00 | [+0.00, +0.00] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Sorguya bağlı K − temel K | +0.11 | [+0.00, +0.28] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | İşaretli K − temel K | -0.03 | [-0.08, +0.00] | 1.0000 |
| LSA · zayıf, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Anlamsal aramanın BM25'e katkısı | +0.17 | [-0.25, +0.59] | 1.0000 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | Tam sistem − yalnız anlamsal arama | +13.14 | [+11.70, +14.57] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.90 | [+0.52, +1.29] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.14 | [-0.04, +0.33] | 0.4077 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.77 | [+0.38, +1.16] | 0.0010 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | Tek başına K − cos | +0.69 | [-0.02, +1.40] | 0.2284 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | Sorguya bağlı K − temel K | -0.12 | [-0.29, +0.05] | 0.4077 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | İşaretli K − temel K | -0.06 | [-0.27, +0.15] | 0.5701 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | MRR@10 | Anlamsal aramanın BM25'e katkısı | +3.80 | [+3.01, +4.59] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | Tam sistem − yalnız anlamsal arama | +14.80 | [+13.16, +16.49] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | Faz çekirdeğinin hibrite katkısı | +0.58 | [+0.04, +1.11] | 0.2135 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | Öğrenilen fazların katkısı (K − cos²) | +0.10 | [-0.16, +0.37] | 1.0000 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | Faz çekirdeği − ağırlıklı cos | +0.60 | [+0.10, +1.09] | 0.1608 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | Tek başına K − cos | +1.05 | [+0.08, +2.06] | 0.2135 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | Sorguya bağlı K − temel K | +0.02 | [-0.25, +0.29] | 1.0000 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | İşaretli K − temel K | +0.16 | [-0.12, +0.45] | 0.9845 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | TQuAD-S test (alan içi) | R@10 | Anlamsal aramanın BM25'e katkısı | +2.86 | [+1.85, +3.89] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | Tam sistem − yalnız anlamsal arama | +18.97 | [+17.35, +20.63] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.05 | [-0.39, +0.50] | 1.0000 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | -0.15 | [-0.34, +0.04] | 0.5031 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.50 | [+0.04, +0.97] | 0.2214 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | Tek başına K − cos | -1.66 | [-2.64, -0.68] | 0.0070 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | Sorguya bağlı K − temel K | +0.16 | [-0.02, +0.35] | 0.3680 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | İşaretli K − temel K | -0.05 | [-0.25, +0.15] | 1.0000 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | MRR@10 | Anlamsal aramanın BM25'e katkısı | -0.56 | [-1.33, +0.19] | 0.5031 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | Tam sistem − yalnız anlamsal arama | +15.54 | [+13.77, +17.37] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | Faz çekirdeğinin hibrite katkısı | +0.28 | [-0.25, +0.82] | 0.7283 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.31 | [-0.59, -0.03] | 0.2400 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | Faz çekirdeği − ağırlıklı cos | +0.68 | [+0.11, +1.27] | 0.1512 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | Tek başına K − cos | -2.84 | [-4.14, -1.60] | 0.0008 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | Sorguya bağlı K − temel K | +0.20 | [-0.06, +0.48] | 0.6266 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | İşaretli K − temel K | -0.28 | [-0.56, -0.03] | 0.2400 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | XQuAD-R (alan dışı) | R@10 | Anlamsal aramanın BM25'e katkısı | -0.37 | [-1.15, +0.42] | 0.7283 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Tam sistem − yalnız anlamsal arama | +5.99 | [+4.83, +7.15] | 0.0009 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.02 | [-0.16, +0.19] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | -0.04 | [-0.17, +0.08] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Faz çekirdeği − ağırlıklı cos | -0.28 | [-0.55, -0.01] | 0.2460 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Tek başına K − cos | -0.01 | [-0.14, +0.11] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Çok başlı K − temel K | +0.04 | [-0.07, +0.15] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Sorguya bağlı K − temel K | +0.18 | [+0.06, +0.30] | 0.0252 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | İşaretli K − temel K | +0.04 | [-0.08, +0.17] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | MRR@10 | Anlamsal aramanın BM25'e katkısı | +3.81 | [+2.77, +4.85] | 0.0009 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Tam sistem − yalnız anlamsal arama | +4.18 | [+2.68, +5.70] | 0.0009 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Faz çekirdeğinin hibrite katkısı | +0.16 | [-0.00, +0.39] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.08 | [-0.19, +0.00] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Faz çekirdeği − ağırlıklı cos | +0.14 | [-0.16, +0.45] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Tek başına K − cos | +0.12 | [-0.16, +0.43] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Çok başlı K − temel K | +0.02 | [-0.04, +0.08] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Sorguya bağlı K − temel K | +0.14 | [-0.00, +0.31] | 0.7888 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | İşaretli K − temel K | +0.08 | [+0.00, +0.19] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | TQuAD-S test (alan içi) | R@10 | Anlamsal aramanın BM25'e katkısı | +5.62 | [+4.39, +6.86] | 0.0009 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Tam sistem − yalnız anlamsal arama | +1.91 | [+0.83, +3.00] | 0.0064 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.14 | [+0.03, +0.28] | 0.1197 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.01 | [-0.10, +0.11] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.18 | [+0.03, +0.36] | 0.1878 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Tek başına K − cos | -0.04 | [-0.22, +0.14] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Çok başlı K − temel K | +0.06 | [-0.02, +0.15] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Sorguya bağlı K − temel K | +0.01 | [-0.08, +0.11] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | İşaretli K − temel K | -0.01 | [-0.11, +0.10] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | MRR@10 | Anlamsal aramanın BM25'e katkısı | +5.45 | [+4.38, +6.57] | 0.0009 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Tam sistem − yalnız anlamsal arama | +0.25 | [-0.73, +1.21] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Faz çekirdeğinin hibrite katkısı | +0.08 | [+0.00, +0.23] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.08 | [-0.23, +0.00] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Faz çekirdeği − ağırlıklı cos | -0.00 | [-0.17, +0.17] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Tek başına K − cos | +0.08 | [-0.06, +0.25] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Çok başlı K − temel K | +0.00 | [-0.08, +0.08] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Sorguya bağlı K − temel K | +0.08 | [+0.00, +0.23] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | İşaretli K − temel K | +0.08 | [+0.00, +0.23] | 1.0000 |
| multilingual-e5-base · güçlü, dondurulmuş | XQuAD-R (alan dışı) | R@10 | Anlamsal aramanın BM25'e katkısı | +4.39 | [+3.29, +5.66] | 0.0009 |

## Öğrenilen fazlar

R̄ = |ortalama e^{jθ}|. R̄ ≈ 1 ise tüm fazlar aynı yöndedir ve K pratikte cos²'ye eşittir (global faz kayması skoru değiştirmez).

| Rejim | Yöntem | R̄ (ort.) | yıkıcı boyut oranı (|Δθ| > π/2) |
|---|---|---:|---:|
| LSA · zayıf, dondurulmuş | phase | 0.887 | 0.003 |
| LSA · zayıf, dondurulmuş | signed | 0.912 | 0.000 |
| LSA · zayıf, dondurulmuş | qphase | 0.989 | 0.000 |
| LSA · zayıf, dondurulmuş | multiphase | 0.818 | 0.050 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | phase | 1.000 | 0.000 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | signed | 1.000 | 0.000 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | qphase | 0.997 | 0.000 |
| multilingual-e5-base · güçlü, dondurulmuş | phase | 0.970 | 0.000 |
| multilingual-e5-base · güçlü, dondurulmuş | signed | 1.000 | 0.000 |
| multilingual-e5-base · güçlü, dondurulmuş | qphase | 0.995 | 0.000 |
| multilingual-e5-base · güçlü, dondurulmuş | multiphase | 0.971 | 0.000 |

## Füzyon ağırlıkları (α BM25, β cos, γ üçüncü bileşen; tohum ortalaması)

| Rejim | Hibrit | α | β | γ |
|---|---|---:|---:|---:|
| LSA · zayıf, dondurulmuş | Hibrit · BM25 + cos | 0.90 | 0.10 |  |
| LSA · zayıf, dondurulmuş | Hibrit · BM25 + cos + cos² | 0.90 | 0.00 | 0.10 |
| LSA · zayıf, dondurulmuş | Hibrit · BM25 + cos + K | 0.90 | 0.00 | 0.10 |
| LSA · zayıf, dondurulmuş | Hibrit · BM25 + cos + ağırlıklı cos | 0.90 | 0.10 | 0.00 |
| LSA · zayıf, dondurulmuş | Hibrit · BM25 + cos + çok başlı K | 0.90 | 0.00 | 0.10 |
| LSA · zayıf, dondurulmuş | Hibrit · BM25 + cos + sorguya bağlı K | 0.90 | 0.00 | 0.10 |
| LSA · zayıf, dondurulmuş | Hibrit · BM25 + cos + işaretli K | 0.90 | 0.00 | 0.10 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | Hibrit · BM25 + cos | 0.40 | 0.60 |  |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | Hibrit · BM25 + cos + K | 0.40 | 0.30 | 0.30 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | Hibrit · BM25 + cos + işaretli K | 0.37 | 0.47 | 0.17 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | Hibrit · BM25 + cos + cos² | 0.50 | 0.07 | 0.43 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | Hibrit · BM25 + cos + sorguya bağlı K | 0.47 | 0.20 | 0.33 |
| Alt-kelime · sıfırdan, birlikte eğitilmiş | Hibrit · BM25 + cos + ağırlıklı cos | 0.33 | 0.17 | 0.50 |
| multilingual-e5-base · güçlü, dondurulmuş | Hibrit · BM25 + cos | 0.30 | 0.70 |  |
| multilingual-e5-base · güçlü, dondurulmuş | Hibrit · BM25 + cos + cos² | 0.30 | 0.10 | 0.60 |
| multilingual-e5-base · güçlü, dondurulmuş | Hibrit · BM25 + cos + K | 0.30 | 0.23 | 0.47 |
| multilingual-e5-base · güçlü, dondurulmuş | Hibrit · BM25 + cos + ağırlıklı cos | 0.30 | 0.17 | 0.53 |
| multilingual-e5-base · güçlü, dondurulmuş | Hibrit · BM25 + cos + çok başlı K | 0.30 | 0.03 | 0.67 |
| multilingual-e5-base · güçlü, dondurulmuş | Hibrit · BM25 + cos + sorguya bağlı K | 0.30 | 0.07 | 0.63 |
| multilingual-e5-base · güçlü, dondurulmuş | Hibrit · BM25 + cos + işaretli K | 0.30 | 0.10 | 0.60 |

## Puanlama gecikmesi (yüksüz ölçüm, kodlama hariç)

`scripts/latency_bench.py`: 1619 soru × 9222 cümle, d = 256, 1 iş parçacığı, tekrarların medyanı. BM25: 0.058 ms/soru.

| Puanlayıcı | ms/soru | cos'a göre |
|---|---:|---:|
| cos | 0.0504 | 1.00× |
| phase0 | 0.1125 | 2.23× |
| phase | 0.1144 | 2.27× |
| wcos | 0.0600 | 1.19× |
| multiphase | 0.4692 | 9.30× |
| qphase | 0.1398 | 2.77× |
| signed | 0.1367 | 2.71× |
