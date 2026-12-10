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

---

# Round 2
Reviewer: Claude Opus 5.5 (Reviewer C)
Verdict: ACCEPT

The node was revised at commit 7a928e5, and the author answered in `reviews/al-smoothed-C-response.md`.
I read Statements 1, 2, 3, 6, 12, 13 and the new Statement 14 closely. I checked Statement 15
numerically because it answers my round-1 point 4. I also read the new sections "How large is the
setup", "Comparison with worst-case work" and "Prior work". All four round-1 majors are resolved.
What remains is minor.

## Round-1 points

| # | Round-1 point | Resolved? | What I checked |
|---|---|---|---|
| M1 | Statement 6 called the transfer equality "false" without a counterexample | **Yes** | Statement 6 now reads "is not established". Step QED and table row 6 agree, and so does `dag.md` row 88 ("Not established: the general transfer equality (no counterexample given; Reviewer C)"). Nothing in the revision claims a proof. |
| M2 | The stronger "every active ray is near a contact" is true for the master's own certificate | **Yes, and proved** | I checked the new Statement 2 line by line; see (1) below. The proof is shorter and cleaner than the sketch I gave in round 1: it needs no gradient step. The `2^D` subset search is gone, replaced by at most `D` single-linkage partitions and weighted medoids. |
| M3 | Statements 3, 6, 12 and 13 did not say how they compare with the worst case | **Yes** | The new preamble to Statements 12–13 now says it plainly (gain `1/(7q)`; "no improvement" for internal noise at tolerance scale), and so does the table "Comparison with worst-case work". The setup table says that no generic setup bound beats unconditional enumeration at ε = 10⁻⁶ on the three examples. See (2) below. |
| M4 | The family version of Statement 1 was only a list of assumptions | **Yes, as a conditional theorem** | Statement 14 is the tube version I asked for. A transverse quadratic floor and the far margin give tolerance-free near and far certificates. A gauge-fixed Newton step on a slice through a spanning positive frame does the refinement. It says honestly that an unknown manifold still needs a tangential price or identity oracle. I checked Statement 15's explicit field independently (below). |
| minors | H2 one paragraph; third projector derivative; spectral repair; `D` convention; constants of Statement 2; "On the circle"; Smale | Mostly | The third derivative, `LDL†` repair, `D` convention and the Hauenstein–Sottile account of Smale's α-theory are all in. Statement 2 no longer uses H2's constants. H2 is still one dense paragraph, but it now matters only for Statements 1 and 4–5. "On the circle" is still generic, but the new section "How large is the setup" carries the rebit example, which is what I asked for. |

## (1) Statement 2: is the new localisation proved, and what is the fixed cost now?

**Proved.** The argument runs as follows. Put `H = W − ξI − W*`.
- **The field.** The global price proof gives `y_H ≤ g* ≤ L·dist(·,P_i)²` on every ray. Writing
  the squared projector distance as `z†(I − P_i)z`, this becomes the operator inequality
  `H ⪯ L(I − P_i)`. Complementarity gives `tr Wρ = U ≥ R`, so `Σp_i z_i†B_i z_i = R − U + ξ ≤ ξ`.
  With `Hz_i = −B_i z_i` and `‖Bz‖² ≤ ‖B‖·z†Bz` for positive `B`, this gives
  `λ‖H‖_F² ≤ tr(H²ρ) ≤ (L + ‖H‖_F)ξ`.
- **The active rays.** An active column has `g_W ≤ 0`, so `g* ≤ y_H + ξ ≤ ξ + 2vx`. Then
  `μx² ≤ ξ + 2vx` excludes `x ≥ d₀` once `v < s = μd₀/4` and `ξ < μd₀²/2`.
- **The masses and the start.** The cluster-mass bound uses the second moment `≤ ξ/μ`, which
  holds because `U − R ≤ ξ`, together with `σ_min ≥ a`. The medoid bound with factor 2 is right:
  the closest sample to the barycentre is within the standard deviation `σ`, and
  `(σ + |m|)² ≤ 2(σ² + |m|²)`. The joint error `Vξ < R²` follows.
