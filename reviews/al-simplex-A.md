# Review of al-simplex (Reviewer A: the solver's foundations) — round 1
Reviewer: Claude Opus 5.5
Verdict: FIX NEEDED

Scope: Statements 1, 2, 12–16, the Part two pseudocode, the section "What was built and how it was
checked", the reference solver and `verify.py`, and the formula values in
`runs/al-simplex/large.json`. Statements 3–11, "On the circle" and "On the sphere" are Reviewer B's.

## For the coder, now

**No statement in my part is false, and no proof in it is broken.** Each claim I tested held: the
contact equations, the gradient of formation at Schmidt-rank loss, the isometry multiplier, the
alternating pricing, the three entropy minorants, and every formula value in the large ladder (all
36 cases, reproduced by my own code). Three practical warnings matter for a fast Part-two solver:

1. **The field read off an isometry is useful only at exact stationarity, and its error grows like
   `1/λ_min(ρ)`.** For any isometry `U`, stationary or not, `W = D⁻¹ M D⁻¹` satisfies
   `tr(Wρ) = tr M = Σ_i p_i S(z_i) = U_cost` exactly: it always prices the current preparation at
   its own cost. So the lower endpoint it gives is `U_cost + e(W)`, and the whole gap is `−e(W)`.
   Equivalently, `W = (Σ_i Π_V (K_i ⊗ I)|a_i⟩⟨a_i|) ρ⁻¹` on `V` (checked to 1e-15). Near the
   optimum, `‖W − W*‖ ≤ ‖M − M*‖ / λ_min`. On `2x4-full-rank-perturbation` (`λ_min = 1.7e-6`), my
   Riemannian descent reached cost 0.99865, inside the certified interval [0.99778, 0.99937].
   With a stationarity residual of about 1e-4, though, the extracted `W` had a numerical
   `e(W) ≈ −1.1`: a lower bound near −0.1 bits. The descent is also slow there, because the cost
   sees the whitened directions only through `√λ_k`. At low rank the same code gives
   `e(W) ≈ 0` (within 1e-8) and a closed gap. **Do not expect the "free" field to certify
   anything at full rank with a small `λ_min`. Budget the global pricing of `W`, or regularise
   `W` before pricing it.**
2. **The reference solver has never certified a formation instance by its own global pricing.**
   All six "hard" formation records were closed by the analytic minorants of Statement 15 (purity
   twice, Bell tangent, fidelity, conditional entropy twice). So was the exchange run, after 23
   columns. The generic route, the chart cover of Statement 5 with the modulus of Statement 2,
   appears only in a replay test with `L = −7`. With the shortcuts disabled
   (`"shortcuts": []`), `roof` did not finish in 500 s on the rank-two two-qubit state
   ½P(2,0,0,1) + ½P(1,0,0,2) at tolerance 1/4. That is the first price call, which covers
   charts at `m` up to 128 per axis with exact entropy enclosures.
3. **The isotropic and Werner targets are correct values, but the node gives no finite
   preparation that attains them**, except in the trivial cases: Werner `w = −1` (antisymmetric
   pairs `(|ij⟩−|ji⟩)/√2`, cost 1), and `F = 1`. The lower side is easy: a subgradient field of the
   scalar formula, Statement 16 step 1. The upper side at `d = 20, 50, 100` needs a finite twirl
   in composite dimension, and the node does not construct one. A solver scored on these rows
   should report its own preparation's cost as `U`.

## Blockers

None in my part.

## Major issues

**M1. The Part-two field (Statement 12 and pseudocode step 2) lacks the statement its design
depends on.** *Where:* Statement 12; Part two, steps 2–3; "Is this the natural form?". *What:*
Statement 12 is correct, but only at exact stationarity. The algorithm works with approximate
stationarity. The node never states:

- (a) the identity `tr(Wρ) = U_cost`, valid for every isometry, so that the certified gap of the
  extracted field is exactly `−e(W)`;
- (b) the sensitivity `‖W − W*‖_op ≤ ‖M − M*‖_op / λ_min`.

Without them a reader takes "a first-order method on `U` hands back the witness for free" at face
value. My full-rank run above shows how far off that can be. *Fix:* add (a) and (b) to
Statement 12, as two lines (proof of (a): `tr M = Σ⟨u_i,h_i⟩ = Σ⟨a_i,(K_i⊗I)a_i⟩`). In step 2,
say that the extracted field is a proposal whose value is `U_cost + e(W)`. State the basis-free
form `W ρ = Σ_i p_i Π_V (K_i⊗I) P_i` (see "From the Book").

