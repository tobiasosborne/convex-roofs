import ConvexRoofs.Density.Limit

/-!
# The asymptotic cost is convex

Expand `(a ρ + b σ)^{⊗N}` site by site. Every term is a product of some copies of `ρ` and some copies of `σ`, and its roof is at most the sum of the
roofs of these copies, which grow linearly in their numbers, up to a constant.
-/

open Matrix Filter Topology
open scoped ComplexOrder

namespace ConvexRoofs

section tprod

variable {ι S : Type*} [Fintype S] [DecidableEq S]

lemma tprod_update_apply (ρ : S → Matrix ι ι ℂ) (k : S) (A : Matrix ι ι ℂ) (x y : S → ι) :
    tprod (Function.update ρ k A) x y = A (x k) (y k) * ∏ s ∈ Finset.univ.erase k, ρ s (x s) (y s) := by
  rw [tprod, ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k), Function.update_self]
  congr 1
  exact Finset.prod_congr rfl fun s hs => by rw [Function.update_of_ne (Finset.ne_of_mem_erase hs)]

/-- A product is linear in each of its factors. -/
lemma tprod_update_add (ρ : S → Matrix ι ι ℂ) (k : S) (A B : Matrix ι ι ℂ) :
    tprod (Function.update ρ k (A + B)) = tprod (Function.update ρ k A) + tprod (Function.update ρ k B) := by
  ext x y
  simp only [Matrix.add_apply, tprod_update_apply, add_mul]

lemma tprod_update_smul (ρ : S → Matrix ι ι ℂ) (k : S) (c : ℂ) (A : Matrix ι ι ℂ) :
    tprod (Function.update ρ k (c • A)) = c • tprod (Function.update ρ k A) := by
  ext x y
  simp only [Matrix.smul_apply, tprod_update_apply, smul_eq_mul, mul_assoc]

end tprod

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] {F : AdditiveCost ι}

/-- The roof is convex: `roof (a ω + b τ) ≤ a roof ω + b roof τ`. -/
lemma roof_mix_le {S : Type} [Fintype S] [DecidableEq S] {ω τ : Matrix (S → ι) (S → ι) ℂ} (hω : ω.PosSemidef) (hτ : τ.PosSemidef)
    {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a + b = 1) :
    roof F.cost ((a : ℂ) • ω + (b : ℂ) • τ) ≤ a * roof F.cost ω + b * roof F.cost τ := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨n, ψ, hψ, h1⟩ := exists_cost_lt (F := F.cost) hω (lt_add_of_pos_right _ hε)
  obtain ⟨m, φ, hφ, h2⟩ := exists_cost_lt (F := F.cost) hτ (lt_add_of_pos_right _ hε)
  obtain ⟨C, hC⟩ := bounded_below_cost (F := F) (S := S)
  have hs : ∀ {c : ℝ}, 0 ≤ c → ‖(√c : ℂ)‖ ^ 2 = c := fun hc => by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt hc]
  have h := roof_le_of_bound hC (Sum.elim (fun k => (√a : ℂ) • ψ k) fun k => (√b : ℂ) • φ k)
  rw [cov_sumElim, cov_smul, cov_smul, hs ha, hs hb, hψ, hφ, Fintype.sum_sum_type] at h
  simp only [Sum.elim_inl, Sum.elim_inr, F.isCost _ _, hs ha, hs hb, ← Finset.mul_sum] at h
  refine h.trans ?_
  calc a * ∑ k, F.cost (ψ k) + b * ∑ k, F.cost (φ k) ≤ a * (roof F.cost ω + ε) + b * (roof F.cost τ + ε) := by gcongr
    _ = _ := by linear_combination ε * hab

