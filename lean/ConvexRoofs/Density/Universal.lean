import ConvexRoofs.Density.Pure

/-!
# The universal property of the least cost at given density

A family of functions `G T`, one for the states of every finite set `T` of sites, is *extensive* if `G` of a state of `n` blocks is at least
`n` times `G` of the average reduced matrix of the blocks. The least cost at given density is the greatest extensive family that is at most
the cost on pure states. Node ln-density.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- A family `G`, with a real number `G T ω` for every matrix `ω` on every finite set `T` of sites, is *extensive* if
`|S| G(ρ) ≤ G(ω)` for every state `ω` of a nonempty finite set `S` of blocks of the sites `T`, where `ρ` is the average of the reduced
matrices of the blocks. On the right `ω` is read as a state of the sites `S × T`. Node ln-density. -/
def Extensive (G : ∀ (T : Type) [Fintype T] [DecidableEq T], Matrix (T → ι) (T → ι) ℂ → ℝ) : Prop :=
  ∀ (S T : Type) [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Nonempty S] (ω : Matrix (S → T → ι) (S → T → ι) ℂ),
    ω ∈ states (S → T → ι) → Fintype.card S * G T (density ω) ≤ G (S × T) (ungroupMat ω)

/-- Renaming the basis states of a site renames the entries of the reduced matrix. -/
lemma site_submatrix {S ι' : Type*} [Fintype S] [DecidableEq S] [Fintype ι'] [DecidableEq ι'] (e : ι' ≃ ι) (k : S)
    (ω : Matrix (S → ι) (S → ι) ℂ) :
    site k (ω.submatrix (e ∘ ·) (e ∘ ·)) = (site k ω).submatrix e e := by
  ext i j
  refine Fintype.sum_equiv ((Equiv.refl S).arrowCongr e) _ _ fun z => ?_
  have h : e ∘ Function.update z k j = Function.update (e ∘ z) k (e j) := Function.comp_update _ _ _ _
  simp only [Matrix.submatrix_apply, h]
  simp [Equiv.arrowCongr, Function.comp_def]

omit [DecidableEq ι] in
lemma ungroupMat_mem_states {S T : Type*} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] {ω : Matrix (S → T → ι) (S → T → ι) ℂ}
    (h : ω ∈ states (S → T → ι)) : ungroupMat ω ∈ states (S × T → ι) := by
  refine ⟨h.1.submatrix (Equiv.curry S T ι), ?_⟩
  rw [← h.2]
  exact Fintype.sum_equiv (Equiv.curry S T ι) _ _ fun _ => rfl

omit [DecidableEq ι] in
/-- The matrix of a unit vector is a state. -/
lemma proj_mem_states {χ : ι → ℂ} (h : normSq χ = 1) : proj χ ∈ states ι :=
  ⟨posSemidef_vecMulVec_self_star χ, by rw [trace_proj, h, Complex.ofReal_one]⟩