**M2. Statement 14, QED step: "An exact symmetry reduction reaches `(d,r)=(100,10000)` for
full-rank inputs in the ladder" is stronger than what the node supports.** Under the node's own
rule (Statement 16, QED: "a measured small gap requires a preparation and lower certificate"), a
certified interval needs a finite preparation. None is constructed for isotropic or Werner states
at composite `d`. What is true:

- The lower endpoint at `(100, 10⁴)` follows from a subgradient field of the input formula.
- The value itself is an input theorem (Terhal–Vollbrecht, Theorem 1 with Lemmas 1–2;
  Wang et al., Eq. (D21); Vollbrecht–Werner, Eq. (56)).

*Fix:* replace the sentence with that. Say also that an algorithmic upper endpoint at
`(100, 10⁴)` needs either an explicit finite twirl (not given) or the symmetry-reduction theorem
taken as an input, which is not the certificate format of step 5.

**M3. "What was built" overstates the reference solver's own certification of formation.** The
table and the sentence "formation.py implements Statements 2, 5 and 15" suggest that threshold
exchange with global pricing certified these intervals. In fact every recorded formation lower
endpoint comes from a closed-form minorant of Statement 15. The generic chart cover is
impractically slow even at `r = 2` and tolerance 1/4 (see "For the coder", item 2). The solver
also uses the modulus `6s` (`formation.py`, `lip = 6*min(a,b)+spread`), where Statement 2 and
`verify.py` use `3√(2s)`. That doubles the grid side the solver needs. *Fix:*

- Add a column "lower certificate" (purity / Bell tangent / fidelity / conditional / chart cover)
  to the table.
- Say plainly that the global ray cover for entropy is implemented and replay-tested but has not
  closed a recorded instance.
- Optionally, use `3√(2s)` in the solver.

**M4. Elementary standard: notions used without being defined on the spot.** These are the
*twirl* (Statements 14, 16), the *subgradient* (Statement 16), the *polar factor*, *retraction*
and *projected (Riemannian) gradient* (Part two, step 2; Statement 14), the *Lagrange multiplier
of a matrix constraint* (Statement 12), `D_2(s‖σ)` (Statement 13), the *basic feasible optimum*
(algorithm, step 2), and the *Bernstein coefficients* ("What was built"). *Fix:* one defining
line each, with the qubit or rebit example where one helps. For instance, the twirl of a ray is
the average of its images under `U⊗Ū`; it keeps the fidelity with `Φ`, and for two qubits it
maps the ray to the isotropic state with that fidelity.

## Minor issues and nits

1. Statement 1, step 2, proves again that the optimal normalised field is unique for a
   differentiable cost. That is `rf-duality`, Statement 4; cite it.
2. Statement 2 says "the first derivative of `g_W` vanishes" without naming `W`. Write "for an
   optimal field `W`" (the contact property comes from Statement 1).
3. Statement 14 uses `rf-continuity`, Statements 1–2, which is missing from the `depends` header.
   The constant `log₂d + 3√(2d)` is right: `K_f = osc f + Lip f`, with `osc = log₂ d` and the
   `Lip` of Statement 2. The node's `d(P,Q)` is the dictionary's `dist(P,Q)` (dictionary table of
   clashes), so use `dist`.
4. Letters with several meanings in one node:
   - `d` is the distance and the local dimension.
   - `D` is `r²−1` (Statement 4), the difference field (Statement 1), `diag √λ` (Part two), and
     `D_N`.
   - `T` is `V₀D`, the twirl `𝒯`, and `T_N`.

   Rename within the node.
5. Statement 12: "every preparation with `m` labelled rows" assumes `m ≥ r`; say so.
6. Statement 14, step 1: with the fallback's `m = r²` rows, "field accumulation and polar
   retraction `O(mr² + r³)`" is `O(r⁴)` time per sweep (with `O(r³)` storage). The claim "no
   fourth-power array" is still true; state the time.
7. Statement 16, step 1: the isotropic value rests on Terhal–Vollbrecht, Lemma 2, whose `d = 3`
   base case is settled by comparing the three functions of their Fig. 1. Say so when calling it
   an input theorem. My numerical minimisation reproduces Lemma 2 at `d = 20` and `d = 50` (below).
8. Statement 16: the subgradient fields exist only at interior parameters. At Werner `w = −1` the
   slope is infinite, and the value 1 there needs no field. The node's "at an interior parameter"
   covers this; a short example would help.
