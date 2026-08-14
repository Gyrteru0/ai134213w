# BUGS_FOUND.md — defects discovered while implementing Gate 1

Four defects. Two were in my own Gate 1 code, one was in a Gate 1 *test*,
and one is a pre-existing upstream defect confirmed independently.
All are reproduced by tests in this repo.

---

## BUG-1 (Gate 1 code, CRITICAL, fixed) — `set_flat` silently detached the graph, giving J ≡ 0

**Symptom.** Ten `test_param_jvp_vjp_and_fd` cases failed with
`rel(J@v, fd) == 1.0`; the analytic Jacobian was *exactly zero* while
central differences were non-zero.

**Cause.** The Jacobian closure did

```python
def f(v):
    layer.set_flat(v)                     # copies under torch.no_grad()
    return layer.forward(X).reshape(-1)
```

`set_flat` writes into `Parameter`s with `copy_` inside `no_grad()`, so `v`
is disconnected from the output. `torch.autograd.functional.jacobian`
dutifully returned a zero matrix — **silently**, with no error.

**Why it matters beyond this repo.** A zero Jacobian does not crash a
Gauss-Newton loop: `(JᵀJ + αM)⁻¹Jᵀr = 0`, so every step is a no-op and the
loss simply never improves. Anyone porting PHC to torch this way would see
"training does nothing" and blame the optimiser or the damping.

**Fix.** Added `MultiShellQuotientLayer.forward_from_flat(v, X, backend)`
which reshapes `v` into the parameter blocks (a differentiable view) instead
of copying into `Parameter`s. `explicit_jacobian` now uses it.

**Guard.** `tests/test_jvp_vjp.py::test_param_jvp_vjp_and_fd` compares
`J@v` against central differences, so a re-detached graph fails immediately.

---

## BUG-2 (Gate 1 code, fixed) — layer ignored the dtype of a supplied geometry

**Symptom.** Three fp32 cases died with
`RuntimeError: expected m1 and m2 to have the same dtype`.

**Cause.** `MultiShellQuotientLayer(..., geo=g32)` kept its own default
`dtype=torch.float64` when a prebuilt geometry was passed, so float64
parameters met a float32 geometry in the first matmul.

**Fix.** The layer now always inherits `dtype`/`device` **from the
geometry**.

**Note.** This is structurally the *same class* of defect as the upstream
`PreparationPars` bug (BUG-4): a dtype decided in one place and silently
disagreeing with another.

---

## BUG-3 (Gate 1 *test*, fixed) — comparing fp32/fp64 through basis-dependent coordinates

**Symptom.** fp32 vs fp64 off-node error reported as **1.8 (≈180 %)** while
the whitening round-trip in the same run was a healthy 6.6e-7. Inconsistent.

**Cause.** The test copied the *whitened coordinates* `w` from the fp64 run
into the fp32 layer. But `U_q` is built from an SVD null-space and is
**basis-ambiguous inside degenerate eigen-blocks**: the fp32 and fp64 bases
span the same subspace but differ by a rotation. Measured:

```
||U_q(fp32) - U_q(fp64)||_inf            = 8.3e-1     <- looks catastrophic
||U U^T (fp32) - U U^T (fp64)||_inf      = 3.0e-7     <- subspace is fine
```

So the "error" was a coordinate mismatch, not precision loss.

**Fix.** Set both layers from the basis-**independent** nodal values `Y`,
and compare basis-invariant quantities (predictions, `J·Δ`, `‖Δ‖`).
After the fix the same cases report 5.6e-5 / 6.6e-7 / 7.5e-7.

**Lesson for the project.** Any cross-run, cross-precision or cross-machine
comparison of PHC parameters must go through `Y` (or through predictions),
never through `Z`/`w`. Checkpoints storing `w` are not portable across
builds. This deserves a line in the spec.

---

## BUG-4 (upstream `collective.py`, pre-existing, NOT fixed here) — clamp/derivative inconsistency

Confirmed independently, matching Roadmap v6 §2.13.

`Portion`/`CalcIgnis` clamp the squared distance (`md[md<f] = f`,
`f = 1e-10`) so the implemented forward is **constant** inside
`‖x-c‖ < 1e-5`, hence its true derivative there is 0. `Inaccuracy`
differentiates the *unclamped* formula and returns a non-zero value.

```
distance 1e-6 :  Inaccuracy = -3.20e-5,  finite difference = 0     MISMATCH
distance 2e-5 :  Inaccuracy = -6.13e-4,  finite difference = -6.13e-4
```

This breaks the Gauss-Newton correspondence for any sample closer than
1e-5 to a centre.

**How Gate 1 avoids it.** `src/kernels.py` uses one consistent branch for
both value and derivative, and
`tests/test_jvp_vjp.py::test_kernel_dvalue_dm_matches_finite_difference`
checks `dvalue_dm` against the derivative of *the function actually
implemented*, for all four kernels.

**Recommended upstream patch** (independent of everything else):
zero the derivative for clamped entries, or use the softened kernel.

---

## Non-bug, worth recording: positivity policy fires on Gaussian in fp32

`gaussian n=20 A=8` and `gaussian n=6 A=3` (close radii) are **rejected in
fp32** by the §5 policy: `B_odd` has `lambda_min = 6.7e-08` / `2.6e-07`
within `±tau`, i.e. numerically zero at single precision. In fp64 the same
blocks are `positive` with condition 5.5e7 / 1.0e4.

