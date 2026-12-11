# runs/mc-renyi: data of the node `mc-renyi`

Every file is written by one script in `src/mc-renyi/`. Its header fields give the question,
the command (run from the repository root) and the git HEAD observed during the run. The scripts had uncommitted changes. Revision `89ad7d6` contains the reviewed generators and data together. Bits throughout.
`d` is the local dimension, `k = d(d-1)/2 = dim Λ²(C^d)`, `p` the Rényi order (`"inf"` for p = ∞).
"m₂" is the least Rényi entropy of Alice's leg over unit vectors of Λ²⊗Λ²; b₂ = 1 − m₂/2.

**Interpreting the bounds.** Throughout these files, “rigorous” describes the endpoint formulas. The JSON fields `lower` and `upper` and their binding transforms are rounded floating-point evaluations. An `exact` row has a known mathematical value, which can be irrational. Use its formula for an exact value. The non-singleton binding intervals printed in Tables 2 and 5 round outward.

- `upper` is the closed-form cost of an explicit vector;
- `lower` is a proved inequality, or the exact value when `exact` is true.

`best_found` and its residual use the floating-point search objective, which discards probabilities at or below 10⁻¹³ of the largest. Especially for orders below one, the residual gives no error bound on the untruncated entropy of an individual iterate. These search fields never move an endpoint.

| file | written by | status |
|---|---|---|
| `ppt_lp.json` | `run_ppt.py` | certified: rational duals and primals, checked by `check_certificate.py` |
| `twocopy_d<d>.json`, d = 3..8 | `run_twocopy.py <d>` | intervals rigorous; search fields numerical |
| `trial_branch.json` | `run_trialbranch.py` | numerical |
| `threecopy_d<d>.json`, d = 3, 4, 5 | `run_threecopy.py <d>` | intervals rigorous (lower ends weak); search fields numerical |
| `d3_simplex.json` | `run_d3_simplex.py` | numerical (grid) |
| `tsign.json` | `run_tsign.py` | exact examples evaluated in floats |
| `tables.md` | `make_tables.py` | the nine tables of the node, generated from the files above |

## `ppt_lp.json`

The *corrected* linear programme of Christandl–Schuch–Winter (Lemmas 7–9), with the coefficient table derived in the node, Statement 8 ⟨1⟩2. The `Q` row there is twice the printed one in their eq. (15) and Lemma 17.

- `programme`: a one-line description of the table used.
- `certificates[]`: one per (`d`, `n`), d = 3..8, n = 1, 2, 3.
  - `zeta`: the exact optimum, a proved upper bound on Tr σ² for Alice's n-site state, as a fraction string.
  - `zeta_float`: the same number as a float.
  - `S2_lower_bits` = −log₂ ζ.
  - `lp_float`: the floating solver's value.
  - `dual`: the rational dual vector that certifies `zeta` from above.
  - `primal`: a rational feasible point that attains `zeta`. The format is in `primal_format`: keys are comma-joined strings of irrep labels (`1111`, `22`, `211`), values are fraction strings, and zero entries are omitted.
- `table_numeric_vs_closed_maxerr`: per d, the largest deviation between the numerically diagonalised table and the closed form.
- `exact_table_d`: the d for which the table was rebuilt exactly from integer permutation operators and found equal to the closed form (d = 3..6).

## `twocopy_d<d>.json`

Header fields:

- `k`; `basis`, the coefficient convention for vectors.
- `status`: which fields are rigorous.
- `trial_threshold_closed`: p_T, the root of S_p(Ψ_T) = 2.
- `first_grid_p_with_binding_witness`: the first grid order whose explicit witness costs less than 2.
- `stability`: what is proved about the product point (strict local minimum modulo its orbit at every finite p; not a local minimum at p = ∞).
- `pinf_instability`: the family `(e01⊗e01 + t e02⊗e02 + t e12⊗e12)/√(1+2t²)`. `t` holds the parameters and `S_inf` the values, all below 2.
- `L_inf` = log₂(2d/(d−1)), the exact m₂(∞).
- `zeta2`.
- `best_vectors`: keyed by p = 2, 4, 6, ∞, each with `cost`, `re` and `im`.
  - `re` and `im` are flat lists of length k·k. Reshape them row-major to the k×k coefficient matrix C[i, j] in the basis e_i ⊗ e_j.
  - Each vector comes from a fresh minimisation started at the analytic candidate: the trial vector if S_p(Ψ_T) < 2, else the product. It is not the winning search iterate. See `best_vectors_note`.

`rows[]`, one per grid value of p. The grid is 0.25..6 in steps of 0.25, plus p_T ± 0.3 in steps of 0.025, plus ∞.

