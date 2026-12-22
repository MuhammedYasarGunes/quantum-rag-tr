# Puanlama süresi

TQuAD-S test: 1619 soru × 9222 cümle, 256 boyut, tek iş parçacığı; tekrarların medyanı.
Metnin vektöre çevrilme süresi dahil değildir. Yeniden ölçmek için: `python scripts/latency_bench.py` (değerler bilgisayara göre biraz değişir).

| Puanlayıcı | ms/soru | cos'a oranı |
|---|---:|---:|
| Kosinüs | 0,050 | 1,00 |
| cos² | 0,112 | 2,23 |
| Faz çekirdeği K | 0,114 | 2,27 |
| Ağırlıklı kosinüs | 0,060 | 1,19 |
| Çok başlı K (H = 4) | 0,469 | 9,30 |
| Sorguya bağlı K | 0,140 | 2,77 |
| İşaretli K | 0,137 | 2,71 |

BM25: 0,058 ms/soru
