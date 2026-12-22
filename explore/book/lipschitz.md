# The entanglement of formation is Lipschitz, with constant log m up to one bit

Notes, 22 December 2026. Nothing here is accepted. Unless marked otherwise every claim is `proved here`.

F(ρ,σ) = tr|√ρ√σ| is the root fidelity, and P(ρ,σ) = √(1 − F²), the sine of the angle arccos F. On pure
states P is √(1 − |⟨ψ|φ⟩|²). The systems are m × n with m ≤ n. ln is natural, log₂ gives bits.

**Added 16:36.** The floating-point evaluations under "One bit" (m = 2 to 74, and part (b) for m >= 75) have been replaced by
interval arithmetic: `lipschitz_interval.py` in this directory, 3217 and 129 intervals, all certified, with a control that must fail and does.
So the constant log₂ m + 1 now rests on the hand reduction below and on that computation. Other values in this file are still floating point.
Prior work: `prior-work-B.md`, Section 1. Wilde's bound (arXiv:1909.01755, Corollary 2) is δ log₂(m−1) + h₂(δ), and it is better than ours at large distance.

## Theorem

**Statement.** For all states of an m × n system, 2 ≤ m ≤ n,

    |E_F(ρ) − E_F(σ)| ≤ (log₂ m + 1) √(1 − F(ρ,σ)²)   bits,

and for no m, n can log₂ m + 1 be replaced by log₂ m (see Sharp).

There is no remainder term. The proof below has three steps. Step 3 by hand gives log₂ m + 2/ln 2 = log₂ m + 2.89;
the constant 1 needs the argument under "One bit", which ends in 74 one-variable inequalities checked with interval arithmetic
(`lipschitz_interval.py`) and again in integer arithmetic (`lipschitz_check.py`).

**Proof.** For a vector ψ of any length with Schmidt coefficients s_i, put p_i = s_i²/|ψ|² and
G_c(ψ) = |ψ|² (S(p) − c), S in nats, c a real number. G_c is C¹, and its gradient has the Schmidt
coefficients 2 s_i (ln(1/p_i) − c). So |∇G_c(ψ)| ≤ Λ|ψ| with

    Λ = min_c max_p 2 √( Σ p_i (ln(1/p_i) − c)² ),   p over probability vectors in R^m.

*1. One preparation for both states.* Choose K, L with KK† = ρ, LL† = σ and tr K†L = F (Uhlmann). Let
ρ = Σ ψ_kψ_k† be optimal, Σ|ψ_k|² S(ψ_k) = E_F(ρ). Then ψ_k = K v_k with Σ v_k v_k† = I (unitary freedom, after
padding with zeros). Put φ_k = L v_k. So Σ φ_kφ_k† = σ and Σ⟨ψ_k|φ_k⟩ = tr K†L = F. The lists ψ = (ψ_k) and
φ = (φ_k) are two unit vectors at angle A = arccos F, and with G(χ) = Σ_k G_c(χ_k),

    E_F(σ) − E_F(ρ) ≤ G(φ) − G(ψ).

*2. The sine.* Let χ(θ), 0 ≤ θ ≤ A, be the arc of the unit circle from ψ to φ, and g(θ) = G(χ(θ)). The
component of ∇G along χ is 2g, because G is homogeneous of degree 2. The component along χ' is g'. These
directions are orthogonal, so

    g'² + 4g² ≤ |∇G|² ≤ Λ².

So the angle arcsin(2g/Λ) moves at speed at most 2, and over the arc by at most 2A, where A ≤ π/2. Two sines whose
angles in [−π/2, π/2] differ by at most 2A differ by at most 2 sin A. Hence g(A) − g(0) ≤ Λ sin A.
(If 2g/Λ touches ±1, use a slightly larger Λ and let it decrease.) Exchange ρ and σ.

*3. The constant.* Take c = (ln m)/2 − 1 and u_i = m p_i, numbers in [0, m] with mean 1. Then
ln(1/p_i) − c = K − ln u_i with K = (ln m)/2 + 1, and

    Σ p_i (ln(1/p_i) − c)² = K² − mean[ 2K u ln u − u ln²u ] ≤ K²,

because u ln²u ≤ (2 + ln m)(u ln u − u + 1) for 0 ≤ u ≤ m, and the mean of −u + 1 is 0. For u = e^t ≥ 1 this
follows from e^t(t − 2) + t + 2 ≥ 0 and t ≤ ln m. For u ≤ 1 already 2(u ln u − u + 1) − u ln²u ≥ 0: it
vanishes at t = 0 and has t-derivative −t²e^t. So Λ ≤ 2K = ln m + 2. ∎

**The idea in a sentence.** Prepare both states by the same measurement on their closest purifications; the two
preparations are unit vectors at angle arccos F, and along the arc between them a cost homogeneous of degree 2 can
change no faster than a sine of twice the angle.

**It holds for every roof.** Steps 1 and 2 use only that the cost is C¹ and homogeneous of degree 2. So on states
|R_F(ρ) − R_F(σ)| ≤ Λ √(1 − F²), with Λ = min_c max |∇(F − c|ψ|²)| over unit vectors. This is stronger than Theorem 3 of
`definition.md`, since sin A ≤ 2 sin(A/2) = d.

