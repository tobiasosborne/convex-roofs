# `al-fast`: high-performance solver for the entanglement of formation and Bloch convex roofs

Rust library and command-line solver implementing Part two ("Formation without a dense master",
Statements 12–16) and Part one (exact rational Bloch polynomial exchange with Bernstein pricing,
Statements 1–5) of `nodes/al-simplex.md`, together with the basis-independent lower bounds,
logarithmic PPT product-test fields, continuity allowances, and finite symmetric templates of
`nodes/al-lower.md` (Statements 2, 3, 7, 13).

## Build

From the repository root, using `bin/light` (2 threads, 4 GB cap):

```bash
bin/light -- env CARGO_BUILD_JOBS=2 cargo build --manifest-path src/al-fast/Cargo.toml --release
```

The release binary is written to `src/al-fast/target/release/al-fast` (compiled with
`-C target-cpu=native`, LTO, AVX2+FMA via `faer` 0.24, and `rayon`).

## Correctness test suite

One command from the repository root (63 tests, runs in ~70 seconds on 2 threads):

```bash
bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast
```

It checks:
- all 30 instances in `runs/al-simplex/reference.json` (15 exact rational Bloch certificates
  replayed independently by `src/al-simplex/verify.py`; 15 formation instances with independent
  NumPy reconstruction of `rho` and exact `U == recomputed_cost + continuity_allowance_upper`),
- formula targets from `runs/al-simplex/large.json` through `d = 100`,
- Reviewer E's near-pure isotropic truncation instances (`mu = 0.9e-12` at `d = 10, 20`) and
  ultra-tiny tail continuity widening (`mu = 0.4e-15`), verifying zero silent truncation and
  `L <= E_F <= U`,
- locally rotated `isotropic`, `Werner`, `embedded-2x2`, and `rho_2 x Phi_k` states,
- Statement 3 `ppt_log`, adaptive atom growth (`--adaptive-m`), and isolated `chart_cover` (`--only-chart`),
- equivalence of dense `rho`, explicit eigenbasis, and preparation inputs,
- random two-qubit states against Wootters' exact formula,
- strict separation of `"lower": "proved"` and `"lower": "search"`,
- smoothed Newton Jacobian singular value and non-contact far-margin smoke check,
- 19 out-of-domain / invalid-input / nonpositive-tolerance refusal tests (including non-orthonormal
  eigenvectors, non-Hermitian matrices, negative eigenvalues, and trace defects `> 1e-12`).

## Command-line usage

```bash
# Solve a single JSON instance (formation or bloch)
src/al-fast/target/release/al-fast solve INSTANCE.json \
  --tol 1e-6 --threads 8 --ensemble-out ensemble.json --witness

# Run all 30 reference instances
bin/light -- src/al-fast/target/release/al-fast reference runs/al-simplex/reference.json --threads 2

# Run implicit formula targets from runs/al-simplex/large.json
systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- \
  src/al-fast/target/release/al-fast large runs/al-simplex/large.json --max-rank 400 --threads 8

# Solve a Haar-random Wishart state with adaptive atom growth up to m = 6400
src/al-fast/target/release/al-fast random --d 20 --rank 400 --seed 20281610 \
  --m 400 --adaptive-m --max-m 6400 --c32 --threads 8 --tol 1e-4

# Run the smoothed unitary-perturbation experiment for a centre JSON
src/al-fast/target/release/al-fast smoothed CENTRE.json \
  --samples 50 --sigmas 0,1e-3,1e-2,1e-1 --pricing-starts 24 --threads 8
```

### Key options

