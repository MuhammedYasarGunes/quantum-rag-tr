# Quantum-RAG-TR

Türkçe bir soru verildiğinde, cevabın geçtiği cümleyi binlerce cümle arasından bulan hibrit bir arama sistemi.
Kelime aramasını (BM25), anlamsal aramayı ve kuantum esinli bir benzerlik ölçüsü olan *faz çekirdeğini* birleştirir.
RAG (erişimle güçlendirilmiş üretim) sistemlerinin arama aşaması olarak düşünülmüştür.

Fırat Üniversitesi Bilgisayar Mühendisliği Bölümünde ders projesi olarak geliştirilmiştir (Aralık 2026).

![Web arayüzü: aynı soru için dört yöntemin sonuçları](docs/arayuz.png)

## Nasıl çalışır?

Soru iki koldan aranır. BM25 ortak kelime köklerine bakar, anlamsal arama ise soruyu ve cümleleri vektöre çevirip
yakınlıklarını ölçer. Faz çekirdeği K, vektörlerin her boyutuna öğrenilen bir açı vererek ikinci bir anlamsal puan üretir.
Üç puan aynı ölçeğe getirilip ağırlıklı olarak toplanır.

<img src="docs/mimari.png" alt="Sistemin genel yapısı" width="640">

Anlamsal arama için üç kodlayıcı denenmiştir: LSA, sıfırdan eğitilen alt-kelime modeli ve hazır `multilingual-e5-base`.
Faz çekirdeğinin üç yeni türü de geliştirilmiştir (çok başlı, sorguya bağlı, işaretli). Matematiksel özellikleri
[docs/faz_cekirdegi.md](docs/faz_cekirdegi.md) dosyasındadır.

## Sonuçlar

Ölçüt MRR@10'dur (100 üzerinden): doğru cümle ne kadar üst sıradaysa puan o kadar yüksektir. TQuAD-S aynı alandan
1.619 test sorusu, XQuAD-R ise sistemin hiç görmediği bir alandan 1.184 soru içerir.

| Yöntem | TQuAD-S LSA | TQuAD-S alt-kelime | TQuAD-S e5 | XQuAD-R LSA | XQuAD-R alt-kelime | XQuAD-R e5 |
|---|---:|---:|---:|---:|---:|---:|
| BM25 | 54,8 | 54,8 | 54,8 | 78,4 | 78,4 | 78,4 |
| Anlamsal arama (cos) | 27,9 | 46,4 | 52,7 | 33,8 | 59,0 | 82,1 |
| Hibrit (BM25 + cos) | 55,2 | 58,6 | 58,6 | 78,1 | 77,9 | 83,9 |
| Tam sistem (BM25 + cos + K) | 55,6 | **59,5** | 58,7 | 77,4 | 77,9 | **84,0** |

- Başarının asıl kaynağı iki aramanın birleştirilmesidir. Hibrit yapı, alan içinde BM25'i 3,8 puan geçer.
- Faz çekirdeğinin katkısı en fazla 0,9 puandır. Bunun çoğu öğrenilen fazlardan değil, benzerliğin karesinin
  alınmasından gelir. Eğitim, çembere dağıtılan fazları yeniden aynı yöne toplar.
- Bulunamayan soruların %81'inde konunun adı doğru cümlede geçmez. Her cümlenin başına makale başlığı eklendiğinde
  BM25 71,2'ye, alt-kelime kodlayıcılı tam sistem 73,1'e çıkar.

Bütün ölçütler, tohumlar arası sapmalar ve anlamlılık testleri: [results/rapor/tablolar.md](results/rapor/tablolar.md).
Ön işleme, kelime örtüşmesi ve hata analizi: [results/ek_analizler.md](results/ek_analizler.md).

## Kurulum

Gerekenler: Python 3.10 veya üzeri, git ve boş disk alanı (macOS ve Windows'ta yaklaşık 2 GB; Linux'ta PyTorch ekran kartı
kütüphaneleriyle birlikte indiği için yaklaşık 6 GB).

**1. Projeyi indir**

```bash
git clone https://github.com/MuhammedYasarGunes/quantum-rag-tr.git
cd quantum-rag-tr
```

**2. Sanal ortam kur ve etkinleştir**

```bash
python3 -m venv .venv
source .venv/bin/activate          # macOS ve Linux
```

Windows'ta `python3` yerine `python`, ikinci satır yerine de `.venv\Scripts\activate` yazılır.

**3. Kütüphaneleri yükle**

```bash
pip install -r requirements.txt
```

**4. Veri setlerini indir ve kurulumu test et**

```bash
python -m qrag.download            # TQuAD, XQuAD ve XQuAD-R (yaklaşık 5 MB)
python -m pytest                   # 52 test, bir dakikadan kısa sürer
```

