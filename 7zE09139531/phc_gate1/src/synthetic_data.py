"""synthetic_data.py — the six Gate 1 targets (spec §17)."""
from __future__ import annotations

import math
import torch


def _u(rng, size, n, dtype):
    return (torch.rand(size, n, generator=rng, dtype=dtype) * 2.0 - 1.0)


def make_target(name, X, rng=None):
    n = X.shape[1]
    dt = X.dtype
    if name == "affine":
        a = torch.linspace(0.5, 1.5, n, dtype=dt)
        return X @ a + 0.3
    if name == "smooth_additive":
        y = torch.sin(1.7 * X[:, 0])
        if n > 1:
            y = y + 0.5 * X[:, 1] ** 2
        if n > 2:
            y = y + 0.2 * torch.cos(2.0 * X[:, 2])
        return y
    if name == "interaction":
        return X[:, 0] * X[:, 1] if n > 1 else X[:, 0] ** 2
    if name == "rotated_ridge":
        g = torch.Generator().manual_seed(1234)
        u = torch.randn(n, generator=g, dtype=dt); u /= u.norm()
        v = torch.randn(n, generator=g, dtype=dt); v /= v.norm()
        return torch.sin(X @ u) + 0.3 * (X @ v) ** 2
    if name == "multiscale":
        y = torch.sin(X[:, 0])
        if n > 1:
            y = y + 0.3 * torch.sin(7.0 * X[:, 1])
        return y
    if name == "negative_control":
        s = torch.sign(X[:, 0] * X[:, 1]) if n > 1 else torch.sign(X[:, 0])
        return s
    raise KeyError(name)


TARGETS = ["affine", "smooth_additive", "interaction", "rotated_ridge",
           "multiscale", "negative_control"]


def make_split(target, n, seed, n_train=5000, n_val=1000, n_test=5000,
               dtype=torch.float64, scale=1.0):
    rng = torch.Generator().manual_seed(seed)
    out = {}
    for key, size in (("train", n_train), ("val", n_val), ("test", n_test)):
        X = _u(rng, size, n, dtype) * scale
        y = make_target(target, X).reshape(-1, 1)
        out[key] = (X, y)
    return out
