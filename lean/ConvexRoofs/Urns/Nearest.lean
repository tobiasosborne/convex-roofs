import ConvexRoofs.Urns.Symmetric

/-!
# The condensate nearest to a vector of `N` bosons

The overlap of the condensate `u ⊗ ... ⊗ u` with a vector `Ψ` of `N` particles is `⟨u^N|Ψ⟩ = star (condensate N u) ⬝ᵥ Ψ`.

* `IsSymm.eq_zero_of_condensate`: a symmetric vector without overlap with any condensate is zero, so the condensates span the
  symmetric vectors.
* `IsSymm.exists_nearest`: every symmetric `Ψ ≠ 0` has a nearest condensate, one whose overlap with `Ψ` has the largest modulus.
* `nearest_avg`: seen from its nearest condensate, `Ψ` gives to every average `B̄` the value `⟨u|B|u⟩`:
  `⟨u^N|B̄ Ψ⟩ = ⟨u|B|u⟩ ⟨u^N|Ψ⟩`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι : Type*} {N : ℕ}

/-! ### Condensates span the symmetric vectors -/

section span

/-- Two configurations in which every label occurs equally often differ by a permutation of the particles. -/
lemma exists_perm_of_sum_single_eq {x y : Fin N → ι}
    (h : ∑ i, Finsupp.single (x i) 1 = ∑ i, Finsupp.single (y i) 1) : ∃ σ : Equiv.Perm (Fin N), x = y ∘ σ := by
  classical
  have h1 (a : ι) : Fintype.card {i // x i = a} = Fintype.card {i // y i = a} := by
    have := DFunLike.congr_fun h a
    simpa [Finsupp.finsetSum_apply, Finsupp.single_apply, Fintype.card_subtype] using this
  exact ⟨Equiv.ofFiberEquiv fun a => Fintype.equivOfCardEq (h1 a),
    funext fun i => (Equiv.ofFiberEquiv_map _ i).symm⟩

variable [Fintype ι]

/-- **Condensates span.** A vector of `N` bosons that is orthogonal to `u ⊗ ... ⊗ u` for every one-particle vector `u` is zero.
The overlap is a polynomial in the conjugate entries of `u`; its coefficients are the amplitudes of `Ψ`, each times the number of
configurations that differ from the given one by a permutation. Node `ln-urns`. -/
theorem IsSymm.eq_zero_of_condensate {Ψ : (Fin N → ι) → ℂ} (h : IsSymm Ψ)
    (h0 : ∀ u : ι → ℂ, star (condensate N u) ⬝ᵥ Ψ = 0) : Ψ = 0 := by
  classical
  let P : MvPolynomial ι ℂ := ∑ x : Fin N → ι, MvPolynomial.monomial (∑ i, Finsupp.single (x i) 1) (Ψ x)
  have hP : P = 0 := by
    refine MvPolynomial.funext fun w => ?_
    rw [map_zero, ← h0 (star w)]
    simp only [P, map_sum, MvPolynomial.eval_monomial, dotProduct, Pi.star_apply, condensate_apply, star_prod, star_star]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [mul_comm, ← Finsupp.prod_finsetSum_index (by simp) (by simp [pow_add])]
    simp
  funext x
  have h1 : P.coeff (∑ i, Finsupp.single (x i) 1) = 0 := by rw [hP]; simp
  simp only [P, MvPolynomial.coeff_sum, MvPolynomial.coeff_monomial] at h1
  have h2 (y : Fin N → ι) : (if ∑ i, Finsupp.single (y i) 1 = ∑ i, Finsupp.single (x i) 1 then Ψ y else 0) =
      if ∑ i, Finsupp.single (y i) 1 = ∑ i, Finsupp.single (x i) 1 then Ψ x else 0 := by
    split_ifs with hy
    · obtain ⟨σ, rfl⟩ := exists_perm_of_sum_single_eq hy
      exact h σ x
    · rfl
  rw [Finset.sum_congr rfl fun y _ => h2 y, ← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_eq_zero] at h1
  refine h1.resolve_left ?_
  rw [Nat.cast_eq_zero, Finset.card_eq_zero, ← Ne, ← Finset.nonempty_iff_ne_empty]
  exact ⟨x, by simp⟩

end span

/-! ### The nearest condensate -/

section nearest

variable [Fintype ι]

lemma isCompact_normSq_eq_one {κ : Type*} [Fintype κ] : IsCompact {ψ : κ → ℂ | normSq ψ = 1} := by
  refine Metric.isCompact_of_isClosed_isBounded (isClosed_eq continuous_normSq continuous_const) ?_
  refine (Metric.isBounded_closedBall (x := (0 : κ → ℂ)) (r := 1)).subset fun ψ hψ => ?_
  rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
  intro i
  have : ‖ψ i‖ ^ 2 ≤ normSq ψ :=
    Finset.single_le_sum (f := fun i => ‖ψ i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
  rw [Set.mem_ofPred_eq] at hψ
  rw [hψ] at this
  exact (sq_le_one_iff₀ (norm_nonneg _)).mp this

/-- Every vector is a positive multiple of a unit vector, with factor its length, unless it is zero. -/
lemma exists_eq_smul_unit {κ : Type*} [Fintype κ] {ψ : κ → ℂ} (h : ψ ≠ 0) :
    ∃ φ : κ → ℂ, normSq φ = 1 ∧ ψ = ((√(normSq ψ) : ℝ) : ℂ) • φ := by
  have hpos : 0 < normSq ψ := (normSq_nonneg ψ).lt_of_ne fun h' => h (normSq_eq_zero.mp h'.symm)
  have hs : ((√(normSq ψ) : ℝ) : ℂ) ≠ 0 := by exact_mod_cast (Real.sqrt_pos.mpr hpos).ne'
  refine ⟨((√(normSq ψ) : ℝ) : ℂ)⁻¹ • ψ, ?_, by rw [smul_smul, mul_inv_cancel₀ hs, one_smul]⟩
  rw [isCost_normSq, norm_inv, Complex.norm_real, Real.norm_eq_abs, inv_pow, sq_abs, Real.sq_sqrt hpos.le,
    inv_mul_cancel₀ hpos.ne']

omit [Fintype ι] in
lemma condensate_smul (z : ℂ) (u : ι → ℂ) : condensate N (z • u) = z ^ N • condensate N u := by
  ext x; simp [condensate_apply, Finset.prod_mul_distrib]

lemma continuous_condensate_dotProduct (Ψ : (Fin N → ι) → ℂ) :
    Continuous fun u : ι → ℂ => star (condensate N u) ⬝ᵥ Ψ := by
  simp only [dotProduct, Pi.star_apply, condensate_apply]
  fun_prop

/-- A bound on the overlap with the condensates of unit vectors extends to all vectors by homogeneity. -/
lemma norm_condensate_dotProduct_sq_le (hN : N ≠ 0) {Ψ : (Fin N → ι) → ℂ} {c : ℝ}
    (h : ∀ v : ι → ℂ, normSq v = 1 → ‖star (condensate N v) ⬝ᵥ Ψ‖ ≤ c) (v : ι → ℂ) :
    ‖star (condensate N v) ⬝ᵥ Ψ‖ ^ 2 ≤ c ^ 2 * normSq v ^ N := by
  rcases eq_or_ne v 0 with rfl | hv
  · have : condensate N (0 : ι → ℂ) = 0 := by ext x; simp [condensate_apply, hN]
    rw [this, normSq_eq_zero.mpr rfl]; simp [hN]
  obtain ⟨φ, hφ, h1⟩ := exists_eq_smul_unit hv
  have h2 := pow_le_pow_left₀ (norm_nonneg _) (h φ hφ) 2
  rw [h1, condensate_smul, star_smul, smul_dotProduct, smul_eq_mul, norm_mul, mul_pow, norm_star, norm_pow, ← pow_mul,
    mul_comm N, pow_mul, isCost_normSq, hφ, mul_one, mul_comm]
  gcongr

/-- **The nearest condensate.** For every vector `Ψ ≠ 0` of `N ≥ 1` bosons there is a unit vector `u` whose condensate has the
largest overlap `|⟨u^N|Ψ⟩|` with `Ψ`, and this overlap is not zero. Node `ln-urns`. -/
theorem IsSymm.exists_nearest (hN : N ≠ 0) {Ψ : (Fin N → ι) → ℂ} (h : IsSymm Ψ) (h0 : Ψ ≠ 0) :
    ∃ u : ι → ℂ, normSq u = 1 ∧ star (condensate N u) ⬝ᵥ Ψ ≠ 0 ∧
      ∀ v : ι → ℂ, normSq v = 1 → ‖star (condensate N v) ⬝ᵥ Ψ‖ ≤ ‖star (condensate N u) ⬝ᵥ Ψ‖ := by
  obtain ⟨w, hw⟩ : ∃ w : ι → ℂ, star (condensate N w) ⬝ᵥ Ψ ≠ 0 := by
    by_contra! H
    exact h0 (h.eq_zero_of_condensate H)
  have hw0 : w ≠ 0 := by
    rintro rfl
    refine hw ?_
    have : condensate N (0 : ι → ℂ) = 0 := by ext x; simp [condensate_apply, hN]
    simp [this]
  obtain ⟨φ, hφ, h1⟩ := exists_eq_smul_unit hw0
  obtain ⟨u, hu, hmax⟩ := isCompact_normSq_eq_one.exists_isMaxOn ⟨φ, hφ⟩
    (continuous_condensate_dotProduct Ψ).norm.continuousOn
  refine ⟨u, hu, fun hu0 => hw ?_, fun v hv => hmax hv⟩
  have h2 : star (condensate N φ) ⬝ᵥ Ψ = 0 := by
    simpa [hu0] using hmax hφ
  rw [h1, condensate_smul, star_smul, smul_dotProduct, h2, smul_zero]

end nearest

/-! ### Moving the condensate -/

section variation

variable [Fintype ι] [DecidableEq ι]

omit [Fintype ι] in
lemma natCast_smul_avg (A : Matrix ι ι ℂ) : (N : ℂ) • avg N A = ∑ i, site A i := by
  rcases eq_or_ne N 0 with rfl | hN
  · simp
  · rw [avg, smul_smul, mul_inv_cancel₀ (by exact_mod_cast hN), one_smul]

/-- If `u` moves with velocity `B u`, the overlap `⟨u^N|Ψ⟩` changes at the rate `N ⟨u^N|C̄ Ψ⟩`, `C = B†`. -/
lemma hasDerivAt_condensate_dotProduct {w : ℝ → ι → ℂ} {B : Matrix ι ι ℂ} {t : ℝ} (hw : HasDerivAt w (B *ᵥ w t) t)
    (Ψ : (Fin N → ι) → ℂ) :
    HasDerivAt (fun s => star (condensate N (w s)) ⬝ᵥ Ψ) (N * (star (condensate N (w t)) ⬝ᵥ (avg N Bᴴ *ᵥ Ψ))) t := by
  have h1 (x : Fin N → ι) : HasDerivAt (fun s => condensate N (w s) x)
      (((∑ i, site B i) *ᵥ condensate N (w t)) x) t := by
    have := HasDerivAt.fun_finsetProd (u := Finset.univ) (f := fun (i : Fin N) s => w s (x i))
      (f' := fun i => (B *ᵥ w t) (x i)) (x := t) fun i _ => hasDerivAt_pi.mp hw (x i)
    refine this.congr_deriv ?_
    rw [sum_mulVec, Finset.sum_apply]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [site_mulVec_condensate, prodVec, ← Finset.mul_prod_erase _ _ (Finset.mem_univ i), smul_eq_mul, mul_comm]
    congr 1
    · simp
    · exact Finset.prod_congr rfl fun j hj => by simp [Finset.ne_of_mem_erase hj]
  have h2 : HasDerivAt (fun s => star (condensate N (w s)) ⬝ᵥ Ψ)
      (star ((∑ i, site B i) *ᵥ condensate N (w t)) ⬝ᵥ Ψ) t :=
    HasDerivAt.fun_sum fun x _ => (h1 x).star.mul_const (Ψ x)
  refine h2.congr_deriv ?_
  rw [star_mulVec, ← dotProduct_mulVec, conjTranspose_sum]
  simp only [site_conjTranspose]
  rw [← natCast_smul_avg, smul_mulVec, dotProduct_smul, smul_eq_mul]

/-- The rate at which `|⟨u^N|Ψ⟩|²` changes when `u` moves with velocity `B u`. -/
lemma hasDerivAt_norm_condensate_dotProduct_sq {w : ℝ → ι → ℂ} {B : Matrix ι ι ℂ} {t : ℝ}
    (hw : HasDerivAt w (B *ᵥ w t) t) (Ψ : (Fin N → ι) → ℂ) :
    HasDerivAt (fun s => ‖star (condensate N (w s)) ⬝ᵥ Ψ‖ ^ 2)
      (2 * N * (star (star (condensate N (w t)) ⬝ᵥ Ψ) * (star (condensate N (w t)) ⬝ᵥ (avg N Bᴴ *ᵥ Ψ))).re) t := by
  refine (hasDerivAt_condensate_dotProduct hw Ψ).norm_sq.congr_deriv ?_
  simp only [Complex.inner, Complex.star_def, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im,
    Complex.natCast_re, Complex.natCast_im]
  ring

omit [DecidableEq ι] in
/-- The rate at which the squared length of `u` changes when `u` moves with velocity `B u`. -/
lemma hasDerivAt_normSq {w : ℝ → ι → ℂ} {B : Matrix ι ι ℂ} {t : ℝ} (hw : HasDerivAt w (B *ᵥ w t) t) :
    HasDerivAt (fun s => normSq (w s)) (2 * expval B (w t)) t := by
  have h : HasDerivAt (fun s => normSq (w s)) (∑ i, 2 * inner ℝ (w t i) ((B *ᵥ w t) i)) t :=
    HasDerivAt.fun_sum fun i _ => (hasDerivAt_pi.mp hw i).norm_sq
  refine h.congr_deriv ?_
  rw [← Finset.mul_sum, expval, dotProduct, Complex.re_sum]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [Complex.inner, mul_comm]

/-- **First variation.** Let the condensate of the unit vector `u` be nearest to the vector `Ψ` of `N ≥ 1` particles: no
`⟨v^N|Ψ⟩` with a unit vector `v` has a larger modulus than `⟨u^N|Ψ⟩`, which is not zero. Then every one-particle average is seen
exactly: `⟨u^N|B̄ Ψ⟩ = ⟨u|B|u⟩ ⟨u^N|Ψ⟩` for every matrix `B`. Reason: moving `u` a little brings the condensate no nearer.
Node `ln-urns`. -/
theorem nearest_avg (hN : N ≠ 0) {Ψ : (Fin N → ι) → ℂ} {u : ι → ℂ} (hu : normSq u = 1)
    (h0 : star (condensate N u) ⬝ᵥ Ψ ≠ 0)
    (hmax : ∀ v : ι → ℂ, normSq v = 1 → ‖star (condensate N v) ⬝ᵥ Ψ‖ ≤ ‖star (condensate N u) ⬝ᵥ Ψ‖)
    (B : Matrix ι ι ℂ) :
    star (condensate N u) ⬝ᵥ (avg N B *ᵥ Ψ) = (star u ⬝ᵥ (B *ᵥ u)) * (star (condensate N u) ⬝ᵥ Ψ) := by
  set c := star (condensate N u) ⬝ᵥ Ψ with hc
  have hN' : (N : ℝ) ≠ 0 := by exact_mod_cast hN
  -- the real part, for every matrix
  have key (C : Matrix ι ι ℂ) :
      (star c * (star (condensate N u) ⬝ᵥ (avg N C *ᵥ Ψ))).re = ‖c‖ ^ 2 * (star u ⬝ᵥ (C *ᵥ u)).re := by
    let w : ℝ → ι → ℂ := fun t => u + t • (Cᴴ *ᵥ u)
    have hw0 : w 0 = u := by simp [w]
    have hw : HasDerivAt w (Cᴴ *ᵥ w 0) 0 := by
      rw [hw0]
      exact (((hasDerivAt_id (0 : ℝ)).smul_const (Cᴴ *ᵥ u)).const_add u).congr_deriv (one_smul _ _)
    have hmin : IsLocalMin (fun t => ‖c‖ ^ 2 * normSq (w t) ^ N - ‖star (condensate N (w t)) ⬝ᵥ Ψ‖ ^ 2) 0 := by
      refine Filter.Eventually.of_forall fun t => ?_
      simp only [hw0, hu, ← hc, one_pow, mul_one, sub_self]
      have := norm_condensate_dotProduct_sq_le hN hmax (w t)
      linarith
    have hd := hmin.hasDerivAt_eq_zero
      ((((hasDerivAt_normSq hw).fun_pow N).const_mul (‖c‖ ^ 2)).sub (hasDerivAt_norm_condensate_dotProduct_sq hw Ψ))
    rw [hw0, hu, one_pow, conjTranspose_conjTranspose, ← hc] at hd
    have he : expval Cᴴ u = (star u ⬝ᵥ (C *ᵥ u)).re := by
      rw [expval, ← Complex.conj_re, ← Complex.star_def, star_dotProduct, star_star, star_mulVec,
        conjTranspose_conjTranspose, ← dotProduct_mulVec]
    rw [he] at hd
    refine mul_left_cancel₀ hN' ?_
    linarith
  have hc2 : star c * c = ((‖c‖ ^ 2 : ℝ) : ℂ) := by
    rw [mul_comm, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  refine mul_left_cancel₀ (star_ne_zero.mpr h0) ?_
  rw [mul_left_comm, hc2]
  apply Complex.ext
  · rw [key, Complex.re_mul_ofReal, mul_comm]
  · have := key (Complex.I • B)
    simp only [avg_smul, smul_mulVec, dotProduct_smul, smul_eq_mul, mul_left_comm _ Complex.I, Complex.I_mul_re] at this
    rw [Complex.im_mul_ofReal]
    linarith

end variation

end ConvexRoofs
