# Review of al-smoothed (part C: the complexity core) — round 1
Reviewer: Claude Opus 5.5 (Reviewer C)
Verdict: FIX NEEDED

Scope: "What is counted" with H1–H2, Statements 1, 2, 3, 6, 12, 13. I did not judge Statements
4, 5, 7–11 except where my statements rest on them: 12 rests on 5, and 13 on 4. I did not read
`session/`.

## Write this first: a "false" label without a proof, and a gain that is really a loss

1. **Statement 6 calls the transfer equality false, but nothing in the node shows that it is
   false.** The statement says "A general equality with a worst-case running time at tolerance σ
   is false", and `dag.md` lists it under "Refuted". The proof (step QED) only shows that the
   equality *does not follow*. The node says so itself: "Equal exponents or a universal lower bound
   on pivots do not follow." No family of instances is given on which smoothed cost and worst-case
   cost at tolerance σ come apart. The remark about constant costs ("evaluates its roof exactly in
   one call") is about a single instance. Worst-case cost is a supremum over a class, so the
   remark separates nothing. The lower-side reduction the node accepts (a smoothed solver gives a
   randomised worst-case solver at width `u + 2a`) is in fact the advisor's lower side, confirmed.
   What is really true is this: the upper side proved here has exponent `20q`, not `q`; the lower
   side holds in the randomised model; whether the two sides meet is open. Relabel the claim
   "not established" (and change the word in `dag.md`), or give a separating family.

2. **Statement 13 states a bound that is worse than the plain worst case.** The same goes for the
   second sentence of Statement 6. Statement 13 gives expected work `(1+1/ε)^{A q₀}`, with
   `A = 21n(D+2)` and `q₀ ≥ 1`. The deterministic bound the node itself uses (Statement 12) is
   `W_ε = O((1+1/ε)^{n(D+2)})`. So Statement 13's bound is **`W_ε` raised to the power `21 q₀`**.
   It is worse for every small ε, and "racing unconditional exchange" just returns `W_ε`. The
   statement is very likely true, but it is weaker than the trivial bound, and the text never
   says so. The cause is structural, not a matter of loose constants. Internal noise must have size
   `σ ≍ ε`, so the perturbed condition is `κ ≍ ε^{-q₀}`, and the coarse phase costs `κ^A`. Once the
   noise is at the scale of the tolerance, there are no "digits beyond σ" left to buy. In this
   framework, perturbing the input inside the algorithm cannot beat the worst case. A reader of
   the `dag.md` row ("an internal perturbation of degree at most five certifies the original
   input") would take this for a gain.

Neither finding makes a theorem false. Both put a wrong strength into a headline. Details and
repairs are in Majors 1 and 3.

## Blockers

None. Every proof of a positive statement in my part either holds as written or has a visible
repair (see the majors). Statements 2 and 3 survived every attack I made on them.

## Major issues

**1. Statement 6, last sentence; `dag.md` "Refuted: the general transfer equality".** See above.
Repair: replace "is false" with "is not established here", and state the two exponents that were
proved (`20q` above, in the sense of the coarse master accuracy `(σδ)^{20q}`; one below, for
bounded cost transport). Say what a refutation would need: a class and two complexity functions
that come apart.

**2. Statement 2: "the stronger assertion that every positive ray is near a contact is false" is
true only for a certificate the algorithm never has.** It is false for the certificate it does
have.

- *The node's two examples.* The first example (mix the optimal diameter with a small amount of
  the orthogonal diameter) is not an optimal solution of any finite master that contains those
  columns: the horizontal diameter alone is cheaper. It is also not basic. So it is outside the
  hypothesis. The second example (tilted endpoint, other endpoint, north pole) is basic and
  feasible. Its *cost* exceeds the roof by `≈ sin η`, but its own basis multiplier has
  `e(W) → −1/4`. I computed the gap certified by the master's own multiplier as 0.3232, 0.2569,
  0.2507 and 0.2501 at η = 10⁻¹, …, 10⁻⁴. The small gap in the example is certified by the true
  field `W*`, an outside certificate. Read literally ("a certified gap", any certificate), the
  statement and its counterexample are consistent.
- *The algorithm's own certificate.* In Statement 2 QED and Statement 3, the gap comes from
  threshold exchange: the master's own optimal multiplier `W` is priced globally, and
  `ξ = −e(W)`. For that certificate the stronger assertion holds. Here is the argument, in the
  gauge `min g* = 0`, with an exact master and `Δ = W − W*`:
  - (i) Values. `g_W(P_i*) = −tr ΔP_i* ≥ −ξ`, and `Σ p_i* tr ΔP_i* = U − R ∈ [0, ξ]`. Together
    these give `|tr ΔP_i*| ≤ Kξ`.
  - (ii) Gradients. Near each contact, `g* − y_Δ ≥ −ξ`, `g*` has a zero of order two, and
    `|Hess| ≤ M(K)`. So the chart gradient of `y_Δ` at the contact is at most
    `√(2M(1+K)ξ)`.
  - (iii) Field. The value-and-gradient rows have least singular value at least `√λ` (Statement
    2, step 2, with `t = 0`). Hence `‖Δ‖ ≤ c(K)√ξ`.
  - (iv) Positive rays. A positive master column has finite reduced cost zero, so
    `g*(P) = tr ΔP ≤ c(K)√ξ`. Below `ξ₀` this is far below `b⁴`, so `P` lies in a `b`-cap, within
    `O(K^{-3})` of a contact.

  The numerical check agrees, on 1,600 random exact rebit masters (`f = sin²θ`, mean (0.2, 0.1),
  HiGHS) and 200 qubit masters. Grouped by own gap, the largest slack `g*` at a positive ray, and
  its largest distance to the contacts, were:

  | Own gap | Largest `g*` at a positive ray | Largest distance to a contact |
  |---:|---:|---:|
  | 10⁻³–10⁻² | 2.7e-2 | 8.3e-2 |
  | 10⁻⁵–10⁻⁴ | 2.4e-4 | 7.8e-3 |
  | 10⁻⁶–10⁻⁵ | 2.2e-5 | 2.4e-3 |

  The qubit follows the same pattern down to gap 10⁻³. No positive ray stayed far from the
  contacts once the own gap was small.

Repair: state both versions. With an outside certificate, only "some positive ray within `t`"
holds, and the basic counterexample stands. With the master's own exact multiplier, every positive
ray lies within `O(K^{-3})` of a contact. The positive rays then cluster without ambiguity
(separation `12b`), and Statement 3 can enumerate one representative per cluster instead of all
`2^D` subsets. This is a real simplification.

**3. Statements 3, 6, 12 and 13 at their true strength.** The node says "constants can be very
large" and "sacrifices any practical size". It does not say how the bounds compare with the worst
case. They should, in the statements themselves. I worked this out from the node's own formulas.

- *Statement 3.* `T₀(K) = O(K^{21n(D+2)})`, and `W_ε = O(ε^{-n(D+2)})` in the same accounting.
  So **an instance of condition `K` costs, once, what the worst-case method pays at tolerance
  about `K^{-21}`; after that every digit costs a double logarithm.** H2 floors `K` at
  `100(D+1)`. Even the best-conditioned instance therefore pays the worst case at tolerance about
  `10^{-55}`. On the rebit with `K = 400`, the explicit formula gives `T₀ ≈ 9.2·10^{340}`. The
  same accounting at ε = 10⁻¹² gives `1.8·10^{74}`. On the qubit with `K = 500`, it gives
  `T₀ ≈ 1.7·10^{839}` against `3.7·10^{175}`. The crossover is near ε ≈ 10⁻⁶⁵ on both. The node's
  own demonstration used 15,030 mesh values. The theorem is qualitative: the cost does not depend
  on ε. Its numbers are not a prediction.
- *Statement 6, first sentence.* With probability `1 − δ`, a σ-perturbed instance costs the worst
  case at tolerance about `(σδ/C)^{21q}`, plus a double logarithm. This is true, and it is the
  real smoothed statement of the node. The advisor hoped for exponent `q`. The extra factor 21 is
  the price of `ξ₀ ∝ K^{-20}` and `h ∝ K^{-21}`.
- *Statement 12.* The expected work is `(C/σ)·W_ε·ε^{1/(21q)}`. The saving is real in the
  exponent but tiny: at most a factor `ε^{1/21}`, and only `ε^{1/(21q)}` with `q` unknown. It beats
  `W_ε` only when `ε < (C/σ)^{-21q}`. With `q = 1` and `C/σ = 10`, that means ε < 10⁻²¹. With
  `q = 2` and `C/σ = 10³`, it means ε < 10⁻¹²⁶. The reason should be said: `T₀(κ)` grows like
  `κ^A`, and `κ` has only a power tail `t^{-1/q}`. So `E[T₀(κ)]` is infinite, and the expectation
  is dominated by the truncation at `W_ε`. In this framework, the expected-work form of smoothed
  analysis is the wrong notion. The high-probability form (Statement 6) is the right one.
- *Statement 13, and Statement 6, second sentence.* Worse than `W_ε`; see the top of this file.

Repair: add one plain sentence to each of Statements 3, 6, 12 and 13 giving the comparison above.
Demote Statement 13's work bound to a remark ("finite, but weaker than the worst case; internal
noise at scale ε cannot help here"). Keep its qualitative content: almost-sure regularity under
degree-five noise on a `C³` base, and the corner counterexample.

**4. Statement 1, the family version.** "A symmetry quotient gives a separate version for families
of contacts" is a list of assumptions, not a result. It assumes a known compact symmetry group,
smooth quotient coordinates, the analogue of H2 for the reduced system, and an exact lift of
averaged columns. The advisor asked for the version in which the contact set is a manifold with
positive normal curvature, because two-qubit formation needs it. The Wootters families are not
shown to come from a symmetry group, and the node does not claim that they do. The `n_z²` example
correctly shows that positive normal curvature at one tested point certifies nothing tangential.
The natural repair is a tube version. Certify the far region once, outside a tube around the
contact manifold. Certify normal curvature on the tube. Reduce the near lower bound to a global
minimum of `g_W` *on the manifold*, which is a lower-dimensional pricing problem. Prove that
version, or label the family case open and say that the quotient paragraph is a conditional sketch.

## Minor issues and nits

- **H2 is one dense paragraph** of about fifteen conditions. Number them. Say which chart the
  bounds on `J` and `‖J_*^{-1}‖` refer to: charts centred within `b/10` of a contact, which is
  what Statement 3 uses. The advisor's programme asked for four named quantities (least weight
  `w`, curvature `c`, Newton singular value `s`, margin `γ(ϱ)`), with `K` a stated power of them.
  That would be far easier to read.