## Sharp

**At every distance, if n > m.** Put a product state and a maximally entangled state of rank m on orthogonal supports in B, with
weights 1−w and w. B can read which one it has, so E_F = w log₂ m. Moving w from cos²(π/4 + A/2) to cos²(π/4 − A/2) gives
arccos F = A and changes E_F by exactly sin A · log₂ m. So for every A in (0, π/2] the largest change of E_F at fidelity cos A is
between log₂ m · sin A and (log₂ m + 1) · sin A.

**The best constant is an explicit number.** Let y be the root of y tanh((y − ln(m−1))/2) = 2, y > ln(m−1), and

    π_m = √(y² − 4) = max_x (x + ln(m−1)) / cosh(x/2) = max_p 2 √(Var_p ln(1/p)),

the greatest slope of the entropy along pure states. No constant below π_m works, for any n ≥ m.

- *π_m > ln m for every m.* With L = ln(m−1): tanh(x/2) ≤ x/2 gives y(y − L) ≥ 4, so π_m² = y² − 4 ≥ Ly and
  y ≥ (L + √(L²+16))/2. For m ≥ 3 this gives π_m² − L² ≥ 8L/(L + √(L²+16)) > (ln m)² − L², from
  ln m ≤ L + e^{−L}. For m = 2, π_2 = 1.325 > 0.693. This is the sharpness in the theorem.
- *Λ = π_m for 2 ≤ m ≤ 46* (reduction proved below, then one comparison of two numbers
  for each m, in 30-digit arithmetic). So for these m the best
  constant is exactly π_m, in every m × n system.
- *For m ≥ 47, Λ > π_m* (`numerical`: all m up to 399, and 10³, 10⁴, 10⁵). *Λ is still the best constant if n ≥ 2m.* The
  minimum over c is reached where the uniform vector and one other vector p' give the same maximum, and there Λ²/4 is
  the variance of ln(1/p) over a mixture (w, 1−w) of the two. Take w|ψ₁⟩⟨ψ₁| ⊕ (1−w)|ψ₂⟩⟨ψ₂| with the spectra
  uniform and p', and with orthogonal supports on B. B can read which one it has, so E_F is the average w S(ψ₁) + (1−w) S(ψ₂).
  On such states F is the overlap of the vectors (√w ψ₁, √(1−w) ψ₂), so the slope is that of G on a sphere, which is Λ.
- For m ≥ 47 and m ≤ n < 2m the best constant lies in [π_m, Λ]; which value it has is open. The gap grows slowly and
  stays below 0.26 bits (`numerical` and the asymptotics below).

| m | 2 | 3 | 4 | 8 | 16 | 64 | 1024 | 10⁶ |
|---|---|---|---|---|---|---|---|---|
| Λ, bits | 1.9123 | 2.5184 | 2.9191 | 3.8459 | 4.7576 | 6.6000 | 10.4503 | 20.2803 |
| Λ − log₂ m | 0.912 | 0.933 | 0.919 | 0.846 | 0.758 | 0.600 | 0.450 | 0.349 |
| π_m − log₂ m | 0.912 | 0.933 | 0.919 | 0.846 | 0.758 | 0.599 | 0.396 | 0.206 |

As m → ∞, π_m − log₂ m → 0 (from the formula), and Λ − log₂ m → (ln q + 2(1−q))/ln 2 = 0.2586, where ln(1−q) = −2q,
q = 0.797 (`sketch`: leading order in ln m; at m = 10³⁰ the number is 0.2758).

**Two qubits.** Λ = π_2 = 2 max_z z/cosh z = 2 · 0.662743… nats = 1.91227 bits. The number 0.6627434 is the Laplace limit,
the eccentricity up to which Lagrange's series for Kepler's equation converges (recalled, not checked). The steepest
pure state has Schmidt squares 0.9168 and 0.0832.

**One bit.** *Reduction to one variable.* Let p maximise Σ p_i (l_i − c)², l_i = ln(1/p_i). All p_i > 0, since the derivative
(l−c)² − 2(l−c) is +∞ at p_i = 0. All p_i give the same value of this quadratic, so l_i − c = 1 ± s. Two equal entries with
l − c = 1 − s < 1 could be moved apart with gain, since p(l−c)² is convex there. So p is uniform or
(q, (1−q)/(m−1), …) with q > 1/m. The derivative in q is (l₁ − l₂)(l₁ + l₂ − 2c − 2), so the maximum is at the uniform
vector or at the larger root of q(1−q) = (m−1)e^{−2c−2}. For c equal to the entropy at the steepest pure state this root is
that state. Hence Λ = π_m exactly when |ln m − c| ≤ π_m/2 at this c.
*m ≤ 74.* One inequality in q for each m, `lipschitz_interval.py` (A). The largest excess over log₂ m is 0.9334, at m = 3.
*m ≥ 75.* Put M = ln 2m, c = M/2 − ln 2, v = mq = e^s, w = ln((1−1/m)/(1−q)) ≥ 0. The claim Λ ≤ M is
q s (M − s) ≥ (1−q) w (M + w).
(a) If q ≤ 0.06: with δ = (v−1)/(m−1), the right side is at most (v−1)(M+δ)/m, from −u ln u ≤ 1−u and
u ln²u ≤ (1−u)² for u = 1−δ. Since s/(1−e^{−s}) ≥ 1 + s/2, it is enough that s(M−2−s)/2 ≥ δ. Here M − s = ln(2/q) ≥ 3.5 and
δ ≤ s e^s/(m−1) ≤ 0.061 s, so it holds.
(b) If q ≥ 0.06: with a = ln(2/q) and b = −ln(1−q) ≥ w it is enough that M ≥ (q a² + (1−q) b²)/(q a − (1−q) b). The right side
is at most 4.87 on [0.06, 1] (first seen on a grid; what is needed, at most ln 150, is `lipschitz_interval.py` (B)), and M ≥ ln 150 = 5.01. ∎

