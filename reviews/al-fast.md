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

---

# Review of al-fast — round 2
Reviewer: Claude Opus 5.5 (Reviewer E)
Verdict: FIX NEEDED

REVIEWER.md makes round 2 final for an ordinary node, with only ACCEPT or REJECT. The advisor's
brief for this round lists FIX NEEDED, and I use it for three reasons:
- no blocker remains;
- no bound is wrong anywhere I looked;
- both major issues are mechanical: a two-line change in the ensemble writer, and a short
  glossary.

If the round-2 rule is applied strictly, read this verdict as REJECT of the current text, not of
the approach.

The mathematics and the code are now sound on everything I could test:
- **The blocker is gone.** I found no `L` above an exact value and no `U` below one, across
  157 new edge-case inputs and the 284-state hunt (including rotated isotropic and Werner states at
  `d = 20`).
- **The ported bounds agree with `src/al-lower`.**
- **The `d = 20` headline interval `[0.03890598, 0.55665095]` holds, and I verified it independently.**

What remains is one silent cut that the revision missed, in the *output*, and the elementary
standard.

## Blockers

None.

## Major issues

1. **The saved ensemble is not an ensemble of the input; atoms of weight `≤ 10⁻¹²` are dropped
   without notice.**
   - **Where.** `lib.rs:869` writes an atom only `if p > 1e-12`. `U` and
     `mean_trace_distance_upper` are computed from the full in-memory ensemble, so the file and the
     reported distance describe different objects.
   - **On the headline.** `coder20-best-ensemble.json` carries total weight `1 − 4.70·10⁻¹⁰`. I
     rebuilt it with my own code (below). Its mean differs from the input by
     `4.696·10⁻¹⁰` in trace norm, while the run reports `mean_trace_distance_upper = 1.6·10⁻¹⁴`.
   - **On a small case.** On the isotropic state with small eigenvalues `0.9·10⁻¹²` at `d = 20`,
     the file misses the input by `3.3·10⁻¹²`, against a reported `4.3·10⁻¹⁴`. This happens with
     dense input and with eigenvalue input alike (`recon_gap.json`). The atoms of weight about
     `μ` are exactly the ones cut.
   - **No reported number is wrong.** The remainder `ρ − mean(file)` is positive semidefinite
     (least eigenvalue `+5·10⁻¹⁷`, trace `4.70·10⁻¹⁰`). Splitting it into pure states costs at
     most `4.70·10⁻¹⁰·log₂20`. So the file alone certifies `U ≤ 0.5566509475`, which still
     rounds to the quoted `0.55665095`.
   - **Why it is still major.** The certificate handed to `al-race` and to the package silently
     disagrees with its own reported distance. This is the round-1 blocker's failure mode, moved
     from input to output.
   - The node's "weight-sum error `4.70e-10`" is this cut, reported without saying so.
   - The test "`‖ρ_out − ρ_in‖_F < 10⁻¹⁰`" is too loose to see it.
   - **Fix.** Write every atom. If a cut is kept for size, store the dropped weight `δ` and the
     file-level bound `U_file = cost(file) + δ·log₂ s`. Then tighten the reconstruction test to the
     reported distance.

2. **Elementary standard: notions used without definition (REVIEWER.md: each one is a major
   issue).**
   - The round-1 list is fixed: GUE, Ginibre and Wishart, Rényi-2, Hartree step, magic basis,
     Polyak, Cholesky, curvature pairs and rank-k update are now defined.
   - The revision introduces new undefined notions:
     - the isotropic value function `G_s` (the bound itself cannot be evaluated without it);
     - the realignment map `ℛ(ρ)` and the notation `ρ^Γ` for the partial transpose;
     - the polar factor `polar(·)`;
     - a "finite 2-design" (Statement 13 template);
     - Carathéodory's theorem;
     - the "divided-difference Fréchet derivative" of `log`.
   - Also undefined, but unflagged in round 1 and so not counted against this revision: Bernstein
     charts, de Casteljau subdivision and Bland's rule.
   - **Fix.** One clause each; for example, `G_s(F)` is `E_F` of the isotropic state of fidelity
     `F` (al-lower, Statement 2), and `ℛ(ρ)` maps `|ij⟩⟨kl|` to `|ik⟩⟨jl|`.

