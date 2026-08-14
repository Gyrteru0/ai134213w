"""
multishell_block_basis.py — explicit orthonormal block basis U_q and the
small blocks (B_odd, M_even, B_triv) for the multi-shell hyperoctahedron.

Torch port of `provenance/multishell_block_basis.py` (numpy), preserving
node ordering and sector conventions exactly.

Sectors (nodal space, before quotienting by Pi_1 = span{1, x}):

  ODD    (per coordinate i, per shell a):  (+s_a e_i) - (-s_a e_i)
         n*A vectors; K acts as I_n (x) M_odd.
         Quotient removes, per coordinate, the direction with shell
         weights proportional to s = (s_1..s_A)  ->  n*(A-1) columns,
         restricted operator I_n (x) B_odd  with B_odd = Q_s^T M_odd Q_s.

  EVEN   (per shell a, per contrast r of shape n-1): both signs get +.
         A*(n-1) vectors; K acts as I_{n-1} (x) M_even.  Untouched by the
         quotient (these are orthogonal to 1 and to x already).

  TRIV   apex + per-shell radial sums: A+1 vectors; K acts as T.
         Quotient removes the constant direction -> A columns,
         B_triv = Q_t^T T Q_t.

Shapes (spec §4):
    N      = 2*n*A + 1
    P      : (N, n+1)
    U_q    : (N, 2*n*A - n)
    B_odd  : (A-1, A-1)  repeated n times
    B_even : (A, A)      repeated n-1 times
    B_triv : (A, A)
"""
from __future__ import annotations

import math
import torch

from .kernels import RadialKernel
from .multishell_geometry import node_index


# ----------------------------------------------------------------- helpers
def _null_basis(v: torch.Tensor) -> torch.Tensor:
    """Orthonormal basis of null(v^T) for a single vector v, shape (k, k-1)."""
    v = v.reshape(-1)
    k = v.numel()
    vn = v / torch.linalg.norm(v)
    M = torch.eye(k, dtype=v.dtype, device=v.device) - torch.outer(vn, vn)
    U, S, _ = torch.linalg.svd(M)
    return U[:, : k - 1].contiguous()


def _even_contrast_basis(n: int, dtype, device) -> torch.Tensor:
    ones = torch.ones(n, dtype=dtype, device=device)
    return _null_basis(ones)                       # (n, n-1)


# ----------------------------------------------------------------- sectors
def odd_basis_nodal(n, A, dtype=torch.float64, device="cpu") -> torch.Tensor:
    N = 2 * n * A + 1
    B = torch.zeros((N, n * A), dtype=dtype, device=device)
    inv = 1.0 / math.sqrt(2.0)
    for i in range(n):
        for a in range(A):
            col = i * A + a
            B[node_index(a, i, +1, n), col] = inv
            B[node_index(a, i, -1, n), col] = -inv
    return B


def even_basis_nodal(n, A, dtype=torch.float64, device="cpu") -> torch.Tensor:
    N = 2 * n * A + 1
    if n < 2:
        return torch.zeros((N, 0), dtype=dtype, device=device)
    V = _even_contrast_basis(n, dtype, device)     # (n, n-1)
    B = torch.zeros((N, (n - 1) * A), dtype=dtype, device=device)
    inv = 1.0 / math.sqrt(2.0)
    for r in range(n - 1):
        for a in range(A):
            col = r * A + a
            for j in range(n):
                coef = V[j, r] * inv
                B[node_index(a, j, +1, n), col] = coef
                B[node_index(a, j, -1, n), col] = coef
    return B


def trivial_basis_nodal(n, A, dtype=torch.float64, device="cpu") -> torch.Tensor:
    N = 2 * n * A + 1
    B = torch.zeros((N, A + 1), dtype=dtype, device=device)
    B[0, 0] = 1.0
    inv = 1.0 / math.sqrt(2.0 * n)
    for a in range(A):
        col = 1 + a
        for j in range(n):
            B[node_index(a, j, +1, n), col] = inv
            B[node_index(a, j, -1, n), col] = inv
    return B


def build_full_block_basis(n, radii, dtype=torch.float64, device="cpu"):
    """Square orthonormal (N, N) basis in block order odd | even | trivial."""
    A = len(radii)
    return torch.cat([odd_basis_nodal(n, A, dtype, device),
                      even_basis_nodal(n, A, dtype, device),
                      trivial_basis_nodal(n, A, dtype, device)], dim=1)


