# Sonuçlar — kodlayıcı: `lsa`

Tohumlar: [0, 1, 2]. Değerler: ortalama ± std (tohumlar arası), yüzde. Füzyon ağırlıkları `tquad-s/val` üzerinde seçildi.

## tquad-s/val

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 52.6 ± 0.0 | 78.1 ± 0.0 | 60.9 ± 0.0 | 65.1 ± 0.0 |
| Anlamsal · cos | 24.0 ± 0.0 | 48.1 ± 0.0 | 31.2 ± 0.0 | 35.2 ± 0.0 |
| Anlamsal · cos² (faz yok) | 24.0 ± 0.0 | 48.1 ± 0.0 | 31.2 ± 0.0 | 35.2 ± 0.0 |
| Anlamsal · faz çekirdeği K | 24.4 ± 0.5 | 48.1 ± 0.1 | 31.4 ± 0.2 | 35.4 ± 0.1 |
| Anlamsal · ağırlıklı cos | 25.3 ± 0.1 | 49.7 ± 0.1 | 32.4 ± 0.1 | 36.5 ± 0.1 |
| Anlamsal · çok başlı K (H = 4) | 24.4 ± 0.4 | 48.1 ± 0.1 | 31.3 ± 0.1 | 35.3 ± 0.1 |
| Anlamsal · sorguya bağlı K | 25.8 ± 0.3 | 50.1 ± 0.4 | 32.8 ± 0.1 | 36.9 ± 0.0 |
| Anlamsal · işaretli K | 24.4 ± 0.2 | 48.3 ± 0.1 | 31.4 ± 0.1 | 35.4 ± 0.1 |
| Hibrit · BM25 + cos | 53.0 ± 0.0 | 78.9 ± 0.0 | 61.5 ± 0.0 | 65.7 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 53.3 ± 0.0 | 79.4 ± 0.0 | 61.8 ± 0.0 | 66.0 ± 0.0 |
| Hibrit · BM25 + cos + K | 53.4 ± 0.1 | 79.4 ± 0.1 | 61.8 ± 0.1 | 66.1 ± 0.0 |
| Hibrit · BM25 + cos + ağırlıklı cos | 53.0 ± 0.0 | 78.9 ± 0.0 | 61.5 ± 0.0 | 65.7 ± 0.0 |
| Hibrit · BM25 + cos + çok başlı K | 53.4 ± 0.1 | 79.5 ± 0.1 | 61.8 ± 0.0 | 66.1 ± 0.0 |
| Hibrit · BM25 + cos + sorguya bağlı K | 53.6 ± 0.2 | 79.5 ± 0.0 | 62.1 ± 0.0 | 66.3 ± 0.0 |
| Hibrit · BM25 + cos + işaretli K | 53.3 ± 0.1 | 79.4 ± 0.0 | 61.7 ± 0.1 | 66.0 ± 0.0 |
| RRF · BM25 + cos | 37.2 ± 0.0 | 64.5 ± 0.0 | 45.8 ± 0.0 | 50.3 ± 0.0 |
| RRF · BM25 + cos + K | 35.1 ± 0.2 | 59.0 ± 0.2 | 42.4 ± 0.0 | 46.3 ± 0.0 |

## tquad-s/test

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

## xquad-r/test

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

## Anlamlılık testleri (tohum ortalamalı, eşleştirilmiş)

Δ = A − B (yüzde puan), %95 bootstrap GA, işaret-çevirme permütasyon p, Holm düzeltmeli p.

| Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |
|---|---|---|---:|---|---:|
| tquad-s/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +27.67 | [+25.67, +29.69] | 0.0009 |
| tquad-s/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.39 | [+0.01, +0.79] | 0.3276 |
| tquad-s/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.07 | [+0.01, +0.16] | 0.3276 |
| tquad-s/test | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.39 | [+0.01, +0.79] | 0.3276 |
| tquad-s/test | MRR@10 | Tek başına K − cos | -0.02 | [-0.27, +0.23] | 0.8621 |
| tquad-s/test | MRR@10 | Çok başlı K − temel K | -0.04 | [-0.10, +0.02] | 0.6410 |
| tquad-s/test | MRR@10 | Sorguya bağlı K − temel K | +0.15 | [-0.09, +0.39] | 0.6410 |
| tquad-s/test | MRR@10 | İşaretli K − temel K | -0.07 | [-0.16, +0.00] | 0.3580 |
| tquad-s/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | +0.38 | [+0.07, +0.71] | 0.1376 |
| tquad-s/test | R@10 | Tam sistem − yalnız anlamsal arama | +29.07 | [+26.70, +31.50] | 0.0009 |
| tquad-s/test | R@10 | Faz çekirdeğinin hibrite katkısı | -0.27 | [-0.76, +0.21] | 1.0000 |
| tquad-s/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.02 | [-0.19, +0.16] | 1.0000 |
| tquad-s/test | R@10 | Faz çekirdeği − ağırlıklı cos | -0.27 | [-0.76, +0.21] | 1.0000 |
| tquad-s/test | R@10 | Tek başına K − cos | -0.16 | [-0.64, +0.31] | 1.0000 |
| tquad-s/test | R@10 | Çok başlı K − temel K | -0.04 | [-0.19, +0.08] | 1.0000 |
| tquad-s/test | R@10 | Sorguya bağlı K − temel K | +0.54 | [+0.19, +0.95] | 0.0344 |
| tquad-s/test | R@10 | İşaretli K − temel K | -0.06 | [-0.16, +0.02] | 1.0000 |
| tquad-s/test | R@10 | Anlamsal aramanın BM25'e katkısı | -0.12 | [-0.62, +0.37] | 1.0000 |
| xquad-r/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +43.57 | [+41.17, +45.92] | 0.0009 |
| xquad-r/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | -0.78 | [-1.17, -0.42] | 0.0016 |
| xquad-r/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | -0.01 | [-0.09, +0.07] | 1.0000 |
| xquad-r/test | MRR@10 | Faz çekirdeği − ağırlıklı cos | -0.78 | [-1.17, -0.42] | 0.0016 |
| xquad-r/test | MRR@10 | Tek başına K − cos | +0.03 | [-0.30, +0.36] | 1.0000 |
| xquad-r/test | MRR@10 | Çok başlı K − temel K | +0.03 | [-0.01, +0.08] | 0.9195 |
| xquad-r/test | MRR@10 | Sorguya bağlı K − temel K | +0.12 | [-0.03, +0.29] | 0.6634 |
| xquad-r/test | MRR@10 | İşaretli K − temel K | -0.01 | [-0.07, +0.05] | 1.0000 |
| xquad-r/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | -0.29 | [-0.61, +0.02] | 0.4110 |
| xquad-r/test | R@10 | Tam sistem − yalnız anlamsal arama | +36.46 | [+33.64, +39.25] | 0.0009 |
| xquad-r/test | R@10 | Faz çekirdeğinin hibrite katkısı | -0.28 | [-0.59, -0.06] | 0.9751 |
| xquad-r/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | +0.06 | [+0.00, +0.14] | 1.0000 |
| xquad-r/test | R@10 | Faz çekirdeği − ağırlıklı cos | -0.28 | [-0.59, -0.06] | 0.9751 |
| xquad-r/test | R@10 | Tek başına K − cos | -0.14 | [-0.73, +0.48] | 1.0000 |
| xquad-r/test | R@10 | Çok başlı K − temel K | +0.00 | [+0.00, +0.00] | 1.0000 |
| xquad-r/test | R@10 | Sorguya bağlı K − temel K | +0.11 | [+0.00, +0.28] | 1.0000 |
| xquad-r/test | R@10 | İşaretli K − temel K | -0.03 | [-0.08, +0.00] | 1.0000 |
| xquad-r/test | R@10 | Anlamsal aramanın BM25'e katkısı | +0.17 | [-0.25, +0.59] | 1.0000 |

## Puanlama gecikmesi (kodlama hariç, ms/soru)

| Puanlayıcı | ms/soru | cos'a göre |
|---|---:|---:|
| cos | 0.0771 | 1.00× |
| phase0 | 0.1940 | 2.52× |
| phase | 0.2116 | 2.75× |
| wcos | 0.0815 | 1.06× |
| multiphase | 0.8415 | 10.91× |
| qphase | 0.1907 | 2.47× |
| signed | 0.2393 | 3.10× |
