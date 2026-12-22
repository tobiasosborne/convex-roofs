import ConvexRoofs.Core.Attained

/-!
# The root fidelity is the largest pairing

The root fidelity of two positive semidefinite matrices is `tr √(√ρ σ √ρ) = tr |√ρ √σ|`. It is the largest value of
`|∑ k, ⟨Ψ k|Φ k⟩|` when the families `Ψ` and `Φ` prepare `ρ` and `σ`, and every `Ψ` has a partner `Φ` that attains it.
The proof uses twice that preparations of `K Kᴴ` are the images of preparations of the identity
(`exists_mulVec_eq_of_cov_eq`). This replaces the polar decomposition. The upper bound is then the inequality of Cauchy and
Schwarz.

Let `F` be a continuous cost, positive on all vectors other than zero, and let `F*(ψ) = max |⟨φ|ψ⟩|² / F(φ)`. Then the maximum of
`(tr |√ρ √σ|)² / R_F(σ)` over `σ ≠ 0` is the greatest average of `F*` over the preparations of `ρ`. For the inequality,
take an optimal preparation of `σ` and its partner for `ρ`. For equality, take a preparation of `ρ` with the greatest average and
replace each vector by the maximiser that belongs to it. Text: `explore/book/BOOK.md`, Section 1 and "Fidelity is the pairing". Node `ln-core`.
-/

open Matrix
open scoped ComplexOrder MatrixOrder

namespace ConvexRoofs

variable {ι κ μ : Type*} [Fintype ι] [Fintype κ] [Fintype μ]

/-! ### Cauchy and Schwarz for families -/

