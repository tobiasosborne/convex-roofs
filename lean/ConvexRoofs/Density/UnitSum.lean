import ConvexRoofs.Basic

/-!
# A positive matrix with integer trace is a sum of projectors on unit vectors

This is the weak form of the theorem of Schur and Horn that the block construction needs. Two vectors `a`, `b` may be
replaced by `cos θ a + sin θ b` and `-sin θ a + cos θ b` without changing `|a⟩⟨a| + |b⟩⟨b|`. If one is shorter than `1` and the
other longer, some angle makes the first one a unit vector. Repeat.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ : Type*} [Fintype ι]

omit [Fintype ι] in
/-- Rotating two members of a preparation into each other does not change what they prepare. -/
lemma vecMulVec_rotate (a b : ι → ℂ) (θ : ℝ) :
    vecMulVec ((Real.cos θ : ℂ) • a + (Real.sin θ : ℂ) • b) (star ((Real.cos θ : ℂ) • a + (Real.sin θ : ℂ) • b)) +
      vecMulVec (-(Real.sin θ : ℂ) • a + (Real.cos θ : ℂ) • b) (star (-(Real.sin θ : ℂ) • a + (Real.cos θ : ℂ) • b)) =
    vecMulVec a (star a) + vecMulVec b (star b) := by
  have h : (Real.sin θ : ℂ) ^ 2 + (Real.cos θ : ℂ) ^ 2 = 1 := by
    exact_mod_cast Real.sin_sq_add_cos_sq θ
  ext i j
  simp only [Matrix.add_apply, vecMulVec_apply, Pi.add_apply, Pi.smul_apply, Pi.star_apply, smul_eq_mul, star_add,
    star_mul', Complex.star_def, Complex.conj_ofReal, map_neg]
  linear_combination (a i * (starRingEnd ℂ) (a j) + b i * (starRingEnd ℂ) (b j)) * h

/-- Between a vector shorter than one and a vector longer than one there is a rotation that makes the first one a unit vector. -/
lemma exists_rotate_normSq_eq_one {a b : ι → ℂ} (ha : normSq a ≤ 1) (hb : 1 ≤ normSq b) :
    ∃ θ : ℝ, normSq ((Real.cos θ : ℂ) • a + (Real.sin θ : ℂ) • b) = 1 := by
  have hc : Continuous fun θ : ℝ => normSq ((Real.cos θ : ℂ) • a + (Real.sin θ : ℂ) • b) := by
    refine continuous_normSq.comp ?_
    fun_prop
  have h := intermediate_value_Icc (f := fun θ : ℝ => normSq ((Real.cos θ : ℂ) • a + (Real.sin θ : ℂ) • b))
    (a := 0) (b := Real.pi / 2) (by positivity) hc.continuousOn
  obtain ⟨θ, -, hθ⟩ := h (show (1 : ℝ) ∈ Set.Icc _ _ by simpa using ⟨ha, hb⟩)
  exact ⟨θ, hθ⟩

/-- If the squared lengths of a family add up to the number of its members, then some family of unit vectors with the same labels prepares the
same matrix. -/
theorem exists_unit_cov_eq [Fintype κ] (ψ : κ → ι → ℂ) (h : ∑ k, normSq (ψ k) = Fintype.card κ) :
    ∃ φ : κ → ι → ℂ, (∀ k, normSq (φ k) = 1) ∧ cov φ = cov ψ := by
  classical
  induction hm : (Finset.univ.filter fun k => normSq (ψ k) ≠ 1).card using Nat.strong_induction_on generalizing ψ with
  | _ m ih =>
  by_cases h1 : ∀ k, normSq (ψ k) = 1
  · exact ⟨ψ, h1, rfl⟩
  have hs : ∑ k, normSq (ψ k) = ∑ _k : κ, (1 : ℝ) := by simpa using h
  obtain ⟨a, ha⟩ : ∃ a, normSq (ψ a) < 1 := by
    by_contra! H
    exact h1 fun k => ((Finset.sum_eq_sum_iff_of_le fun k _ => H k).1 hs.symm k (Finset.mem_univ k)).symm
  obtain ⟨b, hb⟩ : ∃ b, 1 < normSq (ψ b) := by
    by_contra! H
    exact h1 fun k => (Finset.sum_eq_sum_iff_of_le fun k _ => H k).1 hs k (Finset.mem_univ k)
  have hab : a ≠ b := by rintro rfl; linarith
  obtain ⟨θ, hθ⟩ := exists_rotate_normSq_eq_one ha.le hb.le
  set φ : κ → ι → ℂ := fun k => if k = a then (Real.cos θ : ℂ) • ψ a + (Real.sin θ : ℂ) • ψ b else
    if k = b then -(Real.sin θ : ℂ) • ψ a + (Real.cos θ : ℂ) • ψ b else ψ k with hφ
  have hφa : φ a = (Real.cos θ : ℂ) • ψ a + (Real.sin θ : ℂ) • ψ b := by simp [hφ]
  have hφb : φ b = -(Real.sin θ : ℂ) • ψ a + (Real.cos θ : ℂ) • ψ b := by simp [hφ, hab.symm]
  have hφk : ∀ k, k ≠ a ∧ k ≠ b → φ k = ψ k := fun k hk => by simp [hφ, hk.1, hk.2]
  have hcov : cov φ = cov ψ := by
    rw [← sub_eq_zero, cov, cov, ← Finset.sum_sub_distrib,
      Fintype.sum_eq_add a b hab fun k hk => by rw [hφk k hk, sub_self], hφa, hφb,
      sub_add_sub_comm, vecMulVec_rotate, sub_self]
  have hsum : ∑ k, normSq (φ k) = Fintype.card κ := by rw [← h, ← re_trace_cov, ← re_trace_cov, hcov]
  obtain ⟨χ, hχ, hχc⟩ := ih _ (by
    rw [← hm]
    refine Finset.card_lt_card (Finset.ssubset_iff_of_subset ?_ |>.2 ⟨a, ?_, ?_⟩)
    · intro k hk
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk ⊢
      by_cases hka : k = a
      · subst hka; exact ha.ne
      by_cases hkb : k = b
      · subst hkb; exact hb.ne'
      · rwa [hφk k ⟨hka, hkb⟩] at hk
    · simpa using ha.ne
    · simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_not, hφa]; exact hθ) φ hsum rfl
  exact ⟨χ, hχ, hχc.trans hcov⟩

