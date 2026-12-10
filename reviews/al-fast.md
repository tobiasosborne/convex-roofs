# Review of al-fast — round 1
Reviewer: Claude Opus 5.5 (Reviewer E)
Verdict: FIX NEEDED

## A false "proved" bound, first

**The solver silently replaces the input by a truncated state, and its "proved" `L` can exceed
`E_F` of the state actually supplied.** `SupportState::from_dense` (`src/al-fast/src/state.rs`,
lines 161–227) discards every eigenvalue `≤ 10⁻¹²` and renormalises the rest. `from_preparation`
does the same below `10⁻¹⁴`, and `compress_local_supports` drops marginal eigenvalues below
`10⁻¹³`. Everything after that, `U`, `L`, the ensemble and the residuals, refers to the truncated
state. The reported residuals (`isometry_frobenius`, `weight_sum_error`, …) measure the ensemble
against the truncated state, so they say nothing about the distance to the input.

Counter-instance (`scratch/review-al-fast/hunt_preproc.py`, `hunt_preproc.json`): the isotropic
state `ρ = (1−ε) P_Φ + μ (I − P_Φ)` with `μ = 0.9·10⁻¹²`, `ε = μ(d²−1)`, given as a dense
matrix. Its value is on the linear branch of Statement 16, `E_F = log₂d − [d log₂(d−1)/(d−2)] ε`,
which I evaluated in 40-digit arithmetic.

| `d` | exact `E_F` | `L` "proved" (`isotropic_twirl`) | `L − E_F` | rank seen | mean of ensemble vs input (trace norm) | residuals reported |
|---:|---:|---:|---:|---:|---:|---|
| 10 | 3.321928094534 | 3.321928094882 | **+3.5·10⁻¹⁰** | 1 | 1.8·10⁻¹⁰ | all `0.0` |
| 20 | 4.321928093192 | 4.321928094882 | **+1.7·10⁻⁹** | 1 | 7.2·10⁻¹⁰ | all `0.0` |

The safety margin subtracted is about `10⁻¹²`, so the excess is 30 to 1400 times the stated
margin. The same state given as eigenvalues and eigenvectors (no cut) gives `L` below the exact
value (`−4·10⁻¹¹`, `−1·10⁻¹⁰`). The size is small: at most about `d²·10⁻¹²` of trace is
discarded. But that is exactly the failure the brief forbids: a bound labelled proved that is
false for the input, with residuals that read zero.

The repair is visible and cheap, so this is a blocker for this round, not grounds for rejection.
Do not truncate. If a cut is kept for speed, report the discarded trace `δ` and the trace
distance between the input and the ensemble's mean. Then either refuse, or widen `L` (and `U`) by
a continuity bound. `rf-continuity` gives `(log₂d + 3√(2d))·δ^{1/2}`; the standard bound for
`E_F` (of order `δ log(d/δ)`) would need to be entered as an input. Add a test with this
instance.

I found no other way to get `L > E_F`; see "Checked".

## Blockers

1. **Truncation makes a "proved" `L` false for the input** (above).

## Major issues

1. **The input domain is not enforced, and the refusal at its boundary is not tested.**
   `from_support` does not check that the eigenvectors are orthonormal, although its doc comment
   (state.rs:90) says it does. `from_dense` accepts trace errors up to `10⁻⁶`, non-Hermiticity up to
   `10⁻⁶` and eigenvalues down to `−10⁻⁷`, then renormalises without saying so. For example, a
   Bell state scaled to trace `1 − 9·10⁻⁷` returns `U = 1`. I ran 500 inputs with overlapping,
   non-orthonormal "eigenvectors" (`hunt_nonorth3.py`, two-qubit cases in `hunt_preproc.py`) and
   found no `L` above the true value or above the verified ensemble cost. The reasons are that
   `S(λ) ≥ S(ρ)` by Schur–Horn, which makes the conditional bound conservative, and that
   `A = TX` still averages to `Σλ_k v_k v_k†`. But the purity, purity-witness and chart-cover
   derivations assume orthonormal coordinates, and nothing guarantees them otherwise.
   **Fix:** refuse when `‖V†V − I‖ > 10⁻¹⁰`, when the trace is off by more than about `10⁻¹²`, or
   when the matrix is not positive semidefinite to that tolerance; test each refusal.

