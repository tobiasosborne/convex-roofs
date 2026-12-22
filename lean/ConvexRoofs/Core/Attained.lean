import ConvexRoofs.Core.Roof
import ConvexRoofs.Core.EqualMeans

/-!
# The best preparation exists and has at most `r²` members

`r` is the rank of `ρ`. The projectors `|ψ⟩⟨ψ|` on vectors of a space of dimension `r` span a real space of dimension
`r²`. A family with more members has a real linear relation between its projectors. Moving the weights along
the relation, in the direction in which the cost does not grow, removes a member. So every preparation can be
replaced by one with at most `r²` members that costs no more, and these form a compact set. The same compactness
gives the continuity of the roof. Text: `explore/book/BOOK.md`, Section 1. Node `ln-core`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ μ : Type*} [Fintype ι] [Fintype κ] [Fintype μ] {F : (ι → ℂ) → ℝ}

/-! ### Removing a member -/

/-- Real coordinates of a matrix that are faithful on Hermitian matrices: `Re M i j + Im M i j`. -/
private def hermCoord : Matrix ι ι ℂ →ₗ[ℝ] (ι × ι → ℝ) where
  toFun M p := (M p.1 p.2).re + (M p.1 p.2).im
  map_add' M N := by ext p; simp; ring
  map_smul' c M := by ext p; simp; ring

omit [Fintype ι] in
private lemma eq_zero_of_hermCoord {M : Matrix ι ι ℂ} (hM : M.IsHermitian) (h : hermCoord M = 0) : M = 0 := by
  ext i j
  have h1 : (M i j).re + (M i j).im = 0 := congrFun h (i, j)
  have h2 : (M j i).re + (M j i).im = 0 := congrFun h (j, i)
  rw [← hM.apply j i] at h2
  simp only [Complex.star_def, Complex.conj_re, Complex.conj_im] at h2
  apply Complex.ext <;> simp <;> linarith

/-- More than `d²` projectors in dimension `d` have a real linear relation. -/
lemma exists_relation {n : ℕ} (hn : Fintype.card ι ^ 2 < n) (ψ : Fin n → ι → ℂ) :
    ∃ c : Fin n → ℝ, c ≠ 0 ∧ ∑ k, (c k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = 0 := by
  have h : ¬ LinearIndependent ℝ fun k => hermCoord (vecMulVec (ψ k) (star (ψ k))) := fun h => by
    have := h.fintype_card_le_finrank
    rw [Fintype.card_fin, Module.finrank_fintype_fun_eq_card, Fintype.card_prod, ← sq] at this
    omega
  obtain ⟨c, hc, k, hk⟩ := Fintype.not_linearIndependent_iff.mp h
  refine ⟨c, fun h => hk (congrFun h k), eq_zero_of_hermCoord ?_ ?_⟩
  · refine isSelfAdjoint_sum _ fun k _ => ?_
    refine IsSelfAdjoint.smul (by simp [IsSelfAdjoint]) ?_
    exact (posSemidef_vecMulVec_self_star (ψ k)).isHermitian
  · rw [map_sum, ← hc]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← map_smul]; congr 1