- **The aggregated threshold.** I checked each of the five terms of `ξ*` against
  `1/(32K⁶)` for the aggregated index. The binding one is `λs²/(L+s) ≥ (1/K)(1/(16K⁴))/(2K)`.
  The others are `≥ 1/(2K³)`, `1/(8K⁵)`, `1/(K(K+1))` and `1/(20K⁵)`, using `V ≤ 20K³`.
  So `ξ* ≥ 1/(32K⁶)` holds. Note that this `K` is the new geometric index (it bounds `1/μ`, `L`,
  `1/R`, …), not H2's `K`. Under H2 one only has `μ ≥ K_H2^{-4}`. The node says the two indices
  are finite on the same instances and differ by a power. That is correct and stated.

**My rebit example** (`f = sin²θ`, mean (0.2, 0.1)), from the named quantities, not the aggregated
`K` (`r2_threshold.py`):
- **Quantities.** `μ = 1` (the raw ratio is 1.8, capped at 1), `L = 4`, `a = 0.995`,
  `w = 0.3995`, `λ = 0.388`, `b = 1/16`, `d₀ = 1/64`, `V = 55`.
- **Threshold.** With the author's rigorous switch constants (inverse at most 8.46, as a sum of
  absolute entries; Jacobian Lipschitz 300), `R = 4.9·10⁻⁵` and the Newton term binds:
  **`ξ* = 4.4·10⁻¹¹`**. The sharp sampled constants are `‖J⁻¹‖ = 2.17` and Lipschitz at most 10.6
  near the root. They are consistent with 300, which is safe, but not rigorous. With them
  `ξ* = 5.4·10⁻⁷`.
- **The explicit one-time bound of Statement 3** (packing plus LP basis enumeration on the
  circle) is therefore about **10⁶⁷** (2.3·10¹³ additions allowed) with the rigorous constants,
  or about 10⁴⁷ with the sharp ones. In round 1 it was about **10³⁴¹**. These now equal the
  node's own unconditional enumeration bound at ε ≈ 1.4·10⁻¹¹ (resp. 1.7·10⁻⁷). The node's
  claim that the generic setup does not beat the worst case at ε = 10⁻⁶ stands. The crossover
  has moved from about 10⁻⁶⁵ to tolerances people actually request.
- **Actual work.** I reran `rebit_exchange.py` through an import, writing only to scratch, under
  `bin/light` with one BLAS thread. It took 2.9 s and its output is identical to
  `runs/al-smoothed/rebit-exchange.json`. Gaps below 10⁻²…10⁻¹⁰ come at 4, 8, 14, 19 and 24
  additions. The a-posteriori switch validates at 21 additions (own gap 1.72·10⁻⁹,
  `β ≤ 3.80·10⁻⁵`). Repaired widths are 3.06·10⁻⁵, 4.3·10⁻¹⁰ and 2.63·10⁻²⁰. All reproduced.
- **Three cautions on that record,** to be stated as plainly as the node does elsewhere.
  - The width is "repaired upper cost minus the known roof 1/100". The lower side is the analytic
    square `(sin θ − 0.1)²`, not the far certificate of Statement 3, which this run does not
    exercise.
  - Pricing is exact Sturm isolation on a one-dimensional rational price, not a price net.
  - The switch is an a-posteriori Kantorovich test, not the theorem's `ξ*`. With the same
    constants the theorem's threshold (4.4·10⁻¹¹) is *not yet* reached in the 24 recorded
    additions (last gap 5.4·10⁻¹¹). With the sharp constants it is reached at 15 additions.

  So the honest summary is: tens of cuts and two Newton steps in fact; 10⁴⁷–10⁶⁷ in the proved
  bound.

## (2) Do Statements 12–13 now gain anything over the worst case?

They say plainly that they gain almost nothing.
- **Statement 12.** With `A = 7n(D+2)`, the expected work is `(C/σ)·W_ε·ε^{1/(7q)}`: a real but
  small power saving, and only below ε ≈ `(C/σ)^{-7q}`. The preamble says "only `1/(7q)`, where
  `q` … may be large", and table row 12 says the same.
- **Statement 13.** The bound is `(1/ε)^{Aq₀} = W_ε^{7q₀}`. That is worse than the fallback, so
  racing returns `W_ε`. The preamble ("supplies no improvement over the deterministic fallback")
  and row 13 say this. The statement box itself still shows only the bound.
