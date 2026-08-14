"""
positivity.py — explicit 3-state positivity policy (spec §5).

Rule: NEVER silently replace eigenvalues with a positive floor.

For each block B:

    tau = 100 * u_dtype * max(||B||_2, 1)

    lambda_min >  tau   ->  "positive"           whitening allowed
    |lambda_min| <= tau ->  "numerically_zero"   error, or documented jitter
    lambda_min < -tau   ->  "negative"           reject kernel/geometry

Any jitter applied is logged and counts as a MODEL CHANGE.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Optional

import torch


def unit_roundoff(dtype: torch.dtype) -> float:
    return float(torch.finfo(dtype).eps) / 2.0


@dataclass
class BlockDiagnostics:
    name: str
    dim: int
    lambda_min: float
    lambda_max: float
    condition: float
    trace: float
    logdet: float
    tau: float
    state: str
    jitter: float = 0.0
    multiplicity: int = 1

    def to_dict(self):
        return asdict(self)


class PositivityError(RuntimeError):
    pass


def classify_block(B: torch.Tensor, name: str = "B", multiplicity: int = 1,
                   jitter: float = 0.0) -> BlockDiagnostics:
    """Diagnose one symmetric block. `jitter` is recorded, not applied here."""
    if B.numel() == 0:
        return BlockDiagnostics(name, 0, float("nan"), float("nan"),
                                float("nan"), 0.0, 0.0, 0.0,
                                "empty", jitter, multiplicity)
    Bs = 0.5 * (B + B.T)
    ev = torch.linalg.eigvalsh(Bs.to(torch.float64))
    lmin = float(ev.min())
    lmax = float(ev.max())
    norm2 = max(abs(lmin), abs(lmax))
    tau = 100.0 * unit_roundoff(B.dtype) * max(norm2, 1.0)

    if lmin > tau:
        state = "positive"
    elif abs(lmin) <= tau:
        state = "numerically_zero"
    else:
        state = "negative"

    cond = float(lmax / lmin) if lmin > 0 else float("inf")
    logdet = float(torch.log(ev.clamp(min=1e-300)).sum()) if lmin > 0 else float("nan")
    return BlockDiagnostics(name, int(B.shape[0]), lmin, lmax, cond,
                            float(ev.sum()), logdet, tau, state,
                            jitter, multiplicity)


def whiten_block(B: torch.Tensor, diag: BlockDiagnostics,
                 allow_jitter: bool = False, jitter: float = 0.0):
    """Return (B^{1/2}, B^{-1/2}) honouring the positivity policy.

    - positive          -> whiten directly
    - numerically_zero  -> PositivityError unless allow_jitter, then jitter
                           is APPLIED and RECORDED (model change)
    - negative          -> always PositivityError (reject geometry/kernel)
    """
    if B.numel() == 0:
        z = torch.zeros((0, 0), dtype=B.dtype, device=B.device)
        return z, z

    Bs = 0.5 * (B + B.T)

    if diag.state == "negative":
        raise PositivityError(
            f"block {diag.name}: lambda_min={diag.lambda_min:.3e} < -tau="
            f"{-diag.tau:.3e}; kernel/geometry rejected (spec §5)")

    if diag.state == "numerically_zero":
        if not allow_jitter or jitter <= 0.0:
            raise PositivityError(
                f"block {diag.name}: lambda_min={diag.lambda_min:.3e} within "
                f"+-tau={diag.tau:.3e}; refusing silent floor. Pass "
                f"allow_jitter=True with explicit jitter (spec §5).")
        Bs = Bs + jitter * torch.eye(Bs.shape[0], dtype=Bs.dtype,
                                     device=Bs.device)
        diag.jitter = jitter

    w, V = torch.linalg.eigh(Bs)
    if float(w.min()) <= 0:
        raise PositivityError(
            f"block {diag.name}: non-positive eigenvalue {float(w.min()):.3e} "
            f"after policy; refusing to whiten.")
    half = (V * torch.sqrt(w)) @ V.T
    inv_half = (V * torch.rsqrt(w)) @ V.T
    return 0.5 * (half + half.T), 0.5 * (inv_half + inv_half.T)
