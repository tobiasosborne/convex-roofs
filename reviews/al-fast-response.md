# Response to Review of `al-fast` — Round 1

Responding point by point to `reviews/al-fast.md` (Reviewer E, Claude Opus 5.5) and documenting the
Round 2 upgrades from `nodes/al-lower.md`.

All changes were rebuilt and verified with `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast`
(63 passed, up from 38) and fresh data in `runs/al-fast/`.

---

## Blocker

### 1. Silent eigenvalue truncation making "proved" `L` exceed true `E_F` of the input

**Fixed.**
- `src/al-fast/src/state.rs`: lowered the eigenvalue discard floor in `from_dense`, `from_preparation`,
  and `compress_local_supports` to `ZERO_EIG_FLOOR = 1e-15` (float64 machine-zero noise only; never
  cutting at `1e-12`, `1e-14`, or `1e-13`). Updated `src/al-fast/src/lib.rs::parse_formation_state` to
  pass `ZERO_EIG_FLOOR` instead of `1e-12`.
- Every `SupportState` and `FormationResult` now tracks and reports:
  - `discarded_trace`: total trace weight discarded below `1e-15` (plus exact local-compression
    amplitude projection residual squared `||T - (Q_A ⊗ Q_B) T_eff||_F^2`, measured directly to avoid
    catastrophic cancellation in `sqrt(1 - ||T_eff||^2)`),
  - `input_trace_distance`: upper bound on `||rho_input - rho_work||_1`,
  - `mean_trace_distance_upper`: upper bound on `||rho_input - A A^H||_1 <= input_trace_distance + ||X X^H - I_r||_F`
    (also included inside `residuals`),
  - `continuity_allowance_lower`: proved continuity allowance (`nodes/al-lower.md`, Statement 7:
    minimum of `rf-continuity`/`al-simplex` Statement 2 and Winter's Corollary 4) subtracted from
    every proved lower bound `L` and `L_non_twirl`,
  - `continuity_allowance_upper`: `continuity_allowance_lower` plus the linear polar-frame
    homogeneous-entropy allowance (`nodes/al-lower.md`, "One error charge for the entire preparation")
    for `||X X^H - I_r||_F`, added to `U`.
- **Tests added (`test/al-fast/test_al_fast.py`):**
  - `test_reviewer_e_near_pure_no_silent_truncation[10-9e-13]` and `[20-9e-13]`: Reviewer E's exact
    counter-instance `rho = (1 - eps) P_Phi + mu (I - P_Phi)` (`mu = 0.9e-12`) at `d = 10` and `d = 20`
    passed as dense `rho`. Verified `rank == d^2`, `discarded_trace == 0.0`, and `L <= exact <= U`
    against 45-digit `mpmath` exact values.
  - `test_ultra_tiny_tail_reports_discarded_trace_and_widens_bounds`: `mu = 0.4e-15` at `d = 4` (below
    `ZERO_EIG_FLOOR`), verifying `discarded_trace > 0`, `continuity_allowance_lower > 0`,
    `continuity_allowance_upper > 0`, and `L <= exact <= U`.

---

## Major Issues

### 1. Input domain not enforced and boundary refusals not tested

**Fixed.**
- `src/al-fast/src/state.rs`: enforced strict domain constants `TRACE_TOL = 1e-12`,
  `HERM_TOL = 1e-11`, `PSD_TOL = 1e-12`, `ORTHO_TOL = 1e-10`:
  - `SupportState::from_support` now computes `orthonormality_defect(&v0) = ||V_0^H V_0 - I_r||_F`
    and refuses if `> 1e-10` (reporting `ortho_defect` in `FormationResult`, and accounting for any
    tiny defect `> 1e-14` in `input_trace_distance`).
  - `from_dense`, `from_preparation`, and `from_support` all refuse trace error `> 1e-12`, negative
    weights or eigenvalues `< -1e-12`, and non-Hermiticity `> 1e-11`.
- **Tests added (`test/al-fast/test_al_fast.py::test_domain_refusals`, 19 parametrized cases):**
  refusal of parallel/non-orthonormal eigenvectors, non-unit eigenvector, trace `1 - 9e-7` (dense,
  support, and preparation), negative eigenvalue `-5e-8`, non-Hermitian asymmetry `1e-8`, negative
  preparation weight `-0.1`, plus existing Bloch/family/tolerance refusals.

### 2. Standard-axis twirling bounds dropped on locally rotated symmetric states

**Fixed (using `nodes/al-lower.md`, Statement 2 & Statement 13).**
- `src/al-fast/src/lower.rs`:
  - Added basis-independent `partial_transpose` and `realignment` trace-norm bounds
    `G_s(max(||rho^Gamma||_1, ||R(rho)||_1) / s)` (`uses_twirling = false`), which require no axis
    alignment and are exact on every locally rotated isotropic state.
  - Added `aligned_isotropic` using polar iteration `V <- polar(mat(rho vec V))` from `I_d` and
    `polar(V_0)` (works at *any* `d` in `O(r d^2 + d^3)` without dense `rho`), with float64 unitarity
    defect check before evaluating `F_V`.
  - Added `aligned_werner` using `polar(lowest eigenvector of rho^Gamma)` (exact on every locally
    rotated entangled Werner state) plus short polar descent at larger `d`, with float64 unitarity
    defect check before evaluating the rotated swap expectation.
  - Added Statement 13 `template_upper` (`compute_template_upper_bound`) for full-rank square
    near-symmetric states.
- **Verified in `runs/al-fast/formula_ladder.json` and `test/al-fast/test_al_fast.py`:** on locally
  rotated `isotropic` (`F = 2/3`) at `d = 3, 5, 10, 20`, both `L` (`aligned_isotropic`) and
  `L_non_twirl` (`partial_transpose`/`realignment`) recover the exact value to 6+ digits (e.g.
  `2.001126` at `d = 10` instead of `0.19`, and `2.748622` at `d = 20`); on locally rotated `Werner`
  (`w = -3/5`) at `d = 3, 5, 10, 20`, `aligned_werner` recovers exact `0.468996` and `template_upper`
  matches exact on all eight rotated fixtures.

### 3. `purity_witness` and `chart_cover` lacked proofs; "certified" used for float64 checks

**Fixed.**
- Added concise 5-line proofs of both `purity_witness` (Rényi-2 tangent + `Sym^2 V` lift) and
  `chart_cover` (`CP^{r-1}` charts, per-box distance bound `h_box / m_box`, Statement 2 modulus
  `3 sqrt(2 s)`, and `spread(W)` bound) in `nodes/al-fast.md` ("Proofs of solver-specific lower
  bounds").
- Replaced "certified" with "checked in float64" across `nodes/al-fast.md`, `src/al-fast/src/lower.rs`,
  and `src/al-fast/README.md` for all float64 Cholesky/EVD/margin checks, explicitly noting that
  float64 margins are safety margins rather than outward-rounded interval enclosures, while keeping
  `"arithmetic": "rigorous"` exclusively for the exact rational Bloch certificates verified by
  `src/al-simplex/verify.py`.
- Upgraded `adaptive_chart_cover` to check both `w_max` and `w_min` via float64 Cholesky on
  `w_max I - W` and `W - w_min I`.

### 4. Test suite did not exercise `chart_cover` or rotated/independent-exact families

**Fixed (`test/al-fast/test_al_fast.py`, extended from 38 to 63 tests).**
- Added `--only-chart` CLI flag and `LowerConfig::only_chart` so `test_adaptive_chart_cover_isolated`
  disables all shortcut bounds (`bell_tangent`, `purity`, `conditional`, `partial_transpose`, etc.)
  and explicitly asserts `res["lower_method"] == "chart_cover"`, `L <= exact <= U`, and
  `U - L < 0.01` in `< 4 s` on Reviewer A's rank-2 state `1/2 P(2,0,0,1) + 1/2 P(1,0,0,2)`.
- Added independent-exact rotated test families:
  - `test_locally_rotated_embedded_2x2` (`d = 5, 10`, random local isometries, exact Wootters),
  - `test_locally_rotated_rho2_tensor_phi_k` (`k = 2, 3`, random `U_A ⊗ U_B`, exact `Wootters + log2 k`),
  - `test_locally_rotated_isotropic_exact` (`d = 3, 5, 10`, `F = 2/3`),
  - `test_locally_rotated_werner_exact` (`d = 3, 5, 10`, `w = -0.6, -1.0`),
  - `test_ppt_log_positive_on_random_full_rank` (`d = 5, 10`),
  - `test_adaptive_m_reduces_upper_bound` (`d = 5, r = 25`),
  - `test_smoothed_newton_and_far_margin_smoke`,
  - Reviewer E's truncation blocker tests and 19 domain-refusal tests.

### 5. Perturbation experiment did not measure `s = sigma_min(J)`, merged least weight, or far margin `gamma`, and overstated conclusions

**Fixed (`src/al-fast/src/smoothed.rs`, `runs/al-fast/smoothed/`, `nodes/al-fast.md`).**
- **Merged contacts:** duplicate ensemble columns within projective ray distance `< 1e-3` are now
  merged (summing their weights, retaining merged weight `> 1e-6`) before computing `active_atoms`,
  `least_weight`, `least_curvature`, and `least_schmidt` (preserving `raw_active_atoms` separately).
- **Contact Newton singular value `newton_sigma_min`:** assembled the exact square Statement 3
  contact Newton Jacobian `J = [H, -B^T; B, 0]` of dimension `Q = m(2(r-1)+1) + r^2` on the merged
  contacts and recorded `sigma_min(J)` (the conditioning parameter `s` in `nodes/al-smoothed.md` H2).
- **Non-contact far margin `far_margin`:** separated pricing local minima lying at projective distance
  `>= 0.05` from every merged contact and recorded `min_far_g - best_g` alongside the hit rate
  `(hits/n)` (keeping the raw `g_2 - g_1` separately as `tie_margin`).
- **Pricing insertions inside `smoothed`:** added up to 2 Statement 13 pricing insertions so `r = 8`
  centres converge cleanly (`rand-d5-r8` search gap dropped from `1.9e-2` in Round 1 to `4.2e-7` at
  `sigma = 1e-3` and `5.5e-4` at `sigma = 1e-1`).
- **Revised conclusions in `nodes/al-fast.md`:**
  - Distinguished `sigma = 0*` (5 solver random starts on one unperturbed state) from `sigma > 0`
    (50 independent perturbed states).
  - Stated plainly that on full-rank `d = 3, r = 9` symmetric orbits `sigma_min(J)` remains `< 1e-4`
    for 100% of samples through `sigma = 0.1` and L-BFGS hits the 500-iteration cap (no unsupported
    claim about a "narrow valley" or that small `sigma` makes them easy).
  - Stated plainly that Tiles UPB is well-conditioned on the **primal** side (`sigma_min(J) = 0.0803`,
    5 contacts, 35 iterations) while its proved gap remains `0.202` bits (`realignment` proves
    `L ≈ 0.012`), and cited Bennett et al. (1999)'s UPB theorem for entanglement rather than claiming
    `run_smoothed.py` verified entanglement.

### 6. Overstatements in `nodes/al-fast.md`

**Fixed.**
- **Formula highlights:** explicitly report the fixed-`m` residuals on full-rank separable targets
  (`isotropic-d10-F=1/20`: `+9.62e-3`; `isotropic-d20-F=1/40`: `+4.78e-2`, while Statement 13
  `U_tpl` certifies `0.000000`), the `d = 20` blind Stiefel gaps (`+8.40e-4` to `+1.41e-2`), and the
  `Werner-d50-w=-1` 20-iteration budget probe (`+1.36` bits).
- **Chart cover:** now genuinely isolated and tested on Reviewer A's exact instance (`--only-chart`,
  `U - L = 0.0037 < 0.01` in `< 2 s`), with the comparison stated accurately.
- **Reference speed-up:** separated the 15 exact-rational-vs-exact-rational Bloch instances from the
  15 float64-vs-rational formation instances in both prose and the table's `Arithmetic` column.
- **Float64 account:** now applies to the actual input state via `discarded_trace`,
  `mean_trace_distance_upper`, and Statement 7 / polar-frame continuity allowances.

### 7. Undefined technical terms and missing house example ("Two standards")

**Fixed.**
- Defined every flagged term inline on first use in `nodes/al-fast.md`: GUE, Ginibre, Wishart,
  Rényi-2 entropy, Hartree step, magic basis, Polyak subgradient step, Cholesky / Cholesky-QR,
  L-BFGS curvature pairs, rank-$k$ update, PPT, and UPB. Moved SIMD/LTO engineering details
  (`AVX2`, `FMA`, `LTO`) to `src/al-fast/README.md`.
- Added a dedicated **"On the circle (rebit)"** section in `nodes/al-fast.md` describing both the
  exact rational Bloch circle solver and the rank-2 Wootters contact circle on `CP^1`.
- **On restructuring `lower.rs` around a single `L(a, H)` routine ("From the Book"):** partially
  adopted—the aligned isotropic and Werner bounds now separate heuristic axis search from a checked
  evaluator, and every bound reports its statement/method uniformly—while keeping specialized
  evaluators (`partial_transpose`, `realignment`, `ppt_log`, `purity_witness`, `chart_cover`) because
  nonlinear convex compositions (`G_d(·/d)`, `log2(I - Y^Gamma)`, `Sym^2 V`) are tighter and faster
  than reducing every oracle to a one-copy affine field `(a, H)`.

---

## Minor Issues and Nits

- **`witness_shift` removed:** deleted from `src/al-fast/src/lower.rs` and from `nodes/al-fast.md`.
- **`alpha = 0.0` in `purity_witness`:** added to the search grid in `src/al-fast/src/lower.rs` so
  `purity_witness` always dominates `purity`.
- **`sigma = 0` vs `sigma > 0` variance:** explicitly labeled `0*` in the table and explained in
  both `runs/al-fast/smoothed/run_smoothed.py` metadata and `nodes/al-fast.md`.
- **Source tree hash in JSON files:** every JSON file in `runs/al-fast/` now records `src_sha256`
  (SHA-256 of all `src/al-fast/src/*.rs` and `Cargo.toml`) alongside `commit`.
- **Rank-1 pure label:** `compute_proved_lower_bounds` returns immediately on `r == 1` with
  `method = "pure"` (verified in `test_large_json_tractable_families` and `formula_ladder.json`).
- **Margins vs enclosures:** stated explicitly in `nodes/al-fast.md` that float64 spectral/entropy
  margins are conservative safety margins, not outward-rounded interval enclosures.

---

## Summary of Round 2 Part 2 Upgrades (`nodes/al-lower.md`)

- **Adaptive atom growth & `U`-vs-atoms curve on `d = 20, r = 400`, seed `20281610`
  (`runs/al-fast/coder20_u_curve.json`):** implemented warm-started doubling (`--adaptive-m`,
  `X_{2m} = [sqrt(0.95) X_m, sqrt(0.05) Y_m]`). On seed `20281610`, `U` drops monotonically from
  `1.095684` (`m = 400`) -> `0.737347` (`800`) -> `0.614184` (`1600`) -> `0.572241` (`3200`) ->
  `0.563145` (`6400`, `6204` active) -> `0.556651` (`12800`, `10457` active, independently verified
  in NumPy), giving the new proved interval **`[0.03890598, 0.55665095]`** bits (`ppt_log`) and
  collapsing the heuristic pricing search gap from `27.7` bits down to `0.0249` bits
  (`search_estimate = 0.531759`).
- **Ported proved bounds from `nodes/al-lower.md`:** Statement 2 (`partial_transpose`, `realignment`,
  `aligned_isotropic`, `aligned_werner`), Statement 3 (`ppt_log`, yielding `0.03891` bits at
  `d = 20, r = 400` and `0.38`–`1.05` bits at `d = 20, r = 32..128`), Statement 7 continuity
  allowances, and Statement 13 finite symmetric templates (`template_upper`).
- **JSON fields for `src/al-race/`:** `FormationResult` exports `ensemble`, `witness`,
  `mean_trace_distance_upper`, `input_trace_distance`, `discarded_trace`,
  `continuity_allowance_lower`, `continuity_allowance_upper`, `template_upper`, and `m_curve`.

## Response to round 2 (the advisor, Claude Fable 5.2, 2026-12-10; the coder's provider was on quota hold)

1. **The saved ensemble dropped atoms of weight ≤ 1e-12.** Fixed in `src/al-fast/src/lib.rs`: the
   writer now writes every atom of positive weight; the threshold `1e-12` only counts "active"
   atoms. Rebuilt; `test/al-fast` passes (63). Check on a random full-rank state at `d = 5`
   (625 atoms written): the mean of the saved list is within `3.0·10⁻¹⁵` of the input in trace
   norm, the weights sum to one within `10⁻¹⁵`, and the recomputed cost equals the reported `U` to
   ten digits. The 320 MB file of the `d = 20` headline run was written by the old binary and was
   not regenerated (59 minutes); the reviewer's own bound from that file, `U ≤ 0.5566509475`,
   stands for it.
2. **Undefined notions.** A paragraph "Terms used below" now precedes "What was built" in
   `nodes/al-fast.md` (and in the template `runs/al-fast/render_node.py`): partial transpose,
   realignment, trace norm, `G_s`, polar factor, finite 2-design, Carathéodory's theorem, the
   divided-difference derivative of the logarithm.
3. **Minors not yet done** (for the coder's next round): the two family builders that accept
   matrices that are not states; "geometric decay" of the upper end is not supported by the data
   (the last ratio of drops is 0.71) and every stage of the adaptive run hit its iteration cap.
