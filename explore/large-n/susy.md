---
title: "Efetov's supersymmetry method and the many-copy minimum on a random support"
subtitle: "What the superintegral computes, what it predicts, and what a prover should attack (exploration, wave 6)"
date: "2026-12-11 (exploration; not reviewed)"
status: "exploration; nothing here is accepted; every claim carries its own marker"
---

## Unfinished {.unnumbered}

Not done in this sitting: (i) an equation for the position of the two-copy outlier (§3.1 gives its
numerical position and a BBP-type reading, no formula); (ii) the formation bounds of §2.3 stop at
`D = 6`, and the column generation is not converged at `D = 5–6`; (iii) the large-`k` regime where the Bell vector
actually violates additivity (`k ≥ 183` at `t = 1/2` in the limit) is beyond a laptop, so the test of
lead L4 in §3.4 is a test at `k = 2, 3` only. Nothing here has been reviewed.

**Markers.** *prediction (heuristic)*: derived from the method, not proved. *tested numerically*:
a floating-point check, sizes and seeds stated, data in `runs/large-n-susy/`. *refuted*: a test came
out against it. *proved (where)*: an accepted node, a cited source read locally, or an elementary
argument written out here, marked "elementary, written here; not reviewed".

**Files.** Code `src/large-n-susy/` (`core.py` the library; `free.py` the saddle point; scripts
`one_copy.py`, `ef_bounds.py`, `two_copy_spectra.py`, `massive_min.py`, `tables.py`, each with its
question and exact command in its header). Data `runs/large-n-susy/*.json`; **every number quoted
below is in `runs/large-n-susy/tables.md` (tables T1–T6), generated from those files by `tables.py`.**
Tests: `bin/light -- .venv/bin/python -B -m pytest -q test/large-n-susy`.

## The picture in one paragraph {.unnumbered}

Pick a random subspace `V` of a small system `A` (dimension `k`) times a large one `B` (dimension
`m`), of dimension `D = t·k·m`. The least entanglement on `V` is a *ground-state energy*: for every
"tilt" `K` on Alice's side, the operator `T_K = W†(K ⊗ 1)W` is a random Hamiltonian on `V`, and the
minimum entropy is the lowest of its ground-state energies plus a free energy `log₂ Tr 2^{−K}` (lead
L1, exact). Efetov's supersymmetry method computes the density of states of such a random
Hamiltonian by averaging a ratio of two determinants written as one Gaussian integral over ordinary
and anticommuting variables; for one copy its saddle point is exactly free probability's compression
formula and reproduces the known minimum (Belinschi–Collins–Nechita) to fifteen digits. For two copies
`V ⊗ V̄` the operator is a product of a "retarded" and an "advanced" factor, and the method predicts
what it predicts for every such product: a small sector of special vectors forced by an exact symmetry
(here the `k²` vectors `W†(c ⊗ 1)W`, the Bell vector among them) on top of a featureless bulk. The
numerics confirm the picture in its structure (bulk of `V ⊗ V̄` minus the sector = bulk of two
independent random supports; outliers only from the sector) and correct it in a detail that matters:
the Bell vector is **not** an eigenvector of the relevant `T_K`; the outlier is a hybrid. On the bulk,
no vector was found below twice the one-copy minimum. What the method does **not** reach is binding:
binding is a statement about the *convex roof* (an operator lower envelope), not about a minimum, and
at one copy the roof of the flat state already lies far above the minimum (§2.3). The one statement
about `E_C` that the large-`N` tools deliver at once is self-averaging (§5, Statement A).

## 1. The method on one page

**What a superintegral buys.** For a random Hermitian `D × D` matrix `T`, the eigenvalue density is
read off the averaged resolvent `g(z) = D⁻¹ E Tr (z − T)⁻¹ = D⁻¹ ∂_z E log det(z − T)`. The average of
a logarithm is hard (the replica trick computes `E det^n` and continues in `n`). Efetov's way round:
for `Im z, Im z′ > 0`,

    det(z − T) / det(z′ − T) = ∫ dφ̄ dφ dχ̄ dχ  exp(−i φ̄(z′ − T)φ − i χ̄(z − T)χ),

with `φ ∈ C^D` ordinary (commuting) variables, whose Gaussian integral gives `1/det`, and `χ`
anticommuting ("Grassmann") variables, whose Gaussian integral gives `det` (Zirnbauer 2004, Eqs.
(3)–(4)). The smallest example of an anticommuting integral: for one pair, `∫ dχ̄ dχ e^{−aχ̄χ} = a`.
At `z = z′` the ratio is 1 *for every `T`*: the normalisation does not depend on the disorder, so the
average over the disorder can be taken inside the integral first, and `g` is a derivative at `z = z′`.
No replicas.

