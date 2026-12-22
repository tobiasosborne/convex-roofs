import ConvexRoofs.Urns.Symmetric
import ConvexRoofs.Urns.SqCost

/-!
# Two urns: drawing pairs of particles with and without replacement
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] {N : ℕ}

/-- Draw two particles with replacement (the same particle may come twice) and measure `A k` on both: the mean product, summed over `k`,
is `∑ k, ⟨Ā_k²⟩`. -/
noncomputable def withReplacement (A : κ → Matrix ι ι ℂ) (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) : ℝ :=
  ∑ k, mean G (avg N (A k) * avg N (A k))

/-- Draw two different particles and measure `A k` on both: the mean product, summed over `k`. This is the two-particle energy
of the interaction `∑ k, A k ⊗ A k`. -/
noncomputable def withoutReplacement (A : κ → Matrix ι ι ℂ) (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) : ℝ :=
  (N * (N - 1) : ℝ)⁻¹ * ∑ i, ∑ j ∈ Finset.univ.erase i, ∑ k, mean G (site (A k) i * site (A k) j)

/-- The least two-particle energy of `N` bosons of density `ρ`, drawn without replacement. -/
noncomputable def bosonLevel (N : ℕ) (A : κ → Matrix ι ι ℂ) (ρ : Matrix ι ι ℂ) : ℝ :=
  sInf {e | ∃ G : Matrix (Fin N → ι) (Fin N → ι) ℂ, IsBose G ∧ density G = ρ ∧ withoutReplacement A G = e}

section mean

variable {η : Type*} [Fintype η]

omit [Fintype κ] in
lemma mean_sum {s : Finset κ} (G : Matrix η η ℂ) (X : κ → Matrix η η ℂ) :
    mean G (∑ k ∈ s, X k) = ∑ k ∈ s, mean G (X k) := by
  simp [mean, Matrix.mul_sum, Matrix.trace_sum]

lemma mean_smul_real (G : Matrix η η ℂ) (c : ℝ) (X : Matrix η η ℂ) : mean G ((c : ℂ) • X) = c * mean G X := by
  simp [mean, Matrix.trace_smul]

/-- A square has a nonnegative mean. -/
lemma mean_mul_self_nonneg {G X : Matrix η η ℂ} (hG : G.PosSemidef) (hX : X.IsHermitian) : 0 ≤ mean G (X * X) := by
  have h := (hG.mul_mul_conjTranspose_same X).trace_nonneg
  rw [hX.eq, mul_assoc, trace_mul_comm, mul_assoc] at h
  exact (Complex.le_def.mp h).1

end mean

