"""
multishell_quotient_forward.py — off-node forward for the multi-shell
quotient layer, in four parameterisations and four backends.

Forward (spec §7).  With R_P = (P^T P)^{-1} P^T and P_X = [1, X]:

    D_X   = K_XC U_q  -  P_X R_P K U_q          (correction term, MANDATORY)
    H_Z   = D_X K_block^{-1}
    H_w   = D_X K_block^{-1/2}
    F(X)  = P_X A_aff + H_Z Z          (nodal quotient)
          = P_X A_aff + H_w w          (whitened)

Kernel coefficients:  lambda = U_q K_block^{-1/2} w.

WHY the correction term is mandatory: for the hyperoctahedron
P^T K U_q != 0 (measured ||P^T K U_q||_F / ||K|| ~= 0.63..0.99), so the
"affine + pure quotient" shortcut is invalid.  This was an open question in
Roadmap v6 §2.2 and is settled here in the negative.

Backends
--------
R0  dense augmented saddle  (reference, fp64)
R1  dense quotient          (dense Q_full, dense K_Q)
R2  explicit block quotient (U_q + small blocks + block whitening)
R3  structured block quotient (no dense U_q / K / K_Q materialised)

Parameterisations
-----------------
A0  augmented nodal    Y in R^{N x m},                metric M0 = I
Q1  quotient nodal-eq  (A_aff, Z), M1 = diag(P^T P, I)
Q2  quotient native    (A_aff, Z), M2 = diag(eta_A P^T P, K_block^{-1})
QW  quotient whitened  (A_aff, w), MW = diag(eta_A P^T P, I)
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional

import torch

from .kernels import RadialKernel
from .multishell_geometry import (build_centers, build_polynomial_matrix,
                                  build_dense_kernel, build_cross_kernel,
                                  dense_quotient_projector, squared_distances)
from .multishell_block_basis import (build_quotient_block_basis,
                                     build_small_blocks, block_multiplicities,
                                     assemble_K_block)
from .positivity import classify_block, whiten_block, BlockDiagnostics


# ============================================================ core geometry
class MultiShellGeometry:
    """Centres, P, U_q, small blocks + whitening, with positivity policy."""

    def __init__(self, n: int, radii, kernel: RadialKernel,
                 dtype=torch.float64, device="cpu",
                 allow_jitter: bool = False, jitter: float = 0.0):
        self.n = n
        self.radii = list(radii)
        self.A = len(self.radii)
        self.kernel = kernel
        self.dtype = dtype
        self.device = device

        self.C = build_centers(n, self.radii, dtype, device)
        self.N = self.C.shape[0]
        self.P = build_polynomial_matrix(self.C)
        self.npoly = self.P.shape[1]
        self.U_q = build_quotient_block_basis(n, self.radii, dtype, device)
        self.qdim = self.U_q.shape[1]

        self.PtP = self.P.T @ self.P
        self.PtP_inv = torch.linalg.inv(self.PtP)
        self.R_P = self.PtP_inv @ self.P.T                    # (n+1, N)

        self.blocks = build_small_blocks(n, self.radii, kernel, dtype, device)
        self.mult = block_multiplicities(n, self.A)

        # positivity diagnostics + whitening, per distinct small block
        self.diagnostics: Dict[str, BlockDiagnostics] = {}
        self.half: Dict[str, torch.Tensor] = {}
        self.inv_half: Dict[str, torch.Tensor] = {}
        for name in ("B_odd", "B_even", "B_triv"):
            B = self.blocks[name]
            d = classify_block(B, name, self.mult[name])
            self.diagnostics[name] = d
            if B.numel() == 0:
                z = torch.zeros((0, 0), dtype=dtype, device=device)
                self.half[name], self.inv_half[name] = z, z
            else:
                h, ih = whiten_block(B, d, allow_jitter, jitter)
                self.half[name], self.inv_half[name] = h, ih

        # dense objects (reference backends)
        self.K = build_dense_kernel(self.C, kernel)
        self.K_block = assemble_K_block(n, self.radii, kernel, dtype, device)
        self._KU = self.K @ self.U_q                          # (N, qdim)
        self._RP_KU = self.R_P @ self._KU                     # (n+1, qdim)

    # ---- block-structured actions (no dense K_block) --------------------
    def _block_slices(self):
        out, off = [], 0
        if self.A > 1:
            k = self.A - 1
            for _ in range(self.n):
                out.append(("B_odd", off, k)); off += k
        for _ in range(self.n - 1):
            out.append(("B_even", off, self.A)); off += self.A
        out.append(("B_triv", off, self.A)); off += self.A
        assert off == self.qdim
        return out

    def apply_block(self, V: torch.Tensor, which: str) -> torch.Tensor:
        """Apply block-diagonal operator to V (qdim, m) without dense K_block.

        which in {"K", "inv", "half", "inv_half"}.
        Uses batched matmul over repeated blocks (one factorisation per
        distinct block, applied by multiplicity).
        """
        assert V.shape[0] == self.qdim
        out = torch.empty_like(V)
        for name, off, k in self._block_slices():
            if which == "K":
                M = self.blocks[name]
            elif which == "half":
                M = self.half[name]
            elif which == "inv_half":
                M = self.inv_half[name]
            elif which == "inv":
                M = self.inv_half[name] @ self.inv_half[name]
            else:
                raise ValueError(which)
            out[off:off + k] = M @ V[off:off + k]
        return out

    def K_block_dense(self):
        return self.K_block

    def cond_summary(self):
        return {k: {"state": d.state, "lambda_min": d.lambda_min,
                    "lambda_max": d.lambda_max, "condition": d.condition,
                    "dim": d.dim, "multiplicity": d.multiplicity,
                    "jitter": d.jitter}
                for k, d in self.diagnostics.items()}


# ============================================================ correction op
def correction_operator(geo: MultiShellGeometry, X: torch.Tensor,
                        structured: bool = False) -> torch.Tensor:
    """D_X = K_XC U_q - P_X R_P K U_q,  shape (batch, qdim)."""
    K_XC = build_cross_kernel(X, geo.C, geo.kernel)
    P_X = build_polynomial_matrix(X)
    if structured:
        # avoid materialising (N, qdim) product each call: reuse cached
        return K_XC @ geo.U_q - P_X @ geo._RP_KU
    return K_XC @ geo.U_q - P_X @ geo._RP_KU


# ============================================================ parameter sets
@dataclass
class ParamsA0:
    Y: torch.Tensor                      # (N, m)

@dataclass
class ParamsQ:
    A_aff: torch.Tensor                  # (n+1, m)
    Z: torch.Tensor                      # (qdim, m)

@dataclass
class ParamsQW:
    A_aff: torch.Tensor                  # (n+1, m)
    w: torch.Tensor                      # (qdim, m)


def y_to_az(geo, Y):
    A_aff = geo.R_P @ Y
    Z = geo.U_q.T @ (Y - geo.P @ A_aff)
    return A_aff, Z

def az_to_y(geo, A_aff, Z):
    return geo.P @ A_aff + geo.U_q @ Z

def z_to_w(geo, Z):
    return geo.apply_block(Z, "inv_half")

def w_to_z(geo, w):
    return geo.apply_block(w, "half")


# ============================================================ forwards
def forward_R0_augmented(geo: MultiShellGeometry, X: torch.Tensor,
                         Y: torch.Tensor) -> torch.Tensor:
    """Dense augmented CPD saddle solve (reference).

        [ K   P ] [ lam ]   [ Y ]
        [ P^T 0 ] [ a   ] = [ 0 ]
        F(X) = K_XC lam + P_X a
    """
    N, npoly = geo.N, geo.npoly
    Z0 = torch.zeros((npoly, npoly), dtype=geo.dtype, device=geo.device)
    M = torch.cat([torch.cat([geo.K, geo.P], dim=1),
                   torch.cat([geo.P.T, Z0], dim=1)], dim=0)
    rhs = torch.cat([Y, torch.zeros((npoly, Y.shape[1]), dtype=geo.dtype,
                                    device=geo.device)], dim=0)
    sol = torch.linalg.solve(M, rhs)
    lam, a = sol[:N], sol[N:]
    K_XC = build_cross_kernel(X, geo.C, geo.kernel)
    P_X = build_polynomial_matrix(X)
    return K_XC @ lam + P_X @ a


def forward_R1_dense_quotient(geo: MultiShellGeometry, X: torch.Tensor,
                              A_aff: torch.Tensor, Z: torch.Tensor):
    """Dense quotient using Q_full and dense K_Q (independent of U_q)."""
    Q_full = dense_quotient_projector(geo.P)
    K_Q = Q_full.T @ geo.K @ Q_full
    # express Z (given in U_q coords) in Q_full coords
    R = Q_full.T @ geo.U_q                       # rotation between bases
    Z_q = R @ Z
    K_XC = build_cross_kernel(X, geo.C, geo.kernel)
    P_X = build_polynomial_matrix(X)
    D = K_XC @ Q_full - P_X @ (geo.R_P @ (geo.K @ Q_full))
    return P_X @ A_aff + D @ torch.linalg.solve(K_Q, Z_q)


def forward_R2_block(geo: MultiShellGeometry, X: torch.Tensor,
                     A_aff: torch.Tensor, Z: torch.Tensor):
    """Explicit block quotient: U_q + small blocks."""
    D = correction_operator(geo, X)
    return build_polynomial_matrix(X) @ A_aff + D @ geo.apply_block(Z, "inv")


def forward_R2_whitened(geo: MultiShellGeometry, X: torch.Tensor,
                        A_aff: torch.Tensor, w: torch.Tensor):
    D = correction_operator(geo, X)
    return build_polynomial_matrix(X) @ A_aff + D @ geo.apply_block(w, "inv_half")


def forward_R3_structured(geo: MultiShellGeometry, X: torch.Tensor,
                          A_aff: torch.Tensor, w: torch.Tensor):
    """Structured backend.

    STATUS: PARTIAL.  This routine avoids forming K_Q and K_block densely
    (it uses per-block application), but it still materialises U_q and the
    dense cross-kernel K_XC.  A true O(n*p) backend that never forms U_q
    is NOT RUN (spec §8 allows this, provided we do not claim otherwise).
    """
    D = correction_operator(geo, X, structured=True)
    return build_polynomial_matrix(X) @ A_aff + D @ geo.apply_block(w, "inv_half")


def kernel_coefficients(geo: MultiShellGeometry, w: torch.Tensor):
    """lambda = U_q K_block^{-1/2} w."""
    return geo.U_q @ geo.apply_block(w, "inv_half")


# ============================================================ layer wrapper
class MultiShellQuotientLayer(torch.nn.Module):
    """Trainable layer in one of the four parameterisations."""

    def __init__(self, n, radii, kernel, m_out=1, parameterization="QW",
                 dtype=torch.float64, device="cpu", eta_A=1.0,
                 allow_jitter=False, jitter=0.0, geo=None):
        super().__init__()
        self.geo = geo or MultiShellGeometry(n, radii, kernel, dtype, device,
                                             allow_jitter, jitter)
        self.mode = parameterization
        self.m_out = m_out
        self.eta_A = float(eta_A)
        g = self.geo
        # Always inherit dtype/device FROM THE GEOMETRY.  Passing a prebuilt
        # `geo` while leaving the default `dtype=float64` silently created
        # float64 parameters on a float32 geometry -> mixed-dtype matmul
        # RuntimeError.  This is the same class of bug as upstream's
        # `torch.zeros` downcast in PreparationPars (v6 §2.14).
        dtype, device = g.dtype, g.device
        if self.mode == "A0":
            self.Y = torch.nn.Parameter(torch.zeros((g.N, m_out), dtype=dtype,
                                                    device=device))
        else:
            self.A_aff = torch.nn.Parameter(
                torch.zeros((g.npoly, m_out), dtype=dtype, device=device))
            self.Zw = torch.nn.Parameter(
                torch.zeros((g.qdim, m_out), dtype=dtype, device=device))

    # ---- parameter <-> function conversions -------------------------
    def as_Y(self):
        g = self.geo
        if self.mode == "A0":
            return self.Y
        Z = self.Zw if self.mode in ("Q1", "Q2") else w_to_z(g, self.Zw)
        return az_to_y(g, self.A_aff, Z)

    def set_from_Y(self, Y):
        g = self.geo
        with torch.no_grad():
            if self.mode == "A0":
                self.Y.copy_(Y)
            else:
                a, Z = y_to_az(g, Y)
                self.A_aff.copy_(a)
                self.Zw.copy_(Z if self.mode in ("Q1", "Q2") else z_to_w(g, Z))

    def parameters_flat(self):
        if self.mode == "A0":
            return self.Y.reshape(-1)
        return torch.cat([self.A_aff.reshape(-1), self.Zw.reshape(-1)])

    def set_flat(self, v):
        g = self.geo
        with torch.no_grad():
            if self.mode == "A0":
                self.Y.copy_(v.reshape(g.N, self.m_out))
            else:
                k = g.npoly * self.m_out
                self.A_aff.copy_(v[:k].reshape(g.npoly, self.m_out))
                self.Zw.copy_(v[k:].reshape(g.qdim, self.m_out))

    # ---- forward -----------------------------------------------------
    def forward(self, X, backend="R2"):
        g = self.geo
        if self.mode == "A0":
            if backend != "R0":
                # A0 is defined by the augmented solve; other backends get
                # the equivalent (A_aff, Z) coordinates
                a, Z = y_to_az(g, self.Y)
                return _dispatch(g, X, a, Z, backend, whitened=False)
            return forward_R0_augmented(g, X, self.Y)
        whitened = (self.mode == "QW")
        return _dispatch(g, X, self.A_aff, self.Zw, backend, whitened)

    def forward_from_flat(self, v, X, backend="R2"):
        """Differentiable forward as an explicit function of the flat vector.

        `set_flat` copies under `no_grad`, which SEVERS the autograd graph;
        using it inside a jacobian closure silently yields J == 0.  This
        method rebuilds the parameters from `v` by reshaping (a view), so
        gradients flow back to `v`.
        """
        g = self.geo
        if self.mode == "A0":
            Y = v.reshape(g.N, self.m_out)
            if backend == "R0":
                return forward_R0_augmented(g, X, Y)
            a, Z = y_to_az(g, Y)
            return _dispatch(g, X, a, Z, backend, whitened=False)
        k = g.npoly * self.m_out
        A_aff = v[:k].reshape(g.npoly, self.m_out)
        Zw = v[k:].reshape(g.qdim, self.m_out)
        return _dispatch(g, X, A_aff, Zw, backend, whitened=(self.mode == "QW"))

    # ---- metric ------------------------------------------------------
    def metric_blocks(self):
        """Return (M_affine, kind) describing the parameter-space metric."""
        g = self.geo
        if self.mode == "A0":
            return ("I", None)
        if self.mode == "Q1":
            return ("PtP", "I")
        if self.mode == "Q2":
            return ("eta_PtP", "Kinv")
        if self.mode == "QW":
            return ("eta_PtP", "I")
        raise ValueError(self.mode)


def _dispatch(g, X, A_aff, Zw, backend, whitened):
    if backend == "R0":
        Y = az_to_y(g, A_aff, w_to_z(g, Zw) if whitened else Zw)
        return forward_R0_augmented(g, X, Y)
    if backend == "R1":
        Z = w_to_z(g, Zw) if whitened else Zw
        return forward_R1_dense_quotient(g, X, A_aff, Z)
    if backend == "R2":
        return (forward_R2_whitened(g, X, A_aff, Zw) if whitened
                else forward_R2_block(g, X, A_aff, Zw))
    if backend == "R3":
        w = Zw if whitened else z_to_w(g, Zw)
        return forward_R3_structured(g, X, A_aff, w)
    raise ValueError(backend)