## Minor issues and nits

- **Charging below `10⁻¹⁴`, and the reconstruction error.**
  - Several small differences are never charged (`state.rs`, `from_dense`, `from_support`,
    `from_preparation`):
    - the reconstruction error of the input's eigendecomposition or SVD;
    - non-Hermiticity, trace error and negative eigenvalues below `10⁻¹⁴`;
    - orthonormality defects below `10⁻¹⁴`.
  - I measured these and they are covered in practice. On a random dense full-rank `d = 20`
    state the reported distance is `1.9·10⁻¹⁴`, against a true distance between the input and
    the ensemble's mean of `7.8·10⁻¹⁵`. The NumPy SVD of the headline factor reconstructs to
    `3.4·10⁻¹⁵`.
  - The reason is not in the node. Every proved method is Lipschitz in `ρ` with a modest constant
    (the field bounds change by `‖W‖·t`, the trace norms by at most `s·t`). So the `10⁻¹²` margins
    absorb these differences, but the `√t` route of Statement 7 would not.
  - Say this in one sentence, or charge the measured `‖ρ_in − V₀ΛV₀†‖₁` as `interface.roof`
    does.
- **`U` has no upward rounding.** On 7 of 284 states `U` lies below my float64 exact value by
  `≤ 2·10⁻¹⁵` (the solver reaches the optimum). This is float noise, but `U` should carry the
  same small outward margin as `L`.
- **Silent repairs in family inputs** (`refusal_attack.json`).
  - `embedded-2x2` and `full-local-rank-logical-qubit` accept a `support_matrix` that is not a
    state:
    - `[[1,0],[0,−0.3]]` (trace 0.7, a negative eigenvalue) is answered as the product state with
      `E_F = 0`;
    - a non-symmetric matrix is read from its lower triangle only.
  - Refuse unless the matrix is symmetric and PSD with trace 1 (`state.rs:828–905`).
  - An input file with both `preparation` and `rho` silently uses the preparation.
  - `--m 0` and `--threads 0` are accepted (harmless).
  - Everything else I tried is refused:
    - NaN and `inf` strings in every field;
    - zero or negative eigenvalues;
    - weights off by `2·10⁻¹²`;
    - a negative eigenvalue of `−2·10⁻¹²`;
    - non-Hermiticity of `1.8·10⁻¹¹`;
    - orthonormality defects of `3·10⁻¹⁰`;
    - wrong lengths;
    - `--tol NaN` and `--tol inf`.

    Inputs just inside the tolerances are accepted and charged.
- **"Geometric decay" on the headline curve is not what the data show.**
  - The drops are `0.358, 0.123, 0.042, 0.0091, 0.0065`, with successive ratios `0.34, 0.34, 0.22,
    0.71`.
  - Every stage stopped at its iteration cap (550 = 250 + 300 `c32`) with gradient norm
    `6.5·10⁻⁴` to `1.1·10⁻³`, above `tol = 10⁻⁴`. So each `U` is a snapshot, and a drop mixes more
    atoms with more iterations.
  - "Settling near 0.55" is fair, as an estimate:
    - with ratios 0.5–0.7, the next doubling plausibly gives `0.552`–`0.554`;
    - a geometric tail at the last ratio would end near `0.541`;
    - the search estimate `0.532` (a valid lower bound only if the pricing minimum is global)
      brackets the same window.
  - Replace "geometric decay" by the measured drops, and say the stages hit the iteration cap.