**Our disorder.** By unitary invariance a Haar subspace `V` of `A ⊗ B` is the column space of a
`km × D` matrix `G` of independent standard complex Gaussians. The eigenvalues of
`T_K = W†(K ⊗ 1)W` solve `det(G†(z − K ⊗ 1)G) = 0`, and `det(z − T_K) = det(G†(z − K⊗1)G)/det(G†G)`;
in the ratio the `det(G†G)` cancels. The exponent is then quadratic in `G`, so `G` can be integrated
out row by row. Row `α` of `G` meets the eigenvalue `κ_α` of `K ⊗ 1` and gives
`sdet(1 + Λ_α Q)⁻¹`, where `Λ_α = diag(z′ − κ_α, z − κ_α)` and `Q` is the 2 × 2 *supermatrix* of
inner products of `(φ, χ)` (its diagonal entries `φ̄φ`, `χ̄χ`; off-diagonal `φ̄χ`, `χ̄φ`). This is the
step where an integral over a large index (`D`, "colour") becomes one over a small one (boson or
fermion, "flavour"); `sdet` is the superdeterminant, `sdet diag(a, b) = a/b` (LSZ, below Eq. (1.10)).
The integrand now depends on the `2D` variables only through `Q`, and the *superbosonization formula*
(Littelmann–Sommers–Zirnbauer, Eq. (1.10), valid for one boson flavour since `1 ≤ D`) replaces the
integral over `(φ, χ)` by one over `Q` with weight `sdet(Q)^D`. Because `K ⊗ 1` has each of its `k`
eigenvalues `m` times, the result is

    E det(z − T_K)/det(z′ − T_K) = ∫ dQ exp( m · [ t k · str log Q − Σ_a str log(1 + Λ_a Q) ] ),

with `str` the supertrace (`str diag(a, b) = a − b`). *Elementary, written here; not reviewed* (the
superbosonization formula is the only input; its hypotheses on the decay of the integrand were not
checked for this integrand).

**The saddle point.** `m` is large, so the integral is dominated by the stationary points of the
bracket. At `z = z′` the relevant one is supersymmetric, `Q = q·1`, where the bracket vanishes (the
normalisation 1 again). Stationarity reads `k⁻¹ Σ_a 1/(1 + (z − κ_a)q) = 1 − t`, and differentiating
in `z` gives `g`. With `w = z + 1/q` and `G_K(w) = k⁻¹ Σ_a 1/(w − κ_a)`:

    g(z) = G_K(w)/t,      z = w − (1 − t)/G_K(w).

This is free probability's compression formula: the law of `T_K` is that of `K` compressed by a free
projection of trace `t`, whose R-transform is `R_K(t·)` (checked by eliminating `w`; *elementary,
written here*). Its lower edge is a one-variable maximum,

    z₋(K) = sup over real w < κ_min of [ w − (1 − t)/G_K(w) ].

*Smallest worked example from this problem* (`free.py`, tests): `k = 2`, `K = −|0⟩⟨0|`. Then
`−z₋(K)` is the largest weight Alice's `|0⟩` can carry on `V`, and the formula gives
`(√(t/2) + √((1−t)/2))²`, the edge of the free product of two projections (`mc-largen`,
Statement 11) and the `a(k,t)` of Belinschi–Collins–Nechita (BCN). At `t = 1/2` it is 1: a product
vector exists, as `mc-largen` Statement 1 proves. For a three-level `K` the predicted density and edge
match a sample at `m = 400` (T2: summed bin error 0.060 over 40 bins; `λ_min − z₋` falls from 0.0289
at `m = 50` to 0.0064 at `m = 400`) — **tested numerically**.

**Zero mode and massive modes.** For one resolvent the saddle point is isolated; the fluctuations
around it are Gaussian with a positive "mass" (curvature) and only correct `g` by `O(1/m)`. For a
*product* of a retarded and an advanced resolvent, `(z − T)⁻¹ ⊗ (z̄ − T)⁻¹`, the saddle point is not
isolated: an exact symmetry of the integrand, broken only by `z − z̄`, turns it into a whole manifold
of saddle points. Directions along the manifold cost nothing ("zero modes", Goldstone modes); the
integral over the manifold is the *nonlinear sigma model*; all other directions are massive
(Zirnbauer 2004, around Eq. (15); Efetov 2005, section on Goldstone modes). Physically the zero mode is
the *diffuson*: the slow mode forced by conservation of probability. Its smallest example is a
random unitary `U`: the vector `Ω = Σ_i e_i ⊗ ē_i` is fixed by every `U ⊗ Ū`, and
`E[U ⊗ Ū]` is the projection onto it (Bordenave–Collins, Proposition 1). Here, two copies `V ⊗ V̄`
inherit this fixed vector and everything the deterministic matrices `E_ac ⊗ 1` make of it: the `k²`
vectors `Z = span{W†(c ⊗ 1)W : c ∈ M_k}`, the Bell vector `W†W = 1_D` among them. Everything
orthogonal to `Z` is the *massive sector*.

**Where the method stops.** At two copies `T_K` is of fourth order in `W` (two `W`, two `W̄`), so
after the determinant is written as a superintegral the exponent is quartic in `G` and the row-by-row
Gaussian integration of the paragraph "Our disorder" is not available. The colour–flavour
transformation (Zirnbauer 1996, Eq. (3)) handles `U` and `U†` in the exponent, i.e. one `U ⊗ Ū`
pair per vertex, but the deterministic `K ⊗ 1` sits between the two copies and does not commute with
them. So for two copies the method supplies a *structural* prediction (sector plus free bulk), not a
computation.

## 2. One copy

### 2.1 Lead L1 is exact

For a density matrix `σ` on Alice, `S(σ) = inf_K [Tr σK + log₂ Tr 2^{−K}]` over Hermitian `K`, with
equality at `K = −log₂ σ` when `σ` is invertible (the difference is the relative entropy of `σ` to
`2^{−K}/Tr 2^{−K}`). Exchanging the two minima,

    m_n(V) = inf_K [ λ_min(T_K) + log₂ Tr 2^{−K} ],      T_K = (W^{⊗n})†(K ⊗ 1)W^{⊗n}.

*Proved* (elementary, written here; not reviewed). "min" in the lead should read "inf": at
`t ≥ 1 − 1/k` the minimiser is a product vector and the optimal `K` runs off to infinity. On the house
example (real states on span{00, 11}: `k = 2`, `m = 2`, `V` fixed, not random) every `T_K` is a
2 × 2 matrix and the formula returns `m_1 = 0` (the vector `|00⟩`, with `K = diag(0, +∞)`).

