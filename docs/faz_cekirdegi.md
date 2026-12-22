# Faz çekirdeğinin matematiksel özellikleri

Bu not, raporun 2.6 bölümünde özetlenen özellikleri kısa ispatlarıyla ve her birini denetleyen testin adıyla verir.
Testler `tests/test_kernels.py` ve `tests/test_train.py` dosyalarındadır.

**Gösterim.** x̂ ve ŷ birim uzunlukta soru ve cümle vektörleri, D vektör boyutu, aᵢ = x̂ᵢŷᵢ, θ ise öğrenilen D fazdır.
Faz çekirdeği şöyle tanımlanır:

    K(x, y) = | Σᵢ aᵢ e^{jθᵢ} |²

## 1. K, iki ağırlıklı iç çarpımın kareleri toplamıdır

e^{jθ} = cos θ + j sin θ yazılırsa

    K = R² + I²,    R = Σᵢ aᵢ cos θᵢ,    I = Σᵢ aᵢ sin θᵢ

elde edilir. Hesaplamada bu, sorunun cos θ ve sin θ ile ağırlıklandırılmış iki kopyasının cümle matrisiyle çarpılması
demektir. Puanlama süresi bu yüzden kosinüsün yaklaşık iki katıdır (ölçüm: `results/gecikme.md`).

Testler: `test_is_sum_of_two_squared_weighted_dot_products`, `test_matches_complex_definition`

## 2. K, rankı en fazla 2 olan bir kuadratik formdur

    K = Σᵢ Σₖ aᵢ aₖ cos(θᵢ − θₖ) = aᵀ M a,    M = c cᵀ + s sᵀ,    c = cos θ,  s = sin θ

M iki dış çarpımın toplamı olduğu için rankı 2'yi geçemez. Boyutlar arasındaki etkileşim, sorudan ve cümleden bağımsız,
sabit bir matristir. Çok başlı tür (H = 4) bu sınırı 8'e çıkarır, sorguya bağlı tür ise M'yi sorudan soruya değiştirir.

Test: `test_is_rank_two_quadratic_form`

## 3. Yalnızca faz farkları önemlidir

M yalnızca θᵢ − θₖ farklarına bağlıdır. Bütün fazlara aynı açı eklenirse K değişmez, dolayısıyla D parametreden en çok
D − 1 tanesi etkilidir. Bütün fazlar eşitse K = cos² olur. Öğrenilen fazların katkısı bu nedenle cos² ile
karşılaştırılarak ölçülür.

Test: `test_global_phase_shift_does_not_change_scores`

## 4. İşaret bilgisi kaybolur

K(−x, y) = K(x, y) olduğundan soruyla zıt yöndeki bir cümle (cos = −1), aynı yöndeki cümleyle (cos = +1) aynı puanı alır.
İşaretli tür bunu K± = R √(R² + I²) ile düzeltir: K±(−x, y) = −K±(x, y) ve θ = 0 iken K± = cos · |cos|.

Testler: `test_kernel_cannot_distinguish_opposite_query`, `test_signed_kernel_is_antisymmetric_and_reduces_to_signed_cos2`

## 5. Eşit fazlar durağan noktadır

    ∂K/∂θₘ = 2 aₘ (I cos θₘ − R sin θₘ)

Bütün fazlar bir c değerine eşitse I cos c − R sin c = Σa · (sin c cos c − cos c sin c) = 0 olur. Yani θ = 0 ile başlatılan
fazlar, kayıp fonksiyonu ne olursa olsun hiç güncellenmez ve yöntem fark edilmeden cos²'ye dönüşür. Fazlar bu yüzden
rastgele değerlerle başlatılır.

Testler: `test_zero_initialised_phases_receive_exactly_zero_gradient`, `test_zero_initialised_phases_never_move_during_training`

Deneylerde, çembere rastgele dağıtılan fazların eğitim boyunca yeniden bu duruma doğru toplandığı görülmüştür.
Hizalanma ölçüsü R̄ = |ortalama e^{jθ}| LSA'da 0,05'ten 0,89'a, e5'te 0,05'ten 0,97'ye çıkar.

## 6. K sınırlıdır

Cauchy–Schwarz eşitsizliğinden |Σ aᵢ e^{jθᵢ}| ≤ Σ |aᵢ| ≤ ‖x̂‖ ‖ŷ‖ = 1, dolayısıyla 0 ≤ K ≤ 1.

Test: `test_kernel_is_bounded_in_unit_interval`

## 7. Fazsız eşdeğeri ağırlıklı kosinüstür

R, ağırlıkları −1 ile 1 arasında olan bir ağırlıklı kosinüstür. Aynı sayıda parametresi olan ama faz içermeyen
Σ wᵢaᵢ (0 < wᵢ < 2) bu nedenle doğal bir karşılaştırma noktasıdır.

Test: `test_weighted_cosine_starts_at_cosine`
