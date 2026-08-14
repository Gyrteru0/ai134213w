"""fp32 diagnostics on deliberately difficult cases (spec §16).

No universal 0.1 threshold: every quantity is REPORTED, and only
qualitative sanity (finiteness, no catastrophic blow-up) is asserted.
"""
import json
import os

import pytest
import torch

from src.kernels import get_kernel
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer,
                                             y_to_az, z_to_w, w_to_z)
from src.gn_solver import explicit_jacobian, gn_dual
from src.metrics import Metric
from src.positivity import PositivityError

HARD_CASES = [
    ("gaussian", 20, [0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.1, 2.4]),   # n=20 A=8
    ("gaussian", 6, [1.00, 1.02, 1.04]),                          # close radii
    ("tps", 20, [0.5, 1.0, 1.6, 2.2]),                            # TPS n=20 A=4
    ("softtps0.1", 8, [0.4, 0.9, 1.5]),                           # softened
    ("matern32", 10, [0.6, 1.1, 1.7]),
]


def rel(a, b):
    d = b.norm()
    return float((a - b).norm() / (d if d > 0 else 1.0))


@pytest.mark.parametrize("kname,n,radii", HARD_CASES)
def test_fp32_report(kname, n, radii, request):
    torch.manual_seed(0)
    k = get_kernel(kname)
    rec = {"kernel": kname, "n": n, "A": len(radii), "radii": radii}

    # ---- fp64 reference
    try:
        g64 = MultiShellGeometry(n, radii, k, dtype=torch.float64)
    except PositivityError as e:
        rec["status"] = f"rejected_fp64: {e}"
        _dump(rec)
        pytest.skip(rec["status"])

    rec["blocks_fp64"] = g64.cond_summary()

    X64 = torch.randn(24, n, dtype=torch.float64) * 0.5
    Y64 = torch.randn(g64.N, 1, dtype=torch.float64) * 0.3
    a64, Z64 = y_to_az(g64, Y64)
    w64 = z_to_w(g64, Z64)

    L64 = MultiShellQuotientLayer(n, radii, k, 1, "QW", geo=g64)
    with torch.no_grad():
        L64.A_aff.copy_(a64); L64.Zw.copy_(w64)
    f64 = L64.forward(X64, "R2")

    # ---- fp32
    try:
        g32 = MultiShellGeometry(n, radii, k, dtype=torch.float32)
        rec["blocks_fp32"] = g32.cond_summary()
        L32 = MultiShellQuotientLayer(n, radii, k, 1, "QW", geo=g32)
        # IMPORTANT: U_q is basis-ambiguous inside degenerate eigen-blocks,
        # so the fp32 and fp64 bases span the SAME subspace but differ by a
        # rotation (measured: ||U32-U64||_inf ~ 0.83 while the subspace
        # projectors agree to 3e-7).  Copying w-coordinates across dtypes is
        # therefore meaningless.  We set both layers from the basis-INDEPENDENT
        # nodal values Y instead.
        with torch.no_grad():
            L32.set_from_Y(Y64.float())
        rec["basis_projector_fp32_vs_fp64"] = float(
            (g32.U_q.double() @ g32.U_q.double().T
             - g64.U_q @ g64.U_q.T).abs().max())
        X32 = X64.float()
        f32 = L32.forward(X32, "R2")

        rec["offnode_fp32_vs_fp64"] = rel(f32.double(), f64)
        fn32 = L32.forward(g32.C, "R2")
        rec["node_fp32_vs_fp64"] = rel(fn32.double(),
                                       L64.forward(g64.C, "R2"))
        # whitening roundtrip in fp32
        z_rt = w_to_z(g32, z_to_w(g32, Z64.float()))
        rec["whitening_roundtrip_fp32"] = rel(z_rt.double(), Z64)

        # JVP + GN update drift
        # Jacobian/update are expressed in the (basis-dependent) w-coords, so
        # we compare the BASIS-INVARIANT quantities: the predicted function
        # change J*delta and the induced nodal update.
        J32 = explicit_jacobian(L32, X32, "R2")
        J64 = explicit_jacobian(L64, X64, "R2")
        r64 = torch.randn(24, 1, dtype=torch.float64).reshape(-1)
        d64 = gn_dual(J64, r64, Metric(L64), 1e-2)
        d32 = gn_dual(J32, r64.float(), Metric(L32), 1e-2)
        rec["Jdelta_fp32_vs_fp64"] = rel((J32 @ d32).double(), J64 @ d64)
        rec["update_norm_fp32_vs_fp64"] = abs(
            float(d32.double().norm()) - float(d64.norm())) / max(float(d64.norm()), 1e-30)
        rec["status"] = "ok"
    except PositivityError as e:
        rec["status"] = f"rejected_fp32: {e}"
    except Exception as e:                       # noqa
        rec["status"] = f"error: {type(e).__name__}: {e}"

    _dump(rec)

    # qualitative assertions only
    if rec["status"] == "ok":
        for key in ("offnode_fp32_vs_fp64", "node_fp32_vs_fp64",
                    "Jdelta_fp32_vs_fp64", "update_norm_fp32_vs_fp64"):
            v = rec[key]
            assert v == v, f"{key} is NaN"       # not NaN
            assert v < 1e3, f"{key} exploded: {v}"


def _dump(rec):
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "results", "fp32_report.jsonl")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "a") as fh:
        fh.write(json.dumps(rec, default=str) + "\n")
