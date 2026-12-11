# Review of mc-fluct — round 1
Reviewer: Claude Opus 5.5 (author: GPT-6.2 Astra)
Verdict: FIX NEEDED

No statement of the node was found false. Every numbered statement I recomputed came out as stated,
and the author's eleven tests pass. The verdict comes from the user-level sentence, which is the
reason the node exists. As written it says more than Statements 3 and 3a prove, in two ways
(major 1), and the description of the gap left open is not the right one (major 2). Both repairs
are short.

**How much of "binding for the entanglement of formation is never a soft instability of mean
field; it is a jump" is proved (my reading, checked below):**

- **Proved, two copies, every support.** At every product of two optimal one-copy pure states
  (contacts), the two-copy test function `G` has no direction in which it decreases at second
  order. Directions that open a new Schmidt component at first order cost `+ℓ t² log₂(1/t²)` with
  `ℓ > 0`. All other directions have a finite coefficient, and it is `≥ 0` (Statement 3, from the
  Gour–Friedland/Ruskai–Yard Hessian bound with the field added).
- **Proved, two copies, under H3 or H4.** Suppose both contacts are nondegenerate (H3), or both are
  square invertible matrices in the active local spaces (H4; flat one-copy directions allowed).
  Then every two-copy vector with `G < 0` is at a projective angle of at least an explicit `R > 0`
  from every product of contacts (Statements 3 and 3a). The radii are tiny: `5.4·10⁻⁷` rad on the
  house state at `c = 0.6`, between `6·10⁻¹²` and `2·10⁻⁷` on the Haar examples (author's run). So
  the "jump" is qualitative.
- **Proved for one degenerate singular family.** On the antisymmetric support the contacts are
  flat and rank-deficient, so H3 and H4 both fail. There the Rényi-2 bound of Statement 5, step 3
  gives a radius `3/256` rad for the von Neumann cost as well. The node does not say this where it
  states the headline.
- **Not proved.**
  (i) Any statement at `n ≥ 3` copies. Binding `b > 0` could first appear at `b_3` with `b_2 = 0`,
  and the node treats only `G = G₂`.
  (ii) A radius at contacts that are flat (H3 fails) and not square invertible (H4 fails). This
  includes every support whose two active dimensions differ, for example Hastings-type random
  supports in `C^k ⊗ C^m` with `k ≪ m`. There the contacts have full Alice rank, the entropy is
  smooth, and only H3 can give the radius.
  (iii) Anything about preparations as opposed to single vectors. The node says this correctly:
  a cheaper preparation can be a small-weight mixture.

The correct sentence for the user is therefore: *"For two copies, a product of optimal one-copy
preparations is never softly unstable for the entanglement of formation. Whenever the one-copy
optima are nondegenerate or square invertible, a cheaper two-copy vector must lie a fixed, if very
small, angle away from every such product. More copies, and flat non-square optima, are open."*

## Blockers

None.

## Major issues

1. **The headline omits "two copies".** The places are the opening paragraph (lines 10–12), "What
   one can tell the user" (line 186), the title of Statement 3, and "Unresolved". Statements 1 and
   7 are stated for `n` copies, but Statements 2, 3 and 3a are stated and proved only for `G = G₂`.
   "Binding for formation cannot start with a negative quadratic mode" is read by everyone as a
   statement about `b`, not about `b₂`.
   *Repair*, either of two:
   (a) Write "two copies" in each of these places, and add `n ≥ 3` to "Unresolved".
   (b) Better: add the `n`-copy statement by induction. Split `n` rungs as `(n − 1) | 1` and apply
   Statement 3, step 2, with the `(n − 1)`-block as one factor. The bound in step 2 needs only that
   the block's finite form is positive semidefinite (the induction hypothesis), not that the block
   is a global minimum. Strictness under H3, and the Hermitian-part argument of 3a, carry over to
   the block. The block is square invertible when its factors are, and a product of stiff contacts
   is stiff by Statement 3. I have not written this out. It needs checking at the singular step 3,
   but I see no obstacle.

2. **The gap is described as "general degenerate, rank-deficient contacts" (lines 102, 186, 447),
   which is not its shape.** Hypothesis H4 fails in two different ways, and they behave
   differently.
   (a) *Alice's reduced state is singular* on Alice's active space. Then new Schmidt components can
   open. In every generic singular case I built, the only directions with a finite coefficient are
   the product directions, so the two-rung normal block is entirely `t² log` stiff and nothing is
   at stake (my `stress3.py`: the kernel of `ℓ` at two rungs is exactly `E_a⊗b ⊕ a⊗E_b`).
   (b) *Alice's reduced state is full rank but the matrix is not square* (Bob's active space is
   larger). The entropy is smooth, there are no log terms, and the strictness argument of 3a fails,
   because the padded Schmidt levels are zero. This is the case relevant to Hastings' supports.
   Line 447 covers (b) implicitly, through "after padding the Schmidt matrices to squares". But
   line 186, the sentence meant for the user, says "rank-deficient", and a reader takes that to
   exclude a full-rank `3×4` matrix.
   *Repair*: state the gap as "contacts that are flat and not square invertible in the active
   spaces", say that (b) contains every support with unequal active dimensions, and say that in
   case (a) generic directions are log-stiff. Also record the positive case of Statement 5, step 3,
   next to the headline.
   For what the numerics are worth, I tested six spin supports in the gap (`spin.py`, below):
   - In none of them did I find a flat normal mode.
   - In the four of type (b), the only zero modes of the two-rung form are the four
     orbit directions, so the normal block is strictly positive.
   - In all six, the two-copy global minimum equals twice the one-copy one.
   So case (b) may well be closable.

