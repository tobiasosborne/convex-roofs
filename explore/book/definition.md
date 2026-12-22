# The roof is the least expected cost of a random vector with given covariance

Notes, 22 December 2026. Nothing here is accepted. Unless marked otherwise every claim is `proved here`.

## The page

**Definition.** A *cost* is a continuous real function F on C^d with F(zψ) = |z|² F(ψ). For a
positive matrix ρ (no normalisation)

    R_F(ρ) = min { E F(Ψ) : Ψ a random vector with E ΨΨ† = ρ }.

Two properties are immediate. *R_F = F on pure states:* covariance ψψ† forces Ψ = zψ with
E|z|² = 1. *R_F is convex and homogeneous:* R_F(sρ) = s R_F(ρ), and R_F(ρ+σ) ≤ R_F(ρ) + R_F(σ),
by tossing a fair coin between √2 Ψ and √2 Φ. The minimum exists: replacing Ψ by its rescaling to
the sphere |ψ|² = tr ρ, and the probability P by |Ψ|² P / tr ρ, changes neither expectation, and
the laws on a sphere with a given covariance form a compact set.

Call Ξ *isotropic* if E ΞΞ† = I. Examples: a standard Gaussian vector; √d times a uniformly random
member of an orthonormal basis; v_i/√p_i with probability p_i, for a measurement Σ v_i v_i† = I.

**Lemma (lifting).** Let K be any matrix. The random vectors with covariance KK† are exactly the
KΞ with Ξ isotropic.
*Proof.* KΞ has covariance KK†. Conversely let Ψ have covariance KK†. Then Ψ lies in the range of K
almost surely. Let K⁺ be the inverse of K from its range to (ker K)^⊥, zero on (range K)^⊥, and N an
independent centred random vector whose covariance is the projector onto ker K. Put Ξ = K⁺Ψ + N.
Then KΞ = Ψ, and E ΞΞ† = K⁺KK†K⁺† + E NN† = I. ∎

**Theorem 1 (change of variables).** R_F(KρK†) = R_{F∘K}(ρ) for every matrix K, square or not,
invertible or not. In particular R_F(ρ) = R_{F∘√ρ}(I): every roof is a problem about isotropic vectors.
*Proof.* By the lemma for K√ρ, the vectors with covariance KρK† are the K(√ρ Ξ), and by the lemma
for √ρ the √ρ Ξ are the vectors with covariance ρ. ∎

**Theorem 2 (duality).** R_F(ρ) = sup { tr Hρ : ⟨ψ|H|ψ⟩ ≤ F(ψ) for all ψ }: the best quadratic form
below the cost. If ρ has full rank the sup is attained, and then Ψ is optimal if and only if
F(Ψ) = ⟨Ψ|H|Ψ⟩ almost surely; r² values of Ψ suffice (r = rank ρ, at every rank).
*Proof.* If H ≤ F then E F(Ψ) ≥ E⟨Ψ|H|Ψ⟩ = tr Hρ, with equality exactly as stated. For ρ of full rank
the convex function R_F has a supporting plane at ρ: R_F(σ) ≥ R_F(ρ) + tr H(σ−ρ) for all σ ≥ 0. With
σ = sρ, s near 1 on either side, homogeneity gives R_F(ρ) = tr Hρ. So R_F(σ) ≥ tr Hσ, and σ = ψψ†
gives H ≤ F. A point of a cone in a real space of dimension r² (the Hermitian matrices on the support)
is a positive combination of r² of its generators; apply this to the ψψ† with ψ in the support of ρ
and F(ψ) = ⟨ψ|H|ψ⟩. For singular ρ use ρ+εI: its H has
tr Hρ = R_F(ρ+εI) − ε tr H ≥ R_F(ρ+εI) − ε R_F(I), which tends to R_F(ρ) by Theorem 3. ∎

