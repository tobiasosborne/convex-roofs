import ConvexRoofs.Urns.Chords

/-!
# Three costs are too many

The theorem on two costs (`exists_cov_eq_two_costs`) fails for three. On a qubit take the expectation values of the three Pauli
matrices. A preparation of the maximally mixed state in which they are constant would have them equal to zero, their averages. But the
Bloch vector of a pure state has length one. Text: `explore/book/BOOK.md`, Section 2. Node `ln-core`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

/-- **Three costs are too many.** The maximally mixed state of a qubit has no preparation whose members all have the same expectation
values `a 0`, `a 1`, `a 2` of the three Pauli matrices. -/
theorem no_three_costs : ¬ ∃ (a : Fin 3 → ℝ) (n : ℕ) (ψ : Fin n → Fin 2 → ℂ),
    cov ψ = (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧ ∀ i k, expval (pauli i) (ψ k) = a i * normSq (ψ k) := by
  rintro ⟨a, n, ψ, hψ, h⟩
  have htr : ∑ k, normSq (ψ k) = 1 := by
    rw [← re_trace_cov, hψ]; simp [Matrix.trace_smul]
  -- the constants are the averages, and the averages are zero
  have ha (i) : a i = 0 := by
    have h1 := re_trace_mul_cov (pauli i) ψ
    simp only [h i, ← Finset.mul_sum, htr, mul_one, hψ] at h1
    rw [← h1]
    fin_cases i <;> simp [pauli, Matrix.trace_fin_two]
  have h0 (k) : normSq (ψ k) = 0 := by
    have h1 := sum_expval_pauli_sq (ψ k)
    simp only [h, ha, zero_mul, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, Finset.sum_const_zero] at h1
    exact pow_eq_zero_iff (two_ne_zero) |>.mp h1.symm
  simp [h0] at htr

end ConvexRoofs