/-- The two ways of drawing differ when the same particle is drawn twice, which happens with probability `1/N`:
`with = (1/N) tr (ρ ∑ A_k²) + (1 - 1/N) without`. -/
theorem withReplacement_eq (hN : 2 ≤ N) (A : κ → Matrix ι ι ℂ) (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) :
    withReplacement A G =
      (N : ℝ)⁻¹ * mean (density G) (∑ k, A k * A k) + (1 - (N : ℝ)⁻¹) * withoutReplacement A G := by
  have h0 : (N : ℝ) ≠ 0 := by positivity
  have h1 : (N : ℝ) - 1 ≠ 0 := by
    have : (2 : ℝ) ≤ N := by exact_mod_cast hN
    linarith
  have hsq (k : κ) : mean G (avg N (A k) * avg N (A k)) =
      ((N : ℝ)⁻¹ * (N : ℝ)⁻¹) * ∑ i, ∑ j, mean G (site (A k) i * site (A k) j) := by
    rw [avg, Matrix.smul_mul, Matrix.mul_smul, smul_smul, Matrix.sum_mul]
    simp only [Matrix.mul_sum]
    rw [show ((N : ℂ)⁻¹ * (N : ℂ)⁻¹) = (((N : ℝ)⁻¹ * (N : ℝ)⁻¹ : ℝ) : ℂ) by push_cast; rfl, mean_smul_real, mean_sum]
    simp only [mean_sum]
  have hdiag (k : κ) : ∑ i, mean G (site (A k) i * site (A k) i) = N * mean (density G) (A k * A k) := by
    rw [mean_density, avg, show (N : ℂ)⁻¹ = (((N : ℝ)⁻¹ : ℝ) : ℂ) by push_cast; rfl, mean_smul_real, mean_sum,
      mul_inv_cancel_left₀ h0]
    simp only [site_mul_site_same]
  have hsplit (k : κ) : ∑ i, ∑ j, mean G (site (A k) i * site (A k) j) = N * mean (density G) (A k * A k) +
      ∑ i, ∑ j ∈ Finset.univ.erase i, mean G (site (A k) i * site (A k) j) := by
    rw [← hdiag, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => (Finset.add_sum_erase _ _ (Finset.mem_univ i)).symm
  have hcomm : ∑ k, ∑ i, ∑ j ∈ Finset.univ.erase i, mean G (site (A k) i * site (A k) j) =
      ∑ i : Fin N, ∑ j ∈ Finset.univ.erase i, ∑ k, mean G (site (A k) i * site (A k) j) := by
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_comm
  simp only [withReplacement, withoutReplacement, hsq, hsplit, mean_sum, ← Finset.mul_sum, Finset.sum_add_distrib, hcomm]
  field_simp

/-! ### Mixtures of condensates -/

section condensates

/-- The unit vector in the direction of `ψ` (`0` if `ψ = 0`). -/
noncomputable def unitize (ψ : ι → ℂ) : ι → ℂ := (((√(normSq ψ))⁻¹ : ℝ) : ℂ) • ψ

omit [DecidableEq ι] in
lemma sqrt_smul_unitize (ψ : ι → ℂ) : ((√(normSq ψ) : ℝ) : ℂ) • unitize ψ = ψ := by
  rcases eq_or_ne ψ 0 with rfl | h
  · simp [unitize]
  · have : √(normSq ψ) ≠ 0 := by
      rw [Real.sqrt_ne_zero (normSq_nonneg ψ)]
      exact fun h' => h (normSq_eq_zero.mp h')
    rw [unitize, smul_smul, ← Complex.ofReal_mul, mul_inv_cancel₀ this, Complex.ofReal_one, one_smul]

omit [DecidableEq ι] in
/-- A cost of `ψ` is the squared length times the cost of the unit vector. -/
lemma IsCost.eq_normSq_mul {F : (ι → ℂ) → ℝ} (hF : IsCost F) (ψ : ι → ℂ) : F ψ = normSq ψ * F (unitize ψ) := by
  conv_lhs => rw [← sqrt_smul_unitize ψ, hF]
  rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (normSq_nonneg ψ)]

omit [DecidableEq ι] in
lemma normSq_unitize {ψ : ι → ℂ} (h : ψ ≠ 0) : normSq (unitize ψ) = 1 := by
  have h1 := isCost_normSq.eq_normSq_mul ψ
  have h2 : normSq ψ ≠ 0 := fun h' => h (normSq_eq_zero.mp h')
  exact mul_left_cancel₀ h2 (by rw [← h1, mul_one])

/-- The mixture of condensates that belongs to a preparation `ψ`: with weight `‖ψ k‖²` all `N` particles are in the state `ψ k`. -/
noncomputable def condensateMix {η : Type*} [Fintype η] (N : ℕ) (ψ : η → ι → ℂ) : Matrix (Fin N → ι) (Fin N → ι) ℂ :=
  cov fun k => ((√(normSq (ψ k)) : ℝ) : ℂ) • condensate N (unitize (ψ k))

variable {η : Type*} [Fintype η]