/-- Cauchy and Schwarz for two families: `|∑ k, ⟨a k|b k⟩|² ≤ (∑ k, ‖a k‖²) (∑ k, ‖b k‖²)`. -/
lemma norm_sum_dotProduct_sq_le (a b : κ → ι → ℂ) :
    ‖∑ k, star (a k) ⬝ᵥ b k‖ ^ 2 ≤ (∑ k, normSq (a k)) * ∑ k, normSq (b k) := by
  have h1 : ‖∑ k, star (a k) ⬝ᵥ b k‖ ≤ ∑ p : κ × ι, ‖a p.1 p.2‖ * ‖b p.1 p.2‖ := by
    rw [Fintype.sum_prod_type]
    refine norm_sum_le_of_le _ fun k _ => norm_sum_le_of_le _ fun i _ => ?_
    simp
  simp only [normSq, ← Fintype.sum_prod_type']
  exact (pow_le_pow_left₀ (norm_nonneg _) h1 2).trans (Finset.sum_mul_sq_le_sq_mul_sq _ _ _)

/-- Cauchy and Schwarz for two vectors: `|⟨φ|ψ⟩|² ≤ ‖φ‖² ‖ψ‖²`. -/
lemma norm_dotProduct_sq_le (φ ψ : ι → ℂ) : ‖star φ ⬝ᵥ ψ‖ ^ 2 ≤ normSq φ * normSq ψ := by
  simpa using norm_sum_dotProduct_sq_le (fun _ : Unit => φ) fun _ => ψ

/-! ### The root fidelity -/

variable [DecidableEq ι]

/-- The root fidelity `tr √(√ρ σ √ρ)` of two positive semidefinite matrices. It is `tr |√ρ √σ|` (`rootFid_eq_trace_abs`). -/
noncomputable def rootFid (ρ σ : Matrix ι ι ℂ) : ℝ :=
  (CFC.sqrt (CFC.sqrt ρ * σ * CFC.sqrt ρ)).trace.re

lemma sqrt_conjTranspose (ρ : Matrix ι ι ℂ) : (CFC.sqrt ρ)ᴴ = CFC.sqrt ρ :=
  (CFC.sqrt_nonneg ρ).posSemidef.isHermitian

lemma sqrt_mul_sqrt {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) : CFC.sqrt ρ * CFC.sqrt ρ = ρ :=
  CFC.sqrt_mul_sqrt_self ρ hρ.nonneg

lemma posSemidef_sqrt_mul_mul_sqrt (ρ : Matrix ι ι ℂ) {σ : Matrix ι ι ℂ} (hσ : σ.PosSemidef) :
    (CFC.sqrt ρ * σ * CFC.sqrt ρ).PosSemidef := by
  simpa only [sqrt_conjTranspose] using hσ.mul_mul_conjTranspose_same (CFC.sqrt ρ)

lemma rootFid_nonneg (ρ σ : Matrix ι ι ℂ) : 0 ≤ rootFid ρ σ :=
  (Complex.nonneg_iff.mp (CFC.sqrt_nonneg _).posSemidef.trace_nonneg).1

lemma ofReal_rootFid (ρ σ : Matrix ι ι ℂ) :
    (rootFid ρ σ : ℂ) = (CFC.sqrt (CFC.sqrt ρ * σ * CFC.sqrt ρ)).trace :=
  Complex.ext rfl (Complex.nonneg_iff.mp (CFC.sqrt_nonneg _).posSemidef.trace_nonneg).2

/-- **No pairing exceeds the root fidelity**: if `Ψ` prepares `ρ` and `Φ` prepares `σ`, with the same labels, then
`|∑ k, ⟨Ψ k|Φ k⟩| ≤ tr |√ρ √σ|`. -/
theorem norm_pairing_le_rootFid (Ψ Φ : κ → ι → ℂ) :
    ‖∑ k, star (Ψ k) ⬝ᵥ Φ k‖ ≤ rootFid (cov Ψ) (cov Φ) := by
  set R := CFC.sqrt (cov Ψ) with hR
  set N := CFC.sqrt (R * cov Φ * R) with hN
  set M := CFC.sqrt N with hM
  have hRh : Rᴴ = R := sqrt_conjTranspose _
  have hNh : Nᴴ = N := sqrt_conjTranspose _
  have hMh : Mᴴ = M := sqrt_conjTranspose _
  have hMM : M * M = N := sqrt_mul_sqrt (CFC.sqrt_nonneg _).posSemidef
  -- `Ψ = √ρ Ξ` and `√ρ Φ = N Υ` with preparations `Ξ`, `Υ` of the identity
  obtain ⟨Ξ, h1, h2, -⟩ := exists_mulVec_eq_of_cov_eq R Ψ (by
    rw [hRh, hR, sqrt_mul_sqrt (cov_posSemidef Ψ)])
  obtain ⟨Υ, h3, h4, h5⟩ := exists_mulVec_eq_of_cov_eq N (fun k => R *ᵥ Φ k) (by
    rw [cov_mulVec, hRh, hNh, hN, sqrt_mul_sqrt (posSemidef_sqrt_mul_mul_sqrt _ (cov_posSemidef Φ))])
  have h6 : ∑ k, star (Ψ k) ⬝ᵥ Φ k = ∑ k, star (M *ᵥ Ξ k) ⬝ᵥ (M *ᵥ Υ k) := by
    have h7 (k) : star (M *ᵥ Ξ k) ⬝ᵥ (M *ᵥ Υ k) = star (Ξ k) ⬝ᵥ (N *ᵥ Υ k) := by
      rw [star_mulVec, ← dotProduct_mulVec, mulVec_mulVec, hMh, hMM]
    simp only [h7, Fintype.sum_sum_type, h4, h5, dotProduct_zero, Finset.sum_const_zero, add_zero]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← h2 k, star_mulVec, ← dotProduct_mulVec, hRh]
  have h8 {Ξ : κ ⊕ ι → ι → ℂ} (h : cov Ξ = 1) : ∑ k, normSq (M *ᵥ Ξ k) = rootFid (cov Ψ) (cov Φ) := by
    rw [← re_trace_cov, cov_mulVec, h, Matrix.mul_one, hMh, hMM]; rfl
  have h9 := norm_sum_dotProduct_sq_le (fun k => M *ᵥ Ξ k) fun k => M *ᵥ Υ k
  rw [← h6, h8 h1, h8 h3, ← sq] at h9
  exact (pow_le_pow_iff_left₀ (norm_nonneg _) (rootFid_nonneg _ _) two_ne_zero).mp h9

/-- `|tr Kᴴ L| ≤ tr |√ρ √σ|` for all factors `ρ = K Kᴴ` and `σ = L Lᴴ`. -/
theorem norm_trace_conjTranspose_mul_le_rootFid (K L : Matrix ι μ ℂ) :
    ‖(Kᴴ * L).trace‖ ≤ rootFid (K * Kᴴ) (L * Lᴴ) := by
  have := norm_pairing_le_rootFid (fun k => K.col k) fun k => L.col k
  rw [cov_col, cov_col] at this
  exact this