**At finite size the minimiser is a ground state.** For the minimising `ψ` with Alice state `σ*`,
`ψ` is the ground state of `T_{K*}`, `K* = −log₂ σ*`, and `λ_min(T_{K*}) + log₂ Tr 2^{−K*} = m_1` —
**tested numerically** (T3: ground-state overlap 1 to 10⁻⁹, Legendre value equal to the local-search
minimum to 2·10⁻¹⁰, `k = 2, 3`, `m ≤ 128`, three seeds). The minimisation landscape is rugged: the
spread of local minima found from twelve random starts is up to 0.3 bit at small `m` (T3, last
column); the minimum approaches the limit from below and slowly (at `k = 3`, `t = 0.3`, `m = 128`:
0.58–0.67 against 0.70).

**In the limit L1 reproduces BCN.** If `λ_min(T_K) → z₋(K)` uniformly on bounded sets of `K`, then
`m_1(V) → min_K [z₋(K) + log₂ Tr 2^{−K}]`. Minimising the free formula over all spectra of `K`
(Nelder–Mead, eight starts, nothing assumed about the shape) gives `L_k(a)` of BCN to 5·10⁻¹⁵ at all 17
pairs `(k, t)` tried, and the optimal `K` comes out with one level separated from `k − 1` equal levels
by exactly `log₂((k−1)a/(1−a))`, i.e. `K = −log₂ diag(a, (1−a)/(k−1), …)` (T1) — **tested
numerically**; for the two-level `K` the identity is *elementary* (`λ_min(T_K) = β(1 − a)` for
`K = β(1 − |0⟩⟨0|)`, then minimise over `β`). The convergence `λ_min(T_K) → z₋(K)` is *proved* by
strong convergence: `T_K` is a polynomial in one Haar unitary and the deterministic matrices `Q`
(projection onto the first `D` coordinates) and `E_ac ⊗ 1_m`, all of fixed norm, which is the setting
of Collins–Male, Theorem 1.4; uniformity follows from `‖T_K − T_K′‖ ≤ ‖K − K′‖` and a finite net on the
compact set `‖K‖ = 1`; since `λ_min(T_K) = min_ψ Tr σ_ψ K` is positively homogeneous in `K`, this is
Hausdorff convergence of the convex hull of the reachable Alice states, and the minimum of the
(concave, uniformly continuous) entropy over a set equals its minimum over the convex hull. So L1 gives an independent
route to BCN's Theorem 5.2 limit, through a ground-state energy; BCN's own route was not compared here.

### 2.2 Lead L2 is exact, and it is the right frame for formation

By duality (`rf-duality`), `E_F(P_V/D) = max{tr H : ⟨ψ|H|ψ⟩ ≤ s(ψ) for all unit ψ ∈ V}` with
`tr = Tr/D`. Inserting L1, "for all `ψ`, for all `K`, `⟨ψ|H|ψ⟩ ≤ ⟨ψ|T_K|ψ⟩ + log₂ Tr 2^{−K}`" is the
same as "for all `K`, `H ≤ T_K + log₂ Tr 2^{−K}` as operators". So

    F_n = max{ tr H : H ≤ T_K + log₂ Tr 2^{−K} · 1 for every Hermitian K on A^n }

*proved* (elementary, written here; not reviewed). Scalar `H` gives `m_n`. For `K = Σ_j K_j` a sum of
one-site terms, `T_K` and the free energy split over sites, so a sum of one-site feasible `H` is
feasible against every such `K`; it can fail only against `K` that is not a sum of one-site terms,
i.e. `K = −log₂ σ` for a correlated Alice state `σ`. This is `mc-ladder` Statement 3a in Legendre form.
On the house example `V = span{00, 11}` the constraint family is that of real 2 × 2 matrices and the
optimal `H` is the tangent plane of `rb-formation`.

### 2.3 Formation of the flat state at one copy

**Numbers** (T4, `ef_bounds.py`: column generation; the upper value is an actual ensemble whose mean
matches `P_V/D` to solver precision, the lower value is `tr H − v` with `v` the largest violation found
by local search from sixteen starts per round, so it is numerical, not certified). The two bounds
agree to four digits in every row with `D ≤ 4`; at `D = 5–6` the column generation has not converged
after 60 rounds and the gap is up to 0.09 (`k = 2`, `t = 1/2`, `D = 6`). The gap to the minimum is
large: at `k = 2`, `t = 1/4`, `D = 6`, `m_1 ≈ 0.33` while `E_F ∈ [0.618, 0.632]`; at
`k = 3`, `t = 1/3`, `D = 5`, `m_1 ≈ 0.21–0.24` while `E_F ≈ 0.614–0.617`; at the qubit half fraction
`m_1 = 0` exactly and `E_F` is already 0.15–0.20 at `D = 3` and at least 0.13 at `D = 4–6` (T4). **Tested numerically**, two seeds per
size, tiny sizes only.

**What the method says about the limit.** Two things are provable with standard tools and one is a
prediction.

- *Self-averaging* (§5, Statement A): `E_F(P_V/D)` and `E_C(P_V/D)` concentrate around their medians,
  with constants depending on `k` only.
- *Bracket*: `L_k(a) ≤ lim inf E_F(P_V/D) ≤ lim sup E_F ≤ U(k, t)` (`mc-largen` Statement 11 for the
  upper end), and at `(k, t) = (2, 1/2)` the lower end is strict (`mc-largen` Statements 1–2: `m_1 = 0`,
  `E_C ≥ 0.019953`).
