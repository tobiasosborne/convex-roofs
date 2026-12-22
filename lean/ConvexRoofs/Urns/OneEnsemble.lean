import ConvexRoofs.Urns.Pairs
import ConvexRoofs.Urns.Squares
import ConvexRoofs.Urns.Chords

/-!
# One ensemble for all squares

No bosons get below the roof of a cost `∑ k, ⟨A k⟩²` (`roof_sqCost_le`). Hence, for each state `G` of `N` bosons, one single preparation of the
one-particle density does at least as well as `G` for all observables at once: `∑ k, p k ⟨A⟩_k² ≤ tr (G Ā²)` (`IsBose.exists_one_ensemble`).

The proof separates two convex sets of real matrices: the matrices `∑ k, p k ⟨T i⟩_k ⟨T j⟩_k` of the preparations, which form a compact set,
and the matrices below `Re tr (G T̄_i T̄_j)`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

/-! ### Convex hulls of compact sets -/

/-- A sum whose terms vanish outside the range of an injection. -/
private lemma sum_eq_sum_embedding {κ η M : Type*} [Fintype κ] [Fintype η] [AddCommMonoid M] (g : η ↪ κ) (f : κ → M)
    (h0 : ∀ i, (¬∃ k, g k = i) → f i = 0) : ∑ i, f i = ∑ k, f (g k) := by
  rw [← Finset.sum_map Finset.univ g f]
  refine (Finset.sum_subset (Finset.subset_univ _) fun i _ hi => h0 i ?_).symm
  simpa using hi

