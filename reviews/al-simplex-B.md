# Review of al-simplex (part B: Statements 3–11, "On the circle", "On the sphere") — round 1
Reviewer: Claude Opus 5.5 (Reviewer B, "exchange and barriers")
Verdict: FIX NEEDED

## For the coder, now

No statement in Statements 3–11 was found false. The two claims the user cares most about
survive my own attempts to break them:

- **Statement 10 (short steps for −ln det at a fixed level) is correct, with the node's
  constants.** On the qubit with random quadratic costs I ran the inner pencil exactly as written
  (start at Newton decrement ≤ 1/4, one full Newton step, then t ← t(1 + 1/(8√D_N))): the
  decrement before each step stayed ≤ 0.243, the number of steps equalled the node's formula
  exactly (288, 398, 565 for N = 4, 8, 16), the objective error stayed below 5D_N/(4t), and
  v_N ≤ R ≤ v_N + Δ_N held. The outer pencil's centre density has mean ρ and cost
  tr Hρ + D_N τ to machine precision, and L ≤ R ≤ U with U − L below the node's bound.
- **Statement 8 (cooling's regulariser is not self-concordant) is correct.** The skewness of cos θ
  under the fitted two-well Gibbs law converges to (1−2p)/√(p(1−p)) as the node says. A
  three-well example suggests the failure is worse than the node shows: along a single
  fixed-mean path the skewness grows without bound as τ → 0 (numerical; Major 2). So do not
  build a cooling path-follower with a self-concordance step rule.

Two things a coder should know before building on Part one's barriers:

1. **The outer pencil has no central path unless λ_min(ρ) > 1/(N+r).** For λ ≤ 1/(N+r) the
   finite programme max tr Hρ subject to T_N(f − y_H) ⪰ 0 is unbounded: in the eigenbasis of ρ
   the field X = diag(1, −(N+1), …) satisfies T_N(y_X) ⪯ 0 and tr Xρ = 1 − λ(N+2) > 0
   (checked for N = 4, 8, 16). The node's schedule does say "increase N until λ > r/(N+r)", but
   the existence sentence in step p10-s4 does not carry the hypothesis. Start an outer path only
   at a level with λ > r/(N+r).
2. **The proved inner width Δ_N is very loose.** In my tests Δ_N was 4.7–114 while the true
   R − v_N was 0.03–0.7. The lower end tr Hρ of the inner path is a genuine certified lower
   bound; for the upper end use an actual preparation, not v_N + Δ_N. Likewise the de Finetti
   bound of Statement 5 held with room to spare in every test (worst observed ratio
   (e − ℓ_N)/bound = 0.031).

## Blockers

None.

## Major issues

**1. The test the user asked for is never defined in the node (elementary standard).**
Statements 8 and 10 turn on self-concordance, the barrier parameter ϑ and the Newton decrement,
and none of the three is written down. Step p10-s1 says "Their inequalities follow from
Cauchy–Schwarz and Σ|λ_i|³ ≤ (Σλ_i²)^{3/2}" without saying which inequalities. Step p8-QED
reduces self-concordance of the cooling regulariser to a bound on skewness, but the reader is
never told that the conjugate's third and second derivatives are a third central moment and a
variance, so that the test |D³B| ≤ 2(D²B)^{3/2} becomes "|skewness| ≤ 2". Statement 10's
step count needs the decrement, which is also undefined. *Repair:* one short paragraph before
Statement 8: a convex B on an open convex set is a ϑ-self-concordant barrier if
|D³B[h,h,h]| ≤ 2(D²B[h,h])^{3/2} and (DB[h])² ≤ ϑ D²B[h,h] for every point and direction, and it
tends to +∞ at the boundary. Smallest example: −ln x on x > 0, with ϑ = 1. The Newton decrement
of B + t⟨c,·⟩ is the length of its gradient in the inverse Hessian. Then, for a log-partition
function, D² is a variance and D³ a third central moment, so the first inequality says that every
linear statistic of every tilted law has |skewness| ≤ 2. The other undefined notions are listed
under "The two standards".

**2. Statement 8 and the last sentence of Statement 10 say more than the counterexample shows.**
The node concludes "This disproves a general self-concordant path rule for this regulariser"
(p8-QED) and "Cooling gives no such general short-step bound" (p10-QED). The two-well example
shows that no fixed multiple of I is self-concordant **on its whole domain**: the skewness
(1−2p)/√(p(1−p)) is unbounded only as p → 0, that is, as the mean approaches the edge
(here λ_min(ρ) = p). Along the path of **one** fixed ρ the example's skewness stays bounded, by
about 1/√λ_min(ρ), so it does not exclude a short-step rule for the multiple c(ρ)·I with
c(ρ) ≈ 1/(4λ_min). That would be a ρ-dependent parameter, of the kind this project accepts
elsewhere (the field bounds all carry 1/λ). And "no general short-step bound" is a claim about
every method, while what is shown is that self-concordance theory does not apply uniformly.
*Repair:* either (a) state it at its true strength: "no constant multiple of the cooling
regulariser is self-concordant on the whole hull; along one fitted path the constant 2 already
fails at moderate unequal weights", or (b) prove the stronger single-path statement. My
numerics support (b) (see "Checked", item 4). With three wells and the mean on the chord of two
of them, the middle well is a contact of weight zero. Its Gibbs mass falls like τ^{0.75}, much
slower than τ, and along that single path the largest |skewness| grows from about 3 at τ = 0.03
to 17.7 at τ = 10⁻⁴. A proof would
follow the node's own argument: a Bernoulli component of vanishing mass p₃(τ) ≫ τ, with
within-well spread of order √τ, has skewness about p₃^{−1/2} → ∞. Replace "no general
short-step bound" by "no bound follows from self-concordance" in either case.

A related point that the node's sentence "a pair of unequal weights alone need not violate the
bound 2" could hide: **on the rebit the bound 2 fails on every fitted path, even at equal
weights.** The failing direction is the residual of the cost after linear regression on the
Bloch coordinates, which is the only direction inside the slice of fixed mean. A nondegenerate
quadratic well in one real dimension makes the cost a scaled χ²₁ variable, with skewness
2√2 ≈ 2.83. I measured 2.828 for p = 0.3, 0.146, 0.1 at τ ≤ 0.003. On complex rays the analogue
is χ²ₙ with n = 2(r−1), skewness √(8/n) ≤ 2, so there it is not a violation. This is worth one
sentence, and it is the smallest example of the failure.

## Minor issues and nits

1. **Statement 10, step p10-s4, outer centre.** Write the hypothesis λ > 1/(N+r) (or the
   stronger λ > r/(N+r) used in the display) into the existence sentence. The required marginal
   M = ((N+r)ρ − I)/N must be positive definite, and otherwise v_N = +∞ (see "For the coder").
2. **Statement 4, the rebit count.** H1 says "replace 2(r−1) by 1", which suggests (2/h)¹. On
   the rebit the disjoint-cap count is ⌊π/(2 arcsin(h/2))⌋ ≤ π/h, not 2/h. Write the rebit bound
   out explicitly.
3. **Statement 5.** The constant is valid but LNR Theorem 2.1, Eq. (2.6), gives 2kr/(N − kr)
   for N > 2kr, which is asymptotically half of Eq. (2.7)'s 4kr/N. The node may keep (2.7); in
   my tests both were loose by more than an order of magnitude.
4. **Statement 6, step p6-s1.** Say explicitly that each ξ_j takes values in [−1, 1] (the
   uniform convergence is stated only "for |ξ_j| ≤ 1").
5. **Statement 9, step p9-s2.** The example with ρ = I/r and f = 1 − max_i tr(PP_i) needs
   r ≥ 3 (for r = 2, ∫(1 − tr PP_*)^{−1} dν diverges logarithmically, so the normalisation can be
   met). The rank condition is stated for the local model in the sentence before, but not for the
   example. Add "r ≥ 3".
6. **Statement 3.** Say in the statement that the chart coordinates remove the phase of each
   atom (this is why n = 2(r−1) and the count is square), and that "B is onto" holds at every
   root because positive-weight atoms averaging to ρ span V. Both are in the proof; the statement
   reads as if surjectivity were a hypothesis.
7. **Statement 7, step p7-s2.** "Approximate mean matching needs primal repair": point to the
   insertion rule of Part two, step 2, which is the repair.
8. **Statement 8, step p8-s1.** "(a−1)I has uniform slack": write "slack at least 1".
9. **Statement 10, title and dag row.** "Finite log determinants give actual short steps" is
   right; add "at a fixed level" to the title, since changing N changes the barrier and the node
   gives no step rule across levels (it says so in the statement; the title and the dag row
   should too).
10. **"On the circle".** The column (1, cos θ, sin θ) is in the Bloch angle; say so, since
    Statement 4 and H1 use the ray angle (cap fraction 2 arcsin(h)/π is in the ray metric).

## The two standards

**Elementary.** Notions used in my part without a definition on the spot:
self-concordant barrier and its parameter ϑ, Newton decrement (Major 1); Legendre transform and
conjugate (p8-s2, p8-QED); relative entropy D(μ‖ν) and the reverse D(ν‖μ) (Statements 7–9);
weak convergence of laws and weak compactness (Statements 4, 6, 7); universal barrier and polar
body (p8-s1, only cited, acceptable if one sentence says what they are); entropic barrier;
Fejér–Riesz factor and Burg's entropy (Statement 9; the factorisation is in rb-toeplitz, so a
pointer suffices); "lower symbol"/Husimi average (p10-s3 uses "Husimi versus marginal pairing");
"strict complementarity" is defined in p6-s2, good. "Bordered matrix", "restricted form" in
Statement 3 are linear algebra but deserve the one line "the restriction of x ↦ xᵀHx to ker B".