/-- Independent preparations: the roof of a product of two product states is at most the sum of the roofs. -/
lemma roof_tprod_sum_le {S T : Type} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] {ρ : S ⊕ T → Matrix ι ι ℂ}
    (hρ : ∀ s, ρ s ∈ states ι) :
    roof F.cost (tprod ρ) ≤ roof F.cost (tprod (ρ ∘ Sum.inl)) + roof F.cost (tprod (ρ ∘ Sum.inr)) := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨a, ψ, hψ, hψc⟩ := exists_cost_lt (F := F.cost) (tprod_posSemidef (ρ := ρ ∘ Sum.inl) fun s => (hρ _).1)
    (lt_add_of_pos_right _ (half_pos hε))
  obtain ⟨b, φ, hφ, hφc⟩ := exists_cost_lt (F := F.cost) (tprod_posSemidef (ρ := ρ ∘ Sum.inr) fun s => (hρ _).1)
    (lt_add_of_pos_right _ (half_pos hε))
  obtain ⟨C, hC⟩ := bounded_below_cost (F := F) (S := S ⊕ T)
  have h := roof_le_of_bound hC fun p : Fin a × Fin b => ConvexRoofs.tens (ψ p.1) (φ p.2)
  have hcov : cov (fun p : Fin a × Fin b => ConvexRoofs.tens (ψ p.1) (φ p.2)) = tprod ρ := by
    ext x y
    have h1 := congrFun (congrFun hψ (x ∘ Sum.inl)) (y ∘ Sum.inl)
    have h2 := congrFun (congrFun hφ (x ∘ Sum.inr)) (y ∘ Sum.inr)
    simp only [cov_apply, tprod, Function.comp_apply] at h1 h2 ⊢
    rw [Fintype.prod_sum_type, ← h1, ← h2, Finset.sum_mul_sum, Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
    simp only [ConvexRoofs.tens, star_mul']
    ring
  have hψ1 : ∑ k, normSq (ψ k) = 1 := by
    rw [← re_trace_cov, hψ, trace_tprod]; simp [(hρ _).2]
  have hφ1 : ∑ k, normSq (φ k) = 1 := by
    rw [← re_trace_cov, hφ, trace_tprod]; simp [(hρ _).2]
  have hsum : ∑ p : Fin a × Fin b, F.cost (ConvexRoofs.tens (ψ p.1) (φ p.2)) = ∑ k, F.cost (ψ k) + ∑ l, F.cost (φ l) := by
    simp only [F.tens, Finset.sum_add_distrib, Fintype.sum_prod_type]
    simp only [← Finset.sum_mul, ← Finset.mul_sum, hψ1, hφ1, one_mul]
  rw [hcov, hsum] at h
  linarith

/-- Renaming the sites of a product state does not raise the roof. -/
lemma roof_tprod_equiv_le {S T : Type} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] (e : S ≃ T) {ρ : T → Matrix ι ι ℂ}
    (hρ : ∀ s, (ρ s).PosSemidef) : roof F.cost (tprod ρ) ≤ roof F.cost (tprod (ρ ∘ e)) := by
  obtain ⟨C, hC⟩ := bounded_below_cost (F := F) (S := T)
  refine le_roof (tprod_posSemidef fun s => hρ _) fun n ψ hψ => ?_
  have h := roof_le_of_bound hC fun k => ConvexRoofs.relabel e (ψ k)
  simp only [F.relabel] at h
  convert h using 2
  ext x y
  have := congrFun (congrFun hψ (x ∘ e)) (y ∘ e)
  rw [cov_apply] at this ⊢
  refine Eq.trans ?_ this.symm
  simp only [tprod, Function.comp_apply]
  exact (Equiv.prod_comp e fun t => ρ t (x t) (y t)).symm

/-- A product of copies of `ρ` (where `f` is true) and of `σ` (where it is false) costs at most as much as the copies of `ρ` and the copies of `σ`
together. -/
lemma roof_tprod_bool_le {S : Type} [Fintype S] [DecidableEq S] {ρ σ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) (hσ : σ ∈ states ι)
    (f : S → Bool) : roof F.cost (tprod fun s => if f s then ρ else σ) ≤
      F.copies ρ (Fintype.card {s // f s = true}) + F.copies σ (Fintype.card {s // ¬ f s = true}) := by
  have hst : ∀ s, (if f s then ρ else σ) ∈ states ι := fun s => by split_ifs <;> assumption
  refine (roof_tprod_equiv_le (Equiv.sumCompl fun s => f s = true) fun s => (hst s).1).trans ?_
  refine (roof_tprod_sum_le fun s => hst _).trans (add_le_add (le_of_eq ?_) (le_of_eq ?_))
  · rw [copies, ← roof_tpow_equiv (Fintype.equivFin _)]
    congr 1
    exact congrArg tprod (funext fun s => by simp [s.2])
  · rw [copies, ← roof_tpow_equiv (Fintype.equivFin _)]
    congr 1
    exact congrArg tprod (funext fun s => by simp [s.2])

variable [DecidableEq ι]

/-- The roof of `ρ^{⊗n}` grows at most linearly, with a rate as close to the asymptotic cost as one likes. -/
lemma exists_copies_le {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) {ε : ℝ} (hε : 0 < ε) :
    ∃ K : ℝ, ∀ n : ℕ, F.copies ρ n ≤ n * (F.eCost ρ + ε) + K := by
  obtain ⟨N, hN⟩ := eventually_atTop.1 ((tendsto_copies (F := F) hρ).eventually (gt_mem_nhds (lt_add_of_pos_right _ hε)))
  refine ⟨∑ n ∈ Finset.range (N + 1), |F.copies ρ n - n * (F.eCost ρ + ε)|, fun n => ?_⟩
  by_cases h : n ∈ Finset.range (N + 1)
  · have h1 := Finset.single_le_sum (f := fun n : ℕ => |F.copies ρ n - n * (F.eCost ρ + ε)|) (fun _ _ => abs_nonneg _) h
    have h2 := le_abs_self (F.copies ρ n - n * (F.eCost ρ + ε))
    linarith
  · have hn : N < n := by simpa [Nat.lt_succ_iff] using h
    have h1 := (div_lt_iff₀ (by exact_mod_cast (Nat.zero_le N).trans_lt hn)).1 (hN n hn.le)
    have h2 : 0 ≤ ∑ n ∈ Finset.range (N + 1), |F.copies ρ n - n * (F.eCost ρ + ε)| := Finset.sum_nonneg fun _ _ => abs_nonneg _
    linarith

/-- **The asymptotic cost is convex.** For the entanglement cost this is due to Donald, Horodecki and Rudolph. -/
theorem eCost_mix_le {ρ σ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) (hσ : σ ∈ states ι) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a + b = 1)
    (hmix : (a : ℂ) • ρ + (b : ℂ) • σ ∈ states ι) :
    F.eCost ((a : ℂ) • ρ + (b : ℂ) • σ) ≤ a * F.eCost ρ + b * F.eCost σ := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨K, hK⟩ := exists_copies_le (F := F) hρ hε
  obtain ⟨L, hL⟩ := exists_copies_le (F := F) hσ hε
  set α := F.eCost ρ + ε with hα
  set β := F.eCost σ + ε with hβ
  set τ := (a : ℂ) • ρ + (b : ℂ) • σ with hτ
  -- the expansion, one site after the other
  have key : ∀ (N : ℕ) (A : Finset (Fin N)) (f : Fin N → Bool),
      roof F.cost (tprod fun s => if s ∈ A then τ else if f s then ρ else σ) ≤
        ∑ s, (if s ∈ A then a * α + b * β else if f s then α else β) + (K + L) := by
    intro N A
    induction A using Finset.induction_on with
    | empty =>
      intro f
      simp only [Finset.notMem_empty, ite_false]
      refine (roof_tprod_bool_le hρ hσ f).trans ((add_le_add (hK _) (hL _)).trans (le_of_eq ?_))
      rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const, Fintype.card_subtype, Fintype.card_subtype]
      simp only [nsmul_eq_mul]
      ring
    | insert k A hk ih =>
      intro f
      have h1 : (fun s => if s ∈ insert k A then τ else if f s then ρ else σ) =
          Function.update (fun s => if s ∈ A then τ else if f s then ρ else σ) k τ := by
        ext1 s
        by_cases hs : s = k
        · subst hs; simp
        · simp [hs]
      have h2 : ∀ v : Bool, Function.update (fun s => if s ∈ A then τ else if f s then ρ else σ) k (if v then ρ else σ) =
          fun s => if s ∈ A then τ else if Function.update f k v s then ρ else σ := by
        intro v
        ext1 s
        by_cases hs : s = k
        · subst hs; simp [hk]
        · simp [hs]
      have hps : ∀ v : Bool, (tprod fun s => if s ∈ A then τ else if Function.update f k v s then ρ else σ).PosSemidef := fun v =>
        tprod_posSemidef fun s => by split_ifs <;> [exact hmix.1; exact hρ.1; exact hσ.1]
      have hs : ∀ v : Bool, ∑ s, (if s ∈ A then a * α + b * β else if Function.update f k v s then α else β) =
          (if v then α else β) + ∑ s ∈ Finset.univ.erase k, (if s ∈ insert k A then a * α + b * β else if f s then α else β) := by
        intro v
        rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ k)]
        congr 1
        · simp [hk]
        · refine Finset.sum_congr rfl fun s hs => ?_
          have := Finset.ne_of_mem_erase hs
          simp [this]
      rw [h1, hτ, tprod_update_add, tprod_update_smul, tprod_update_smul]
      have h3 := h2 true
      have h4 := h2 false
      simp only [ite_true, Bool.false_eq_true, ite_false] at h3 h4
      rw [← hτ, h3, h4]
      refine (roof_mix_le (hps true) (hps false) ha hb hab).trans ?_
      have h5 := ih (Function.update f k true)
      have h6 := ih (Function.update f k false)
      rw [hs] at h5 h6
      rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ k)]
      simp only [ite_true, Bool.false_eq_true, ite_false, Finset.mem_insert_self] at h5 h6 ⊢
      set W := ∑ s ∈ Finset.univ.erase k, (if s ∈ insert k A then a * α + b * β else if f s then α else β)
      calc _ ≤ a * (α + W + (K + L)) + b * (β + W + (K + L)) := by gcongr
        _ = _ := by linear_combination (W + K + L) * hab
  have h1 : ∀ N : ℕ, 0 < N → F.eCost τ ≤ (a * α + b * β) + (K + L) / N := by
    intro N hN
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    have h2 := key N Finset.univ fun _ => true
    simp only [Finset.mem_univ, ite_true, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h2
    have h3 : F.eCost τ ≤ F.copies τ N / N := csInf_le (bddBelow_copies hmix) ⟨N, hN, rfl⟩
    refine h3.trans ?_
    rw [div_le_iff₀ hN', add_mul, div_mul_cancel₀ _ hN'.ne']
    refine (show F.copies τ N ≤ _ from h2).trans (le_of_eq (by ring))
  have h2 : Tendsto (fun N : ℕ => (a * α + b * β) + (K + L) / N) atTop (𝓝 ((a * α + b * β) + 0)) :=
    tendsto_const_nhds.add (tendsto_const_div_atTop_nhds_zero_nat _)
  have h3 := ge_of_tendsto h2 (eventually_atTop.2 ⟨1, fun N hN => h1 N hN⟩)
  refine h3.trans (le_of_eq ?_)
  rw [hα, hβ]
  linear_combination ε * hab

end AdditiveCost

end ConvexRoofs