## Minor issues and nits

1. **Statement 1 is mc-meanfield Statement 6 (accepted)**, with the same proof and the same source:
   Pomeransky, Eq. (31) for the contact equation, Eqs. (45)–(46) for the sum field. Both
   directions are correct (checked step by step). The advisor asks what happens when the optimal
   field is not unique. The node's answer is right and should be said in those words: the
   normalized field `H = W + e(W)I` is *unique on V*, because the contact equation `Hz = Π_V D(z)z`
   fixes `H` on the atoms of any finite optimal ensemble, and these span `V`. So the question does
   not arise. *Repair*: cite mc-meanfield Statement 6 for the equivalence. Keep only what is added
   here: uniqueness, "every product of contacts is a critical zero", and different targets on
   different sites (used in Statement 8).
2. **Statement 3: name the old parts exactly.** The paragraph at line 147 states the relation
   correctly. Gour–Friedland's Theorem 5 covers two nondegenerate minima, or one nondegenerate
   and one degenerate; Ruskai–Yard's field is of a special form; Statement 3 uses Gour–Friedland's
   *proof*, not their theorem. I checked each of these in the PDFs. Two things should be added.
   (i) The inequality of step 2 is already printed as Ruskai–Yard, Eq. (45): the same bound, with
   weights `|ξ_j|²` and phase-averaged one-site terms. Adding the field is the step Ruskai–Yard call
   a "straightforward corollary" for their Theorem 9, since field terms are additive and
   phase-invariant.
   (ii) The regularization in step 3 follows Gour–Friedland §IV (Theorem 7, Lemmas 8–9) and
   Ruskai–Yard §6.2.
   With those added, the account is: Statement 3 is Gour–Friedland/Ruskai–Yard with an arbitrary
   Hermitian field, which is new but short. Statement 3a, strictness when *both* contacts are
   flat, is a genuine extension. The explicit radii are new.
3. **Statement 3, step 3, is too dense to check line by line.** Examples: "the projected sphere
   gradient tends to zero by the continuous first derivative in amplitudes"; "transported product
   and normal frames have bounded first derivatives". I checked the structural facts: `ℓ = 0`
   forces `y₁ ∈ E_a`, `y₂ ∈ E_b`, `z ∈ E_a ⊗ E_b`; `E_a ⊥ a_δ` exactly; the entries between two
   vanishing levels are `O(δ)` and the divided differences are `O(|ln δ|)`. The argument goes
   through. It should be written as numbered sub-steps, with the sentence "as in Gour–Friedland
   §IV".
4. **Statement 4, step 2: "can falsely diagnose an instability"** is shown only as
   non-stationarity of the sum field on the house disc at `p = 2`. Additivity of the order-2 roof
   for two copies of the house state is not known, so no *false* diagnosis is exhibited. Say
   instead: "for Rényi costs `G < 0` with the sum field does not imply binding; the jet-fitted field
   of step 1 must be used".
