import ConvexRoofs.Basic

/-!
# Vectors of many sites

A *site* is one pair of the paper: a finite set `ι` of basis states. A finite set `S` of sites has the basis states
`x : S → ι`, and a vector of these sites is a function `χ : (S → ι) → ℂ`. The matrix of a pure state is `proj χ`.
For a matrix `ω` on the sites `S`, `site k ω` is the reduced matrix of site `k` (the partial trace over all other
sites), and `density ω` is the average of these reduced matrices.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι S T : Type*}

/-- The matrix `|χ⟩⟨χ|`. -/
def proj {X : Type*} (χ : X → ℂ) : Matrix X X ℂ := vecMulVec χ (star χ)

/-- The tensor product of a vector of the sites `S` and a vector of the sites `T`. -/
def tens (χ : (S → ι) → ℂ) (φ : (T → ι) → ℂ) : (S ⊕ T → ι) → ℂ :=
  fun x => χ (x ∘ Sum.inl) * φ (x ∘ Sum.inr)

/-- The same vector with its sites renamed by `e`. -/
def relabel (e : S ≃ T) (χ : (S → ι) → ℂ) : (T → ι) → ℂ := fun x => χ (x ∘ e)

/-- The reduced matrix of site `k`: the partial trace of `ω` over all other sites. -/
def site [Fintype S] [DecidableEq S] [Fintype ι] [DecidableEq ι] (k : S)
    (ω : Matrix (S → ι) (S → ι) ℂ) : Matrix ι ι ℂ :=
  fun i j => ∑ z : S → ι, if z k = i then ω z (Function.update z k j) else 0

/-- The density: the average of the reduced matrices of the sites. -/
noncomputable def density [Fintype S] [DecidableEq S] [Fintype ι] [DecidableEq ι]
    (ω : Matrix (S → ι) (S → ι) ℂ) : Matrix ι ι ℂ :=
  (Fintype.card S : ℂ)⁻¹ • ∑ k, site k ω

lemma proj_apply {X : Type*} (χ : X → ℂ) (x y : X) : proj χ x y = χ x * star (χ y) := rfl

/-! ### Squared lengths -/

lemma normSq_relabel [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Fintype ι]
    (e : S ≃ T) (χ : (S → ι) → ℂ) : normSq (relabel e χ) = normSq χ := by
  unfold normSq relabel
  exact Fintype.sum_equiv (e.arrowCongr (Equiv.refl ι)).symm _ _ fun x => rfl

lemma normSq_tens [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Fintype ι]
    (χ : (S → ι) → ℂ) (φ : (T → ι) → ℂ) : normSq (tens χ φ) = normSq χ * normSq φ := by
  unfold normSq tens
  rw [Fintype.sum_mul_sum, ← Fintype.sum_prod_type']
  refine Fintype.sum_equiv (Equiv.sumArrowEquivProdArrow S T ι) _ _ fun x => ?_
  simp [mul_pow, Equiv.sumArrowEquivProdArrow]

/-! ### Reduced matrices -/

section site

variable [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Fintype ι] [DecidableEq ι]

lemma site_add (k : S) (ω τ : Matrix (S → ι) (S → ι) ℂ) : site k (ω + τ) = site k ω + site k τ := by
  ext i j
  simp only [site, Matrix.add_apply, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun z _ => by split_ifs <;> simp

lemma site_smul (k : S) (c : ℂ) (ω : Matrix (S → ι) (S → ι) ℂ) : site k (c • ω) = c • site k ω := by
  ext i j
  simp only [site, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun z _ => by split_ifs <;> simp

lemma site_relabel (e : S ≃ T) (k : S) (χ : (S → ι) → ℂ) :
    site (e k) (proj (relabel e χ)) = site k (proj χ) := by
  ext i j
  refine Fintype.sum_equiv (e.arrowCongr (Equiv.refl ι)).symm _ _ fun z => ?_
  have h : Function.update z (e k) j ∘ e = Function.update (z ∘ e) k j := by
    rw [Function.update_comp_eq_of_injective _ e.injective]
  simp [proj_apply, relabel, h, Equiv.arrowCongr, Function.comp_def]

lemma site_tens_inl (k : S) (χ : (S → ι) → ℂ) (φ : (T → ι) → ℂ) :
    site (Sum.inl k) (proj (tens χ φ)) = (normSq φ : ℂ) • site k (proj χ) := by
  ext i j
  simp only [site, Matrix.smul_apply, smul_eq_mul, normSq, Complex.ofReal_sum]
  rw [mul_comm, Fintype.sum_mul_sum, ← Fintype.sum_prod_type']
  refine Fintype.sum_equiv (Equiv.sumArrowEquivProdArrow S T ι) _ _ fun z => ?_
  have h1 : Function.update z (Sum.inl k) j ∘ Sum.inl = Function.update (z ∘ Sum.inl) k j :=
    Function.update_comp_eq_of_injective _ Sum.inl_injective _ _
  have h2 : Function.update z (Sum.inl k) j ∘ Sum.inr = z ∘ Sum.inr :=
    Function.update_comp_eq_of_forall_ne _ _ fun _ => Sum.inr_ne_inl
  have h3 : ((‖φ (z ∘ Sum.inr)‖ ^ 2 : ℝ) : ℂ) = φ (z ∘ Sum.inr) * star (φ (z ∘ Sum.inr)) := by
    rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  change (if z (Sum.inl k) = i then χ (z ∘ Sum.inl) * φ (z ∘ Sum.inr) *
      star (χ (Function.update z (Sum.inl k) j ∘ Sum.inl) * φ (Function.update z (Sum.inl k) j ∘ Sum.inr)) else 0) =
    (if z (Sum.inl k) = i then χ (z ∘ Sum.inl) * star (χ (Function.update (z ∘ Sum.inl) k j)) else 0) *
      ((‖φ (z ∘ Sum.inr)‖ ^ 2 : ℝ) : ℂ)
  rw [h1, h2, h3, star_mul']
  split_ifs
  · ring
  · simp

lemma site_tens_inr (k : T) (χ : (S → ι) → ℂ) (φ : (T → ι) → ℂ) :
    site (Sum.inr k) (proj (tens χ φ)) = (normSq χ : ℂ) • site k (proj φ) := by
  have h : tens χ φ = relabel (Equiv.sumComm T S) (tens φ χ) := by
    ext x; simp [tens, relabel, mul_comm, Function.comp_def]
  rw [h, ← site_tens_inl]
  exact site_relabel (Equiv.sumComm T S) (Sum.inl k) _

end site

end ConvexRoofs
