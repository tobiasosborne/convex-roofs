import ConvexRoofs.Density.Cost
import ConvexRoofs.Density.Entropy

/-!
# The entropy of entanglement as an additive cost

Alice has the basis states `α`, Bob the basis states `β`, and a site is one pair, with basis states `α × β`. A vector `χ` of
the sites `S` is a table of numbers `χ (a, b)`, where `a : S → α` are the labels of all of Alice's sites and `b : S → β`
those of Bob's. This table is the matrix `schmidt χ`. With `M = schmidt χ` the reduced matrix of Alice is `M Mᴴ`. The entropy
of entanglement of a unit vector is the entropy of this matrix.
-/

open Matrix
open scoped ComplexOrder Kronecker

namespace ConvexRoofs

variable {α β S T : Type*}

/-- The matrix of a vector of pairs: rows are labelled by the basis states of Alice, columns by those of Bob. -/
def schmidt (χ : (S → α × β) → ℂ) : Matrix (S → α) (S → β) ℂ := fun a b => χ fun s => (a s, b s)

/-- Alice's reduced matrix: the partial trace over all of Bob's sites. -/
def alice [Fintype S] [DecidableEq S] [Fintype β] (ω : Matrix (S → α × β) (S → α × β) ℂ) : Matrix (S → α) (S → α) ℂ :=
  fun a a' => ∑ b : S → β, ω (fun s => (a s, b s)) (fun s => (a' s, b s))

/-- Bob's reduced matrix: the partial trace over all of Alice's sites. -/
def bob [Fintype S] [DecidableEq S] [Fintype α] (ω : Matrix (S → α × β) (S → α × β) ℂ) : Matrix (S → β) (S → β) ℂ :=
  fun b b' => ∑ a : S → α, ω (fun s => (a s, b s)) (fun s => (a s, b' s))

lemma schmidt_smul (z : ℂ) (χ : (S → α × β) → ℂ) : schmidt (z • χ) = z • schmidt χ := rfl

lemma schmidt_add (χ φ : (S → α × β) → ℂ) : schmidt (χ + φ) = schmidt χ + schmidt φ := rfl

lemma schmidt_relabel (e : S ≃ T) (χ : (S → α × β) → ℂ) :
    schmidt (relabel e χ) = (schmidt χ).submatrix (e.arrowCongr (Equiv.refl α)).symm (e.arrowCongr (Equiv.refl β)).symm :=
  rfl

/-- The matrix of a product vector is the tensor product of the matrices. -/
lemma schmidt_tens (χ : (S → α × β) → ℂ) (φ : (T → α × β) → ℂ) :
    schmidt (tens χ φ) = (schmidt χ ⊗ₖ schmidt φ).submatrix (Equiv.sumArrowEquivProdArrow S T α)
      (Equiv.sumArrowEquivProdArrow S T β) := rfl

section

variable [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Fintype α] [Fintype β]