5. **Statement 4, QED (the soft example): add its threshold.** I rebuilt the example. It also
   answers the brief's threshold question on a second support. With `ρ = (P_u + P_v)/2`,
   `v` of Schmidt rank 3, the local coefficient is `p/((p−1) ln 2) − 2 log₂ 3`. It is negative
   exactly for `p > p* = 2 ln 3/(2 ln 3 − 1) ≈ 1.835`. The one-rung field `log₂3 · P_v` stays
   supporting while `p/(p−1) ≥ ln 3`, that is for `p ≤ ≈ 11.1` (grid check at
   `p = 1.5, 1.8, 1.9, 2.5, 4, 10`). So on this support there *is* a finite soft threshold, while
   on the antisymmetric support there is none. Worth one sentence: the lead "smooth costs can go
   soft" holds on some supports and fails on others.
6. **Statement 6, step 3: wrong equation number.** Nam–Seiringer Eq. (11) is the bound
   `H ≥ η′N₊ − C`. Nondegeneracy is their Eq. (10). The limit `lim(µ_ℓ(H_N) − N e_H) = µ_ℓ` in
   Theorem 4 is an unnumbered display. Cite "Theorem 4 (non-degeneracy as in Eq. (10))". Everything
   else in Statement 6 is at its true strength. It claims only convergence of finite matrix entries
   for the polynomial lift, and explicitly no Bogoliubov theorem for the entropy.
7. **Statement 2: the hypothesis is larger than needed.** It says "Let `x` be a product of two
   contacts". The expansion holds at every unit `x`; only "zero total linear term" uses contacts.
   Also, "This corrects the proposed rank-opening rule" should say *which* lead. The brief's lead
   (ii), "rigid against every direction that adds a new Schmidt component", is false as stated:
   only first-order openings (`ℓ > 0`) are rigid. Say so as a corrected lead.
8. **Statement 5: say the p = 1 consequence.** Step 3 gives the von Neumann radius on the
   antisymmetric support, a flat and singular case outside H3 and H4. It belongs in the headline
   paragraph (see major 2).
9. **Elementary standard: undefined notions.** These are not majors, since each appears in one
   proof step:
   - Hermite interpolation with repeated nodes, its remainder, and Newton divided differences
     (Statement 3, step 4). One sentence with the formula `f − P = f^{(N)}(ξ)/N! · ∏(s − s_i)^{m_i}`
     would do.
   - "Canonical linear Hamilton equations" (Statement 6, step 2). Say "the frequencies are the
     positive `ω` with `det(A − ω J) = 0` for the real quadratic form `A` and the standard
     symplectic `J`; one-mode example given".
   - "Concurrence" (Statement 4, step 2, and "What was checked"). Give `c = 2|det Z|`.
   - "Toeplitz quantization" is glossed in a parenthesis, which is fine.
10. **Register.** The opening paragraph is good. The proofs of 3 and 3a are far denser than the
    house reference (`rebit/summary.md`). For the account, the content of Statement 3 needs a
    picture: the two-rung tangent split into "change one rung" (one-copy costs) and "change both
    rungs" (the interaction), with the house numbers of Statement 9 as the example.
11. **Unresolved, line 447:** "The claim that any new Schmidt component costs a quadratic logarithm
    fails in Statement 2". Name it as the brief's lead (ii) (see minor 7).

## The two standards

**Elementary.** See minor 9. Beyond those, the node defines on the spot what it uses: signed
dilation, divided differences of a matrix function, phase average, projective angle, the
`(t)`-norm, ordered characteristic functions, Hartree functional, compact resolvent.

**From the Book.** The natural statement is the following, and the node nearly has it:

> At a product of contacts the two-copy Hessian splits into "change one rung" (the two one-copy
> Hessians) and "change both rungs". The second block is bounded below by the phase-averaged
> one-copy Hessians, weighted by the squared Schmidt coefficients between the rungs.

Everything else follows: no soft mode; strictness under H3; the 3a strictness from the phase
asymmetry `Φ(r) − Φ(−r) = 4r ln r/(r² − 1) > 0`; the radius by Taylor's theorem. I would put this
displayed inequality first, credited to Gour–Friedland and Ruskai–Yard, with the house numbers as
its example. In the house case the "change both rungs" curvatures are
`2k − 2/ln 2` (real amplitude) and `2k` (imaginary amplitude). The phase-averaged one-copy
value is `k − 1/ln 2` per rung, so the bound gives `2k − 2/ln 2`. The bound is therefore
attained on real directions and strict on imaginary ones. After that, put 3a's strictness as the
one new idea. Statement 1 should be cited from mc-meanfield, not reproved. Statement 9 is
well chosen and correct.

## Where the node disagrees with the brief's leads, who is right

