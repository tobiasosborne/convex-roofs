import ConvexRoofs.Density.Attain

/-!
# Products of states
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι S : Type*} [Fintype S] [DecidableEq S] [Fintype ι] [DecidableEq ι]

/-- The product state `⊗_s ρ_s`, one factor for every site. -/
def tprod (ρ : S → Matrix ι ι ℂ) : Matrix (S → ι) (S → ι) ℂ := fun x y => ∏ s, ρ s (x s) (y s)

/-- The state `ρ^{⊗S}`: one copy of `ρ` for every site. -/
def tpow (S : Type*) [Fintype S] (ρ : Matrix ι ι ℂ) : Matrix (S → ι) (S → ι) ℂ := tprod fun _ : S => ρ

omit [Fintype ι] [DecidableEq ι] in
/-- Independent preparations of the factors prepare the product. -/
lemma tprod_cov {κ : S → Type*} [∀ s, Fintype (κ s)] (ψ : ∀ s, κ s → ι → ℂ) :
    tprod (fun s => cov (ψ s)) = cov fun (k : ∀ s, κ s) (x : S → ι) => ∏ s, ψ s (k s) (x s) := by
  ext x y
  simp only [tprod, cov_apply, Finset.prod_univ_sum, Fintype.piFinset_univ, star_prod, Finset.prod_mul_distrib]

omit [DecidableEq ι] in
lemma tprod_posSemidef {ρ : S → Matrix ι ι ℂ} (h : ∀ s, (ρ s).PosSemidef) : (tprod ρ).PosSemidef := by
  choose ψ hψ using fun s => exists_cov_eq (h s)
  rw [show ρ = fun s => cov (ψ s) from funext fun s => (hψ s).symm, tprod_cov]
  exact cov_posSemidef _

omit [DecidableEq ι] in
lemma trace_tprod (ρ : S → Matrix ι ι ℂ) : (tprod ρ).trace = ∏ s, (ρ s).trace := by
  simp only [Matrix.trace, Matrix.diag, tprod, Finset.prod_univ_sum, Fintype.piFinset_univ]

/-- The reduced matrix of site `k` of a product is the factor `ρ_k`, if the other factors have trace one. -/
lemma site_tprod (k : S) (ρ : S → Matrix ι ι ℂ) (h : ∀ s, s ≠ k → (ρ s).trace = 1) : site k (tprod ρ) = ρ k := by
  ext i j
  set g : S → ι → ℂ := fun s a => if s = k then (if a = i then ρ k i j else 0) else ρ s a a with hg
  have h1 : ∀ z : S → ι, (if z k = i then tprod ρ z (Function.update z k j) else 0) = ∏ s, g s (z s) := by
    intro z
    have h2 : ∀ s ∈ Finset.univ.erase k, g s (z s) = ρ s (z s) (Function.update z k j s) := fun s hs => by
      simp [hg, Finset.ne_of_mem_erase hs]
    rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k), Finset.prod_congr rfl h2, tprod,
      ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k)]
    by_cases hz : z k = i <;> simp [hg, hz]
  have h3 : ∑ z : S → ι, ∏ s, g s (z s) = ∏ s, ∑ a, g s a := by
    rw [Finset.prod_univ_sum, Fintype.piFinset_univ]
  have h4 : ∀ s ∈ Finset.univ.erase k, ∑ a, g s a = 1 := fun s hs => by
    simp only [hg, Finset.ne_of_mem_erase hs, ite_false]
    exact h s (Finset.ne_of_mem_erase hs)
  rw [site, Finset.sum_congr rfl fun z _ => h1 z, h3, ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k),
    Finset.prod_eq_one h4]
  simp [hg]

/-- The density of `ρ^{⊗S}` is `ρ`. -/
lemma density_tpow [Nonempty S] {ρ : Matrix ι ι ℂ} (h : ρ.trace = 1) : density (tpow S ρ) = ρ := by
  have hc : (Fintype.card S : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  simp only [density, tpow, site_tprod _ _ fun _ _ => h, Finset.sum_const, Finset.card_univ]
  rw [← Nat.cast_smul_eq_nsmul ℂ, smul_smul, inv_mul_cancel₀ hc, one_smul]

/-- Every vector is a multiple of a unit vector. -/
lemma exists_unit_smul {X : Type*} [Fintype X] [Nonempty X] (ψ : X → ℂ) :
    ∃ (z : ℂ) (χ : X → ℂ), normSq χ = 1 ∧ ψ = z • χ ∧ ‖z‖ ^ 2 = normSq ψ := by
  classical
  by_cases h : ψ = 0
  · obtain ⟨a⟩ := ‹Nonempty X›
    refine ⟨0, Pi.single a 1, ?_, by simp [h], by simp [h, normSq]⟩
    rw [normSq, Finset.sum_eq_single a] <;> simp +contextual
  · have hp : 0 < normSq ψ := lt_of_le_of_ne (normSq_nonneg ψ) fun h' => h (normSq_eq_zero.1 h'.symm)
    have hs : ‖(Real.sqrt (normSq ψ) : ℂ)‖ ^ 2 = normSq ψ := by
      rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt hp.le]
    have hs0 : (Real.sqrt (normSq ψ) : ℂ) ≠ 0 := by exact_mod_cast (Real.sqrt_pos.2 hp).ne'
    refine ⟨Real.sqrt (normSq ψ), (Real.sqrt (normSq ψ) : ℂ)⁻¹ • ψ, ?_, ?_, hs⟩
    · rw [isCost_normSq, norm_inv, inv_pow, hs, inv_mul_cancel₀ hp.ne']
    · rw [smul_smul, mul_inv_cancel₀ hs0, one_smul]

lemma proj_smul {X : Type*} (z : ℂ) (χ : X → ℂ) : proj (z • χ) = ((‖z‖ ^ 2 : ℝ) : ℂ) • proj χ := by
  ext x y
  rw [Matrix.smul_apply, proj_apply, proj_apply, ← Complex.normSq_eq_norm_sq, ← Complex.mul_conj]
  simp only [Pi.smul_apply, smul_eq_mul, star_mul', Complex.star_def]
  ring

lemma density_sum {κ : Type*} (s : Finset κ) (ω : κ → Matrix (S → ι) (S → ι) ℂ) :
    density (∑ j ∈ s, ω j) = ∑ j ∈ s, density (ω j) := by
  simp only [density, site_sum, Finset.smul_sum]
  exact Finset.sum_comm

lemma density_smul (c : ℂ) (ω : Matrix (S → ι) (S → ι) ℂ) : density (c • ω) = c • density ω := by
  simp only [density, site_smul, ← Finset.smul_sum, smul_comm c]

end ConvexRoofs
