import ConvexRoofs.Density.EntropyCost

/-!
# The entropy of entanglement to first order

For a unit vector `ψ` with matrix `M = schmidt ψ` and Alice's reduced matrix `τ = M Mᴴ` let `g(ψ)` be the vector with the
matrix `-2 (log τ) M`. Here `log` acts on the eigenvalues of `τ`, and `log 0 = 0`. When `ψ` is moved to `ψ + ε η` with a real
number `ε`, the entropy of entanglement grows by at most `ε Re⟨η, g(ψ)⟩ + o(ε)`. This holds also when `τ` has eigenvalues `0`
and the displacement `η` leaves its support.

The proof. The entropy of a positive matrix is at most the entropy of its diagonal, in any orthonormal basis
(`entropy_le_diag`). Take the eigenbasis of `τ` and keep it fixed while `ε` moves. Then the entropy at `ε` is at most the
entropy of the numbers `r i ε`, the squared lengths of the rows of `M + ε K` in this basis, with equality at `ε = 0`. This
upper bound is differentiable at `ε = 0`: a row with `r i 0 > 0` is no problem, and a row with `r i 0 = 0` has
`r i ε = c ε²`, and `-c ε² log (c ε²)` has the derivative `0` at `ε = 0`.
-/

open Matrix Filter Topology
open scoped ComplexOrder Kronecker

namespace ConvexRoofs

variable {l m n p : Type*} [Fintype l] [Fintype m] [DecidableEq m] [Fintype n] [DecidableEq n] [Fintype p]

/-! ### Functions of a matrix in an eigenbasis -/