9. Statement 13, QED: the Bell-tie example is a good one. Add that a floored `σ` must still be
   compared by its *true* price (as written), and that an eigenvector restricted to
   `supp σ ⊗ B` is needed when `σ` is singular.
10. The Part-two insertion step (multiply every old atom by `(ρ − tP_z)^{1/2} ρ^{-1/2}`) moves
    every optimised atom. That is correct, but in practice it undoes the descent. Say that
    inserting into a zero row and re-descending is the cheap alternative, when a zero row is free.

## The two standards

**Elementary.** See M4. Otherwise Statements 1, 2, 12, 13 and 15 use only linear algebra, the
singular value decomposition, Jensen's inequality and monotonicity of relative entropy (cited,
Ruskai, Theorem 6, Eq. (32); checked locally). Statement 2's polynomial-approximation argument for
`d tr φ(M) = tr φ'(M) dM` is self-contained.

**From the Book.**

- **Statement 12 has a one-line natural form.** The contact equation of Statement 2 in gauge
  zero, `W z_i = Π_V (K_i ⊗ I) z_i`, multiplied by `p_i z_i†` and summed, gives
  `W ρ = Σ_i p_i Π_V (K_i⊗I) P_i`, so `W = (Σ_i p_i Π_V (K_i⊗I) P_i) ρ⁻¹`. This needs no
  isometry, no row convention and no transpose. Its trace gives `tr(Wρ) = U_cost`, and the
  `ρ⁻¹` shows the sensitivity of M1. The isometry multiplier `M = D W D` is this same equation in
  the whitened frame. I would lead with that statement and put the Stiefel bookkeeping in a
  remark.
- **Statement 13 is natural as stated**: the cross-entropy duality `S(s) = min_σ −tr s log σ`.
- **Statement 14 is a cost table, not a statement.** Present it as a remark, with the fallback's
  termination claim as the only statement.
- **Statement 15** would read better as three numbered lemmas, each a lower field with its
  one-line proof. The prose now interleaves the interval-arithmetic recipe with the mathematics.

## Checked (what I verified and how)

My scripts are in `scratch/review-al-simplex-A/`. Each was run with
`bin/light -- .venv/bin/python <script>` from the repository root. None imports solver code,
except `chart.py` and `chart_trace.py`, which exercise the solver on purpose.

- **Isotropic and Werner values** (`check_large.py`): 27 rows. I re-evaluated Terhal–Vollbrecht
  Eq. (24) = Wang et al. (D21), and Vollbrecht–Werner Eq. (56), in mpmath at 40 digits. Worst
  difference from the stored decimals: 4.7e-20. Independently of the tangent-point formula, I
  computed the lower convex envelope of `R(F)` (0 for `F ≤ 1/d`, `ε(F,d)` above) on a 4·10⁵-point
  grid. It agrees with the stored values to 3e-15. Ranks agree with projector multiplicities
  (`d²`, 1 at `F = 1`, `d(d−1)/2` at `w = −1`). I read the sources locally: Terhal–Vollbrecht,
  Theorem 1, Lemmas 1–2 and Eq. (24) (stated there as a conjecture for `d > 3`); Wang et al.,
  Appendix D, (D1)–(D21); Vollbrecht–Werner, Eq. (56) and the summary below it. The node's
  citations match.
- **Terhal–Vollbrecht Lemma 2 at the ladder's dimensions** (`statements.py`): SLSQP minimisation
  of `H(μ)` subject to `Σ√μ_i = √(dF)`, 40 random starts. It agrees with `ε(F,d)` to within 2e-8
  at `d = 20, 50` and four values of `F` (the differences are at the solver's constraint
  tolerance).
- **The other large families** (`check_other_families.py`): embedded `2×2` (concurrence by spin
  flip), full-local-rank logical qubit (`+ log₂(d/2)`), planted flags (`Σ p_i log₂ s_i`, block
  sizes summing to `d`). All 9 rows agree to 1e-15; ranks are correct. I also checked by hand the
  planted-field proof of Statement 16, step 2, and the additivity argument for the full-local-rank
  pair.
- **Statement 2** (`statements.py`):
  - The tangent derivative `2 Re⟨u,(K_A⊗I)z⟩` matches central finite differences to 9e-7 on 300
    rays, including exact product rays and rays with a Schmidt value 1e-7.
  - The modulus `3√(2s)·dist` was never exceeded: the worst ratio over 20,000 pairs was 0.28.
  - By hand: `|φ'| ≤ 2/ln 2` with the other extremum `4e^{−3/2}/ln 2`; the phase alignment
    `‖z−w‖ ≤ √2 dist`; the polynomial equation `(kH_z − W)z = [(k−1)f + e]z`, and its example
    `W = 2tZ − t²I`.