- `--tol <f64>`: target duality gap / tolerance (default `1e-6`).
- `--threads <N>`: Rayon thread count (default `2`; use `<= 8` under the 12 GB cap).
- `--max-iters <N>`: max Riemannian L-BFGS iterations per start/stage (default `400`).
- `--starts <N>`: number of Haar-random Stiefel starts at initial `m` (default `2`).
- `--m <N>`: initial number of ensemble atoms (default: auto, `2r` for `r <= 450`, `r` for larger `r`).
- `--adaptive-m` / `--no-adaptive-m`: enable (default: on) or disable warm-started atom doubling until `U` settles within `--tol` or reaches `--max-m`.
- `--max-m <N>`: maximum number of atoms during adaptive doubling (default: `min(r^2, 6400)` for `r <= 512`).
- `--pricing-rounds <N>` / `--pricing-starts <N>`: alternating Hartree + sphere L-BFGS pricing rounds and starts.
- `--c32` / `--c32-iters <N>`: enable single-precision (`c32`) spectrally-preconditioned warm-start before `c64` polish.
- `--no-twirl`, `--no-pt`, `--no-ppt-log`, `--no-purity`, `--no-chart`, `--no-template`: disable individual lower-bound / template oracles.
- `--only-chart`: disable all shortcut lower bounds and run only adaptive `CP^{r-1}` `chart_cover`.
- `--no-compress`: disable blind local-support compression (`supp(rho_A) x supp(rho_B)`).
- `--ensemble` / `--ensemble-out <PATH>`: emit the explicit ensemble inline or to a file.
- `--witness`: include the Hermitian witness `W` (in the support eigenbasis) in the JSON output.
- `--trace`: include per-iteration `(iter, elapsed_s, upper, grad_norm)` milestones.

## Input validation (no silent truncation)

External inputs are strictly checked and refused with a nonzero exit code if:
- trace deviates from `1` by `> 1e-12`,
- dense `rho` violates Hermiticity by `> 1e-11` or has an eigenvalue `< -1e-12`,
- supplied eigenvectors violate orthonormality `||V_0^H V_0 - I_r||_F > 1e-10`.

Positive eigenvalues above the float64 machine-zero floor (`1e-15`) are never truncated. Any mass
below `1e-15` (or local-compression projection residual) is reported explicitly in
`discarded_trace` and `input_trace_distance`, and both `L` and `U` are widened against the actual
input by proved continuity allowances (`nodes/al-lower.md`, Statement 7) plus the linear polar-frame
homogeneous-entropy allowance (`nodes/al-lower.md`) for the Stiefel isometry residual.

## Output JSON format (compatible with `src/al-race/`)

For `formation` instances:
- `U`: proved upper bound in bits for the INPUT state (explicit ensemble cost + `continuity_allowance_upper`).
- `L` and `"lower": "proved"`: best proved global lower bound for the INPUT state (working lower bound minus `continuity_allowance_lower`), with `lower_method`, `lower_statement`, and `lower_uses_twirling`.
- `L_non_twirl` and `lower_non_twirl_method`: best proved global lower bound without twirling.
- `proved_bounds`: full list of all evaluated proved inequalities (`nonnegative`, `pure`, `conditional_A/B`, `fidelity`, `bell_tangent`, `partial_transpose`, `realignment`, `ppt_log`, `purity`, `purity_witness`, `aligned_isotropic`/`isotropic_twirl`, `aligned_werner`/`werner_twirl`, `chart_cover`).
- `template_upper` (optional): Statement 13 finite-template upper bound for full-rank square near-symmetric states.
- `search_estimate`: separate heuristic dual estimate from Statement 13 pricing with `"lower": "search"` (never mixed with `L`).
- `lambda_min`, `discarded_trace`, `input_trace_distance`, `mean_trace_distance_upper`, `continuity_allowance_lower`, `continuity_allowance_upper`, `ortho_defect`.
- `arithmetic`: `"float64"`, paired with `residuals` (`isometry_frobenius`, `weight_sum_error`, `stationarity_grad_norm`, `witness_trace_error`, `mean_trace_distance_upper`).
- `num_atoms`, `active_atoms`, `iterations`, `pricing_insertions`, `time_s`, `threads`, `profile`, and optional `m_curve`, `witness`, `ensemble`, `trace`.

For `bloch` instances:
- `L`, `U` (exact rational strings) with `"lower_kind": "proved"`, `"arithmetic": "rigorous"`, exact rational `witness`, exact rational `ensemble`, and Bernstein `proof` accepted directly by `src/al-simplex/verify.py`.
