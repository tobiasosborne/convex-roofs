import ConvexRoofs.Density.Formation

/-!
# Blocks of sites, and the universal property of the least cost at given density
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

section ungroup

variable {ι S T U : Type*}

/-- `S` blocks of `T` sites each, read as `S × T` sites. -/
def ungroup (χ : (S → T → ι) → ℂ) : (S × T → ι) → ℂ := fun x => χ fun s t => x (s, t)

/-- The same for matrices. -/
def ungroupMat (ω : Matrix (S → T → ι) (S → T → ι) ℂ) : Matrix (S × T → ι) (S × T → ι) ℂ :=
  fun x y => ω (fun s t => x (s, t)) fun s t => y (s, t)

lemma proj_ungroup (χ : (S → T → ι) → ℂ) : proj (ungroup χ) = ungroupMat (proj χ) := rfl

variable [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T] [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
lemma normSq_ungroup (χ : (S → T → ι) → ℂ) : normSq (ungroup χ) = normSq χ :=
  Fintype.sum_equiv (Equiv.curry S T ι) _ _ fun _ => rfl

/-- The reduced matrix of site `t` in block `s` is the reduced matrix of site `t` of the reduced matrix of the block. -/
lemma site_ungroupMat (s : S) (t : T) (ω : Matrix (S → T → ι) (S → T → ι) ℂ) :
    site (s, t) (ungroupMat ω) = site t (site s ω) := by
  ext i j
  have h1 : site t (site s ω) i j = ∑ z : S → T → ι,
      if z s t = i then ω z (Function.update z s (Function.update (z s) t j)) else 0 := by
    simp only [site]
    rw [← Finset.sum_filter, Finset.sum_comm]
    refine Finset.sum_congr rfl fun z _ => ?_
    simp [Finset.sum_ite_eq]
  rw [h1]
  refine Fintype.sum_equiv (Equiv.curry S T ι) _ _ fun x => ?_
  have h2 : (fun s' t' => Function.update x (s, t) j (s', t')) =
      Function.update (fun s' t' => x (s', t')) s (Function.update (fun t' => x (s, t')) t j) := by
    ext s' t'
    by_cases hs : s' = s
    · subst hs
      by_cases ht : t' = t
      · subst ht; simp
      · simp [ht]
    · simp [hs]
  simp only [ungroupMat, h2]
  rfl

end ungroup

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] (F : AdditiveCost ι)

/-- The same cost, with a block of `T` sites counted as one site. -/
def block (T : Type) [Fintype T] [DecidableEq T] : AdditiveCost (T → ι) where
  cost χ := F.cost (ungroup χ)
  isCost := fun z χ => F.isCost z (ungroup χ)
  tens := by
    intro S S' _ _ _ _ χ φ
    have h : ungroup (ConvexRoofs.tens χ φ) =
        ConvexRoofs.relabel (Equiv.sumProdDistrib S S' T).symm (ConvexRoofs.tens (ungroup χ) (ungroup φ)) := rfl
    rw [h, F.relabel, F.tens, normSq_ungroup, normSq_ungroup]
  relabel := by
    intro S S' _ _ e χ
    exact F.relabel (e.prodCongr (Equiv.refl T)) (ungroup χ)
  bound := by
    obtain ⟨C, hC0, hC⟩ := F.bound
    refine ⟨C * Fintype.card T, by positivity, ?_⟩
    intro S _ _ χ
    have := hC (ungroup χ)
    rw [normSq_ungroup, Fintype.card_prod] at this
    convert this using 2
    push_cast; ring

end AdditiveCost

end ConvexRoofs
