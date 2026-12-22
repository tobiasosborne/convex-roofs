import ConvexRoofs.Basic

/-!
# Costs that are sums of squares of expectation values

`sqCost A` is the cost `f(u) = ∑ k, ⟨u|A k|u⟩²` of a unit vector `u`, extended to all vectors by `F (z u) = |z|² F u`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- The cost `∑ k, ⟨u|A k|u⟩²` of a unit vector `u`, for all vectors: `(∑ k, ⟨ψ|A k|ψ⟩²) / ‖ψ‖²` (and `0` at `ψ = 0`). -/
noncomputable def sqCost (A : κ → Matrix ι ι ℂ) (ψ : ι → ℂ) : ℝ := (∑ k, expval (A k) ψ ^ 2) / normSq ψ

/-- On unit vectors `sqCost` is the sum of the squared expectation values. -/
lemma sqCost_of_normSq_eq_one (A : κ → Matrix ι ι ℂ) {u : ι → ℂ} (hu : normSq u = 1) :
    sqCost A u = ∑ k, expval (A k) u ^ 2 := by
  rw [sqCost, hu, div_one]

lemma sqCost_nonneg (A : κ → Matrix ι ι ℂ) (ψ : ι → ℂ) : 0 ≤ sqCost A ψ :=
  div_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _) (normSq_nonneg ψ)

lemma isCost_sqCost (A : κ → Matrix ι ι ℂ) : IsCost (sqCost A) := fun z ψ => by
  rcases eq_or_ne z 0 with rfl | hz
  · simp [sqCost, expval]
  have hz' : ‖z‖ ≠ 0 := norm_ne_zero_iff.mpr hz
  rcases eq_or_ne (normSq ψ) 0 with h | h
  · simp [sqCost, isCost_normSq z ψ, h]
  simp only [sqCost, isCost_normSq z ψ, isCost_expval _ z ψ, mul_pow, ← Finset.mul_sum]
  field_simp

lemma continuous_sqCost (A : κ → Matrix ι ι ℂ) : Continuous (sqCost A) := by
  rw [continuous_iff_continuousAt]
  intro ψ
  rcases eq_or_ne ψ 0 with rfl | hψ
  · choose C hC0 hC using fun k => (isCost_expval (A k)).exists_bound (continuous_expval (A k))
    have h (φ : ι → ℂ) : sqCost A φ ≤ (∑ k, C k ^ 2) * normSq φ := by
      refine div_le_of_le_mul₀ (normSq_nonneg φ) (mul_nonneg (by positivity) (normSq_nonneg φ)) ?_
      rw [Finset.sum_mul, Finset.sum_mul]
      refine Finset.sum_le_sum fun k _ => ?_
      calc expval (A k) φ ^ 2 = |expval (A k) φ| ^ 2 := (sq_abs _).symm
        _ ≤ (C k * normSq φ) ^ 2 := by gcongr; exact hC k φ
        _ = C k ^ 2 * normSq φ * normSq φ := by ring
    have h0 : sqCost A 0 = 0 := (isCost_sqCost A).map_zero
    have hn : Filter.Tendsto (fun φ : ι → ℂ => (∑ k, C k ^ 2) * normSq φ) (nhds 0) (nhds 0) := by
      have h1 : Continuous fun φ : ι → ℂ => (∑ k, C k ^ 2) * normSq φ := continuous_const.mul continuous_normSq
      simpa [normSq_eq_zero.mpr rfl] using h1.tendsto 0
    rw [ContinuousAt, h0]
    exact squeeze_zero (sqCost_nonneg A) h hn
  · refine ContinuousAt.div ?_ continuous_normSq.continuousAt fun h => hψ (normSq_eq_zero.mp h)
    exact (continuous_finsetSum _ fun k _ => (continuous_expval (A k)).pow 2).continuousAt

end ConvexRoofs
