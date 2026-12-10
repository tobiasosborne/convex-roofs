# Review of al-copies (Reviewer G: Statements 6–10, noisy pure states, copy budget) — round 1
Reviewer: Claude Opus 5.5
Verdict: FIX NEEDED

Scope: Statements 6–10. The sections "Beyond formation", "Dominant support and full-rank noise",
"Full-rank noisy pure draws", "A local finite-copy bound from transverse matrix elements" with its
copy budget, "Retune a quadratic after the spectral check", "Two local penalties can also be
priced" and "Reproduction and numerical contract". The code for these: `noise.py`,
`noise_upper.py`, `local_noise.py`, `noise_fit.py`, `mixed_upper.py`, `copy_budget.py`,
`general_costs.py`, `ppt.py`, `purity.py`. The records under `runs/al-copies/` that they write.
Statements 1–5 and the random-rank frontier are Reviewer F's.

**Summary.** I found no false statement, no broken proof and no interval that misses a known value.
The one change that has to be made is about labels.

- **The headline.** The noisy-pure intervals at d = 20 are 1%: [3.48578, 3.49240], 5%: [3.32099,
  3.34428] and 20%: [2.73984, 2.78884]. They hold up at both ends under my own code.
  - *Lower end.* Many-start search for a pure ray that beats the subtracted constant found none,
    either at d = 3–6 over full pure states or at d = 20. My own 40-digit Schmidt amplitudes give
    lower endpoints slightly *above* the stored ones.
  - *Upper end.* I rebuilt the twirled preparation entry by entry. Its mean matches the input to
    2.4·10⁻¹⁶ in trace norm, and its cost comes out just below the stored one.
  - *Rerun.* The node's own four stages, rerun into a scratch folder, reproduce every stored
    endpoint with zero difference.
- **Inputs with known answers.** I ran the node's pipeline on 75 of them, with no miss:
  - maximally entangled ψ (isotropic states) at d = 3, 5, 10, 20, on the linear branch, the curved
    branch and the separable range;
  - random two-qubit ψ against Wootters.
- **The copy budget.** I recomputed 19, 84, 813 and 21, 100, 991 exactly, with my own
  construction.
- **Statements 6, 8 and 10.** They pass every numerical test I could build in full tensor space.
- **Statement 7.** The Tsallis-2 upper end is the cost of a real preparation. The lower end sits
  below the best value its field can give.

**What has to change.**

- **Labels (M1).** The noisy table calls its column "Proved lower", and the node's first heading
  says "Certified intervals". These are binary64-validated numbers. The house rule reserves
  "certified" for exact arithmetic plus an independent checker. The numbers are not in doubt; the
  label is.
- **A free improvement (minor 1).** The local-penalty ceiling behind the 20% lower end is loose
  by about 0.005–0.0066 bit, and a finer grid recovers most of that.
- Everything else is a minor point of exposition.

---

## Blockers

None.

## Major

**M1. "Proved" and "certified" are used for numbers that are validated in binary64.**

*Where:*
- line 253, the column header "Proved lower";
- line 12, the section title "Certified intervals at local dimension 20" (Reviewer F's part, but
  it heads the whole node);
- line 28, "the certified maximum Schmidt probability";
- line 30, "certified upper bounds on remaining copy-and-arithmetic loss";
- line 259, "certify the same conjugate";
- line 338, "certified improvements on elevation".

*What:* CLAUDE.md rule 6 calls a number certified only when exact arithmetic proves the inequality
and a checker that shares no code with the solver confirms it. Every number here comes from
binary64 replay code that the search also uses. Examples are the guard constants in
`noise.py:59`, `local_noise.py:44` and the `spectral_floor` replay. Each is enclosed under the
repository's rounding model. My recomputations (below) agree with them to 10⁻⁹ or better. This is
the same point as M2 of my al-lower round 1, and al-lower fixed it there.

*Fix:*
- Write "validated lower" in the table header.
- Write "validated intervals" in the title, "validated maximum", "validated upper bounds" and
  "validate the same conjugate".
- Write "validated improvements" at line 338.
- Keep "proved" for statements, not for numbers.

## Minor