/-- If `A = U D Uᴴ` with `U` unitary and `D` diagonal with real entries `d i`, then `f(A) = U f(D) Uᴴ`. -/
lemma cfc_conj_diagonal {U : Matrix n n ℂ} (hU : Uᴴ * U = 1) (d : n → ℝ) (f : ℝ → ℝ) :
    cfc f (U * diagonal (fun i => (d i : ℂ)) * Uᴴ) = U * diagonal (fun i => (f (d i) : ℂ)) * Uᴴ := by
  have hU' : U * Uᴴ = 1 := mul_eq_one_comm.mp hU
  set A := U * diagonal (fun i => (d i : ℂ)) * Uᴴ with hAdef
  have hA : A.IsHermitian := by
    rw [hAdef]
    refine isHermitian_mul_mul_conjTranspose _ ?_
    rw [isHermitian_diagonal_iff]
    intro i
    simp [isSelfAdjoint_iff]
  set V : Matrix n n ℂ := (hA.eigenvectorUnitary : Matrix n n ℂ) with hVdef
  have hV : Vᴴ * V = 1 := Unitary.coe_star_mul_self _
  have hV' : V * Vᴴ = 1 := Unitary.coe_mul_star_self _
  have h1 : A = V * diagonal (fun i => (hA.eigenvalues i : ℂ)) * Vᴴ := by
    conv_lhs => rw [hA.spectral_theorem, Unitary.conjStarAlgAut_apply]
    rfl
  have h2 : cfc f A = V * diagonal (fun i => (f (hA.eigenvalues i) : ℂ)) * Vᴴ := by
    rw [hA.cfc_eq, IsHermitian.cfc, Unitary.conjStarAlgAut_apply]
    rfl
  have h3 : diagonal (fun i => (hA.eigenvalues i : ℂ)) * (Vᴴ * U) = (Vᴴ * U) * diagonal (fun i => (d i : ℂ)) := by
    calc _ = Vᴴ * (V * diagonal (fun i => (hA.eigenvalues i : ℂ)) * Vᴴ) * U := by
          simp only [← Matrix.mul_assoc, hV, Matrix.one_mul]
      _ = Vᴴ * (U * diagonal (fun i => (d i : ℂ)) * Uᴴ) * U := by rw [← h1, hAdef]
      _ = _ := by simp only [Matrix.mul_assoc, hU, Matrix.mul_one]
  have h4 : diagonal (fun i => (f (hA.eigenvalues i) : ℂ)) * (Vᴴ * U) =
      (Vᴴ * U) * diagonal (fun i => (f (d i) : ℂ)) := by
    ext i j
    have h := congrFun (congrFun h3 i) j
    rw [diagonal_mul, mul_diagonal] at h ⊢
    by_cases hz : (Vᴴ * U) i j = 0
    · simp [hz]
    · rw [mul_comm] at h
      have := mul_left_cancel₀ hz h
      rw [mul_comm, Complex.ofReal_injective this]
  calc cfc f A = V * (diagonal (fun i => (f (hA.eigenvalues i) : ℂ)) * (Vᴴ * U)) * Uᴴ := by
        rw [h2]; simp only [Matrix.mul_assoc, hU', Matrix.mul_one]
    _ = _ := by rw [h4]; simp only [← Matrix.mul_assoc, hV', Matrix.one_mul]

/-- Renaming the basis states commutes with taking a function of a Hermitian matrix. -/
lemma cfc_submatrix {A : Matrix n n ℂ} (hA : A.IsHermitian) (e : m ≃ n) (f : ℝ → ℝ) :
    cfc f (A.submatrix e e) = (cfc f A).submatrix e e := by
  obtain ⟨U, hU, -, h⟩ := exists_eq_conj_diagonal hA
  have hU' : (U.submatrix e e)ᴴ * U.submatrix e e = 1 := by
    rw [conjTranspose_submatrix, submatrix_mul_equiv, hU, submatrix_one_equiv]
  have h1 := cfc_conj_diagonal hU' (hA.eigenvalues ∘ e) f
  have h2 := cfc_conj_diagonal hU hA.eigenvalues f
  rw [← h] at h2
  rw [h2]
  conv_lhs => rw [h]
  simp only [← submatrix_mul_equiv _ _ _ e, ← conjTranspose_submatrix]
  convert h1 using 3 <;> simp [submatrix_diagonal_equiv, Function.comp_def]

omit [DecidableEq m] [Fintype m] in
/-- The rows of `Uᴴ M` where `M Mᴴ = U diag(t) Uᴴ`: row `i` has the squared length `t i`. -/
lemma sum_norm_sq_row {M : Matrix n p ℂ} {U : Matrix n n ℂ} (hU : Uᴴ * U = 1) {t : n → ℝ}
    (h : M * Mᴴ = U * diagonal (fun i => (t i : ℂ)) * Uᴴ) (i : n) : ∑ b, ‖(Uᴴ * M) i b‖ ^ 2 = t i := by
  have h1 : (Uᴴ * M) * (Uᴴ * M)ᴴ = diagonal (fun i => (t i : ℂ)) := by
    calc _ = Uᴴ * (M * Mᴴ) * U := by
          rw [conjTranspose_mul, conjTranspose_conjTranspose]; simp only [Matrix.mul_assoc]
      _ = (Uᴴ * U) * diagonal (fun i => (t i : ℂ)) * (Uᴴ * U) := by rw [h]; simp only [Matrix.mul_assoc]
      _ = _ := by rw [hU, Matrix.one_mul, Matrix.mul_one]
  have h2 := congrFun (congrFun h1 i) i
  rw [diagonal_apply_eq, Matrix.mul_apply] at h2
  apply Complex.ofReal_injective
  rw [← h2, Complex.ofReal_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [conjTranspose_apply, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]

/-- `log (τ₁ ⊗ τ₂) (M₁ ⊗ M₂) = (log τ₁) M₁ ⊗ M₂ + M₁ ⊗ (log τ₂) M₂`, where `τᵢ = Mᵢ Mᵢᴴ` and `log 0 = 0`. -/
lemma cfc_log_kronecker_mul (M : Matrix m l ℂ) (N : Matrix n p ℂ) :
    cfc Real.log ((M * Mᴴ) ⊗ₖ (N * Nᴴ)) * (M ⊗ₖ N) =
      (cfc Real.log (M * Mᴴ) * M) ⊗ₖ N + M ⊗ₖ (cfc Real.log (N * Nᴴ) * N) := by
  have hM := isHermitian_mul_conjTranspose_self M
  have hN := isHermitian_mul_conjTranspose_self N
  obtain ⟨U, hU, hU', h⟩ := exists_eq_conj_diagonal hM
  obtain ⟨V, hV, hV', h'⟩ := exists_eq_conj_diagonal hN
  set t := hM.eigenvalues
  set s := hN.eigenvalues
  have hUV : (U ⊗ₖ V)ᴴ * (U ⊗ₖ V) = 1 := by
    rw [conjTranspose_kronecker, ← mul_kronecker_mul, hU, hV, one_kronecker_one]
  have key : (M * Mᴴ) ⊗ₖ (N * Nᴴ) = (U ⊗ₖ V) *
      diagonal (fun q : m × n => ((t q.1 * s q.2 : ℝ) : ℂ)) * (U ⊗ₖ V)ᴴ := by
    rw [h, h', mul_kronecker_mul, mul_kronecker_mul, diagonal_kronecker_diagonal, conjTranspose_kronecker]
    simp
  have hm := sum_norm_sq_row hU h
  have hn := sum_norm_sq_row hV h'
  have hlog : diagonal (fun q : m × n => ((Real.log (t q.1 * s q.2) : ℝ) : ℂ)) * ((Uᴴ * M) ⊗ₖ (Vᴴ * N)) =
      (diagonal (fun i => (Real.log (t i) : ℂ)) * (Uᴴ * M)) ⊗ₖ (Vᴴ * N) +
        (Uᴴ * M) ⊗ₖ (diagonal (fun i => (Real.log (s i) : ℂ)) * (Vᴴ * N)) := by
    ext ⟨i, j⟩ ⟨a, b⟩
    rw [diagonal_mul, Matrix.add_apply, kroneckerMap_apply, kroneckerMap_apply, kroneckerMap_apply, diagonal_mul,
      diagonal_mul]
    by_cases hi : t i = 0
    · have h0 : (Uᴴ * M) i a = 0 := by
        have := (Finset.sum_eq_zero_iff_of_nonneg fun b _ => by positivity).mp ((hm i).trans hi) a (Finset.mem_univ a)
        simpa using this
      simp [h0]
    by_cases hj : s j = 0
    · have h0 : (Vᴴ * N) j b = 0 := by
        have := (Finset.sum_eq_zero_iff_of_nonneg fun b _ => by positivity).mp ((hn j).trans hj) b (Finset.mem_univ b)
        simpa using this
      simp [h0]
    rw [Real.log_mul hi hj, Complex.ofReal_add]
    ring
  have e1 : cfc Real.log (M * Mᴴ) * M = U * (diagonal (fun i => (Real.log (t i) : ℂ)) * (Uᴴ * M)) := by
    rw [h, cfc_conj_diagonal hU]; simp only [Matrix.mul_assoc]
  have e2 : cfc Real.log (N * Nᴴ) * N = V * (diagonal (fun i => (Real.log (s i) : ℂ)) * (Vᴴ * N)) := by
    rw [h', cfc_conj_diagonal hV]; simp only [Matrix.mul_assoc]
  have e3 : U * (Uᴴ * M) = M := by rw [← Matrix.mul_assoc, hU', Matrix.one_mul]
  have e4 : V * (Vᴴ * N) = N := by rw [← Matrix.mul_assoc, hV', Matrix.one_mul]
  rw [key, cfc_conj_diagonal hUV, Matrix.mul_assoc, conjTranspose_kronecker, ← mul_kronecker_mul, Matrix.mul_assoc,
    hlog, Matrix.mul_add, ← mul_kronecker_mul, ← mul_kronecker_mul, e1, e2, e3, e4]

/-! ### The entropy of the diagonal -/

/-- The entropy of a positive matrix is at most the entropy of its diagonal entries. Node ln-density. -/
theorem entropy_le_diag {σ : Matrix n n ℂ} (hσ : σ.PosSemidef) :
    entropy σ ≤ ∑ i, Real.negMulLog (σ i i).re := by
  obtain ⟨V, hV, hV', h⟩ := exists_eq_conj_diagonal hσ.1
  set s := hσ.1.eigenvalues with hs
  have hrow : ∀ i, ∑ j, ‖V i j‖ ^ 2 = 1 := fun i => by
    have := congrFun (congrFun hV' i) i
    rw [Matrix.mul_apply, Matrix.one_apply_eq] at this
    apply Complex.ofReal_injective
    rw [Complex.ofReal_sum, Complex.ofReal_one, ← this]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [conjTranspose_apply, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have hcol : ∀ j, ∑ i, ‖V i j‖ ^ 2 = 1 := fun j => by
    have := congrFun (congrFun hV j) j
    rw [Matrix.mul_apply, Matrix.one_apply_eq] at this
    apply Complex.ofReal_injective
    rw [Complex.ofReal_sum, Complex.ofReal_one, ← this]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [conjTranspose_apply, Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have hdiag : ∀ i, (σ i i).re = ∑ j, ‖V i j‖ ^ 2 • s j := fun i => by
    have : σ i i = ((∑ j, ‖V i j‖ ^ 2 • s j : ℝ) : ℂ) := by
      conv_lhs => rw [h]
      rw [Matrix.mul_apply, Complex.ofReal_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [mul_diagonal, conjTranspose_apply, Complex.star_def, smul_eq_mul, Complex.ofReal_mul,
        ← Complex.normSq_eq_norm_sq, ← Complex.mul_conj]
      ring
    rw [this, Complex.ofReal_re]
  calc entropy σ = ∑ j, (∑ i, ‖V i j‖ ^ 2) * Real.negMulLog (s j) := by
        rw [entropy_eq_sum hσ.1]; simp only [hcol, one_mul, ← hs]
    _ = ∑ i, ∑ j, ‖V i j‖ ^ 2 • Real.negMulLog (s j) := by
        simp only [Finset.sum_mul, smul_eq_mul]; exact Finset.sum_comm
    _ ≤ ∑ i, Real.negMulLog (σ i i).re := Finset.sum_le_sum fun i _ => by
        rw [hdiag]
        exact Real.concaveOn_negMulLog.le_map_sum (fun j _ => by positivity) (hrow i)
          fun j _ => hσ.eigenvalues_nonneg j

/-! ### The derivative of the upper bound -/

/-- The derivative of `-c ε² log (c ε²)` at `ε = 0` is zero. -/
lemma hasDerivAt_negMulLog_sq (c : ℝ) : HasDerivAt (fun ε : ℝ => Real.negMulLog (ε ^ 2 * c)) 0 0 := by
  have h : ∀ ε : ℝ, Real.negMulLog (ε ^ 2 * c) = ε * (2 * c * Real.negMulLog ε + ε * Real.negMulLog c) := fun ε => by
    rw [Real.negMulLog_mul, pow_two, Real.negMulLog_mul]; ring
  simp only [h]
  rw [hasDerivAt_iff_tendsto_slope]
  have hc : Continuous fun ε : ℝ => 2 * c * Real.negMulLog ε + ε * Real.negMulLog c := by fun_prop
  have h0 := hc.tendsto 0
  simp only [Real.negMulLog_zero, mul_zero, zero_mul, add_zero] at h0
  refine (h0.mono_left nhdsWithin_le_nhds).congr' ?_
  filter_upwards [self_mem_nhdsWithin] with ε hε
  have : ε ≠ 0 := hε
  simp only [slope_def_field, zero_mul, sub_zero]
  field_simp

/-- The squared length of the row `v + ε w` has at `ε = 0` the derivative `2 Re⟨w, v⟩`. -/
lemma hasDerivAt_row (v w : p → ℂ) :
    HasDerivAt (fun ε : ℝ => ∑ b, ‖v b + (ε : ℂ) * w b‖ ^ 2) (2 * ∑ b, (star (w b) * v b).re) 0 := by
  have h : ∀ ε : ℝ, ∑ b, ‖v b + (ε : ℂ) * w b‖ ^ 2 =
      ∑ b, (‖v b‖ ^ 2 + ε * (2 * (star (w b) * v b).re) + ε ^ 2 * ‖w b‖ ^ 2) := fun ε => by
    refine Finset.sum_congr rfl fun b _ => ?_
    simp only [← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Complex.star_def, Complex.mul_re, Complex.conj_re,
      Complex.conj_im, Complex.add_re, Complex.add_im, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im]
    ring
  simp only [h]
  rw [Finset.mul_sum]
  refine HasDerivAt.fun_sum fun b _ => ?_
  have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const (2 * (star (w b) * v b).re)).const_add (‖v b‖ ^ 2)).add
    (((hasDerivAt_id (0 : ℝ)).pow 2).mul_const (‖w b‖ ^ 2))
  refine h1.congr_deriv ?_
  simp

lemma hasDerivAt_negMulLog_comp {f : ℝ → ℝ} {f' : ℝ} (h : HasDerivAt f f' 0) (h0 : f 0 ≠ 0) :
    HasDerivAt (fun ε => Real.negMulLog (f ε)) ((-Real.log (f 0) - 1) * f') 0 :=
  (Real.hasDerivAt_negMulLog h0).comp 0 h

/-- With `t` the squared length of `v`, the function `ε ↦ f(‖v + ε w‖²)`, `f(x) = -x log x`, has at `ε = 0` the derivative
`(-log t - 1) 2 Re⟨w, v⟩`, also for `v = 0`. -/
lemma hasDerivAt_negMulLog_row (v w : p → ℂ) :
    HasDerivAt (fun ε : ℝ => Real.negMulLog (∑ b, ‖v b + (ε : ℂ) * w b‖ ^ 2))
      ((-Real.log (∑ b, ‖v b‖ ^ 2) - 1) * (2 * ∑ b, (star (w b) * v b).re)) 0 := by
  by_cases h : ∑ b, ‖v b‖ ^ 2 = 0
  · have hv : ∀ b, v b = 0 := fun b => by
      simpa using (Finset.sum_eq_zero_iff_of_nonneg fun b _ => by positivity).mp h b (Finset.mem_univ b)
    have h1 := hasDerivAt_negMulLog_sq (∑ b, ‖w b‖ ^ 2)
    simp only [Finset.mul_sum] at h1
    simpa [hv, mul_pow] using h1
  · have h0 : ∑ b, ‖v b + ((0 : ℝ) : ℂ) * w b‖ ^ 2 = ∑ b, ‖v b‖ ^ 2 := by simp
    have h1 := hasDerivAt_negMulLog_comp (hasDerivAt_row v w) (by rwa [h0])
    rwa [h0] at h1

/-! ### The tangent vector -/

variable {α β S T : Type*} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Fintype α] [DecidableEq α]
  [Fintype β]

/-- The vector `g(ψ) = -2 (log τ ⊗ 1) ψ`, where `τ` is Alice's reduced matrix of `ψ` and `log` acts on the eigenvalues
of `τ`, with `log 0 = 0`. In terms of `M = schmidt ψ` it is the vector with the matrix `-2 log(M Mᴴ) M`. -/
noncomputable def entropyTangent (ψ : (S → α × β) → ℂ) : (S → α × β) → ℂ := fun x =>
  (-2 : ℂ) * (cfc Real.log (schmidt ψ * (schmidt ψ)ᴴ) * schmidt ψ) (fun s => (x s).1) (fun s => (x s).2)

lemma schmidt_entropyTangent (ψ : (S → α × β) → ℂ) :
    schmidt (entropyTangent ψ) = (-2 : ℂ) • (cfc Real.log (schmidt ψ * (schmidt ψ)ᴴ) * schmidt ψ) := rfl

/-- **The entropy of entanglement to first order, from above.** Let `ψ` be a unit vector, `η` any vector and `δ > 0`. For
all real `ε` close enough to zero, of either sign,
`cost (ψ + ε η) ≤ cost ψ + ε Re⟨η, g(ψ)⟩ + δ |ε|`, with `g(ψ) = -2 (log τ ⊗ 1) ψ` and `τ` Alice's reduced matrix of `ψ`. The
vector `ψ + ε η` need not have length one. Node ln-density. -/
theorem entanglement_le_tangent {S : Type} [Fintype S] [DecidableEq S] {ψ : (S → α × β) → ℂ} (hψ : normSq ψ = 1)
    (η : (S → α × β) → ℂ) {δ : ℝ} (hδ : 0 < δ) :
    ∀ᶠ ε : ℝ in 𝓝 0, (entanglement α β).cost (ψ + (ε : ℂ) • η) ≤
      (entanglement α β).cost ψ + ε * (star η ⬝ᵥ entropyTangent ψ).re + δ * |ε| := by
  set M := schmidt ψ with hM
  set K := schmidt η with hK
  have hH := isHermitian_mul_conjTranspose_self M
  obtain ⟨U, hU, hU', h⟩ := exists_eq_conj_diagonal hH
  set t := hH.eigenvalues with ht
  have hrow := sum_norm_sq_row hU h
  -- the rows in the fixed basis, and the upper bound `B`
  let r : (S → α) → ℝ → ℝ := fun i ε => ∑ b, ‖(Uᴴ * M) i b + (ε : ℂ) * (Uᴴ * K) i b‖ ^ 2
  let B : ℝ → ℝ := fun ε => ∑ i, Real.negMulLog (r i ε) - Real.negMulLog (∑ i, r i ε)
  let D : (S → α) → ℝ := fun i => 2 * ∑ b, (star ((Uᴴ * K) i b) * (Uᴴ * M) i b).re
  have hmat : ∀ ε : ℝ, Uᴴ * schmidt (ψ + (ε : ℂ) • η) = Uᴴ * M + (ε : ℂ) • (Uᴴ * K) := fun ε => by
    rw [schmidt_add, schmidt_smul, Matrix.mul_add, Matrix.mul_smul]
  have hdiag : ∀ (ε : ℝ) (i : S → α),
      (((Uᴴ * schmidt (ψ + (ε : ℂ) • η)) * (Uᴴ * schmidt (ψ + (ε : ℂ) • η))ᴴ) i i) = (r i ε : ℂ) := fun ε i => by
    rw [hmat, Matrix.mul_apply, Complex.ofReal_sum]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [conjTranspose_apply, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
    rfl
  have hconj : ∀ ε : ℝ, (Uᴴ * schmidt (ψ + (ε : ℂ) • η)) * (Uᴴ * schmidt (ψ + (ε : ℂ) • η))ᴴ =
      Uᴴ * (schmidt (ψ + (ε : ℂ) • η) * (schmidt (ψ + (ε : ℂ) • η))ᴴ) * Uᴴᴴ := fun ε => by
    rw [conjTranspose_mul]; simp only [Matrix.mul_assoc]
  have hnorm : ∀ ε : ℝ, normSq (ψ + (ε : ℂ) • η) = ∑ i, r i ε := fun ε => by
    apply Complex.ofReal_injective
    rw [← trace_schmidt, Complex.ofReal_sum, ← Finset.sum_congr rfl fun i _ => hdiag ε i]
    change _ = Matrix.trace _
    rw [hconj, conjTranspose_conjTranspose, trace_mul_comm (Uᴴ * _) U, ← Matrix.mul_assoc, hU', Matrix.one_mul]
  have hle : ∀ ε : ℝ, (entanglement α β).cost (ψ + (ε : ℂ) • η) ≤ B ε := fun ε => by
    rw [entanglement_cost, hnorm]
    refine sub_le_sub_right ?_ _
    rw [← entropy_conj (U := Uᴴ) (by rw [conjTranspose_conjTranspose, hU']), ← hconj]
    refine (entropy_le_diag (posSemidef_self_mul_conjTranspose _)).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl fun i _ => by rw [hdiag, Complex.ofReal_re]
  have hr0 : ∀ i, r i 0 = t i := fun i => by simpa [r] using hrow i
  have hsum : ∑ i, t i = 1 := by
    have := hnorm 0
    simp only [hr0, Complex.ofReal_zero, zero_smul, add_zero, hψ] at this
    exact this.symm
  have hB0 : B 0 = (entanglement α β).cost ψ := by
    simp only [B, hr0, hsum]
    rw [entanglement_cost, hψ, entropy_eq_sum hH]
  -- the derivative of `B` at zero
  have hderiv : HasDerivAt B (∑ i, (-Real.log (t i) - 1) * D i - (-Real.log 1 - 1) * ∑ i, D i) 0 := by
    refine HasDerivAt.sub (HasDerivAt.fun_sum fun i _ => ?_) ?_
    · have := hasDerivAt_negMulLog_row (fun b => (Uᴴ * M) i b) (fun b => (Uᴴ * K) i b)
      rwa [hrow i] at this
    · have h1 : HasDerivAt (fun ε => ∑ i, r i ε) (∑ i, D i) 0 :=
        HasDerivAt.fun_sum fun i _ => hasDerivAt_row (fun b => (Uᴴ * M) i b) (fun b => (Uᴴ * K) i b)
      have h0 : ∑ i, r i 0 = 1 := by simp only [hr0, hsum]
      have h2 := hasDerivAt_negMulLog_comp h1 (by rw [h0]; exact one_ne_zero)
      rwa [h0] at h2
  have hinner : (star η ⬝ᵥ entropyTangent ψ).re =
      ∑ i, (-Real.log (t i) - 1) * D i - (-Real.log 1 - 1) * ∑ i, D i := by
    have h1 : star η ⬝ᵥ entropyTangent ψ = (Kᴴ * ((-2 : ℂ) • (cfc Real.log (M * Mᴴ) * M))).trace := by
      rw [dotProduct, ← sum_schmidt, Finset.sum_comm]
      rfl
    have h2 : Kᴴ * ((-2 : ℂ) • (cfc Real.log (M * Mᴴ) * M)) =
        (-2 : ℂ) • ((Uᴴ * K)ᴴ * (diagonal (fun i => (Real.log (t i) : ℂ)) * (Uᴴ * M))) := by
      rw [h, cfc_conj_diagonal hU, Matrix.mul_smul, conjTranspose_mul, conjTranspose_conjTranspose]
      simp only [Matrix.mul_assoc]
    have h3 : ((Uᴴ * K)ᴴ * (diagonal (fun i => (Real.log (t i) : ℂ)) * (Uᴴ * M))).trace =
        ∑ i, (Real.log (t i) : ℂ) * ∑ b, star ((Uᴴ * K) i b) * (Uᴴ * M) i b := by
      simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply (M := (Uᴴ * K)ᴴ), diagonal_mul, conjTranspose_apply,
        Finset.mul_sum]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun b _ => by ring
    rw [h1, h2, trace_smul, h3, smul_eq_mul, Real.log_one, Finset.mul_sum, Finset.mul_sum, Complex.re_sum,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [D]
    rw [← Complex.re_sum]
    have : ((-2 : ℂ) * ((Real.log (t i) : ℂ) * ∑ b, star ((Uᴴ * K) i b) * (Uᴴ * M) i b)) =
        ((-2 * Real.log (t i) : ℝ) : ℂ) * ∑ b, star ((Uᴴ * K) i b) * (Uᴴ * M) i b := by push_cast; ring
    rw [this, Complex.re_ofReal_mul]
    ring
  rw [← hinner, hasDerivAt_iff_isLittleO_nhds_zero] at hderiv
  filter_upwards [hderiv.def hδ] with ε hε
  rw [zero_add, Real.norm_eq_abs, Real.norm_eq_abs, smul_eq_mul, hB0] at hε
  have := (abs_le.mp hε).2
  linarith [hle ε]

/-- `g(ψ ⊗ φ) = g(ψ) ⊗ φ + ψ ⊗ g(φ)`. For unit vectors this is the additivity of the cost, to first order. The identity
itself holds for vectors of any length. Node ln-density. -/
theorem entropyTangent_tens (ψ : (S → α × β) → ℂ) (φ : (T → α × β) → ℂ) :
    entropyTangent (tens ψ φ) = tens (entropyTangent ψ) φ + tens ψ (entropyTangent φ) := by
  have h : schmidt (tens ψ φ) * (schmidt (tens ψ φ))ᴴ =
      ((schmidt ψ * (schmidt ψ)ᴴ) ⊗ₖ (schmidt φ * (schmidt φ)ᴴ)).submatrix (Equiv.sumArrowEquivProdArrow S T α)
        (Equiv.sumArrowEquivProdArrow S T α) := by
    rw [schmidt_tens, conjTranspose_submatrix, submatrix_mul_equiv, conjTranspose_kronecker, mul_kronecker_mul]
  have hH : ((schmidt ψ * (schmidt ψ)ᴴ) ⊗ₖ (schmidt φ * (schmidt φ)ᴴ)).IsHermitian := by
    rw [IsHermitian, conjTranspose_kronecker, isHermitian_mul_conjTranspose_self, isHermitian_mul_conjTranspose_self]
  have key : cfc Real.log (schmidt (tens ψ φ) * (schmidt (tens ψ φ))ᴴ) * schmidt (tens ψ φ) =
      ((cfc Real.log (schmidt ψ * (schmidt ψ)ᴴ) * schmidt ψ) ⊗ₖ schmidt φ +
        schmidt ψ ⊗ₖ (cfc Real.log (schmidt φ * (schmidt φ)ᴴ) * schmidt φ)).submatrix
          (Equiv.sumArrowEquivProdArrow S T α) (Equiv.sumArrowEquivProdArrow S T β) := by
    rw [h, cfc_submatrix hH, schmidt_tens, submatrix_mul_equiv, cfc_log_kronecker_mul]
  funext x
  rw [entropyTangent, key]
  simp only [submatrix_apply, Matrix.add_apply, kroneckerMap_apply, Pi.add_apply, tens, entropyTangent]
  rw [mul_add, ← mul_assoc, mul_left_comm]
  rfl

end ConvexRoofs