/-- A family with more than `d²` members in dimension `d` can be replaced by one with a member less that prepares the
same matrix and costs no more. -/
lemma exists_remove_one (hF : IsCost F) {n : ℕ} (hn : Fintype.card ι ^ 2 < n + 1) (ψ : Fin (n + 1) → ι → ℂ) :
    ∃ φ : Fin n → ι → ℂ, cov φ = cov ψ ∧ ∑ k, F (φ k) ≤ ∑ k, F (ψ k) := by
  -- a member that is zero can be dropped
  have drop : ∀ (φ : Fin (n + 1) → ι → ℂ) (k₀), φ k₀ = 0 →
      cov (φ ∘ k₀.succAbove) = cov φ ∧ ∑ k, F ((φ ∘ k₀.succAbove) k) = ∑ k, F (φ k) := fun φ k₀ h => by
    constructor
    · simp [cov, Fin.sum_univ_succAbove _ k₀, h]
    · simp [Fin.sum_univ_succAbove _ k₀, h, hF.map_zero]
  by_cases h0 : ∃ k₀, ψ k₀ = 0
  · obtain ⟨k₀, hk⟩ := h0
    exact ⟨_, (drop ψ k₀ hk).1, (drop ψ k₀ hk).2.le⟩
  push Not at h0
  -- a relation along which the cost does not grow
  obtain ⟨c, hc0, hc, hcF⟩ : ∃ c : Fin (n + 1) → ℝ, c ≠ 0 ∧
      ∑ k, (c k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = 0 ∧ 0 ≤ ∑ k, c k * F (ψ k) := by
    obtain ⟨c, hc0, hc⟩ := exists_relation hn ψ
    rcases le_total 0 (∑ k, c k * F (ψ k)) with h | h
    · exact ⟨c, hc0, hc, h⟩
    · refine ⟨-c, neg_ne_zero.mpr hc0, ?_, ?_⟩
      · simpa [neg_smul, Finset.sum_neg_distrib] using hc
      · simpa [neg_mul, Finset.sum_neg_distrib] using h
  -- its largest coefficient is positive, because the traces add up to zero
  obtain ⟨k₀, hmax⟩ := Finite.exists_max c
  have hpos : 0 < c k₀ := by
    by_contra! hle
    have htr : ∑ k, c k * normSq (ψ k) = 0 := by
      have := congrArg (fun M => (trace M).re) hc
      simp only [trace_sum, trace_smul, Complex.re_sum, trace_zero, Complex.zero_re, smul_eq_mul,
        Complex.re_ofReal_mul] at this
      rw [← this]
      refine Finset.sum_congr rfl fun k _ => ?_
      have := re_trace_cov fun _ : Unit => ψ k
      simp only [cov, Finset.univ_unique, Finset.sum_singleton] at this
      rw [this]
    have hz := (Finset.sum_eq_zero_iff_of_nonpos fun k _ =>
      mul_nonpos_of_nonpos_of_nonneg ((hmax k).trans hle) (normSq_nonneg _)).mp htr
    refine hc0 (funext fun k => ?_)
    exact (mul_eq_zero.mp (hz k (Finset.mem_univ k))).resolve_right fun h => h0 k (normSq_eq_zero.mp h)
  -- the new weights
  set w : Fin (n + 1) → ℝ := fun k => 1 - c k / c k₀ with hw
  have hw0 (k) : 0 ≤ w k := by
    rw [hw, sub_nonneg, div_le_one hpos]; exact hmax k
  have hs (k) : ‖((√(w k) : ℝ) : ℂ)‖ ^ 2 = w k := by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (hw0 k)]
  set φ : Fin (n + 1) → ι → ℂ := fun k => ((√(w k) : ℝ) : ℂ) • ψ k with hφ
  have hφ0 : φ k₀ = 0 := by simp [hφ, hw, div_self hpos.ne']
  have hcov : cov φ = cov ψ := by
    have h1 (k) : vecMulVec (φ k) (star (φ k)) = vecMulVec (ψ k) (star (ψ k)) -
        ((c k₀)⁻¹ : ℂ) • ((c k : ℂ) • vecMulVec (ψ k) (star (ψ k))) := by
      have := cov_smul ((√(w k) : ℝ) : ℂ) fun _ : Unit => ψ k
      simp only [cov, Finset.univ_unique, Finset.sum_singleton, hs] at this
      rw [hφ, this, hw, smul_smul]
      push_cast
      rw [sub_smul, one_smul, div_eq_inv_mul]
    simp only [cov, h1, Finset.sum_sub_distrib, ← Finset.smul_sum, hc, smul_zero, sub_zero]
  have hcost : ∑ k, F (φ k) ≤ ∑ k, F (ψ k) := by
    have h1 (k) : F (φ k) = F (ψ k) - (c k₀)⁻¹ * (c k * F (ψ k)) := by
      rw [hφ, hF, hs, hw]; ring
    simp only [h1, Finset.sum_sub_distrib, ← Finset.mul_sum]
    have := mul_nonneg (inv_pos.mpr hpos).le hcF
    linarith
  exact ⟨_, (drop φ k₀ hφ0).1.trans hcov, (drop φ k₀ hφ0).2.trans_le hcost⟩

/-- Every preparation can be replaced by one with exactly `d²` members (some may be zero) that costs no more, `d` being the
dimension. -/
lemma exists_card_sq (hF : IsCost F) {n : ℕ} (ψ : Fin n → ι → ℂ) :
    ∃ φ : Fin (Fintype.card ι ^ 2) → ι → ℂ, cov φ = cov ψ ∧ ∑ k, F (φ k) ≤ ∑ k, F (ψ k) := by
  induction n with
  | zero =>
    refine ⟨fun _ => 0, by simp [cov], by simp [hF.map_zero]⟩
  | succ n ih =>
    rcases lt_or_ge (Fintype.card ι ^ 2) (n + 1) with h | h
    · obtain ⟨φ, h1, h2⟩ := exists_remove_one hF h ψ
      obtain ⟨χ, h3, h4⟩ := ih φ
      exact ⟨χ, h3.trans h1, h4.trans h2⟩
    · -- pad with zeros
      obtain ⟨m, hm⟩ := Nat.exists_eq_add_of_le h
      rw [hm]
      refine ⟨Fin.append ψ fun _ => 0, ?_, le_of_eq ?_⟩
      · simp [cov, Fin.sum_univ_add]
      · simp [Fin.sum_univ_add, hF.map_zero]

/-! ### The best preparation -/

omit [Fintype ι] in
lemma continuous_cov : Continuous (cov : (κ → ι → ℂ) → Matrix ι ι ℂ) := by
  refine continuous_matrix fun i j => ?_
  simp only [cov_apply]; fun_prop

/-- The preparations of `ρ` with a fixed set of labels form a compact set. -/
lemma isCompact_preparations (ρ : Matrix ι ι ℂ) : IsCompact {ψ : κ → ι → ℂ | cov ψ = ρ} := by
  refine Metric.isCompact_of_isClosed_isBounded (isClosed_eq continuous_cov continuous_const) ?_
  refine (Metric.isBounded_closedBall (x := (0 : κ → ι → ℂ)) (r := √ρ.trace.re)).subset fun ψ hψ => ?_
  rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg (Real.sqrt_nonneg _)]
  refine fun k => (pi_norm_le_iff_of_nonneg (Real.sqrt_nonneg _)).mpr fun i => Real.le_sqrt_of_sq_le ?_
  have hψ' : cov ψ = ρ := hψ
  rw [← hψ', re_trace_cov]
  calc ‖ψ k i‖ ^ 2 ≤ normSq (ψ k) :=
        Finset.single_le_sum (f := fun i => ‖ψ k i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
    _ ≤ _ := Finset.single_le_sum (f := fun k => normSq (ψ k)) (fun _ _ => normSq_nonneg _) (Finset.mem_univ k)

/-- The best preparation exists, with `d²` members, `d` being the dimension. -/
lemma exists_optimal_card (hF : IsCost F) (hc : Continuous F) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) :
    ∃ ψ : Fin (Fintype.card ι ^ 2) → ι → ℂ, cov ψ = ρ ∧ ∑ k, F (ψ k) = roof F ρ := by
  have hne : {ψ : Fin (Fintype.card ι ^ 2) → ι → ℂ | cov ψ = ρ}.Nonempty := by
    obtain ⟨ψ, hψ⟩ := exists_cov_eq hρ
    obtain ⟨φ, h1, -⟩ := exists_card_sq hF (ψ ∘ (Fintype.equivFin ι).symm)
    exact ⟨φ, h1.trans ((cov_comp_equiv _ _).trans hψ)⟩
  obtain ⟨ψ, hψ, hmin⟩ := (isCompact_preparations ρ).exists_isMinOn hne
    (f := fun ψ => ∑ k, F (ψ k)) (by fun_prop)
  refine ⟨ψ, hψ, le_antisymm (le_roof hρ fun n φ hφ => ?_) (roof_le hF hc hψ)⟩
  obtain ⟨χ, h1, h2⟩ := exists_card_sq hF φ
  exact (hmin (h1.trans hφ)).trans h2

/-- **The infimum is a minimum, reached with at most `r²` vectors**, `r` being the rank of `ρ` (BOOK, Section 1; node `rf-duality`,
Statement 1). -/
theorem exists_optimal (hF : IsCost F) (hc : Continuous F) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) :
    ∃ ψ : Fin (ρ.rank ^ 2) → ι → ℂ, cov ψ = ρ ∧ ∑ k, F (ψ k) = roof F ρ := by
  obtain ⟨K, hK⟩ := exists_eq_mul_conjTranspose_rank hρ
  have hρK : K * (1 : Matrix (Fin ρ.rank) (Fin ρ.rank) ℂ) * Kᴴ = ρ := by
    rw [Matrix.mul_one, hK]
  have h := exists_optimal_card (hF.comp_mulVec K) (hc.comp (continuous_mulVec_const K))
    (PosSemidef.one (n := Fin ρ.rank) (R := ℂ))
  rw [Fintype.card_fin] at h
  obtain ⟨Ξ, h1, h2⟩ := h
  rw [← roof_mul_mul_conjTranspose hF hc K PosSemidef.one, hρK] at h2
  exact ⟨fun k => K *ᵥ Ξ k, by rw [cov_mulVec, h1, hρK], h2⟩

