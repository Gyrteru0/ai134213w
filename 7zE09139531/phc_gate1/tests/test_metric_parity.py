"""Metric parity on ACTUAL layer Jacobians (spec §13).

Pair A:  A0 vs Q1   -> Delta_Y = P Delta_A + U_q Delta_Z
Pair B:  Q2 vs QW   -> Delta_Z = K_block^{1/2} Delta_w

Explicitly NOT expected:  A0 == Q2.
Also: primal vs dual GN agreement (spec §12).
"""
import pytest
import torch

from src.kernels import get_kernel
from src.metrics import Metric
from src.gn_solver import explicit_jacobian, gn_primal, gn_dual
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer,
                                             y_to_az, w_to_z)


def _radii(A):
    return [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())


def rel(a, b):
    d = b.norm()
    return float((a - b).norm() / (d if d > 0 else 1.0))


def _setup(kname, n, A, m_out, mode, Y0, geo):
    k = get_kernel(kname)
    L = MultiShellQuotientLayer(n, _radii(A), k, m_out=m_out,
                                parameterization=mode, geo=geo)
    L.set_from_Y(Y0)
    return L


CASES = [("tps", 3, 2, 1), ("gaussian", 4, 2, 1), ("matern32", 3, 3, 2),
         ("softtps0.1", 5, 2, 1)]


@pytest.mark.parametrize("kname,n,A,m_out", CASES)
def test_primal_dual_agree(kname, n, A, m_out):
    torch.manual_seed(0)
    k = get_kernel(kname)
    geo = MultiShellGeometry(n, _radii(A), k)
    Y0 = torch.randn(geo.N, m_out, dtype=torch.float64) * 0.2
    for mode in ["A0", "Q1", "Q2", "QW"]:
        L = _setup(kname, n, A, m_out, mode, Y0, geo)
        X = torch.randn(11, n, dtype=torch.float64) * 0.5
        y = torch.randn(11, m_out, dtype=torch.float64)
        r = (y - L.forward(X, "R2")).reshape(-1).detach()
        J = explicit_jacobian(L, X, "R2")
        M = Metric(L)
        dp = gn_primal(J, r, M.dense(), 1e-3)
        dd = gn_dual(J, r, M, 1e-3)
        assert rel(dp, dd) < 1e-10, f"{mode}: primal vs dual {rel(dp, dd):.2e}"


@pytest.mark.parametrize("kname,n,A,m_out", CASES)
def test_pairA_A0_equals_Q1(kname, n, A, m_out):
    """A0 and Q1 give the SAME update after coordinate mapping."""
    torch.manual_seed(1)
    k = get_kernel(kname)
    geo = MultiShellGeometry(n, _radii(A), k)
    Y0 = torch.randn(geo.N, m_out, dtype=torch.float64) * 0.2
    X = torch.randn(13, n, dtype=torch.float64) * 0.5
    y = torch.randn(13, m_out, dtype=torch.float64)
    alpha = 1e-3

    LA = _setup(kname, n, A, m_out, "A0", Y0, geo)
    LQ = _setup(kname, n, A, m_out, "Q1", Y0, geo)

    rA = (y - LA.forward(X, "R2")).reshape(-1).detach()
    rQ = (y - LQ.forward(X, "R2")).reshape(-1).detach()
    assert rel(rA, rQ) < 1e-12

    JA = explicit_jacobian(LA, X, "R2")
    JQ = explicit_jacobian(LQ, X, "R2")
    dA = gn_dual(JA, rA, Metric(LA), alpha)
    dQ = gn_dual(JQ, rQ, Metric(LQ), alpha)

    # map Delta(a,z) -> Delta Y :  Delta_Y = P Delta_A + U_q Delta_Z
    dQ_a = dQ[:geo.npoly * m_out].reshape(geo.npoly, m_out)
    dQ_z = dQ[geo.npoly * m_out:].reshape(geo.qdim, m_out)
    dY_from_Q = geo.P @ dQ_a + geo.U_q @ dQ_z
    dY_A = dA.reshape(geo.N, m_out)
    assert rel(dY_from_Q, dY_A) < 1e-10

    # J*delta parity and trial forward parity
    assert rel(JQ @ dQ, JA @ dA) < 1e-10
    LA.set_flat(LA.parameters_flat().detach() + dA)
    LQ.set_flat(LQ.parameters_flat().detach() + dQ)
    assert rel(LQ.forward(X, "R2"), LA.forward(X, "R2")) < 1e-10