omit [DecidableEq ι] in
lemma isBose_condensateMix {ψ : η → ι → ℂ} (h : (cov ψ).trace = 1) : IsBose (condensateMix N ψ) where
  posSemidef := cov_posSemidef _
  trace_eq_one := by
    have h1 : (condensateMix N ψ).trace.re = 1 := by
      rw [condensateMix, re_trace_cov, ← Complex.one_re, ← h, re_trace_cov]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [isCost_normSq, normSq_condensate, Complex.norm_real, Real.norm_eq_abs, sq_abs,
        Real.sq_sqrt (normSq_nonneg _)]
      rcases eq_or_ne (ψ k) 0 with h0 | h0
      · simp [h0, normSq_eq_zero.mpr]
      · rw [normSq_unitize h0, one_pow, mul_one]
    have h2 : (condensateMix N ψ).trace.im = 0 :=
      (Complex.le_def.mp (cov_posSemidef _).trace_nonneg).2.symm
    exact Complex.ext h1 h2
  symm y σ x := by
    simp only [condensateMix, cov_apply, Pi.smul_apply]
    exact Finset.sum_congr rfl fun k _ => by rw [isSymm_condensate _ σ x]

omit [DecidableEq ι] in
lemma dotProduct_self_eq_one {u : ι → ℂ} (hu : normSq u = 1) : star u ⬝ᵥ u = 1 := by
  rw [← Complex.ofReal_one, ← hu]
  simp [normSq, dotProduct, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]

/-- In a condensate two different particles are independent. -/
lemma condensate_pair {u : ι → ℂ} (hu : normSq u = 1) (A B : Matrix ι ι ℂ) {i j : Fin N} (h : i ≠ j) :
    star (condensate N u) ⬝ᵥ ((site A i * site B j) *ᵥ condensate N u) =
      (star u ⬝ᵥ (A *ᵥ u)) * (star u ⬝ᵥ (B *ᵥ u)) := by
  rw [site_mul_site_of_ne A B h, condensate, tensor_mulVec_prodVec, star_prodVec_dotProduct,
    Finset.prod_eq_mul i j h]
  · simp [h]
  · rintro k - ⟨hi, hj⟩
    simp [hi, hj, dotProduct_self_eq_one hu]
  · simp
  · simp

omit [DecidableEq ι] in
/-- The mean of `X` in the mixture of condensates, member by member. -/
lemma trace_condensateMix_mul (ψ : η → ι → ℂ) (X : Matrix (Fin N → ι) (Fin N → ι) ℂ) :
    (condensateMix N ψ * X).trace =
      ∑ k, (normSq (ψ k) : ℂ) * (star (condensate N (unitize (ψ k))) ⬝ᵥ (X *ᵥ condensate N (unitize (ψ k)))) := by
  rw [trace_mul_comm, condensateMix, trace_mul_cov]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [mulVec_smul, star_smul, smul_dotProduct, dotProduct_smul, smul_smul, smul_eq_mul, Complex.star_def,
    Complex.conj_ofReal, ← Complex.ofReal_mul, Real.mul_self_sqrt (normSq_nonneg _)]