2. **What the "blind" lower bounds do and do not show.** I confirm that `isotropic_twirl` and
   `werner_twirl` are valid for every input state. For any ray `ψ`, `S(ψ) ≥ E_iso(F_Φ(ψ))`
   because twirling `ψ` gives an isotropic state of the same fidelity, and `E_iso` is convex, so
   Jensen gives `E_F(ρ) ≥ E_iso(F_Φ(ρ))`. Werner is the same argument with the swap. The
   formula is convex, continuous and `C¹` at `t = 4(d−1)/d²` for every `d = 3…100`
   (`formula_lip.py`). None of 279 states with known `E_F` broke it, including isotropic and Werner
   states rotated by random `U_A ⊗ U_B` at `d = 3, 5, 10` (`hunt_lower.py`).

   But these bounds evaluate the fixed observables `P_{Φ_d}` and the swap in the input's
   basis. They therefore measure whether the symmetry axes are aligned with the standard basis,
   not whether the state is symmetric. After a random local rotation, every isotropic and Werner
   state in my set drops to the conditional bound (`0` to `2.19` against exact `0.35` to `2.93`).
   In the formula ladder, every tight `L` on full-rank isotropic or Werner targets at `d ≥ 3` comes
   from a twirl. The blind column `L (no twirl)` is `0`, `0.0103`, `0.194` or `0.524`. The node
   must say plainly that no blind lower bound certifies a full-rank symmetric state at `d ≥ 3`.
   **The fix is cheap and rigorous:** for *every* unitary `V`, `ψ_V = vec(V)/√d` is locally
   equivalent to `Φ_d`, so `E_F(ρ) ≥ E_iso(d, ⟨ψ_V|ρ|ψ_V⟩)`. The search over `V` may therefore be
   heuristic. The polar iteration `V ← polar(mat(ρ vec V))` from 8 starts recovers the exact value
   on the advisor's rotated state (`d = 10`, `F = 2/3`: 2.00112601). It also does so at `d = 5`,
   `F = 0.9` and `d = 20`, `F = 1/2`, where the standard-axis twirl gives 0 (`blind_twirl.py`).
   For Werner, minimise the swap expectation of `(V⊗I)ρ(V⊗I)†` over `V`.

3. **Two new inequalities are labelled "proved" but are proved nowhere.** Neither `purity_witness`
   nor the adaptive `chart_cover` is a statement of `al-simplex`. `purity_witness` linearises
   `−log₂q` at `q₀`, writes `q` and `⟨ψ|W|ψ⟩` as expectations in `ψ⊗ψ` and bounds them by
   `λ_max` on `Sym²V`. `chart_cover` uses a per-box radius `‖u−v‖/min‖u‖` and the modulus
   `3√(2s) + spread(W)`. I re-derived both, and they are correct as implemented. In particular,
   the `Sym²` matrix elements of `S_A` and of `(W⊗I + I⊗W)/2` are right, including the
   transposed rectangular case, because `S_A = S_B` on `Sym²`. The modulus `3√(2s)` is the one in
   Statement 2, and I tested it on 24 000 adversarial pairs (largest ratio 2.1 against 7.3 to 19).
   The node still gives only the formula and attributes it to "Statements 5 & 15 combined".
   **Fix:** a five-line proof of each in the node. Also, "certified by a positive-definite
   Cholesky check" is a float64 check with a margin of `10⁻¹¹(1+‖A‖_F)`, not a certificate in the
   house sense (CLAUDE.md, rule 6); say "checked in float64".

4. **The tests mostly test the code on aligned or self-generated cases.**
   - (a) `test_adaptive_chart_cover_closes_rank2_without_shortcuts` never runs the chart cover.
     `bell_tangent` closes the gap first, and the test's own comment says so. I ran it: the list
     of evaluated bounds contains no `chart_cover` (`chart_check.py`).
   - (b) The isotropic and Werner exactness test checks the twirl formula against the same formula
     on inputs aligned with the standard basis.
   - (c) No test compares `L` with a known `E_F` for `chart_cover`, `purity` or `purity_witness`,
     and none uses a non-aligned input beyond three random two-qubit states.
   - (d) Nothing tests the preprocessing (blocker) or the domain refusals of major issue 1.

   **Fix:** add families with an independent exact value that exercise every method:
   - a two-qubit state embedded by random local isometries into `d × d` (exact: Wootters);
   - `ρ₂ ⊗ Φ_k`, regrouped and rotated by random local unitaries (exact:
     `Wootters + log₂k`; it hits `chart_cover`, `purity` and `purity_witness`);
   - rotated isotropic and Werner states.

   All are in `hunt_lower.py` and run in 45 s.

