import ConvexRoofs.Density.Attain
import ConvexRoofs.Density.UnitSum

/-!
# The least cost per site at given density, and the block construction

`F.eStar ρ` is the infimum of `F.cost χ / n` over all `n ≥ 1` and all unit vectors `χ` of `n` sites whose average reduced matrix is `ρ`.
The block construction joins many copies of several vectors and a few single sites to one unit vector whose density is exactly a prescribed mixture.
-/

open Matrix Filter Topology
open scoped ComplexOrder

namespace ConvexRoofs

/-- The states on `X`: positive semidefinite matrices of trace one. -/
def states (X : Type*) [Fintype X] : Set (Matrix X X ℂ) := {ρ | ρ.PosSemidef ∧ ρ.trace = 1}

namespace AdditiveCost

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (F : AdditiveCost ι)

/-- The least cost per site at density `ρ`: the infimum of `F.cost χ / n` over all `n ≥ 1` and all unit vectors `χ` of `n` sites with density `ρ`.
For the entropy of entanglement this is `E_*(ρ)`. -/
noncomputable def eStar (ρ : Matrix ι ι ℂ) : ℝ :=
  sInf {e | ∃ (n : ℕ) (χ : (Fin n → ι) → ℂ), 0 < n ∧ normSq χ = 1 ∧ density (proj χ) = ρ ∧ F.cost χ / n = e}

