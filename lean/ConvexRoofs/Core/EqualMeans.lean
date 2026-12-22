import ConvexRoofs.Basic

/-!
# Equal means

For a complex square matrix `M` the numbers `⟨ψ|M|ψ⟩`, `ψ` a unit vector, form a convex set in the plane
(Toeplitz and Hausdorff). So a matrix of trace zero has zero diagonal in some orthonormal basis. It follows that a
state `ρ` of rank `r` is a mixture of `r` pure states, each with the same means of two Hermitian matrices `A` and `B`
as `ρ`.

The proofs. For the convexity, take unit vectors `φ`, `χ` with the values `0` and `1` (after a shift and a rescaling
of `M`), choose the phase of `χ` such that `⟨φ|M|χ⟩ + ⟨χ|M|φ⟩` is real, and apply the intermediate value theorem on the
segment from `φ` to `χ`. For the diagonal, `0 = tr M / n` is an average of points of the convex set, so some unit vector
has the value `0`; split it off and continue in its orthogonal complement. For the state, write `ρ = K Kᴴ` with `r`
columns and apply this to `Kᴴ (tr(ρ) M - tr(Mρ)) K` with `M = A + iB`; the vectors are the columns of `K U`.

The first section is stated for an operator on a finite-dimensional inner product space, because the induction passes
to a subspace. The main statements, from `convex_numericalRange` on, are about matrices and vectors `ι → ℂ`.
-/

open Matrix
open scoped ComplexOrder InnerProductSpace

namespace ConvexRoofs

/-! ### Operators on an inner product space -/

section operator

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- For two complex numbers `c`, `d` there is a phase `z` with `z c + z̄ d` real. -/
lemma exists_phase_real (c d : ℂ) : ∃ z : ℂ, ‖z‖ = 1 ∧ ∃ m : ℝ, z * c + star z * d = m := by
  obtain ⟨z, hz, hw⟩ : ∃ z : ℂ, ‖z‖ = 1 ∧ ∃ m : ℝ, z * (c - star d) = m := by
    rcases eq_or_ne (c - star d) 0 with h | h
    · exact ⟨1, by simp, 0, by rw [h]; simp⟩
    · refine ⟨star (c - star d) / ‖c - star d‖, ?_, ‖c - star d‖, ?_⟩
      · rw [norm_div, norm_star, Complex.norm_real, norm_norm, div_self (norm_ne_zero_iff.mpr h)]
      · have h' : (‖c - star d‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.mpr h
        rw [div_mul_eq_mul_div, div_eq_iff h', mul_comm, Complex.star_def, Complex.mul_conj']
        ring
  obtain ⟨m, hm⟩ := hw
  refine ⟨z, hz, (z * c + star z * d).re, ?_⟩
  have h1 := congrArg Complex.im hm
  apply Complex.ext
  · simp
  · simp at h1 ⊢
    linarith

