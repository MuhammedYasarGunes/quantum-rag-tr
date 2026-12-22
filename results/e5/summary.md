# Sonuçlar — kodlayıcı: `st:intfloat/multilingual-e5-base`

Tohumlar: [0, 1, 2]. Değerler: ortalama ± std (tohumlar arası), yüzde. Füzyon ağırlıkları `tquad-s/val` üzerinde seçildi.

## tquad-s/val

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 52.6 ± 0.0 | 78.1 ± 0.0 | 60.9 ± 0.0 | 65.1 ± 0.0 |
| Anlamsal · cos | 49.0 ± 0.0 | 77.4 ± 0.0 | 58.5 ± 0.0 | 63.1 ± 0.0 |
| Anlamsal · cos² (faz yok) | 49.0 ± 0.0 | 77.4 ± 0.0 | 58.5 ± 0.0 | 63.1 ± 0.0 |
| Anlamsal · faz çekirdeği K | 49.1 ± 0.1 | 77.4 ± 0.2 | 58.5 ± 0.0 | 63.1 ± 0.1 |
| Anlamsal · ağırlıklı cos | 49.2 ± 0.1 | 77.8 ± 0.2 | 58.7 ± 0.0 | 63.4 ± 0.1 |
| Anlamsal · çok başlı K (H = 4) | 49.1 ± 0.1 | 77.4 ± 0.1 | 58.5 ± 0.0 | 63.1 ± 0.0 |
| Anlamsal · sorguya bağlı K | 49.1 ± 0.2 | 77.3 ± 0.1 | 58.5 ± 0.0 | 63.1 ± 0.0 |
| Anlamsal · işaretli K | 49.0 ± 0.0 | 77.4 ± 0.0 | 58.5 ± 0.0 | 63.1 ± 0.0 |
| Hibrit · BM25 + cos | 57.3 ± 0.0 | 83.2 ± 0.0 | 65.6 ± 0.0 | 69.8 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 57.8 ± 0.0 | 83.0 ± 0.0 | 65.7 ± 0.0 | 69.9 ± 0.0 |
| Hibrit · BM25 + cos + K | 57.7 ± 0.1 | 83.0 ± 0.1 | 65.8 ± 0.0 | 69.9 ± 0.0 |
| Hibrit · BM25 + cos + ağırlıklı cos | 57.5 ± 0.0 | 83.3 ± 0.1 | 65.8 ± 0.0 | 70.0 ± 0.0 |
| Hibrit · BM25 + cos + çok başlı K | 57.8 ± 0.1 | 82.9 ± 0.1 | 65.8 ± 0.0 | 69.9 ± 0.0 |
| Hibrit · BM25 + cos + sorguya bağlı K | 57.8 ± 0.0 | 83.1 ± 0.2 | 65.8 ± 0.1 | 70.0 ± 0.1 |
| Hibrit · BM25 + cos + işaretli K | 57.8 ± 0.0 | 83.0 ± 0.0 | 65.7 ± 0.0 | 69.9 ± 0.0 |
| RRF · BM25 + cos | 53.0 ± 0.0 | 82.4 ± 0.0 | 62.7 ± 0.0 | 67.5 ± 0.0 |
| RRF · BM25 + cos + K | 53.2 ± 0.1 | 81.5 ± 0.1 | 62.6 ± 0.0 | 67.2 ± 0.0 |

## tquad-s/test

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

## xquad-r/test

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

## Anlamlılık testleri (tohum ortalamalı, eşleştirilmiş)

Δ = A − B (yüzde puan), %95 bootstrap GA, işaret-çevirme permütasyon p, Holm düzeltmeli p.

| Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |
|---|---|---|---:|---|---:|
| tquad-s/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +5.99 | [+4.83, +7.15] | 0.0009 |
| tquad-s/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.02 | [-0.16, +0.19] | 1.0000 |
| tquad-s/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | -0.04 | [-0.17, +0.08] | 1.0000 |
| tquad-s/test | MRR@10 | Faz çekirdeği − ağırlıklı cos | -0.28 | [-0.55, -0.01] | 0.2460 |
| tquad-s/test | MRR@10 | Tek başına K − cos | -0.01 | [-0.14, +0.11] | 1.0000 |
| tquad-s/test | MRR@10 | Çok başlı K − temel K | +0.04 | [-0.07, +0.15] | 1.0000 |
| tquad-s/test | MRR@10 | Sorguya bağlı K − temel K | +0.18 | [+0.06, +0.30] | 0.0252 |
| tquad-s/test | MRR@10 | İşaretli K − temel K | +0.04 | [-0.08, +0.17] | 1.0000 |
| tquad-s/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | +3.81 | [+2.77, +4.85] | 0.0009 |
| tquad-s/test | R@10 | Tam sistem − yalnız anlamsal arama | +4.18 | [+2.68, +5.70] | 0.0009 |
| tquad-s/test | R@10 | Faz çekirdeğinin hibrite katkısı | +0.16 | [-0.00, +0.39] | 1.0000 |
| tquad-s/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.08 | [-0.19, +0.00] | 1.0000 |
| tquad-s/test | R@10 | Faz çekirdeği − ağırlıklı cos | +0.14 | [-0.16, +0.45] | 1.0000 |
| tquad-s/test | R@10 | Tek başına K − cos | +0.12 | [-0.16, +0.43] | 1.0000 |
| tquad-s/test | R@10 | Çok başlı K − temel K | +0.02 | [-0.04, +0.08] | 1.0000 |
| tquad-s/test | R@10 | Sorguya bağlı K − temel K | +0.14 | [-0.00, +0.31] | 0.7888 |
| tquad-s/test | R@10 | İşaretli K − temel K | +0.08 | [+0.00, +0.19] | 1.0000 |
| tquad-s/test | R@10 | Anlamsal aramanın BM25'e katkısı | +5.62 | [+4.39, +6.86] | 0.0009 |
| xquad-r/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +1.91 | [+0.83, +3.00] | 0.0064 |
| xquad-r/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.14 | [+0.03, +0.28] | 0.1197 |
| xquad-r/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.01 | [-0.10, +0.11] | 1.0000 |
| xquad-r/test | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.18 | [+0.03, +0.36] | 0.1878 |
| xquad-r/test | MRR@10 | Tek başına K − cos | -0.04 | [-0.22, +0.14] | 1.0000 |
| xquad-r/test | MRR@10 | Çok başlı K − temel K | +0.06 | [-0.02, +0.15] | 1.0000 |
| xquad-r/test | MRR@10 | Sorguya bağlı K − temel K | +0.01 | [-0.08, +0.11] | 1.0000 |
| xquad-r/test | MRR@10 | İşaretli K − temel K | -0.01 | [-0.11, +0.10] | 1.0000 |
| xquad-r/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | +5.45 | [+4.38, +6.57] | 0.0009 |
| xquad-r/test | R@10 | Tam sistem − yalnız anlamsal arama | +0.25 | [-0.73, +1.21] | 1.0000 |
| xquad-r/test | R@10 | Faz çekirdeğinin hibrite katkısı | +0.08 | [+0.00, +0.23] | 1.0000 |
| xquad-r/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.08 | [-0.23, +0.00] | 1.0000 |
| xquad-r/test | R@10 | Faz çekirdeği − ağırlıklı cos | -0.00 | [-0.17, +0.17] | 1.0000 |
| xquad-r/test | R@10 | Tek başına K − cos | +0.08 | [-0.06, +0.25] | 1.0000 |
| xquad-r/test | R@10 | Çok başlı K − temel K | +0.00 | [-0.08, +0.08] | 1.0000 |
| xquad-r/test | R@10 | Sorguya bağlı K − temel K | +0.08 | [+0.00, +0.23] | 1.0000 |
| xquad-r/test | R@10 | İşaretli K − temel K | +0.08 | [+0.00, +0.23] | 1.0000 |
| xquad-r/test | R@10 | Anlamsal aramanın BM25'e katkısı | +4.39 | [+3.29, +5.66] | 0.0009 |

## Puanlama gecikmesi (kodlama hariç, ms/soru)

| Puanlayıcı | ms/soru | cos'a göre |
|---|---:|---:|
| cos | 0.1775 | 1.00× |
| phase0 | 0.3649 | 2.06× |
| phase | 0.3674 | 2.07× |
| wcos | 0.2589 | 1.46× |
| multiphase | 1.6348 | 9.21× |
| qphase | 0.5360 | 3.02× |
| signed | 0.4979 | 2.81× |