/-- A positive semidefinite matrix of size at most `k` and trace `k` is a sum of `k` projectors on unit vectors. -/
theorem exists_unit_cov_of_trace {A : Matrix ι ι ℂ} (hA : A.PosSemidef) {k : ℕ} (hk : Fintype.card ι ≤ k)
    (ht : A.trace = k) : ∃ φ : Fin k → ι → ℂ, (∀ j, normSq (φ j) = 1) ∧ cov φ = A := by
  obtain ⟨ψ, rfl⟩ := exists_cov_eq hA
  let e : Fin k ≃ ι ⊕ Fin (k - Fintype.card ι) := Fintype.equivOfCardEq (by simp; omega)
  have hc : cov (Sum.elim ψ (fun _ : Fin (k - Fintype.card ι) => (0 : ι → ℂ)) ∘ e) = cov ψ := by
    rw [cov_comp_equiv, cov_sumElim]; simp [cov]
  obtain ⟨φ, hφ, hφc⟩ := exists_unit_cov_eq (Sum.elim ψ (fun _ : Fin (k - Fintype.card ι) => (0 : ι → ℂ)) ∘ e) (by
    rw [← re_trace_cov, hc, ht]; simp)
  exact ⟨φ, hφ, hφc.trans hc⟩

end ConvexRoofs