- *Prediction (heuristic)*: `E_F(P_V/D)` has a deterministic limit `e_F(k, t)`, the convex roof, at the
  trace, of the function "entropy of Alice's restriction" on the state space of the limiting algebra
  generated by the `T_ac` (the compressed free product of `M_k` with a projection of trace `t`), and
  `e_F(k, t) > L_k(a)` for every `0 < t < 1`. Argument: by strong convergence the cone of operators
  `H ≤ T_K + c(K)` converges to its free counterpart; the saddle point has nothing to say about which
  `H` is optimal. Confidence in the strict inequality: high (the near-minimisers of one `T_K` span a
  vanishing fraction `μ([a − η, a])` of `V`, a square-root edge, and an ensemble of the flat state must
  give them weight equal to that fraction; the rotation of these spaces with `K` is what is not
  controlled). Confidence in the existence of the limit: moderate.

So **L5(iii) is answered only by a bracket and tiny-size numbers**; `E_F(flat_V) − m_1(V)` is of order
one at every size computed and, at `(2, 1/2)`, provably so in the limit.

## 3. Two copies

### 3.1 Lead L3: the operator picture is exact; the diffuson reading is not

A vector of `V ⊗ V̄` is an operator `X = W Φ W†` with `Φ` a `D × D` matrix; Alice holds both copies of
`A`, Bob both copies of `B`, and the entropy of the vector is that of the squared operator-Schmidt
coefficients of `X` across `A | B` (normalised). Rank-one `Φ = |u⟩⟨v|` is the product `u ⊗ v̄` with
entropy `s(u) + s(v)`; `Φ = 1_D/√D` is the Bell vector, whose component along `1_A ⊗ 1_B` has squared
weight exactly `t` (`⟨1_{km}, P_V⟩/√(kmD) = √t`). `T_K(Φ) = Σ K_{ab,cd} T_ac Φ T_db` with
`T_ac = W†(E_ac ⊗ 1)W = W_a†W_c` — all *proved* (elementary; the identity `⟨Ψ|K⊗1|Ψ⟩ = Tr Kσ` is in the
tests to 10⁻¹³). For `K = −|β⟩⟨β|`, `β` the Bell vector of `A ⊗ Ā`,

    T_{−β}(Φ) = −k⁻¹ N*(N(Φ)),     N(Φ) = Σ_a W_a Φ W_a†   (the channel from V to Bob).

**The "Ward identity" is half true.** `N*(1_m) = Σ_a W_a†W_a = W†W = 1_D` exactly. But
`N(1_D) = Tr_A P_V`, which is `t k · 1_m` only on average; its fluctuation `Δ = Tr_A P_V − tk·1_m` has
operator norm of order one. Hence `T_{−β}(1_D) = −k⁻¹(tk·1_D + N*(Δ))` and **the Bell vector is not
an eigenvector of `T_{−β}`**, not even approximately in norm. Its Rayleigh quotient is
`−(t + (1 − t)/k²)` in the limit (BCN, Theorem 6.2; T5 last column). The spectrum of `T_{−β}` is minus
`1/k` times the squared singular values of the channel superoperator, the object of
González-Guillén–Junge–Nechita: their Theorem 4.2 bounds the largest singular value below by the Bell
value, Theorem 5.5 bounds the rest (`g_{k,λ}`, their Eq. (17), with `λ = tk`), Theorem 6.1 gives the gap.
So "the gap is the random-quantum-expander statement" is right, and is a theorem, for `K = −β`.

**What the numbers show** (T5, `two_copy_spectra.py`, `D ≤ 32`, three seeds; *tested numerically*):

- At `k = 3`, `t = 0.3` there is a separated lowest eigenvalue on `V ⊗ V̄` (−0.425 at `D = 32`, against
  −0.386 for the next and −0.393 for the lowest of two independent supports), **below** the Bell
  value −0.375. Its eigenvector has weight 0.596 in `Z`, almost all of it (0.591) on the Bell vector.
  So the outlier is a hybrid of the Bell vector with the bulk, and the inequality of GGJN Theorem 4.2 is
  strict here.
- At `k = 2`, `t = 0.25` the Bell value (−0.440) lies inside the bulk, there is no separated outlier,
  and the weight of the ground state in `Z` falls with `D` (0.452, 0.222, 0.183, 0.151).
- For a random entangled `K` the ground state's weight in `Z` falls to 0.004–0.015 at `D = 32`.

Reading (*prediction, heuristic*): the sector `Z` acts like a finite-rank perturbation ("spike") of a
free bulk; an eigenvalue leaves the bulk when the coupling is strong enough (the
Baik–Ben Arous–Péché mechanism), and then its eigenvector has a definite overlap below 1 with the
sector. "Hastings' violation is the diffuson" is therefore **false as an exact statement**: the Bell
vector lies in the zero-mode sector and supplies the low entropy, but the extremal vectors of `T_K`
are mixtures of the sector with massive modes, and whether a separated mode exists depends on
`(k, t, K)`. The minimum-entropy vector need not be the Bell vector either; Collins–Fukuda–Nechita
show Bell is best only among maximally entangled-type inputs that do not depend on the channel.

### 3.2 The bulk is the bulk of two independent supports

*Prediction (heuristic)*: on the massive sector of `V ⊗ V̄`, and on all of `V ⊗ V` (where `U ⊗ U` has
no fixed vector), the spectrum of `T_K` converges to that of `Σ K_{ab,cd} t_ac ⊗ t̄_db` in the minimal
tensor product of two copies of the limiting algebra, i.e. to the same limit as for two **independent**
supports `V₁ ⊗ V̄₂`. The heuristic is Bordenave–Collins' 0–1 law ("the sole known obstructions to
strong asymptotic freeness are the fixed points of a representation"), applied beyond its hypotheses.