def build_quotient_block_basis(n, radii, dtype=torch.float64, device="cpu"):
    """Orthonormal U_q of shape (N, 2nA - n) spanning null(P^T)."""
    A = len(radii)
    rad = torch.tensor(list(radii), dtype=dtype, device=device)
    N = 2 * n * A + 1

    if A == 1:
        # odd sector is entirely removed by the quotient (A-1 = 0)
        Bo_q = torch.zeros((N, 0), dtype=dtype, device=device)
    else:
        Qs = _null_basis(rad)                              # (A, A-1)
        Bo_full = odd_basis_nodal(n, A, dtype, device)     # (N, nA)
        cols = []
        for i in range(n):
            cols.append(Bo_full[:, i * A:(i + 1) * A] @ Qs)
        Bo_q = torch.cat(cols, dim=1)                      # (N, n(A-1))

    Be = even_basis_nodal(n, A, dtype, device)             # (N, A(n-1))

    u_const = torch.zeros(A + 1, dtype=dtype, device=device)
    u_const[0] = 1.0
    u_const[1:] = math.sqrt(2 * n)
    Qt = _null_basis(u_const)                              # (A+1, A)
    Bt_q = trivial_basis_nodal(n, A, dtype, device) @ Qt   # (N, A)

    U = torch.cat([Bo_q, Be, Bt_q], dim=1)
    assert U.shape == (N, 2 * n * A - n), (U.shape, (N, 2 * n * A - n))
    return U


# ------------------------------------------------------------ small blocks
def build_small_blocks(n, radii, kernel: RadialKernel,
                       dtype=torch.float64, device="cpu"):
    """Return dict with B_odd (A-1,A-1), B_even (A,A), B_triv (A,A).

    Analytic sector matrices (from the handoff derivation):
        M_odd [a,b] = phi(|s_a - s_b|) - phi(s_a + s_b)
        M_even[a,b] = phi(|s_a - s_b|) + phi(s_a + s_b)
                      - 2 phi(sqrt(s_a^2 + s_b^2))
        T[0,0]      = phi(0)
        T[0,a+1]    = sqrt(2n) phi(s_a)
        T[a+1,b+1]  = [ n(2 phi(|s_a-s_b|) + 2 phi(s_a+s_b))
                        + 4 n(n-1) phi(sqrt(s_a^2+s_b^2)) ] / (2n)
    """
    A = len(radii)
    rad = torch.tensor(list(radii), dtype=dtype, device=device)

    def ph(r):
        r = torch.as_tensor(r, dtype=dtype, device=device)
        return kernel.value_from_squared_distance(r * r)

    sa = rad.reshape(-1, 1)
    sb = rad.reshape(1, -1)
    d_minus = torch.abs(sa - sb)
    d_plus = sa + sb
    d_cross = torch.sqrt(sa ** 2 + sb ** 2)

    M_odd = ph(d_minus) - ph(d_plus)
    M_even = ph(d_minus) + ph(d_plus) - 2.0 * ph(d_cross)

    T = torch.zeros((A + 1, A + 1), dtype=dtype, device=device)
    T[0, 0] = ph(torch.zeros((), dtype=dtype, device=device))
    T[0, 1:] = math.sqrt(2 * n) * ph(rad)
    T[1:, 0] = T[0, 1:]
    per_axis = 2.0 * ph(d_minus) + 2.0 * ph(d_plus)
    T[1:, 1:] = (n * per_axis + n * (n - 1) * 4.0 * ph(d_cross)) / (2.0 * n)

    if A == 1:
        B_odd = torch.zeros((0, 0), dtype=dtype, device=device)
    else:
        Qs = _null_basis(rad)
        B_odd = Qs.T @ M_odd @ Qs

    u_const = torch.zeros(A + 1, dtype=dtype, device=device)
    u_const[0] = 1.0
    u_const[1:] = math.sqrt(2 * n)
    Qt = _null_basis(u_const)
    B_triv = Qt.T @ T @ Qt

    sym = lambda M: 0.5 * (M + M.T)
    return {"B_odd": sym(B_odd), "B_even": sym(M_even), "B_triv": sym(B_triv)}


def block_multiplicities(n, A):
    """Multiplicity of each small block inside K_block (quotient basis)."""
    return {"B_odd": n if A > 1 else 0,
            "B_even": n - 1,
            "B_triv": 1}


def assemble_K_block(n, radii, kernel, dtype=torch.float64, device="cpu"):
    """Block-diagonal K in the quotient block basis, shape (2nA-n, 2nA-n)."""
    A = len(radii)
    blocks = build_small_blocks(n, radii, kernel, dtype, device)
    mult = block_multiplicities(n, A)
    dim = n * (A - 1) + (n - 1) * A + A
    K = torch.zeros((dim, dim), dtype=dtype, device=device)
    off = 0
    for _ in range(mult["B_odd"]):
        k = A - 1
        K[off:off + k, off:off + k] = blocks["B_odd"]
        off += k
    for _ in range(mult["B_even"]):
        K[off:off + A, off:off + A] = blocks["B_even"]
        off += A
    K[off:off + A, off:off + A] = blocks["B_triv"]
    off += A
    assert off == dim
    return K
