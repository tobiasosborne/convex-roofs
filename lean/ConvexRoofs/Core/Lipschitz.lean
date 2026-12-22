import ConvexRoofs.Core.Pairing

/-!
# The roof has no steep places

Let `F` be a continuous cost with a gradient of length at most `Λ` at all unit vectors. Then
`|R_F(ρ) - R_F(σ)| ≤ Λ sin A` for all states `ρ` and `σ`, where `cos A = tr |√ρ √σ|` is the root fidelity.

Prepare `ρ` optimally by `Ψ` and take the partner `Φ` of `Ψ` for `σ`. As long vectors `Ψ` and `Φ` are unit vectors at the angle
`A`. Let `g(θ)` be the total cost along the great circle from `Ψ` to `Φ`. The cost is homogeneous of degree two, so its
gradient has the component `2 g` along the vector and `g'` along the motion, and `(2 g)² + g'² ≤ Λ²`. A function with this
property changes by at most `Λ sin A` on an interval of length `A ≤ π/2` (`sub_le_mul_sin`).

The argument uses the gradient only as an upper bound to first order, `F(ψ + ε η) ≤ F(ψ) + ε Re⟨η|g⟩ + o(ε)` for real `ε` of either
sign (`IsTangentAbove`). Such a bound is often easier to prove than differentiability, for instance for the entropy of
entanglement at vectors with vanishing Schmidt coefficients. It is assumed at unit vectors and follows at all others by homogeneity.
Text: `explore/book/BOOK.md`, "Formation has no steep places". Node `ln-core`.
-/

open Matrix Filter Topology
open scoped ComplexOrder Real

namespace ConvexRoofs

/-! ### Functions that touch from above -/

/-- `f` lies near `x` below a function that is equal to it at `x` and has there the derivative `d`. -/
def TouchedAbove (f : ℝ → ℝ) (d x : ℝ) : Prop :=
  ∃ h : ℝ → ℝ, HasDerivAt h d x ∧ (∀ᶠ y in 𝓝 x, f y ≤ h y) ∧ h x = f x

section touched

variable {f f₁ u a : ℝ → ℝ} {d x u' a' : ℝ}

lemma _root_.HasDerivAt.touchedAbove (h : HasDerivAt f d x) : TouchedAbove f d x :=
  ⟨f, h, .of_forall fun _ => le_rfl, rfl⟩

/-- An upper bound to first order is the same as a touching function: take the larger of `f` and the line. -/
lemma touchedAbove_of_forall (h : ∀ δ, 0 < δ → ∀ᶠ y in 𝓝 x, f y ≤ f x + (y - x) * d + δ * |y - x|) :
    TouchedAbove f d x := by
  refine ⟨fun y => max (f y) (f x + (y - x) * d), ?_, .of_forall fun _ => le_max_left _ _, by simp⟩
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro δ hδ
  filter_upwards [h δ hδ] with y hy
  have h1 : 0 ≤ δ * |y - x| := by positivity
  simp only [sub_self, zero_mul, add_zero, max_self, smul_eq_mul, Real.norm_eq_abs]
  rw [abs_of_nonneg (by linarith [le_max_right (f y) (f x + (y - x) * d)])]
  linarith [max_le hy (by linarith : f x + (y - x) * d ≤ f x + (y - x) * d + δ * |y - x|)]

lemma TouchedAbove.congr (h : TouchedAbove f d x) (he : f₁ =ᶠ[𝓝 x] f) : TouchedAbove f₁ d x := by
  obtain ⟨g, h1, h2, h3⟩ := h
  exact ⟨g, h1, by filter_upwards [h2, he] with y hy hy'; rwa [hy'], h3.trans he.eq_of_nhds.symm⟩

