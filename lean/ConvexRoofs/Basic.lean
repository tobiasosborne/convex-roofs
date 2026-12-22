import Mathlib

/-!
# Convex roofs: the definition

A vector is a function `ψ : ι → ℂ` on a finite index set `ι`. It need not have length one: its squared
length is the weight with which it occurs. A finite family `ψ : κ → ι → ℂ` *prepares* the matrix
`cov ψ = ∑ k, |ψ k⟩⟨ψ k|`. A *cost* is a function `F` of vectors with `F (z ψ) = |z|² F ψ`. The *convex roof*
`roof F ρ` is the least total cost `∑ k, F (ψ k)` of a finite family that prepares `ρ`.

`roof` is an infimum of real numbers. It has its meaning when `ρ` is positive semidefinite and `F` is bounded
below by a multiple of `normSq ψ`, for instance continuous (`IsCost.exists_bound`). If `ρ` is not positive
semidefinite, or if the costs of its preparations are not bounded below, Lean gives the infimum the value `0`.

The norm that Mathlib puts on `ι → ℂ` is the largest modulus of an entry, not the length. We write the squared length as
`normSq ψ = ∑ i, ‖ψ i‖ ^ 2`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι ι' κ κ' : Type*}

/-- The matrix `∑ k, |ψ k⟩⟨ψ k|` prepared by a finite family of vectors. The weights are the squared lengths. -/
def cov [Fintype κ] (ψ : κ → ι → ℂ) : Matrix ι ι ℂ :=
  ∑ k, vecMulVec (ψ k) (star (ψ k))

/-- A cost: `F (z ψ) = |z|² F ψ` for every number `z` and vector `ψ`. It is fixed by its values on unit vectors. -/
def IsCost (F : (ι → ℂ) → ℝ) : Prop :=
  ∀ (z : ℂ) (ψ : ι → ℂ), F (z • ψ) = ‖z‖ ^ 2 * F ψ

/-- The convex roof: the infimum of `∑ k, F (ψ k)` over all finite families with `∑ k, |ψ k⟩⟨ψ k| = ρ`. -/
noncomputable def roof (F : (ι → ℂ) → ℝ) (ρ : Matrix ι ι ℂ) : ℝ :=
  sInf {c | ∃ (n : ℕ) (ψ : Fin n → ι → ℂ), cov ψ = ρ ∧ ∑ k, F (ψ k) = c}

/-- The squared length `∑ i, |ψ i|²`. -/
noncomputable def normSq [Fintype ι] (ψ : ι → ℂ) : ℝ := ∑ i, ‖ψ i‖ ^ 2

/-- The expectation value `⟨ψ|W|ψ⟩`, as a real number (for Hermitian `W` it is real). -/
noncomputable def expval [Fintype ι] (W : Matrix ι ι ℂ) (ψ : ι → ℂ) : ℝ := (star ψ ⬝ᵥ (W *ᵥ ψ)).re

/-! ### The prepared matrix -/

section cov

