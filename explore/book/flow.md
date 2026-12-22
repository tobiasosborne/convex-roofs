# Fidelity is the pairing: the polar of a roof is the roof of the polar

Notes, 22 December 2026. Nothing here is accepted. Unless marked otherwise every claim is `proved here`.
The seed (the roof commutes with the Hopf-Lax flow) is true. It is the shifted form of a simpler
theorem with no time in it, Theorem 1. Notation of `definition.md`; the lifting lemma is proved there.

## 1. The theorem

**Setting.** A cost F(ψ) = |ψ|² f(ψ/|ψ|) with f > 0, lower semicontinuous, the value +∞ allowed (not
everywhere). R_F(ρ) = min E F(Ψ) is its convex roof, S_G(ρ) = max E G(Ψ) the concave roof of G, both over
random vectors with E ΨΨ† = ρ. The *polar* of F is F*(ψ) = max_{φ≠0} |⟨φ|ψ⟩|² / F(φ), so that
|⟨φ|ψ⟩|² ≤ F(φ) F*(ψ). (√F* is the norm dual to the set F ≤ 1, possibly only a seminorm, so F* is finite and
continuous.) On matrices the pairing is the root fidelity: √Fid(ρ,σ) = tr|√ρ√σ| = the greatest
Re E⟨Φ|Ψ⟩ over pairs of random vectors with covariances σ and ρ.

**Statement.**  max_σ Fid(ρ,σ) / R_F(σ) = S_{F*}(ρ) for every ρ ≥ 0, the maximum over all σ ≥ 0, σ ≠ 0.

**Proof.** *≤.* Let Φ be optimal for σ. By the lifting lemma it has a partner Ψ of covariance ρ with
E⟨Φ|Ψ⟩ = √Fid(ρ,σ) (put a best pair in the form (KΞ, LΞ) and choose Ξ so that KΞ = Φ). By Cauchy-Schwarz

    √Fid(ρ,σ) = E⟨Φ|Ψ⟩ ≤ E √(F(Φ) F*(Ψ)) ≤ √( E F(Φ) · E F*(Ψ) ) ≤ √( R_F(σ) S_{F*}(ρ) ).

*≥.* Let Ψ be optimal for S_{F*}(ρ); finitely many values suffice (Carathéodory). For each value ψ let φ be the
maximiser in F*(ψ), scaled so that F(φ) = ⟨φ|ψ⟩ = F*(ψ) (and φ = 0 if F*(ψ) = 0). Let σ be the covariance of the
resulting Φ. Then R_F(σ) ≤ E F(Φ) = E⟨Φ|Ψ⟩ = S_{F*}(ρ) and √Fid(ρ,σ) ≥ E⟨Φ|Ψ⟩ = S_{F*}(ρ). Divide. ∎

(If S_{F*}(ρ) = 0 both sides are 0. The minimum in R_F exists because F is lower semicontinuous and the laws on
a sphere with given covariance are compact. No measurability question arises, and ρ may be singular.)

**The idea in a sentence.** Fidelity is an inner product of random vectors, so the Cauchy-Schwarz
inequality for vectors, averaged, is the one for states, and equality survives the averaging.

**Two old theorems are the two simplest costs.**
- *F = |ψ|² on a closed set Z of rays, +∞ elsewhere.* Then F*(ψ) = greatest overlap |⟨φ|ψ⟩|² with a unit φ in Z,
  and R_F = tr on the cone over conv Z, +∞ outside. So **the greatest fidelity of ρ with a mixture of members of Z is the
  concave roof of the greatest overlap with Z.** For Z the product states: the fidelity of separability is a
  roof, the geometric measure of entanglement (Streltsov, Kampermann and Bruß 2010; recalled, not checked).
- *F = ⟨ψ|A|ψ⟩, A > 0.* Then F* = ⟨ψ|A⁻¹|ψ⟩, and Fid(ρ,σ) ≤ tr(ρA⁻¹) tr(σA), equality for σ = A⁻¹ρA⁻¹. This is
  the inequality behind Alberti's formula for the fidelity (recalled, not checked).

## 2. The flow

**Statement.** Let F be a lower semicontinuous cost, F ≥ −m|ψ|² with m ≥ 0, and 0 < t < 1/m. Then
R_{Q_tF} = Q_t R_F, where

    Q_tF(ψ) = min_φ [ F(φ) + |ψ−φ|²/t ],    Q_tR(ρ) = min_σ [ R(σ) + d(ρ,σ)²/t ],   d² = tr ρ + tr σ − 2√Fid.

**Proof.** Put G = |·|² + tF > 0, so R_G = tr + tR_F. Minimising G(sφ) − 2Re⟨sφ|ψ⟩ over complex numbers s gives
−|⟨φ|ψ⟩|²/G(φ), so Q_tF = (|ψ|² − G*)/t. In the same way, with s > 0 and sσ, Q_tR_F = (tr ρ − max_σ Fid(ρ,σ)/R_G(σ))/t. By
Theorem 1 this is (tr ρ − S_{G*}(ρ))/t = R_{Q_tF}(ρ). ∎