1. **The local-penalty ceiling leaves about 0.005 bit on the table at 20%.**
   - For the winning field (`noise-fit.json`, index 1), the stored ceiling is 0.014612 (grid
     181 × 160). My many-start search over labelled Schmidt probabilities reaches 0.008028, so the
     enclosure has slack ≤ 0.0066.
   - Refining the node's own `ceiling` grid gives:

     | Grid | Ceiling | Seconds |
     |---|---:|---:|
     | 361 × 320 | 0.010940 | 20 |
     | 181 × 640 | 0.009709 | 71 |

   - Most of the slack is in the exceptional-coordinate intervals (`nt`). The square-root tangent
     on the first uniform interval near zero is crude.
   - Because the constant enters the endpoint with coefficient one, the 20% lower end rises from
     2.73984 to about 2.7447 with no new idea. The 5% end rises by the same amount. Suggestion: use
     geometric interval edges near zero for the exceptional coordinate, or simply a larger `nt`.
   - The plain (no-penalty) conjugate is already tight: 0.825204 stored against 0.825000 attained.
     The maximum is attained exactly at the target spectrum, as step 3 of the proof predicts.

2. **The rounding allowance in the two conjugate enclosures is not derived anywhere in the text.**
   - In the code, `guard=(5e-10+gamma(16d+64))(1+d)(1+upper²+max|μ|…)` (`noise.py:59`,
     `local_noise.py:44`) is the only allowance for the scalar arithmetic. It comes with the
     margins 1e-13, 1e-12, 2e-12, the 5e-12 slope inflation and the clip `s ≥ 1e-20`.
   - The design is sound: the log terms cancel in F(a) − aF′(a), and only an upper slope is
     needed.
   - The guard is about 10⁻⁷, against true errors near 10⁻¹³. Still, "Reproduction and numerical
     contract" claims enclosures under the stated model, so add three sentences:
     - which quantities are rounded;
     - why `log2_enclosed`'s 10⁻¹²(1+|x|) error is covered by the slope inflation;
     - why the guard dominates the remaining sums.

3. **Write out the lower endpoint for the penalised field.**
   - The section "Two local penalties" proves the conjugate but never states the endpoint:
     tr Wρ_ε = (1−ε)[(b·s)² − Σ c_i s_i²] + ε[‖b‖²/d² − Σ c_i/d] − c_pen. That is the formula in
     `local_noise.py` and `noise_fit.py`.
   - Also say that C is diagonal in each party's own Schmidt basis of ψ.

4. **"Each archived preparation uses 2r columns" (line 213) does not match the records.** Every
   stored frame has 2r + 1 columns: `r5-law.npz` is 5 × 11, …, `r64-law.npz` is 64 × 129. Fix the
   sentence or the files.

5. **Say how big the prepared upper law is.**
   - The twirled preparation has 3^20 ≈ 3.5·10⁹ phase atoms, plus product atoms for the diagonal
     remainder.
   - The cost needs only one atom, because the phases are local unitaries. Say so in one sentence
     after the third-root paragraph (line 208), so that "Prepared upper" reads as an explicit
     finite law.

6. **Widths against rounded endpoints.** At 1%, the rounded endpoints differ by .00662, while the
   table says "width at most .00661". The unrounded width is 0.0066024, rounded up. Say once that
   widths are of the unrounded interval, rounded up.

7. **Statement 8 has no code and no run. Say so.**
   - Its linear-in-t extension needs a common transverse gradient (I − P)b_x = C₀x on all of P.
     This holds on a single ray but generically fails for rank ≥ 2; state that next to the
     hypothesis.
   - Also say that "W_P feasible on P" means y_{W_P}(x) ≤ f(x) for unit x ∈ P. The proof uses this
     together with f ≤ log₂ d.

8. **The tests check the noisy-pure pipeline only at d = 2.** Add an isotropic test at d = 3 or 5
   (maximally entangled ψ, two noise levels, one on each branch) that checks L ≤ G_d(F) ≤ U.
   `scratch/review-al-copies-G/ground_truth.py` does this in a few seconds per case.

9. **Undefined words in my part.**
   - *condensate* (lines 61, 130, 140, 148, 152, 166): say "a product ray z^{⊗N}" once.
   - *Takagi singular values / basis* (lines 152, 268): the singular values of a complex symmetric
     matrix, in a factorisation C = U diag(s) Uᵀ.
   - *order interval* (line 148).
   - *coisometry* (line 178): a matrix with orthonormal rows.
   - "Fourier coefficient extraction" (line 281) is the Cauchy estimate on a circle; name it.

