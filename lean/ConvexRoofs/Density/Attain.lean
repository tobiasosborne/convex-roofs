import ConvexRoofs.Density.Cost

/-!
# Reduced matrices of states, and the triples (sum of reduced matrices, number of sites, cost)
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

section site

variable {ι S T : Type*} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
/-- Summing over all `z` and all new values `l` of the site `k` counts every configuration `|ι|` times. -/
lemma sum_sum_update {M : Type*} [AddCommMonoid M] (k : S) (g : (S → ι) → M) :
    ∑ z : S → ι, ∑ l : ι, g (Function.update z k l) = Fintype.card ι • ∑ z, g z := by
  have h : ∑ p : (S → ι) × ι, g (Function.update p.1 k p.2) = ∑ p : (S → ι) × ι, g p.1 := by
    refine Fintype.sum_equiv ⟨fun p => (Function.update p.1 k p.2, p.1 k), fun p => (Function.update p.1 k p.2, p.1 k),
      fun p => by simp, fun p => by simp⟩ _ _ fun p => rfl
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at h
  rw [h, Finset.smul_sum]
  simp

lemma card_smul_site_proj (k : S) (χ : (S → ι) → ℂ) :
    (Fintype.card ι : ℂ) • site k (proj χ) = cov fun z i => χ (Function.update z k i) := by
  ext i j
  have h := sum_sum_update (ι := ι) k
    fun z => if z k = i then proj χ z (Function.update z k j) else 0
  rw [Matrix.smul_apply, site, smul_eq_mul, ← nsmul_eq_mul, ← h, cov_apply]
  refine Finset.sum_congr rfl fun z _ => ?_
  simp [proj_apply]

lemma site_sum {κ : Type*} (s : Finset κ) (k : S) (ω : κ → Matrix (S → ι) (S → ι) ℂ) :
    site k (∑ j ∈ s, ω j) = ∑ j ∈ s, site k (ω j) :=
  map_sum (⟨⟨site k, by ext; simp [site]⟩, site_add k⟩ : Matrix (S → ι) (S → ι) ℂ →+ Matrix ι ι ℂ) ω s

/-- The reduced matrix of a pure state is positive semidefinite. -/
lemma site_proj_posSemidef (k : S) (χ : (S → ι) → ℂ) : (site k (proj χ)).PosSemidef := by
  rcases isEmpty_or_nonempty ι with h | h
  · rw [Subsingleton.elim (site k (proj χ)) 0]; exact PosSemidef.zero
  have hc : (Fintype.card ι : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  have h1 : site k (proj χ) = (Fintype.card ι : ℂ)⁻¹ • cov fun z i => χ (Function.update z k i) := by
    rw [← card_smul_site_proj, smul_smul, inv_mul_cancel₀ hc, one_smul]
  rw [h1]
  exact (cov_posSemidef _).smul (by positivity)

/-- The reduced matrices of a positive semidefinite matrix are positive semidefinite. -/
lemma site_posSemidef (k : S) {ω : Matrix (S → ι) (S → ι) ℂ} (h : ω.PosSemidef) : (site k ω).PosSemidef := by
  obtain ⟨ψ, rfl⟩ := exists_cov_eq h
  rw [cov, site_sum]
  exact posSemidef_sum _ fun j _ => site_proj_posSemidef k (ψ j)

/-- The trace of a reduced matrix is the trace of the whole matrix. -/
lemma trace_site (k : S) (ω : Matrix (S → ι) (S → ι) ℂ) : (site k ω).trace = ω.trace := by
  simp only [Matrix.trace, Matrix.diag, site]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun z _ => ?_
  simp

lemma trace_proj {X : Type*} [Fintype X] (χ : X → ℂ) : (proj χ).trace = (normSq χ : ℂ) := by
  simp only [Matrix.trace, Matrix.diag, proj_apply, normSq, Complex.ofReal_sum]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]

end site

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (F : AdditiveCost ι)

/-- The triples `(∑ k, ρ_k, n, c)` that belong to unit vectors: `ρ_k` the reduced matrices of the sites, `n` the number of sites, `c` the
cost. Tensor products add the triples, so they form an additive monoid. -/
def attainable : AddSubmonoid (Matrix ι ι ℂ × ℕ × ℝ) where
  carrier := {p | ∃ (S : Type) (_ : Fintype S) (_ : DecidableEq S) (χ : (S → ι) → ℂ), normSq χ = 1 ∧
    ∑ k, site k (proj χ) = p.1 ∧ Fintype.card S = p.2.1 ∧ F.cost χ = p.2.2}
  zero_mem' := by
    refine ⟨Empty, inferInstance, inferInstance, fun _ => 1, by simp [normSq], by simp, by simp, ?_⟩
    obtain ⟨C, -, hC⟩ := F.bound
    simpa using hC (S := Empty) fun _ => 1
  add_mem' := by
    rintro ⟨A, n, c⟩ ⟨B, m, d⟩ ⟨S, _, _, χ, hχ, hA, hn, hc⟩ ⟨T, _, _, φ, hφ, hB, hm, hd⟩
    dsimp only at *
    refine ⟨S ⊕ T, inferInstance, inferInstance, ConvexRoofs.tens χ φ, by rw [normSq_tens, hχ, hφ, one_mul], ?_, ?_, ?_⟩
    · simp [Fintype.sum_sum_type, site_tens_inl, site_tens_inr, hχ, hφ, hA, hB]
    · simp [hn, hm]
    · simp [F.tens, hχ, hφ, hc, hd]

variable {F}

lemma posSemidef_of_attainable {A : Matrix ι ι ℂ} {n : ℕ} {c : ℝ} (h : (A, n, c) ∈ F.attainable) : A.PosSemidef := by
  obtain ⟨S, _, _, χ, -, hA, -, -⟩ := h
  rw [← show _ = A from hA]
  exact posSemidef_sum _ fun k _ => site_proj_posSemidef k χ

lemma trace_of_attainable {A : Matrix ι ι ℂ} {n : ℕ} {c : ℝ} (h : (A, n, c) ∈ F.attainable) : A.trace = n := by
  obtain ⟨S, _, _, χ, hχ, hA, hn, -⟩ := h
  rw [← show _ = A from hA, ← show _ = n from hn, Matrix.trace_sum]
  simp [trace_site, trace_proj, hχ]

lemma mem_attainable {S : Type} [Fintype S] [DecidableEq S] {χ : (S → ι) → ℂ} (h : normSq χ = 1) :
    (∑ k, site k (proj χ), Fintype.card S, F.cost χ) ∈ F.attainable :=
  ⟨S, inferInstance, inferInstance, χ, h, rfl, rfl, rfl⟩

end AdditiveCost

end ConvexRoofs