/-- The set of costs per site in the definition of `eStar`, in terms of attainable triples. -/
lemma eStar_set_eq (ρ : Matrix ι ι ℂ) :
    {e | ∃ (n : ℕ) (χ : (Fin n → ι) → ℂ), 0 < n ∧ normSq χ = 1 ∧ density (proj χ) = ρ ∧ F.cost χ / n = e} =
      {e | ∃ (n : ℕ) (c : ℝ), 0 < n ∧ ((n : ℂ) • ρ, n, c) ∈ F.attainable ∧ c / n = e} := by
  ext e
  constructor
  · rintro ⟨n, χ, hn, hχ, hρ, he⟩
    refine ⟨n, F.cost χ, hn, ?_, he⟩
    have hn' : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
    have h := mem_attainable (F := F) hχ
    rwa [Fintype.card_fin, ← show (n : ℂ) • ρ = ∑ k, site k (proj χ) by
      rw [← hρ, density, Fintype.card_fin, smul_smul, mul_inv_cancel₀ hn', one_smul]] at h
  · rintro ⟨n, c, hn, ⟨S, _, _, χ, hχ, hA, hS, hc⟩, he⟩
    dsimp only at hA hS hc
    have hn' : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
    let e' : S ≃ Fin n := Fintype.equivFinOfCardEq hS
    refine ⟨n, ConvexRoofs.relabel e' χ, hn, by rw [normSq_relabel, hχ], ?_, by rw [F.relabel, hc, he]⟩
    rw [density, ← Equiv.sum_comp e', Fintype.card_fin]
    simp only [site_relabel]
    rw [hA, smul_smul, inv_mul_cancel₀ hn', one_smul]

/-- The bound of the cost, for attainable triples: `|c| ≤ C n`. -/
lemma exists_bound_attainable : ∃ C : ℝ, 0 ≤ C ∧ ∀ (A : Matrix ι ι ℂ) (n : ℕ) (c : ℝ), (A, n, c) ∈ F.attainable → |c| ≤ C * n := by
  obtain ⟨C, hC0, hC⟩ := F.bound
  refine ⟨C, hC0, ?_⟩
  rintro A n c ⟨S, _, _, χ, hχ, -, hn, hc⟩
  dsimp only at hn hc
  simpa [hχ, hn, hc] using hC χ

variable {F}

lemma eStar_le_of_attainable {ρ : Matrix ι ι ℂ} {n : ℕ} {c : ℝ} (hn : 0 < n)
    (h : ((n : ℂ) • ρ, n, c) ∈ F.attainable) : F.eStar ρ ≤ c / n := by
  rw [eStar, eStar_set_eq]
  refine csInf_le ?_ ⟨n, c, hn, h, rfl⟩
  obtain ⟨C, -, hC⟩ := F.exists_bound_attainable
  refine ⟨-C, ?_⟩
  rintro _ ⟨m, d, hm, hd, rfl⟩
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  rw [le_div_iff₀ hm']
  linarith [(abs_le.1 (hC _ _ _ hd)).1]

/-- A unit vector of one site is a vector of a one-element set of sites. -/
lemma single_attainable (v : ι → ℂ) (h : normSq v = 1) :
    (proj v, 1, F.cost (S := Unit) fun x => v (x ())) ∈ F.attainable := by
  refine ⟨Unit, inferInstance, inferInstance, _, ?_, ?_, by simp, rfl⟩
  · rw [← h, normSq, normSq]
    exact Fintype.sum_equiv (Equiv.funUnique Unit ι) _ _ fun x => rfl
  · ext i j
    simp only [Finset.univ_unique, Finset.sum_singleton, site, proj_apply]
    rw [Fintype.sum_equiv (Equiv.funUnique Unit ι) _ (fun a => if a = i then v a * star (v j) else 0) fun x => by
      simp [Equiv.funUnique]]
    simp

/-- A positive semidefinite matrix whose trace is an integer `k ≥ |ι|` is the sum of the reduced matrices of a product of `k` unit vectors. -/
lemma exists_product_attainable {A : Matrix ι ι ℂ} (hA : A.PosSemidef) {k : ℕ} (hk : Fintype.card ι ≤ k) (ht : A.trace = k) :
    ∃ c, (A, k, c) ∈ F.attainable := by
  obtain ⟨φ, hφ, rfl⟩ := exists_unit_cov_of_trace hA hk ht
  refine ⟨∑ j, F.cost (S := Unit) fun x => φ j (x ()), ?_⟩
  have h := sum_mem (S := F.attainable) (t := Finset.univ) fun j _ => single_attainable (F := F) (φ j) (hφ j)
  convert h
  · simp [Prod.fst_sum, cov, proj]
  · simp [Prod.snd_sum, Prod.fst_sum]
  · simp [Prod.snd_sum]

/-- Every state is the density of some unit vector (a product of `|ι|` single sites). -/
lemma exists_attainable {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) : ∃ (n : ℕ) (c : ℝ), 0 < n ∧ ((n : ℂ) • ρ, n, c) ∈ F.attainable := by
  have hι : Nonempty ι := by
    by_contra h
    rw [not_nonempty_iff] at h
    simpa [Matrix.trace] using hρ.2
  obtain ⟨c, hc⟩ := exists_product_attainable (F := F) (A := (Fintype.card ι : ℂ) • ρ) (k := Fintype.card ι)
    (hρ.1.smul (by positivity)) le_rfl (by rw [Matrix.trace_smul, hρ.2]; simp)
  exact ⟨_, c, Fintype.card_pos, hc⟩

/-- Vectors come arbitrarily close to the least cost. -/
lemma exists_attainable_lt {ρ : Matrix ι ι ℂ} (hρ : ρ ∈ states ι) {e : ℝ} (h : F.eStar ρ < e) :
    ∃ (n : ℕ) (c : ℝ), 0 < n ∧ ((n : ℂ) • ρ, n, c) ∈ F.attainable ∧ c / n < e := by
  rw [eStar, eStar_set_eq] at h
  obtain ⟨n, c, hn, hc⟩ := exists_attainable (F := F) hρ
  obtain ⟨_, ⟨m, d, hm, hd, rfl⟩, hlt⟩ := exists_lt_of_csInf_lt (by exact ⟨_, n, c, hn, hc, rfl⟩) h
  exact ⟨m, d, hm, hd, hlt⟩

/-- **The block construction.** Let `χ_i` be finitely many unit vectors, of `n_i` sites, with density `ρ_i` and cost `c_i`, and `p_i` probabilities.
Then the least cost per site at the mixed density `∑ p_i ρ_i` is at most the mean `∑ p_i c_i / n_i`.

For large `N` take `⌊p_i N / n_i⌋` copies of `χ_i`. What is missing to `N ∑ p_i ρ_i` is positive, with bounded trace. Add `|ι| ∑ p_i ρ_i` to it and write
the result as a sum of projectors on unit vectors, one more site for each. The density is then exact and the extra sites cost a bounded amount. -/
theorem eStar_mix_le {I : Type*} [Fintype I] (p : I → ℝ) (hp : ∀ i, 0 ≤ p i) (hp1 : ∑ i, p i = 1) (ρ : I → Matrix ι ι ℂ)
    (n : I → ℕ) (c : I → ℝ) (hn : ∀ i, 0 < n i) (h : ∀ i, (((n i : ℕ) : ℂ) • ρ i, n i, c i) ∈ F.attainable) :
    F.eStar (∑ i, (p i : ℂ) • ρ i) ≤ ∑ i, p i * (c i / n i) := by
  classical
  obtain ⟨C, hC0, hC⟩ := F.exists_bound_attainable
  set σ : Matrix ι ι ℂ := ∑ i, (p i : ℂ) • ρ i with hσ
  set r : ℕ := Fintype.card ι with hr
  have hn' : ∀ i, (0 : ℝ) < n i := fun i => by exact_mod_cast hn i
  have hnc : ∀ i, ((n i : ℕ) : ℂ) ≠ 0 := fun i => by exact_mod_cast (hn i).ne'
  -- the members of the family are states
  have hpos : ∀ i, (ρ i).PosSemidef := fun i => by
    have h1 := (posSemidef_of_attainable (h i)).smul (a := ((n i : ℕ) : ℂ)⁻¹) (by positivity)
    rwa [smul_smul, inv_mul_cancel₀ (hnc i), one_smul] at h1
  have htr : ∀ i, (ρ i).trace = 1 := fun i => by
    have h1 := trace_of_attainable (h i)
    rw [Matrix.trace_smul, smul_eq_mul] at h1
    exact mul_left_cancel₀ (hnc i) (by rw [h1, mul_one])
  have hσpos : σ.PosSemidef := posSemidef_sum _ fun i _ => (hpos i).smul (by exact_mod_cast hp i)
  have hσtr : σ.trace = 1 := by
    rw [hσ, Matrix.trace_sum]
    simp only [Matrix.trace_smul, htr, smul_eq_mul, mul_one]
    exact_mod_cast hp1
  have hι : Nonempty ι := by
    by_contra h
    rw [not_nonempty_iff] at h
    simp [Matrix.trace] at hσtr
  have hr0 : (0 : ℝ) < r := by exact_mod_cast Fintype.card_pos
  -- the bound for every number `N` of sites in the blocks
  have key : ∀ N : ℕ, F.eStar σ ≤
      (N * (∑ i, p i * (c i / n i)) + (∑ i, |c i| + C * (r + ∑ i, (n i : ℝ)))) / (N + r) := by
    intro N
    set k : I → ℕ := fun i => ⌊p i * N / n i⌋₊ with hk
    have hk1 : ∀ i, (k i : ℝ) * n i ≤ p i * N := fun i => by
      have := Nat.floor_le (a := p i * N / n i) (by have := hp i; positivity)
      rwa [le_div_iff₀ (hn' i)] at this
    have hk2 : ∀ i, p i * N ≤ (k i + 1) * n i := fun i => by
      have := (Nat.lt_floor_add_one (p i * N / n i)).le
      rwa [div_le_iff₀ (hn' i)] at this
    have hsum1 : ∑ i, k i * n i ≤ N := by
      have : (∑ i, (k i : ℝ) * n i) ≤ N := by
        calc (∑ i, (k i : ℝ) * n i) ≤ ∑ i, p i * N := Finset.sum_le_sum fun i _ => hk1 i
          _ = N := by rw [← Finset.sum_mul, hp1, one_mul]
      exact_mod_cast this
    have hsum2 : (N : ℝ) ≤ ∑ i, (k i : ℝ) * n i + ∑ i, (n i : ℝ) := by
      calc (N : ℝ) = ∑ i, p i * N := by rw [← Finset.sum_mul, hp1, one_mul]
        _ ≤ ∑ i, ((k i : ℝ) + 1) * n i := Finset.sum_le_sum fun i _ => hk2 i
        _ = _ := by rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun i _ => by ring
    -- the missing part `D` of the density
    set D : Matrix ι ι ℂ := (r : ℂ) • σ + ∑ i, ((p i * N - k i * n i : ℝ) : ℂ) • ρ i with hD
    have hDpos : D.PosSemidef :=
      (hσpos.smul (by positivity)).add (posSemidef_sum _ fun i _ => (hpos i).smul (by
        exact_mod_cast sub_nonneg.2 (hk1 i)))
    have hD' : D + ∑ i, ((k i : ℂ) * n i) • ρ i = ((N + r : ℕ) : ℂ) • σ := by
      rw [hD, add_assoc, ← Finset.sum_add_distrib, Nat.cast_add, add_smul, add_comm]
      congr 1
      rw [hσ, Finset.smul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← add_smul, smul_smul]
      congr 1
      push_cast
      ring
    set m : ℕ := r + (N - ∑ i, k i * n i) with hm
    have hmr : (m : ℝ) = r + (N - ∑ i, (k i : ℝ) * n i) := by
      rw [hm]; push_cast [Nat.cast_sub hsum1]; rfl
    have hDtr : D.trace = m := by
      have h1 := congrArg Matrix.trace hD'
      rw [Matrix.trace_add, Matrix.trace_sum, Matrix.trace_smul, hσtr] at h1
      simp only [Matrix.trace_smul, htr, smul_eq_mul, mul_one] at h1
      have h2 : ((m : ℕ) : ℂ) = r + (N - ∑ i, (k i : ℂ) * n i) := by exact_mod_cast congrArg (Complex.ofReal) hmr
      rw [h2, eq_sub_of_add_eq h1]
      push_cast
      ring
    obtain ⟨d, hd⟩ : ∃ d, (D, m, d) ∈ F.attainable := exists_product_attainable hDpos (Nat.le_add_right r _) hDtr
    have hall := add_mem hd (sum_mem (S := F.attainable) (t := Finset.univ) fun i _ => nsmul_mem (h i) (k i))
    have hNr : m + ∑ i, k i * n i = N + r := by omega
    have hall' : (((N + r : ℕ) : ℂ) • σ, N + r, d + ∑ i, k i * c i) ∈ F.attainable := by
      convert hall
      · rw [← hD']
        simp [Prod.fst_sum, smul_smul, ← Nat.cast_smul_eq_nsmul ℂ]
      · simp [Prod.snd_sum, Prod.fst_sum, ← hNr]
      · simp [Prod.snd_sum]
    refine (eStar_le_of_attainable (by have := Fintype.card_pos (α := ι); omega) hall').trans ?_
    push_cast
    refine div_le_div_of_nonneg_right ?_ (by positivity)
    have h1 : d ≤ C * (r + ∑ i, (n i : ℝ)) := by
      refine (le_abs_self d).trans ((hC _ _ _ hd).trans ?_)
      gcongr
      rw [hmr]; linarith
    have h2 : ∑ i, (k i : ℝ) * c i ≤ N * (∑ i, p i * (c i / n i)) + ∑ i, |c i| := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun i _ => ?_
      have h3 : (k i : ℝ) ≤ p i * N / n i := (le_div_iff₀ (hn' i)).2 (hk1 i)
      have h4 : p i * N / n i ≤ k i + 1 := (div_le_iff₀ (hn' i)).2 (hk2 i)
      have h5 : ((k i : ℝ) - p i * N / n i) * c i ≤ |c i| := by
        refine (le_abs_self _).trans ?_
        rw [abs_mul]
        refine mul_le_of_le_one_left (abs_nonneg _) (abs_le.2 ⟨by linarith, by linarith⟩)
      calc (k i : ℝ) * c i = ((k i : ℝ) - p i * N / n i) * c i + N * (p i * (c i / n i)) := by ring
        _ ≤ _ := by linarith
    linarith
  -- let `N` grow
  refine ge_of_tendsto (x := atTop) ?_ (Eventually.of_forall key)
  set X := ∑ i, p i * (c i / n i)
  set B := ∑ i, |c i| + C * (r + ∑ i, (n i : ℝ))
  have h1 : Tendsto (fun N : ℕ => (N : ℝ) + r) atTop atTop :=
    tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop
  have h2 : Tendsto (fun N : ℕ => X + (B - r * X) / ((N : ℝ) + r)) atTop (𝓝 (X + 0)) :=
    tendsto_const_nhds.add (h1.const_div_atTop _)
  rw [add_zero] at h2
  refine h2.congr fun N => ?_
  have : (N : ℝ) + r ≠ 0 := by positivity
  field_simp
  ring

end AdditiveCost

end ConvexRoofs
