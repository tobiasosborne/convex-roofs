import ConvexRoofs.Urns.Symmetric

/-!
# Qubits: Pauli matrices, the Bloch vector, and the total spin of `N` bosons

One particle has the state space `ℂ²`. The three Pauli matrices are `pauli 0`, `pauli 1`, `pauli 2` (`X`, `Y`, `Z`), and the
*Bloch vector* of a matrix `ρ` is the vector of the three means `tr (ρ X)`, `tr (ρ Y)`, `tr (ρ Z)`.

The main result is that the averaged Pauli matrices of `N` bosons have squares that add up to the number `1 + 2/N`
(`IsSymm.sum_avg_pauli_sq`). The reason is one identity for two particles, `X ⊗ X + Y ⊗ Y + Z ⊗ Z = 2 SWAP - 1`
(`sum_pauli_mul_pauli`): bosons do not notice the exchange `SWAP`, so each pair of different particles contributes `2 - 1 = 1`,
and each particle paired with itself contributes `X² + Y² + Z² = 3`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

/-- The Pauli matrices `X`, `Y`, `Z`, numbered `0`, `1`, `2`. -/
def pauli : Fin 3 → Matrix (Fin 2) (Fin 2) ℂ :=
  ![!![0, 1; 1, 0], !![0, -Complex.I; Complex.I, 0], !![1, 0; 0, -1]]

/-- The Bloch vector `(tr (ρ X), tr (ρ Y), tr (ρ Z))` of a 2×2 matrix. -/
noncomputable def bloch (ρ : Matrix (Fin 2) (Fin 2) ℂ) : Fin 3 → ℝ := fun a => mean ρ (pauli a)

lemma pauli_isHermitian (a : Fin 3) : (pauli a).IsHermitian := by
  ext i j
  fin_cases a <;> fin_cases i <;> fin_cases j <;> simp [pauli]

lemma pauli_trace (a : Fin 3) : (pauli a).trace = 0 := by
  fin_cases a <;> simp [pauli, Matrix.trace]