**Theorem 3 (a roof is no steeper than its cost).** Let d(ρ,σ) be the least root mean square distance
(E|Ψ−Φ|²)^{1/2} between random vectors with covariances ρ and σ (this is the Bures distance). If F has
Lipschitz constant Λ on the unit ball, R_F has the same Λ for d on {ρ ≥ 0, tr ρ ≤ 1}, exactly.
*Proof.* Let Ψ be optimal for ρ and (Ψ₀,Φ₀) a closest pair (it exists: only the
joint covariance matters, and these form a compact set). Write the joint covariance of (Ψ₀,Φ₀) as
(K;L)(K;L)†, K stacked on L, so ρ = KK†, σ = LL†. By the lemma Ψ = KΞ; put Φ = LΞ. The pair (Ψ,Φ)
has the joint covariance of (Ψ₀,Φ₀), so E|Ψ−Φ|² = d². By homogeneity F has Lipschitz constant Λ|ψ|
near ψ; integrating along the segment, |F(ψ)−F(φ)| ≤ ½Λ(|ψ|+|φ|)|ψ−φ|. By Cauchy-Schwarz
R_F(σ) − R_F(ρ) ≤ E[F(Φ)−F(Ψ)] ≤ ½Λ(√tr ρ + √tr σ) d ≤ Λd. Exchange ρ and σ. No smaller constant
works: on pure states R_F = F and d(ψψ†,φφ†) = min_θ |ψ − e^{iθ}φ|. ∎
(A cost that is only continuous is a uniform limit of Lipschitz ones on the sphere; so is its roof.)

**Theorem 4 (the slope).** Let ρ have full rank and let F be differentiable at the values of an optimal Ψ
(the value 0 left out). Then R_F is differentiable at ρ, and

    |∇R_F(ρ)|² = E |∇F(Ψ)|²     (slope of R_F measured with d).

The squared slope of the roof is the average squared slope of the cost over an optimal ensemble.
*Proof.* Take H from Theorem 2. F − ⟨·|H|·⟩ ≥ 0 vanishes at Ψ, so ∇F(Ψ) = 2HΨ. Hence
E ∇F(Ψ)Ψ† = 2Hρ, which determines H; a convex function with one supporting plane is differentiable.
Along σ = LL†, R_F changes to first order by Re tr (2HK)†(L−K), where ρ = KK† and K, L are d×2d. Choosing L nearest to
K (then ‖L−K‖₂ = d(ρ,σ), by the lemma), the slope is at most ‖2HK‖₂; it is attained along L = K + εHK. And
‖2HK‖₂² = 4 tr H²ρ = E|2HΨ|². ∎

**Theorem 5 (what a roof is).** On the states, R_F is the only continuous convex function that equals F
on pure states and is affine on some segment through every mixed state.
*Proof.* R_F is affine on the convex hull of an optimal finite ensemble: it is at most the average cost
there, with equality at the interior point ρ. Now let S be another such function, ρ a state, and
work on the support of ρ (Theorem 3 gives the continuity of R_F). Let tr Hσ ≤ S(σ) be a supporting plane at ρ. The contact set
{S(σ) = tr Hσ} is compact and convex. An extreme point of it is pure: through a mixed one S is affine on
a segment, S − tr H· is ≥ 0 there and 0 inside, so it is 0 on the segment, which lies in the set. So ρ
is a mixture of pure states of contact, and S(ρ) = tr Hρ = the average of F over them ≥ R_F(ρ).
Convexity gives S ≤ R_F. ∎

**The idea in a sentence.** A state is a covariance matrix, a preparation is a random vector, and a
random vector is a square root of the covariance applied to white noise.

## On the circle

A real vector Ψ in the plane is a complex number, and its square is the Bloch vector: the rebit state
with Bloch vector z + ix is E|Ψ|² = 1, E Ψ² = z + ix. The rebit roof is the least E F(Ψ) for a random
point of the plane with given second moments. All proofs hold for real vectors, with r(r+1)/2 for r².

- *Bilinear cost.* F = 2|ψ₁ψ₂|, that is f = |sin t|: R = |x|, H = ±X. This is the concurrence.
- *The slope, for any cost f = g(|sin t|) whose roof is g(|x|)*, such as the entanglement of formation,
  g(s) = h₂((1+√(1−s²))/2): the two optimal points have sin t = x and equal cost. After subtracting that
  cost, both sides of Theorem 4 are 4(1−x²) g'(|x|)², at every x ≠ 0 inside the disc.
- *Chebyshev's inequality is a rebit roof.* If no value of the optimal Ψ has Ψ₁ = 0 (true in almost every
  basis), reweight by |Ψ₁|² and put T = Ψ₂/Ψ₁: R_F(ρ) = ρ₁₁ min E F(1,T) over random T in C^{r−1} with
  given mean and covariance. For the rebit T is a random real number with given mean and variance, and H is
  the best parabola below g(t) = F(1,t). For g = 1 on |t| < k and 0 elsewhere (not continuous, but the
  minimum exists), mean 0 and variance s² ≤ k², the parabola 1 − t²/k² gives
  min P(|T| < k) = 1 − s²/k², attained at T ∈ {0, k, −k}. The qubit is the same with T complex.

## Sharp

