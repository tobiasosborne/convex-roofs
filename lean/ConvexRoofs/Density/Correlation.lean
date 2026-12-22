import ConvexRoofs.Density.Universal

/-!
# Correlations never lower the least cost at given density

The least cost per block at a state `ω` of the sites `T` is at least the one at the product `⊗_t ω_t` of its reduced matrices, and
at a product `⊗_t ρ_t` it is at most the sum of the least costs of the factors. So it is additive on `ρ ⊗ ... ⊗ ρ`.

The idea: take many copies of a vector of blocks with block density `ω` and regroup the sites, so that the sites of a new block come from
different copies. The cost does not change, and the reduced matrix of a new block is a product. Node ln-density.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

section vectors

variable {ι C Y : Type*} [Fintype ι]

/-- The tensor product `⊗_c χ_c` of a finite family of vectors of the sites `Y`, as a vector of the sites `C × Y`. -/
def prodVec [Fintype C] (χ : C → (Y → ι) → ℂ) : (C × Y → ι) → ℂ := fun x => ∏ c, χ c fun y => x (c, y)

variable [Fintype C] [DecidableEq C] [Fintype Y] [DecidableEq Y]

lemma normSq_prodVec (χ : C → (Y → ι) → ℂ) : normSq (prodVec χ) = ∏ c, normSq (χ c) := by
  simp only [normSq, Finset.prod_univ_sum, Fintype.piFinset_univ, prodVec, norm_prod, Finset.prod_pow]
  exact Fintype.sum_equiv (Equiv.curry C Y ι) _ _ fun _ => rfl

