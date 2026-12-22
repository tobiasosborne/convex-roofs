import Mathlib

/-!
# Brouwer's fixed point theorem in the plane

A continuous map of a closed disc into itself has a fixed point. Mathlib does not have this theorem.

The proof has three steps.
1. The function `z ↦ z` on a circle around `0` has no continuous logarithm: going once around the circle, the
   logarithm would have to increase by `2πi`.
2. A bounded continuous function `F : ℂ → ℂ` has a fixed point. Otherwise `z - F z` has no zero in the plane, so it
   has a continuous logarithm there. On a circle of radius larger than the bound, `z = (z - F z) / (1 - F z / z)`,
   and `1 - F z / z` has positive real part, so `z` would have a continuous logarithm on this circle.
3. A continuous map `f` of a closed disc into itself is extended to the plane by first moving each point outside the
   disc radially to the boundary. The extension is bounded, and its fixed points lie in the disc.
-/

open Metric Set

namespace ConvexRoofs

/-- There is no continuous logarithm on a circle around `0`: no function `L` that is continuous on the circle
`|z| = R`, `R > 0`, satisfies `exp (L z) = z` there. -/
theorem no_continuous_log_on_circle {R : ℝ} (hR : 0 < R) :
    ¬ ∃ L : ℂ → ℂ, ContinuousOn L (sphere 0 R) ∧ ∀ z ∈ sphere (0 : ℂ) R, Complex.exp (L z) = z := by
  rintro ⟨L, hL, hexp⟩
  have hmem (t : ℝ) : circleMap 0 R t ∈ sphere (0 : ℂ) R := circleMap_mem_sphere 0 hR.le t
  -- `h t = L (R e^{it}) - it` is a continuous logarithm of the constant `R`, hence constant
  let h : ℝ → ℂ := fun t => L (circleMap 0 R t) - t * Complex.I
  have hc : Continuous h :=
    (hL.comp_continuous (continuous_circleMap 0 R) hmem).sub (by fun_prop)
  have hh (t : ℝ) : Complex.exp (h t) = R := by
    simp only [h]
    rw [Complex.exp_sub, hexp _ (hmem t), circleMap_zero, mul_div_assoc, div_self (Complex.exp_ne_zero _), mul_one]
  have hconst : h 0 = h (2 * Real.pi) :=
    Complex.isCoveringMap_exp.const_of_comp hc (fun s t => Subtype.ext ((hh s).trans (hh t).symm)) _ _
  -- but it changes by `-2πi` along the circle
  have hper : circleMap 0 R (2 * Real.pi) = circleMap 0 R 0 := by simp [circleMap]
  simp only [h, hper, Complex.ofReal_zero, zero_mul, sub_zero] at hconst
  have h2 : ((2 * Real.pi : ℝ) : ℂ) * Complex.I = 0 := by linear_combination hconst
  simp [Complex.I_ne_zero, Real.pi_ne_zero] at h2

/-- A continuous function on the plane without zeros has a continuous logarithm. -/
lemma exists_continuous_log {g : ℂ → ℂ} (hg : Continuous g) (h0 : ∀ z, g z ≠ 0) :
    ∃ L : ℂ → ℂ, Continuous L ∧ ∀ z, Complex.exp (L z) = g z := by
  obtain ⟨L, ⟨-, hL⟩, -⟩ := Complex.isCoveringMapOn_exp.existsUnique_continuousMap_lifts
    (⟨g, hg⟩ : C(ℂ, ℂ)) (a₀ := 0) (Complex.exp_log (h0 0)) h0
  exact ⟨L, L.continuous, congrFun hL⟩

