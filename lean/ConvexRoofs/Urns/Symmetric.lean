import ConvexRoofs.Basic

/-!
# `N` particles, bosons, and averages of one-particle observables

One particle has the state space `ι → ℂ`, `ι` a finite set. A vector of `N` particles is a function `(Fin N → ι) → ℂ`: it gives
an amplitude to every configuration `x`, where `x i` is the label of particle `i`. A state is a density matrix on configurations.

* `tensor B` is the operator that acts with the matrix `B i` on particle `i`; `site A i` acts with `A` on particle `i` alone.
* `avg N A` is the average `Ā = (A_1 + ... + A_N)/N`.
* `condensate N u` is the vector `u ⊗ ... ⊗ u`.
* `IsSymm Ψ`: exchanging particles does not change `Ψ`. `IsBose G`: `G` is a density matrix on the symmetric vectors.
* `density G` is the one-particle density matrix, `tr (density G * A) = tr (G * Ā)`.
-/

open Matrix
open scoped ComplexOrder MatrixOrder

namespace ConvexRoofs

variable {ι : Type*} {N : ℕ}

/-- The product operator `B 0 ⊗ B 1 ⊗ ... ⊗ B (N-1)`. -/
def tensor (B : Fin N → Matrix ι ι ℂ) : Matrix (Fin N → ι) (Fin N → ι) ℂ :=
  fun x y => ∏ i, B i (x i) (y i)

/-- The product vector `v 0 ⊗ v 1 ⊗ ... ⊗ v (N-1)`. -/
def prodVec (v : Fin N → ι → ℂ) : (Fin N → ι) → ℂ := fun x => ∏ i, v i (x i)

/-- All `N` particles in the one state `u`. -/
def condensate (N : ℕ) (u : ι → ℂ) : (Fin N → ι) → ℂ := prodVec fun _ => u

/-- A vector of `N` bosons: it does not change when the particles are permuted. -/
def IsSymm (Ψ : (Fin N → ι) → ℂ) : Prop := ∀ (σ : Equiv.Perm (Fin N)) (x : Fin N → ι), Ψ (x ∘ σ) = Ψ x

/-- A state of `N` bosons: a positive matrix of trace one whose range consists of symmetric vectors
(every column is symmetric). -/
structure IsBose [Fintype ι] (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) : Prop where
  posSemidef : G.PosSemidef
  trace_eq_one : G.trace = 1
  symm : ∀ y, IsSymm fun x => G x y

section operators

variable [DecidableEq ι]

/-- The one-particle operator `A` acting on particle `i`. -/
def site (A : Matrix ι ι ℂ) (i : Fin N) : Matrix (Fin N → ι) (Fin N → ι) ℂ :=
  tensor (Function.update (fun _ => 1) i A)

/-- The average `Ā = (A_1 + ... + A_N)/N` of the observable `A` over the `N` particles. -/
noncomputable def avg (N : ℕ) (A : Matrix ι ι ℂ) : Matrix (Fin N → ι) (Fin N → ι) ℂ :=
  (N : ℂ)⁻¹ • ∑ i, site A i

/-- The one-particle density matrix, averaged over the particles: the entry `(a, b)` sums `G x y` over the configurations `x`, `y`
that agree except at particle `i`, where `x i = a` and `y i = b`. For bosons all particles have the same density
(`IsBose.density_apply`). -/
noncomputable def density [Fintype ι] (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) : Matrix ι ι ℂ :=
  fun a b => (N : ℂ)⁻¹ * ∑ i, ∑ x, if x i = a then G x (Function.update x i b) else 0

end operators

/-- The mean of the observable `X` in the state `G`, `tr (G X)`. -/
noncomputable def mean {κ : Type*} [Fintype κ] (G X : Matrix κ κ ℂ) : ℝ := (G * X).trace.re

/-- The variance of the observable `X` in the state `G`, `tr (G X²) - (tr G X)²`. -/
noncomputable def variance {κ : Type*} [Fintype κ] (G X : Matrix κ κ ℂ) : ℝ := mean G (X * X) - mean G X ^ 2

/-! ### Products of operators -/

section algebra

variable [Fintype ι]

lemma tensor_mul (B C : Fin N → Matrix ι ι ℂ) : tensor B * tensor C = tensor fun i => B i * C i := by
  classical
  ext x y
  simp only [tensor, Matrix.mul_apply, Finset.prod_univ_sum, Fintype.piFinset_univ, Finset.prod_mul_distrib]