- **The perturbation experiment.**
  - It now measures `al-smoothed`'s quantities:
    - merged least weight;
    - `σ_min` of the bordered Jacobian, whose dimension `m(2(r−1)+1) + r²` matches `q_m` of
      H2;
    - chart curvature;
    - a far margin.
  - H2 also needs the least singular value of the projector columns (`a`) and the contact
    separation. Record them, or say they are not measured.
- **`ppt_log` searches differ from `al-lower`'s.**
  - On the same states the Rust value is up to `0.025` lower (`wishart-d5-r3-2`: 0.769 against
    0.794) and up to `0.005` higher.
  - Both are valid bounds; the Rust search is just weaker on rank-3 states. Worth noting for
    `al-race`.
- **The rebit section is descriptive.** One worked number (the rebit row of the reference table,
  with its ensemble and field) would make it the house example CLAUDE.md asks for.
- **A smaller rounding of `U` would be safe.**
  - The file-level bound is `0.5566509475`.
  - Quoting `U = 0.556651` (6 digits, rounded up) costs nothing and is robust to the cut above.

## Round-1 points

| Round-1 point | Resolved? | What I checked myself |
|---|---|---|
| **Blocker**: eigenvalues `≤ 10⁻¹²` cut silently, `L > E_F` by `1.7·10⁻⁹` | **Yes** | See "Check A" below the table |
| Major 1: domain not enforced | **Yes**, for formation inputs; two family builders still repair silently (minor) | See "Check B" below the table |
| Major 2: blind twirls measure alignment | **Yes** | See "Check C" below the table |
| Major 3: `purity_witness`, `chart_cover` without proofs; "certified" for float Cholesky | **Yes** | Both proofs read line by line and correct: the Rényi-2 tangent and the `Sym²V` eigenvalue bound; the chart cover and its `R = h/m` with the `2 sin` trace-distance bound. Wording is now "checked in float64" |
| Major 4: tests do not test what they name | **Yes** | `--only-chart` disables every other oracle (`lower.rs:93`), and the test asserts `chart_cover`. Rotated isotropic, Werner, embedded and `ρ₂⊗Φ_k` tests compare with exact values. The near-pure counter-instances are tests. 63 pass (50 s, `bin/light`) |
| Major 5: perturbation experiment | **Mostly** (minor above) | Read the merged-contact, Newton `σ_min`, curvature and far-margin definitions against `al-smoothed` H2. Spot-checked the `sym-werner-d3-w-1` and Tiles rows (realignment `L = 0.0117`) against `runs/al-fast/smoothed/*.json`. The conclusions now follow the tables |
| Major 6: overstatements | **Mostly**; "geometric decay" is new (minor above) | Ladder rows `d = 20, r = 32`; `d = 100, r = 16, 64`; `d = 10` full rank, against `random_ladder.json`: all match. The `al-lower` comparison (`0.03890592`) and the width reductions are right |
| Major 7: undefined notions; no rebit example | **Partly**: old list fixed; new notions undefined (major 2); rebit section added but descriptive | Read the node |
| Minors (`witness_shift`, `α = 0`, σ = 0 label, src hash, rank-1 label) | **Yes** | Read the code and JSON metadata |

**Check A (the blocker).** `hunt_preproc_r2.py` ran 157 inputs, 15 of them correctly refused:
- **The round-1 counter-instances.** These now keep rank 100 and 400.
  - `d = 10`: `L − E_F = −4.6·10⁻¹²`.
  - `d = 20`: `−4.1·10⁻⁶`, because a trace error of `3·10⁻¹⁴` is charged through Statement 7.
- **Isotropic states with `μ = 5·10⁻¹⁴`, `2·10⁻¹⁵` and `5·10⁻¹⁶`.** At `μ = 5·10⁻¹⁶` the
  `d = 20` state is cut to rank 1, with `discarded_trace = 2.0·10⁻¹³`. The charged distance is
  `4.09·10⁻¹³`, against a true distance of `3.99·10⁻¹³`, and `L` is widened by `1.5·10⁻⁵`.
