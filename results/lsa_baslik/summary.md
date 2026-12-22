# Sonuçlar — kodlayıcı: `lsa`

Tohumlar: [0, 1, 2]. Değerler: ortalama ± std (tohumlar arası), yüzde. Füzyon ağırlıkları `tquad-s+baslik/val` üzerinde seçildi.

## tquad-s+baslik/val

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 58.8 ± 0.0 | 83.1 ± 0.0 | 67.0 ± 0.0 | 70.9 ± 0.0 |
| Anlamsal · cos | 25.6 ± 0.0 | 51.8 ± 0.0 | 33.2 ± 0.0 | 37.6 ± 0.0 |
| Anlamsal · cos² (faz yok) | 25.6 ± 0.0 | 51.8 ± 0.0 | 33.2 ± 0.0 | 37.6 ± 0.0 |
| Anlamsal · faz çekirdeği K | 26.0 ± 0.3 | 51.7 ± 0.3 | 33.4 ± 0.2 | 37.7 ± 0.1 |
| Hibrit · BM25 + cos | 59.1 ± 0.0 | 83.2 ± 0.0 | 67.2 ± 0.0 | 71.1 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 59.1 ± 0.0 | 83.2 ± 0.0 | 67.2 ± 0.0 | 71.1 ± 0.0 |
| Hibrit · BM25 + cos + K | 59.1 ± 0.0 | 83.2 ± 0.0 | 67.2 ± 0.0 | 71.1 ± 0.0 |
| RRF · BM25 + cos | 37.2 ± 0.0 | 67.9 ± 0.0 | 46.4 ± 0.0 | 51.5 ± 0.0 |
| RRF · BM25 + cos + K | 34.9 ± 0.3 | 61.4 ± 0.2 | 42.8 ± 0.3 | 47.2 ± 0.3 |

## tquad-s+baslik/test

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 61.6 ± 0.0 | 88.7 ± 0.0 | 71.2 ± 0.0 | 75.5 ± 0.0 |
| Anlamsal · cos | 32.0 ± 0.0 | 66.2 ± 0.0 | 42.2 ± 0.0 | 47.9 ± 0.0 |
| Anlamsal · cos² (faz yok) | 32.0 ± 0.0 | 66.2 ± 0.0 | 42.2 ± 0.0 | 47.9 ± 0.0 |
| Anlamsal · faz çekirdeği K | 32.1 ± 0.1 | 65.6 ± 0.8 | 42.2 ± 0.3 | 47.8 ± 0.4 |
| Hibrit · BM25 + cos | 61.6 ± 0.0 | 88.9 ± 0.0 | 71.4 ± 0.0 | 75.7 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 61.6 ± 0.0 | 88.9 ± 0.0 | 71.4 ± 0.0 | 75.7 ± 0.0 |
| Hibrit · BM25 + cos + K | 61.6 ± 0.0 | 88.9 ± 0.0 | 71.4 ± 0.0 | 75.7 ± 0.0 |
| RRF · BM25 + cos | 43.9 ± 0.0 | 78.9 ± 0.0 | 55.3 ± 0.0 | 61.0 ± 0.0 |
| RRF · BM25 + cos + K | 40.8 ± 0.4 | 73.9 ± 0.1 | 51.4 ± 0.1 | 56.8 ± 0.1 |