variable [Fintype κ] [Fintype κ']

lemma cov_apply (ψ : κ → ι → ℂ) (i j : ι) : cov ψ i j = ∑ k, ψ k i * star (ψ k j) := by
  simp [cov, Matrix.sum_apply, vecMulVec_apply]

/-- In matrix language: with the vectors `ψ k` as the columns of `K`, `cov ψ = K Kᴴ`. -/
lemma cov_eq_mul (ψ : κ → ι → ℂ) : cov ψ = (Matrix.of ψ)ᵀ * ((Matrix.of ψ)ᵀ)ᴴ := by
  ext i j; simp [cov_apply, Matrix.mul_apply]

lemma cov_col (K : Matrix ι κ ℂ) : cov (fun k => K.col k) = K * Kᴴ := by
  ext i j; simp [cov_apply, Matrix.mul_apply, Matrix.col]

lemma cov_posSemidef (ψ : κ → ι → ℂ) : (cov ψ).PosSemidef := by
  rw [cov_eq_mul]; exact posSemidef_self_mul_conjTranspose _

/-- Renaming the members of a family does not change what it prepares. -/
lemma cov_comp_equiv (e : κ' ≃ κ) (ψ : κ → ι → ℂ) : cov (ψ ∘ e) = cov ψ :=
  Equiv.sum_comp e fun k => vecMulVec (ψ k) (star (ψ k))

/-- Two families side by side prepare the sum. -/
lemma cov_sumElim (ψ : κ → ι → ℂ) (φ : κ' → ι → ℂ) : cov (Sum.elim ψ φ) = cov ψ + cov φ := by
  simp [cov]

lemma cov_smul (z : ℂ) (ψ : κ → ι → ℂ) :
    cov (fun k => z • ψ k) = ((‖z‖ ^ 2 : ℝ) : ℂ) • cov ψ := by
  ext i j
  simp only [cov_apply, Matrix.smul_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have : z * star z = ((‖z‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  rw [← this, star_mul']; ring

/-- A filter `K` acts on the prepared matrix by `ρ ↦ K ρ Kᴴ`. -/
lemma cov_mulVec [Fintype ι] (K : Matrix ι' ι ℂ) (ψ : κ → ι → ℂ) :
    cov (fun k => K *ᵥ ψ k) = K * cov ψ * Kᴴ := by
  simp only [cov, Matrix.mul_sum, Matrix.sum_mul, mul_vecMulVec, vecMulVec_mul, star_mulVec]

/-- `tr W ρ = ∑ k, ⟨ψ k|W|ψ k⟩` for every family that prepares `ρ`. -/
lemma trace_mul_cov [Fintype ι] (W : Matrix ι ι ℂ) (ψ : κ → ι → ℂ) :
    (W * cov ψ).trace = ∑ k, star (ψ k) ⬝ᵥ (W *ᵥ ψ k) := by
  simp only [cov, Matrix.mul_sum, Matrix.trace_sum, mul_vecMulVec, trace_vecMulVec]
  exact Finset.sum_congr rfl fun k _ => dotProduct_comm _ _

lemma re_trace_mul_cov [Fintype ι] (W : Matrix ι ι ℂ) (ψ : κ → ι → ℂ) :
    (W * cov ψ).trace.re = ∑ k, expval W (ψ k) := by
  rw [trace_mul_cov, Complex.re_sum]; rfl

/-- The trace of the prepared matrix is the sum of the squared lengths. -/
lemma re_trace_cov [Fintype ι] (ψ : κ → ι → ℂ) : (cov ψ).trace.re = ∑ k, normSq (ψ k) := by
  classical
  rw [← one_mul (cov ψ), re_trace_mul_cov]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp [expval, normSq, dotProduct, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]

open scoped MatrixOrder in
/-- Every positive semidefinite matrix is prepared by some family, with as many members as the dimension. -/
lemma exists_cov_eq [Fintype ι] {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) : ∃ ψ : ι → ι → ℂ, cov ψ = ρ := by
  classical
  obtain ⟨B, hB⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp hρ.nonneg
  exact ⟨fun k => Bᴴ.col k, by rw [cov_col, conjTranspose_conjTranspose, hB]; rfl⟩

end cov

/-! ### Costs -/

section cost

variable [Fintype ι]

lemma normSq_nonneg (ψ : ι → ℂ) : 0 ≤ normSq ψ := Finset.sum_nonneg fun _ _ => by positivity

lemma normSq_eq_zero {ψ : ι → ℂ} : normSq ψ = 0 ↔ ψ = 0 := by
  rw [normSq, Finset.sum_eq_zero_iff_of_nonneg fun _ _ => by positivity]
  simp [funext_iff]

lemma isCost_normSq : IsCost (normSq : (ι → ℂ) → ℝ) := fun z ψ => by
  simp [normSq, Finset.mul_sum, mul_pow]

lemma isCost_expval (W : Matrix ι ι ℂ) : IsCost (expval W) := fun z ψ => by
  have : star z * z = ((‖z‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  rw [expval, mulVec_smul, star_smul, smul_dotProduct, dotProduct_smul, smul_smul, this, expval,
    smul_eq_mul, Complex.re_ofReal_mul]

lemma continuous_normSq : Continuous (normSq : (ι → ℂ) → ℝ) := by
  unfold normSq; fun_prop

lemma continuous_expval (W : Matrix ι ι ℂ) : Continuous (expval W) := by
  unfold expval; fun_prop

omit [Fintype ι] in
lemma IsCost.map_zero {F : (ι → ℂ) → ℝ} (hF : IsCost F) : F 0 = 0 := by
  simpa using hF 0 0

/-- A continuous cost is bounded by a multiple of the squared length. -/
lemma IsCost.exists_bound {F : (ι → ℂ) → ℝ} (hF : IsCost F) (hc : Continuous F) :
    ∃ C, 0 ≤ C ∧ ∀ ψ, |F ψ| ≤ C * normSq ψ := by
  have hS : IsCompact {ψ : ι → ℂ | normSq ψ = 1} := by
    refine Metric.isCompact_of_isClosed_isBounded (isClosed_eq continuous_normSq continuous_const) ?_
    refine (Metric.isBounded_closedBall (x := (0 : ι → ℂ)) (r := 1)).subset fun ψ hψ => ?_
    rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
    intro i
    have : ‖ψ i‖ ^ 2 ≤ normSq ψ :=
      Finset.single_le_sum (f := fun i => ‖ψ i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
    rw [Set.mem_ofPred_eq] at hψ
    rw [hψ] at this
    exact (sq_le_one_iff₀ (norm_nonneg _)).mp this
  obtain ⟨C, hC⟩ := hS.exists_bound_of_continuousOn hc.continuousOn
  refine ⟨max C 0, le_max_right _ _, fun ψ => ?_⟩
  rcases eq_or_ne ψ 0 with rfl | hψ
  · simp [hF.map_zero, normSq]
  have hpos : 0 < normSq ψ := lt_of_le_of_ne (normSq_nonneg ψ) fun h => hψ (normSq_eq_zero.mp h.symm)
  set s : ℝ := (√(normSq ψ))⁻¹ with hs
  have hs2 : ‖(s : ℂ)‖ ^ 2 = (normSq ψ)⁻¹ := by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, hs, inv_pow, Real.sq_sqrt hpos.le]
  have h1 := hC ((s : ℂ) • ψ) (by
    rw [Set.mem_ofPred_eq, isCost_normSq, hs2, inv_mul_cancel₀ hpos.ne'])
  rw [hF, hs2, Real.norm_eq_abs, abs_mul, abs_of_pos (inv_pos.mpr hpos), inv_mul_le_iff₀ hpos] at h1
  calc |F ψ| ≤ normSq ψ * C := h1
    _ ≤ max C 0 * normSq ψ := by rw [mul_comm]; gcongr; exact le_max_left _ _

end cost

/-! ### The roof as an infimum -/

section roof

variable [Fintype ι] {F : (ι → ℂ) → ℝ} {ρ : Matrix ι ι ℂ}

/-- The total costs of the preparations of `ρ` are bounded below if `F` is at least a multiple of the squared length. -/
lemma bddBelow_costs {C : ℝ} (hC : ∀ ψ, -(C * normSq ψ) ≤ F ψ) (ρ : Matrix ι ι ℂ) :
    BddBelow {c | ∃ (n : ℕ) (ψ : Fin n → ι → ℂ), cov ψ = ρ ∧ ∑ k, F (ψ k) = c} := by
  refine ⟨-(C * ρ.trace.re), ?_⟩
  rintro c ⟨n, ψ, rfl, rfl⟩
  rw [re_trace_cov, Finset.mul_sum, ← Finset.sum_neg_distrib]
  exact Finset.sum_le_sum fun k _ => hC _

/-- No preparation costs less than the roof. The members may be labelled by any finite set. -/
lemma roof_le_of_bound [Fintype κ] {C : ℝ} (hC : ∀ ψ, -(C * normSq ψ) ≤ F ψ) (ψ : κ → ι → ℂ) :
    roof F (cov ψ) ≤ ∑ k, F (ψ k) := by
  refine csInf_le (bddBelow_costs hC _)
    ⟨Fintype.card κ, ψ ∘ (Fintype.equivFin κ).symm, cov_comp_equiv _ _, ?_⟩
  exact Equiv.sum_comp (Fintype.equivFin κ).symm fun k => F (ψ k)

/-- No preparation costs less than the roof of a continuous cost. -/
lemma roof_le [Fintype κ] (hF : IsCost F) (hc : Continuous F) {ψ : κ → ι → ℂ} (h : cov ψ = ρ) :
    roof F ρ ≤ ∑ k, F (ψ k) := by
  obtain ⟨C, -, hC⟩ := hF.exists_bound hc
  exact h ▸ roof_le_of_bound (fun φ => (abs_le.mp (hC φ)).1) ψ

/-- A number below the cost of every preparation of `ρ` is below the roof. -/
lemma le_roof (hρ : ρ.PosSemidef) {c : ℝ}
    (h : ∀ (n : ℕ) (ψ : Fin n → ι → ℂ), cov ψ = ρ → c ≤ ∑ k, F (ψ k)) : c ≤ roof F ρ := by
  obtain ⟨ψ, hψ⟩ := exists_cov_eq hρ
  refine le_csInf ⟨_, Fintype.card ι, ψ ∘ (Fintype.equivFin ι).symm, (cov_comp_equiv _ _).trans hψ, rfl⟩ ?_
  rintro _ ⟨n, φ, hφ, rfl⟩
  exact h n φ hφ

/-- Preparations come arbitrarily close to the roof. -/
lemma exists_cost_lt (hρ : ρ.PosSemidef) {c : ℝ} (h : roof F ρ < c) :
    ∃ (n : ℕ) (ψ : Fin n → ι → ℂ), cov ψ = ρ ∧ ∑ k, F (ψ k) < c := by
  by_contra! H
  exact absurd (le_roof hρ H) (not_le.mpr h)

end roof

end ConvexRoofs
