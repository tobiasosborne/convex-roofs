import ConvexRoofs.Urns.Spin

/-!
# Chords through a point of the ball, and one ensemble for all variances

The pure states of a qubit are the points of the unit sphere (their Bloch vectors), and the states are the points of the ball.
Take a point `r` in the ball and a line through it. It meets the sphere at `r + t₁ w` and `r + t₂ w`, and `t₁ t₂ = |r|² - 1` whatever
the direction `w`: the power of the point `r`. So the two ends, with the probabilities that give the mean `r`, have the variance
`1 - |r|²` along the line, for every line. A random choice of the line then gives every shape of covariance matrix, with
the trace `1 - |r|²` always the same (`covariance_iff`).

`N` bosons with the one-particle density `ρ` have a covariance matrix of trace `1 - |r|² + 2/N`, by the spin identity. Scaled down, it
belongs to an ensemble of `ρ`. This gives the main theorem, `IsBose.exists_chord_ensemble`: one ensemble of `ρ` whose variances are those of the bosons,
for all observables at once, up to one common factor.

The same chords give the convex roof of a quadratic cost, `roof_quadratic`.
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

/-! ### Bloch vectors -/

section bloch

variable {ρ A : Matrix (Fin 2) (Fin 2) ℂ}

/-- A Hermitian 2×2 matrix is a combination of `1` and the Pauli matrices; the coefficients are half its trace and half
its Bloch vector. -/
lemma eq_one_add_pauli (hA : A.IsHermitian) :
    A = ((A.trace.re / 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) + ∑ a, ((bloch A a / 2 : ℝ) : ℂ) • pauli a := by
  have h00 := congrArg Complex.im (hA.apply 0 0)
  have h11 := congrArg Complex.im (hA.apply 1 1)
  have h01r := congrArg Complex.re (hA.apply 0 1)
  have h01i := congrArg Complex.im (hA.apply 0 1)
  simp only [Complex.star_def, Complex.conj_im, Complex.conj_re] at h00 h11 h01r h01i
  ext i j
  apply Complex.ext <;> fin_cases i <;> fin_cases j <;>
    simp [bloch, mean, pauli, Fin.sum_univ_three, Matrix.trace, Matrix.mul_apply] <;> linarith

/-- A state of a qubit is determined by its Bloch vector. -/
theorem eq_of_bloch_eq {ρ' : Matrix (Fin 2) (Fin 2) ℂ} (hρ : ρ.IsHermitian) (h1 : ρ.trace = 1)
    (hρ' : ρ'.IsHermitian) (h1' : ρ'.trace = 1) (h : bloch ρ = bloch ρ') : ρ = ρ' := by
  rw [eq_one_add_pauli hρ, eq_one_add_pauli hρ', h1, h1', h]

lemma expval_pauli_explicit (ψ : Fin 2 → ℂ) :
    expval (pauli 0) ψ = 2 * ((ψ 0).re * (ψ 1).re + (ψ 0).im * (ψ 1).im) ∧
    expval (pauli 1) ψ = 2 * ((ψ 0).re * (ψ 1).im - (ψ 0).im * (ψ 1).re) ∧
    expval (pauli 2) ψ = (ψ 0).re ^ 2 + (ψ 0).im ^ 2 - (ψ 1).re ^ 2 - (ψ 1).im ^ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> simp [expval, pauli, dotProduct, mulVec, Fin.sum_univ_two] <;> ring

lemma normSq_explicit (ψ : Fin 2 → ℂ) :
    normSq ψ = (ψ 0).re ^ 2 + (ψ 0).im ^ 2 + (ψ 1).re ^ 2 + (ψ 1).im ^ 2 := by
  simp only [normSq, Fin.sum_univ_two, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]; ring

/-- The Bloch vector of `|ψ⟩⟨ψ|` has the length `⟨ψ|ψ⟩`: pure states lie on the sphere. -/
theorem sum_expval_pauli_sq (ψ : Fin 2 → ℂ) : ∑ a, expval (pauli a) ψ ^ 2 = normSq ψ ^ 2 := by
  obtain ⟨h0, h1, h2⟩ := expval_pauli_explicit ψ
  rw [Fin.sum_univ_three, h0, h1, h2, normSq_explicit]; ring

/-- Every point of the unit sphere is the Bloch vector of a unit vector of `ℂ²`. -/
theorem exists_expval_pauli_eq {v : Fin 3 → ℝ} (hv : ∑ a, v a ^ 2 = 1) :
    ∃ ψ : Fin 2 → ℂ, normSq ψ = 1 ∧ ∀ a, expval (pauli a) ψ = v a := by
  rw [Fin.sum_univ_three] at hv
  suffices h : ∃ ψ : Fin 2 → ℂ, normSq ψ = 1 ∧ expval (pauli 0) ψ = v 0 ∧ expval (pauli 1) ψ = v 1 ∧
      expval (pauli 2) ψ = v 2 by
    obtain ⟨ψ, h, h0, h1, h2⟩ := h
    exact ⟨ψ, h, fun a => match a with | 0 => h0 | 1 => h1 | 2 => h2⟩
  have hz : -1 ≤ v 2 := by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1)]
  rcases hz.eq_or_lt with hz | hz
  · have h0 : v 0 = 0 := by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1)]
    have h1 : v 1 = 0 := by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1)]
    refine ⟨![0, 1], ?_⟩
    obtain ⟨e0, e1, e2⟩ := expval_pauli_explicit ![0, 1]
    rw [e0, e1, e2, normSq_explicit, h0, h1, ← hz]
    simp
  · set s := √(2 * (1 + v 2)) with hs
    have hs0 : 0 < s := Real.sqrt_pos.mpr (by linarith)
    have hs2 : s ^ 2 = 2 * (1 + v 2) := Real.sq_sqrt (by linarith)
    let ψ : Fin 2 → ℂ := ![⟨s / 2, 0⟩, ⟨v 0 / s, v 1 / s⟩]
    refine ⟨ψ, ?_⟩
    obtain ⟨e0, e1, e2⟩ := expval_pauli_explicit ψ
    have h3 : (v 0 / s) ^ 2 + (v 1 / s) ^ 2 = (1 - v 2) / 2 := by
      field_simp
      rw [hs2]; linarith
    rw [e0, e1, e2, normSq_explicit]
    simp only [ψ, cons_val_zero, cons_val_one]
    refine ⟨?_, ?_, ?_, ?_⟩
    · linarith
    · field_simp; ring
    · field_simp; ring
    · linarith

