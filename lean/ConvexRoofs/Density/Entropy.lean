import ConvexRoofs.Basic

/-!
# The entropy of a matrix

For a finite complex matrix `A` the number `entropy A` is the sum of `-x log x` over the eigenvalues `x` of `A`, counted
with multiplicity. Logarithms are natural. For a Hermitian matrix the eigenvalues are real and this is `-tr A log A`,
the von Neumann entropy if `A` is a state. No normalization is asked for: `tr A` may be any number.

The function `x ↦ -x log x` is called `Real.negMulLog` in Mathlib, with value `0` at `x = 0`.
-/

open Matrix
open scoped ComplexOrder Kronecker

namespace ConvexRoofs

variable {m n : Type*} [Fintype m] [DecidableEq m] [Fintype n] [DecidableEq n]

/-- The entropy of a matrix: the sum of `-x log x` over the roots `x` of the characteristic polynomial, with
multiplicity. The real part does nothing for a Hermitian matrix, whose eigenvalues are real (`entropy_eq_sum`). -/
noncomputable def entropy (A : Matrix n n ℂ) : ℝ :=
  (A.charpoly.roots.map fun z => Real.negMulLog z.re).sum

omit [DecidableEq n] in
/-- The entropy does not depend on how equality of basis labels is decided. -/
lemma entropy_congr_dec (d d' : DecidableEq n) (A : Matrix n n ℂ) : @entropy n _ d A = @entropy n _ d' A := by
  rw [Subsingleton.elim d d']

/-! ### Eigenvalues -/

lemma entropy_diagonal (d : n → ℝ) :
    entropy (diagonal fun i => (d i : ℂ)) = ∑ i, Real.negMulLog (d i) := by
  rw [entropy, charpoly_diagonal, Polynomial.roots_prod _ _ (Finset.prod_ne_zero_iff.mpr fun i _ =>
    Polynomial.X_sub_C_ne_zero _)]
  simp

/-- For a Hermitian matrix the entropy is the sum of `-x log x` over its eigenvalues. Node ln-density. -/
theorem entropy_eq_sum {A : Matrix n n ℂ} (hA : A.IsHermitian) :
    entropy A = ∑ i, Real.negMulLog (hA.eigenvalues i) := by
  rw [entropy, hA.roots_charpoly_eq_eigenvalues]
  simp

/-- The entropies of `A B` and `B A` are equal, also for rectangular matrices: they have the same eigenvalues apart
from zeros. Node ln-density. -/
theorem entropy_mul_comm (A : Matrix m n ℂ) (B : Matrix n m ℂ) : entropy (A * B) = entropy (B * A) := by
  have h := congrArg Polynomial.roots (charpoly_mul_comm' A B)
  have h0 : ∀ (k : ℕ) {p : Polynomial ℂ}, p.Monic → Polynomial.X ^ k * p ≠ 0 := fun k p hp =>
    mul_ne_zero (pow_ne_zero _ Polynomial.X_ne_zero) hp.ne_zero
  rw [Polynomial.roots_mul (h0 _ (charpoly_monic _)), Polynomial.roots_mul (h0 _ (charpoly_monic _)),
    Polynomial.roots_X_pow, Polynomial.roots_X_pow] at h
  have h' := congrArg (fun s : Multiset ℂ => (s.map fun z => Real.negMulLog z.re).sum) h
  simpa [Multiset.map_nsmul, Multiset.sum_nsmul, entropy] using h'

/-- `entropy (A Aᴴ) = entropy (Aᴴ A)` for a rectangular matrix. Node ln-density. -/
theorem entropy_mul_conjTranspose (A : Matrix m n ℂ) : entropy (A * Aᴴ) = entropy (Aᴴ * A) := entropy_mul_comm _ _

lemma entropy_transpose (A : Matrix n n ℂ) : entropy Aᵀ = entropy A := by rw [entropy, charpoly_transpose, entropy]

/-- Renaming the basis states does not change the entropy. -/
lemma entropy_reindex (e : n ≃ m) (A : Matrix n n ℂ) : entropy (reindex e e A) = entropy A := by
  rw [entropy, charpoly_reindex, entropy]

lemma entropy_submatrix (e : m ≃ n) (A : Matrix n n ℂ) : entropy (A.submatrix e e) = entropy A :=
  entropy_reindex e.symm A

/-- A change of orthonormal basis does not change the entropy: `entropy (U A Uᴴ) = entropy A` for unitary `U`.
Node ln-density. -/
theorem entropy_conj {U : Matrix n n ℂ} (hU : Uᴴ * U = 1) (A : Matrix n n ℂ) : entropy (U * A * Uᴴ) = entropy A := by
  rw [entropy_mul_comm, ← Matrix.mul_assoc, hU, Matrix.one_mul]

/-- The spectral theorem in the form in which it is used here: `A = U D Uᴴ`. -/
lemma exists_eq_conj_diagonal {A : Matrix n n ℂ} (hA : A.IsHermitian) :
    ∃ U : Matrix n n ℂ, Uᴴ * U = 1 ∧ U * Uᴴ = 1 ∧ A = U * diagonal (fun i => (hA.eigenvalues i : ℂ)) * Uᴴ :=
  ⟨hA.eigenvectorUnitary, Unitary.coe_star_mul_self _, Unitary.coe_mul_star_self _, by
    conv_lhs => rw [hA.spectral_theorem, Unitary.conjStarAlgAut_apply]
    rfl⟩

lemma re_trace_eq_sum_eigenvalues {A : Matrix n n ℂ} (hA : A.IsHermitian) :
    A.trace.re = ∑ i, hA.eigenvalues i := by
  rw [hA.trace_eq_sum_eigenvalues]; simp

/-! ### Multiples and tensor products -/

/-- `entropy (c A) = c · entropy A + tr A · (-c log c)` for a real number `c`. -/
lemma entropy_smul {A : Matrix n n ℂ} (hA : A.IsHermitian) (c : ℝ) :
    entropy ((c : ℂ) • A) = c * entropy A + A.trace.re * Real.negMulLog c := by
  obtain ⟨U, hU, -, h⟩ := exists_eq_conj_diagonal hA
  have h' : (c : ℂ) • A = U * diagonal (fun i => ((c * hA.eigenvalues i : ℝ) : ℂ)) * Uᴴ := by
    conv_lhs => rw [h, ← Matrix.smul_mul, ← Matrix.mul_smul, ← diagonal_smul]
    congr; ext i; simp
  rw [h', entropy_conj hU, entropy_diagonal, entropy_eq_sum hA, re_trace_eq_sum_eigenvalues hA, Finset.mul_sum,
    Finset.sum_mul, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by rw [Real.negMulLog_mul]; ring

/-- The entropy of a tensor product of Hermitian matrices: `S(A ⊗ B) = tr B · S(A) + tr A · S(B)`. For states the
entropies add up. Node ln-density. -/
theorem entropy_kronecker {A : Matrix m m ℂ} {B : Matrix n n ℂ} (hA : A.IsHermitian) (hB : B.IsHermitian) :
    entropy (A ⊗ₖ B) = B.trace.re * entropy A + A.trace.re * entropy B := by
  obtain ⟨U, hU, -, h⟩ := exists_eq_conj_diagonal hA
  obtain ⟨V, hV, -, h'⟩ := exists_eq_conj_diagonal hB
  have hUV : (U ⊗ₖ V)ᴴ * (U ⊗ₖ V) = 1 := by
    rw [conjTranspose_kronecker, ← mul_kronecker_mul, hU, hV, one_kronecker_one]
  have key : A ⊗ₖ B = (U ⊗ₖ V) *
      diagonal (fun p : m × n => ((hA.eigenvalues p.1 * hB.eigenvalues p.2 : ℝ) : ℂ)) * (U ⊗ₖ V)ᴴ := by
    conv_lhs => rw [h, h']
    rw [mul_kronecker_mul, mul_kronecker_mul, diagonal_kronecker_diagonal, conjTranspose_kronecker]
    simp
  rw [key, entropy_conj hUV, entropy_diagonal, entropy_eq_sum hA, entropy_eq_sum hB, re_trace_eq_sum_eigenvalues hA,
    re_trace_eq_sum_eigenvalues hB, Fintype.sum_prod_type, Finset.sum_mul_sum, Finset.sum_mul_sum,
    Finset.sum_comm (s := (Finset.univ : Finset n)), ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by rw [Real.negMulLog_mul]

/-! ### Bounds -/

omit [DecidableEq n] in
/-- For numbers `p i ≥ 0` with sum `P`: `-P log P ≤ ∑ -p log p`. -/
lemma negMulLog_sum_le {p : n → ℝ} (hp : ∀ i, 0 ≤ p i) :
    Real.negMulLog (∑ i, p i) ≤ ∑ i, Real.negMulLog (p i) := by
  simp only [Real.negMulLog, neg_mul, Finset.sum_neg_distrib, neg_le_neg_iff, Finset.sum_mul]
  refine Finset.sum_le_sum fun i _ => ?_
  rcases (hp i).eq_or_lt with h | h
  · simp [← h]
  · exact mul_le_mul_of_nonneg_left
      (Real.log_le_log h (Finset.single_le_sum (fun j _ => hp j) (Finset.mem_univ i))) (hp i)

omit [DecidableEq n] in
/-- For `d` numbers `p i ≥ 0` with sum `P`: `∑ -p log p ≤ -P log P + P log d`. -/
lemma sum_negMulLog_le {p : n → ℝ} (hp : ∀ i, 0 ≤ p i) :
    ∑ i, Real.negMulLog (p i) ≤ Real.negMulLog (∑ i, p i) + (∑ i, p i) * Real.log (Fintype.card n) := by
  set P := ∑ i, p i with hP
  rcases (Finset.sum_nonneg fun i _ => hp i : 0 ≤ P).eq_or_lt with h0 | h0
  · have : ∀ i, p i = 0 := fun i =>
      (Finset.sum_eq_zero_iff_of_nonneg fun i _ => hp i).mp (hP ▸ h0.symm) i (Finset.mem_univ i)
    simp [hP, this]
  have hd : (0 : ℝ) < Fintype.card n := by
    rcases isEmpty_or_nonempty n with h | h
    · simp at h0
    · exact_mod_cast Fintype.card_pos
  have key : ∀ i, Real.negMulLog (p i) ≤
      P / Fintype.card n - p i - p i * Real.log P + p i * Real.log (Fintype.card n) := by
    intro i
    rcases (hp i).eq_or_lt with h | h
    · simp [← h]; positivity
    have h1 := Real.log_le_sub_one_of_pos (show 0 < P / (Fintype.card n * p i) by positivity)
    rw [Real.log_div h0.ne' (by positivity), Real.log_mul hd.ne' h.ne'] at h1
    have h2 := mul_le_mul_of_nonneg_left h1 h.le
    have h3 : p i * (P / (Fintype.card n * p i) - 1) = P / Fintype.card n - p i := by
      field_simp
    rw [h3] at h2
    simp only [Real.negMulLog]
    linarith
  refine (Finset.sum_le_sum fun i _ => key i).trans (le_of_eq ?_)
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.sum_mul, ← hP]
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Real.negMulLog]
  field_simp
  ring

/-- For a positive matrix `A` the entropy is at least `-t log t`, where `t = tr A`. -/
lemma negMulLog_trace_le_entropy {A : Matrix n n ℂ} (hA : A.PosSemidef) :
    Real.negMulLog A.trace.re ≤ entropy A := by
  rw [entropy_eq_sum hA.1, re_trace_eq_sum_eigenvalues hA.1]
  exact negMulLog_sum_le hA.eigenvalues_nonneg

/-- For a positive `d × d` matrix `A` the entropy is at most `-t log t + t log d`, where `t = tr A`. -/
lemma entropy_le_trace_mul_log {A : Matrix n n ℂ} (hA : A.PosSemidef) :
    entropy A ≤ Real.negMulLog A.trace.re + A.trace.re * Real.log (Fintype.card n) := by
  rw [entropy_eq_sum hA.1, re_trace_eq_sum_eigenvalues hA.1]
  exact sum_negMulLog_le hA.eigenvalues_nonneg

/-- The entropy of a state is not negative. Node ln-density. -/
theorem entropy_nonneg {ρ : Matrix n n ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) : 0 ≤ entropy ρ := by
  simpa [h1] using negMulLog_trace_le_entropy hρ

/-- The entropy of a state of a system with `d` basis states is at most `log d`. Node ln-density. -/
theorem entropy_le_log {ρ : Matrix n n ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    entropy ρ ≤ Real.log (Fintype.card n) := by
  simpa [h1] using entropy_le_trace_mul_log hρ

end ConvexRoofs
