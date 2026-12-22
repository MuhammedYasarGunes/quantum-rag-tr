"""Benzerlik fonksiyonları (puanlayıcılar).

Hepsi L2-normalize edilmiş sorgu x̂ ve belge ŷ vektörleri üzerinde çalışır.
Sorgu tarafında V adet "görünüm" (x̂'in dönüştürülmüş kopyaları) üretilir,
her görünümün belgeyle iç çarpımı alınır ve bunlar birleştirilir. Böylece:

    * belge indeksi değişmez (FAISS IndexFlatIP ile aynı iç çarpımlar),
    * eğitimde (B, M) çiftleri, değerlendirmede (Q, N) tam matris aynı kodla hesaplanır.

Faz çekirdeği (Singh ve Thakur, 2025, arXiv:2508.01918):
    K(x, y) = |Σ_i x̂_i ŷ_i e^{jθ_i}|²  =  R² + I²
    R = Σ_i x̂_i ŷ_i cos θ_i ,  I = Σ_i x̂_i ŷ_i sin θ_i

Yani K, iki ağırlıklı iç çarpımın karelerinin toplamıdır. θ = 0 iken K = cos².
θ = 0 noktasında ∂K/∂θ = 0 olduğundan sıfırdan başlatılan fazlar hiç değişmez
(bkz. tests/test_kernels.py); bu yüzden küçük rastgele başlatma kullanılır.

Bu projede geliştirilen türler:
    MultiPhaseKernel   H başlık: K = (1/H) Σ_h |Σ_i x̂_i ŷ_i e^{jθ_hi}|²
    QueryPhaseKernel   sorguya bağlı faz: θ(x) = θ₀ + π·tanh(MLP(x̂))
    SignedPhaseKernel  işaret korunumlu: K± = R·|z|  (θ=0 iken cos·|cos|)
"""

from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F


def init_phases(shape: tuple[int, ...], init: str = "normal", std: float = 0.1,
                generator: torch.Generator | None = None) -> torch.Tensor:
    """Faz başlatma: 'zero', 'normal' (N(0, std²)) ya da 'uniform' (U(−π, π))."""
    if init == "zero":
        return torch.zeros(shape)
    if init == "normal":
        return torch.randn(shape, generator=generator) * std
    if init == "uniform":
        return (torch.rand(shape, generator=generator) * 2.0 - 1.0) * math.pi
    raise ValueError(f"Bilinmeyen faz başlatma: {init}")


class Scorer(nn.Module):
    """Tüm puanlayıcıların ortak arayüzü."""

    key = "base"

    @property
    def has_params(self) -> bool:
        return any(p.requires_grad for p in self.parameters())

    def views(self, x: torch.Tensor) -> torch.Tensor:  # (B, d) -> (V, B, d)
        raise NotImplementedError

    def combine(self, ips: torch.Tensor) -> torch.Tensor:  # (V, B, M) -> (B, M)
        raise NotImplementedError

    def pair_scores(self, x: torch.Tensor, docs: torch.Tensor) -> torch.Tensor:
        """x: (B, d), docs: (B, M, d) → (B, M)."""
        return self.combine(torch.einsum("vbd,bmd->vbm", self.views(x), docs))

    def full_scores(self, x: torch.Tensor, docs: torch.Tensor, chunk: int = 256) -> torch.Tensor:
        """x: (Q, d), docs: (N, d) → (Q, N)."""
        outs = []
        for i in range(0, x.shape[0], chunk):
            ips = torch.einsum("vqd,nd->vqn", self.views(x[i:i + chunk]), docs)
            outs.append(self.combine(ips))
        return torch.cat(outs, dim=0)

    def extra_state(self) -> dict:
        """Raporlama için öğrenilen değerler (fazlar, ağırlıklar)."""
        return {}


class Cosine(Scorer):
    """Klasik kosinüs benzerliği."""

    key = "cos"

    def views(self, x):
        return x.unsqueeze(0)

    def combine(self, ips):
        return ips[0]


class WeightedCosine(Scorer):
    """Ağırlıklı kosinüs: s = Σ w_i x̂_i ŷ_i, w_i = 2·sigmoid(u_i) ∈ (0, 2).

    Çekirdekle aynı sayıda (d) parametre öğrenir; başlangıçta w = 1, yani cos.
    "Girişim" olmadan sadece boyut ağırlıklandırmanın ne kazandırdığını ölçer.
    """

    key = "wcos"

    def __init__(self, dim: int):
        super().__init__()
        self.u = nn.Parameter(torch.zeros(dim))

    def weights(self) -> torch.Tensor:
        return 2.0 * torch.sigmoid(self.u)

    def views(self, x):
        return (x * self.weights()).unsqueeze(0)

    def combine(self, ips):
        return ips[0]

    def extra_state(self):
        return {"weights": self.weights().detach().cpu().numpy()}