This is the policy working as specified — refusing to silently floor an
eigenvalue — not a failure. It does mean **Gaussian multi-shell with many
or closely-spaced shells is not usable in fp32 without documented jitter**.

---

## BUG-5 (Gate 1 runner, fixed) — isotropic ridge in the direct solver broke required parity

**Symptom.** After the full 648-run grid, the spec §17 parity check failed
for **54 of 324** comparisons — but *only* for `solver=direct`:

```
 A0/Q1 direct    n=51  max=1.95e-07   median=1.20e-08   FAIL
 A0/Q1 fixed_gn  n=50  max=3.27e-13   median=2.14e-14   pass
 A0/Q1 trust_lm  n=48  max=9.61e-11   median=2.65e-12   pass
 Q2/QW direct    n=48  max=9.86e-05   median=8.45e-06   FAIL
 Q2/QW fixed_gn  n=48  max=2.45e-13   median=6.88e-15   pass
 Q2/QW trust_lm  n=48  max=3.46e-11   median=7.53e-13   pass
```

The clean split by solver ruled out the forward algebra (shared by all
three) and pointed at the direct solver itself.

**Cause.** `train_direct_ridge` used `J^T J + ridge * I`. An isotropic
ridge penalises `||theta||^2` **in whatever coordinates are currently in
use**, so it is not invariant under reparameterisation: A0 regularises
`||Y||^2` while Q1 regularises `||a||^2 + ||z||^2`, and QW regularises
`||w||^2` while Q2 regularises `z^T K^{-1} z`. Different regularisers =
different minimisers, hence a real (small) prediction difference.

The iterative solvers were unaffected because they already apply the
metric `M` through `gn_dual`.

**Fix.** Use `J^T J + ridge * M` with `M = Metric(layer).dense()`.

```
metric_ridge=False   A0/Q1=2.935e-08   Q2/QW=4.589e-05   FAIL
metric_ridge=True    A0/Q1=9.197e-11   Q2/QW=3.658e-13   PASS
```

The 216 `direct` records were discarded and recomputed; the final grid is
648/648 `ok` with **324/324 parity comparisons passing**.

**Guard.** `tests/test_direct_solver_metric.py` checks parity with the
metric ridge and *also* asserts that the isotropic version still breaks it,
so the regression guard cannot silently become vacuous.

**Wider lesson.** Any regularisation, damping or preconditioner added to
PHC must be expressed in the parameter metric. This is the same principle
that makes `A0 ≢ Q2` a feature rather than a bug — and it is easy to
violate accidentally in a "reference" solver.

---

## BUG-6 (aggregation, fixed) — silent merge of incompatible experiment configs

**Reported by review as** "672 records instead of 648 / seeds=4 / condition
828 vs 1060", diagnosed there as leftover or re-executed records in
`gate1_full.jsonl`.

**What was actually true.** The raw training file was clean:

```
records in gate1_full.jsonl : 648
unique cells                : 648
duplicated cells            : 0
```

The corruption was introduced **at aggregation time** by my own command:

```bash
python3 aggregate_gate1.py --inputs results/gate1_full.jsonl \
                                    results/gate1_smoke.jsonl
```

`gate1_smoke.jsonl` is a *different experiment* — n=3, A∈{1,3}, train=400,
seed 0 — whose `(target, geometry, parameterization, solver)` keys collide
with the full grid's (n=5, A∈{1,4}, train=1200, seeds 0–2). Merging produced
every reported artefact:

| symptom | cause |
|---|---|
| `records: 672` | 648 full + 24 smoke |
| `seeds=4` | full {0,1,2} ∪ smoke {0} |
| `condition 828` vs `1060` | smoke κ=138 (n=3) averaged with full κ=1059 (n=5) |

**Why this matters methodologically.** Deduplicating by `run_id` would
**not** have caught it: the smoke records are legitimately distinct runs with
distinct IDs. The defect is that two incompatible *configurations* were
pooled into one mean. ID uniqueness and config homogeneity are different
invariants and both are needed.

**Fix (three layers).**

1. Every record carries `run_id = sha256(canonical_json({commit, seed,
   target, geometry, radii, kernel, parameterization, solver, dtype, alpha,
   model_lambda, split_hash}))`, with `split_hash` taken from the actual
   data tensors.
2. The runner asserts, at the end of every sweep: expected record count,
   all `run_id` unique, all cells unique, every group with exactly
   `len(seeds)` seeds, single kernel per file.
3. The aggregator refuses to merge records whose
   `(kernel, n, dtype, n_train)` signature differs, unless `--allow-mixed`
   is passed explicitly:

```
refusing to aggregate incompatible runs (kernel,n,dtype,n_train):
   ('gaussian', 5, 'float64', None): 648 records
   ('gaussian', 3, 'float64', None): 24 records
```

**Follow-on defect found while fixing this.** The first `run_id` patch
silently did nothing: it keyed off `"affine_metric_eta"` while the record
actually stores `"eta_A"`, so the string replacement never matched and 1080
records were written without IDs. Caught by the new assertion
(`KeyError: 'run_id'`) rather than by inspection — which is the point of
having the assertion. The completed records were valid, so IDs were
backfilled deterministically (flagged `run_id_backfilled: true`) rather than
burning ~20 min recomputing an identical grid; subsequent kernel grids
passed integrity natively.