/-- There are factors `ρ = K Kᴴ` and `σ = L Lᴴ` for which `Kᴴ L` is positive semidefinite with trace `tr |√ρ √σ|`. -/
theorem exists_factors_trace_eq_rootFid {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) :
    ∃ K L : Matrix ι (ι ⊕ ι) ℂ, K * Kᴴ = ρ ∧ L * Lᴴ = σ ∧ (Kᴴ * L).PosSemidef ∧ (Kᴴ * L).trace = rootFid ρ σ := by
  set R := CFC.sqrt ρ with hR
  set S := CFC.sqrt σ with hS
  set N := CFC.sqrt (R * σ * R) with hN
  have hRh : Rᴴ = R := sqrt_conjTranspose _
  have hSh : Sᴴ = S := sqrt_conjTranspose _
  have hNh : Nᴴ = N := sqrt_conjTranspose _
  have hSS : S * S = σ := sqrt_mul_sqrt hσ
  -- the polar decomposition `(√ρ √σ, 0) = N V` with `V Vᴴ = 1`
  obtain ⟨Ξ, h1, h2, h3⟩ := exists_mulVec_eq_of_cov_eq N (fun k => (R * S).col k) (by
    rw [cov_col, hNh, hN, sqrt_mul_sqrt (posSemidef_sqrt_mul_mul_sqrt _ hσ), conjTranspose_mul, hRh, hSh,
      Matrix.mul_assoc, ← Matrix.mul_assoc S, hSS, ← Matrix.mul_assoc])
  set V : Matrix ι (ι ⊕ ι) ℂ := (Matrix.of Ξ)ᵀ with hV
  have hVV : V * Vᴴ = 1 := by rw [← h1, cov_eq_mul]
  set L : Matrix ι (ι ⊕ ι) ℂ := Matrix.fromCols S 0 with hL
  have hRL : R * L = N * V := by
    ext i j
    rcases j with j | j
    · rw [hL, mul_fromCols, fromCols_apply_inl]; exact (congrFun (h2 j) i).symm
    · rw [hL, mul_fromCols, fromCols_apply_inr, Matrix.mul_zero]; exact (congrFun (h3 j) i).symm
  have hKL : (R * V)ᴴ * L = Vᴴ * N * V := by
    rw [conjTranspose_mul, hRh, Matrix.mul_assoc, hRL, Matrix.mul_assoc]
  refine ⟨R * V, L, ?_, ?_, ?_, ?_⟩
  · rw [conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc V, hVV, Matrix.one_mul, hRh, hR, sqrt_mul_sqrt hρ]
  · rw [hL, conjTranspose_fromCols_eq_fromRows_conjTranspose, fromCols_mul_fromRows, hSh, hSS]; simp
  · rw [hKL]; exact (CFC.sqrt_nonneg _).posSemidef.conjTranspose_mul_mul_same V
  · rw [hKL, Matrix.mul_assoc, trace_mul_comm, Matrix.mul_assoc, hVV, Matrix.mul_one, ofReal_rootFid]

/-- **Partners.** Let `Ψ` prepare `ρ`. After zero vectors have been added to `Ψ`, there is a family `Φ` with the same
labels that prepares `σ` and has the largest pairing: `∑ k, ⟨Ψ k|Φ k⟩ = tr |√ρ √σ|`. -/
theorem exists_partner {ρ σ : Matrix ι ι ℂ} (hσ : σ.PosSemidef) {Ψ : κ → ι → ℂ} (h : cov Ψ = ρ) :
    ∃ Φ : κ ⊕ (ι ⊕ ι) → ι → ℂ, cov Φ = σ ∧
      ∑ k, star (Sum.elim Ψ 0 k : ι → ℂ) ⬝ᵥ Φ k = rootFid ρ σ := by
  obtain ⟨K, L, h1, h2, -, h3⟩ := exists_factors_trace_eq_rootFid (h ▸ cov_posSemidef Ψ) hσ
  obtain ⟨Ξ, h4, h5, h6⟩ := exists_mulVec_eq_of_cov_eq K Ψ (h.trans h1.symm)
  refine ⟨fun k => L *ᵥ Ξ k, by rw [cov_mulVec, h4, Matrix.mul_one, h2], ?_⟩
  have h7 (k) : (Sum.elim Ψ 0 k : ι → ℂ) = K *ᵥ Ξ k := by
    rcases k with k | k
    · exact (h5 k).symm
    · exact (h6 k).symm
  simp only [h7, star_mulVec, ← dotProduct_mulVec, mulVec_mulVec]
  rw [← trace_mul_cov, h4, Matrix.mul_one, h3]

/-- **The root fidelity is the largest pairing of joint preparations**: `tr |√ρ √σ|` is the maximum of
`|∑ k, ⟨Ψ k|Φ k⟩|` over all pairs of families with the same labels of which `Ψ` prepares `ρ` and `Φ` prepares `σ`. -/
theorem isGreatest_rootFid {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) :
    IsGreatest {x : ℝ | ∃ (n : ℕ) (Ψ Φ : Fin n → ι → ℂ),
      cov Ψ = ρ ∧ cov Φ = σ ∧ x = ‖∑ k, star (Ψ k) ⬝ᵥ Φ k‖} (rootFid ρ σ) := by
  constructor
  · obtain ⟨K, L, h1, h2, -, h3⟩ := exists_factors_trace_eq_rootFid hρ hσ
    let e := (Fintype.equivFin (ι ⊕ ι)).symm
    refine ⟨_, (fun k => K.col k) ∘ e, (fun k => L.col k) ∘ e, by rw [cov_comp_equiv, cov_col, h1],
      by rw [cov_comp_equiv, cov_col, h2], ?_⟩
    have h4 : ∑ k, star (K.col (e k)) ⬝ᵥ L.col (e k) = (Kᴴ * L).trace :=
      Equiv.sum_comp e fun k => star (K.col k) ⬝ᵥ L.col k
    simp only [Function.comp_apply]
    rw [h4, h3, Complex.norm_real, Real.norm_of_nonneg (rootFid_nonneg _ _)]
  · rintro _ ⟨n, Ψ, Φ, rfl, rfl, rfl⟩
    exact norm_pairing_le_rootFid Ψ Φ

