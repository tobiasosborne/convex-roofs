import ConvexRoofs.Core.TwoCosts

/-!
# The roof in the usual words

A mixture of pure states is a finite list of weights `p k > 0` with sum one and unit vectors `u k`. This file says that the roof
defined with vectors of any length is the usual one, the least average `∑ k, p k * F (u k)` over the mixtures
`∑ k, p k • |u k⟩⟨u k| = ρ`, and states the theorem on two costs for mixtures. Node `ln-core`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- `ρ` is the mixture of the pure states `u k` with the weights `p k`: the weights are positive and add up to one, the vectors have
length one, and `∑ k, p k • |u k⟩⟨u k| = ρ`. -/
structure IsMixture (p : κ → ℝ) (u : κ → ι → ℂ) (ρ : Matrix ι ι ℂ) : Prop where
  pos : ∀ k, 0 < p k
  sum_eq_one : ∑ k, p k = 1
  normSq_eq_one : ∀ k, normSq (u k) = 1
  sum_eq : ∑ k, p k • vecMulVec (u k) (star (u k)) = ρ

private lemma norm_sqrt_sq {p : ℝ} (hp : 0 ≤ p) : ‖((√p : ℝ) : ℂ)‖ ^ 2 = p := by
  rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt hp]

omit [Fintype ι] in
/-- A sum over the members that are not zero is the sum over all members. -/
private lemma sum_ne_zero {A : Type*} [AddCommMonoid A] {ψ : κ → ι → ℂ} [DecidablePred fun k => ψ k ≠ 0]
    {n : ℕ} (e : Fin n ≃ {k // ψ k ≠ 0}) (f : κ → A) (hf : ∀ k, ψ k = 0 → f k = 0) : ∑ k, f (e k) = ∑ k, f k := by
  rw [Equiv.sum_comp e fun k => f k, ← Finset.sum_subtype (Finset.univ.filter fun k => ψ k ≠ 0) (by simp) f]
  exact Finset.sum_filter_of_ne fun k _ h h0 => h (hf k h0)

/-- With the weights absorbed in the lengths, a mixture is a preparation. -/
lemma IsMixture.cov_eq {p : κ → ℝ} {u : κ → ι → ℂ} {ρ : Matrix ι ι ℂ} (h : IsMixture p u ρ) :
    cov (fun k => ((√(p k) : ℝ) : ℂ) • u k) = ρ := by
  rw [← h.sum_eq, cov]
  refine Finset.sum_congr rfl fun k _ => ?_
  have h1 := cov_smul ((√(p k) : ℝ) : ℂ) fun _ : Unit => u k
  simp only [cov, Finset.univ_unique, Finset.sum_singleton, norm_sqrt_sq (h.pos k).le] at h1
  rw [h1]; ext i j; simp

/-- Every preparation of a matrix of trace one is a mixture, once the zero vectors are dropped: the members `u k` are the
directions of the nonzero vectors `ψ (e k)` and the weights are their squared lengths. -/
lemma exists_isMixture {ψ : κ → ι → ℂ} (h1 : (cov ψ).trace = 1) :
    ∃ (n : ℕ) (p : Fin n → ℝ) (u : Fin n → ι → ℂ) (e : Fin n → κ), n ≤ Fintype.card κ ∧ IsMixture p u (cov ψ) ∧
      (∀ k, p k = normSq (ψ (e k)) ∧ ψ (e k) = ((√(p k) : ℝ) : ℂ) • u k) ∧
      ∀ F : (ι → ℂ) → ℝ, IsCost F → ∑ k, p k * F (u k) = ∑ k, F (ψ k) := by
  classical
  let s := {k // ψ k ≠ 0}
  let e : Fin (Fintype.card s) ≃ s := (Fintype.equivFin s).symm
  let p : Fin (Fintype.card s) → ℝ := fun k => normSq (ψ (e k))
  have hp (k) : 0 < p k := lt_of_le_of_ne (normSq_nonneg _) fun h => (e k).2 (normSq_eq_zero.mp h.symm)
  have hs (k) : ((√(p k) : ℝ) : ℂ) ≠ 0 := by
    exact_mod_cast (Real.sqrt_pos.mpr (hp k)).ne'
  let u : Fin (Fintype.card s) → ι → ℂ := fun k => ((√(p k) : ℝ) : ℂ)⁻¹ • ψ (e k)
  have hu (k) : ψ (e k) = ((√(p k) : ℝ) : ℂ) • u k := by
    simp only [u, smul_smul, mul_inv_cancel₀ (hs k), one_smul]
  have hcost (F : (ι → ℂ) → ℝ) (hF : IsCost F) (k) : p k * F (u k) = F (ψ (e k)) := by
    conv_rhs => rw [hu k, hF, norm_sqrt_sq (hp k).le]
  have hproj (k) : p k • vecMulVec (u k) (star (u k)) = vecMulVec (ψ (e k)) (star (ψ (e k))) := by
    have h2 := cov_smul ((√(p k) : ℝ) : ℂ) fun _ : Unit => u k
    simp only [cov, Finset.univ_unique, Finset.sum_singleton, norm_sqrt_sq (hp k).le, ← hu k] at h2
    rw [h2]; ext i j; simp
  refine ⟨_, p, u, fun k => e k, Fintype.card_subtype_le _, ⟨hp, ?_, fun k => ?_, ?_⟩, fun k => ⟨rfl, hu k⟩, fun F hF => ?_⟩
  · rw [sum_ne_zero e (fun k => normSq (ψ k)) fun k h => by rw [h, isCost_normSq.map_zero], ← re_trace_cov, h1, Complex.one_re]
  · have h2 := hcost normSq isCost_normSq k
    exact mul_left_cancel₀ (hp k).ne' (h2.trans (mul_one _).symm)
  · simp only [hproj]
    exact sum_ne_zero e (fun k => vecMulVec (ψ k) (star (ψ k))) fun k h => by simp [h]
  · simp only [hcost F hF]
    exact sum_ne_zero e (fun k => F (ψ k)) fun k h => by rw [h, hF.map_zero]

/-- **The roof in the usual words.** For a density matrix `ρ` the roof is the infimum of the average cost `∑ k, p k * F (u k)` over all
mixtures `ρ = ∑ k, p k • |u k⟩⟨u k|` of pure states. -/
theorem roof_eq_sInf_mixtures {F : (ι → ℂ) → ℝ} (hF : IsCost F) {ρ : Matrix ι ι ℂ} (h1 : ρ.trace = 1) :
    roof F ρ = sInf {c | ∃ (n : ℕ) (p : Fin n → ℝ) (u : Fin n → ι → ℂ), IsMixture p u ρ ∧ ∑ k, p k * F (u k) = c} := by
  unfold roof
  congr 1
  ext c
  constructor
  · rintro ⟨n, ψ, rfl, rfl⟩
    obtain ⟨m, p, u, -, -, h2, -, h3⟩ := exists_isMixture h1
    exact ⟨m, p, u, h2, h3 F hF⟩
  · rintro ⟨n, p, u, h, rfl⟩
    refine ⟨n, _, h.cov_eq, Finset.sum_congr rfl fun k _ => ?_⟩
    rw [hF, norm_sqrt_sq (h.pos k).le]

/-- **Two costs at once, for mixtures** (BOOK, Section 2; node `bk-twocosts`). Let `f` and `g` be continuous costs. Every density matrix
`ρ` of rank `r` is a mixture of at most `r²` pure states on which `f` has one value `a` and `g` has one value `b`. -/
theorem exists_mixture_two_costs {f g : (ι → ℂ) → ℝ} (hf : IsCost f) (hfc : Continuous f) (hg : IsCost g)
    (hgc : Continuous g) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    ∃ (a b : ℝ) (n : ℕ) (p : Fin n → ℝ) (u : Fin n → ι → ℂ), n ≤ ρ.rank ^ 2 ∧ IsMixture p u ρ ∧
      ∀ k, f (u k) = a ∧ g (u k) = b := by
  obtain ⟨a, b, ψ, hψ, h⟩ := exists_cov_eq_two_costs hf hfc hg hgc hρ
  obtain ⟨n, p, u, e, hn, hm, hu, -⟩ := exists_isMixture (ψ := ψ) (by rw [hψ, h1])
  rw [hψ] at hm
  refine ⟨a, b, n, p, u, by simpa using hn, hm, fun k => ?_⟩
  have h2 := h (e k)
  rw [(hu k).2, hf, hg, isCost_normSq, hm.normSq_eq_one, norm_sqrt_sq (hm.pos k).le, mul_one] at h2
  have hp := (hm.pos k).ne'
  exact ⟨mul_left_cancel₀ hp (h2.1.trans (mul_comm _ _)), mul_left_cancel₀ hp (h2.2.trans (mul_comm _ _))⟩

end ConvexRoofs
