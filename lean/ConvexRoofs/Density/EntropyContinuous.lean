import ConvexRoofs.Density.EntropyCost

/-!
# The entropy is continuous

The entropy of a Hermitian matrix depends continuously on the matrix, so the entropy of entanglement depends continuously
on the vector. The proof writes the entropy as the trace of `f(A)` with `f(x) = -x log x` and uses that `A ↦ f(A)` is
continuous on Hermitian matrices for a continuous function `f`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- The entropy of a Hermitian matrix is `tr f(A)` with `f(x) = -x log x`. -/
lemma re_trace_cfc_negMulLog {A : Matrix n n ℂ} (hA : A.IsHermitian) :
    (cfc Real.negMulLog A).trace.re = entropy A := by
  rw [hA.cfc_eq, IsHermitian.cfc, Unitary.conjStarAlgAut_apply, trace_mul_comm, ← Matrix.mul_assoc,
    Unitary.coe_star_mul_self, Matrix.one_mul, trace_diagonal, entropy_eq_sum hA]
  simp

open scoped Matrix.Norms.L2Operator in
/-- If the Hermitian matrix `A x` depends continuously on `x`, then so does its entropy. Node ln-density. -/
theorem continuous_entropy {X : Type*} [TopologicalSpace X] {A : X → Matrix n n ℂ} (hA : Continuous A)
    (hh : ∀ x, (A x).IsHermitian) : Continuous fun x => entropy (A x) := by
  have h : Continuous fun x => cfc Real.negMulLog (A x) :=
    Continuous.cfc_of_mem_nhdsSet (s := Set.univ) Real.negMulLog Filter.univ_mem hA (fun x => hh x)
      Real.continuous_negMulLog.continuousOn
  have h' : (fun x => entropy (A x)) = fun x => (cfc Real.negMulLog (A x)).trace.re :=
    funext fun x => (re_trace_cfc_negMulLog (hh x)).symm
  rw [h']
  exact Complex.continuous_re.comp h.matrix_trace

variable {α β : Type*} [Fintype α] [Fintype β] {S : Type}

/-- **The entropy of entanglement is a continuous function of the vector**, for every finite set of sites.
Node ln-density. -/
theorem continuous_entanglement [Finite S] :
    Continuous fun χ : (S → α × β) → ℂ => (entanglement α β).cost χ := by
  classical
  let := Fintype.ofFinite S
  simp only [entanglement_cost]
  refine .sub (continuous_entropy ?_ fun χ => isHermitian_mul_conjTranspose_self _)
    (Real.continuous_negMulLog.comp continuous_normSq)
  have h : Continuous fun χ : (S → α × β) → ℂ => schmidt χ :=
    continuous_matrix fun a b => continuous_apply _
  exact h.matrix_mul h.matrix_conjTranspose

end ConvexRoofs