5. **The perturbation experiment does not measure what `κ` needs, and its conclusions are
   stated above the data.**
   - *Quantities.* The brief's `κ` asks for the least weight of the contacts, the least curvature,
     the least singular value `s` of the Newton matrix and the far margin `γ(ϱ)`.
     - `s` is not measured.
     - "Least weight" is taken over the atoms of an overparameterised ensemble (`m` up to 32 for
       `r ≤ 8`). Duplicated contacts split their weight arbitrarily, so it is a property of the
       parametrisation, not of the instance's optimal law. Atoms at the same ray should be merged
       before measuring.
     - "Margin" is the tie between two contacts. The node concedes this.
     - The curvature is that of `g_W` for the raw stationary `W`, not a feasible field, and it is
       taken at ensembles that are not optimal. For `rand-d5-r8` at `σ = 0` the median least
       curvature is `−0.10`, with search gap `0.019`: such an atom is not a minimum of `g_W`.
     - "Distinct minima 24" is the cap, the number of pricing starts; it means a continuum.
   - *Finite differences.* They are trustworthy where the least Schmidt coefficient is far above
     `h = 10⁻⁶`. That holds for every σ on the random centres, for `σ ≥ 10⁻³` on Tiles and for
     `σ ≥ 10⁻²` on `sym-werner-d3-w-1`. At `σ = 10⁻³` on `sym-werner-d3-w-1` (Schmidt `4.4·10⁻⁶`,
     curvature `−4·10⁻⁸`) the value is noise, and on the separable and boundary centres it is
     meaningless (the node says so).
   - *Conclusion 1.* Partly supported. On `sym-werner-d3-w-1` the median iterations fall from
     164.5 to 71 between `σ = 10⁻³` and `10⁻²`, and the curvature grows like `σ²` across the only
     two σ where it can be read. On `sym-iso-d3-F23`, 98 % of the `σ = 10⁻¹` runs hit the cap of
     500 iterations with search gap `7·10⁻⁶`. "A narrow valley of curvature `10⁻⁴`" is an
     interpretation; what was observed is non-convergence within the cap.
   - *Conclusion 2.* "Tiles is easy" holds for the upper end only. The proved gap is 0.214 at
     every σ, the whole value (`L = 0`). "`E_F ≈ 0.2137`" is the solver's `U`. And `run_smoothed.py`
     checks positivity, rank and PPT, not entanglement: that is the UPB theorem, which should be
     cited, not called verified.
   - *Conclusion 3.* "Harder at `r = 8`" means that this optimiser, from one start, with no pricing
     insertion (the experiment calls `optimize_stiefel` only), stops with search gap `10⁻²` at
     every σ. The correlation claims pick two of 24 cells (+0.81, +0.82); others are −0.41 and
     −0.37.
   - *Conclusion 4.* Correct.
   - *What the data can still say about the user's belief that hard instances form a thin set
     removed by a small rotation of the cut.* Nothing in favour of it, and two things against it
     for this solver:
     - The only centres that are ill-posed in the sense of `κ` (symmetric, flat contact families)
       are the *easy* ones for the upper end, and rotation makes them slower, not faster.
     - The centres that are hard (random rank 8 for the upper end; every non-symmetric centre for
       the proved end, gap 0.2 to 0.67 bits) stay hard at every σ up to `10⁻¹`: none of the median
       search gaps or proved gaps moves.

     A test of the belief needs `γ` (the cheapest local minimum of `g_W` outside balls about the
     contacts, for a feasible `W`), `s`, and centres chosen on the ill-posed set, such as
     separable-boundary states of rank `≥ 4` or ties between two contact supports.

6. **Claims stated above their strength.**
   - *The highlights.* "Within `10⁻⁶` at `d = 10`, `r = 100`" holds for three of the six full-rank
     `d = 10` targets. The separable targets are the hardest for the upper end:
     isotropic `F = 1/20` gives `U = 0.0096` against exact 0, and `F = 1/40` at `d = 20` gives
     `0.048`. At `d = 20` only Werner `w = −3/5` crosses `10⁻³`; Werner `d = 50`, `w = −1` gives
     `U = 2.36` against 1. Say this in the text, not only in the table.
   - *The chart cover.* It "certifies tight bounds in < 2 s where uniform covering timed out after
     500 s". The two were not run on the same instance (point 4a), and the gaps the chart cover
     reaches are 0.02 to 0.14 bits.
   - *The speed-up.* The 12 653× speed-up on `entropy-exchange-from-spectral-rays` compares a
     float64 run of 3 iterations (`U = 0.72659`) with the reference's rational-arithmetic
     certificate (`U = 0.73042`). The two have different guarantees; say so in the speed-up table.
   - *The float64 account.* "This establishes `E_F(ρ) ≤ U` up to float64 rounding and the stated
     mean residual" is true only for the truncated state (blocker).