@pytest.mark.parametrize("kname,n,A,m_out", CASES)
def test_pairB_Q2_equals_QW(kname, n, A, m_out):
    """Q2 and QW agree after Delta_Z = K^{1/2} Delta_w."""
    torch.manual_seed(2)
    k = get_kernel(kname)
    geo = MultiShellGeometry(n, _radii(A), k)
    Y0 = torch.randn(geo.N, m_out, dtype=torch.float64) * 0.2
    X = torch.randn(13, n, dtype=torch.float64) * 0.5
    y = torch.randn(13, m_out, dtype=torch.float64)
    alpha = 1e-3

    L2 = _setup(kname, n, A, m_out, "Q2", Y0, geo)
    LW = _setup(kname, n, A, m_out, "QW", Y0, geo)

    r2 = (y - L2.forward(X, "R2")).reshape(-1).detach()
    rW = (y - LW.forward(X, "R2")).reshape(-1).detach()
    assert rel(r2, rW) < 1e-11

    J2 = explicit_jacobian(L2, X, "R2")
    JW = explicit_jacobian(LW, X, "R2")
    d2 = gn_dual(J2, r2, Metric(L2), alpha)
    dW = gn_dual(JW, rW, Metric(LW), alpha)

    dW_a = dW[:geo.npoly * m_out].reshape(geo.npoly, m_out)
    dW_w = dW[geo.npoly * m_out:].reshape(geo.qdim, m_out)
    d2_a = d2[:geo.npoly * m_out].reshape(geo.npoly, m_out)
    d2_z = d2[geo.npoly * m_out:].reshape(geo.qdim, m_out)

    assert rel(dW_a, d2_a) < 1e-9
    assert rel(w_to_z(geo, dW_w), d2_z) < 1e-9
    assert rel(JW @ dW, J2 @ d2) < 1e-9


@pytest.mark.parametrize("kname,n,A", [("tps", 3, 2), ("gaussian", 4, 3)])
def test_A0_NOT_equal_Q2(kname, n, A):
    """Non-equivalence must be demonstrated numerically (spec §13 note)."""
    torch.manual_seed(3)
    k = get_kernel(kname)
    geo = MultiShellGeometry(n, _radii(A), k)
    Y0 = torch.randn(geo.N, 1, dtype=torch.float64) * 0.2
    X = torch.randn(13, n, dtype=torch.float64) * 0.5
    y = torch.randn(13, 1, dtype=torch.float64)

    LA = _setup(kname, n, A, 1, "A0", Y0, geo)
    L2 = _setup(kname, n, A, 1, "Q2", Y0, geo)
    rA = (y - LA.forward(X, "R2")).reshape(-1).detach()
    JA = explicit_jacobian(LA, X, "R2")
    J2 = explicit_jacobian(L2, X, "R2")
    dA = gn_dual(JA, rA, Metric(LA), 1e-3)
    d2 = gn_dual(J2, rA, Metric(L2), 1e-3)
    d2_a = d2[:geo.npoly].reshape(geo.npoly, 1)
    d2_z = d2[geo.npoly:].reshape(geo.qdim, 1)
    dY_from_2 = geo.P @ d2_a + geo.U_q @ d2_z
    diff = rel(dY_from_2, dA.reshape(geo.N, 1))
    assert diff > 1e-6, f"A0 and Q2 unexpectedly identical (diff={diff:.2e})"
