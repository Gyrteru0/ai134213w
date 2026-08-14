# GATE1_STATUS.md

**Overall: PARTIAL** (all correctness requirements PASS; R3 and fp32 production
policy remain PARTIAL by design)

Revision 2 — after the reviewer's data-integrity and protocol findings.
Everything below is from **clean, spec-sized runs**: 5 seeds, 5000/1000/5000
splits, three kernels, 3 × 1080 = **3240 training runs**, every record carrying
an immutable `run_id`.

| Area | Status | Evidence |
|---|---|---|
| correctness | **PASS** | 206 tests; R0/R1/R2/R3 agree < 5e-13 fp64; nodes < 3e-13; identity < 1e-12 |
| derivatives | **PASS** | JVP/VJP/FD < 1.9e-10; primal vs dual < 1.9e-13 |
| precision | **PARTIAL** | diagnostics complete; **production policy for rejected geometries not yet chosen** |
| training parity | **PASS** | **1620/1620** comparisons < 1e-9 across 3 kernels |
| data integrity | **PASS** | 3 × 1080 records, 1080 unique `run_id` each, 216 groups × exactly 5 seeds, single config signature per file |
| empirical benefit of Q2/QW | **NOT ESTABLISHED** | no accuracy advantage over A0/Q1 (expected: same function class, near-exact solver) |
| multi-shell benefit | **POSITIVE, KERNEL-DEPENDENT** | see §"Empirical" — the headline multiscale result is **Gaussian-only** |

Environment: Python 3.13.14, torch 2.13.0+cpu, numpy 2.3.5, scipy 1.17.1,
pytest 9.0.3. CPU only → all GPU runs **NOT RUN**.

---

## Response to the review

### 1. "672 records instead of 648" — real symptom, different root cause

The reviewer was right that the aggregate was wrong, and right to demand a
clean rerun. But the **raw training file was never contaminated**. Verified
before changing anything:

```
records in gate1_full.jsonl : 648
unique cells                : 648
duplicated cells            : 0
```

The 672 came from **my own aggregate invocation**:

```
python3 aggregate_gate1.py --inputs results/gate1_full.jsonl \
                                    results/gate1_smoke.jsonl
```

`gate1_smoke.jsonl` is a *different experiment* (n=3, A∈{1,3}, train=400,
seed 0) whose cell names collide with the full grid (n=5, A∈{1,4},
train=1200, seeds 0–2). Merging them produced exactly the artefacts reported:

| symptom | explanation |
|---|---|
| `records: 672` | 648 full + 24 smoke |
| `seeds=4` | full seeds {0,1,2} + smoke seed {0} |
| `condition 828 vs 1060` | smoke κ=138 (n=3) averaged against full κ=1059 (n=5) |

So it was an **aggregation-time** defect, not a duplicate-record defect.
That distinction matters: dedup by `run_id` alone would *not* have caught it,
because the smoke records were legitimately distinct runs. Both fixes are now
in place:

- `run_id` = SHA-256 over `{commit, seed, target, geometry, radii, kernel,
  parameterization, solver, dtype, alpha, model_lambda, split_hash}`, with
  `split_hash` computed from the actual data tensors;
- the runner asserts `len(records) == expected`, all IDs unique, all cells
  unique, and every group having exactly `len(seeds)` seeds;
- **the aggregator now refuses to merge incompatible configs**, which is what
  actually went wrong:

```
$ python3 aggregate_gate1.py --inputs results/gate1_full.jsonl results/gate1_smoke.jsonl
refusing to aggregate incompatible runs (kernel,n,dtype,n_train):
   ('gaussian', 5, 'float64', None): 648 records
   ('gaussian', 3, 'float64', None): 24 records
Aggregate each config separately, or pass --allow-mixed.
```

The old 3-seed/1200-split grid and the contaminated aggregate are kept for
audit in `results/archive_preliminary/` with explicit names.

### 2. Seeds 3 → 5, splits 1200 → 5000/1000/5000 — done

Both now match the assignment exactly. This required a performance fix,
because the first attempt at spec size timed out:

- **`gn_solve` auto-selects primal vs dual.** The dual system is
  `(batch·m)²` = 5000×5000 at spec size; the primal is `dim²` = 41×41. The
  two are proven equivalent (< 1e-10, asserted in tests), so the runner picks
  by size. Upstream PHC uses dual because its batches are small.
- **Exact Jacobian cache.** A single quotient layer is *linear in its
  parameters*, so `J` is independent of θ — measured
  `max|J(θ₀) − J(θ₁)| == 0.0` exactly, and asserted in
  `test_jacobian_is_parameter_independent_for_single_layer`. Caching across
  LM iterations is therefore exact, not an approximation. ~7× speedup
  (10.4 s → 1.5 s per 8-iteration run). **Must not be used for the nonlinear
  Gate 1B model**; `explicit_jacobian` stays the default.

### 3. One kernel → three kernels — done

`gaussian`, `tps`, `softtps0.1`, 1080 runs each. Matérn-3/2 config is
generated (`configs/gate1_full_matern32.json`) but **NOT RUN** (time).
This is a *pilot*, so the honest description is:

> three-kernel one-layer Gate matrix (3 × 1080 runs), Matérn NOT RUN

not "full Gate matrix over kernels".

### 4. Points I accept without qualification

- fp32 overall should be **PARTIAL**, not PASS: the diagnostics are complete
  but no production policy exists for rejected geometries. Changed.