The prose is the main obstacle. Most proof steps pack three or four nontrivial facts into one
sentence (p7-QED, p9-QED, p10-s4). A reader with linear algebra and probability can follow each
fact, but not at this density. Statement 4 bundles a convergence theorem, a field bound and two
cycling counterexamples; Statement 10 bundles a barrier, two pencils, a gap formula, a schedule
and a level choice.

**From the Book.** The natural statements of this part are three, and the node has all three
inside larger ones:

- *The Newton system is a KKT matrix* (Statement 3): the Jacobian is (H, −B*; B, 0), B is always
  onto, so it is invertible exactly when the contact Hessians are nondegenerate on the directions
  that keep the mean. This is clean as it stands.
- *Cooling fails the test* (Statement 8): one sentence of mechanism (second and third derivatives
  of a log-partition are variance and third central moment) and the two-well picture. Lead with
  the picture. Separate the existence of a universal barrier into its own short remark; it is a
  citation.
- *The log-determinant ladder* (Statement 10): "at level N, −ln det A_N is a D_N-self-concordant
  barrier; its centre at τ has gap exactly D_N τ; the short-step method reaches gap ε in
  ⌈ln(5D_N/(4t₀ε))/ln(1+1/(8√D_N))⌉ steps; the level costs Δ_N (inner) or η_N + O(r/(Nλ))
  (outer)". The schedules, archive variant and quadrature remarks belong in a remark after it.

