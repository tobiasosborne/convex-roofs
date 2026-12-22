import ConvexRoofs.Core.Attained

/-!
# Duality: the roof as the largest expectation value of a matrix below the cost

A matrix `W` is *below the cost* if `⟨ψ|W|ψ⟩ ≤ F ψ` for every vector `ψ`. Then `tr W ρ` is at most the roof at `ρ`, because
it is the average of `⟨ψ|W|ψ⟩` over every preparation of `ρ`. The supremum of `tr W ρ` over the Hermitian `W` below the cost
is the roof. To see this, the pairs `(σ, t)` with `σ` positive semidefinite and `roof F σ ≤ t` form a closed convex cone, and
the point `(ρ, roof F ρ - ε)` is outside it. A real linear functional separates the two, and its matrix part, divided by the
coefficient of `t`, is minus the matrix `W`. If `ρ` is positive definite the matrices `W` that are nearly optimal are bounded,
and the supremum is a maximum. Nothing here fixes the trace of `ρ`. Text: `nodes/rf-duality.tex`, Statements 2 and 3. Node `ln-core`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ : Type*} [Fintype ι] [Fintype κ] {F : (ι → ℂ) → ℝ} {ρ W : Matrix ι ι ℂ}

/-! ### Weak duality -/

/-- **Weak duality**: if `⟨ψ|W|ψ⟩ ≤ F ψ` for every vector `ψ`, then `Re tr W ρ ≤ R_F(ρ)` for every positive semidefinite `ρ`.
(For Hermitian `W` the trace is real.) -/
theorem re_trace_mul_le_roof (hρ : ρ.PosSemidef) (hW : ∀ ψ, expval W ψ ≤ F ψ) : (W * ρ).trace.re ≤ roof F ρ := by
  refine le_roof hρ fun n ψ hψ => ?_
  rw [← hψ, re_trace_mul_cov]
  exact Finset.sum_le_sum fun k _ => hW _

/-! ### Real linear functionals on matrices -/