- **Statement 3, step 2.** The Hessian-Lipschitz bound for `g_{W₀}` (not `g*`) needs a third
  projector derivative, and H2 lists only two. The bound is an absolute constant on `|u| ≤ 1/4`;
  say so.
- **Statement 3, QED.** "Decompose … spectrally": in the real-arithmetic model an `r × r`
  eigendecomposition is not a finite computation for `r ≥ 5`. Use an `LDL†` factorisation, which
  gives rational projectors from rational data, with an upper bound for `Δ` and a lower bound for
  `λ`. I checked this repair exactly; see Checked.
- **Statement 2, constants.** They follow, with about twelve orders of magnitude to spare (see
  Checked). The sharp relation on both examples is "own gap below about `2 t²` forces a ray
  within `t`". Even inside the node's own chain, `ξ₀ ≍ K^{-15}` suffices: the Newton basin needs
  `t ≍ K^{-6}/√m`, and the cap argument needs `ξ ≲ t²/K³`. That would lower the 21 in Major 3
  to about 16. This is optional.
- **Statement 2, QED.** `D` here is `r²`; in [al-simplex] Statement 4 it is `r² − 1`. The formula
  for `B` silently changes meaning. It is harmless, but say so.
- **Statement 12.** Write `C₀(1+κ)^A` as `T₀(κ)`, and carry the `poly(q_D)` factor in front of
  `log log`.