- **Two-qubit states with one eigenvalue `10⁻¹¹ … 10⁻¹⁶`.** Given as dense, eigenvalue and
  preparation input, and compared with Wootters.
- **Nearly rank-deficient marginals `η = 10⁻¹⁶ … 10⁻¹²`.** The exact value is
  `(1 − η)·E_F(σ)` (a local measurement plus convexity). Compression is charged `2√η`.
- **Non-Hermitian, off-trace and non-orthonormal inputs.** Non-Hermiticity up to `5·10⁻¹³`,
  trace off by `10⁻¹³` and `9·10⁻¹³`, and orthonormality defects up to `5·10⁻¹¹`.

**Result:** the largest `L − exact` is `0`, and the largest `exact − U` is `−2.7·10⁻¹⁶`.
The allowance formulas in `state.rs` match Statement 7 (with `s = min(d_A, d_B)`, Winter's
`δ = t/2`) and the one-error-charge lemma (`ε/(1+√(1−ε))`, `‖A‖_F ≤ √(1+ε)`). Both are added in
the right direction.

**Check B (input checks).** `refusal_attack.py` tried 32 attacks, listed under minor issues.

**Check C (blind twirls).**
- **The 284-state hunt.** No `L` above exact. The rotated isotropic and Werner states at
  `d = 3, 5, 10, 20` are closed by `aligned_isotropic` or `aligned_werner` to 8 digits. At
  `d = 20` `L_non_twirl` (partial transpose) is exact for isotropic states.
- **The comparison with `src/al-lower`** (`compare_al_lower.py`, 39 states).
  - Partial transpose and realignment agree to `2.4·10⁻¹⁰`.
  - Aligned Werner agrees exactly.
  - Aligned isotropic is equal or higher (polar search).
  - `template_upper` lies `1.7–3.2·10⁻¹²` above exact on every rotated symmetric state.
  - No `L` above exact.

## The d = 20 headline, checked independently

The script is `scratch/review-al-fast/d20_headline.py`. It ran alone under
`systemd-run … MemoryMax=10G`, with 4 threads, in 6 s. I did not rerun the solve.

- **The input, from my own generator.** I wrote xoshiro256++ with splitmix64 seeding myself and
  filled `G` column-major. It is bit-identical to `al-lower`'s `benchmark.wishart` (max
  difference 0), and gives `λ_min(ρ) = 3.7825·10⁻⁸` as the run reports.
- **The ensemble.**
  - 10 457 atoms; norms within `1.3·10⁻¹⁵` of 1.
  - The stored entropies agree with my Schmidt-coefficient entropies to `4·10⁻¹⁵`.
  - Weight sum `1 − 4.696·10⁻¹⁰`; least weight `1.03·10⁻¹²`.
- **The mean against the input.**
  - `‖ρ − mean‖₁ = 4.696·10⁻¹⁰`.
  - The remainder is PSD (eigenvalues in `[5·10⁻¹⁷, 6·10⁻¹²]`), so it is exactly the dropped
    weight (major 1).
- **The cost.**
  - The file's ensemble costs `0.5566509455`.
  - With the remainder charged at `log₂ 20` per unit weight, the file certifies
    **`E_F(ρ) ≤ 0.5566509475`**.
  - The reported `U = 0.5566509470` is the in-memory value, which is consistent.
- **Is U valid?** Yes, for the seed-20281610 input, to the quoted 8 digits.
- **The lower end.** `L = 0.03890598` (`ppt_log`) agrees with `al-lower`'s validated
  `0.03890592`. My comparison above shows that the two codes' `ppt_log` evaluations agree on
  common fields. So `[0.03890598, 0.55665095]` stands, with the honest width `0.5177`.
- **"Settling near 0.55"** is a reasonable estimate (minor issue above), not a measured plateau.

## The two standards

**Elementary.** See major issue 2.

- Defined since round 1: GUE, Ginibre, Wishart, Rényi-2, Hartree, magic basis, Polyak, Cholesky,
  Cholesky-QR, curvature pairs, rank-k update, Stiefel manifold, retraction, PPT, UPB.