The proof of the determinant limit (Statement 11) by two applications of Jensen is the short
proof (it is the Berezin–Lieb argument); keep it. The packing proof of Statement 4 is also the
natural one.

## Checked (what I verified myself, and how)

All scripts are in `scratch/review-al-simplex-B/`, each with its question and command in its
header, and share no code with `src/al-simplex/`. Run under `bin/light`.

1. **Statement 3, by hand and numerically** (`s3_newton.py`, output `s3_newton.out`). I derived
   the Jacobian blocks independently and get the node's (H, −B*; B, 0) after scaling the gradient
   rows by p_i. B is onto at every root (atoms span V). Numerically, on the Bloch sphere with
   f = nᵀQn + b·n and a two-atom chord, the Jacobian (finite differences) has σ_min ≈ 0.11–0.24
   at four random roots, and Newton from a perturbation of 0.05 converges quadratically
   (errors 1e-2, 1e-4–1e-5, 1e-9–1e-12, 1e-16). With a repeated lowest eigenvalue of Q (a circle
   of optimal chords) J is singular (σ_min 3e-17), B has full rank 4, and the restricted form
   ZᵀHZ on ker B has eigenvalue 1e-17: the node's test detects exactly this degeneracy.
2. **Statement 5, the boson lower price** (`s5_deFinetti.py`, `bosons.py`). Second-quantised
   compression checked against brute force on (C²)^{⊗3} (eigenvalues agree to 2e-15). For
   random Hermitian two-body G on Sym²(C^r), r = 2 (N ≤ 64) and r = 3 (N ≤ 16): ℓ_N ≤ e in all
   cases; (e − ℓ_N) decays like 1/N; worst ratio to (4kr/N)·inf_c‖G − cI‖ was 0.031. Also
   checked against LNR Theorem 2.1, Eq. (2.7), in `refs/lewin-2013-definetti-bosonic-1310.2200`:
   4kd/N with trace-one marginals and the lower-symbol measure (2.5), as quoted. The chart
   radius √(2(r−1))/M and the modulus 2k inf_c‖F − cI‖ I re-derived by hand.
