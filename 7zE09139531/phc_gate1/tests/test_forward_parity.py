"""Forward parity R0/R1/R2 and A0/Q1, Q2/QW (spec §9), plus identity (§10)."""
import itertools

import pytest
import torch

from src.kernels import get_kernel
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer,
                                             forward_R0_augmented,
                                             forward_R1_dense_quotient,
                                             forward_R2_block,
                                             forward_R2_whitened,
                                             forward_R3_structured,
                                             y_to_az, az_to_y, z_to_w, w_to_z,
                                             kernel_coefficients)

KERNELS = ["tps", "gaussian", "matern32", "softtps0.1"]
NS = [2, 3, 5, 10]
AS = [1, 2, 4]
MS = [1, 3]
SEEDS = [0, 1, 2]


def _radii(A):
    return [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())


def rel(a, b):
    d = b.norm()
    return float((a - b).norm() / (d if d > 0 else 1.0))


@pytest.mark.parametrize("kname,n,A,m,seed",
                         [(k, n, A, m, s)
                          for k in KERNELS for n in NS for A in AS
                          for m in MS for s in SEEDS][::7])   # stride: keep CI sane
def test_backend_parity(kname, n, A, m, seed):
    torch.manual_seed(seed)
    k = get_kernel(kname)
    radii = _radii(A)
    g = MultiShellGeometry(n, radii, k)
    X = torch.randn(9, n, dtype=torch.float64) * 0.7
    Y = torch.randn(g.N, m, dtype=torch.float64)
    a, Z = y_to_az(g, Y)
    w = z_to_w(g, Z)

    f0 = forward_R0_augmented(g, X, Y)
    f1 = forward_R1_dense_quotient(g, X, a, Z)
    f2 = forward_R2_block(g, X, a, Z)
    f2w = forward_R2_whitened(g, X, a, w)
    f3 = forward_R3_structured(g, X, a, w)

    assert rel(f1, f0) < 1e-10          # R0 vs R1
    assert rel(f2, f1) < 1e-10          # R1 vs R2
    assert rel(f2w, f2) < 1e-10         # Q2 vs QW (whitened change of vars)
    assert rel(f3, f2) < 1e-10          # R3 vs R2

    # node reproduction
    fn = forward_R2_block(g, g.C, a, Z)
    assert rel(fn, Y) < 1e-11

    # parameter round-trips
    assert rel(az_to_y(g, a, Z), Y) < 1e-10
    assert rel(w_to_z(g, w), Z) < 1e-10


@pytest.mark.parametrize("kname,n,A", [("tps", 3, 2), ("gaussian", 5, 2),
                                       ("matern32", 3, 4)])
def test_A0_equals_Q1_function(kname, n, A):
    """A0 and Q1 are the same function under reparameterisation."""
    k = get_kernel(kname)
    radii = _radii(A)
    g = MultiShellGeometry(n, radii, k)
    Y = torch.randn(g.N, 2, dtype=torch.float64)
    X = torch.randn(7, n, dtype=torch.float64) * 0.5

    la = MultiShellQuotientLayer(n, radii, k, m_out=2, parameterization="A0", geo=g)
    lq = MultiShellQuotientLayer(n, radii, k, m_out=2, parameterization="Q1", geo=g)
    la.set_from_Y(Y)
    lq.set_from_Y(Y)
    assert rel(lq.forward(X, "R2"), la.forward(X, "R0")) < 1e-10


@pytest.mark.parametrize("kname,n,A", [("tps", 3, 2), ("gaussian", 4, 3)])
def test_kernel_coefficients_consistent(kname, n, A):
    """lambda = U_q K^{-1/2} w reproduces the augmented lambda."""
    k = get_kernel(kname)
    radii = _radii(A)
    g = MultiShellGeometry(n, radii, k)
    Y = torch.randn(g.N, 1, dtype=torch.float64)
    a, Z = y_to_az(g, Y)
    lam = kernel_coefficients(g, z_to_w(g, Z))
    # augmented saddle lambda
    npoly = g.npoly
    Zr = torch.zeros((npoly, npoly), dtype=torch.float64)
    M = torch.cat([torch.cat([g.K, g.P], 1), torch.cat([g.P.T, Zr], 1)], 0)
    rhs = torch.cat([Y, torch.zeros((npoly, 1), dtype=torch.float64)], 0)
    lam_ref = torch.linalg.solve(M, rhs)[:g.N]
    assert rel(lam, lam_ref) < 1e-9
    assert (g.P.T @ lam).abs().max() < 1e-9     # side condition P^T lambda = 0


@pytest.mark.parametrize("kname,n,A", [("tps", 3, 2), ("gaussian", 5, 3),
                                       ("matern32", 4, 2), ("softtps0.1", 3, 4)])
def test_identity_affine_path(kname, n, A):
    """F(x) = x for A_aff = [0; I], Z = w = 0 (spec §10)."""
    k = get_kernel(kname)
    radii = _radii(A)
    g = MultiShellGeometry(n, radii, k)
    L = MultiShellQuotientLayer(n, radii, k, m_out=n, parameterization="QW", geo=g)
    with torch.no_grad():
        A_id = torch.zeros((n + 1, n), dtype=torch.float64)
        A_id[1:, :] = torch.eye(n, dtype=torch.float64)
        L.A_aff.copy_(A_id)
        L.Zw.zero_()

    gen = torch.Generator().manual_seed(3)
    probes = {
        "gaussian": torch.randn(20, n, generator=gen, dtype=torch.float64),
        "l1_ball": torch.nn.functional.normalize(
            torch.randn(20, n, generator=gen, dtype=torch.float64), p=1, dim=1),
        "l2_sphere": torch.nn.functional.normalize(
            torch.randn(20, n, generator=gen, dtype=torch.float64), p=2, dim=1),
        "far_field": torch.randn(20, n, generator=gen, dtype=torch.float64) * 50.0,
        "centers": g.C.clone(),
    }
    for pname, X in probes.items():
        out = L.forward(X, backend="R2")
        assert rel(out, X) < 1e-12, f"{pname}: {rel(out, X):.3e}"