lemma tensor_mulVec_prodVec (B : Fin N → Matrix ι ι ℂ) (v : Fin N → ι → ℂ) :
    tensor B *ᵥ prodVec v = prodVec fun i => B i *ᵥ v i := by
  classical
  ext x
  simp only [tensor, prodVec, Matrix.mulVec, dotProduct, Finset.prod_univ_sum, Fintype.piFinset_univ,
    Finset.prod_mul_distrib]

omit [Fintype ι] in
lemma tensor_conjTranspose (B : Fin N → Matrix ι ι ℂ) : (tensor B)ᴴ = tensor fun i => (B i)ᴴ := by
  ext x y; simp [tensor, conjTranspose_apply, star_prod]

omit [Fintype ι] in
lemma tensor_one [DecidableEq ι] : tensor (fun _ : Fin N => (1 : Matrix ι ι ℂ)) = 1 := by
  ext x y
  simp only [tensor, Matrix.one_apply, funext_iff]
  split_ifs with h
  · exact Finset.prod_eq_one fun i _ => by simp [h i]
  · push Not at h
    obtain ⟨i, hi⟩ := h
    exact Finset.prod_eq_zero (Finset.mem_univ i) (by simp [hi])

variable [DecidableEq ι]

/-- `A` acts on particle `i` by changing the label `x i` only. -/
lemma site_mulVec_apply (A : Matrix ι ι ℂ) (i : Fin N) (Ψ : (Fin N → ι) → ℂ) (x : Fin N → ι) :
    (site A i *ᵥ Ψ) x = ∑ b, A (x i) b * Ψ (Function.update x i b) := by
  have h (y : Fin N → ι) : site A i x y * Ψ y =
      ∑ b, if Function.update x i b = y then A (x i) b * Ψ y else 0 := by
    have h1 : site A i x y = A (x i) (y i) * ∏ j ∈ Finset.univ.erase i, (1 : Matrix ι ι ℂ) (x j) (y j) := by
      rw [site, tensor, ← Finset.mul_prod_erase _ _ (Finset.mem_univ i)]
      congr 1
      · simp
      · exact Finset.prod_congr rfl fun j hj => by simp [Finset.ne_of_mem_erase hj]
    by_cases hy : ∀ j ≠ i, x j = y j
    · have h2 : ∀ b, (Function.update x i b = y ↔ b = y i) := fun b => by
        constructor
        · rintro rfl; simp
        · rintro rfl
          ext j
          rcases eq_or_ne j i with rfl | hj
          · simp
          · simp [hj, hy j hj]
      simp only [h2, Finset.sum_ite_eq', Finset.mem_univ, ite_true, h1]
      rw [Finset.prod_eq_one fun j hj => by rw [hy j (Finset.ne_of_mem_erase hj), Matrix.one_apply_eq], mul_one]
    · push Not at hy
      obtain ⟨j, hj, hxy⟩ := hy
      have h3 : ∏ j ∈ Finset.univ.erase i, (1 : Matrix ι ι ℂ) (x j) (y j) = 0 :=
        Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨hj, Finset.mem_univ j⟩) (Matrix.one_apply_ne hxy)
      rw [h1, h3, mul_zero, zero_mul, eq_comm]
      refine Finset.sum_eq_zero fun b _ => ite_eq_right ?_
      rintro rfl
      simp [hj] at hxy
  rw [Matrix.mulVec, dotProduct]
  simp only [h]
  rw [Finset.sum_comm]
  simp

lemma site_mul_site_same (A B : Matrix ι ι ℂ) (i : Fin N) : site A i * site B i = site (A * B) i := by
  rw [site, site, tensor_mul, site]
  congr 1; ext j : 1
  rcases eq_or_ne j i with rfl | hj <;> simp [*]

/-- Operators on different particles: the product acts with `A` on `i` and with `B` on `j`. -/
lemma site_mul_site_of_ne (A B : Matrix ι ι ℂ) {i j : Fin N} (h : i ≠ j) :
    site A i * site B j = tensor (Function.update (Function.update (fun _ => 1) i A) j B) := by
  rw [site, site, tensor_mul]
  congr 1; ext k : 1
  rcases eq_or_ne k j with rfl | hk
  · simp [h.symm]
  · simp [hk]

