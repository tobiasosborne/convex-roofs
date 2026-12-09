# runs/rebit/core: the rebit roof table, core implementation (Opus)

Question: R_f(m) for the five costs of `waves/wave-04-tasks/_numerics-spec.md` at its 577
points per cost, three methods, best value with an error bracket.

Command (repo root): `bin/light -- .venv/bin/python src/rebit/run_table.py`
Commit: `2fd9771 (src/rebit uncommitted)`; run time 246 s (2 threads); written by `src/rebit/run_table.py`.

## Files
- `roof.csv`: the spec's table (header `cost,r,j,re_m,im_m,roof,err_est,atoms`).
- `methods.csv`: per point the value of each method (an upper bound: the cost of a real
  ensemble whose mean is m to 1e-11), the best lower bound, which method gave each.
- `checks.json`: closed formulas against the table, atom counts, two-atom ensembles,
  the cos 4θ family at m = 0, chord directions (read by FINDINGS.md).
- `pictures/`: data for the figures (from `src/rebit/run_pictures.py`).

## Methods (code in `src/rebit/`)
- **sdp** (`sdp.py`, polynomial costs only): the Toeplitz programme of size k+1 and its dual
  (cvxpy 1.9.4 + Clarabel, tolerances 1e-10); atoms = roots of a kernel vector of the
  leading singular block of 𝕋_k(c*); weights by least squares from the moments; then
  Newton on the optimality equations (atoms, weights, witness) to machine precision.
- **lp** (`lp.py`): linear programme over atoms on 2000 equally spaced angles (HiGHS dual
  simplex, feasibility tolerances 1e-10), then 6 rounds replacing each support cluster by a
  local grid 10 times finer (final spacing ≈ 3e-9); its dual variables are a witness.
- **hull** (`hull.py`): Qhull of 4800 samples of (cos θ, sin θ, f(θ)); the lower facet whose
  projection contains m; then 5 rounds of the hull of 121 samples around each corner of the
  facets near m, each 20 times finer (final spacing ≈ 4e-10). The facet's plane is a witness.
- At |m| = 1 the value is f(arg m) for lp and hull (m is an extreme point: the only
  ensemble is the atom at arg m); the sdp solves its programme there too.

## How `roof` and `err_est` are obtained
`roof` = the smallest of the methods' upper bounds; each is Σ p_i f(θ_i) for a real
ensemble whose mean is m to within 1e-11 (checked; otherwise the method is not used).
Lower bound = the largest of a + Re(conj(b) m) + min_θ(f - a - Re(conj(b) e^{iθ})) over the
witnesses (a, b) the methods return (weak duality; the minimum over θ is found on 4096
points then by Brent's method, not in interval arithmetic: numerical, not certified).
`err_est` = roof - lower bound + 1e-14·(1+|roof|) + 10·(1+|roof|)·|mean error|.
At |m| = 1 `err_est` is rounding only.
`atoms`: the ensemble of the best method, reduced to ≤ 3 atoms (Carathéodory). LP and hull
atoms a hair apart (two samples at one contact point) are merged and put back on the
optimality equations by Newton, kept only if the mean is m to 1e-12 and the cost is `roof`
to 1e-12 (`rebit._clean`); otherwise atoms closer than 1e-7 are merged.
The sdp's own ensemble at |m| = 1 is not used (its mean misses m by more than 1e-11 at 4
of the 192 boundary points of the polynomial costs); the value there is f(arg m).

## Largest values per cost
| cost | max err_est | max spread between methods' upper bounds | at (r, j) |
|---|---|---|---|
| sq | 2.74e-14 | 6.55e-12 | [0.99, 24] |
| c3 | 2.70e-14 | 4.18e-10 | [0.8, 35] |
| c4 | 2.82e-14 | 8.69e-13 | [0.99, 16] |
| q4 | 3.07e-14 | 8.93e-11 | [0.95, 25] |
| ent | 3.71e-14 | 8.00e-13 | [0.95, 37] |

The entropy cost is not a polynomial: sdp is not run for it (lp and hull only).
