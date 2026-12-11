# Review of mc-free — round 1
Reviewer: Claude Opus 5.5 (Anthropic), as the other provider to the author (GPT-6.3 Astra)
Scope: Statements 1–9 and 5a of `nodes/mc-free.md` **at commit 5eabfb3** (`git show 5eabfb3:nodes/mc-free.md`,
saved as `scratch/review-mc-free/node-5eabfb3.md`), with `src/mc-free/{free,words,report}.py`,
`test/mc-free/test_free.py`, `runs/mc-free/{prices.json,words.json,tables.md}`. Part 2 and the `part2*`
files are not reviewed.
Verdict: **FIX NEEDED** (no blocker; two major issues, both wording: what is old is not called old
where it appears, and two notions carry proof steps undefined; the mathematics checked out)

**No statement was found false.** Every step of Statements 1–4 was re-derived by hand, and the key
identities of Statement 3 and the thresholds of Statement 4 were checked by independent code (below).

## Blockers

None.

## Major issues

**1. What is old is not called old where the reader meets it (headline, Statements 2, 3, 4).**
The node's own "Closest prior results" section is accurate, but the headline and the statements present
as the node's discovery a mechanism and a threshold that are in the literature, and the user's bar
(`NORTHSTAR.md`) makes this the point that matters. Precisely:

- *Statement 2 is a known theorem.* Its finite assertion is the theorem of Vidal–Dür–Cirac
  (`refs/vidal-2001-…`, the Theorem, Eq. (12), for every partner `σ_ab`, proved by Eqs. (13)–(21)): if tracing out Bob is an
  entanglement-breaking channel on the support, formation is additive with every partner and
  `E_C = E_F`. Zhao–Chen Lemma 3 restates it; Shor (`refs/shor-2002-breaking-…`) is the channel version.
  The limiting assertion is the same proof (VDC Eq. (21), measure the first site, strong
  subadditivity) run on the word Hilbert space and read in dual form. The node cites VDC inside the proof,
  but the title ("The price test can use a measurement outside the algebra") and the absence of a
  "known" label make it read as new. The only new point is that the measurement may live on the
  Hilbert space of the limit rather than in its algebra, which costs nothing in the proof.
- *Statement 3: the threshold is not a coincidence with Fukuda–Nechita; it is their threshold.* The
  operator `D = I + Σ a_i ⊗ T_{a_i}` of the necessity step equals `k Σ e_ij ⊗ T(e_ji)`, that is `k`
  times the partially transposed Choi matrix of the limiting map (PPT of a map and of its adjoint are
  the same property), i.e. the limit of the object of Fukuda–Nechita Theorem 10.1
  (`refs/fukuda-2014-…`, §10.1). The node's lower edge `1 − 2t − 2√((k²−1)t(1−t))` equals
  `k(2φ⁻(s,t) − 1)` with `s = (k+1)/(2k)`, which is exactly FN Eq. (10.2) (I checked the algebra; see
  Checked). So the "only if" half is FN Theorem 10.1 moved to the limit (the alternating chain is a
  short independent proof of the edge, which is worth keeping). What is new, as far as I could find, is
  the "if" half: an explicit measure-and-prepare decomposition of the *limiting* map all the way to the
  PPT threshold. Said plainly: **in the large-dimension limit, the random channel is
  entanglement-breaking exactly when it is PPT.** At finite size, FN give PPT below `t_P`;
  entanglement breaking there is not known (and PPT channels are not known to have additive formation).
- *Statement 4 is the old mechanism with a standard large-N certificate.* For `t < t_F` the support is
  entanglement-breaking at finite size, by the uniform measure-and-prepare criterion `T_P ≥ I/(k+1)`
  (the criterion behind Nechita 2018 Prop. 7.1 Eq. (5), which rests on the entanglement-breaking
  threshold `1/(k+1)` of the depolarising channel, quoted there from Horodecki–Horodecki 1999; the node's version tested only on product vectors is slightly weaker as a
  hypothesis and is correctly compared) or, for `k = 2`, the six-effect Pauli measurement. The edges
  come from FN Prop. 2.9 and Collins–Male Theorem 1.4. Then `E_C = E_F` is VDC, and `E_F → f_1` is
  Statement 1. The genuinely new inputs are (a) the observation that Haar-random supports of fixed small
  fraction are entanglement-breaking spaces at large size, and (b) Statement 1.