*Direct proof, without polars.* Both sides are the least E[F(Φ) + |Ψ−Φ|²/t] over pairs with E ΨΨ† = ρ: choose Φ
first, given Ψ, or choose the covariance σ of Φ first. Only the second needs the lifting lemma.

**Which t.** Let −m be the least value of f, m > 0. For tm > 1 both sides are −∞. For tm = 1 the minimum can fail:
F = −|ψ|², t = 1 gives |ψ|² − 2Re⟨φ|ψ⟩, unbounded below. So t < 1/m is exact.

**Consequences.**
1. *Quadratic cost* H: both sides are the form H(1+tH)⁻¹, the solution of the Riccati equation Ḣ = −H². The minimiser
   is φ = (1+tH)⁻¹ψ, and σ = (1+tH)⁻¹ρ(1+tH)⁻¹.
2. *Hamilton-Jacobi.* For F with F − c|ψ|² concave for some c (smooth costs, minima of finitely many
   smooth costs, and every Q_tF, with c = 1/t) the roof is differentiable at every ρ of full rank, and its
   gradient matrix H satisfies ∇F(Ψ) = 2HΨ and

       4 tr H²ρ = E |∇F(Ψ)|²   for every optimal Ψ.

   So Theorem 4 of `definition.md` needs no hypothesis on Ψ here: kinks that point up are never used by an optimal
   ensemble. For 0 < t < 1/m and ρ of full rank, R_t = R_{Q_tF} satisfies **∂_t R_t + tr ρ (DR_t)² = 0**, DR the gradient matrix.
   *Proof.* Take H ≤ F touching at the values of Ψ (Theorem 2 there). At ψ, F lies above a smooth function and, by
   concavity of F − c|·|², below one, with equality at ψ. So F is differentiable there, ∇F(ψ) = 2Hψ. Then
   2Hρ = E ∇F(Ψ)Ψ†. Every supporting plane at ρ satisfies this with the same right side, so H is unique, and a
   convex function with one supporting plane is differentiable. For the equation, let σ be a minimiser in Q_tR_F and
   (Ψ,Φ) the pair of the direct proof. Then Ψ is optimal for Q_tF, Φ is a pointwise minimiser, and 2HΨ = ∇Q_tF(Ψ) =
   2(Ψ−Φ)/t. So Φ = (1−tH)Ψ, σ is unique, and d² = t² tr H²ρ. As min_σ[R_F(σ) + s d²] is concave in s = 1/t with a unique
   minimiser, its derivative in s is d²; hence ∂_t R_t = −d²/t² = −tr H²ρ. ∎
3. *One matrix moves the whole ensemble.* Φ = (1−tH)Ψ: the characteristics of the flow are nonlinear in ψ, but on
   an optimal ensemble they are one linear map, and it carries it to an optimal ensemble of F at σ = (1−tH)ρ(1−tH).
4. *Singular ρ: a maximum.* For the costs in 2 (F finite) and every ρ, with |∂F|(ψ) = limsup (F(ψ)−F(φ))⁺/|ψ−φ| the slope downhill,
   |∂R_F|²(ρ) = max over optimal Ψ of E|∂F|²(Ψ). *Proof.* On any metric space limsup_{t→0}(R−Q_tR)/t = ¼|∂R|² (complete the
   square). For optimal Ψ, R_F − R_{Q_tF} ≥ E(F−Q_tF)(Ψ), and (F−Q_tF)/t → ¼|∂F|² since F has one-sided
   derivatives: this is ≥. For Ψ_t optimal for Q_tF, R_F − R_{Q_tF} ≤ E(F−Q_tF)(Ψ_t); a subsequence tends to an optimal Ψ, and
   |∂F| is the length of the longest supergradient, which is upper semicontinuous: this is ≤. ∎
   The maximum is needed: on R³, F = −2|ψ₃|ψ₁²/|ψ|, ρ = ½diag(1,1,0). All ensembles are optimal; e₁, e₂ gives 2, and
   (e₁±e₂)/√2 gives 1. For kinks that point down (F = 2|ψ₁ψ₂|) the formula at singular ρ was not studied.

## On the circle

*Rounding a kink.* F = 2|ψ₁ψ₂|, so f = |x| on the circle and R_F = |x| on the disc. For 0 < t < 1 the flow gives

    R_{Q_tF} = (1 − √(1−x²)) / (2t)  if |x| ≤ 2t/(1+t²),     (|x| − t)/(1−t²)  beyond.