class PhaseKernel(Scorer):
    """Temel faz çekirdeği: K = |Σ x̂_i ŷ_i e^{jθ_i}|²."""

    key = "phase"

    def __init__(self, dim: int, init: str = "normal", std: float = 0.1, learn: bool = True,
                 generator: torch.Generator | None = None):
        super().__init__()
        self.theta = nn.Parameter(init_phases((dim,), init, std, generator), requires_grad=learn)

    def views(self, x):
        return torch.stack([x * torch.cos(self.theta), x * torch.sin(self.theta)])

    def combine(self, ips):
        return ips[0] ** 2 + ips[1] ** 2

    def extra_state(self):
        return {"theta": self.theta.detach().cpu().numpy()}


class SignedPhaseKernel(PhaseKernel):
    """İşaret korunumlu çekirdek: K± = Re(z)·|z|, z = Σ x̂_i ŷ_i e^{jθ_i}.

    Temel K, sorgunun tam tersi yöndeki belgeye (cos = −1) aynı yöndeki
    belgeyle (cos = +1) aynı skoru verir. K± bu simetriyi kırar: K±(−x, y) = −K±(x, y).
    """

    key = "signed"

    def combine(self, ips):
        r, i = ips[0], ips[1]
        return r * torch.sqrt(r * r + i * i + 1e-12)


class MultiPhaseKernel(Scorer):
    """Çok başlıklı faz çekirdeği: H bağımsız faz vektörünün ortalaması.

    Tek başlık K, a = x̂⊙ŷ üzerinde rankı en fazla 2 olan bir kuadratik formdur;
    H başlık bunu 2H'ye çıkarır.
    """

    key = "multiphase"

    def __init__(self, dim: int, heads: int = 4, init: str = "normal", std: float = 0.1,
                 generator: torch.Generator | None = None):
        super().__init__()
        self.heads = heads
        self.theta = nn.Parameter(init_phases((heads, dim), init, std, generator))

    def views(self, x):
        c = x.unsqueeze(0) * torch.cos(self.theta).unsqueeze(1)
        s = x.unsqueeze(0) * torch.sin(self.theta).unsqueeze(1)
        return torch.cat([c, s], dim=0)

    def combine(self, ips):
        h = self.heads
        return (ips[:h] ** 2 + ips[h:] ** 2).mean(dim=0)

    def extra_state(self):
        return {"theta": self.theta.detach().cpu().numpy()}


class QueryPhaseKernel(Scorer):
    """Sorguya bağlı faz: θ(x) = θ₀ + π·tanh(W₂·GELU(W₁x̂ + b₁) + b₂).

    W₂ ve b₂ sıfırla başlatılır; model temel çekirdekten (θ₀) başlar.
    Fazlar yalnızca sorguya bağlı olduğu için belge indeksi yine sabittir.
    """

    key = "qphase"

    def __init__(self, dim: int, hidden: int = 64, init: str = "normal", std: float = 0.1,
                 generator: torch.Generator | None = None):
        super().__init__()
        self.theta0 = nn.Parameter(init_phases((dim,), init, std, generator))
        self.fc1 = nn.Linear(dim, hidden)
        self.fc2 = nn.Linear(hidden, dim)
        with torch.no_grad():
            self.fc1.weight.copy_(torch.randn(self.fc1.weight.shape, generator=generator) / math.sqrt(dim))
            self.fc1.bias.zero_()
        nn.init.zeros_(self.fc2.weight)
        nn.init.zeros_(self.fc2.bias)

    def phases(self, x):
        return self.theta0 + math.pi * torch.tanh(self.fc2(F.gelu(self.fc1(x))))

    def views(self, x):
        th = self.phases(x)
        return torch.stack([x * torch.cos(th), x * torch.sin(th)])

    def combine(self, ips):
        return ips[0] ** 2 + ips[1] ** 2

    def extra_state(self):
        return {"theta": self.theta0.detach().cpu().numpy()}


SCORERS = ("cos", "phase0", "phase", "wcos", "multiphase", "qphase", "signed")


def make_scorer(key: str, dim: int, seed: int = 0, init: str = "normal", std: float = 0.1,
                heads: int = 4, hidden: int = 64) -> Scorer:
    """Ada göre puanlayıcı üretir. 'phase0' = θ sabit 0 (yani cos²)."""
    g = torch.Generator().manual_seed(10_000 + seed)
    if key == "cos":
        return Cosine()
    if key == "phase0":
        return PhaseKernel(dim, init="zero", learn=False)
    if key == "phase":
        return PhaseKernel(dim, init=init, std=std, generator=g)
    if key == "wcos":
        return WeightedCosine(dim)
    if key == "multiphase":
        return MultiPhaseKernel(dim, heads=heads, init=init, std=std, generator=g)
    if key == "qphase":
        return QueryPhaseKernel(dim, hidden=hidden, init=init, std=std, generator=g)
    if key == "signed":
        return SignedPhaseKernel(dim, init=init, std=std, generator=g)
    raise ValueError(f"Bilinmeyen puanlayıcı: {key}")
