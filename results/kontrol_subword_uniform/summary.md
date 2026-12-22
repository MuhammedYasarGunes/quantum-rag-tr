# Sonuçlar — kodlayıcı: `subword`

Tohumlar: [0]. Değerler: ortalama ± std (tohumlar arası), yüzde. Füzyon ağırlıkları `tquad-s/val` üzerinde seçildi.

## tquad-s/val

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 52.6 ± 0.0 | 78.1 ± 0.0 | 60.9 ± 0.0 | 65.1 ± 0.0 |
| Anlamsal · faz çekirdeği K | 31.1 ± 0.0 | 55.7 ± 0.0 | 38.7 ± 0.0 | 42.7 ± 0.0 |
| Hibrit · BM25 + cos + K | 56.5 ± 0.0 | 82.0 ± 0.0 | 64.7 ± 0.0 | 68.9 ± 0.0 |
| RRF · BM25 + cos + K | 48.3 ± 0.0 | 73.1 ± 0.0 | 56.5 ± 0.0 | 60.5 ± 0.0 |

## tquad-s/test

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 45.0 ± 0.0 | 75.8 ± 0.0 | 54.8 ± 0.0 | 59.9 ± 0.0 |
| Anlamsal · faz çekirdeği K | 28.8 ± 0.0 | 53.4 ± 0.0 | 36.4 ± 0.0 | 40.5 ± 0.0 |
| Hibrit · BM25 + cos + K | 48.7 ± 0.0 | 79.4 ± 0.0 | 59.0 ± 0.0 | 63.9 ± 0.0 |
| RRF · BM25 + cos + K | 42.9 ± 0.0 | 71.1 ± 0.0 | 51.9 ± 0.0 | 56.5 ± 0.0 |

## xquad-r/test

| Yöntem | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|
| BM25 | 70.9 ± 0.0 | 91.4 ± 0.0 | 78.4 ± 0.0 | 81.6 ± 0.0 |
| Anlamsal · faz çekirdeği K | 33.4 ± 0.0 | 57.8 ± 0.0 | 40.9 ± 0.0 | 44.9 ± 0.0 |
| Hibrit · BM25 + cos + K | 70.7 ± 0.0 | 92.1 ± 0.0 | 78.0 ± 0.0 | 81.4 ± 0.0 |
| RRF · BM25 + cos + K | 52.9 ± 0.0 | 78.5 ± 0.0 | 61.2 ± 0.0 | 65.4 ± 0.0 |

## Anlamlılık testleri (tohum ortalamalı, eşleştirilmiş)

Δ = A − B (yüzde puan), %95 bootstrap GA, işaret-çevirme permütasyon p, Holm düzeltmeli p.

| Hedef | Metrik | Karşılaştırma | Δ | %95 GA | p (Holm) |
|---|---|---|---:|---|---:|

## Puanlama gecikmesi (kodlama hariç, ms/soru)

| Puanlayıcı | ms/soru | cos'a göre |
|---|---:|---:|
| phase | 0.1108 | – |