- *Theorem 1* needs nothing. *Theorem 2:* the sup need not be attained at singular ρ, so the seed's
  "max" is `false (counterexample)`. Rebit, F = −|ψ₁ψ₂|, ρ = |0⟩⟨0|, R_F(ρ) = 0: H₁₁ = 0 and H ≤ F force
  2H₁₂ ≤ −1 and −2H₁₂ ≤ −1 (let ψ₂ → 0 with either sign). The form that is always attained is
  R_F(ρ) = max { tr G : ⟨ψ|G|ψ⟩ ≤ F(√ρ ψ) }: apply Theorem 2 on the support of ρ.
- *Theorem 3:* the constant is exact on tr ρ ≤ 1. On states one may subtract c|ψ|² from F first, so Λ can
  be replaced by min_c Lip(F − c|ψ|²) ≤ √(osc(f)² + Lip(f)²), Lip(f) the greatest slope of f per angle
  between rays. `nodes/rf-continuity.tex` has osc(f) + Lip(f).
  The slope of f alone is not enough. Qubit, θ the angle from |0⟩, f = min(1, Lθ),
  L = max sin²θ/θ = 0.7246: here |1⟩⟨1| ≤ F with contact at both poles, so R_F(diag(1−p,p)) = p, whose
  slope at p = 1/2 is 1 > L.
- *Theorem 5:* continuity is needed. F = |ψ|² on the rebit, S = 0 inside the disc and 1 on the circle.

## What the definition trivialises

- The unitary freedom of ensembles (Schrödinger; Hughston, Jozsa, Wootters): it is the lemma.
- Filters, restriction to a support, embeddings, isometries, "a measurement on the purification": all
  Theorem 1, with no inverse and no case distinction by rank.
- Monotones: if F(ψ) ≥ Σ_j F(K_jψ) for all ψ, then R_F(ρ) ≥ Σ_j R_F(K_jρK_j†). Apply the K_j to an
  optimal Ψ. No probabilities to renormalise.
- Continuity at changes of rank, laborious in `rf-continuity`: one coupling, a better constant, and the
  separate estimates for weight and ray become one, because F carries both.

## Known before

Classical, recalled, not checked: ensembles and purifications; convex duality; the Bures distance as the
transport distance between centred Gaussians; Chebyshev by duality; monotones from pure-state costs
(Vidal). Uniqueness as in Theorem 5 is in `nodes/an-equation.tex`, which attributes the ingredients to
Uhlmann (2010) and Oberman and Silvestre (2011). The mechanism of Theorem 3 (one preparation for both
states) is credited to Nielsen in `nodes/rf-continuity.tex`. I did not open `refs/`. I have not seen
Theorem 1 for non-invertible K, the exact constant in Theorem 3, or Theorem 4 stated for roofs; no search
was made, so none is claimed as new.

## Checked how

`scratch/book-definition/check.py` (seed 1, real vectors, linear programmes on grids), `numerical`:
lifting with a 2×4 matrix K, 50 cases, covariance error below 2e-15; Theorem 1 with four random 2×3
matrices K, the two sides agree to 6e-6 (grid of 30000 points); Theorem 4 at eight random rebit states and
costs, the two sides agree to 0.5 per cent (grid of 6000 points); Theorem 3 on 96 pairs, largest ratio to
the bound 0.38. The two examples under Sharp and the parabola were checked by hand only.

## Rejected formulations

- *Probability measures on pure states.* Correct, but weight and ray are separate, so every map needs a
  renormalisation, and continuity needs two estimates.
- *The seed's transport map* T = σ^{1/2}(σ^{1/2}ρσ^{1/2})^{-1/2}σ^{1/2}. It works for ρ of full rank and
  gives the same distance. The lemma gives the coupling at every rank with no formula.
- *The chart (1,T) as the definition.* Good picture, but it privileges a basis and loses the minimum when
  the optimal vector has Ψ₁ = 0.

## Loose ends

- For the entropy cost F is Lipschitz on the ball, since its gradient is −2ψ log λ in Schmidt form. So
  the formation obeys |ΔE_F| ≤ Λ_m d with no remainder term, m the smaller local dimension.
  `numerical` (`entropy.py`, searched only over spectra with two distinct values, best c): Λ_m in bits is
  1.912, 2.518, 2.919, 3.846 for m = 2, 3, 4, 8, and 1.045 log₂ m at m = 1024. `guess`: Λ_m / log₂ m → 1.
- The best constant on states alone (trace one) is open; it lies between Lip(f) and min_c Lip(F − c|ψ|²).
- Theorem 4 for costs that are not differentiable, and at singular ρ, was not studied.