/-- The entries of `X ⊗ X + Y ⊗ Y + Z ⊗ Z = 2 SWAP - 1`. -/
lemma sum_pauli_mul_pauli (s t s' t' : Fin 2) :
    ∑ a, pauli a s s' * pauli a t t' =
      2 * ((if t' = s then 1 else 0) * if s' = t then 1 else 0) - (if s' = s then 1 else 0) * if t' = t then 1 else 0 := by
  fin_cases s <;> fin_cases t <;> fin_cases s' <;> fin_cases t' <;>
    simp [pauli, Fin.sum_univ_three] <;> norm_num

/-- `X² + Y² + Z² = 3`. -/
lemma sum_pauli_sq : ∑ a, pauli a * pauli a = (3 : ℂ) • 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [pauli, Fin.sum_univ_three, Matrix.mul_apply] <;> norm_num

section spin

variable {N : ℕ}

/-- A particle paired with itself: `∑ a, (σ_a)_i (σ_a)_i = 3`. -/
lemma sum_site_pauli_same (i : Fin N) (Ψ : (Fin N → Fin 2) → ℂ) :
    ∑ a, site (pauli a) i *ᵥ (site (pauli a) i *ᵥ Ψ) = (3 : ℂ) • Ψ := by
  have h : ∑ a, site (pauli a * pauli a) i = (3 : ℂ) • (1 : Matrix (Fin N → Fin 2) (Fin N → Fin 2) ℂ) := by
    simp only [Fin.sum_univ_three, ← site_add]
    rw [← Fin.sum_univ_three (fun a => pauli a * pauli a), sum_pauli_sq, site_smul, site_one]
  simp only [mulVec_mulVec, site_mul_site_same, ← sum_mulVec, h, smul_mulVec, one_mulVec]

/-- Two different particles: `∑ a, (σ_a)_i (σ_a)_j = 2 SWAP - 1`, which is `1` on symmetric vectors. -/
lemma sum_site_pauli_of_ne {i j : Fin N} (hij : i ≠ j) {Ψ : (Fin N → Fin 2) → ℂ} (h : IsSymm Ψ) :
    ∑ a, site (pauli a) i *ᵥ (site (pauli a) j *ᵥ Ψ) = Ψ := by
  ext x
  have hswap : Function.update (Function.update x i (x j)) j (x i) = x ∘ Equiv.swap i j := by
    ext k : 1
    rcases eq_or_ne k j with rfl | hk
    · simp
    · rcases eq_or_ne k i with rfl | hk'
      · simp [hij]
      · simp [hk, hk', Equiv.swap_apply_of_ne_of_ne hk' hk]
  have h1 : (∑ a, site (pauli a) i *ᵥ (site (pauli a) j *ᵥ Ψ)) x =
      ∑ b, ∑ c, (∑ a, pauli a (x i) b * pauli a (x j) c) * Ψ (Function.update (Function.update x i b) j c) := by
    simp only [Finset.sum_apply, site_mulVec_apply, Function.update_of_ne hij.symm, Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [Finset.sum_comm]
    simp only [mul_assoc]
  rw [h1]
  simp only [sum_pauli_mul_pauli, sub_mul, Finset.sum_sub_distrib, mul_assoc, ite_mul, one_mul, zero_mul, mul_ite, mul_zero,
    Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  simp [hswap, h (Equiv.swap i j) x]
  ring

/-- **The spin identity.** On a vector of `N` bosons with two states each, the squares of the three averaged Pauli matrices add up
to the number `1 + 2/N`. (The total spin is `N/2`, and `4 (N/2)(N/2+1)/N² = 1 + 2/N`.) Node `ln-urns`. -/
theorem IsSymm.sum_avg_pauli_sq (hN : N ≠ 0) {Ψ : (Fin N → Fin 2) → ℂ} (h : IsSymm Ψ) :
    ∑ a, avg N (pauli a) *ᵥ (avg N (pauli a) *ᵥ Ψ) = (1 + 2 / N : ℂ) • Ψ := by
  have hN' : (N : ℂ) ≠ 0 := by exact_mod_cast hN
  have h1 (i j : Fin N) : ∑ a, site (pauli a) i *ᵥ (site (pauli a) j *ᵥ Ψ) = (1 + if i = j then 2 else 0 : ℂ) • Ψ := by
    rcases eq_or_ne i j with rfl | hij
    · rw [sum_site_pauli_same]; norm_num
    · rw [sum_site_pauli_of_ne hij h, ite_eq_right hij, add_zero, one_smul]
  have h2 : ∑ a, avg N (pauli a) *ᵥ (avg N (pauli a) *ᵥ Ψ) =
      ((N : ℂ)⁻¹ * (N : ℂ)⁻¹) • ∑ i, ∑ j, ∑ a, site (pauli a) i *ᵥ (site (pauli a) j *ᵥ Ψ) := by
    have h3 (a : Fin 3) : avg N (pauli a) *ᵥ (avg N (pauli a) *ᵥ Ψ) =
        ((N : ℂ)⁻¹ * (N : ℂ)⁻¹) • ∑ i, ∑ j, site (pauli a) i *ᵥ (site (pauli a) j *ᵥ Ψ) := by
      simp only [avg, smul_mulVec, sum_mulVec, mulVec_smul, mulVec_sum, ← Finset.smul_sum]
      rw [smul_smul, Finset.sum_comm]
    simp only [h3, ← Finset.smul_sum]
    rw [Finset.sum_comm]
    simp only [Finset.sum_comm (s := Finset.univ (α := Fin 3))]
  rw [h2]
  simp only [h1, ← Finset.sum_smul, smul_smul]
  congr 1
  simp [Finset.sum_add_distrib]
  field_simp

/-- **The spin identity for states.** In every state of `N` bosons with two states each, the mean squares of the three averaged
Pauli matrices add up to `1 + 2/N`, whatever the state. Node `ln-urns`. -/
theorem IsBose.sum_mean_avg_pauli_sq (hN : N ≠ 0) {G : Matrix (Fin N → Fin 2) (Fin N → Fin 2) ℂ} (hG : IsBose G) :
    ∑ a, mean G (avg N (pauli a) * avg N (pauli a)) = 1 + 2 / N := by
  have h : (∑ a, avg N (pauli a) * avg N (pauli a)) * G = (1 + 2 / N : ℂ) • G := by
    ext x y
    have := congrFun (IsSymm.sum_avg_pauli_sq hN (hG.symm y)) x
    simp only [mulVec_mulVec, ← sum_mulVec] at this
    exact this
  have h1 : ∑ a, mean G (avg N (pauli a) * avg N (pauli a)) =
      ((∑ a, avg N (pauli a) * avg N (pauli a)) * G).trace.re := by
    simp only [mean, Matrix.sum_mul, Matrix.trace_sum, Complex.re_sum]
    exact Finset.sum_congr rfl fun a _ => by rw [trace_mul_comm]
  rw [h1, h, trace_smul, hG.trace_eq_one, smul_eq_mul, mul_one]
  have : (1 + 2 / N : ℂ) = ((1 + 2 / N : ℝ) : ℂ) := by push_cast; rfl
  rw [this, Complex.ofReal_re]

end spin

end ConvexRoofs