/-- The mean of a Hermitian matrix in a vector, through the Bloch vector. -/
lemma expval_eq (hA : A.IsHermitian) (ψ : Fin 2 → ℂ) :
    expval A ψ = A.trace.re / 2 * normSq ψ + ∑ a, bloch A a / 2 * expval (pauli a) ψ := by
  have h (c : ℝ) (B : Matrix (Fin 2) (Fin 2) ℂ) : expval ((c : ℂ) • B) ψ = c * expval B ψ := by
    rw [expval, smul_mulVec, dotProduct_smul, smul_eq_mul, Complex.re_ofReal_mul, expval]
  have h' (B C : Matrix (Fin 2) (Fin 2) ℂ) : expval (B + C) ψ = expval B ψ + expval C ψ := by
    rw [expval, add_mulVec, dotProduct_add, Complex.add_re, expval, expval]
  have h1 : expval 1 ψ = normSq ψ := by
    simp [expval, normSq_explicit, dotProduct, Fin.sum_univ_two]; ring
  conv_lhs => rw [eq_one_add_pauli hA]
  simp only [Fin.sum_univ_three, h', h, h1]

/-- The Bloch vector of a state lies in the unit ball. -/
lemma sum_bloch_sq_le (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) : ∑ a, bloch ρ a ^ 2 ≤ 1 := by
  have h := hρ.det_nonneg
  rw [eq_one_add_pauli hρ.1, h1, det_fin_two] at h
  have h := (Complex.le_def.mp h).1
  simp [pauli, Fin.sum_univ_three] at h
  rw [Fin.sum_univ_three]
  nlinarith

end bloch

/-! ### Ensembles of a state of a qubit -/

section ensembles

variable {κ : Type*} [Fintype κ]

/-- The covariance matrix of the Bloch vector over an ensemble: `E x_a x_b - (E x_a) (E x_b)`, where the unit vector `ψ k` is drawn with
probability `p k` and `x` is its Bloch vector. -/
noncomputable def blochCov (p : κ → ℝ) (ψ : κ → Fin 2 → ℂ) : Matrix (Fin 3) (Fin 3) ℝ := fun a b =>
  ∑ k, p k * (expval (pauli a) (ψ k) * expval (pauli b) (ψ k)) -
    (∑ k, p k * expval (pauli a) (ψ k)) * ∑ k, p k * expval (pauli b) (ψ k)

lemma mean_mixture {ι : Type*} [Fintype ι] (p : κ → ℝ) (ψ : κ → ι → ℂ) (A : Matrix ι ι ℂ) :
    mean (∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k))) A = ∑ k, p k * expval A (ψ k) := by
  simp only [mean, Matrix.sum_mul, trace_sum, Complex.re_sum, smul_mul, trace_smul, smul_eq_mul, Complex.re_ofReal_mul]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [trace_mul_comm, mul_vecMulVec, trace_vecMulVec, dotProduct_comm, expval]