- The headline's second paragraph ("The reason is a way of reading the input …") names the mechanism
  without its name.

*Repair (wording only; no mathematics changes):*
(i) In the first paragraph, after "saves zero entanglement per copy": "The mechanism is the known one:
in this range the random support is entanglement-breaking (tracing out Bob can be replaced by a
measurement followed by a preparation), and Vidal–Dür–Cirac (2002) showed that such supports have
`E_C = E_F`. What is new is that Haar-random supports of a fixed small rank fraction are of this kind,
and that their formation has a deterministic limit."
(ii) Statement 2: label "Known (Vidal–Dür–Cirac, Theorem, Eq. (12), proof Eqs. (13)–(21)); the limiting form is the same
proof on the word space."
(iii) Statement 3: replace "The same number appears in …" by "`D ≥ 0` is the positivity of the partially
transposed Choi matrix of the limiting map; its lower edge is `k(2φ⁻ − 1)` of Fukuda–Nechita Eq. (10.2),
so the necessity half is their Theorem 10.1 in the limit. The sufficiency half, an entanglement-breaking
decomposition of the limiting map up to the same threshold, is new here." and retitle, e.g.
"In the limit, entanglement breaking and PPT have the same threshold".
(iv) Statement 4: one sentence: "the cost statement is Vidal–Dür–Cirac applied to a support certified
entanglement-breaking by the eigenvalue edge."
(v) Closest prior results: add FN Theorem 8.4 with Remark 10.2 (in the same range `t ≍ k⁻²` the random
channels are almost additive for minimum output Rényi entropies, `p ∈ [0,2]`), the closest prior
statement about this regime, and Hayden–Leung–Winter Table I, where `E_F (=* E_C)` for random states is
conditional on additivity (the `*`), so their cost statements are conditional and in a different
regime (`d_A, d_B → ∞`).

