import ConvexRoofs.Basic

/-!
# A two-parameter family of Hermitian matrices, moved slightly, has no level crossings

Let `H c` be a Hermitian matrix that depends differentiably on two real parameters, the real and the imaginary part of `c`.
For almost every Hermitian matrix `X`, and so for some `X` as small as we like, no matrix `H c + X` has a degenerate
eigenvalue, whatever `c` is. This is the count of von Neumann and Wigner: a degeneracy is three real conditions, and there
are only two parameters.

The proof. Suppose `A = H c + X - λ` vanishes on a two-dimensional space `E`. For some pair `i ≠ j` the space `E` contains a
vector `e` with entries `1, 0` at `i, j` and a vector `f` with entries `0, 1` there. Let `Q x = x - x i • e - x j • f`. Then
`A = Qᴴ A Q`, and since the entries of `Q x` at `i` and `j` are zero, only the entries of `A` outside the rows and columns
`i, j` enter on the right (`eq_conjTranspose_mul_mul`, `conjTranspose_mul_mul_congr`). So `X` is a differentiable function of
these entries, of `e`, `f`, `λ` and `c`. A Hermitian `n × n` matrix has `n²` real coordinates. These data have `n² - 1`: the
entries of `A`, `e` and `f` outside the block `{i, j} × {i, j}` make `n² - 4` real numbers, and `λ` and `c` make three. We
store them in an `n × n` array of real numbers, `λ` and `c` in three places of the block, and the fourth place stays empty.
The arrays with a zero in the fourth place are a hyperplane, which has volume zero, and a differentiable map of `ℝ^(n²)` to
itself sends sets of volume zero to sets of volume zero. There are finitely many pairs `i, j`.
-/

open Matrix MeasureTheory

namespace ConvexRoofs

variable {ι : Type*}

/-! ### Real coordinates for Hermitian matrices -/

/-- The Hermitian matrix with real coordinates `a`: the entry at `p, q` is `(a p q + a q p) + i (a p q - a q p)`. -/
noncomputable def hermOf (a : ι × ι → ℝ) : Matrix ι ι ℂ :=
  fun p q => ((a (p, q) + a (q, p) : ℝ) : ℂ) + ((a (p, q) - a (q, p) : ℝ) : ℂ) * Complex.I

/-- The real coordinates of a Hermitian matrix. -/
noncomputable def hermCoord (M : Matrix ι ι ℂ) : ι × ι → ℝ :=
  fun p => ((M p.1 p.2).re + (M p.1 p.2).im) / 2

lemma hermOf_isHermitian (a : ι × ι → ℝ) : (hermOf a).IsHermitian := by
  ext p q
  apply Complex.ext <;> simp [hermOf, add_comm]

lemma hermCoord_hermOf (a : ι × ι → ℝ) : hermCoord (hermOf a) = a := by
  ext ⟨p, q⟩
  simp [hermOf, hermCoord]

lemma hermOf_hermCoord {M : Matrix ι ι ℂ} (hM : M.IsHermitian) : hermOf (hermCoord M) = M := by
  ext p q
  have h := hM.apply p q
  have hr := congrArg Complex.re h
  have hi := congrArg Complex.im h
  simp only [Complex.star_def, Complex.conj_re, Complex.conj_im] at hr hi
  apply Complex.ext <;> simp [hermOf, hermCoord] <;> linarith

lemma norm_hermOf_apply_le (a : ι × ι → ℝ) (p q : ι) : ‖hermOf a p q‖ ≤ 2 * (|a (p, q)| + |a (q, p)|) := by
  have h1 := norm_add_le ((a (p, q) + a (q, p) : ℝ) : ℂ) (((a (p, q) - a (q, p) : ℝ) : ℂ) * Complex.I)
  rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs] at h1
  have h2 := abs_add_le (a (p, q)) (a (q, p))
  have h3 := abs_sub (a (p, q)) (a (q, p))
  unfold hermOf
  linarith

/-! ### A Hermitian matrix that vanishes on a two-dimensional space -/