/-- A bounded continuous function on the plane has a fixed point. -/
theorem exists_fixedPoint_of_bounded {F : ℂ → ℂ} (hF : Continuous F) {C : ℝ} (hC : ∀ z, ‖F z‖ ≤ C) :
    ∃ z, F z = z := by
  by_contra! hne
  obtain ⟨L, hL, hexp⟩ := exists_continuous_log (g := fun z => z - F z) (by fun_prop)
    (fun z => sub_ne_zero.2 (hne z).symm)
  have hC0 : 0 ≤ C := (norm_nonneg _).trans (hC 0)
  have hR : 0 < C + 1 := by linarith
  have hz0 : ∀ z ∈ sphere (0 : ℂ) (C + 1), z ≠ 0 := fun z hz => ne_of_mem_sphere hz hR.ne'
  have hslit : ∀ z ∈ sphere (0 : ℂ) (C + 1), 1 - F z / z ∈ Complex.slitPlane := by
    intro z hz
    rw [sub_eq_add_neg]
    apply Complex.mem_slitPlane_of_norm_lt_one
    rw [norm_neg, norm_div, mem_sphere_zero_iff_norm.1 hz, div_lt_one hR]
    linarith [hC z]
  refine no_continuous_log_on_circle hR ⟨fun z => L z - Complex.log (1 - F z / z), ?_, fun z hz => ?_⟩
  · exact hL.continuousOn.sub
      ((continuousOn_const.sub (hF.continuousOn.div continuousOn_id hz0)).clog hslit)
  · have h1 := Complex.slitPlane_ne_zero (hslit z hz)
    rw [Complex.exp_sub, hexp, Complex.exp_log h1, div_eq_iff h1]
    field_simp [hz0 z hz]

/-- **Brouwer's fixed point theorem in the plane.** A continuous map of the closed disc with centre `a` and radius
`R ≥ 0` into itself has a fixed point. -/
theorem brouwer_closedBall {f : ℂ → ℂ} {a : ℂ} {R : ℝ} (hR : 0 ≤ R)
    (hf : ContinuousOn f (closedBall a R)) (hmaps : MapsTo f (closedBall a R) (closedBall a R)) :
    ∃ z ∈ closedBall a R, f z = z := by
  obtain rfl | hR := hR.eq_or_lt
  · exact ⟨a, by simp, by simpa using hmaps (mem_closedBall_self le_rfl)⟩
  -- `p` moves a point outside the disc radially to the boundary
  have hpos (z : ℂ) : 0 < max R ‖z - a‖ := lt_max_of_lt_left hR
  let p : ℂ → ℂ := fun z => a + ((R / max R ‖z - a‖ : ℝ) : ℂ) * (z - a)
  have hp : Continuous p := by
    have : Continuous fun z : ℂ => R / max R ‖z - a‖ :=
      continuous_const.div (continuous_const.max (by fun_prop)) fun z => (hpos z).ne'
    fun_prop
  have hpmem (z : ℂ) : p z ∈ closedBall a R := by
    rw [mem_closedBall_iff_norm, add_sub_cancel_left, norm_mul, Complex.norm_real, Real.norm_of_nonneg
      (div_nonneg hR.le (hpos z).le), div_mul_eq_mul_div, div_le_iff₀ (hpos z)]
    exact mul_le_mul_of_nonneg_left (le_max_right _ _) hR.le
  have hpid : ∀ z ∈ closedBall a R, p z = z := by
    intro z hz
    simp [p, max_eq_left (mem_closedBall_iff_norm.1 hz), hR.ne']
  obtain ⟨z, hz⟩ := exists_fixedPoint_of_bounded (hf.comp_continuous hp hpmem) (C := ‖a‖ + R)
    fun z => norm_le_of_mem_closedBall (hmaps (hpmem z))
  have hzmem : z ∈ closedBall a R := hz ▸ hmaps (hpmem z)
  exact ⟨z, hzmem, by rwa [Function.comp_apply, hpid z hzmem] at hz⟩

/-- Brouwer's fixed point theorem for the closed unit disc: a continuous map of the disc `|z| ≤ 1` into itself has a
fixed point. -/
theorem brouwer_unitDisc {f : ℂ → ℂ} (hf : ContinuousOn f (closedBall 0 1))
    (hmaps : MapsTo f (closedBall 0 1) (closedBall 0 1)) : ∃ z ∈ closedBall (0 : ℂ) 1, f z = z :=
  brouwer_closedBall zero_le_one hf hmaps

end ConvexRoofs