- **`dag.md`.** It says the checks have 61 tests; `pytest test/al-smoothed` collects and passes 12.
  This is for the orchestrator.
- **On the circle.** Statements 1–3 and 12–13 are not written out on the circle, as the house rule
  asks. The natural content: `D = 3`, `n = 1`, `K ≥ 400`, `ξ₀ ≈ 9·10⁻⁶⁵`, `T₀ ≈ 10^{341}`; the
  `sin²θ` example has `ξ_crit(t) = 2.378 t²`. Say it.
- **Prior work.** The structure of Statement 3 (a condition number gives a certified Newton basin
  and then `log log(1/ε)` steps) is the classical certified-Newton theory of Smale and of Shub and
  Smale (α-theory). It is not in `refs/`, and I quote it from memory, unread. Fetch it and name it
  as the closest prior result for the local phase. The new part is the reusable global far
  certificate.

## The two standards

**Elementary.** These notions are used without definition in my part: the real-arithmetic (BSS)
oracle model; `C^{2,1}`; "basic" law and finite master (defined in [al-simplex], which is fine
with a pointer); "dyadic admissible bound"; semialgebraic sets and quantifier elimination
(Statements 12 and 13 lean on them through Statements 4 and 5); Haar measure (Statement 7, not
mine). None of these is fatal. The real readability problem is H2 (see minors).