- **R3 PARTIAL** is correct; no O(n·p) claim is made anywhere.
- The conditioning-optimised-radii negative result is the right framing:
  improving κ is not sufficient when κ is not the binding constraint.

---

## Required parity — 1620/1620 PASS

| kernel | records | unique IDs | A0/Q1 (n=270) | Q2/QW (n=270) |
|---|---|---|---|---|
| gaussian | 1080 | 1080 | max 7.43e-10 PASS | max 2.63e-11 PASS |
| tps | 1080 | 1080 | max 1.79e-13 PASS | max 3.26e-13 PASS |
| softtps0.1 | 1080 | 1080 | max 2.09e-13 PASS | max 3.55e-13 PASS |

## Empirical results (trust-LM, mean ± sd over 5 seeds)

| target | kernel | one_shell | multishell_fixed | condopt |
|---|---|---|---|---|
| smooth_additive | gaussian | 0.13222 ± .001 | **0.09166** ± .001 | 0.09166 ± .001 |
| | tps | 0.11289 ± .001 | **0.07478** ± .000 | 0.07552 ± .001 |
| | softtps0.1 | 0.11278 ± .001 | **0.07443** ± .000 | 0.07514 ± .001 |
| multiscale | gaussian | 0.19952 ± .001 | **0.11738** ± .001 | 0.12105 ± .001 |
| | tps | 0.19949 ± .001 | 0.19468 ± .001 | 0.19750 ± .000 |
| | softtps0.1 | 0.19949 ± .001 | 0.19453 ± .001 | 0.19743 ± .000 |
| rotated_ridge | gaussian | 0.09155 | 0.08638 | 0.08638 |
| | tps | 0.08675 | 0.08188 | 0.08195 |
| interaction | gaussian | 0.33522 ± .004 | 0.33586 ± .004 | 0.33586 ± .004 |
| | tps | 0.33525 ± .004 | 0.33605 ± .004 | 0.33613 ± .004 |
| negative_control | all three | ~1.0008 | ~1.0037–1.0042 | ~1.0037–1.0042 |

### The one result that changed under the clean protocol

Multi-shell gain, one_shell → multishell_fixed:

| kernel | multiscale | smooth_additive |
|---|---|---|
| gaussian | **+41.2 %** | +30.7 % |
| tps | **+2.4 %** | +33.8 % |
| softtps0.1 | **+2.5 %** | +34.0 % |

The smooth-additive gain (~30–34 %) is **kernel-independent and robust**.
The multiscale gain is **Gaussian-only**: 41 % for Gaussian, ~2 % for both
TPS variants. Reported from the single-kernel grid this looked like a general
property of multi-shell geometry; it is not. Gaussian has a finite
lengthscale, so distinct shell radii genuinely resolve distinct frequency
bands; TPS is scale-free (`φ(sr) = s²φ(r) + s²ln(s)·r²`), so extra shells add
far less independent multiscale capacity. **This vindicates the reviewer's
insistence on the kernel pilot** — it changed a headline conclusion.

Unchanged across all three kernels:
- `interaction` (x₁x₂) is **not improved** by shells (slightly worse). Extra
  shells add radial, not angular resolution; all nodes stay on the n axes.
- `negative_control` (sign(x₁x₂)) sits at RMSE ≈ 1.0 — near-zero explained
  variance, exactly as a negative control should.
- conditioning-optimised radii are **not better** than fixed radii.

## Stop conditions (§21) — none triggered

R0/R1/R2 agree; A0/Q1 and Q2/QW agree; derivatives pass; fp32 not
catastrophic; rollback bitwise. 

## NOT RUN / PARTIAL

| Item | Status |
|---|---|
| R3 true structured backend | **PARTIAL** — avoids dense `K_Q`/`K_block`, still materialises `U_q` and `K_XC`. Not O(n·p). |
| Matérn-3/2 training grid | **NOT RUN** — config exists, time-limited |
| GPU fp32 / fp16 | **NOT RUN** — no GPU |
| `check_10_learned_radii.py`, `PHC_STATIC_FOUNDATION_FINAL.md`, `PHC_v6_errata.md` | **NOT PROVIDED** in either handoff repo |
| Learned (data-optimised) radii | **NOT RUN** by design — forbidden by spec; `multishell_condopt` uses conditioning only, before training |
| Trainable radii / kernel-parameter derivatives | **NOT RUN** — fixed in this Gate |
| Coupled softmax / multiclass | **NOT RUN** — out of scope |
| fp32 production policy for rejected geometry | **OPEN** — reason precision is PARTIAL |

## Bugs

Six, in `BUGS_FOUND.md`. BUG-1 (`set_flat` detaching autograd → **J ≡ 0
silently**) and BUG-5 (isotropic ridge breaking reparameterisation
invariance) are the two with consequences beyond this repo. BUG-6 is the
aggregation-merge defect the reviewer surfaced.

## Next: Gate 1B

The open question is unchanged and is now the *only* thing blocking a verdict
on the native metric:

> Does the native metric / quotient geometry help in a small **nonlinear**
> two-layer model?

A one-layer model is linear in its parameters, so ρ ≈ 1, the solver is
near-exact, and there is structurally no room for the metric to matter. The
two-layer scaffold and a genuine nonlinear ρ ≠ 1 test already exist in
`tests/test_small_nonlinear.py`. Note that the Jacobian cache must be
disabled there.
