import ConvexRoofs.Density.Least
import ConvexRoofs.Density.Product

/-!
# Formation, the asymptotic cost, and the least cost at given density
-/

open Matrix Filter Topology
open scoped ComplexOrder

namespace ConvexRoofs

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (F : AdditiveCost ι)

/-- The cost of a vector of a single site. -/
noncomputable def one (ψ : ι → ℂ) : ℝ := F.cost (S := Unit) fun x => ψ (x ())

/-- The convex roof of the cost of a single site. For the entropy of entanglement this is the entanglement of formation `E_F`. -/
noncomputable def formation (ρ : Matrix ι ι ℂ) : ℝ := roof F.one ρ

/-- The convex roof of the cost at `ρ^{⊗n}`: all preparations by vectors of `n` sites. For the entropy of entanglement this is `E_F(ρ^{⊗n})`. -/
noncomputable def copies (ρ : Matrix ι ι ℂ) (n : ℕ) : ℝ := roof (F.cost (S := Fin n)) (tpow (Fin n) ρ)

/-- The asymptotic cost: the infimum of `copies ρ n / n` over `n ≥ 1`. It is also the limit, `tendsto_copies`.
For the entropy of entanglement this is the entanglement cost `E_C`. -/
noncomputable def eCost (ρ : Matrix ι ι ℂ) : ℝ := sInf ((fun n : ℕ => F.copies ρ n / n) '' Set.Ici 1)

variable {F}

/-- **A mixture of vectors is never better than one vector.** Let `ω` be a state of `n` sites. There are unit vectors of many sites with the
same density as `ω` whose cost per site is at most `roof ω / n`, up to an arbitrarily small amount. -/
theorem card_mul_eStar_density_le_roof {S : Type} [Fintype S] [DecidableEq S] [Nonempty S] {ω : Matrix (S → ι) (S → ι) ℂ}
    (hω : ω ∈ states (S → ι)) : Fintype.card S * F.eStar (density ω) ≤ roof F.cost ω := by
  have hc : (0 : ℝ) < Fintype.card S := by exact_mod_cast Fintype.card_pos
  have hc' : (Fintype.card S : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  refine le_roof hω.1 fun n ψ hψ => ?_
  have hne : Nonempty (S → ι) := by
    by_contra h
    rw [not_nonempty_iff] at h
    simpa [Matrix.trace] using hω.2
  choose z χ hχ hzχ hz using fun k => exists_unit_smul (ψ k)
  have hp1 : ∑ k, ‖z k‖ ^ 2 = 1 := by
    simp only [hz]
    rw [← re_trace_cov, hψ, hω.2, Complex.one_re]
  have hρ : density ω = ∑ k, ((‖z k‖ ^ 2 : ℝ) : ℂ) • density (proj (χ k)) := by
    simp only [← density_smul, ← proj_smul, ← hzχ, ← density_sum]
    rw [← hψ]; rfl
  have h := eStar_mix_le (F := F) (fun k => ‖z k‖ ^ 2) (fun k => by positivity) hp1 (fun k => density (proj (χ k)))
    (fun _ => Fintype.card S) (fun k => F.cost (χ k)) (fun _ => Fintype.card_pos) fun k => by
      convert mem_attainable (F := F) (hχ k) using 2
      rw [density, smul_smul, mul_inv_cancel₀ hc', one_smul]
  rw [hρ, mul_comm, ← le_div_iff₀ hc, Finset.sum_div]
  refine h.trans (Finset.sum_le_sum fun k _ => ?_)
  rw [hzχ k, F.isCost, mul_div_assoc]

omit [DecidableEq ι] in
lemma tpow_mem_states {S : Type*} [Fintype S] [DecidableEq S] {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) :
    tpow S ρ ∈ states (S → ι) :=
  ⟨tprod_posSemidef fun _ => hρ.1, by rw [tpow, trace_tprod]; simp [hρ.2]⟩

lemma eStar_le_copies_div {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) {n : ℕ} (hn : 0 < n) : F.eStar ρ ≤ F.copies ρ n / n := by
  have : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  have h := card_mul_eStar_density_le_roof (F := F) (tpow_mem_states (S := Fin n) hρ)
  rw [density_tpow hρ.2, Fintype.card_fin] at h
  rwa [le_div_iff₀ (by exact_mod_cast hn), mul_comm]

/-- **The density bounds the cost from below**: `E_*(ρ) ≤ E_C(ρ)`. -/
theorem eStar_le_eCost {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) : F.eStar ρ ≤ F.eCost ρ := by
  refine le_csInf (Set.Nonempty.image _ ⟨1, le_refl (1 : ℕ)⟩) ?_
  rintro _ ⟨n, hn, rfl⟩
  exact eStar_le_copies_div hρ hn

lemma bddBelow_copies {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) :
    BddBelow ((fun n : ℕ => F.copies ρ n / n) '' Set.Ici 1) := by
  refine ⟨F.eStar ρ, ?_⟩
  rintro _ ⟨n, hn, rfl⟩
  exact eStar_le_copies_div hρ hn

omit [DecidableEq ι] in
lemma bounded_below_cost {S : Type} [Fintype S] [DecidableEq S] : ∃ C : ℝ, ∀ χ : (S → ι) → ℂ, -(C * normSq χ) ≤ F.cost χ := by
  obtain ⟨C, -, hC⟩ := F.bound
  exact ⟨C * Fintype.card S, fun χ => (abs_le.1 (hC χ)).1⟩

omit [DecidableEq ι] in
/-- Renaming the sites does not change the roof. -/
lemma roof_tpow_equiv {S T : Type} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] (e : S ≃ T) (ρ : Matrix ι ι ℂ) :
    roof (F.cost (S := S)) (tpow S ρ) = roof (F.cost (S := T)) (tpow T ρ) := by
  have key : ∀ {S T : Type} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] (e : S ≃ T),
      {c | ∃ (n : ℕ) (ψ : Fin n → (S → ι) → ℂ), cov ψ = tpow S ρ ∧ ∑ k, F.cost (ψ k) = c} ⊆
      {c | ∃ (n : ℕ) (ψ : Fin n → (T → ι) → ℂ), cov ψ = tpow T ρ ∧ ∑ k, F.cost (ψ k) = c} := by
    rintro S T _ _ _ _ e c ⟨n, ψ, hψ, hc⟩
    refine ⟨n, fun k => ConvexRoofs.relabel e (ψ k), ?_, by simpa [F.relabel] using hc⟩
    ext x y
    have := congrFun (congrFun hψ (x ∘ e)) (y ∘ e)
    rw [cov_apply] at this ⊢
    refine this.trans ?_
    simp only [tpow, tprod, Function.comp_apply]
    exact Equiv.prod_comp e fun t => ρ (x t) (y t)
  exact congrArg sInf (Set.Subset.antisymm (key e) (key e.symm))

