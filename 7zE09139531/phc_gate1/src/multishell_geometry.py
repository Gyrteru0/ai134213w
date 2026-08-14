"""
multishell_geometry.py — centres, polynomial basis, dense kernel.

Multi-shell hyperoctahedron:

    C = {0} u  U_{a=1..A} { +- s_a e_i : i = 1..n }
    N = 2*n*A + 1

Node ordering (MUST match multishell_block_basis.py, inherited from the
handoff code):

    index 0                          -> origin (apex)
    index 1 + 2n*a + 2*i             -> +s_{a} e_{i}
    index 1 + 2n*a + 2*i + 1         -> -s_{a} e_{i}

Provenance: layout and block construction follow
`provenance/multishell_quotient_geometry.py` and
`provenance/multishell_block_basis.py` (handoff commit
bcd74c9f7b897348431813d2fd192d291fb4028d, repo Gyrteru0/grsdge).
"""
from __future__ import annotations

import torch

from .kernels import RadialKernel


def build_centers(n: int, radii, dtype=torch.float64, device="cpu") -> torch.Tensor:
    """Return C of shape (N, n) with N = 2*n*A + 1."""
    radii = list(radii)
    A = len(radii)
    N = 2 * n * A + 1
    C = torch.zeros((N, n), dtype=dtype, device=device)
    idx = 1
    for s in radii:
        for i in range(n):
            C[idx, i] = s
            C[idx + 1, i] = -s
            idx += 2
    assert idx == N
    return C


def node_index(a: int, i: int, sign: int, n: int) -> int:
    """Nodal index of (sign * s_a * e_i)."""
    return 1 + 2 * n * a + 2 * i + (0 if sign > 0 else 1)


def build_polynomial_matrix(C: torch.Tensor) -> torch.Tensor:
    """P = [1, C], shape (N, n+1)."""
    N = C.shape[0]
    ones = torch.ones((N, 1), dtype=C.dtype, device=C.device)
    return torch.cat([ones, C], dim=1)


def squared_distances(X: torch.Tensor, C: torch.Tensor) -> torch.Tensor:
    """Pairwise squared distances, shape (len(X), len(C)), clamped at 0."""
    x2 = (X * X).sum(dim=1, keepdim=True)
    c2 = (C * C).sum(dim=1, keepdim=True).T
    m = x2 + c2 - 2.0 * (X @ C.T)
    return torch.clamp(m, min=0.0)


def build_dense_kernel(C: torch.Tensor, kernel: RadialKernel) -> torch.Tensor:
    """K[i,j] = phi(||c_i - c_j||), shape (N, N)."""
    m = squared_distances(C, C)
    K = kernel.value_from_squared_distance(m)
    return 0.5 * (K + K.T)          # enforce exact symmetry


def build_cross_kernel(X: torch.Tensor, C: torch.Tensor,
                       kernel: RadialKernel) -> torch.Tensor:
    """K_XC[i,j] = phi(||x_i - c_j||), shape (len(X), N)."""
    return kernel.value_from_squared_distance(squared_distances(X, C))


def dense_quotient_projector(P: torch.Tensor) -> torch.Tensor:
    """Orthonormal basis Q_full (N, N-n-1) of null(P^T), via SVD."""
    N, npoly = P.shape
    U, S, _ = torch.linalg.svd(P, full_matrices=True)
    rank = int((S > S.max() * 1e-12).sum().item())
    if rank != npoly:
        raise RuntimeError(f"P rank {rank} != {npoly}")
    return U[:, npoly:].contiguous()


def conditioning_optimised_radii(n: int, A: int, kernel: RadialKernel,
                                 lo: float = 0.2, hi: float = 2.5,
                                 n_grid: int = 24, dtype=torch.float64):
    """Pick shell radii on a log grid minimising the worst block condition.

    NOTE (spec §17): this is a *conditioning-optimised* geometry chosen
    BEFORE training and WITHOUT looking at data.  It must not be called
    "learned radii".
    """
    from .multishell_block_basis import build_small_blocks
    import itertools
    import math

    if A == 1:
        return [1.0]
    grid = [lo * (hi / lo) ** (k / (n_grid - 1)) for k in range(n_grid)]
    best, best_kappa = None, float("inf")
    # search over increasing radii combinations (cheap for A <= 4)
    for combo in itertools.combinations(grid, A):
        radii = list(combo)
        try:
            blocks = build_small_blocks(n, radii, kernel, dtype=dtype)
        except Exception:
            continue
        kappa = 0.0
        bad = False
        for _, B in blocks.items():
            if B.numel() == 0:
                continue
            ev = torch.linalg.eigvalsh(B)
            lmin, lmax = float(ev.min()), float(ev.max())
            if lmin <= 0:
                bad = True
                break
            kappa = max(kappa, lmax / lmin)
        if bad or not math.isfinite(kappa):
            continue
        if kappa < best_kappa:
            best_kappa, best = kappa, radii
    if best is None:
        return [lo + (hi - lo) * k / max(A - 1, 1) for k in range(A)]
    return best
