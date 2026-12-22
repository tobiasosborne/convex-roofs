import ConvexRoofs.Density.Block

/-!
# One-site observables, and vectors whose density is a pure state

A unit vector of `n` sites whose density is the pure state `|ψ⟩⟨ψ|` is `ψ ⊗ ... ⊗ ψ` up to a phase. So the least cost per site at the
density `|ψ⟩⟨ψ|` is the cost of `ψ`. Node ln-density.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

section act

variable {ι S : Type*} [Fintype S] [DecidableEq S] [Fintype ι] [DecidableEq ι]

/-- The observable `A` of one site, applied to site `k` of a vector: `A_k χ`. -/
def act (k : S) (A : Matrix ι ι ℂ) (χ : (S → ι) → ℂ) : (S → ι) → ℂ :=
  fun z => ∑ j, A (z k) j * χ (Function.update z k j)

/-- **`site` is the partial trace.** The reduced matrix `ρ_k` of site `k` of `χ` satisfies `tr (A ρ_k) = ⟨χ|A_k|χ⟩` for every matrix `A` of one
site, where `A_k` is `A` acting on site `k`. Node ln-density. -/
theorem trace_mul_site (k : S) (A : Matrix ι ι ℂ) (χ : (S → ι) → ℂ) :
    (A * site k (proj χ)).trace = star χ ⬝ᵥ act k A χ := by
  have hl : (A * site k (proj χ)).trace =
      ∑ p : (S → ι) × ι, A p.2 (p.1 k) * (χ p.1 * star (χ (Function.update p.1 k p.2))) := by
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, site, Finset.mul_sum, Fintype.sum_prod_type, proj_apply]
    rw [Finset.sum_comm' (t' := Finset.univ) (s' := fun _ => Finset.univ) (by simp)]
    rw [Finset.sum_congr rfl fun j _ => Finset.sum_comm, Finset.sum_comm]
    refine Finset.sum_congr rfl fun z _ => ?_
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => by simp
  have hr : star χ ⬝ᵥ act k A χ =
      ∑ p : (S → ι) × ι, star (χ p.1) * (A (p.1 k) p.2 * χ (Function.update p.1 k p.2)) := by
    simp only [dotProduct, act, Finset.mul_sum, Fintype.sum_prod_type, Pi.star_apply]
  rw [hl, hr]
  refine Fintype.sum_equiv ⟨fun p => (Function.update p.1 k p.2, p.1 k), fun p => (Function.update p.1 k p.2, p.1 k),
    fun p => by simp, fun p => by simp⟩ _ _ fun p => ?_
  simp only [Equiv.coe_fn_mk, Function.update_self, Function.update_idem, Function.update_eq_self]
  ring

end act

section pure

variable {ι κ : Type*} [Fintype ι]

/-- What is left of `v` after its part along the unit vector `ψ` is removed has squared length `⟨v|(1 - |ψ⟩⟨ψ|)|v⟩`. -/
lemma expval_one_sub_proj [DecidableEq ι] {ψ : ι → ℂ} (hψ : normSq ψ = 1) (v : ι → ℂ) :
    expval (1 - proj ψ) v = normSq (v - (star ψ ⬝ᵥ v) • ψ) := by
  have h1 : ∀ u : ι → ℂ, (normSq u : ℂ) = star u ⬝ᵥ u := fun u => by
    simp only [normSq, dotProduct, Complex.ofReal_sum, Pi.star_apply]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [mul_comm, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have hψ' : star ψ ⬝ᵥ ψ = 1 := by rw [← h1, hψ, Complex.ofReal_one]
  have h2 : star v ⬝ᵥ ψ = star (star ψ ⬝ᵥ v) := by rw [star_dotProduct]
  have h3 : star v ⬝ᵥ ((1 - proj ψ) *ᵥ v) = (normSq (v - (star ψ ⬝ᵥ v) • ψ) : ℂ) := by
    rw [h1, sub_mulVec, one_mulVec, proj, vecMulVec_mulVec]
    simp only [star_sub, star_smul, sub_dotProduct, dotProduct_sub, smul_dotProduct, dotProduct_smul, hψ', h2, op_smul_eq_smul,
      smul_eq_mul]
    ring
  rw [expval, h3, Complex.ofReal_re]

/-- Every member of a preparation of a multiple of a pure state `|ψ⟩⟨ψ|` is a multiple of `ψ`. -/
lemma eq_smul_of_cov_eq_smul_proj [Fintype κ] {ψ : ι → ℂ} (hψ : normSq ψ = 1) {v : κ → ι → ℂ} {c : ℂ}
    (h : cov v = c • proj ψ) (k : κ) : v k = (star ψ ⬝ᵥ v k) • ψ := by
  classical
  have h0 : (1 - proj ψ) * proj ψ = 0 := by
    have : star ψ ⬝ᵥ ψ = 1 := by
      have := trace_proj ψ
      rwa [hψ, proj, trace_vecMulVec, dotProduct_comm, Complex.ofReal_one] at this
    rw [sub_mul, one_mul, proj, vecMulVec_mul_vecMulVec, this, one_smul, sub_self]
  have h1 := re_trace_mul_cov (1 - proj ψ) v
  rw [h, Matrix.mul_smul, h0, smul_zero, Matrix.trace_zero, Complex.zero_re] at h1
  have h2 := (Finset.sum_eq_zero_iff_of_nonneg fun j _ => by
    rw [expval_one_sub_proj hψ]; exact normSq_nonneg _).1 h1.symm k (Finset.mem_univ k)
  rw [expval_one_sub_proj hψ, normSq_eq_zero, sub_eq_zero] at h2
  exact h2

/-- If the reduced matrices of a vector `χ` add up to a multiple of the pure state `|ψ⟩⟨ψ|`, then `χ = |ψ⟩⟨ψ|_k χ` for every site `k`. -/
lemma eq_mul_of_sum_site_eq {S : Type*} [Fintype S] [DecidableEq S] [DecidableEq ι] {ψ : ι → ℂ} (hψ : normSq ψ = 1)
    {χ : (S → ι) → ℂ} {c : ℂ} (h : ∑ k, site k (proj χ) = c • proj ψ) (k : S) (z : S → ι) :
    χ z = ψ (z k) * ∑ j, star (ψ j) * χ (Function.update z k j) := by
  have h1 : cov (fun p : S × (S → ι) => fun i => χ (Function.update p.2 p.1 i)) = ((Fintype.card ι : ℂ) * c) • proj ψ := by
    rw [← smul_smul, ← h, Finset.smul_sum]
    simp only [card_smul_site_proj, cov, Fintype.sum_prod_type]
  have h2 := congrFun (eq_smul_of_cov_eq_smul_proj hψ h1 (k, z)) (z k)
  simp only [Function.update_eq_self, Pi.smul_apply, smul_eq_mul, dotProduct, Pi.star_apply] at h2
  rw [mul_comm]; exact h2

end pure

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] {F : AdditiveCost ι}

/-- A vector of no sites costs nothing. -/
lemma cost_of_isEmpty {S : Type} [Finite S] [IsEmpty S] (χ : (S → ι) → ℂ) : F.cost χ = 0 := by
  classical
  have := Fintype.ofFinite S
  obtain ⟨C, -, hC⟩ := F.bound
  simpa using hC χ

/-- A vector of `n` sites that is `ψ` on every site, up to a factor, costs `n F(ψ)`, times its squared length. -/
lemma cost_eq_of_factor {ψ : ι → ℂ} (hψ : normSq ψ = 1) (n : ℕ) (χ : (Fin n → ι) → ℂ)
    (h : ∀ k z, χ z = ψ (z k) * ∑ j, star (ψ j) * χ (Function.update z k j)) :
    F.cost χ = n * normSq χ * F.one ψ := by
  classical
  induction n with
  | zero => simp [cost_of_isEmpty]
  | succ n ih =>
    let e : Unit ⊕ Fin n ≃ Fin (n + 1) := (Equiv.sumComm _ _).trans ((Equiv.optionEquivSumPUnit (Fin n)).symm.trans (finSuccEquiv n).symm)
    have el : ∀ u, e (Sum.inl u) = 0 := fun u => by simp [e]
    have er : ∀ k, e (Sum.inr k) = Fin.succ k := fun k => by simp [e]
    set φ : (Fin n → ι) → ℂ := fun y => ∑ j, star (ψ j) * χ (Fin.cons j y) with hφ
    set ψ₁ : (Unit → ι) → ℂ := fun x => ψ (x ()) with hψ₁
    have hχ : χ = ConvexRoofs.relabel e (ConvexRoofs.tens ψ₁ φ) := by
      ext z
      have h1 : z ∘ e ∘ Sum.inr = Fin.tail z := by ext k; simp [er, Fin.tail]
      have h2 : ∀ j, Function.update z 0 j = Fin.cons j (Fin.tail z) := fun j => by
        rw [← Fin.cons_self_tail z, Fin.update_cons_zero, Fin.tail_cons]
      rw [h 0 z]
      simp only [ConvexRoofs.relabel, ConvexRoofs.tens, hφ, hψ₁, Function.comp_assoc, h1, h2]
      simp [el]
    have hn1 : normSq ψ₁ = 1 := by
      rw [← hψ, normSq, normSq]
      exact Fintype.sum_equiv (Equiv.funUnique Unit ι) _ _ fun x => rfl
    have hn : normSq χ = normSq φ := by rw [hχ, normSq_relabel, normSq_tens, hn1, one_mul]
    have hfac : ∀ k z, φ z = ψ (z k) * ∑ j, star (ψ j) * φ (Function.update z k j) := by
      intro k z
      have h1 : ∀ i, χ (Fin.cons i z) = ψ (z k) * ∑ j, star (ψ j) * χ (Fin.cons i (Function.update z k j)) := fun i => by
        have := h k.succ (Fin.cons i z)
        simpa only [Fin.cons_succ, ← Fin.cons_update] using this
      simp only [hφ, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [h1 i, Finset.mul_sum, Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by ring
    have hc : F.cost χ = normSq φ * F.one ψ + n * normSq φ * F.one ψ := by
      conv_lhs => rw [hχ]
      rw [F.relabel, F.tens, hn1, ih φ hfac, one_mul]
      rfl
    rw [hc, hn]
    push_cast
    ring

variable [DecidableEq ι]

variable (F) in
/-- **The least cost at a pure density.** For a unit vector `ψ` of one site, the least cost per site at the density `|ψ⟩⟨ψ|` is the cost of `ψ`:
every unit vector of `n` sites with this density costs exactly `n F(ψ)`. Node ln-density. -/
theorem eStar_proj {ψ : ι → ℂ} (hψ : normSq ψ = 1) : F.eStar (proj ψ) = F.one ψ := by
  have h1 : (proj ψ, 1, F.one ψ) ∈ F.attainable := single_attainable ψ hψ
  refine le_antisymm ?_ ?_
  · have h := eStar_le_of_attainable (F := F) (ρ := proj ψ) (n := 1) (c := F.one ψ) one_pos (by
      simpa using h1)
    simpa using h
  · rw [eStar]
    refine le_csInf ?_ ?_
    · rw [eStar_set_eq]
      exact ⟨_, 1, F.one ψ, one_pos, by simpa using h1, rfl⟩
    · rintro _ ⟨n, χ, hn, hχ, hd, rfl⟩
      have hn' : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
      have hs : ∑ k, site k (proj χ) = (n : ℂ) • proj ψ := by
        rw [← hd, density, Fintype.card_fin, smul_smul, mul_inv_cancel₀ hn', one_smul]
      have hnr : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
      rw [cost_eq_of_factor hψ n χ (eq_mul_of_sum_site_eq hψ hs), hχ, mul_one, mul_div_cancel_left₀ _ hnr]

omit [DecidableEq ι] in
/-- One block of the sites `T`, counted as a single site, costs what the vector costs. -/
lemma block_one {T : Type} [Fintype T] [DecidableEq T] (χ : (T → ι) → ℂ) : (F.block T).one χ = F.cost χ :=
  F.relabel (Equiv.punitProd T).symm χ

variable (F) in
/-- **The least cost of blocks at a pure state.** For a unit vector `χ` of the sites `T`, the least cost per block at the block density `|χ⟩⟨χ|` is
the cost of `χ`. Node ln-density. -/
theorem eStar_block_proj {T : Type} [Fintype T] [DecidableEq T] {χ : (T → ι) → ℂ} (hχ : normSq χ = 1) :
    (F.block T).eStar (proj χ) = F.cost χ := by
  rw [eStar_proj _ hχ, block_one]

end AdditiveCost

end ConvexRoofs
