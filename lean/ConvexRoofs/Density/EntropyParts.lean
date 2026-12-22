import ConvexRoofs.Density.EntropyTangent
import ConvexRoofs.Density.Mixed

/-!
# The entropy of Alice's part

A positive semidefinite matrix `θ` of many pairs has the part `alice θ`, the partial trace over all of Bob's sites. Its entropy is a cost of parts
(`PartCost`) for the entropy of entanglement. The number `entropyHom A = entropy A - (-t log t)`, `t = tr A`, is used throughout: it is `t` times the
entropy of the state `A / t`, so it is homogeneous of degree one. Three facts about it are needed.
* It is superadditive, `entropyHom A + entropyHom B ≤ entropyHom (A + B)`. This is the concavity of the entropy.
* It is subadditive for parts: the entropy of a matrix of many sites is at most the sum of the entropies of the sites.
* To throw away one part of a system raises it by at most `t log d`, `d` the number of basis states of the part thrown away.

All three follow from one fact, `entropy_le_diag`: the entropy of a positive matrix is at most the entropy of its diagonal in any orthonormal basis.
-/

open Matrix Filter Topology Asymptotics
open scoped ComplexOrder Kronecker

namespace ConvexRoofs

/-! ### Numbers -/

/-- Gibbs' inequality for numbers `p i ≥ 0` with sum `P` and `c i ≥ 0` with sum `C`:
`∑ -p log p - (-P log P) ≤ -∑ p log c + P log C`. -/
lemma gibbs {X : Type*} [Fintype X] {p c : X → ℝ} (hp : ∀ i, 0 ≤ p i) (hc : ∀ i, 0 ≤ c i) (h0 : ∀ i, c i = 0 → p i = 0) :
    ∑ i, Real.negMulLog (p i) - Real.negMulLog (∑ i, p i) ≤
      -∑ i, p i * Real.log (c i) + (∑ i, p i) * Real.log (∑ i, c i) := by
  set P := ∑ i, p i with hP
  set C := ∑ i, c i with hC
  have hP1 : 0 ≤ P := Finset.sum_nonneg fun i _ => hp i
  rcases hP1.eq_or_lt with hP0 | hP0
  · have : ∀ i, p i = 0 := fun i =>
      (Finset.sum_eq_zero_iff_of_nonneg fun i _ => hp i).mp (hP ▸ hP0.symm) i (Finset.mem_univ i)
    simp [← hP0, this]
  have hC0 : 0 < C := by
    refine (Finset.sum_nonneg fun i _ => hc i).lt_of_ne fun h => hP0.ne ?_
    rw [hP]
    refine (Finset.sum_eq_zero fun i _ => h0 i ?_).symm
    exact (Finset.sum_eq_zero_iff_of_nonneg fun i _ => hc i).mp h.symm i (Finset.mem_univ i)
  have key : ∀ i, Real.negMulLog (p i) ≤ P / C * c i - p i - p i * Real.log (c i) - p i * Real.log P + p i * Real.log C := by
    intro i
    rcases (hp i).eq_or_lt with h | h
    · have := hc i
      simp [← h]; positivity
    have hci : 0 < c i := (hc i).lt_of_ne fun h' => h.ne' (h0 i h'.symm)
    have h1 := Real.log_le_sub_one_of_pos (show 0 < c i * P / (C * p i) by positivity)
    rw [Real.log_div (by positivity) (by positivity), Real.log_mul hci.ne' hP0.ne', Real.log_mul hC0.ne' h.ne'] at h1
    have h2 := mul_le_mul_of_nonneg_left h1 h.le
    have h3 : p i * (c i * P / (C * p i) - 1) = P / C * c i - p i := by field_simp
    rw [h3] at h2
    simp only [Real.negMulLog]
    linarith
  have hs := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => key i
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    ← Finset.sum_mul, ← Finset.sum_mul, ← hP, ← hC, div_mul_cancel₀ _ hC0.ne'] at hs
  simp only [Real.negMulLog] at hs ⊢
  linarith

/-! ### The homogeneous entropy -/

section hom

variable {m n κ : Type*} [Fintype m] [DecidableEq m] [Fintype n] [DecidableEq n] [Fintype κ]

/-- The entropy in homogeneous form: `entropy A - (-t log t)` with `t = tr A`, which is `t` times the entropy of the state `A / t`. -/
noncomputable def entropyHom (A : Matrix n n ℂ) : ℝ := entropy A - Real.negMulLog A.trace.re

lemma entropyHom_smul {A : Matrix n n ℂ} (hA : A.IsHermitian) (c : ℝ) : entropyHom ((c : ℂ) • A) = c * entropyHom A := by
  rw [entropyHom, entropyHom, entropy_smul hA, trace_smul, smul_eq_mul, Complex.re_ofReal_mul, Real.negMulLog_mul]
  ring

lemma entropyHom_submatrix (e : m ≃ n) (A : Matrix n n ℂ) : entropyHom (A.submatrix e e) = entropyHom A := by
  rw [entropyHom, entropy_submatrix, entropyHom]
  congr 3
  exact e.sum_comp fun i => A i i

lemma entropyHom_nonneg {A : Matrix n n ℂ} (hA : A.PosSemidef) : 0 ≤ entropyHom A :=
  sub_nonneg.mpr (negMulLog_trace_le_entropy hA)

lemma entropyHom_le {A : Matrix n n ℂ} (hA : A.PosSemidef) : entropyHom A ≤ A.trace.re * Real.log (Fintype.card n) := by
  have := entropy_le_trace_mul_log hA
  rw [entropyHom]; linarith

/-- In any orthonormal basis: `entropyHom A` is at most `∑ -p log p - (-t log t)`, `p` the diagonal of `A` in this basis. -/
lemma entropyHom_le_diag {A U : Matrix n n ℂ} (hA : A.PosSemidef) (hU : U * Uᴴ = 1) :
    entropyHom A ≤ ∑ i, Real.negMulLog ((Uᴴ * A * U) i i).re - Real.negMulLog (∑ i, ((Uᴴ * A * U) i i).re) := by
  have h1 : (Uᴴ * A * U).PosSemidef := hA.conjTranspose_mul_mul_same U
  have h2 : entropy (Uᴴ * A * U) = entropy A := by
    have := entropy_conj (U := Uᴴ) (by rw [conjTranspose_conjTranspose, hU]) A
    rwa [conjTranspose_conjTranspose] at this
  have h3 : ∑ i, ((Uᴴ * A * U) i i).re = A.trace.re := by
    rw [← Complex.re_sum]
    change (Uᴴ * A * U).trace.re = _
    rw [trace_mul_comm, ← Matrix.mul_assoc, hU, Matrix.one_mul]
  rw [h3, entropyHom, ← h2]
  exact sub_le_sub_right (entropy_le_diag h1) _

/-- **Superadditivity.** For positive matrices `∑ entropyHom (A k) ≤ entropyHom (∑ A k)`. For a homogeneous function this is concavity:
mixing does not lower the entropy. Node ln-density. -/
theorem sum_entropyHom_le {A : κ → Matrix n n ℂ} (hA : ∀ k, (A k).PosSemidef) :
    ∑ k, entropyHom (A k) ≤ entropyHom (∑ k, A k) := by
  have hS : (∑ k, A k).PosSemidef := posSemidef_sum _ fun k _ => hA k
  obtain ⟨U, hU, hU', h⟩ := exists_eq_conj_diagonal hS.1
  set c := hS.1.eigenvalues with hcdef
  have hc : ∀ i, 0 ≤ c i := hS.eigenvalues_nonneg
  let d : κ → n → ℝ := fun k i => ((Uᴴ * A k * U) i i).re
  have hd : ∀ k i, 0 ≤ d k i := fun k i =>
    (Complex.le_def.mp ((hA k).conjTranspose_mul_mul_same U).diag_nonneg).1
  have hsum : ∀ i, ∑ k, d k i = c i := fun i => by
    have h1 : ∑ k, Uᴴ * A k * U = diagonal fun i => (c i : ℂ) := by
      rw [← Matrix.sum_mul, ← Matrix.mul_sum, h]
      simp only [Matrix.mul_assoc, hU, Matrix.mul_one]
      rw [← Matrix.mul_assoc, hU, Matrix.one_mul]
    have h2 := congrFun (congrFun h1 i) i
    rw [Matrix.sum_apply, diagonal_apply_eq] at h2
    have h3 := congrArg Complex.re h2
    rwa [Complex.re_sum, Complex.ofReal_re] at h3
  have h0 : ∀ k i, c i = 0 → d k i = 0 := fun k i hi =>
    (Finset.sum_eq_zero_iff_of_nonneg fun k _ => hd k i).mp ((hsum i).trans hi) k (Finset.mem_univ k)
  calc ∑ k, entropyHom (A k) ≤ ∑ k, (-∑ i, d k i * Real.log (c i) + (∑ i, d k i) * Real.log (∑ i, c i)) :=
        Finset.sum_le_sum fun k _ => (entropyHom_le_diag (hA k) hU').trans (gibbs (hd k) hc (h0 k))
    _ = -∑ i, c i * Real.log (c i) + (∑ i, c i) * Real.log (∑ i, c i) := by
        rw [Finset.sum_add_distrib, Finset.sum_neg_distrib, ← Finset.sum_mul, Finset.sum_comm,
          Finset.sum_comm (f := fun k i => d k i)]
        simp only [← Finset.sum_mul, hsum]
    _ = entropyHom (∑ k, A k) := by
        rw [entropyHom, entropy_eq_sum hS.1, re_trace_eq_sum_eigenvalues hS.1]
        simp only [Real.negMulLog, neg_mul, Finset.sum_neg_distrib, ← hcdef]
        ring

lemma entropyHom_add_le {A B : Matrix n n ℂ} (hA : A.PosSemidef) (hB : B.PosSemidef) :
    entropyHom A + entropyHom B ≤ entropyHom (A + B) := by
  have := sum_entropyHom_le (A := fun b : Bool => if b then A else B) (by rintro (_ | _) <;> simpa)
  simpa using this

/-- **The price of mixing.** For positive matrices `entropy (∑ A k) ≤ ∑ entropy (A k)`. For states `ρ k` with probabilities `p k` it says that the
entropy of the mixture is at most the mean entropy plus the entropy of `p`. Node ln-density. -/
theorem entropy_sum_le {A : κ → Matrix n n ℂ} (hA : ∀ k, (A k).PosSemidef) : entropy (∑ k, A k) ≤ ∑ k, entropy (A k) := by
  classical
  choose U hU _ h using fun k => exists_eq_conj_diagonal (hA k).1
  let d := fun k => (hA k).1.eigenvalues
  have hd : ∀ k i, 0 ≤ d k i := fun k => (hA k).eigenvalues_nonneg
  let K : Matrix n (κ × n) ℂ := fun i q => U q.1 i q.2 * (√(d q.1 q.2) : ℂ)
  have hsq : ∀ k j, (√(d k j) : ℂ) * star (√(d k j) : ℂ) = (d k j : ℂ) := fun k j => by
    rw [Complex.star_def, Complex.conj_ofReal, ← Complex.ofReal_mul, Real.mul_self_sqrt (hd k j)]
  have hK : K * Kᴴ = ∑ k, A k := by
    ext i i'
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Matrix.sum_apply]
    refine Finset.sum_congr rfl fun k _ => ?_
    conv_rhs => rw [h k, Matrix.mul_apply]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [mul_diagonal, conjTranspose_apply, conjTranspose_apply]
    change U k i j * _ * star (U k i' j * _) = U k i j * (d k j : ℂ) * star (U k i' j)
    rw [star_mul', ← hsq k j]
    ring
  have hdiag : ∀ q : κ × n, (Kᴴ * K) q q = (d q.1 q.2 : ℂ) := fun ⟨k, j⟩ => by
    have h1 := congrFun (congrFun (hU k) j) j
    rw [Matrix.mul_apply, Matrix.one_apply_eq] at h1
    rw [Matrix.mul_apply, ← one_mul (d (k, j).1 (k, j).2 : ℂ), ← h1, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [conjTranspose_apply, conjTranspose_apply]
    change star (U k i j * _) * (U k i j * _) = _
    rw [star_mul', ← hsq k j]
    ring
  rw [← hK, entropy_mul_conjTranspose]
  refine (entropy_le_diag (posSemidef_conjTranspose_mul_self K)).trans (le_of_eq ?_)
  simp only [hdiag, Complex.ofReal_re]
  rw [Fintype.sum_prod_type]
  exact Finset.sum_congr rfl fun k _ => (entropy_eq_sum (hA k).1).symm

lemma entropy_add_le {A B : Matrix n n ℂ} (hA : A.PosSemidef) (hB : B.PosSemidef) : entropy (A + B) ≤ entropy A + entropy B := by
  have := entropy_sum_le (A := fun b : Bool => if b then A else B) (by rintro (_ | _) <;> simpa)
  simpa using this

/-- The partial trace over the first of two parts. -/
def ptrace (A : Matrix (m × n) (m × n) ℂ) : Matrix n n ℂ := fun z z' => ∑ a, A (a, z) (a, z')

omit [DecidableEq m] [Fintype n] [DecidableEq n] in
lemma ptrace_posSemidef {A : Matrix (m × n) (m × n) ℂ} (hA : A.PosSemidef) : (ptrace A).PosSemidef := by
  have : ptrace A = ∑ a, A.submatrix (fun z => (a, z)) fun z => (a, z) := by
    ext z z'; simp [ptrace, Matrix.sum_apply]
  rw [this]
  exact posSemidef_sum _ fun a _ => hA.submatrix _

omit [DecidableEq m] [DecidableEq n] in
lemma trace_ptrace (A : Matrix (m × n) (m × n) ℂ) : (ptrace A).trace = A.trace := by
  simp only [Matrix.trace, Matrix.diag, ptrace, Fintype.sum_prod_type]
  exact Finset.sum_comm

/-- **Throwing away a part with `d` basis states raises the entropy by at most `log d`.** For a positive matrix `A` of two parts, in homogeneous form:
`entropyHom (tr₁ A) ≤ entropyHom A + tr A · log d`. Node ln-density. -/
theorem entropyHom_ptrace_le {A : Matrix (m × n) (m × n) ℂ} (hA : A.PosSemidef) :
    entropyHom (ptrace A) ≤ entropyHom A + A.trace.re * Real.log (Fintype.card m) := by
  obtain ⟨ψ, hψ⟩ := exists_cov_eq hA
  rw [cov_eq_mul] at hψ
  set K := (Matrix.of ψ)ᵀ
  let L : m → Matrix n (m × n) ℂ := fun a z y => K (a, z) y
  have h1 : ptrace A = ∑ a, L a * (L a)ᴴ := by
    ext z z'
    rw [Matrix.sum_apply, ← hψ]
    rfl
  have h2 : ∑ a, (L a)ᴴ * L a = Kᴴ * K := by
    ext y y'
    rw [Matrix.sum_apply, Matrix.mul_apply, Fintype.sum_prod_type]
    rfl
  have hpos : ∀ a, ((L a)ᴴ * L a).PosSemidef := fun a => posSemidef_conjTranspose_mul_self _
  have h3 : entropyHom (Kᴴ * K) = entropyHom A := by
    rw [entropyHom, ← entropy_mul_conjTranspose, trace_mul_comm, hψ, entropyHom]
  have h4 : ∑ a, ((L a)ᴴ * L a).trace.re = A.trace.re := by
    rw [← Complex.re_sum, ← Matrix.trace_sum, h2, trace_mul_comm, hψ]
  have h5 : ∀ a, 0 ≤ ((L a)ᴴ * L a).trace.re := fun a => (Complex.le_def.mp (hpos a).trace_nonneg).1
  have h6 : entropy (ptrace A) ≤ ∑ a, entropy ((L a)ᴴ * L a) := by
    rw [h1]
    refine (entropy_sum_le fun a => posSemidef_self_mul_conjTranspose _).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl fun a _ => entropy_mul_conjTranspose _
  have h7 := sum_entropyHom_le hpos
  rw [h2, h3] at h7
  simp only [entropyHom, Finset.sum_sub_distrib] at h7
  have h8 := sum_negMulLog_le h5
  rw [h4] at h8
  rw [entropyHom, trace_ptrace, entropyHom]
  linarith

end hom

/-! ### Subadditivity -/

section subadditive

variable {I X : Type*} [Fintype I] [DecidableEq I] [Fintype X] [DecidableEq X]

/-- A sum over the configurations that agree with `y` away from `i`. -/
lemma sum_agree {E : Type*} [AddCommMonoid E] (i : I) (y : I → X) (f : (I → X) → E) :
    ∑ z, (if ∀ j ≠ i, z j = y j then f z else 0) = ∑ c, f (Function.update y i c) := by
  have : ∀ c, f (Function.update y i c) = ∑ z, if c = z i ∧ ∀ j ≠ i, z j = y j then f z else 0 := fun c => by
    rw [Finset.sum_eq_single (Function.update y i c)]
    · simp +contextual
    · intro z _ hz
      rw [ite_eq_right]
      rintro ⟨h1, h2⟩
      exact hz (Function.eq_update_iff.mpr ⟨h1.symm, h2⟩)
    · simp
  simp only [this]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun z _ => ?_
  simp [ite_and]

/-- A product of unitary matrices, one for every site, is unitary. -/
lemma tprod_conjTranspose_mul_self {U : I → Matrix X X ℂ} (hU : ∀ i, (U i)ᴴ * U i = 1) : (tprod U)ᴴ * tprod U = 1 := by
  ext x y
  have h : ∀ z, star (tprod U z x) * tprod U z y = ∏ i, star (U i (z i) (x i)) * U i (z i) (y i) := fun z => by
    rw [tprod, tprod, star_prod, Finset.prod_mul_distrib]
  simp only [Matrix.mul_apply, conjTranspose_apply, h]
  have h1 : ∀ i, ∑ b, star (U i b (x i)) * U i b (y i) = if x i = y i then 1 else 0 := fun i => by
    have := congrFun (congrFun (hU i) (x i)) (y i)
    rwa [Matrix.mul_apply, Matrix.one_apply] at this
  have h2 := Finset.prod_univ_sum (fun _ : I => (Finset.univ : Finset X)) fun i b => star (U i b (x i)) * U i b (y i)
  rw [Fintype.piFinset_univ] at h2
  rw [← h2, Finset.prod_congr rfl fun i _ => h1 i, Matrix.one_apply]
  by_cases hxy : x = y
  · simp [hxy]
  · obtain ⟨i, hi⟩ := Function.ne_iff.mp hxy
    rw [ite_eq_right hxy]
    exact Finset.prod_eq_zero (Finset.mem_univ i) (ite_eq_right hi)

/-- The diagonal of `Ω` in a product basis is a joint distribution. Its marginal on site `i` is the diagonal of the reduced matrix of site `i`. -/
lemma marginal_diag {U : I → Matrix X X ℂ} (hU : ∀ i, U i * (U i)ᴴ = 1) (Ω : Matrix (I → X) (I → X) ℂ) (i : I) (a : X) :
    ∑ x, (if x i = a then ((tprod U)ᴴ * Ω * tprod U) x x else 0) = ((U i)ᴴ * site i Ω * U i) a a := by
  have key : ∀ y z : I → X, ∑ x, (if x i = a then star (tprod U y x) * tprod U z x else 0) =
      if ∀ j ≠ i, z j = y j then star (U i (y i) a) * U i (z i) a else 0 := by
    intro y z
    let g : I → X → ℂ := fun j b => if j = i then (if b = a then star (U i (y i) a) * U i (z i) a else 0) else
      star (U j (y j) b) * U j (z j) b
    have h1 : ∀ x : I → X, (if x i = a then star (tprod U y x) * tprod U z x else 0) = ∏ j, g j (x j) := fun x => by
      have h2 : ∀ j ∈ Finset.univ.erase i, g j (x j) = star (U j (y j) (x j)) * U j (z j) (x j) := fun j hj => by
        simp [g, Finset.ne_of_mem_erase hj]
      rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i), Finset.prod_congr rfl h2, tprod, tprod, star_prod,
        ← Finset.prod_mul_distrib, ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i)]
      by_cases hx : x i = a <;> simp [g, hx]
    have h3 := Finset.prod_univ_sum (fun _ : I => (Finset.univ : Finset X)) g
    rw [Fintype.piFinset_univ] at h3
    have h4 : ∀ j ∈ Finset.univ.erase i, ∑ b, g j b = if z j = y j then 1 else 0 := fun j hj => by
      have h5 := congrFun (congrFun (hU j) (z j)) (y j)
      rw [Matrix.mul_apply, Matrix.one_apply] at h5
      rw [← h5]
      simp only [g, Finset.ne_of_mem_erase hj, ite_false, conjTranspose_apply]
      exact Finset.sum_congr rfl fun b _ => mul_comm _ _
    rw [Finset.sum_congr rfl fun x _ => h1 x, ← h3, ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i),
      Finset.prod_congr rfl h4]
    have h6 : ∑ b, g i b = star (U i (y i) a) * U i (z i) a := by simp [g]
    rw [h6]
    by_cases hz : ∀ j ≠ i, z j = y j
    · rw [ite_eq_left hz, Finset.prod_eq_one fun j hj => ite_eq_left (hz j (Finset.ne_of_mem_erase hj)), mul_one]
    · rw [ite_eq_right hz]
      push Not at hz
      obtain ⟨j, hj, hj'⟩ := hz
      rw [Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨hj, Finset.mem_univ j⟩) (ite_eq_right hj'), mul_zero]
  have lhs : ∑ x, (if x i = a then ((tprod U)ᴴ * Ω * tprod U) x x else 0) =
      ∑ y, ∑ z, Ω y z * ∑ x, (if x i = a then star (tprod U y x) * tprod U z x else 0) := by
    have h1 : ∀ x, (if x i = a then ((tprod U)ᴴ * Ω * tprod U) x x else 0) =
        ∑ y, ∑ z, Ω y z * (if x i = a then star (tprod U y x) * tprod U z x else 0) := fun x => by
      by_cases hx : x i = a
      · simp only [ite_eq_left hx, Matrix.mul_apply, conjTranspose_apply, Finset.sum_mul]
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun y _ => Finset.sum_congr rfl fun z _ => by ring
      · simp [hx]
    simp only [h1, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun y _ => Finset.sum_comm
  have rhs : ((U i)ᴴ * site i Ω * U i) a a =
      ∑ y : I → X, ∑ c, Ω y (Function.update y i c) * (star (U i (y i) a) * U i c a) := by
    rw [Finset.sum_comm, Matrix.mul_apply]
    refine Finset.sum_congr rfl fun c _ => ?_
    simp only [Matrix.mul_apply, conjTranspose_apply, site, Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun y _ => ?_
    simp only [mul_ite, ite_mul, mul_zero, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
    ring
  rw [lhs, rhs]
  refine Finset.sum_congr rfl fun y _ => ?_
  simp only [key, mul_ite, mul_zero]
  rw [sum_agree i y fun z => Ω y z * (star (U i (y i) a) * U i (z i) a)]
  simp

/-- **Subadditivity.** The entropy of a positive matrix of the sites `I` is at most the sum of the entropies of its reduced matrices, here in
homogeneous form. Node ln-density. -/
theorem entropyHom_le_sum_site {Ω : Matrix (I → X) (I → X) ℂ} (hΩ : Ω.PosSemidef) :
    entropyHom Ω ≤ ∑ i, entropyHom (site i Ω) := by
  have hR : ∀ i, (site i Ω).PosSemidef := fun i => site_posSemidef i hΩ
  choose U hU hU' h using fun i => exists_eq_conj_diagonal (hR i).1
  let d := fun i => (hR i).1.eigenvalues
  have hd : ∀ i a, 0 ≤ d i a := fun i => (hR i).eigenvalues_nonneg
  set W := tprod U with hW
  have hW1 : W * Wᴴ = 1 := mul_eq_one_comm.mp (tprod_conjTranspose_mul_self hU)
  let p : (I → X) → ℝ := fun x => ((Wᴴ * Ω * W) x x).re
  have hp : ∀ x, 0 ≤ p x := fun x => (Complex.le_def.mp (hΩ.conjTranspose_mul_mul_same W).diag_nonneg).1
  set P := ∑ x, p x with hP
  have hmarg : ∀ i a, ∑ x, (if x i = a then p x else 0) = d i a := fun i a => by
    have h1 : (U i)ᴴ * site i Ω * U i = diagonal fun a => (d i a : ℂ) := by
      conv_lhs => rw [h i]
      simp only [Matrix.mul_assoc, hU, Matrix.mul_one]
      rw [← Matrix.mul_assoc, hU, Matrix.one_mul]
    have h2 := congrArg Complex.re (marginal_diag hU' Ω i a)
    rw [h1, diagonal_apply_eq, Complex.ofReal_re, Complex.re_sum] at h2
    rw [← h2]
    exact Finset.sum_congr rfl fun x _ => by split_ifs <;> simp [p, hW]
  have hmean : ∀ i (f : X → ℝ), ∑ x, p x * f (x i) = ∑ a, d i a * f a := fun i f => by
    simp only [← hmarg, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun x _ => by simp
  have hPd : ∀ i, ∑ a, d i a = P := fun i => by
    have := hmean i fun _ => 1
    simpa using this.symm
  have hle : ∀ i x, p x ≤ d i (x i) := fun i x => by
    rw [← hmarg i (x i)]
    refine le_trans (by simp) (Finset.single_le_sum (f := fun y => if y i = x i then p y else 0) (fun y _ => ?_)
      (Finset.mem_univ x))
    split_ifs
    exacts [hp y, le_rfl]
  let c : (I → X) → ℝ := fun x => ∏ i, d i (x i)
  have hc : ∀ x, 0 ≤ c x := fun x => Finset.prod_nonneg fun i _ => hd i _
  have h0 : ∀ x, c x = 0 → p x = 0 := fun x hx => by
    obtain ⟨i, _, hi⟩ := Finset.prod_eq_zero_iff.mp hx
    exact le_antisymm ((hle i x).trans hi.le) (hp x)
  have hC : ∑ x, c x = P ^ Fintype.card I := by
    have h2 := Finset.prod_univ_sum (fun _ : I => (Finset.univ : Finset X)) d
    rw [Fintype.piFinset_univ] at h2
    rw [← h2, Finset.prod_congr rfl fun i _ => hPd i, Finset.prod_const, Finset.card_univ]
  have hlog : ∑ x, p x * Real.log (c x) = ∑ i, ∑ a, d i a * Real.log (d i a) := by
    rw [← Finset.sum_congr rfl fun i _ => hmean i fun a => Real.log (d i a), Finset.sum_comm]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [← Finset.mul_sum]
    by_cases hx : c x = 0
    · simp [h0 x hx]
    · rw [Real.log_prod fun i _ => (Finset.prod_ne_zero_iff.mp hx) i (Finset.mem_univ i)]
  have hsite : ∀ i, entropyHom (site i Ω) = -∑ a, d i a * Real.log (d i a) + P * Real.log P := fun i => by
    rw [entropyHom, entropy_eq_sum (hR i).1, re_trace_eq_sum_eigenvalues (hR i).1]
    change ∑ a, Real.negMulLog (d i a) - Real.negMulLog (∑ a, d i a) = _
    rw [hPd]
    simp only [Real.negMulLog, neg_mul, Finset.sum_neg_distrib]
    ring
  refine (entropyHom_le_diag hΩ hW1).trans ((gibbs hp hc h0).trans (le_of_eq ?_))
  rw [hlog, hC, Real.log_pow, Finset.sum_congr rfl fun i _ => hsite i, Finset.sum_add_distrib, Finset.sum_neg_distrib,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← hP]
  ring

end subadditive

/-! ### Mixtures and refreshed sites -/

section mix

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- A mixture of two positive matrices of the same trace `t`: the entropy is at most the mean plus `t` times the entropy of a coin with bias `s`. -/
lemma entropyHom_mix_le {A B : Matrix n n ℂ} (hA : A.PosSemidef) (hB : B.PosSemidef) (h : B.trace.re = A.trace.re) {s : ℝ}
    (h0 : 0 ≤ s) (h1 : s ≤ 1) : entropyHom (((1 - s : ℝ) : ℂ) • A + (s : ℂ) • B) ≤
      (1 - s) * entropyHom A + s * entropyHom B + A.trace.re * Real.binEntropy s := by
  have hs : (0 : ℂ) ≤ ((1 - s : ℝ) : ℂ) := by exact_mod_cast sub_nonneg.mpr h1
  have hs' : (0 : ℂ) ≤ (s : ℂ) := by exact_mod_cast h0
  have key := entropy_add_le (hA.smul hs) (hB.smul hs')
  rw [entropy_smul hA.1, entropy_smul hB.1, h] at key
  have ht : (((1 - s : ℝ) : ℂ) • A + (s : ℂ) • B).trace.re = A.trace.re := by
    rw [trace_add, trace_smul, trace_smul, smul_eq_mul, smul_eq_mul, Complex.add_re, Complex.re_ofReal_mul,
      Complex.re_ofReal_mul, h]
    ring
  rw [entropyHom, ht, entropyHom, entropyHom, h, Real.binEntropy_eq_negMulLog_add_negMulLog_one_sub]
  linarith

variable {α S : Type*} [Fintype α] [DecidableEq α] [Fintype S] [DecidableEq S]

omit [DecidableEq α] [Fintype S] in
/-- Replacing the site `k` by a fresh system in the state `r`, written as a tensor product of `r` and the rest. -/
lemma refresh_eq_kronecker (k : S) (r : Matrix α α ℂ) (A : Matrix (S → α) (S → α) ℂ) :
    refresh k r A = (r ⊗ₖ ptrace (A.submatrix (Equiv.funSplitAt k α).symm (Equiv.funSplitAt k α).symm)).submatrix
      (Equiv.funSplitAt k α) (Equiv.funSplitAt k α) := by
  have h : ∀ (x : S → α) (b : α), (Equiv.funSplitAt k α).symm (b, ((Equiv.funSplitAt k α) x).2) = Function.update x k b := by
    intro x b
    ext j
    by_cases hj : j = k
    · subst hj; simp [Equiv.funSplitAt, Equiv.piSplitAt]
    · simp [Equiv.funSplitAt, Equiv.piSplitAt, hj]
  ext x y
  rw [submatrix_apply, kroneckerMap_apply, ptrace, refresh]
  simp only [submatrix_apply, h]
  rfl

omit [DecidableEq α] [Fintype S] in
lemma refresh_posSemidef (k : S) {r : Matrix α α ℂ} (hr : r.PosSemidef) {A : Matrix (S → α) (S → α) ℂ} (hA : A.PosSemidef) :
    (refresh k r A).PosSemidef := by
  classical
  rw [refresh_eq_kronecker]
  exact (hr.kronecker (ptrace_posSemidef (hA.submatrix _))).submatrix _

lemma trace_submatrix_equiv {m n : Type*} [Fintype m] [Fintype n] (e : m ≃ n) (A : Matrix n n ℂ) :
    (A.submatrix e e).trace = A.trace := e.sum_comp fun i => A i i

omit [DecidableEq α] in
lemma trace_refresh (k : S) {r : Matrix α α ℂ} (hr : r.trace = 1) (A : Matrix (S → α) (S → α) ℂ) :
    (refresh k r A).trace = A.trace := by
  rw [refresh_eq_kronecker, trace_submatrix_equiv, trace_kronecker, hr, one_mul, trace_ptrace, trace_submatrix_equiv]

/-- Replacing one site by a fresh state raises the entropy by at most `2 log d`, `d` the number of basis states of the site. -/
lemma entropyHom_refresh_le (k : S) {r : Matrix α α ℂ} (hr : r ∈ states α) {A : Matrix (S → α) (S → α) ℂ} (hA : A.PosSemidef) :
    entropyHom (refresh k r A) ≤ entropyHom A + 2 * A.trace.re * Real.log (Fintype.card α) := by
  set A' := A.submatrix (Equiv.funSplitAt k α).symm (Equiv.funSplitAt k α).symm with hA'
  have hP : A'.PosSemidef := hA.submatrix _
  have h1 := entropyHom_ptrace_le hP
  have h2 : A'.trace = A.trace := trace_submatrix_equiv _ _
  have h3 : entropyHom A' = entropyHom A := entropyHom_submatrix _ _
  have h4 := entropy_le_log hr.1 hr.2
  have h5 : 0 ≤ A.trace.re := (Complex.le_def.mp hA.trace_nonneg).1
  have h6 := mul_le_mul_of_nonneg_left h4 h5
  have h7 : entropyHom (refresh k r A) = A.trace.re * entropy r + entropyHom (ptrace A') := by
    rw [refresh_eq_kronecker, entropyHom_submatrix, entropyHom, entropy_kronecker hr.1.1 (ptrace_posSemidef hP).1,
      trace_kronecker, hr.2, one_mul, trace_ptrace, h2, entropyHom, trace_ptrace, h2, Complex.one_re]
    ring
  rw [h2, h3] at h1
  rw [h7]
  linarith

end mix

/-! ### Alice's part -/

section alice

variable {α β S I : Type*} [Fintype S] [DecidableEq S] [Fintype I] [DecidableEq I] [Fintype α] [Fintype β]

lemma trace_alice (θ : Matrix (S → α × β) (S → α × β) ℂ) : (alice θ).trace = θ.trace :=
  sum_schmidt fun x => θ x x

omit [Fintype α] in
lemma alice_posSemidef {θ : Matrix (S → α × β) (S → α × β) ℂ} (h : θ.PosSemidef) : (alice θ).PosSemidef := by
  have : alice θ = ∑ b : S → β, θ.submatrix (fun a s => (a s, b s)) fun a s => (a s, b s) := by
    ext a a'; simp [alice, Matrix.sum_apply]
  rw [this]
  exact posSemidef_sum _ fun b _ => h.submatrix _

omit [Fintype α] in
lemma alice_add (θ τ : Matrix (S → α × β) (S → α × β) ℂ) : alice (θ + τ) = alice θ + alice τ := by
  ext a a'; simp [alice, Finset.sum_add_distrib]

omit [Fintype α] in
lemma alice_smul (c : ℂ) (θ : Matrix (S → α × β) (S → α × β) ℂ) : alice (c • θ) = c • alice θ := by
  ext a a'; simp [alice, Finset.mul_sum]

/-- Alice's reduced matrix of the state of one pair. -/
def aliceOne (ρ : Matrix (α × β) (α × β) ℂ) : Matrix α α ℂ := fun a a' => ∑ b, ρ (a, b) (a', b)

lemma aliceOne_mem_states {ρ : Matrix (α × β) (α × β) ℂ} (h : ρ ∈ states (α × β)) : aliceOne ρ ∈ states α := by
  refine ⟨?_, ?_⟩
  · have : aliceOne ρ = ∑ b, ρ.submatrix (fun a => (a, b)) fun a => (a, b) := by
      ext a a'; simp [aliceOne, Matrix.sum_apply]
    rw [this]
    exact posSemidef_sum _ fun b _ => h.1.submatrix _
  · rw [← h.2]
    simp only [Matrix.trace, Matrix.diag, aliceOne, Fintype.sum_prod_type]

omit [Fintype α] in
/-- The value at `k` and the values elsewhere are summed independently. -/
lemma sum_mul_sum_update (k : S) (f : β → ℂ) (g : (S → β) → ℂ) :
    ∑ b : S → β, f (b k) * ∑ d, g (Function.update b k d) = (∑ e, f e) * ∑ b, g b := by
  have h : ∑ p : (S → β) × β, f (p.1 k) * g (Function.update p.1 k p.2) = ∑ p : (S → β) × β, f p.2 * g p.1 := by
    refine Fintype.sum_equiv ⟨fun p => (Function.update p.1 k p.2, p.1 k), fun p => (Function.update p.1 k p.2, p.1 k),
      fun p => by simp, fun p => by simp⟩ _ _ fun p => rfl
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at h
  simp only [Finset.mul_sum] at h ⊢
  rw [h]
  simp only [Finset.sum_mul]

/-- Refreshing a pair refreshes Alice's half of it. -/
lemma alice_refresh (k : S) (ρ : Matrix (α × β) (α × β) ℂ) (θ : Matrix (S → α × β) (S → α × β) ℂ) :
    alice (refresh k ρ θ) = refresh k (aliceOne ρ) (alice θ) := by
  have hu : ∀ (a : S → α) (b : S → β) (c : α) (d : β), Function.update (fun s => (a s, b s)) k (c, d) =
      fun s => (Function.update a k c s, Function.update b k d s) := by
    intro a b c d
    ext s <;> by_cases hs : s = k
    · subst hs; simp
    · simp [hs]
    · subst hs; simp
    · simp [hs]
  ext a a'
  rw [alice, refresh, aliceOne]
  simp only [refresh, alice, Fintype.sum_prod_type, hu]
  rw [Finset.sum_comm (s := (Finset.univ : Finset α)), ← sum_mul_sum_update k]
  exact Finset.sum_congr rfl fun b _ => by rw [Finset.sum_comm]

/-- Alice's reduced matrix of a matrix of the blocks `I`, as a matrix of the blocks `I`. -/
def aliceBlocks (ω : Matrix (I → S → α × β) (I → S → α × β) ℂ) : Matrix (I → S → α) (I → S → α) ℂ :=
  fun x y => ∑ b : I → S → β, ω (fun i s => (x i s, b i s)) fun i s => (y i s, b i s)

omit [Fintype α] in
lemma alice_ungroupMat (ω : Matrix (I → S → α × β) (I → S → α × β) ℂ) :
    alice (ungroupMat ω) = (aliceBlocks ω).submatrix (Equiv.curry I S α) (Equiv.curry I S α) := by
  ext x y
  exact Fintype.sum_equiv (Equiv.curry I S β) _ _ fun b => rfl

/-- Alice's part of the block `i` is the block `i` of Alice's part. -/
lemma alice_site [DecidableEq α] [DecidableEq β] (i : I) (ω : Matrix (I → S → α × β) (I → S → α × β) ℂ) :
    alice (site i ω) = site i (aliceBlocks ω) := by
  ext x y
  let e : (I → S → α × β) ≃ (I → S → α) × (I → S → β) :=
    ⟨fun z => (fun i s => (z i s).1, fun i s => (z i s).2), fun p i s => (p.1 i s, p.2 i s), fun _ => rfl, fun _ => rfl⟩
  have h1 : ∀ z : I → S → α × β, ∑ b : S → β, (if z i = (fun s => (x s, b s)) then
      ω z (Function.update z i fun s => (y s, b s)) else 0) =
      if (e z).1 i = x then ω z (Function.update z i fun s => (y s, (e z).2 i s)) else 0 := by
    intro z
    rw [Finset.sum_eq_single ((e z).2 i)]
    · refine if_congr ⟨fun h => ?_, fun h => ?_⟩ rfl rfl
      · funext s; exact congrArg Prod.fst (congrFun h s)
      · funext s; exact Prod.ext (congrFun h s) rfl
    · intro b _ hb
      rw [ite_eq_right]
      intro h
      exact hb (funext fun s => (congrArg Prod.snd (congrFun h s)).symm)
    · simp
  simp only [alice, site, aliceBlocks]
  rw [Finset.sum_comm, Finset.sum_congr rfl fun z _ => h1 z]
  have h2 : ∀ (c : Prop) [Decidable c] (f : (I → S → β) → ℂ), (if c then ∑ b, f b else 0) = ∑ b, if c then f b else 0 := by
    intro c _ f
    split_ifs <;> simp
  rw [Finset.sum_congr rfl fun u _ => h2 _ _, ← Fintype.sum_prod_type']
  refine Fintype.sum_equiv e _ _ fun z => ?_
  refine if_congr Iff.rfl ?_ rfl
  congr 1
  funext j s
  by_cases hj : j = i
  · subst hj; simp
  · simp [hj]; rfl

end alice

/-! ### The instance -/

variable {α β S : Type*}

open Classical in
/-- The entropy of Alice's part of a positive semidefinite matrix `θ`, in homogeneous form: `entropy (alice θ) - (-t log t)`, `t = tr θ`. For a state
it is the entropy of `alice θ` (`partEntropy_of_trace_eq_one`). -/
noncomputable def partEntropy [Finite S] [Fintype α] [Fintype β] (θ : Matrix (S → α × β) (S → α × β) ℂ) : ℝ :=
  letI := Fintype.ofFinite S; entropy (alice θ) - Real.negMulLog θ.trace.re

section

variable [Fintype S] [DecidableEq S] [Fintype α] [DecidableEq α] [Fintype β]

lemma partEntropy_eq (θ : Matrix (S → α × β) (S → α × β) ℂ) :
    partEntropy θ = entropy (alice θ) - Real.negMulLog θ.trace.re := by
  have h : ∀ (i i' : Fintype S) (d d' : DecidableEq S) (c c' : DecidableEq α),
      @entropy _ (@Pi.instFintype S _ d i _) (@Fintype.decidablePiFintype _ _ (fun _ => c) i) (@alice α β S i d _ θ) -
        Real.negMulLog (@Matrix.trace _ _ (@Pi.instFintype S _ d i _) _ θ).re =
      @entropy _ (@Pi.instFintype S _ d' i' _) (@Fintype.decidablePiFintype _ _ (fun _ => c') i') (@alice α β S i' d' _ θ) -
        Real.negMulLog (@Matrix.trace _ _ (@Pi.instFintype S _ d' i' _) _ θ).re := by
    intro i i' d d' c c'
    obtain rfl := Subsingleton.elim i i'
    obtain rfl := Subsingleton.elim d d'
    obtain rfl := Subsingleton.elim c c'
    rfl
  exact h _ _ _ _ _ _

lemma partEntropy_eq_entropyHom (θ : Matrix (S → α × β) (S → α × β) ℂ) : partEntropy θ = entropyHom (alice θ) := by
  rw [partEntropy_eq, entropyHom, trace_alice]

/-- For a state `θ` the cost of the part is the entropy of Alice's reduced matrix. Node ln-density. -/
theorem partEntropy_of_trace_eq_one {θ : Matrix (S → α × β) (S → α × β) ℂ} (h : θ.trace = 1) :
    partEntropy θ = entropy (alice θ) := by
  rw [partEntropy_eq, h]; simp

/-- `partEntropy (c θ) = c · partEntropy θ` for a Hermitian matrix `θ` and a real number `c`, in particular for a positive `θ` and `c ≥ 0`.
Node ln-density. -/
theorem partEntropy_smul {θ : Matrix (S → α × β) (S → α × β) ℂ} (h : θ.PosSemidef) (c : ℝ) :
    partEntropy ((c : ℂ) • θ) = c * partEntropy θ := by
  rw [partEntropy_eq_entropyHom, partEntropy_eq_entropyHom, alice_smul, entropyHom_smul (alice_posSemidef h).1]

end

/-- `(h₂(s) + 2 s L) / √s → 0` as `s → 0`, where `h₂(s)` is the entropy of a coin with bias `s`. -/
lemma binEntropy_add_isLittleO (L : ℝ) : (fun s : ℝ => Real.binEntropy s + 2 * s * L) =o[𝓝[>] 0] fun s => √s := by
  have h1 : Tendsto (fun s : ℝ => -(Real.log s * s ^ (1 / 2 : ℝ)) + (1 + 2 * |L|) * √s) (𝓝[>] 0) (𝓝 0) := by
    have h2 := (tendsto_log_mul_rpow_nhdsGT_zero (r := 1 / 2) (by norm_num)).neg
    have h3 : Tendsto (fun s : ℝ => (1 + 2 * |L|) * √s) (𝓝[>] 0) (𝓝 0) := by
      have : Continuous fun s : ℝ => (1 + 2 * |L|) * √s := by fun_prop
      simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
    simpa using h2.add h3
  have h4 : (fun s : ℝ => (-(Real.log s * s ^ (1 / 2 : ℝ)) + (1 + 2 * |L|) * √s) * √s) =o[𝓝[>] 0] fun s => √s := by
    simpa using ((isLittleO_one_iff ℝ).mpr h1).mul_isBigO (isBigO_refl (fun s : ℝ => √s) (𝓝[>] 0))
  refine IsBigO.trans_isLittleO (IsBigO.of_bound 1 ?_) h4
  filter_upwards [Ioo_mem_nhdsGT (show (0 : ℝ) < 1 by norm_num)] with s hs
  have hss : √s * √s = s := Real.mul_self_sqrt hs.1.le
  have e1 : (-(Real.log s * s ^ (1 / 2 : ℝ)) + (1 + 2 * |L|) * √s) * √s = Real.negMulLog s + s + 2 * s * |L| := by
    rw [← Real.sqrt_eq_rpow, Real.negMulLog]
    linear_combination (-Real.log s + 1 + 2 * |L|) * hss
  have b1 : 0 ≤ Real.negMulLog s := Real.negMulLog_nonneg hs.1.le hs.2.le
  have b2 : 0 ≤ Real.negMulLog (1 - s) := Real.negMulLog_nonneg (by linarith [hs.2]) (by linarith [hs.1])
  have b3 : Real.negMulLog (1 - s) ≤ s := by
    have := Real.negMulLog_le_one_sub_self (x := 1 - s) (by linarith [hs.2])
    linarith
  rw [e1, one_mul, Real.binEntropy_eq_negMulLog_add_negMulLog_one_sub, Real.norm_eq_abs, Real.norm_eq_abs,
    abs_of_nonneg (a := Real.negMulLog s + s + 2 * s * |L|) (by have := hs.1; positivity)]
  have b4 : |2 * s * L| = 2 * s * |L| := by rw [abs_mul, abs_of_pos (by linarith [hs.1])]
  calc |Real.negMulLog s + Real.negMulLog (1 - s) + 2 * s * L|
      ≤ |Real.negMulLog s + Real.negMulLog (1 - s)| + |2 * s * L| := abs_add_le _ _
    _ ≤ _ := by rw [b4, abs_of_nonneg (add_nonneg b1 b2)]; linarith

/-- **The entropy of Alice's part is a cost of parts for the entropy of entanglement.** For a positive semidefinite matrix `θ` of many pairs
`h θ = entropy (alice θ) - (-t log t)`, `t = tr θ`; for a state it is the entropy of Alice's reduced matrix. On a pure state it is the entropy of
entanglement, it is superadditive (concave), the entropy of a vector of many blocks is at most the sum of the entropies of the blocks, and to replace one
pair with probability `s` by a fresh one costs at most `h₂(s) + 2 s log |α|`, `h₂` the entropy of a coin. Node ln-density. -/
noncomputable def aliceEntropy (α β : Type*) [Fintype α] [DecidableEq α] [Fintype β] [DecidableEq β] : PartCost (entanglement α β) where
  h := partEntropy
  δ s := Real.binEntropy s + 2 * s * Real.log (Fintype.card α)
  δ_small := binEntropy_add_isLittleO _
  pure {S} _ χ := by
    classical
    let := Fintype.ofFinite S
    rw [partEntropy_eq, entanglement_cost, alice_proj, trace_proj, Complex.ofReal_re]
  superadd hω hτ := by
    simp only [partEntropy_eq_entropyHom, alice_add]
    exact entropyHom_add_le (alice_posSemidef hω) (alice_posSemidef hτ)
  subadd {I S} _ _ _ _ χ := by
    have h1 : (entanglement α β).cost (ungroup χ) = entropyHom (aliceBlocks (proj χ)) := by
      rw [← entropyHom_submatrix (Equiv.curry I S α), ← alice_ungroupMat, ← proj_ungroup, entropyHom, trace_alice, trace_proj,
        Complex.ofReal_re, alice_proj, entanglement_cost]
    have h2 : (aliceBlocks (proj χ)).PosSemidef := by
      have h3 : (proj (ungroup χ)).PosSemidef := posSemidef_vecMulVec_self_star _
      have h4 := (alice_posSemidef h3).submatrix (Equiv.curry I S α).symm
      rw [proj_ungroup, alice_ungroupMat] at h4
      rwa [submatrix_submatrix, Equiv.self_comp_symm, submatrix_id_id] at h4
    rw [h1]
    refine (entropyHom_le_sum_site h2).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl fun i _ => by rw [partEntropy_eq_entropyHom, alice_site]
  refresh {S} _ _ k ρ θ s hρ hθ hs hs1 := by
    have hA := alice_posSemidef hθ
    have hr := aliceOne_mem_states hρ
    simp only [partEntropy_eq_entropyHom, alice_add, alice_smul, alice_refresh]
    have h1 := entropyHom_mix_le hA (refresh_posSemidef k hr.1 hA) (by rw [trace_refresh k hr.2]) hs.le hs1
    have h2 := mul_le_mul_of_nonneg_left (entropyHom_refresh_le k hr hA) hs.le
    rw [trace_alice] at h1 h2
    linarith

end ConvexRoofs
