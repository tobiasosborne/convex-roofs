---
title: "The whole project on a circle: roofs of a rebit"
date: 2026-12-08 (paused at 11:55Z on the advisor's wind-up order)
---

# Unfinished

This file was paused on the advisor's urgent wind-up order (quota), about 15 minutes into the
task. It holds the conventions, which are final, and the mathematics worked out by hand. **No
script has been written, nothing has been computed, and no source has been fetched.** So nothing
here is tagged [NUMERICS] or [CITED]. Each claim tagged [PROVED] has its argument written below
in full or in compressed form, but no second reader has checked any of them.

Missing, in the order the task gave it:

1. **Numerics** (`src/`, `runs/`): the Toeplitz semidefinite programme, the linear programme on
   a grid and the lower convex hull of the sampled space curve, checked against each other and
   against the closed formulas; the examples cos²θ, cos 3θ, cos 4θ, a generic quartic and the
   entropy; the truncation study for the entropy; the boson matrices for N = 2, 3, 4; the level
   L_N against the roof. None started.
2. **Pictures**: the interactive page `index.html` and the static figures in `figures/`. None
   started. The design plan was: series tokens without the band, the space curve on a cylinder,
   the disc tiled by chords and flat faces, and a pointer-driven ensemble with its dual
   polynomial. The 3D lower hull would be computed in JS, so that the user could edit the
   Fourier coefficients of the cost live.
3. **The advisor's widened scope (11:35Z)**: one section per accepted node on the circle
   (fd-ensembles, rf-duality and rf-continuity, fd-fock, bo-lift and bo-gap, bo-lastparticle,
   bo-twobody, bo-freebose with von Mises and Bessel, sy-count, rf-ratio and rf-flat, bo-schur
   and bo-formation); a larger boson section; Monge–Ampère on the disc; the Gibbs density cooling
   to atoms; and the closing table "the same statement four times". Only the outline in §7 below
   exists.
4. **Sources to fetch** before anything here is marked [CITED]: B. Simon, "OPUC on one foot",
   arXiv:math/0502485 (Verblunsky's theorem, the Szegő recursion, and the sign and conjugation
   convention for α_n). A source for the Carathéodory–Toeplitz and Fejér–Riesz theorems, though
   §3 proves both.
5. **Review**: an independent Opus was to attack §§2–6 (rerun, smallest cases, counterexamples).
   Not done.

Where I was: I had read the brief, NORTHSTAR, CLAUDE.md, the dictionary and the nodes I was told
to read, and had derived §§2–6 on paper. The next step was to write `src/rebit/examples.py`, which
would fix the example costs exactly, and to brief the helpers.

# 1. Conventions (final; the qubit document in `explore/qubit/` may rely on them)

- **Rebit.** A real 2×2 density matrix ρ = (I + zZ + xX)/2 with z² + x² ≤ 1. Its *Bloch number*
  is the complex number **m = z + i x** (|m| ≤ 1). (New symbol; see Dictionary proposals.)
- **Pure rebits.** P(θ) = (I + cos θ Z + sin θ X)/2, θ ∈ [0, 2π), the Bloch angle. Its vector is
  cos(θ/2)|0⟩ + sin(θ/2)|1⟩ = exp(−iθY/2)|0⟩. On the circle, m = e^{iθ}.
- **Measures.** μ is a probability measure on the circle (an ensemble measure of real rays). Its
  Fourier coefficients are **c_ℓ = ∫ e^{iℓθ} dμ(θ)**, with c_0 = 1 and c_{−ℓ} = conj(c_ℓ). The
  mean of μ is ρ exactly when **c_1 = m**.
- **Costs.** For a real function f on the circle, **f̂_ℓ = (1/2π) ∫ f(θ) e^{−iℓθ} dθ**, so that
  f = Σ_ℓ f̂_ℓ e^{iℓθ} and f̂_{−ℓ} = conj(f̂_ℓ). Then **∫ f dμ = Σ_ℓ f̂_ℓ c_ℓ**.
  The letter k is the degree of a cost (the dictionary's "polynomial cost of degree k"), ℓ is a
  Fourier frequency, and N is the number of bosons.
- **Toeplitz matrix of a sequence.** **𝕋_k(c)** is the (k+1)×(k+1) matrix with entries
  (𝕋_k)_{jl} = c_{l−j}, for j, l = 0, …, k. Its first row is (1, c_1, …, c_k). For a vector
  v = (v_0, …, v_k), write v(w) = Σ_j v_j w^j. Then **v* 𝕋_k(c) v = ∫ |v(e^{iθ})|² dμ**.
  (The blackboard letter avoids the dictionary's T_N(f), which is the Berezin–Toeplitz operator.)
- **Rebit roof.** R_f(m) = min{∫ f dμ : μ a probability measure on the circle with c_1 = m}.
  This is the convex roof over *real* ensembles. It can differ from the project's roof over all
  (complex) rays of C² (§6.3).
- **Witness on the circle.** A real affine function y(θ) = a + Re(conj(b) e^{iθ}), with a real
  and b complex. This is y_W for the real witness W = aI + (Re b) Z + (Im b) X. Here
  e(W) = min_θ (f − y_W), and the contact set is the set of θ where the minimum is attained.
- **Bosons.** |θ;N⟩ = (cos(θ/2)|0⟩ + sin(θ/2)|1⟩)^{⊗N} = exp(−iθJ_y)|0…0⟩, with
  J_y = dΓ(Y)/2. Its components in the J_y eigenbasis |ℓ⟩_y (eigenvalues
  ℓ = −N/2, …, N/2, in increasing order) are a_ℓ e^{−iℓθ}, where a_ℓ = ⟨ℓ|0…0⟩ and
  |a_ℓ|² = binom(N, N/2+ℓ)/2^N. D_a = diag(a_ℓ). (D alone is the dictionary's dimension D_N,
  hence the subscript.)

# 2. The roof of a trigonometric polynomial is one semidefinite programme

**Costs of degree k.** [PROVED] The entries of P(θ) are 1/2 ± (cos θ)/2 and (sin θ)/2. A
polynomial of degree ≤ k in them is therefore a trigonometric polynomial of degree ≤ k in θ.
Conversely, every trigonometric polynomial of degree k is a polynomial of degree k in
(cos θ, sin θ) = (z, x) on the circle.

**Theorem A (the rebit roof as a Toeplitz programme).** [PROVED, given Lemma B] For f of degree k,

  R_f(m) = min { f̂_0 + 2 Re Σ_{ℓ=1}^{k} f̂_ℓ c_ℓ : c_0 = 1, c_1 = m, 𝕋_k(c) ⪰ 0 }.

The programme is exact and needs no hierarchy. The objective and both equalities are linear in c.
Positivity of the measure enters only through the one constraint 𝕋_k(c) ⪰ 0, of size (k+1)×(k+1).
*Proof.* ∫ f dμ depends on μ only through c_0, …, c_k. By Lemma B, the sequences (c_0, …, c_k)
that come from probability measures are exactly those with c_0 = 1 and 𝕋_k(c) ⪰ 0. ∎

**Lemma B (Fejér–Riesz and Carathéodory–Toeplitz).** [PROVED]
(i) A trigonometric polynomial t of degree ≤ k with t ≥ 0 on the circle is |q(e^{iθ})|² for an
algebraic polynomial q of degree ≤ k.
(ii) (c_0, …, c_k) with c_0 = 1 is the coefficient sequence of a probability measure exactly when
𝕋_k(c) ⪰ 0.
*Proof of (i).* Write w^k t(w) = p(w), an algebraic polynomial of degree ≤ 2k with
w^{2k} conj(p(1/w̄)) = p(w), because t is real on |w| = 1. Its roots off the circle therefore
come in pairs r, 1/r̄. Its roots on the circle have even multiplicity, since t ≥ 0 does not change
sign there. Let q have one root from each off-circle pair, half of each circle root, and leading
constant chosen so that |q|² = t at one point. Then |q(e^{iθ})|² and t are both nonnegative
trigonometric polynomials with the same roots and multiplicities, so their ratio is a positive
constant, which is 1.
*Proof of (ii).* Necessity is v*𝕋v = ∫|v|² dμ ≥ 0. For sufficiency, let K be the set of vectors
(∫ e^{iℓθ} dμ)_{ℓ=0..k} over finite positive measures μ. It is a convex cone. It is closed,
because its base c_0 = 1 is the image of the compact set of probability measures. If c ∉ K,
separation in R^{2k+1} gives a real trigonometric polynomial t of degree ≤ k with
Σ t̂_ℓ c_ℓ < 0 ≤ Σ t̂_ℓ c'_ℓ for all c' ∈ K. Point masses give t ≥ 0 on the circle. By (i),
t = |q|², and Σ t̂_ℓ c_ℓ = q*𝕋_k(c)q ≥ 0 by the computation in the conventions. This is a
contradiction, so c ∈ K. ∎

**The dual.** [PROVED] By rf-duality, Statement 3(c), R_f(m) = max over affine
y = a + Re(conj(b) e^{iθ}) with f − y ≥ 0 of a + Re(conj(b) m). For degree k ≥ 1, f − y ≥ 0
holds exactly when f − y = |q(e^{iθ})|² with deg q ≤ k (Lemma B(i)), which is a semidefinite
constraint on the Gram matrix of q. The contact set of an optimal witness is the zero set of q on
the circle, so it has at most k points. Every optimal measure lives on it (rf-duality,
Statement 3(a)). In Toeplitz terms, the complementary slackness is 𝕋_k(c*) q = 0: the optimal
Toeplitz matrix is singular and its kernel holds q. The atoms are read off as the roots of a
kernel vector on the circle (the idea behind Pisarenko's method).

**Atom counts.** [PROVED] Some optimal ensemble has at most 3 atoms. This is Carathéodory's
argument in the plane (rf-duality, Statement 1, step ⟨1⟩1, with real dimension 2 + 1). But the
contact set can have up to k points, and when it has ≥ 4 points the optimal measure need not be
unique. Example: cos 4θ at m = 0 has contact set {π/4 + jπ/2}, and the measures with weights
(p, q, p, q), p + q = 1/2, are all optimal. *So the advisor's "at most three points" holds for
some optimal ensemble, not for the contact set.*

**Never a density.** [PROVED] If f is not affine (some f̂_ℓ ≠ 0 with ℓ ≥ 2) and |m| < 1, no
optimal measure has a density. An optimal measure lives on the ≤ k zeros of q ≢ 0.

# 3. Which measures we allow: the table

| measures allowed | programme in the Fourier coefficients | type | returns | status |
|---|---|---|---|---|
| all probability measures | c_1 = m, 𝕋_k(c) ⪰ 0 | one SDP, size k+1 | the roof, attained | [PROVED] (Thm A) |
| densities in L² (Σ\|c_ℓ\|² < ∞) | c_1 = m, 𝕋_k(c) ≻ 0 (open) | SDP over an open set | the roof as an infimum, not attained if f is not affine | [PROVED]: densities give every positive-definite c, since a dense convex subset of a closed convex set in finite dimension contains its relative interior. Singular 𝕋_k forces atoms. |
| densities that are trig polynomials of degree ≤ M | c_ℓ = 0 for ℓ > M, and the density ≥ 0, itself a Fejér–Riesz SDP of size M+1 | SDP | upper bounds U_M ↓ roof | value [PROVED] to be an upper bound; the rate is a [GUESS] of 1/M², by smearing each atom with a squared Fejér kernel at a double zero of f − y_W − e |
| n atoms | rank 𝕋_k(c) ≤ n | nonconvex; LP in the weights for fixed atoms | n ≥ 3: the roof. n = 2: can be strictly larger (inside the flat triangle of cos 3θ) | [PROVED] for n ≥ 3; the n = 2 example is [GUESS] until computed |
| atoms on a fixed grid of G angles | weights p_j ≥ 0, Σp_j = 1, Σp_j e^{iθ_j} = m | **linear programme** | upper bound; error O(1/G²) for smooth f is a [GUESS] | — |

*Correction to the owner's lead "a linear programme in Fourier coefficients":* the objective and
the mean constraint are linear in c, but positivity of the measure is not a finite set of linear
constraints on c. It is infinitely many: ∫|q|²dμ ≥ 0 for every q. The Toeplitz condition packs
them into one semidefinite constraint. The programme is linear only in the weights of fixed
atoms. [PROVED, by Lemma B]

# 4. Schur parameters: the shape of M(ρ)

**Proposition C.** [PROVED] Suppose 𝕋_{n−1}(c) ≻ 0. Then the c_n for which 𝕋_n(c) ⪰ 0 form the
closed disc with centre s_n = b*𝕋_{n−2}^{−1}a and radius R_n = det𝕋_{n−1}/det𝕋_{n−2}.
Here a = (c̄_1, …, c̄_{n−1}) and b = (c_{n−1}, …, c_1) are the parts of the first and last columns
that sit next to the middle block. Write c_n = s_n + R_n γ_n with |γ_n| ≤ 1. Then
R_{n+1} = R_n(1 − |γ_n|²), so R_n = Π_{j<n}(1 − |γ_j|²) with γ_1 = m. In particular
**c_2 = m² + (1 − |m|²)γ_2**, which confirms the advisor's formula.
*Proof.* Partition 𝕋_n with the middle block 𝕋_{n−2} (Toeplitz shift invariance) and the corners
1, c_n. 𝕋_n ⪰ 0 exactly when the 2×2 Schur complement
[[1 − a*𝕋^{−1}a, c̄_n − a*𝕋^{−1}b], [c_n − b*𝕋^{−1}a, 1 − b*𝕋^{−1}b]] is ⪰ 0. Reversal plus
conjugation (J𝕋J = conj 𝕋) makes the two diagonal entries equal. The Schur determinant formula
makes each of them det𝕋_{n−1}/det𝕋_{n−2}. Then det of the complement ≥ 0 gives the disc. The
recursion for R follows from det𝕋_n = det𝕋_{n−1}·R_n(1 − |γ_n|²). Check, n = 2:
det𝕋_2 = (1 − |m|²)² − |c_2 − m²|². ∎

**Reading.** [PROVED for finite sections; the infinite statement is Verblunsky's theorem, to be
CITED] The Bloch number is the first parameter of every ensemble: γ_1 = m. The ensemble is the
rest of the sequence (γ_2, γ_3, …), each in the closed unit disc. A measure with exactly n atoms
is one whose sequence first reaches the unit circle at γ_n, after which the sequence stops. So for
every mixed rebit (|m| < 1) **the set of ensembles M(ρ) is parametrised by the same space**, a
product of closed discs cut at the first unimodular entry, independent of m. The γ_n coincide
with the Verblunsky coefficients up to sign, conjugation and an index shift [GUESS; the
convention has to be checked against Simon]. *Is it the natural picture?* For the shape of the set
it is; for the optimisation it is not. Mixing is not affine in γ, and the cost of a degree-k f is
a polynomial in γ_2, …, γ_k, not a linear function. The Toeplitz coordinates c are the convex
ones.

**The centre of M(ρ).** [PROVED] γ = (m, 0, 0, …) gives c_ℓ = m^ℓ for ℓ ≥ 0. This is the Poisson
(harmonic) measure seen from m: the law of the exit point of a Brownian motion started at m. Its
cost is the harmonic extension u_f(m) = f̂_0 + 2Re Σ_ℓ f̂_ℓ m^ℓ.

# 5. Closed formulas

**Quadratics.** [PROVED] For f of degree 2,

  R_f(m) = u_f(m) − 2|f̂_2|(1 − |m|²),

where u_f(m) = f̂_0 + 2Re(f̂_1 m + f̂_2 m²) is the harmonic extension. The only free coefficient is
c_2 = m² + (1 − |m|²)γ_2, and Re(f̂_2 c_2) is least at γ_2 = −conj(f̂_2)/|f̂_2|. This value of γ_2
lies on the unit circle and does not depend on m. So the optimal ensemble is unique, has 2 atoms,
and the chords through every m are parallel: the disc is ruled by one family of parallel chords.
Checks:
- f = cos²θ = z²: f̂_0 = 1/2, f̂_2 = 1/4, and R = 1/2 + Re(m²)/2 − (1 − |m|²)/2 = z². This matches
  rf-duality's opening and bo-gap's roof 0 at the centre.
- f = Var(A) for real A = a_0 I + a_z Z + a_x X, with α = a_z + i a_x: f = |α|²/2 − Re(ᾱ²e^{2iθ})/2.
  Then R = (|α|²|m|² − Re(ᾱ²m²))/2 = |α|²|m|² − (α·r)², which is F_Q/4 for a qubit, as in
  rf-ratio. The rf-ratio optimum is real for real ρ and A, so the rebit roof equals the qubit
  roof here.

**cos 3θ and cos 4θ.** [PROVED] min f = −1 is attained at 3 points (an equilateral triangle) and
at 4 points (a square) respectively. On the convex hull of those points the roof is −1: a flat
face. For cos 4θ the ensemble inside the square is not unique (§2). The chords outside the flat
faces have not yet been computed.

**The entropy of a Z measurement.** f(θ) = h_2((1 + cos θ)/2) = F(|sin θ|), where F is the
dictionary's rate function (since √(1 − sin²θ) = |cos θ| and h_2 is symmetric). [PROVED]

  R_f(m) = F(|x|), with x = Im m.

*Proof.* F is convex and increasing on [0, 1] (rf-flat, step ⟨1⟩1), so φ(x, z) = F(|x|) is convex
on the disc and equals f on the circle. For any ensemble, Σ p_i f(θ_i) = Σ p_i F(|x_i|) ≥ F(|x|),
by Jensen's inequality and |Σ p_i x_i| ≤ Σ p_i |x_i|. The two points (x, ±√(1 − x²)) attain it.
∎ The tiling is all vertical chords x = const. On span{|00⟩, |11⟩} the cost f is the
entanglement entropy of cos(θ/2)|00⟩ + sin(θ/2)|11⟩. The complex roof is also F(|x|): on all
rays, concurrence = √(n_x² + n_y²) ≥ |n_x|, and the same Jensen step applies. So the rebit roof
equals E_F on the real states of that span. f is π-periodic, so only even frequencies occur, and
near θ = 0, f ≈ (θ²/4)log₂(4e/θ²). Hence the [GUESS]: |f̂_ℓ| ~ ℓ^{−3}, and the uniform error of
degree-k approximation is ~ log k / k². Truncation would then converge much faster than the
log N/N gap of the boson levels in bo-rate. These are two different approximations
(approximating the cost by a polynomial versus relaxing to all N-boson states), so the rates need
not match. Untested.

# 6. Bosons on the circle

**6.1 Mixtures of real condensates are exactly D_a 𝕋 D_a†.** [PROVED, given Lemma B(ii)]
From the conventions, ⟨ℓ|θ;N⟩ = a_ℓ e^{−iℓθ}. So
Γ_N[μ]_{ℓℓ'} = a_ℓ ā_{ℓ'} ∫ e^{−i(ℓ−ℓ')θ} dμ = a_ℓ ā_{ℓ'} c_{ℓ'−ℓ}, that is,
**Γ_N[μ] = D_a 𝕋_N(c) D_a†**. All a_ℓ ≠ 0. So an N-boson state Γ is a mixture of real
condensates exactly when **G = D_a^{−1} Γ D_a^{−†} is constant along its diagonals**. Then
G ⪰ 0 is automatic, and Lemma B supplies the measure. The diagonal condition alone says that the
J_y distribution of Γ is binomial(N, 1/2). Every real condensate has its spin in the x–z plane,
and rotation about y does not change J_y.

**6.2 The level and the roof as two programmes over the same matrix.** [PROVED as stated; the
weights still have to be computed] Let G = D_a^{−1}ΓD_a^{−†}. The one-body constraint
Γ^{(1)} = ρ and the energy Tr(H_N Γ) are linear in G. Since J_z and J_x are tridiagonal in the
J_y basis, the constraint involves only the first off-diagonal of G. Since H_N is a k-body
operator, the energy involves only the diagonals |l − j| ≤ k. Then **L_N^pol = min over all
G ⪰ 0**, while **R_f = the same minimum over Toeplitz G ⪰ 0**. The gap of bo-lift is exactly the
gap between a positive matrix and a positive Toeplitz matrix under these weighted linear
functionals.

**6.3 bo-gap in this picture.** [PROVED for the structure; the matrices are not yet printed]
For f = cos²θ at m = 0, the roof-optimal mixture is the two equatorial condensates θ = ±π/2. Its
G is Toeplitz with c_ℓ = cos(ℓπ/2) = (1, 0, −1, 0, 1, …). The level minimiser for even N is the
Dicke vector |N/2, N/2⟩, the J_z = 0 vector. Its J_y components are proportional to Wigner
d^{N/2}_{ℓ0}(π/2), which vanish when N/2 + ℓ is odd. So G = (b/a)(b/a)* is rank one, with a
checkerboard of zeros, and in particular zeros on alternate diagonal entries. Its J_y
distribution has a parity that no mixture of real condensates can have. That is the offending
state, and its energy is −1/(N−1) against the roof 0 (bo-gap). It is real, so the rebit level
and the qubit level agree here.

**Real versus complex roof.** [PROVED] They can differ. f = 1 on the circle is the restriction
of 1 − y² on the sphere. Its rebit roof is 1, while the complex roof at m = 0 is 0, from the two
poles ±y.

# 7. Planned sections (not written)

The node-by-node sections of the widened scope; Monge–Ampère (det D²u = 0 off the flat faces,
with linearity along the chords); the Gibbs density e^{(y_W−f)/τ}/Z with c_1 = m. For f = 0 this
is von Mises, with Z = I_0(|b|) a Bessel function. The sphere's finite-sum formula (sinh) should
become a Bessel function because the circle is not a Kähler phase space with a torus action of
the right dimension; that is a [GUESS]. Last-particle rounding for small N; sy-count weights; the
table "the same statement four times".

# Dictionary proposals

- **m = z + ix**, the Bloch number of a rebit ρ = (I + zZ + xX)/2.
- **c_ℓ(μ) = ∫ e^{iℓθ} dμ**, Fourier coefficients of a measure on the circle of real rays;
  **f̂_ℓ** for a cost, with the sign above.
- **𝕋_k(c)**, the Toeplitz matrix (𝕋_k)_{jl} = c_{l−j}. It is distinct from T_N(f).
- **γ_n**, the Schur parameters of a positive Toeplitz sequence (§4).
- **D_a = diag(a_ℓ)**, the J_y amplitudes of |0…0⟩.
- **R_f(m)**, the rebit (real-ensemble) roof. It may differ from roof_f.

# What surprised me

That every mixed rebit has the *same* space of ensembles, a product of discs (§4), with the
state as nothing but the first coordinate. And that the entire boson gap for a rebit is the
question "is this positive matrix Toeplitz?".

# Top risks

1. Lemma B's proofs are compressed. The circle-root step of Fejér–Riesz and the
   separation/closedness step of Carathéodory–Toeplitz need a careful reader.
2. In §6.2 the claim that the marginal touches only the first off-diagonal and the energy only
   |l − j| ≤ k is argued from tridiagonality, not computed. Check it on N = 2, 3, 4.
3. The rates (1/M², 1/G², log k/k²) are guesses.
