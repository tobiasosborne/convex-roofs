import ConvexRoofs.Density.Product
import ConvexRoofs.Density.Least
import ConvexRoofs.Core.Pairing

/-!
# A completely positive map near `ρ^{⊗I}` that refreshes each site rarely

Node ln-density, steps 2 and 3 of the proof that `E_* = E_C`. Let `ω` be a state of the sites `I` whose reduced matrices are
all equal to `ρ`. For small `t > 0` the state `(1 + t) ρ^{⊗I} - t ω` is the image of `ρ^{⊗I}` under a map `X ↦ ∑ a, K a X (K a)ᴴ`.
If all sites but one are in the state `ρ`, then this map acts on the remaining site as follows: with probability `c t²` the site
is replaced by a fresh `ρ`, and otherwise nothing happens. The matrix `ρ` may be singular.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ### Products of matrices, one factor for every site -/

section tprod

variable {S : Type*} [Fintype S] [DecidableEq S]

omit [DecidableEq ι] in
/-- Products of matrices multiply site by site: `(⊗_s A_s) (⊗_s B_s) = ⊗_s A_s B_s` (node ln-density). -/
lemma tprod_mul (A B : S → Matrix ι ι ℂ) : tprod A * tprod B = tprod fun s => A s * B s := by
  ext x y
  simp only [tprod, Matrix.mul_apply, Finset.prod_univ_sum, Fintype.piFinset_univ, Finset.prod_mul_distrib]

omit [Fintype ι] [DecidableEq ι] [DecidableEq S] in
/-- The adjoint of a product is the product of the adjoints (node ln-density). -/
lemma conjTranspose_tprod (A : S → Matrix ι ι ℂ) : (tprod A)ᴴ = tprod fun s => (A s)ᴴ := by
  ext x y
  simp only [tprod, Matrix.conjTranspose_apply, star_prod]

omit [Fintype ι] [DecidableEq S] in
/-- The product of identity matrices is the identity matrix. -/
lemma tprod_one : tprod (fun _ : S => (1 : Matrix ι ι ℂ)) = 1 := by
  ext x y
  by_cases h : x = y
  · subst h; simp [tprod, Matrix.one_apply_eq]
  · obtain ⟨s, hs⟩ := Function.ne_iff.1 h
    rw [Matrix.one_apply_ne h, tprod]
    exact Finset.prod_eq_zero (Finset.mem_univ s) (Matrix.one_apply_ne hs)

omit [Fintype ι] in
/-- The entries of the matrix `Y` of site `i`, extended by the identity on the other sites. -/
lemma tprod_update_one_apply (i : S) (Y : Matrix ι ι ℂ) (x y : S → ι) :
    tprod (Function.update (fun _ => 1) i Y) x y = if x = Function.update y i (x i) then Y (x i) (y i) else 0 := by
  rw [tprod, ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i), Function.update_self]
  have h : ∀ s ∈ Finset.univ.erase i, Function.update (fun _ => (1 : Matrix ι ι ℂ)) i Y s (x s) (y s) =
      if x s = y s then 1 else 0 := fun s hs => by
    rw [Function.update_of_ne (Finset.ne_of_mem_erase hs), Matrix.one_apply]
  rw [Finset.prod_congr rfl h]
  split_ifs with hx
  · rw [Finset.prod_eq_one, mul_one]
    intro s hs
    rw [ite_eq_left]
    rw [hx, Function.update_of_ne (Finset.ne_of_mem_erase hs)]
  · obtain ⟨s, hs⟩ := Function.ne_iff.1 hx
    have hsi : s ≠ i := by rintro rfl; simp at hs
    rw [Finset.prod_eq_zero (Finset.mem_erase.2 ⟨hsi, Finset.mem_univ s⟩), mul_zero]
    rw [ite_eq_right]
    rwa [Function.update_of_ne hsi] at hs