Testlerin hepsi geçiyorsa kurulum tamamdır.

## Kullanım

### Web arayüzü

Depodaki hazır sonuçlarla çalışır, önce deney çalıştırmak gerekmez.

```bash
python scripts/build_demo.py                          # arayüzün veri dosyalarını üretir
python -m http.server 8000 --directory demo           # tarayıcıda http://localhost:8000
```

Bir soru yazılabilir, örneklerden biri seçilebilir ya da 1.619 test sorusunun tamamı tek düğmeyle çalıştırılabilir.

### Deneyler

```bash
# LSA: işlemcide 5-10 dakika
python -m qrag.run --encoder lsa --out results/lsa_yeni
python -m qrag.check results/lsa_yeni --reference reference/lsa.json

# Alt-kelime modeli: işlemcide 1-2 saat, yaklaşık 3 GB bellek
python -m qrag.run --encoder subword --epochs 6 --patience 2 --out results/subword_yeni \
    --methods cos phase0 phase wcos qphase signed
```

`qrag.check`, yeni sonuçları depodaki referans değerlerle karşılaştırır; bütün satırların ✓ olması gerekir.

`multilingual-e5-base` deneyi ekran kartı ister. Bunun için [notebooks/e5_deneyi_colab.ipynb](notebooks/e5_deneyi_colab.ipynb)
dosyası Colab'da açılıp T4 GPU seçildikten sonra hücreler sırayla çalıştırılır.

Makale başlıklarının cümlelere eklendiği deney için veri seti adlarının sonuna `+baslik` yazmak yeterlidir:

```bash
python -m qrag.run --encoder lsa --train-set tquad-s+baslik --eval-sets xquad-r+baslik \
    --methods cos phase0 phase --out results/lsa_baslik_yeni
```

### Tablolar, grafikler ve ek analizler

```bash
python -m qrag.report results/lsa results/subword results/e5 --out results/rapor
python scripts/ek_analizler.py
python scripts/latency_bench.py
```

## Klasör yapısı

```
qrag/          kaynak kod
  data.py        veri setlerini indirir, temizler, cümlelere böler
  sentences.py   Türkçe cümle bölücü
  text.py        küçük harf, kesme işareti, durak kelimeler, F5 kök bulma
  bm25.py        BM25
  encoders.py    LSA, alt-kelime ve e5 kodlayıcıları
  kernels.py     kosinüs, faz çekirdeği ve türleri
  train.py       marjlı kayıpla eğitim
  fusion.py      z-skoru, ağırlık arama, RRF
  metrics.py     R@k, MRR, nDCG, anlamlılık testleri
  run.py         deneyleri baştan sona çalıştırır
  report.py      tablo ve grafikler
  check.py       sonuçları referansla karşılaştırır
scripts/       ek analizler, süre ölçümü, arayüz verisi
tests/         52 otomatik test
demo/          web arayüzü
notebooks/     e5 deneyi (Colab)
results/       rapordaki bütün sonuçlar
reference/     karşılaştırma için referans değerler
docs/          faz çekirdeğinin matematiği, görseller
```

## Veri

Veri setleri depoya konmamıştır, `python -m qrag.download` komutuyla kendi kaynaklarından indirilir.

- [TQuAD](https://github.com/TQuad/turkish-nlp-qa-dataset): Türk ve İslam bilim tarihi üzerine soru-cevap seti (Teknofest 2018).
  Resmi eğitim ve geliştirme bölümleri 75 paragrafı birebir paylaştığı için iki bölüm birleştirilmiş, tekrarlar temizlenmiş
  ve makale başlıklarına göre yeniden bölünmüştür (TQuAD-S: 9.222 cümle, 8.327 soru).
- [XQuAD-R](https://github.com/google-research-datasets/lareqa) ve [XQuAD](https://github.com/google-deepmind/xquad): alan dışı test.

## Kaynaklar

- Faz çekirdeği: J. Singh, R. Thakur, [Quantum-RAG and PunGPT2](https://arxiv.org/abs/2508.01918), 2025.
- BM25: S. Robertson, H. Zaragoza, *The Probabilistic Relevance Framework: BM25 and Beyond*, 2009.
- Kodlayıcı: L. Wang vd., [Multilingual E5 Text Embeddings](https://arxiv.org/abs/2402.05672), 2024.
- Cümle erişimi görevi: U. Roy vd., [LAReQA](https://aclanthology.org/2020.emnlp-main.477/), EMNLP 2020.

## Geliştiren

Muhammed Yaşar Güneş, [@MuhammedYasarGunes](https://github.com/MuhammedYasarGunes)
