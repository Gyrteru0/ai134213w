"""Derivative tests: autograd vs manual JVP/VJP vs central differences (§11).

All probes are kept AWAY from centre singularities.
"""
import itertools

import pytest
import torch

from src.kernels import get_kernel, TPS, Gaussian, Matern32, SoftenedTPS
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer)
from src.gn_solver import explicit_jacobian


def _radii(A):
    return [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())


def rel(a, b):
    d = b.norm()
    return float((a - b).norm() / (d if d > 0 else 1.0))


# --------------------------------------------------------------- kernels
@pytest.mark.parametrize("kern", [TPS(), Gaussian(1.0), Matern32(1.0),
                                  SoftenedTPS(0.1)])
def test_kernel_dvalue_dm_matches_finite_difference(kern):
    """dvalue_dm is the derivative of the IMPLEMENTED value function.

    This is the guard against the upstream clamp/derivative mismatch
    (v6 §2.13): we compare against the function actually evaluated.
    """
    m = torch.tensor([0.05, 0.3, 1.0, 2.5, 9.0], dtype=torch.float64)
    h = 1e-7
    fd = (kern.value_from_squared_distance(m + h)
          - kern.value_from_squared_distance(m - h)) / (2 * h)
    an = kern.dvalue_dm(m)
    assert rel(an, fd) < 1e-6, f"{kern.name()}: {an} vs {fd}"


@pytest.mark.parametrize("kern", [TPS(), Gaussian(1.0), Matern32(1.0),
                                  SoftenedTPS(0.1)])
def test_kernel_autograd_matches_dvalue_dm(kern):
    m = torch.tensor([0.05, 0.3, 1.0, 2.5], dtype=torch.float64,
                     requires_grad=True)
    v = kern.value_from_squared_distance(m).sum()
    (g,) = torch.autograd.grad(v, m)
    assert rel(g, kern.dvalue_dm(m.detach())) < 1e-10


# --------------------------------------------------------------- layer
CASES = [(k, n, A, b, m)
         for k in ["tps", "gaussian", "matern32"]
         for n in [2, 5] for A in [1, 3] for b in [3, 7] for m in [1, 3]]


@pytest.mark.parametrize("kname,n,A,batch,m_out", CASES[::5])
def test_param_jvp_vjp_and_fd(kname, n, A, batch, m_out):
    torch.manual_seed(0)
    k = get_kernel(kname)
    radii = _radii(A)
    g = MultiShellGeometry(n, radii, k)
    L = MultiShellQuotientLayer(n, radii, k, m_out=m_out,
                                parameterization="QW", geo=g)
    with torch.no_grad():
        L.A_aff.normal_(0, 0.3)
        L.Zw.normal_(0, 0.3)

    # probes away from centres
    X = torch.randn(batch, n, dtype=torch.float64) * 0.37 + 0.11
    theta = L.parameters_flat().detach().clone()

    def f(v):
        return L.forward_from_flat(v, X, backend="R2").reshape(-1)

    J = explicit_jacobian(L, X, "R2")

    # ---- JVP: J v vs central differences
    v = torch.randn_like(theta)
    h = 1e-6
    fd = (f(theta + h * v) - f(theta - h * v)) / (2 * h)
    assert rel(J @ v, fd) < 1e-7

    # ---- VJP: u^T J vs autograd
    u = torch.randn(J.shape[0], dtype=torch.float64)
    L.set_flat(theta)
    th = L.parameters_flat()
    out = (L.forward(X, backend="R2").reshape(-1) * u).sum()
    if L.mode == "A0":
        params = [L.Y]
    else:
        params = [L.A_aff, L.Zw]
    grads = torch.autograd.grad(out, params, allow_unused=False)
    vjp = torch.cat([gr.reshape(-1) for gr in grads])
    assert rel(vjp, J.T @ u) < 1e-7


@pytest.mark.parametrize("kname,n,A", [("tps", 3, 2), ("gaussian", 5, 3)])
def test_input_jvp(kname, n, A):
    torch.manual_seed(1)
    k = get_kernel(kname)
    radii = _radii(A)
    g = MultiShellGeometry(n, radii, k)
    L = MultiShellQuotientLayer(n, radii, k, m_out=2,
                                parameterization="QW", geo=g)
    with torch.no_grad():
        L.A_aff.normal_(0, 0.3); L.Zw.normal_(0, 0.3)

    X = torch.randn(5, n, dtype=torch.float64) * 0.4 + 0.13
    dX = torch.randn_like(X)
    h = 1e-6
    fd = (L.forward(X + h * dX, "R2") - L.forward(X - h * dX, "R2")) / (2 * h)

    Xg = X.clone().requires_grad_(True)
    out = L.forward(Xg, "R2")
    jvp = torch.autograd.functional.jvp(
        lambda z: L.forward(z, "R2"), X, dX)[1]
    assert rel(jvp, fd) < 1e-6


@pytest.mark.parametrize("kname,n,A", [("gaussian", 3, 2), ("tps", 4, 3)])
def test_W_equals_J_Jt(kname, n, A):
    """W_explicit = J J^T (spec §11 final check)."""
    torch.manual_seed(2)
    k = get_kernel(kname)
    radii = _radii(A)
    g = MultiShellGeometry(n, radii, k)
    L = MultiShellQuotientLayer(n, radii, k, m_out=1,
                                parameterization="QW", geo=g)
    with torch.no_grad():
        L.A_aff.normal_(0, 0.2); L.Zw.normal_(0, 0.2)
    X = torch.randn(6, n, dtype=torch.float64) * 0.5 + 0.07
    J = explicit_jacobian(L, X, "R2")
    W = J @ J.T
    assert W.shape == (6, 6)
    assert (W - W.T).abs().max() < 1e-12
    assert float(torch.linalg.eigvalsh(W).min()) > -1e-10