/-- In a condensate the average of `A` has the mean `⟨u|A|u⟩`. -/
lemma condensate_avg (hN : N ≠ 0) (A : Matrix ι ι ℂ) {u : ι → ℂ} (hu : normSq u = 1) :
    star (condensate N u) ⬝ᵥ (avg N A *ᵥ condensate N u) = star u ⬝ᵥ (A *ᵥ u) := by
  have hN' : (N : ℂ) ≠ 0 := by exact_mod_cast hN
  have h (i : Fin N) : star (condensate N u) ⬝ᵥ (site A i *ᵥ condensate N u) = star u ⬝ᵥ (A *ᵥ u) := by
    rw [site_mulVec_condensate, condensate, star_prodVec_dotProduct, ← Finset.mul_prod_erase _ _ (Finset.mem_univ i),
      Finset.prod_eq_one fun j hj => by simp [Finset.ne_of_mem_erase hj, dotProduct_self_eq_one hu]]
    simp
  rw [avg, smul_mulVec, sum_mulVec, dotProduct_smul, dotProduct_sum]
  simp [h, hN']

/-- The density of the mixture of condensates is the prepared matrix. -/
theorem density_condensateMix (hN : N ≠ 0) (ψ : η → ι → ℂ) : density (condensateMix N ψ) = cov ψ := by
  rw [Matrix.ext_iff_trace_mul_right]
  intro A
  rw [trace_density_mul, trace_condensateMix_mul, trace_mul_comm, trace_mul_cov]
  refine Finset.sum_congr rfl fun k _ => ?_
  rcases eq_or_ne (ψ k) 0 with h0 | h0
  · simp [h0, normSq_eq_zero.mpr]
  · rw [condensate_avg hN A (normSq_unitize h0)]
    conv_rhs => rw [← sqrt_smul_unitize (ψ k)]
    rw [mulVec_smul, star_smul, smul_dotProduct, dotProduct_smul, smul_smul, smul_eq_mul, Complex.star_def,
      Complex.conj_ofReal, ← Complex.ofReal_mul, Real.mul_self_sqrt (normSq_nonneg _)]

omit [DecidableEq ι] in
/-- The expectation value of a Hermitian matrix is a real number. -/
lemma dotProduct_mulVec_eq_expval {A : Matrix ι ι ℂ} (hA : A.IsHermitian) (u : ι → ℂ) :
    star u ⬝ᵥ (A *ᵥ u) = (expval A u : ℂ) := by
  refine Complex.ext rfl ?_
  have h := hA.im_star_dotProduct_mulVec_self u
  simpa using h

/-- Without replacement a mixture of condensates has exactly the cost of the preparation. -/
theorem withoutReplacement_condensateMix (hN : 2 ≤ N) {A : κ → Matrix ι ι ℂ} (hA : ∀ k, (A k).IsHermitian)
    (ψ : η → ι → ℂ) : withoutReplacement A (condensateMix N ψ) = ∑ k, sqCost A (ψ k) := by
  have h2 : (2 : ℝ) ≤ N := by exact_mod_cast hN
  have h (i j : Fin N) (hij : i ≠ j) :
      ∑ l, mean (condensateMix N ψ) (site (A l) i * site (A l) j) = ∑ k, sqCost A (ψ k) := by
    simp only [mean, trace_condensateMix_mul, Complex.re_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [(isCost_sqCost A).eq_normSq_mul (ψ k)]
    rcases eq_or_ne (ψ k) 0 with h0 | h0
    · simp [h0, normSq_eq_zero.mpr]
    · rw [sqCost_of_normSq_eq_one A (normSq_unitize h0), Finset.mul_sum]
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [condensate_pair (normSq_unitize h0) _ _ hij, dotProduct_mulVec_eq_expval (hA l), ← Complex.ofReal_mul,
        ← Complex.ofReal_mul, Complex.ofReal_re, sq]
  rw [withoutReplacement, Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j hj =>
    h i j (Finset.ne_of_mem_erase hj).symm]
  simp only [Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul]
  rw [Nat.cast_sub (by omega), Nat.cast_one]
  have h3 : (N : ℝ) - 1 ≠ 0 := by linarith
  field_simp

end condensates

/-! ### The least energy without replacement -/

section level

variable {A : κ → Matrix ι ι ℂ} {ρ : Matrix ι ι ℂ}

/-- With replacement the mean is a sum of squares, so it is not negative. -/
lemma withReplacement_nonneg (hA : ∀ k, (A k).IsHermitian) {G : Matrix (Fin N → ι) (Fin N → ι) ℂ}
    (hG : G.PosSemidef) : 0 ≤ withReplacement A G :=
  Finset.sum_nonneg fun k _ => mean_mul_self_nonneg hG (avg_isHermitian (hA k))

/-- A lower bound `c` for drawing with replacement gives one for drawing without. -/
lemma le_withoutReplacement (hN : 2 ≤ N) {G : Matrix (Fin N → ι) (Fin N → ι) ℂ} (hG : density G = ρ) {c : ℝ}
    (h : c ≤ withReplacement A G) :
    c - (mean ρ (∑ k, A k * A k) - c) / (N - 1) ≤ withoutReplacement A G := by
  have h2 : (2 : ℝ) ≤ N := by exact_mod_cast hN
  have h3 : (0 : ℝ) < N - 1 := by linarith
  rw [withReplacement_eq hN, hG] at h
  rw [sub_le_iff_le_add, ← sub_le_iff_le_add', le_div_iff₀ h3]
  have h4 : (N : ℝ) * c ≤ mean ρ (∑ k, A k * A k) + (N - 1) * withoutReplacement A G := by
    calc (N : ℝ) * c ≤ N * ((N : ℝ)⁻¹ * mean ρ (∑ k, A k * A k) + (1 - (N : ℝ)⁻¹) * withoutReplacement A G) := by gcongr
      _ = _ := by field_simp
  linarith

/-- The energies without replacement are bounded below, so that `bosonLevel` is a true infimum. -/
lemma bddBelow_withoutReplacement (hN : 2 ≤ N) (hA : ∀ k, (A k).IsHermitian) (ρ : Matrix ι ι ℂ) :
    BddBelow {e | ∃ G : Matrix (Fin N → ι) (Fin N → ι) ℂ, IsBose G ∧ density G = ρ ∧ withoutReplacement A G = e} := by
  refine ⟨0 - (mean ρ (∑ k, A k * A k) - 0) / (N - 1), ?_⟩
  rintro _ ⟨G, hG, hρ, rfl⟩
  exact le_withoutReplacement hN hρ (withReplacement_nonneg hA hG.posSemidef)

/-- **Without replacement the best bosons are at or below the roof.** For the cost `f(u) = ∑ k, ⟨u|A k|u⟩²` and every state `ρ`,
the least two-particle energy of `N ≥ 2` bosons of density `ρ` is at most the convex roof of `f` at `ρ`. Mixtures of condensates
reach the cost of every preparation. Node `ln-urns`. -/
theorem bosonLevel_le_roof (hN : 2 ≤ N) (hA : ∀ k, (A k).IsHermitian) (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    bosonLevel N A ρ ≤ roof (sqCost A) ρ := by
  refine le_roof hρ fun n ψ hψ => ?_
  refine csInf_le (bddBelow_withoutReplacement hN hA ρ)
    ⟨condensateMix N ψ, isBose_condensateMix (hψ ▸ h1), ?_, withoutReplacement_condensateMix hN hA ψ⟩
  rw [density_condensateMix (by omega), hψ]

/-- **The gap.** Suppose that with replacement no state of `N` bosons of density `ρ` gets below the number `c`. Then without replacement
none gets below `c - (tr (ρ ∑ A_k²) - c)/(N-1)`. -/
theorem le_bosonLevel (hN : 2 ≤ N) (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) {c : ℝ}
    (h : ∀ G : Matrix (Fin N → ι) (Fin N → ι) ℂ, IsBose G → density G = ρ → c ≤ withReplacement A G) :
    c - (mean ρ (∑ k, A k * A k) - c) / (N - 1) ≤ bosonLevel N A ρ := by
  obtain ⟨ψ, hψ⟩ := exists_cov_eq hρ
  refine le_csInf ⟨_, condensateMix N ψ, isBose_condensateMix (hψ ▸ h1), ?_, rfl⟩ ?_
  · rw [density_condensateMix (by omega), hψ]
  · rintro _ ⟨G, hG, hd, rfl⟩
    exact le_withoutReplacement hN hd (h G hG hd)

end level

end ConvexRoofs
