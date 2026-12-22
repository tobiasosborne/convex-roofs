# Review of an-ldp — round 1
Reviewer: Claude Opus 5.6 (a fresh instance of the author's own model; the node therefore stays `draft` until a reader from another provider has seen it)
Verdict: ACCEPT (no blocker, no major issue; minor issues with replacement text below)

I judged the node before opening `reviews/an-ldp-response.md`. Nothing in the numbered statements is false. The weak
point of this review is its reviewer: agreement between two instances of one model is cheap. The last section says where a
different reader should spend the time.

| Statement | Old or new | How checked here |
|---|---|---|
| Lemma (equal weights) | new as stated, elementary (rounding plus a Fourier basis) | re-derived; five exact small cases, `lists.py` |
| 1(a) lower bound | new for the roof; one line from its definition | re-derived, with the constant `√(1−1/d)/λ_min` |
| 1(b) upper bound, any rank | new, elementary | re-derived |
| 1(c) upper bound by blocks | new, elementary; **the step to press** | re-derived line by line; the circle form evaluated against four prices |
| 2(a) iff, full rank | new in the sources I read | both directions re-derived; by another route (offered statement below); numerically inside and outside |
| 2(b) iff, larger space | new in the sources I read | both directions re-derived; numerically inside and outside |
| 3(a) | first inequality and limit old (Csiszár Thms. 1, 4); constants elementary | re-derived |
| 3(b) | old in substance (Csiszár; de Keijzer et al.) for a fixed window; closing window by Chebyshev | re-derived; the two `f = 0` values recomputed |
| 3(c) | old (Csiszár Eqs. (2.19), (2.37)) | re-derived |
| 3(d) | corollary of `al-entropic` 3(a) | re-derived from the two brackets |
| 4(a) | elementary | re-derived |
| 4(b) | new for a closing window; for a fixed window a consequence of Dupuis et al. | re-derived; not tested numerically |
| Worked example | — | recomputed by importance sampling and by a separate quadrature |
| On the circle | — | every constant re-derived; prices recomputed |
| Uses of accepted nodes | — | each cited statement read in its file |
| Remark "What is not established" (1) | sketch in the node | proof offered below; numerical on the sphere and the circle |

## Blockers
None.

## Major issues
None.

## Minor issues and nits

1. **The fixed-window limit does follow from Dupuis–Laschos–Ramanan.** "Should follow … not checked" is worded honestly but is weaker than
   the truth. Their reference measure `ℓ` is any σ-finite measure on `R^d` without atoms (below their Eq. (1.5)), so `ν` on the rays, seen
   inside the Hermitian matrices, is allowed. Take `V = f` on the rays, `+∞` elsewhere, `W = 0`, `ℓ = ν`, `β_n = m/τ_m`.
   - Assumption A: `V` is lower semicontinuous (the rays are closed) and bounded below, `∫e^{−(1−a)V}dℓ < ∞`, and (2.2) holds with `A` the set of rays.
   - C′1, Eq. (2.20): `γ(x) = min f + max(‖x‖_2 − 1, 0)` works, since rays have norm 1.
   - C2: smear a law on the rays over caps of radius `h → 0`; it gets a density and its cost converges.
   So this limit must not be read as an addition of the node. Replace
   > `the limit for a window kept fixed while $m\to\infty$, followed by $\epsilon\to0$, should follow from their theorem; we have not checked each of their hypotheses for rays.`

   by
   > `the limit for a window kept fixed while $m\to\infty$, followed by $\epsilon\to0$, follows from their theorem. Their reference measure may be any $\sigma$-finite measure without atoms on a Euclidean space, here $\nu$ on the rays inside the Hermitian matrices, with $V=f$ on the rays, $+\infty$ elsewhere, and $W=0$. Their Assumption~A is immediate, C$'$1 holds with $\gamma(x)=\min f+\max(\norm x_2-1,0)$, and C2 holds by smearing a law over small caps. For a fixed window the concentration of the rare sample on the laws of least cost in the window follows in the same way.`

2. **Csiszár's Theorem 4 as printed does not cover a mixed `ρ`.** It asks that the interior of the convex set meet *the support* of the law of the
   statistic (p. 776). The support here is the set of rays, which a small window about a mixed state misses. His Theorem 3 (p. 775) asks only that it meet the *convex hull* of the
   support, and his proof of Theorem 4 (p. 791) uses the hypothesis only through Theorem 3. Also Eq. (2.37), p. 777, is (2.19) written for
   sample means, which is exactly 3(c). After `(Theorem~4, Eqs.~(2.34)--(2.36))` insert
   > `, together with (2.19) for sample means, Eq.~(2.37). (Theorem~4 is printed with ``support'' where Theorem~3, on which its proof rests, has ``convex hull of the support''; we need the second.)`

   and in "References fetched" change `pp.~768--776 read` to `pp.~768--777 and 789--791 read`.

3. **"Every ray" is too strong** (remark "Rays drawn from a larger space"). The event only bounds the *average* weight outside `supp ρ` by a multiple of `ε`;
   when `mε > 1` single rays may lie far away. Replace `because every ray of the sample has to come close to $\supp\rho$, not only the mean` by
   > `because the weight of the rays outside $\supp\rho$ is nonnegative and must be of order $\epsilon$ on average, so almost all rays, and not only their mean, have to come close to $\supp\rho$`

4. **Quantifiers of Statement 2.** The proof gives more than a reader may take from the text. Replace the first line of the statement by
   > `Assume H1--H2 and fix $f$ and $\rho$. Let $m\to\infty$, and let $\tau_m\to0$ and $\epsilon_m\to0$ be any sequences. Both equivalences hold for every continuous cost, constant ones included.`

5. **The sentence after Statement 2 undersells it.** Since `τ_m → 0`, already `ε_m ≥ e^{−cm}` satisfies the condition. Replace `every window $\epsilon_m\ge c/\sqrt m$ with $c>0$ is wide enough in case (a)` by
   > `every window $\epsilon_m\ge e^{-cm}$ with $c>0$, and so every power of $m$, is wide enough in case (a)`

6. **Statement 4(b), sense of convergence.** Replace `the average of $g$ over the sample tends to its average under that law` by
   > `the average of $g$ over the sample tends to its average under that law, in probability given $E$`

7. **Circle, Statement 1(a)** "reads the same": write the constant out. After `(a) reads the same` insert
   > `, with $\epsilon\osc f/(1-\abs{m_\rho})$ as the loss from the window (a plane below $f$ that touches the roof at $m_\rho$ has slope at most $\osc f/(1-\abs{m_\rho})$)`

8. **Header.** The text uses `an-fieldfit` 1(iv) too (`J_τ = +∞` off full rank). Change `Statement~1(i)--(iii)` to `Statement~1(i)--(iv)`, and add `(2.37)` to Csiszár's equations.

9. **Remark (1), the number 2.87** is computed in `runs/an-ldp/exact.txt` with the Bloch radius `√2 ε_m` in place of `ε_m`. Say so. It makes no difference in the limit.

## Offered: the exact window cost (settles Remark (1))
**My own proof, read by nobody else.** It is not needed for ACCEPT. Put it in only as a statement marked "not reviewed", or give it to the next reader.

*Statement.* Under the hypotheses of 2(a) (full rank, `D = d² − 1`), without any condition on the window,

    price = R_f(ρ) − min f + D (τ_m/m) ln(1/ε_m) + o(1).

2(a) is then a corollary. The node proves the lower bound with `2(d−1)` in place of `D`.

*Lower bound.*
1. For traceless Hermitian `X` with eigenvalue spread `s(X)`, `|∫e^{i Tr XP}dν| ≤ 2(d−1)/s(X)`. The weights `y` of a random ray in the eigenbasis of `X` are uniform on the
   simplex. Fix all of them but those of the largest and least eigenvalue, whose sum is `S`; the first is uniform on `[0,S]`, so the inner average is at
   most `2/(S s(X))`, and `E[1/S] = d−1`.
2. `s(X) ≥ 2‖X‖_2/√d`, so the `d²`-th power of this Fourier transform is integrable in `D` dimensions. The sum of `m ≥ d²` rays drawn from `ν` therefore has a density at most `C_d`, and
   `ν^{⊗m}(E) ≤ C_d v_D (mε)^D`, with `v_D` the volume of the unit ball.
3. Insert this in Statement 1(a); `τ_m ln(m)/m → 0`.

On the qubit three rays suffice: their Bloch sum has density at most `1/(8π)`, so `ν^{⊗m}(E) ≤ (√2 mε)³/6` for `m ≥ 3`.

*Upper bound.*
1. Let `g_k` be the density of the sum of `k ≥ d²` rays, which is continuous. There is `k_0(d, λ_min)` with `g_k(kσ) > 0` for `k ≥ k_0` and every state `σ ≥ ρ/4`. Take `n ≤ D` rays whose tangent spaces
   together span the traceless matrices. They exist, because an `X` orthogonal to every tangent space has `Tr XP` constant. Complete them by the Lemma to a list of sum `kσ`. The sum map has full rank at that list, so
   the density there is positive.
2. Steer as in Statement 1(c), with `K ≥ k_0` and `√2h/λ_min ≤ 1/2`, but use the density for the last block of `K_* ∈ [K, 2K)` rays. Its target is `K_*σ` with `σ ≥ ρ/2`. By compactness `g_{K_*} ≥ δ(K) > 0` on the ball of
   radius `η = min(mε, Kλ_min/4)` about it, so the block hits with probability at least `e^{−K_* osc f/τ} δ v_D η^D`.
3. Hence `mA ≤ (m−K_*)a(h) + K_* osc f + τ[ln(1/(δv_D)) + D ln(1/η)]`. Let `m → ∞`, then `K → ∞` and `h → 0`.

*Circle.* `D = 2` for a mixed rebit; five points have a bounded density, since the transform decays like `|k|^{-1/2}`.

*Larger space (lower bound only).* If `J` projects on `ker ρ`, of dimension `d−r`, then `E` forces the average of `Tr JP_j` below `√(d−r) ε`, and
`∫e^{−s Tr JP}dν ≤ [(d−1)!/(r−1)!] s^{−(d−r)}`. With `s = 1/ε`, step ⟨1⟩3 of Statement 2 then gives a price at least `R_f(ρ) − min f + (d−r)τ_m ln(1/ε_m) − o(1)`. I did not
examine whether `d−r` is sharp.

*If it is not adopted,* Remark (1) stands as it is: "one expects" and "sketch" are the right words.

## The two standards
**Elementary.** Relative entropy, caps, the smoothed roof and the fitted field come from the dictionary or the cited nodes. "Large deviation principle" occurs only in the remark on prior
results and is not defined there; "(probabilities `e^{−speed × rate}`)" would do.

**From the Book.** The lower bound and the list construction are the natural proof. The natural form of Statement 2(a) is the expansion offered above: it says what the window costs, and the "if and only if" is
read off from it. Statement 3 is mostly known, and the node says so.

## Checked
Scripts and outputs are in `scratch/review-an-ldp/`; each header has its question and command. They import nothing from `src/` or `test/`. All numbers are floating point.

**Statement 2, quantifiers.**
- Necessity uses no property of `f`: the entropy term of 1(a) is nonnegative and separate from the roof. So "only if" holds for every continuous cost and every full-rank `ρ`, including constant costs and costs
  with `R_f(ρ) = min f`.
- `m = 1` at full rank with small `ε`: `E` is empty, `A = ∞`, consistent with 1(a); 1(b) and 1(c) exclude it by `m ≥ r` and `m ≥ d`.
- `ε` above the diameter: `A = 0`, and 1(a) reads `min f − F_τ ≤ 0`, which is true. Statement 2 excludes it by `ε_m → 0`.
- Counterexample `τ_m = 1/ln m`, `ε_m = m^{−1/4}`: `mε_m² = √m → ∞` while `τ_m ln(1/ε_m) = 1/4`. Right.

**Statement 2(a), numerically** (`window.txt`). Qubit, `f = e^z`, Bloch height `1/2`, `τ = m^{−1/2}`, limit `R_f − min f = 1.28084`. With `L = (τ/m)ln(1/ε)`:

| window | price at m = 256 | 4096 | 16384 | (price − J_τ)/L at 16384 |
|---|---|---|---|---|
| inside, `ε = e^{−m}`, `L → 0` | 1.39132 | 1.29972 | 1.28774 | 2.9989 |
| inside, `L = 0.4/ln m` | 1.42022 | 1.39711 | 1.38797 | 2.9998 |
| outside, `L = 0.1` | 1.50382 | 1.55284 | 1.56431 | 2.9999 |

The first row reaches the roof. The second must, but only like `1/ln m`. The third goes to `1.28084 + 0.3`. The coefficient is 3, not the proved 2. On the circle (`circle_window.txt`, `cos²θ`) it is 1.9917 and
1.9974 at `m = 1024`, against the proved 1.

**Statement 2(b), numerically** (`pure.txt`, `pure_excess.txt`). Pure target, `f = e^z`, `ε = m^{−1/4}`. Excess of the price over (least roof in the window − `F_τ`), at `m = 16, 64, 256, 1024, 4096`:
- inside, `τ = m^{−1/2}`: 0.239, 0.150, 0.096, 0.067, 0.053;
- outside, `τ = 1/ln m`: 0.287, 0.225, 0.207, 0.200, 0.210.

The first falls towards 0. The second does not; the node proves at least 1/4 in the limit. The bare prices do not separate the two cases at these sizes, because `F_τ − min f` is still large.

**Statement 1.** Lemma: `r ≤ K ≤ r² + r` because `Σ_i[(k−r)p_i − n_i]` is an integer below `n`. Small case: three qubit rays at heights `4/5, 0, −1` with weights `1/2, 3/10, 1/5`. At `k = 4` one optimal ray is kept
and `K = 3`; at `k = 7`, `(2,1,1)` and `K = 3`; at `k = 12`, `(5,3,2)` and `K = 2`. In each case `T > 0`, `Tr T = K`, and the sum is exact to 5e-16. Blocks: `X/k ≤ cρ` needs only `k ≥ K`, so it covers the longer last block; `K_* < 2K` makes the last inequality
strict; no measurable choice of lists is needed. The width costs `2K` rays `ln(1/ε)` each, as stated.

**Statements 3 and 4.** Uniqueness of the optimal law enters only through `p_τ` (`an-fieldfit` 1(ii)) and in the last sentence of 4(b). In 3(c) the convergence is of `D(μ_E‖p_τν)`, which is stronger than total variation. In
4(b) the interval form needs no uniqueness.

**Accepted nodes.** `rf-duality` 1(b), 1(c), 1(d), the proof steps of 1(a), and 3; `rf-continuity` (all states of `C^d`, rank changes included); `an-fieldfit` 1(i)–(iv), where (i) holds at any state, as used; `al-entropic` 1(a) and 3(a) with `r = d`;
`rb-analysis` 1–3; `rb-closed` 1. All say what is taken from them. The node does not lean on the three examples of `al-entropic` that only one model has read; Remark (4) mentions only its open selection question.

**Worked example.** Importance sampling (`example.txt`): `ln Pr = −192.527 ± 0.038`, 1.8 standard errors from the author's −192.597. Because of that gap I integrated the density over the window with separate code (`quad100.txt`): −192.5966, that is
`10^{−83.644}` and price 0.19260. Edge 0.4293, least smoothed price 0.18484, mean height 0.4315, `J_τ(ρ) = 0.25133`, spreads 0.2236 and 0.2190: all agree. The schedule prices at `m = 16, 64, 256, 1024` agree within sampling error on the
sphere (0.06677, 0.12138, 0.17434, 0.20901) and the circle (0.09916, 0.13531, 0.17648, 0.20630); the last sampling error is large, 26% and 17% in the probability. For `f = 0`: 0.40864 and 0.26828.

**On the circle.** Re-derived: `K ≤ 5`; the arc bound `mε/2`; 1(b); 1(c); the constant `½ln(8/π)` for a pure rebit; the slope bound with `arccos((1+|m_ρ|)/2)`. The upper bounds 1(b) and 1(c), which the author did not evaluate, hold at the four schedule points
(`circle_window.txt`). They are weak there: 0.538 and 0.604 against 0.206 at `m = 1024`.

**Prior work read.** Csiszár pp. 771–777 and 789–791 (page images); Dupuis et al., Section 1.1, Assumptions A and C, Theorem 2.9; de Keijzer et al., Appendix B to Corollary B.3; Léonard 2012, Theorems 3.3 and 4.3; Léonard 2014, Problem 6.1 and Statement 6.2. None has a closing window with
its exact condition. Cramér's Theorem 6 I saw only in the translator's synopsis. I did no new literature search.

## For the next reader, from another provider
1. Statement 1, steps ⟨1⟩5–⟨1⟩6: steering, and the backward induction over blocks. Statement 2(a) rests on them.
2. The offered expansion, if it is to enter the node: above all step 1 of its upper bound (positive density of a sum of rays).
3. Statement 4(b), step ⟨1⟩3: it uses the *proof* of `rf-duality` 1(a) with one more coordinate, and I have no numerical test of it.
4. Novelty: whether a large-deviation paper treats closing windows at vanishing temperature. Neither of us searched for that specifically.

Not checked: the author's six check parts were not rerun (the orchestrator reran four); the node was not compiled with the replacement texts; Sanov's paper was not read.


# Review of an-ldp — round 2 (second reader, wave 8, 2026-12-22; had not seen the rounds above)
Reviewer: GPT-6.2 Sol (independent second reading)

Verdict: FIX NEEDED

[Node under review](/home/tobiasosborne/Projects/convex-roofs/nodes/an-ldp.tex)

### Blockers

None. Both equivalences in Statement 2 survive the checks below. The issues have local repairs.

### Major issues

1. **Statement 3(c) needs a positive-probability hypothesis.** At lines 208–210, the law given \(E\) may be undefined. For \(d=2\), \(\rho=I/2\), \(m=1\), and \(\epsilon=1/2\), every ray is at Hilbert–Schmidt distance \(1/\sqrt2\) from \(\rho\). Thus \(E\) is empty for every \(f\) and \(\tau\). The proof at lines 227 and 237–239 already uses the necessary hypothesis. Start (c) with `If $\Pr(E)>0$, let $\mu_E$ be the law of the first ray $P_1$ given $E$.` The convergence assertion is valid as written once (c) has this hypothesis, since (a) gives positive probability eventually under (b). Apply the same qualification to the circle version.

2. **The zero-temperature fixed-window conditioning claim needs the closed window.** Lines 382–385 attribute concentration on laws of least cost in the window to Dupuis–Laschos–Ramanan, Theorem 2.9. The node defines the window with strict inequality. With the opening qubit example \(f=z^2\), target \(s=1/2\), and \(0<\sqrt2\epsilon<s\), every state in the open window has height strictly greater than \(a=s-\sqrt2\epsilon\). Its roof therefore exceeds \(a^2\). The value \(a^2\) is approached on axis and attained on the closed window at height \(a\). There is no minimising law in the open window. Replace the two application sentences with:

   > On the compact ray space, the barycentre is continuous for convergence against continuous functions. The theorem bounds the logarithmic probability divided by \(\beta_m\): the lower limit is at least the negative infimum of the rate over an open event, and the upper limit is at most the negative infimum over its closure. Here the infima agree because mixing a law in the closed window with any law of mean \(\rho\) with arbitrarily small positive weight moves it into the open window. Thus the fixed-window price tends to \(\min_{\|\sigma-\rho\|_2\le\epsilon}R_f(\sigma)-\min f\), and this tends to \(R_f(\rho)-\min f\) as \(\epsilon\downarrow0\). Given the open-window event, the empirical law lies with probability tending to one in any open neighbourhood of the laws minimising the cost over the closed window. The complement of that neighbourhood inside the closed window has a strictly larger infimum of the rate by compactness, so its conditional probability vanishes.

3. **Csiszár’s finite-sample bound requires more than convexity.** Lines 374–377 credit Theorem 1 and Eq. (2.16) for convex sets of laws. The theorem assumes *almost complete convexity*. For a nonatomic base law \(Q\), finitely supported laws form a convex family, but every empirical law is in it and every member has infinite relative entropy to \(Q\). The advertised bound would give \(1\le0\). The actual mean-window family qualifies because taking any mixture (including an integral mixture) of laws whose means lie in the open ball still gives a mean in the ball. Replace the attribution with `For sets closed under arbitrary probability mixtures, Csisz\'ar's Theorem~1 and Eq.~(2.16) bound the finite-sample probability by $e^{-m\inf D}$; the theorem also covers the more general almost completely convex families defined there. A mean window is closed under such mixtures.` For Theorem 4, specify the ambient space as the trace-zero Hermitian matrices, with statistic \(P-I/d\). Its support is compact and sits in the compact convex state space translated by \(-I/d\), and the interior of the translated window contains \(\rho-I/d\), a point of the convex hull of the support. The distinction from support itself matters: a sufficiently small window at \(I/d\) contains no rays. The node correctly identifies the wording discrepancy between the printed theorem and its proof. Eq. (2.37) uses the fitted law for the *closed window*, while Statement 3(c) uses the fitted law at \(\rho\) with an additional window error. Describe Eq. (2.37) as the fixed-window version of the entropy argument, with Statement 3(c) obtained by the tilt identity in its own proof.

4. **Léonard’s Theorem 3.3 allows the second marginal to vary.** Lines 385–387 describe convergence with two fixed marginals. Theorem 3.3 keeps \(\mu_0\) fixed and uses the recovery sequence \(\mu_1^k\to\mu_1\) supplied by Corollary 3.2 under Proposition 3.1. The distinction can be necessary. Take \(X=\mathbb R\) and every reference kernel \(\rho^{k,x}=\delta_{1/k}\). These kernels satisfy the required large-deviation bounds with coercive rate zero at \(0\) and infinite elsewhere. For \(\mu_0=\mu_1=\delta_0\), the limiting transport cost is zero, while the sole coupling with both marginals fixed is singular to the reference \(\delta_{(0,1/k)}\) at every \(k\). Replace the sentence with `L\'eonard (2012, Theorem~3.3) proves the analogous limit for transport under a large deviation hypothesis on the reference kernels: the first marginal stays fixed and the second can be chosen along a sequence converging to the target marginal. The limiting problem is Monge--Kantorovich transport with the prescribed pair of marginals.` The connection to conditioning in Léonard (2014), Problem 6.1, is accurate.

5. **Define the quantities used for general reference laws and for the zero-cost circle.** Statement 3 uses \(D(\mu\Vert q_\tau\nu)\), \(D(\mu_E\Vert p_\tau\nu)\), and relative entropy between product-space laws. The dictionary gives the defining integral for the uniform reference \(\nu\). Before line 189 add `For any probability laws $\mu,Q$, put $D(\mu\Vert Q)=\int u\ln u\,\dd Q$ when $\mu=uQ$, with $0\ln 0=0$, and $+\infty$ when $\mu$ has no density relative to $Q$.` Lines 331–332 also introduce \(I_0,I_1\) without their defining averages. Insert `Here $I_j(k)=\int_0^{2\pi}e^{k\cos\theta}\cos(j\theta)\,\dd\theta/(2\pi)$ for $j=0,1$.` Both additions use the definitions already present in `rb-analysis`, H2 and Statement 2.

### Minor issues and nits

- **Line 312.** The induction in the circle equal-weight lemma uses a unit vector along \(v\). If \(v=0\), choose any unit vector. The remainder then has length \(1\le K-1\).
- **Lines 328–332.** State the fixed-temperature convergence hypothesis explicitly in Bloch coordinates, \(|m_\rho|<1\) and \(\liminf m\epsilon_m^2>1-|m_\rho|^2\). For (d), the absolute bound is \(m_f^{\rm ang}(h)+\frac{r(1-s)}{s(1-r)}\operatorname{osc}f+\tau\ln(\pi/h)\), with \(r=|m_\rho|\), \(s=\sin h/h\), \(0<h\le1\), and \(s\ge r\). The same arc estimate as in Eq. (ldp-F) bounds the normalisation error. For a pure rebit the reference entropy is infinite and the lower bound from its arc estimate makes the price diverge at fixed \(\tau\) as the window closes.
- **Lines 371–372.** Cramér’s original result has a specified range and hypotheses. Replace with `Cram\'er (1938, Theorem~6) gives a tail expansion for real sums under Conditions A and B in his stated deviation interval. L\'eonard (2012, Theorem~4.3) gives the vector large deviation principle under the exponential-moment condition (23), which holds here because the ray coordinates are bounded.`
- **Lines 378–380.** Corollary B.3(i) of de Keijzer et al. uses trace-distance balls, faithful source and target means, and assumes a target law of finite KL divergence relative to the source law. Here \(q_\tau\) is positive on all rays, so its mean is faithful, and \(p_\tau\nu\) supplies the finite-KL target law at full rank. The proof of (i) works for the Hilbert–Schmidt ball as well: the mean map is continuous in either norm and mixing toward \(\rho\) takes the closed ball into its interior. In (ii) the paper displays the Belavkin–Staszewski inequality, while the iterated limit with the mean-constrained KL rate follows in the proof of (ii). Include these qualifications in the attribution.
- **Lines 143–144 and 341–345.** Say that \(\tau_m,\epsilon_m>0\). In the numerical paragraph, specify that the circle schedule tests the lower bound in 1(a), while the sphere schedule tests 1(a), 1(c), and the bounds in 3(a). Direct sampling for the counting tests is under the uniform law. The Fourier results are numerical, and the rational calculation is on the probability before taking its floating-point logarithm.
- **Lines 354–356.** Report the finite values as trending toward the proposed coefficient. Control of a local density at each fixed \(m\) and \(\tau_m\) alone leaves its contribution on the \(m/\tau_m\) scale open.

### The two standards

**Elementary.** The needed additions are the general-reference entropy formula, the integral definitions of the circle functions, and the open- and closed-event bounds when invoking Theorem 2.9. For the spectral-spread estimate at line 225, a short proof takes the midpoint \(a\) of the eigenvalue interval: subtracting the mean minimises the sum of squared deviations, so \(\sum_i(\lambda_i-\bar\lambda)^2\le\sum_i(\lambda_i-a)^2\le d\,s(W_\tau)^2/4\). In the entropy identity at line 232, the joint conditional law has zero mass wherever any marginal density vanishes, which justifies taking the density ratio.

**From the Book.** The zero-temperature proof belongs in its present form. Exact equal-weight averages give a way to realise the roof, and successive blocks keep the cumulative error bounded until the last block sets the required precision. At the boundary, a nonnegative coordinate of each draw yields the different window condition. The distinction between the two proofs is visible in the statement and the circle.

### Checked

- **Statement 2, sufficiency.** At deficient rank, the cap cost in Statement 1(b) vanishes with \(h=\epsilon_m/2\). At full rank, keep \(K,h\) fixed until after the sample-size limit so the tight final block contributes at most \(O(K\tau_m\ln(1/\epsilon_m)/m)\). Then let \(K\to\infty\) and \(h\to0\). The lower limit in both cases follows from roof continuity and the free-energy bound.
- **Statement 2, necessity.** For a nonempty last-ray section the rays fit in a cap of projective radius \(\sqrt2m\epsilon\) around any ray in the section. A null coordinate has Haar overlap density \((d-1)(1-t)^{d-2}\) and is nonnegative, so exponential Markov with parameter \(1/\epsilon\) bounds the volume by \([e(d-1)\epsilon]^m\). Substituting these into 1(a) gives the two displayed log corrections, with losses \(O(\tau_m\ln m/m)\) and \(O(\tau_m)\). This covers constant costs, pure states in ambient dimension at least two, and the example \(\tau_m=1/\ln m,\epsilon_m=m^{-1/4}\). The new result strengthens the full-rank target in the DAG and supplies the needed additional condition when the drawing space is larger.
- **Equal-weight lemma.** The discarded weights give a positive residual of trace \(K\ge r_\sigma\) with \(K<r_\sigma+n\). The first \(r_\sigma\) Fourier modes of a \(K\)-vector basis cancel each off-diagonal entry on summing projectors. All vector norms equal one because every Fourier entry has modulus \(1/\sqrt K\). Replacing a total weight \(K/k\) changes the cost by at most \(K\operatorname{osc}f/k\). Rank one gives repeated copies of the original ray, and \(k=r_\sigma\) permits an empty initial list.
- **Statement 1(a)–(b).** The Gibbs product density and the empirical ensemble give the lower bound, including the case of zero mass. For the full-rank constant, \(D=\max f\,I-H\) is positive with trace at most \(\operatorname{osc}f/\lambda_{\min}\); subtracting its trace component gives the factor \(\sqrt{1-1/d}\). Independent caps give the product lower probability and change the mean by at most \(\sqrt2h\). The same cap argument bounds \(F_\tau-\min f\) and proves its convergence.
- **Statement 1(c), steps 5–6.** If the accumulated sum is \(X\), then \(X/k\le c\rho\) for \(c=\sqrt2h/\lambda_{\min}\le1\) and \(k\ge K\), so \(\rho-X/k\) is a state with the stated convex roof bound, including at \(c=1\). An equal-weight list cancels the centre of the accumulated error. For ordinary blocks, the cap perturbations leave error at most \(\sqrt2hK\). The final size is \(K_*\in[K,2K)\), so its perturbation is strictly smaller than \(m\epsilon\), even when there is just one block. The uniform conditional probability estimate applies successively to measurable events, without selecting a list measurably. This gives the coefficient \(2K/m\) using \(K_*<2K\).
- **Statement 3(a)–(c).** Substituting the fitted Gibbs density gives the constant and linear terms in the entropy identity. The spectral spread then gives exactly \(c_\tau\) in the traceless Hilbert–Schmidt pairing. Conditioning costs \(\ln(1/\Pr(E))\) in joint relative entropy. Exchangeability and the product-marginal identity yield the per-ray bound, and the conditional mean lies in the open convex window. Under the tilted product law the mean-square error is \((1-\operatorname{Tr}\rho^2)/m\). Chebyshev and the likelihood ratio give the upper bound. The strict lower limit on \(m\epsilon_m^2\) keeps the logarithm bounded in (b); positivity and finite-KL conditioning eventually follow. At \(f=0\), the KL minimum is zero exactly at the uniform mean.
- **Statement 3(d).** Both the cooling excess and the reference free-energy excess lie in the interval from zero to the displayed bound. Their difference therefore lies within that bound in absolute value, including at \(h^2=d\lambda_{\min}\) when \(h<1\).
- **Statement 4.** The threshold in (a) makes the density at most \(\Pr(E)e^{-m\delta/\tau}\); the roof gives the deterministic lower threshold. In (b), these thresholds approach the same roof value by Statement 2 and continuity, and \(m/\tau_m\to\infty\). Adding a continuous observable to the compact graph hull shows that a sequence of nearly optimal moment–cost pairs can only accumulate at an optimal observable average. The empirical law therefore has the stated interval control, or convergence when the optimal law is unique.
- **Circle, finite samples and cooling.** The real equal-weight list has at most five residual unit vectors. Every residual vector of admissible length is a sum of the required number, by the two-vector construction and induction. A supporting plane at an interior target can be tested a distance \(1-|m_\rho|\) toward its slope to bound that slope by the stated constant. A radius-\(R\) disc intersects the unit circle in at most an arc of half-width \(\arcsin R\) when \(0<R\le1\), by maximising over the disc’s centre distance. This gives the last-draw probability \(m\epsilon/2\) and the mixed window condition. Block steering uses chords of length at most \(h\) and the distance to the rim. At a pure target, apply the exponential bound to the mean squared angle using \(1-\cos\theta\ge2\theta^2/\pi^2\) on \([-\pi,\pi]\); the Gaussian integral gives exactly \((e\sqrt{\pi\epsilon/8})^m\). Each draw can follow one target arc to prove sufficiency. For the fixed-temperature estimate, the cap centred along the tilt gives the stated fitted-slope bound and the mean-square error becomes \((1-|m_\rho|^2)/m\). For the unique law example, equality in \(\mathbb E\cos^2\theta\ge(\mathbb E\cos\theta)^2\) forces the two angles \(\pm60^\circ\), and zero sine mean forces equal weights.
- **Dependencies.** All six are marked accepted in `dag.md`. I checked `rf-duality` Statements 1(a)–(d) and 3, with \(V=\operatorname{supp}\sigma\) in the list lemma and \(V=U\) for the full-rank witness. `rf-continuity` explicitly covers the whole complex state space for continuous costs. `al-entropic` Statement 1(a) applies to Haar caps in dimension \(d\) and Statement 3(a) includes the radius equality at full rank. `an-fieldfit` Statement 1(i) is for an arbitrary mean and field, (ii)–(iii) use full rank, and (iv) uses the fixed ambient reference on smaller faces. `rb-analysis` Statements 1–3 supply compactness, rim continuity, the fitted law, and angular cooling. `rb-closed` Statement 1 applies with \(\widehat f_2=1/4\). The dictionary’s distance yields \(\|P-Q\|_2=\sqrt2\operatorname{dist}(P,Q)\), and its regularised-roof convention uses natural logarithms even if the cost itself is in bits.
- **Source numbers and hypotheses.** I read the local Csiszár scan at pp. 771–777 and 789–791 from OCR of the PDF pages. Eqs. (2.10)–(2.11) give the entropy identity used in 3(a,c), (2.16) is Theorem 1’s finite-sample bound, (2.19) is its conditional marginal inequality, and (2.34)–(2.37) state the fixed-set rate and conditional results. In the local Dupuis–Laschos–Ramanan v4, Eq. (1.1) with \(W=0\) is the sample mean cost and Eq. (1.5) gives the Gibbs density with \(\beta_m=m/\tau_m\). For Assumption A, take \(a=1/2\) and the set of rays itself: the extended potential is lower semicontinuous and bounded below, and the bounded integrals against \(\nu\) are finite. The given radial \(\gamma\) satisfies (2.20). For C2, only laws supported on the compact rays have finite energy, and smoothing each ray with its uniform cap produces laws with densities whose costs converge by uniform continuity. Theorem 2.9 therefore applies in the weak topology without C3, with rate \(\int f\,\mathrm d\mu-\min f\). I also read the local de Keijzer et al. Appendix B, Cramér translation Theorem 6, Léonard (2012) Proposition 3.1, Corollary 3.2, and Theorems 3.3 and 4.3, and Léonard (2014) Problem 6.1 and Informal Statement 6.2. The latter is the cited account of Sanov’s theorem. Touchette §IV records the sample-mean and empirical-law applications as background.
- **Independent numerical check.** `bin/light -- .venv/bin/python -B scratch/second-reader/an-ldp/check.py` ran without importing any repository code. For \(m=2\), the exact radial distributions followed from the relative angle of the two uniform rays; integrating the angular window gave, at \(\epsilon=0.01\), probabilities \(3.771236\times10^{-6}\) and \(9.42809\times10^{-7}\) for the mixed and pure sphere targets, and \(7.351542\times10^{-5}\) and \(2.50994\times10^{-4}\) on the circle. All four counting bounds held at the tested sizes. Ninety independent list instances at ranks 1, 2 and 4 had maximum frame residual \(1.3\times10^{-14}\). For the \(m=100\) sphere example I sampled the Gaussian height mean from a shifted exponential, generated independent centred height residuals, and integrated the azimuthal event by importance sampling. With seed 28138 and 524288 proposals, \(\ln\Pr(E)=-192.6121\pm0.0127\) (one estimated standard error), consistent with the quoted \(-192.597\), and the conditional mean height was \(0.43152\). Separate integration reproduced the one-ray SD \(0.223589\), edge rate \(0.184837\), fitted edge SD \(0.218967\), target rate \(0.251334\), and the conditional KL upper bound about \(0.078\). The uniform rates at height \(1/2\) were \(0.408639\) and \(0.268281\) on the sphere and circle, respectively.
- **Independent circle schedule check.** Continuous-angle rejection sampling under a tilt, with seed 58141 and 262144 trials for \(m=16\), gives \(\ln\Pr(E)=-6.34294\pm0.00935\) (one estimated standard error), consistent with the node’s quadrature. [Independent script](/home/tobiasosborne/Projects/convex-roofs/scratch/second-reader/an-ldp/check.py) and [output](/home/tobiasosborne/Projects/convex-roofs/scratch/second-reader/an-ldp/check.txt).
- **Supplied checks.** I ran `exact`, `sphere`, `circle`, `lists`, `mc`, `attack`, and `join` from a working directory beneath the review directory using `bin/light`. All six checks passed. Each output file matched the supplied data byte for byte, and the combined output matched after its first line, which records the checkout revision. This also reproduced the narrow full-rank window ratio of 2.871 at \(m=128\) and all four cooling-schedule values for both examples. [Supplied script](/home/tobiasosborne/Projects/convex-roofs/test/an-ldp/check_an-ldp.py) and [combined rerun output](/home/tobiasosborne/Projects/convex-roofs/scratch/second-reader/an-ldp/recheck/runs/an-ldp/check.txt).


# Review of an-ldp — round 3 (second reader, wave 8, 2026-12-22; had read round 2 and the answer to it)
Reviewer: GPT-6.2 Sol  
Verdict: REJECT

I reviewed the repair at 9ba3008 and confirmed that the working copy of the node matches that revision. The repaired numbered claims and the fixed-window conclusions hold. One new sentence in the prior-work remark misstates the large-deviation bounds.

### Blockers

None.

### Major issues

1. **The Dupuis–Laschos–Ramanan bounds apply to the scaled log probability.** In [Closest prior results](/home/tobiasosborne/Projects/convex-roofs/nodes/an-ldp.tex:388), the repair says the theorem bounds the probability below by the least rate over an open event and above by the least rate over its closure. Even with $f=0$ and a window containing every state, that would bound probability $1$ above by rate $0$. The source defines the large-deviation bounds in Definition 2.4 and specifies speed $\beta_m$ in Theorem 2.9. The next sentence's mixing argument and the closed-window conclusions are correct. Use the following formulation.

   > For an open event $G$ of empirical laws, the lower limit of $\beta_m^{-1}\ln\Pr(L_m\in G)$ is at least $-\inf_G I$, and the upper limit is at most $-\inf_{\overline G}I$, where $L_m=m^{-1}\sum_j\delta_{P_j}$ and $I(\mu)=\int f\,\mathrm d\mu-\min f$ on laws of rays.

   [Local source, Definition 2.4 and Theorem 2.9](/home/tobiasosborne/Projects/convex-roofs/refs/dupuis-2015-gibbs-ldp-1511.06928/paper.pdf).

### Minor issues and nits

- **Circle, Statement 3, lines 329–333.** The paragraph inherits the closing-window setup from 3(b). Repeat $\epsilon_m\to0$ alongside the new circle hypotheses so the sentence can be read on its own. With $f=0$, $m_\rho=1/2$, and $\epsilon_m=2$, the variance condition holds and the price is zero, while the fitted rate is positive. Write “For $|m_\rho|<1$, $\epsilon_m\to0$, and $\liminf_m m\epsilon_m^2>1-|m_\rho|^2$, the limit at fixed $\tau>0$ is …”
- **Circle, Statement 3(d), line 333.** The cited cooling bound covers $R_{f,\tau}-R_f$. To give the bound on the price, also use the arc about a minimiser, which gives $0\le F_\tau-\min f\le m_f^{\rm ang}(h)+\tau\ln(\pi/h)$. Both differences in the proof of 3(d) then lie in $[0,B]$, where $B=m_f^{\rm ang}(h)+(\operatorname{osc}f)r(1-s)/(s(1-r))+\tau\ln(\pi/h)$, $r=|m_\rho|<1$, and $s=\sin h/h\ge r$ for $0<h\le1$. This gives the explicit $|J_\tau-(R_f-\min f)|\le B$ that round two requested. At the rim the arc counting bound in Statement 2 gives $A_m(\tau,\epsilon_m)\to+\infty$ for fixed $\tau>0$ and $\epsilon_m\to0$, in agreement with the infinite regularised value. [rb-analysis, Statement 3](/home/tobiasosborne/Projects/convex-roofs/nodes/rb-analysis.md:175).
- **Numerical check, lines 342–347.** “Every row satisfies the bounds of Statements 1 and 3” can read as if both sets of bounds were tested on the circle. Use “The sphere schedule tests 1(a), 1(c) and the bounds in 3(a). The circle schedule tests the lower bound in 1(a). The zero-cost sphere probability is computed with rational arithmetic before taking its floating-point logarithm. Fourier quadrature and the sampling checks are numerical.” The counting sentence already specifies the uniform product law. [Test source](/home/tobiasosborne/Projects/convex-roofs/test/an-ldp/check_an-ldp.py:260).
- **Narrow-window sketch, lines 355–357.** The reported ratio does rise to $2.871$. Clarify which density would need control. The original Gibbs-law mean density can already carry the leading exponential cost. The pointwise likelihood ratio in step $\langle1\rangle5$ of Statement 3 supplies that cost uniformly in the window, since $c_\tau$ stays bounded as $\tau\downarrow0$. Use “After reweighting each draw to the fitted law at $\rho$, the prediction would follow from upper and lower density bounds of the form $e^{o(m/\tau_m)}$ throughout the shrinking window.” The fitted-law probability would then supply the real-dimension correction. [Run](/home/tobiasosborne/Projects/convex-roofs/runs/an-ldp/exact.txt:18).
- **Source qualifications, lines 375–392.** In the Csiszár sentence, “whose interior meets the convex hull of the statistic's support” makes the condition explicit. The de Keijzer attribution now gives the right assumptions and order of limits. Cite “Corollary B.3(i) and the proof of (ii)” for the equality with the mean-constrained relative entropy, since (ii) itself displays the Belavkin–Staszewski inequality. For Léonard, add “under a large-deviation hypothesis on the reference kernels,” as in Proposition 3.1.
- **Conditional density, Statement 3 proof step $\langle1\rangle3$, lines 232–235.** The quotient in the entropy identity is legitimate because every coordinate marginal gives its density's zero set mass zero. The same holds for the union of those sets under the joint conditional law. One sentence giving this support argument would finish the elementary justification.

### Elsewhere in the node's metadata

The DAG row opens with the old $m\epsilon_m^2\to\infty$ criterion without a full-rank qualification. Its status text already gives the correct two cases. Replace the opening criterion with the two equivalences of Statement 2 when updating the row. At deficient rank, $\tau_m=1/\ln m$ and $\epsilon_m=m^{-1/4}$ satisfy the old criterion but leave an excess of at least $1/4$ by Statement 2(b). [DAG row](/home/tobiasosborne/Projects/convex-roofs/dag.md:84).

### The two standards

**Elementary.** The new density definition handles all reference laws used in Statement 3. The Bessel integrals now specify the required quantities directly. The prior-work remark needs the scaled-log formulation above to give the reader a correct definition of the bounds it uses.

**From the Book.** Mixing towards the target gives the equality of the open and closed rate infima in one line. The closed window outside any open neighbourhood of its minimisers is compact and has a strictly larger minimum, which gives concentration. The entropy identity remains the direct route from the conditioned first draw to the fitted law at the target.

### Checked

- **Statement 3(c), circle and sphere.** For $m=1$ at the centre, all draws have distance $1/\sqrt2$ on the sphere in Hilbert–Schmidt norm and distance $1$ in the circle's Bloch coordinates. Thus $\epsilon=1/2$ can give an empty event. The new $\Pr(E)>0$ guard agrees with the proof. Under 3(b), Chebyshev gives positive fitted-law event probability eventually, and the likelihood ratio gives positive original event probability as well.
- **Entropy and the changed field estimate.** $t\ln t-t+1\ge0$, with equality only at $1$, proves the new entropy assertion after integrating against $Q$. A singular component gives the stipulated infinite value. The definition uses nats, as does the dictionary for $\tau D$. Centering the eigenvalues at their mean minimises the sum of squared deviations, and centering at the midpoint bounds that sum by $d\,s(W_\tau)^2/4$.
- **Circle repairs.** For $v\ne0$, subtracting a unit vector along it leaves length $\big||v|-1\big|\le K-1$. For $v=0$ any unit vector leaves length $1$. The mean-square error is $(1-|m_\rho|^2)/m$, since each draw has length $1$. For $f=0$, rotating the tilt to the target direction gives $I_0$ as its normaliser and $I_1/I_0$ as the axial mean. The derivative of that ratio is the positive variance of $\cos\theta$, including at $k=0$, and the ratio tends to $1$. The fitted arc estimate gives the stated slope bound using the lower bound $-\max f/\tau$ in the exponent and comparing the minimum with the value at zero.
- **Zero-temperature fixed window.** In Dupuis–Laschos–Ramanan, set $n=m$, $\beta_m=m/\tau_m$, $W=0$, and $V=f$ on the compact rays and $+\infty$ elsewhere. Use $a=1/2$ and the ray set in Assumption A. Each ray has Hilbert–Schmidt norm $1$, so the proposed radial $\gamma$ gives C'1 with the empty exceptional set in C1. Smoothing each ray by a uniform cap gives densities and convergence of both the law and the mean cost for C2. The barycentre is continuous on laws of compact rays. Mixing with a law of mean $\rho$ takes any closed-window law into the open window with energy tending to its original energy. The compactness gap described above gives conditional concentration on the closed-window minimisers. In the opening example, the closed minimum is at $z=1/2-\sqrt2\,\epsilon>0$, and the open window has no minimiser.
- **Csiszár.** Definition 2.3 and Theorem 1 support the repaired mixture condition and Eq. (2.16). The strictly positive individual slack $\epsilon-\|\int P\,\mathrm d\mu-\rho\|_2$ has strictly positive average in any probability mixture of window laws. The translated state space is a compact convex carrier for $P-I/d$, and $\rho-I/d$ lies in the convex hull of the support and inside the window. I read the printed hypothesis of Theorem 4 and its proof's application of Theorem 3. Eqs. (2.10)–(2.11), (2.19), and (2.34)–(2.37) support the attributions. The proof of Theorem 4 fits the closed-window projection, which need not be the fit at the centre. [Local scan](/home/tobiasosborne/Projects/convex-roofs/refs/csiszar-1984-sanov-conditional-limit/paper.pdf).
- **Other prior work.** Cramér's Theorem 6 uses A and B in the specified deviation intervals. Léonard's 2012 Theorem 4.3 uses (23), which bounded coordinates satisfy. Proposition 3.1 and Corollary 3.2 give the fixed first marginal and recovery sequence for the second in Theorem 3.3. The 2014 survey's Problem 6.1 and Informal Statement 6.2 support the conditioning motivation and Sanov summary. De Keijzer et al. use trace-distance balls and a finite-entropy law at the faithful target. Here $q_\tau>0$ gives a faithful source mean and $p_\tau\nu$ is a finite-entropy target law. Their continuity and mixing proof works for the Hilbert–Schmidt window too. Touchette §IV supplies background.
- **Sequence hypotheses, dependencies, and numerical check.** Statement 2 now requires positive $\tau_m,\epsilon_m$ while letting both tend to zero. All six cited nodes are marked accepted. I checked the cited statements and conventions in rf-duality, rf-continuity, al-entropic, an-fieldfit, rb-analysis, rb-closed, and the dictionary. Ran `bin/light -- .venv/bin/python -B scratch/second-reader/an-ldp-r3/check.py`. The independent script integrates exact second-draw arc fractions against the first angle for $m=2$ at zero cost. At target $1/2$ and width $0.1$, $\Pr(E)\simeq0.007400802$, $J_1\simeq0.268280794$, and the conditional marginal entropy to the fit is $1.697815219$, within the bound. The centre, a near-rim target, and a width satisfying the Chebyshev hypothesis also passed. The closed-window cost at sphere width $0.05$ was $0.184289322$, approached from above in the open window. [Independent script](/home/tobiasosborne/Projects/convex-roofs/scratch/second-reader/an-ldp-r3/check.py).

### Checks outside this round

I did not re-derive the unchanged proofs in full or rerun the supplied long-form quadratures and Monte Carlo schedules. I read the relevant test assertions and stored output to check the reporting. I checked the locally cited literature, without doing a new prior-art search.
