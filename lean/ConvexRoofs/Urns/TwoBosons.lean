import ConvexRoofs.Urns.Symmetric
import ConvexRoofs.Urns.ThreePoint

/-!
# Two bosons on a qubit

Let `G` be a state of two bosons, each with two levels, and `ρ = density G` the state of one of them. The theorem `two_bosons` gives an
ensemble of `ρ` such that `∑ k, p k φ(⟨ψ k|A|ψ k⟩) ≤ tr G φ(Ā)` for all observables `A` and all `φ` with `φ` and `φ''` convex.

The construction. A pure state of two bosons on a qubit is `α e ⊗ e + β f ⊗ f` with `α, β ≥ 0` and `e, f` an orthonormal basis
(`exists_two_condensates`): `e ⊗ e` is the condensate nearest to it. The ensemble is the coin toss `α e ± β f`, each sign with
probability `1/2`. Measure `A` on both bosons. The average of the results is one of the three numbers `a₀`, `(a₀ + a₁)/2`, `a₁`. The
coin toss gives two mean values between `a₀` and `a₁`. The three-point inequality (`three_point_law`) compares the two laws; its hypothesis, that
the two outer results are not too rare, is `outer_le`. A mixed `G` is a mixture of pure ones.
-/

open Matrix
open scoped ComplexOrder MatrixOrder

namespace ConvexRoofs

/-! ### Functions of a Hermitian matrix -/

section spectral

variable {κ : Type*} [Fintype κ] [DecidableEq κ]

/-- What `cfc φ M` does: an eigenvector of `M` with eigenvalue `μ` is an eigenvector of `cfc φ M` with eigenvalue `φ μ`. -/
lemma cfc_mulVec_of_eigen {M : Matrix κ κ ℂ} (hM : M.IsHermitian) (φ : ℝ → ℝ) {v : κ → ℂ} {μ : ℝ}
    (hv : M *ᵥ v = (μ : ℂ) • v) : cfc φ M *ᵥ v = (φ μ : ℂ) • v := by
  classical
  -- on the finitely many eigenvalues `φ` agrees with a polynomial `q`
  let s : Finset ℝ := insert μ (Matrix.finite_real_spectrum (A := M)).toFinset
  let q : Polynomial ℝ := Lagrange.interpolate s id φ
  have hq (x : ℝ) (hx : x ∈ s) : q.eval x = φ x :=
    Lagrange.eval_interpolate_at_node φ (Set.injOn_id _) hx
  have h1 : cfc φ M = Polynomial.aeval M q := by
    rw [← cfc_polynomial q M hM.isSelfAdjoint]
    exact cfc_congr fun x hx => (hq x (Finset.mem_insert_of_mem ((Matrix.finite_real_spectrum (A := M)).mem_toFinset.mpr hx))).symm
  have h2 (n : ℕ) : M ^ n *ᵥ v = ((μ ^ n : ℝ) : ℂ) • v := by
    induction n with
    | zero => simp
    | succ n ih => rw [pow_succ', ← mulVec_mulVec, ih, mulVec_smul, hv, smul_smul]; push_cast; ring_nf
  rw [h1, ← hq μ (Finset.mem_insert_self _ _), Polynomial.aeval_eq_sum_range, Polynomial.eval_eq_sum_range, sum_mulVec,
    Complex.ofReal_sum, Finset.sum_smul]
  refine Finset.sum_congr rfl fun n _ => ?_
  rw [smul_mulVec, h2, ← Complex.coe_smul, smul_smul, Complex.ofReal_mul]

/-- The functional calculus written out: if the vectors `b x` are an orthonormal basis (`∑ x, |b x⟩⟨b x| = 1`) of eigenvectors of
`M` with eigenvalues `μ x`, then `cfc φ M = ∑ x, φ (μ x) |b x⟩⟨b x|`. -/
lemma cfc_eq_sum {κ' : Type*} [Fintype κ'] {M : Matrix κ κ ℂ} (hM : M.IsHermitian) (φ : ℝ → ℝ) {b : κ' → κ → ℂ} {μ : κ' → ℝ}
    (hb : cov b = 1) (hμ : ∀ x, M *ᵥ b x = (μ x : ℂ) • b x) :
    cfc φ M = ∑ x, (φ (μ x) : ℂ) • vecMulVec (b x) (star (b x)) := by
  conv_lhs => rw [← mul_one (cfc φ M), ← hb, cov, Matrix.mul_sum]
  exact Finset.sum_congr rfl fun x _ => by rw [mul_vecMulVec, cfc_mulVec_of_eigen hM φ (hμ x), smul_vecMulVec]

/-- Measuring `M` in the state `G` gives the eigenvalue `μ x` with probability `⟨b x|G|b x⟩`; the mean of `φ` of the outcome. -/
lemma mean_cfc {κ' : Type*} [Fintype κ'] {M : Matrix κ κ ℂ} (hM : M.IsHermitian) (φ : ℝ → ℝ) {b : κ' → κ → ℂ} {μ : κ' → ℝ}
    (hb : cov b = 1) (hμ : ∀ x, M *ᵥ b x = (μ x : ℂ) • b x) (G : Matrix κ κ ℂ) :
    mean G (cfc φ M) = ∑ x, φ (μ x) * expval G (b x) := by
  rw [mean, cfc_eq_sum hM φ hb hμ, Matrix.mul_sum, trace_sum, Complex.re_sum]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [Matrix.mul_smul, trace_smul, smul_eq_mul, Complex.re_ofReal_mul, mul_vecMulVec, trace_vecMulVec, dotProduct_comm]
  rfl

/-- The same in a pure state `Ψ`: the probabilities are `|⟨b x|Ψ⟩|²`. -/
lemma expval_cfc {κ' : Type*} [Fintype κ'] {M : Matrix κ κ ℂ} (hM : M.IsHermitian) (φ : ℝ → ℝ) {b : κ' → κ → ℂ} {μ : κ' → ℝ}
    (hb : cov b = 1) (hμ : ∀ x, M *ᵥ b x = (μ x : ℂ) • b x) (Ψ : κ → ℂ) :
    expval (cfc φ M) Ψ = ∑ x, φ (μ x) * ‖star (b x) ⬝ᵥ Ψ‖ ^ 2 := by
  have h1 : expval (cfc φ M) Ψ = mean (vecMulVec Ψ (star Ψ)) (cfc φ M) := by
    rw [mean, vecMulVec_mul, trace_vecMulVec, dotProduct_comm, ← dotProduct_mulVec, expval]
  rw [h1, mean_cfc hM φ hb hμ]
  refine Finset.sum_congr rfl fun x _ => ?_
  have h2 : star Ψ ⬝ᵥ b x = star (star (b x) ⬝ᵥ Ψ) := by rw [star_dotProduct]
  rw [expval, vecMulVec_mulVec, op_smul_eq_smul, dotProduct_smul, h2, smul_eq_mul, mul_comm (star _),
    Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq, Complex.ofReal_re]

/-- The orthonormal basis of eigenvectors of a Hermitian matrix. -/
lemma exists_eigenbasis {A : Matrix κ κ ℂ} (hA : A.IsHermitian) :
    ∃ (f : κ → κ → ℂ) (μ : κ → ℝ), cov f = 1 ∧ ∀ i, A *ᵥ f i = (μ i : ℂ) • f i := by
  refine ⟨fun i => (hA.eigenvectorUnitary : Matrix κ κ ℂ).col i, hA.eigenvalues, ?_, fun i => ?_⟩
  · rw [cov_col]
    exact Unitary.coe_mul_star_self hA.eigenvectorUnitary
  · beta_reduce
    rw [hA.eigenvectorUnitary_col_eq, hA.mulVec_eigenvectorBasis]
    rfl

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {N : ℕ}

/-- Products of eigenvectors of `A` are eigenvectors of the average `Ā`; the eigenvalue is the average of the eigenvalues. -/
lemma avg_mulVec_prodVec {A : Matrix ι ι ℂ} {f : ι → ι → ℂ} {μ : ι → ℝ} (hf : ∀ i, A *ᵥ f i = (μ i : ℂ) • f i) (x : Fin N → ι) :
    avg N A *ᵥ prodVec (fun i => f (x i)) = (((∑ i, μ (x i)) / N : ℝ) : ℂ) • prodVec fun i => f (x i) := by
  have h (i : Fin N) : site A i *ᵥ prodVec (fun i => f (x i)) = (μ (x i) : ℂ) • prodVec fun i => f (x i) := by
    rw [site, tensor_mulVec_prodVec]
    ext y
    simp only [prodVec, Pi.smul_apply, smul_eq_mul]
    rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ i), ← Finset.mul_prod_erase _ _ (Finset.mem_univ i), ← mul_assoc]
    congr 1
    · simp [hf]
    · exact Finset.prod_congr rfl fun j hj => by simp [Finset.ne_of_mem_erase hj]
  simp only [avg, smul_mulVec, sum_mulVec, h, ← Finset.sum_smul, smul_smul]
  push_cast
  rw [div_eq_inv_mul]

