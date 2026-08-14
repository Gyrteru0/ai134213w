# PHC Gate 1 — multi-shell quotient forward, derivatives, precision, one-layer training

Implementation of the Gate 1 assignment: a single **correct, differentiable,
block-whitened multi-shell quotient PHC layer** plus honest one-layer
validation curves.

No Stiefel, no ARD, no gates, no trees, no attention, no ensembles, no HIGGS,
no 500 layers. Deliberately.

## Provenance

| Artefact | Source |
|---|---|
| Original PHC | `xolod7/polyharmonic-cascade` @ `36946cc01496e8ae5264bec20dc90d3f123b0842` |
| Public handoff | `Gyrteru0/oifewifojew1` @ `1758e884a02cd174144cc49354dd9dc507a6cedd` |
| Static algebra | `Gyrteru0/grsdge` @ `bcd74c9f7b897348431813d2fd192d291fb4028d` |

Unmodified upstream/static files are kept verbatim in `provenance/`:
`multishell_block_basis.py`, `multishell_quotient_geometry.py`,
`test_metric_parity_v2.py`, `upstream_collective.py`.

**Missing from the handoff** (requested but not present in either repo,
recorded as `NOT RUN` where they would have been used):
`check_10_learned_radii.py`, `PHC_STATIC_FOUNDATION_FINAL.md`,
`PHC_v6_errata.md`.

## Install / run

```bash
pip install -r requirements.txt          # exact versions in requirements.lock.txt
pytest -q                                # 190 tests, no long training
python run_gate1.py --config configs/gate1_smoke.json
python run_gate1.py --config configs/gate1_full.json
python aggregate_gate1.py --inputs results/gate1_full.jsonl results/gate1_smoke.jsonl
```

## Layout

```
src/kernels.py                       TPS, Gaussian, Matern-3/2, softened TPS
src/multishell_geometry.py           centres, P, dense K, cond-optimised radii
src/multishell_block_basis.py        U_q, small blocks, K_block (torch port)
src/positivity.py                    3-state policy, no silent eigenvalue floor
src/multishell_quotient_forward.py   geometry + 4 backends + 4 parameterisations
src/metrics.py                       M0 / M1 / M2 / MW and inverse actions
src/gn_solver.py                     primal + dual damped Gauss-Newton
src/trust_lm.py                      trust-region LM with exact rollback
src/synthetic_data.py                the six targets
```

## What the four backends and parameterisations are

Backends: **R0** dense augmented saddle (reference), **R1** dense quotient
(`Q_full`, dense `K_Q`), **R2** explicit block quotient (`U_q` + small blocks),
**R3** structured (per-block application, no dense `K_Q`/`K_block`).

Parameterisations: **A0** augmented nodal `Y` (metric `I`), **Q1** quotient
`(A_aff, Z)` with `M1 = diag(PᵀP, I)`, **Q2** with `M2 = diag(η PᵀP, K_block⁻¹)`,
**QW** whitened `(A_aff, w)`, `Z = K_block^{1/2} w`.

Verified: `A0 ≡ Q1`, `Q2 ≡ QW`, and `A0 ≢ Q2` (demonstrated numerically).

## Experimental protocol (revision 2)

Clean, spec-sized grids only. Each file is ONE configuration:

| file | kernel | runs | seeds | split |
|---|---|---|---|---|
| `results/gate1_full_gaussian.jsonl` | Gaussian | 1080 | 0-4 | 5000/1000/5000 |
| `results/gate1_full_tps.jsonl` | TPS | 1080 | 0-4 | 5000/1000/5000 |
| `results/gate1_full_softtps01.jsonl` | softened TPS | 1080 | 0-4 | 5000/1000/5000 |
| `results/archive_preliminary/` | — | — | — | superseded 3-seed/1200 grid, kept for audit |

Matern-3/2 config exists but is **NOT RUN**. Every record carries an
immutable `run_id`; the runner asserts count/uniqueness/seeds-per-group and
the aggregator **refuses to merge incompatible configs** (see BUG-6).
Aggregate one file at a time:

```bash
python aggregate_gate1.py --inputs results/gate1_full_gaussian.jsonl                           --out results/aggregate_gaussian.md
```

## Honest status

See `GATE1_STATUS.md` for PASS/FAIL/PARTIAL per area and `BUGS_FOUND.md`
for the four defects found while building this. `R3` is **PARTIAL**: it
avoids dense `K_Q`/`K_block` but still materialises `U_q` and `K_XC`, so it
is *not* an O(n·p) production backend and is not presented as one.
