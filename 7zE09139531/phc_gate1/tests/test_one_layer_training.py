"""One-layer training parity (spec §17 "Required parity").

    A0 prediction curve == Q1 prediction curve
    Q2 prediction curve == QW prediction curve
    max prediction difference < 1e-9 in fp64
"""
import pytest
import torch

from src.kernels import get_kernel
from src.metrics import Metric
from src.gn_solver import explicit_jacobian, gn_dual
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer)
from src.synthetic_data import make_split
from src.trust_lm import lm_iteration


def _radii(A):
    return [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())


def _train_curve(mode, geo, n, radii, kernel, data, iters=5, alpha=0.1,
                 solver="fixed_gn"):
    torch.manual_seed(0)
    Xtr, ytr = data["train"]
    Xte, _ = data["test"]
    L = MultiShellQuotientLayer(n, radii, kernel, m_out=1,
                                parameterization=mode, geo=geo)
    preds = []
    a = alpha
    for _ in range(iters):
        if solver == "fixed_gn":
            th = L.parameters_flat().detach().clone()
            J = explicit_jacobian(L, Xtr, "R2")
            with torch.no_grad():
                r = ytr.reshape(-1) - L.forward(Xtr, "R2").reshape(-1)
            L.set_flat(th + gn_dual(J, r, Metric(L), a))
        else:
            st = lm_iteration(L, Xtr, ytr, a, backend="R2")
            a = st.alpha
        with torch.no_grad():
            preds.append(L.forward(Xte, "R2").clone())
    return preds


CASES = [("gaussian", 3, 2, "smooth_additive"),
         ("tps", 3, 2, "interaction"),
         ("matern32", 4, 3, "multiscale")]


@pytest.mark.parametrize("kname,n,A,target", CASES)
@pytest.mark.parametrize("solver", ["fixed_gn", "trust_lm"])
def test_A0_Q1_curves_identical(kname, n, A, target, solver):
    k = get_kernel(kname)
    radii = _radii(A)
    geo = MultiShellGeometry(n, radii, k)
    data = make_split(target, n, seed=0, n_train=300, n_val=50, n_test=200)
    cA = _train_curve("A0", geo, n, radii, k, data, solver=solver)
    cQ = _train_curve("Q1", geo, n, radii, k, data, solver=solver)
    for i, (a, b) in enumerate(zip(cA, cQ)):
        assert (a - b).abs().max() < 1e-9, f"iter {i}: {(a-b).abs().max():.2e}"


@pytest.mark.parametrize("kname,n,A,target", CASES)
@pytest.mark.parametrize("solver", ["fixed_gn", "trust_lm"])
def test_Q2_QW_curves_identical(kname, n, A, target, solver):
    k = get_kernel(kname)
    radii = _radii(A)
    geo = MultiShellGeometry(n, radii, k)
    data = make_split(target, n, seed=0, n_train=300, n_val=50, n_test=200)
    c2 = _train_curve("Q2", geo, n, radii, k, data, solver=solver)
    cW = _train_curve("QW", geo, n, radii, k, data, solver=solver)
    for i, (a, b) in enumerate(zip(c2, cW)):
        assert (a - b).abs().max() < 1e-9, f"iter {i}: {(a-b).abs().max():.2e}"


def test_multishell_beats_one_shell_on_smooth_target():
    """Sanity (not a SOTA claim): more shells -> not worse on a smooth target."""
    k = get_kernel("gaussian")
    n = 3
    data = make_split("smooth_additive", n, seed=0, n_train=800,
                      n_val=100, n_test=800)
    Xte, yte = data["test"]
    out = {}
    for A in (1, 3):
        radii = _radii(A)
        geo = MultiShellGeometry(n, radii, k)
        p = _train_curve("QW", geo, n, radii, k, data, iters=4)[-1]
        out[A] = float(torch.sqrt(torch.mean((p - yte) ** 2)))
    assert out[3] <= out[1] * 1.05, out


def test_jacobian_is_parameter_independent_for_single_layer():
    """Justifies the exact Jacobian cache used by the runner.

    A single quotient layer is linear in its parameters, so J must not
    depend on theta.  If this ever fails, `explicit_jacobian_cached` is
    silently wrong and the runner must fall back to recomputation.
    """
    from src.gn_solver import explicit_jacobian
    torch.manual_seed(0)
    k = get_kernel("gaussian")
    radii = _radii(3)
    for mode in ("A0", "Q1", "Q2", "QW"):
        geo = MultiShellGeometry(4, radii, k)
        L = MultiShellQuotientLayer(4, radii, k, m_out=1,
                                    parameterization=mode, geo=geo)
        X = torch.randn(40, 4, dtype=torch.float64) * 0.6
        J0 = explicit_jacobian(L, X, "R2")
        with torch.no_grad():
            if mode == "A0":
                L.Y.normal_(0, 0.9)
            else:
                L.A_aff.normal_(0, 0.9); L.Zw.normal_(0, 0.9)
        J1 = explicit_jacobian(L, X, "R2")
        assert (J0 - J1).abs().max() == 0.0, mode