/-- The root fidelity is symmetric. -/
lemma rootFid_comm {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) : rootFid ρ σ = rootFid σ ρ := by
  have key {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) : rootFid ρ σ ≤ rootFid σ ρ := by
    obtain ⟨n, Ψ, Φ, rfl, rfl, h⟩ := (isGreatest_rootFid hρ hσ).1
    refine h.trans_le (le_of_eq_of_le ?_ (norm_pairing_le_rootFid Φ Ψ))
    rw [← norm_star, star_sum]
    exact congrArg _ (Finset.sum_congr rfl fun k _ => by rw [star_dotProduct, star_star])
  exact le_antisymm (key hρ hσ) (key hσ hρ)

/-- `rootFid ρ σ = tr |√ρ √σ|`, with `|A| = √(Aᴴ A)`. -/
lemma rootFid_eq_trace_abs {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) :
    rootFid ρ σ = (CFC.abs (CFC.sqrt ρ * CFC.sqrt σ)).trace.re := by
  have h : (CFC.sqrt ρ * CFC.sqrt σ)ᴴ * (CFC.sqrt ρ * CFC.sqrt σ) = CFC.sqrt σ * ρ * CFC.sqrt σ := by
    rw [conjTranspose_mul, sqrt_conjTranspose, sqrt_conjTranspose, ← Matrix.mul_assoc,
      Matrix.mul_assoc (CFC.sqrt σ), sqrt_mul_sqrt hρ]
  rw [rootFid_comm hρ hσ, rootFid, CFC.abs, star_eq_conjTranspose, h]

/-- The root fidelity of `ρ` with itself is `tr ρ`. -/
lemma rootFid_self {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) : rootFid ρ ρ = ρ.trace.re := by
  have h : CFC.sqrt ρ * ρ * CFC.sqrt ρ = ρ * ρ := by
    have h1 : CFC.sqrt ρ * (CFC.sqrt ρ * CFC.sqrt ρ) * CFC.sqrt ρ
        = CFC.sqrt ρ * CFC.sqrt ρ * (CFC.sqrt ρ * CFC.sqrt ρ) := by simp only [Matrix.mul_assoc]
    rwa [sqrt_mul_sqrt hρ] at h1
  rw [rootFid, h, CFC.sqrt_mul_self ρ hρ.nonneg]

/-! ### Fidelity is the pairing -/

section dual

variable {F : (ι → ℂ) → ℝ}