omit [Fintype ι] in
lemma site_conjTranspose (A : Matrix ι ι ℂ) (i : Fin N) : (site A i)ᴴ = site Aᴴ i := by
  rw [site, tensor_conjTranspose, site]
  congr 1; ext j : 1
  rcases eq_or_ne j i with rfl | hj <;> simp [*]

omit [Fintype ι] in
lemma site_transpose (A : Matrix ι ι ℂ) (i : Fin N) : (site A i)ᵀ = site Aᵀ i := by
  ext x y
  simp only [site, tensor, transpose_apply]
  refine Finset.prod_congr rfl fun j _ => ?_
  rcases eq_or_ne j i with rfl | hj
  · simp
  · simp only [Function.update_of_ne hj, Matrix.one_apply, eq_comm]

omit [Fintype ι] in
lemma site_one (i : Fin N) : site (1 : Matrix ι ι ℂ) i = 1 := by
  rw [site, ← tensor_one]
  congr 1
  exact Function.update_eq_self i (fun _ => (1 : Matrix ι ι ℂ))

/-- Two matrices are equal if they act equally on all vectors. -/
private lemma ext_mulVec {κ : Type*} [Fintype κ] {A B : Matrix κ κ ℂ} (h : ∀ v, A *ᵥ v = B *ᵥ v) : A = B :=
  Matrix.mulVec_injective (funext h)

lemma site_add (A B : Matrix ι ι ℂ) (i : Fin N) : site (A + B) i = site A i + site B i := by
  refine ext_mulVec fun v => funext fun x => ?_
  simp [add_mulVec, site_mulVec_apply, add_mul, Finset.sum_add_distrib]

lemma site_smul (c : ℂ) (A : Matrix ι ι ℂ) (i : Fin N) : site (c • A) i = c • site A i := by
  refine ext_mulVec fun v => funext fun x => ?_
  simp [smul_mulVec, site_mulVec_apply, Finset.mul_sum, mul_assoc]

lemma avg_add (A B : Matrix ι ι ℂ) : avg N (A + B) = avg N A + avg N B := by
  simp [avg, site_add, Finset.sum_add_distrib]

lemma avg_smul (c : ℂ) (A : Matrix ι ι ℂ) : avg N (c • A) = c • avg N A := by
  simp only [avg, site_smul, ← Finset.smul_sum]
  rw [smul_comm]

/-- The average as a linear map. -/
noncomputable def avgLin (N : ℕ) : Matrix ι ι ℂ →ₗ[ℂ] Matrix (Fin N → ι) (Fin N → ι) ℂ where
  toFun := avg N
  map_add' := avg_add
  map_smul' := avg_smul

@[simp] lemma avgLin_apply (A : Matrix ι ι ℂ) : avgLin N A = avg N A := rfl

lemma avg_sub (A B : Matrix ι ι ℂ) : avg N (A - B) = avg N A - avg N B := (avgLin N).map_sub A B

lemma avg_sum {κ : Type*} (s : Finset κ) (A : κ → Matrix ι ι ℂ) : avg N (∑ k ∈ s, A k) = ∑ k ∈ s, avg N (A k) :=
  map_sum (avgLin N) A s

omit [Fintype ι] in
lemma avg_one (hN : N ≠ 0) : avg N (1 : Matrix ι ι ℂ) = 1 := by
  have : (N : ℂ) ≠ 0 := by exact_mod_cast hN
  simp only [avg, site_one, Finset.sum_const, Finset.card_univ, Fintype.card_fin]
  rw [← Nat.cast_smul_eq_nsmul ℂ, smul_smul, inv_mul_cancel₀ this, one_smul]

omit [Fintype ι] in
lemma avg_conjTranspose (A : Matrix ι ι ℂ) : (avg N A)ᴴ = avg N Aᴴ := by
  simp [avg, conjTranspose_smul, conjTranspose_sum, site_conjTranspose]

omit [Fintype ι] in
lemma avg_isHermitian {A : Matrix ι ι ℂ} (hA : A.IsHermitian) : (avg N A).IsHermitian := by
  rw [Matrix.IsHermitian, avg_conjTranspose, hA.eq]

end algebra

/-! ### Symmetric vectors -/

section symmetric

lemma condensate_apply (u : ι → ℂ) (x : Fin N → ι) : condensate N u x = ∏ i, u (x i) := rfl

lemma isSymm_condensate (u : ι → ℂ) : IsSymm (condensate N u) := fun σ x =>
  Equiv.prod_comp σ fun i => u (x i)

