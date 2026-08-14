"""
trust_lm.py — trust-region Levenberg-Marquardt with trial/rollback (spec §14).

    r_pred = r - J D
    m(D)   = 1/2 ||r_pred||^2
    rho    = (L_old - L_trial) / (L_old - m(D))

Policy:
    not finite(L_trial) or rho < 0.10  -> reject, alpha *= 4
    rho > 0.75                         -> accept, alpha /= 2
    otherwise                          -> accept

When alpha changes, q, D and m(D) are RECOMPUTED (spec §14).
No coordinate clipping after the solve.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

import torch

from .gn_solver import (explicit_jacobian, explicit_jacobian_cached,
                        gn_dual, gn_solve)
from .metrics import Metric


@dataclass
class LMState:
    alpha: float
    accepted: bool = False
    rho: float = float("nan")
    retries: int = 0
    loss_before: float = float("nan")
    predicted_loss: float = float("nan")
    trial_loss: float = float("nan")
    rejected_reason: str = ""


def loss_of(layer, X, y, backend="R2"):
    with torch.no_grad():
        r = layer.forward(X, backend=backend) - y
        return 0.5 * float((r * r).sum())


def lm_iteration(layer, X, y, alpha, backend="R2", max_retries=8,
                 alpha_min=1e-12, alpha_max=1e12, model_lambda=0.0,
                 jac_cache=None):
    """One trust-region LM iteration with exact rollback.

    Returns LMState.  Parameters are updated in-place iff accepted.
    """
    metric = Metric(layer)
    theta0 = layer.parameters_flat().detach().clone()

    with torch.no_grad():
        pred0 = layer.forward(X, backend=backend)
        r0 = (pred0 - y).reshape(-1)
        L_old = 0.5 * float(r0 @ r0)
        if model_lambda:
            L_old += 0.5 * model_lambda * float(theta0 @ theta0)

    J = explicit_jacobian_cached(layer, X, backend, jac_cache)
    st = LMState(alpha=alpha, loss_before=L_old)

    for attempt in range(max_retries):
        # recompute q, D and m(D) for the CURRENT alpha (spec §14)
        d = gn_solve(J, -r0, metric, st.alpha)
        r_pred = r0 + J @ d
        m_pred = 0.5 * float(r_pred @ r_pred)
        if model_lambda:
            th_new = theta0 + d
            m_pred += 0.5 * model_lambda * float(th_new @ th_new)
        st.predicted_loss = m_pred

        layer.set_flat(theta0 + d)
        try:
            with torch.no_grad():
                r_tr = (layer.forward(X, backend=backend) - y).reshape(-1)
                L_tr = 0.5 * float(r_tr @ r_tr)
                if model_lambda:
                    th_new = layer.parameters_flat()
                    L_tr += 0.5 * model_lambda * float(th_new @ th_new)
        except Exception:
            L_tr = float("nan")
        st.trial_loss = L_tr

        denom = L_old - m_pred
        if not math.isfinite(L_tr):
            rho = -float("inf")
            st.rejected_reason = "nonfinite_trial"
        elif abs(denom) < 1e-300:
            rho = -float("inf") if L_tr > L_old else 1.0
            st.rejected_reason = "degenerate_denominator"
        else:
            rho = (L_old - L_tr) / denom
        st.rho = rho

        if (not math.isfinite(L_tr)) or rho < 0.10:
            layer.set_flat(theta0)                      # EXACT rollback
            st.alpha = min(st.alpha * 4.0, alpha_max)
            st.retries = attempt + 1
            st.accepted = False
            continue

        st.accepted = True
        if rho > 0.75:
            st.alpha = max(st.alpha / 2.0, alpha_min)
        return st

    layer.set_flat(theta0)
    st.accepted = False
    if not st.rejected_reason:
        st.rejected_reason = "all_retries_failed"
    return st