## xquad-r+baslik/test

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 71.6 ± 0.0 | 91.5 ± 0.0 | 78.8 ± 0.0 | 81.9 ± 0.0 |
| Anlamsal · cos | 27.6 ± 0.0 | 61.2 ± 0.0 | 37.3 ± 0.0 | 43.0 ± 0.0 |
| Anlamsal · cos² (faz yok) | 27.6 ± 0.0 | 61.2 ± 0.0 | 37.3 ± 0.0 | 43.0 ± 0.0 |
| Anlamsal · faz çekirdeği K | 27.6 ± 0.2 | 60.6 ± 1.2 | 37.1 ± 0.4 | 42.6 ± 0.6 |
| Hibrit · BM25 + cos | 71.5 ± 0.0 | 91.9 ± 0.0 | 78.8 ± 0.0 | 82.0 ± 0.0 |
| Hibrit · BM25 + cos + cos² | 71.5 ± 0.0 | 91.9 ± 0.0 | 78.8 ± 0.0 | 82.0 ± 0.0 |
| Hibrit · BM25 + cos + K | 71.5 ± 0.0 | 91.9 ± 0.0 | 78.8 ± 0.0 | 82.0 ± 0.0 |
| RRF · BM25 + cos | 43.0 ± 0.0 | 79.6 ± 0.0 | 54.5 ± 0.0 | 60.5 ± 0.0 |
| RRF · BM25 + cos + K | 38.0 ± 0.7 | 71.5 ± 0.3 | 48.6 ± 0.3 | 54.1 ± 0.2 |

## Anlamlılık testleri (tohum ortalamalı, eşleştirilmiş)

Δ = A − B (yüzde puan), %95 bootstrap GA, işaret-çevirme permütasyon p, Holm düzeltmeli p.

| Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |
|---|---|---|---:|---|---:|
| tquad-s+baslik/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +29.19 | [+27.20, +31.24] | 0.0005 |
| tquad-s+baslik/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.00 | [+0.00, +0.00] | 1.0000 |
| tquad-s+baslik/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.00 | [+0.00, +0.00] | 1.0000 |
| tquad-s+baslik/test | MRR@10 | Tek başına K − cos | -0.03 | [-0.33, +0.27] | 1.0000 |
| tquad-s+baslik/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | +0.17 | [-0.09, +0.44] | 0.8435 |
| tquad-s+baslik/test | R@10 | Tam sistem − yalnız anlamsal arama | +22.73 | [+20.57, +24.89] | 0.0005 |
| tquad-s+baslik/test | R@10 | Faz çekirdeğinin hibrite katkısı | +0.00 | [+0.00, +0.00] | 1.0000 |
| tquad-s+baslik/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | +0.00 | [+0.00, +0.00] | 1.0000 |
| tquad-s+baslik/test | R@10 | Tek başına K − cos | -0.60 | [-1.07, -0.14] | 0.0536 |
| tquad-s+baslik/test | R@10 | Anlamsal aramanın BM25'e katkısı | +0.25 | [-0.19, +0.68] | 1.0000 |
| xquad-r+baslik/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +41.54 | [+39.07, +43.99] | 0.0005 |
| xquad-r+baslik/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.00 | [+0.00, +0.00] | 1.0000 |
| xquad-r+baslik/test | MRR@10 | Öğrenilen fazların katkısı (K − cos²) | +0.00 | [+0.00, +0.00] | 1.0000 |
| xquad-r+baslik/test | MRR@10 | Tek başına K − cos | -0.23 | [-0.60, +0.14] | 0.9035 |
| xquad-r+baslik/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | -0.02 | [-0.26, +0.22] | 1.0000 |
| xquad-r+baslik/test | R@10 | Tam sistem − yalnız anlamsal arama | +30.66 | [+27.87, +33.45] | 0.0005 |
| xquad-r+baslik/test | R@10 | Faz çekirdeğinin hibrite katkısı | +0.00 | [+0.00, +0.00] | 1.0000 |
| xquad-r+baslik/test | R@10 | Öğrenilen fazların katkısı (K − cos²) | +0.00 | [+0.00, +0.00] | 1.0000 |
| xquad-r+baslik/test | R@10 | Tek başına K − cos | -0.59 | [-1.13, -0.08] | 0.1096 |
| xquad-r+baslik/test | R@10 | Anlamsal aramanın BM25'e katkısı | +0.42 | [+0.00, +0.93] | 0.3657 |

## Puanlama gecikmesi (kodlama hariç, ms/soru)

| Puanlayıcı | ms/soru | cos'a göre |
|---|---:|---:|
| cos | 0.1132 | 1.00× |
| phase0 | 0.3683 | 3.25× |
| phase | 0.3632 | 3.21× |
