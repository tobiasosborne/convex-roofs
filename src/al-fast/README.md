# `al-fast`: high-performance solver for the entanglement of formation and Bloch convex roofs

Rust library and command-line solver implementing Part two ("Formation without a dense master",
Statements 12–16) and Part one (exact rational Bloch polynomial exchange with Bernstein pricing,
Statements 1–5) of `nodes/al-simplex.md`.

## Build

From the repository root, using `bin/light` (2 threads, 4 GB cap):

```bash
bin/light -- env CARGO_BUILD_JOBS=2 cargo build --manifest-path src/al-fast/Cargo.toml --release
```

The release binary is written to `src/al-fast/target/release/al-fast` (compiled with
`-C target-cpu=native`, LTO, AVX2+FMA via `faer` 0.24, and `rayon`).

## Correctness test suite

One command from the repository root (runs in ~20 seconds on 2 threads):

```bash
bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast
```

It checks:
- all 30 instances in `runs/al-simplex/reference.json` (15 exact rational Bloch certificates
  replayed independently by `src/al-simplex/verify.py`; 15 formation instances with independent
  NumPy reconstruction of `rho` and recomputed average entropy from the explicit ensemble),
- formula targets from `runs/al-simplex/large.json` through `d = 100`,
- blind full-rank isotropic and Werner states,
- equivalence of dense `rho`, explicit eigenbasis, and preparation inputs,
- random two-qubit states against Wootters' exact formula,
- strict separation of `"lower": "proved"` and `"lower": "search"`,
- refusal of out-of-domain inputs and nonpositive tolerances.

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

# Solve a Haar-random Wishart state of local dimension d x d and rank r
src/al-fast/target/release/al-fast random --d 50 --rank 16 --threads 8 --tol 1e-6

# Run the smoothed unitary-perturbation experiment for a centre JSON
src/al-fast/target/release/al-fast smoothed CENTRE.json \
  --samples 50 --sigmas 0,1e-3,1e-2,1e-1 --pricing-starts 24 --threads 8
```

### Key options

- `--tol <f64>`: target duality gap / tolerance (default `1e-6`).
- `--threads <N>`: Rayon thread count (default `2`; use `<= 8` under the 12 GB cap).
- `--max-iters <N>`: max Riemannian L-BFGS iterations per start (default `400`).
- `--starts <N>`: number of Haar-random Stiefel starts (default `2`).
- `--m <N>`: initial number of ensemble atoms (default: auto, `2r` for `r <= 450`, `r` for larger `r`).
- `--pricing-rounds <N>` / `--pricing-starts <N>`: alternating Hartree + sphere L-BFGS pricing rounds and starts.
- `--c32`: enable single-precision (`c32`) spectrally-preconditioned warm-start before `c64` polish.
- `--no-twirl`, `--no-purity`, `--no-chart`: disable individual proved lower-bound oracles.
- `--no-compress`: disable exact blind local-support compression (`supp(rho_A) x supp(rho_B)`).
- `--ensemble` / `--ensemble-out <PATH>`: emit the explicit ensemble inline or to a file.
- `--witness`: include the Hermitian witness `W` (in the support eigenbasis) in the JSON output.
- `--trace`: include per-iteration `(iter, elapsed_s, upper, grad_norm)` milestones.

## Input JSON formats

1. **Rational/numeric preparation** (`reference.json` format):
   ```json
   {"kind": "formation", "dims": [2, 2], "preparation": [["1/2", [2, 0, 0, 1]], ["1/2", [1, 0, 0, 2]]]}
   ```
   Complex entries are `[re, im]` pairs; scalars may be JSON numbers or rational strings `"p/q"`.
2. **Dense bipartite density matrix**:
   ```json
   {"kind": "formation", "dims": [2, 2], "rho": [[[0.5, 0], ...], ...]}
   ```
3. **Support eigenbasis directly**:
   ```json
   {"kind": "formation", "dims": [20, 20], "eigenvalues": [...], "eigenvectors": [[...], ...]}
   ```
4. **Implicit family** (`large.json` format — constructed into an explicit dense support eigenbasis before blind optimization):
   `isotropic`, `Werner`, `embedded-2x2`, `full-local-rank-logical-qubit`, `planted-local-flags`, `tiles-upb-3x3`, `random`.
5. **Bloch polynomial** (`reference.json` format):
   ```json
   {"kind": "bloch", "mean": ["1/3", "1/5"], "terms": [[1, [2, 0]]]}
   ```

## Output JSON format

For `formation` instances:
- `U`: cost in bits of an explicit ensemble `A = T X` (`X X^H = I_r`).
- `L` and `"lower": "proved"`: best proved global lower bound valid for every pure state in the support, with `lower_method`, `lower_statement` (naming the statement of `nodes/al-simplex.md`), and `lower_uses_twirling`.
- `L_non_twirl` and `lower_non_twirl_method`: best proved global lower bound without twirling.
- `proved_bounds`: full list of all evaluated proved inequalities.
- `search_estimate`: separate heuristic dual estimate from Statement 13 pricing with `"lower": "search"` (never mixed with `L`).
- `lambda_min`: smallest positive eigenvalue of `rho` on its support (governing `W` conditioning).
- `arithmetic`: `"float64"`, paired with `residuals` (`isometry_frobenius`, `weight_sum_error`, `stationarity_grad_norm`, `witness_trace_error`).
- `num_atoms`, `active_atoms`, `iterations`, `pricing_insertions`, `time_s`, `threads`, `profile`, and optional `witness`, `ensemble`, `trace`.

For `bloch` instances:
- `L`, `U` (exact rational strings) with `"lower_kind": "proved"`, `"arithmetic": "rigorous"`, exact rational `witness`, exact rational `ensemble`, and Bernstein `proof` accepted directly by `src/al-simplex/verify.py`.

## Library API

Add `al-fast` as a path dependency and call `al_fast::solve_formation(&state, &opts)` or
`al_fast::solve_json(&value, &opts)`. Core modules:
`state` (constructors & local compression), `atom` (batched Hermitian EVD + SVD fallback),
`stiefel` (spectrally-preconditioned R-LBFGS + Cholesky-QR + `c32` warm-start),
`pricing` (Statement 13 Hartree/Lanczos + sphere L-BFGS + exact rank-1 insertion + dual witness polish),
`lower` (Statements 5, 14–16 proved global lower bounds), `bloch` (exact rational Bernstein exchange),
`smoothed` (unitary-perturbation experiment + tangent Hessian eigenvalues).
