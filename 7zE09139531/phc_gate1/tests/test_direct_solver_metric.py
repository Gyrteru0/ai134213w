"""Regression test for BUG-5: the direct ridge must be metric-consistent.

An isotropic `ridge * I` is NOT invariant under reparameterisation, so the
required parities (spec §17) A0==Q1 and Q2==QW break for the `direct`
solver even though they hold exactly for the iterative solvers.

Measured before the fix:  A0/Q1 ~ 2.9e-8, Q2/QW ~ 4.6e-5   (FAIL)
Measured after the fix:   A0/Q1 ~ 9.2e-11, Q2/QW ~ 3.7e-13 (PASS)
"""
import pytest
import torch

from src.kernels import get_kernel
from src.metrics import Metric
from src.gn_solver import explicit_jacobian
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer)
from src.synthetic_data import make_split


def _direct(layer, X, y, ridge, use_metric):
    th = layer.parameters_flat().detach().clone()
    J = explicit_jacobian(layer, X, "R2")
    with torch.no_grad():
        f0 = layer.forward(X, "R2").reshape(-1)
    r = y.reshape(-1) - f0
    M = (Metric(layer).dense() if use_metric
         else torch.eye(J.shape[1], dtype=J.dtype))
    layer.set_flat(th + torch.linalg.solve(J.T @ J + ridge * M, J.T @ r))
    return layer


@pytest.mark.parametrize("kname,n,A,target",
                         [("gaussian", 4, 3, "smooth_additive"),
                          ("tps", 3, 2, "multiscale")])
def test_metric_ridge_preserves_parity(kname, n, A, target):
    k = get_kernel(kname)
    radii = [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())
    geo = MultiShellGeometry(n, radii, k)
    d = make_split(target, n, seed=0, n_train=600, n_val=100, n_test=400)
    X, y = d["train"]
    Xte, _ = d["test"]

    preds = {}
    for mode in ("A0", "Q1", "Q2", "QW"):
        L = MultiShellQuotientLayer(n, radii, k, 1, mode, geo=geo)
        _direct(L, X, y, 1e-8, use_metric=True)
        with torch.no_grad():
            preds[mode] = L.forward(Xte, "R2")

    assert (preds["A0"] - preds["Q1"]).abs().max() < 1e-9
    assert (preds["Q2"] - preds["QW"]).abs().max() < 1e-9


def test_isotropic_ridge_demonstrably_breaks_parity():
    """Document the failure mode explicitly (negative result, kept on purpose)."""
    k = get_kernel("gaussian")
    n, A = 5, 4
    radii = list(torch.linspace(0.5, 2.5, A).tolist())
    geo = MultiShellGeometry(n, radii, k)
    d = make_split("smooth_additive", n, seed=0, n_train=800, n_val=100,
                   n_test=400)
    X, y = d["train"]
    Xte, _ = d["test"]
    preds = {}
    for mode in ("Q2", "QW"):
        L = MultiShellQuotientLayer(n, radii, k, 1, mode, geo=geo)
        _direct(L, X, y, 1e-8, use_metric=False)
        with torch.no_grad():
            preds[mode] = L.forward(Xte, "R2")
    diff = (preds["Q2"] - preds["QW"]).abs().max()
    assert diff > 1e-9, ("isotropic ridge unexpectedly preserved parity; "
                         "the regression guard is no longer meaningful")