3. **Statement 10** (`s10_shortstep.py`, `s10_shortstep.out`, `s10_outer_unbounded.py`).
   Qubit, three random quadratic costs and means, N = 4, 8, 16. Inner pencil: short-step
   invariant (decrement before step ≤ 0.243 < 1/4), iteration counts equal to the formula,
   final objective error 5e-8–3e-7 ≤ 5D_N/(4t) = 1e-6 against v_N computed independently
   (max over h of h·r + λ_min(A(0,h)), Nelder–Mead); v_N ≤ R ≤ v_N + Δ_N in all nine cases.
   Outer pencil by exact sphere quadrature, N = 8, 16, 24: T_N(y_H) = (dΓ(H) + tr H)/(N+r) to
   6e-14; tr Z = 1; mean of p = D_N⟨z^N, Z z^N⟩ equals ρ to 5e-13; its cost equals
   tr Hρ + D_N τ to 3e-13; L ≤ R ≤ U and U − L below the node's bound in all six cases.
   Unboundedness for λ < 1/(N+r): recession direction exhibited for N = 4, 8, 16. By hand: the
   central-gap identity tr ZA = D_N τ, the 5D_N/(4t) error bound (eigenvalues of X ≥ −1), the
   invariant (1+1/8)(1/9) + 1/8 = 1/4, the B_N y_H = y_{H̃} formula, the Markov bound for η_N,
   the spread bounds and the outer U − L display. De Klerk–Vallentin, Algorithm 1 and Theorem 3.1
   in the local copy: start decrement ≤ 1/4, update η ← (1 + 1/(8√ϑ))η, as quoted.
4. **Statement 8** (`s8_skew.py` / `.out`, `s8_threewell.py` / `.out`). Rebit, f = sin²θ,
   fitted to mean z = 2p − 1: the tilt converges to atanh(2p−1) and the skewness of cos θ to
   (1−2p)/√(p(1−p)) (e.g. p = 0.1: 2.669 at τ = 0.001 vs 2.667; p = 0.05: 4.73 at τ = 0.1 and
   decreasing to the limit 4.129). Qubit f = 1 − z² with tilt sz: same limit. Cost-residual
   direction: 2.828 = 2√2 at every p (Major 2). Three-well single path: f = Π_i(1 − cos(θ − θ_i)), wells at
   −60°, 0°, 60° (Bloch angle), mean (z, x) = (0.5, 0.2) on the chord of the outer wells. Fitted to
   the mean to 3e-14. For τ = 0.03, 0.01, 0.003, 0.001, 3e-4, 1e-4 the mass of the middle well is
   0.089, 0.046, 0.022, 0.010, 0.0042, 0.0017 (falling like τ^{0.75}, much slower than τ). The
   largest |skewness| over a 61 × 31 grid of directions in (cos, sin, f), which is a lower bound
   on the true maximum, is 3.3, 2.8, 3.8, 6.2, 10.7, 17.7. So along this single fitted path no
   fixed multiple of the regulariser is self-concordant. This is numerical, on a grid of
   4·10⁵ angles, and not a proof.
   Lee–Yue, Definition 3 and Theorem 2 (parameter exactly n for a proper convex domain), read
   locally; the domain {H : f − y_H > 0} is open, convex, full-dimensional and contains no line,
   as the node says. The face example f = max(0, z) (I finite at the boundary) checked by hand.