/-- The reduced matrix of site `i` of `ω Y_i` is the reduced matrix of `ω` times `Y`. -/
lemma site_mul_tprod_update_one (i : S) (ω : Matrix (S → ι) (S → ι) ℂ) (Y : Matrix ι ι ℂ) :
    site i (ω * tprod (Function.update (fun _ => 1) i Y)) = site i ω * Y := by
  have h : ∀ z w, (ω * tprod (Function.update (fun _ => 1) i Y)) z w =
      ∑ l, ω z (Function.update w i l) * Y l (w i) := by
    intro z w
    rw [Matrix.mul_apply]
    symm
    refine Finset.sum_of_injOn (fun l => Function.update w i l) ?_ (by simp) ?_ ?_
    · intro l _ l' _ hl
      simpa using congrFun hl i
    · intro x _ hx
      rw [tprod_update_one_apply, ite_eq_right, mul_zero]
      exact fun hx' => hx ⟨x i, by simp, hx'.symm⟩
    · intro l _
      rw [tprod_update_one_apply]
      simp
  ext a b
  simp only [site, Matrix.mul_apply, h, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun z _ => ?_
  split_ifs <;> simp

/-- The reduced matrix of the adjoint is the adjoint of the reduced matrix. -/
lemma site_conjTranspose (i : S) (ω : Matrix (S → ι) (S → ι) ℂ) : site i ωᴴ = (site i ω)ᴴ := by
  ext a b
  simp only [site, Matrix.conjTranspose_apply, star_sum]
  simp only [apply_ite (star : ℂ → ℂ), star_zero, ← Finset.sum_filter]
  refine Finset.sum_nbij' (fun z => Function.update z i b) (fun z => Function.update z i a) ?_ ?_ ?_ ?_ ?_ <;>
    intro z hz <;> obtain rfl := (Finset.mem_filter.1 hz).2 <;> simp

lemma site_sub (i : S) (ω τ : Matrix (S → ι) (S → ι) ℂ) : site i (ω - τ) = site i ω - site i τ := by
  rw [sub_eq_add_neg, site_add, ← neg_one_smul ℂ τ, site_smul, neg_one_smul, sub_eq_add_neg]

omit [Fintype ι] [DecidableEq ι] in
lemma conjTranspose_tprod_update {ρ : Matrix ι ι ℂ} (hρ : ρᴴ = ρ) (i : S) (X : Matrix ι ι ℂ) :
    (tprod (Function.update (fun _ => ρ) i X))ᴴ = tprod (Function.update (fun _ => ρ) i Xᴴ) := by
  rw [conjTranspose_tprod]
  congr 1
  ext1 s
  rcases eq_or_ne s i with rfl | hs
  · simp
  · simp [Function.update_of_ne hs, hρ]

end tprod

/-! ### Completely positive maps -/

section kraus

variable {X : Type*} [Fintype X] [DecidableEq X]

omit [DecidableEq X] in
/-- A positive semidefinite matrix `C` on pairs of indices gives a family of matrices `K a` with
`(∑ a, K a A (K a)ᴴ) z z' = ∑ w w', C (z, w) (z', w') A w w'` for every matrix `A` (node ln-density). -/
lemma exists_kraus_of_posSemidef {C : Matrix (X × X) (X × X) ℂ} (hC : C.PosSemidef) :
    ∃ K : X × X → Matrix X X ℂ, ∀ (A : Matrix X X ℂ) (z z' : X),
      (∑ a, K a * A * (K a)ᴴ) z z' = ∑ w, ∑ w', C (z, w) (z', w') * A w w' := by
  obtain ⟨ψ, rfl⟩ := exists_cov_eq hC
  refine ⟨fun a => Matrix.of fun z w => ψ a (z, w), fun A z z' => ?_⟩
  simp only [Matrix.sum_apply, Matrix.mul_apply, cov_apply, Finset.sum_mul, Matrix.conjTranspose_apply, Matrix.of_apply]
  rw [Finset.sum_comm]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun w' _ => ?_
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun w _ => Finset.sum_congr rfl fun a _ => by ring

/-- For every matrix `W` and every large `c` the map `A ↦ c tr(A) 1 - W A Wᴴ` is completely positive: it has the form
`A ↦ ∑ a, L a A (L a)ᴴ` (node ln-density). -/
lemma exists_kraus_trace_sub (W : Matrix X X ℂ) :
    ∃ c : ℝ, 0 < c ∧ ∃ L : X × X → Matrix X X ℂ, ∀ A : Matrix X X ℂ,
      ∑ a, L a * A * (L a)ᴴ = (c : ℂ) • A.trace • (1 : Matrix X X ℂ) - W * A * Wᴴ := by
  set w : X × X → ℂ := fun p => W p.1 p.2 with hw
  have hc : 0 < normSq w + 1 := by linarith [normSq_nonneg w]
  have hC : (((normSq w + 1 : ℝ) : ℂ) • (1 : Matrix (X × X) (X × X) ℂ) - vecMulVec w (star w)).PosSemidef := by
    refine .of_dotProduct_mulVec_nonneg ?_ fun x => ?_
    · refine IsHermitian.sub ?_ (posSemidef_vecMulVec_self_star w).isHermitian
      simp [IsHermitian, conjTranspose_smul]
    · have h1 : star x ⬝ᵥ (((normSq w + 1 : ℝ) : ℂ) • (1 : Matrix (X × X) (X × X) ℂ) - vecMulVec w (star w)) *ᵥ x =
          (((normSq w + 1) * normSq x - ‖star w ⬝ᵥ x‖ ^ 2 : ℝ) : ℂ) := by
        have h3 : star x ⬝ᵥ x = (normSq x : ℂ) := by
          simp only [dotProduct, normSq, Complex.ofReal_sum, Pi.star_apply]
          refine Finset.sum_congr rfl fun p _ => ?_
          rw [mul_comm, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
        have h4 : (star w ⬝ᵥ x) * (star x ⬝ᵥ w) = ((‖star w ⬝ᵥ x‖ ^ 2 : ℝ) : ℂ) := by
          rw [star_dotProduct x w, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
        rw [sub_mulVec, smul_mulVec, one_mulVec, vecMulVec_mulVec, dotProduct_sub, dotProduct_smul, dotProduct_smul, h3,
          op_smul_eq_smul, smul_eq_mul, smul_eq_mul, h4]
        push_cast
        ring
      rw [h1]
      have h2 := norm_dotProduct_sq_le w x
      exact_mod_cast (by nlinarith [normSq_nonneg x] : 0 ≤ (normSq w + 1) * normSq x - ‖star w ⬝ᵥ x‖ ^ 2)
  obtain ⟨L, hL⟩ := exists_kraus_of_posSemidef hC
  refine ⟨normSq w + 1, hc, L, fun A => ?_⟩
  ext z z'
  rw [hL]
  simp only [Matrix.sub_apply, Matrix.smul_apply, vecMulVec_apply, smul_eq_mul, sub_mul, Finset.sum_sub_distrib, Pi.star_apply, hw]
  congr 1
  · by_cases h : z = z'
    · subst h
      simp [Matrix.one_apply, Matrix.trace, Finset.mul_sum]
    · simp [h]
  · simp only [Matrix.mul_apply, Finset.sum_mul, Matrix.conjTranspose_apply]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun w' _ => Finset.sum_congr rfl fun w _ => by ring

/-- **Complete positivity.** Let `R` be positive semidefinite and `V = R Z`. There is a constant `c > 0` such that for every real `t` with
`s = c t² ≤ 1/2` the map `Λ(A) = (1 - s) A - (t/2) (V A + A Vᴴ) + s tr(A) R` has the form `A ↦ ∑ a, K a A (K a)ᴴ`. It is the sum of the
completely positive maps `½ (1 - t V) A (1 - t V)ᴴ`, `(½ - s) A` and `s tr(A) R - ½ t² V A Vᴴ` (node ln-density, step 3). -/
lemma exists_kraus_perturbation {R V Z : Matrix X X ℂ} (hR : R.PosSemidef) (hV : V = R * Z) :
    ∃ c : ℝ, 0 < c ∧ ∀ t : ℝ, c * t ^ 2 ≤ 1 / 2 → ∃ (m : ℕ) (K : Fin m → Matrix X X ℂ), ∀ A : Matrix X X ℂ,
      ∑ a, K a * A * (K a)ᴴ = ((1 - c * t ^ 2 : ℝ) : ℂ) • A - ((t / 2 : ℝ) : ℂ) • (V * A + A * Vᴴ) +
        ((c * t ^ 2 : ℝ) : ℂ) • A.trace • R := by
  obtain ⟨ψ, hψ⟩ := exists_cov_eq hR
  rw [cov_eq_mul] at hψ
  set B := (Matrix.of ψ)ᵀ
  obtain ⟨c, hc, L, hL⟩ := exists_kraus_trace_sub (Bᴴ * Z)
  have hBV : B * (Bᴴ * Z) = V := by rw [hV, ← hψ, Matrix.mul_assoc]
  -- a real multiple of a matrix
  have hr : ∀ (r : ℝ) (M A : Matrix X X ℂ), ((r : ℂ) • M) * A * ((r : ℂ) • M)ᴴ = ((r ^ 2 : ℝ) : ℂ) • (M * A * Mᴴ) := by
    intro r M A
    rw [conjTranspose_smul, Matrix.smul_mul, Matrix.smul_mul, Matrix.mul_smul, smul_smul, Complex.star_def, Complex.conj_ofReal,
      ← Complex.ofReal_mul, sq]
  refine ⟨c / 2, half_pos hc, fun t ht => ?_⟩
  have h2 : (√(1 / 2 : ℝ)) ^ 2 = 1 / 2 := Real.sq_sqrt (by norm_num)
  have h3 : (√(1 / 2 - c / 2 * t ^ 2)) ^ 2 = 1 / 2 - c / 2 * t ^ 2 := Real.sq_sqrt (by linarith)
  set K : Unit ⊕ Unit ⊕ (X × X) → Matrix X X ℂ := Sum.elim (fun _ => ((√(1 / 2 : ℝ) : ℝ) : ℂ) • (1 - (t : ℂ) • V))
    (Sum.elim (fun _ => ((√(1 / 2 - c / 2 * t ^ 2) : ℝ) : ℂ) • 1) fun a => ((√(1 / 2 : ℝ) * t : ℝ) : ℂ) • (B * L a)) with hK
  refine ⟨_, K ∘ (Fintype.equivFin _).symm, fun A => ?_⟩
  have h4 : ∑ a, B * L a * A * (B * L a)ᴴ = (c : ℂ) • A.trace • R - V * A * Vᴴ := by
    have h5 : ∀ a, B * L a * A * (B * L a)ᴴ = B * (L a * A * (L a)ᴴ) * Bᴴ := fun a => by
      simp only [conjTranspose_mul, Matrix.mul_assoc]
    simp only [h5]
    rw [← Matrix.sum_mul, ← Matrix.mul_sum, hL, mul_sub, sub_mul, ← hBV, ← hψ]
    simp only [conjTranspose_mul, Matrix.mul_assoc, Matrix.mul_smul, Matrix.smul_mul, Matrix.one_mul]
  have h6 : ∑ a, (K ∘ (Fintype.equivFin _).symm) a * A * ((K ∘ (Fintype.equivFin _).symm) a)ᴴ = ∑ a, K a * A * (K a)ᴴ :=
    Equiv.sum_comp (Fintype.equivFin _).symm fun a => K a * A * (K a)ᴴ
  rw [h6, Fintype.sum_sum_type, Fintype.sum_sum_type]
  simp only [hK, Sum.elim_inl, Sum.elim_inr, hr, ← Finset.smul_sum, h4, mul_pow, h2, h3, Finset.univ_unique, Finset.sum_singleton]
  have h7 : (1 - (t : ℂ) • V) * A * (1 - (t : ℂ) • V)ᴴ = A - (t : ℂ) • (V * A + A * Vᴴ) + ((t ^ 2 : ℝ) : ℂ) • (V * A * Vᴴ) := by
    simp only [conjTranspose_sub, conjTranspose_one, conjTranspose_smul, Complex.star_def, Complex.conj_ofReal, sub_mul, mul_sub,
      Matrix.one_mul, Matrix.mul_one, Matrix.smul_mul, Matrix.mul_smul, smul_smul, smul_add]
    push_cast
    rw [sq]
    abel
  rw [h7, conjTranspose_one, Matrix.one_mul, Matrix.mul_one]
  push_cast
  module

end kraus

/-! ### The support of a state -/

/-- A Hermitian matrix `ρ` has an inverse on its support: a Hermitian `ρ'` that commutes with `ρ` and satisfies `ρ ρ' ρ = ρ`. -/
lemma exists_inverse_on_support {ρ : Matrix ι ι ℂ} (hρ : ρ.IsHermitian) :
    ∃ ρ' : Matrix ι ι ℂ, ρ'ᴴ = ρ' ∧ ρ' * ρ = ρ * ρ' ∧ ρ * ρ' * ρ = ρ := by
  set U := (hρ.eigenvectorUnitary : Matrix ι ι ℂ) with hU
  have h1 : Uᴴ * U = 1 := by
    simpa [star_eq_conjTranspose] using Unitary.coe_star_mul_self hρ.eigenvectorUnitary
  set d : ι → ℂ := fun i => (hρ.eigenvalues i : ℂ) with hd
  have h2 : ρ = U * diagonal d * Uᴴ := by
    conv_lhs => rw [hρ.spectral_theorem]
    rfl
  have h3 : ∀ D E : Matrix ι ι ℂ, U * D * Uᴴ * (U * E * Uᴴ) = U * (D * E) * Uᴴ := fun D E => by
    calc U * D * Uᴴ * (U * E * Uᴴ) = U * D * (Uᴴ * U) * E * Uᴴ := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [h1, Matrix.mul_one, Matrix.mul_assoc U D E]
  refine ⟨U * diagonal (fun i => (d i)⁻¹) * Uᴴ, ?_, ?_, ?_⟩
  · simp [Matrix.conjTranspose_mul, Matrix.mul_assoc, diagonal_conjTranspose, hd, Pi.star_def]
  · rw [h2, h3, h3, diagonal_mul_diagonal, diagonal_mul_diagonal]
    simp only [mul_comm]
  · rw [h2, h3, h3, diagonal_mul_diagonal, diagonal_mul_diagonal]
    congr 3
    ext1 i
    by_cases h : d i = 0 <;> simp [h]

/-- If a positive semidefinite matrix `ω` and a Hermitian projector `p` satisfy `tr ω p = tr ω`, then `ω p = ω`. -/
lemma mul_eq_self_of_trace {X : Type*} [Fintype X] [DecidableEq X] {ω p : Matrix X X ℂ} (hω : ω.PosSemidef)
    (hp : pᴴ = p) (hpp : p * p = p) (h : (ω * p).trace = ω.trace) : ω * p = ω := by
  obtain ⟨ψ, hψ⟩ := exists_cov_eq hω
  rw [cov_eq_mul] at hψ
  set B := (Matrix.of ψ)ᵀ with hB
  have hq : (1 - p) * (1 - p) = 1 - p := by rw [mul_sub, sub_mul, sub_mul, hpp]; simp
  have h1 : (Bᴴ * (1 - p))ᴴ * (Bᴴ * (1 - p)) = (1 - p) * ω * (1 - p) := by
    rw [← hψ]
    simp [Matrix.conjTranspose_mul, hp, Matrix.mul_assoc]
  have h2 : ((Bᴴ * (1 - p))ᴴ * (Bᴴ * (1 - p))).trace = 0 := by
    rw [h1, Matrix.trace_mul_comm, ← Matrix.mul_assoc, hq, Matrix.trace_mul_comm, mul_sub, Matrix.trace_sub, h, mul_one, sub_self]
  have h3 : Bᴴ * (1 - p) = 0 := Matrix.trace_conjTranspose_mul_self_eq_zero_iff.1 h2
  have h4 : ω * (1 - p) = 0 := by rw [← hψ, Matrix.mul_assoc, h3, Matrix.mul_zero]
  rw [mul_sub, mul_one, sub_eq_zero] at h4
  exact h4.symm

section support

variable {S : Type*} [Fintype S] [DecidableEq S]

/-- Let `ω` be positive semidefinite with reduced matrix `ρ` at every site, and `P` a Hermitian projector with `ρ P = ρ`. Then `ω`
is unchanged by `P` at any set `J` of sites. -/
lemma mul_tprod_support {ρ P : Matrix ι ι ℂ} {ω : Matrix (S → ι) (S → ι) ℂ} (hω : ω.PosSemidef) (hsite : ∀ i, site i ω = ρ)
    (hP : Pᴴ = P) (hPP : P * P = P) (hρP : ρ * P = ρ) (J : Finset S) :
    ω * tprod (fun s => if s ∈ J then P else 1) = ω := by
  induction J using Finset.induction_on with
  | empty => simp [tprod_one]
  | insert i J hi ih =>
    have h1 : ω * tprod (Function.update (fun _ => 1) i P) = ω := by
      refine mul_eq_self_of_trace hω ?_ ?_ ?_
      · rw [conjTranspose_tprod_update (by simp), hP]
      · rw [tprod_mul]
        congr 1
        ext1 s
        rcases eq_or_ne s i with rfl | hs
        · simp [hPP]
        · simp [Function.update_of_ne hs]
      · rw [← trace_site i, site_mul_tprod_update_one, hsite, hρP, ← hsite i, trace_site]
    have h2 : tprod (fun s => if s ∈ insert i J then P else 1) =
        tprod (fun s => if s ∈ J then P else 1) * tprod (Function.update (fun _ => 1) i P) := by
      rw [tprod_mul]
      congr 1
      ext1 s
      rcases eq_or_ne s i with rfl | hs
      · simp [hi]
      · simp [hs]
    rw [h2, ← Matrix.mul_assoc, ih, h1]

/-- **The matrix `V`.** Let `ω` be positive semidefinite and `ρ` a state such that every reduced matrix of `ω` is `ρ`. There are matrices `V` and `Z`
with `V ρ^{⊗S} = ω - ρ^{⊗S}` and `V = ρ^{⊗S} Z`, and for every matrix `X` of one site `i` the matrix `V (X_i ⊗ ρ^{⊗(S - i)})` has reduced matrix
zero at the site `i` (node ln-density, step 2). -/
lemma exists_perturbation {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) {ω : Matrix (S → ι) (S → ι) ℂ} (hω : ω.PosSemidef)
    (hsite : ∀ i, site i ω = ρ) :
    ∃ V Z : Matrix (S → ι) (S → ι) ℂ, V * tpow S ρ = ω - tpow S ρ ∧ V = tpow S ρ * Z ∧
      ∀ (i : S) (X : Matrix ι ι ℂ), site i (V * tprod (Function.update (fun _ => ρ) i X)) = 0 := by
  obtain ⟨ρ', h1, h2, h3⟩ := exists_inverse_on_support hρ.1.isHermitian
  have hρH : ρᴴ = ρ := hρ.1.isHermitian
  set P := ρ * ρ' with hPdef
  have hP : Pᴴ = P := by rw [hPdef, conjTranspose_mul, h1, hρH, h2]
  have hPP : P * P = P := by rw [hPdef, ← Matrix.mul_assoc, h3]
  have hρP : ρ * P = ρ := by rw [← h2, ← Matrix.mul_assoc, ← hPdef, h3]
  have hJ := mul_tprod_support hω hsite hP hPP hρP
  have hall : ω * tprod (fun _ : S => P) = ω := by simpa using hJ Finset.univ
  have hall' : tprod (fun _ : S => P) * ω = ω := by
    have h := congrArg conjTranspose hall
    rwa [conjTranspose_mul, conjTranspose_tprod, hω.isHermitian.eq, hP] at h
  refine ⟨ω * tprod (fun _ => ρ') - tprod fun _ => P,
    tprod (fun _ => ρ') * (ω * tprod (fun _ => ρ') - tprod fun _ => P), ?_, ?_, fun i X => ?_⟩
  · rw [tpow, sub_mul, Matrix.mul_assoc, tprod_mul, tprod_mul, h2, h3, hall]
  · rw [tpow, ← Matrix.mul_assoc, tprod_mul, mul_sub, ← Matrix.mul_assoc, hall', tprod_mul, hPP]
  · have h4 : tprod (fun _ : S => ρ') * tprod (Function.update (fun _ => ρ) i X) =
        tprod (fun s => if s ∈ Finset.univ.erase i then P else 1) * tprod (Function.update (fun _ => 1) i (ρ' * X)) := by
      rw [tprod_mul, tprod_mul]
      congr 1
      ext1 s
      rcases eq_or_ne s i with rfl | hs
      · simp
      · simp [hs, h2]
    have h5 : tprod (fun _ : S => P) * tprod (Function.update (fun _ => ρ) i X) = tprod (Function.update (fun _ => ρ) i (P * X)) := by
      rw [tprod_mul]
      congr 1
      ext1 s
      rcases eq_or_ne s i with rfl | hs
      · simp
      · simp [Function.update_of_ne hs, h3]
    rw [sub_mul, Matrix.mul_assoc, h4, ← Matrix.mul_assoc, hJ, h5, site_sub, site_mul_tprod_update_one, hsite,
      site_tprod _ _ fun s hs => by rw [Function.update_of_ne hs]; exact hρ.2]
    simp [hPdef, Matrix.mul_assoc]

/-- **A completely positive map that refreshes each site rarely.** Let `ρ` be a state, possibly singular, and `ω` a state of the sites `I` whose
reduced matrix at every site is `ρ`. There is a constant `c > 0` such that for every `t > 0` with `c t² ≤ 1/2` there are finitely many
matrices `K a` with two properties. First, `∑ a, K a ρ^{⊗I} (K a)ᴴ = (1 + t) ρ^{⊗I} - t ω`. Second, let `X` be any matrix of the site `i`, and let all other
sites be in the state `ρ`. Then the reduced matrix of site `i` after the map `A ↦ ∑ a, K a A (K a)ᴴ` is `(1 - c t²) X + c t² tr(X) ρ`: with
probability `c t²` the site is replaced by a fresh `ρ`, and otherwise nothing happens to it (node ln-density, steps 2 and 3). -/
theorem exists_kraus {I : Type} [Fintype I] [DecidableEq I] {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι)
    {ω : Matrix (I → ι) (I → ι) ℂ} (hω : ω ∈ states (I → ι)) (hsite : ∀ i, site i ω = ρ) :
    ∃ c : ℝ, 0 < c ∧ ∀ t : ℝ, 0 < t → c * t ^ 2 ≤ 1 / 2 →
      ∃ (m : ℕ) (K : Fin m → Matrix (I → ι) (I → ι) ℂ),
        (∑ a, K a * tpow I ρ * (K a)ᴴ = ((1 + t : ℝ) : ℂ) • tpow I ρ - (t : ℂ) • ω) ∧
        ∀ (i : I) (X : Matrix ι ι ℂ),
          site i (∑ a, K a * tprod (Function.update (fun _ => ρ) i X) * (K a)ᴴ) =
            ((1 - c * t ^ 2 : ℝ) : ℂ) • X + ((c * t ^ 2 : ℝ) : ℂ) • (X.trace • ρ) := by
  have hRpos : (tpow I ρ).PosSemidef := tprod_posSemidef fun _ => hρ.1
  have hRtr : (tpow I ρ).trace = 1 := by simp [tpow, trace_tprod, hρ.2]
  obtain ⟨V, Z, hVR, hVZ, hV⟩ := exists_perturbation hρ hω.1 hsite
  obtain ⟨c, hc, H⟩ := exists_kraus_perturbation hRpos hVZ
  refine ⟨c, hc, fun t _ ht => ?_⟩
  obtain ⟨m, K, hK⟩ := H t ht
  refine ⟨m, K, ?_, fun i X => ?_⟩
  · have h1 : tpow I ρ * Vᴴ = ω - tpow I ρ := by
      have h := congrArg conjTranspose hVR
      rwa [conjTranspose_mul, conjTranspose_sub, hRpos.isHermitian.eq, hω.1.isHermitian.eq] at h
    rw [hK, hVR, h1, hRtr]
    push_cast
    module
  · have hne : ∀ s, s ≠ i → (Function.update (fun _ => ρ) i X s).trace = 1 := fun s hs => by
      rw [Function.update_of_ne hs]; exact hρ.2
    have h1 : site i (tprod (Function.update (fun _ => ρ) i X) * Vᴴ) = 0 := by
      have h := congrArg conjTranspose (hV i Xᴴ)
      rwa [← site_conjTranspose, conjTranspose_mul, conjTranspose_tprod_update hρ.1.isHermitian, conjTranspose_conjTranspose,
        conjTranspose_zero] at h
    have h2 : (tprod (Function.update (fun _ => ρ) i X)).trace = X.trace := by
      rw [← trace_site i, site_tprod _ _ hne, Function.update_self]
    have h3 : site i (tpow I ρ) = ρ := site_tprod _ _ fun _ _ => hρ.2
    rw [hK, site_add, site_sub, site_smul, site_smul, site_add, hV, h1, site_smul, site_smul, h2, h3, site_tprod _ _ hne,
      Function.update_self]
    simp

end support

end ConvexRoofs
