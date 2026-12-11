# Review of mc-edge — round 1
Reviewer: Claude Opus 5.5 (author GPT-6.2 Astra)
Verdict: FIX NEEDED

**For the parallel prover on `mc-free` (Statements 1, 5, 6, 9, 11, 13):** none of these is false as
far as this review finds. I checked each step of Statement 5 and of Statement 11, the constants of
Statement 13, and the logic of Statements 1, 6 and 9, and tested Statements 5 and 11 numerically
(below). The one major issue is about exposition, not truth.

## Blockers

None. No statement of the node was found false, and no proof has a gap without a visible repair.

## Major issues

1. **Elementary standard: notions used without being defined on the spot.** `CLAUDE.md` and
   `REVIEWER.md` make each of these a major issue. The reader knows linear algebra, probability,
   basic quantum mechanics and Fock space; the node uses the following without a definition in
   those terms:
   - *Haar measure* (H2 and throughout): say once "the uniform distribution on unitary matrices,
     the unique one unchanged by multiplying with a fixed unitary; its first `D` columns span a
     uniformly random `D`-dimensional subspace".
   - *Strong convergence* (§ "Cited edge", Statements 8, 9 proofs, Statement 11): convergence of
     normalised traces **and** of operator norms of every fixed polynomial; the consequence used is
     "no eigenvalue stays outside the limiting support".
   - *δ-net* (Statements 1, 5, 7, 11): a finite set such that every element is within δ.
   - *Principal angles between two subspaces* (line 422; line 418 introduces the eigenvalues of
     `PQP`, which are their squared cosines, but does not say so), and the fact used in Statement 11 that, given the
     angles, the remaining randomness is two independent uniform rotations of the two blocks (the
     two-subspace or CS decomposition). One paragraph with the smallest example (two lines in
     `C²`) would do.
   - *The law of two free projections* (`μ_{s,t}`, Statements 8 and 11). It is quoted by formula
     from Fukuda–Nechita Eq. (2.27) and `mc-largen` Statement 11, but the reader is never told it
     is the eigenvalue law of `QPQ` for a uniformly rotated `P` in the limit.
   - *Free compression* (matrix saddle, line 174: "after independent free compression"; also
     Statement 14). Freeness is defined only later, inside the proof of Statement 5 (line 219).
     Move that definition up to the first use.
   - *Stationary phase, merging saddle* (line 147). These are field-theory words, which the task
     text forbids without a one-sentence definition.

   In the same vein, the first paragraph is the headline the task asked for "in plain words", but it
   reads as a list of technical claims ("Bell-violating rank fraction", "locally flagged mixture",
   "Gaussian tail on scale `1/√(kmD_m)`"). **Repair:** a short section "Tools" after H2, with one
   or two sentences and the smallest example for each notion above; and a first paragraph that
   says, in words: the binding of a random flat state is still open; at each fixed number of
   copies its formation has a definite limit that does not care whether the copies are equal,
   conjugate or independent; one copy already costs strictly more than its cheapest vector;
   concentration; and the small improvement on the Bell input.

## Minor issues and nits

1. **Mark the heuristic sentences.** In § "Stationary-point calculation" and § "The matrix saddle
   for the limiting density", some sentences are exact computations (the stationary equations,
   the odd-coefficient identity, the series check against Nica–Speicher), some are cited (the
   edge, from Collins–Male and Belinschi–Collins–Nechita), and some are heuristic readings (e.g.
   "The continued radial curvature vanishes at a regular spectral edge. Its location is …"). The
   task addendum asked for heuristic steps to be marked. Put *(heuristic)*, *(exact)* or *(cited)*
   on each paragraph. Nothing downstream depends on the heuristic ones.