*Tested numerically* (T5): for `K = −β`, a partially entangled `K` and a random `K`, the medians and 5 %
quantiles of the massive sector and of `V₁ ⊗ V̄₂` agree to about 0.005 at `D = 32`; the largest
difference between any inner quantile (1 %–99 %) at `D ≥ 24` is 0.018. The lowest eigenvalue on
`V ⊗ V` differs from that on `V₁ ⊗ V₂` by at most 0.029 (seed means, `D ≥ 16`), comparable to edge
fluctuations at these sizes; no separated outlier on `V ⊗ V` was seen.

**Not covered by any theorem read** (§5 lists them): Collins–Male covers one copy; Bordenave–Collins
(Theorem 2, Corollary 3) and Magee–de la Salle (Theorem 1.1) cover `U ⊗ Ū` and higher tensor
representations off the fixed points, but only with coefficient matrices of fixed size acting on an
auxiliary space, not with `n`-dependent deterministic matrices acting inside the tensor space (our
`Q ⊗ Q̄` and `(E_ac ⊗ 1) ⊗ (E_bd ⊗ 1)`); Parraud (Theorem 1.2) allows a huge deterministic second
factor but requires it to be deterministic (not `Ū`) and has no deterministic matrices on the random
side, which his Theorem 1.3 adds only after an inflation `n ≥` a power of `log N` ("one cannot consider
the optimal case n = 1"). The obstacle the task names is real.

### 3.3 Lead L4: the lemma, stated properly — and what it does not decide

**Lemma (no weight on a small sector).** *Elementary, written here; not reviewed.* Let `S` be a
`j`-dimensional subspace of a support `𝒱` of dimension `N`, Alice's dimension `d_A`, and `ρ = P_𝒱/N`
the flat state. Let `M_⊥ = min{s(Ψ) : Ψ ∈ 𝒱 ⊖ S, unit}`. Then for every `0 < δ < (1 − 1/d_A)²`,

    E_F(ρ) ≥ (1 − j/(δN)) · ( M_⊥ − √δ log₂(d_A − 1) − h₂(√δ) ).

*Proof.* (1) In any ensemble `{p_i, Ψ_i}` of `ρ`, `Σ p_i ⟨Ψ_i|P_S|Ψ_i⟩ = Tr(P_S ρ) = j/N`
(`mc-largen` Statement 7). (2) By Markov's inequality the weight of members with
`⟨Ψ_i|P_S|Ψ_i⟩ ≥ δ` is at most `j/(δN)`. (3) A unit `Ψ` with `⟨Ψ|P_S|Ψ⟩ = x < δ` has a unit
`Ψ′ = (1 − P_S)Ψ/‖·‖ ∈ 𝒱 ⊖ S` with `|⟨Ψ|Ψ′⟩|² = 1 − x`, so the trace distance of the two pure states,
and hence of their Alice states, is `√x < √δ`. (4) Audenaert's continuity bound (Winter 2016, Lemma 1)
gives `s(Ψ) ≥ s(Ψ′) − √δ log₂(d_A − 1) − h₂(√δ) ≥ M_⊥ − …`. (5) Drop the members of step 2 (entropy
≥ 0). ∎

For two copies of a Haar support, `𝒱 = V ⊗ V̄`, `N = D²`, `S = Z`, `j = k²`, `d_A = k²`. Taking
`δ = D^{−1}` gives `F_2(α ⊗ ᾱ) ≥ M_⊥ − O(D^{−1/2} log k)` with constants depending on `k` only. On the
house example (`k = 2`, `V = span{00, 11}`, `D = 2`) the lemma is empty (`j/N = 1`).

**Two corrections to the lead.** (i) The dimension condition: the advisor wrote `o(D²/log² D)`
because a continuity bound with `log D` was in mind; Alice's dimension is `k^n`, fixed, so `j = o(D²)`
suffices. (ii) **The lemma bounds `F_2` below by a minimum, and so it decides
"`F_2 ≥ 2m_1 − o(1)`", not binding.** Binding compares `F_2` with `2F_1 = 2E_F(α)`, and
`E_F(α) − m_1(V)` is of order one (§2.3; at `(k, t) = (2, 1/2)` it is at least 0.019953 in the limit
while `m_1 = 0`). So "is `min_{V ⊗ V̄ ⊖ Z} s ≥ 2m_1 − o(1)`?" decides whether Hastings-type
violations carry weight in `F_2`, not whether the flat state binds. **L4 as a route to binding is
false**; the strongest true statement is the lemma above with its consequence for `F_2/2 − m_1`.

### 3.4 The decisive cheap experiment

`massive_min.py`: for `k = 2` (`t = 0.25, 0.375`) and `k = 3` (`t = 0.25, 0.45`), `D` from 6 to 28,
three seeds each, local search (L-BFGS) from 30 random starts plus all products of the three best
one-copy local minima; on the massive sector of `V ⊗ V̄`, on all of `V ⊗ V̄`, on `V ⊗ V`, and on
`V₁ ⊗ V̄₂` (T6). *Tested numerically*:

- Nothing below twice the one-copy minimum was found anywhere: on all of `V ⊗ V̄`, on `V ⊗ V` and on
  `V₁ ⊗ V̄₂` the best vector is the product of one-copy minimisers, to the solver's precision (T6:
  most negative difference in any search and any sample; entanglement between the copies of the best
  vector 2·10⁻¹⁵ bit, T6 last line; most negative difference −6·10⁻¹⁵).