lemma trace_mixture {p : κ → ℝ} {ψ : κ → Fin 2 → ℂ} (hψ : ∀ k, normSq (ψ k) = 1) :
    (∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k))).trace = ((∑ k, p k : ℝ) : ℂ) := by
  have h (k : κ) : (vecMulVec (ψ k) (star (ψ k))).trace = 1 := by
    rw [trace_vecMulVec, ← Complex.ofReal_one, ← hψ k]
    simp [normSq, dotProduct, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  simp [trace_sum, trace_smul, h]

/-- An ensemble with total probability one prepares `ρ` if it has the right mean Bloch vector. -/
lemma mixture_eq {p : κ → ℝ} {ψ : κ → Fin 2 → ℂ} (hp : ∑ k, p k = 1) (hψ : ∀ k, normSq (ψ k) = 1)
    {ρ : Matrix (Fin 2) (Fin 2) ℂ} (hρ : ρ.IsHermitian) (h1 : ρ.trace = 1)
    (h : ∀ a, ∑ k, p k * expval (pauli a) (ψ k) = bloch ρ a) :
    ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = ρ := by
  refine eq_of_bloch_eq ?_ ?_ hρ h1 (funext fun a => ?_)
  · rw [Matrix.IsHermitian, conjTranspose_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [conjTranspose_smul, (posSemidef_vecMulVec_self_star (ψ k)).1.eq]
    simp
  · rw [trace_mixture hψ, hp, Complex.ofReal_one]
  · rw [bloch, mean_mixture, h]

/-- The variance of the numbers `⟨ψ|A|ψ⟩` over an ensemble is a quadratic form in the covariance matrix. -/
lemma variance_expval {p : κ → ℝ} {ψ : κ → Fin 2 → ℂ} (hp : ∑ k, p k = 1) (hψ : ∀ k, normSq (ψ k) = 1)
    {A : Matrix (Fin 2) (Fin 2) ℂ} (hA : A.IsHermitian) :
    ∑ k, p k * expval A (ψ k) ^ 2 - (∑ k, p k * expval A (ψ k)) ^ 2 =
      ∑ a, ∑ b, bloch A a / 2 * (bloch A b / 2) * blochCov p ψ a b := by
  set c := A.trace.re / 2
  set b := fun a => bloch A a / 2 with hb
  have h1 (k : κ) : expval A (ψ k) = c + ∑ a, b a * expval (pauli a) (ψ k) := by rw [expval_eq hA, hψ, mul_one]
  have h2 : ∑ k, p k * expval A (ψ k) = c + ∑ a, b a * ∑ k, p k * expval (pauli a) (ψ k) := by
    simp only [h1, mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hp, one_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    simp only [mul_left_comm]
  have h3 : ∑ k, p k * expval A (ψ k) ^ 2 = c ^ 2 + 2 * c * ∑ a, b a * ∑ k, p k * expval (pauli a) (ψ k) +
      ∑ a, ∑ a', b a * b a' * ∑ k, p k * (expval (pauli a) (ψ k) * expval (pauli a') (ψ k)) := by
    have h4 (k : κ) : p k * expval A (ψ k) ^ 2 = p k * c ^ 2 + 2 * c * ∑ a, b a * (p k * expval (pauli a) (ψ k)) +
        ∑ a, ∑ a', b a * b a' * (p k * (expval (pauli a) (ψ k) * expval (pauli a') (ψ k))) := by
      rw [h1]; simp only [Fin.sum_univ_three]; ring
    simp only [h4, Finset.sum_add_distrib, ← Finset.sum_mul, hp, one_mul, ← Finset.mul_sum]
    congr 1
    · rw [Finset.sum_comm]; simp only [← Finset.mul_sum]
    · rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.sum_comm]; simp only [← Finset.mul_sum]
  rw [h2, h3]
  simp only [blochCov, Fin.sum_univ_three]
  ring

/-- In every ensemble of unit vectors the covariance matrix of the Bloch vector is positive semidefinite. -/
lemma blochCov_posSemidef {p : κ → ℝ} (h0 : ∀ k, 0 ≤ p k) (hp : ∑ k, p k = 1) (ψ : κ → Fin 2 → ℂ) :
    (blochCov p ψ).PosSemidef := by
  set m := fun a => ∑ k, p k * expval (pauli a) (ψ k) with hm
  have h : blochCov p ψ = ∑ k, p k • vecMulVec (fun a => expval (pauli a) (ψ k) - m a)
      (star fun a => expval (pauli a) (ψ k) - m a) := by
    ext a b
    have h1 (k : κ) : p k * ((expval (pauli a) (ψ k) - m a) * (expval (pauli b) (ψ k) - m b)) =
        p k * (expval (pauli a) (ψ k) * expval (pauli b) (ψ k)) - p k * expval (pauli a) (ψ k) * m b -
          p k * expval (pauli b) (ψ k) * m a + p k * (m a * m b) := by ring
    simp only [Matrix.sum_apply, Matrix.smul_apply, vecMulVec_apply, star_trivial, smul_eq_mul, h1, Finset.sum_add_distrib,
      Finset.sum_sub_distrib, ← Finset.sum_mul, hp]
    simp only [blochCov, hm]
    ring
  rw [h]
  exact posSemidef_sum _ fun k _ => (posSemidef_vecMulVec_self_star _).smul (h0 k)

/-- The trace of the covariance matrix is `1 - |r|²`, because pure states lie on the sphere. -/
lemma blochCov_trace {p : κ → ℝ} (hp : ∑ k, p k = 1) {ψ : κ → Fin 2 → ℂ} (hψ : ∀ k, normSq (ψ k) = 1) :
    (blochCov p ψ).trace = 1 - ∑ a, (∑ k, p k * expval (pauli a) (ψ k)) ^ 2 := by
  have h : ∑ a, ∑ k, p k * (expval (pauli a) (ψ k) * expval (pauli a) (ψ k)) = 1 := by
    rw [Finset.sum_comm]
    simp only [← Finset.mul_sum, ← pow_two, sum_expval_pauli_sq, hψ, one_pow, mul_one, hp]
  simp only [Matrix.trace, diag_apply, blochCov, Finset.sum_sub_distrib, h, pow_two]

end ensembles

/-! ### Chords -/

section chords

/-- **The chord through `r` along `w`.** The line `r + t w`, `|w| = 1`, meets the unit sphere at two parameters `t 0`, `t 1`. With the
probabilities `q 0`, `q 1` that make the mean of `t` zero, the variance of `t` is `1 - |r|²` for every direction `w`. -/
lemma exists_chord {r w : Fin 3 → ℝ} (hr : ∑ a, r a ^ 2 ≤ 1) (hw : ∑ a, w a ^ 2 = 1) :
    ∃ q t : Fin 2 → ℝ, (∀ j, 0 ≤ q j) ∧ ∑ j, q j = 1 ∧ ∑ j, q j * t j = 0 ∧
      ∑ j, q j * t j ^ 2 = 1 - ∑ a, r a ^ 2 ∧ ∀ j, ∑ a, (r a + t j * w a) ^ 2 = 1 := by
  set u := 1 - ∑ a, r a ^ 2 with hu
  set b := ∑ a, r a * w a with hb
  have hexp (t : ℝ) : ∑ a, (r a + t * w a) ^ 2 = 1 - u + 2 * t * b + t ^ 2 := by
    have : ∑ a, (r a + t * w a) ^ 2 = ∑ a, r a ^ 2 + 2 * t * b + t ^ 2 * ∑ a, w a ^ 2 := by
      simp only [hb, Fin.sum_univ_three]; ring
    rw [this, hw, hu]; ring
  have hu0 : 0 ≤ u := by linarith
  rcases hu0.eq_or_lt with h0 | h0
  · refine ⟨![1, 0], ![0, 0], ?_, ?_, ?_, ?_, ?_⟩
    · intro j; fin_cases j <;> simp
    · simp
    · simp
    · simp [← h0]
    · intro j; rw [hexp, ← h0]; fin_cases j <;> simp
  · set d := √(b ^ 2 + u) with hd
    have hd2 : d ^ 2 = b ^ 2 + u := Real.sq_sqrt (by positivity)
    have hdb : |b| < d := Real.lt_sqrt_of_sq_lt (by rw [sq_abs]; linarith)
    obtain ⟨h1, h2⟩ := abs_lt.mp hdb
    have hd0 : 0 < d := (abs_nonneg b).trans_lt hdb
    refine ⟨![(d + b) / (2 * d), (d - b) / (2 * d)], ![-b + d, -b - d], ?_, ?_, ?_, ?_, ?_⟩
    · intro j; fin_cases j
      · exact div_nonneg (by linarith) (by linarith)
      · exact div_nonneg (by linarith) (by linarith)
    · simp only [Fin.sum_univ_two, cons_val_zero, cons_val_one]; field_simp; ring
    · simp only [Fin.sum_univ_two, cons_val_zero, cons_val_one]; field_simp; ring
    · simp only [Fin.sum_univ_two, cons_val_zero, cons_val_one]
      have : u = d ^ 2 - b ^ 2 := by linarith
      rw [this]; field_simp; ring
    · intro j; rw [hexp]
      fin_cases j <;> simp <;> nlinarith

/-- The eigenvectors of a real symmetric matrix, as vectors of length one, resolve the matrix: `K = ∑ i, λ_i w_i w_iᵀ`. -/
lemma exists_eigen {n : Type*} [Fintype n] [DecidableEq n] {K : Matrix n n ℝ} (hK : K.IsHermitian) :
    ∃ w : n → n → ℝ, (∀ i, ∑ a, w i a ^ 2 = 1) ∧ (∀ a b, ∑ i, w i a * w i b = (1 : Matrix n n ℝ) a b) ∧
      (∀ i, K *ᵥ w i = hK.eigenvalues i • w i) ∧ ∀ a b, K a b = ∑ i, hK.eigenvalues i * (w i a * w i b) := by
  have hU := hK.eigenvectorUnitary.2
  refine ⟨fun i a => hK.eigenvectorBasis i a, fun i => ?_, fun a b => ?_, fun i => hK.mulVec_eigenvectorBasis i, fun a b => ?_⟩
  · have := congrFun (congrFun (mem_unitaryGroup_iff'.mp hU) i) i
    simpa [Matrix.mul_apply, star_apply, pow_two] using this
  · have := congrFun (congrFun (mem_unitaryGroup_iff.mp hU) a) b
    simpa [Matrix.mul_apply, star_apply] using this
  · conv_lhs => rw [hK.spectral_theorem]
    rw [Unitary.conjStarAlgAut_apply, Matrix.mul_apply]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [mul_diagonal, star_apply]
    simp; ring

/-- **Chords give every covariance.** Let `r` be a point of the unit ball and `P` a real positive semidefinite 3×3 matrix with trace
`1 - |r|²`. Then six unit vectors of `ℂ²`, with suitable probabilities, have the mean Bloch vector `r` and the covariance matrix `P`.
They are the ends of three chords through `r`, along the eigenvectors of `P`; a chord is chosen with probability eigenvalue over trace.
Node `ln-urns`. -/
theorem exists_blochCov_eq {r : Fin 3 → ℝ} (hr : ∑ a, r a ^ 2 ≤ 1) {P : Matrix (Fin 3) (Fin 3) ℝ} (hP : P.PosSemidef)
    (htr : P.trace = 1 - ∑ a, r a ^ 2) :
    ∃ (p : Fin 3 × Fin 2 → ℝ) (ψ : Fin 3 × Fin 2 → Fin 2 → ℂ), (∀ k, 0 ≤ p k) ∧ ∑ k, p k = 1 ∧ (∀ k, normSq (ψ k) = 1) ∧
      (∀ a, ∑ k, p k * expval (pauli a) (ψ k) = r a) ∧ blochCov p ψ = P := by
  obtain ⟨w, hw, -, -, hPw⟩ := exists_eigen hP.1
  set l := hP.1.eigenvalues
  have hl (i : Fin 3) : 0 ≤ l i := hP.eigenvalues_nonneg i
  set u := 1 - ∑ a, r a ^ 2 with hu
  have hlu : ∑ i, l i = u := by rw [← htr, hP.1.trace_eq_sum_eigenvalues]; simp [l]
  obtain ⟨m, hm0, hm1, hmu⟩ : ∃ m : Fin 3 → ℝ, (∀ i, 0 ≤ m i) ∧ ∑ i, m i = 1 ∧ ∀ i, m i * u = l i := by
    rcases eq_or_ne u 0 with h0 | h0
    · refine ⟨fun _ => 1 / 3, fun _ => by norm_num, by norm_num, fun i => ?_⟩
      rw [h0] at hlu
      rw [h0, mul_zero, ((Finset.sum_eq_zero_iff_of_nonneg fun i _ => hl i).mp hlu) i (Finset.mem_univ i)]
    · refine ⟨fun i => l i / u, fun i => div_nonneg (hl i) (by linarith), ?_, fun i => div_mul_cancel₀ _ h0⟩
      rw [← Finset.sum_div, hlu, div_self h0]
  choose q t hq0 hq1 hqt hqt2 hs using fun i => exists_chord hr (hw i)
  choose ψ hψ hψv using fun (i : Fin 3) (j : Fin 2) => exists_expval_pauli_eq (hs i j)
  have hmean (a : Fin 3) : ∑ k : Fin 3 × Fin 2, m k.1 * q k.1 k.2 * expval (pauli a) (ψ k.1 k.2) = r a := by
    rw [Fintype.sum_prod_type]
    have h (i : Fin 3) : ∑ j, m i * q i j * expval (pauli a) (ψ i j) = m i * r a := by
      have : ∑ j, m i * q i j * expval (pauli a) (ψ i j) = m i * (r a * ∑ j, q i j + w i a * ∑ j, q i j * t i j) := by
        simp only [hψv, Fin.sum_univ_two]; ring
      rw [this, hq1, hqt]; ring
    simp only [h, ← Finset.sum_mul, hm1, one_mul]
  refine ⟨fun k => m k.1 * q k.1 k.2, fun k => ψ k.1 k.2, fun k => mul_nonneg (hm0 _) (hq0 _ _), ?_, fun k => hψ _ _, hmean, ?_⟩
  · rw [Fintype.sum_prod_type]
    simp only [← Finset.mul_sum, hq1, mul_one, hm1]
  · ext a b
    rw [blochCov, hmean, hmean, Fintype.sum_prod_type]
    have h (i : Fin 3) : ∑ j, m i * q i j * (expval (pauli a) (ψ i j) * expval (pauli b) (ψ i j)) =
        m i * (r a * r b) + l i * (w i a * w i b) := by
      have : ∑ j, m i * q i j * (expval (pauli a) (ψ i j) * expval (pauli b) (ψ i j)) =
          m i * (r a * r b * ∑ j, q i j + (r a * w i b + r b * w i a) * ∑ j, q i j * t i j +
            w i a * w i b * ∑ j, q i j * t i j ^ 2) := by
        simp only [hψv, Fin.sum_univ_two]; ring
      rw [this, hq1, hqt, hqt2, ← hu, ← hmu]; ring
    simp only [h, Finset.sum_add_distrib, ← Finset.sum_mul, hm1, one_mul, add_sub_cancel_left, ← hPw]

/-- **Which covariances occur.** Let `ρ` be a state of a qubit with Bloch vector `r`. The covariance matrices of the Bloch vector over the
ensembles of `ρ` (finitely many unit vectors `ψ k` with probabilities `p k` and `∑ p k |ψ k⟩⟨ψ k| = ρ`) are exactly
the real positive semidefinite 3×3 matrices of trace `1 - |r|²`. Six vectors are enough. Node `ln-urns`. -/
theorem covariance_iff {ρ : Matrix (Fin 2) (Fin 2) ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) (P : Matrix (Fin 3) (Fin 3) ℝ) :
    (∃ (n : ℕ) (p : Fin n → ℝ) (ψ : Fin n → Fin 2 → ℂ), (∀ k, 0 ≤ p k) ∧ (∀ k, normSq (ψ k) = 1) ∧
      ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = ρ ∧ blochCov p ψ = P) ↔
    P.PosSemidef ∧ P.trace = 1 - ∑ a, bloch ρ a ^ 2 := by
  constructor
  · rintro ⟨n, p, ψ, h0, hψ, rfl, rfl⟩
    have hp : ∑ k, p k = 1 := by rw [trace_mixture hψ] at h1; exact_mod_cast h1
    refine ⟨blochCov_posSemidef h0 hp ψ, ?_⟩
    simp only [blochCov_trace hp hψ, bloch, mean_mixture]
  · rintro ⟨hP, htr⟩
    obtain ⟨p, ψ, h0, hp, hψ, hm, hc⟩ := exists_blochCov_eq (sum_bloch_sq_le hρ h1) hP htr
    let e : Fin (3 * 2) ≃ Fin 3 × Fin 2 := finProdFinEquiv.symm
    refine ⟨3 * 2, p ∘ e, ψ ∘ e, fun k => h0 _, fun k => hψ _, ?_, ?_⟩
    · rw [← mixture_eq hp hψ hρ.1 h1 hm]
      exact Equiv.sum_comp e fun k => (p k : ℂ) • vecMulVec (ψ k) (star (ψ k))
    · rw [← hc]
      ext a b
      simp only [blochCov, Function.comp_apply]
      rw [Equiv.sum_comp e fun k => p k * (expval (pauli a) (ψ k) * expval (pauli b) (ψ k)),
        Equiv.sum_comp e fun k => p k * expval (pauli a) (ψ k), Equiv.sum_comp e fun k => p k * expval (pauli b) (ψ k)]

end chords

/-! ### The bosons and their chord ensemble -/

section bosons

variable {N : ℕ}

/-- The covariance matrix of the averaged Pauli matrices in the state `G`: the real part of `⟨σ̄_a σ̄_b⟩ - ⟨σ̄_a⟩ ⟨σ̄_b⟩`. -/
noncomputable def spinCov (G : Matrix (Fin N → Fin 2) (Fin N → Fin 2) ℂ) : Matrix (Fin 3) (Fin 3) ℝ := fun a b =>
  mean G (avg N (pauli a) * avg N (pauli b)) - mean G (avg N (pauli a)) * mean G (avg N (pauli b))

section mean

variable {κ : Type*} [Fintype κ]

lemma mean_add (G X Y : Matrix κ κ ℂ) : mean G (X + Y) = mean G X + mean G Y := by
  simp [mean, Matrix.mul_add]

lemma mean_smul (G : Matrix κ κ ℂ) (c : ℝ) (X : Matrix κ κ ℂ) : mean G ((c : ℂ) • X) = c * mean G X := by
  simp only [mean, Matrix.mul_smul, trace_smul, smul_eq_mul, Complex.re_ofReal_mul]

/-- For Hermitian matrices `X Y` and `Y X` have the same mean (`mean` is the real part of the trace). -/
lemma mean_mul_comm {G X Y : Matrix κ κ ℂ} (hG : G.IsHermitian) (hX : X.IsHermitian) (hY : Y.IsHermitian) :
    mean G (X * Y) = mean G (Y * X) := by
  have : (G * (Y * X)).trace = star (G * (X * Y)).trace := by
    rw [← trace_conjTranspose, conjTranspose_mul, conjTranspose_mul, hG.eq, hX.eq, hY.eq, trace_mul_comm]
  rw [mean, mean, this, Complex.star_def, Complex.conj_re]

/-- A variance is not negative. -/
lemma variance_nonneg [DecidableEq κ] {G X : Matrix κ κ ℂ} (hG : G.PosSemidef) (h1 : G.trace = 1) (hX : X.IsHermitian) :
    0 ≤ variance G X := by
  set m := mean G X with hm
  set Y := X + ((-m : ℝ) : ℂ) • (1 : Matrix κ κ ℂ) with hY
  have hYh : Y.IsHermitian := by
    rw [Matrix.IsHermitian, hY, conjTranspose_add, conjTranspose_smul, hX.eq, conjTranspose_one]; simp
  have h2 : 0 ≤ mean G (Y * Y) := by
    have h3 := (hG.mul_mul_conjTranspose_same Y).trace_nonneg
    rw [hYh.eq, trace_mul_comm, ← mul_assoc, trace_mul_comm] at h3
    exact (Complex.le_def.mp h3).1
  have h4 : mean G 1 = 1 := by simp [mean, h1]
  have h5 : Y * Y = X * X + ((-m : ℝ) : ℂ) • X + ((-m : ℝ) : ℂ) • X + ((-m : ℝ) : ℂ) • ((-m : ℝ) : ℂ) • (1 : Matrix κ κ ℂ) := by
    simp only [hY, Matrix.add_mul, Matrix.mul_add, smul_mul, Matrix.mul_smul, mul_one, one_mul, smul_add]
    abel
  rw [h5] at h2
  simp only [mean_add, mean_smul, h4, ← hm] at h2
  rw [variance, ← hm]
  linarith

end mean

/-- The variance of an average is a quadratic form in the covariance matrix. -/
lemma variance_avg (hN : N ≠ 0) {G : Matrix (Fin N → Fin 2) (Fin N → Fin 2) ℂ} (h1 : G.trace = 1)
    {A : Matrix (Fin 2) (Fin 2) ℂ} (hA : A.IsHermitian) :
    variance G (avg N A) = ∑ a, ∑ b, bloch A a / 2 * (bloch A b / 2) * spinCov G a b := by
  set c := A.trace.re / 2
  set b := fun a => bloch A a / 2 with hb
  have h4 : mean G 1 = 1 := by simp [mean, h1]
  have h2 : avg N A = (c : ℂ) • 1 + ((b 0 : ℂ) • avg N (pauli 0) + (b 1 : ℂ) • avg N (pauli 1) + (b 2 : ℂ) • avg N (pauli 2)) := by
    conv_lhs => rw [eq_one_add_pauli hA]
    simp only [Fin.sum_univ_three, avg_add, avg_smul, avg_one hN, c, b]
  rw [variance, h2]
  simp only [Matrix.add_mul, Matrix.mul_add, smul_mul, Matrix.mul_smul, mul_one, one_mul, mean_add, mean_smul, h4, spinCov,
    Fin.sum_univ_three]
  ring

lemma spinCov_posSemidef (hN : N ≠ 0) {G : Matrix (Fin N → Fin 2) (Fin N → Fin 2) ℂ} (hG : G.PosSemidef) (h1 : G.trace = 1) :
    (spinCov G).PosSemidef := by
  have hp (a : Fin 3) := avg_isHermitian (N := N) (pauli_isHermitian a)
  refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun v => ?_
  · ext a b
    rw [conjTranspose_apply, star_trivial, spinCov, spinCov, mean_mul_comm hG.1 (hp b) (hp a)]
    ring
  · set A : Matrix (Fin 2) (Fin 2) ℂ := ∑ a, (v a : ℂ) • pauli a with hA
    have hAh : A.IsHermitian := by
      rw [Matrix.IsHermitian, hA, conjTranspose_sum]
      exact Finset.sum_congr rfl fun a _ => by rw [conjTranspose_smul, (pauli_isHermitian a).eq]; simp
    have hbl (a : Fin 3) : bloch A a / 2 = v a := by
      fin_cases a <;> simp [hA, bloch, mean, pauli, Fin.sum_univ_three, Matrix.trace]
    have h := variance_nonneg hG h1 (avg_isHermitian (N := N) hAh)
    rw [variance_avg hN h1 hAh] at h
    simp only [hbl] at h
    convert h using 1
    simp only [dotProduct, mulVec, star_trivial, Fin.sum_univ_three]
    ring

/-- The covariance matrix of `N` bosons has the trace `1 - |r|² + 2/N`, whatever the state. -/
lemma spinCov_trace (hN : N ≠ 0) {G : Matrix (Fin N → Fin 2) (Fin N → Fin 2) ℂ} (hG : IsBose G) :
    (spinCov G).trace = 1 - ∑ a, bloch (density G) a ^ 2 + 2 / N := by
  simp only [Matrix.trace, diag_apply, spinCov, Finset.sum_sub_distrib, hG.sum_mean_avg_pauli_sq hN, bloch, mean_density, pow_two]
  ring

/-- **One ensemble for all variances.** Let `G` be a state of `N` bosons with two states each, whose one-particle density `ρ` is not
pure: its Bloch vector `r` has `|r| < 1`. Then `ρ` is a mixture of (at most six) pure states `ψ k` with probabilities `p k` such
that, for all Hermitian `A` at once, the variance of the average `Ā = (A_1 + ... + A_N)/N` in the state `G` is the variance
of the number `⟨ψ|A|ψ⟩` over the mixture, times the fixed factor `1 + 2/(N (1 - |r|²))`. The ensemble does not depend on `A`. Node `ln-urns`. -/
theorem IsBose.exists_chord_ensemble (hN : N ≠ 0) {G : Matrix (Fin N → Fin 2) (Fin N → Fin 2) ℂ} (hG : IsBose G)
    (hr : ∑ a, bloch (density G) a ^ 2 < 1) :
    ∃ (p : Fin 3 × Fin 2 → ℝ) (ψ : Fin 3 × Fin 2 → Fin 2 → ℂ), (∀ k, 0 ≤ p k) ∧ (∀ k, normSq (ψ k) = 1) ∧
      ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = density G ∧
      ∀ A : Matrix (Fin 2) (Fin 2) ℂ, A.IsHermitian →
        variance G (avg N A) = (1 + 2 / (N * (1 - ∑ a, bloch (density G) a ^ 2))) *
          (∑ k, p k * expval A (ψ k) ^ 2 - (∑ k, p k * expval A (ψ k)) ^ 2) := by
  set u := 1 - ∑ a, bloch (density G) a ^ 2 with hu
  have hu0 : 0 < u := by linarith
  have hN0 : (0 : ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero hN
  have hc0 : 0 < u + 2 / N := by positivity
  have hd : (density G).trace = 1 := by rw [density_trace hN, hG.trace_eq_one]
  obtain ⟨p, ψ, h0, hp, hψ, hm, hC⟩ := exists_blochCov_eq hr.le (P := (u / (u + 2 / N)) • spinCov G)
    ((spinCov_posSemidef hN hG.posSemidef hG.trace_eq_one).smul (by positivity))
    (by rw [trace_smul, spinCov_trace hN hG, ← hu, smul_eq_mul, div_mul_cancel₀ _ hc0.ne'])
  refine ⟨p, ψ, h0, hψ, mixture_eq hp hψ (density_posSemidef hG.posSemidef).1 hd hm, fun A hA => ?_⟩
  rw [variance_expval hp hψ hA, variance_avg hN hG.trace_eq_one hA, hC, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [Matrix.smul_apply, smul_eq_mul]
  field_simp

end bosons

/-! ### The roof of a quadratic cost -/

section quadratic

/-- The quadratic cost on a qubit with matrix `K` and vector `k`: on unit vectors it is `x·Kx + k·x`, with `x` the Bloch vector of `ψ`;
dividing the first term by the squared length makes it a cost for vectors of any length. -/
noncomputable def quadCost (K : Matrix (Fin 3) (Fin 3) ℝ) (k : Fin 3 → ℝ) (ψ : Fin 2 → ℂ) : ℝ :=
  (∑ a, ∑ b, K a b * expval (pauli a) ψ * expval (pauli b) ψ) / normSq ψ + ∑ a, k a * expval (pauli a) ψ

variable {K : Matrix (Fin 3) (Fin 3) ℝ} {k : Fin 3 → ℝ} {l : ℝ}

lemma isCost_quadCost (K : Matrix (Fin 3) (Fin 3) ℝ) (k : Fin 3 → ℝ) : IsCost (quadCost K k) := fun z ψ => by
  simp only [quadCost, isCost_expval _ z ψ, isCost_normSq z ψ]
  rcases eq_or_ne z 0 with rfl | hz
  · simp
  have hz' : ‖z‖ ^ 2 ≠ 0 := by positivity
  have h1 : ∑ a, ∑ b, K a b * (‖z‖ ^ 2 * expval (pauli a) ψ) * (‖z‖ ^ 2 * expval (pauli b) ψ) =
      ‖z‖ ^ 2 * (‖z‖ ^ 2 * ∑ a, ∑ b, K a b * expval (pauli a) ψ * expval (pauli b) ψ) := by
    simp only [Fin.sum_univ_three]; ring
  rw [h1, mul_div_mul_left _ _ hz', mul_div_assoc, mul_add, Finset.mul_sum]
  congr 1
  exact Finset.sum_congr rfl fun a _ => by ring

/-- The tangent at `r`: the cost lies above an expression that is linear in `|ψ⟩⟨ψ|`. -/
lemma tangent_le_quadCost (hl : ∀ v : Fin 3 → ℝ, l * ∑ a, v a ^ 2 ≤ v ⬝ᵥ (K *ᵥ v)) (r : Fin 3 → ℝ) (ψ : Fin 2 → ℂ) :
    (l * (1 + ∑ a, r a ^ 2) - r ⬝ᵥ (K *ᵥ r)) * normSq ψ +
      ∑ a, ((K *ᵥ r) a + (r ᵥ* K) a - 2 * l * r a + k a) * expval (pauli a) ψ ≤ quadCost K k ψ := by
  set n := normSq ψ with hn
  set x := fun a => expval (pauli a) ψ with hx
  have hxn : ∑ a, x a ^ 2 = n ^ 2 := sum_expval_pauli_sq ψ
  rcases (normSq_nonneg ψ).eq_or_lt with h0 | h0
  · have hψ : ψ = 0 := normSq_eq_zero.mp h0.symm
    have hx0 (a : Fin 3) : expval (pauli a) ψ = 0 := by rw [hψ]; exact (isCost_expval _).map_zero
    simp [quadCost, hx0, hn, ← h0]
  · have h := hl fun a => x a - n * r a
    have key : (l * (1 + ∑ a, r a ^ 2) - r ⬝ᵥ (K *ᵥ r)) * n + ∑ a, ((K *ᵥ r) a + (r ᵥ* K) a - 2 * l * r a) * x a ≤
        (∑ a, ∑ b, K a b * x a * x b) / n := by
      rw [le_div_iff₀ h0]
      simp only [dotProduct, mulVec, vecMul, Fin.sum_univ_three] at h hxn ⊢
      linear_combination h - l * hxn
    have h5 : ∑ a, ((K *ᵥ r) a + (r ᵥ* K) a - 2 * l * r a + k a) * x a =
        ∑ a, ((K *ᵥ r) a + (r ᵥ* K) a - 2 * l * r a) * x a + ∑ a, k a * x a := by
      simp only [add_mul _ (k _), Finset.sum_add_distrib]
    rw [quadCost]
    change _ * n + ∑ a, (_ + k a) * x a ≤ (∑ a, ∑ b, K a b * x a * x b) / n + ∑ a, k a * x a
    rw [h5]; linarith

/-- **The convex roof of a quadratic cost on a qubit.** Let the cost of a unit vector be `x·Kx + k·x`, with `x` its Bloch vector, and let `l` be
the least value of `v·Kv` on unit vectors `v`, attained at `w` (for symmetric `K`: its least eigenvalue). Then the roof at
a state `ρ` with Bloch vector `r` is `r·Kr + k·r + (1 - |r|²) l`. The two ends of the chord through `r` along `w` are an optimal
ensemble. Node `ln-urns`. -/
theorem roof_quadratic {ρ : Matrix (Fin 2) (Fin 2) ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1)
    (hl : ∀ v : Fin 3 → ℝ, l * ∑ a, v a ^ 2 ≤ v ⬝ᵥ (K *ᵥ v)) {w : Fin 3 → ℝ} (hw : ∑ a, w a ^ 2 = 1) (hwl : w ⬝ᵥ (K *ᵥ w) = l) :
    roof (quadCost K k) ρ = bloch ρ ⬝ᵥ (K *ᵥ bloch ρ) + k ⬝ᵥ bloch ρ + (1 - ∑ a, bloch ρ a ^ 2) * l := by
  set r := bloch ρ with hr
  apply le_antisymm
  · obtain ⟨p, ψ, h0, hp, hψ, hm, hC⟩ := exists_blochCov_eq (sum_bloch_sq_le hρ h1)
      (P := (1 - ∑ a, r a ^ 2) • vecMulVec w (star w))
      ((posSemidef_vecMulVec_self_star w).smul (by linarith [sum_bloch_sq_le hρ h1]))
      (by rw [trace_smul, trace_vecMulVec]; simp [dotProduct, ← pow_two, hw, hr])
    have hbd (φ : Fin 2 → ℂ) : -((∑ a, |k a| - l) * normSq φ) ≤ quadCost K k φ := by
      have h2 := tangent_le_quadCost (k := k) hl 0 φ
      have h3 (a : Fin 3) : -(|k a| * normSq φ) ≤ k a * expval (pauli a) φ := by
        have h4 : |expval (pauli a) φ| ≤ normSq φ := by
          refine abs_le_of_sq_le_sq ?_ (normSq_nonneg φ)
          rw [← sum_expval_pauli_sq]
          exact Finset.single_le_sum (f := fun a => expval (pauli a) φ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ a)
        have h5 := neg_abs_le (k a * expval (pauli a) φ)
        rw [abs_mul] at h5
        nlinarith [abs_nonneg (k a)]
      have h6 := Finset.sum_le_sum fun a (_ : a ∈ Finset.univ) => h3 a
      rw [Finset.sum_neg_distrib, ← Finset.sum_mul] at h6
      simp at h2
      linarith
    have hs (i : Fin 3 × Fin 2) : ‖((√(p i) : ℝ) : ℂ)‖ ^ 2 = p i := by
      rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (h0 i)]
    have hcov : cov (fun i => ((√(p i) : ℝ) : ℂ) • ψ i) = ρ := by
      rw [← mixture_eq hp hψ hρ.1 h1 hm, cov]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [star_smul, smul_vecMulVec, vecMulVec_smul, smul_smul, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq, hs]
    have hle := roof_le_of_bound hbd fun i => ((√(p i) : ℝ) : ℂ) • ψ i
    rw [hcov] at hle
    refine hle.trans_eq ?_
    simp only [isCost_quadCost K k _ _, hs]
    have h2 (a b : Fin 3) : ∑ i, p i * (expval (pauli a) (ψ i) * expval (pauli b) (ψ i)) =
        r a * r b + (1 - ∑ a, r a ^ 2) * (w a * w b) := by
      have := congrFun (congrFun hC a) b
      rw [blochCov, hm, hm] at this
      simp only [Matrix.smul_apply, vecMulVec_apply, star_trivial, smul_eq_mul] at this
      linarith
    have h3 : ∑ i, p i * quadCost K k (ψ i) =
        ∑ a, ∑ b, K a b * ∑ i, p i * (expval (pauli a) (ψ i) * expval (pauli b) (ψ i)) +
          ∑ a, k a * ∑ i, p i * expval (pauli a) (ψ i) := by
      have h4 (i : Fin 3 × Fin 2) : p i * quadCost K k (ψ i) =
          ∑ a, ∑ b, K a b * (p i * (expval (pauli a) (ψ i) * expval (pauli b) (ψ i))) +
            ∑ a, k a * (p i * expval (pauli a) (ψ i)) := by
        rw [quadCost, hψ, div_one]; simp only [Fin.sum_univ_three]; ring
      simp only [h4, Finset.sum_add_distrib, Finset.mul_sum]
      simp only [Finset.sum_comm (s := Finset.univ (α := Fin 3 × Fin 2))]
    rw [h3, ← hwl]
    simp only [h2, hm, dotProduct, mulVec, Fin.sum_univ_three]
    ring
  · refine le_roof hρ fun n ψ hψ => ?_
    have hn : ∑ i, normSq (ψ i) = 1 := by rw [← re_trace_cov, hψ, h1, Complex.one_re]
    have hx (a : Fin 3) : ∑ i, expval (pauli a) (ψ i) = r a := by rw [← mean_cov, hψ]; rfl
    refine le_trans (le_of_eq ?_) (Finset.sum_le_sum fun i _ => tangent_le_quadCost (k := k) hl r (ψ i))
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, hn, Finset.sum_comm]
    simp only [← Finset.mul_sum, hx]
    simp only [dotProduct, mulVec, vecMul, Fin.sum_univ_three]
    ring

/-- The same formula for a symmetric matrix `K`, with its least eigenvalue written as the minimum of the three eigenvalues. Node `ln-urns`. -/
theorem roof_quadratic_eigenvalues {ρ : Matrix (Fin 2) (Fin 2) ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1)
    (hK : K.IsHermitian) (k : Fin 3 → ℝ) :
    roof (quadCost K k) ρ =
      bloch ρ ⬝ᵥ (K *ᵥ bloch ρ) + k ⬝ᵥ bloch ρ + (1 - ∑ a, bloch ρ a ^ 2) * ⨅ i, hK.eigenvalues i := by
  obtain ⟨w, hw, hone, heig, hKw⟩ := exists_eigen hK
  obtain ⟨i, hi⟩ := exists_eq_ciInf_of_finite (f := hK.eigenvalues)
  refine roof_quadratic hρ h1 (fun v => ?_) (hw i) ?_
  · have h2 : v ⬝ᵥ (K *ᵥ v) = ∑ i, hK.eigenvalues i * (∑ a, w i a * v a) ^ 2 := by
      simp only [dotProduct, mulVec, hKw, Fin.sum_univ_three]; ring
    have h3 : ∑ a, v a ^ 2 = ∑ i, (∑ a, w i a * v a) ^ 2 := by
      have h4 : ∑ i, (∑ a, w i a * v a) ^ 2 = ∑ a, ∑ b, (∑ i, w i a * w i b) * (v a * v b) := by
        simp only [Fin.sum_univ_three]; ring
      rw [h4]
      simp only [hone, Matrix.one_apply, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true, pow_two]
    rw [h2, h3, Finset.mul_sum]
    exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (ciInf_le (Set.finite_range _).bddBelow j) (sq_nonneg _)
  · rw [heig, dotProduct_smul, hi, smul_eq_mul]
    simp only [dotProduct, ← pow_two, hw, mul_one]

end quadratic

end ConvexRoofs
