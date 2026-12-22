import ConvexRoofs.Density.Formation

/-!
# The asymptotic cost is a limit
-/

open Matrix Filter Topology
open scoped ComplexOrder

namespace ConvexRoofs

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {F : AdditiveCost ι}

omit [DecidableEq ι] in
/-- Preparations of `ρ^{⊗m}` and `ρ^{⊗n}` by independent vectors prepare `ρ^{⊗(m+n)}`: the roof is subadditive in the number of copies. -/
lemma copies_add_le {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) (m n : ℕ) : F.copies ρ (m + n) ≤ F.copies ρ m + F.copies ρ n := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨a, ψ, hψ, hψc⟩ := exists_cost_lt (F := F.cost) (tpow_mem_states (S := Fin m) hρ).1
    (lt_add_of_pos_right _ (half_pos hε))
  obtain ⟨b, φ, hφ, hφc⟩ := exists_cost_lt (F := F.cost) (tpow_mem_states (S := Fin n) hρ).1
    (lt_add_of_pos_right _ (half_pos hε))
  obtain ⟨C, hC⟩ := bounded_below_cost (F := F) (S := Fin m ⊕ Fin n)
  have h := roof_le_of_bound hC fun p : Fin a × Fin b => ConvexRoofs.tens (ψ p.1) (φ p.2)
  have hcov : cov (fun p : Fin a × Fin b => ConvexRoofs.tens (ψ p.1) (φ p.2)) = tpow (Fin m ⊕ Fin n) ρ := by
    ext x y
    have h1 := congrFun (congrFun hψ (x ∘ Sum.inl)) (y ∘ Sum.inl)
    have h2 := congrFun (congrFun hφ (x ∘ Sum.inr)) (y ∘ Sum.inr)
    simp only [cov_apply, tpow, tprod, Function.comp_apply] at h1 h2 ⊢
    rw [Fintype.prod_sum_type, ← h1, ← h2, Finset.sum_mul_sum, Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
    simp only [ConvexRoofs.tens, star_mul']
    ring
  have hψ1 : ∑ k, normSq (ψ k) = 1 := by
    rw [← re_trace_cov, hψ, (tpow_mem_states hρ).2, Complex.one_re]
  have hφ1 : ∑ k, normSq (φ k) = 1 := by
    rw [← re_trace_cov, hφ, (tpow_mem_states hρ).2, Complex.one_re]
  have hsum : ∑ p : Fin a × Fin b, F.cost (ConvexRoofs.tens (ψ p.1) (φ p.2)) = ∑ k, F.cost (ψ k) + ∑ l, F.cost (φ l) := by
    simp only [F.tens, Finset.sum_add_distrib, Fintype.sum_prod_type]
    simp only [← Finset.sum_mul, ← Finset.mul_sum, hψ1, hφ1, one_mul]
  rw [hcov, hsum, roof_tpow_equiv finSumFinEquiv] at h
  have : F.copies ρ (m + n) ≤ ∑ k, F.cost (ψ k) + ∑ l, F.cost (φ l) := h
  unfold copies at this ⊢
  linarith

/-- The cost per copy of `ρ^{⊗n}` converges, and its limit is the infimum `eCost`. -/
theorem tendsto_copies {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) :
    Tendsto (fun n : ℕ => F.copies ρ n / n) atTop (𝓝 (F.eCost ρ)) := by
  have h : Subadditive (F.copies ρ) := copies_add_le hρ
  have hb : BddBelow (Set.range fun n : ℕ => F.copies ρ n / n) := by
    refine ⟨min 0 (F.eStar ρ), ?_⟩
    rintro _ ⟨n, rfl⟩
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp
    · exact (min_le_right _ _).trans (eStar_le_copies_div hρ hn)
  have := h.tendsto_lim hb
  rwa [Subadditive.lim] at this

end AdditiveCost

end ConvexRoofs