- **Statement 12:**
  - By hand: the row and transpose conventions, `M = Σ h_i u_i†`, `W = D⁻¹MD⁻¹`, `M^T` as the
    multiplier of `U†U = I`, the least-squares remark, the insertion bound, and the Bell
    counterexample (`W = I`, product ray priced at −1).
  - Numerically (`isometry.py`, `basisfree.py`): I wrote my own Riemannian descent on isometries.
    For Wootters ranks 2–4, the 2x4 flags case and both leaky cases, the extracted field is
    Hermitian to 1e-8, prices the preparation exactly, and has a global numerical price
    `|e(W)| ≤ 1e-8`, so the dual meets the primal.
  - The basis-free identity holds to 1e-15 on random non-stationary isometries.
  - At full rank the field is far off: M1 and `fullrank.py`.
- **Statement 13:** I checked the cross-entropy argument by hand. In `isometry.py` the alternation
  never increased the true price: largest observed increase 1.4e-14 over all starts.
- **Statement 14:** By hand: the polar-factor density argument, the convexity bound
  `Σ‖a_i‖² ≤ 1` along segments, the `4√d` Lipschitz constant (numerically the worst ratio is 0.51
  of the bound), the field and net error terms, and the continuity constant from `rf-continuity`.
- **Statement 15:**
  - By hand: the purity, Frobenius-versus-trace-norm and `ln 2 ≥ 1/2` chain; the Schmidt-two
    tangent with its interval version; the swap Gram test; the conditional field from Ruskai,
    Theorem 6.
  - Numerically (`statements.py`): the fidelity field held on 16,000 rays (`2x2, 2x4, 3x3, 3x5`,
    half of them near `Φ`); minimum slack 1.8e-6 ≥ 0.
  - The Bell tangent at `c ∈ {0.1, 0.5, 0.9, 0.99}` held on `2x2` and `2x4`.
  - The conditional field held on 9,000 rays in random supports; minimum slack −1.8e-15, which
    is rounding.
- **Reference and verifier:**
  - `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider
    test/al-simplex`: 49 passed in 15.5 s.
  - `verify.py` imports only `itertools`, `functools`, `math` and `sympy`.
  - I read `verify.py` in full. These checks are sound and match the statements: the exact
    mean/upper-cost checks; the chart radius `√(2(r−1)·max/min)/m` (Statement 5); the spread bound
    `2Σ|co|/min norm`; the modulus `3√(2s)`; the Bernstein/homogenisation test on hemisphere
    charts; the entropy enclosure (`−λ log λ` between `−x log y` and `−y log x`, and `≤ 2√y` near
    0); the Bell tangent with `F'(c) = t log₂(1/t²)/(1−t²)` and the inequality
    `F(C) ≥ F(c) − uc + lC`; the fidelity, purity and conditional checks.
  - `reference.py` emits `status="certified"` only after `verify` succeeds. Its precision retry
    widens `[L, U]` by `ε/8` on each side after solving at `ε/2`, which keeps the width at most
    `3ε/4`, and lowers analytic `α` by `ε/32` (the safe direction).
  - The table's six intervals match `reference.json`, rounded outward. "4–46 added columns,
    median 17.5, 0.05–1.56 s" and "23 columns" match the records.
- **Reference intervals against my numerics:** on all nine formation cases I tried, my best
  numerical preparation cost lies inside the certified interval and never below `L`. For example,
  `3x3-full-rank`: 1.58276 in [1.57374, 1.58427]; `qutrit-perturbed`: 0.99935 in
  [0.99438, 1.00285].
- **Not checked by me:** Statements 3–11, "On the circle" and "On the sphere" (Reviewer B); the
  prior-work section's reading of Carrijo et al., Audenaert–Verstraete–De Moor and the
  sliding/exchange papers; `bloch.py` and `exchange.py` line by line (the independent verifier
  re-checks their output, so a bug there cannot produce a false certificate unless `verify.py` is
  wrong); whether the Bloch certificates' `max_depth` values are tight.

---

# Round 2
Reviewer: Claude Opus 5.5
Verdict: ACCEPT

I checked only what the advisor asked. Are M1–M4 repaired? Did the revision
(`git diff ef81c7d -- nodes/al-simplex.md`) add anything false to Statements 1, 2 and 12–16? Do
the tests still pass? I read the author's response, `reviews/al-simplex-A-response.md`.

## The majors