5. **Statement 9** (`s9_integrals.py`). Monte Carlo of ∫(1 − tr PP_*)^{−1} dν: 1.996 ± 0.002,
   1.5003, 1.3330 for r = 3, 4, 5 against (r−1)/(r−2) = 2, 1.5, 1.333. K = ∫ 1/f for the
   coordinate-axis example is finite (3.45, 2.36, 1.97), so no interior Burg centre exists at
   ρ = I/r for τ < 1/K. The conjugate, the gap τ and τ − e(H), and the circle existence argument
   checked by hand.
6. **By hand only (no code):** Statement 4 (B₀ = 4√D(b−a+η)/λ from the cross-polytope seed; the
   separation Ω(h) ≤ ε/2 − η ⇒ d > h; the cap law Pr(|z₁|² ≥ 1−h²) = h^{2(r−1)} from
   Beta(1, r−1); the deletion-cycle examples); Statement 6 (the supergradient argument for
   uniqueness, the algebraicity argument for f = x² at t = 1/π and its qubit analogue, the stable
   r²-contact example); Statement 7 (coercivity bound, the gap ω(h) + s_W h + nτ ln(1/h), the
   alternating-wells construction); Statement 11 (both Jensen inequalities, the
   Fejér-kernel tail, the real-frame normalisation a_j² = 2^{−N}C(N,j)). "On the circle" and
   "On the sphere": the quadratic roof formula (covariance of trace 1 − |r|²), the cap fractions,
   and the cited statements of rb-toeplitz (1, 3, 4), rb-closed (1–3), rb-analysis (2–5; the
   file rb-cooling is indeed absent), rb-beyond (1) and qb-formation (1–3), which say what the
   node says they say.

**Not checked:** Statements 1, 2 and 12–16 (Reviewer A); the reference solver and `verify.py`;
the Bubeck–Eldan theorem beyond its statement; the alternating-wells construction of p7-QED
numerically; Statement 6's claims numerically.

---

# Round 2
Reviewer: Claude Opus 5.5 (Reviewer B)
Verdict: ACCEPT

Scope as asked: the two majors, the new analytic three-well example, everything that changed in
Statements 3–11 (`git diff ef81c7d -- nodes/al-simplex.md`), and the test suite.

## The two majors

**Major 1 (definitions): repaired.** The new paragraph before Statement 8 defines
self-concordance, the barrier and its parameter ϑ, and the Newton decrement. It checks −ln x
(both inequalities hold with equality, ϑ = 1), and it states the test for cooling: every linear
statistic of every Gibbs tilt must have |skewness| ≤ 2. All correct.

**Major 2 (strength of the cooling claims): repaired.** Statement 8 now separates three claims,
each at its true strength:
1. The two-well example rules out a fixed multiple across means.
2. On that example each fixed-mean path has bounded skewness in every direction. The proof
   rescales to (S, Y, Y²) with S = ±1 and Y Gaussian of variance 1/2. I checked the limit and the
   covariance: Var S = 4p(1−p), Var Y = Var Y² = 1/2, Cov(Y, Y²) = 0, so it is positive
   definite. This agrees with my round-1 numbers (largest skewness about 2.83 at small τ).
3. The cost direction at equal weights has skewness √8.