- Lead (i), "if mean field is always stable, binding can only be a jump": the node is right that
  at two copies the product is never softly unstable for formation, and that under H3/H4 binding
  is at a positive distance. It is silent on `n ≥ 3` (major 1).
- Lead (ii), "the infinite slope makes mean field rigid against every direction that adds a new
  Schmidt component": **false as stated, and the node is right.** The direction `Z = |0⟩⟨0|`,
  `Y = (|0⟩⟨1| + |1⟩⟨0|)/√2` adds a Schmidt component of weight `t⁴/4` (checked: `2.4998·10⁻⁹` at
  `t = 0.01`) with no logarithmic term. Only first-order openings are rigid. The second half of
  (ii), "for p > 1 mean field can go soft", is right on some supports: the rank-two example, for
  `p > 1.835`. It is wrong on the antisymmetric support for every finite `p`.
- Task item 3, the "stability threshold": **on the antisymmetric support there is none at finite
  p, and the node is right.** Binding sets in by a jump, at or below the pairing crossing
  `p = 4.7823, 3.3979, 2.9346, 2.7024` for `d = 3, …, 6`. Meanwhile the product is a strict local
  minimum modulo its orbit at every finite `p`, and is unstable at `p = ∞`.
- Lead (iii), Gour–Friedland "looks like (i)": the node's reading is right. Their theorem is about
  a constant field. Our statement uses their proof, as Ruskai–Yard do for their relative-entropy
  field (minor 2).
- Brief, Hastings: "no explicit violation has ever been found". The node correctly updates this
  with Shou–Gorshkov (arXiv:2609.23946v2, local copy read). It is an explicit, non-random channel
  `Φ` with `2H_min(Φ) − H_min(Φ⊗Φ) > 3/17 179 869 184` for *identical* uses (Theorem 1.1, Prop.
  4.3 with the input `Ω_d`). By the marginal argument of Statement 8 this gives `b₂ > 0` directly at
  `τ = Φ`'s support state, with no flag.

## Dependencies assumed

From accepted nodes:
- rf-duality: existence of an optimal field; the contacts carry every optimal ensemble.
- rb-formation, Statements 1 and 4.
- qb-formation, Statement 3.
- bo-lift, Statement 2.
- bo-twobody, Statement 2.
- bo-limits, Statement 3.
- mc-meanfield: Statement 4 (flag, `Δ/4`), and Statement 6, which is the same as mc-fluct
  Statement 1.
- sh-reference, flag construction.

From the draft mc-renyi: only its data in `runs/mc-renyi/`. Statement 5 proves its own symmetry
reduction (I checked irreducibility: the commutant of `U⊗U` on `Λ²C^d` is one-dimensional for
`d = 3, 4`).

mc-ladder is not cited.

## Checked (what I verified and how)

All my code is in `scratch/review-mc-fluct/` and shares nothing with `src/mc-fluct/`. Outputs are
in `*.out` next to each script. Every script was run from the repository root as
`bin/light -- .venv/bin/python -B scratch/review-mc-fluct/<script>.py`. Each script's
docstring gives its exact command.