## On the circle

The formation of the rebit is E = h₂((1+√(1−x²))/2), for the state with Bloch vector (z, x). Its slope, measured with √(1−F²) at
small distance, is |x| log₂((1+√(1−x²))/(1−√(1−x²))) at every z. The maximum over x is 1.9123, at |x| = 0.5524. So
the bound 1.9123 √(1−F²) is reached to first order at every point of two whole chords of the disc, mixed states
included (Theorem 4 of `definition.md`; `numerical` at four points).

## Against the known bounds

- *Winter, Corollary 4* (read, arXiv:1507.07775): |ΔE_F| ≤ δ log₂ m + (1+δ) h₂(δ/(1+δ)), δ = √(ε(2−ε)), ε = ½‖ρ−σ‖₁. His proof
  uses only √(1−F²) ≤ δ. The remainder is δ·[log₂((1+δ)/δ) + log₂(1+δ)/δ]; the bracket decreases and is 2 at δ = 1. Ours is
  (log₂ m + 1)δ. **So the theorem, with its one bit, is better than Corollary 4 for every m and every ε > 0**, by at least δ bits, and by about
  δ log₂(1/δ) at small distance. Winter's is never better. (With the constant 2.89 proved by hand, only for δ < 0.447.)
  Winter's leading term δ log₂ m cannot be improved: by the first example under Sharp.
- *Later work.* I recall, not checked, a bound of the form δ log₂(m−1) + h₂(δ) (Wilde 2020). If that is right, it is better than ours
  at large distance, roughly δ > 0.8 for large m, where h₂(δ) is small, and ours is better at small distance.
- *Nielsen, eqs. (18), (19)* (looked at): for m = n the leading term is 9 log₂ m times the Bures distance, with a
  remainder. Ours is better at every distance.
- *`nodes/rf-continuity.tex`* (statement read): constant osc f + Lip f with the Bures distance d. For E_F that is
  log₂ m + π_m, about 2 log₂ m; for two qubits 2.912 against 1.912, and d ≥ √(1−F²). Ours is better everywhere. That node
  also covers costs that are only Lipschitz or only continuous.
- *Trace norm.* |ΔE_F| ≤ (log₂ m + 1) √(ε(2−ε)).

## Known before

Step 1 is Nielsen's and Winter's mechanism. The greatest variance of ln(1/p) and its equation are, I recall, in
Reeb and Wolf (not checked). I have not seen step 2, the Lipschitz statement without remainder, or the constants. No search was
made, so none is claimed as new. Before this becomes a node: look at the improvements of Winter's Corollary 4 since 2016.

## Checked how

Scripts in `scratch/book-lipschitz/`, all `numerical`.
- `num.py`: Λ and π_m from the one-variable formulas; for m = 2, 3, 4, 8 maximised over the whole simplex (60 random starts each,
  and 2·10⁵ random vectors), agreeing to 10 digits.
- `check.py`: the threshold 47, the 73 excesses, part (b), the four rebit points; the flagged slope at m = 1024 is
  10.450311 against Λ = 10.450311.
- `sine.py`: greatest |ΔE_F|/sin A over pairs of pure and two-block flagged states, m = 2, 3, 4, 8, 40 starts each. Always at
  most Λ, approached only as A → 0.
- `mixed.py`: two-qubit pairs of rank 1 to 4 with Wootters' formula, maximised from 6 starts each. Best ratio 1.91227, never above Λ.

## Rejected formulations

- *Bures distance d* (the seed). True with the same Λ, weaker by the factor cos(A/2). At large m and fixed distance it loses to Winter.
- *The angle arccos F.* True with the same Λ, weaker still. The slope is the same; only the sine keeps it over the whole arc.
- *The bound √((log₂ m)² + C)* `false` for every fixed C when n ≥ 2m, given the asymptotics above: Λ² − (ln m)² grows like
  0.36 ln m.
- *c = (ln m)/2* (the heuristic). The leading order is right, but this c does not give the best next term.

## Loose ends

- The exact constant for m ≥ 47 and n < 2m, for example m = n = 47.
- A proof by hand of one bit for m < 75.
- The best bound at each finite distance: the theorem is exact in the limit A → 0, and at A = π/2 the truth is log₂ m.