- Undefined: `G_s`, the realignment map, `ρ^Γ`, the polar factor, finite 2-design,
  Carathéodory, the divided-difference Fréchet derivative (and, from before, Bernstein charts,
  de Casteljau and Bland's rule).
- The rebit section exists but contains no worked number.

**From the Book.** Round 1's suggestion has largely happened. The aligned twirls are now
searched minorants, and the trace-norm bounds are basis-free.

- The proved side is still a list of separate oracles. Each is an affine minorant
  `S(ψ) ≥ a + ⟨ψ|H|ψ⟩`: `ppt_log`, `purity_witness`, `chart_cover` and the twirls.
- One checked routine `L(a, H)`, plus a list of generators of `(a, H)`, would shorten
  `lower.rs`. It would also make the Lipschitz argument of the first minor issue a single sentence:
  `|tr H(ρ − σ)| ≤ ‖H‖·‖ρ − σ‖₁`.
- On the upper side the natural certificate is the ensemble file itself. It should carry every
  atom, so that the reported `mean_trace_distance_upper` is a property of the file.

## Checked (round 2)

All scripts and outputs are in `scratch/review-al-fast/`. They are independent of the solver: only
the CLI is called, apart from the cross-check imports of `src/al-lower` in `compare_al_lower.py`
and `d20_headline.py`.

- **Build and tests.** The build is up to date. `bin/light -- env PYTHONDONTWRITEBYTECODE=1
  .venv/bin/pytest -p no:cacheprovider test/al-fast`: **63 passed in 50 s**.
- **Code read.**
  - `state.rs`: the tolerances, the `10⁻¹⁵` floor, the charged distances, compression and both
    allowances.
  - `lib.rs`: the directions of `L` and `U`, the general and rank-1 paths, and the ensemble
    writer.
  - `lower.rs`: partial transpose and realignment with spectral error, `ppt_log` with margins,
    the aligned bounds, the template upper bound, and `only_chart`.
  - All are compared with `nodes/al-lower.md`, Statements 2, 3, 7 and 13, and the
    one-error-charge lemma.
- **Preprocessing.**
  - `hunt_preproc_r2.py` → `.json` / `.log` (157 inputs).
  - `recon_gap.py` → `.json` / `.log` (identifies the writer's cut; dense `d = 20` reconstruction
    `7.8·10⁻¹⁵` against a reported `1.9·10⁻¹⁴`).
- **Refusals.** `refusal_attack.py` → `.json` (32 attacks).
- **Lower bounds.** `hunt_lower_r2.py` → `.json` / `.log`: 284 states with exact values, 0
  violations. The rotated `d = 20` states ran at `tol 10⁻³`, which does not affect the lower
  bounds.
- **Comparison with `al-lower`.** `compare_al_lower.py` → `.json` / `.log` (39 states).
- **Headline.** `d20_headline.py` → `.json` / `.log`.
- **Node numbers.**
  - Five ladder rows and two smoothed rows against `runs/al-fast/*.json`.
  - `coder20_u_curve.json` (`m_curve`, `search_estimate`, `independent_ensemble_check`) against
    the node's table.
  - The Tiles realignment `L = 0.0117` against `smoothed/ppt-tiles-upb-3x3.json`.

---

# Review of al-fast — round 3
Reviewer: Claude Opus 5.5 (Reviewer E)
Verdict: ACCEPT

Both round-2 majors are fixed (commit 38ced17). No blocker or major issue remains.

## Blockers

None.

## Major issues

None.

1. **The ensemble writer: fixed.**
   - **The code.** `lib.rs:868–875` now writes every atom with `p > 0`, and `1e-12` only counts
     active atoms. The source diff against round 2 is these four lines. No run file changed, and
     `U`, `L` and `active_atoms` are computed as before.
   - **Tests.** `bin/light … pytest test/al-fast`: 63 passed (70 s).
   - **My check** (`scratch/review-al-fast/r3_writer.py`, `.json`). I used instances where atoms
     below `10⁻¹²` actually occur:

     | Instance | Atoms written below `10⁻¹²` | Least weight |
     |---|---:|---:|
     | Isotropic `d = 10`, `μ = 5·10⁻¹³`, dense input | 4 | `4.8·10⁻¹³` |
     | Same state, eigenvalue input | 4 | `4.8·10⁻¹³` |
     | Random pure state plus `10⁻¹⁰` of a full-rank admixture, `d = 5` | 4 | `2.7·10⁻¹³` |

   - **Results in those three cases.**
     - Weight sums are within `4·10⁻¹⁵` of 1.
     - The saved mean is within `5·10⁻¹⁵` of the input in trace norm. In round 2 the gap was the
       dropped weight.
     - The recomputed cost equals `U − continuity_allowance_upper` to `10⁻¹⁵`.

     An adaptive run (`d = 6`, 576 rows) and the `μ = 9·10⁻¹³` cases behave the same, with no
     atoms below the threshold.
   - **The headline file.** The 320 MB `d = 20` file predates the fix. The node should say so
     where it cites the file: one sentence in the bullet "Independent NumPy verification of the
     saved 10457-atom ensemble …" (section "Adaptive atom growth", "Where `U` settles"). Suggested
     wording: "written by the binary before the writer fix, it omits atoms of total weight
     `4.70·10⁻¹⁰`; the remainder is positive semidefinite, so the file alone certifies
     `U ≤ 0.5566509475`". Without it, a reader would take the "weight-sum error `4.70e-10`" for
     rounding. This is a minor issue: the quoted `0.55665095` is unaffected.

2. **Terms: fixed.** "Terms used below" (`nodes/al-fast.md:28`) covers every notion I listed:
   `ρ^Γ`, realignment, trace norm, `G_s`, polar factor, finite 2-design, Carathéodory, and the
   divided-difference derivative. The definitions are right:
   - **Partial transpose.** `⟨ij|ρ^Γ|kl⟩ = ⟨il|ρ|kj⟩` is the transpose on the second factor.
   - **Realignment.** `⟨ij|R(ρ)|kl⟩ = ⟨ik|ρ|jl⟩` is the standard map.
   - **`G_s`.** It is zero for `F ≤ 1/s`, then convex and increasing.
   - **Polar factor.** `(MM†)^{−1/2}M` is the nearest matrix with orthonormal rows.
   - **2-design.** It is the second-moment condition.
   - **Carathéodory.** It gives `n + 1` points. The real dimension of trace-one Hermitian `r×r`
     matrices is `r² − 1`, hence `r²` atoms.
   - **The logarithm's derivative.** It is the Daleckii–Krein divided difference, with `1/x_i` on
     the diagonal.

   Nit: the node writes `𝓡(ρ)` in Section 5 and `R(ρ)` in the glossary.

## Minor issues and nits

3. **The round-2 minors.** None should hold up acceptance of the node as a record of what the code
   does today. Fix them in the next revision:
   - **The two family builders** (`embedded-2x2`, `full-local-rank-logical-qubit`). They accept
     non-states, but they are fixture generators; every run file uses them with valid matrices.
     It is an input-check gap, not a wrong result.
   - **"Geometric decay".** It is wrong as a description, but the table beside it shows the actual
     drops. Replace the phrase with the measured ratios.
   - **The iteration caps.** Disclose them in the same sentence. This is a disclosure fix, not a
     correctness one.

## The two standards

**Elementary.** Met, given the glossary.

**From the Book.** Unchanged from round 2.

## Checked (round 3)

- `git show 38ced17`.
- The binary was rebuilt after `lib.rs` (12:50 against 12:48).
- 63 tests pass.
- `r3_writer.py` → `r3_writer.json` (6 instances, 2 threads, `bin/light`).
- The glossary was checked against the standard definitions and against al-lower, Statements 2
  and 13.
