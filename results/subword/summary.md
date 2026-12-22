# Sonuçlar — kodlayıcı: `subword`

Tohumlar: [0, 1, 2]. Değerler: ortalama ± std (tohumlar arası), yüzde. Füzyon ağırlıkları `tquad-s/val` üzerinde seçildi.

## tquad-s/val

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 52.6 ± 0.0 | 78.1 ± 0.0 | 60.9 ± 0.0 | 65.1 ± 0.0 |
| Anlamsal · cos | 44.4 ± 0.8 | 69.6 ± 1.0 | 52.3 ± 0.9 | 56.4 ± 1.0 |
| Anlamsal · cos² (faz yok) | 45.3 ± 0.9 | 68.2 ± 0.8 | 52.6 ± 1.0 | 56.4 ± 0.9 |
| Anlamsal · faz çekirdeği K | 45.2 ± 0.9 | 68.2 ± 0.7 | 52.6 ± 1.0 | 56.4 ± 0.9 |
| Anlamsal · ağırlıklı cos | 44.5 ± 1.1 | 68.9 ± 1.1 | 52.2 ± 1.1 | 56.2 ± 1.1 |
| Anlamsal · sorguya bağlı K | 45.2 ± 1.1 | 68.1 ± 0.6 | 52.6 ± 1.1 | 56.3 ± 0.9 |
| Anlamsal · işaretli K | 45.0 ± 0.9 | 68.3 ± 0.5 | 52.5 ± 1.0 | 56.3 ± 0.9 |
| Hibrit · BM25 + cos | 55.4 ± 0.4 | 81.5 ± 0.2 | 64.2 ± 0.3 | 68.4 ± 0.3 |
| Hibrit · BM25 + cos + cos² | 57.0 ± 0.2 | 82.1 ± 0.4 | 65.2 ± 0.1 | 69.3 ± 0.0 |
| Hibrit · BM25 + cos + K | 56.9 ± 0.3 | 82.0 ± 0.2 | 65.2 ± 0.1 | 69.2 ± 0.0 |
| Hibrit · BM25 + cos + ağırlıklı cos | 55.5 ± 0.5 | 81.8 ± 0.3 | 64.3 ± 0.4 | 68.5 ± 0.3 |
| Hibrit · BM25 + cos + sorguya bağlı K | 57.0 ± 0.3 | 82.1 ± 0.3 | 65.3 ± 0.1 | 69.3 ± 0.0 |
| Hibrit · BM25 + cos + işaretli K | 57.0 ± 0.1 | 82.0 ± 0.1 | 65.1 ± 0.1 | 69.2 ± 0.1 |
| RRF · BM25 + cos | 49.3 ± 0.4 | 79.7 ± 0.4 | 59.7 ± 0.5 | 64.5 ± 0.5 |
| RRF · BM25 + cos + K | 51.2 ± 1.5 | 75.9 ± 0.2 | 59.6 ± 0.9 | 63.5 ± 0.7 |

## tquad-s/test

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

## xquad-r/test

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

## Anlamlılık testleri (tohum ortalamalı, eşleştirilmiş)

Δ = A − B (yüzde puan), %95 bootstrap GA, işaret-çevirme permütasyon p, Holm düzeltmeli p.

| Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |
|---|---|---|---:|---|---:|
| tquad-s/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +13.14 | [+11.70, +14.57] | 0.0008 |
| tquad-s/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.90 | [+0.52, +1.29] | 0.0008 |
| tquad-s/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.14 | [-0.04, +0.33] | 0.4077 |
| tquad-s/test | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.77 | [+0.38, +1.16] | 0.0010 |
| tquad-s/test | MRR@10 | Tek başına K − cos | +0.69 | [-0.02, +1.40] | 0.2284 |
| tquad-s/test | MRR@10 | Sorguya bağlı K − temel K | -0.12 | [-0.29, +0.05] | 0.4077 |
| tquad-s/test | MRR@10 | İşaretli K − temel K | -0.06 | [-0.27, +0.15] | 0.5701 |
| tquad-s/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | +3.80 | [+3.01, +4.59] | 0.0008 |
| tquad-s/test | R@10 | Tam sistem − yalnız anlamsal arama | +14.80 | [+13.16, +16.49] | 0.0008 |
| tquad-s/test | R@10 | Faz çekirdeğinin hibrite katkısı | +0.58 | [+0.04, +1.11] | 0.2135 |
| tquad-s/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | +0.10 | [-0.16, +0.37] | 1.0000 |
| tquad-s/test | R@10 | Faz çekirdeği − ağırlıklı cos | +0.60 | [+0.10, +1.09] | 0.1608 |
| tquad-s/test | R@10 | Tek başına K − cos | +1.05 | [+0.08, +2.06] | 0.2135 |
| tquad-s/test | R@10 | Sorguya bağlı K − temel K | +0.02 | [-0.25, +0.29] | 1.0000 |
| tquad-s/test | R@10 | İşaretli K − temel K | +0.16 | [-0.12, +0.45] | 0.9845 |
| tquad-s/test | R@10 | Anlamsal aramanın BM25'e katkısı | +2.86 | [+1.85, +3.89] | 0.0008 |
| xquad-r/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +18.97 | [+17.35, +20.63] | 0.0008 |
| xquad-r/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.05 | [-0.39, +0.50] | 1.0000 |
| xquad-r/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | -0.15 | [-0.34, +0.04] | 0.5031 |
| xquad-r/test | MRR@10 | Faz çekirdeği − ağırlıklı cos | +0.50 | [+0.04, +0.97] | 0.2214 |
| xquad-r/test | MRR@10 | Tek başına K − cos | -1.66 | [-2.64, -0.68] | 0.0070 |
| xquad-r/test | MRR@10 | Sorguya bağlı K − temel K | +0.16 | [-0.02, +0.35] | 0.3680 |
| xquad-r/test | MRR@10 | İşaretli K − temel K | -0.05 | [-0.25, +0.15] | 1.0000 |
| xquad-r/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | -0.56 | [-1.33, +0.19] | 0.5031 |
| xquad-r/test | R@10 | Tam sistem − yalnız anlamsal arama | +15.54 | [+13.77, +17.37] | 0.0008 |
| xquad-r/test | R@10 | Faz çekirdeğinin hibrite katkısı | +0.28 | [-0.25, +0.82] | 0.7283 |
| xquad-r/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | -0.31 | [-0.59, -0.03] | 0.2400 |
| xquad-r/test | R@10 | Faz çekirdeği − ağırlıklı cos | +0.68 | [+0.11, +1.27] | 0.1512 |
| xquad-r/test | R@10 | Tek başına K − cos | -2.84 | [-4.14, -1.60] | 0.0008 |
| xquad-r/test | R@10 | Sorguya bağlı K − temel K | +0.20 | [-0.06, +0.48] | 0.6266 |
| xquad-r/test | R@10 | İşaretli K − temel K | -0.28 | [-0.56, -0.03] | 0.2400 |
| xquad-r/test | R@10 | Anlamsal aramanın BM25'e katkısı | -0.37 | [-1.15, +0.42] | 0.7283 |

## Puanlama gecikmesi (kodlama hariç, ms/soru)

| Puanlayıcı | ms/soru | cos'a göre |
|---|---:|---:|
| cos | 0.0441 | 1.00× |
| phase | 0.1121 | 2.54× |
| signed | 0.1865 | 4.23× |
| phase0 | 0.1078 | 2.44× |
| qphase | 0.1121 | 2.54× |
| wcos | 0.0666 | 1.51× |