/-- Two independent vectors span vectors `e`, `f` with entries `1, 0` and `0, 1` at some pair of places `i ≠ j`. -/
lemma exists_pair_of_linearIndependent {φ ψ : ι → ℂ} (h : LinearIndependent ℂ ![φ, ψ]) :
    ∃ i j : ι, i ≠ j ∧ ∃ a b c d : ℂ, (a • φ + b • ψ) i = 1 ∧ (a • φ + b • ψ) j = 0 ∧
      (c • φ + d • ψ) i = 0 ∧ (c • φ + d • ψ) j = 1 := by
  obtain ⟨i, j, hD⟩ : ∃ i j, φ i * ψ j - φ j * ψ i ≠ 0 := by
    by_contra! H
    rw [LinearIndependent.pair_iff] at h
    have hφ : φ = 0 := by
      ext i
      refine neg_eq_zero.mp (h (ψ i) (-φ i) ?_).2
      ext j
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
      linear_combination -(H i j)
    exact one_ne_zero (h 1 0 (by simp [hφ])).1
  refine ⟨i, j, ?_, ψ j / (φ i * ψ j - φ j * ψ i), -φ j / (φ i * ψ j - φ j * ψ i),
    -ψ i / (φ i * ψ j - φ j * ψ i), φ i / (φ i * ψ j - φ j * ψ i), ?_, ?_, ?_, ?_⟩
  · rintro rfl
    exact hD (sub_self _)
  all_goals
    rw [Pi.add_apply, Pi.smul_apply, Pi.smul_apply, smul_eq_mul, smul_eq_mul, div_mul_eq_mul_div, div_mul_eq_mul_div,
      ← add_div, div_eq_iff hD]
    ring

variable [DecidableEq ι]

/-- The matrix of `x ↦ x - x i • e - x j • f`. -/
def killPair (i j : ι) (e f : ι → ℂ) : Matrix ι ι ℂ :=
  1 - vecMulVec e (Pi.single i 1) - vecMulVec f (Pi.single j 1)

lemma killPair_apply (i j : ι) (e f : ι → ℂ) (p q : ι) :
    killPair i j e f p q = (if p = q then 1 else 0) - e p * (if q = i then 1 else 0) - f p * (if q = j then 1 else 0) := by
  simp [killPair, vecMulVec_apply, Matrix.one_apply, Pi.single_apply]

lemma killPair_fst {i : ι} (j : ι) {e f : ι → ℂ} (he : e i = 1) (hf : f i = 0) (q : ι) :
    killPair i j e f i q = 0 := by
  simp [killPair_apply, he, hf, eq_comm]

lemma killPair_snd (i : ι) {j : ι} {e f : ι → ℂ} (he : e j = 0) (hf : f j = 1) (q : ι) :
    killPair i j e f j q = 0 := by
  simp [killPair_apply, he, hf, eq_comm]

variable [Fintype ι]

