"""Faz çekirdeğinin matematiksel özellikleri (raporda Bölüm 2.6)."""

import math

import numpy as np
import pytest
import torch
import torch.nn.functional as F

from qrag.kernels import (Cosine, MultiPhaseKernel, PhaseKernel, QueryPhaseKernel, SignedPhaseKernel,
                          WeightedCosine, make_scorer)

D = 16
DT = torch.float64


def _unit(n, d=D, seed=0):
    g = torch.Generator().manual_seed(seed)
    return F.normalize(torch.randn(n, d, generator=g, dtype=DT), dim=-1)


def _phase(theta):
    k = PhaseKernel(len(theta), init="zero").double()
    with torch.no_grad():
        k.theta.copy_(torch.as_tensor(theta, dtype=DT))
    return k


def test_theta_zero_gives_squared_cosine():
    x, y = _unit(5), _unit(7, seed=1)
    k = _phase(torch.zeros(D, dtype=DT))
    cos = x @ y.T
    assert torch.allclose(k.full_scores(x, y), cos ** 2)


def test_matches_complex_definition():
    """K = |Σ x̂_i ŷ_i e^{jθ_i}|² tanımının karmaşık sayılarla doğrudan hesabı."""
    x, y = _unit(4), _unit(6, seed=1)
    theta = torch.rand(D, generator=torch.Generator().manual_seed(3), dtype=DT) * 2 * math.pi
    k = _phase(theta)
    xn, yn, th = x.numpy(), y.numpy(), theta.numpy()
    expected = np.abs((xn[:, None, :] * yn[None, :, :] * np.exp(1j * th)).sum(-1)) ** 2
    assert np.allclose(k.full_scores(x, y).detach().numpy(), expected)


def test_is_sum_of_two_squared_weighted_dot_products():
    """K = (a·cos θ)² + (a·sin θ)², a = x̂ ⊙ ŷ."""
    x, y = _unit(1), _unit(1, seed=1)
    theta = torch.randn(D, dtype=DT)
    a = (x * y)[0]
    expected = (a @ torch.cos(theta)) ** 2 + (a @ torch.sin(theta)) ** 2
    assert torch.allclose(_phase(theta).full_scores(x, y)[0, 0], expected)


def test_is_rank_two_quadratic_form():
    """K = aᵀ M a, M_ik = cos(θ_i − θ_k) ve rank(M) ≤ 2."""
    theta = torch.randn(D, dtype=DT)
    M = torch.cos(theta[:, None] - theta[None, :])
    assert torch.linalg.matrix_rank(M).item() <= 2
    x, y = _unit(1), _unit(1, seed=1)
    a = (x * y)[0]
    assert torch.allclose(a @ M @ a, _phase(theta).full_scores(x, y)[0, 0])


def test_global_phase_shift_does_not_change_scores():
    x, y = _unit(3), _unit(5, seed=1)
    theta = torch.randn(D, dtype=DT)
    assert torch.allclose(_phase(theta).full_scores(x, y), _phase(theta + 1.234).full_scores(x, y))


def test_kernel_cannot_distinguish_opposite_query():
    """K(−x, y) = K(x, y): tam ters yöndeki belge, aynı yöndeki belgeyle aynı skoru alır."""
    x, y = _unit(3), _unit(5, seed=1)
    k = _phase(torch.randn(D, dtype=DT))
    assert torch.allclose(k.full_scores(-x, y), k.full_scores(x, y))
    same = _unit(1, seed=7)
    opposite = -same
    k0 = _phase(torch.zeros(D, dtype=DT))
    assert torch.allclose(k0.full_scores(same, same), k0.full_scores(same, opposite))


def test_signed_kernel_is_antisymmetric_and_reduces_to_signed_cos2():
    x, y = _unit(3), _unit(5, seed=1)
    k = SignedPhaseKernel(D, init="normal", std=0.5).double()
    assert torch.allclose(k.full_scores(-x, y), -k.full_scores(x, y))
    k0 = SignedPhaseKernel(D, init="zero").double()
    cos = x @ y.T
    assert torch.allclose(k0.full_scores(x, y), cos * cos.abs(), atol=1e-6)


def test_zero_initialised_phases_receive_exactly_zero_gradient():
    """θ = 0 durağan noktadır: sıfırdan başlatılan fazlar eğitimde hiç değişmez."""
    x, y = _unit(8), _unit(8, seed=1)
    k = PhaseKernel(D, init="zero").double()
    s = k.full_scores(x, y)
    loss = F.relu(0.2 - s.diagonal()[:, None] + s).mean()
    loss.backward()
    assert torch.count_nonzero(k.theta.grad).item() == 0


def test_any_equal_phase_configuration_is_stationary():
    """θᵢ = c (tüm fazlar eşit) iken de gradyan sıfırdır: K = cos² olan tüm düzenlemeler durağandır."""
    x, y = _unit(6), _unit(6, seed=1)
    k = _phase(torch.full((D,), 1.234, dtype=DT))
    s = k.full_scores(x, y)
    F.relu(0.2 - s.diagonal()[:, None] + s).mean().backward()
    assert k.theta.grad.abs().max().item() < 1e-12


def test_small_random_init_receives_nonzero_gradient():
    x, y = _unit(8), _unit(8, seed=1)
    k = PhaseKernel(D, init="normal", std=0.1, generator=torch.Generator().manual_seed(0)).double()
    s = k.full_scores(x, y)
    F.relu(0.2 - s.diagonal()[:, None] + s).mean().backward()
    assert torch.count_nonzero(k.theta.grad).item() > 0


def test_kernel_is_bounded_in_unit_interval():
    x, y = _unit(50), _unit(60, seed=1)
    s = _phase(torch.rand(D, dtype=DT) * 6.3).full_scores(x, y)
    assert s.min() >= 0 and s.max() <= 1 + 1e-9


def test_multiphase_with_one_head_equals_base_kernel():
    theta = torch.randn(D, dtype=DT)
    mk = MultiPhaseKernel(D, heads=1, init="zero").double()
    with torch.no_grad():
        mk.theta.copy_(theta[None])
    x, y = _unit(3), _unit(4, seed=1)
    assert torch.allclose(mk.full_scores(x, y), _phase(theta).full_scores(x, y))


def test_query_phase_kernel_starts_at_base_kernel():
    qk = QueryPhaseKernel(D, init="normal", std=0.3, generator=torch.Generator().manual_seed(0)).double()
    x, y = _unit(3), _unit(4, seed=1)
    assert torch.allclose(qk.full_scores(x, y), _phase(qk.theta0.detach()).full_scores(x, y))


def test_weighted_cosine_starts_at_cosine():
    x, y = _unit(3), _unit(4, seed=1)
    assert torch.allclose(WeightedCosine(D).double().full_scores(x, y), Cosine().full_scores(x, y))


@pytest.mark.parametrize("key", ["cos", "phase0", "phase", "wcos", "multiphase", "qphase", "signed"])
def test_pair_scores_agree_with_full_scores(key):
    """Eğitimde kullanılan (B, M) yolu ile değerlendirmedeki (Q, N) yolu aynı skoru vermeli."""
    sc = make_scorer(key, D, seed=1, std=0.5)
    x, y = _unit(4).float(), _unit(6, seed=1).float()
    full = sc.full_scores(x, y)
    pair = sc.pair_scores(x, y.unsqueeze(0).expand(4, -1, -1))
    assert torch.allclose(full, pair, atol=1e-6)
