"""Static algebra still holds after the torch port (spec §4)."""
import itertools

import pytest
import torch

from src.kernels import get_kernel, KERNEL_REGISTRY
from src.multishell_geometry import (build_centers, build_polynomial_matrix,
                                     build_dense_kernel)
from src.multishell_block_basis import (build_quotient_block_basis,
                                        build_full_block_basis,
                                        assemble_K_block, build_small_blocks,
                                        block_multiplicities)

CASES = list(itertools.product(["tps", "gaussian", "matern32", "softtps0.1"],
                               [2, 3, 5], [1, 2, 4]))


@pytest.mark.parametrize("kname,n,A", CASES)
def test_shapes_and_orthonormality(kname, n, A):
    k = get_kernel(kname)
    radii = [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())
    C = build_centers(n, radii)
    P = build_polynomial_matrix(C)
    Uq = build_quotient_block_basis(n, radii)
    N = 2 * n * A + 1
    assert C.shape == (N, n)
    assert P.shape == (N, n + 1)
    assert Uq.shape == (N, 2 * n * A - n)
    I = torch.eye(Uq.shape[1], dtype=Uq.dtype)
    assert (Uq.T @ Uq - I).abs().max() < 1e-11        # U_q^T U_q = I
    assert (P.T @ Uq).abs().max() < 1e-10             # P^T U_q = 0


@pytest.mark.parametrize("kname,n,A", CASES)
def test_block_operator_equality(kname, n, A):
    """U_q^T K U_q == K_block (operator equality, not just spectrum)."""
    k = get_kernel(kname)
    radii = [1.0] if A == 1 else list(torch.linspace(0.5, 2.5, A).tolist())
    C = build_centers(n, radii)
    K = build_dense_kernel(C, k)
    Uq = build_quotient_block_basis(n, radii)
    Kb = assemble_K_block(n, radii, k)
    assert (Uq.T @ K @ Uq - Kb).abs().max() < 1e-10


@pytest.mark.parametrize("n,A", [(3, 2), (5, 4)])
def test_block_shapes(n, A):
    k = get_kernel("gaussian")
    radii = list(torch.linspace(0.5, 2.5, A).tolist())
    b = build_small_blocks(n, radii, k)
    m = block_multiplicities(n, A)
    assert b["B_odd"].shape == (A - 1, A - 1)
    assert b["B_even"].shape == (A, A)
    assert b["B_triv"].shape == (A, A)
    assert m["B_odd"] == n and m["B_even"] == n - 1 and m["B_triv"] == 1


@pytest.mark.parametrize("n,A", [(3, 2), (4, 3)])
def test_full_basis_is_square_orthonormal(n, A):
    radii = list(torch.linspace(0.5, 2.5, A).tolist())
    U = build_full_block_basis(n, radii)
    N = 2 * n * A + 1
    assert U.shape == (N, N)
    assert (U.T @ U - torch.eye(N, dtype=U.dtype)).abs().max() < 1e-11