/-! ### Continuity -/

/-- The roof at `K Kᴴ` is a minimum over one fixed compact set, the preparations of the identity. -/
lemma roof_mul_conjTranspose_eq [DecidableEq μ] (hF : IsCost F) (hc : Continuous F) (K : Matrix ι μ ℂ) :
    roof F (K * Kᴴ) = sInf ((fun Ξ : Fin (Fintype.card μ ^ 2) → μ → ℂ => ∑ k, F (K *ᵥ Ξ k)) '' {Ξ | cov Ξ = 1}) := by
  have hcK : Continuous fun ξ => F (K *ᵥ ξ) := hc.comp (continuous_mulVec_const K)
  have h := roof_mul_mul_conjTranspose hF hc K (PosSemidef.one (n := μ) (R := ℂ))
  rw [Matrix.mul_one] at h
  obtain ⟨Ξ, h1, h2⟩ := exists_optimal_card (hF.comp_mulVec K) hcK (PosSemidef.one (n := μ) (R := ℂ))
  rw [h]
  have hl : IsLeast ((fun Ξ : Fin (Fintype.card μ ^ 2) → μ → ℂ => ∑ k, F (K *ᵥ Ξ k)) '' {Ξ | cov Ξ = 1})
      (roof (fun ξ => F (K *ᵥ ξ)) 1) := by
    refine ⟨⟨Ξ, h1, h2⟩, ?_⟩
    rintro _ ⟨Φ, hΦ, rfl⟩
    exact roof_le (hF.comp_mulVec K) hcK hΦ
  exact hl.csInf_eq.symm