omit [DecidableEq ι] in
private lemma isCompact_normSq_eq_one : IsCompact {ψ : ι → ℂ | normSq ψ = 1} := by
  refine Metric.isCompact_of_isClosed_isBounded (isClosed_eq continuous_normSq continuous_const) ?_
  refine (Metric.isBounded_closedBall (x := (0 : ι → ℂ)) (r := 1)).subset fun ψ hψ => ?_
  rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
  intro i
  have : ‖ψ i‖ ^ 2 ≤ normSq ψ :=
    Finset.single_le_sum (f := fun i => ‖ψ i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
  rw [Set.mem_ofPred_eq] at hψ
  rw [hψ] at this
  exact (sq_le_one_iff₀ (norm_nonneg _)).mp this

omit [DecidableEq ι] in
lemma normSq_pos {ψ : ι → ℂ} (h : ψ ≠ 0) : 0 < normSq ψ :=
  (normSq_nonneg ψ).lt_of_ne fun h0 => h (normSq_eq_zero.mp h0.symm)

omit [DecidableEq ι] in
/-- Every vector other than zero has a multiple of length one. -/
lemma exists_smul_normSq_eq_one {ψ : ι → ℂ} (h : ψ ≠ 0) : ∃ z : ℂ, z ≠ 0 ∧ normSq (z • ψ) = 1 := by
  have hp := normSq_pos h
  refine ⟨((√(normSq ψ))⁻¹ : ℝ), by simpa using (Real.sqrt_pos.mpr hp).ne', ?_⟩
  rw [isCost_normSq, Complex.norm_real, Real.norm_eq_abs, sq_abs, inv_pow, Real.sq_sqrt hp.le,
    inv_mul_cancel₀ hp.ne']

omit [DecidableEq ι] in
/-- A continuous cost that is positive on all vectors other than zero is at least a positive multiple of the squared length. -/
lemma IsCost.exists_pos_mul_normSq_le (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) :
    ∃ c, 0 < c ∧ ∀ ψ, c * normSq ψ ≤ F ψ := by
  obtain ⟨c, hc0, h⟩ := isCompact_normSq_eq_one.exists_forall_le' (f := F) (a := 0) hc.continuousOn
    fun ψ hψ => hpos ψ (by rintro rfl; simp [normSq] at hψ)
  refine ⟨c, hc0, fun ψ => ?_⟩
  rcases eq_or_ne ψ 0 with rfl | hψ
  · simp [hF.map_zero, normSq]
  obtain ⟨z, hz, h1⟩ := exists_smul_normSq_eq_one hψ
  have h2 := h _ h1
  have hz2 : 0 < ‖z‖ ^ 2 := by positivity
  rw [hF] at h2
  rw [isCost_normSq] at h1
  refine le_of_mul_le_mul_left ?_ hz2
  calc ‖z‖ ^ 2 * (c * normSq ψ) = c * (‖z‖ ^ 2 * normSq ψ) := by ring
    _ ≤ ‖z‖ ^ 2 * F ψ := by rw [h1, mul_one]; exact h2

/-- The dual cost `F*(ψ) = sup |⟨φ|ψ⟩|² / F(φ)` over the vectors `φ ≠ 0`. (Lean gives the quotient at `φ = 0` the value `0`,
which does not change the supremum.) If `F` is continuous and positive on all vectors other than zero, the supremum is
a maximum (`exists_dualCost_eq`) and `F*` is a continuous cost. -/
noncomputable def dualCost (F : (ι → ℂ) → ℝ) (ψ : ι → ℂ) : ℝ := ⨆ φ, ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ

omit [DecidableEq ι] in
lemma ratio_smul (hF : IsCost F) {z : ℂ} (hz : z ≠ 0) (φ ψ : ι → ℂ) :
    ‖star (z • φ) ⬝ᵥ ψ‖ ^ 2 / F (z • φ) = ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ := by
  have hz2 : ‖z‖ ^ 2 ≠ 0 := by positivity
  rw [star_smul, smul_dotProduct, norm_smul, norm_star, mul_pow, hF, mul_div_mul_left _ _ hz2]

omit [DecidableEq ι] in
lemma ratio_nonneg (hF : IsCost F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) (φ ψ : ι → ℂ) :
    0 ≤ ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ := by
  refine div_nonneg (by positivity) ?_
  rcases eq_or_ne φ 0 with rfl | h
  exacts [hF.map_zero.ge, (hpos φ h).le]

omit [DecidableEq ι] in
/-- The supremum in the dual cost is reached. -/
lemma exists_ratio_eq_dualCost (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) (ψ : ι → ℂ) :
    ∃ φ, (∀ χ, ‖star χ ⬝ᵥ ψ‖ ^ 2 / F χ ≤ ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ) ∧ dualCost F ψ = ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ := by
  suffices h : ∃ φ, ∀ χ, ‖star χ ⬝ᵥ ψ‖ ^ 2 / F χ ≤ ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ by
    obtain ⟨φ, h⟩ := h
    exact ⟨φ, h, le_antisymm (ciSup_le h)
      (le_ciSup (f := fun φ => ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ) ⟨_, by rintro _ ⟨χ, rfl⟩; exact h χ⟩ φ)⟩
  rcases {ψ : ι → ℂ | normSq ψ = 1}.eq_empty_or_nonempty with h0 | hne
  · refine ⟨0, fun χ => ?_⟩
    have : χ = 0 := by
      by_contra hχ
      obtain ⟨z, -, hz⟩ := exists_smul_normSq_eq_one hχ
      exact Set.eq_empty_iff_forall_notMem.mp h0 (z • χ) hz
    rw [this]
  · have hcont : ContinuousOn (fun φ : ι → ℂ => ‖star φ ⬝ᵥ ψ‖ ^ 2 / F φ) {φ | normSq φ = 1} := by
      have h1 : Continuous fun φ : ι → ℂ => ‖star φ ⬝ᵥ ψ‖ ^ 2 := by fun_prop
      refine h1.continuousOn.div hc.continuousOn fun φ hφ => (hpos φ ?_).ne'
      rintro rfl; simp [normSq] at hφ
    obtain ⟨φ, -, hmax⟩ := isCompact_normSq_eq_one.exists_isMaxOn hne hcont
    refine ⟨φ, fun χ => ?_⟩
    rcases eq_or_ne χ 0 with rfl | hχ
    · simpa using ratio_nonneg hF hpos φ ψ
    · obtain ⟨z, hz, h1⟩ := exists_smul_normSq_eq_one hχ
      rw [← ratio_smul hF hz]
      exact isMaxOn_iff.mp hmax _ h1

omit [DecidableEq ι] in
/-- `|⟨φ|ψ⟩|² ≤ F(φ) F*(ψ)`. -/
lemma norm_dotProduct_sq_le_mul_dualCost (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ)
    (φ ψ : ι → ℂ) : ‖star φ ⬝ᵥ ψ‖ ^ 2 ≤ F φ * dualCost F ψ := by
  rcases eq_or_ne φ 0 with rfl | h
  · simp [hF.map_zero]
  · obtain ⟨χ, h1, h2⟩ := exists_ratio_eq_dualCost hF hc hpos ψ
    rw [← div_le_iff₀' (hpos φ h), h2]
    exact h1 φ

omit [DecidableEq ι] in
/-- The maximiser, scaled: for every `ψ` there is `φ` with `F(φ) = ⟨φ|ψ⟩ = F*(ψ)`. -/
lemma exists_dualCost_eq (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) (ψ : ι → ℂ) :
    ∃ φ, F φ = dualCost F ψ ∧ star φ ⬝ᵥ ψ = dualCost F ψ := by
  obtain ⟨χ, -, h⟩ := exists_ratio_eq_dualCost hF hc hpos ψ
  rcases eq_or_ne (star χ ⬝ᵥ ψ) 0 with h0 | h0
  · refine ⟨0, ?_, ?_⟩ <;> simp [h, h0, hF.map_zero]
  have hχ : F χ ≠ 0 := (hpos χ (by rintro rfl; simp at h0)).ne'
  have hn : ‖star χ ⬝ᵥ ψ‖ ≠ 0 := norm_ne_zero_iff.mpr h0
  refine ⟨star ((dualCost F ψ : ℂ) / (star χ ⬝ᵥ ψ)) • χ, ?_, ?_⟩
  · rw [hF, norm_star, norm_div, Complex.norm_real, Real.norm_eq_abs, div_pow, sq_abs, h]
    field_simp
  · rw [star_smul, star_star, smul_dotProduct, smul_eq_mul, div_mul_cancel₀ _ h0]

omit [DecidableEq ι] in
lemma dualCost_nonneg (hF : IsCost F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) (ψ : ι → ℂ) : 0 ≤ dualCost F ψ :=
  Real.iSup_nonneg fun φ => ratio_nonneg hF hpos φ ψ

omit [DecidableEq ι] in
lemma dualCost_pos (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) {ψ : ι → ℂ} (h : ψ ≠ 0) :
    0 < dualCost F ψ := by
  refine pos_of_mul_pos_right (lt_of_lt_of_le ?_ (norm_dotProduct_sq_le_mul_dualCost hF hc hpos ψ ψ)) (hpos ψ h).le
  have : star ψ ⬝ᵥ ψ ≠ 0 := by
    rw [star_dotProduct_self]; exact_mod_cast (normSq_pos h).ne'
  positivity

omit [DecidableEq ι] in
/-- The dual cost is a cost. -/
lemma isCost_dualCost (F : (ι → ℂ) → ℝ) : IsCost (dualCost F) := fun z ψ => by
  rw [dualCost, dualCost, Real.mul_iSup_of_nonneg (by positivity)]
  refine iSup_congr fun φ => ?_
  rw [dotProduct_smul, norm_smul, mul_pow, mul_div_assoc]

omit [DecidableEq ι] in
/-- The dual cost is continuous. -/
lemma continuous_dualCost (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) :
    Continuous (dualCost F) := by
  obtain ⟨c, hc0, hcF⟩ := hF.exists_pos_mul_normSq_le hc hpos
  -- on unit vectors `F = max F c`, and the quotient by `max F c` is continuous in both vectors
  have h1 : Continuous fun ψ : ι → ℂ =>
      sSup ((fun φ : ι → ℂ => ‖star φ ⬝ᵥ ψ‖ ^ 2 / max (F φ) c) '' {φ | normSq φ = 1}) := by
    refine isCompact_normSq_eq_one.continuous_sSup
      (f := fun (ψ φ : ι → ℂ) => ‖star φ ⬝ᵥ ψ‖ ^ 2 / max (F φ) c) ?_
    refine Continuous.div (by fun_prop) (by fun_prop) fun p => ?_
    exact (lt_max_of_lt_right hc0).ne'
  refine h1.congr fun ψ => ?_
  have hsub (φ : ι → ℂ) (hφ : normSq φ = 1) : max (F φ) c = F φ := max_eq_left (by simpa [hφ] using hcF φ)
  obtain ⟨φ, h2, h3⟩ := exists_ratio_eq_dualCost hF hc hpos ψ
  rcases eq_or_ne φ 0 with rfl | hφ
  · have h4 : dualCost F ψ = 0 := by simp [h3]
    rw [h4]
    refine le_antisymm (Real.sSup_nonpos ?_) (Real.sSup_nonneg ?_)
    · rintro _ ⟨χ, hχ, rfl⟩
      simpa [hsub χ hχ] using h2 χ
    · rintro _ ⟨χ, hχ, rfl⟩
      simpa [hsub χ hχ] using ratio_nonneg hF hpos χ ψ
  · obtain ⟨z, hz, h4⟩ := exists_smul_normSq_eq_one hφ
    refine IsGreatest.csSup_eq ⟨⟨z • φ, h4, ?_⟩, ?_⟩
    · simp only [hsub _ h4, ratio_smul hF hz, h3]
    · rintro _ ⟨χ, hχ, rfl⟩
      simpa only [hsub χ hχ, h3] using h2 χ

omit [DecidableEq ι] in
/-- The roof of a cost that is positive on all vectors other than zero is positive on all `σ ≠ 0`. -/
lemma roof_pos (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) {σ : Matrix ι ι ℂ}
    (hσ : σ.PosSemidef) (h0 : σ ≠ 0) : 0 < roof F σ := by
  obtain ⟨n, ψ, h1, h2⟩ := (⟨_, exists_optimal hF hc hσ⟩ : ∃ n, ∃ ψ : Fin n → ι → ℂ, cov ψ = σ ∧ ∑ k, F (ψ k) = roof F σ)
  rw [← h2]
  have hnn (ψ) : 0 ≤ F ψ := by
    rcases eq_or_ne ψ 0 with rfl | h
    exacts [hF.map_zero.ge, (hpos ψ h).le]
  refine (Finset.sum_nonneg fun k _ => hnn _).lt_of_ne fun h => h0 ?_
  rw [eq_comm, Finset.sum_eq_zero_iff_of_nonneg fun k _ => hnn _] at h
  have h3 (k) : ψ k = 0 := by
    by_contra hk
    exact (hpos _ hk).ne' (h k (Finset.mem_univ k))
  rw [← h1]; simp [cov, h3]

/-- **Fidelity is the pairing, the inequality.** For a continuous cost `F` that is positive on all vectors other than zero,
`(tr |√ρ √σ|)² ≤ R_F(σ) S(ρ)`, where `S(ρ)` is the greatest average of the dual cost `F*` over the preparations of
`ρ`, that is minus the roof of `-F*`. -/
theorem rootFid_sq_le_roof_mul (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ)
    {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef) :
    rootFid ρ σ ^ 2 ≤ roof F σ * -roof (-dualCost F) ρ := by
  have hF' : IsCost (-dualCost F) := fun z ψ => by simp [isCost_dualCost F z ψ]
  have hc' : Continuous (-dualCost F) := (continuous_dualCost hF hc hpos).neg
  obtain ⟨Φ, h1, h2⟩ := exists_optimal hF hc hσ
  obtain ⟨Ψ, h3, h4⟩ := exists_partner hρ h1
  have h5 : ∑ k : Fin (σ.rank ^ 2) ⊕ (ι ⊕ ι), F (Sum.elim Φ 0 k) = roof F σ := by
    simp [Fintype.sum_sum_type, h2, hF.map_zero]
  have h6 : ∑ k, dualCost F (Ψ k) ≤ -roof (-dualCost F) ρ := by
    have := roof_le hF' hc' h3
    simp only [Pi.neg_apply, Finset.sum_neg_distrib] at this
    linarith
  have hnn (ψ) : 0 ≤ F ψ := by
    rcases eq_or_ne ψ 0 with rfl | h
    exacts [hF.map_zero.ge, (hpos ψ h).le]
  have h7 : rootFid ρ σ ≤ ∑ k, ‖star (Sum.elim Φ 0 k : ι → ℂ) ⬝ᵥ Ψ k‖ := by
    refine le_trans ?_ (norm_sum_le _ _)
    rw [h4, Complex.norm_real, rootFid_comm hρ hσ]
    exact le_abs_self _
  calc rootFid ρ σ ^ 2 ≤ (∑ k, ‖star (Sum.elim Φ 0 k : ι → ℂ) ⬝ᵥ Ψ k‖) ^ 2 :=
        pow_le_pow_left₀ (rootFid_nonneg _ _) h7 2
    _ ≤ (∑ k, F (Sum.elim Φ 0 k)) * ∑ k, dualCost F (Ψ k) :=
        Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul _ (fun k _ => hnn _) (fun k _ => dualCost_nonneg hF hpos _)
          fun k _ => norm_dotProduct_sq_le_mul_dualCost hF hc hpos _ _
    _ ≤ roof F σ * -roof (-dualCost F) ρ := by
        rw [h5]; exact mul_le_mul_of_nonneg_left h6 (h5 ▸ Finset.sum_nonneg fun k _ => hnn _)

/-- **Fidelity is the pairing, equality.** For every `ρ ≠ 0` there is `σ ≠ 0` with `(tr |√ρ √σ|)² = R_F(σ) S(ρ)`. -/
theorem exists_rootFid_sq_eq_roof_mul (hF : IsCost F) (hc : Continuous F) (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ)
    {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (h0 : ρ ≠ 0) :
    ∃ σ : Matrix ι ι ℂ, σ.PosSemidef ∧ σ ≠ 0 ∧ rootFid ρ σ ^ 2 = roof F σ * -roof (-dualCost F) ρ := by
  have hF' : IsCost (-dualCost F) := fun z ψ => by simp [isCost_dualCost F z ψ]
  have hc' : Continuous (-dualCost F) := (continuous_dualCost hF hc hpos).neg
  obtain ⟨Ψ, h1, h2⟩ := exists_optimal hF' hc' hρ
  choose φ h3 h4 using exists_dualCost_eq hF hc hpos
  set S := -roof (-dualCost F) ρ with hS
  have h5 : ∑ k, dualCost F (Ψ k) = S := by
    rw [hS, ← h2]; simp
  have hSpos : 0 < S := by
    have := roof_pos (isCost_dualCost F) (continuous_dualCost hF hc hpos) (fun ψ => dualCost_pos hF hc hpos) hρ h0
    exact this.trans_le (h5 ▸ roof_le (isCost_dualCost F) (continuous_dualCost hF hc hpos) h1)
  have h6 : roof F (cov fun k => φ (Ψ k)) ≤ S := by
    refine (roof_le hF hc rfl).trans_eq ?_
    simp only [h3, h5]
  have h7 : S ≤ rootFid ρ (cov fun k => φ (Ψ k)) := by
    have := norm_pairing_le_rootFid (fun k => φ (Ψ k)) Ψ
    simp only [h4] at this
    rw [← Complex.ofReal_sum, h5, h1, Complex.norm_real, Real.norm_of_nonneg hSpos.le,
      rootFid_comm (cov_posSemidef _) hρ] at this
    exact this
  refine ⟨cov fun k => φ (Ψ k), cov_posSemidef _, fun h => ?_, ?_⟩
  · have h8 := rootFid_sq_le_roof_mul hF hc hpos hρ (cov_posSemidef fun k => φ (Ψ k))
    rw [h, roof_zero hF hc, zero_mul] at h8
    rw [h] at h7
    nlinarith
  · refine le_antisymm (rootFid_sq_le_roof_mul hF hc hpos hρ (cov_posSemidef _)) ?_
    nlinarith

/-- **Fidelity is the pairing.** For a continuous cost `F` that is positive on all vectors other than zero, and `ρ` positive
semidefinite, the maximum of `(tr |√ρ √σ|)² / R_F(σ)` over all positive semidefinite `σ ≠ 0` is the greatest average of the
dual cost `F*(ψ) = max |⟨φ|ψ⟩|² / F(φ)` over the preparations of `ρ`. -/
theorem isGreatest_rootFid_sq_div_roof [Nonempty ι] (hF : IsCost F) (hc : Continuous F)
    (hpos : ∀ ψ, ψ ≠ 0 → 0 < F ψ) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) :
    IsGreatest {x : ℝ | ∃ σ : Matrix ι ι ℂ, σ.PosSemidef ∧ σ ≠ 0 ∧ x = rootFid ρ σ ^ 2 / roof F σ}
      (-roof (-dualCost F) ρ) := by
  constructor
  · rcases eq_or_ne ρ 0 with rfl | h0
    · have hF' : IsCost (-dualCost F) := fun z ψ => by simp [isCost_dualCost F z ψ]
      refine ⟨1, PosSemidef.one, one_ne_zero, ?_⟩
      rw [roof_zero hF' (continuous_dualCost hF hc hpos).neg]
      simp [rootFid]
    · obtain ⟨σ, h1, h2, h3⟩ := exists_rootFid_sq_eq_roof_mul hF hc hpos hρ h0
      exact ⟨σ, h1, h2, by rw [h3, mul_div_cancel_left₀ _ (roof_pos hF hc hpos h1 h2).ne']⟩
  · rintro _ ⟨σ, h1, h2, rfl⟩
    rw [div_le_iff₀' (roof_pos hF hc hpos h1 h2)]
    exact rootFid_sq_le_roof_mul hF hc hpos hρ h1

end dual

end ConvexRoofs