An arc of an ellipse joined to its two tangents: the kink is rounded and the slopes match. *Proof.* With ψ = (a,b), a ≥ b ≥ 0, the minimum over φ in
the quadrant is ⟨X(1+tX)⁻¹⟩ = (2ab − t(a²+b²))/(1−t²) if b ≥ ta, and b²/t = (1−|z|)/(2t) for unit ψ if not. So the function above is Q_tF
on the circle. It is convex in x and depends on x alone, so it is the roof (use the two points (x, ±√(1−x²))). ∎
On states the first line says that the nearest σ has x = 0: (1−√(1−x²))/2 is the squared distance to the diagonal
matrices, and is Theorem 1 for Z = {|0⟩, |1⟩}: greatest fidelity with a diagonal state (1+√(1−x²))/2.
*The same for any Z on the circle:* the concave roof of max_{u∈Z}(1+u·r)/2 at a point is its greatest fidelity with the polygon
spanned by Z.

## Sharp

- *Theorem 1:* equality for all ρ and F; the constant 1 is seen at F = |ψ|², where it reads Fid ≤ tr ρ tr σ.
- *The other convolution, on the same roof: only an inequality.* With Q^tF(ψ) = max_φ[F(φ) − |ψ−φ|²/t] = −Q_t(−F), the
  concave roof commutes with Q^t. For the convex roof the same coupling gives only R_{Q^tF} ≥ Q^tR_F. Equality is
  `false (counterexample)`: rebit, t = ½, f = 1 at three points of the circle 120° apart, 0 elsewhere. At ρ = I/2, 1 + tQ^tR_F =
  max(1, ½/(1−t)) = 1, since R_F = 0 at every mixed state; but every pure state is within 60° of one of the three, so
  1 + tQ^tf ≥ ¾/(1−t) = 3/2 on the circle. (Narrow continuous bumps do the same.)
- *Heat flow: no.* Averaging over rotations, P F(ψ) = E F(Uψ), gives R_{PF}(ρ) ≥ E R_F(UρU†), because one ensemble must
  serve all U. Strict for the heat flow on the circle, f = |x|, at every time s > 0: at ρ = I/2 the right side is 0, and the
  left is at least min P_s f > 0. The minimum commutes with choosing an ensemble, the average does not.

## Known before

Recalled, not checked: the Hopf-Lax formula and its semigroup; the slope as its derivative on metric spaces
(Ambrosio, Gigli, Savaré); fidelity as the best overlap of purifications (Uhlmann); K ↦ KK† as a Riemannian submersion onto the
Bures metric; Otto's calculus, where probability densities play the part of ρ; the two special cases named above. `refs/` holds neither
of the two papers (only the index was looked at). I have not seen Theorem 1 for a general cost. No search was made, so it is not claimed as
new; its case Z suggests looking first at papers citing Streltsov, Kampermann and Bruß.

## Checked how

`numerical`, scripts in `scratch/book-flow/`.
- `polar3.py` (seed 4): Theorem 1 in C³, F finite on 7 random rays, ρ of rank 3, 3, 2, 1: both sides, each by its own optimisation,
  agree to the six decimals printed.
- `check.py` (seed 2, rebit): R_{Q_tF} = Q_tR_F for 18 random costs (smooth, kinks down, kinks up; negative values allowed), 6 states each:
  largest difference 0.0013 on grids of 1440 angles and 161×720 states. Circle formula at t = 0.2, 0.5: error below 6e-6.
  Four random 5-point sets Z, five states each: 1e-6 or 2e-6. Convex roof with Q^t: difference between −4e-5 and 3.1.
- `slope.py` (seed 3, rebit): 12 minima of three random smooth costs: 4 tr H²ρ = E|∇F|² to 5e-4 relative, no kink used;
  ∂_tR_t = −tr ρH² to 7e-4 relative.
- By hand only: consequence 4 and its example, the 120° example, the heat flow.

## Rejected formulations

- *The seed as the headline.* It needs t, a bound on t and the distance; Theorem 1 needs none and implies it.
- *Equidistant fibres.* Any map with equidistant fibres (here Ψ ↦ E ΨΨ†, or K ↦ KK†) commutes with Hopf-Lax, and the
  expectation of a pointwise minimum is the minimum of the expectation. True and general, but it explains less to a physicist.
- *A general quadratic coupling:* the roof of min_φ[F(φ) + B(ψ,φ)], B a quadratic form bounded below enough for the minima to exist, is
  min over joint covariances Γ with first block ρ of R_F(Γ₂₂) + tr BΓ. Same direct proof; no example that needs it.

## Loose ends

- *Lipschitz bound in one line: no.* The flow gives back the local slope, then one still integrates along a path. The coupling proof
  in `definition.md` is shorter.
- When does the convex roof commute with Q^t? It does for f = |x| (t < 1): there Q^tF = (F + t|ψ|²)/(1−t²) and
  Q^tR_F ≥ tr H(1−tH)⁻¹ρ for H = ±X. `guess`: for F = Q_tG and forms H with 1+tH > 0 it always does.
- Both sides of Theorem 1 are maxima, so trial states and trial ensembles both give lower bounds. An upper bound is tr Aρ for any
  matrix A with F* ≤ ⟨·|A|·⟩. Not explored.