/-- The average of the reduced matrices of a state is a state. -/
lemma density_mem_states {S : Type*} [Fintype S] [DecidableEq S] [Nonempty S] {ω : Matrix (S → ι) (S → ι) ℂ}
    (h : ω ∈ states (S → ι)) : density ω ∈ states ι := by
  have hc : (Fintype.card S : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  refine ⟨(posSemidef_sum _ fun k _ => site_posSemidef k h.1).smul (by positivity), ?_⟩
  rw [density, Matrix.trace_smul, Matrix.trace_sum]
  simp [trace_site, h.2, hc]

namespace AdditiveCost

variable (F : AdditiveCost ι)

variable {F} in
/-- A vector of `m` blocks of the sites `S` is a vector of `m |S|` sites. -/
lemma attainable_of_block {S : Type} [Fintype S] [DecidableEq S] {A : Matrix (S → ι) (S → ι) ℂ} {m : ℕ} {c : ℝ}
    (h : (A, m, c) ∈ (F.block S).attainable) : (∑ s, site s A, m * Fintype.card S, c) ∈ F.attainable := by
  obtain ⟨K, _, _, χ, hχ, hA, hm, hc⟩ := h
  dsimp only at hA hm hc
  refine ⟨K × S, inferInstance, inferInstance, ungroup χ, by rw [normSq_ungroup, hχ], ?_, by simp [hm], hc⟩
  simp only [← hA, site_sum, Fintype.sum_prod_type, proj_ungroup, site_ungroupMat]
  exact Finset.sum_comm

variable {F} in
/-- A vector of blocks of the sites `S × T` is a vector of blocks, each of which consists of `S` blocks of the sites `T`. -/
lemma attainable_block_block {S T : Type} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] {A : Matrix (S → T → ι) (S → T → ι) ℂ}
    {m : ℕ} {c : ℝ} (h : (ungroupMat A, m, c) ∈ (F.block (S × T)).attainable) : (A, m, c) ∈ ((F.block T).block S).attainable := by
  obtain ⟨K, _, _, χ, hχ, hA, hm, hc⟩ := h
  dsimp only at hA hm hc
  let e : (S → T → ι) ≃ (S × T → ι) := (Equiv.curry S T ι).symm
  let χ' : (K → S → T → ι) → ℂ := fun x => χ (e ∘ x)
  refine ⟨K, inferInstance, inferInstance, χ', ?_, ?_, hm, ?_⟩
  · rw [← hχ]
    exact Fintype.sum_equiv ((Equiv.refl K).arrowCongr e) _ _ fun _ => rfl
  · have h1 : ∀ k, site k (proj χ') = (site k (proj χ)).submatrix e e := fun k => site_submatrix e k (proj χ)
    dsimp only
    ext i j
    simp only [h1]
    rw [Matrix.sum_apply]
    simp only [Matrix.submatrix_apply]
    rw [← Matrix.sum_apply, hA]
    rfl
  · rw [← hc]
    exact (F.relabel (Equiv.prodAssoc K S T) (ungroup (ungroup χ'))).symm

/-- **One site against a block.** For a state `ω` of the sites `S`, `|S|` times the least cost per site at the density of `ω` is at most the
least cost per block at the block density `ω`. Node ln-density. -/
theorem card_mul_eStar_density_le {S : Type} [Fintype S] [DecidableEq S] [Nonempty S] {ω : Matrix (S → ι) (S → ι) ℂ}
    (hω : ω ∈ states (S → ι)) : Fintype.card S * F.eStar (density ω) ≤ (F.block S).eStar ω := by
  have hc : (0 : ℝ) < Fintype.card S := by exact_mod_cast Fintype.card_pos
  have hc' : (Fintype.card S : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  refine le_of_forall_gt fun e he => ?_
  obtain ⟨m, c, hm, h, hlt⟩ := exists_attainable_lt hω he
  refine lt_of_le_of_lt ?_ hlt
  have h1 := attainable_of_block h
  have h2 : ((m * Fintype.card S : ℕ) : ℂ) • density ω = ∑ s, site s ((m : ℂ) • ω) := by
    simp only [site_smul, ← Finset.smul_sum]
    rw [density, smul_smul, Nat.cast_mul, mul_assoc, mul_inv_cancel₀ hc', mul_one]
  rw [← h2] at h1
  have h3 := eStar_le_of_attainable (Nat.mul_pos hm Fintype.card_pos) h1
  rw [mul_comm, ← le_div_iff₀ hc]
  rwa [Nat.cast_mul, ← div_div] at h3

/-- **The least cost at given density is extensive.** Node ln-density. -/
theorem extensive_eStar : Extensive (ι := ι) fun T _ _ => (F.block T).eStar := by
  intro S T _ _ _ _ _ ω hω
  refine (card_mul_eStar_density_le (F.block T) hω).trans ?_
  refine le_of_forall_gt fun e he => ?_
  obtain ⟨m, c, hm, h, hlt⟩ := exists_attainable_lt (ungroupMat_mem_states hω) he
  exact (eStar_le_of_attainable hm (attainable_block_block h)).trans_lt hlt

/-- **An extensive family that is at most the cost on pure states is at most the least cost at given density**, for every state of every finite
set of sites. Node ln-density. -/
theorem le_eStar_of_extensive {G : ∀ (T : Type) [Fintype T] [DecidableEq T], Matrix (T → ι) (T → ι) ℂ → ℝ} (hG : Extensive G)
    (hpure : ∀ (T : Type) [Fintype T] [DecidableEq T] (χ : (T → ι) → ℂ), normSq χ = 1 → G T (proj χ) ≤ F.cost χ)
    {T : Type} [Fintype T] [DecidableEq T] {ρ : Matrix (T → ι) (T → ι) ℂ} (hρ : ρ ∈ states (T → ι)) : G T ρ ≤ (F.block T).eStar ρ := by
  obtain ⟨m, c, hm, h⟩ := exists_attainable (F := F.block T) hρ
  have hne : ((m : ℂ) • ρ, m, c) ∈ (F.block T).attainable := h
  rw [eStar]
  refine le_csInf ?_ ?_
  · rw [eStar_set_eq]; exact ⟨_, m, c, hm, hne, rfl⟩
  · rintro _ ⟨n, χ, hn, hχ, hd, rfl⟩
    have : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
    have h1 := hG (Fin n) T (proj χ) (proj_mem_states hχ)
    rw [hd, Fintype.card_fin, ← proj_ungroup] at h1
    rw [le_div_iff₀ (by exact_mod_cast hn), mul_comm]
    exact h1.trans (hpure _ (ungroup χ) (by rw [normSq_ungroup, hχ]))

/-- **The universal property.** The family of the least costs at given density, `T ↦ (F.block T).eStar`, is extensive, it is equal to the cost
on pure states, and it is the greatest such family: every extensive family `G` that is at most the cost on pure states satisfies
`G T ρ ≤ (F.block T).eStar ρ` for every state `ρ` of every finite set `T` of sites. Node ln-density. -/
theorem eStar_universal :
    Extensive (ι := ι) (fun T _ _ => (F.block T).eStar) ∧
    (∀ (T : Type) [Fintype T] [DecidableEq T] (χ : (T → ι) → ℂ), normSq χ = 1 → (F.block T).eStar (proj χ) = F.cost χ) ∧
    ∀ G : ∀ (T : Type) [Fintype T] [DecidableEq T], Matrix (T → ι) (T → ι) ℂ → ℝ, Extensive G →
      (∀ (T : Type) [Fintype T] [DecidableEq T] (χ : (T → ι) → ℂ), normSq χ = 1 → G T (proj χ) ≤ F.cost χ) →
      ∀ (T : Type) [Fintype T] [DecidableEq T] (ρ : Matrix (T → ι) (T → ι) ℂ), ρ ∈ states (T → ι) → G T ρ ≤ (F.block T).eStar ρ :=
  ⟨F.extensive_eStar, fun _ _ _ _ hχ => F.eStar_block_proj hχ, fun _ hG hp _ _ _ _ hρ => F.le_eStar_of_extensive hG hp hρ⟩

end AdditiveCost

end ConvexRoofs