**From the Book.** The natural statements, as I would write them:

- *(Statement 3)* "An instance of condition `κ` is solved to every tolerance at the cost of the
  worst-case method at tolerance `κ^{-c}`, `c = 21` here, plus `O(log log 1/ε)` Newton steps; one
  far certificate serves all later fields." Stated this way, the comparison with the worst case is
  the statement itself.
- *(Statement 2)* The own-multiplier version with clustering (Major 2), which removes the `2^D`
  enumeration.
- *(Statements 6, 12 and 13)* Keep Statement 6's high-probability form as the main smoothed
  result. Reduce Statements 12 and 13 to one remark explaining why expectation fails: the power
  tail of `κ` cannot pay for the power cost `κ^A`. In the literature, the high-probability notion
  may correspond to what is called "weak" average or smoothed analysis (Amelunxen and Lotz; from
  memory, not checked locally).

## Checked

All scripts are in `scratch/review-al-smoothed-C/`, run with
`bin/light -- .venv/bin/python -B scratch/review-al-smoothed-C/<file>.py`. Outputs are in
`*.out` next to them.

- **Statement 2 constants: attack, `break_s2.py`.** I computed `ξ_crit(t)`, the least excess over
  the roof of any law that keeps all its rays at projector distance at least `t` from contact 1,
  by exact LP on a 400,000-point net plus the cap boundary. Rebit, `f = sin²θ`, mean (0.2, 0.1):
  `ξ_crit(t) = 2.3780 t²` for every `t` from 0.2 to 0.005. Qubit, `f = nᵀdiag(0,1,2)n`, mean
  (0.1, 0.2, 0.1): `ξ_crit(t) ≤ 2.12 t²`. At the node's constants (`K = 400`:
  `t = 1.53·10⁻²⁶`, `ξ₀ = 9.1·10⁻⁶⁵`; mpmath at 200 digits), the explicit three-ray adversary
  has excess `5.5·10⁻⁵²`, which is `6.1·10¹²` times `ξ₀`. The qubit at `K = 500` gives a ratio of
  about `2.12 · 100 K⁴ ≈ 1.3·10¹³`. The bound holds; I could not break it. The admissible `K` on both
  instances is the dimensional floor `100(D+1)`: weights, `λ`, curvatures and field norms there
  are all O(1).
