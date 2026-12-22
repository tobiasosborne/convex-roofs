import ConvexRoofs.Basic

/-!
# Preparations, filters and convexity

The preparations of `K Kᴴ` are the images under `K` of the preparations of the identity. From this lemma: a filter `K`
is a change of variables in the roof; the roof is convex; on a pure state it is the cost; and it is the largest convex function
with this property. Text: `explore/book/BOOK.md`, Section 1. Node `ln-core`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ μ : Type*} [Fintype ι] [Fintype κ] [Fintype μ]

/-- A matrix `K` has a generalised inverse `L` with `K L K = K` for which `L K` is a Hermitian projector. -/
lemma exists_generalizedInverse [DecidableEq μ] (K : Matrix ι μ ℂ) :
    ∃ L : Matrix μ ι ℂ, K * (L * K) = K ∧ (L * K)ᴴ = L * K ∧ (L * K) * (L * K) = L * K := by
  have hN : (Kᴴ * K).IsHermitian := isHermitian_conjTranspose_mul_self K
  have hs : IsSelfAdjoint (Kᴴ * K) := hN
  have hc (f : ℝ → ℝ) : ContinuousOn f (spectrum ℝ (Kᴴ * K)) :=
    (Matrix.finite_real_spectrum).continuousOn f
  set Q : Matrix μ μ ℂ := cfc (fun x : ℝ => x⁻¹ * x) (Kᴴ * K) with hQ
  have hLK : cfc (fun x : ℝ => x⁻¹) (Kᴴ * K) * Kᴴ * K = Q := by
    rw [Matrix.mul_assoc, hQ, cfc_mul _ _ _ (hc _) (hc _), cfc_id' ℝ (Kᴴ * K)]
  have hQh : Qᴴ = Q := (cfc_predicate (R := ℝ) (fun x : ℝ => x⁻¹ * x) (Kᴴ * K) : IsSelfAdjoint Q)
  have hQQ : Q * Q = Q := by
    rw [hQ, ← cfc_mul _ _ _ (hc _) (hc _)]
    congr 1; ext x; by_cases hx : x = 0 <;> simp [hx]
  have hNQ : Kᴴ * K * Q = Kᴴ * K := by
    conv_lhs => rw [hQ]; enter [1]; rw [← cfc_id' ℝ (Kᴴ * K)]
    conv_rhs => rw [← cfc_id' ℝ (Kᴴ * K)]
    rw [← cfc_mul _ _ _ (hc _) (hc _)]
    congr 1; ext x; by_cases hx : x = 0 <;> simp [hx]
  refine ⟨cfc (fun x : ℝ => x⁻¹) (Kᴴ * K) * Kᴴ, ?_, by rw [hLK, hQh], by rw [hLK, hQQ]⟩
  rw [hLK]
  have h0 : (K * Q - K)ᴴ * (K * Q - K) = 0 := by
    rw [conjTranspose_sub, conjTranspose_mul, hQh]
    have h1 : Q * Kᴴ * (K * Q) = Q * (Kᴴ * K * Q) := by simp only [Matrix.mul_assoc]
    have h2 : Q * Kᴴ * K = Q * (Kᴴ * K) := by simp only [Matrix.mul_assoc]
    have h3 : Kᴴ * (K * Q) = Kᴴ * K * Q := by simp only [Matrix.mul_assoc]
    rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, h1, h2, h3, hNQ, sub_self, sub_self, sub_zero]
  exact sub_eq_zero.mp (conjTranspose_mul_self_eq_zero.mp h0)

/-- **The preparations of `K Kᴴ` are the images `K Ξ` of the preparations of the identity** (BOOK, Section 1).
If the family `ψ` prepares `K Kᴴ`, there is a family `Ξ` that prepares the identity, whose members are carried by `K` to the
members of `ψ` and, for the extra members labelled by `μ`, to zero. The converse is `cov_mulVec`. -/
theorem exists_mulVec_eq_of_cov_eq [DecidableEq μ] (K : Matrix ι μ ℂ) (ψ : κ → ι → ℂ) (h : cov ψ = K * Kᴴ) :
    ∃ Ξ : κ ⊕ μ → μ → ℂ, cov Ξ = 1 ∧ (∀ k, K *ᵥ Ξ (.inl k) = ψ k) ∧ ∀ j, K *ᵥ Ξ (.inr j) = 0 := by
  obtain ⟨L, hKLK, hh, hp⟩ := exists_generalizedInverse K
  set Q := L * K with hQ
  refine ⟨Sum.elim (fun k => L *ᵥ ψ k) (fun j => (1 - Q).col j), ?_, fun k => ?_, fun j => ?_⟩
  · rw [cov_sumElim, cov_mulVec, cov_col, h, conjTranspose_sub, conjTranspose_one, hh]
    have : L * (K * Kᴴ) * Lᴴ = Q * Qᴴ := by rw [hQ, conjTranspose_mul]; simp only [Matrix.mul_assoc]
    rw [this, hh, hp, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, hp]; simp
  · simp only [Sum.elim_inl]
    -- the family `K L ψ - ψ` prepares zero
    classical
    have h0 : cov (fun k => (K * L - 1 : Matrix ι ι ℂ) *ᵥ ψ k) = 0 := by
      rw [cov_mulVec, h, ← Matrix.mul_assoc, Matrix.sub_mul, Matrix.mul_assoc K L K, ← hQ, hKLK]
      simp
    have h1 := re_trace_cov (fun k => (K * L - 1 : Matrix ι ι ℂ) *ᵥ ψ k)
    rw [h0, trace_zero, Complex.zero_re, eq_comm,
      Finset.sum_eq_zero_iff_of_nonneg fun _ _ => normSq_nonneg _] at h1
    have h2 := normSq_eq_zero.mp (h1 k (Finset.mem_univ k))
    rw [Matrix.sub_mulVec, one_mulVec, sub_eq_zero, ← mulVec_mulVec] at h2
    exact h2
  · simp only [Sum.elim_inr]
    have : K * (1 - Q) = 0 := by rw [Matrix.mul_sub, hKLK]; simp
    ext i
    have := congrFun (congrFun this i) j
    simpa [Matrix.mul_apply, mulVec, dotProduct, Matrix.col] using this

/-! ### Filters, sums, multiples -/

section algebra

variable {F : (ι → ℂ) → ℝ}

omit [Fintype ι] in
lemma IsCost.comp_mulVec (hF : IsCost F) (K : Matrix ι μ ℂ) : IsCost fun ξ => F (K *ᵥ ξ) := fun z ξ => by
  simp only [mulVec_smul, hF _ _]

omit [Fintype ι] in
lemma continuous_mulVec_const (K : Matrix ι μ ℂ) : Continuous fun ξ : μ → ℂ => K *ᵥ ξ :=
  Continuous.matrix_mulVec continuous_const continuous_id

/-- **Filters are a change of variables**: `R_F(K ρ Kᴴ) = R_{F ∘ K}(ρ)` for every matrix `K`, invertible or not
(BOOK, Section 1). -/
theorem roof_mul_mul_conjTranspose (hF : IsCost F) (hc : Continuous F) (K : Matrix ι μ ℂ) {ρ : Matrix μ μ ℂ}
    (hρ : ρ.PosSemidef) : roof F (K * ρ * Kᴴ) = roof (fun ξ => F (K *ᵥ ξ)) ρ := by
  classical
  have hcK : Continuous fun ξ => F (K *ᵥ ξ) := hc.comp (continuous_mulVec_const K)
  refine le_antisymm (le_roof hρ fun n ψ hψ => ?_) (le_roof (hρ.mul_mul_conjTranspose_same K) fun n φ hφ => ?_)
  · exact roof_le hF hc (by rw [cov_mulVec, hψ])
  · obtain ⟨ψ, hψ⟩ := exists_cov_eq hρ
    set B : Matrix μ μ ℂ := (Matrix.of ψ)ᵀ with hB
    have hB' : ρ = B * Bᴴ := by rw [← hψ, cov_eq_mul]
    obtain ⟨Ξ, h1, h2, h3⟩ := exists_mulVec_eq_of_cov_eq (K * B) φ (by
      rw [hφ, hB', conjTranspose_mul]; simp only [Matrix.mul_assoc])
    have h4 : cov (fun k => B *ᵥ Ξ k) = ρ := by rw [cov_mulVec, h1, Matrix.mul_one, hB']
    refine (roof_le (hF.comp_mulVec K) hcK h4).trans_eq ?_
    simp [Fintype.sum_sum_type, mulVec_mulVec, h2, h3, hF.map_zero]

/-- The roof is subadditive on positive semidefinite matrices. -/
theorem roof_add_le (hF : IsCost F) (hc : Continuous F) {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef)
    (hσ : σ.PosSemidef) : roof F (ρ + σ) ≤ roof F ρ + roof F σ := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨n, ψ, hψ, h1⟩ := exists_cost_lt hρ (lt_add_of_pos_right (roof F ρ) (half_pos hε))
  obtain ⟨m, φ, hφ, h2⟩ := exists_cost_lt hσ (lt_add_of_pos_right (roof F σ) (half_pos hε))
  have := roof_le hF hc (ψ := Sum.elim ψ φ) (by rw [cov_sumElim, hψ, hφ])
  simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr] at this
  linarith

lemma roof_zero (hF : IsCost F) (hc : Continuous F) : roof F 0 = 0 := by
  refine le_antisymm ?_ (le_roof PosSemidef.zero fun n ψ hψ => ?_)
  · simpa using roof_le hF hc (ψ := fun _ : Fin 0 => (0 : ι → ℂ)) (by simp [cov])
  · have h1 := re_trace_cov ψ
    rw [hψ, trace_zero, Complex.zero_re, eq_comm,
      Finset.sum_eq_zero_iff_of_nonneg fun _ _ => normSq_nonneg _] at h1
    exact (Finset.sum_eq_zero fun k hk => by rw [normSq_eq_zero.mp (h1 k hk), hF.map_zero]).ge

/-- The roof is homogeneous of degree one: `R_F(c ρ) = c R_F(ρ)` for `c ≥ 0`. -/
theorem roof_smul (hF : IsCost F) (hc : Continuous F) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) {c : ℝ} (h : 0 ≤ c) :
    roof F ((c : ℂ) • ρ) = c * roof F ρ := by
  -- one inequality for every `c > 0` gives the other for `1 / c`
  have key : ∀ {c : ℝ} {ρ : Matrix ι ι ℂ}, 0 < c → ρ.PosSemidef → roof F ((c : ℂ) • ρ) ≤ c * roof F ρ := by
    intro c ρ hc0 hρ
    rw [← div_le_iff₀' hc0]
    refine le_roof hρ fun n ψ hψ => ?_
    rw [div_le_iff₀' hc0, Finset.mul_sum]
    have hs : ‖((√c : ℝ) : ℂ)‖ ^ 2 = c := by
      rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt hc0.le]
    refine (roof_le hF hc (ψ := fun k => ((√c : ℝ) : ℂ) • ψ k) (by rw [cov_smul, hs, hψ])).trans_eq ?_
    simp only [hF _ _, hs]
  rcases h.eq_or_lt with rfl | hc0
  · simp [roof_zero hF hc]
  refine le_antisymm (key hc0 hρ) ?_
  have h2 := key (inv_pos.mpr hc0) (hρ.smul (show (0 : ℂ) ≤ (c : ℂ) by exact_mod_cast h))
  rw [smul_smul, ← Complex.ofReal_mul, inv_mul_cancel₀ hc0.ne', Complex.ofReal_one, one_smul,
    ← div_eq_inv_mul, le_div_iff₀' hc0] at h2
  exact h2

omit [Fintype ι] in
lemma convex_posSemidef : Convex ℝ {ρ : Matrix ι ι ℂ | ρ.PosSemidef} := fun _ hρ _ hσ _ _ ha hb _ =>
  (PosSemidef.smul hρ ha).add (PosSemidef.smul hσ hb)

/-- **The roof is convex** on the positive semidefinite matrices. -/
theorem convexOn_roof (hF : IsCost F) (hc : Continuous F) :
    ConvexOn ℝ {ρ : Matrix ι ι ℂ | ρ.PosSemidef} (roof F) := by
  refine ⟨convex_posSemidef, fun ρ hρ σ hσ a b ha hb _ => ?_⟩
  refine (roof_add_le hF hc (PosSemidef.smul hρ ha) (PosSemidef.smul hσ hb)).trans_eq ?_
  have h (c : ℝ) (τ : Matrix ι ι ℂ) : c • τ = (c : ℂ) • τ := by ext i j; simp
  rw [h a, h b, roof_smul hF hc hρ ha, roof_smul hF hc hσ hb, smul_eq_mul, smul_eq_mul]

/-- The members of a preparation of `|ψ⟩⟨ψ|` are multiples of `ψ`. -/
lemma exists_smul_of_cov_eq_vecMulVec {ψ : ι → ℂ} {φ : κ → ι → ℂ} (h : cov φ = vecMulVec ψ (star ψ)) :
    ∃ z : κ → ℂ, (∀ k, φ k = z k • ψ) ∧ (ψ ≠ 0 → ∑ k, ‖z k‖ ^ 2 = 1) := by
  classical
  obtain ⟨Ξ, h1, h2, h3⟩ := exists_mulVec_eq_of_cov_eq (replicateCol Unit ψ) φ (by
    rw [h, vecMulVec_eq Unit, conjTranspose_replicateCol])
  have h4 (k) : φ k = Ξ (.inl k) () • ψ := by
    rw [← h2]; ext i; simp [mulVec, dotProduct, replicateCol, mul_comm]
  refine ⟨fun k => Ξ (.inl k) (), h4, fun hψ => ?_⟩
  have hpos : normSq ψ ≠ 0 := fun h => hψ (normSq_eq_zero.mp h)
  have h5 := re_trace_cov φ
  rw [h, trace_vecMulVec, dotProduct_comm] at h5
  have h6 : (star ψ ⬝ᵥ ψ).re = normSq ψ := by
    simp [normSq, dotProduct, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
  simp only [h6, h4, isCost_normSq _ _, ← Finset.sum_mul] at h5
  exact mul_right_cancel₀ hpos (by rw [one_mul]; exact h5.symm)

/-- **On pure states the roof is the cost**: `R_F(|ψ⟩⟨ψ|) = F(ψ)`. -/
theorem roof_vecMulVec (hF : IsCost F) (hc : Continuous F) (ψ : ι → ℂ) :
    roof F (vecMulVec ψ (star ψ)) = F ψ := by
  refine le_antisymm ?_ (le_roof (posSemidef_vecMulVec_self_star ψ) fun n φ hφ => ?_)
  · simpa using roof_le hF hc (ψ := fun _ : Unit => ψ) (by simp [cov])
  · obtain ⟨z, hz, h1⟩ := exists_smul_of_cov_eq_vecMulVec hφ
    rcases eq_or_ne ψ 0 with rfl | hψ
    · simp [hz, hF.map_zero]
    · simp only [hz, hF _ _, ← Finset.sum_mul, h1 hψ, one_mul, le_refl]

/-- **The roof is the largest convex function below the cost.** Every subadditive function `G` on the positive
semidefinite matrices with `G(|ψ⟩⟨ψ|) ≤ F(ψ)` for all vectors is at most the roof. (For functions that are homogeneous of degree
one, subadditive and convex mean the same.) -/
theorem le_roof_of_subadditive {G : Matrix ι ι ℂ → ℝ}
    (hadd : ∀ ρ σ, ρ.PosSemidef → σ.PosSemidef → G (ρ + σ) ≤ G ρ + G σ) (h0 : G 0 ≤ 0)
    (hG : ∀ ψ, G (vecMulVec ψ (star ψ)) ≤ F ψ) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) : G ρ ≤ roof F ρ := by
  refine le_roof hρ fun n ψ hψ => ?_
  have key : ∀ s : Finset (Fin n), G (∑ k ∈ s, vecMulVec (ψ k) (star (ψ k))) ≤ ∑ k ∈ s, F (ψ k) := by
    intro s
    induction s using Finset.induction_on with
    | empty => simpa using h0
    | insert a s ha ih =>
      rw [Finset.sum_insert ha, Finset.sum_insert ha]
      exact (hadd _ _ (posSemidef_vecMulVec_self_star _)
        (posSemidef_sum s fun k _ => posSemidef_vecMulVec_self_star _)).trans (add_le_add (hG _) ih)
  exact hψ ▸ key Finset.univ

end algebra

end ConvexRoofs
