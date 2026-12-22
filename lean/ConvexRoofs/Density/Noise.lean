import ConvexRoofs.Density.Convex
import ConvexRoofs.Density.Mixed

/-!
# Refreshing sites at random

`noisy q ρ k` replaces the state of site `k` by `ρ` with probability `q`. Applied to every site it costs at most `δ q` for each of them.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

section noisy

variable {ι S : Type*} [Fintype S] [DecidableEq S] [Fintype ι] [DecidableEq ι]

omit [DecidableEq S] in
/-- Linear maps that agree on all products `⊗_s X_s` are equal. -/
lemma linearMap_eq_of_tprod {W : Type*} [AddCommMonoid W] [Module ℂ W] {f g : Matrix (S → ι) (S → ι) ℂ →ₗ[ℂ] W}
    (h : ∀ X : S → Matrix ι ι ℂ, f (tprod X) = g (tprod X)) : f = g := by
  classical
  refine Matrix.ext_linearMap ℂ fun x y => LinearMap.ext_ring ?_
  have h1 : (Matrix.single x y (1 : ℂ) : Matrix (S → ι) (S → ι) ℂ) = tprod fun s => Matrix.single (x s) (y s) 1 := by
    ext z w
    simp only [tprod, Matrix.single_apply, Finset.prod_ite_zero, Finset.prod_const_one, funext_iff, Finset.mem_univ, true_imp_iff,
      forall_and]
  simpa [h1] using h fun s => Matrix.single (x s) (y s) 1

/-- `refresh k ρ` as a linear map. -/
def refreshₗ (ρ : Matrix ι ι ℂ) (k : S) : Matrix (S → ι) (S → ι) ℂ →ₗ[ℂ] Matrix (S → ι) (S → ι) ℂ where
  toFun := refresh k ρ
  map_add' θ τ := by
    ext x y; simp only [refresh, Matrix.add_apply, Finset.sum_add_distrib, mul_add]
  map_smul' c θ := by
    ext x y; simp only [refresh, Matrix.smul_apply, smul_eq_mul, ← Finset.mul_sum, RingHom.id_apply]; ring

/-- With probability `q` replace the state of site `k` by `ρ`. -/
noncomputable def noisy (q : ℝ) (ρ : Matrix ι ι ℂ) (k : S) : Matrix (S → ι) (S → ι) ℂ →ₗ[ℂ] Matrix (S → ι) (S → ι) ℂ :=
  ((1 - q : ℝ) : ℂ) • LinearMap.id + (q : ℂ) • refreshₗ ρ k

omit [Fintype S] [DecidableEq ι] in
lemma noisy_apply (q : ℝ) (ρ : Matrix ι ι ℂ) (k : S) (θ : Matrix (S → ι) (S → ι) ℂ) :
    noisy q ρ k θ = ((1 - q : ℝ) : ℂ) • θ + (q : ℂ) • refresh k ρ θ := rfl

/-- The same for the sites of a list, one after the other. -/
noncomputable def noisyAll (q : ℝ) (ρ : Matrix ι ι ℂ) (l : List S) : Matrix (S → ι) (S → ι) ℂ →ₗ[ℂ] Matrix (S → ι) (S → ι) ℂ :=
  l.foldr (fun k f => noisy q ρ k ∘ₗ f) LinearMap.id

omit [DecidableEq ι] in
lemma refresh_tprod (k : S) (ρ : Matrix ι ι ℂ) (X : S → Matrix ι ι ℂ) :
    refresh k ρ (tprod X) = tprod (Function.update X k ((X k).trace • ρ)) := by
  ext x y
  have h : ∀ b, tprod X (Function.update x k b) (Function.update y k b) =
      X k b b * ∏ s ∈ Finset.univ.erase k, X s (x s) (y s) := fun b => by
    rw [tprod, ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k), Function.update_self, Function.update_self]
    congr 1
    exact Finset.prod_congr rfl fun s hs => by
      rw [Function.update_of_ne (Finset.ne_of_mem_erase hs), Function.update_of_ne (Finset.ne_of_mem_erase hs)]
  simp only [refresh, h, ← Finset.sum_mul]
  rw [tprod_update_apply, Matrix.smul_apply, smul_eq_mul, Matrix.trace]
  simp only [Matrix.diag]
  ring

omit [DecidableEq ι] in
lemma noisy_tprod (q : ℝ) (ρ : Matrix ι ι ℂ) (k : S) (X : S → Matrix ι ι ℂ) :
    noisy q ρ k (tprod X) = tprod (Function.update X k (((1 - q : ℝ) : ℂ) • X k + (q : ℂ) • ((X k).trace • ρ))) := by
  simp only [noisy_apply, refresh_tprod, tprod_update_add, tprod_update_smul, Function.update_eq_self]

