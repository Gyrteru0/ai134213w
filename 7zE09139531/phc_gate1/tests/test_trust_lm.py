"""Trust-region LM: accept, reject, NaN, exhausted retries, exact rollback (§14)."""
import math

import pytest
import torch

from src.kernels import get_kernel
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer)
from src.trust_lm import lm_iteration, loss_of
from src.synthetic_data import make_split


def _layer(n=3, A=2, kname="gaussian", mode="QW", m_out=1):
    k = get_kernel(kname)
    radii = [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())
    g = MultiShellGeometry(n, radii, k)
    return MultiShellQuotientLayer(n, radii, k, m_out=m_out,
                                   parameterization=mode, geo=g)


def test_accepted_step_decreases_loss():
    torch.manual_seed(0)
    L = _layer()
    d = make_split("smooth_additive", 3, seed=0, n_train=200, n_val=10, n_test=10)
    X, y = d["train"]
    before = loss_of(L, X, y)
    st = lm_iteration(L, X, y, alpha=1e-2)
    assert st.accepted
    assert loss_of(L, X, y) < before
    assert math.isfinite(st.rho)


def test_exact_rollback_on_reject():
    """A rejected step must restore parameters BITWISE."""
    torch.manual_seed(0)
    L = _layer()
    d = make_split("negative_control", 3, seed=0, n_train=100, n_val=10, n_test=10)
    X, y = d["train"]
    theta_before = L.parameters_flat().detach().clone()
    # absurdly small damping on a discontinuous target provokes rejection
    st = lm_iteration(L, X, y, alpha=1e-14, max_retries=1)
    theta_after = L.parameters_flat().detach().clone()
    if not st.accepted:
        assert torch.equal(theta_before, theta_after), "rollback not bitwise"


def test_alpha_increases_on_reject_and_decreases_on_good_step():
    torch.manual_seed(0)
    L = _layer()
    d = make_split("smooth_additive", 3, seed=1, n_train=200, n_val=10, n_test=10)
    X, y = d["train"]
    st = lm_iteration(L, X, y, alpha=1e-3)
    if st.accepted and st.rho > 0.75:
        assert st.alpha <= 1e-3
    if not st.accepted:
        assert st.alpha > 1e-3


def test_nan_trial_is_rejected():
    """A layer that returns NaN must be rejected, not accepted."""
    torch.manual_seed(0)
    L = _layer()
    d = make_split("smooth_additive", 3, seed=2, n_train=50, n_val=5, n_test=5)
    X, y = d["train"]
    theta0 = L.parameters_flat().detach().clone()

    orig = L.forward_from_flat
    calls = {"n": 0}

    def poisoned(v, Xq, backend="R2"):
        out = orig(v, Xq, backend)
        calls["n"] += 1
        if calls["n"] > 1:          # poison the TRIAL evaluation only
            return out * float("nan")
        return out

    L.forward_from_flat = poisoned
    orig_fwd = L.forward
    L.forward = lambda Xq, backend="R2": poisoned(L.parameters_flat(), Xq, backend)
    st = lm_iteration(L, X, y, alpha=1e-3, max_retries=2)
    L.forward_from_flat = orig
    L.forward = orig_fwd
    assert not st.accepted
    assert torch.equal(theta0, L.parameters_flat().detach())


def test_all_retries_failed_reports_and_rolls_back():
    torch.manual_seed(0)
    L = _layer()
    d = make_split("negative_control", 3, seed=3, n_train=80, n_val=5, n_test=5)
    X, y = d["train"]
    theta0 = L.parameters_flat().detach().clone()
    # force failure: alpha_max tiny so damping cannot grow
    st = lm_iteration(L, X, y, alpha=1e-16, max_retries=3, alpha_max=1e-16)
    if not st.accepted:
        assert st.retries >= 1
        assert st.rejected_reason
        assert torch.equal(theta0, L.parameters_flat().detach())


@pytest.mark.parametrize("mode", ["A0", "Q1", "Q2", "QW"])
def test_lm_runs_in_all_parameterizations(mode):
    torch.manual_seed(0)
    L = _layer(mode=mode)
    d = make_split("smooth_additive", 3, seed=4, n_train=150, n_val=5, n_test=5)
    X, y = d["train"]
    st = lm_iteration(L, X, y, alpha=1e-2)
    assert math.isfinite(st.loss_before)
