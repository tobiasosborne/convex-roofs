import ConvexRoofs.Core.Attained
import ConvexRoofs.Core.Duality
import ConvexRoofs.Core.Brouwer
import ConvexRoofs.Core.Crossings

/-!
# Two costs at once

Every positive semidefinite matrix is prepared by vectors on which two given continuous costs `f` and `g` are both constant.

For a complex number `c` let `missCost f g c` be the cost `|f(ψ) + i g(ψ) - c ‖ψ‖²|`. The theorem says that its roof at `ρ`
vanishes for some `c`. Suppose it does not.
1. By duality there is for every `c` a Hermitian `W` below this cost with `tr W ρ > 0`. Lowered a little, it serves all nearby `c`,
   and the matrices that serve a given `c` form a convex set. So a partition of unity gives a smooth family `W c`.
2. Hermitian matrices with a degenerate eigenvalue have codimension three (von Neumann and Wigner), and the family has two real
   parameters. So a small constant Hermitian `X` removes every degeneracy (`exists_small_shift_no_crossing`). The top
   eigenvector of `W c + X` is then unique up to a phase, and its values `f + i g` depend continuously on `c`.
3. By Brouwer's theorem there is a `c` whose top eigenvector has the values `f + i g = c`. There the cost `missCost f g c`
   vanishes, so the form `W c` is not positive on the top eigenvector. But its largest value is at least
   `tr (W c) ρ / tr ρ > 0`. For small `X` this is a contradiction.

The count of two is the codimension three less one. Text: `explore/book/BOOK.md`, Section 2, where the proof is a different one.
Node `ln-core`.
-/

open Matrix Metric Topology
open scoped ComplexOrder ContDiff Manifold

namespace ConvexRoofs

variable {ι : Type*} [Fintype ι]

private lemma expval_add (A B : Matrix ι ι ℂ) (ψ : ι → ℂ) : expval (A + B) ψ = expval A ψ + expval B ψ := by
  simp [expval, add_mulVec]

private lemma expval_sub (A B : Matrix ι ι ℂ) (ψ : ι → ℂ) : expval (A - B) ψ = expval A ψ - expval B ψ := by
  simp [expval, sub_mulVec]

private lemma expval_smul_one [DecidableEq ι] (l : ℝ) (ψ : ι → ℂ) :
    expval ((l : ℂ) • (1 : Matrix ι ι ℂ)) ψ = l * normSq ψ := by
  have h : (star ψ ⬝ᵥ ψ).re = normSq ψ := by
    simp [normSq, dotProduct, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
  rw [expval, smul_mulVec, one_mulVec, dotProduct_smul, smul_eq_mul, Complex.re_ofReal_mul, h]

private lemma continuous_expval_prod : Continuous fun p : Matrix ι ι ℂ × (ι → ℂ) => expval p.1 p.2 := by
  unfold expval
  exact Complex.continuous_re.comp
    ((continuous_star.comp continuous_snd).dotProduct (continuous_fst.matrix_mulVec continuous_snd))

/-- A matrix with small entries has small expectation values. -/
lemma abs_expval_le {X : Matrix ι ι ℂ} {ε : ℝ} (hX : ∀ i j, ‖X i j‖ ≤ ε) (ψ : ι → ℂ) :
    |expval X ψ| ≤ ε * Fintype.card ι * normSq ψ := by
  rcases isEmpty_or_nonempty ι with h | ⟨⟨i₀⟩⟩
  · simp [expval, normSq]
  have hε : 0 ≤ ε := (norm_nonneg _).trans (hX i₀ i₀)
  calc |expval X ψ| ≤ ‖star ψ ⬝ᵥ (X *ᵥ ψ)‖ := Complex.abs_re_le_norm _
    _ ≤ ∑ i, ∑ j, ε * (‖ψ i‖ * ‖ψ j‖) := by
        simp only [dotProduct, mulVec, Finset.mul_sum]
        refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => (norm_sum_le _ _).trans
          (Finset.sum_le_sum fun j _ => ?_))
        rw [norm_mul, norm_mul, Pi.star_apply, norm_star]
        calc ‖ψ i‖ * (‖X i j‖ * ‖ψ j‖) = ‖X i j‖ * (‖ψ i‖ * ‖ψ j‖) := by ring
          _ ≤ _ := by gcongr; exact hX i j
    _ = ε * (∑ i, ‖ψ i‖) ^ 2 := by simp only [← Finset.mul_sum, ← Finset.sum_mul, sq]
    _ ≤ ε * (Fintype.card ι * normSq ψ) := by
        gcongr; simpa [normSq] using sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := fun i => ‖ψ i‖)
    _ = _ := by ring