- **M1, repaired.** Statement 12 now states, for every isometry, `M = Herm Σ h_i u_i†`, and
  `tr(Wρ) = tr M = U_cost`. It says the dual value is exactly `U_cost + e(W)` and gives the
  sensitivity `‖W − W*‖_op ≤ ‖M − M*‖_op/λ`. It also gives the physical form `W = Herm(S ρ⁻¹)`,
  with `S = Σ_i p_i Π_V(K_i⊗I)P_i`, which reduces to `W = S ρ⁻¹` at stationarity. My round-1
  form `W = Γρ⁻¹` was for the unsymmetrised multiplier. The author's `Herm` is the right
  statement for the Hermitian `M` the node uses. I checked this (`round2_herm.py`) at random,
  non-stationary isometries (2x2, 2x3, 3x3):
  - `W = Herm(Sρ⁻¹)` to 8e-15;
  - `Sρ⁻¹` itself is off by about 1, so the `Herm` is needed;
  - `tr(Wρ) = U_cost` to 4e-16.

  The derivation "raw multiplier `= D(V₀†SV₀)D⁻¹`" is correct by hand. Part two's opening now
  says that a fit gives only a *proposed* field with dual value `U_cost + e(W)`. The full-rank
  example is labelled a search estimate, not a lower endpoint.
- **M2, repaired.** Statement 14 no longer says that symmetry reduction "reaches" `(100, 10⁴)`.
  It now says that the scalar formulas give reference values and lower bounds there. It says the
  node supplies no finite isotropic or Werner preparation at `d = 20, 50, 100`, and that a
  certified upper endpoint needs a preparation with checked mean and cost.
- **M3, repaired.** A paragraph before the table says that every recorded formation lower
  endpoint used nonnegativity or a Statement 15 minorant. It says the general entropy cover has
  closed no recorded instance, and reports the 500-second observation. The table has a "Lower
  certificate" column: purity ×2, Bell tangent, fidelity, conditional entropy ×2. That matches
  `reference.json`. The solver keeps its modulus `6s`, which is valid but loose. I had suggested
  that change as optional.
- **M4, repaired.** Each of these now has a defining line:
  - twirl (Statement 14, before its first use in Statement 16's field argument);
  - subgradient (Statement 16);
  - polar factor, tangent-space projection and retraction (Part two, opening);
  - matrix Lagrange multiplier (Statement 12);
  - `D₂` (Statement 13);
  - basic feasible optimum (algorithm, step 2);
  - Bernstein coefficients ("What was built").

Round-1 minors 1, 2, 3 (the missing `rf-continuity` in `depends`), 5 and 6 were also fixed. I
withdraw minor 10. The author is right that a zero row cannot gain weight while every other row
stays fixed, since the total trace is already one.

## Did the revision introduce anything false in Statements 1, 2, 12–16?

No. The changed text in my part is listed below, and each change is correct.

- Statement 1: the citation of `rf-duality`, Statement 4, and the definition of a basic optimum.
- Statement 2: "for an optimal field `W` and an optimal preparation".
- Statement 12: `m ≥ r`, the multiplier sentence and the self-pricing paragraph.
- Statement 13: the definition of `D₂`.
- Statement 14: the `O(r⁴)` time at `m = r²`, and the rewritten QED paragraph.
- Statement 16: the definition of a subgradient.

The changes in Statements 3, 4, 6, 8, 9 and 10 and "On the circle" belong to Reviewer B. I did
not judge them.

## Tests

`bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-simplex`:
**49 passed** (37 s on the shared machine). `src/`, `test/` and `runs/` of the node are unchanged
since round 1.

## Remaining minors (fixed without another review)

1. Statement 12 and "What was built" quote numbers from this review: `λ ≃ 1.7·10⁻⁶`, cost
   0.99865, price −1.1, 500 s. CLAUDE.md rule 6 says numbers come from `runs/`. Either cite the
   scripts (`scratch/review-al-simplex-A/fullrank.py`, `chart.py`) as their source and call the
   values "numerical, reviewer's run", or rerun them into `runs/al-simplex/`.
2. Letters with several meanings, kept by the author's choice:
   - `d`: distance and local dimension;
   - `D`: `r²−1`, difference field, `diag √λ`;
   - `T`: `V₀D`, twirl.

   At least use the dictionary's `dist(P,Q)` for the distance.
3. Statement 16 still does not say that Terhal–Vollbrecht settle Lemma 2's `d = 3` base case by
   comparing the three functions of their Fig. 1. One clause, when calling the formula an input
   theorem, would do.