omit [Fintype ι] in
/-- Products of the members of an orthonormal basis are an orthonormal basis. -/
lemma cov_prodVec {κ' : Type*} [Fintype κ'] {f : κ' → ι → ℂ} (hf : cov f = 1) :
    cov (fun x : Fin N → κ' => prodVec fun i => f (x i)) = 1 := by
  classical
  rw [← tensor_one, ← hf]
  ext y z
  simp only [cov_apply, tensor, prodVec, star_prod, ← Finset.prod_mul_distrib, Finset.prod_univ_sum, Fintype.piFinset_univ]

end spectral

/-! ### The normal form of a pure state of two bosons -/


/-- If `2 t r ≤ K t²` for all `t`, then `r = 0`. -/
private lemma eq_zero_of_linear_le {r K : ℝ} (h : ∀ t : ℝ, 2 * t * r ≤ K * t ^ 2) : r = 0 := by
  have h1 := h (r / (|K| + 1))
  have hK : 0 < |K| + 1 := by positivity
  have h2 : K * (r / (|K| + 1)) ^ 2 ≤ r ^ 2 / (|K| + 1) := by
    rw [div_pow, mul_div_assoc', div_le_div_iff₀ (by positivity) hK]
    nlinarith [sq_nonneg r, le_abs_self K, mul_nonneg (sq_nonneg r) hK.le]
  have h3 : 2 * (r / (|K| + 1)) * r = 2 * (r ^ 2 / (|K| + 1)) := by ring
  have h4 : r ^ 2 / (|K| + 1) ≤ 0 := by linarith
  have h5 : r ^ 2 ≤ 0 := by
    by_contra! h6
    exact absurd h4 (not_le.mpr (by positivity))
  exact pow_eq_zero_iff two_ne_zero |>.mp (le_antisymm h5 (sq_nonneg r))

/-- A complex number times a suitable phase is its modulus. -/
private lemma exists_phase (w : ℂ) : ∃ z : ℂ, ‖z‖ = 1 ∧ z ^ 2 * w = (‖w‖ : ℂ) := by
  refine ⟨Complex.exp ((-w.arg / 2 : ℝ) * Complex.I), Complex.norm_exp_ofReal_mul_I _, ?_⟩
  nth_rewrite 2 [← Complex.norm_mul_exp_arg_mul_I w]
  rw [← Complex.exp_nat_mul, mul_left_comm, ← Complex.exp_add]
  have : ((2 : ℕ) : ℂ) * (((-w.arg / 2 : ℝ) : ℂ) * Complex.I) + w.arg * Complex.I = 0 := by push_cast; ring
  rw [this, Complex.exp_zero, mul_one]

lemma normSq_fin_two (u : Fin 2 → ℂ) : normSq u = ‖u 0‖ ^ 2 + ‖u 1‖ ^ 2 := by simp [normSq]

/-- **Two bosons on a qubit in normal form.** Every symmetric vector of two qubits is `α e ⊗ e + β f ⊗ f` with `α, β ≥ 0`
and `e, f` an orthonormal basis. (In the literature: the Takagi form of a symmetric matrix.) -/
theorem exists_two_condensates {Ψ : (Fin 2 → Fin 2) → ℂ} (hΨ : IsSymm Ψ) :
    ∃ (α β : ℝ) (e f : Fin 2 → ℂ), 0 ≤ α ∧ 0 ≤ β ∧ normSq e = 1 ∧ normSq f = 1 ∧ star e ⬝ᵥ f = 0 ∧
      Ψ = (α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f := by
  have hsw : Ψ ![1, 0] = Ψ ![0, 1] := by
    rw [← hΨ (Equiv.swap 0 1) ![0, 1]]
    congr 1; ext i; fin_cases i <;> simp
  obtain ⟨A, hA⟩ : ∃ A, A = Ψ ![0, 0] := ⟨_, rfl⟩
  obtain ⟨B, hB⟩ : ∃ B, B = Ψ ![0, 1] := ⟨_, rfl⟩
  obtain ⟨D, hD⟩ : ∃ D, D = Ψ ![1, 1] := ⟨_, rfl⟩
  -- the overlap of `Ψ` with `u ⊗ v`
  let Q : (Fin 2 → ℂ) → (Fin 2 → ℂ) → ℂ := fun u v =>
    star (u 0) * star (v 0) * A + (star (u 0) * star (v 1) + star (u 1) * star (v 0)) * B + star (u 1) * star (v 1) * D
  -- the condensate nearest to `Ψ`
  obtain ⟨e, he, hmax⟩ : ∃ e : Fin 2 → ℂ, normSq e = 1 ∧ ∀ u, normSq u = 1 → (Q u u).re ≤ (Q e e).re := by
    have hS : IsCompact {u : Fin 2 → ℂ | normSq u = 1} := by
      refine Metric.isCompact_of_isClosed_isBounded (isClosed_eq continuous_normSq continuous_const) ?_
      refine (Metric.isBounded_closedBall (x := (0 : Fin 2 → ℂ)) (r := 1)).subset fun u hu => ?_
      rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
      intro i
      have h1 : ‖u i‖ ^ 2 ≤ normSq u :=
        Finset.single_le_sum (f := fun i => ‖u i‖ ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
      rw [show normSq u = 1 from hu] at h1
      exact (sq_le_one_iff₀ (norm_nonneg _)).mp h1
    have hne : {u : Fin 2 → ℂ | normSq u = 1}.Nonempty := ⟨![1, 0], by simp [normSq_fin_two]⟩
    have hcont : Continuous fun u : Fin 2 → ℂ => (Q u u).re := by simp only [Q]; fun_prop
    obtain ⟨e, he, h⟩ := hS.exists_isMaxOn hne hcont.continuousOn
    exact ⟨e, he, fun u hu => h hu⟩
  have hQs (z : ℂ) (u : Fin 2 → ℂ) : Q (z • u) (z • u) = star z ^ 2 * Q u u := by
    simp only [Q, Pi.smul_apply, smul_eq_mul, star_mul']; ring
  -- its overlap is real and nonnegative
  have hα : Q e e = (‖Q e e‖ : ℂ) := by
    obtain ⟨z, hz, hzw⟩ := exists_phase (Q e e)
    have h1 := hmax (star z • e) (by rw [isCost_normSq, norm_star, hz, he]; norm_num)
    rw [hQs, star_star, hzw, Complex.ofReal_re] at h1
    have h2 : (Q e e).re = ‖Q e e‖ := le_antisymm (Complex.re_le_norm _) h1
    have h3 := Complex.sq_norm (Q e e)
    rw [Complex.normSq_apply, ← h2] at h3
    refine Complex.ext (by rw [Complex.ofReal_re, h2]) ?_
    rw [Complex.ofReal_im]
    exact pow_eq_zero_iff two_ne_zero |>.mp (by linarith)
  -- homogeneous form of the maximum
  have hmax' (u : Fin 2 → ℂ) : (Q u u).re ≤ (Q e e).re * normSq u := by
    rcases eq_or_ne u 0 with rfl | hu
    · simp [Q, normSq]
    have hpos : 0 < normSq u := lt_of_le_of_ne (normSq_nonneg u) fun h => hu (normSq_eq_zero.mp h.symm)
    have hs : √(normSq u) ^ 2 = normSq u := Real.sq_sqrt hpos.le
    have hs0 : 0 < √(normSq u) := Real.sqrt_pos.mpr hpos
    have h1 := hmax (((√(normSq u))⁻¹ : ℝ) • u : Fin 2 → ℂ) (by
      rw [← Complex.coe_smul, isCost_normSq, Complex.norm_real, Real.norm_eq_abs, sq_abs, inv_pow, hs, inv_mul_cancel₀ hpos.ne'])
    rw [← Complex.coe_smul, hQs, Complex.star_def, Complex.conj_ofReal, ← Complex.ofReal_pow, Complex.re_ofReal_mul, inv_pow, hs,
      inv_mul_le_iff₀ hpos] at h1
    linarith
  -- the orthogonal vector
  let g : Fin 2 → ℂ := ![-star (e 1), star (e 0)]
  have hg : normSq g = 1 := by
    rw [normSq_fin_two] at he ⊢
    simp only [g, cons_val_zero, cons_val_one, norm_neg, norm_star]
    linarith
  -- first variation: `Ψ` has no overlap with `e ⊗ g`
  have hQ0 : Q e g = 0 := by
    obtain ⟨w, hw⟩ : ∃ w, w = Q e g := ⟨_, rfl⟩
    have h1 (t : ℝ) : 2 * t * ‖w‖ ^ 2 ≤ (((Q e e).re * ‖w‖ ^ 2 - (star w ^ 2 * Q g g).re) : ℝ) * t ^ 2 := by
      have h2 := hmax' (e + ((t : ℂ) * w) • g)
      have h3 : Q (e + ((t : ℂ) * w) • g) (e + ((t : ℂ) * w) • g) =
          Q e e + ((2 * t : ℝ) : ℂ) * (star w * w) + ((t ^ 2 : ℝ) : ℂ) * (star w ^ 2 * Q g g) := by
        have : star w * w = star w * Q e g := by rw [hw]
        rw [this]
        simp only [Q, Pi.add_apply, Pi.smul_apply, smul_eq_mul, Complex.star_def, map_add, map_mul, Complex.conj_ofReal]
        push_cast; ring
      have h4 : normSq (e + ((t : ℂ) * w) • g) = 1 + t ^ 2 * ‖w‖ ^ 2 := by
        have h5 : normSq (e + ((t : ℂ) * w) • g) = normSq e * (1 + t ^ 2 * ‖w‖ ^ 2) := by
          simp only [normSq_fin_two, g, Pi.add_apply, Pi.smul_apply, cons_val_zero, cons_val_one, smul_eq_mul,
            Complex.sq_norm, Complex.normSq_apply, Complex.star_def, Complex.add_re, Complex.add_im, Complex.mul_re,
            Complex.mul_im, Complex.neg_re, Complex.neg_im, Complex.conj_re, Complex.conj_im, Complex.ofReal_re,
            Complex.ofReal_im]
          ring
        rw [h5, he, one_mul]
      have h5 : star w * w = ((‖w‖ ^ 2 : ℝ) : ℂ) := by
        rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
      rw [h3, h4, h5, ← Complex.ofReal_mul, Complex.add_re, Complex.add_re, Complex.ofReal_re, Complex.re_ofReal_mul] at h2
      linarith
    have h6 := eq_zero_of_linear_le h1
    rw [← hw]
    exact norm_eq_zero.mp (pow_eq_zero_iff two_ne_zero |>.mp h6)
  -- a phase makes the second coefficient nonnegative
  obtain ⟨z, hz, hzw⟩ := exists_phase (Q g g)
  have hzz : star z * z = 1 := by
    rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, hz]; norm_num
  refine ⟨‖Q e e‖, ‖Q g g‖, e, star z • g, norm_nonneg _, norm_nonneg _, he, ?_, ?_, ?_⟩
  · rw [isCost_normSq, norm_star, hz, hg]; norm_num
  · simp only [g, dotProduct, Fin.sum_univ_two, Pi.star_apply, Pi.smul_apply, cons_val_zero, cons_val_one, smul_eq_mul]
    ring
  · have hee : e 0 * star (e 0) + e 1 * star (e 1) = 1 := by
      rw [normSq_fin_two] at he
      rw [Complex.star_def, Complex.mul_conj, Complex.mul_conj, Complex.normSq_eq_norm_sq,
        Complex.normSq_eq_norm_sq, ← Complex.ofReal_add, he, Complex.ofReal_one]
    have hz4 : star z ^ 2 * z ^ 2 = 1 := by rw [← mul_pow, hzz, one_pow]
    rw [← hα, ← hzw]
    obtain ⟨x, y, hx, hy⟩ : ∃ x y, x = star (e 0) ∧ y = star (e 1) := ⟨_, _, rfl, rfl⟩
    simp only [Q, g, cons_val_zero, cons_val_one, star_neg, star_star] at hQ0 ⊢
    simp only [← hx, ← hy] at hQ0 ⊢
    rw [← hx, ← hy] at hee
    ext v
    have hv : v = ![v 0, v 1] := by ext i; fin_cases i <;> rfl
    rw [hv]
    generalize v 0 = i
    generalize v 1 = j
    fin_cases i <;> fin_cases j <;>
      simp only [condensate_apply, Fin.prod_univ_two, Pi.add_apply, Pi.smul_apply, smul_eq_mul, cons_val_zero, cons_val_one,
        Fin.zero_eta, Fin.mk_one, hsw, ← hA, ← hB, ← hD]
    · linear_combination (-A * (e 0 * x + e 1 * y + 1)) * hee - 2 * e 0 * y * hQ0 -
        (e 1 ^ 2 * A - 2 * e 0 * e 1 * B + e 0 ^ 2 * D) * y ^ 2 * hz4
    · linear_combination (-B * (e 0 * x + e 1 * y + 1)) * hee + (e 0 * x - e 1 * y) * hQ0 +
        (e 1 ^ 2 * A - 2 * e 0 * e 1 * B + e 0 ^ 2 * D) * x * y * hz4
    · linear_combination (-B * (e 0 * x + e 1 * y + 1)) * hee + (e 0 * x - e 1 * y) * hQ0 +
        (e 1 ^ 2 * A - 2 * e 0 * e 1 * B + e 0 ^ 2 * D) * x * y * hz4
    · linear_combination (-D * (e 0 * x + e 1 * y + 1)) * hee + 2 * e 1 * x * hQ0 -
        (e 1 ^ 2 * A - 2 * e 0 * e 1 * B + e 0 ^ 2 * D) * x ^ 2 * hz4

/-! ### The probabilities -/


/-- The outer results are not too rare: each has probability at least `c²/2`, where `c = 4αβ Re(p̄ q)` is half the distance of the
two members of the coin toss, in units where the eigenvalues of `A` are `1` and `-1`. -/
private lemma outer_le {α β : ℝ} (hα : 0 ≤ α) (hβ : 0 ≤ β) (h1 : α ^ 2 + β ^ 2 = 1) (p q : ℂ) :
    (4 * α * β * (star p * q).re) ^ 2 / 2 ≤ ‖(α : ℂ) * p ^ 2 + β * q ^ 2‖ ^ 2 := by
  have h2 : ‖(α : ℂ) * p ^ 2 + β * q ^ 2‖ ^ 2 =
      (α * ‖p‖ ^ 2 - β * ‖q‖ ^ 2) ^ 2 + 4 * (α * β) * (star p * q).re ^ 2 := by
    rw [pow_two p, pow_two q]
    simp only [Complex.sq_norm, Complex.normSq_apply, Complex.star_def, Complex.add_re, Complex.add_im, Complex.mul_re,
      Complex.mul_im, Complex.conj_re, Complex.conj_im, Complex.ofReal_re, Complex.ofReal_im]
    ring
  have h3 : α * β ≤ 1 / 2 := by nlinarith [sq_nonneg (α - β)]
  have h4 := mul_le_mul_of_nonneg_left h3 (mul_nonneg (mul_nonneg hα hβ) (sq_nonneg (star p * q).re))
  rw [h2]
  nlinarith [sq_nonneg (α * ‖p‖ ^ 2 - β * ‖q‖ ^ 2)]

/-- The probabilities in the coin toss and in the bosons. The numbers `p, r` are the components of `e` in the eigenbasis of `A`, and
`q, s` those of `f`. In order: the two outcomes of each member of the toss have total probability one; the two members differ by
`4αβ Re(p̄ q)`; toss and bosons have the same mean; the three outcomes of the bosons have total probability one. -/
lemma toss_numbers {α β : ℝ} (h1 : α ^ 2 + β ^ 2 = 1) {p q r s : ℂ}
    (hpr : ‖p‖ ^ 2 + ‖r‖ ^ 2 = 1) (hqs : ‖q‖ ^ 2 + ‖s‖ ^ 2 = 1) (ho : star p * q + star r * s = 0) :
    (‖(α : ℂ) * p + β * q‖ ^ 2 + ‖(α : ℂ) * r + β * s‖ ^ 2 = 1 ∧ ‖(α : ℂ) * p - β * q‖ ^ 2 + ‖(α : ℂ) * r - β * s‖ ^ 2 = 1) ∧
    (‖(α : ℂ) * p + β * q‖ ^ 2 - ‖(α : ℂ) * p - β * q‖ ^ 2 = 4 * α * β * (star p * q).re) ∧
    ‖(α : ℂ) * p ^ 2 + β * q ^ 2‖ ^ 2 - ‖(α : ℂ) * r ^ 2 + β * s ^ 2‖ ^ 2 =
      ‖(α : ℂ) * p + β * q‖ ^ 2 + ‖(α : ℂ) * p - β * q‖ ^ 2 - 1 ∧
    ‖(α : ℂ) * p ^ 2 + β * q ^ 2‖ ^ 2 + 2 * ‖(α : ℂ) * (p * r) + β * (q * s)‖ ^ 2 + ‖(α : ℂ) * r ^ 2 + β * s ^ 2‖ ^ 2 = 1 := by
  have hz : star r * s = -(star p * q) := by linear_combination ho
  have hn : ‖p‖ ^ 2 * ‖q‖ ^ 2 = ‖r‖ ^ 2 * ‖s‖ ^ 2 := by
    have := congrArg (fun z => ‖z‖ ^ 2) hz
    simp only [norm_neg, norm_mul, norm_star, mul_pow] at this
    exact this.symm
  have hr : ‖r‖ ^ 2 = 1 - ‖p‖ ^ 2 := by linarith
  have hs : ‖s‖ ^ 2 = 1 - ‖q‖ ^ 2 := by linarith
  have hq : ‖q‖ ^ 2 = 1 - ‖p‖ ^ 2 := by rw [hr, hs] at hn; linarith
  have hs' : ‖s‖ ^ 2 = ‖p‖ ^ 2 := by linarith
  have e1 (u v : ℂ) : ‖(α : ℂ) * u + β * v‖ ^ 2 = α ^ 2 * ‖u‖ ^ 2 + β ^ 2 * ‖v‖ ^ 2 + 2 * α * β * (star u * v).re := by
    simp only [Complex.sq_norm, Complex.normSq_apply, Complex.star_def, Complex.add_re, Complex.add_im, Complex.mul_re,
      Complex.mul_im, Complex.conj_re, Complex.conj_im, Complex.ofReal_re, Complex.ofReal_im]
    ring
  have e2 (u v : ℂ) : ‖(α : ℂ) * u - β * v‖ ^ 2 = α ^ 2 * ‖u‖ ^ 2 + β ^ 2 * ‖v‖ ^ 2 - 2 * α * β * (star u * v).re := by
    have := e1 u (-v)
    rw [mul_neg, mul_neg, norm_neg, Complex.neg_re, ← sub_eq_add_neg] at this
    rw [this]; ring
  have hsq (u v : ℂ) : star (u ^ 2) * v ^ 2 = (star u * v) ^ 2 := by rw [star_pow, mul_pow]
  have hx : star (p * r) * (q * s) = -(star p * q) ^ 2 := by
    rw [star_mul']; linear_combination (star p * q) * hz
  simp only [e1, e2, hsq, hx, hz, norm_pow, norm_mul, mul_pow, Complex.neg_re, neg_sq, hr, hq, hs']
  have hβ : β ^ 2 = 1 - α ^ 2 := by linarith
  refine ⟨⟨?_, ?_⟩, ?_, ?_, ?_⟩ <;> rw [hβ] <;> ring

/-! ### The theorem -/

section toss

/-- `⟨x|y⟩` in an orthonormal basis `v`. -/
lemma sum_overlap {κ κ' : Type*} [Fintype κ] [DecidableEq κ] [Fintype κ'] {v : κ' → κ → ℂ} (hv : cov v = 1) (x y : κ → ℂ) :
    ∑ i, star (star (v i) ⬝ᵥ x) * (star (v i) ⬝ᵥ y) = star x ⬝ᵥ y := by
  conv_rhs => rw [← one_mulVec y, ← hv, cov, sum_mulVec, dotProduct_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [vecMulVec_mulVec, op_smul_eq_smul, dotProduct_smul, smul_eq_mul, mul_comm, star_dotProduct x (v i)]

private lemma star_dotProduct_self {κ : Type*} [Fintype κ] (u : κ → ℂ) : star u ⬝ᵥ u = (normSq u : ℂ) := by
  simp [normSq, dotProduct, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]

/-- The coin toss `α e ± β f`: its two members have the same density as the pair of bosons `α e ⊗ e + β f ⊗ f`. -/
lemma toss_density {α β : ℝ} {e f : Fin 2 → ℂ} (he : normSq e = 1) (hf : normSq f = 1) (hef : star e ⬝ᵥ f = 0)
    (A : Matrix (Fin 2) (Fin 2) ℂ) :
    star ((α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f) ⬝ᵥ
        (avg 2 A *ᵥ ((α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f)) =
      1 / 2 * (star ((α : ℂ) • e + (β : ℂ) • f) ⬝ᵥ (A *ᵥ ((α : ℂ) • e + (β : ℂ) • f)) +
        star ((α : ℂ) • e - (β : ℂ) • f) ⬝ᵥ (A *ᵥ ((α : ℂ) • e - (β : ℂ) • f))) := by
  have he' : star e ⬝ᵥ e = 1 := by rw [star_dotProduct_self, he, Complex.ofReal_one]
  have hf' : star f ⬝ᵥ f = 1 := by rw [star_dotProduct_self, hf, Complex.ofReal_one]
  have hfe : star f ⬝ᵥ e = 0 := by rw [star_dotProduct, hef, star_zero]
  have h (u w : Fin 2 → ℂ) (i : Fin 2) : star (condensate 2 u) ⬝ᵥ (site A i *ᵥ condensate 2 w) =
      (star u ⬝ᵥ w) * (star u ⬝ᵥ (A *ᵥ w)) := by
    rw [site_mulVec_condensate, condensate, star_prodVec_dotProduct, Fin.prod_univ_two]
    fin_cases i <;> simp [mul_comm]
  simp only [avg, smul_mulVec, add_mulVec, Fin.sum_univ_two, mulVec_add, mulVec_sub, mulVec_smul, dotProduct_smul,
    dotProduct_add, dotProduct_sub, star_add, star_sub, star_smul, add_dotProduct, sub_dotProduct, smul_dotProduct, h, he', hf', hef,
    hfe, smul_eq_mul, Complex.star_def, Complex.conj_ofReal]
  push_cast
  ring

/-- **The coin toss lies below the bosons.** For the pure state `α e ⊗ e + β f ⊗ f` of two bosons and the two vectors `α e ± β f`,
each with probability `1/2`. -/
lemma toss_le {α β : ℝ} (hα : 0 ≤ α) (hβ : 0 ≤ β) (hαβ : α ^ 2 + β ^ 2 = 1) {e f : Fin 2 → ℂ} (he : normSq e = 1)
    (hf : normSq f = 1) (hef : star e ⬝ᵥ f = 0) {A : Matrix (Fin 2) (Fin 2) ℂ} (hA : A.IsHermitian) {φ : ℝ → ℝ}
    (hs : ContDiff ℝ 2 φ) (hφ : ConvexOn ℝ Set.univ φ) (h2 : ConvexOn ℝ Set.univ (deriv (deriv φ))) :
    (φ (expval A ((α : ℂ) • e + (β : ℂ) • f)) + φ (expval A ((α : ℂ) • e - (β : ℂ) • f))) / 2 ≤
      expval (cfc φ (avg 2 A)) ((α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f) := by
  obtain ⟨v, μ, hv, hμ⟩ := exists_eigenbasis hA
  -- the bosons: three outcomes
  have hB : expval (cfc φ (avg 2 A)) ((α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f) =
      φ (μ 0) * ‖(α : ℂ) * (star (v 0) ⬝ᵥ e) ^ 2 + β * (star (v 0) ⬝ᵥ f) ^ 2‖ ^ 2 +
      φ ((μ 0 + μ 1) / 2) * (2 * ‖(α : ℂ) * ((star (v 0) ⬝ᵥ e) * (star (v 1) ⬝ᵥ e)) +
        β * ((star (v 0) ⬝ᵥ f) * (star (v 1) ⬝ᵥ f))‖ ^ 2) +
      φ (μ 1) * ‖(α : ℂ) * (star (v 1) ⬝ᵥ e) ^ 2 + β * (star (v 1) ⬝ᵥ f) ^ 2‖ ^ 2 := by
    rw [expval_cfc (avg_isHermitian hA) φ (cov_prodVec hv) (avg_mulVec_prodVec hμ), ← (finTwoArrowEquiv (Fin 2)).symm.sum_comp,
      Fintype.sum_prod_type]
    simp only [Fin.sum_univ_two, finTwoArrowEquiv_symm_apply, dotProduct_add, dotProduct_smul, condensate,
      star_prodVec_dotProduct, Fin.prod_univ_two, cons_val_zero, cons_val_one, smul_eq_mul, Nat.cast_ofNat, ← pow_two]
    rw [add_self_div_two, add_self_div_two, add_comm (μ 1) (μ 0), mul_comm (star (v 1) ⬝ᵥ e), mul_comm (star (v 1) ⬝ᵥ f)]
    ring
  -- one particle: two outcomes
  have h1 (ψ : Fin 2 → ℂ) : expval A ψ = μ 0 * ‖star (v 0) ⬝ᵥ ψ‖ ^ 2 + μ 1 * ‖star (v 1) ⬝ᵥ ψ‖ ^ 2 := by
    have := expval_cfc hA id hv hμ ψ
    rwa [cfc_id ℝ A hA.isSelfAdjoint, Fin.sum_univ_two] at this
  have hu {u : Fin 2 → ℂ} (h : normSq u = 1) : ‖star (v 0) ⬝ᵥ u‖ ^ 2 + ‖star (v 1) ⬝ᵥ u‖ ^ 2 = 1 := by
    have := sum_overlap hv u u
    rw [Fin.sum_univ_two, star_dotProduct_self, h] at this
    simp only [Complex.star_def, mul_comm ((starRingEnd ℂ) _), Complex.mul_conj, Complex.normSq_eq_norm_sq] at this
    exact_mod_cast this
  have ho := sum_overlap hv e f
  rw [Fin.sum_univ_two, hef] at ho
  rw [hB, h1, h1]
  simp only [dotProduct_add, dotProduct_sub, dotProduct_smul, smul_eq_mul]
  obtain ⟨⟨n1, n2⟩, n3, n4, n5⟩ := toss_numbers hαβ (hu he) (hu hf) ho
  have o1 := outer_le hα hβ hαβ (star (v 0) ⬝ᵥ e) (star (v 0) ⬝ᵥ f)
  have o2 := outer_le hα hβ hαβ (star (v 1) ⬝ᵥ e) (star (v 1) ⬝ᵥ f)
  rw [eq_neg_of_add_eq_zero_right ho, Complex.neg_re, mul_neg, neg_sq] at o2
  rw [← n3] at o1 o2
  set p := star (v 0) ⬝ᵥ e
  set q := star (v 0) ⬝ᵥ f
  set r := star (v 1) ⬝ᵥ e
  set s := star (v 1) ⬝ᵥ f
  have p1 := sq_nonneg ‖(α : ℂ) * p + β * q‖
  have p2 := sq_nonneg ‖(α : ℂ) * p - β * q‖
  have p3 := sq_nonneg ‖(α : ℂ) * r + β * s‖
  have p4 := sq_nonneg ‖(α : ℂ) * r - β * s‖
  generalize ‖(α : ℂ) * p + β * q‖ ^ 2 = x at *
  generalize ‖(α : ℂ) * p - β * q‖ ^ 2 = y at *
  obtain ⟨c1, c2, c3⟩ := convex_class_comp_affine hs hφ h2 ((μ 0 + μ 1) / 2) ((μ 0 - μ 1) / 2)
  have hac : |x + y - 1| + |x - y| ≤ 1 := by
    rcases abs_cases (x + y - 1) with h | h <;> rcases abs_cases (x - y) with h' | h' <;> linarith
  have key := three_point_law c1 c2 c3 hac o1 o2 n4
  have a1 : (μ 0 + μ 1) / 2 + (μ 0 - μ 1) / 2 * (x + y - 1 + (x - y)) = μ 0 * x + μ 1 * ‖(α : ℂ) * r + β * s‖ ^ 2 := by
    rw [← sub_eq_iff_eq_add'.mpr n1.symm]; ring
  have a2 : (μ 0 + μ 1) / 2 + (μ 0 - μ 1) / 2 * (x + y - 1 - (x - y)) = μ 0 * y + μ 1 * ‖(α : ℂ) * r - β * s‖ ^ 2 := by
    rw [← sub_eq_iff_eq_add'.mpr n2.symm]; ring
  rw [a1, a2, show (μ 0 + μ 1) / 2 + (μ 0 - μ 1) / 2 * 1 = μ 0 by ring,
    show (μ 0 + μ 1) / 2 + (μ 0 - μ 1) / 2 * 0 = (μ 0 + μ 1) / 2 by ring,
    show (μ 0 + μ 1) / 2 + (μ 0 - μ 1) / 2 * -1 = μ 1 by ring] at key
  refine key.trans (le_of_eq ?_)
  linear_combination (-φ ((μ 0 + μ 1) / 2)) * n5

/-- The length of `α e + β f`. -/
private lemma normSq_combo {α β : ℝ} (h : α ^ 2 + β ^ 2 = 1) {κ : Type*} [Fintype κ] {e f : κ → ℂ} (he : normSq e = 1)
    (hf : normSq f = 1) (hef : star e ⬝ᵥ f = 0) : normSq ((α : ℂ) • e + (β : ℂ) • f) = 1 := by
  have hfe : star f ⬝ᵥ e = 0 := by rw [star_dotProduct, hef, star_zero]
  have h1 := star_dotProduct_self ((α : ℂ) • e + (β : ℂ) • f)
  simp only [star_add, star_smul, add_dotProduct, dotProduct_add, smul_dotProduct, dotProduct_smul, star_dotProduct_self, he, hf,
    hef, hfe, smul_eq_mul, Complex.star_def, Complex.conj_ofReal] at h1
  have h2 : ((α ^ 2 + β ^ 2 : ℝ) : ℂ) = (normSq ((α : ℂ) • e + (β : ℂ) • f) : ℂ) := by
    rw [← h1]; push_cast; ring
  rw [← h]; exact_mod_cast h2.symm

/-- Theorem 2 for one symmetric vector `Ψ` of any length: two unit vectors, each with weight half the squared length of `Ψ`. -/
lemma exists_toss {Ψ : (Fin 2 → Fin 2) → ℂ} (hΨ : IsSymm Ψ) : ∃ ψ : Fin 2 → Fin 2 → ℂ, (∀ j, normSq (ψ j) = 1) ∧
    (∀ A : Matrix (Fin 2) (Fin 2) ℂ,
      star Ψ ⬝ᵥ (avg 2 A *ᵥ Ψ) = ∑ j, ((normSq Ψ / 2 : ℝ) : ℂ) * (star (ψ j) ⬝ᵥ (A *ᵥ ψ j))) ∧
    ∀ A : Matrix (Fin 2) (Fin 2) ℂ, A.IsHermitian → ∀ φ : ℝ → ℝ, ContDiff ℝ 2 φ → ConvexOn ℝ Set.univ φ →
      ConvexOn ℝ Set.univ (deriv (deriv φ)) → ∑ j, normSq Ψ / 2 * φ (expval A (ψ j)) ≤ expval (cfc φ (avg 2 A)) Ψ := by
  rcases eq_or_ne Ψ 0 with rfl | h0
  · have hz : normSq (0 : (Fin 2 → Fin 2) → ℂ) = 0 := normSq_eq_zero.mpr rfl
    exact ⟨fun _ => ![1, 0], fun _ => by simp [normSq], fun A => by simp [hz], fun A _ φ _ _ _ => by simp [hz, expval]⟩
  obtain ⟨α, β, e, f, hα, hβ, he, hf, hef, rfl⟩ := exists_two_condensates hΨ
  have hpos := lt_of_le_of_ne (normSq_nonneg _) fun h => h0 (normSq_eq_zero.mp h.symm)
  set w := √(normSq ((α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f)) with hw
  have hw0 : 0 < w := Real.sqrt_pos.mpr hpos
  have hw2 : normSq ((α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f) = w ^ 2 := (Real.sq_sqrt hpos.le).symm
  have hn : (α / w) ^ 2 + (β / w) ^ 2 = 1 := by
    have h1 := star_dotProduct_self ((α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f)
    have hfe : star f ⬝ᵥ e = 0 := by rw [star_dotProduct, hef, star_zero]
    simp only [star_add, star_smul, add_dotProduct, dotProduct_add, smul_dotProduct, dotProduct_smul, hw2] at h1
    simp only [condensate, star_prodVec_dotProduct, Fin.prod_univ_two, star_dotProduct_self, normSq_prodVec, he, hf,
      hef, hfe, one_mul, Complex.ofReal_one, smul_eq_mul, Complex.star_def, Complex.conj_ofReal] at h1
    have h2 : ((α ^ 2 + β ^ 2 : ℝ) : ℂ) = ((w ^ 2 : ℝ) : ℂ) := by rw [← h1]; push_cast; ring
    have h3 : α ^ 2 + β ^ 2 = w ^ 2 := by exact_mod_cast h2
    rw [div_pow, div_pow, ← add_div, h3, div_self (by positivity)]
  have hscale : (α : ℂ) • condensate 2 e + (β : ℂ) • condensate 2 f =
      (w : ℂ) • (((α / w : ℝ) : ℂ) • condensate 2 e + ((β / w : ℝ) : ℂ) • condensate 2 f) := by
    rw [smul_add, smul_smul, smul_smul, ← Complex.ofReal_mul, ← Complex.ofReal_mul, mul_div_cancel₀ _ hw0.ne',
      mul_div_cancel₀ _ hw0.ne']
  have hminus : ((α / w : ℝ) : ℂ) • e - ((β / w : ℝ) : ℂ) • f = ((α / w : ℝ) : ℂ) • e + ((β / w : ℝ) : ℂ) • -f := by
    rw [smul_neg, sub_eq_add_neg]
  refine ⟨![((α / w : ℝ) : ℂ) • e + ((β / w : ℝ) : ℂ) • f, ((α / w : ℝ) : ℂ) • e - ((β / w : ℝ) : ℂ) • f], ?_, ?_, ?_⟩
  · rw [Fin.forall_fin_two]
    refine ⟨normSq_combo hn he hf hef, ?_⟩
    simp only [cons_val_one, hminus]
    exact normSq_combo hn he (by simpa [normSq] using hf) (by simp [hef])
  · intro A
    rw [hw2, hscale, mulVec_smul, star_smul, smul_dotProduct, dotProduct_smul, toss_density he hf hef]
    simp only [Fin.sum_univ_two, cons_val_zero, cons_val_one, smul_eq_mul, Complex.star_def, Complex.conj_ofReal]
    push_cast; ring
  · intro A hA φ hs hφ h2
    have h := mul_le_mul_of_nonneg_left (toss_le (div_nonneg hα hw0.le) (div_nonneg hβ hw0.le) hn he hf hef hA hs hφ h2)
      (sq_nonneg w)
    rw [hw2, hscale, isCost_expval, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    refine le_of_eq_of_le ?_ h
    simp only [Fin.sum_univ_two, cons_val_zero, cons_val_one]
    ring

end toss

/-- **Two bosons on a qubit.** Let `G` be a state of two bosons, each with two levels. There is one ensemble of pure states of a single
particle, unit vectors `ψ k` with probabilities `p k`, that prepares the one-particle density of `G` and is spread less than the
bosons, in the following sense. Take any observable `A` of one particle and any `φ : ℝ → ℝ`, twice continuously differentiable,
with `φ` and `φ''` convex (for example `x²`, `x⁴`, `eˣ`). Then the average over the ensemble of `φ` of the mean value `⟨ψ k|A|ψ k⟩` is
at most the mean of `φ(Ā)` in `G`, where `Ā = (A_1 + A_2)/2`. The ensemble is chosen before `A` and `φ`.

Here `cfc φ Ā` is the matrix `φ(Ā)`: the same eigenvectors as `Ā`, and the eigenvalue `φ(λ)` in place of `λ`. Eight vectors are
enough: two for each of the four members of a decomposition of `G` into pure states. Node `ln-urns`. -/
theorem two_bosons {G : Matrix (Fin 2 → Fin 2) (Fin 2 → Fin 2) ℂ} (hG : IsBose G) :
    ∃ (p : Fin 8 → ℝ) (ψ : Fin 8 → Fin 2 → ℂ), (∀ k, 0 ≤ p k) ∧ ∑ k, p k = 1 ∧ (∀ k, normSq (ψ k) = 1) ∧
      ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = density G ∧
      ∀ A : Matrix (Fin 2) (Fin 2) ℂ, A.IsHermitian → ∀ φ : ℝ → ℝ, ContDiff ℝ 2 φ → ConvexOn ℝ Set.univ φ →
        ConvexOn ℝ Set.univ (deriv (deriv φ)) →
          ∑ k, p k * φ (expval A (ψ k)) ≤ mean G (cfc φ (avg 2 A)) := by
  obtain ⟨Ψ, hΨ, rfl⟩ := hG.exists_cov
  choose ψ h1 h2 h3 using fun k => exists_toss (hΨ k)
  let ε : Fin 8 ≃ (Fin 2 → Fin 2) × Fin 2 := (Fintype.equivFinOfCardEq (by simp)).symm
  refine ⟨fun k => normSq (Ψ (ε k).1) / 2, fun k => ψ (ε k).1 (ε k).2, fun k => div_nonneg (normSq_nonneg _) zero_le_two, ?_,
    fun k => h1 _ _, ?_, fun A hA φ hs hφ hφ2 => ?_⟩
  · rw [ε.sum_comp fun x => normSq (Ψ x.1) / 2, Fintype.sum_prod_type]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_ofNat, mul_div_cancel₀ _ (two_ne_zero' ℝ)]
    rw [← re_trace_cov, hG.trace_eq_one, Complex.one_re]
  · rw [ε.sum_comp fun x => ((normSq (Ψ x.1) / 2 : ℝ) : ℂ) • vecMulVec (ψ x.1 x.2) (star (ψ x.1 x.2)), Fintype.sum_prod_type]
    refine Matrix.ext_iff_trace_mul_right.mpr fun A => ?_
    rw [trace_density_mul, trace_mul_comm _ (avg 2 A), trace_mul_cov]
    simp only [h2, Finset.sum_mul, trace_sum, Matrix.smul_mul, trace_smul, vecMulVec_mul, trace_vecMulVec, smul_eq_mul]
    refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun j _ => ?_
    rw [dotProduct_comm, ← dotProduct_mulVec]
  · rw [ε.sum_comp fun x => normSq (Ψ x.1) / 2 * φ (expval A (ψ x.1 x.2)), Fintype.sum_prod_type, mean_cov]
    exact Finset.sum_le_sum fun k _ => h3 k A hA φ hs hφ hφ2

/-- **Two bosons on a qubit, with the measurement written out.** The same theorem without functional calculus. Let `v 0, v 1` be an
orthonormal basis of eigenvectors of `A` (`∑ i, |v i⟩⟨v i| = 1`) with eigenvalues `a 0, a 1`. Measuring `A` on both particles and
averaging the two results gives `(a i + a j)/2` with probability `⟨v i ⊗ v j|G|v i ⊗ v j⟩`. The mean of `φ` of this average is at least
the mean of `φ (⟨ψ k|A|ψ k⟩)` over the ensemble. Node `ln-urns`. -/
theorem two_bosons_outcomes {G : Matrix (Fin 2 → Fin 2) (Fin 2 → Fin 2) ℂ} (hG : IsBose G) :
    ∃ (p : Fin 8 → ℝ) (ψ : Fin 8 → Fin 2 → ℂ), (∀ k, 0 ≤ p k) ∧ ∑ k, p k = 1 ∧ (∀ k, normSq (ψ k) = 1) ∧
      ∑ k, (p k : ℂ) • vecMulVec (ψ k) (star (ψ k)) = density G ∧
      ∀ (A : Matrix (Fin 2) (Fin 2) ℂ) (v : Fin 2 → Fin 2 → ℂ) (a : Fin 2 → ℝ), cov v = 1 →
        (∀ i, A *ᵥ v i = (a i : ℂ) • v i) → ∀ φ : ℝ → ℝ, ContDiff ℝ 2 φ → ConvexOn ℝ Set.univ φ →
        ConvexOn ℝ Set.univ (deriv (deriv φ)) →
          ∑ k, p k * φ (expval A (ψ k)) ≤ ∑ i, ∑ j, φ ((a i + a j) / 2) * expval G (prodVec ![v i, v j]) := by
  obtain ⟨p, ψ, h1, h2, h3, h4, h5⟩ := two_bosons hG
  refine ⟨p, ψ, h1, h2, h3, h4, fun A v a hv ha φ hs hφ hφ2 => ?_⟩
  have hA : A.IsHermitian := by
    have : A = ∑ i, (a i : ℂ) • vecMulVec (v i) (star (v i)) := by
      conv_lhs => rw [← mul_one A, ← hv, cov, Matrix.mul_sum]
      exact Finset.sum_congr rfl fun i _ => by rw [mul_vecMulVec, ha, smul_vecMulVec]
    rw [this, Matrix.IsHermitian, conjTranspose_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [conjTranspose_smul, conjTranspose_vecMulVec, star_star, Complex.star_def, Complex.conj_ofReal]
  refine (h5 A hA φ hs hφ hφ2).trans (le_of_eq ?_)
  rw [mean_cfc (avg_isHermitian hA) φ (cov_prodVec hv) (avg_mulVec_prodVec ha), ← (finTwoArrowEquiv (Fin 2)).symm.sum_comp,
    Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  have hij : (fun k => v ((finTwoArrowEquiv (Fin 2)).symm (i, j) k)) = ![v i, v j] := by
    ext k : 1; fin_cases k <;> rfl
  rw [hij]
  simp [Fin.sum_univ_two]

end ConvexRoofs