- `upper` = min(2, `trial_closed`): the cost of an explicit vector. `upper_witness` names it.
- `lower`: the proved lower bound on m₂. `lower_kind` names it:
  - `purity`: −log₂ ζ₂, for p ≤ 2;
  - `holder`: the Hölder bound for p > 2, the larger of it and L_inf;
  - `qutrit_fourth_moment_holder`: at d = 3 and 4 < p < ∞, the bound [(p−4) log₂3 + 6]/(p−1) of Statement 8(iv);
  - `exact`: m₂ is known exactly (p = ∞, Statement 6; d = 3 and p ≤ 4, Statement 8(iv)).
- `search_minus_upper` and the search are checked at run time: the script stops if `best_found` < `lower` − 10⁻⁹.
- `exact`: true when `lower` = `upper` is the exact value.
- `b2_lo` = 1 − `upper`/2 and `b2_hi` = 1 − `lower`/2: the rigorous interval for b₂.
- `best_found`, `best_start`: the least cost reached by the search, and which start reached it (numerical).
- `search_minus_upper` = `best_found` − `upper`.
- `trial_closed`: S_p(Ψ_T) from the closed form. `product` = 2.
- `branch_product_start`, `branch_trial_start`: the final objective values from the product and trial starts. A stationary starting vector can be returned even when it has a descending direction.
- `n_starts`; `n_within_1e-6_of_best`.
- `overlap_best_nearest_product`: the largest |⟨φ₁⊗φ₂|Ψ⟩|² over unit φ_j ∈ V, for the best vector Ψ.
- `schmidt_top_best`: the largest Schmidt probabilities of the best vector.
- `seed`; `seconds`.

Stability of the product point Ψ₀ = e₀₁⊗e₀₁, for finite p > 1 (otherwise see `hess_note`):

- `hess_min_normal`: the least Hessian eigenvalue of S_p off the orbit, from the exact second variation.
- `hess_min_normal_closed` = p/((p−1) ln 2).
- `hess_zero_modes`: the number of zero modes, 8(d−2).
- `hess_min_all`.
- `hess_fd_along_min`: a central finite difference along the least direction, step 10⁻³.
- `min_increase_random_1e-2`: the least cost increase over 8 random kicks of size 10⁻², taken transverse to the orbit.

## `trial_branch.json`

`rows[]`, one per d = 3..8:

- `spinodal_p_s`: where the least Hessian eigenvalue at Ψ_T crosses zero, on the tangent space with the orbit directions removed.
  - Brent’s bracketed root finder with absolute tolerance 10⁻⁷, using central differences (step 10⁻⁵) of the analytic gradient.
- `trial_threshold_p_T`.
- `grid[]`: one entry per p, with
  - `least_normal`: the least eigenvalue on the normal space;
  - `orbit_dim`: the dimension of the projected orbit tangent space, which is d² − 1.

## `threecopy_d<d>.json`

Header fields: `zeta3`, the proved purity bound at n = 3; `status`.

`rows[]`, one per p in {0.5, 1, …, 6, 8, ∞} (fourteen orders):

- `upper` = min(3, S_p(Ψ_T) + 1): the cost of an explicit vector. `upper_witness` names it.
- `lower`: proved (weak). `exact` is true at d = 3, p ≤ 2.
- `b3_lo`, `b3_hi`: the rigorous interval.
- `best_found`; `best_start`; `search_minus_upper`.
- `trial_plus_single` = S_p(Ψ_T) + 1.
- `b2_candidate` = 1 − min(2, S_p(Ψ_T))/2. This equals b₂ only where m₂ = min(2, S_p(Ψ_T)).
- For the best vector: `best_site_entropies`, `best_pair_entropies`, `best_T`, and `schmidt_top_best`.
- `values_by_start`: the value reached from each of the four structured starts.
  - `product3`: the product of three minimisers.
  - `trial12_single<j>`: Ψ_T on the two sites other than j, with a minimiser on site j.
- The perturbed starts (the structured pair-plus-single starts plus a small random kick) and the Gaussian starts are summarised, not listed:
  - `perturbed_best`, `perturbed_reaching_best`, `n_perturbed`;
  - `random_best`, `random_reaching_best`, `n_random`.
  "Reaching" means within 10⁻⁹ of `best_found`.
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
- `house`: the house vector, P = (0, 1/3; 1/3, 1/3).
  - `T_p` on a grid of p;
  - `T_inf_closed` = log₂(3/4);
  - `zero_of_T_p`: the zero of T_p, which is p = 3 exactly.
- `binary_rungs`: the family of Statement 2(e), P = (q, 1−q)⊗(q, 1−q) + δ(1, −1, −1, 1) with q = `q`.
  - `rows[]`: per p, the δ used (its sign is chosen as in the proof) and `T_p`.
  - `all_negative` is true when every row has T_p < 0.
