#!/usr/bin/env python3
"""run_gate1.py — one-layer training experiments (spec §17) with JSONL logs (§19)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import random
import subprocess
import sys
import time
import tracemalloc

import collections

import numpy as np
import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.kernels import get_kernel
from src.metrics import Metric
from src.multishell_geometry import conditioning_optimised_radii
from src.multishell_quotient_forward import (MultiShellGeometry,
                                             MultiShellQuotientLayer)
from src.gn_solver import (explicit_jacobian, explicit_jacobian_cached,
                           gn_dual, gn_solve)
from src.positivity import PositivityError
from src.synthetic_data import make_split, TARGETS
from src.trust_lm import lm_iteration, loss_of


def git_commit():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return "uncommitted"


def env_info():
    return {"python": platform.python_version(), "torch": torch.__version__,
            "numpy": np.__version__, "platform": platform.platform()}


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)


def make_run_id(fields):
    """Immutable content-addressed ID for one experimental cell."""
    return hashlib.sha256(canonical_json(fields).encode()).hexdigest()


def split_hash(d):
    """Hash of the actual data tensors, so a split change invalidates the ID."""
    h = hashlib.sha256()
    for key in ("train", "val", "test"):
        X, y = d[key]
        h.update(np.ascontiguousarray(X.detach().cpu().numpy()).tobytes())
        h.update(np.ascontiguousarray(y.detach().cpu().numpy()).tobytes())
    return h.hexdigest()[:32]


def set_seed(s):
    random.seed(s); np.random.seed(s); torch.manual_seed(s)


def rmse(pred, y):
    return float(torch.sqrt(torch.mean((pred - y) ** 2)))


_RADII_CACHE = {}


def geometry_for(kind, n, A, kernel, dtype):
    if kind == "one_shell":
        return [1.0]
    if kind == "multishell_fixed":
        return list(torch.linspace(0.5, 2.5, A).tolist())
    if kind == "multishell_condopt":
        # conditioning-optimised; NOT "learned radii" (spec §17).
        # Cached: the search depends only on (n, A, kernel, dtype) and is
        # data-independent, so recomputing it per run wasted ~15 s each time.
        key = (n, A, kernel.name(), str(dtype))
        if key not in _RADII_CACHE:
            _RADII_CACHE[key] = conditioning_optimised_radii(n, A, kernel,
                                                             dtype=dtype)
        return _RADII_CACHE[key]
    raise KeyError(kind)


def train_direct_ridge(layer, X, y, ridge=1e-8, backend="R2"):
    """Reference linear solve: the model is linear in its parameters.

    The ridge MUST be applied in the layer's own metric M, not as an
    isotropic `ridge * I`.  An isotropic ridge penalises ||theta||^2 in
    whatever coordinates happen to be in use, so it is NOT invariant under
    reparameterisation: A0 would penalise ||Y||^2 while Q1 penalises
    ||a||^2 + ||z||^2.  Measured consequence of the isotropic version:
    A0/Q1 prediction parity degraded to ~2e-7 and Q2/QW to ~1e-4 for the
    `direct` solver, while both were exact (<1e-12) for the iterative
    solvers.  Using `ridge * M` restores the required parity.
    """
    theta0 = layer.parameters_flat().detach().clone()
    J = explicit_jacobian(layer, X, backend)
    with torch.no_grad():
        f0 = layer.forward(X, backend).reshape(-1)
    r = (y.reshape(-1) - f0)
    M = Metric(layer).dense()
    A = J.T @ J + ridge * M
    d = torch.linalg.solve(A, J.T @ r)
    layer.set_flat(theta0 + d)
    return layer


def run_one(cfg, target, geom_kind, mode, solver, seed, writer):
    dtype = torch.float64 if cfg["dtype"] == "float64" else torch.float32
    n, A = cfg["n"], cfg["A"]
    kernel = get_kernel(cfg["kernel"])
    set_seed(seed)

    radii = geometry_for(geom_kind, n, A, kernel, dtype)
    d = make_split(target, n, seed, cfg["n_train"], cfg["n_val"], cfg["n_test"],
                   dtype=dtype)
    sh = split_hash(d)
    rec = {"timestamp": time.time(), "commit": git_commit(),
           "environment": env_info(), "seed": seed, "dtype": cfg["dtype"],
           "kernel": cfg["kernel"], "n": n, "A": len(radii),
           "radii": [float(r) for r in radii], "backend": cfg["backend"],
           "parameterization": mode, "geometry": geom_kind, "solver": solver,
           "target": target, "lm_alpha": cfg["lm_damping_alpha"],
           "model_lambda": cfg["model_regularization_lambda"],
           "eta_A": cfg["affine_metric_eta"],
           "split_hash": sh, "n_train": cfg["n_train"], "n_val": cfg["n_val"],
           "n_test": cfg["n_test"], "iters": cfg["iters"]}
    rec["run_id"] = make_run_id({
        "commit": rec["commit"], "seed": seed, "target": target,
        "geometry": geom_kind, "radii": rec["radii"], "kernel": cfg["kernel"],
        "parameterization": mode, "solver": solver, "dtype": cfg["dtype"],
        "alpha": cfg["lm_damping_alpha"],
        "model_lambda": cfg["model_regularization_lambda"],
        "split_hash": sh})

    try:
        geo = MultiShellGeometry(n, radii, kernel, dtype=dtype)
    except PositivityError as e:
        rec.update(status="rejected_geometry", error=str(e))
        writer(rec); return rec

    rec["blocks"] = geo.cond_summary()
    rec["condition"] = max((b["condition"] for b in rec["blocks"].values()
                            if b["dim"]), default=float("nan"))
    rec["lambda_min"] = min((b["lambda_min"] for b in rec["blocks"].values()
                             if b["dim"]), default=float("nan"))
    rec["lambda_max"] = max((b["lambda_max"] for b in rec["blocks"].values()
                             if b["dim"]), default=float("nan"))

    Xtr, ytr = d["train"]; Xva, yva = d["val"]; Xte, yte = d["test"]

    layer = MultiShellQuotientLayer(n, radii, kernel, m_out=1,
                                    parameterization=mode, geo=geo,
                                    eta_A=cfg["affine_metric_eta"])

    jac_cache = {}
    tracemalloc.start()
    t0 = time.time()
    accepted = rejected = 0
    curve = []
    try:
        if solver == "direct":
            train_direct_ridge(layer, Xtr, ytr, cfg["direct_ridge"],
                               cfg["backend"])
            accepted = 1
        else:
            alpha = cfg["lm_damping_alpha"]
            for it in range(cfg["iters"]):
                if solver == "fixed_gn":
                    theta = layer.parameters_flat().detach().clone()
                    J = explicit_jacobian_cached(layer, Xtr, cfg["backend"],
                                                 jac_cache)
                    with torch.no_grad():
                        r = (ytr.reshape(-1)
                             - layer.forward(Xtr, cfg["backend"]).reshape(-1))
                    dd = gn_solve(J, r, Metric(layer), alpha)
                    layer.set_flat(theta + dd)
                    accepted += 1
                else:                                   # trust_lm
                    st = lm_iteration(layer, Xtr, ytr, alpha,
                                      backend=cfg["backend"],
                                      model_lambda=cfg["model_regularization_lambda"],
                                      jac_cache=jac_cache)
                    alpha = st.alpha
                    accepted += int(st.accepted)
                    rejected += int(not st.accepted)
                    rec["last_rho"] = st.rho
                    rec["predicted_loss"] = st.predicted_loss
                    rec["trial_loss"] = st.trial_loss
                    rec["retries"] = st.retries
                with torch.no_grad():
                    curve.append(rmse(layer.forward(Xva, cfg["backend"]), yva))
            rec["lm_alpha_final"] = alpha
        status = "ok"
    except Exception as e:                                # noqa
        status = f"error: {type(e).__name__}: {e}"
    wall = time.time() - t0
    cur, peak = tracemalloc.get_traced_memory(); tracemalloc.stop()

    with torch.no_grad():
        try:
            pr_tr = layer.forward(Xtr, cfg["backend"])
            pr_va = layer.forward(Xva, cfg["backend"])
            pr_te = layer.forward(Xte, cfg["backend"])
            rec["train_rmse"] = rmse(pr_tr, ytr)
            rec["val_rmse"] = rmse(pr_va, yva)
            rec["test_rmse"] = rmse(pr_te, yte)
            rec["test_pred_head"] = [float(v) for v in pr_te[:8, 0]]
            theta = layer.parameters_flat()
            rec["model_reg_energy"] = float(theta @ theta)
            if mode in ("Q2", "QW"):
                w = layer.Zw
                rec["native_energy"] = float((w * w).sum())
        except Exception as e:                            # noqa
            status = f"eval_error: {type(e).__name__}: {e}"

    rec.update(status=status, accepted_steps=accepted, rejected_steps=rejected,
               wall_time=wall, memory_peak_bytes=int(peak),
               val_curve=curve, loss_before=None)
    writer(rec)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()
    cfg = json.load(open(args.config))
    out = args.out or os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "results", cfg["run_name"] + ".jsonl")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    # Resume support: skip cells already present in the JSONL so an
    # interrupted grid can be continued without recomputing.
    done = set()
    if args.resume and os.path.exists(out):
        for line in open(out):
            try:
                r = json.loads(line)
            except Exception:
                continue
            done.add((r.get("target"), r.get("geometry"),
                      r.get("parameterization"), r.get("solver"), r.get("seed")))
        print(f"resume: {len(done)} records already present in {out}")
    fh = open(out, "a" if args.resume else "w")

    def writer(rec):
        fh.write(json.dumps(rec, default=str) + "\n"); fh.flush()

    total = 0
    for target in cfg["targets"]:
        for geom in cfg["geometries"]:
            for mode in cfg["parameterizations"]:
                for solver in cfg["solvers"]:
                    for seed in cfg["seeds"]:
                        if (target, geom, mode, solver, seed) in done:
                            continue
                        r = run_one(cfg, target, geom, mode, solver, seed, writer)
                        total += 1
                        print(f"[{total:4d}] {target:<17} {geom:<20} {mode:<3} "
                              f"{solver:<9} s{seed} -> {r.get('status','?')[:28]:<28} "
                              f"test={r.get('test_rmse', float('nan')):.5f}")
    fh.close()

    # ---- integrity assertions (reviewer requirement) ------------------
    recs = [json.loads(l) for l in open(out) if l.strip()]
    expected = (len(cfg["targets"]) * len(cfg["geometries"])
                * len(cfg["parameterizations"]) * len(cfg["solvers"])
                * len(cfg["seeds"]))
    ids = [r["run_id"] for r in recs]
    cells = [(r["target"], r["geometry"], r["parameterization"], r["solver"],
              r["seed"]) for r in recs]
    groups = collections.Counter((r["target"], r["geometry"],
                                  r["parameterization"], r["solver"])
                                 for r in recs)
    bad = {k: v for k, v in groups.items() if v != len(cfg["seeds"])}
    assert len(recs) == expected, f"expected {expected} records, got {len(recs)}"
    assert len(set(ids)) == expected, (
        f"run_id collision: {expected - len(set(ids))} duplicates")
    assert len(set(cells)) == expected, "duplicate (target,geom,param,solver,seed)"
    assert not bad, f"groups without exactly {len(cfg['seeds'])} seeds: {bad}"
    assert len({r["kernel"] for r in recs}) == 1, "mixed kernels in one file"
    assert len({r["split_hash"] for r in recs}) == (
        len(cfg["targets"]) * len(cfg["seeds"])), "unexpected split variety"
    print(f"\nwrote {total} records to {out}")
    print(f"INTEGRITY OK: {len(recs)} records, {len(set(ids))} unique run_ids, "
          f"all groups have exactly {len(cfg['seeds'])} seeds")


if __name__ == "__main__":
    main()
