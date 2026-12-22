# Sonuçlar — kodlayıcı: `subword`

Tohumlar: [0, 1, 2]. Değerler: ortalama ± std (tohumlar arası), yüzde. Füzyon ağırlıkları `tquad-s+baslik/val` üzerinde seçildi.

## tquad-s+baslik/val

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 58.8 ± 0.0 | 83.1 ± 0.0 | 67.0 ± 0.0 | 70.9 ± 0.0 |
| Anlamsal · cos | 48.4 ± 0.1 | 72.8 ± 0.9 | 56.3 ± 0.1 | 60.3 ± 0.3 |
| Anlamsal · faz çekirdeği K | 47.7 ± 1.0 | 70.4 ± 0.9 | 55.1 ± 0.6 | 58.8 ± 0.7 |
| Hibrit · BM25 + cos | 62.5 ± 0.3 | 85.2 ± 0.1 | 70.0 ± 0.2 | 73.7 ± 0.1 |
| Hibrit · BM25 + cos + K | 62.1 ± 0.9 | 84.7 ± 0.8 | 69.4 ± 0.8 | 73.1 ± 0.7 |
| RRF · BM25 + cos | 55.5 ± 0.6 | 83.2 ± 0.4 | 64.9 ± 0.3 | 69.3 ± 0.3 |
| RRF · BM25 + cos + K | 54.1 ± 2.1 | 78.2 ± 1.3 | 62.1 ± 1.5 | 66.0 ± 1.4 |

## tquad-s+baslik/test

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 61.6 ± 0.0 | 88.7 ± 0.0 | 71.2 ± 0.0 | 75.5 ± 0.0 |
| Anlamsal · cos | 49.0 ± 0.8 | 78.8 ± 0.7 | 59.2 ± 0.3 | 64.0 ± 0.1 |
| Anlamsal · faz çekirdeği K | 48.5 ± 2.5 | 78.8 ± 1.5 | 58.9 ± 2.5 | 63.7 ± 2.3 |
| Hibrit · BM25 + cos | 63.1 ± 0.3 | 90.3 ± 0.2 | 73.0 ± 0.2 | 77.2 ± 0.2 |
| Hibrit · BM25 + cos + K | 63.2 ± 0.7 | 90.0 ± 0.7 | 73.1 ± 0.9 | 77.2 ± 0.9 |
| RRF · BM25 + cos | 56.8 ± 0.9 | 86.9 ± 0.3 | 67.7 ± 0.5 | 72.4 ± 0.3 |
| RRF · BM25 + cos + K | 56.0 ± 3.5 | 84.9 ± 1.6 | 66.2 ± 3.1 | 70.8 ± 2.8 |

## xquad-r+baslik/test

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 71.6 ± 0.0 | 91.5 ± 0.0 | 78.8 ± 0.0 | 81.9 ± 0.0 |
| Anlamsal · cos | 50.6 ± 0.5 | 75.2 ± 0.2 | 58.3 ± 0.5 | 62.3 ± 0.4 |
| Anlamsal · faz çekirdeği K | 50.5 ± 0.0 | 74.9 ± 1.6 | 58.4 ± 0.5 | 62.3 ± 0.8 |
| Hibrit · BM25 + cos | 71.4 ± 0.9 | 91.5 ± 0.5 | 78.4 ± 0.8 | 81.6 ± 0.7 |
| Hibrit · BM25 + cos + K | 71.5 ± 0.1 | 91.8 ± 0.2 | 78.7 ± 0.2 | 81.9 ± 0.2 |
| RRF · BM25 + cos | 60.2 ± 0.7 | 87.6 ± 0.4 | 69.4 ± 0.4 | 73.8 ± 0.3 |
| RRF · BM25 + cos + K | 58.9 ± 0.7 | 83.2 ± 0.9 | 67.4 ± 0.8 | 71.2 ± 0.9 |

## Anlamlılık testleri (tohum ortalamalı, eşleştirilmiş)

Δ = A − B (yüzde puan), %95 bootstrap GA, işaret-çevirme permütasyon p, Holm düzeltmeli p.

| Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |
|---|---|---|---:|---|---:|
| tquad-s+baslik/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +13.86 | [+12.43, +15.33] | 0.0004 |
| tquad-s+baslik/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.07 | [-0.29, +0.45] | 0.6922 |
| tquad-s+baslik/test | MRR@10 | Tek başına K − cos | -0.34 | [-1.02, +0.34] | 0.6589 |
| tquad-s+baslik/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | +1.78 | [+1.07, +2.48] | 0.0004 |
| tquad-s+baslik/test | R@10 | Tam sistem − yalnız anlamsal arama | +11.16 | [+9.70, +12.64] | 0.0004 |
| tquad-s+baslik/test | R@10 | Faz çekirdeğinin hibrite katkısı | -0.35 | [-0.82, +0.12] | 0.3564 |
| tquad-s+baslik/test | R@10 | Tek başına K − cos | -0.04 | [-0.84, +0.74] | 0.9629 |
| tquad-s+baslik/test | R@10 | Anlamsal aramanın BM25'e katkısı | +1.65 | [+0.78, +2.53] | 0.0015 |
| xquad-r+baslik/test | MRR@10 | Tam sistem − yalnız anlamsal arama | +20.45 | [+18.70, +22.26] | 0.0004 |
| xquad-r+baslik/test | MRR@10 | Faz çekirdeğinin hibrite katkısı | +0.28 | [-0.13, +0.70] | 0.5591 |
| xquad-r+baslik/test | MRR@10 | Tek başına K − cos | +0.08 | [-0.77, +0.97] | 0.8476 |
| xquad-r+baslik/test | MRR@10 | Anlamsal aramanın BM25'e katkısı | -0.41 | [-1.13, +0.30] | 0.5591 |
| xquad-r+baslik/test | R@10 | Tam sistem − yalnız anlamsal arama | +16.53 | [+14.72, +18.41] | 0.0004 |
| xquad-r+baslik/test | R@10 | Faz çekirdeğinin hibrite katkısı | +0.28 | [-0.17, +0.73] | 0.8768 |
| xquad-r+baslik/test | R@10 | Tek başına K − cos | -0.31 | [-1.38, +0.79] | 1.0000 |
| xquad-r+baslik/test | R@10 | Anlamsal aramanın BM25'e katkısı | -0.00 | [-0.73, +0.76] | 1.0000 |

## Puanlama gecikmesi (kodlama hariç, ms/soru)

| Puanlayıcı | ms/soru | cos'a göre |
|---|---:|---:|
| cos | 0.0303 | 1.00× |
| phase | 0.0562 | 1.85× |