- **Statement 6.** Its first sentence remains the node's real smoothed result: with probability
  `1 − δ`, cost independent of ε beyond tolerance about `(σδ/C)^{6q}`–`(σδ/C)^{7q}`.

## (3) Transfer equality

It is marked not established in the statement, the proof and `dag.md`. It is not proved, and it
should stay that way.

## New issues (all minor)

1. **Exponent bookkeeping, 6 against 7.** Statement 6 says the coarse scale is `(σδ/C)^{6q}` and
   "6q above". Statement 12 uses `h^{-1} = O(K⁷)`, so the cost is equivalent to tolerance `K^{-7}`.
   Both are defensible: the extra power is `Lip f + B`, which is bounded on a compact polynomial
   class. Pick one and say which.
2. **Which `q`.** Statement 12 takes "`q ≥ 1` from Statement 5". But Statement 5's tail is for
   H2's `κ`, while Statement 3 now runs on the geometric index, for which Statement 6, step 1
   says "enlarge `q`". Write "the enlarged `q` of Statement 6".
3. **Statement 13's box.** Add one clause: the bound exceeds `W_ε` by the power `7q₀`, so racing
   gives exactly the fallback.
4. **The rebit record.** Add the three cautions above (analytic lower side, exact Sturm pricing,
   a-posteriori switch), and give the theorem's `ξ*` for this instance (4.4·10⁻¹¹ with the
   record's own constants) next to the observed 21 additions.
5. **H2.** It is still one dense paragraph (carried over from round 1).
6. **`dag.md` row 88.** It still lists "an internal perturbation of degree at most five
   certifies the original input" among the results without the qualifier "no gain over the
   fallback". This is for the orchestrator.

## Independent checks this round

All files are in `scratch/review-al-smoothed-C/`, run under
`bin/light -- env OPENBLAS_NUM_THREADS=1 …`.
- `r2_rerun_exchange.py`: identical rerun of the author's record (above).
- `r2_threshold.py`: `ξ*` and the explicit bound from the named quantities. It also samples the
  Jacobian Lipschitz constant (at most 10.6 at radius 10⁻³; the author uses 300) and finds
  `‖J*⁻¹‖ = 2.17` (the author's bound is 8.46).
- `r2_wootters_field.py`: **Statement 15's field, independently.** For four random full-rank
  entangled two-qubit states (Bell mixed with random noise, `C` between 0.39 and 0.65), I built
  `B` by a Takagi factorisation and formed `W* = F(C)I + F'(C)(H − CI)`. I checked that
  `tr W*ρ = F(C) = E_F` (Wootters), equal to 6 digits. The minimum slack over 300 local searches
  each was −5·10⁻¹⁵ to −2·10⁻¹⁵: nonnegative to roundoff, and the zero is attained. The field is
  a valid optimal lower certificate with a nonempty contact set, as claimed.
- Tests: `pytest test/al-smoothed`, **14 passed** in 4.1 s.

## The two standards

**Elementary.** This is better than in round 1. Statement 2 is now linear algebra a student can
follow: one operator inequality, complementarity, Cauchy–Schwarz. Still undefined on the spot:
the real-arithmetic (BSS) model, `C^{2,1}`, semialgebraic sets and quantifier elimination
(Statements 12 and 13), tubular coordinates (Statement 14), Takagi factorisation (defined in
passing in Statement 15, which is adequate).

**From the Book.** Statement 2 is now the natural statement: the master's own price, one operator
inequality, every active ray localised, clustering. It is shorter than my round-1 sketch, and I
would keep it as is. Statement 3's "polish before the far test" removes the artificial coupling
between the Newton radius and the far margin; that is the right design. For Statements 12–13, I
would still demote them to one remark under Statement 6. Their content is now stated honestly,
but a theorem box whose bound is beaten by the trivial one invites misreading.

**How strong the main result is now.** The node proves that the master's own certified gap,
below an explicit geometric threshold, hands Newton a validated start. From then on every digit
costs a double logarithm, on one reusable far certificate. On the rebit the proved setup bound
is now about 10⁴⁷–10⁶⁷, against about 20 cuts in fact. It is a real qualitative theorem whose
explicit constants still overestimate actual work by dozens of orders of magnitude. The
expected-work corollaries are true but too weak to matter.
