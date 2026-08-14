"""Block operator actions and the positivity policy (spec §5, §8)."""
import pytest
import torch

from src.kernels import get_kernel
from src.multishell_quotient_forward import MultiShellGeometry
from src.positivity import (classify_block, whiten_block, PositivityError,
                            unit_roundoff)


def _radii(A):
    return [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())


@pytest.mark.parametrize("kname,n,A", [("tps", 3, 2), ("gaussian", 5, 3),
                                       ("matern32", 4, 4)])
def test_apply_block_matches_dense(kname, n, A):
    k = get_kernel(kname)
    g = MultiShellGeometry(n, _radii(A), k)
    V = torch.randn(g.qdim, 5, dtype=torch.float64)
    assert (g.apply_block(V, "K") - g.K_block @ V).abs().max() < 1e-12
    # inv and half/inv_half are mutually consistent
    W = g.apply_block(V, "inv_half")
    assert (g.apply_block(W, "half") - V).abs().max() < 1e-9
    assert (g.apply_block(g.apply_block(V, "inv"), "K") - V).abs().max() < 1e-9


@pytest.mark.parametrize("kname,n,A", [("tps", 3, 3), ("gaussian", 4, 2)])
def test_whitening_reconstructs_block(kname, n, A):
    k = get_kernel(kname)
    g = MultiShellGeometry(n, _radii(A), k)
    for name in ("B_odd", "B_even", "B_triv"):
        B = g.blocks[name]
        if B.numel() == 0:
            continue
        h = g.half[name]
        assert (h @ h - B).abs().max() < 1e-9 * max(1.0, float(B.abs().max()))


def test_positivity_states():
    """positive / numerically_zero / negative are classified correctly."""
    I = torch.eye(3, dtype=torch.float64)
    d = classify_block(I, "pos")
    assert d.state == "positive"

    Z = torch.zeros((3, 3), dtype=torch.float64)
    d = classify_block(Z, "zero")
    assert d.state == "numerically_zero"
    with pytest.raises(PositivityError):
        whiten_block(Z, d)                       # no silent floor

    Ng = -I
    d = classify_block(Ng, "neg")
    assert d.state == "negative"
    with pytest.raises(PositivityError):
        whiten_block(Ng, d, allow_jitter=True, jitter=1.0)   # never allowed


def test_jitter_is_recorded_as_model_change():
    Z = torch.zeros((2, 2), dtype=torch.float64)
    d = classify_block(Z, "zero")
    h, ih = whiten_block(Z, d, allow_jitter=True, jitter=1e-6)
    assert d.jitter == 1e-6
    assert torch.isfinite(h).all() and torch.isfinite(ih).all()


def test_diagnostics_fields_present():
    g = MultiShellGeometry(3, [0.5, 1.5], get_kernel("gaussian"))
    s = g.cond_summary()
    for name, d in s.items():
        for key in ("state", "lambda_min", "lambda_max", "condition",
                    "dim", "multiplicity", "jitter"):
            assert key in d