10. **Line 28 wording.** "Its lower endpoint beats the retuned two-copy-polynomial bound of 2.28350
    using three copies" reads as if the cubic used two copies. Write instead: "beats 2.28350, the
    retuned degree-two bound at three copies".

11. **Statement 7, for the reader.**
    - The table and the remainder sign test are right; I checked each row.
    - It would help to state the measured relaxation loss of the Tsallis example. With the stored
      field, the best pure price my search finds gives at most 0.887596, so the six-copy relaxation
      loses ≤ 0.00098 of the 0.00422 width. The rest is field mismatch.

## The two standards

**Plain, self-contained language.**
- The noisy-pure section and Statement 9 read well. The idea comes across: replace the signal by
  one rank-one field, reduce every pure ray to its Schmidt list, and enclose that maximum with two
  scalar grids. The picture of the third-root twirl is clean.
- Statements 6 and 10 are dense and lean on undefined words (minor 9).
- Statement 10's proof compresses three ideas into one paragraph each: the maximal-overlap ray, the
  Cauchy estimate, and the contraction with √C(k,j). A sentence that says what v_j *is* would help:
  "the part of the ground vector with j particles outside u, seen from u".

**Measured, proved and cited kept apart.**
- Mostly yes. The exceptions are the labels of M1.
- Where the node says "numerical" or "measured" (the atom losses, the field mismatch, the stress
  test), it means it.
- The copy-budget comparison and the retuned purity bound are correctly framed as exact
  computation and as a consequence of an already-validated floor.

## Checked

All scripts are in `scratch/review-al-copies-G/`. They ran under `bin/light` with one BLAS thread,
and none wrote to `runs/`.

1. **Statement 9 reduction and enclosure, d = 3–6** (`beat_conjugate.py`, `.log`, `.json`).
   - Setup: 24 random fields. Twelve have no penalty, checked against `noise.conjugate` at its
     default grid. Twelve have two random local penalties, checked against
     `local_noise.ceiling(b,c)` at 49 × 36.
   - Search: I maximised |⟨ξ|z⟩|² − ⟨z|(C⊗I+I⊗C)/2|z⟩ − S over full complex d × d amplitudes, with
     my own analytic gradient (checked against finite differences to 5·10⁻¹⁰), 14–24 starts per
     field. I also maximised over labelled Schmidt probabilities.
   - The full-state and Schmidt maxima agree to six decimals in all 24 cases, so the reduction
     holds, and with it the assignment argument for penalties.
   - No value exceeds the enclosed constant. Margins: 6·10⁻⁵ to 3.6·10⁻³ without penalties,
     2.7·10⁻³ to 7.4·10⁻² with them.
   - I also checked the proof line by line, and it is right:
     - the concavity threshold h_i = (u b_i ln 2/2)²;
     - at most one convex coordinate, and the one with largest q_i 2^{−c_i};
     - the tangent bound F(a) − aF′(a) + h(F′(a) − λ)₊ on [0, h_i];
     - the affine exceptional bound, maximised at endpoints;
     - the u-grid spacing term h²/4, from concavity of −u²;
     - the lower mass 2^{c_i}/Σ2^{c_j}, against the code's 2^{−40}/d for |c| ≤ 20.

2. **The d = 20 headline, lower end** (`check_d20_noise.py`, `.log`, `.json`).
   - Search: for each stored field, 160 starts over q and 6 over full 20 × 20 amplitudes. The
     fields are the three in `white-noise.json`, the two in `noise-fit.json` and the one in
     `local-noise.json`.

     | Field | Best found | Stored constant |
     |---|---:|---:|
     | plain | 0.825000 | 0.825204 |
     | noise-fit | 0.008028 | 0.014612 |
     | local-noise | ≈ 0 | 0.019142 |

   - Recomputed endpoints with 40-digit singular values of the fixture:

     | Noise | Mine | Stored |
     |---|---:|---:|
     | 1% | 3.4857891376 | 3.4857891366 |
     | 5% | 3.3209941306 | 3.3209941297 |
     | 20% | 2.7398448060 | 2.7398448053 |

     The stored values are lower by about 10⁻⁹, as the allowance for the Schmidt error should
     make them. The pure-signal entropy is 3.5294207461.