Statement 10 now ends with "For cooling, a uniform short-step bound does not follow from
self-concordance", which is what is shown. The author also says plainly that the
counterexample tests the full regulariser in all directions. The one-dimensional slice at fixed
mean, and path algorithms other than self-concordant path-following, are left open, and that is
honest.

## The new analytic three-well example (f = y²(1 − y), y = sin θ, mean at the origin)

**Correct.** I checked each step by hand:
- the arcsine law of y;
- near y = 0, the mass √(τ/π) and the conditional mean τ(b/2 + 3/4), using Gaussian moments
  1/2 and 3/4 of e^{−u²};
- near y = 1, the substitution 1 − y = τv, giving mass ∝ e^b √τ;
- the monotone bracketing that gives b/ln τ → 1;
- the balance of the two conditional means, giving p_τ ∼ τ|ln τ|/2;
- E y² ∼ p_τ, because p_τ/τ ∼ |ln τ|/2 → ∞, so the Bernoulli part dominates the O(τ) spread
  of the southern wells;
- E y³ ∼ p_τ, so the skewness is of order p_τ^{−1/2}.

My own numerical run (`scratch/review-al-simplex-B/r2_threewell_analytic.py`, with output) fits
the law directly in θ, on a grid refined at all three wells. The mean is fitted to 1e-18, and the
horizontal tilt vanishes, as the symmetry argument says. For τ = 10⁻², …, 10⁻⁷:

| τ | 10⁻² | 10⁻³ | 10⁻⁴ | 10⁻⁵ | 10⁻⁶ | 10⁻⁷ |
|---|---:|---:|---:|---:|---:|---:|
| skewness of y | 5.3 | 15.7 | 45.3 | 131 | 383 | 1129 |
| p_τ^{−1/2} | 8.9 | 21.6 | 56.7 | 156 | 440 | 1268 |

The largest |skewness| over all linear statistics of (cos θ, sin θ, f) equals that of y. The
example is cleaner than my numerical three-well, and it settles the single-path question
analytically.

## Anything new that is false in Statements 3–11

Nothing found. The changes in my part:
- Statement 3: phase removal by the charts; B is onto because the atoms span the support.
- Statement 4: the rebit count ⌊π/(2 arcsin(h/2))⌋ ≤ π/h.
- Statement 6: densities supported in [−1, 1].
- Statement 9: r ≥ 3 in the example.
- Statement 10: the title says "at a fixed level", and the outer-centre condition is now in the
  proof. At λ > 1/(N+r) the centre exists. At equality there is a feasible condensate mixture
  but no strict centre. Below equality there is a recession direction X = I − (N+r)P_min with
  T_N(y_X) = −dΓ(P_min) ⪯ 0, which I re-derived; it matches my round-1 direction for r = 2.
- "On the circle": the Bloch-angle convention.

All are correct.

## Tests

`bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider -q test/al-simplex`:
**49 passed in 52 s** (output in `scratch/review-al-simplex-B/round2_pytest.out`).

## Minors remaining (to be fixed without another review)

1. **Statement 8, the three-well example.** The asymptotic p_τ ∼ τ|ln τ|/2 is true, but it is
   approached very slowly: the ratio is 0.54, 0.62, 0.68, 0.72, 0.75, 0.77 for τ = 10⁻², …, 10⁻⁷.
   The intermediate form p_τ = τ(|b_τ|/2 − 3/4)(1 + o(1)), which the proof already contains,
   matches my numbers to three digits (for example 6.22e-7 at τ = 10⁻⁷). Displaying it would stop
   a reader who checks numerically from suspecting an error.
2. **Elementary standard.** These are still used without a one-line definition: Legendre
   transform (p8-s2, p8-QED), relative entropy D(μ‖ν) and its reverse (Statements 7–9), weak
   convergence of laws (Statements 4, 6, 7), and the "Husimi versus marginal pairing" (p10-s3).
3. **Step p7-s2.** "Primal repair" should point to the insertion rule of Part two, step 2.