/-- A unit vector that maximises `⟨ψ|M|ψ⟩` is an eigenvector. -/
lemma mulVec_eq_of_isMax {M : Matrix ι ι ℂ} (hM : M.IsHermitian) {ψ : ι → ℂ} (h1 : normSq ψ = 1)
    (h : ∀ φ, expval M φ ≤ expval M ψ * normSq φ) : M *ᵥ ψ = (expval M ψ : ℂ) • ψ := by
  classical
  set l := expval M ψ with hl
  have hH : ((l : ℂ) • (1 : Matrix ι ι ℂ) - M).IsHermitian := by
    refine IsHermitian.sub ?_ hM
    simp [IsHermitian, conjTranspose_smul]
  have hP : ((l : ℂ) • (1 : Matrix ι ι ℂ) - M).PosSemidef := by
    refine PosSemidef.of_dotProduct_mulVec_nonneg hH fun φ => ?_
    have h2 := hH.im_star_dotProduct_mulVec_self φ
    have h3 := h φ
    have h4 : expval ((l : ℂ) • (1 : Matrix ι ι ℂ) - M) φ = l * normSq φ - expval M φ := by
      rw [expval_sub, expval_smul_one]
    refine Complex.nonneg_iff.mpr ⟨?_, h2.symm⟩
    change 0 ≤ expval ((l : ℂ) • (1 : Matrix ι ι ℂ) - M) φ
    rw [h4]; linarith
  have h5 : star ψ ⬝ᵥ (((l : ℂ) • (1 : Matrix ι ι ℂ) - M) *ᵥ ψ) = 0 := by
    refine Complex.ext ?_ (hH.im_star_dotProduct_mulVec_self ψ)
    change expval ((l : ℂ) • (1 : Matrix ι ι ℂ) - M) ψ = 0
    rw [expval_sub, expval_smul_one, h1, mul_one, ← hl, sub_self]
  have h6 := hP.dotProduct_mulVec_zero_iff.mp h5
  rw [sub_mulVec, smul_mulVec, one_mulVec, sub_eq_zero] at h6
  exact h6.symm