lemma sum_schmidt {E : Type*} [AddCommMonoid E] (f : (S → α × β) → E) :
    ∑ a : S → α, ∑ b : S → β, f (fun s => (a s, b s)) = ∑ x, f x := by
  rw [← Fintype.sum_prod_type']
  exact Fintype.sum_equiv (Equiv.arrowProdEquivProdArrow S (fun _ => α) (fun _ => β)).symm _ _ fun _ => rfl

lemma normSq_eq_sum_schmidt (χ : (S → α × β) → ℂ) : normSq χ = ∑ a, ∑ b, ‖schmidt χ a b‖ ^ 2 :=
  (sum_schmidt fun x => ‖χ x‖ ^ 2).symm

omit [Fintype T] [DecidableEq T] [Fintype α] in
lemma alice_proj (χ : (S → α × β) → ℂ) : alice (proj χ) = schmidt χ * (schmidt χ)ᴴ := rfl

omit [Fintype T] [DecidableEq T] [Fintype β] in
lemma bob_proj (χ : (S → α × β) → ℂ) : bob (proj χ) = ((schmidt χ)ᴴ * schmidt χ)ᵀ := by
  ext b b'
  exact Finset.sum_congr rfl fun a _ => mul_comm _ _

/-- The squared length of a vector is the trace of Alice's reduced matrix. -/
lemma trace_schmidt (χ : (S → α × β) → ℂ) : (schmidt χ * (schmidt χ)ᴴ).trace = (normSq χ : ℂ) := by
  rw [normSq_eq_sum_schmidt, Complex.ofReal_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Complex.ofReal_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  change schmidt χ a b * star (schmidt χ a b) = _
  rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]

/-- The entropy of entanglement of a vector `χ` of any length: with `M = schmidt χ` it is the entropy of `M Mᴴ` minus
`-N log N`, where `N` is the squared length of `χ`. The second term is zero for a unit vector. -/
noncomputable def pureEntropy [DecidableEq α] (χ : (S → α × β) → ℂ) : ℝ :=
  entropy (schmidt χ * (schmidt χ)ᴴ) - Real.negMulLog (normSq χ)

variable [DecidableEq α]

lemma pureEntropy_smul (z : ℂ) (χ : (S → α × β) → ℂ) : pureEntropy (z • χ) = ‖z‖ ^ 2 * pureEntropy χ := by
  have h : schmidt (z • χ) * (schmidt (z • χ))ᴴ = ((‖z‖ ^ 2 : ℝ) : ℂ) • (schmidt χ * (schmidt χ)ᴴ) := by
    rw [schmidt_smul, conjTranspose_smul, Matrix.smul_mul, Matrix.mul_smul, smul_smul, Complex.star_def,
      Complex.mul_conj, Complex.normSq_eq_norm_sq]
  rw [pureEntropy, h, entropy_smul (isHermitian_mul_conjTranspose_self _), isCost_normSq, Real.negMulLog_mul,
    trace_schmidt, Complex.ofReal_re, pureEntropy]
  ring

lemma pureEntropy_tens (χ : (S → α × β) → ℂ) (φ : (T → α × β) → ℂ) :
    pureEntropy (tens χ φ) = normSq φ * pureEntropy χ + normSq χ * pureEntropy φ := by
  have h : schmidt (tens χ φ) * (schmidt (tens χ φ))ᴴ =
      ((schmidt χ * (schmidt χ)ᴴ) ⊗ₖ (schmidt φ * (schmidt φ)ᴴ)).submatrix (Equiv.sumArrowEquivProdArrow S T α)
        (Equiv.sumArrowEquivProdArrow S T α) := by
    rw [schmidt_tens, conjTranspose_submatrix, submatrix_mul_equiv, conjTranspose_kronecker, mul_kronecker_mul]
  rw [pureEntropy, h, entropy_submatrix, entropy_kronecker (isHermitian_mul_conjTranspose_self _)
    (isHermitian_mul_conjTranspose_self _), normSq_tens, Real.negMulLog_mul, trace_schmidt, trace_schmidt,
    Complex.ofReal_re, Complex.ofReal_re, pureEntropy, pureEntropy]
  ring

lemma pureEntropy_relabel (e : S ≃ T) (χ : (S → α × β) → ℂ) : pureEntropy (relabel e χ) = pureEntropy χ := by
  rw [pureEntropy, schmidt_relabel, conjTranspose_submatrix, submatrix_mul_equiv, entropy_submatrix, normSq_relabel,
    pureEntropy]

lemma pureEntropy_nonneg (χ : (S → α × β) → ℂ) : 0 ≤ pureEntropy χ := by
  have h := negMulLog_trace_le_entropy (posSemidef_self_mul_conjTranspose (schmidt χ))
  rw [trace_schmidt, Complex.ofReal_re] at h
  exact sub_nonneg.mpr h

lemma pureEntropy_le (χ : (S → α × β) → ℂ) :
    pureEntropy χ ≤ Real.log (Fintype.card α) * Fintype.card S * normSq χ := by
  have h := entropy_le_trace_mul_log (posSemidef_self_mul_conjTranspose (schmidt χ))
  rw [trace_schmidt, Complex.ofReal_re, Fintype.card_fun, Nat.cast_pow, Real.log_pow] at h
  rw [pureEntropy]
  linarith

end

/-- The value does not depend on how the finite sets are enumerated or how equality of labels is decided. -/
lemma pureEntropy_congr [Fintype α] [Fintype β] (i i' : Fintype S) (d d' : DecidableEq S) (c c' : DecidableEq α)
    (χ : (S → α × β) → ℂ) : @pureEntropy α β S i d _ _ c χ = @pureEntropy α β S i' d' _ _ c' χ := by
  obtain rfl := Subsingleton.elim i i'
  obtain rfl := Subsingleton.elim d d'
  obtain rfl := Subsingleton.elim c c'
  rfl

/-! ### The additive cost -/

open Classical in
/-- `pureEntropy` for a finite set of sites that comes without an enumeration. -/
noncomputable def entanglementCost [Finite S] [Fintype α] [Fintype β] (χ : (S → α × β) → ℂ) : ℝ :=
  letI := Fintype.ofFinite S; pureEntropy χ

lemma entanglementCost_eq [Fintype S] [DecidableEq S] [Fintype α] [Fintype β] [DecidableEq α]
    (χ : (S → α × β) → ℂ) : entanglementCost χ = pureEntropy χ :=
  pureEntropy_congr _ _ _ _ _ _ χ

/-- **The entropy of entanglement is an additive cost.** A site is one pair of Alice and Bob, with basis states `α × β`. The
cost of a unit vector `χ` of the sites `S` is the entropy of the reduced matrix of all of Alice's sites; for a vector of
squared length `N` and with `M = schmidt χ` it is `entropy (M Mᴴ) + N log N`. The entropy is additive under tensor
products, it does not depend on the names of the sites, and per site it is between `0` and `log |α|`. Node ln-density. -/
noncomputable def entanglement (α β : Type*) [Fintype α] [Fintype β] : AdditiveCost (α × β) where
  cost := entanglementCost
  isCost {S} _ z χ := by
    classical
    let := Fintype.ofFinite S
    simpa only [entanglementCost_eq] using pureEntropy_smul z χ
  tens χ φ := by
    classical
    simpa only [entanglementCost_eq] using pureEntropy_tens χ φ
  relabel {S T} _ _ e χ := by
    classical
    let := Fintype.ofFinite S
    let := Fintype.ofFinite T
    simpa only [entanglementCost_eq] using pureEntropy_relabel e χ
  bound := by
    classical
    refine ⟨Real.log (Fintype.card α), Real.log_natCast_nonneg _, fun χ => ?_⟩
    rw [entanglementCost_eq, abs_of_nonneg (pureEntropy_nonneg _)]
    exact pureEntropy_le χ

section

variable {S : Type} [Fintype S] [DecidableEq S] [Fintype α] [Fintype β]

lemma entanglement_cost_eq [DecidableEq α] (χ : (S → α × β) → ℂ) : (entanglement α β).cost χ = pureEntropy χ :=
  entanglementCost_eq χ

/-- For a vector `χ` of any length, with `M = schmidt χ`: `cost χ = entropy (M Mᴴ) - (-N log N)`, `N = ‖χ‖²`. -/
lemma entanglement_cost [DecidableEq α] (χ : (S → α × β) → ℂ) :
    (entanglement α β).cost χ = entropy (schmidt χ * (schmidt χ)ᴴ) - Real.negMulLog (normSq χ) :=
  entanglement_cost_eq χ

/-- For a unit vector the cost is the entropy of Alice's reduced matrix. Node ln-density. -/
theorem entanglement_eq_entropy_alice [DecidableEq α] {χ : (S → α × β) → ℂ} (h : normSq χ = 1) :
    (entanglement α β).cost χ = entropy (alice (proj χ)) := by
  rw [entanglement_cost, h, alice_proj]; simp

/-- For a unit vector the cost is the entropy of Bob's reduced matrix. Node ln-density. -/
theorem entanglement_eq_entropy_bob [DecidableEq β] {χ : (S → α × β) → ℂ} (h : normSq χ = 1) :
    (entanglement α β).cost χ = entropy (bob (proj χ)) := by
  classical
  rw [entanglement_cost, h, bob_proj, entropy_transpose, ← entropy_mul_conjTranspose]; simp

/-- The entropy of entanglement is not negative. Node ln-density. -/
theorem entanglement_nonneg (χ : (S → α × β) → ℂ) : 0 ≤ (entanglement α β).cost χ := by
  classical
  rw [entanglement_cost_eq]; exact pureEntropy_nonneg χ

/-- The entropy of entanglement of a unit vector of `n` pairs is at most `n log |α|`; the squared length is a factor for
other vectors. Node ln-density. -/
theorem entanglement_le (χ : (S → α × β) → ℂ) :
    (entanglement α β).cost χ ≤ Real.log (Fintype.card α) * Fintype.card S * normSq χ := by
  classical
  rw [entanglement_cost_eq]; exact pureEntropy_le χ

end

end ConvexRoofs