- On the massive sector the minimum **exceeds** `2m_1` at every size, by an amount that shrinks with
  `D` (T6 scaling table: fitted exponents between 0.64 and 1.11; the weight of the one-copy product
  minimiser in `Z`, times `D`, stays between 3.4 and 4.0 at `k = 2` and between 4.1 and 5.6 at `k = 3`). This is what one expects if the cheapest massive vectors are products of one-copy
  minimisers with their `O(k²/D)` component along `Z` removed.
- Random starts alone land in local minima well above the product (T6: the landscape has many local
  minima), so the search was seeded with products; a cheap entangled branch with a small basin of
  attraction would not have been found. This is the main weakness of the test.

**What this does and does not show.** At `k ≤ 3` the Bell vector costs far more than two one-copy
minima (T6 last column against `2m_1`), so there is no Hastings-type violation to hide in the sector;
the experiment rules out a *new* cheap branch in the bulk at small `k`, and supports Prediction P6
below. It cannot test the regime `k ≥ 183` where the violation lives.

## 4. Predictions

Each: statement; argument; test; what a proof needs; difficulty.

**P1. One copy through a ground state.** `m_1(V) = inf_K [λ_min(T_K) + log₂ Tr 2^{−K}]` exactly, and
almost surely `m_1(V) → min_K [z₋(K) + log₂ Tr 2^{−K}] = L_k(a)`. Argument: L1, strong convergence.
Test: T1 (17 pairs, 5·10⁻¹⁵), T3. Proof: Collins–Male Theorem 1.4 plus a net; the limit itself is BCN
Theorem 5.2 (proved). Difficulty: low. Status: *proved* modulo writing the net argument.

**P2. The saddle point is free compression.** The density of states of `T_K` is given by
`g(z) = G_K(w)/t`, `z = w − (1 − t)/G_K(w)`, and `λ_min(T_K) → z₋(K)`. Argument: §1. Test: T2.
Proof: the law is Nica–Speicher compression (not fetched here), the edge Collins–Male; the SUSY
derivation is a third route. Difficulty: low.

**P3. Formation of the flat state has a limit strictly above the minimum.** `E_F(P_V/D) → e_F(k, t)`
a.s., `L_k(a) < e_F(k, t) ≤ U(k, t)`. Argument: §2.3. Test: T4 at `D ≤ 6` only (gap to `m_1` from 0.003 at `D = 2`
to 0.47 bit). Proof: concentration is Statement A below; existence of the limit needs a free-probability
description of the cone `{H ≤ T_K + c(K) ∀K}`; strictness needs a quantitative version of "near-minimisers
of `T_K` span a vanishing fraction, uniformly over the rotation of `K`". Difficulty: hard (limit),
moderate (strictness for `t` near `1/2` at `k = 2`, where `mc-largen` already has it).

**P4. Massive bulk = independent bulk.** The spectrum of `T_K` on `V ⊗ V̄ ⊖ Z` and on `V ⊗ V`
converges in Hausdorff distance to the spectrum of `Σ K_{ab,cd} t_ac ⊗ t̄_db` in the minimal tensor
product, the same as for independent supports. Argument: §3.2. Test: T5 (quantiles agree to 0.018 at
`D ≥ 24`). Proof: an extension of Bordenave–Collins Theorem 2 to deterministic `n`-dependent matrices
inside the tensor space (with outliers allowed only from the sector they generate). Difficulty: hard
(research level in random matrix theory).

**P5. Outliers only from the sector, and they are hybrids.** `T_K` on `V ⊗ V̄` has at most `k²`
eigenvalues outside the limit of P4, all with eigenvectors of non-vanishing weight in `Z`; for `K = −β`
the outlier sits below the Bell value whenever it separates. Argument: spike picture. Test: T5 (one
outlier at `k = 3`, weight 0.6 in `Z`; none at `k = 2`). Proof: as P4 plus a BBP analysis; the
position equation is not derived here. Difficulty: hard.

**P6. The massive sector is additive for the minimum.** A.s.
`min{s(Ψ) : Ψ ∈ V ⊗ V̄ ⊖ Z} ≥ 2m_1(V) − o(1)` and `min{s(Ψ) : Ψ ∈ V ⊗ V} ≥ 2m_1(V) − o(1)`.
Consequence by the lemma of §3.3: `F_2(α)/2 ≥ m_1 − o(1)` and `E_F(α ⊗ ᾱ)/2 ≥ m_1 − o(1)`: at two
copies, Hastings-type violations of the minimum carry no weight in the formation of the product target.
Argument: P4 reduces it to additivity of the minimum for two **independent** random supports in the
limit, and products are optimal there in every sample computed. Test: T6 (no counterexample in 60
samples per search type at `k = 2, 3`; massive excess positive and shrinking). Proof: P4 plus
additivity of the limiting minimum on the minimal tensor product (open; for the classically
correlated Alice states that would beat products, the constraints from `K = Σ` of commuting
one-site projections already exclude them — a sketch, not a proof). Difficulty: hard. Confidence:
moderate; the test is weak at the large `k` where it matters.

**P7. The method says nothing about binding.** Binding is `2F_1 − F_2`, a difference of convex roofs;
the saddle point computes spectra (minima over vectors). By P6 and P3 the formation at two copies is
squeezed between `2m_1 − o(1)` and `2e_F`, an interval of width `2(e_F − L_k(a))`, of order one.
Neither of L5(ii)'s alternatives follows from the calculation: "the massive sector is additive" gives
`F_2 ≥ 2m_1 − o(1)`, which is **not** `F_2 = 2F_1 − o(1)`. Which of the two the truth is, the method
does not predict; I would not put a confidence on either.