7. **The two standards** (below): undefined notions and the missing house example.

## Minor issues and nits

- `witness_shift` can never fire: `tr(Wρ) ≤ λ_max(W)` for a state, so `upper − λ_max ≤ 0`. Remove
  it, and remove it from the node's list of certified methods.
- "`purity_witness` strictly dominates the purity cap" holds only at `α = 0`, which the grid does
  not contain. In the data `purity` wins at `d = 100`, `r = 8`.
- The σ = 0 rows (5 solver starts on one state) and the σ > 0 rows (50 different states) mix two
  kinds of variance; say so.
- The data files record commit `2f0ae5a`, but `atom.rs`, `lib.rs`, `main.rs` and `smoothed.rs` were
  edited after the ladder ran (08:04–08:08 against 07:55–08:02). My three reruns reproduce
  `U` and `L` bit for bit, so no number is wrong. Still, record a hash of `src/` in each file.
- The rank-1 path labels `isotropic_twirl` as the method on pure states (F = 1 rows); `pure` is the
  natural label.
- The chart cover's `1e-11` margin and the λ_max margin are adequate for the sizes used. I checked
  the error scales: EVD and Cholesky backward error `≲ n·u·‖A‖ ≈ 3·10⁻¹⁴‖A‖` at `n ≤ 300`, and
  entropy error `≲ s·4·10⁻¹⁵`. No change is needed, but say in the node that they are margins,
  not enclosures.

## The two standards

**Elementary.** The following are used without definition (major issue 7): GUE (used for the
random `H`), Ginibre and Wishart, Rényi-2 entropy (a one-line definition would do: `−log₂ tr σ²`),
Hartree step, magic basis, Polyak subgradient step, Cholesky and Cholesky-QR, the L-BFGS curvature
pairs, "rank-k update". The engineering words (AVX2, FMA, LTO, `faer`, `rayon`) are harmless but
belong in the README. Stiefel manifold, retraction, Lanczos, PPT and UPB are defined.

The house example is missing. The node never says what the solver does on the rebit or circle
(CLAUDE.md asks every node to). The rebit rows of the reference table are the natural place:
on a rebit support the ensemble, the field and `bell_tangent` can be written out.

**From the Book.** Every proved method is one statement: an affine minorant of the entropy on
rays, `S(ψ) ≥ a + ⟨ψ|H|ψ⟩` for all `ψ ∈ V`, gives `E_F(ρ) ≥ a + tr Hρ`. Nonnegativity,
conditional entropy, fidelity, the Bell tangent, both twirls, purity, purity-witness and the chart
cover are all instances. I would restructure `lower.rs` and the node around one checked routine
`L(a, H)` plus a list of generators of `(a, H)`. The twirls then become *searched* minorants: the
best frame `V`, any `V` valid, as in major issue 2. That single change makes the symmetric bounds
blind in fact, not in name. Separately, the residual that matters for `U` is the trace distance
from the input to the ensemble's mean; report it directly.

## Checked

All runs under `bin/light`, except the three ladder reruns (8 threads,
`systemd-run … MemoryMax=12G`, one at a time). Scripts and outputs are in
`scratch/review-al-fast/`; none imports from the solver or the repository.

- **Build and tests.** `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast`:
  38 passed in 16.8 s. Nothing imports from `session/`.
- **`lower.rs`, read line by line.**
  - `nonnegative`: trivially valid.
  - `pure`: the rank-1 ray cost.
  - `conditional_A/B`: `S(ρ_X) − S(ρ)`, Statement 15 step 3. Valid for every state, by concavity
    of the conditional entropy, and conservative for non-orthonormal input.
  - `fidelity`: `log₂s − 4s(1−F)`, Statement 15 step 1. Re-derived.
  - `bell_tangent`: `F(2F_Φ − 1)` for `s = 2`. The convex increasing composition of a linear
    functional gives Jensen. The SU(2)-optimised `Φ_U` is checked to be maximally entangled.
  - `isotropic_twirl` and `werner_twirl`: see major issue 2.
  - `purity`, `purity_witness`, `chart_cover`: see major issue 3.
  - `witness_shift`: dead.

  All use `upper = tr(Wρ)`. For the raw `W`, `tr(Wρ) = tr M` is checked (`witness_trace_error`
  about `10⁻¹⁶`). For the polished `W`, `tr(Wρ)` is recomputed (`pricing.rs`, `tr_w`).