omit [DecidableEq ι] in
lemma noisyAll_tprod (q : ℝ) (ρ : Matrix ι ι ℂ) (X : S → Matrix ι ι ℂ) (l : List S) (hl : l.Nodup) :
    noisyAll q ρ l (tprod X) =
      tprod fun s => if s ∈ l then ((1 - q : ℝ) : ℂ) • X s + (q : ℂ) • ((X s).trace • ρ) else X s := by
  induction l with
  | nil => simp [noisyAll]
  | cons k l ih =>
    have hk := (List.nodup_cons.1 hl).1
    change noisy q ρ k (noisyAll q ρ l (tprod X)) = _
    rw [ih (List.nodup_cons.1 hl).2, noisy_tprod]
    congr 1
    ext1 s
    by_cases hs : s = k
    · subst hs; simp [hk]
    · simp [hs]

omit [DecidableEq ι] in
private lemma refresh_posSemidef (k : S) {ρ : Matrix ι ι ℂ} {θ : Matrix (S → ι) (S → ι) ℂ} (hρ : ρ.PosSemidef) (hθ : θ.PosSemidef) :
    (refresh k ρ θ).PosSemidef := by
  obtain ⟨φ, rfl⟩ := exists_cov_eq hρ
  obtain ⟨ψ, rfl⟩ := exists_cov_eq hθ
  have : refresh k (cov φ) (cov ψ) =
      cov fun (p : ι × ι × (S → ι)) (x : S → ι) => φ p.1 (x k) * ψ p.2.2 (Function.update x k p.2.1) := by
    ext x y
    simp only [refresh, cov_apply, Fintype.sum_prod_type, Finset.sum_mul_sum, star_mul']
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun c _ => by ring
  rw [this]
  exact cov_posSemidef _

omit [DecidableEq ι] in
private lemma trace_refresh (k : S) (ρ : Matrix ι ι ℂ) (θ : Matrix (S → ι) (S → ι) ℂ) : (refresh k ρ θ).trace = ρ.trace * θ.trace := by
  let e : (S → ι) × ι ≃ (S → ι) × ι := ⟨fun p => (Function.update p.1 k p.2, p.1 k), fun p => (Function.update p.1 k p.2, p.1 k),
    fun p => by simp, fun p => by simp⟩
  simp only [Matrix.trace, Matrix.diag, refresh, Finset.mul_sum, Finset.sum_mul]
  rw [← Fintype.sum_prod_type', ← Fintype.sum_prod_type']
  exact Fintype.sum_equiv e _ (fun p : (S → ι) × ι => ρ p.2 p.2 * θ p.1 p.1) fun p => rfl

/-- Refreshing sites at random, one after the other, costs at most `δ q` for each site and unit of trace. -/
lemma PartCost.h_noisyAll_le {S : Type} [Fintype S] [DecidableEq S] {F : AdditiveCost ι} (G : PartCost F) {ρ : Matrix ι ι ℂ}
    (hρ : ρ ∈ states ι) {q : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) {θ : Matrix (S → ι) (S → ι) ℂ} (hθ : θ.PosSemidef) (l : List S) :
    (noisyAll q ρ l θ).PosSemidef ∧ (noisyAll q ρ l θ).trace = θ.trace ∧
      G.h (noisyAll q ρ l θ) ≤ G.h θ + l.length * (G.δ q * θ.trace.re) := by
  induction l with
  | nil => exact ⟨hθ, rfl, by simp [noisyAll]⟩
  | cons k l ih =>
    obtain ⟨h1, h2, h3⟩ := ih
    change (noisy q ρ k (noisyAll q ρ l θ)).PosSemidef ∧ (noisy q ρ k (noisyAll q ρ l θ)).trace = θ.trace ∧
      G.h (noisy q ρ k (noisyAll q ρ l θ)) ≤ _
    rw [noisy_apply]
    refine ⟨(h1.smul (by exact_mod_cast sub_nonneg.2 hq1)).add ((refresh_posSemidef k hρ.1 h1).smul (by exact_mod_cast hq.le)),
      ?_, ?_⟩
    · rw [Matrix.trace_add, Matrix.trace_smul, Matrix.trace_smul, trace_refresh, hρ.2, h2, smul_eq_mul, smul_eq_mul]
      push_cast; ring
    · have h4 := G.refresh k hρ h1 hq hq1
      rw [h2] at h4
      refine h4.trans ?_
      rw [List.length_cons]
      push_cast
      linarith

end noisy

end ConvexRoofs