/-- If `⟨φ|T|φ⟩ = 0` and `⟨χ|T|χ⟩ = 1` for unit vectors `φ`, `χ`, then every `t` in `[0, 1]` is a value
`⟨ω|T|ω⟩` at a unit vector `ω`. -/
lemma exists_inner_eq_of_zero_one (T : E →ₗ[ℂ] E) {φ χ : E} (hφ : ‖φ‖ = 1) (hχ : ‖χ‖ = 1)
    (h0 : ⟪φ, T φ⟫_ℂ = 0) (h1 : ⟪χ, T χ⟫_ℂ = 1) {t : ℝ} (ht : t ∈ Set.Icc (0 : ℝ) 1) :
    ∃ ω : E, ‖ω‖ = 1 ∧ ⟪ω, T ω⟫_ℂ = t := by
  obtain ⟨z, hz, m, hm⟩ := exists_phase_real ⟪φ, T χ⟫_ℂ ⟪χ, T φ⟫_ℂ
  have hzz : star z * z = 1 := by
    rw [Complex.star_def, Complex.conj_mul', hz]; simp
  -- the segment from `φ` to `z χ` and the value of `T` on it
  let ω : ℝ → E := fun s => ((1 - s : ℝ) : ℂ) • φ + (s : ℂ) • z • χ
  have hω : ∀ s, ⟪ω s, T (ω s)⟫_ℂ = ((1 - s) * s * m + s ^ 2 : ℝ) := by
    intro s
    simp only [ω, map_add, map_smul, inner_add_left, inner_add_right, inner_smul_left, inner_smul_right, h0, h1,
      Complex.conj_ofReal]
    push_cast
    rw [Complex.star_def] at hm hzz
    linear_combination (1 - (s : ℂ)) * s * hm + (s : ℂ) ^ 2 * hzz
  have hcω : Continuous ω := by fun_prop
  let g : ℝ → ℝ := fun s => (1 - s) * s * m + s ^ 2 - t * ‖ω s‖ ^ 2
  have hg : Continuous g := by fun_prop
  have hω0 : ω 0 = φ := by simp [ω]
  have hω1 : ω 1 = z • χ := by simp [ω]
  obtain ⟨s, -, hs⟩ : (0 : ℝ) ∈ g '' Set.Icc 0 1 := by
    refine intermediate_value_Icc zero_le_one hg.continuousOn ⟨?_, ?_⟩
    · simp only [g, hω0, hφ]; nlinarith [ht.1]
    · simp only [g, hω1, norm_smul, hz, hχ]; nlinarith [ht.2]
  have hs' : (1 - s) * s * m + s ^ 2 = t * ‖ω s‖ ^ 2 := by linarith [hs]
  -- the segment does not pass through zero
  have hne : ω s ≠ 0 := by
    intro h
    have h2 : ((1 - s : ℝ) : ℂ) • φ = -((s : ℂ) • z • χ) := eq_neg_of_add_eq_zero_left h
    have h3 := congrArg (fun v => ⟪v, T v⟫_ℂ) h2
    simp only [map_neg, map_smul, inner_neg_left, inner_neg_right, inner_smul_left, inner_smul_right, h0, h1,
      mul_zero, mul_one] at h3
    rw [Complex.star_def] at hzz
    have h4 : (s : ℂ) ^ 2 = 0 := by
      rw [Complex.conj_ofReal] at h3
      linear_combination -h3 - (s : ℂ) ^ 2 * hzz
    have h5 : s = 0 := by exact_mod_cast pow_eq_zero_iff (two_ne_zero) |>.mp h4
    rw [h5, hω0] at h
    simp [h] at hφ
  have hn : (‖ω s‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.mpr hne
  refine ⟨((‖ω s‖ : ℂ))⁻¹ • ω s, ?_, ?_⟩
  · rw [norm_smul, norm_inv, Complex.norm_real, norm_norm, inv_mul_cancel₀ (norm_ne_zero_iff.mpr hne)]
  · rw [map_smul, inner_smul_left, inner_smul_right, hω, hs', map_inv₀, Complex.conj_ofReal]
    push_cast
    field_simp

/-- The Toeplitz and Hausdorff theorem for an operator: the numbers `⟨ψ|T|ψ⟩`, `ψ` a unit vector, form a convex
set. -/
lemma convex_inner_range (T : E →ₗ[ℂ] E) : Convex ℝ {z : ℂ | ∃ ψ : E, ‖ψ‖ = 1 ∧ ⟪ψ, T ψ⟫_ℂ = z} := by
  rw [convex_iff_segment_subset]
  rintro a ⟨φ, hφ, ha⟩ b ⟨χ, hχ, hb⟩ w hw
  rcases eq_or_ne a b with rfl | hab
  · rw [segment_same, Set.mem_singleton_iff] at hw
    exact ⟨φ, hφ, ha.trans hw.symm⟩
  rw [segment_eq_image'] at hw
  obtain ⟨t, ht, rfl⟩ := hw
  have hd : b - a ≠ 0 := sub_ne_zero.mpr hab.symm
  have key : ∀ ψ : E, ‖ψ‖ = 1 →
      ⟪ψ, ((b - a)⁻¹ • (T - a • LinearMap.id) : E →ₗ[ℂ] E) ψ⟫_ℂ = (b - a)⁻¹ * (⟪ψ, T ψ⟫_ℂ - a) := by
    intro ψ hψ
    rw [LinearMap.smul_apply, LinearMap.sub_apply, LinearMap.smul_apply, LinearMap.id_apply, inner_smul_right,
      inner_sub_right, inner_smul_right, inner_self_eq_norm_sq_to_K, hψ]
    simp
  obtain ⟨ω, hω, h⟩ := exists_inner_eq_of_zero_one ((b - a)⁻¹ • (T - a • LinearMap.id)) hφ hχ
    (by rw [key φ hφ, ha, sub_self, mul_zero]) (by rw [key χ hχ, hb, inv_mul_cancel₀ hd]) ht
  refine ⟨ω, hω, ?_⟩
  rw [key ω hω, inv_mul_eq_iff_eq_mul₀ hd] at h
  simp only [Complex.real_smul]
  linear_combination h

/-- The trace is the sum of the diagonal elements in any orthonormal family of full size. -/
lemma trace_eq_sum_inner_of_orthonormal [FiniteDimensional ℂ E] (T : E →ₗ[ℂ] E) {n : ℕ} {v : Fin n → E}
    (hv : Orthonormal ℂ v) (hn : Module.finrank ℂ E = n) :
    LinearMap.trace ℂ E T = ∑ i, ⟪v i, T (v i)⟫_ℂ := by
  have hs : ⊤ ≤ Submodule.span ℂ (Set.range v) :=
    (hv.linearIndependent.span_eq_top_of_card_eq_finrank' (by simp [hn])).ge
  rw [LinearMap.trace_eq_sum_inner T (OrthonormalBasis.mk hv hs)]
  simp

/-- An operator of trace zero has the value `⟨v|T|v⟩ = 0` at some unit vector `v`. -/
lemma exists_unit_inner_eq_zero [FiniteDimensional ℂ E] [Nontrivial E] (T : E →ₗ[ℂ] E)
    (hT : LinearMap.trace ℂ E T = 0) : ∃ v : E, ‖v‖ = 1 ∧ ⟪v, T v⟫_ℂ = 0 := by
  let b := stdOrthonormalBasis ℂ E
  have hpos : (0 : ℝ) < Module.finrank ℂ E := by exact_mod_cast Module.finrank_pos
  have h := (convex_inner_range T).sum_mem (t := Finset.univ)
    (w := fun _ : Fin (Module.finrank ℂ E) => (Module.finrank ℂ E : ℝ)⁻¹) (z := fun i => ⟪b i, T (b i)⟫_ℂ)
    (fun _ _ => by positivity) (by simp [hpos.ne']) (fun i _ => ⟨b i, b.orthonormal.1 i, rfl⟩)
  rwa [← Finset.smul_sum, ← LinearMap.trace_eq_sum_inner T b, hT, smul_zero] at h

/-- An operator of trace zero has zero diagonal in some orthonormal basis. -/
lemma exists_orthonormal_diag_eq_zero (n : ℕ) :
    ∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E] (T : E →ₗ[ℂ] E),
      Module.finrank ℂ E = n → LinearMap.trace ℂ E T = 0 →
      ∃ v : Fin n → E, Orthonormal ℂ v ∧ ∀ i, ⟪v i, T (v i)⟫_ℂ = 0 := by
  induction n with
  | zero => exact fun T _ _ => ⟨Fin.elim0, ⟨fun i => i.elim0, fun i => i.elim0⟩, fun i => i.elim0⟩
  | succ n ih =>
    intro E _ _ _ T hn hT
    have : Nontrivial E := Module.nontrivial_of_finrank_pos (R := ℂ) (by omega)
    obtain ⟨v, hv, hv0⟩ := exists_unit_inner_eq_zero T hT
    have : Fact (Module.finrank ℂ E = n + 1) := ⟨hn⟩
    let K : Submodule ℂ E := (Submodule.span ℂ {v})ᗮ
    have hK : Module.finrank ℂ K = n :=
      Submodule.finrank_orthogonal_span_singleton (norm_ne_zero_iff.mp (by simp [hv]))
    -- the compression of `T` to the orthogonal complement of `v`
    let S : K →ₗ[ℂ] K := K.orthogonalProjectionOnto.toLinearMap ∘ₗ T ∘ₗ K.subtype
    have hS : ∀ x : K, ⟪x, S x⟫_ℂ = ⟪(x : E), T x⟫_ℂ := fun x =>
      Submodule.inner_orthogonalProjectionOnto_eq_of_mem_left x (T x)
    -- an orthonormal family of the complement, with `v` in front, is an orthonormal family
    have hcons : ∀ w : Fin n → K, Orthonormal ℂ w →
        Orthonormal ℂ (Matrix.vecCons v fun i => (w i : E)) := fun w hw => by
      rw [orthonormal_vecCons_iff]
      exact ⟨hv, fun i => Submodule.mem_orthogonal_singleton_iff_inner_right.mp (w i).2,
        hw.comp_linearIsometry K.subtypeₗᵢ⟩
    have hS0 : LinearMap.trace ℂ K S = 0 := by
      let b := (stdOrthonormalBasis ℂ K).reindex (finCongr hK)
      have h := trace_eq_sum_inner_of_orthonormal T (hcons b b.orthonormal) hn
      rw [hT, Fin.sum_univ_succ] at h
      simp only [Matrix.cons_val_zero, Matrix.cons_val_succ, hv0, zero_add] at h
      rw [LinearMap.trace_eq_sum_inner S b, h]
      exact Finset.sum_congr rfl fun i _ => hS _
    obtain ⟨w, hw, hw0⟩ := ih S hK hS0
    refine ⟨_, hcons w hw, Fin.cases hv0 fun i => ?_⟩
    rw [Matrix.cons_val_succ, ← hS]
    exact hw0 i

end operator

/-! ### Matrices: the numerical range and the zero diagonal -/

section matrix

variable {ι κ : Type*} [Fintype ι]

/-- The diagonal elements of `Lᴴ N L` are the values of `N` at the columns of `L`. -/
lemma conjTranspose_mul_mul_diag [Fintype κ] (L : Matrix ι κ ℂ) (N : Matrix ι ι ℂ) (k : κ) :
    (Lᴴ * N * L) k k = star (L.col k) ⬝ᵥ (N *ᵥ L.col k) := by
  rw [Matrix.mul_assoc]; rfl

lemma norm_toLp_sq (ψ : ι → ℂ) : ‖WithLp.toLp 2 ψ‖ ^ 2 = normSq ψ := EuclideanSpace.norm_sq_eq _

lemma norm_toLp_eq_one {ψ : ι → ℂ} : ‖WithLp.toLp 2 ψ‖ = 1 ↔ normSq ψ = 1 := by
  rw [← norm_toLp_sq, pow_eq_one_iff_of_nonneg (norm_nonneg _) two_ne_zero]

lemma star_dotProduct_self (ψ : ι → ℂ) : star ψ ⬝ᵥ ψ = (normSq ψ : ℂ) := by
  simp [normSq, dotProduct, Complex.conj_mul']

lemma inner_toLpLin [DecidableEq ι] (M : Matrix ι ι ℂ) (ψ : ι → ℂ) :
    ⟪WithLp.toLp 2 ψ, Matrix.toLpLin 2 2 M (WithLp.toLp 2 ψ)⟫_ℂ = star ψ ⬝ᵥ (M *ᵥ ψ) :=
  dotProduct_comm _ _

/-- **Toeplitz and Hausdorff.** For every complex square matrix `M` the numbers `⟨ψ|M|ψ⟩`, `ψ` a unit vector, form a
convex set in the complex plane. For `M = A + iB` with `A`, `B` Hermitian these are the pairs of means of `A` and `B`
in the pure states. -/
theorem convex_numericalRange (M : Matrix ι ι ℂ) :
    Convex ℝ {z : ℂ | ∃ ψ : ι → ℂ, normSq ψ = 1 ∧ star ψ ⬝ᵥ (M *ᵥ ψ) = z} := by
  classical
  convert convex_inner_range (Matrix.toLpLin 2 2 M) using 1
  ext z
  constructor
  · rintro ⟨ψ, h1, h2⟩
    exact ⟨WithLp.toLp 2 ψ, norm_toLp_eq_one.mpr h1, (inner_toLpLin M ψ).trans h2⟩
  · rintro ⟨ψ, h1, h2⟩
    exact ⟨WithLp.ofLp ψ, norm_toLp_eq_one.mp h1, (inner_toLpLin M _).symm.trans h2⟩

/-- **Zero diagonal.** A complex square matrix of trace zero has zero diagonal in some orthonormal basis: there is a
unitary `U` such that every diagonal element of `Uᴴ M U` is zero. The matrix need not be Hermitian. -/
theorem exists_unitary_diag_eq_zero [DecidableEq ι] (M : Matrix ι ι ℂ) (hM : M.trace = 0) :
    ∃ U ∈ Matrix.unitaryGroup ι ℂ, ∀ i, (Uᴴ * M * U) i i = 0 := by
  have htr : LinearMap.trace ℂ _ (Matrix.toLpLin 2 2 M) = 0 := by
    rw [Matrix.toLpLin_eq_toLin, Matrix.trace_toLin_eq, hM]
  obtain ⟨v, hv, h0⟩ := exists_orthonormal_diag_eq_zero (Fintype.card ι) (Matrix.toLpLin 2 2 M)
    finrank_euclideanSpace htr
  let e := Fintype.equivFin ι
  let U : Matrix ι ι ℂ := Matrix.of fun i j => v (e j) i
  refine ⟨U, ?_, fun i => ?_⟩
  · rw [Matrix.mem_unitaryGroup_iff']
    ext i j
    have h := (orthonormal_iff_ite.mp hv) (e i) (e j)
    rw [Matrix.one_apply, ← (if_congr e.injective.eq_iff rfl rfl : (if e i = e j then (1 : ℂ) else 0) = _), ← h,
      EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm]
    rfl
  · rw [conjTranspose_mul_mul_diag, ← inner_toLpLin]
    exact h0 (e i)

/-- Two Hermitian matrices `A`, `B` of trace zero have zero diagonal in a common orthonormal basis. -/
theorem exists_unitary_diag_eq_zero_pair [DecidableEq ι] {A B : Matrix ι ι ℂ} (hA : A.IsHermitian)
    (hB : B.IsHermitian) (hA0 : A.trace = 0) (hB0 : B.trace = 0) :
    ∃ U ∈ Matrix.unitaryGroup ι ℂ, ∀ i, (Uᴴ * A * U) i i = 0 ∧ (Uᴴ * B * U) i i = 0 := by
  obtain ⟨U, hU, h⟩ := exists_unitary_diag_eq_zero (A + Complex.I • B) (by simp [hA0, hB0])
  refine ⟨U, hU, fun i => ?_⟩
  have ha := (isHermitian_conjTranspose_mul_mul U hA).apply i i
  have hb := (isHermitian_conjTranspose_mul_mul U hB).apply i i
  have hi := h i
  rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.add_apply, Matrix.smul_apply,
    smul_eq_mul] at hi
  have ha' := Complex.conj_eq_iff_im.mp ha
  have hb' := Complex.conj_eq_iff_im.mp hb
  have h1 := congrArg Complex.re hi
  have h2 := congrArg Complex.im hi
  simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.I_re, Complex.I_im, ha', hb',
    Complex.zero_re, Complex.zero_im] at h1 h2
  exact ⟨Complex.ext (by simpa using h1) (by simpa using ha'), Complex.ext (by simpa using h2) (by simpa using hb')⟩

end matrix

/-! ### States: a preparation by `r` vectors with equal means -/

section state

variable {ι κ : Type*} [Fintype ι]

/-- A positive semidefinite matrix of rank `r` is `K Kᴴ` for a matrix `K` with `r` columns. -/
lemma exists_eq_mul_conjTranspose_rank {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) :
    ∃ K : Matrix ι (Fin ρ.rank) ℂ, K * Kᴴ = ρ := by
  classical
  let l := hρ.1.eigenvalues
  let V : Matrix ι ι ℂ := hρ.1.eigenvectorUnitary
  have hl : ∀ i, 0 ≤ l i := hρ.eigenvalues_nonneg
  have hs : ∀ i j, ρ i j = ∑ k, V i k * l k * star (V j k) := by
    intro i j
    have h := congrFun (congrFun hρ.1.spectral_theorem i) j
    rw [Unitary.conjStarAlgAut_apply, Matrix.mul_apply] at h
    simp only [Matrix.mul_diagonal, Matrix.star_apply] at h
    exact h
  have hc : Fintype.card {i // l i ≠ 0} = ρ.rank := hρ.1.rank_eq_card_non_zero_eigs.symm
  let e : Fin ρ.rank ≃ {i // l i ≠ 0} := (Fintype.equivFinOfCardEq hc).symm
  refine ⟨Matrix.of fun i k => V i (e k) * (√(l (e k)) : ℝ), ?_⟩
  ext i j
  rw [hs, Matrix.mul_apply, ← Fintype.sum_subtype_add_sum_subtype (fun k => l k ≠ 0)]
  rw [Finset.sum_eq_zero (s := (Finset.univ : Finset {k // ¬ l k ≠ 0}))
    (fun k _ => by rw [not_not.mp k.2]; simp), add_zero,
    ← Equiv.sum_comp e]
  refine Finset.sum_congr rfl fun k _ => ?_
  have h2 : ((√(l (e k)) : ℝ) : ℂ) * (√(l (e k)) : ℝ) = l (e k) := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (hl _)]
  simp only [Matrix.conjTranspose_apply, Matrix.of_apply, star_mul', Complex.star_def, Complex.conj_ofReal]
  rw [← h2]; ring

/-- If a family prepares a matrix whose rank is the number of its members, then no member is zero. -/
lemma ne_zero_of_rank_cov_eq_card [Fintype κ] {ψ : κ → ι → ℂ} (h : (cov ψ).rank = Fintype.card κ) (k : κ) :
    ψ k ≠ 0 := by
  classical
  intro hk
  have hL : LinearIndependent ℂ (Matrix.of ψ)ᵀ.col := by
    rw [cov_eq_mul, rank_self_mul_conjTranspose, Matrix.rank_eq_finrank_span_cols] at h
    exact linearIndependent_iff_card_eq_finrank_span.mpr h.symm
  exact hL.ne_zero k hk

/-- **Equal complex means.** Let `ρ` be positive semidefinite of rank `r` and `M` any matrix. Then `ρ` is prepared by
`r` vectors `ψ k` with `tr(ρ) ⟨ψ k|M|ψ k⟩ = tr(Mρ) ⟨ψ k|ψ k⟩` for every `k`: each has the mean of `M` in `ρ`. -/
theorem exists_cov_eq_complex_mean {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (M : Matrix ι ι ℂ) :
    ∃ ψ : Fin ρ.rank → ι → ℂ, cov ψ = ρ ∧
      ∀ k, ρ.trace * (star (ψ k) ⬝ᵥ (M *ᵥ ψ k)) = (M * ρ).trace * normSq (ψ k) := by
  classical
  obtain ⟨K, hK⟩ := exists_eq_mul_conjTranspose_rank hρ
  let N : Matrix ι ι ℂ := ρ.trace • M - (M * ρ).trace • (1 : Matrix ι ι ℂ)
  have hN : (Kᴴ * N * K).trace = 0 := by
    rw [Matrix.mul_assoc, Matrix.trace_mul_comm, Matrix.mul_assoc, hK]
    simp only [N, Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, Matrix.trace_sub, Matrix.trace_smul, smul_eq_mul]
    ring
  obtain ⟨U, hU, h⟩ := exists_unitary_diag_eq_zero _ hN
  refine ⟨fun k => (K * U).col k, ?_, fun k => ?_⟩
  · rw [cov_col, Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc U,
      show U * Uᴴ = 1 from Matrix.mem_unitaryGroup_iff.mp hU, Matrix.one_mul, hK]
  · have hk := h k
    rw [show Uᴴ * (Kᴴ * N * K) * U = (K * U)ᴴ * N * (K * U) by
      simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc], conjTranspose_mul_mul_diag] at hk
    simp only [N, Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_sub, dotProduct_smul,
      star_dotProduct_self, smul_eq_mul] at hk
    exact sub_eq_zero.mp hk

/-- **Equal means.** Let `ρ` be positive semidefinite of rank `r` and `A`, `B` Hermitian. Then `ρ` is prepared by `r`
vectors `ψ k` with `tr(ρ) ⟨ψ k|A|ψ k⟩ = tr(Aρ) ⟨ψ k|ψ k⟩` for every `k`, and the same for `B`. The vectors are not
normalised: their squared lengths are the weights. -/
theorem exists_cov_eq_equal_means {ρ A B : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hA : A.IsHermitian)
    (hB : B.IsHermitian) :
    ∃ ψ : Fin ρ.rank → ι → ℂ, cov ψ = ρ ∧ ∀ k,
      ρ.trace.re * expval A (ψ k) = (A * ρ).trace.re * normSq (ψ k) ∧
      ρ.trace.re * expval B (ψ k) = (B * ρ).trace.re * normSq (ψ k) := by
  obtain ⟨ψ, hψ, h⟩ := exists_cov_eq_complex_mean hρ (A + Complex.I • B)
  refine ⟨ψ, hψ, fun k => ?_⟩
  -- the means of a Hermitian matrix are real
  have him : ∀ {W : Matrix ι ι ℂ}, W.IsHermitian → ∀ φ : ι → ℂ, star φ ⬝ᵥ (W *ᵥ φ) = (expval W φ : ℂ) :=
    fun hW φ => Complex.ext rfl (hW.im_star_dotProduct_mulVec_self φ)
  have htr : ∀ {W : Matrix ι ι ℂ}, W.IsHermitian → (W * ρ).trace = ((W * ρ).trace.re : ℂ) := by
    intro W hW
    rw [← hψ, re_trace_mul_cov, trace_mul_cov, Complex.ofReal_sum]
    exact Finset.sum_congr rfl fun j _ => him hW _
  have hρ1 : ρ.trace = (ρ.trace.re : ℂ) := by
    classical simpa using htr (Matrix.isHermitian_one (n := ι) (α := ℂ))
  have hk := h k
  rw [Matrix.add_mulVec, Matrix.smul_mulVec, dotProduct_add, dotProduct_smul, Matrix.add_mul, Matrix.smul_mul,
    Matrix.trace_add, Matrix.trace_smul, him hA, him hB, htr hA, htr hB, hρ1] at hk
  have h1 := congrArg Complex.re hk
  have h2 := congrArg Complex.im hk
  simp at h1 h2
  exact ⟨h1, h2⟩

/-- **A mixture of `r` pure states with equal means.** A state `ρ` of rank `r` is a mixture, with positive weights
`p k`, of `r` pure states `|u k⟩⟨u k|`, each with the same means of the Hermitian matrices `A` and `B` as `ρ`. -/
theorem exists_mixture_equal_means {ρ A B : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1)
    (hA : A.IsHermitian) (hB : B.IsHermitian) :
    ∃ (p : Fin ρ.rank → ℝ) (u : Fin ρ.rank → ι → ℂ),
      (∀ k, 0 < p k) ∧ ∑ k, p k = 1 ∧ (∀ k, normSq (u k) = 1) ∧
      ∑ k, p k • vecMulVec (u k) (star (u k)) = ρ ∧
      ∀ k, expval A (u k) = (A * ρ).trace.re ∧ expval B (u k) = (B * ρ).trace.re := by
  obtain ⟨ψ, hψ, h⟩ := exists_cov_eq_equal_means hρ hA hB
  have hpos : ∀ k, 0 < normSq (ψ k) := fun k =>
    lt_of_le_of_ne (normSq_nonneg _) fun h0 =>
      ne_zero_of_rank_cov_eq_card (ψ := ψ) (by rw [hψ, Fintype.card_fin]) k (normSq_eq_zero.mp h0.symm)
  have hs : ∀ k, ‖(((√(normSq (ψ k)))⁻¹ : ℝ) : ℂ)‖ ^ 2 = (normSq (ψ k))⁻¹ := fun k => by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, inv_pow, Real.sq_sqrt (hpos k).le]
  refine ⟨fun k => normSq (ψ k), fun k => (((√(normSq (ψ k)))⁻¹ : ℝ) : ℂ) • ψ k, hpos, ?_, fun k => ?_, ?_,
    fun k => ?_⟩
  · rw [← re_trace_cov, hψ, h1, Complex.one_re]
  · rw [isCost_normSq, hs, inv_mul_cancel₀ (hpos k).ne']
  · refine Eq.trans ?_ hψ
    refine Finset.sum_congr rfl fun k _ => ?_
    have h2 : ((√(normSq (ψ k)) : ℝ) : ℂ) ≠ 0 := by exact_mod_cast (Real.sqrt_pos.mpr (hpos k)).ne'
    have h3 : (normSq (ψ k) : ℂ) = (√(normSq (ψ k)) : ℝ) * (√(normSq (ψ k)) : ℝ) := by
      rw [← Complex.ofReal_mul, Real.mul_self_sqrt (hpos k).le]
    ext i j
    simp only [Matrix.smul_apply, vecMulVec_apply, Pi.smul_apply, Pi.star_apply, smul_eq_mul, star_mul',
      Complex.star_def, Complex.conj_ofReal, Complex.real_smul]
    rw [h3]; push_cast
    field_simp
  · have hk := h k
    rw [h1, Complex.one_re, one_mul, one_mul] at hk
    rw [isCost_expval, isCost_expval, hs, hk.1, hk.2]
    have := (hpos k).ne'
    constructor <;> field_simp

end state

end ConvexRoofs