2. **Statement 14, in proportion.** The statement is right and, against the three sources named,
   new (see below). But the reader should be told its size: at `k = 183`, `t = 1/10` the Bell
   probability rises from `b` by `β − b ≈ 3.0·10⁻⁶` and the entropy falls by about `3.5·10⁻⁵`
   bit. The smallest Alice dimension with a violation stays 183: with the two-dimensional trial in
   place of the Bell input, the best gain at `k = 182` is still negative (`−5.9·10⁻⁴` bit, against
   `−6.3·10⁻⁴` for the Bell input). At `k = 183` it rises from `1.77·10⁻⁴` to `2.18·10⁻⁴` bit
   (reviewer's `scratch/review-mc-edge/s14_threshold.py`). Say this next to "This extends the rank
   fractions detected at the same Alice dimension".
3. **Statement 3, the counterexample to lead C.** The example (`r − 1` Bob labels on a maximally
   entangled pair of rank `2^r`) shows that the **additive** error does not vanish when the local
   dimension grows exponentially. Lead C's words were "do not lower the formation to leading
   order", and in the example the formation is `r − 1` against `r`, which is the same to leading
   order. Say which reading the example refutes.
4. **Statement 7, the degree count.** The bound "highest degree at most `2p² + p + n`" is
   asserted in one sentence. Since the whole detection argument rests on polynomial growth of
   `Q` in `j`, write the count as a sub-step. The direct precedent is Chen–Garza-Vargas–van Handel
   Lemma 7.1 (their "polynomial encoding"), which should be named; Eq. (7.2) and Lemma 7.4 are
   quoted correctly.
5. **Statement 11.** (a) The conditional-law step ("conditional on the eigenvalues the two frames
   can be generated by independent Haar basis rotations") is right, but say that the dimensions
   of the four intersections of `P`, `Q` and their complements are almost surely fixed by the
   ranks. Given that, the block unitaries act transitively on projections with the given angles,
   and the conditional law is the image of Haar measure on `U(m) × U(rm)`. (b) Say that the
   explicit constant is qualitative. At `k = 2`, `t = 1/4` the choices of `h`, `s`, `e` give a
   bound of order `10⁻¹²` bit above `L_2(a)` (reviewer's estimate), against Statement 8's
   `3.9·10⁻⁴`. (c) One sentence on why Statement 8's random-direction argument does not extend to
   `k ≥ 3` would explain the Bob observable. A uniformly random direction in `C^k` is within angle
   `√η` of the top eigenvector with probability only `η^{k−1}`, which the square-root edge
   `μ([a − h, a]) ∼ h^{3/2}` cannot pay for when `k ≥ 3`. I tried this shorter route and it fails
   exactly there.
6. **Statement 12, continuity of `f_1` in `t`.** The argument (every error in Statement 5 is
   uniform in `t`, and each polynomial trace limit is continuous on compact interior intervals) is
   correct but sits inside the QED step. Make it its own step, since the "fractions with `g < 0`"
   claim rests on it.
7. **Statement 8.** On `[z, a]` the density is at most `(C_t/2)·√(a − x)`, since
   `√(x − 1 + a) ≤ √(2a − 1) ≤ 1` and `x(1 − x) ≥ a(1 − a)`. The stated `C_t` is therefore a
   factor 2 generous. Harmless; a nit.
8. **References fetched.** Several folders are duplicates of the exploration's (for example
   `collins-2011-strong-haar-1105.4345` and `collins-2011-strong-haar-deterministic-1105.4345`;
   `gonzalez-2018-…` twice; `hastings-2007-…` twice). Point to one of each. Nit.
9. **Statement 5, closest prior.** The remark names Matsumoto–Shimono–Winter and
   Audenaert–Braunstein. The closer prior in `refs/` is the **minimum-type** limit theory
   (Belinschi–Collins–Nechita Theorem 5.2; Fukuda–Nechita 2014). The point to make is
   that those concern minima over one vector, and that nothing in `refs/` gives a deterministic
   limit of a convex roof of a random flat state, nor the equality of identical, conjugate and
   independent pairs.

## The two standards

**Elementary.** See Major 1 for the list. Notions that *are* defined on the spot, and well:
freeness (line 219, but too late), joint cumulants (line 174), the superdeterminant (line 129),
zero and massive modes (dictionary entries), the rearranged amplitude matrix (Statement 2), the
Weyl unitaries (Statement 14), conditional entropy (Statement 13).

**From the Book.**
- *Statement 5* is the natural statement and the right idea: the formation of a flat state is a
  normalised-trace optimisation, so it sees only trace moments of the compressed fields, and those
  factorise over sites. The positive-part penalty iteration is a clever way to make "the value is
  a continuous function of the moments" true without passing to a limiting algebra: semidefinite
  values are only semicontinuous in general, and the explicit iteration avoids that. A more natural
  *statement* would identify `f_n` as the value of the same dual problem,
  `sup{τ(h) : h ≤ c_K for all K}`, in the `n`-fold tensor product of the limiting tracial algebra
  (the compression of `M_k` by a free projection of trace `t`). Presumably that is `mc-free`'s
  first step, and it should be said here as the remark "Is this the natural form?".
- *Statement 11*: the Bob observable `R_B = Tr_A P` is the natural witness. "Too much weight on
  nearly cheapest rays would move a one-copy measurement" is the physics in one line. The proof
  would read better as a lemma ("every ray in a narrow top band of `B_u` reads at least
  `r_0 + 3d_0/4`") followed by the counting argument.
- *Statements 7 and 10* are heavy machinery (a `1/m` expansion to order `n` of smooth Haar
  statistics) for an existence result that nothing downstream needs except the limit of `m_n`.
  They could move to an appendix.
- *Statement 14* is a single Rayleigh–Ritz (power-iteration) step on `{Ω, CΩ}`. That is the
  obvious improvement once one notices that `Ω` is not an eigenvector, and the computation of `ℓ`
  through free cumulants of projections is short. It is a good, natural statement.

## Who is right where the node disagrees with the leads, and with the exploration

| Point | Lead / exploration says | Node says | Who is right (how checked) |
|---|---|---|---|
| A: `m_n = min_K […]` | min | inf; attained iff some cheapest ray has full-rank output (Statement 1) | **Node.** The line `|00⟩` has `m = 0` and no finite field attains it. The exploration agrees (§2.1). |
| B: `span{P(c⊗1)P}` is a sector that "exists for every V because `W†W = 1`" (zero mode, Ward identity) | invariant zero-mode sector | not invariant in general; explicit `k = 2, m = 6, D = 3` example (Statement 2) | **Node.** I rechecked the example by hand: the field `|00⟩⟨00|` sends `I` to `T_00² = diag(p_j²)`, outside `span(I, diag p_j)` because three distinct `p_j` make `1, p_j, p_j²` independent (Vandermonde). The exploration agrees that the Bell vector is not an eigenvector (§3.1). |
| B, L3: known violations live in the sector ("Hastings' violation is the diffuson") | yes | `CΩ − bΩ` has squared norm tending to `v > 0` and its projection onto the sector tends to 0, so the improved trial has an explicit component outside the sector (Statement 14) | **Node; the exploration (§3.1, §6) also finds the diffuson reading not exact.** My finite-size run reproduces `v`. |
| C: sector of dimension `o(D₂/log² D₂)` cannot lower formation to leading order | dimension-only | needs the local dimension; correct form Statement 3 | **Node**, with the wording caveat of Minor 3. |
| E: `lim E_F(flat) = lim m_1`? | hoped equal | strictly above at every `t ≤ 1 − 1/k` (Statement 11) | **Node.** Exploration P3 predicted the same with "high confidence"; the node proves it. My finite-size test of the key band estimate agrees (below). |
| E: frame `P(φ ⊗ e)` gives about `L_k(t)` | `L_k(t)` | `L_k(t + (1 − t)/k)` | **Node.** Measured mean top eigenvalue 0.6244 at `k = 2`, `t = 1/4` (node 0.625, lead 0.25) and 0.6626 at `k = 3`, `t = 1/2` (node 0.6667, lead 0.5). |
| Exploration §3.3: "for every `0 < δ < (1 − 1/d_A)²`, `E_F ≥ (1 − j/(δN))(M_⊥ − …)`" | lemma as stated | needs positive parts of both factors | **Node.** On the two-copy house support (`j = 2`, `N = 4`, `M_⊥ = 0`, true `E_F = 0`) the exploration's right side is 10.09 at `δ = 0.05`, 2.55 at `δ = 0.2` and 0.49 at `δ = 0.4`: the lemma as written is false, and its proof (step 5, dropping members) is fine only with positive parts. |
| Exploration §5: fields diagonal in a product basis give a commutative limiting algebra | commutative | not for `k ≥ 3` | **Node.** `‖[T_00, T_11]‖_HS/√D` stays 0.084 at `k = 3` for `m = 100` and `300`, and is 0.078 at `k = 4`; it is 0 at `k = 2`, where the two effects sum to `I`. |
| Exploration §1: sign of the bosonic damping | `exp(−iφ̄(z′ − T)φ)` for `Im z′ > 0` | `+i` | **Node.** `Re(−i(z′ − λ)) = Im z′ > 0` makes that Gaussian diverge. |
| Exploration P3 (existence of `lim E_F(flat)`: "moderate confidence") and Statement A (self-averaging, exponent `m² r⁴/log⁴`) | prediction; weaker concentration | proved (Statement 5); sharper Gaussian tail uniform in the block length (Statement 13) | **Node** proves what the exploration predicted. |

Where the exploration and the node agree (L1, L2 exact; L4 decides only "`F_2 ≥ 2m_1 − o(1)`",
not binding, because `E_F − m_1` is of order one), both are right.

## Against the user's bar

> "a result that I would claim as new would be an application of rigorous large-N theory that
> delivers a nontrivial statement about E_C"

- **Statements 5–6 come closest, and in my judgement fall just short of the bar as worded.** They
  apply asymptotic freeness (Collins–Male Theorem 1.4, used within its hypotheses) to prove that,
  at every fixed block length, the formation of a Haar flat state has a deterministic limit
  `f_n(k, t)`. This limit is the same for identical, conjugate and independent copies, so the
  conjugate-pair (Hastings-type) correlations carry no weight in the formation, and
  `lim sup E_C ≤ inf_n f_n/n`. This turns the binding question for random flat states into a
  deterministic question about free probability. It is a genuine theorem about `E_F` at every
  block and an upper bound on `E_C`. But it delivers neither a value nor a sign of `E_F − E_C`.
  Closest prior in `refs/`: the limits of **minimum** output entropies, one copy and Bell input
  (Belinschi–Collins–Nechita Theorems 5.2, 6.2), additivity rates for minimum output entropies
  (Fukuda–Nechita 2014), and the accepted `mc-largen` Statements 1, 4 and 11 on which this node
  builds. None of these treats the limit of a convex roof or compares conjugate with identical
  pairs.
- **Statement 13** is about `E_C` and uses rigorous large-N theory (the log-Sobolev constant of
  `U(N)`, Meckes–Meckes Corollary 17). It is self-averaging only, though, and the
  continuity-plus-concentration route that gives a weaker form is immediate from Winter
  Corollary 4. The new part is the dimension-free Lipschitz constant, uniform in the number of
  copies, through conditional entropy. That is useful, but not "nontrivial" in the user's sense.
- **Statement 12** is about `E_C` (strict binding of the flagged state at every large finite size,
  also at some fractions where the Bell input does not violate), but its bound vanishes like
  `1/(D² log D)`. It is an incremental sharpening of `mc-largen` Statement 4.
- **Statement 11** (`f_1 > L_k(a)` for `0 < t ≤ 1 − 1/k`) is new and rigorous, but it is about
  one-copy formation, not cost. Its real use is negative and important: no argument that bounds
  `F_2` by twice a **minimum** can prove binding at any Bell-violating fraction.
- **Statement 14** is about the minimum output entropy of conjugate random channels, not about
  `E_C`. Against the sources: Collins–Fukuda–Nechita Theorem 3.4 (Bell optimal among channel-
  independent generalised Bell inputs satisfying their Eqs. (22)–(23)) and Fukuda–Nechita 2012
  Theorem 5.2 (Bell products optimal among "well-behaved" inputs, Eq. (43); their Theorem 4.3
  averages over the channel with the input fixed) both concern inputs chosen before the channel.
  The node's trial depends on the channel, so it does not contradict them, as the node says.
  Belinschi–Collins–Nechita remark that inputs other than the Bell state might do better, and
  leave it there. González-Guillén–Junge–Nechita Theorem 4.2 gives exactly the
  Bell value `b` as the lower bound on the top of this map; Statement 14 raises it to `β`. So, as
  far as `refs/` goes, Statement 14 is new: the first explicit input that beats the Bell state
  asymptotically, with exact limits. It is small (Minor 2) and does not lower the threshold 183.

## Checked (what I verified and how)

All reviewer scripts are in `scratch/review-mc-edge/`; none imports from `src/mc-edge/`. Run
under `bin/light`.

- **Author's tests:** `bin/light -- .venv/bin/python -B -m pytest -q test/mc-edge` gives
  15 passed in 1.8 s. They test closed forms (house support, pair maps against explicit tensor
  products, radial integral at equal sources, two-choice exact optimum, purity of a Haar pure
  state, a rational-arithmetic sign check). The rational sign checker reuses the node's formulas
  for `b, v, ℓ`, so it checks arithmetic, not the derivation; my independent derivation covers
  that.
- **Statement 5, by hand:** finite dual = semidefinite duality (Slater), complementary slackness
  giving `‖H_*‖ ≤ sL`; the penalty bounds (feasible repair `H − Σ(H − C_i)_+` for the upper bound;
  gradient ascent with step `1/(γs)` on a concave function with `γs`-Lipschitz gradient, because
  the positive part is the nearest-point map onto positive matrices, for the lower bound;
  constants independent of the dimension); uniform polynomial approximation (scalar
  approximation of `x_+` is dimension-free, and a fixed polynomial is Lipschitz in operator norm
  on bounded sets, so induction over the finitely many iterations works even though `x ↦ x_+` is
  not operator-Lipschitz); tensor-word traces factorise exactly over sites for one `W`, and a
  conjugated site gives the complex conjugate of the same word's trace, whose limit is real
  because `Ū` is again Haar; Collins–Male Theorem 1.4 (read in `refs/`: needs strong convergence
  of the deterministic tuple, which holds for the block-aligned `Q = I_k ⊗ Π_B` with `e_ac ⊗ I`);
  rank rounding by rank `≤ k` changes normalised word traces by `O(k/N)`.
- **Statement 5, numerically** (`s5_moments.py`, `k = 3`, `t = 1/3`, `D = m = 12, 24, 40`, four
  seeds each): normalised trace moments `j = 1..6` of the two-site Bell field agree between
  identical and conjugate pairs to `0.27/D², 0.17/D², 0.21/D²`. Meanwhile the conjugate pair's
  lowest eigenvalue stays lower (−0.442 against −0.398 at `D = 12`; −0.468 against −0.444 at
  `D = 40`). For a random entangled field the paired moment difference falls `7.2·10⁻³ → 3.1·10⁻³
  → 1.2·10⁻³`. This is exactly the mechanism of Statement 5: traces agree, edges do not.
  (`s5_sdp.py`: the finite dual itself, 22 fields, `k = 2`, `t = 1/2`, `D = 4, 5, 6`, four seeds,
  SCS with a feasibility repair so each value is a certified lower bound on that finite dual. The
  mean values for identical, conjugate and independent pairs agree within the draw-to-draw spread,
  for example 1.064, 1.055, 1.109 at `D = 6` with standard deviation 0.07. The paired gap
  identical-minus-conjugate is 0.017–0.025 in mean absolute value at `D = 4, 5, 6`. At `D = 7` the
  two seeds finished before I stopped the run give 0.974/0.990/0.919 and 1.103/1.114/1.105
  (differences 0.015 and 0.011). Inconclusive at these sizes, and reported as such. I stopped the
  run at `D = 7`; `D = 8` was not reached.)
- **Statement 11:** every step by hand. (i) The square-root constraint follows from the upper-edge
  formula, which I matched to Belinschi–Collins–Nechita Proposition 3.2 and the subordination
  equation after Lemma 3.3 (edge `= w − (1 − t)/G(w)` at the critical `w`). (ii) I confirmed
  numerically (`s11_minimiser.py`, 300 starts, four `(k, t)`) that the entropy minimiser under it
  is unique, `(a, (1 − a)/r, …)`. (iii) The identity `k d_0/t = 3 − 4t + 2(r − 1)√(t(1 − t)/r)`
  and `d_0 ≥ t/k` hold on a 28 × 400 grid. (iv) The flat reading `r_0` comes from the Gram limit,
  and the flattened band mean is `r_0 + d_0`; I re-derived the node's
  `E Tr Y² = (r + m)/(rm + 1)` from the two-copy mean `(I + Swap)/[rm(rm + 1)]`.
  (v) The Lipschitz constant `4k`, the net factor 2 and the union-bound arithmetic check out.
  (vi) Meckes–Meckes Corollary 17 is quoted correctly, for products with `N = min N_i`. (vii) The
  final counting gives `d_0/(2r_0 + d_0)`.
  *Finite-size test of the uniform band claim* (`s11_band.py`): the **minimum** Bob reading over
  the whole span of eigenvectors of `B_u` with eigenvalue `≥ a − h`, not one eigenvector:
  `k = 2, t = 1/4, m = 400`: 1.099 (`h = 0.01`), 1.072 (`h = 0.03`), against flat 0.877 and
  limit `r_0 + d_0 = 1.125`. `k = 3, t = 1/2`: 1.879 and 1.809 against flat 1.667. `k = 4,
  t = 1/2`: 2.343 and 2.279 against flat 2.124. `k = 2, t = 0.4`: 1.315 and 1.222 against flat
  1.101. For a wide band (`h = 0.1`) the minimum falls to or below the flat value (0.914, 1.617,
  2.104 against 0.877, 1.667, 2.124), which is why the proof needs a narrow band.
- **Statement 14, independently:** I derived `b`, `v` and `ℓ` from the free cumulants of a
  projection (`κ = t, t(1 − t), t(1 − t)(1 − 2t)`), the compression rule (Nica–Speicher
  Eq. (1.15), read), freeness of the Weyl-conjugated projections (checked by the induction on
  alternating words), and the case analysis `i = j ∉ {0, g}` (gives `t⁵(1 − t)`) and `i = g`,
  `j = 0` (gives `2t⁴(1 − t)²`). My `ℓ` agrees with the node's closed form to all digits at
  three `(k, t)`. At `k = 183`, `t = 1/10`, in 60-digit arithmetic (`s14_numbers.py`):
  `2L_k(a) − L_d(b) = −8704.63` and `2L_k(a) − L_d(β) = +26716.44` billionths of a bit, inside
  the node's intervals `[−8705, −8704]` and `[26716, 26717]`. Finite size (`s14_mc.py`, five
  draws, `D` up to 108): the moments approach `b, v, ℓ`, and the true top eigenvalue of the Bell
  map exceeds `β` in every draw (0.4308 against `β = 0.4116` at `k = 3`, `t = 0.3`, `D = 108`).
  This is consistent with `β` being a lower bound on the top eigenvalue. It is a sanity check at
  small sizes, not a test of the limit.
- **Statement 4:** my own quadrature of the formula after the `u`-contour (coefficient of
  `u^{D−1}`) against 400 000 Haar draws at three settings (`s4_radial.py`): z-scores −0.07, 2.03,
  −0.70.
- **Statement 13:** by hand. Derivative of the conditional entropy; the operator bound `ρ ≤ k·D_X`
  (`D_X` the Alice block diagonal) and the resulting two-sided tail `min(1, 2k e^{−v})`; the tail
  integral `ln²(2k) + 2 ln(2k) + 2`; the hybrid
  argument (the other sites' marginal is unchanged when one isometry is replaced), `1/√D` from the
  flat one-site marginal, and Meckes–Meckes Theorem 15 / Corollary 17 with `N = km`. The median
  bounds follow.
- **Statement 12:** the `mc-largen` Statement 4 filter holds with `2F − s_*` in place of `g_D`,
  because `C ≥ F`. The choice `η = D⁻²(1 + log D)⁻²` gives `L/log₂D → 2` and coefficient
  `q²/8`; flag binding `≥ Δ/2` by sorting.
- **Statements 1–3, 6, 8, 9:** by hand. Gibbs variational formula and its smoothing error
  `e_η`; the attainment criterion; supporting plane. Statement 2's invariance counterexample. All
  constants of Statement 3, including `A_d`. Subadditivity and the `in-ecost` upper bound.
  Statement 8: the uniform law of `s_u` on `[1 − p, p]`, Jensen, the Fukuda–Nechita
  Proposition 2.9 density (read; normalisation 1 confirmed numerically), and the choice of `δ`.
  The bilinear-field corner argument of Statement 9 and the conditional bound under H3.
- **Citations read in `refs/`:** Collins–Male Theorem 1.4; Meckes–Meckes Theorem 15 and
  Corollary 17; Fukuda–Nechita 2014 Proposition 2.9 Eq. (2.27); Belinschi–Collins–Nechita
  Proposition 2.2, Proposition 3.2, Lemma 3.3, Theorems 6.2, 6.3;
  Collins–Fukuda–Nechita Assumptions (22)–(23), Theorem 3.4; Fukuda–Nechita 2012 Eq. (43),
  Theorems 4.3, 5.2; González-Guillén–Junge–Nechita Theorem 4.2; Chen–Garza-Vargas–van Handel
  Eq. (7.2), Lemmas 7.1, 7.4; Chen et al. Lemma 4.1; Nica–Speicher Application 1.11
  Eq. (1.15). All are quoted correctly and used within their hypotheses.
- **Spot-checks against `runs/mc-edge/`** (recomputed with my code, `spotcheck.py`):
  1. radial integral 0.269059 (`checks.json`: 0.26905949669) ✓;
  2. qubit analytic gaps at `t = 0.1, 0.2, 0.25, 0.3, 0.4` agree to all printed digits ✓;
  3. integrated angular bound at `t = 1/4`: mine 0.3607514, theirs 0.3607512 ✓ (at `t = 0.4`
     my optimiser finds a slightly better 0.081848 against 0.081834, so theirs is still a valid
     bound);
  4. `k = 183` intervals ✓;
  5. Statement 14 sector weight 0.6581139 and `β = 0.5050712` at `k = 2`, `t = 1/4` ✓;
  6. Bob-reading limits (`checks.json` `predicted_edge`, `predicted_flat`): 1.125 and 0.875 at
     `k = 2`, `t = 1/4`, and 1.9511844635 and 1.6666667 at `k = 3`, `t = 1/2`, equal to my
     `r_0 + d_0` and `r_0` from `s11_band.py` ✓.
  I did not compare the node's search table with `search.json`.

**Not checked:** the author's local search itself (not rerun); the full numerator-degree count of
Statement 7 (Minor 4; the argument needs only polynomial growth, which is clear); the
Littelmann–Sommers–Zirnbauer and Zirnbauer citations; the scope statements about Disertori et
al., Parraud, Bordenave–Collins and Magee–de la Salle (they match what the exploration read
independently); Hayden–Winter Lemma III.3 and Hastings Lemma 1; Sakai–Iwata Theorem 2 (the node
gives its own proof, which I followed and confirmed numerically); Matsumoto–Shimono–Winter and
Audenaert–Braunstein. Novelty is judged against `refs/` only; I did no wider literature search.