/-- The symmetric vectors as a linear subspace. -/
def symmSubmodule (ι : Type*) (N : ℕ) : Submodule ℂ ((Fin N → ι) → ℂ) where
  carrier := {Ψ | IsSymm Ψ}
  add_mem' h h' σ x := by simp [h σ x, h' σ x]
  zero_mem' _ _ := rfl
  smul_mem' c _ h σ x := by simp [h σ x]

@[simp] lemma mem_symmSubmodule {Ψ : (Fin N → ι) → ℂ} : Ψ ∈ symmSubmodule ι N ↔ IsSymm Ψ := Iff.rfl

variable [Fintype ι] [DecidableEq ι]

/-- Averages of one-particle operators send bosons to bosons. -/
lemma IsSymm.avg_mulVec {Ψ : (Fin N → ι) → ℂ} (h : IsSymm Ψ) (A : Matrix ι ι ℂ) : IsSymm (avg N A *ᵥ Ψ) := by
  intro σ x
  have h1 (i : Fin N) (b : ι) : Function.update (x ∘ σ) i b = Function.update x (σ i) b ∘ σ :=
    (Function.update_comp_equiv x σ (σ i) b ▸ by simp)
  simp only [avg, smul_mulVec, sum_mulVec, Pi.smul_apply, Finset.sum_apply, site_mulVec_apply, h1, h σ]
  congr 1
  exact Equiv.sum_comp σ fun i => ∑ b, A (x i) b * Ψ (Function.update x i b)

end symmetric

/-! ### The one-particle density -/

section density

variable [Fintype ι] [DecidableEq ι]

lemma trace_mul_site (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) (A : Matrix ι ι ℂ) (i : Fin N) :
    (G * site A i).trace = ∑ x, ∑ b, G x (Function.update x i b) * A b (x i) := by
  refine Finset.sum_congr rfl fun x _ => ?_
  have h := site_mulVec_apply Aᵀ i (G x) x
  rw [← site_transpose] at h
  simp only [mulVec, dotProduct, transpose_apply] at h
  rw [diag_apply, Matrix.mul_apply]
  simp only [mul_comm (G x _)]
  exact h

/-- The density gives the means of all averages: `tr (ρ A) = tr (G Ā)`. -/
theorem trace_density_mul (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) (A : Matrix ι ι ℂ) :
    (density G * A).trace = (G * avg N A).trace := by
  have h (i : Fin N) : ∑ a, ∑ b, (∑ x, if x i = a then G x (Function.update x i b) else 0) * A b a =
      (G * site A i).trace := by
    simp only [trace_mul_site, Finset.sum_mul, ite_mul, zero_mul]
    simp_rw [Finset.sum_comm (s := Finset.univ (α := ι)) (t := Finset.univ (α := Fin N → ι))]
    simp
  simp only [avg, Matrix.mul_smul, Matrix.trace_smul, Matrix.mul_sum, Matrix.trace_sum, ← h, smul_eq_mul]
  simp only [Matrix.trace, diag_apply, Matrix.mul_apply, density, Finset.mul_sum, Finset.sum_mul, mul_assoc]
  simp_rw [Finset.sum_comm (s := Finset.univ (α := ι)) (t := Finset.univ (α := Fin N))]

lemma mean_density (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) (A : Matrix ι ι ℂ) :
    mean (density G) A = mean G (avg N A) := by
  rw [mean, mean, trace_density_mul]

/-- A positive one-particle observable has a positive average. -/
lemma avg_posSemidef {A : Matrix ι ι ℂ} (hA : A.PosSemidef) : (avg N A).PosSemidef := by
  obtain ⟨B, rfl⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp hA.nonneg
  refine (posSemidef_sum _ fun i _ => ?_).smul (by positivity)
  rw [← site_mul_site_same, star_eq_conjTranspose, ← site_conjTranspose]
  exact posSemidef_conjTranspose_mul_self _

lemma density_posSemidef {G : Matrix (Fin N → ι) (Fin N → ι) ℂ} (hG : G.PosSemidef) : (density G).PosSemidef := by
  have key (A : Matrix ι ι ℂ) (hA : A.PosSemidef) : 0 ≤ (density G * A).trace := by
    obtain ⟨B, hB⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp (avg_posSemidef (N := N) hA).nonneg
    rw [trace_density_mul, hB, ← mul_assoc, trace_mul_comm, ← mul_assoc]
    exact (hG.mul_mul_conjTranspose_same B).trace_nonneg
  have hv (v : ι → ℂ) : star v ⬝ᵥ (density G *ᵥ v) = (density G * vecMulVec v (star v)).trace := by
    rw [mul_vecMulVec, trace_vecMulVec, dotProduct_comm]
  refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun v => ?_
  · have he (a b : ι) : density G a b = (G * avg N (single b a 1)).trace := by
      rw [← trace_density_mul, Matrix.trace_mul_single]; simp
    ext a b
    rw [conjTranspose_apply, he, he, ← trace_conjTranspose, conjTranspose_mul, avg_conjTranspose, hG.1.eq,
      trace_mul_comm]
    simp
  · rw [hv]; exact key _ (posSemidef_vecMulVec_self_star v)

lemma density_trace (hN : N ≠ 0) (G : Matrix (Fin N → ι) (Fin N → ι) ℂ) : (density G).trace = G.trace := by
  rw [← mul_one (density G), trace_density_mul, avg_one hN, mul_one]

omit [DecidableEq ι] in
/-- Permuting the particles on both sides changes nothing. -/
lemma IsBose.symm_symm {G : Matrix (Fin N → ι) (Fin N → ι) ℂ} (hG : IsBose G) (σ : Equiv.Perm (Fin N))
    (x y : Fin N → ι) : G (x ∘ σ) (y ∘ σ) = G x y := by
  have h : G x (y ∘ σ) = G x y := by
    rw [← hG.posSemidef.1.apply, ← hG.posSemidef.1.apply x y]
    exact congrArg star (hG.symm x σ y)
  rw [← h]; exact hG.symm _ σ x

/-- For bosons every particle has the same density matrix: the average in `density` is not needed. -/
theorem IsBose.density_apply {G : Matrix (Fin N → ι) (Fin N → ι) ℂ} (hG : IsBose G) (i : Fin N) (a b : ι) :
    density G a b = ∑ x, if x i = a then G x (Function.update x i b) else 0 := by
  have hN : (N : ℂ) ≠ 0 := by exact_mod_cast (Fin.pos i).ne'
  have h (j : Fin N) : (∑ x, if x j = a then G x (Function.update x j b) else 0) =
      ∑ x, if x i = a then G x (Function.update x i b) else 0 := by
    let σ := Equiv.swap i j
    rw [← Equiv.sum_comp (Equiv.arrowCongr σ (Equiv.refl ι))]
    refine Finset.sum_congr rfl fun x _ => ?_
    have h1 : Equiv.arrowCongr σ (Equiv.refl ι) x = x ∘ σ := rfl
    have h2 : (x ∘ σ) j = x i := by simp [σ]
    have h3 : Function.update (x ∘ σ) j b = Function.update x i b ∘ σ := by
      rw [← Equiv.swap_apply_right i j, Function.update_comp_equiv]; simp [σ]
    rw [h1, h2, h3, hG.symm_symm]
  rw [density, Finset.sum_congr rfl fun j _ => h j, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul, inv_mul_cancel_left₀ hN]

end density

/-! ### Bosonic states as mixtures of symmetric vectors -/

section mixtures

variable [Fintype ι]

/-- A unit symmetric vector gives a state of `N` bosons. -/
lemma isBose_pure {Ψ : (Fin N → ι) → ℂ} (h : IsSymm Ψ) (h1 : normSq Ψ = 1) : IsBose (vecMulVec Ψ (star Ψ)) where
  posSemidef := posSemidef_vecMulVec_self_star Ψ
  trace_eq_one := by
    rw [trace_vecMulVec, ← Complex.ofReal_one, ← h1]
    simp [normSq, dotProduct, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  symm y σ x := by simp [vecMulVec_apply, h σ x]

/-- Every state of `N` bosons is a mixture of pure ones: every family of vectors that prepares it consists of symmetric vectors. -/
theorem IsBose.isSymm_of_cov {κ : Type*} [Fintype κ] {G : Matrix (Fin N → ι) (Fin N → ι) ℂ} (hG : IsBose G)
    {Ψ : κ → (Fin N → ι) → ℂ} (h : cov Ψ = G) (k : κ) : IsSymm (Ψ k) := by
  intro σ x
  have h1 (y : Fin N → ι) : G (x ∘ σ) y = G x y := hG.symm y σ x
  have h2 : ∑ k, ‖Ψ k (x ∘ σ) - Ψ k x‖ ^ 2 = 0 := by
    have h3 : ((∑ k, ‖Ψ k (x ∘ σ) - Ψ k x‖ ^ 2 : ℝ) : ℂ) =
        (G (x ∘ σ) (x ∘ σ) - G x (x ∘ σ)) - (G (x ∘ σ) x - G x x) := by
      simp only [← h, cov_apply, ← Finset.sum_sub_distrib, Complex.ofReal_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj, map_sub, Complex.star_def]
      ring
    rw [h1, h1, sub_self, sub_self, sub_zero] at h3
    exact_mod_cast h3
  rw [Finset.sum_eq_zero_iff_of_nonneg fun _ _ => by positivity] at h2
  simpa [sub_eq_zero] using h2 k (Finset.mem_univ k)

/-- Every state of `N` bosons is a mixture of pure ones. -/
theorem IsBose.exists_cov {G : Matrix (Fin N → ι) (Fin N → ι) ℂ} (hG : IsBose G) :
    ∃ Ψ : (Fin N → ι) → (Fin N → ι) → ℂ, (∀ k, IsSymm (Ψ k)) ∧ cov Ψ = G := by
  classical
  obtain ⟨Ψ, h⟩ := exists_cov_eq hG.posSemidef
  exact ⟨Ψ, hG.isSymm_of_cov h, h⟩

/-- The mean in a mixture is the sum of the means of its members. -/
lemma mean_cov {κ κ' : Type*} [Fintype κ] [Fintype κ'] (ψ : κ' → κ → ℂ) (X : Matrix κ κ ℂ) :
    mean (cov ψ) X = ∑ k, expval X (ψ k) := by
  rw [mean, trace_mul_comm, re_trace_mul_cov]

end mixtures

/-! ### Condensates -/

section condensates

variable [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
lemma normSq_prodVec (v : Fin N → ι → ℂ) : normSq (prodVec v) = ∏ i, normSq (v i) := by
  simp only [normSq, prodVec, norm_prod, ← Finset.prod_pow, Finset.prod_univ_sum, Fintype.piFinset_univ]

omit [DecidableEq ι] in
lemma normSq_condensate (u : ι → ℂ) : normSq (condensate N u) = normSq u ^ N := by
  simp [condensate, normSq_prodVec]

omit [DecidableEq ι] in
lemma star_prodVec_dotProduct (v w : Fin N → ι → ℂ) :
    star (prodVec v) ⬝ᵥ prodVec w = ∏ i, star (v i) ⬝ᵥ w i := by
  simp only [dotProduct, prodVec, Pi.star_apply, star_prod, ← Finset.prod_mul_distrib, Finset.prod_univ_sum,
    Fintype.piFinset_univ]

/-- `A` on particle `i` of a condensate replaces its `i`-th factor by `A u`. -/
lemma site_mulVec_condensate (A : Matrix ι ι ℂ) (i : Fin N) (u : ι → ℂ) :
    site A i *ᵥ condensate N u = prodVec (Function.update (fun _ => u) i (A *ᵥ u)) := by
  rw [site, condensate, tensor_mulVec_prodVec]
  congr 1; ext j : 1
  rcases eq_or_ne j i with rfl | hj <;> simp [*]

/-- In a condensate the average of `A` has the one-particle mean `⟨u|A|u⟩`. -/
lemma expval_avg_condensate (hN : N ≠ 0) (A : Matrix ι ι ℂ) {u : ι → ℂ} (hu : normSq u = 1) :
    expval (avg N A) (condensate N u) = expval A u := by
  have hN' : (N : ℂ) ≠ 0 := by exact_mod_cast hN
  have hu' : star u ⬝ᵥ u = 1 := by
    rw [← Complex.ofReal_one, ← hu]
    simp [normSq, dotProduct, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have h (i : Fin N) : star (condensate N u) ⬝ᵥ (site A i *ᵥ condensate N u) = star u ⬝ᵥ (A *ᵥ u) := by
    rw [site_mulVec_condensate, condensate, star_prodVec_dotProduct, ← Finset.mul_prod_erase _ _ (Finset.mem_univ i),
      Finset.prod_eq_one fun j hj => by simp [Finset.ne_of_mem_erase hj, hu']]
    simp
  rw [expval, avg, smul_mulVec, sum_mulVec, dotProduct_smul, dotProduct_sum]
  simp [h, hN', expval]

end condensates

end ConvexRoofs