/-- In finite dimension the convex hull of a compact set is compact: by Carathéodory's theorem it is the image of a compact set of
weights and points. -/
theorem isCompact_convexHull_of_finiteDimensional {E : Type*} [AddCommGroup E] [Module ℝ E] [TopologicalSpace E]
    [IsTopologicalAddGroup E] [ContinuousSMul ℝ E] [FiniteDimensional ℝ E] {K : Set E} (hK : IsCompact K) :
    IsCompact (convexHull ℝ K) := by
  classical
  rcases K.eq_empty_or_nonempty with rfl | ⟨e, he⟩
  · simp
  let d := Module.finrank ℝ E + 1
  let Φ : (Fin d → ℝ) × (Fin d → E) → E := fun q => ∑ i, q.1 i • q.2 i
  have hΦ : Continuous Φ := by
    refine continuous_finsetSum _ fun i _ => ?_
    exact ((continuous_apply i).comp continuous_fst).smul ((continuous_apply i).comp continuous_snd)
  have hS : IsCompact {w : Fin d → ℝ | (∀ i, 0 ≤ w i) ∧ ∑ i, w i = 1} := by
    have hc1 (i : Fin d) : IsClosed {w : Fin d → ℝ | 0 ≤ w i} := isClosed_le continuous_const (continuous_apply i)
    have hc2 : IsClosed {w : Fin d → ℝ | ∑ i, w i = 1} :=
      isClosed_eq (continuous_finsetSum _ fun i _ => continuous_apply i) continuous_const
    refine (isCompact_univ_pi fun _ : Fin d => isCompact_Icc (a := (0 : ℝ)) (b := 1)).of_isClosed_subset ?_ ?_
    · convert (isClosed_iInter hc1).inter hc2 using 1
      ext w; simp
    · rintro w ⟨h0, h1⟩ i -
      exact ⟨h0 i, h1 ▸ Finset.single_le_sum (fun j _ => h0 j) (Finset.mem_univ i)⟩
  have hc : IsCompact ({w : Fin d → ℝ | (∀ i, 0 ≤ w i) ∧ ∑ i, w i = 1} ×ˢ Set.univ.pi fun _ : Fin d => K) :=
    hS.prod (isCompact_univ_pi fun _ => hK)
  convert hc.image hΦ using 1
  refine Set.Subset.antisymm (fun x hx => ?_) ?_
  · obtain ⟨η, _, z, w, hz, hi, hw, h1, rfl⟩ := eq_pos_convex_span_of_mem_convexHull hx
    have hcard : Fintype.card η ≤ Fintype.card (Fin d) := by
      rw [Fintype.card_fin]
      exact hi.card_le_finrank_succ.trans (Nat.succ_le_succ (Submodule.finrank_le _))
    obtain ⟨g⟩ := Function.Embedding.nonempty_of_card_le hcard
    refine ⟨(fun i => Function.extend g w 0 i, fun i => Function.extend g z (fun _ => e) i), ⟨⟨fun i => ?_, ?_⟩, fun i _ => ?_⟩, ?_⟩
    · by_cases h : ∃ k, g k = i
      · obtain ⟨k, rfl⟩ := h
        simpa [g.injective.extend_apply] using (hw k).le
      · simp [Function.extend_apply' _ _ _ h]
    · refine (sum_eq_sum_embedding g (Function.extend g w 0) fun i hi => Function.extend_apply' _ _ _ hi).trans ?_
      simpa [g.injective.extend_apply] using h1
    · by_cases h : ∃ k, g k = i
      · obtain ⟨k, rfl⟩ := h
        simpa [g.injective.extend_apply] using hz ⟨k, rfl⟩
      · simpa [Function.extend_apply' _ _ _ h] using he
    · simp only [Φ]
      rw [sum_eq_sum_embedding g _ fun i hi => by rw [Function.extend_apply' w _ _ hi, Pi.zero_apply, zero_smul]]
      simp [g.injective.extend_apply]
  · rintro _ ⟨⟨w, z⟩, ⟨⟨hw, h1⟩, hz⟩, rfl⟩
    exact mem_convexHull_of_exists_fintype w z hw h1 (fun i => hz i (Set.mem_univ i)) rfl

/-! ### Separation -/

section separation

variable {ι m : Type*} [Fintype ι] [Fintype m]

/-- The preparations of `ρ` by unit vectors `ψ k` with probabilities `p k`, seen through the real functions `x i`: the matrices
`∑ k, p k * x i (ψ k) * x j (ψ k)`. -/
def secondMoments (x : m → (ι → ℂ) → ℝ) (ρ : Matrix ι ι ℂ) : Set (m → m → ℝ) :=
  {M | ∃ (n : ℕ) (p : Fin n → ℝ) (ψ : Fin n → ι → ℂ), (∀ k, 0 ≤ p k) ∧ (∀ k, normSq (ψ k) = 1) ∧
    ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = ρ ∧ ∀ i j, M i j = ∑ k, p k * (x i (ψ k) * x j (ψ k))}

lemma trace_vecMulVec_star_self (ψ : ι → ℂ) : (vecMulVec ψ (star ψ)).trace = (normSq ψ : ℂ) := by
  rw [trace_vecMulVec]
  simp [normSq, dotProduct, Complex.mul_conj, Complex.normSq_eq_norm_sq]

omit [Fintype m] in
/-- For a state `ρ` the second moments of its preparations are a slice of the convex hull of one compact set, the image of the unit
sphere. -/
lemma secondMoments_eq (x : m → (ι → ℂ) → ℝ) {ρ : Matrix ι ι ℂ} (h1 : ρ.trace = 1) :
    secondMoments x ρ = Prod.snd '' (convexHull ℝ ((fun ψ : ι → ℂ =>
      ((fun i j => ψ i * star (ψ j) : ι → ι → ℂ), fun i j => x i ψ * x j ψ)) '' {ψ | normSq ψ = 1}) ∩ {q | q.1 = ρ}) := by
  ext M
  constructor
  · rintro ⟨n, p, ψ, hp, hψ, hρ, hM⟩
    refine ⟨(ρ, M), ⟨mem_convexHull_of_exists_fintype p _ hp ?_ (fun k => ⟨ψ k, hψ k, rfl⟩) ?_, rfl⟩, rfl⟩
    · have := congrArg Matrix.trace hρ
      simp only [Matrix.trace_sum, trace_smul, trace_vecMulVec_star_self, hψ, h1, smul_eq_mul, Complex.ofReal_one, mul_one] at this
      exact_mod_cast this
    · refine Prod.ext ?_ ?_
      · rw [← hρ]
        ext i j
        simp [Prod.fst_sum, Finset.sum_apply, Matrix.sum_apply, vecMulVec_apply]
      · ext i j
        simp [Prod.snd_sum, Finset.sum_apply, hM]
  · rintro ⟨⟨ρ', M'⟩, ⟨hC, rfl⟩, rfl⟩
    obtain ⟨η, _, p, z, hp, hp1, hz, hs⟩ := mem_convexHull_iff_exists_fintype.mp hC
    choose ψ hψ hzψ using hz
    let e := (Fintype.equivFin η).symm
    refine ⟨Fintype.card η, p ∘ e, ψ ∘ e, fun k => hp _, fun k => hψ _, ?_, fun i j => ?_⟩
    · have := congrArg Prod.fst hs
      simp only [← hzψ, Prod.fst_sum, Prod.smul_fst] at this
      refine (Equiv.sum_comp e fun k => (p k : ℂ) • vecMulVec (ψ k) (star (ψ k))).trans ?_
      ext i j
      have h2 := congrFun (congrFun this i) j
      simpa [Finset.sum_apply, Matrix.sum_apply, vecMulVec_apply] using h2
    · have := congrFun (congrFun (congrArg Prod.snd hs) i) j
      simp only [← hzψ, Prod.snd_sum, Prod.smul_snd, Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at this
      exact this.symm.trans (Equiv.sum_comp e fun k => p k * (x i (ψ k) * x j (ψ k))).symm

lemma isCompact_secondMoments {x : m → (ι → ℂ) → ℝ} (hx : ∀ i, Continuous (x i)) {ρ : Matrix ι ι ℂ} (h1 : ρ.trace = 1) :
    IsCompact (secondMoments x ρ) := by
  rw [secondMoments_eq x h1]
  refine IsCompact.image (IsCompact.inter_right ?_ (isClosed_eq continuous_fst continuous_const)) continuous_snd
  refine isCompact_convexHull_of_finiteDimensional (isCompact_normSq_eq_one.image ?_)
  fun_prop

omit [Fintype m] in
lemma convex_secondMoments (x : m → (ι → ℂ) → ℝ) {ρ : Matrix ι ι ℂ} (h1 : ρ.trace = 1) :
    Convex ℝ (secondMoments x ρ) := by
  rw [secondMoments_eq x h1]
  refine Convex.is_linear_image ((convex_convexHull ℝ _).inter ?_) ⟨fun _ _ => rfl, fun _ _ => rfl⟩
  intro a ha b hb s t _ _ hst
  simp only [Set.mem_ofPred_eq] at ha hb ⊢
  rw [Prod.fst_add, Prod.smul_fst, Prod.smul_fst, ha, hb]
  exact (add_smul s t ρ).symm.trans (by rw [hst, one_smul])

/-- A linear functional on real matrices that is not negative on the matrices `b bᵀ` is, on symmetric matrices, a sum of values
`b·M b`: `g M = ∑ k, ∑ i j, B k i * B k j * M i j`. -/
lemma exists_eq_sum_of_nonneg (g : (m → m → ℝ) →ₗ[ℝ] ℝ) (hg : ∀ b : m → ℝ, 0 ≤ g fun i j => b i * b j) :
    ∃ B : m → m → ℝ, ∀ M : m → m → ℝ, (∀ i j, M i j = M j i) → g M = ∑ k, ∑ i, ∑ j, B k i * B k j * M i j := by
  classical
  let E : m → m → m → m → ℝ := fun i j => Pi.single i (Pi.single j 1)
  have hsum (M : m → m → ℝ) : M = ∑ i, ∑ j, M i j • E i j := by
    ext a b
    simp [E, Finset.sum_apply, Pi.single_apply, ite_apply]
  let Y : Matrix m m ℝ := fun i j => (g (E i j) + g (E j i)) / 2
  have hgM (M : m → m → ℝ) (hM : ∀ i j, M i j = M j i) : g M = ∑ i, ∑ j, Y i j * M i j := by
    have h1 : g M = ∑ i, ∑ j, M i j * g (E i j) := by
      conv_lhs => rw [hsum M]
      simp [map_sum]
    have h2 : g M = ∑ i, ∑ j, M i j * g (E j i) := by
      rw [h1, Finset.sum_comm]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by rw [hM]
    have h3 : ∑ i, ∑ j, Y i j * M i j = (∑ i, ∑ j, M i j * g (E i j) + ∑ i, ∑ j, M i j * g (E j i)) / 2 := by
      rw [← Finset.sum_add_distrib, Finset.sum_div]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.sum_add_distrib, Finset.sum_div]
      exact Finset.sum_congr rfl fun j _ => by simp only [Y]; ring
    rw [h3, ← h1, ← h2]; ring
  have hY : Y.PosSemidef := by
    refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun b => ?_
    · ext i j
      change (g (E j i) + g (E i j)) / 2 = (g (E i j) + g (E j i)) / 2
      rw [add_comm]
    · refine (hg b).trans_eq ?_
      rw [hgM _ fun i j => mul_comm _ _]
      simp only [dotProduct, mulVec, Finset.mul_sum, Pi.star_apply, star_trivial]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  obtain ⟨w, -, -, -, hw⟩ := exists_eigen hY.1
  refine ⟨fun k i => √(hY.1.eigenvalues k) * w k i, fun M hM => ?_⟩
  have hB (i j : m) : Y i j = ∑ k, √(hY.1.eigenvalues k) * w k i * (√(hY.1.eigenvalues k) * w k j) := by
    rw [hw]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [mul_mul_mul_comm, Real.mul_self_sqrt (hY.eigenvalues_nonneg k)]
  rw [hgM M hM]
  simp only [hB, Finset.sum_mul]
  refine (Finset.sum_congr rfl fun i _ => Finset.sum_comm).trans ?_
  exact Finset.sum_comm

/-- **From sums to all at once.** Let `Q` be a real symmetric matrix and `x i` continuous real functions of the unit vectors. Suppose that for
all finite families `b k` of real vectors the preparations of the state `ρ` have mean costs `∑ k, E (b k · x)²` that come down to `∑ k, b k · Q b k`:
for every `c` below all these mean costs, `c ≤ ∑ k, b k · Q b k`. Then one preparation has `E (b · x)² ≤ b · Q b` for all `b` at once. -/
theorem exists_secondMoments_le {x : m → (ι → ℂ) → ℝ} (hx : ∀ i, Continuous (x i)) {ρ : Matrix ι ι ℂ} (h1 : ρ.trace = 1)
    {Q : m → m → ℝ} (hQ : ∀ i j, Q i j = Q j i)
    (h : ∀ (B : m → m → ℝ) (c : ℝ), (∀ M ∈ secondMoments x ρ, c ≤ ∑ k, ∑ i, ∑ j, B k i * B k j * M i j) →
      c ≤ ∑ k, ∑ i, ∑ j, B k i * B k j * Q i j) :
    ∃ M ∈ secondMoments x ρ, ∀ b : m → ℝ, ∑ i, ∑ j, b i * b j * M i j ≤ ∑ i, ∑ j, b i * b j * Q i j := by
  by_contra! H
  let T : Set (m → m → ℝ) := {M | ∀ b : m → ℝ, ∑ i, ∑ j, b i * b j * M i j ≤ ∑ i, ∑ j, b i * b j * Q i j}
  have hTc : Convex ℝ T := by
    intro M hM M' hM' s t hs ht hst b
    have h2 : ∑ i, ∑ j, b i * b j * (s • M + t • M') i j =
        s * ∑ i, ∑ j, b i * b j * M i j + t * ∑ i, ∑ j, b i * b j * M' i j := by
      simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
    rw [h2]
    calc _ ≤ s * ∑ i, ∑ j, b i * b j * Q i j + t * ∑ i, ∑ j, b i * b j * Q i j :=
          add_le_add (mul_le_mul_of_nonneg_left (hM b) hs) (mul_le_mul_of_nonneg_left (hM' b) ht)
      _ = _ := by rw [← add_mul, hst, one_mul]
  have hTcl : IsClosed T := by
    have h2 : T = ⋂ b : m → ℝ, {M | ∑ i, ∑ j, b i * b j * M i j ≤ ∑ i, ∑ j, b i * b j * Q i j} := by ext; simp [T]
    rw [h2]
    exact isClosed_iInter fun b => isClosed_le (by fun_prop) continuous_const
  have hdisj : Disjoint (secondMoments x ρ) T := by
    rw [Set.disjoint_left]
    intro M hM hMT
    obtain ⟨b, hb⟩ := H M hM
    exact absurd (hMT b) (not_le.mpr hb)
  obtain ⟨f, u, v, hfu, huv, hfv⟩ := geometric_hahn_banach_compact_closed (convex_secondMoments x h1)
    (isCompact_secondMoments hx h1) hTc hTcl hdisj
  have hg (b : m → ℝ) : 0 ≤ (-f : (m → m → ℝ) →L[ℝ] ℝ) fun i j => b i * b j := by
    by_contra! hneg
    set y : ℝ := f fun i j => b i * b j with hy
    have hy0 : 0 < y := by simpa using hneg
    have hmem (t : ℝ) (ht : 0 ≤ t) : Q - t • (fun i j => b i * b j) ∈ T := by
      intro a
      have h3 : ∑ i, ∑ j, a i * a j * (Q - t • fun i j => b i * b j) i j =
          ∑ i, ∑ j, a i * a j * Q i j - t * (∑ i, a i * b i) ^ 2 := by
        rw [pow_two, Finset.sum_mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
      rw [h3]
      nlinarith [mul_nonneg ht (sq_nonneg (∑ i, a i * b i))]
    have h4 := hfv _ (hmem (|f Q - v| / y) (by positivity))
    rw [map_sub, map_smul, ← hy, smul_eq_mul, div_mul_cancel₀ _ hy0.ne'] at h4
    linarith [le_abs_self (f Q - v)]
  obtain ⟨B, hB⟩ := exists_eq_sum_of_nonneg (-f : (m → m → ℝ) →L[ℝ] ℝ).toLinearMap hg
  have hQT : Q ∈ T := fun b => le_rfl
  have h5 := h B (-u) fun M hM => by
    have hMs (i j : m) : M i j = M j i := by
      obtain ⟨n, p, ψ, -, -, -, hM⟩ := hM
      rw [hM, hM]
      exact Finset.sum_congr rfl fun k _ => by ring
    rw [← hB M hMs]
    simpa using (hfu M hM).le
  rw [← hB Q hQ] at h5
  have h6 := hfv Q hQT
  simp at h5
  linarith

end separation

/-! ### The theorem -/

section ensemble

variable {ι : Type*} [Fintype ι]

/-- A preparation by vectors of any length, written with unit vectors `u k` and weights `p k`; every cost keeps its value. -/
lemma exists_unit_ensemble [Nonempty ι] {κ : Type*} [Fintype κ] (ψ : κ → ι → ℂ) :
    ∃ (p : κ → ℝ) (u : κ → ι → ℂ), (∀ k, 0 ≤ p k) ∧ (∀ k, normSq (u k) = 1) ∧
      ∑ k, (p k : ℂ) • vecMulVec (u k) (star (u k)) = cov ψ ∧
      ∀ F : (ι → ℂ) → ℝ, IsCost F → ∑ k, F (ψ k) = ∑ k, p k * F (u k) := by
  classical
  obtain ⟨i₀⟩ := ‹Nonempty ι›
  have h (k : κ) : ∃ u : ι → ℂ, normSq u = 1 ∧ ψ k = ((√(normSq (ψ k)) : ℝ) : ℂ) • u := by
    rcases eq_or_ne (ψ k) 0 with h0 | h0
    · refine ⟨Pi.single i₀ 1, ?_, by simp [h0, normSq_eq_zero.mpr]⟩
      rw [normSq, Finset.sum_eq_single i₀ (fun j _ hj => by simp [hj]) (by simp)]
      simp
    · exact exists_eq_smul_unit h0
  choose u hu hψ using h
  refine ⟨fun k => normSq (ψ k), u, fun k => normSq_nonneg _, hu, ?_, fun F hF => ?_⟩
  · refine Finset.sum_congr rfl fun k _ => ?_
    conv_rhs => rw [hψ k]
    rw [star_smul, smul_vecMulVec, vecMulVec_smul, smul_smul, Complex.star_def, Complex.conj_ofReal, ← Complex.ofReal_mul,
      Real.mul_self_sqrt (normSq_nonneg _)]
  · refine Finset.sum_congr rfl fun k _ => ?_
    conv_lhs => rw [hψ k, hF, Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (normSq_nonneg _)]

variable [DecidableEq ι]

/-- A real spanning set of the Hermitian matrices: `E_ij + E_ji` and `i (E_ij - E_ji)`. -/
def hermUnit : (ι × ι) ⊕ (ι × ι) → Matrix ι ι ℂ
  | .inl (i, j) => single i j 1 + single j i 1
  | .inr (i, j) => Complex.I • (single i j 1 - single j i 1)

omit [Fintype ι] in
lemma hermUnit_isHermitian (s : (ι × ι) ⊕ (ι × ι)) : (hermUnit s).IsHermitian := by
  rcases s with ⟨i, j⟩ | ⟨i, j⟩
  · simp [hermUnit, Matrix.IsHermitian, add_comm]
  · simp only [hermUnit, Matrix.IsHermitian, conjTranspose_smul, conjTranspose_sub, conjTranspose_single, star_one,
      Complex.star_def, Complex.conj_I, neg_smul, ← smul_neg, neg_sub]

/-- Every Hermitian matrix is a real combination of the matrices `hermUnit s`. -/
lemma exists_eq_sum_hermUnit {A : Matrix ι ι ℂ} (hA : A.IsHermitian) :
    ∃ b : (ι × ι) ⊕ (ι × ι) → ℝ, A = ∑ s, (b s : ℂ) • hermUnit s := by
  refine ⟨Sum.elim (fun q => (A q.1 q.2).re / 2) fun q => (A q.1 q.2).im / 2, ?_⟩
  have h1 : A = ∑ i, ∑ j, single i j (A i j) := matrix_eq_sum_single A
  have h2 : A = ∑ i, ∑ j, single j i (star (A i j)) := by
    conv_lhs => rw [h1, Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by rw [hA.apply]
  have h3 : A = (2⁻¹ : ℂ) • (∑ i, ∑ j, single i j (A i j) + ∑ i, ∑ j, single j i (star (A i j))) := by
    rw [← h1, ← h2, ← two_smul ℂ A, smul_smul]; norm_num
  rw [Fintype.sum_sum_type, Fintype.sum_prod_type, Fintype.sum_prod_type, ← Finset.sum_add_distrib]
  conv_lhs => rw [h3, ← Finset.sum_add_distrib, Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib, Finset.smul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have e3 (a b : ι) (c : ℂ) : single a b c = c • single a b (1 : ℂ) := by simp
  have e4 (z : ℂ) (M M' : Matrix ι ι ℂ) : (2⁻¹ : ℂ) • (z • M + star z • M') =
      ((z.re / 2 : ℝ) : ℂ) • (M + M') + ((z.im / 2 : ℝ) : ℂ) • (Complex.I • (M - M')) := by
    ext a b
    apply Complex.ext <;> simp <;> ring
  rw [e3 i j (A i j), e3 j i (star (A i j)), e4]
  rfl

variable {N : ℕ}

/-- **One ensemble for all squares.** Let `G` be a state of `N ≥ 1` bosons with any finite number of one-particle states, and `ρ` its
one-particle density. Then `ρ` is a mixture of finitely many pure states `ψ k`, with probabilities `p k`, such that for all
Hermitian `A` at once the mean of `⟨ψ|A|ψ⟩²` over the mixture is at most the mean of `Ā²` in `G`. The mixture depends on `G` but not on
`A`. Node `ln-urns`. -/
theorem IsBose.exists_one_ensemble (hN : N ≠ 0) {G : Matrix (Fin N → ι) (Fin N → ι) ℂ} (hG : IsBose G) :
    ∃ (n : ℕ) (p : Fin n → ℝ) (ψ : Fin n → ι → ℂ), (∀ k, 0 ≤ p k) ∧ (∀ k, normSq (ψ k) = 1) ∧
      ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = density G ∧
      ∀ A : Matrix ι ι ℂ, A.IsHermitian → ∑ k, p k * expval A (ψ k) ^ 2 ≤ mean G (avg N A * avg N A) := by
  have h1 : (density G).trace = 1 := by rw [density_trace hN, hG.trace_eq_one]
  have hne : Nonempty ι := by
    by_contra hι
    rw [not_nonempty_iff] at hι
    simp [Matrix.trace] at h1
  let T := hermUnit (ι := ι)
  let C (b : (ι × ι) ⊕ (ι × ι) → ℝ) : Matrix ι ι ℂ := ∑ s, (b s : ℂ) • T s
  have hC (b) : (C b).IsHermitian := by
    simp only [C, Matrix.IsHermitian, conjTranspose_sum, conjTranspose_smul, (hermUnit_isHermitian _).eq, T, Complex.star_def,
      Complex.conj_ofReal]
  have hx (b) (ψ : ι → ℂ) : expval (C b) ψ = ∑ s, b s * expval (T s) ψ := by
    simp only [C, expval, sum_mulVec, smul_mulVec, dotProduct_sum, dotProduct_smul, Complex.re_sum, smul_eq_mul,
      Complex.re_ofReal_mul]
  have hsq (b) (ψ : ι → ℂ) : expval (C b) ψ ^ 2 = ∑ s, ∑ t, b s * b t * (expval (T s) ψ * expval (T t) ψ) := by
    rw [hx, pow_two, Finset.sum_mul_sum]
    exact Finset.sum_congr rfl fun s _ => Finset.sum_congr rfl fun t _ => by ring
  have hG2 (b) : mean G (avg N (C b) * avg N (C b)) = ∑ s, ∑ t, b s * b t * mean G (avg N (T s) * avg N (T t)) := by
    simp only [C, avg_sum, avg_smul, Matrix.sum_mul, mean_sum, smul_mul, Matrix.mul_smul, mean_smul_real, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun s _ => Finset.sum_congr rfl fun t _ => by ring
  have hM {n : ℕ} (p : Fin n → ℝ) (ψ : Fin n → ι → ℂ) (b) : ∑ k, p k * expval (C b) (ψ k) ^ 2 =
      ∑ s, ∑ t, b s * b t * ∑ k, p k * (expval (T s) (ψ k) * expval (T t) (ψ k)) := by
    simp only [hsq, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun t _ => Finset.sum_congr rfl fun k _ => by ring
  obtain ⟨M, ⟨n, p, ψ, hp, hψ, hρ, hMe⟩, hle⟩ := exists_secondMoments_le (x := fun s => expval (T s))
    (fun s => continuous_expval _) h1 (Q := fun s t => mean G (avg N (T s) * avg N (T t)))
    (fun s t => mean_mul_comm hG.posSemidef.1 (avg_isHermitian (hermUnit_isHermitian s)) (avg_isHermitian (hermUnit_isHermitian t)))
    (fun B c hc => by
      have h2 := roof_sqCost_le (A := fun s => C (B s)) (fun s => hC _) hG
      simp only [hG2] at h2
      refine le_trans (le_roof (density_posSemidef hG.posSemidef) fun n ψ hψ => ?_) h2
      obtain ⟨p, u, hp, hu, hcov, hF⟩ := exists_unit_ensemble ψ
      rw [hF _ (isCost_sqCost _)]
      refine (hc _ ⟨n, p, u, hp, hu, hcov.trans hψ, fun i j => rfl⟩).trans_eq ?_
      refine (Finset.sum_congr rfl fun k _ => (hM p u (B k)).symm).trans ?_
      simp only [sqCost_of_normSq_eq_one _ (hu _), Finset.mul_sum]
      exact Finset.sum_comm)
  refine ⟨n, p, ψ, hp, hψ, hρ, fun A hA => ?_⟩
  obtain ⟨b, hb⟩ := exists_eq_sum_hermUnit hA
  have h3 := hle b
  simp only [hMe] at h3
  rw [show A = C b from hb, hM, hG2]
  exact h3

end ensemble

end ConvexRoofs
