#!/usr/bin/env python3
"""aggregate_gate1.py — build the Gate 1 summary tables from JSONL logs."""
from __future__ import annotations

import argparse
import collections
import json
import math
import os
from collections import defaultdict


def load(path):
    return [json.loads(l) for l in open(path) if l.strip()]


def mean(v):
    v = [x for x in v if x is not None and isinstance(x, (int, float))
         and math.isfinite(x)]
    return sum(v) / len(v) if v else float("nan")


def table_by_target(recs):
    rows = defaultdict(list)
    for r in recs:
        if r.get("status") != "ok":
            continue
        key = (r["target"], r["geometry"], r["parameterization"], r["solver"])
        rows[key].append(r)
    out = []
    for key, group in sorted(rows.items()):
        out.append({
            "target": key[0], "geometry": key[1], "param": key[2],
            "solver": key[3], "seeds": len(group),
            "train_rmse": mean([g.get("train_rmse") for g in group]),
            "val_rmse": mean([g.get("val_rmse") for g in group]),
            "test_rmse": mean([g.get("test_rmse") for g in group]),
            "accepted": mean([g.get("accepted_steps") for g in group]),
            "rejected": mean([g.get("rejected_steps") for g in group]),
            "wall": mean([g.get("wall_time") for g in group]),
            "cond": mean([g.get("condition") for g in group]),
        })
    return out


def parity_check(recs):
    """A0 vs Q1 and Q2 vs QW test predictions, per (target, geom, solver, seed)."""
    idx = {}
    for r in recs:
        if r.get("status") != "ok" or "test_pred_head" not in r:
            continue
        idx[(r["target"], r["geometry"], r["solver"], r["seed"],
             r["parameterization"])] = r["test_pred_head"]
    out = []
    for (t, g, s, seed, p), v in list(idx.items()):
        for a, b in (("A0", "Q1"), ("Q2", "QW")):
            if p != a:
                continue
            other = idx.get((t, g, s, seed, b))
            if other is None:
                continue
            d = max(abs(x - y) for x, y in zip(v, other))
            out.append({"pair": f"{a}/{b}", "target": t, "geometry": g,
                        "solver": s, "seed": seed, "max_abs_diff": d,
                        "pass": d < 1e-9})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", nargs="+", required=True)
    ap.add_argument("--out", default="results/aggregate.md")
    ap.add_argument("--allow-mixed", action="store_true",
                    help="permit aggregating incompatible configs (unsafe)")
    args = ap.parse_args()

    recs = []
    for p in args.inputs:
        if os.path.exists(p):
            recs += load(p)

    # ---- guard against silently merging incompatible configurations ----
    # ROOT CAUSE of the "672 records / seeds=4 / condition 828 vs 1060"
    # anomaly: aggregate was invoked on gate1_full.jsonl AND gate1_smoke.jsonl
    # together.  Smoke is a DIFFERENT experiment (n=3, A in {1,3}, train=400,
    # seed 0) whose cells collide by name with full (n=5, A in {1,4},
    # train=1200, seeds 0-2).  The raw full file was never contaminated
    # (648 records, 648 unique cells, 0 duplicates) -- the aggregate call was.
    sig = collections.Counter(
        (r.get("kernel"), r.get("n"), r.get("dtype"), r.get("n_train"))
        for r in recs)
    if len(sig) > 1 and not args.allow_mixed:
        raise SystemExit(
            "refusing to aggregate incompatible runs (kernel,n,dtype,n_train):\n"
            + "\n".join(f"   {k}: {v} records" for k, v in sig.items())
            + "\nAggregate each config separately, or pass --allow-mixed.")

    # ---- integrity: no duplicate cells, unique run_ids ----------------
    cells = collections.Counter((r.get("target"), r.get("geometry"),
                                 r.get("parameterization"), r.get("solver"),
                                 r.get("seed")) for r in recs)
    dups = {k: v for k, v in cells.items() if v > 1}
    ids = [r.get("run_id") for r in recs if r.get("run_id")]
    integrity = {"records": len(recs), "unique_cells": len(cells),
                 "duplicate_cells": len(dups),
                 "run_ids_present": len(ids),
                 "unique_run_ids": len(set(ids))}
    if dups and not args.allow_mixed:
        raise SystemExit(f"duplicate experimental cells: {list(dups)[:5]}")

    tab = table_by_target(recs)
    par = parity_check(recs)

    seeds_per_group = collections.Counter(
        len({r["seed"] for r in recs
             if (r["target"], r["geometry"], r["parameterization"],
                 r["solver"]) == g})
        for g in {(r["target"], r["geometry"], r["parameterization"],
                   r["solver"]) for r in recs})
    lines = ["# Gate 1 aggregate\n",
             f"records: {len(recs)}  ok: {sum(1 for r in recs if r.get('status')=='ok')}"
             f"  rejected/error: {sum(1 for r in recs if r.get('status')!='ok')}\n",
             f"\nintegrity: {integrity}",
             f"\nseeds-per-group histogram: {dict(seeds_per_group)}",
             f"\nconfig signature (kernel,n,dtype,n_train): "
             f"{ {str(k): v for k, v in sig.items()} }\n",
             "\n## Test RMSE by configuration\n",
             "| target | geometry | param | solver | seeds | train | val | test | acc | rej | wall s | max cond |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in tab:
        lines.append(
            f"| {r['target']} | {r['geometry']} | {r['param']} | {r['solver']} "
            f"| {r['seeds']} | {r['train_rmse']:.5f} | {r['val_rmse']:.5f} "
            f"| {r['test_rmse']:.5f} | {r['accepted']:.1f} | {r['rejected']:.1f} "
            f"| {r['wall']:.2f} | {r['cond']:.2e} |")

    lines += ["\n## Required parity (spec §17): max |pred difference| < 1e-9\n",
              "| pair | target | geometry | solver | seed | max abs diff | pass |",
              "|---|---|---|---|---|---|---|"]
    for p in par:
        lines.append(f"| {p['pair']} | {p['target']} | {p['geometry']} | "
                     f"{p['solver']} | {p['seed']} | {p['max_abs_diff']:.3e} | "
                     f"{'PASS' if p['pass'] else 'FAIL'} |")
    n_fail = sum(1 for p in par if not p["pass"])
    lines.append(f"\nparity comparisons: {len(par)}, failures: {n_fail}\n")

    # statuses
    st = defaultdict(int)
    for r in recs:
        st[str(r.get("status"))[:60]] += 1
    lines += ["\n## Status counts\n", "| status | count |", "|---|---|"]
    for k, v in sorted(st.items(), key=lambda x: -x[1]):
        lines.append(f"| {k} | {v} |")

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    open(args.out, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[:60]))
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