private lemma isCompact_normSq_eq_one : IsCompact {ψ : ι → ℂ | normSq ψ = 1} := by
  refine Metric.isCompact_of_isClosed_isBounded (isClosed_eq continuous_normSq continuous_const) ?_
  refine (Metric.isBounded_closedBall (x := (0 : ι → ℂ)) (r := 1)).subset fun ψ hψ => ?_
  rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
  intro i
  have : ‖ψ i‖ ^ 2 ≤ normSq ψ :=
    Finset.single_le_sum (f := fun i => ‖ψ i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
  rw [show normSq ψ = 1 from hψ] at this
  exact (sq_le_one_iff₀ (norm_nonneg _)).mp this

/-- Some unit vector maximises `⟨ψ|M|ψ⟩`. -/
lemma exists_isMax [Nonempty ι] (M : Matrix ι ι ℂ) :
    ∃ ψ, normSq ψ = 1 ∧ ∀ φ, expval M φ ≤ expval M ψ * normSq φ := by
  classical
  obtain ⟨i⟩ := ‹Nonempty ι›
  have hne : {ψ : ι → ℂ | normSq ψ = 1}.Nonempty := ⟨Pi.single i 1, by
    simp only [Set.mem_ofPred_eq, normSq]
    rw [Finset.sum_eq_single i (fun j _ hj => by simp [Pi.single_eq_of_ne hj]) (by simp)]; simp⟩
  obtain ⟨ψ, h1, hmax⟩ := isCompact_normSq_eq_one.exists_isMaxOn hne (continuous_expval M).continuousOn
  refine ⟨ψ, h1, fun φ => ?_⟩
  rcases eq_or_ne φ 0 with rfl | hφ
  · simp [(isCost_expval M).map_zero, isCost_normSq.map_zero]
  have hpos : 0 < normSq φ := lt_of_le_of_ne (normSq_nonneg φ) fun h => hφ (normSq_eq_zero.mp h.symm)
  have hs : ‖(((√(normSq φ))⁻¹ : ℝ) : ℂ)‖ ^ 2 = (normSq φ)⁻¹ := by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, inv_pow, Real.sq_sqrt hpos.le]
  have h2 := hmax (show normSq ((((√(normSq φ))⁻¹ : ℝ) : ℂ) • φ) = 1 by
    rw [isCost_normSq, hs, inv_mul_cancel₀ hpos.ne'])
  simp only [Set.mem_ofPred_eq] at h2
  rw [isCost_expval, hs, inv_mul_le_iff₀ hpos] at h2
  linarith

/-- If every `c` has partners `s` in a compact space, the pairs form a closed set, and a continuous `g` takes the same value
`Φ c` on all partners of `c`, then `Φ` is continuous. -/
lemma continuous_of_isClosed_partners {S T Y : Type*} [TopologicalSpace S] [CompactSpace S] [TopologicalSpace T]
    [TopologicalSpace Y] {Z : Set (S × T)} (hZ : IsClosed Z) {g : S → Y} (hg : Continuous g) {Φ : T → Y}
    (h1 : ∀ c, ∃ s, (s, c) ∈ Z) (h2 : ∀ s c, (s, c) ∈ Z → g s = Φ c) : Continuous Φ := by
  refine continuous_iff_isClosed.mpr fun C hC => ?_
  have h : Φ ⁻¹' C = Prod.snd '' (Z ∩ Prod.fst ⁻¹' (g ⁻¹' C)) := by
    ext c
    constructor
    · intro hc
      obtain ⟨s, hs⟩ := h1 c
      exact ⟨(s, c), ⟨hs, by simpa [h2 s c hs] using hc⟩, rfl⟩
    · rintro ⟨⟨s, c'⟩, ⟨hs, hs'⟩, rfl⟩
      simpa [h2 s c' hs] using hs'
  rw [h]
  exact isClosedMap_snd_of_compactSpace _ (hZ.inter ((hC.preimage hg).preimage continuous_fst))

/-- **The cost of the top eigenvector is continuous.** Let `M c` be a continuous family of Hermitian matrices, no eigenvalue of
which is degenerate, and `f` a continuous cost. The value of `f` on a unit vector `top c` with the largest `⟨ψ|M c|ψ⟩` is a
continuous function of `c`, however `top c` is chosen. -/
lemma continuous_cost_top {T : Type*} [TopologicalSpace T] {M : T → Matrix ι ι ℂ} (hM : ∀ c, (M c).IsHermitian)
    (hMc : Continuous M)
    (hsimple : ∀ (c : T) (l : ℝ) (φ ψ : ι → ℂ), M c *ᵥ φ = (l : ℂ) • φ → M c *ᵥ ψ = (l : ℂ) • ψ →
      ¬ LinearIndependent ℂ ![φ, ψ])
    {top : T → ι → ℂ} (h1 : ∀ c, normSq (top c) = 1)
    (hmax : ∀ c φ, expval (M c) φ ≤ expval (M c) (top c) * normSq φ)
    {f : (ι → ℂ) → ℝ} (hf : IsCost f) (hfc : Continuous f) : Continuous fun c => f (top c) := by
  have hS : CompactSpace {ψ : ι → ℂ // normSq ψ = 1} := isCompact_iff_compactSpace.mp isCompact_normSq_eq_one
  have hv1 : Continuous fun p : {ψ : ι → ℂ // normSq ψ = 1} × T => p.1.1 := continuous_subtype_val.comp continuous_fst
  have hv2 : Continuous fun p : {ψ : ι → ℂ // normSq ψ = 1} × T => M p.2 := hMc.comp continuous_snd
  have hZ (φ : ι → ℂ) : IsClosed {p : {ψ : ι → ℂ // normSq ψ = 1} × T |
      expval (M p.2) φ ≤ expval (M p.2) p.1.1 * normSq φ} := by
    have e1 := continuous_expval_prod.comp (hv2.prodMk (continuous_const (y := φ)))
    have e2 := continuous_expval_prod.comp (hv2.prodMk hv1)
    exact isClosed_le e1 (e2.mul continuous_const)
  refine continuous_of_isClosed_partners (isClosed_iInter hZ) (g := fun ψ => f ψ.1)
    (hfc.comp continuous_subtype_val) (fun c => ⟨⟨top c, h1 c⟩, Set.mem_iInter.mpr (hmax c)⟩) ?_
  · rintro ⟨ψ, hψ⟩ c h2
    replace h2 : ∀ φ, expval (M c) φ ≤ expval (M c) ψ * normSq φ := Set.mem_iInter.mp h2
    replace hψ : normSq ψ = 1 := hψ
    -- two maximisers belong to the same eigenvalue, so they are proportional
    have hv : expval (M c) ψ = expval (M c) (top c) := by
      refine le_antisymm ?_ ?_
      · simpa [hψ] using hmax c ψ
      · simpa [h1 c] using h2 (top c)
    have e1 := mulVec_eq_of_isMax (hM c) (h1 c) (hmax c)
    have e2 := mulVec_eq_of_isMax (hM c) hψ h2
    rw [hv] at e2
    have hdep := hsimple c _ _ _ e1 e2
    have hne : top c ≠ 0 := fun h => by simpa [h, isCost_normSq.map_zero] using h1 c
    rw [LinearIndependent.pair_iff' hne] at hdep
    push Not at hdep
    obtain ⟨z, hz⟩ := hdep
    have hz1 : ‖z‖ ^ 2 = 1 := by
      rwa [← hz, isCost_normSq, h1 c, mul_one] at hψ
    change f ψ = f (top c)
    rw [← hz, hf, hz1, one_mul]

/-! ### The theorem -/

/-- The cost `|f(ψ) + i g(ψ) - c ‖ψ‖²|`. It vanishes exactly when the unit vector along `ψ` has the values `f + i g = c`. -/
noncomputable def missCost (f g : (ι → ℂ) → ℝ) (c : ℂ) (ψ : ι → ℂ) : ℝ := ‖(f ψ : ℂ) + g ψ * Complex.I - c * normSq ψ‖

lemma isCost_missCost {f g : (ι → ℂ) → ℝ} (hf : IsCost f) (hg : IsCost g) (c : ℂ) : IsCost (missCost f g c) := fun z ψ => by
  have h : (f (z • ψ) : ℂ) + g (z • ψ) * Complex.I - c * normSq (z • ψ) =
      ((‖z‖ ^ 2 : ℝ) : ℂ) * ((f ψ : ℂ) + g ψ * Complex.I - c * normSq ψ) := by
    rw [hf, hg, isCost_normSq]; push_cast; ring
  rw [missCost, h, norm_mul, Complex.norm_real, Real.norm_of_nonneg (by positivity), missCost]

lemma continuous_missCost {f g : (ι → ℂ) → ℝ} (hf : Continuous f) (hg : Continuous g) (c : ℂ) :
    Continuous (missCost f g c) := by
  have := continuous_normSq (ι := ι)
  unfold missCost; fun_prop

/-- **Two costs at once, as a statement about roofs.** For two continuous costs `f`, `g` and a positive semidefinite `ρ` there is a
number `c` for which the roof of the cost `|f + i g - c|` vanishes at `ρ`. -/
theorem exists_roof_missCost_eq_zero {f g : (ι → ℂ) → ℝ} (hf : IsCost f) (hfc : Continuous f) (hg : IsCost g)
    (hgc : Continuous g) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) : ∃ c : ℂ, roof (missCost f g c) ρ = 0 := by
  classical
  have hnn (c) : 0 ≤ roof (missCost f g c) ρ :=
    le_roof hρ fun n ψ _ => Finset.sum_nonneg fun k _ => norm_nonneg _
  by_contra! hne
  have hpos (c) : 0 < roof (missCost f g c) ρ := lt_of_le_of_ne (hnn c) (hne c).symm
  have hne' : Nonempty ι := by
    by_contra h
    rw [not_nonempty_iff] at h
    refine hne 0 ?_
    have : ρ = 0 := Subsingleton.elim _ _
    rw [this, roof_zero (isCost_missCost hf hg 0) (continuous_missCost hfc hgc 0)]
  have htr : 0 ≤ ρ.trace.re := (Complex.nonneg_iff.mp hρ.trace_nonneg).1
  have hlin (A : Matrix ι ι ℂ) (l : ℝ) : ((A - (l : ℂ) • 1) * ρ).trace.re = (A * ρ).trace.re - l * ρ.trace.re := by
    rw [Matrix.sub_mul, Matrix.smul_mul, trace_sub, trace_smul, Matrix.one_mul, Complex.sub_re, smul_eq_mul,
      Complex.re_ofReal_mul]
  -- a smooth choice of quadratic forms below the costs
  let t : ℂ → Set (ι → ι → ℂ) := fun c => {W | (Matrix.of W).IsHermitian ∧
    (∀ ψ, expval (Matrix.of W) ψ ≤ missCost f g c ψ) ∧ 0 < (Matrix.of W * ρ).trace.re}
  have hsm (a : ℝ) (A : Matrix ι ι ℂ) (ψ) : expval (a • A) ψ = a * expval A ψ := by
    rw [expval, smul_mulVec, dotProduct_smul, Complex.smul_re, smul_eq_mul, expval]
  have ht (c) : Convex ℝ (t c) := by
    rintro V ⟨h1, h2, h3⟩ W ⟨h4, h5, h6⟩ a b ha hb hab
    have e : Matrix.of (a • V + b • W) = a • Matrix.of V + b • Matrix.of W := rfl
    refine ⟨?_, fun ψ => ?_, ?_⟩
    · rw [e]; exact (h1.smul (by simp [IsSelfAdjoint])).add (h4.smul (by simp [IsSelfAdjoint]))
    · rw [e, expval_add, hsm, hsm]
      calc _ ≤ a * missCost f g c ψ + b * missCost f g c ψ := by gcongr <;> [exact h2 ψ; exact h5 ψ]
        _ = _ := by rw [← add_mul, hab, one_mul]
    · rw [e, Matrix.add_mul, Matrix.smul_mul, Matrix.smul_mul, trace_add, trace_smul, trace_smul, Complex.add_re,
        Complex.smul_re, Complex.smul_re, smul_eq_mul, smul_eq_mul]
      rcases ha.eq_or_lt with rfl | ha'
      · rw [zero_add] at hab; simpa [hab] using h6
      · have := mul_pos ha' h3; have := mul_nonneg hb h6.le; linarith
  have hloc (c : ℂ) : ∃ W : ι → ι → ℂ, ∀ᶠ c' in 𝓝 c, W ∈ t c' := by
    obtain ⟨W, h1, h2, h3⟩ :=
      exists_lt_re_trace_mul (isCost_missCost hf hg c) (continuous_missCost hfc hgc c) hρ (hpos c)
    rw [sub_self] at h3
    set s := (W * ρ).trace.re with hs
    set η : ℝ := s / (2 * (ρ.trace.re + 1)) with hη
    have hη0 : 0 < η := by positivity
    have hηs : η * ρ.trace.re < s := by
      rw [hη, div_mul_eq_mul_div, div_lt_iff₀ (by positivity)]
      nlinarith
    refine ⟨W - (η : ℂ) • (1 : Matrix ι ι ℂ), ?_⟩
    filter_upwards [Metric.ball_mem_nhds c hη0] with c' hc'
    refine ⟨h1.sub (by simp [IsHermitian, conjTranspose_smul]), fun ψ => ?_, ?_⟩
    · change expval (W - (η : ℂ) • (1 : Matrix ι ι ℂ)) ψ ≤ _
      rw [expval_sub, expval_smul_one]
      have h4 : missCost f g c ψ ≤ missCost f g c' ψ + ‖c' - c‖ * normSq ψ := by
        have e : (f ψ : ℂ) + g ψ * Complex.I - c * normSq ψ =
            ((f ψ : ℂ) + g ψ * Complex.I - c' * normSq ψ) + (c' - c) * normSq ψ := by ring
        rw [missCost, e]
        refine (norm_add_le _ _).trans_eq ?_
        rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg (normSq_nonneg ψ), missCost]
      have h5 : ‖c' - c‖ * normSq ψ ≤ η * normSq ψ :=
        mul_le_mul_of_nonneg_right (mem_ball_iff_norm.mp hc').le (normSq_nonneg ψ)
      linarith [h2 ψ]
    · change 0 < ((W - (η : ℂ) • (1 : Matrix ι ι ℂ)) * ρ).trace.re
      rw [hlin]; linarith
  obtain ⟨W, hW⟩ := exists_contMDiffMap_forall_mem_convex_of_local_const (n := (⊤ : ℕ∞)) 𝓘(ℝ, ℂ) ht hloc
  have hWd : Differentiable ℝ (W : ℂ → ι → ι → ℂ) := W.contMDiff.contDiff.differentiable (by simp)
  have hWij (i j) : Differentiable ℝ fun c => W c i j := fun c =>
    differentiableAt_pi.mp (differentiableAt_pi.mp (hWd c) i) j
  have hWc : Continuous fun c => (Matrix.of (W c) : Matrix ι ι ℂ) := hWd.continuous
  -- a bound for the values of `f + i g` on unit vectors
  obtain ⟨C₁, -, hC₁⟩ := hf.exists_bound hfc
  obtain ⟨C₂, -, hC₂⟩ := hg.exists_bound hgc
  set F : (ι → ℂ) → ℂ := fun ψ => (f ψ : ℂ) + g ψ * Complex.I with hF
  have hFb (ψ) (h : normSq ψ = 1) : ‖F ψ‖ ≤ C₁ + C₂ := by
    refine (norm_add_le _ _).trans ?_
    have h1 := hC₁ ψ
    have h2 := hC₂ ψ
    rw [h, mul_one] at h1 h2
    simpa using add_le_add h1 h2
  -- on this disc `tr W ρ` has a positive minimum
  obtain ⟨δ, hδ, hδ'⟩ : ∃ δ > 0, ∀ c ∈ closedBall (0 : ℂ) (C₁ + C₂), δ ≤ (Matrix.of (W c) * ρ).trace.re := by
    have hcont : Continuous fun c => (Matrix.of (W c) * ρ).trace.re :=
      Complex.continuous_re.comp (hWc.matrix_mul continuous_const).matrix_trace
    rcases (closedBall (0 : ℂ) (C₁ + C₂)).eq_empty_or_nonempty with h | h
    · exact ⟨1, one_pos, by simp [h]⟩
    · obtain ⟨c₀, -, hmin⟩ := (isCompact_closedBall (0 : ℂ) (C₁ + C₂)).exists_isMinOn h hcont.continuousOn
      exact ⟨_, (hW c₀).2.2, fun c hc => hmin hc⟩
  -- a small shift removes all degeneracies
  set d : ℝ := (Fintype.card ι : ℝ) with hd
  have hd0 : 0 < d := by rw [hd]; exact_mod_cast Fintype.card_pos
  set e : ℝ := δ / (4 * (ρ.trace.re + 1)) with he
  have he0 : 0 < e := by positivity
  obtain ⟨X, hX, hXs, hsimple⟩ := exists_small_shift_no_crossing (H := fun c => Matrix.of (W c))
    (fun c => (hW c).1) hWij (ε := e / d) (by positivity)
  have hXe (ψ) : |expval X ψ| ≤ e * normSq ψ := by
    have := abs_expval_le (fun i j => (hXs i j).le) ψ
    rwa [← hd, div_mul_cancel₀ _ hd0.ne'] at this
  choose top h1 hmax using fun c => exists_isMax (Matrix.of (W c) + X)
  have hMh (c) : (Matrix.of (W c) + X).IsHermitian := (hW c).1.add hX
  have hMc : Continuous fun c => Matrix.of (W c) + X := hWc.add continuous_const
  have hΦ : Continuous fun c => F (top c) := by
    have a1 := continuous_cost_top hMh hMc hsimple h1 hmax hf hfc
    have a2 := continuous_cost_top hMh hMc hsimple h1 hmax hg hgc
    exact (Complex.continuous_ofReal.comp a1).add ((Complex.continuous_ofReal.comp a2).mul continuous_const)
  -- Brouwer: some top eigenvector has the values `c` to which it belongs
  obtain ⟨c, hc⟩ := exists_fixedPoint_of_bounded hΦ fun c => hFb _ (h1 c)
  have hcmem : c ∈ closedBall (0 : ℂ) (C₁ + C₂) := by
    rw [mem_closedBall_zero_iff, ← hc]; exact hFb _ (h1 c)
  -- the largest expectation value is at most `e`, because the form is not positive there
  have hzero : missCost f g c (top c) = 0 := by
    rw [missCost, h1 c]
    have : F (top c) = c := hc
    rw [show (f (top c) : ℂ) + g (top c) * Complex.I = c from this]; simp
  have hle : expval (Matrix.of (W c) + X) (top c) ≤ e := by
    have a1 := (hW c).2.1 (top c)
    have a2 := (abs_le.mp (hXe (top c))).2
    rw [h1 c, mul_one] at a2
    rw [hzero] at a1
    rw [expval_add]; linarith
  -- but it is at least the average over a preparation of `ρ`
  obtain ⟨ψ, hψ⟩ := exists_cov_eq hρ
  have hsum : (Matrix.of (W c) * ρ).trace.re - e * ρ.trace.re ≤ e * ρ.trace.re := by
    rw [← hψ, re_trace_mul_cov, re_trace_cov, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_le_sum fun k _ => ?_
    have a1 := hmax c (ψ k)
    have a2 := (abs_le.mp (hXe (ψ k))).1
    have a3 := mul_le_mul_of_nonneg_right hle (normSq_nonneg (ψ k))
    rw [expval_add] at a1
    linarith
  have hfin := hδ' c hcmem
  have h4 : 2 * e * (ρ.trace.re + 1) = δ / 2 := by
    rw [he]; field_simp; ring
  nlinarith

/-- **Two costs at once** (BOOK, Section 2; node `bk-twocosts`). Let `f` and `g` be continuous costs. Every positive semidefinite `ρ`
is prepared by at most `r²` vectors, `r` its rank, on which `f` has one value `a` and `g` has one value `b`: for the unit
vectors along the members. So every mixed state is a mixture of pure states on which `f` is constant and `g` is constant. -/
theorem exists_cov_eq_two_costs {f g : (ι → ℂ) → ℝ} (hf : IsCost f) (hfc : Continuous f) (hg : IsCost g)
    (hgc : Continuous g) {ρ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) :
    ∃ (a b : ℝ) (ψ : Fin (ρ.rank ^ 2) → ι → ℂ), cov ψ = ρ ∧
      ∀ k, f (ψ k) = a * normSq (ψ k) ∧ g (ψ k) = b * normSq (ψ k) := by
  obtain ⟨c, hc⟩ := exists_roof_missCost_eq_zero hf hfc hg hgc hρ
  obtain ⟨ψ, hψ, h⟩ := exists_optimal (isCost_missCost hf hg c) (continuous_missCost hfc hgc c) hρ
  rw [hc, Finset.sum_eq_zero_iff_of_nonneg fun k _ => show 0 ≤ missCost f g c (ψ k) from norm_nonneg _] at h
  refine ⟨c.re, c.im, ψ, hψ, fun k => ?_⟩
  have h1 : (f (ψ k) : ℂ) + g (ψ k) * Complex.I - c * normSq (ψ k) = 0 := norm_eq_zero.mp (h k (Finset.mem_univ k))
  have h2 := congrArg Complex.re h1
  have h3 := congrArg Complex.im h1
  simp at h2 h3
  exact ⟨by linarith, by linarith⟩

end ConvexRoofs
