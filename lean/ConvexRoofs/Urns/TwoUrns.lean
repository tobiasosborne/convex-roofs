import ConvexRoofs.Urns.Squares
import ConvexRoofs.Urns.Pairs

/-!
# The two urns

The cost of a pure state `u` is `f(u) = ∑ k, ⟨u|A k|u⟩²`, and `N ≥ 2` bosons have the one-particle density `ρ`. Draw two particles, measure `A k` on
both, and sum the mean products over `k`. Drawn with replacement, no bosons get below the convex roof of `f` at `ρ`. Drawn without replacement, the best
bosons are at or below it, by at most a term of order `1/N`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] {N : ℕ} {A : κ → Matrix ι ι ℂ} {ρ : Matrix ι ι ℂ}

/-- **Two urns.** For the cost `f(u) = ∑ k, ⟨u|A k|u⟩²`, a state `ρ` and `N ≥ 2` bosons of density `ρ`: the least mean without replacement is at most
the convex roof of `f` at `ρ`, and the mean with replacement is at least the roof, for every state `G` of such bosons. Node `ln-urns`. -/
theorem two_urns (hN : 2 ≤ N) (hA : ∀ k, (A k).IsHermitian) (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    bosonLevel N A ρ ≤ roof (sqCost A) ρ ∧
      ∀ G : Matrix (Fin N → ι) (Fin N → ι) ℂ, IsBose G → density G = ρ → roof (sqCost A) ρ ≤ withReplacement A G :=
  ⟨bosonLevel_le_roof hN hA hρ h1, fun _ hG hd => hd ▸ roof_sqCost_le hA hG⟩

/-- **The gap between the urns.** The least mean without replacement lies below the roof by at most `(tr (ρ ∑ A_k²) - roof)/(N - 1)`. No dimension
enters. Node `ln-urns`. -/
theorem roof_sub_bosonLevel_le (hN : 2 ≤ N) (hA : ∀ k, (A k).IsHermitian) (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    0 ≤ roof (sqCost A) ρ - bosonLevel N A ρ ∧
      roof (sqCost A) ρ - bosonLevel N A ρ ≤ (mean ρ (∑ k, A k * A k) - roof (sqCost A) ρ) / (N - 1) := by
  have h2 := le_bosonLevel (A := A) hN hρ h1 (two_urns hN hA hρ h1).2
  exact ⟨sub_nonneg.mpr (bosonLevel_le_roof hN hA hρ h1), by linarith⟩

omit [DecidableEq ι] in
/-- The numerator of the gap is a mean variance: for every preparation `ψ` of `ρ` by unit vectors `ψ k` with probabilities `p k`,
`tr (ρ ∑ A_k²)` minus the cost of the preparation is `∑ k, p k ∑ l, (⟨A_l²⟩ - ⟨A_l⟩²)`, taken in `ψ k`. Node `ln-urns`. -/
theorem mean_sub_cost_eq {n : ℕ} {p : Fin n → ℝ} {ψ : Fin n → ι → ℂ} (hψ : ∀ k, normSq (ψ k) = 1)
    (hρ : ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = ρ) :
    mean ρ (∑ l, A l * A l) - ∑ k, p k * sqCost A (ψ k) =
      ∑ k, p k * ∑ l, (expval (A l * A l) (ψ k) - expval (A l) (ψ k) ^ 2) := by
  have h (X : Matrix ι ι ℂ) : mean ρ X = ∑ k, p k * expval X (ψ k) := by
    rw [← hρ, mean, Matrix.sum_mul, trace_sum, Complex.re_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [smul_mul, trace_smul, smul_eq_mul, Complex.re_ofReal_mul, trace_mul_comm, mul_vecMulVec, trace_vecMulVec, dotProduct_comm,
      expval]
  have h2 (k : Fin n) : expval (∑ l, A l * A l) (ψ k) = ∑ l, expval (A l * A l) (ψ k) := by
    simp only [expval, sum_mulVec, dotProduct_sum, Complex.re_sum]
  rw [h, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [h2, sqCost_of_normSq_eq_one A (hψ k), ← mul_sub, ← Finset.sum_sub_distrib]

end ConvexRoofs
