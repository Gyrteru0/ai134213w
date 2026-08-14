"""
metrics.py — parameter-space metrics M and their inverse actions.

    A0 : M0 = I_N                                   (on Y)
    Q1 : M1 = diag(P^T P, I_Z)                      (on (A_aff, Z))
    Q2 : M2 = diag(eta_A P^T P, K_block^{-1})       (on (A_aff, Z))
    QW : MW = diag(eta_A P^T P, I_w)                (on (A_aff, w))

Everything acts blockwise on the flattened parameter vector, with the
output dimension m handled by stacking columns.

Key equivalences that Gate 1 must verify (spec §13):
    A0 == Q1   (kernel-independent reparameterisation)
    Q2 == QW   (whitening, kernel-dependent)
and NOT A0 == Q2.
"""
from __future__ import annotations

import torch


class Metric:
    """Metric on the flat parameter vector of a layer."""

    def __init__(self, layer):
        self.layer = layer
        self.g = layer.geo
        self.mode = layer.mode
        self.eta = layer.eta_A
        self.m = layer.m_out

    # ---------------- dense representation (small problems only) -------
    def dense(self) -> torch.Tensor:
        g, m = self.g, self.m
        if self.mode == "A0":
            d = g.N * m
            return torch.eye(d, dtype=g.dtype, device=g.device)
        PtP = (g.PtP if self.mode == "Q1" else self.eta * g.PtP).contiguous()
        if self.mode in ("Q1", "QW"):
            Mz = torch.eye(g.qdim, dtype=g.dtype, device=g.device)
        elif self.mode == "Q2":
            Mz = torch.linalg.inv(g.K_block_dense())
        else:
            raise ValueError(self.mode)
        # kron with I_m because parameters are (dim, m) flattened row-major.
        # .contiguous() is required: torch.kron rejects tensors whose strides
        # span non-contiguous subspaces (e.g. the output of linalg.inv here).
        Im = torch.eye(m, dtype=g.dtype, device=g.device)
        A = torch.kron(PtP, Im)
        B = torch.kron(Mz.contiguous(), Im)
        d = A.shape[0] + B.shape[0]
        M = torch.zeros((d, d), dtype=g.dtype, device=g.device)
        M[:A.shape[0], :A.shape[0]] = A
        M[A.shape[0]:, A.shape[0]:] = B
        return 0.5 * (M + M.T)

    # ---------------- matrix-free inverse action ------------------------
    def apply_inverse(self, V: torch.Tensor) -> torch.Tensor:
        """M^{-1} V for V shaped (dim_total, k).

        Parameters are flattened row-major as (dim, m) -> dim*m, so the
        metric is kron(M_dim, I_m) and the inverse acts by contracting the
        LEADING axis after reshaping to (dim, m*k).  No permutes needed.
        """
        g, m = self.g, self.m
        if self.mode == "A0":
            return V
        V = V if V.dim() == 2 else V.reshape(-1, 1)
        k = V.shape[1]
        na = g.npoly * m
        Va, Vz = V[:na], V[na:]

        PtP_inv = g.PtP_inv if self.mode == "Q1" else g.PtP_inv / self.eta
        Va_out = (PtP_inv @ Va.reshape(g.npoly, m * k)).reshape(na, k)

        if self.mode in ("Q1", "QW"):
            Vz_out = Vz
        elif self.mode == "Q2":
            # M_z = K_block^{-1}, so M_z^{-1} = K_block
            Vz_out = g.apply_block(Vz.reshape(g.qdim, m * k),
                                   "K").reshape(g.qdim * m, k)
        else:
            raise ValueError(self.mode)
        return torch.cat([Va_out, Vz_out], dim=0)