- **Author's tests:** `bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider
  test/mc-fluct` gives 11 passed in 2.3 s. They test mathematics: closed forms on the house, the
  late-opening example, multiplicities against the projected Gram matrix, and finite differences.
- **Statement 1:** checked by hand, both directions, and the uniqueness of `H`. Pomeransky's
  Eqs. (31), (33)–(34), (45)–(46) are read and quoted correctly.
- **Statement 2 (`expansion.py`).** Random rank-4 products `a⊗b` (each factor rank 2, `3×3` and
  `3×4`) with generic directions and with `ℓ = 0` directions. The coefficient is obtained without
  the node's formula: the large eigenvalues are differenced as a smooth function, and the small
  eigenvalues are taken exactly. Results:
  - The smooth part agrees with the node's dilation formula to `3·10⁻⁹`.
  - The small part converges to `ℓ t² log₂(1/t²) − t² Σ ν log₂ ν`, with an `O(t)` correction
    (error `1.6·10⁻³` at `t = 2.5·10⁻⁴`, halving with `t`).
  - The total finite coefficient agrees to `2·10⁻⁵`.
  - The sign of the log term is positive (`ℓ > 0`), and the qubit case gives `ℓ = 1` and
    `1/ln 2`.
  - The late-opening example gives weight `t⁴/4`.
  - `fullrank.py`: the full-rank formula in the QED step agrees with finite differences to
    `6·10⁻⁸` (three random `3×4` cases with random fields).
- **Statements 3 and 3a (`gfcheck.py`).** The rank-3 two-qubit support with a circle of contacts
  was rebuilt from the node's description. Results:
  - The field is supporting: the least slack over 150 starts is `1·10⁻¹⁵`.
  - At `z₀⊗z_φ` the product–normal block entries are `≤ 4·10⁻⁵` (finite-difference noise).
  - The normal block has `μ = 2.852 > 0`, although each one-copy Hessian has a zero mode.
  - The Gour–Friedland bound holds on 200 random normal directions, with a margin of at least
    `0.30`.
- **Statement 3 at singular points (`stress3.py`).** Rank-2 critical points `a` in random
  4-dimensional supports in `C³⊗C³`, with fields built to make the one-copy form stiff or exactly
  flat. In the stiff run, one of the two is a strict local minimum but not a global one, so this
  tests the local algebra of steps 2–3, not contacts. Results:
  - The two-rung `ℓ`-kernel has real dimension 8, all of it product directions.
  - The finite form equals the direct sum of the one-copy forms, and is `≥ 0`.
  - In the flat construction the zero modes are one-copy cubic directions, so `a` was not a
    minimum and that run is not a valid test. This is reported, not used.
- **Spin supports (`spin.py`).** `V` is the spin-`J` part of `j₁⊗j₂`, the contact is the
  highest-weight vector, and the contacts are flat orbits. There are seven cases:
  - Non-square with full Alice rank, case (b) of major 2: `(½,1,½)`, `(½,3/2,1)`, `(1,3/2,½)`,
    `(1,2,1)`.
  - Singular, case (a): `(1,1,1)` (this is the `d = 3` antisymmetric support) and `(1,3/2,3/2)`.
  - Square invertible, a check of 3a: `(3/2,3/2,1)`.

  Results:
  - The two-rung finite form is positive semidefinite in all seven (least eigenvalue
    `≥ −2·10⁻⁵`).
  - Its zero modes are the orbit directions, which are product directions. For `(1,1,1)` all
    eight product directions are flat, because `s ≡ 1` on `V`. My orbit test used only the
    `SU(2)` generators, so it reports them as "not in orbit".
  - A multistart gives `min_{V⊗V} s = 2 min_V s` to `10⁻¹⁴` in all seven cases. This is
    numerical, not certified.
- **A consistency test of 3a (`alice_symmetry2.py`).** Suppose `V` and `H` are invariant under
  a phase `e^{iθG}` acting on Alice alone, and a square-invertible contact `a` mixes the two
  weights of `G`. Then the curve `exp(it G₁⊗G₂)(a⊗b)` keeps `G` exactly zero. Its tangent has
  the normal component `i(Ga − ma)⊗(Gb − m′b) ≠ 0`, which contradicts 3a's strict normal block.
  So 3a predicts that such contacts never exist. I searched 60 random supports of this kind
  (Alice `C²⊕C²`, `V = V₊⊕V₋`, block-diagonal `H`; 120 starts each). None had a global minimum
  that mixes weights and is invertible. This is consistent with 3a; a found example would have
  refuted it. My earlier, smaller version (`alice_symmetry.py`) only gave product minima and
  tests nothing.
- **Statement 9 (`gfcheck.py`, part B).** All six curvatures at all four products, for
  `c = 0.25, 0.6, 0.9`, agree with the table. The error scales as `h²`: `9·10⁻⁶` at
  `h = 10⁻⁴` for `c = 0.25`. The half-Hessian is diagonal in the table's axes to `3·10⁻⁵`.
- **Statement 5 (`antisym.py`).** At `d = 3, 4`, finite differences on the full real tangent
  (16 and 70 directions) for `p = 1.5, 2, 3, 6, 20`:
  - The eigenvalues divided by `p/((p−1) ln 2)` are `{0, ½, 1}` with complex multiplicities
    `(4, 4, 0)` and `(8, 16, 11)`, as in the table. At `p = 1.5`, `d = 4`, two eigenvalues are off
    by more than `2·10⁻³`; this is finite-difference error, since `|u|³` is not `C³`.
  - The `ℓ`-form at `p = 1` has the same multiplicities.
  - At `p = ∞` the largest Schmidt probability is `1/4 + 2.500·10⁻⁵` at `t = 0.01`, as the node's
    closed form gives.
  - Purity is `≤ 1/4` on 2000 random rays at the radius `3/256` rad.
  - The pairing spectrum agrees with the node to `4·10⁻¹⁶`. Its crossings of two bits are
    `4.782311240, 3.397945188, 2.934648824, 2.702436626`, equal to `trial_threshold_closed` in
    `runs/mc-renyi/twocopy_d{3..6}.json` to 9 digits. The laboratory's first grid point with
    `b2_lo > 0` is `4.8073, 3.4229, 2.9596, 2.7274`, just above each crossing. Its
    `hess_min_normal` at `p = 2` is `2.885`. That is the full second derivative, twice the node's
    least normal half-Hessian value `½ · 2/ln 2`, so it is consistent with the node.
    `runs/mc-renyi/` has uncommitted changes by its author (last commit `5b34de7`). I re-read the
    four thresholds in the working tree at the end of this review; they are unchanged to
    `10⁻¹⁴`.
- **Statement 4 QED (`soft.py`).** The atoms and weights were coded from the node's words. The mean
  equals `ρ⊗ρ` to `3·10⁻¹⁷`. The saving at angle 0.05 is `1.761232·10⁻⁴` bits per pair; the local
  prediction is `1.783·10⁻⁴`, converging as the angle decreases (`7.1106·10⁻⁶` against
  `7.1141·10⁻⁶` at 0.01). The one-rung field is supporting (grid of 20001 weights).
- **Five numbers against `runs/` (author's `runs/mc-fluct/checks.json`, commit `739efb1`):**
  1. The largest second-difference error `3.65·10⁻⁵` is `haar-2-0`, `3.6489·10⁻⁵`. ✓
  2. The wedge agreement "within `4·10⁻⁷`" is a maximum of `3.13·10⁻⁷`. ✓
  3. The soft saving `1.7612·10⁻⁴` is `1.761232·10⁻⁴`, and I reproduced it. ✓
  4. The multiplicities table for `d = 3..6` matches, and I reproduced `d = 3, 4`. ✓
  5. The pairing crossings in the table match. ✓
  Also: the house normal minimum `5.0394 = 2k − 2/ln 2` at `c = 0.6` matches my value. The
  laboratory's purity bounds `1/4` (`d = 3, n = 2`) and `9/34` (`d = 4`) are as quoted
  (`runs/mc-renyi/ppt_lp.json`).
- **Citations read by number in the local copies:**
  - Gour–Friedland: Lemma 4 (Eqs. 20–22), Lemma 6 (Eqs. 29–30, equality iff `r = s`), Theorem 5,
    §IV.
  - Ruskai–Yard: Theorem 2, Eq. (45), §6, Eqs. (52)–(53), Theorem 9.
  - Pomeransky (above).
  - Nam–Seiringer: Eq. (1), Eq. (5), Theorem 4. The node's "Eq. (11)" is the wrong number
    (minor 6).
  - Deleporte: Definition 1.4, Theorems A and B.
  - Goderis–Verbeure–Vets: Theorem 3.1, Proposition 3.2.
  - Kahn–Guţă: Theorems 4.3 and 4.4.
  - Guţă–Kahn: Theorem 1.1.
  - Datta–Leditzky: Definition 5.17, Theorem 5.19. Formula and sign as quoted.
  - Belinschi–Collins–Nechita 2010: Eq. (18), Theorem 5.2.
  - Belinschi–Collins–Nechita 2013: Prop. 2.2(5), the formula for `a*` with `u = 1/k`, Eq. (6),
    Theorems 2.4, 5.2, 6.2 (Eq. 57), 6.3 (`k ≥ 183`, Eq. 58).
  - Collins–Nechita I: Theorem 6.5. Collins–Nechita II: Theorem 5.2.
  - Grudka–Horodecki–Pankowski: Proposition 1.
  - Shou–Gorshkov: title, authors, arXiv:2609.23946v2, Theorem 1.1, Props. 4.2–4.3. The file is the
    paper it is said to be.

**Not checked:**
- Gour–Kemp Theorem 1.
- The node's statements about bo-lift and bo-twobody beyond their accepted rows.
- The explicit radius of Statement 3, step 4, as a number. I checked the logic, not a computed
  `R_x`.
- The constant `C` of 3a against a numerical third derivative. I checked it by hand: trace norms
  `2^j`, the resolvent bounds `1/m` and `1/m²`, the term `24/m`.
- Novelty of the rank-two soft example against the Rényi-roof literature (no search was made).