**2. Elementary standard: two notions carry proof steps without a definition.** (`REVIEWER.md` makes
each a major issue; both repairs are one or two sentences.)
- *The law of two free projections* (Statement 4, step "linear-measure": "The free two-projection law
  in Fukuda–Nechita Prop. 2.9 … has top support point `1 − x_-(t)`"). The reader is not told what law
  this is. Say: "if `q` is a projection of trace `s` and `p` an independently, uniformly rotated
  projection of trace `t`, the eigenvalues of `pqp` on the range of `p` have, as the size grows, the
  law of FN Eq. (2.27); its support is `[φ⁻(s,t), φ⁺(s,t)]`, plus atoms at 0 and 1 when the ranges are
  forced to meet. For `t < 1/k` and `s = 1/k` there is no atom at 0." The same sentence serves the
  `k = 2` step (sum of three free projections, FN Eq. (2.29)).
- *"Contact vector", "contact preparation"* (Statement 1 QED; Statement 5a, step
  "bounded-contacts"). Say: "an atom of an optimal preparation; on it the optimal price and the entropy
  bill agree, so the price acts on it as `J*((−log₂ σ_v) ⊗ I)J`".

## Minor issues and nits

1. **The Fock-space picture deserves its own statement.** The best mathematics of the node is hidden in
   the first step of Statement 3's proof: the trace space of the limiting one-site algebra is the full
   Fock space over the traceless `k × k` matrices, and `T_a = pap` acts as
   `√t (create a + annihilate a)` on the vacuum, `c (create a + annihilate a) + t L_a` on longer words
   (`c = √(t(1−t))`, `L_a` multiplication on the first letter with the scalar removed). It is used again in
   Statements 5a and 6 and in Part 2. State it once, displayed, with the qubit example (three Pauli
   letters, a ternary tree).
2. **Statement 1, step "net-lower": passing nested positive parts to the limit** is one sentence. It is
   correct, but the reason should be given, and there is a two-line one: only traces are needed, and
   `X ↦ X₊` is 1-Lipschitz in the normalised Hilbert–Schmidt norm (`τ((X₊−Y₊)²) ≤ τ((X−Y)²)`), while
   polynomials are Lipschitz in that norm on operator-norm balls (`‖AZB‖₂ ≤ ‖A‖‖Z‖₂‖B‖`). Replacing each
   positive part by a polynomial within `ε` then costs `O(ε)` in every trace, uniformly in `m`.
   (The operator-norm route also works but needs the outer approximants chosen before the inner ones.)
3. (Moved to major 2.)
4. **The Bell comparison after Statement 4** is a claim with a proof but no number; give it a number or
   call it a remark, and say that it concerns the conjugate pair `V ⊗ V̄` (Belinschi–Collins–Nechita
   Theorem 6.2), not two identical copies. (Checked: both inequalities hold for `t ≤ t_P ≤ 1/(2k²)`.)
5. **Statement 4, last sentence of the statement**: add that at finite size Fukuda–Nechita give PPT up to
   `t_P`, so the open interval `(t_F, t_P]` is exactly "PPT but not known to be entanglement-breaking".
6. **Statement 6** treats complex-linear automorphisms only. Complex conjugation of the letters
   (`T_a ↦ T_{ā}`, antilinear) also maps prices to prices and preserves the trace; it is a symmetry of the
   problem. It does not change the conclusion (both `B` and `C` are invariant under it, by the same
   basis-change argument), but the statement "exhaust the price symmetries" should say "complex-linear".
7. **Statement 7's lower bound** `S(B) − S(AB)` (minus the conditional entropy) is the standard
   concavity bound on formation; say "known", one line.
8. **Statement 5, gap bound.** Correct, but note how weak it is: of order `R_K²/(n² log(1/η))`; a reader
   should not take it as the size of a possible binding.
9. **Register.** The proofs are complete but compressed: several sentences each carry a nontrivial step
   ("Positivity follows from compression, or by testing on word vectors and taking finite matrix
   limits"; "Use the price approximants in Statement 5 and clip their eigenvalues"). Far from the register
   of `rebit/summary.md`. The headline paragraph is good; the rest would benefit from one picture (the
   tree of words with the parent-and-children block) and from splitting long paragraphs.
10. Statement 1's sentence "A pure state would mean a rule admitting no nontrivial probability split …
    Finite lists here can use arbitrary states" should say why mixed atoms are harmless: splitting a mixed
   atom can only lower the bill, by concavity of entropy.
11. `src/mc-free/words.py` names `t_P` "spatial"; the node calls it the partial-transpose threshold.
    Rename. (Curiosity, worth a footnote: `t_P(3) = t_L(2) = (3 − 2√2)/6` exactly.)

## The two standards

**Elementary.** Defined on the spot, adequately: free (with the two-letter example), C*-algebra (by the
diagonal-bit example), faithful trace, weak closure (by matrix elements), automorphism, entanglement
breaking, free cumulants and non-crossing partitions, δ-net, conditional entropy. Used without
definition: the free two-projection law and "contact" (major 2, both carry proof steps); "Haar" (H1
says "uniform (Haar) unitary", enough); "strong subadditivity" (named, cited and used in the plain form
"conditioning can only lower conditional entropy", acceptable); "partial transpose" in Statement 3 is
described only as "transposing one set of indices of the channel matrix" (acceptable once major 1 (iii)
is applied).

**From the Book.** The natural statement of Statement 3 is the one in major 1 (iii): *in the limit,
entanglement breaking = PPT, with the explicit measurement on parent-and-children blocks*; together with
the Fock-space description (minor 1) it explains in one picture why the threshold is a 2 × 2 determinant
on both sides. Statement 2 should be stated as VDC's theorem and its limiting form, not as a new
principle. Statement 4's proof is already short. I see no shorter proof of Statement 1; the node's own
Statement 5a (a single bounded optimal price for `t < 1/k`) could be moved before Statement 2 so that
Statement 3's "the sums of this one price attain the block optima" reads as the main corollary.

## Who is right where the node disagrees with the advisor's leads (`waves/wave-06-tasks/mc-free.md`, above Part 2)

- *Lead 1 (completion; "pure states must be replaced by something").* Node: bounded prices in the norm
  closure give the value; square-integrable prices give the same value and attain it; atoms need not be
  pure (any states). **The node is right**; mixed atoms are harmless by concavity (minor 10).
- *Lead 2 (the fixed-point algebra is functions of Bob's `Tr_A P`; a one-variable problem).* Node,
  Statement 6: the symmetries are local Alice unitaries and site permutations; the invariant algebra
  contains two non-commuting elements `B` (the compression of `k I ⊗ Tr_A p`, minus `I`) and `C`, so
  symmetry alone cannot reduce the price to a function of `B`. **The node is right**; I confirmed
  `[B, C] ≠ 0` in my own Fock-space code. The node correctly leaves open whether the optimal price
  happens to be a function of `B`.
- *Lead 5 (the sphere integral is governed by the spectral density of `C_K − H`).* Node: false as
  stated — `X = I` and `X = I − |1⟩⟨1|` have the same limiting moments but the spherical integral at
  radius `βr` has exponent `−β` versus `−1 − ln β` (`β > 1`). **The node is right** (checked by hand:
  `1 − |v₁|²` is Beta(`r−1`, 1), and the Laplace maximum of `ln u − βu` is at `u = 1/β`). The lead is
  false; the strongest true statement is the node's Statement 8 (cooling with the mean held fixed,
  uniform in input rank).
- *Lead 6 (can the Gaussian tail supply the uniformity in `n`?).* Node, Statement 7: no — concentration
  controls fluctuations, the obstruction is in the means, and the exact equivalent condition on the means
  is stated; the toy array `min(n, m)` shows fixed-`n` limits do not determine the cost limit. **The
  node is right.**
- *Lead 3 (an explicit worst two-site field).* Not reached at 5eabfb3; Statement 5 reduces it to the
  trace test `R_K` (moved to Part 2). No disagreement.

## Does the node meet the user's bar?

The bar (`NORTHSTAR.md`, 2026-12-11): "an application of rigorous large-N theory that delivers a
nontrivial statement about E_C".

**The claim to judge:** "`E_C` of a Haar-random flat state tends to a positive deterministic limit
`f_1(k,t)`, equal to its limiting one-copy formation, for `t ≤ t_F`." It is true, proved, unconditional,
and about `E_C` (Statement 4, with Statement 1). It uses rigorous large-N input (strong convergence of
the extreme eigenvalue of a compressed projection; the free two-projection law).

**My judgement: it meets the letter of the bar and not its spirit.**
- The large-N theory enters only to certify that the random support is entanglement-breaking. After
  that, `E_C = E_F` is the 2002 theorem of Vidal–Dür–Cirac. A referee would call "no binding on an
  entanglement-breaking support" expected.
- The range is small and far from where anything can go wrong: `t ≤ 0.0459` for a qubit, `t_F = t_L ≈
  1/(4k³)` for large `k`, whereas the Bell-input violation of additivity of the minimum needs
  `k ≥ 183` (Belinschi–Collins–Nechita Theorem 6.3) and, at `k = 183`, a fraction near `0.11`. In
  this range every output is close to maximally mixed.
- `f_1` is not computed; the theorem identifies the limit of `E_C` with the limit of `E_F`, not with a
  number.
- The larger interval `t ≤ t_P` of Statement 3 is a statement about the limiting `f_n` at fixed `n`, not
  about `E_C` (the node says so).

**What is genuinely new and good:** the full-Fock-space model of the limit, and the theorem that the
limiting random channel is entanglement-breaking exactly up to the PPT threshold of Fukuda–Nechita
(Statement 3). That is a clean result in random-matrix quantum information in its own right. Its
consequence for `E_C` is blocked by the missing uniformity in the block length on `(t_F, t_P]`; closing
that gap (finite-size entanglement breaking up to `t_P`, or a uniform-in-`n` transfer) would make the
cost statement reach the PPT threshold, which would be a better headline, though still within the
entanglement-breaking mechanism.

**Closest prior statements found** (read locally unless marked):
Vidal–Dür–Cirac 2002 (`E_C = E_F` on entanglement-breaking supports; the mechanism);
Fukuda–Nechita 2014, Theorem 10.1 (the PPT threshold `t_P` for the same random channels, at finite size)
and Theorem 8.4/Remark 10.2 (almost-additivity of minimum Rényi entropies for `t ≍ k⁻²`);
Hayden–Leung–Winter 2004, Theorem IV.1 and Table I (formation of random flat states, near maximal when
`d_A, d_B → ∞`; their `E_C` statements are conditional on additivity; their open question 3 asks exactly
about additivity for random states — the node answers it unconditionally only in the regime `k` fixed,
`t < t_F`); Nechita 2018, Prop. 7.1 and Cor. 7.4 (reduction-type separability for unitarily invariant
random states with one factor fixed; a different ensemble, since FN Remark 10.3 shows random Choi
matrices are not induced states). I found **no** prior statement that Haar-random supports of fixed
fraction are entanglement-breaking, nor of the limit statement "EB = PPT" for random channels; my search
was two web searches and the review of Collins–Nechita (arXiv 1509.04689, fetched into
`scratch/review-mc-free/dl-collins-nechita-1509.04689/`, not into `refs/`), whose threshold table covers induced
states only. The node should record what it searched.

## Statements checked one by one

- **Statement 1** (limit formula, both forms; square-integrable prices). True; proof complete. I
  re-derived: the penalty iteration and its rate (gradient Lipschitz constant `γs`, `‖H_*‖ ≤ sL` from
  complementary slackness); feasibility of `H_a − Σ(H_a − C_i)₊ − (e_η+δ)I` in the limit for *every*
  field (the net bound is a statement about `k^n`-dimensional outputs, so it holds for every state of the
  limit algebra); extraction of limit states by Cauchy–Schwarz `|φ(x)|² ≤ φ(1)τ(x*x)`; weak duality for
  splits and measures; the `L²` extension (positive representing vectors are `L²`-limits of positive
  elements); attainment by the uniform bound `τ(H²) ≤ 4k^n/(e ln 2)²` from the contact equation
  `Hv = J*((−log σ_v) ⊗ I)Jv`. Minor 2 is the only gap in exposition.
- **Statement 2.** True; it is VDC (major 1). The recursion on mixed inputs on finite product subspaces
  is sound; conditional states stay in the finite subspaces.
- **Statement 3.** True. By hand: orthonormality of the words (expanding `p = t + cq` and using freeness),
  the action of `T_a`, the eigenvalues `k, 0, 1` of `Q_P`, the eigenvalue `(k+1)α` of `B_P` on `s`,
  the three moment identities (third moments of a Haar ray: only the two 3-cycles survive), block
  positivity `α² ≥ (k²−1)t(1−t) ⟺ k²t(1−t) ≤ 1/4`, the empty-word block (`α ≥ (k²−1)t` follows), the
  necessity chain (`Σ a_i a_j ⊗ (a_i a_j)₀ = −2 Σ a_i ⊗ a_i`, tridiagonal form, edge
  `1−2t−2√((k²−1)t(1−t))`), and its identity with FN Eq. (10.2). The author's three review priorities:
  the empty-word normalisation is right; the cancellation in the first moment of `Q_P` is right
  (`−(L_a+R_a)/(k(k+1))` from `L_P + R_P` against `+(L_a+R_a)/(k(k+1))` from the projector term); the
  distinction between the two measurement spaces is handled correctly — Statement 2 needs only an
  operator inequality on the Hilbert space of the limit, where `A_n` acts faithfully.
- **Statement 4.** True. `x_-(t) = φ⁻(1/k, t)` with no atom for `t < 1/k`; `x_- > 1/(k+1) ⟺ t < t_L`;
  the measure-and-prepare map with density `k[(k+1)T_P − I]` reproduces `T`; for `k = 2`,
  `(Σ|X_i|)² ≤ 3ΣX_i²` and the corner law `D_t(b_t^{⊞3/t})` with top edge
  `t(√(3−t)+√(1−t))² = t·γ⁺(t, 3/t)` of FN Eq. (2.29), no atom at the top; `3u(t) < 1 ⟺
  t < (3−√6)/12`. The endpoint `t = t_F` by nesting and Winter Corollary 4 (constants `δ log d` for `E_F`
  and `2δ log d` for `E_C`, as used). `f_1 > 0` is proved (every output has least eigenvalue at least
  `x_-(t) − o(1)`, so entropy at least `−log₂(1 − (k−1)x_-)`); it also follows from Belinschi–Collins–
  Nechita Theorem 5.2 since `f_1 ≥ lim m_1 > 0`.
- **Statement 5** (trace test, gap bound). True. The Cauchy–Schwarz comparison with a common product
  preparation and the sign unitary is correct; the limit `R_K` exists for every optimal price; the
  equivalence and the clipping argument (`max(W, −S) ≤ g(W)`, operator monotonicity of `g`) check out.
- **Statement 5a.** True for `t < 1/k`: the contact representation `A_m = Σ T_{K_i} M_i` gives
  `‖A_m‖ ≤ k² log₂(2/x_-)`; clipped approximants converge strongly; faithfulness gives feasibility.
- **Statement 6.** True for complex-linear automorphisms (minor 6); the Jordan-plus-Lie argument excludes
  the transpose. `[B, C] ≠ 0` confirmed numerically.
- **Statements 7, 8, 9.** True. Statement 7 is a correct reformulation plus a known bound (minor 7);
  Statement 8's cap argument (cap mass `δ^{r−1}`, flat mean of the cap mixture) and the counterexample to
  the spectral-density evaluation are right; Statement 9's cube bound and radial tail are right.
- **Use of `mc-edge`** (under separate review; treated as given). Statements 1 and 5 of `mc-edge` are
  re-proved here (Statement 1 of this node is self-contained given Collins–Male); Statement 6's transfer
  is re-derived from `E_C ≤ F_n/n`; H3 (Statement 9) appears only as an equivalent formulation;
  Statement 13 is used in Statement 7 exactly as stated; Statement 14's twirl freeness is used in
  Statement 7 as stated. **None of Statements 1–5a depends on `mc-edge` being correct.**
- **The `mc-edge` review** (`reviews/mc-edge.md`, round 1, Opus, read after this review was drafted):
  FIX NEEDED for exposition only; it finds Statements 1, 5, 6, 9, 11, 13 and 14 of `mc-edge` true. Its
  findings do not touch this node's mathematics. Two of its points bear on this node: its Major 1
  (undefined notions, including the law of two free projections) is the same standard applied here in
  major 2; and its remark that the natural form of `mc-edge` Statement 5 is the dual problem in the
  limiting tracial algebra is exactly this node's Statement 1, which therefore supplies it.

## Checked (what, how, results)

All reviewer code is in `scratch/review-mc-free/`; none of it imports from or copies `src/mc-free/`.
Everything ran under `bin/light`.

**Author's tests.** `bin/light -- .venv/bin/python -B -m pytest -q test/mc-free/test_free.py`:
9 passed in 1.0 s. They test mathematics, not only code against itself: the house bit, a single ray of
known entropy, a Bell pair with a spectator, finite-difference gradients, tensor amplitudes computed
directly, the six-effect measurement against the actual reduced state, the word-model moments against
recursive centring of free products, cubature of the block measurement below, at and above `t_P`, and
the refusals. (`test_part2.py` belongs to Part 2 and was not run.)

**Independent check 1 — the word (Fock) model and the measurement of Statement 3** (`fock.py`,
output `fock.json`). I built the word space from freeness alone (my own derivation: `p = t + cq`,
words `t^{-1/2} p x₁ q x₂ ⋯ x_l p`), with `T_a` = `√t`·(create + annihilate) at the vacuum,
`c`·(create + annihilate) + `t L_a` on longer words.
- Six trace moments of words in three random Hermitian letters, word model against finite Haar
  compressions (`m = 400`, four draws averaged): `k = 2, t = 0.3`, largest difference 0.0066 (moments
  up to 2.93); `k = 3, t = 0.15`, largest difference 0.17 on a moment of 26.9 (0.6 %). Agreement at
  finite-size accuracy.
- The block measurement `M_P` (my implementation of the node's formulas), integrated over rays. For
  `k = 2` with the six Pauli eigenstates, an exact 3-design: at `t = t_P/2` and `t = t_P` the least
  eigenvalue is `≥ −3·10⁻¹⁶` and the zeroth- and first-moment identities hold to `2·10⁻¹⁶`, on the
  ordinary and the empty-word block; at `t = 1.1 t_P` the ordinary block has least eigenvalue
  `−0.0396` (the empty-word block stays positive, as the proof says). For `k = 3`, 20 000 Haar rays:
  the same pattern (`−0.0406` at `1.1 t_P`), moment errors `3–7·10⁻³`, the sampling error.
- `[B, C]` applied to the empty word (Statement 6), `k = 2`, `t = 0.3`: norm 0.145, not zero (exact
  with words up to length 6); `C` Hermitian to `3·10⁻¹⁷`.

**Independent check 2 — thresholds and finite-size edges** (`finite.py`, `edge.py`; outputs
`finite.json`, `edge.json`).
- Thresholds by root-finding from their defining conditions (`k²t(1−t) = 1/4`; `x_-(t) = 1/(k+1)`;
  `3u(t) = 1`): `t_P(2) = 0.0669873`, `t_F(2) = 0.0458759`, `t_L(2) = 0.0285955`,
  `t_L(3) = 0.0084184`, `t_P(3) = 0.0285955`, agreeing with `runs/mc-free/words.json` to `10⁻¹³`.
  The two numbers asked about, 0.045876 and 0.066987, are right.
- Finite Haar supports, `k = 2`: `min_P λ_min(T_P)` = 0.2869 (`m = 1000`), 0.2918 (`m = 2000`) at
  `t = 0.045` against `x_-` = 0.2927; `‖Σ X_i²‖` = 0.3159, 0.3237 against `u(t)` = 0.3271 (below
  1/3, as Statement 4 needs at this `t < t_F`); at `t = 0.1`, 0.685 against 0.703.
- `λ_min(I + Σ a_i ⊗ T_{a_i})` for finite supports against the edge `1 − 2t − 2√(3t(1−t))`:
  at `t = 0.045` (below `t_P`), 0.218/0.220 (`m = 1000`), 0.199/0.195 (`m = 4000`), 0.204/0.195
  (`m = 8000`) against 0.1919; at `t = 0.1` (above), −0.216/−0.214, −0.234/−0.227, −0.232/−0.237
  against −0.2392. Converging, with the sign changing at `t_P`. By hand, the edge equals
  `k(2φ⁻(s,t) − 1)`, `s = (k+1)/(2k)`, of FN Eq. (10.2): `2s − 1 = 1/k`, `4st = 2(k+1)t/k`,
  `4√(s(1−s)t(1−t)) = 2√((k²−1)t(1−t))/k`.

**Independent check 3 — one-copy formation** (`ef1.py`; progress in `ef1-<m>-<D>.err`, one line per
iteration, and the final values in `ef1-50-6.json`). A different algorithm
from the author's (column generation: a linear programme over atoms with the flat average as
constraint, new atoms from a multistart search for the most negative reduced cost; the upper value is a
feasible preparation, the lower value is not certified because the reduced-cost search is local), on
the same draws (span of the seeded Gaussian matrix, which is all the flat state depends on).

| draw (`t`, `m`, `D`, seed) | my upper | my lower (uncertified) | node (`prices.json`) | my run |
|---|---|---|---|---|
| 0.5, 6, 6, 6075 | 0.193515 | 0.193444 | 0.192629 – 0.193495 | stopped by time limit, 103 iterations |
| 0.06, 50, 6, 50075 | 0.9058668 | 0.9058667 | 0.905001 – 0.905867 | converged, 147 iterations |
| 0.04, 100, 8, 100075 | 0.936283 | 0.936102 | 0.935344 – 0.936210 | stopped by time limit, 156 iterations |

Consistent on all three. On the converged draw my preparation reaches the node's upper value to `10⁻⁷`.
On the two unconverged draws my upper value is still falling and lies `2·10⁻⁵` and `7·10⁻⁵` above the
node's, and my lower value lies inside the node's interval. The node's intervals are wider than mine
(all three have width 0.000865, a fixed certification margin below the upper value), because their
lower ends are certified and mine are not. So this check confirms the node's upper values (one to
`4·10⁻⁸`: 0.90586677 against 0.90586673) and is consistent with its lower ones; it does not test them.

**Check 4 — the remark after Statement 8** (`sphere.py`, `sphere.txt`): for `X = I − |1⟩⟨1|`,
`(1/r) ln E exp(−βr v*Xv)` = −1.6925 at `r = 10⁴`, `β = 2` (limit `−1 − ln 2 = −1.6931`; the flat value
would be −2), and −2.0980 at `β = 3` (limit −2.0986). The lead it refutes is false.

**Spot-checks of the node against `runs/`** (eight numbers): `t_F = 0.045876` and `t_P = 0.066987`
(`words.json`: 0.0458758548, 0.0669872981); table row `t = 0.04, m = 100, D = 8`, `F₁` 0.9353 to
0.9363 (`prices.json`, seed 100075: 0.935344, 0.936210, rounded outward); row `t = 0.06, m = 50`,
0.9050 to 0.9059 (seed 50075: 0.905001, 0.905867); row `t = 0.5, m = 6`, 0.1926 to 0.1935 (seed 6075:
0.192629, 0.193495); "largest one-site interval width 0.000874932" and "largest frame residual
7.532e-15" (`tables.md`: 0.000874932078, 7.53202e-15); "axis test passed on 9 draws", "draw 8075 hit
the iteration limit", "largest final impurity 2.54295e-10", "smallest unshifted bill difference
−4.90591e-06" (all in `tables.md`). All agree.

**By hand:** every step listed under "Statements checked one by one", and the cited results opened in
`refs/`: Vidal–Dür–Cirac Theorem Eq. (12), proof Eqs. (13)–(21), Examples 2–4 (Eqs. (22)–(30)); Zhao–Chen Lemmas 3 and 5
(Lemma 5, an EB subspace has dimension at most Bob's, is consistent here since `t_P < 1/k`);
Fukuda–Nechita Theorem 1.3/10.1, Eq. (10.2), Proposition 2.9 Eqs. (2.27)–(2.29) (the edge
`t(√(3−t)+√(1−t))² = t·γ⁺(t, 3/t)`, no atom at the top for `T = 3/t`), Remark 10.2–10.3, Theorem 8.4
as cited by the remark; Nechita 2018 Prop. 7.1 Eq. (5), Theorem 7.2, Cor. 7.4; Collins–Male Theorem 1.4
(hypotheses met: deterministic block matrices with convergent traces and norms); Winter Corollary 4
(constants `δ log d` and `2δ log d`, `d` the smaller dimension); Hayden–Leung–Winter Theorem IV.1,
Eqs. (7)–(9), (20), Table I, open question 3; Belinschi–Collins–Nechita Theorems 5.2, 6.2 (Eq. (57)),
6.3 (183).

**Not checked:** Statement 5's inequality numerically (checked by hand only); Statement 9's cube cover
numerically (by hand only); the author's two-copy searches; whether the optimal one-site price is a
function of `B` (left open by the node, rightly). Part 2 and the `part2*` files were not read.