lemma continuous_roof_mul_conjTranspose [DecidableEq μ] (hF : IsCost F) (hc : Continuous F) :
    Continuous fun K : Matrix ι μ ℂ => roof F (K * Kᴴ) := by
  simp only [roof_mul_conjTranspose_eq hF hc]
  refine (isCompact_preparations 1).continuous_sInf
    (f := fun (K : Matrix ι μ ℂ) (Ξ : Fin (Fintype.card μ ^ 2) → μ → ℂ) => ∑ k, F (K *ᵥ Ξ k)) ?_
  have h (k) : Continuous fun p : Matrix ι μ ℂ × (Fin (Fintype.card μ ^ 2) → μ → ℂ) => F (p.1 *ᵥ p.2 k) :=
    hc.comp (Continuous.matrix_mulVec continuous_fst ((continuous_apply k).comp continuous_snd))
  have h' := continuous_finsetSum Finset.univ fun k _ => h k
  exact h'

open scoped MatrixOrder Matrix.Norms.L2Operator in
/-- **The roof of a continuous cost is continuous** on the positive semidefinite matrices. -/
theorem continuousOn_roof (hF : IsCost F) (hc : Continuous F) :
    ContinuousOn (roof F) {ρ : Matrix ι ι ℂ | ρ.PosSemidef} := by
  classical
  have hs : ContinuousOn (CFC.sqrt : Matrix ι ι ℂ → Matrix ι ι ℂ) {ρ | ρ.PosSemidef} := by
    simpa only [nonneg_iff_posSemidef] using CFC.continuousOn_sqrt (A := Matrix ι ι ℂ)
  refine ((continuous_roof_mul_conjTranspose hF hc).comp_continuousOn hs).congr fun ρ hρ => ?_
  have hρ' : (0 : Matrix ι ι ℂ) ≤ ρ := PosSemidef.nonneg hρ
  have h1 : (CFC.sqrt ρ)ᴴ = CFC.sqrt ρ := (CFC.sqrt_nonneg ρ).posSemidef.isHermitian
  simp only [Function.comp_apply, h1, CFC.sqrt_mul_sqrt_self ρ hρ']

end ConvexRoofs