3. **The d = 20 headline, upper end** (same script).
   - A brute-force 81-atom third-root twirl at d = 4 matches the claimed mean (|s⟩⟨s| block plus
     |X_ij|² off the diagonal) to 5·10⁻¹⁵.
   - At d = 20 I rebuilt the twirl mean from the factorised phase average, entry by entry. Then I
     formed (1−ε−a)ψψ† + a·mean + the diagonal remainder.
   - For each noise level: the trace distance to (1−ε)ψψ† + εI/d² is ≤ 2.4·10⁻¹⁶, the remainder is
     ≥ 0, and the mass condition a ≤ ε/(d² max x²) holds.
   - The 40-digit atom cost is Φ = 2.4227324372, against a stored upper bound of 2.4227324405. My
     U values are 3.4923915714, 3.3442748728 and 2.7888372528, against stored 3.4923915744,
     3.3442748756 and 2.7888372552.
   - The mixture records `noise-mixture-{1,5,20}.npz` hold one profile with the same weight, as
     the node says.

4. **Reproduction** (`repro_noise.py`). I reran `noise.run`, the main block of `noise_upper`,
   `local_noise.run` and `noise_fit.main` with the output folder redirected. Every L, U, penalty
   and shift in `white-noise.json`, `local-noise.json` and `noise-fit.json` came back with maximum
   difference 0.0. The run took 158 s on the loaded machine.

5. **Known answers** (`ground_truth.py`, `ground_truth_curved.py`). I copied the node's pipeline
   (plain fields, local-penalty proposals, product and completed-diagonal uppers), keeping its own
   `conjugate`, `ceiling` and `proposals`, and replaced only the fixture. The truths are mine: the
   Terhal–Vollbrecht isotropic formula in mpmath, and my own Wootters code.

   | Inputs | Noise levels | Branches | Misses |
   |---|---|---|---:|
   | Isotropic, d = 3, 5, 10, 20 | 0.01 – 0.93 | linear, curved, separable | 0 / 33 |
   | Random two-qubit ψ, 6 draws | 0.01 – 0.8 | entangled and separable | 0 / 42 |

   At d = 20, ε = 0.01, the interval [4.272674, 4.274937] contains 4.274847.

6. **Copy budget** (`check_s10_budget.py`).
   - I built H_N = [(2J_x)² + a(2J_y)² − N(1+a)]/(N(N−1)) from spin matrices. A linear floating
     scan over every N up to 1000 (dense up to 120, parity-tridiagonal above; the two agree to
     2·10⁻¹⁶) gives first sufficient orders 19, 84, 813.
   - My own exact Fraction LDLᵀ of H_N + εI, written from the J₊² matrix elements, confirms each:
     positive semidefinite at that N and not at N − 1.
   - The planned orders 1 + ⌈(1−a)/ε⌉ are 21, 100, 991. The bound e_p − λ_N ≤ (1−a)/(N−1), the
     lower bound of Statement 2 and monotonicity in N all hold at every N scanned.
   - "Within 22%" is right: 991/813 = 1.219.
   - I checked the pair-coupling inequality |t_X² + a t_Y²| ≤ (1−a) + h(u) by hand.

7. **Statement 10** (same script). I took random Hermitian 2- and 3-body qubit costs: 8 draws,
   N up to 20, 48 cases in all. I computed λ_N exactly through the Dicke split, and e_p by grid plus
   polishing. Then I took the maximum of D(u) − h(u) on a Bloch grid, using b_{N,2} = 1/(N−1), the
   Cauchy-estimate b_{N,j} for j ≥ 3, and √C(k,j). The inequality e_p − λ_N ≤ max(D − h) holds in
   all 48, with ratios of left to right side 0.02–0.57.

8. **Statement 6** (`check_s6_s8.py`). This was done in full tensor space with my own
   symmetrisers.
   - 12 random correction bands (r = 2, 3; k = 2, 4) satisfy max over condensates of
     ⟨z^{⊗k}|Q|z^{⊗k}⟩ ≤ λ_max(Q^Γ) ≤ `ppt.upper_map`. That checks the split weights of
     `cuts.split` as well.
   - The B matrix built from the statement's index formula equals the node's `star_upper` matrix
     exactly (difference 0.0).
   - The star bound ‖Q_N‖ ≤ (‖Q‖ + (N−2)‖B‖)/(N−1) holds in 12 of 12 cases (N = 3, 4, 5).
   - The Takagi single-pair bound holds in 30 of 30 cases (r = 2, 3; N = 2–6).
   - I checked the vectorisation identity Q^Γ vec(Y) = vec(Σ C_j Yᵀ C̄_j) and the P − M sign
     argument by hand.