## 5. The statement to prove

**Statement A (self-averaging of the cost).** *Hypotheses*: `k ≥ 2` and `0 < t < 1` fixed;
`D_m = ⌊tkm⌋`; `V_m` the range of the first `D_m` columns of a Haar unitary `U_m` on `C^k ⊗ C^m`;
`α_m = P_{V_m}/D_m`. *Claim*: there are constants `c, C > 0` depending only on `k` such that for all
`r > 0`,

    P( |E_C(α_m) − med E_C(α_m)| > r ) ≤ C exp(−c · t · m² · r⁴ / log⁴(k/r)),

and the same for `E_F(α_m)` and for `F_n(α_m)/n` at each fixed `n` (constants then depending on `k^n`).
Hence `E_C(α_m) − med E_C(α_m) → 0` almost surely. *Proof sketch* (not reviewed): (1)
`½‖UQU†/D − U′QU′†/D‖₁ ≤ ‖U − U′‖_HS/√D` (Hölder, `‖Q‖₂ = √D`). (2) Winter 2016, Corollary 4:
`|E_C(ρ) − E_C(σ)| ≤ 2δ log₂ k + (1 + δ) h(δ/(1 + δ))` with `δ = √(ε(2 − ε))`, `ε = ½‖ρ − σ‖₁`, and
`k` the smaller local dimension — no dependence on `m`. (3) Concentration of measure on `SU(km)` (the function is
invariant under the centre `U ↦ e^{iθ}U`) for functions with a given modulus of continuity in the
Hilbert–Schmidt metric (Anderson–Guionnet–Zeitouni,
Theorem 4.4.27, as quoted by Bordenave–Collins p. 3; **not fetched, constant to be checked**).
(4) Borel–Cantelli. *What is known*: Collins–Parraud prove concentration for the BCN set of reachable
singular values (a minimum-type quantity), not for a roof; mc-largen proves almost-sure bounds, not
concentration. It is a modest statement, but it is a statement about `E_C` from rigorous large-`N`
theory, it is uniform in the number of copies, and it is what lets every numerical sample of this
note stand for the typical support. On the house example it is empty (no randomness).

**Statement B (the target suggested by the method; open).** Under the same hypotheses, almost surely

    lim inf_m [ min{ s(Ψ) : Ψ ∈ V_m ⊗ V_m, unit } − 2 m_1(V_m) ] ≥ 0,
    lim inf_m [ min{ s(Ψ) : Ψ ∈ (V_m ⊗ V̄_m) ⊖ Z_m, unit } − 2 m_1(V_m) ] ≥ 0,

and consequently (lemma of §3.3, proved) `lim inf [F_2(α_m)/2 − m_1(V_m)] ≥ 0` and
`lim inf [E_F(α_m ⊗ ᾱ_m)/2 − m_1(V_m)] ≥ 0`. The route the method suggests: (B1) strong convergence of
`T_K` on the two sectors to the minimal tensor product (P4) — **not available**; (B2) additivity of the
minimum over states of the minimal tensor product of two copies of the limiting algebra — **open, and
the real mathematical content**; (B3) BCN's convexity argument to pass from the support function to the
minimum, as at one copy. A prover should first try (B2) in the special case of `K` diagonal in a product
basis (where the limiting algebra is commutative and the question is classical), then the general case.

**Theorems from the literature it would rest on** (each read locally; what it covers; where it stops):

| Source | Covers | Stops |
|---|---|---|
| Collins–Male, Thm 1.4 | strong convergence of Haar unitaries with deterministic matrices, fundamental representation | one copy only |
| Bordenave–Collins, Thm 2, Cor. 3, Prop. 1 | `Ū^{⊗q₋} ⊗ U^{⊗q₊}` off its fixed points, `q ≤ c log n/log log n`; `E[U⊗Ū]` = projection on fixed points | coefficients of fixed size on an auxiliary space; no deterministic matrices inside the tensor space |
| Magee–de la Salle, Thm 1.1 | the same up to `k + ℓ ≤ n^{A}`, `A < 1/42` | same restriction on coefficients |
| Parraud, Thms 1.2–1.3 | Haar/GUE ⊗ `1_M` with a deterministic second factor of size `exp(o(N^{2/3}))`; deterministic matrices on the random side after inflation | second factor must be deterministic; inflation `n ≥ polylog N` |
| Chen–Garza-Vargas–Tropp–van Handel | a soft method from `1/N` expansions of expected traces; random permutations, stable representations | Haar unitaries with deterministic coefficients inside a tensor space not treated |
| González-Guillén–Junge–Nechita, Thms 4.2, 5.5, 6.1 | gap between the top two singular values of a random channel superoperator, `k` Kraus operators, `d_n ∼ λn` | only `K = −β`; the top value is bounded by the Bell value, not identified |
| Hastings 2007 | random mixed-unitary channels are quantum expanders (Schwinger–Dyson moments) | square channels of random unitaries, not isometries onto a subspace |
| Lancien–Pérez-García | gap of transfer operators of random MPS | same type of object, other ensemble |
| Collins–Fukuda–Nechita | among channel-independent entangled inputs, the Bell state minimises the output entropy asymptotically | not a minimum over all inputs |
| Collins–Parraud | concentration of the BCN set | one copy, minima |
| BCN (local, `mc-largen`) Thms 5.2, 6.2 | one-copy limit set; Bell output spectrum | — |
| Winter 2016, Lemma 1, Cor. 4 | Fannes–Audenaert; uniform continuity of `E_F`, `E_C` with the smaller local dimension | — |
| Zirnbauer 1996 Eq. (3); Littelmann–Sommers–Zirnbauer Eq. (1.10); Zirnbauer 2004 Eqs. (3)–(4); Efetov 2005 | colour–flavour transformation; superbosonization; Gaussian integrals; sigma model | heuristic at the level used here (no error terms) |
| Fyodorov 2004, Eq. (3) | counting critical points by `E|det|` of a random Hessian, computed with SUSY | not used: the landscape of §2.1 (many local minima) is where it would enter |