omit [DecidableEq ι] in
lemma copies_one (ρ : Matrix ι ι ℂ) : F.copies ρ 1 = F.formation ρ := by
  have e : Fin 1 ≃ Unit := Equiv.ofUnique _ _
  rw [copies, roof_tpow_equiv e, formation]
  have h : ∀ x y : Unit → ι, tpow Unit ρ x y = ρ (x ()) (y ()) := fun x y => by simp [tpow, tprod]
  refine congrArg sInf (Set.Subset.antisymm ?_ ?_)
  · rintro c ⟨n, ψ, hψ, hc⟩
    refine ⟨n, fun k a => ψ k fun _ => a, ?_, hc⟩
    ext i j
    have := congrFun (congrFun hψ fun _ => i) fun _ => j
    rw [cov_apply] at this ⊢
    rw [this, h]
  · rintro c ⟨n, ψ, hψ, hc⟩
    refine ⟨n, fun k x => ψ k (x ()), ?_, hc⟩
    ext x y
    rw [cov_apply, h, ← hψ, cov_apply]

/-- `E_C(ρ) ≤ E_F(ρ)`. -/
theorem eCost_le_formation {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) : F.eCost ρ ≤ F.formation ρ :=
  csInf_le (bddBelow_copies hρ) ⟨1, le_refl (1 : ℕ), by simp [copies_one]⟩

/-- **If copies are cheaper, some pure state is.** If the asymptotic cost of `ρ` is below its formation, then for some `n ≥ 1` a single unit vector of
`n` sites with density `ρ` costs less than `n` times the formation. (Second half of `bk-onepure`.) -/
theorem exists_vector_of_eCost_lt {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) (h : F.eCost ρ < F.formation ρ) :
    ∃ (n : ℕ) (χ : (Fin n → ι) → ℂ), 0 < n ∧ normSq χ = 1 ∧ density (proj χ) = ρ ∧ F.cost χ < n * F.formation ρ := by
  obtain ⟨n, c, hn, hc, hlt⟩ := exists_attainable_lt hρ ((eStar_le_eCost hρ).trans_lt h)
  have : c / n ∈ {e | ∃ (n : ℕ) (c : ℝ), 0 < n ∧ ((n : ℂ) • ρ, n, c) ∈ F.attainable ∧ c / n = e} := ⟨n, c, hn, hc, rfl⟩
  rw [← eStar_set_eq] at this
  obtain ⟨m, χ, hm, hχ, hd, he⟩ := this
  refine ⟨m, χ, hm, hχ, hd, ?_⟩
  rw [← he, div_lt_iff₀ (by exact_mod_cast hm)] at hlt
  linarith

/-- The least cost at given density is convex. -/
theorem convexOn_eStar : ConvexOn ℝ (states ι) F.eStar := by
  have hsm : ∀ (a : ℝ) (A : Matrix ι ι ℂ), a • A = (a : ℂ) • A := fun a A => by
    ext i j; simp
  refine ⟨?_, ?_⟩
  · rintro x hx y hy a b ha hb hab
    refine ⟨?_, ?_⟩
    · rw [hsm, hsm]
      exact (hx.1.smul (by exact_mod_cast ha)).add (hy.1.smul (by exact_mod_cast hb))
    · rw [hsm, hsm, Matrix.trace_add, Matrix.trace_smul, Matrix.trace_smul, hx.2, hy.2]
      simp only [smul_eq_mul, mul_one]
      exact_mod_cast hab
  · rintro x hx y hy a b ha hb hab
    refine le_of_forall_pos_le_add fun ε hε => ?_
    obtain ⟨n, c, hn, hc, hlt⟩ := exists_attainable_lt hx (lt_add_of_pos_right (F.eStar x) hε)
    obtain ⟨m, d, hm, hd, hlt'⟩ := exists_attainable_lt hy (lt_add_of_pos_right (F.eStar y) hε)
    have h := eStar_mix_le (F := F) ![a, b] (by simp [Fin.forall_fin_two, ha, hb]) (by simpa using hab) ![x, y] ![n, m] ![c, d]
      (by simp [Fin.forall_fin_two, hn, hm]) (by simp [Fin.forall_fin_two, hc, hd])
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one] at h
    rw [hsm, hsm, smul_eq_mul, smul_eq_mul]
    refine h.trans ?_
    calc a * (c / n) + b * (d / m) ≤ a * (F.eStar x + ε) + b * (F.eStar y + ε) := by gcongr
      _ = _ := by linear_combination ε * hab

end AdditiveCost

end ConvexRoofs
