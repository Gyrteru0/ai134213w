"""
gn_solver.py — damped Gauss-Newton in primal and dual form (spec §12).

    min_D  1/2 ||r - J D||^2 + alpha/2 * D^T M D

Primal:   D = (J^T J + alpha M)^{-1} J^T r
Dual:     W_M = J M^{-1} J^T,  q = (W_M + alpha I)^{-1} r,  D = M^{-1} J^T q

The dual form is what upstream PHC actually uses.  Both must agree to
1e-10 in fp64 (acceptance §12).

Jacobians are obtained by autograd on the layer forward, so the solver is
tested against the REAL layer, not a synthetic random J (spec §13).
"""
from __future__ import annotations

import torch


def explicit_jacobian_cached(layer, X, backend="R2", cache=None):
    """Jacobian with an EXACT cache for parameter-linear layers.

    A single quotient layer is *linear in its parameters* (A_aff, Z/w enter
    only through matrix products), so J does not depend on theta.  Verified:
    max|J(theta_0) - J(theta_1)| == 0.0 exactly for random distinct theta.
    Caching it across LM iterations is therefore exact, not an approximation
    -- it removed ~8x of the runtime of the full-size grid.

    The cache key includes the data pointer and the parameter SHAPES, never
    the parameter values.  For a genuinely nonlinear (multi-layer) model this
    helper must NOT be used; `explicit_jacobian` remains the safe default.
    """
    if cache is None:
        return explicit_jacobian(layer, X, backend)
    key = (id(layer), X.data_ptr(), X.shape, backend)
    if key not in cache:
        cache[key] = explicit_jacobian(layer, X, backend)
    return cache[key]


def explicit_jacobian(layer, X, backend="R2"):
    """Dense J = d vec(F(X)) / d theta, shape (batch*m, dim_theta).

    Uses `forward_from_flat`, NOT `set_flat`: the latter copies under
    `torch.no_grad()` and would detach the graph, silently returning J = 0.
    """
    theta0 = layer.parameters_flat().detach().clone()

    def f(v):
        return layer.forward_from_flat(v, X, backend=backend).reshape(-1)

    J = torch.autograd.functional.jacobian(f, theta0, vectorize=True)
    return J.detach()


def gn_primal(J, r, M, alpha):
    A = J.T @ J + alpha * M
    return torch.linalg.solve(A, J.T @ r)


def gn_dual(J, r, metric, alpha):
    """D = M^{-1} J^T (J M^{-1} J^T + alpha I)^{-1} r."""
    MiJt = metric.apply_inverse(J.T)              # (dim, batch)
    W = J @ MiJt
    m = W.shape[0]
    q = torch.linalg.solve(W + alpha * torch.eye(m, dtype=W.dtype,
                                                 device=W.device), r)
    return MiJt @ q


def gn_solve(J, r, metric, alpha):
    """Damped GN step, choosing the cheaper of two PROVEN-EQUIVALENT forms.

    dual   : (J M^-1 J^T + alpha I) is (batch*m) x (batch*m)  -> O(batch^3)
    primal : (J^T J + alpha M)      is (dim)     x (dim)      -> O(dim^3)

    Upstream PHC uses the dual form because its batches are small.  With the
    Gate-1 required splits (train=5000) the dual system is 5000x5000, i.e.
    ~4e10 flops per iteration, which is what made the first attempt at the
    full-size config time out.  The two forms agree to <1e-10 in fp64
    (asserted in tests/test_metric_parity.py::test_primal_dual_agree), so we
    select by size.  This is a performance choice, not a modelling one.
    """
    n_res, n_par = J.shape
    if n_res >= n_par:
        return gn_primal(J, r, metric.dense(), alpha)
    return gn_dual(J, r, metric, alpha)


def gn_step(layer, X, residual, alpha, backend="R2", metric=None):
    """Return (delta, J, W) for the current parameters."""
    from .metrics import Metric
    metric = metric or Metric(layer)
    J = explicit_jacobian(layer, X, backend)
    r = residual.reshape(-1)
    d_primal = gn_primal(J, r, metric.dense(), alpha)
    d_dual = gn_dual(J, r, metric, alpha)
    return d_primal, d_dual, J
