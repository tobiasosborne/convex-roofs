import Mathlib

/-!
# The three-point inequality

A pure statement about convex functions of one real variable. Two laws on the interval `[-1, 1]` with the same mean `a` are compared:
the fair coin on the two points `a + c` and `a - c`, and a law on the three points `1, 0, -1`.
If `φ` and its second derivative are convex, and the two ends `1` and `-1` have probabilities at least `c² / 2`, then the mean
of `φ` under the coin is not larger than the mean under the three-point law.

The second derivative is used only for `a = 0`. There the statement says that the even part of `φ`, as a function of the
square of its argument, lies below its chord from `0` to `1`. For a convex `φ` this case implies all others (`three_point_of_even`).
-/

namespace ConvexRoofs

variable {φ : ℝ → ℝ}

/-- The definition of convexity, for real functions of a real variable. -/
private lemma convexOn_le {D : Set ℝ} {f : ℝ → ℝ} (hf : ConvexOn ℝ D f) {x y s t : ℝ} (hx : x ∈ D) (hy : y ∈ D)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (hst : s + t = 1) : f (s * x + t * y) ≤ s * f x + t * f y := by
  simpa only [smul_eq_mul] using hf.2 hx hy hs ht hst

/-- For convex `φ` the case `a = 0` of the three-point inequality implies the case of every mean `a ≥ 0`. No derivative is needed. -/
theorem three_point_of_even (hφ : ConvexOn ℝ (Set.Icc (-1) 1) φ) {a c : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c) (hac : a + c ≤ 1)
    (h0 : (φ c + φ (-c)) / 2 ≤ φ 0 + c ^ 2 / 2 * (φ 1 + φ (-1) - 2 * φ 0)) :
    (φ (a + c) + φ (a - c)) / 2 ≤ (1 - a) * φ 0 + a * φ 1 + c ^ 2 / 2 * (φ 1 + φ (-1) - 2 * φ 0) := by
  have h1 : (1 : ℝ) ∈ Set.Icc (-1 : ℝ) 1 := by norm_num
  have hm1 : (-1 : ℝ) ∈ Set.Icc (-1 : ℝ) 1 := by norm_num
  have hz : (0 : ℝ) ∈ Set.Icc (-1 : ℝ) 1 := by norm_num
  have hbend : 0 ≤ φ 1 + φ (-1) - 2 * φ 0 := by
    have := convexOn_le hφ h1 hm1 (s := 1 / 2) (t := 1 / 2) (by norm_num) (by norm_num) (by norm_num)
    norm_num at this; linarith
  -- the other end, `a = 1 - c`
  have hend : (φ 1 + φ (1 - 2 * c)) / 2 ≤ c * φ 0 + (1 - c) * φ 1 + c ^ 2 / 2 * (φ 1 + φ (-1) - 2 * φ 0) := by
    rcases le_total (2 * c) 1 with h | h
    · have := convexOn_le hφ hz h1 (s := 2 * c) (t := 1 - 2 * c) (by linarith) (by linarith) (by ring)
      rw [show 2 * c * 0 + (1 - 2 * c) * 1 = 1 - 2 * c by ring] at this
      nlinarith [mul_nonneg (sq_nonneg c) hbend]
    · have := convexOn_le hφ hz hm1 (s := 2 - 2 * c) (t := 2 * c - 1) (by linarith) (by linarith) (by ring)
      rw [show (2 - 2 * c) * 0 + (2 * c - 1) * -1 = 1 - 2 * c by ring] at this
      nlinarith [mul_nonneg (sq_nonneg (1 - c)) hbend]
  rcases eq_or_lt_of_le (show c ≤ 1 by linarith) with rfl | hc1
  · obtain rfl : a = 0 := by linarith
    simpa using h0
  -- in between, convexity in `a`
  have hpos : 0 < 1 - c := by linarith
  set t := a / (1 - c) with ht
  have hat : a = t * (1 - c) := by rw [ht, div_mul_cancel₀ _ hpos.ne']
  have ht0 : 0 ≤ t := by positivity
  have ht1 : t ≤ 1 := by rw [ht, div_le_one hpos]; linarith
  have h2 := convexOn_le hφ (x := c) (y := 1) ⟨by linarith, by linarith⟩ h1 (s := 1 - t) (t := t) (by linarith) ht0 (by ring)
  have h3 := convexOn_le hφ (x := -c) (y := 1 - 2 * c) ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩
    (s := 1 - t) (t := t) (by linarith) ht0 (by ring)
  rw [show (1 - t) * c + t * 1 = a + c by rw [hat]; ring] at h2
  rw [show (1 - t) * -c + t * (1 - 2 * c) = a - c by rw [hat]; ring] at h3
  have h4 := mul_le_mul_of_nonneg_left h0 (show 0 ≤ 1 - t by linarith)
  have h5 := mul_le_mul_of_nonneg_left hend ht0
  rw [show (1 - a) * φ 0 + a * φ 1 = (1 - t * (1 - c)) * φ 0 + t * (1 - c) * φ 1 by rw [← hat]]
  linarith

/-- An even convex function grows away from `0`; here for the even part of a convex function. -/
lemma monotoneOn_add_neg {f : ℝ → ℝ} (hf : ConvexOn ℝ Set.univ f) : MonotoneOn (fun x => f x + f (-x)) (Set.Ici 0) := by
  intro x hx y _ hxy
  rcases eq_or_lt_of_le (le_trans (Set.mem_Ici.mp hx) hxy) with rfl | hy
  · obtain rfl : x = 0 := le_antisymm hxy hx
    exact le_rfl
  have hx' : 0 ≤ x := hx
  have hs : 0 ≤ (1 + x / y) / 2 := by positivity
  have ht : 0 ≤ (1 - x / y) / 2 := by
    have : x / y ≤ 1 := (div_le_one hy).mpr hxy
    linarith
  have h1 := convexOn_le hf (Set.mem_univ y) (Set.mem_univ (-y)) hs ht (by ring)
  have h2 := convexOn_le hf (Set.mem_univ y) (Set.mem_univ (-y)) ht hs (by ring)
  rw [show (1 + x / y) / 2 * y + (1 - x / y) / 2 * -y = x by field_simp; ring] at h1
  rw [show (1 - x / y) / 2 * y + (1 + x / y) / 2 * -y = -x by field_simp; ring] at h2
  change f x + f (-x) ≤ f y + f (-y)
  linarith

/-- If `φ''` is convex, the even part of `φ` is a convex function of the square of its argument. -/
theorem convexOn_even_sqrt (hs : ContDiff ℝ 2 φ) (h2 : ConvexOn ℝ Set.univ (deriv (deriv φ))) :
    ConvexOn ℝ (Set.Ici 0) fun t => φ (√t) + φ (-√t) := by
  have hd : Differentiable ℝ φ := hs.differentiable (by norm_num)
  have hd' : Differentiable ℝ (deriv φ) :=
    (contDiff_succ_iff_deriv.mp (show ContDiff ℝ (1 + 1) φ from hs)).2.2.differentiable (by norm_num)
  -- `p` is the derivative of `φ x + φ (-x)`; it is convex on `x ≥ 0` and vanishes at `0`
  set p : ℝ → ℝ := fun x => deriv φ x - deriv φ (-x) with hp
  have hpd (x : ℝ) : HasDerivAt p (deriv (deriv φ) x + deriv (deriv φ) (-x)) x :=
    ((hd' x).hasDerivAt.sub ((hd' (-x)).hasDerivAt.comp x (hasDerivAt_neg x))).congr_deriv (by ring)
  have hpc : ConvexOn ℝ (Set.Ici 0) p := by
    refine MonotoneOn.convexOn_of_deriv (convex_Ici 0) (fun x _ => (hpd x).continuousAt.continuousWithinAt)
      (fun x _ => (hpd x).differentiableAt.differentiableWithinAt) ?_
    rw [show deriv p = fun x => deriv (deriv φ) x + deriv (deriv φ) (-x) from funext fun x => (hpd x).deriv]
    exact (monotoneOn_add_neg h2).mono interior_subset
  have hquot {x y : ℝ} (hx : 0 < x) (hxy : x ≤ y) : p x / x ≤ p y / y := by
    have hy : 0 < y := hx.trans_le hxy
    have h := convexOn_le hpc Set.self_mem_Ici (Set.mem_Ici.mpr hy.le) (s := 1 - x / y) (t := x / y)
      (sub_nonneg.mpr ((div_le_one hy).mpr hxy)) (by positivity) (by ring)
    have h0 : p 0 = 0 := by simp [hp]
    simp only [mul_zero, zero_add, h0, div_mul_cancel₀ _ hy.ne'] at h
    rw [div_le_iff₀ hx]
    calc p x ≤ x / y * p y := h
      _ = p y / y * x := by ring
  have hhd {t : ℝ} (ht : 0 < t) : HasDerivAt (fun t => φ (√t) + φ (-√t)) (p (√t) / √t / 2) t := by
    have h1 := Real.hasDerivAt_sqrt ht.ne'
    refine (((hd (√t)).hasDerivAt.comp t h1).add ((hd (-√t)).hasDerivAt.comp t h1.neg)).congr_deriv ?_
    have : √t ≠ 0 := (Real.sqrt_pos.mpr ht).ne'
    change _ = (deriv φ (√t) - deriv φ (-√t)) / √t / 2
    field_simp
    ring
  refine MonotoneOn.convexOn_of_deriv (convex_Ici 0) ?_ ?_ ?_
  · have := hd.continuous
    fun_prop
  · rw [interior_Ici]
    exact fun t ht => (hhd ht).differentiableAt.differentiableWithinAt
  · rw [interior_Ici]
    intro x hx y hy hxy
    rw [(hhd hx).deriv, (hhd hy).deriv]
    have := hquot (Real.sqrt_pos.mpr hx) (Real.sqrt_le_sqrt hxy)
    linarith

/-- The case `a = 0`. -/
lemma three_point_zero (hs : ContDiff ℝ 2 φ) (h2 : ConvexOn ℝ Set.univ (deriv (deriv φ))) {c : ℝ} (hc : |c| ≤ 1) :
    (φ c + φ (-c)) / 2 ≤ φ 0 + c ^ 2 / 2 * (φ 1 + φ (-1) - 2 * φ 0) := by
  have h1 : c ^ 2 ≤ 1 := (sq_le_one_iff_abs_le_one c).mpr hc
  have h := convexOn_le (convexOn_even_sqrt hs h2) Set.self_mem_Ici (Set.mem_Ici.mpr zero_le_one)
    (s := 1 - c ^ 2) (t := c ^ 2) (by linarith) (sq_nonneg c) (by ring)
  simp only [mul_zero, mul_one, zero_add, Real.sqrt_zero, Real.sqrt_one, neg_zero, Real.sqrt_sq_eq_abs] at h
  have : φ |c| + φ (-|c|) = φ c + φ (-c) := by
    rcases abs_choice c with h | h <;> rw [h]
    rw [neg_neg, add_comm]
  linarith

/-- **The three-point inequality.** Let `φ` be twice continuously differentiable with `φ` and `φ''` convex. For `a, c ≥ 0` with
`a + c ≤ 1`, the mean of `φ` over the two points `a + c` and `a - c`, each with probability `1/2`, is at most its mean
over the points `1, 0, -1` with probabilities `a + c²/2`, `1 - a - c²`, `c²/2`.

The smoothness cannot be dropped: `φ x = |x|` is convex, its second derivative is `0` away from the kink, and the
inequality fails at `a = 0`. The second hypothesis implies that `φ''` is continuous, so "twice differentiable" would say the same.
Node `ln-urns`. -/
theorem three_point (hs : ContDiff ℝ 2 φ) (hφ : ConvexOn ℝ Set.univ φ) (h2 : ConvexOn ℝ Set.univ (deriv (deriv φ)))
    {a c : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c) (hac : a + c ≤ 1) :
    (φ (a + c) + φ (a - c)) / 2 ≤ (1 - a) * φ 0 + a * φ 1 + c ^ 2 / 2 * (φ 1 + φ (-1) - 2 * φ 0) :=
  three_point_of_even (hφ.subset (Set.subset_univ _) (convex_Icc _ _)) ha hc hac
    (three_point_zero hs h2 (abs_le.mpr ⟨by linarith, by linarith⟩))

/-- The class of functions of `three_point` is closed under affine changes of the variable. -/
lemma convex_class_comp_affine (hs : ContDiff ℝ 2 φ) (hφ : ConvexOn ℝ Set.univ φ)
    (h2 : ConvexOn ℝ Set.univ (deriv (deriv φ))) (m d : ℝ) :
    ContDiff ℝ 2 (fun x => φ (m + d * x)) ∧ ConvexOn ℝ Set.univ (fun x => φ (m + d * x)) ∧
      ConvexOn ℝ Set.univ (deriv (deriv fun x => φ (m + d * x))) := by
  have hd : Differentiable ℝ φ := hs.differentiable (by norm_num)
  have hd' : Differentiable ℝ (deriv φ) :=
    (contDiff_succ_iff_deriv.mp (show ContDiff ℝ (1 + 1) φ from hs)).2.2.differentiable (by norm_num)
  have haff {f : ℝ → ℝ} (hf : ConvexOn ℝ Set.univ f) : ConvexOn ℝ Set.univ fun x => f (m + d * x) := by
    refine ⟨convex_univ, fun x _ y _ s t hs ht hst => ?_⟩
    have := convexOn_le hf (Set.mem_univ (m + d * x)) (Set.mem_univ (m + d * y)) hs ht hst
    simp only [smul_eq_mul]
    rwa [show s * (m + d * x) + t * (m + d * y) = m + d * (s * x + t * y) by linear_combination m * hst] at this
  have hin (x : ℝ) : HasDerivAt (fun x => m + d * x) d x := by
    simpa using ((hasDerivAt_id x).const_mul d).const_add m
  have h1 : deriv (fun x => φ (m + d * x)) = fun x => deriv φ (m + d * x) * d :=
    funext fun x => ((hd _).hasDerivAt.comp x (hin x)).deriv
  have h3 : deriv (deriv fun x => φ (m + d * x)) = fun x => d ^ 2 * deriv (deriv φ) (m + d * x) := by
    rw [h1]
    refine funext fun x => (((hd' _).hasDerivAt.comp x (hin x)).mul_const d).deriv.trans ?_
    ring
  refine ⟨by fun_prop, haff hφ, ?_⟩
  rw [h3]
  simpa only [smul_eq_mul] using (haff h2).smul (sq_nonneg d)

/-- The mirror image of `three_point`, for a mean `a ≤ 0`. Node `ln-urns`. -/
theorem three_point_neg (hs : ContDiff ℝ 2 φ) (hφ : ConvexOn ℝ Set.univ φ) (h2 : ConvexOn ℝ Set.univ (deriv (deriv φ)))
    {a c : ℝ} (ha : a ≤ 0) (hc : 0 ≤ c) (hac : -a + c ≤ 1) :
    (φ (a + c) + φ (a - c)) / 2 ≤ (1 + a) * φ 0 - a * φ (-1) + c ^ 2 / 2 * (φ 1 + φ (-1) - 2 * φ 0) := by
  obtain ⟨h1, h3, h4⟩ := convex_class_comp_affine hs hφ h2 0 (-1)
  have := three_point h1 h3 h4 (a := -a) (by linarith) hc hac
  simp only [zero_add, neg_mul, one_mul, neg_neg, neg_zero, neg_add_rev, neg_sub, sub_neg_eq_add] at this
  rw [show -c + a = a - c by ring, show c + a = a + c by ring] at this
  linarith

/-- **The three-point inequality, comparing two laws.** Give the points `1, 0, -1` the probabilities `P`, `1 - P - Q`, `Q`, with
`P ≥ c²/2` and `Q ≥ c²/2`. Give the points `a + c` and `a - c` the probability `1/2` each, both points in `[-1, 1]`. If the two
laws have the same mean, `P - Q = a`, then `φ` has the smaller mean under the second law, for every `φ` with `φ` and `φ''` convex.
Node `ln-urns`. -/
theorem three_point_law (hs : ContDiff ℝ 2 φ) (hφ : ConvexOn ℝ Set.univ φ) (h2 : ConvexOn ℝ Set.univ (deriv (deriv φ)))
    {a c P Q : ℝ} (hac : |a| + |c| ≤ 1) (hP : c ^ 2 / 2 ≤ P) (hQ : c ^ 2 / 2 ≤ Q) (hPQ : P - Q = a) :
    (φ (a + c) + φ (a - c)) / 2 ≤ P * φ 1 + (1 - P - Q) * φ 0 + Q * φ (-1) := by
  have hbend : 0 ≤ φ 1 + φ (-1) - 2 * φ 0 := by
    have := convexOn_le hφ (Set.mem_univ 1) (Set.mem_univ (-1)) (s := 1 / 2) (t := 1 / 2) (by norm_num) (by norm_num) (by norm_num)
    norm_num at this; linarith
  have habs : φ (a + |c|) + φ (a - |c|) = φ (a + c) + φ (a - c) := by
    rcases abs_choice c with h | h <;> rw [h]
    rw [sub_neg_eq_add, ← sub_eq_add_neg, add_comm]
  rcases le_total 0 a with ha | ha
  · have h := three_point hs hφ h2 ha (abs_nonneg c) (by rwa [abs_of_nonneg ha] at hac)
    rw [habs, sq_abs] at h
    subst hPQ
    linarith [mul_nonneg (sub_nonneg.mpr hQ) hbend]
  · have h := three_point_neg hs hφ h2 ha (abs_nonneg c) (by rwa [abs_of_nonpos ha] at hac)
    rw [habs, sq_abs] at h
    subst hPQ
    linarith [mul_nonneg (sub_nonneg.mpr hP) hbend]

end ConvexRoofs
