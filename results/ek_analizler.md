# Ek analizler

## Ön işleme adımlarının BM25'e etkisi (MRR@10)

| Düzen | TQuAD-S doğrulama | TQuAD-S test | XQuAD-R |
|---|---:|---:|---:|
| Seçilen düzen | 60,9 | 54,8 | 78,4 |
| F5 kök bulma olmadan | 58,1 (−2,8; p < 0,001) | 51,1 (−3,7; p < 0,001) | 70,5 (−7,9; p < 0,001) |
| Kesme işareti temizliği olmadan | 60,2 (−0,8; p = 0,021) | 54,7 (−0,1; p = 0,716) | 77,9 (−0,5; p = 0,017) |
| Durak kelimeler çıkarılmadan | 60,9 (−0,0; p = 0,960) | 55,2 (+0,4; p = 0,030) | 78,0 (−0,5; p = 0,102) |
| Türkçe küçük harf kuralı olmadan | 60,9 (−0,0; p = 1,000) | 55,0 (+0,1; p = 0,219) | 78,4 (−0,0; p = 1,000) |
| k1 = 1,2 ve b = 0,75 ile | 58,2 (−2,8; p < 0,001) | 52,9 (−2,0; p < 0,001) | 76,7 (−1,7; p < 0,001) |

## Kelime örtüşmesine göre MRR@10 (e5 kodlayıcısı)

| Set | Örtüşme | Soru | BM25 | Anlamsal | Hibrit (BM25 + cos) |
|---|---|---:|---:|---:|---:|
| tquad-s | %0–25 | 278 | 2,0 | 10,4 | 6,2 |
| tquad-s | %25–50 | 515 | 38,6 | 40,7 | 45,5 |
| tquad-s | %50–75 | 473 | 79,6 | 67,0 | 81,5 |
| tquad-s | %75–100 | 353 | 87,0 | 84,1 | 88,5 |
| tquad-s | ortalama örtüşme | | %54,1 | | |
| xquad-r | %0–25 | 171 | 17,5 | 41,0 | 34,9 |
| xquad-r | %25–50 | 385 | 74,8 | 79,7 | 82,5 |
| xquad-r | %50–75 | 397 | 96,4 | 93,2 | 97,4 |
| xquad-r | %75–100 | 231 | 98,8 | 97,6 | 99,3 |
| xquad-r | ortalama örtüşme | | %55,3 | | |

## Kelime örtüşmesine göre MRR@10 (alt-kelime kodlayıcısı)

| Set | Örtüşme | Soru | BM25 | Anlamsal | Hibrit (BM25 + cos) |
|---|---|---:|---:|---:|---:|
| tquad-s | %0–25 | 278 | 2,0 | 5,7 | 3,0 |
| tquad-s | %25–50 | 515 | 38,6 | 35,7 | 46,0 |
| tquad-s | %50–75 | 473 | 79,6 | 61,4 | 83,7 |
| tquad-s | %75–100 | 353 | 87,0 | 74,0 | 87,2 |
| tquad-s | ortalama örtüşme | | %54,1 | | |
| xquad-r | %0–25 | 171 | 17,5 | 10,5 | 16,6 |
| xquad-r | %25–50 | 385 | 74,8 | 46,0 | 74,3 |
| xquad-r | %50–75 | 397 | 96,4 | 75,2 | 95,9 |
| xquad-r | %75–100 | 231 | 98,8 | 88,4 | 98,3 |
| xquad-r | ortalama örtüşme | | %55,3 | | |

## Koleksiyon boyutunun BM25'e etkisi (TQuAD-S test)

Doğru cümleler korunmuş, diğerleri rastgele elenmiştir.

| Cümle | MRR@10 | Tekrar |
|---:|---:|---:|
| 1166 | 64,1 | 5 |
| 2500 | 61,0 | 5 |
| 5000 | 58,0 | 5 |
| 9222 | 54,8 | 1 |

## Hata analizi (TQuAD-S test, e5 kodlayıcısı, ilk 10 sonuç)

- İki yöntem de buluyor: 1120, yalnız BM25: 107, yalnız anlamsal: 133, hiçbiri: 259 (toplam 1619)
- Konunun adı doğru cümlede geçmiyor: bütün sorularda %40,9, bulunamayanlarda %81,1, bulunanlarda %33,2
- BM25 MRR@10: konu adı geçmiyorsa 35,4, geçiyorsa 68,2

## Cümleye makale başlığını eklemek (BM25)

| Set | R@1 | R@10 | MRR@10 | MRR@10 farkı |
|---|---:|---:|---:|---:|
| tquad-s/val | 52,6 → 58,8 | 78,1 → 83,1 | 60,9 → 67,0 | +6,0 (p < 0,001) |
| tquad-s/test | 45,0 → 61,6 | 75,8 → 88,7 | 54,8 → 71,2 | +16,4 (p < 0,001) |
| xquad-r/test | 70,9 → 71,6 | 91,4 → 91,5 | 78,4 → 78,8 | +0,4 (p = 0,056) |

## Başlığı farklı yazılmış makaleler

Başlığı farklı yazıldığı ya da aynı cümleyi paylaştığı için başka bir kümeyle ilişkili test sorusu: 55 (%3,4). Bunlar çıkarılınca MRR@10 en fazla 0,4 puan değişir.

| Kodlayıcı | Yöntem | Bütün sorular | Bunlar olmadan |
|---|---|---:|---:|
| lsa | bm25 | 54,8 | 54,5 |
| lsa | dense_cos | 27,9 | 27,9 |
| lsa | dense_phase | 27,9 | 27,9 |
| lsa | hyb_cos | 55,2 | 54,9 |
| lsa | hyb_phase0 | 55,5 | 55,2 |
| lsa | hyb_phase | 55,6 | 55,3 |
| subword | bm25 | 54,8 | 54,5 |
| subword | dense_cos | 46,4 | 46,0 |
| subword | dense_phase | 47,1 | 46,7 |
| subword | hyb_cos | 58,6 | 58,3 |
| subword | hyb_phase0 | 59,4 | 59,0 |
| subword | hyb_phase | 59,5 | 59,2 |
| e5 | bm25 | 54,8 | 54,5 |
| e5 | dense_cos | 52,7 | 52,8 |
| e5 | dense_phase | 52,7 | 52,8 |
| e5 | hyb_cos | 58,6 | 58,4 |
| e5 | hyb_phase0 | 58,7 | 58,5 |
| e5 | hyb_phase | 58,7 | 58,4 |