lemma TouchedAbove.comp (h : TouchedAbove f d (u x)) (hu : HasDerivAt u u' x) :
    TouchedAbove (fun y => f (u y)) (d * u') x := by
  obtain ⟨g, h1, h2, h3⟩ := h
  exact ⟨fun y => g (u y), h1.comp x hu, hu.continuousAt.eventually h2, h3⟩

lemma TouchedAbove.mul_left (h : TouchedAbove f d x) (ha : HasDerivAt a a' x) (h0 : ∀ᶠ y in 𝓝 x, 0 ≤ a y) :
    TouchedAbove (fun y => a y * f y) (a' * f x + a x * d) x := by
  obtain ⟨g, h1, h2, h3⟩ := h
  refine ⟨fun y => a y * g y, h3 ▸ ha.fun_mul h1, ?_, by simp only [h3]⟩
  filter_upwards [h2, h0] with y hy hy'
  exact mul_le_mul_of_nonneg_left hy hy'

lemma TouchedAbove.sub (h : TouchedAbove f d x) (ha : HasDerivAt a a' x) :
    TouchedAbove (fun y => f y - a y) (d - a') x := by
  obtain ⟨g, h1, h2, h3⟩ := h
  exact ⟨fun y => g y - a y, h1.fun_sub ha, by filter_upwards [h2] with y hy; linarith, by simp only [h3]⟩

lemma TouchedAbove.sum {κ : Type*} [Fintype κ] {f : κ → ℝ → ℝ} {d : κ → ℝ} (h : ∀ k, TouchedAbove (f k) (d k) x) :
    TouchedAbove (fun y => ∑ k, f k y) (∑ k, d k) x := by
  choose g h1 h2 h3 using h
  refine ⟨fun y => ∑ k, g k y, HasDerivAt.fun_sum fun k _ => h1 k, ?_, by simp only [h3]⟩
  filter_upwards [eventually_all.mpr h2] with y hy
  exact Finset.sum_le_sum fun k _ => hy k

/-- If `f` is itself differentiable, the derivatives agree. -/
lemma TouchedAbove.unique (h : TouchedAbove f d x) (hf : HasDerivAt f u' x) : d = u' := by
  obtain ⟨g, h1, h2, h3⟩ := h
  have hmin : IsLocalMin (fun y => g y - f y) x := by
    filter_upwards [h2] with y hy
    rw [h3, sub_self]; linarith
  exact sub_eq_zero.mp (hmin.hasDerivAt_eq_zero (h1.fun_sub hf))

/-- A continuous function with touching functions of derivative at most zero does not grow. -/
lemma le_of_touchedAbove {f' : ℝ → ℝ} {A : ℝ} (hA : 0 ≤ A) (hf : ContinuousOn f (Set.Icc 0 A))
    (h : ∀ θ ∈ Set.Icc 0 A, TouchedAbove f (f' θ) θ) (h0 : ∀ θ ∈ Set.Icc 0 A, f' θ ≤ 0) : f A ≤ f 0 := by
  refine image_le_of_liminf_slope_right_le_deriv_boundary (B := fun _ => f 0) (B' := fun _ => 0) hf le_rfl
    continuousOn_const (fun x _ => hasDerivWithinAt_const _ _ _) (fun x hx r hr => ?_) (Set.right_mem_Icc.mpr hA)
  have hx' := Set.Ico_subset_Icc_self hx
  obtain ⟨g, h1, h2, h3⟩ := h x hx'
  have h4 := (hasDerivAt_iff_tendsto_slope.mp h1).mono_left (nhdsWithin_mono x (s := Set.Ioi x) fun y hy => ne_of_gt hy)
  refine Eventually.frequently ?_
  filter_upwards [h4.eventually_lt_const ((h0 x hx').trans_lt hr), nhdsWithin_le_nhds h2, self_mem_nhdsWithin] with y h5 h6 h7
  refine lt_of_le_of_lt ?_ h5
  have h8 : 0 < y - x := sub_pos.mpr h7
  rw [slope_def_field, slope_def_field, h3]
  gcongr

end touched

/-! ### A function on an arc -/

private lemma hasDerivAt_two_mul_sub (A θ : ℝ) : HasDerivAt (fun θ : ℝ => 2 * θ - A) 2 θ := by
  simpa using ((hasDerivAt_id θ).const_mul 2).sub_const A

private lemma hasDerivAt_weight (A : ℝ) {θ : ℝ} (hc : Real.cos (2 * θ - A) ≠ 0) :
    HasDerivAt (fun θ => Real.cos A * (Real.cos (2 * θ - A))⁻¹)
      (Real.cos A / Real.cos (2 * θ - A) ^ 2 * (2 * Real.sin (2 * θ - A))) θ := by
  refine (((hasDerivAt_two_mul_sub A θ).cos.fun_inv hc).const_mul (Real.cos A)).congr_deriv ?_
  ring

private lemma hasDerivAt_tan_weight (A c : ℝ) {θ : ℝ} (hc : Real.cos (2 * θ - A) ≠ 0) :
    HasDerivAt (fun θ => c * Real.tan (2 * θ - A) / 2) (c / Real.cos (2 * θ - A) ^ 2) θ := by
  have h := HasDerivAt.comp (h₂ := Real.tan) (h := fun θ : ℝ => 2 * θ - A) θ
    (Real.hasDerivAt_tan hc) (hasDerivAt_two_mul_sub A θ)
  refine ((h.const_mul c).div_const 2).congr_deriv ?_
  ring

/-- Change along an arc, for a continuous function that need not be differentiable: `g'(θ)` is the derivative at `θ` of a
function that touches `g` from above. See `sub_le_mul_sin`. -/
theorem sub_le_mul_sin_of_touchedAbove {g g' : ℝ → ℝ} {A Λ : ℝ} (hA0 : 0 ≤ A) (hA : A ≤ π / 2)
    (hgc : ContinuousOn g (Set.Icc 0 A)) (hg : ∀ θ ∈ Set.Icc 0 A, TouchedAbove g (g' θ) θ)
    (h : ∀ θ ∈ Set.Icc 0 A, ∀ x y : ℝ, x * (2 * g θ) + y * g' θ ≤ Λ * √(x ^ 2 + y ^ 2)) :
    g A - g 0 ≤ Λ * Real.sin A := by
  rcases hA.eq_or_lt with rfl | hA
  · have h1 := h _ (Set.right_mem_Icc.mpr hA0) 1 0
    have h2 := h _ (Set.left_mem_Icc.mpr hA0) (-1) 0
    norm_num at h1 h2 ⊢
    linarith
  have hcos {θ : ℝ} (hθ : θ ∈ Set.Icc 0 A) : 0 < Real.cos (2 * θ - A) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hθ.1], by linarith [hθ.2]⟩
  have hcA : 0 < Real.cos A := Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], hA⟩
  -- the weight `cos A / cos (2 θ - A)` is one at both ends
  let β : ℝ → ℝ := fun θ => Real.cos A * (Real.cos (2 * θ - A))⁻¹
  let G : ℝ → ℝ := fun θ => Λ * Real.cos A * Real.tan (2 * θ - A) / 2
  let H' : ℝ → ℝ := fun θ => Real.cos A / Real.cos (2 * θ - A) ^ 2 *
    (Real.sin (2 * θ - A) * (2 * g θ) + Real.cos (2 * θ - A) * g' θ - Λ)
  have hβ (θ) (hθ : θ ∈ Set.Icc 0 A) := hasDerivAt_weight A (hcos hθ).ne'
  have hG (θ) (hθ : θ ∈ Set.Icc 0 A) := hasDerivAt_tan_weight A (Λ * Real.cos A) (hcos hθ).ne'
  have hH (θ) (hθ : θ ∈ Set.Icc 0 A) : TouchedAbove (fun θ => β θ * g θ - G θ) (H' θ) θ := by
    have hc := (hcos hθ).ne'
    have h0 : ∀ᶠ y in 𝓝 θ, 0 ≤ β y := by
      filter_upwards [(hasDerivAt_two_mul_sub A θ).cos.continuousAt.eventually_const_lt (hcos hθ)] with y hy
      exact mul_nonneg hcA.le (inv_nonneg.mpr hy.le)
    have h1 : H' θ = Real.cos A / Real.cos (2 * θ - A) ^ 2 * (2 * Real.sin (2 * θ - A)) * g θ + β θ * g' θ -
        Λ * Real.cos A / Real.cos (2 * θ - A) ^ 2 := by
      simp only [H', β]; field_simp
    rw [h1]
    exact ((hg θ hθ).mul_left (hβ θ hθ) h0).sub (hG θ hθ)
  have h2 : β A * g A - G A ≤ β 0 * g 0 - G 0 := le_of_touchedAbove (f := fun θ => β θ * g θ - G θ) hA0
    ((ContinuousOn.mul (fun θ hθ => (hβ θ hθ).continuousAt.continuousWithinAt) hgc).sub
      fun θ hθ => (hG θ hθ).continuousAt.continuousWithinAt) hH fun θ hθ => by
    have h3 := h θ hθ (Real.sin (2 * θ - A)) (Real.cos (2 * θ - A))
    rw [Real.sin_sq_add_cos_sq, Real.sqrt_one, mul_one] at h3
    exact mul_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith)
  have h3 : 2 * A - A = A := by ring
  have h4 : Λ * Real.cos A * Real.tan A = Λ * Real.sin A := by
    rw [mul_assoc, mul_comm (Real.cos A), Real.tan_mul_cos hcA.ne']
  simp only [β, G, h3, mul_zero, zero_sub, Real.cos_neg, Real.tan_neg, mul_inv_cancel₀ hcA.ne', one_mul, mul_neg, h4] at h2
  linarith

/-- **Change along an arc.** Let `0 ≤ A ≤ π/2`, and let `x · 2 g(θ) + y · g'(θ) ≤ Λ √(x² + y²)` for all real `x`, `y` and
all `θ` in `[0, A]`, that is `(2 g)² + g'² ≤ Λ²`. Then `g(A) - g(0) ≤ Λ sin A`. -/
theorem sub_le_mul_sin {g g' : ℝ → ℝ} {A Λ : ℝ} (hA0 : 0 ≤ A) (hA : A ≤ π / 2)
    (hg : ∀ θ ∈ Set.Icc 0 A, HasDerivAt g (g' θ) θ)
    (h : ∀ θ ∈ Set.Icc 0 A, ∀ x y : ℝ, x * (2 * g θ) + y * g' θ ≤ Λ * √(x ^ 2 + y ^ 2)) :
    g A - g 0 ≤ Λ * Real.sin A :=
  sub_le_mul_sin_of_touchedAbove hA0 hA (fun θ hθ => (hg θ hθ).continuousAt.continuousWithinAt)
    (fun θ hθ => (hg θ hθ).touchedAbove) h

/-! ### Tangents of a cost from above -/

variable {ι κ : Type*} [Fintype ι] [Fintype κ] {F : (ι → ℂ) → ℝ} {Λ : ℝ}

/-- The vector `g` is a *tangent from above* of `F` at `ψ`: in every direction `η`,
`F(ψ + ε η) ≤ F(ψ) + ε Re⟨η|g⟩ + o(ε)` for real `ε` of either sign. Where `F` is differentiable, `g` is its gradient. -/
def IsTangentAbove (F : (ι → ℂ) → ℝ) (ψ g : ι → ℂ) : Prop :=
  ∀ (η : ι → ℂ) (δ : ℝ), 0 < δ → ∀ᶠ ε : ℝ in 𝓝 0, F (ψ + (ε : ℂ) • η) ≤ F ψ + ε * (star η ⬝ᵥ g).re + δ * |ε|

lemma IsTangentAbove.touchedAbove {ψ g : ι → ℂ} (h : IsTangentAbove F ψ g) (η : ι → ℂ) :
    TouchedAbove (fun ε : ℝ => F (ψ + ε • η)) (star η ⬝ᵥ g).re 0 :=
  touchedAbove_of_forall fun δ hδ => by simpa using h η δ hδ

omit [Fintype ι] in
/-- A real factor comes out of a cost squared. -/
lemma IsCost.map_real_smul (hF : IsCost F) (t : ℝ) (ψ : ι → ℂ) : F (t • ψ) = t ^ 2 * F ψ := by
  have h := hF (t : ℂ) ψ
  rwa [Complex.norm_real, Real.norm_eq_abs, sq_abs, Complex.coe_smul] at h

/-- The component of the tangent along the vector is `2 F(ψ)`, because `F` is homogeneous of degree two. -/
lemma IsCost.re_dotProduct_tangent (hF : IsCost F) {ψ g : ι → ℂ}
    (h : TouchedAbove (fun ε : ℝ => F (ψ + ε • ψ)) (star ψ ⬝ᵥ g).re 0) : (star ψ ⬝ᵥ g).re = 2 * F ψ := by
  refine h.unique ?_
  have h1 (ε : ℝ) : F (ψ + ε • ψ) = (1 + ε) ^ 2 * F ψ := by rw [← hF.map_real_smul, add_smul, one_smul]
  simp only [h1]
  simpa using (((hasDerivAt_id (0 : ℝ)).const_add 1).fun_pow 2).mul_const (F ψ)

omit [Fintype ι] in
/-- Along the circle `cos θ ψ + sin θ ω` a cost has the same tangents from above as along the tangent line. -/
lemma IsCost.touchedAbove_circle (hF : IsCost F) {ψ ω : ι → ℂ} {θ d : ℝ}
    (h : TouchedAbove (fun t : ℝ => F ((Real.cos θ • ψ + Real.sin θ • ω) +
      t • (-Real.sin θ • ψ + Real.cos θ • ω))) d 0) :
    TouchedAbove (fun θ : ℝ => F (Real.cos θ • ψ + Real.sin θ • ω)) d θ := by
  have h1 : HasDerivAt (fun s : ℝ => s - θ) 1 θ := (hasDerivAt_id θ).sub_const θ
  have h2 : HasDerivAt (fun s : ℝ => Real.tan (s - θ)) 1 θ := by
    exact (HasDerivAt.comp (h₂ := Real.tan) (h := fun s : ℝ => s - θ) θ (Real.hasDerivAt_tan (by simp)) h1).congr_deriv
      (by simp)
  have h3 := (TouchedAbove.comp (f := fun t : ℝ => F ((Real.cos θ • ψ + Real.sin θ • ω) +
      t • (-Real.sin θ • ψ + Real.cos θ • ω))) (d := d) (u := fun s : ℝ => Real.tan (s - θ)) (x := θ)
      (by rwa [sub_self, Real.tan_zero]) h2).mul_left
    (h1.cos.fun_pow 2) (.of_forall fun s => sq_nonneg _)
  have h5 : ∀ᶠ s : ℝ in 𝓝 θ, Real.cos (s - θ) ≠ 0 := h1.cos.continuousAt.eventually_ne (by simp)
  convert h3.congr (f₁ := fun θ : ℝ => F (Real.cos θ • ψ + Real.sin θ • ω)) ?_ using 1
  · simp
  filter_upwards [h5] with s hs
  rw [← hF.map_real_smul]
  have h6 : Real.cos s = Real.cos (s - θ) * Real.cos θ - Real.sin (s - θ) * Real.sin θ := by
    rw [← Real.cos_add, sub_add_cancel]
  have h7 : Real.sin s = Real.sin (s - θ) * Real.cos θ + Real.cos (s - θ) * Real.sin θ := by
    rw [← Real.sin_add, sub_add_cancel]
  rw [smul_add, smul_smul, Real.tan_eq_sin_div_cos, mul_div_cancel₀ _ hs, h6, h7]
  congr 1
  module

/-- `‖a ψ + b ω‖² = a² ‖ψ‖² + 2 a b Re ⟨ψ|ω⟩ + b² ‖ω‖²` for real `a` and `b`. -/
lemma normSq_real_smul_add (a b : ℝ) (ψ ω : ι → ℂ) :
    normSq (a • ψ + b • ω) = a ^ 2 * normSq ψ + 2 * a * b * (star ψ ⬝ᵥ ω).re + b ^ 2 * normSq ω := by
  simp only [normSq, dotProduct, Complex.re_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Pi.add_apply, Pi.smul_apply, Pi.star_apply, Complex.real_smul,
    Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.star_def, Complex.conj_re, Complex.conj_im]
  ring

/-- Tangents of length at most `Λ` at the unit vectors give tangents of length at most `Λ ‖ψ‖` at all vectors `ψ`, zero included. -/
lemma IsCost.exists_tangent (hF : IsCost F)
    (hg : ∀ ψ : ι → ℂ, normSq ψ = 1 → ∃ g, normSq g ≤ Λ ^ 2 ∧ IsTangentAbove F ψ g) (ψ : ι → ℂ) :
    ∃ g, normSq g ≤ Λ ^ 2 * normSq ψ ∧
      ∀ η : ι → ℂ, TouchedAbove (fun ε : ℝ => F (ψ + ε • η)) (star η ⬝ᵥ g).re 0 := by
  rcases eq_or_ne ψ 0 with rfl | hψ
  · refine ⟨0, by simp [normSq], fun η => ?_⟩
    simp only [zero_add, hF.map_real_smul]
    refine HasDerivAt.touchedAbove ?_
    simpa using ((hasDerivAt_id (0 : ℝ)).fun_pow 2).mul_const (F η)
  set c := √(normSq ψ) with hc
  have hc0 : 0 < c := Real.sqrt_pos.mpr (normSq_pos hψ)
  have hc2 : c ^ 2 = normSq ψ := Real.sq_sqrt (normSq_nonneg ψ)
  have hu : normSq (c⁻¹ • ψ) = 1 := by
    rw [isCost_normSq.map_real_smul, inv_pow, hc2, inv_mul_cancel₀ (normSq_pos hψ).ne']
  obtain ⟨g, h1, h2⟩ := hg _ hu
  refine ⟨c • g, ?_, fun η => ?_⟩
  · rw [isCost_normSq.map_real_smul, hc2, mul_comm]
    exact mul_le_mul_of_nonneg_right h1 (normSq_nonneg ψ)
  have h3 : HasDerivAt (fun ε : ℝ => ε * c⁻¹) c⁻¹ 0 := by
    simpa using (hasDerivAt_id (0 : ℝ)).mul_const c⁻¹
  have h4 := (TouchedAbove.comp (f := fun ε : ℝ => F (c⁻¹ • ψ + ε • η)) (d := (star η ⬝ᵥ g).re)
      (u := fun ε : ℝ => ε * c⁻¹) (x := 0) (by rw [zero_mul]; exact h2.touchedAbove η) h3).mul_left
    (hasDerivAt_const (0 : ℝ) (c ^ 2)) (.of_forall fun _ => sq_nonneg c)
  convert h4 using 1
  · funext ε
    rw [← hF.map_real_smul, smul_add, smul_smul, smul_smul, mul_inv_cancel₀ hc0.ne', one_smul,
      mul_left_comm, mul_inv_cancel₀ hc0.ne', mul_one]
  · rw [dotProduct_smul, Complex.smul_re, smul_eq_mul]
    field_simp
    ring

/-! ### Along the great circle -/

/-- Two families of the same total weight `T` that are orthogonal as long vectors span a great circle. On an arc of length
`A ≤ π/2` the total cost grows by at most `Λ T sin A`. -/
lemma sum_circle_sub_le (hF : IsCost F) (hc : Continuous F) (hΛ : 0 ≤ Λ)
    (hg : ∀ ψ : ι → ℂ, normSq ψ = 1 → ∃ g, normSq g ≤ Λ ^ 2 ∧ IsTangentAbove F ψ g)
    {Ψ Ω : κ → ι → ℂ} {T A : ℝ} (hΨ : ∑ k, normSq (Ψ k) = T) (hΩ : ∑ k, normSq (Ω k) = T)
    (h0 : ∑ k, (star (Ψ k) ⬝ᵥ Ω k).re = 0) (hA0 : 0 ≤ A) (hA : A ≤ π / 2) :
    ∑ k, F (Real.cos A • Ψ k + Real.sin A • Ω k) - ∑ k, F (Ψ k) ≤ Λ * T * Real.sin A := by
  have hT : 0 ≤ T := hΨ ▸ Finset.sum_nonneg fun k _ => normSq_nonneg _
  have hsum (a b : ℝ) : ∑ k, normSq (a • Ψ k + b • Ω k) = (a ^ 2 + b ^ 2) * T := by
    simp only [normSq_real_smul_add, Finset.sum_add_distrib, ← Finset.mul_sum, hΨ, hΩ, h0]; ring
  choose g h1 h2 using hF.exists_tangent hg
  have h := sub_le_mul_sin_of_touchedAbove (g := fun θ => ∑ k, F (Real.cos θ • Ψ k + Real.sin θ • Ω k))
    (g' := fun θ => ∑ k, (star (-Real.sin θ • Ψ k + Real.cos θ • Ω k) ⬝ᵥ
      g (Real.cos θ • Ψ k + Real.sin θ • Ω k)).re)
    (Λ := Λ * T) hA0 hA (by fun_prop) (fun θ _ => .sum fun k => hF.touchedAbove_circle (h2 _ _)) fun θ _ x y => ?_
  · simpa using h
  -- Cauchy and Schwarz for the tangents and the direction `x χ + y χ'`
  set χ : κ → ι → ℂ := fun k => Real.cos θ • Ψ k + Real.sin θ • Ω k with hχ
  set χ' : κ → ι → ℂ := fun k => -Real.sin θ • Ψ k + Real.cos θ • Ω k with hχ'
  set v : κ → ι → ℂ := fun k => x • χ k + y • χ' k with hv
  have h3 (k) : x * (2 * F (χ k)) + y * (star (χ' k) ⬝ᵥ g (χ k)).re = (star (v k) ⬝ᵥ g (χ k)).re := by
    rw [← hF.re_dotProduct_tangent (h2 (χ k) (χ k))]
    simp [hv, star_add, star_smul, add_dotProduct, smul_dotProduct]
  have h4 : ∑ k, normSq (g (χ k)) ≤ Λ ^ 2 * T := by
    refine (Finset.sum_le_sum fun k _ => h1 (χ k)).trans_eq ?_
    rw [← Finset.mul_sum, hsum, Real.cos_sq_add_sin_sq, one_mul]
  have h5 : ∑ k, normSq (v k) = (x ^ 2 + y ^ 2) * T := by
    have h6 (k) : v k = (x * Real.cos θ - y * Real.sin θ) • Ψ k + (x * Real.sin θ + y * Real.cos θ) • Ω k := by
      simp only [hv, hχ, hχ']; module
    simp only [h6, hsum]
    linear_combination (x ^ 2 + y ^ 2) * T * Real.sin_sq_add_cos_sq θ
  have h6 : x * (2 * ∑ k, F (χ k)) + y * ∑ k, (star (χ' k) ⬝ᵥ g (χ k)).re = (∑ k, star (v k) ⬝ᵥ g (χ k)).re := by
    rw [Complex.re_sum, ← Finset.sum_congr rfl fun k _ => h3 k]
    simp only [Finset.sum_add_distrib, Finset.mul_sum]
  refine h6.trans_le ((Complex.re_le_norm _).trans ?_)
  refine le_of_sq_le_sq ?_ (by positivity)
  calc ‖∑ k, star (v k) ⬝ᵥ g (χ k)‖ ^ 2 ≤ (∑ k, normSq (v k)) * ∑ k, normSq (g (χ k)) := norm_sum_dotProduct_sq_le _ _
    _ ≤ ((x ^ 2 + y ^ 2) * T) * (Λ ^ 2 * T) := by rw [h5]; gcongr
    _ = (Λ * T * √(x ^ 2 + y ^ 2)) ^ 2 := by rw [mul_pow, Real.sq_sqrt (by positivity)]; ring

/-! ### The roof -/

variable [DecidableEq ι] {ρ σ : Matrix ι ι ℂ}

private lemma roof_sub_roof_le (hF : IsCost F) (hc : Continuous F)
    (hΛ : 0 ≤ Λ)
    (hg : ∀ ψ : ι → ℂ, normSq ψ = 1 → ∃ g, normSq g ≤ Λ ^ 2 ∧ IsTangentAbove F ψ g)
    (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) (htr : ρ.trace = σ.trace) :
    roof F σ - roof F ρ ≤ Λ * √(ρ.trace.re ^ 2 - rootFid ρ σ ^ 2) := by
  obtain ⟨Ψ₀, h1, h2⟩ := exists_optimal hF hc hρ
  obtain ⟨Φ, h3, h4⟩ := exists_partner hσ h1
  set Ψ : Fin (ρ.rank ^ 2) ⊕ (ι ⊕ ι) → ι → ℂ := Sum.elim Ψ₀ 0 with hΨdef
  set T := ρ.trace.re with hT
  set f := rootFid ρ σ with hf
  have hf0 : 0 ≤ f := rootFid_nonneg _ _
  have hΨF : ∑ k, F (Ψ k) = roof F ρ := by simp [hΨdef, Fintype.sum_sum_type, h2, hF.map_zero]
  have hΨ : ∑ k, normSq (Ψ k) = T := by
    have h5 := re_trace_cov Ψ₀
    rw [h1] at h5
    rw [hT, h5]; simp [hΨdef, Fintype.sum_sum_type, normSq]
  have hΦ : ∑ k, normSq (Φ k) = T := by rw [hT, htr, ← h3, re_trace_cov]
  have hp : ∑ k, (star (Ψ k) ⬝ᵥ Φ k).re = f := by rw [← Complex.re_sum, h4, Complex.ofReal_re]
  have hT0 : 0 ≤ T := hΨ ▸ Finset.sum_nonneg fun k _ => normSq_nonneg _
  have hfT : f ≤ T := by
    have h5 := norm_sum_dotProduct_sq_le Ψ Φ
    rw [h4, hΨ, hΦ, Complex.norm_real, Real.norm_of_nonneg hf0, ← sq] at h5
    exact (pow_le_pow_iff_left₀ hf0 hT0 two_ne_zero).mp h5
  have hσF : roof F σ ≤ ∑ k, F (Φ k) := roof_le hF hc h3
  have hsum (a b : ℝ) : ∑ k, normSq (a • Ψ k + b • Φ k) = a ^ 2 * T + 2 * a * b * f + b ^ 2 * T := by
    simp only [normSq_real_smul_add, Finset.sum_add_distrib, ← Finset.mul_sum, hΨ, hΦ, hp]
  rcases hfT.eq_or_lt with hfT | hfT
  · -- the angle is zero and the families agree
    have h5 := hsum (-1) 1
    have h6 : ∑ k, normSq ((-1 : ℝ) • Ψ k + (1 : ℝ) • Φ k) = 0 := by rw [h5, hfT]; ring
    rw [Finset.sum_eq_zero_iff_of_nonneg fun k _ => normSq_nonneg _] at h6
    have h7 : Φ = Ψ := funext fun k => by
      have := normSq_eq_zero.mp (h6 k (Finset.mem_univ k))
      rwa [neg_one_smul, one_smul, neg_add_eq_zero, eq_comm] at this
    rw [h7, hΨF] at hσF
    simpa [hfT] using hσF
  have hTpos : 0 < T := hf0.trans_lt hfT
  -- the angle and the second axis of the great circle
  set A := Real.arccos (f / T) with hA
  have hcos : Real.cos A = f / T :=
    Real.cos_arccos ((by norm_num : (-1 : ℝ) ≤ 0).trans (by positivity)) ((div_le_one hTpos).mpr hfT.le)
  have hsinT : T * Real.sin A = √(T ^ 2 - f ^ 2) := by
    rw [hA, Real.sin_arccos, ← Real.sqrt_sq hT0, ← Real.sqrt_mul (by positivity), Real.sqrt_sq hT0]
    congr 1; field_simp
  have hs : 0 < Real.sin A := by
    refine pos_of_mul_pos_right (hsinT ▸ Real.sqrt_pos.mpr ?_) hT0
    nlinarith
  have hs2 : Real.sin A ^ 2 = 1 - (f / T) ^ 2 := by rw [Real.sin_sq, hcos]
  set Ω : Fin (ρ.rank ^ 2) ⊕ (ι ⊕ ι) → ι → ℂ :=
    fun k => (-(Real.cos A / Real.sin A)) • Ψ k + (Real.sin A)⁻¹ • Φ k with hΩdef
  have hΩ : ∑ k, normSq (Ω k) = T := by
    rw [hsum, hcos]
    field_simp
    rw [hs2]
    field_simp
    ring
  have hΨΩ : ∑ k, (star (Ψ k) ⬝ᵥ Ω k).re = 0 := by
    have h5 (k) : (star (Ψ k) ⬝ᵥ Ω k).re =
        -(Real.cos A / Real.sin A) * normSq (Ψ k) + (Real.sin A)⁻¹ * (star (Ψ k) ⬝ᵥ Φ k).re := by
      have h6 : (star (Ψ k) ⬝ᵥ Ψ k).re = normSq (Ψ k) := by rw [star_dotProduct_self]; simp
      simp only [hΩdef, dotProduct_add, dotProduct_smul, Complex.add_re, Complex.smul_re, smul_eq_mul, h6]
    simp only [h5, Finset.sum_add_distrib, ← Finset.mul_sum, hΨ, hp, hcos]
    field_simp
    ring
  have h5 := sum_circle_sub_le (A := A) hF hc hΛ hg hΨ hΩ hΨΩ (Real.arccos_nonneg _)
    (Real.arccos_le_pi_div_two.mpr (div_nonneg hf0 hT0))
  have h6 (k) : Real.cos A • Ψ k + Real.sin A • Ω k = Φ k := by
    simp only [hΩdef, smul_add, smul_smul, mul_neg, mul_inv_cancel₀ hs.ne', mul_div_cancel₀ _ hs.ne', one_smul]
    module
  simp only [h6, hΨF] at h5
  rw [← hsinT, ← mul_assoc]
  linarith

/-- **The roof has no steep places**, for matrices of equal trace. Let `F` be a continuous cost that has at every unit vector a
tangent from above of length at most `Λ`. If `ρ` and `σ` are positive semidefinite with the same trace `t`, then
`|R_F(ρ) - R_F(σ)| ≤ Λ √(t² - (tr |√ρ √σ|)²)`. -/
theorem abs_roof_sub_roof_le_of_trace_eq (hF : IsCost F) (hc : Continuous F) (hΛ : 0 ≤ Λ)
    (hg : ∀ ψ : ι → ℂ, normSq ψ = 1 → ∃ g, normSq g ≤ Λ ^ 2 ∧ IsTangentAbove F ψ g)
    (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) (htr : ρ.trace = σ.trace) :
    |roof F ρ - roof F σ| ≤ Λ * √(ρ.trace.re ^ 2 - rootFid ρ σ ^ 2) := by
  refine abs_sub_le_iff.mpr ⟨?_, roof_sub_roof_le hF hc hΛ hg hρ hσ htr⟩
  rw [rootFid_comm hρ hσ, htr]
  exact roof_sub_roof_le hF hc hΛ hg hσ hρ htr.symm

/-- **The roof has no steep places.** Let `F` be a continuous cost that has at every unit vector a tangent from above of length
at most `Λ` (for a differentiable `F`: a gradient of length at most `Λ`). Then `|R_F(ρ) - R_F(σ)| ≤ Λ sin A` for all states
`ρ` and `σ`, where `cos A = tr |√ρ √σ|` is their root fidelity. -/
theorem abs_roof_sub_roof_le (hF : IsCost F) (hc : Continuous F) (hΛ : 0 ≤ Λ)
    (hg : ∀ ψ : ι → ℂ, normSq ψ = 1 → ∃ g, normSq g ≤ Λ ^ 2 ∧ IsTangentAbove F ψ g)
    (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) (hρ1 : ρ.trace = 1) (hσ1 : σ.trace = 1) :
    |roof F ρ - roof F σ| ≤ Λ * √(1 - rootFid ρ σ ^ 2) := by
  simpa [hρ1] using abs_roof_sub_roof_le_of_trace_eq hF hc hΛ hg hρ hσ (hρ1.trans hσ1.symm)

omit [DecidableEq ι] in
/-- Derivatives along lines that are linear in the direction and at most `Λ ‖η‖` give a tangent of length at most `Λ`. -/
lemma exists_isTangentAbove {ψ : ι → ℂ} (D : (ι → ℂ) →ₗ[ℝ] ℝ)
    (hD : ∀ η, HasDerivAt (fun t : ℝ => F (ψ + t • η)) (D η) 0) (hb : ∀ η, |D η| ≤ Λ * √(normSq η)) :
    ∃ g, normSq g ≤ Λ ^ 2 ∧ IsTangentAbove F ψ g := by
  classical
  -- the vector that represents `D`
  let g : ι → ℂ := fun i => ⟨D (Pi.single i 1), D (Pi.single i Complex.I)⟩
  have hg (η : ι → ℂ) : (star η ⬝ᵥ g).re = D η := by
    have h1 : η = ∑ i, ((η i).re • (Pi.single i 1 : ι → ℂ) + (η i).im • (Pi.single i Complex.I : ι → ℂ)) := by
      ext j
      simp [Finset.sum_apply, Pi.single_apply, Finset.sum_add_distrib]
    conv_rhs => rw [h1]
    simp [dotProduct, g, Complex.mul_re]
  refine ⟨g, ?_, fun η δ hδ => ?_⟩
  · have h1 : normSq g = D g := by rw [← hg, star_dotProduct_self]; simp
    have h2 : normSq g ≤ Λ * √(normSq g) := h1.trans_le ((le_abs_self _).trans (hb g))
    have h3 := Real.sq_sqrt (normSq_nonneg g)
    have h4 := Real.sqrt_nonneg (normSq g)
    rcases h4.eq_or_lt with h5 | h5
    · rw [← h3, ← h5]; simpa using sq_nonneg Λ
    · have h6 : √(normSq g) ≤ Λ := le_of_mul_le_mul_right (by rw [← sq, h3]; exact h2) h5
      rw [← h3]; exact pow_le_pow_left₀ h4 h6 2
  · have h1 := (hasDerivAt_iff_isLittleO_nhds_zero.mp (hD η)).def hδ
    filter_upwards [h1] with ε hε
    simp only [zero_add, zero_smul, add_zero, smul_eq_mul, Real.norm_eq_abs] at hε
    rw [hg, Complex.coe_smul]
    linarith [(abs_le.mp hε).2]

/-- **The roof has no steep places, for a differentiable cost.** Let `F` be a continuous cost that is differentiable at the unit
vectors as a function of real variables, with gradient of length at most `Λ` there. Then `|R_F(ρ) - R_F(σ)| ≤ Λ sin A` for all
states `ρ` and `σ`, where `cos A = tr |√ρ √σ|` is their root fidelity. -/
theorem abs_roof_sub_roof_le_of_fderiv (hF : IsCost F) (hc : Continuous F) (hΛ : 0 ≤ Λ)
    (hd : ∀ ψ : ι → ℂ, normSq ψ = 1 → DifferentiableAt ℝ F ψ)
    (hb : ∀ ψ φ : ι → ℂ, normSq ψ = 1 → |fderiv ℝ F ψ φ| ≤ Λ * √(normSq φ))
    (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) (hρ1 : ρ.trace = 1) (hσ1 : σ.trace = 1) :
    |roof F ρ - roof F σ| ≤ Λ * √(1 - rootFid ρ σ ^ 2) :=
  abs_roof_sub_roof_le hF hc hΛ (fun ψ hψ => exists_isTangentAbove (fderiv ℝ F ψ : (ι → ℂ) →ₗ[ℝ] ℝ)
    (fun η => (hd ψ hψ).hasFDerivAt.hasLineDerivAt η) fun η => hb ψ η hψ) hρ hσ hρ1 hσ1

end ConvexRoofs