- **Statement 2 counterexamples and the own-multiplier version: `own_gap.py`.** Results are in
  Major 2: own gap about 1/4 for the basic example; positive rays track the contacts in random
  exact masters.
- **Statement 2 and Statement 3, step 1: every inequality by hand.** I checked the cap mass bound
  `2Kξ₀/t² = 1/(50K³)`; `‖q − p*‖ ≤ K(√2 t + 1/(50K³)) < 1/(2K)`; the least-squares weight error
  `≤ 2K·√2 t`; the field error via `Σp_i*Q_i ⪰ (λ − t)I`; `β ≤ E₀ + K²E₀²`; and the tests
  `4β < b⁴/16`, `8K²β < 1/2` with `E₀ = 16K²√m t` (each holds with slack: it needs only
  `√m < 100K²`). The near balls of radius `2b` about the trial rays lie inside H2's `4b` balls,
  and their complement lies outside the true `b`-caps. The far mesh margin `b⁴ − E₀ − 4Ku₀`
  exceeds `b⁴/2`.
- **Statement 3: is the far region reusable?** Yes. All Newton iterates stay within `2β` of the
  initial point in product norm. The field moves by at most `2β < b⁴/32` in Hilbert–Schmidt norm,
  hence by at most that in every `y_W(P)`. So the stored far floor `b⁴/2` stays above `b⁴/4`. On
  the near balls the Hessian changes by at most `K·2β ≪ 1/(4K)`, so the completed-square bound
  `ℓ` is valid for every later field. Nothing in this depends on ε. I also checked the Newton
  recursion `δ_{j+1} ≤ 4K²δ_j²` (inverse within the `2β` ball at most `4K`, since
  `8K²β < 1/2`), and that a passing *wrong* tuple still yields valid intervals and a true optimum
  in the limit. The node's `local.py` carries the far floor as the initial floor minus the field
  drift, which is the reuse claimed.
- **Statement 3: is the upper endpoint a preparation of the exact original mean?** Yes, in exact
  arithmetic. `ρ − (1−α)M = αρ + (1−α)(ρ − M) ⪰ (αλ − (1−α)Δ)I = 0`, with trace `α`. In
  `repair_and_exponents.py` I checked this in rational arithmetic on 200 random qubit trials,
  using a rational upper bound for `Δ` (Frobenius norm) and a rational lower bound for `λ`, and an
  `LDL†` split into rational projectors. The repaired law prepares `ρ` exactly in all 200, with
  weights at least 0 and summing to 1.
- **Statement 1.** The IFT continuation, the local nonnegativity on convex balls, field uniqueness
  from values and gradients, and the monotonicity of admissible `K` (`b_new²/(2K_old) ≥ b_new⁴`
  since `K_new² ≥ 2K_old`) all hold. The `n_z²` counterexample is correct.
- **Statement 6.** The tail inversion `K ≥ (C/(σδ))^q`; the Markov truncation
  (`Pr(‖G‖ > 2√p) ≤ 1/4`); the sup-norm budget `σ·2√p·B_f ≤ ε/4`; the restart series; and the
  linear mean-transport bound `osc(f)Δ/(λ₀+Δ)` all hold.
- **Statement 12.** The exponent `A = 21n(D+2)` is reproduced from `h^{-1} = O(K^{21})` and
  basis enumeration `a₀^{D+2}`. The truncated-tail integral is correct.
- **Statement 13.** Grid counting (a nonzero polynomial of degree `E` vanishes on at most `E/L` of
  the grid), the compactness argument for a uniform median, and the corner counterexample on the
  circle (the residual has Lipschitz constant at most `2L`, so `f + ψ ≥ (1 − 2L)f`) all hold.
- **Exponent table and explicit `T₀`: `repair_and_exponents.py`, `t0_size.py`.** These give the
  numbers in Major 3.
- **Tests.** `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider
  test/al-smoothed`: 12 passed in 1.2 s.