9. **Statement 8** (same script).
   - The amplitude supporting plane f(z) ≥ (2s−1)f(x) + 2√u Re⟨b_x,y⟩ − 4(1−s)/ln 2 was tested on
     9000 random and near-product centres at d = 2, 3, 4. The worst slack is +1.6·10⁻⁹, so the
     plane is tight but never violated.
   - The rank-one full-space field of the linear-in-t extension (W_P = f(x), M = log₂d + 4/ln 2 +
     2‖C₀‖) is feasible: the minimum of f − y_W over full pure states is ≥ −2.4·10⁻¹⁵ in all 10
     draws, attained at x.
   - On 400 random two-qubit states, both the projection bound (1−t)E_F(PρP/(1−t)) − C√t and the
     extended field's tr Wρ stay below Wootters.
   - I checked the proof's three inequalities (1−s)² ≤ u, 1−s ≤ u and (1−s)√u ≤ u.

10. **Statement 7 and the Tsallis-2 interval** (`check_s7.py`).
    - I rebuilt the stored rank-5 preparation from the fixture and my own polar of `r5-law.npz`.
      Its 11 columns reproduce ρ to 1.9·10⁻¹⁵ in trace norm. Their homogeneous T₂ cost is
      0.8908365935, against a stored U of 0.8908365938. The upper end is the cost of a real
      preparation.
    - With the stored field, tr Wρ = 0.8908365935. A 311-start search for min [T₂ − y_W] over the
      support gives −0.003241, so no valid price for this field can exceed 0.887596. The stored
      lower end 0.886621 sits below it.
    - A crude independent floor (Chen–Albeverio–Fei with Jensen) gives 0.105, consistent with the
      interval.
    - I checked the derivative-sign rows of the table (formation, Tsallis, Rényi on both sides of
      one, I-concurrence powers) and the beta-integral mean (r−1)/(k+r) by hand.
    - The homogeneous gradient bound of 8 used for the upper allowance is right: 2 + 4 + 2.

11. **Retuning.** I rederived the one-node interpolant (1 − ln t)/ln 2 − tr σ²/(t ln 2), the
    purity cap v = t(1 − ln t − l ln 2), the optimal t′ = v, and the transfer allowance
    (2.02|a| + 4·1.01³|b|)‖ΔV‖. The code adds the polynomial's own basis allowance to the reported
    entropy endpoint before solving for v. That is conservative and right. The rank-64 value
    1.35185 = −log₂ 0.391788 matches `retuned.json`.

12. **Numbers quoted in my sections.** The following all match their records, rounded the right
    way:
    - the product-only uppers 3.49363, 3.35046, 2.81358;
    - 2.66066 and 2.71062;
    - 94 profiles and one retained;
    - 3.52942;
    - al-lower's [0.03890592, 0.73443095].

13. **Tests.** `pytest test/al-copies`: 14 passed in 35 s.

## For the coder, now

1. Replace "Proved lower" by "Validated lower", and "Certified" by "Validated" in the first heading.
   Do the same in lines 28, 30, 259 and 338 (M1).
2. Raise `nt` for the local-penalty ceiling, or use geometric edges near zero, and reprice the
   noise-fit field. The 20% and 5% lower ends should each gain about 0.005 bit (minor 1).
3. Add three sentences on the conjugate's rounding allowance to "Reproduction and numerical
   contract" (minor 2).
4. Write the penalised endpoint formula and say C is diagonal in ψ's Schmidt bases (minor 3).
5. Fix "2r columns" (minor 4). Say the twirled law has 3^d equal-cost atoms (minor 5). Add the
   width-rounding sentence (minor 6).
6. Statement 8: say it is not used in a run, and that the transverse hypothesis is a rank-one tool
   in practice (minor 7).
7. Add an isotropic ground-truth test at d = 3 or 5 (minor 8).
8. Define condensate, Takagi, order interval and coisometry; name the Cauchy estimate; fix the
   wording at line 28 (minors 9–10).
