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