/-- Every real linear functional on matrices has the form `σ ↦ Re tr (B σ)`. -/
lemma exists_re_trace_mul_eq (g : Matrix ι ι ℂ →ₗ[ℝ] ℝ) : ∃ B : Matrix ι ι ℂ, ∀ σ, (B * σ).trace.re = g σ := by
  classical
  refine ⟨Matrix.of fun i j => (g (single j i 1) : ℂ) - Complex.I * (g (single j i Complex.I) : ℂ), fun σ => ?_⟩
  have key (i j : ι) (z : ℂ) :
      (((g (single j i 1) : ℂ) - Complex.I * (g (single j i Complex.I) : ℂ)) * z).re = g (single j i z) := by
    have : single j i z = z.re • single j i (1 : ℂ) + z.im • single j i Complex.I := by
      rw [smul_single, smul_single, ← single_add]
      congr 1
      apply Complex.ext <;> simp
    rw [this, map_add, map_smul, map_smul]
    simp
    ring
  have h : g σ = ∑ i, ∑ j, g (single i j (σ i j)) := by
    conv_lhs => rw [matrix_eq_sum_single σ]
    simp only [map_sum]
  rw [h, Finset.sum_comm, trace, Complex.re_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [diag_apply, Matrix.mul_apply, Complex.re_sum]
  exact Finset.sum_congr rfl fun j _ => key i j _

/-- On Hermitian matrices the matrix of the functional can be taken Hermitian. -/
lemma exists_isHermitian_re_trace_mul_eq (g : Matrix ι ι ℂ →ₗ[ℝ] ℝ) :
    ∃ W : Matrix ι ι ℂ, W.IsHermitian ∧ ∀ σ : Matrix ι ι ℂ, σ.IsHermitian → (W * σ).trace.re = g σ := by
  obtain ⟨B, hB⟩ := exists_re_trace_mul_eq g
  refine ⟨(1 / 2 : ℝ) • (B + Bᴴ), ?_, fun σ hσ => ?_⟩
  · rw [IsHermitian, conjTranspose_smul, conjTranspose_add, conjTranspose_conjTranspose, add_comm Bᴴ]
    simp
  · have h : (Bᴴ * σ).trace.re = (B * σ).trace.re := by
      have h1 : (B * σ)ᴴ.trace.re = (B * σ).trace.re := by rw [trace_conjTranspose]; simp
      rw [← h1, conjTranspose_mul, hσ.eq, trace_mul_comm]
    rw [Matrix.smul_mul, trace_smul, Complex.smul_re, Matrix.add_mul, trace_add, Complex.add_re, h, hB, smul_eq_mul]
    ring

omit [Fintype ι] in
lemma isClosed_isHermitian : IsClosed {M : Matrix ι ι ℂ | M.IsHermitian} :=
  isClosed_eq (Continuous.matrix_conjTranspose continuous_id) continuous_id

lemma continuous_expval_left (ψ : ι → ℂ) : Continuous fun M : Matrix ι ι ℂ => expval M ψ := by
  unfold expval
  exact Complex.continuous_re.comp (continuous_const.dotProduct (Continuous.matrix_mulVec continuous_id continuous_const))

/-- A Hermitian matrix is positive semidefinite if its expectation values are nonnegative. -/
lemma posSemidef_iff_expval {M : Matrix ι ι ℂ} : M.PosSemidef ↔ M.IsHermitian ∧ ∀ ψ, 0 ≤ expval M ψ := by
  refine ⟨fun h => ⟨h.isHermitian, fun ψ => h.re_dotProduct_nonneg ψ⟩, fun h => ?_⟩
  refine PosSemidef.of_dotProduct_mulVec_nonneg h.1 fun ψ => ?_
  rw [Complex.nonneg_iff]
  exact ⟨h.2 ψ, (h.1.im_star_dotProduct_mulVec_self ψ).symm⟩

lemma isClosed_posSemidef : IsClosed {M : Matrix ι ι ℂ | M.PosSemidef} := by
  simp only [posSemidef_iff_expval, Set.ofPred_and, Set.ofPred_forall]
  exact isClosed_isHermitian.inter (isClosed_iInter fun ψ => isClosed_le continuous_const (continuous_expval_left ψ))

/-! ### Strong duality -/

/-- **Strong duality, with `ε`**: at every positive semidefinite `ρ` and for every `ε > 0` there is a Hermitian `W` with
`⟨ψ|W|ψ⟩ ≤ F ψ` for every vector `ψ` and `tr W ρ > R_F(ρ) - ε`. -/
theorem exists_lt_re_trace_mul (hF : IsCost F) (hc : Continuous F) (hρ : ρ.PosSemidef) {ε : ℝ} (hε : 0 < ε) :
    ∃ W : Matrix ι ι ℂ, W.IsHermitian ∧ (∀ ψ, expval W ψ ≤ F ψ) ∧ roof F ρ - ε < (W * ρ).trace.re := by
  -- the closed convex cone above the graph of the roof
  set A : Set (Matrix ι ι ℂ × ℝ) := {p | p.1 ∈ {σ : Matrix ι ι ℂ | σ.PosSemidef} ∧ roof F p.1 ≤ p.2} with hA
  have hAc : Convex ℝ A := (convexOn_roof hF hc).convex_epigraph
  have hAcl : IsClosed A := by
    have h1 : IsClosed {p : Matrix ι ι ℂ × ℝ | p.1 ∈ {σ : Matrix ι ι ℂ | σ.PosSemidef}} :=
      isClosed_posSemidef.preimage continuous_fst
    exact h1.isClosed_le ((continuousOn_roof hF hc).comp continuous_fst.continuousOn fun p hp => hp)
      continuous_snd.continuousOn
  have hnot : (ρ, roof F ρ - ε) ∉ A := fun h => by have : roof F ρ ≤ roof F ρ - ε := h.2; linarith
  have : LocallyConvexSpace ℝ (Matrix ι ι ℂ) := inferInstanceAs (LocallyConvexSpace ℝ (ι → ι → ℂ))
  obtain ⟨f, u, hu, hfA⟩ := geometric_hahn_banach_point_closed hAc hAcl hnot
  have h0 : ((0 : Matrix ι ι ℂ), (0 : ℝ)) ∈ A := ⟨PosSemidef.zero, (roof_zero hF hc).le⟩
  have hu0 : u < 0 := (hfA _ h0).trans_eq (map_zero f)
  -- on a cone the functional is nonnegative
  have hpos : ∀ p ∈ A, 0 ≤ f p := by
    intro p hp
    by_contra! hneg
    have hr : 0 ≤ u / f p := (div_pos_of_neg_of_neg hu0 hneg).le
    have hmem : (u / f p) • p ∈ A := by
      refine ⟨PosSemidef.smul hp.1 hr, ?_⟩
      have h : (u / f p) • p.1 = ((u / f p : ℝ) : ℂ) • p.1 := by ext i j; simp
      rw [Prod.smul_fst, h, roof_smul hF hc hp.1 hr, Prod.smul_snd, smul_eq_mul]
      exact mul_le_mul_of_nonneg_left hp.2 hr
    have := hfA _ hmem
    rw [map_smul, smul_eq_mul, div_mul_cancel₀ _ hneg.ne] at this
    exact lt_irrefl _ this
  set g : Matrix ι ι ℂ →ₗ[ℝ] ℝ := f.toLinearMap ∘ₗ LinearMap.inl ℝ _ _ with hg
  set c : ℝ := f (0, 1) with hc'
  have hf (σ : Matrix ι ι ℂ) (t : ℝ) : f (σ, t) = g σ + t * c := by
    have : (σ, t) = (σ, (0 : ℝ)) + t • ((0 : Matrix ι ι ℂ), (1 : ℝ)) := by simp
    rw [this, map_add, map_smul, smul_eq_mul]; rfl
  have h1 : g ρ + (roof F ρ - ε) * c < 0 := by rw [← hf]; exact hu.trans hu0
  have h2 : 0 ≤ g ρ + roof F ρ * c := by rw [← hf]; exact hpos _ ⟨hρ, le_rfl⟩
  have hcpos : 0 < c := by
    have : 0 < ε * c := by linarith
    exact pos_of_mul_pos_right this hε.le
  obtain ⟨B, hBh, hB⟩ := exists_isHermitian_re_trace_mul_eq (-(c⁻¹ • g))
  refine ⟨B, hBh, fun ψ => ?_, ?_⟩
  · have h3 := hpos (vecMulVec ψ (star ψ), F ψ) ⟨posSemidef_vecMulVec_self_star ψ, (roof_vecMulVec hF hc ψ).le⟩
    have h4 := hB _ (posSemidef_vecMulVec_self_star ψ).isHermitian
    have h5 := re_trace_mul_cov B fun _ : Unit => ψ
    simp only [cov, Finset.univ_unique, Finset.sum_singleton] at h5
    rw [← h5, h4, LinearMap.neg_apply, LinearMap.smul_apply, smul_eq_mul, neg_le, ← div_eq_inv_mul, le_div_iff₀ hcpos]
    rw [hf] at h3
    linarith
  · rw [hB _ hρ.isHermitian, LinearMap.neg_apply, LinearMap.smul_apply, smul_eq_mul, lt_neg, ← div_eq_inv_mul,
      div_lt_iff₀ hcpos]
    linarith

/-- **Strong duality**: at every positive semidefinite `ρ` the roof is the least upper bound of the numbers `tr W ρ`, over the
Hermitian matrices `W` with `⟨ψ|W|ψ⟩ ≤ F ψ` for every vector `ψ`. -/
theorem isLUB_roof (hF : IsCost F) (hc : Continuous F) (hρ : ρ.PosSemidef) :
    IsLUB {t : ℝ | ∃ W : Matrix ι ι ℂ, W.IsHermitian ∧ (∀ ψ, expval W ψ ≤ F ψ) ∧ (W * ρ).trace.re = t} (roof F ρ) := by
  refine ⟨?_, fun b hb => le_of_forall_pos_le_add fun ε hε => ?_⟩
  · rintro _ ⟨W, -, hW, rfl⟩
    exact re_trace_mul_le_roof hρ hW
  · obtain ⟨W, h1, h2, h3⟩ := exists_lt_re_trace_mul hF hc hρ hε
    have := hb ⟨W, h1, h2, rfl⟩
    linarith

/-- **Strong duality as a formula**: `R_F(ρ) = sup {tr W ρ}`, over the Hermitian matrices `W` with `⟨ψ|W|ψ⟩ ≤ F ψ` for every
vector `ψ`. -/
theorem roof_eq_sSup (hF : IsCost F) (hc : Continuous F) (hρ : ρ.PosSemidef) :
    roof F ρ = sSup {t : ℝ | ∃ W : Matrix ι ι ℂ, W.IsHermitian ∧ (∀ ψ, expval W ψ ≤ F ψ) ∧ (W * ρ).trace.re = t} := by
  obtain ⟨W, h1, h2, -⟩ := exists_lt_re_trace_mul hF hc hρ one_pos
  exact ((isLUB_roof hF hc hρ).csSup_eq ⟨_, W, h1, h2, rfl⟩).symm

/-! ### Attainment at positive definite matrices -/

/-- The entries of a positive semidefinite matrix are at most its trace. -/
lemma norm_apply_le_re_trace {P : Matrix ι ι ℂ} (hP : P.PosSemidef) (i j : ι) : ‖P i j‖ ≤ P.trace.re := by
  obtain ⟨φ, rfl⟩ := exists_cov_eq hP
  rw [cov_apply, re_trace_cov]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun k _ => ?_)
  have h (i) : ‖φ k i‖ ^ 2 ≤ normSq (φ k) :=
    Finset.single_le_sum (f := fun i => ‖φ k i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
  rw [norm_mul, norm_star]
  nlinarith [h i, h j, sq_nonneg (‖φ k i‖ - ‖φ k j‖)]

/-- For a positive definite `ρ` the squared length is at most a multiple of `⟨φ|ρ|φ⟩`. -/
lemma exists_normSq_le_expval (hρ : ρ.PosDef) : ∃ C, 0 ≤ C ∧ ∀ φ, normSq φ ≤ C * expval ρ φ := by
  classical
  obtain ⟨ψ, hψ⟩ := exists_cov_eq hρ.posSemidef
  rw [cov_eq_mul] at hψ
  set K : Matrix ι ι ℂ := (Matrix.of ψ)ᵀ
  have hinv : (ρ⁻¹ * K) * Kᴴ = 1 := by
    rw [Matrix.mul_assoc, hψ, Matrix.nonsing_inv_mul _ ((isUnit_iff_isUnit_det _).mp hρ.isUnit)]
  obtain ⟨C, hC, h⟩ := (isCost_normSq.comp_mulVec (ρ⁻¹ * K)).exists_bound
    (continuous_normSq.comp (continuous_mulVec_const _))
  refine ⟨C, hC, fun φ => ?_⟩
  have h1 := (le_abs_self _).trans (h (Kᴴ *ᵥ φ))
  rw [mulVec_mulVec, hinv, one_mulVec] at h1
  have h2 : expval ρ φ = normSq (Kᴴ *ᵥ φ) := by
    have h3 : (star (Kᴴ *ᵥ φ) ⬝ᵥ (Kᴴ *ᵥ φ)).re = normSq (Kᴴ *ᵥ φ) := by
      simp [normSq, dotProduct, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
    rw [← h3, expval, ← hψ, ← mulVec_mulVec, dotProduct_mulVec, star_mulVec, conjTranspose_conjTranspose]
  rwa [h2]

/-- For a positive definite `ρ`, the trace of a positive semidefinite `P` is at most a multiple of `tr P ρ`. -/
lemma exists_re_trace_le (hρ : ρ.PosDef) :
    ∃ C, 0 ≤ C ∧ ∀ P : Matrix ι ι ℂ, P.PosSemidef → P.trace.re ≤ C * (P * ρ).trace.re := by
  obtain ⟨C, hC, h⟩ := exists_normSq_le_expval hρ
  refine ⟨C, hC, fun P hP => ?_⟩
  obtain ⟨φ, rfl⟩ := exists_cov_eq hP
  rw [trace_mul_comm, re_trace_mul_cov, re_trace_cov, Finset.mul_sum]
  exact Finset.sum_le_sum fun k _ => h _

/-- For a positive definite `ρ`, the Hermitian matrices `W` below the cost with `tr W ρ ≥ b` form a compact set. -/
lemma isCompact_below (hF : IsCost F) (hc : Continuous F) (hρ : ρ.PosDef) (b : ℝ) :
    IsCompact {W : Matrix ι ι ℂ | W.IsHermitian ∧ (∀ ψ, expval W ψ ≤ F ψ) ∧ b ≤ (W * ρ).trace.re} := by
  classical
  obtain ⟨C, hC, hCF⟩ := hF.exists_bound hc
  obtain ⟨D, hD, hDρ⟩ := exists_re_trace_le hρ
  set M : ℝ := C + D * (C * ρ.trace.re - b)
  have hbox : IsCompact (Set.univ.pi fun _ : ι => Set.univ.pi fun _ : ι => Metric.closedBall (0 : ℂ) M) :=
    isCompact_univ_pi fun _ => isCompact_univ_pi fun _ => isCompact_closedBall _ _
  refine IsCompact.of_isClosed_subset (X := Matrix ι ι ℂ) hbox ?_ ?_
  · simp only [Set.ofPred_and, Set.ofPred_forall]
    refine isClosed_isHermitian.inter ((isClosed_iInter fun ψ =>
      isClosed_le (continuous_expval_left ψ) continuous_const).inter (isClosed_le continuous_const ?_))
    exact Complex.continuous_re.comp (continuous_id.matrix_mul continuous_const).matrix_trace
  · rintro W ⟨hWh, hW, hb⟩
    have hexp (φ : ι → ℂ) : expval ((C : ℂ) • (1 : Matrix ι ι ℂ) - W) φ = C * normSq φ - expval W φ := by
      have h3 : (star φ ⬝ᵥ φ).re = normSq φ := by
        simp [normSq, dotProduct, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
      rw [expval, sub_mulVec, dotProduct_sub, smul_mulVec, one_mulVec, dotProduct_smul, Complex.sub_re, smul_eq_mul,
        Complex.re_ofReal_mul, h3, expval]
    have hP : ((C : ℂ) • (1 : Matrix ι ι ℂ) - W).PosSemidef := by
      refine posSemidef_iff_expval.mpr ⟨?_, fun φ => ?_⟩
      · refine IsHermitian.sub ?_ hWh
        rw [IsHermitian, conjTranspose_smul, conjTranspose_one]; simp
      · rw [hexp, sub_nonneg]
        exact (hW φ).trans ((le_abs_self _).trans (hCF φ))
    have h1 := hDρ _ hP
    have h0 : (((C : ℂ) • (1 : Matrix ι ι ℂ) - W) * ρ).trace.re = C * ρ.trace.re - (W * ρ).trace.re := by
      rw [Matrix.sub_mul, trace_sub, Matrix.smul_mul, Matrix.one_mul, trace_smul, Complex.sub_re, smul_eq_mul,
        Complex.re_ofReal_mul]
    rw [h0] at h1
    intro i _ j _
    rw [mem_closedBall_zero_iff]
    have h2 := norm_apply_le_re_trace hP i j
    have h3 : ‖((C : ℂ) • (1 : Matrix ι ι ℂ)) i j‖ ≤ C := by
      rcases eq_or_ne i j with rfl | hij
      · simp [abs_of_nonneg hC]
      · simp [hij, hC]
    have h4 : W i j = ((C : ℂ) • (1 : Matrix ι ι ℂ)) i j - ((C : ℂ) • (1 : Matrix ι ι ℂ) - W) i j := by
      rw [Matrix.sub_apply]; ring
    have h5 := mul_le_mul_of_nonneg_left (sub_le_sub_left hb (C * ρ.trace.re)) hD
    rw [h4]
    exact (norm_sub_le _ _).trans (add_le_add h3 (h2.trans (h1.trans h5)))

/-- **An optimal `W` exists at every positive definite `ρ`**: there is a Hermitian `W` with `⟨ψ|W|ψ⟩ ≤ F ψ` for every vector `ψ`
and `tr W ρ = R_F(ρ)`. At a singular `ρ` the supremum of `isLUB_roof` need not be reached: the optimal `W` can run off to
infinity in the directions outside the range of `ρ`. -/
theorem exists_re_trace_mul_eq_roof (hF : IsCost F) (hc : Continuous F) (hρ : ρ.PosDef) :
    ∃ W : Matrix ι ι ℂ, W.IsHermitian ∧ (∀ ψ, expval W ψ ≤ F ψ) ∧ (W * ρ).trace.re = roof F ρ := by
  obtain ⟨W₁, h1, h2, h3⟩ := exists_lt_re_trace_mul hF hc hρ.posSemidef one_pos
  obtain ⟨W, ⟨hWh, hW, hW1⟩, hmax⟩ := (isCompact_below hF hc hρ (roof F ρ - 1)).exists_isMaxOn ⟨W₁, h1, h2, h3.le⟩
    (f := fun W => (W * ρ).trace.re)
    (Complex.continuous_re.comp (continuous_id.matrix_mul continuous_const).matrix_trace).continuousOn
  refine ⟨W, hWh, hW, le_antisymm (re_trace_mul_le_roof hρ.posSemidef hW) ?_⟩
  refine (isLUB_roof hF hc hρ.posSemidef).2 ?_
  rintro _ ⟨V, hVh, hV, rfl⟩
  rcases le_total (roof F ρ - 1) (V * ρ).trace.re with h | h
  · exact hmax ⟨hVh, hV, h⟩
  · exact h.trans hW1

/-! ### Complementary slackness -/

/-- **Complementary slackness**: let `W` be below the cost and optimal at `ρ`, that is `tr W ρ = R_F(ρ)`. A preparation of `ρ` is
optimal if and only if each of its members satisfies `⟨ψ|W|ψ⟩ = F ψ`. -/
theorem sum_eq_roof_iff (hW : ∀ ψ, expval W ψ ≤ F ψ) (hopt : (W * ρ).trace.re = roof F ρ) {ψ : κ → ι → ℂ}
    (hψ : cov ψ = ρ) : ∑ k, F (ψ k) = roof F ρ ↔ ∀ k, expval W (ψ k) = F (ψ k) := by
  rw [← hopt, ← hψ, re_trace_mul_cov, eq_comm, Finset.sum_eq_sum_iff_of_le fun k _ => hW (ψ k)]
  simp

/-- **A certificate of optimality**: if `W` is below the cost and `⟨ψ|W|ψ⟩ = F ψ` for each member of a preparation of `ρ`, then the
preparation is optimal and so is `W`. -/
theorem roof_eq_of_expval_eq (hF : IsCost F) (hc : Continuous F) (hW : ∀ ψ, expval W ψ ≤ F ψ) {ψ : κ → ι → ℂ}
    (hψ : cov ψ = ρ) (h : ∀ k, expval W (ψ k) = F (ψ k)) :
    roof F ρ = ∑ k, F (ψ k) ∧ (W * ρ).trace.re = roof F ρ := by
  have h1 : (W * ρ).trace.re = ∑ k, F (ψ k) := by
    rw [← hψ, re_trace_mul_cov]; exact Finset.sum_congr rfl fun k _ => h k
  have h2 := roof_le hF hc hψ
  have h3 := re_trace_mul_le_roof (hψ ▸ cov_posSemidef ψ : ρ.PosSemidef) hW
  exact ⟨by linarith, by linarith⟩

end ConvexRoofs
