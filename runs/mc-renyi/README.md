# runs/mc-renyi: data of the node `mc-renyi`

Every file is written by one script in `src/mc-renyi/`. Its header fields give the question,
the exact command (run from the repository root) and the git revision. Bits throughout.
`d` is the local dimension, `k = d(d-1)/2 = dim Λ²(C^d)`, `p` the Rényi order (`"inf"` for p = ∞).
"m₂" is the least Rényi entropy of Alice's leg over unit vectors of Λ²⊗Λ²; b₂ = 1 − m₂/2.

| file | written by | status |
|---|---|---|
| `ppt_lp.json` | `run_ppt.py` | certified (rational duals, checked by `check_certificate.py`) |
| `twocopy_d<d>.json`, d = 3..8 | `run_twocopy.py <d>` | upper ends numerical, lower ends proved |
| `trial_branch.json` | `run_trialbranch.py` | numerical |
| `threecopy_d3.json`, `threecopy_d4.json` | `run_threecopy.py <d>` | numerical (lower ends proved, weak) |
| `d3_simplex.json` | `run_d3_simplex.py` | numerical (grid) |
| `tsign.json` | `run_tsign.py` | exact examples evaluated in floats |
| `tables.md` | `make_tables.py` | the eight tables of the node, generated from the files above |

## `ppt_lp.json`

The linear programme of Christandl–Schuch–Winter (Lemmas 7–9), with our recomputed coefficient table.

- `certificates[]`: one per (`d`, `n`), d = 3..8, n = 1, 2, 3.
  - `zeta`: the proved upper bound on Tr σ² for Alice's n-site state, as a fraction string.
  - `zeta_float`: the same number as a float.
  - `S2_lower_bits` = −log₂ ζ.
  - `lp_float`: the solver's value.
  - `dual`: the rational dual vector that certifies `zeta`.
- `table_numeric_vs_closed_maxerr`: per d, the largest deviation between the numerically diagonalised table and the closed form.
- `exact_table_d`: the d for which the table was rebuilt exactly from integer permutation operators and found equal to the closed form.

## `twocopy_d<d>.json`

Header fields:

- `k`; `basis`, the coefficient convention for vectors.
- `trial_threshold_closed`: p_T, the root of S_p(Ψ_T) = 2.
- `first_grid_p_with_binding_found`.
- `stability_threshold`: a note; the product point never loses local stability for p > 1.
- `L_inf` = log₂(2d/(d−1)), the exact m₂(∞).
- `zeta2`.
- `best_vectors`: the best vector found at p = 2, 4, 6, ∞, given as `cost`, `re`, `im`. The `re` and `im` entries are k×k coefficient matrices in the basis e_i ⊗ e_j.

`rows[]`, one per grid value of p. The grid is 0.25..6 in steps of 0.25, plus p_T ± 0.3 in steps of 0.025, plus ∞.

- `upper` = min(2, `trial_closed`): the cost of an explicit vector.
- `best_found`: the least cost reached by the search; `best_start` says which start reached it.
- `lower`: the proved lower bound on m₂. `lower_kind` names it:
  - `purity`: −log₂ ζ₂, for p ≤ 2;
  - `holder`: the bound for p > 2;
  - `pinf`: log₂(2d/(d−1)).
- `trial_closed`: S_p(Ψ_T) from the closed form.
- `product` = 2.
- `b2_lo`, `b2_hi`: the interval for b₂. `b2_lo` = 1 − `upper`/2 and `b2_hi` = 1 − `lower`/2.
- `branch_product_start`, `branch_trial_start`: the local minimiser reached from the product and from the trial vector. Ψ_T is a critical point, so the trial start stays put.
- `n_starts`; `n_within_1e-6_of_best`.
- `overlap_best_nearest_product`: the largest |⟨φ₁⊗φ₂|Ψ⟩|² over unit φ_j ∈ V, for the best vector Ψ.
- `schmidt_top_best`: the largest Schmidt probabilities of the best vector.
- `seed`; `seconds`.

Stability of the product point Ψ₀ = e₀₁⊗e₀₁ (only for p > 1; for p ≤ 1 see `hess_note`):

- `hess_min_normal`: the least Hessian eigenvalue of S_p off the orbit, from the exact second variation.
- `hess_min_normal_closed` = p/((p−1) ln 2).
- `hess_zero_modes`: the number of zero modes, 8(d−2).
- `hess_min_all`.
- `hess_fd_along_min`: a central finite difference along the least direction.
- `min_increase_random_1e-2`: the least cost increase over 8 random normal kicks of size 10⁻².

## `trial_branch.json`

`rows[]`, one per d = 3..8:

- `spinodal_p_s`: where the least nonzero Hessian eigenvalue at Ψ_T crosses zero. Found by bisection to 10⁻⁶, using central differences (step 10⁻⁵) of the analytic gradient.
- `trial_threshold_p_T`.
- `grid[]`: one entry per p, with `least_nonzero` (the least eigenvalue off the zero modes) and `zero_modes` (the zero modes, d² − 1 = the orbit).

## `threecopy_d<d>.json`

Header fields: `zeta3`, the proved purity bound at n = 3; `status`.

`rows[]`, one per p in {0.5, 1, …, 6, 8, ∞}:

- `upper`; `best_found`; `best_start`.
- `lower`: proved.
- `candidate_pair_plus_single` = min(2, S_p(Ψ_T)) + 1.
- `b3_lo`, `b3_hi`.
- `b2_numerical`.
- For the best vector: `best_site_entropies`, `best_pair_entropies` and `best_T`.
- `schmidt_top_best`.
- `values_by_start`: the structured starts. `product3` is the product of three minimisers. `trial12_single<j>` is Ψ_T on two sites with a minimiser on site j.
- `random_best`: the best of the random starts.
- `n_starts`; `seed`; `seconds`.

## `d3_simplex.json`

At d = 3, Λ²U runs over all of U(3), so local unitaries bring every two-copy vector to Schmidt form. Its cost then depends only on the Schmidt weights, a point of the 2-simplex.

- `lie_algebra_rank_of_Lambda2_U` = 9, the dimension of the Lie algebra that Λ²U generates (9 = dim U(3)).
- `grid_N` = 240: the grid step is 1/240.
- `rows[]`, one per p:
  - `min_on_grid`; `argmin_weights`;
  - `product_value`: the corner;
  - `centre_value`: the centre, = Ψ_T.

## `tsign.json`

Ladder vectors Σ √P_ab |ab⟩_{A₁A₂}|ab⟩_{B₁B₂} with T_p = S_p(A₁) + S_p(A₂) − S_p(A₁A₂) < 0.

- `examples[]`: `name`, `p`, the table `P`, the three entropies and `T_p`.
- `house`: the house vector, P = (0, 1/3; 1/3, 1/3). Fields: `T_p` on a grid of p, `T_inf_closed` = log₂(3/4), and `zero_of_T_p`, the zero of T_p, which is p = 3 exactly.