## 6. Unresolved / failed

- **Leads.** L1: right (with "inf"). L2: right. L3: the operator picture is right; "the gap is the
  random-quantum-expander statement" is right for `K = −β` (GGJN); "Hastings' violation is the diffuson"
  is **not exact** — the Bell vector is not an eigenvector of `T_{−β}` (fluctuation of `Tr_A P_V`), the
  outlier is a hybrid with Bell weight about 0.6 at `k = 3`, `t = 0.3`, and there is no outlier at all at
  `k = 2`, `t = 0.25`; whether the rest of the spectrum is the free one is supported numerically (P4) and
  not covered by any theorem read. L4: the lemma holds (with `o(D²)`, not `o(D²/log² D)`), but it bounds
  `F_2` by a **minimum** and so does not decide binding; L4 as stated (binding decided by the massive
  minimum) is false, because `E_F(α) − m_1` is of order one. L5(i): proved for `m_n` at `n = 1`,
  heuristic for `n ≥ 2` and for `F_n`; L5(ii): neither alternative follows (P7); L5(iii): bracket and
  tiny-size numbers only. L6: what is and is not covered is in the table of §5.
- **The accepted node.** Nothing in `mc-largen` is contradicted. One remark: its Statement 7 is used
  here exactly as stated; its corollary that a lone Bell ray carries weight `1/D²` is sharpened by the
  lemma of §3.3 to the whole `k²` sector. The node's "Assessment at the Bell-violating Haar fractions"
  says that vanishing binding at a fixed fraction is consistent with every bound there; this note adds
  nothing that changes that.
- **Not done**: the outlier equation; formation bounds beyond `D = 6`; any test at large `k`; the
  supersymmetric treatment of the fourth-order two-copy problem; the counting of local minima of §2.1
  (Fyodorov's method), which would quantify how rugged the one-copy landscape is.
- **Weakness of the main test**: seeded local search in dimension up to `2·28²` real parameters cannot
  exclude a narrow cheap basin.

## Proposed dictionary entries {.unnumbered}

`T_K` (the tilt Hamiltonian `W^{⊗n}†(K ⊗ 1)W^{⊗n}` on the `n`-copy support); `Z` (the zero-mode sector
`span{W†(c ⊗ 1)W}` of `V ⊗ V̄`); `z₋(K)` (lower edge of the free compression of `K`).

## References fetched {.unnumbered}

All in `refs/<folder>/` with `paper.pdf`, `paper.txt`, `abstract.txt`; fetched 2026-12-11 by
`scratch/large-n-susy/fetch.sh`. Efetov's 1983 review (Adv. Phys.) and his book are not on arXiv and
were not fetched; Efetov 2005 and Zirnbauer 2004 stand in for them. Anderson–Guionnet–Zeitouni and
Nica–Speicher were not fetched.

- `collins-2011-strong-haar-deterministic-1105.4345` — Collins, Male; Theorem 1.4.
- `bordenave-2020-nontrivial-representations-2012.08759` — Bordenave, Collins; Proposition 1, Theorem 2, Corollary 3.
- `magee-2024-quasi-exponential-representations-2409.03626` — Magee, de la Salle; Theorem 1.1.
- `parraud-2024-tensor-random-deterministic-2410.04481` — Parraud; Theorems 1.2, 1.3.
- `chen-2024-new-approach-strong-convergence-2405.16026` — Chen, Garza-Vargas, Tropp, van Handel; abstract and §3 read for scope.
- `collins-2020-concentration-random-subspaces-2012.00159` — Collins, Parraud; abstract.
- `hastings-2007-quantum-expanders-0706.0556` — Hastings; Eqs. (1)–(3), abstract.
- `gonzalez-guillen-2018-spectral-gap-random-channels-1811.08847` — González-Guillén, Junge, Nechita; Theorems 4.2, 5.5, 6.1, Eq. (17).
- `lancien-2019-correlation-length-mps-1906.11682` — Lancien, Pérez-García; abstract only.
- `collins-2011-minimizing-output-entropy-1111.6269` — Collins, Fukuda, Nechita; abstract.
- `zirnbauer-1996-colour-flavour-chao-dyn-9609007` — Zirnbauer; Eq. (3).
- `littelmann-2007-superbosonization-0707.2929` — Littelmann, Sommers, Zirnbauer; Eq. (1.10).
- `zirnbauer-2004-supersymmetry-method-math-ph-0404057` — Zirnbauer; Eqs. (1)–(4), (15).
- `fyodorov-2004-complexity-landscapes-cond-mat-0401287` — Fyodorov; Eq. (3).
- `efetov-2005-random-matrices-supersymmetry-cond-mat-0502322` — Efetov; section on Goldstone modes and the sigma model.
- Already local and used: `winter-2015-tight-continuity-1507.07775` (Lemma 1, Corollary 4);
  `belinschi-2013-one-bit-1305.1567` via `mc-largen`.
