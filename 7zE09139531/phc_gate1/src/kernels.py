"""
kernels.py — differentiable radial kernels, parameterised by SQUARED distance.

All kernels expose the same API:

    value_from_squared_distance(m)   ->  phi(sqrt(m))
    dvalue_dm(m)                     ->  d phi / d m
    name()                           ->  str

Working in m = r^2 avoids a sqrt (and its derivative singularity at r=0)
in every kernel that is naturally a function of r^2.

CRITICAL (Gate 1 spec §3): the legacy `collective.py` bug must NOT be
repeated.  Upstream clamps the forward value (`md[md<f] = f`) but
differentiates the UNCLAMPED formula, so the analytic derivative
disagrees with the true derivative of the implemented function inside the
clamp region (verified in v6 §2.13: at distance 1e-6 the analytic value is
-3.20e-5 while the finite difference is 0).

Here we use a single consistent smooth branch near m = 0 for TPS, and we
apply exactly the same branch in both value and derivative, so that

    d/dm value_from_squared_distance(m)  ==  dvalue_dm(m)

holds to finite-difference accuracy everywhere, including at m = 0.
"""
from __future__ import annotations

import math
import torch

# --------------------------------------------------------------------------
# TPS branch threshold.
#
# phi(m) = 0.5 * m * log(m) -> 0 as m -> 0+, and dphi/dm = 0.5*(log m + 1)
# -> -inf.  The value is continuous, the derivative is not.  We therefore
# expose the true limiting value phi(0) = 0 and, for the derivative, we
# freeze the derivative at the threshold for m < M_FLOOR.  This makes the
# implemented FUNCTION exactly:
#
#     phi(m) = 0.5*m*log(m)                      for m >= M_FLOOR
#     phi(m) = 0.5*m*log(M_FLOOR)                for m <  M_FLOOR   (linear)
#
# which is C^0 at the join and whose derivative IS what dvalue_dm returns.
# The spec requires derivative tests away from centres, but this keeps the
# pair (value, derivative) mutually consistent everywhere, which is the
# actual bug we are avoiding.
# --------------------------------------------------------------------------
M_FLOOR_TPS = 1e-30


class RadialKernel:
    """Abstract radial kernel in squared-distance parameterisation."""

    def value_from_squared_distance(self, m: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError

    def dvalue_dm(self, m: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError

    def name(self) -> str:
        raise NotImplementedError

    # convenience
    def value_from_r(self, r: torch.Tensor) -> torch.Tensor:
        return self.value_from_squared_distance(r * r)

    def __repr__(self) -> str:
        return f"<{self.name()}>"


class TPS(RadialKernel):
    r"""Thin-plate spline  phi(r) = r^2 log r = 0.5 * m * log m."""

    def __init__(self, m_floor: float = M_FLOOR_TPS):
        self.m_floor = m_floor

    def value_from_squared_distance(self, m):
        m = torch.as_tensor(m)
        safe = torch.clamp(m, min=self.m_floor)
        # linear continuation below the floor keeps value/derivative consistent
        logm = torch.log(safe)
        return 0.5 * m * logm

    def dvalue_dm(self, m):
        m = torch.as_tensor(m)
        safe = torch.clamp(m, min=self.m_floor)
        below = m < self.m_floor
        d = 0.5 * (torch.log(safe) + 1.0)
        # in the linear region the derivative of 0.5*m*log(M_FLOOR) is const
        d_lin = 0.5 * torch.log(torch.as_tensor(self.m_floor, dtype=m.dtype,
                                                device=m.device))
        return torch.where(below, d_lin.expand_as(d), d)

    def name(self):
        return "TPS"


class SoftenedTPS(RadialKernel):
    r"""phi_eps(r) = 0.5 (r^2 + eps^2) log(r^2 + eps^2).

    NOTE (spec §3): this is *not* log sqrt(r^2 + eps^2).
    Smooth for eps > 0; reduces to TPS at eps = 0.
    """

    def __init__(self, eps: float = 0.1):
        self.eps = float(eps)

    def value_from_squared_distance(self, m):
        m = torch.as_tensor(m)
        t = m + self.eps ** 2
        return 0.5 * t * torch.log(t)

    def dvalue_dm(self, m):
        m = torch.as_tensor(m)
        t = m + self.eps ** 2
        return 0.5 * (torch.log(t) + 1.0)

    def name(self):
        return f"softTPS(eps={self.eps:g})"


class Gaussian(RadialKernel):
    r"""phi(r) = exp(-r^2 / l^2)."""

    def __init__(self, lengthscale: float = 1.0):
        self.l = float(lengthscale)

    def value_from_squared_distance(self, m):
        m = torch.as_tensor(m)
        return torch.exp(-m / (self.l ** 2))

    def dvalue_dm(self, m):
        m = torch.as_tensor(m)
        return -torch.exp(-m / (self.l ** 2)) / (self.l ** 2)

    def name(self):
        return f"Gaussian(l={self.l:g})"


class Matern32(RadialKernel):
    r"""phi(r) = (1 + sqrt(3) r / l) exp(-sqrt(3) r / l).

    d/dm = (d/dr)(dr/dm) = (d/dr) / (2 r).
    d phi/dr = -3 r / l^2 * exp(-sqrt3 r / l), hence
    d phi/dm = -(3 / (2 l^2)) exp(-sqrt3 r / l), which is finite at r = 0.
    """

    def __init__(self, lengthscale: float = 1.0):
        self.l = float(lengthscale)

    def value_from_squared_distance(self, m):
        m = torch.as_tensor(m)
        r = torch.sqrt(torch.clamp(m, min=0.0))
        z = math.sqrt(3.0) * r / self.l
        return (1.0 + z) * torch.exp(-z)

    def dvalue_dm(self, m):
        m = torch.as_tensor(m)
        r = torch.sqrt(torch.clamp(m, min=0.0))
        z = math.sqrt(3.0) * r / self.l
        return -(3.0 / (2.0 * self.l ** 2)) * torch.exp(-z)

    def name(self):
        return f"Matern32(l={self.l:g})"


KERNEL_REGISTRY = {
    "tps": lambda: TPS(),
    "gaussian": lambda: Gaussian(1.0),
    "matern32": lambda: Matern32(1.0),
    "softtps0.1": lambda: SoftenedTPS(0.1),
}


def get_kernel(name: str) -> RadialKernel:
    key = name.lower().replace(" ", "")
    if key not in KERNEL_REGISTRY:
        raise KeyError(f"unknown kernel {name!r}; have {sorted(KERNEL_REGISTRY)}")
    return KERNEL_REGISTRY[key]()