/-- If a Hermitian `A` kills `e` and `f`, then `A = Qᴴ A Q` for `Q x = x - x i • e - x j • f`. -/
lemma eq_conjTranspose_mul_mul {A : Matrix ι ι ℂ} (hA : A.IsHermitian) (i j : ι) {e f : ι → ℂ}
    (he : A *ᵥ e = 0) (hf : A *ᵥ f = 0) : (killPair i j e f)ᴴ * A * killPair i j e f = A := by
  have h : A * killPair i j e f = A := by
    simp [killPair, Matrix.mul_sub, mul_vecMulVec, he, hf]
  have h' : (killPair i j e f)ᴴ * A = A := by
    have := congrArg conjTranspose h
    rwa [conjTranspose_mul, hA.eq] at this
  rw [h', h]

/-- `Qᴴ A Q` does not see the rows and columns `i, j` of `A` if the rows `i, j` of `Q` are zero. -/
lemma conjTranspose_mul_mul_congr {i j : ι} {Q A B : Matrix ι ι ℂ} (hi : ∀ q, Q i q = 0) (hj : ∀ q, Q j q = 0)
    (h : ∀ p q, p ≠ i → p ≠ j → q ≠ i → q ≠ j → A p q = B p q) : Qᴴ * A * Q = Qᴴ * B * Q := by
  ext p q
  simp only [Matrix.mul_apply, conjTranspose_apply]
  refine Finset.sum_congr rfl fun s _ => ?_
  by_cases hs : s = i
  · simp [hs, hi]
  by_cases hs' : s = j
  · simp [hs', hj]
  congr 1
  refine Finset.sum_congr rfl fun r _ => ?_
  by_cases hr : r = i
  · simp [hr, hi]
  by_cases hr' : r = j
  · simp [hr', hj]
  rw [h r s hr hr' hs hs']

/-! ### The degenerate matrices are the image of a hyperplane -/

/-- The vector with entry `1` at `i`, entry `0` at `j`, and entries read from column and row `i` of the array `k` elsewhere. -/
noncomputable def frameVec (i j : ι) (k : ι × ι → ℝ) : ι → ℂ :=
  fun p => if p = i then 1 else if p = j then 0 else (k (p, i) : ℂ) + (k (i, p) : ℂ) * Complex.I

/-- The coordinates of the matrix `X` for which `H c + X - λ` has the vectors `e`, `f` in its kernel and prescribed entries
outside the rows and columns `i, j`. All of these data are read from the array `k`: `λ` at `i, i`, the parameter `c` at
`i, j` and `j, i`. The place `j, j` is not used. -/
noncomputable def crossingMap (H : ℂ → Matrix ι ι ℂ) (i j : ι) (k : ι × ι → ℝ) : ι × ι → ℝ :=
  hermCoord ((k (i, i) : ℂ) • (1 : Matrix ι ι ℂ)
    + (killPair i j (frameVec i j k) (frameVec j i k))ᴴ * hermOf k * killPair i j (frameVec i j k) (frameVec j i k)
    - H ((k (i, j) : ℂ) + (k (j, i) : ℂ) * Complex.I))

omit [Fintype ι] in
lemma differentiable_frameVec [Finite ι] (i j p : ι) : Differentiable ℝ fun k : ι × ι → ℝ => frameVec i j k p := by
  have := Fintype.ofFinite ι
  unfold frameVec
  split_ifs
  · fun_prop
  · fun_prop
  · have h (x : ι × ι) : Differentiable ℝ fun k : ι × ι → ℝ => (k x : ℂ) :=
      Complex.ofRealCLM.differentiable.comp (differentiable_apply x)
    exact (h _).add ((h _).mul_const _)

lemma differentiable_crossingMap {H : ℂ → Matrix ι ι ℂ} (hH : ∀ p q, Differentiable ℝ fun c => H c p q) (i j : ι) :
    Differentiable ℝ (crossingMap H i j) := by
  have h (x : ι × ι) : Differentiable ℝ fun k : ι × ι → ℝ => (k x : ℂ) :=
    Complex.ofRealCLM.differentiable.comp (differentiable_apply x)
  have hQ (p q : ι) : Differentiable ℝ fun k : ι × ι → ℝ => killPair i j (frameVec i j k) (frameVec j i k) p q := by
    simp only [killPair_apply]
    exact ((differentiable_const _).sub ((differentiable_frameVec i j p).mul_const _)).sub
      ((differentiable_frameVec j i p).mul_const _)
  have hS (p q : ι) : Differentiable ℝ fun k : ι × ι → ℝ => hermOf k p q := by
    simp only [hermOf, Complex.ofReal_add, Complex.ofReal_sub]
    exact ((h _).add (h _)).add (((h _).sub (h _)).mul_const _)
  have hM (p q : ι) : Differentiable ℝ fun k : ι × ι → ℝ => ((k (i, i) : ℂ) • (1 : Matrix ι ι ℂ)
      + (killPair i j (frameVec i j k) (frameVec j i k))ᴴ * hermOf k * killPair i j (frameVec i j k) (frameVec j i k)
      - H ((k (i, j) : ℂ) + (k (j, i) : ℂ) * Complex.I)) p q := by
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, Matrix.mul_apply, conjTranspose_apply, smul_eq_mul]
    refine (((h _).mul_const _).add ?_).sub ((hH p q).comp ((h _).add ((h _).mul_const _)))
    refine Differentiable.fun_sum fun s _ => Differentiable.mul (Differentiable.fun_sum fun r _ => ?_) (hQ s q)
    exact ((hQ r p).star).mul (hS r s)
  rw [differentiable_pi]
  rintro ⟨p, q⟩
  simp only [crossingMap, hermCoord, div_eq_mul_inv]
  exact ((Complex.reCLM.differentiable.comp (hM p q)).add (Complex.imCLM.differentiable.comp (hM p q))).mul_const _

/-- If `H c + X` has a degenerate eigenvalue, then the coordinates of `X` are in the image of a hyperplane under one of the
maps `crossingMap H i j`. -/
lemma mem_image_crossingMap {H : ℂ → Matrix ι ι ℂ} (hH : ∀ c, (H c).IsHermitian) {a : ι × ι → ℝ} {c : ℂ} {l : ℝ}
    {φ ψ : ι → ℂ} (hφ : (H c + hermOf a) *ᵥ φ = (l : ℂ) • φ) (hψ : (H c + hermOf a) *ᵥ ψ = (l : ℂ) • ψ)
    (hind : LinearIndependent ℂ ![φ, ψ]) : ∃ i j, a ∈ crossingMap H i j '' {k | k (j, j) = 0} := by
  obtain ⟨i, j, hij, x, y, z, w, hei, hej, hfi, hfj⟩ := exists_pair_of_linearIndependent hind
  set e := x • φ + y • ψ with he
  set f := z • φ + w • ψ with hf
  set A : Matrix ι ι ℂ := H c + hermOf a - (l : ℂ) • 1 with hAdef
  have hA : A.IsHermitian := by
    refine ((hH c).add (hermOf_isHermitian a)).sub ?_
    rw [IsHermitian, conjTranspose_smul, conjTranspose_one, Complex.star_def, Complex.conj_ofReal]
  have hAφ : A *ᵥ φ = 0 := by rw [hAdef, sub_mulVec, hφ, smul_mulVec, one_mulVec, sub_self]
  have hAψ : A *ᵥ ψ = 0 := by rw [hAdef, sub_mulVec, hψ, smul_mulVec, one_mulVec, sub_self]
  have hAe : A *ᵥ e = 0 := by simp [he, mulVec_add, mulVec_smul, hAφ, hAψ]
  have hAf : A *ᵥ f = 0 := by simp [hf, mulVec_add, mulVec_smul, hAφ, hAψ]
  let k : ι × ι → ℝ := fun p =>
    if p.1 = i then (if p.2 = i then l else if p.2 = j then c.re else (e p.2).im)
    else if p.1 = j then (if p.2 = i then c.im else if p.2 = j then 0 else (f p.2).im)
    else if p.2 = i then (e p.1).re else if p.2 = j then (f p.1).re else hermCoord A p
  have hke : frameVec i j k = e := by
    ext p
    by_cases hp : p = i
    · simp [frameVec, hp, hei]
    by_cases hp' : p = j
    · simp [frameVec, hp', hej, hij.symm]
    · simp [frameVec, k, hp, hp', Complex.re_add_im]
  have hkf : frameVec j i k = f := by
    ext p
    by_cases hp : p = i
    · simp [frameVec, hp, hfi, hij]
    by_cases hp' : p = j
    · simp [frameVec, hp', hfj]
    · simp [frameVec, k, hp, hp', hij.symm, Complex.re_add_im]
  have hkA (p q : ι) (h1 : p ≠ i) (h2 : p ≠ j) (h3 : q ≠ i) (h4 : q ≠ j) : hermOf k p q = A p q := by
    rw [← hermOf_hermCoord hA]
    simp [hermOf, k, h1, h2, h3, h4]
  have hkl : k (i, i) = l := by simp [k]
  have hkc : (k (i, j) : ℂ) + (k (j, i) : ℂ) * Complex.I = c := by simp [k, hij.symm, Complex.re_add_im]
  refine ⟨i, j, k, by simp [k, hij.symm], ?_⟩
  rw [crossingMap, hke, hkf, hkl, hkc,
    conjTranspose_mul_mul_congr (killPair_fst j hei hfi) (killPair_snd i hej hfj) hkA,
    eq_conjTranspose_mul_mul hA i j hAe hAf, hAdef]
  rw [show (l : ℂ) • (1 : Matrix ι ι ℂ) + (H c + hermOf a - (l : ℂ) • 1) - H c = hermOf a by abel, hermCoord_hermOf]

/-! ### The main statements -/

/-- Von Neumann and Wigner, for almost every shift. Let `H c` be Hermitian and differentiable in the two real parameters
`c.re`, `c.im`. For almost every Hermitian matrix `X` (Lebesgue measure on its `n²` real coordinates) every eigenvalue of
every `H c + X` is simple: two eigenvectors for the same eigenvalue are linearly dependent. -/
theorem ae_no_crossing {H : ℂ → Matrix ι ι ℂ} (hH : ∀ c, (H c).IsHermitian)
    (hd : ∀ i j, Differentiable ℝ fun c => H c i j) :
    ∀ᵐ a : ι × ι → ℝ, ∀ (c : ℂ) (l : ℝ) (φ ψ : ι → ℂ), (H c + hermOf a) *ᵥ φ = (l : ℂ) • φ →
      (H c + hermOf a) *ᵥ ψ = (l : ℂ) • ψ → ¬ LinearIndependent ℂ ![φ, ψ] := by
  have h0 (i j : ι) : volume (crossingMap H i j '' {k | k (j, j) = 0}) = 0 :=
    addHaar_image_eq_zero_of_differentiableOn_of_addHaar_eq_zero volume
      (differentiable_crossingMap hd i j).differentiableOn (Measure.pi_hyperplane _ (j, j) 0)
  have h1 : ∀ᵐ a : ι × ι → ℝ, ∀ i j, a ∉ crossingMap H i j '' {k | k (j, j) = 0} :=
    ae_all_iff.mpr fun i => ae_all_iff.mpr fun j => measure_eq_zero_iff_ae_notMem.mp (h0 i j)
  filter_upwards [h1] with a ha c l φ ψ hφ hψ hind
  obtain ⟨i, j, hm⟩ := mem_image_crossingMap hH hφ hψ hind
  exact ha i j hm

/-- Von Neumann and Wigner. Let `H c` be a Hermitian matrix that depends differentiably on two real parameters, the real and
the imaginary part of `c`. For every `ε > 0` there is a constant Hermitian matrix `X` with all entries smaller than `ε` such
that no `H c + X` has a degenerate eigenvalue: for every `c` and every real `l`, two solutions of `(H c + X) φ = l φ` are
linearly dependent. -/
theorem exists_small_shift_no_crossing {H : ℂ → Matrix ι ι ℂ} (hH : ∀ c, (H c).IsHermitian)
    (hd : ∀ i j, Differentiable ℝ fun c => H c i j) {ε : ℝ} (hε : 0 < ε) :
    ∃ X : Matrix ι ι ℂ, X.IsHermitian ∧ (∀ i j, ‖X i j‖ < ε) ∧
      ∀ (c : ℂ) (l : ℝ) (φ ψ : ι → ℂ), (H c + X) *ᵥ φ = (l : ℂ) • φ → (H c + X) *ᵥ ψ = (l : ℂ) • ψ →
        ¬ LinearIndependent ℂ ![φ, ψ] := by
  obtain ⟨a, ha, hsmall⟩ := (Measure.dense_of_ae (ae_no_crossing hH hd)).exists_dist_lt 0 (by positivity : 0 < ε / 4)
  refine ⟨hermOf a, hermOf_isHermitian a, fun i j => ?_, ha⟩
  rw [dist_zero_left] at hsmall
  have h (x : ι × ι) : |a x| < ε / 4 := (norm_le_pi_norm a x).trans_lt hsmall
  have := norm_hermOf_apply_le a i j
  linarith [h (i, j), h (j, i)]

/-- The same in terms of the list of eigenvalues: after an arbitrarily small constant Hermitian shift, the `n` eigenvalues of
`H c + X` are pairwise different for every `c`. -/
theorem exists_small_shift_injective_eigenvalues {H : ℂ → Matrix ι ι ℂ} (hH : ∀ c, (H c).IsHermitian)
    (hd : ∀ i j, Differentiable ℝ fun c => H c i j) {ε : ℝ} (hε : 0 < ε) :
    ∃ (X : Matrix ι ι ℂ) (hX : X.IsHermitian), (∀ i j, ‖X i j‖ < ε) ∧
      ∀ c, Function.Injective ((hH c).add hX).eigenvalues := by
  obtain ⟨X, hX, hs, h⟩ := exists_small_shift_no_crossing hH hd hε
  refine ⟨X, hX, hs, fun c p q hpq => ?_⟩
  by_contra hne
  set hY := (hH c).add hX
  refine h c (hY.eigenvalues p) _ _ (hY.mulVec_eigenvectorBasis p) (hpq ▸ hY.mulVec_eigenvectorBasis q) ?_
  have := hY.eigenvectorBasis.toBasis.linearIndependent.comp ![p, q] (by
    intro x y; fin_cases x <;> fin_cases y <;> simp [hne, Ne.symm hne])
  convert this.map' (WithLp.linearEquiv 2 ℂ (ι → ℂ)).toLinearMap (LinearEquiv.ker _) using 1
  ext x : 1
  fin_cases x <;> simp

end ConvexRoofs