- **Trying to break `L`** (`hunt_lower.py` → `hunt_lower.json`), 279 states with exact `E_F`:
  - 180 random two-qubit states of rank 2–4, half pushed towards the separable boundary
    (exact: Wootters);
  - 48 two-qubit states embedded by random isometries into `d = 3, 5, 10, 20`, with and without
    compression;
  - 36 states `ρ₂ ⊗ Φ_k` with `k = 2, 3, 5`, rotated (exact: `Wootters + log₂k`);
  - 15 isotropic and Werner states at `d = 3, 5, 10` rotated by random `U_A ⊗ U_B`.

  Result: no `L > E_F + 10⁻¹²` and no `U < E_F − 10⁻⁹`. The closest approaches per method:
  `purity` −7.6·10⁻¹¹, `purity_witness` −6.5·10⁻⁶, `bell_tangent` −9.8·10⁻⁵, `chart_cover`
  −6.8·10⁻⁴. A further 500 non-orthonormal inputs gave no `L` above the true value or the verified
  ensemble cost. The only violation found is the truncation blocker.
- **`U` is a genuine ensemble of the input.** I rebuilt `ρ` from `--ensemble-out` with my own NumPy
  code and recomputed every Schmidt spectrum:
  - all 279 states above: trace-norm error ≤ 3.5·10⁻¹⁵, cost error ≤ 1.3·10⁻¹⁵;
  - nine harder states (`ens_check.py`):
    - geometric spectra down to `10⁻¹¹` at `d = 6, 12, 20`;
    - dense input at `d = 8` with eigenvalues down to `10⁻¹⁰`;
    - supports inside `4×7 ⊂ 10×10`, `5×9 ⊂ 20×20` and `6×25 ⊂ 30×30` with eigenvalues
      `10⁻⁹…10⁻¹¹` (rank-deficient marginals, compression on);
    - full rank `d = 20`, `r = 400`, spectrum over ten decades;
    - a rectangular `3 × 17` state.

    Trace-norm error ≤ 6.1·10⁻¹⁵, cost error ≤ 4.4·10⁻¹⁵, and the weight on the smallest
    eigendirection is right to a relative `10⁻¹²`. The dense `d = 8` case is right to `2·10⁻⁷`
    relative, the accuracy of the input's own eigendecomposition.

  So, apart from the truncation blocker, `U` is always the cost of an ensemble of the input to
  about `10⁻¹⁴`.
- **Ten table entries against `runs/al-fast/*.json`.** All match:
  - `isotropic-d10-F=2/3` (`U`, `L`, `L_nt` 0.193847, 1.03 s and 1.31 s);
  - `Werner-d20-w=-3/5` (8.37·10⁻⁴, 39.46 s);
  - `Werner-d50-w=-1` (2.359004);
  - `planted-local-flags-d100` (4.98 s, 12.65 s);
  - `full-local-rank-d20` (3.767979, 1.53 s);
  - random `d = 100`, `r = 16` (5.86917, 5.43799, `purity_witness`, 5.37 s);
  - random `d = 20`, `r = 400` (λ_min 3.78·10⁻⁸, search gap 27.7);
  - random `d = 50`, `r = 2500` (12 664.8 ms/iter);
  - `entropy-exchange-from-spectral-rays` (3580.7 ms against 0.28 ms);
  - profile `random-d100-r64-m128` (EVD 15.66 s);
  - smoothed medians for five centres (`sym-werner-d3-w-1` 164.5 and 71 iterations, curvature
    `1.96·10⁻⁵` and `1.65·10⁻³`; Tiles proved gap 0.214 at every σ).
- **Three reruns with the current binary.** `U` and `L` are identical to the last digit:
  - `planted-local-flags-d100`: 6.09 s (recorded 12.65 s);
  - random `d = 100`, `r = 16`: 5.50 s (5.37 s);
  - `isotropic-d10-F=2/3`: 1.48 s (1.31 s).
- **Independent re-derivations.**
  - The isotropic formula is convex and `C¹` for `d = 3…100`.
  - The Statement 2 modulus holds on 24 000 adversarial pairs (near-product, tiny Schmidt
    coefficient).
  - The truncation counter-instance was evaluated in `mpmath` at 40 digits.
  - The searched-frame twirl gives exact values on three rotated isotropic states
    (`blind_twirl.py`).

**The largest instance for which I would trust a certified interval from this solver**, once the
truncation is fixed and as a float64 interval: low rank (`r ≤ 16`) up to `d = 100`. There the
interval is valid but 0.3–0.8 bits wide. A *tight* interval for a generic, non-planted,
non-aligned state is obtained only at rank 2 up to `d ≈ 20`, with a gap of 0.02–0.14 bits. Beyond
rank 32 the proved end is the conditional-entropy bound: honest, but usually far from `U`.