/-- The reduced matrix of site `y` in the factor `c` of a product of unit vectors is the one of `χ_c`. -/
lemma site_prodVec [DecidableEq ι] (χ : C → (Y → ι) → ℂ) (h : ∀ c, normSq (χ c) = 1) (c : C) (y : Y) :
    site (c, y) (proj (prodVec χ)) = site y (proj (χ c)) := by
  have h1 : proj (prodVec χ) = ungroupMat (tprod fun c => proj (χ c)) := by
    ext x x'
    simp only [proj_apply, prodVec, ungroupMat, tprod, star_prod, Finset.prod_mul_distrib]
  rw [h1, site_ungroupMat, site_tprod c _ fun c' _ => by rw [trace_proj, h, Complex.ofReal_one]]

end vectors

/-- The cost of a product of unit vectors is the sum of the costs. -/
lemma AdditiveCost.cost_prodVec {ι : Type*} [Fintype ι] (F : AdditiveCost ι) {Y : Type} [Fintype Y] [DecidableEq Y] (C : Type) [Fintype C]
    (χ : C → (Y → ι) → ℂ) (h : ∀ c, normSq (χ c) = 1) : F.cost (prodVec χ) = ∑ c, F.cost (χ c) := by
  classical
  refine Fintype.induction_empty_option (P := fun C _ => ∀ χ : C → (Y → ι) → ℂ, (∀ c, normSq (χ c) = 1) →
    F.cost (prodVec χ) = ∑ c, F.cost (χ c)) ?_ ?_ ?_ C χ h
  · intro C D _ e ih χ h
    let _ := Fintype.ofEquiv D e.symm
    have h1 : prodVec χ = ConvexRoofs.relabel (e.prodCongr (Equiv.refl Y)) (prodVec fun c => χ (e c)) := by
      ext x
      exact (Equiv.prod_comp e fun d => χ d fun y => x (d, y)).symm
    rw [h1, F.relabel, ← Equiv.sum_comp e]
    convert ih (fun c => χ (e c)) fun c => h _
  · intro χ _
    rw [cost_of_isEmpty]; simp
  · intro C _ ih χ h
    have h1 : prodVec χ = ConvexRoofs.relabel (optionProdEquiv (α := C) (β := Y)).symm
        (ConvexRoofs.tens (χ none) (prodVec fun c => χ (some c))) := by
      ext x
      simp only [prodVec, Fintype.prod_option]
      rfl
    rw [h1, F.relabel, F.tens, normSq_prodVec, h, ih _ fun c => h _, Fintype.sum_option]
    simp [h]

/-- **The reduced matrix on sites that lie in different factors.** Take one vector `χ` in every copy `c` of a finite set `C`. Choose for
every `t` a copy `c t` and a site `a t` of it, with different copies for different `t`. The partial trace of `⊗_c |χ⟩⟨χ|` over all other
sites is the product over `t` of the reduced matrices of `χ` at the sites `a t`. Here `u x` is the configuration `x` with the value of the
site `a t` in the copy `c t` replaced by `j t`, for every `t`. -/
lemma sum_prod_of_injective {ι C Y T : Type*} [Fintype ι] [DecidableEq ι] [Fintype C] [DecidableEq C] [Fintype Y] [DecidableEq Y]
    [Fintype T] {χ : (Y → ι) → ℂ} (hχ : normSq χ = 1) {c : T → C} (hc : Function.Injective c) (a : T → Y) (i j : T → ι)
    (u : (C → Y → ι) → C → Y → ι) (hu : ∀ x t, u x (c t) = Function.update (x (c t)) (a t) (j t))
    (hu' : ∀ x d, (∀ t, c t ≠ d) → u x d = x d) :
    (∑ x : C → Y → ι, if ∀ t, x (c t) (a t) = i t then (∏ d, χ (x d)) * star (∏ d, χ (u x d)) else 0) =
      ∏ t, site (a t) (proj χ) (i t) (j t) := by
  classical
  set g : C → (Y → ι) → ℂ := Function.extend c
    (fun t y => if y (a t) = i t then proj χ y (Function.update y (a t) (j t)) else 0) (fun _ y => proj χ y y) with hg
  have hg1 : ∀ t, g (c t) = fun y => if y (a t) = i t then proj χ y (Function.update y (a t) (j t)) else 0 := fun t => hc.extend_apply _ _ t
  have hg2 : ∀ d, (∀ t, c t ≠ d) → g d = fun y => proj χ y y := fun d hd =>
    Function.extend_apply' _ _ _ fun ⟨t, ht⟩ => hd t ht
  have h1 : ∀ x : C → Y → ι, (if ∀ t, x (c t) (a t) = i t then (∏ d, χ (x d)) * star (∏ d, χ (u x d)) else 0) = ∏ d, g d (x d) := by
    intro x
    split_ifs with hx
    · rw [star_prod, ← Finset.prod_mul_distrib]
      refine Finset.prod_congr rfl fun d _ => ?_
      by_cases hd : ∃ t, c t = d
      · obtain ⟨t, rfl⟩ := hd
        rw [hg1, hu]
        simp only [hx t, ite_true]
        rfl
      · push Not at hd
        rw [hg2 d hd, hu' x d hd]
        rfl
    · push Not at hx
      obtain ⟨t, ht⟩ := hx
      refine (Finset.prod_eq_zero (Finset.mem_univ (c t)) ?_).symm
      rw [hg1]
      simp only [ht, ite_false]
  rw [Finset.sum_congr rfl fun x _ => h1 x, ← Fintype.piFinset_univ, ← Finset.prod_univ_sum]
  symm
  refine Fintype.prod_of_injective c hc _ _ ?_ ?_
  · intro d hd
    rw [hg2 d fun t ht => hd ⟨t, ht⟩]
    have := trace_proj χ
    rwa [hχ, Complex.ofReal_one] at this
  · intro t
    rw [hg1]
    rfl

/-! ### Regrouping -/

section regroup

variable {K T : Type*} [DecidableEq T]

/-- The rule of the regrouping. The copies are labelled by `κ : T → Bool × K` and a new block by a copy `κ` and an old block `k`. For a fixed
site `t`, the site `t` of the new block `(κ, k)` is the site `t` of the old block `(κ t).2` in the copy that is `κ` with the entry at `t`
replaced by `(¬ (κ t).1, k)`. The map is its own inverse, and for different `t` the copies are different. -/
def regroupAt (t : T) (p : (T → Bool × K) × K) : (T → Bool × K) × K :=
  (Function.update p.1 t (!(p.1 t).1, p.2), (p.1 t).2)

lemma regroupAt_invol (t : T) (p : (T → Bool × K) × K) : regroupAt t (regroupAt t p) = p := by
  simp [regroupAt]

lemma regroupAt_injective (p : (T → Bool × K) × K) : Function.Injective fun t => (regroupAt t p).1 := by
  intro t t' h
  by_contra hne
  have h1 := congrArg Prod.fst (congrFun h t)
  simp [regroupAt, Function.update_of_ne hne] at h1

/-- The new site `(b, t)` and the old site it comes from: copy, old block, `t`. -/
def regroupEquiv (K T : Type*) [DecidableEq T] : (T → Bool × K) × (K × T) ≃ ((T → Bool × K) × K) × T where
  toFun p := (regroupAt p.2.2 (p.1, p.2.1), p.2.2)
  invFun q := ((regroupAt q.2 q.1).1, (regroupAt q.2 q.1).2, q.2)
  left_inv p := by simp [regroupAt_invol]
  right_inv q := by simp [regroupAt_invol]

variable {ι : Type*} [Fintype ι] [Fintype K] [DecidableEq K] [Fintype T]

/-- The regrouped copies of a vector `χ` of the blocks `K` of the sites `T`, as a vector of the new blocks. -/
def regroup (χ : (K × T → ι) → ℂ) : ((T → Bool × K) × K → T → ι) → ℂ :=
  fun y => ∏ d : T → Bool × K, χ fun p => y (regroupAt p.2 (d, p.1)) p.2

omit [Fintype ι] [DecidableEq K] in
lemma ungroup_regroup (χ : (K × T → ι) → ℂ) :
    ungroup (regroup χ) = relabel (regroupEquiv K T) (prodVec fun _ : T → Bool × K => χ) := rfl

lemma normSq_regroup {χ : (K × T → ι) → ℂ} (hχ : normSq χ = 1) : normSq (regroup χ) = 1 := by
  rw [← normSq_ungroup, ungroup_regroup, normSq_relabel, normSq_prodVec]
  simp [hχ]

/-- The reduced matrix of a new block is the product of reduced matrices of sites of `χ`. -/
lemma site_regroup [DecidableEq ι] {χ : (K × T → ι) → ℂ} (hχ : normSq χ = 1) (b : (T → Bool × K) × K) :
    site b (proj (regroup χ)) = tprod fun t => site ((b.1 t).2, t) (proj χ) := by
  ext i j
  let E : ((T → Bool × K) × K → T → ι) ≃ ((T → Bool × K) → K × T → ι) :=
    { toFun := fun y d p => y (regroupAt p.2 (d, p.1)) p.2
      invFun := fun x b t => x (regroupAt t b).1 ((regroupAt t b).2, t)
      left_inv := fun y => by ext b t; simp [regroupAt_invol]
      right_inv := fun x => by ext d p; simp [regroupAt_invol] }
  have hE : ∀ y t, E y (regroupAt t b).1 ((regroupAt t b).2, t) = y b t := fun y t => by
    simp [E, regroupAt_invol]
  have key := sum_prod_of_injective hχ (regroupAt_injective b) (fun t => ((b.1 t).2, t)) i j
    (fun x => E (Function.update (E.symm x) b j)) (fun x t => ?_) fun x d hd => ?_
  · rw [tprod, ← key]
    refine Fintype.sum_equiv E _ _ fun y => ?_
    have h1 : (∀ t, E y (regroupAt t b).1 ((b.1 t).2, t) = i t) ↔ y b = i := by
      rw [funext_iff]
      exact forall_congr' fun t => by rw [← hE y t]; rfl
    simp only [h1, Equiv.symm_apply_apply]
    rfl
  · ext p
    obtain ⟨k, s⟩ := p
    have h2 : E (E.symm x) = x := E.apply_symm_apply x
    by_cases h : ((k, s) : K × T) = ((b.1 t).2, t)
    · obtain ⟨rfl, rfl⟩ := Prod.mk.inj h
      rw [Function.update_self]
      have := hE (Function.update (E.symm x) b j) s
      rw [Function.update_self] at this
      exact this
    · rw [Function.update_of_ne h]
      have hne : regroupAt s ((regroupAt t b).1, k) ≠ b := by
        intro hb
        have h3 : regroupAt s b = ((regroupAt t b).1, k) := by rw [← hb, regroupAt_invol, hb]
        have h4 : s = t := regroupAt_injective b (show (regroupAt s b).1 = (regroupAt t b).1 by rw [h3])
        subst h4
        exact h (by rw [← show (regroupAt s b).2 = k by rw [h3]]; rfl)
      calc Function.update (E.symm x) b j (regroupAt s ((regroupAt t b).1, k)) s
          = E.symm x (regroupAt s ((regroupAt t b).1, k)) s := by rw [Function.update_of_ne hne]
        _ = E (E.symm x) (regroupAt t b).1 (k, s) := rfl
        _ = _ := by rw [h2]
  · ext p
    obtain ⟨k, s⟩ := p
    have hne : regroupAt s (d, k) ≠ b := by
      intro hb
      exact hd s (by rw [← hb, regroupAt_invol])
    calc Function.update (E.symm x) b j (regroupAt s (d, k)) s
        = E.symm x (regroupAt s (d, k)) s := by rw [Function.update_of_ne hne]
      _ = E (E.symm x) d (k, s) := rfl
      _ = _ := by rw [E.apply_symm_apply]

/-- The density of the new blocks is the product over `t` of the averages over the old blocks. -/
lemma density_regroup [DecidableEq ι] [Nonempty K] {χ : (K × T → ι) → ℂ} (hχ : normSq χ = 1) :
    density (proj (regroup χ)) = tprod fun t => (Fintype.card K : ℂ)⁻¹ • ∑ k, site (k, t) (proj χ) := by
  have hc : (Fintype.card K : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  ext i j
  have h1 : ∑ κ : T → Bool × K, ∏ t, site ((κ t).2, t) (proj χ) (i t) (j t) =
      ∏ t, (2 * ∑ k, site (k, t) (proj χ) (i t) (j t)) := by
    rw [← Fintype.piFinset_univ, ← Finset.prod_univ_sum (fun _ => Finset.univ) fun t (p : Bool × K) => site (p.2, t) (proj χ) (i t) (j t)]
    refine Finset.prod_congr rfl fun t _ => ?_
    rw [Fintype.sum_prod_type]
    simp [two_mul]
  simp only [density, site_regroup hχ, Matrix.smul_apply, Matrix.sum_apply, Fintype.sum_prod_type, tprod, smul_eq_mul]
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum, h1, Finset.prod_mul_distrib, Finset.prod_const,
    Fintype.card_prod, Fintype.card_fun, Fintype.card_bool]
  push_cast
  rw [mul_pow, inv_pow]
  field_simp

end regroup

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (F : AdditiveCost ι)

/-- **Correlations never help.** For a state `ω` of the sites `T` with reduced matrices `ω_t`, the least cost per block at the product
`⊗_t ω_t` is at most the least cost per block at `ω`. Node ln-density. -/
theorem eStar_tprod_le {T : Type} [Fintype T] [DecidableEq T] {ω : Matrix (T → ι) (T → ι) ℂ} (hω : ω ∈ states (T → ι)) :
    (F.block T).eStar (tprod fun t => site t ω) ≤ (F.block T).eStar ω := by
  refine le_of_forall_gt fun e he => ?_
  obtain ⟨n, c, hn, ⟨K, _, _, χ, hχ, hA, hK, hc⟩, hlt⟩ := exists_attainable_lt hω he
  refine lt_of_le_of_lt ?_ hlt
  dsimp only at hA hK hc
  have : Nonempty K := Fintype.card_pos_iff.1 (hK ▸ hn)
  have hKc : (Fintype.card K : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  have hχ' : normSq (ungroup χ) = 1 := by rw [normSq_ungroup, hχ]
  have hω' : ω = (Fintype.card K : ℂ)⁻¹ • ∑ k, site k (proj χ) := by
    rw [hA, hK, smul_smul, inv_mul_cancel₀ (by rwa [← hK]), one_smul]
  have hd : density (proj (regroup (ungroup χ))) = tprod fun t => site t ω := by
    rw [density_regroup hχ']
    congr 1
    funext t
    rw [hω', site_smul, site_sum]
    simp only [proj_ungroup, site_ungroupMat]
  have hcost : (F.block T).cost (regroup (ungroup χ)) = Fintype.card (T → Bool × K) * c := by
    change F.cost (ungroup (regroup (ungroup χ))) = _
    rw [ungroup_regroup, F.relabel, F.cost_prodVec _ _ fun _ => hχ', Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← hc]
    rfl
  have h := mem_attainable (F := F.block T) (normSq_regroup hχ')
  have hB : (Fintype.card ((T → Bool × K) × K) : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  rw [show ∑ b, site b (proj (regroup (ungroup χ))) = (Fintype.card ((T → Bool × K) × K) : ℂ) • tprod fun t => site t ω by
    rw [← hd, density, smul_smul, mul_inv_cancel₀ hB, one_smul], hcost] at h
  refine (eStar_le_of_attainable Fintype.card_pos h).trans_eq ?_
  have hC : (Fintype.card (T → Bool × K) : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  rw [Fintype.card_prod, Nat.cast_mul, mul_div_mul_left _ _ hC, hK]

/-- **The least cost is subadditive on products.** For states `ρ_t` of one site, the least cost per block at `⊗_t ρ_t` is at most the sum of the
least costs per site at the `ρ_t`. Node ln-density. -/
theorem eStar_tprod_le_sum {T : Type} [Fintype T] [DecidableEq T] {ρ : T → Matrix ι ι ℂ} (hρ : ∀ t, ρ t ∈ states ι) :
    (F.block T).eStar (tprod ρ) ≤ ∑ t, F.eStar (ρ t) := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  set δ : ℝ := ε / (Fintype.card T + 1) with hδ
  have hδ0 : 0 < δ := by positivity
  choose n c hn h hlt using fun t => exists_attainable_lt (F := F) (hρ t) (lt_add_of_pos_right (F.eStar (ρ t)) hδ0)
  -- a common number of sites
  set N : ℕ := ∏ t, n t with hN
  have hN0 : 0 < N := Finset.prod_pos fun t _ => hn t
  have hNc : (N : ℂ) ≠ 0 := by exact_mod_cast hN0.ne'
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN0
  have hex : ∀ t, ∃ χ : (Fin N → ι) → ℂ, normSq χ = 1 ∧ density (proj χ) = ρ t ∧ F.cost χ / N = c t / n t := by
    intro t
    obtain ⟨m, hm⟩ : n t ∣ N := Finset.dvd_prod_of_mem n (Finset.mem_univ t)
    have hm0 : 0 < m := Nat.pos_of_ne_zero fun h0 => by simp [h0] at hm; omega
    have h1 := nsmul_mem (h t) m
    have h2 : ((N : ℂ) • ρ t, N, m * c t) ∈ F.attainable := by
      convert h1
      · simp [smul_smul, ← Nat.cast_smul_eq_nsmul ℂ, hm, mul_comm]
      · simp [hm, mul_comm]
      · simp
    obtain ⟨S, _, _, χ, hχ, hA, hS, hc⟩ := h2
    dsimp only at hA hS hc
    let e : S ≃ Fin N := Fintype.equivFinOfCardEq hS
    refine ⟨ConvexRoofs.relabel e χ, by rw [normSq_relabel, hχ], ?_, ?_⟩
    · rw [density, ← Equiv.sum_comp e, Fintype.card_fin]
      simp only [site_relabel]
      rw [hA, smul_smul, inv_mul_cancel₀ hNc, one_smul]
    · have : (n t : ℝ) ≠ 0 := by exact_mod_cast (hn t).ne'
      have : (m : ℝ) ≠ 0 := by exact_mod_cast hm0.ne'
      rw [F.relabel, hc, hm]
      push_cast
      field_simp
  choose χ hχ hd hcost using hex
  -- one factor for every `t`; the block `k` consists of the sites `k` of all factors
  set Φ : (Fin N → T → ι) → ℂ := fun y => prodVec χ fun p => y p.2 p.1 with hΦ
  have hΦu : ungroup Φ = ConvexRoofs.relabel (Equiv.prodComm T (Fin N)) (prodVec χ) := rfl
  have hΦ1 : normSq Φ = 1 := by
    rw [← normSq_ungroup, hΦu, normSq_relabel, normSq_prodVec]
    simp [hχ]
  have hsite : ∀ t, site t (density (proj Φ)) = ρ t := by
    intro t
    rw [← hd t, density, site_smul, site_sum, density]
    congr 1
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← site_ungroupMat, ← proj_ungroup, hΦu, ← site_prodVec χ hχ t k]
    exact site_relabel (Equiv.prodComm T (Fin N)) (t, k) _
  have hcΦ : (F.block T).cost Φ = ∑ t, F.cost (χ t) := by
    change F.cost (ungroup Φ) = _
    rw [hΦu, F.relabel, F.cost_prodVec _ _ hχ]
  have : Nonempty (Fin N) := ⟨⟨0, hN0⟩⟩
  have h1 := F.eStar_tprod_le (density_mem_states (proj_mem_states hΦ1))
  simp only [hsite] at h1
  refine h1.trans ?_
  have h2 := mem_attainable (F := F.block T) hΦ1
  rw [Fintype.card_fin, show ∑ k, site k (proj Φ) = (N : ℂ) • density (proj Φ) by
    rw [density, Fintype.card_fin, smul_smul, mul_inv_cancel₀ hNc, one_smul], hcΦ] at h2
  refine (eStar_le_of_attainable hN0 h2).trans ?_
  rw [Finset.sum_div]
  calc ∑ t, F.cost (χ t) / N ≤ ∑ t, (F.eStar (ρ t) + δ) := Finset.sum_le_sum fun t _ => by rw [hcost]; exact (hlt t).le
    _ = ∑ t, F.eStar (ρ t) + Fintype.card T * δ := by simp [Finset.sum_add_distrib]
    _ ≤ _ := by
      gcongr
      rw [hδ, mul_div_assoc', div_le_iff₀ (by positivity)]
      nlinarith

/-- **The least cost is additive on equal copies.** For a state `ρ` of one site, the least cost per block at `ρ ⊗ ... ⊗ ρ`, one factor for every
site of the nonempty finite set `T`, is `|T|` times the least cost per site at `ρ`. Node ln-density. -/
theorem eStar_tpow {T : Type} [Fintype T] [DecidableEq T] [Nonempty T] {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) :
    (F.block T).eStar (tpow T ρ) = Fintype.card T * F.eStar ρ := by
  refine le_antisymm ?_ ?_
  · refine (F.eStar_tprod_le_sum (T := T) fun _ => hρ).trans_eq ?_
    simp
  · have h := F.card_mul_eStar_density_le (tpow_mem_states (S := T) hρ)
    rwa [density_tpow hρ.2] at h

end AdditiveCost

end ConvexRoofs
