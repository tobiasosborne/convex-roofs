import ConvexRoofs.Density.Sites

/-!
# Coins

A site is one pair on the span of `|00⟩` (`false`) and `|11⟩` (`true`). `N` sites have the basis states
`x : Fin N → Bool`, the words of `N` bits, and `count x` is the number of ones. `E(s) = h((1 + √(1 - s²))/2)` with `h`
the entropy of a coin. All logarithms are natural; every term scales with the base, so the base is immaterial.

* `E_monotoneOn`, `E_convexOn`, `E_le_binEntropy`: `E` is increasing and convex on `[0,1]`, and `E(2|c|) ≤ h(p)` for a
  state with diagonal `(p, 1 - p)` and off-diagonal entry `c`.
* `sum_sites_le_entropy`, `density_le_entropy`: the entropy of the word is at least `N E(s)`.
* `le_meanLogChoose`, `exists_meanLogChoose_le`, `coins`: the least mean of `log (N choose K)` at a given density lies
  between `N E(s) - log(N + 1)` and `N E(s)`.
* `roof_coinCost`: the entanglement of formation of a state on the span of `|00⟩` and `|11⟩` is `E(s)`.
-/

open Matrix Finset Real
open scoped ComplexOrder

namespace ConvexRoofs
namespace Coins

/-- `E(s) = h((1 + √(1 - s²))/2)`, where `h` is the entropy of a coin (natural logarithm). -/
noncomputable def E (s : ℝ) : ℝ := binEntropy ((1 + √(1 - s ^ 2)) / 2)

lemma E_nonneg (s : ℝ) : 0 ≤ E s := by
  have h : √(1 - s ^ 2) ≤ 1 := 
    Real.sqrt_le_iff.mpr ⟨zero_le_one, by nlinarith [sq_nonneg s]⟩
  exact binEntropy_nonneg (by positivity) (by linarith)

lemma continuous_E : Continuous E := by
  unfold E; fun_prop

/-- `E` is increasing on `[0,1]`. -/
theorem E_monotoneOn : MonotoneOn E (Set.Icc 0 1) := by
  intro s hs t ht hst
  have h : √(1 - t ^ 2) ≤ √(1 - s ^ 2) :=
    Real.sqrt_le_sqrt (by nlinarith [hs.1, ht.1])
  have h1 : √(1 - s ^ 2) ≤ 1 := 
    Real.sqrt_le_iff.mpr ⟨zero_le_one, by nlinarith [sq_nonneg s]⟩
  have h0 := Real.sqrt_nonneg (1 - t ^ 2)
  exact binEntropy_strictAntiOn.antitoneOn (Set.mem_Icc.mpr ⟨by linarith, by linarith⟩)
    (Set.mem_Icc.mpr ⟨by linarith, by linarith⟩) (by linarith)

/-- `arsinh x / x` decreases for `x > 0`, because `sinh` is convex there. -/
lemma arsinh_div_antitoneOn : AntitoneOn (fun x => arsinh x / x) (Set.Ioi 0) := by
  have hc : ConvexOn ℝ (Set.Ici 0) sinh := by
    refine MonotoneOn.convexOn_of_deriv (convex_Ici 0) continuous_sinh.continuousOn
      differentiable_sinh.differentiableOn ?_
    rw [Real.deriv_sinh, interior_Ici]
    exact cosh_strictMonoOn.monotoneOn.mono Set.Ioi_subset_Ici_self
  intro x hx y hy hxy
  rw [Set.mem_Ioi] at hx hy
  have hu := arsinh_pos_iff.mpr hx
  have hv := arsinh_pos_iff.mpr hy
  have h := hc.secant_mono (a := 0) (x := arsinh x) (y := arsinh y) Set.self_mem_Ici hu.le hv.le
    hu.ne' hv.ne' (arsinh_le_arsinh.mpr hxy)
  simp only [sinh_arsinh, sinh_zero, sub_zero] at h
  rw [div_le_div_iff₀ hu hv] at h
  change arsinh y / y ≤ arsinh x / x
  rw [div_le_div_iff₀ hy hx]
  linarith

lemma arsinh_eq_log {s z : ℝ} (h0 : 0 < s) (hz : 0 < z) (h : z ^ 2 = 1 - s ^ 2) :
    arsinh (z / s) = log (1 + z) - log s := by
  have h1 : 1 + (z / s) ^ 2 = (1 / s) ^ 2 := by
    rw [div_pow, h]; field_simp; ring
  rw [arsinh, h1, Real.sqrt_sq (by positivity), ← add_div, add_comm z,
    log_div (by positivity) h0.ne']

lemma slope_eq {s z : ℝ} (h0 : 0 < s) (hz : 0 < z) (h : z ^ 2 = 1 - s ^ 2) :
    (log (1 - (1 + z) / 2) - log ((1 + z) / 2)) * (-s / z / 2) = arsinh (z / s) / (z / s) := by
  have h3 : (1 : ℝ) - (1 + z) / 2 = s ^ 2 / (1 + z) / 2 := by
    rw [eq_div_iff two_ne_zero, eq_div_iff (by positivity)]; linarith
  rw [arsinh_eq_log h0 hz h, h3, log_div (by positivity) two_ne_zero,
    log_div (by positivity) two_ne_zero, log_div (by positivity) (by positivity), log_pow]
  generalize log (1 + z) = A
  generalize log s = B
  field_simp
  push_cast
  ring

lemma hasDerivAt_E {s : ℝ} (h0 : 0 < s) (h1 : s < 1) :
    HasDerivAt E (arsinh (√(1 - s ^ 2) / s) / (√(1 - s ^ 2) / s)) s := by
  have hz2 : 0 < 1 - s ^ 2 := by nlinarith
  have hd : HasDerivAt (fun s : ℝ => (1 + √(1 - s ^ 2)) / 2) (-s / √(1 - s ^ 2) / 2) s := by
    refine ((((hasDerivAt_pow 2 s).const_sub 1).sqrt hz2.ne').const_add 1 |>.div_const 2).congr_deriv ?_
    push_cast
    rw [pow_one, neg_div, mul_div_mul_left _ _ two_ne_zero, ← neg_div]
  have hzpos : 0 < √(1 - s ^ 2) := Real.sqrt_pos.mpr hz2
  have hzsq : √(1 - s ^ 2) ^ 2 = 1 - s ^ 2 := Real.sq_sqrt hz2.le
  have hz1 : √(1 - s ^ 2) < 1 := by nlinarith
  rw [← slope_eq h0 hzpos hzsq]
  have hb := hasDerivAt_binEntropy (p := (1 + √(1 - s ^ 2)) / 2) (by positivity) (by linarith)
  exact HasDerivAt.comp s (h₂ := binEntropy) (h := fun s : ℝ => (1 + √(1 - s ^ 2)) / 2) hb hd

/-- `E` is convex on `[0,1]`: its slope at `s = 1 / cosh u` is `u / sinh u`, which decreases in `u`. -/
theorem E_convexOn : ConvexOn ℝ (Set.Icc 0 1) E := by
  refine MonotoneOn.convexOn_of_deriv (convex_Icc 0 1) continuous_E.continuousOn ?_ ?_
  · rw [interior_Icc]
    exact fun s hs => (hasDerivAt_E hs.1 hs.2).differentiableAt.differentiableWithinAt
  · rw [interior_Icc]
    intro s hs t ht hst
    rw [(hasDerivAt_E hs.1 hs.2).deriv, (hasDerivAt_E ht.1 ht.2).deriv]
    have hs0 : 0 < s := hs.1
    have ht0 : 0 < t := ht.1
    have h1 : 0 < √(1 - s ^ 2) := Real.sqrt_pos.mpr (by nlinarith [hs.2])
    have h2 : 0 < √(1 - t ^ 2) := Real.sqrt_pos.mpr (by nlinarith [ht.2])
    refine arsinh_div_antitoneOn (Set.mem_Ioi.mpr (by positivity)) (Set.mem_Ioi.mpr (by positivity)) ?_
    gcongr

/-- A pure state with diagonal `(p, 1 - p)` has off-diagonal modulus `√(p(1-p))`, and `E` gives back its entropy. -/
lemma E_two_mul_sqrt {p : ℝ} (h0 : 0 ≤ p) (h1 : p ≤ 1) : E (2 * √(p * (1 - p))) = binEntropy p := by
  have h : 1 - (2 * √(p * (1 - p))) ^ 2 = (1 - 2 * p) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (mul_nonneg h0 (by linarith))]; ring
  rw [E, h, Real.sqrt_sq_eq_abs]
  rcases abs_cases (1 - 2 * p) with ⟨h, -⟩ | ⟨h, -⟩ <;> rw [h]
  · rw [show (1 + (1 - 2 * p)) / 2 = 1 - p by ring, binEntropy_one_sub]
  · rw [show (1 + -(1 - 2 * p)) / 2 = p by ring]

/-- Among the states with off-diagonal entry `c`, the entropy of the diagonal `(p, 1 - p)` is at least `E(2|c|)`. -/
theorem E_le_binEntropy {p : ℝ} {c : ℂ} (h0 : 0 ≤ p) (h1 : p ≤ 1) (hc : ‖c‖ ≤ √(p * (1 - p))) :
    E (2 * ‖c‖) ≤ binEntropy p := by
  have h : √(p * (1 - p)) ≤ 1 / 2 := by
    rw [Real.sqrt_le_left (by norm_num)]; nlinarith [sq_nonneg (1 - 2 * p)]
  rw [← E_two_mul_sqrt h0 h1]
  exact E_monotoneOn ⟨by positivity, by linarith⟩ ⟨by positivity, by linarith⟩ (by linarith)

/-! ### The same for matrices of any trace -/

/-- `t E(2|c|/t)`: the value `E(2|c|)` for a matrix of trace `t` with off-diagonal entry `c`. -/
noncomputable def Eh (t : ℝ) (c : ℂ) : ℝ := t * E (2 * ‖c‖ / t)

lemma Eh_one (c : ℂ) : Eh 1 c = E (2 * ‖c‖) := by simp [Eh]

lemma Eh_nonneg {t : ℝ} (ht : 0 ≤ t) (c : ℂ) : 0 ≤ Eh t c := mul_nonneg ht (E_nonneg _)

/-- Convexity and monotonicity of `E` in one line: mixing does not raise the total. -/
lemma Eh_add_le {t u : ℝ} {c d : ℂ} (hc : 2 * ‖c‖ ≤ t) (hd : 2 * ‖d‖ ≤ u) :
    Eh (t + u) (c + d) ≤ Eh t c + Eh u d := by
  have ht : 0 ≤ t := le_trans (by positivity) hc
  have hu : 0 ≤ u := le_trans (by positivity) hd
  rcases ht.eq_or_lt with rfl | ht
  · have : c = 0 := norm_eq_zero.mp (by linarith [norm_nonneg c])
    simp [this, Eh]
  rcases hu.eq_or_lt with rfl | hu
  · have : d = 0 := norm_eq_zero.mp (by linarith [norm_nonneg d])
    simp [this, Eh]
  have mem : ∀ {t : ℝ} {c : ℂ}, 0 < t → 2 * ‖c‖ ≤ t → 2 * ‖c‖ / t ∈ Set.Icc (0 : ℝ) 1 :=
    fun ht h => ⟨by positivity, (div_le_one ht).mpr h⟩
  have h1 := E_convexOn.2 (mem ht hc) (mem hu hd) (show 0 ≤ t / (t + u) by positivity)
    (show 0 ≤ u / (t + u) by positivity) (by field_simp)
  have h2 : (t / (t + u)) • (2 * ‖c‖ / t) + (u / (t + u)) • (2 * ‖d‖ / u) = (2 * ‖c‖ + 2 * ‖d‖) / (t + u) := by
    simp only [smul_eq_mul]; field_simp
  have hn := norm_add_le c d
  have h3 : E (2 * ‖c + d‖ / (t + u)) ≤ E ((2 * ‖c‖ + 2 * ‖d‖) / (t + u)) := by
    refine E_monotoneOn (mem (by positivity) (by linarith)) ⟨by positivity, ?_⟩ (by gcongr; linarith)
    rw [div_le_one (by positivity)]; linarith
  rw [h2] at h1
  simp only [smul_eq_mul] at h1
  calc Eh (t + u) (c + d) ≤ (t + u) * (t / (t + u) * E (2 * ‖c‖ / t) + u / (t + u) * E (2 * ‖d‖ / u)) :=
        mul_le_mul_of_nonneg_left (h3.trans h1) (by positivity)
    _ = Eh t c + Eh u d := by unfold Eh; field_simp

lemma Eh_sum_le {κ : Type*} (s : Finset κ) (t : κ → ℝ) (c : κ → ℂ) (h : ∀ k ∈ s, 2 * ‖c k‖ ≤ t k) :
    Eh (∑ k ∈ s, t k) (∑ k ∈ s, c k) ≤ ∑ k ∈ s, Eh (t k) (c k) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [Eh]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha, Finset.sum_insert ha]
    have hs := fun k hk => h k (Finset.mem_insert_of_mem hk)
    have h1 : 2 * ‖∑ k ∈ s, c k‖ ≤ ∑ k ∈ s, t k := by
      calc 2 * ‖∑ k ∈ s, c k‖ ≤ 2 * ∑ k ∈ s, ‖c k‖ := by gcongr; exact norm_sum_le _ _
        _ = ∑ k ∈ s, 2 * ‖c k‖ := Finset.mul_sum _ _ _
        _ ≤ _ := Finset.sum_le_sum hs
    exact (Eh_add_le (h a (Finset.mem_insert_self _ _)) h1).trans (by gcongr; exact ih hs)

lemma entropy_two {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    negMulLog a + negMulLog b - negMulLog (a + b) = (a + b) * binEntropy (a / (a + b)) := by
  rcases (add_nonneg ha hb).eq_or_lt with h | h
  · have h1 : a = 0 := by linarith
    have h2 : b = 0 := by linarith
    simp [h1, h2]
  · have h1 : a = (a + b) * (a / (a + b)) := by field_simp
    have h2 : b = (a + b) * (1 - a / (a + b)) := by field_simp; ring
    have e1 := negMulLog_mul (a + b) (a / (a + b))
    have e2 := negMulLog_mul (a + b) (1 - a / (a + b))
    rw [← h1] at e1
    rw [← h2] at e2
    rw [e1, e2, binEntropy_eq_negMulLog_add_negMulLog_one_sub]; ring

lemma sqrt_div_add {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : 0 < a + b) :
    √(a / (a + b) * (1 - a / (a + b))) = √(a * b) / (a + b) := by
  rw [show a / (a + b) * (1 - a / (a + b)) = a * b / (a + b) ^ 2 by field_simp; ring,
    Real.sqrt_div (by positivity), Real.sqrt_sq h.le]

/-- The entropy of the diagonal of a two by two matrix is at least `t E(2|c|/t)`. -/
lemma Eh_le {a b : ℝ} {c : ℂ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : ‖c‖ ≤ √(a * b)) :
    Eh (a + b) c ≤ negMulLog a + negMulLog b - negMulLog (a + b) := by
  rw [entropy_two ha hb]
  rcases (add_nonneg ha hb).eq_or_lt with h | h
  · simp [Eh, ← h]
  refine mul_le_mul_of_nonneg_left ?_ h.le
  have h1 := E_le_binEntropy (p := a / (a + b)) (c := c / ((a + b : ℝ) : ℂ)) (by positivity)
    (by rw [div_le_one h]; linarith) (by
      rw [sqrt_div_add ha hb h, norm_div, Complex.norm_real, Real.norm_of_nonneg h.le]; gcongr)
  rwa [norm_div, Complex.norm_real, Real.norm_of_nonneg h.le, ← mul_div_assoc] at h1

/-- Equality for a pure state. -/
lemma Eh_eq {a b : ℝ} {c : ℂ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : ‖c‖ = √(a * b)) :
    Eh (a + b) c = negMulLog a + negMulLog b - negMulLog (a + b) := by
  rw [entropy_two ha hb]
  rcases (add_nonneg ha hb).eq_or_lt with h | h
  · simp [Eh, ← h]
  rw [Eh, hc, mul_div_assoc, ← sqrt_div_add ha hb h, E_two_mul_sqrt (by positivity)
    (by rw [div_le_one h]; linarith)]

lemma two_mul_sqrt_le {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) : 2 * √(a * b) ≤ a + b := by
  have : √(a * b) ≤ (a + b) / 2 := by
    rw [Real.sqrt_le_left (by positivity)]; nlinarith [sq_nonneg (a - b)]
  linarith

/-! ### Words -/

/-- The number of sites found in `|11⟩`. -/
def count {N : ℕ} (x : Fin N → Bool) : ℕ := #{k | x k = true}

lemma count_le {N : ℕ} (x : Fin N → Bool) : count x ≤ N :=
  (Finset.card_le_univ _).trans_eq (Fintype.card_fin N)

lemma choose_count_pos {N : ℕ} (x : Fin N → Bool) : 0 < N.choose (count x) :=
  Nat.choose_pos (count_le x)

/-- There are `N.choose m` words with `m` ones. -/
lemma sum_count {N : ℕ} (f : ℕ → ℝ) :
    ∑ x : Fin N → Bool, f (count x) = ∑ m ∈ range (N + 1), (N.choose m : ℝ) * f m := by
  have h := Finset.sum_powerset_apply_card f (x := (univ : Finset (Fin N)))
  rw [Finset.powerset_univ, Finset.card_univ, Fintype.card_fin] at h
  simp only [nsmul_eq_mul] at h
  rw [← h]
  refine Finset.sum_bij' (fun x _ => ({k | x k = true} : Finset (Fin N))) (fun s _ k => decide (k ∈ s))
    (by simp) (by simp) ?_ ?_ (fun x _ => rfl)
  · intro x _; ext k; simp
  · intro s _; ext k; simp

/-- The entropy of a word is at most `log (N + 1)` plus the mean of `log (N choose K)`, for every
probability distribution of words: the count has at most `N + 1` values, and at most `N choose K` words share one. -/
lemma entropy_le {N : ℕ} {P : (Fin N → Bool) → ℝ} (h0 : ∀ x, 0 ≤ P x) (h1 : ∑ x, P x = 1) :
    ∑ x, negMulLog (P x) ≤ log (N + 1) + ∑ x, P x * log (N.choose (count x)) := by
  have hN : (0 : ℝ) < N + 1 := by positivity
  have key : ∀ x, negMulLog (P x) ≤ P x * log (N + 1) + P x * log (N.choose (count x))
      + (((N.choose (count x) : ℝ))⁻¹ * ((N : ℝ) + 1)⁻¹ - P x) := by
    intro x
    have hC : (0 : ℝ) < N.choose (count x) := by exact_mod_cast choose_count_pos x
    have hR : 0 < (N.choose (count x) : ℝ)⁻¹ * ((N : ℝ) + 1)⁻¹ := by positivity
    rcases (h0 x).eq_or_lt with h | h
    · rw [← h]; simpa using hR.le
    have h2 := Real.log_le_sub_one_of_pos (div_pos hR h)
    rw [log_div hR.ne' h.ne', log_mul (by positivity) (by positivity), log_inv, log_inv] at h2
    have h3 := mul_le_mul_of_nonneg_left h2 h.le
    rw [mul_sub (P x) (_ / P x) 1, mul_div_cancel₀ _ h.ne'] at h3
    rw [negMulLog]; linarith
  have h2 : ∑ x : Fin N → Bool, ((N.choose (count x) : ℝ))⁻¹ * ((N : ℝ) + 1)⁻¹ = 1 := by
    rw [sum_count fun m => ((N.choose m : ℝ))⁻¹ * ((N : ℝ) + 1)⁻¹]
    rw [Finset.sum_congr rfl (g := fun _ => ((N : ℝ) + 1)⁻¹) fun m hm => ?_]
    · simp; field_simp
    · have : (0 : ℝ) < N.choose m := by
        exact_mod_cast Nat.choose_pos (Nat.lt_succ_iff.mp (Finset.mem_range.mp hm))
      field_simp
  calc _ ≤ _ := Finset.sum_le_sum fun x _ => key x
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_sub_distrib, h2, h1,
        ← Finset.sum_mul, h1]; ring

/-- If words with the same count are equally likely, the mean of `log (N choose K)` is at most the entropy
of the word. -/
lemma mean_log_choose_le {N : ℕ} {P : (Fin N → Bool) → ℝ} (h0 : ∀ x, 0 ≤ P x) (h1 : ∑ x, P x = 1)
    (hP : ∀ x y, count x = count y → P x = P y) :
    ∑ x, P x * log (N.choose (count x)) ≤ ∑ x, negMulLog (P x) := by
  refine Finset.sum_le_sum fun x _ => ?_
  rcases (h0 x).eq_or_lt with h | h
  · simp [← h]
  have hC : (0 : ℝ) < N.choose (count x) := by exact_mod_cast choose_count_pos x
  have h2 : (N.choose (count x) : ℝ) * P x ≤ 1 := by
    have h3 := sum_count (N := N) fun m => if m = count x then P x else 0
    simp only [mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_range,
      Nat.lt_succ_of_le (count_le x), ite_true] at h3
    rw [← h3, ← h1]
    refine Finset.sum_le_sum fun y _ => ?_
    split_ifs with hy
    · exact (hP _ _ hy.symm).le
    · exact h0 y
  have h3 : log (N.choose (count x)) ≤ -log (P x) := by
    rw [← log_inv]
    exact log_le_log hC (by rwa [le_inv_comm₀ hC h, ← one_div, le_div_iff₀ hC, mul_comm] )
  rw [negMulLog]
  nlinarith [mul_le_mul_of_nonneg_left h3 h.le]

/-! ### Products -/

/-- The product vector `ψ ⊗ ⋯ ⊗ ψ` of `N` sites. -/
def power (N : ℕ) (ψ : Bool → ℂ) : (Fin N → Bool) → ℂ := fun x => ∏ k, ψ (x k)

lemma sum_prod_words {R : Type*} [CommSemiring R] {N : ℕ} (g : Fin N → Bool → R) :
    ∑ x : Fin N → Bool, ∏ k, g k (x k) = ∏ k, ∑ b, g k b := (Fintype.prod_sum g).symm

/-- Every site of a product vector has the matrix of its factor. -/
lemma site_power {N : ℕ} {ψ : Bool → ℂ} (h : normSq ψ = 1) (k : Fin N) :
    site k (proj (power N ψ)) = proj ψ := by
  ext i j
  have hψ : ∑ b, ψ b * star (ψ b) = 1 := by
    have : ∀ b, ψ b * star (ψ b) = ((‖ψ b‖ ^ 2 : ℝ) : ℂ) := fun b => by
      rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
    simp only [this, ← Complex.ofReal_sum]
    exact_mod_cast h
  let g : Fin N → Bool → ℂ := fun l b =>
    if l = k then (if b = i then ψ i * star (ψ j) else 0) else ψ b * star (ψ b)
  have h1 : ∀ z : Fin N → Bool, (if z k = i then proj (power N ψ) z (Function.update z k j) else 0)
      = ∏ l, g l (z l) := by
    intro z
    rw [← Finset.mul_prod_erase univ _ (Finset.mem_univ k)]
    have h2 : ∏ l ∈ univ.erase k, g l (z l) = ∏ l ∈ univ.erase k, ψ (z l) * star (ψ (z l)) :=
      Finset.prod_congr rfl fun l hl => by simp [g, Finset.ne_of_mem_erase hl]
    rw [h2]
    by_cases hz : z k = i
    · simp only [hz, ite_true, g, proj_apply, power]
      rw [← Finset.mul_prod_erase univ _ (Finset.mem_univ k),
        ← Finset.mul_prod_erase univ (fun l => ψ (Function.update z k j l)) (Finset.mem_univ k),
        Finset.prod_congr rfl (f := fun l => ψ (Function.update z k j l)) (g := fun l => ψ (z l))
          fun l hl => by rw [Function.update_of_ne (Finset.ne_of_mem_erase hl)]]
      rw [Function.update_self, hz, star_mul', star_prod, Finset.prod_mul_distrib]; ring
    · simp [hz, g]
  simp only [site, h1]
  rw [sum_prod_words, ← Finset.mul_prod_erase univ _ (Finset.mem_univ k),
    Finset.prod_eq_one fun l hl => ?_]
  · simp [g, proj_apply]
  · simp only [g, Finset.ne_of_mem_erase hl, ite_false]; exact hψ

lemma normSq_power {N : ℕ} {ψ : Bool → ℂ} (h : normSq ψ = 1) : normSq (power N ψ) = 1 := by
  simp only [normSq, power, norm_prod, ← Finset.prod_pow]
  rw [sum_prod_words (fun _ b => ‖ψ b‖ ^ 2)]
  exact Finset.prod_eq_one fun _ _ => h

lemma prod_word {N : ℕ} (p : Bool → ℝ) (x : Fin N → Bool) :
    ∏ k, p (x k) = p true ^ count x * p false ^ (N - count x) := by
  have h : ∀ k, p (x k) = if x k = true then p true else p false := fun k => by
    cases x k <;> simp
  rw [Finset.prod_congr rfl fun k _ => h k, Finset.prod_ite, Finset.prod_const, Finset.prod_const]
  congr 2
  have := Finset.card_filter_add_card_filter_not (s := (univ : Finset (Fin N))) (fun k => x k = true)
  rw [Finset.card_univ, Fintype.card_fin] at this
  unfold count; omega

/-- `N` independent coins have `N` times the entropy of one. -/
lemma entropy_prod (N : ℕ) {p : Bool → ℝ} (h1 : ∑ b, p b = 1) :
    ∑ x : Fin N → Bool, negMulLog (∏ k, p (x k)) = N * ∑ b, negMulLog (p b) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [← (Fin.consEquiv fun _ => Bool).sum_comp, Fintype.sum_prod_type]
    have h : ∀ b (y : Fin N → Bool), negMulLog (∏ k, p (Fin.consEquiv (fun _ => Bool) (b, y) k))
        = (∏ k, p (y k)) * negMulLog (p b) + p b * negMulLog (∏ k, p (y k)) := fun b y => by
      rw [Fin.prod_univ_succ]; exact negMulLog_mul _ _
    simp only [h, Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.mul_sum, ih]
    rw [sum_prod_words (fun _ => p), h1]
    simp; ring

/-! ### Two by two matrices -/

lemma re_diag_nonneg {X : Type*} {A : Matrix X X ℂ} (hA : A.PosSemidef) (x : X) : 0 ≤ (A x x).re :=
  (Complex.le_def.mp hA.diag_nonneg).1

/-- The off-diagonal entry of a positive two by two matrix is at most the root of the product of the diagonal. -/
lemma norm_offdiag_le {A : Matrix Bool Bool ℂ} (hA : A.PosSemidef) :
    ‖A false true‖ ≤ √((A false false).re * (A true true).re) := by
  have h := (hA.submatrix ![false, true]).det_nonneg
  rw [Matrix.det_fin_two] at h
  simp only [submatrix_apply, Matrix.cons_val_zero, Matrix.cons_val_one] at h
  have h1 : A true false = star (A false true) := (hA.1.apply true false).symm
  have h2 : ∀ b, (A b b).im = 0 := fun b => ((Complex.le_def.mp (hA.diag_nonneg (i := b))).2).symm
  have h3 := (Complex.le_def.mp h).1
  rw [h1, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq] at h3
  simp only [Complex.zero_re, Complex.sub_re, Complex.mul_re, h2, Complex.ofReal_re, mul_zero, sub_zero] at h3
  exact Real.le_sqrt_of_sq_le (by linarith)

lemma sum_bool (f : Bool → ℝ) : ∑ b, f b = f false + f true := by
  rw [Fintype.sum_bool, add_comm]

/-! ### Reading the first site -/

/-- The matrix of the later sites when the first is found in `b`. Its trace is the probability of `b`. -/
def block {N : ℕ} (ω : Matrix (Fin (N + 1) → Bool) (Fin (N + 1) → Bool) ℂ) (b : Bool) :
    Matrix (Fin N → Bool) (Fin N → Bool) ℂ :=
  ω.submatrix (fun y => Fin.cons b y) (fun y => Fin.cons b y)

lemma sum_cons {N : ℕ} {M : Type*} [AddCommMonoid M] (f : (Fin (N + 1) → Bool) → M) :
    ∑ x, f x = ∑ b : Bool, ∑ y : Fin N → Bool, f (Fin.cons b y) := by
  rw [← (Fin.consEquiv fun _ => Bool).sum_comp, Fintype.sum_prod_type]; rfl

lemma site_zero {N : ℕ} (ω : Matrix (Fin (N + 1) → Bool) (Fin (N + 1) → Bool) ℂ) :
    site 0 ω = ∑ y : Fin N → Bool, ω.submatrix (fun b => Fin.cons b y) (fun b => Fin.cons b y) := by
  ext i j
  rw [site, sum_cons, Finset.sum_comm, Matrix.sum_apply]
  refine Finset.sum_congr rfl fun y _ => ?_
  simp [Fin.update_cons_zero]

lemma site_succ {N : ℕ} (ω : Matrix (Fin (N + 1) → Bool) (Fin (N + 1) → Bool) ℂ) (k : Fin N) :
    site k.succ ω = ∑ b, site k (block ω b) := by
  ext i j
  rw [site, sum_cons, Matrix.sum_apply]
  refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun y _ => ?_
  simp [block, Fin.cons_update]

/-- The two bounds behind "read the bits in order", for a positive matrix `ω` of any trace. -/
lemma sites_aux {N : ℕ} (ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ) (hω : ω.PosSemidef) :
    (∀ k, 2 * ‖site k ω false true‖ ≤ ∑ x, (ω x x).re) ∧
    ∑ k, Eh (∑ x, (ω x x).re) (site k ω false true) ≤
      ∑ x, negMulLog (ω x x).re - negMulLog (∑ x, (ω x x).re) := by
  induction N with
  | zero => simp
  | succ N ih =>
    have hb : ∀ b, (block ω b).PosSemidef := fun b => hω.submatrix _
    have hsum : ∑ x, (ω x x).re = ∑ b, ∑ y, (block ω b y y).re := sum_cons _
    have h0 : (site 0 ω).PosSemidef := by
      rw [site_zero]; exact posSemidef_sum _ fun y _ => hω.submatrix _
    have hd : ∀ b, (site 0 ω b b).re = ∑ y, (block ω b y y).re := fun b => by
      rw [site_zero, Matrix.sum_apply, Complex.re_sum]; rfl
    have hT : ∀ b, 0 ≤ ∑ y, (block ω b y y).re := fun b => hd b ▸ re_diag_nonneg h0 b
    have hc := norm_offdiag_le h0
    rw [hd, hd] at hc
    have hs : ∀ k : Fin N, site k.succ ω false true = ∑ b, site k (block ω b) false true := fun k => by
      rw [site_succ, Matrix.sum_apply]
    constructor
    · intro k
      refine Fin.cases ?_ (fun k => ?_) k
      · rw [hsum, sum_bool]
        exact (mul_le_mul_of_nonneg_left hc zero_le_two).trans (two_mul_sqrt_le (hT _) (hT _))
      · rw [hs, hsum, Fintype.sum_bool, Fintype.sum_bool]
        have h1 := (ih _ (hb true)).1 k
        have h2 := (ih _ (hb false)).1 k
        linarith [norm_add_le (site k (block ω true) false true) (site k (block ω false) false true)]
    · have h1 := Eh_le (hT false) (hT true) hc
      have h2 : ∑ k : Fin N, Eh (∑ x, (ω x x).re) (site k.succ ω false true) ≤
          ∑ b, (∑ y, negMulLog (block ω b y y).re - negMulLog (∑ y, (block ω b y y).re)) := by
        refine le_trans ?_ (Finset.sum_le_sum fun b _ => (ih _ (hb b)).2)
        rw [Finset.sum_comm]
        refine Finset.sum_le_sum fun k _ => ?_
        rw [hs, hsum]
        exact Eh_sum_le _ _ _ fun b _ => (ih _ (hb b)).1 k
      have h3 : ∑ x, negMulLog (ω x x).re = ∑ b, ∑ y, negMulLog (block ω b y y).re := sum_cons _
      rw [Fin.sum_univ_succ, h3]
      rw [Finset.sum_sub_distrib, sum_bool fun b => negMulLog (∑ y, (block ω b y y).re)] at h2
      rw [hsum] at h2 ⊢
      rw [sum_bool fun b => ∑ y, (block ω b y y).re] at h2 ⊢
      linarith

lemma sum_diag {X : Type*} [Fintype X] {ω : Matrix X X ℂ} (h1 : ω.trace = 1) : ∑ x, (ω x x).re = 1 := by
  have := congrArg Complex.re h1
  rwa [Matrix.trace, Complex.re_sum, Complex.one_re] at this

/-- **The entropy of a word, site by site** (node ln-density / bk-coins). Measure every site of a state `ω` of `N`
sites in the basis `|00⟩, |11⟩`. The entropy of the word of `N` bits is at least `∑ k, E(2|c k|)`, where `c k` is
the off-diagonal entry of the reduced matrix of site `k`. The state need not be bosonic. Logarithms are natural;
the base is immaterial, since every term scales with it. -/
theorem sum_sites_le_entropy {N : ℕ} {ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ}
    (hω : ω.PosSemidef) (h1 : ω.trace = 1) :
    ∑ k, E (2 * ‖site k ω false true‖) ≤ ∑ x, negMulLog (ω x x).re := by
  have h := (sites_aux ω hω).2
  simpa only [sum_diag h1, Eh_one, negMulLog_one, sub_zero] using h

/-- **The entropy of a word from the density** (node ln-density / bk-coins). The entropy of the word of `N` bits is
at least `N E(2|c|)`, where `c` is the off-diagonal entry of the density. Natural logarithm; the base is immaterial. -/
theorem density_le_entropy {N : ℕ} {ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ}
    (hω : ω.PosSemidef) (h1 : ω.trace = 1) :
    N * E (2 * ‖density ω false true‖) ≤ ∑ x, negMulLog (ω x x).re := by
  refine le_trans ?_ (sum_sites_le_entropy hω h1)
  have h2 := (sites_aux ω hω).1
  simp only [sum_diag h1] at h2
  have h := Eh_sum_le univ (fun _ : Fin N => (1 : ℝ)) (fun k => site k ω false true) fun k _ => h2 k
  simp only [Eh_one, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one] at h
  refine le_trans (le_of_eq ?_) h
  rw [Eh, density, Matrix.smul_apply, Matrix.sum_apply, smul_eq_mul, norm_mul, norm_inv, Fintype.card_fin,
    Complex.norm_natCast]
  congr 2; ring

/-- The mean of `log (N choose K)`, where `K` is the number of sites found in `|11⟩` in the state `ω`. -/
noncomputable def meanLogChoose {N : ℕ} (ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ) : ℝ :=
  ∑ x, (ω x x).re * log (N.choose (count x))

/-- **Coins, lower bound** (node ln-density / bk-coins). `N E(s) - log(N + 1) ≤ 𝔼 log (N choose K)` with
`s = 2|c|`, `c` the off-diagonal entry of the density. It holds for every state of `N` sites, bosonic or not.
Natural logarithm; the base is immaterial. -/
theorem le_meanLogChoose {N : ℕ} {ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ}
    (hω : ω.PosSemidef) (h1 : ω.trace = 1) :
    N * E (2 * ‖density ω false true‖) - log (N + 1) ≤ meanLogChoose ω := by
  have h2 := density_le_entropy hω h1
  have h3 := entropy_le (fun x => re_diag_nonneg hω x) (sum_diag h1)
  unfold meanLogChoose; linarith

/-! ### Two pure states -/

/-- The pure state with diagonal `(r, 1 - r)` and off-diagonal entry `c`, `|c|² = r (1 - r)`. -/
lemma exists_pure {r : ℝ} {c : ℂ} (h0 : 0 ≤ r) (h1 : r ≤ 1) (hc : ‖c‖ ^ 2 = r * (1 - r)) :
    ∃ ψ : Bool → ℂ, ‖ψ false‖ ^ 2 = r ∧ ‖ψ true‖ ^ 2 = 1 - r ∧ ψ false * star (ψ true) = c := by
  have h1' : 0 ≤ 1 - r := by linarith
  have hu : ‖Complex.exp (Complex.arg c * Complex.I)‖ = 1 := Complex.norm_exp_ofReal_mul_I _
  refine ⟨fun b => if b then (√(1 - r) : ℂ) * star (Complex.exp (Complex.arg c * Complex.I)) else (√r : ℂ),
    ?_, ?_, ?_⟩
  · simp [Complex.norm_real, Real.sq_sqrt h0]
  · simp only [ite_true, norm_mul, norm_star, hu, mul_one, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    exact Real.sq_sqrt h1'
  · simp only [ite_true, Bool.false_eq_true, ite_false, star_mul', star_star]
    have h2 : ‖c‖ = √r * √(1 - r) := by
      rw [← Real.sqrt_mul h0, ← hc, Real.sqrt_sq (norm_nonneg c)]
    have h3 : star ((√(1 - r) : ℝ) : ℂ) = ((√(1 - r) : ℝ) : ℂ) := Complex.conj_ofReal _
    rw [h3, ← mul_assoc, ← Complex.ofReal_mul, ← h2, Complex.norm_mul_exp_arg_mul_I]

lemma normSq_bool (ψ : Bool → ℂ) : normSq ψ = ‖ψ false‖ ^ 2 + ‖ψ true‖ ^ 2 := sum_bool _

lemma sqrt_norm_eq (ψ : Bool → ℂ) :
    ‖ψ false * star (ψ true)‖ = √(‖ψ false‖ ^ 2 * ‖ψ true‖ ^ 2) := by
  rw [norm_mul, norm_star, ← mul_pow, Real.sqrt_sq (by positivity)]

lemma mul_star_self (z : ℂ) : z * star z = ((‖z‖ ^ 2 : ℝ) : ℂ) := by
  rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]

/-- A state is a mixture of two pure states with its own off-diagonal entry. -/
lemma exists_two_pure {ρ : Matrix Bool Bool ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    ∃ (q : ℝ) (ψ φ : Bool → ℂ), 0 ≤ q ∧ q ≤ 1 ∧ normSq ψ = 1 ∧ normSq φ = 1 ∧
      ψ false * star (ψ true) = ρ false true ∧ φ false * star (φ true) = ρ false true ∧
      (q : ℂ) • proj ψ + ((1 - q : ℝ) : ℂ) • proj φ = ρ := by
  have hd := sum_diag h1
  rw [sum_bool] at hd
  have ha := re_diag_nonneg hρ false
  have hb := re_diag_nonneg hρ true
  have hc := norm_offdiag_le hρ
  have hc2 : ‖ρ false true‖ ^ 2 ≤ (ρ false false).re * (ρ true true).re := by
    rw [← Real.sq_sqrt (mul_nonneg ha hb)]; gcongr
  have him : ∀ b, ρ b b = ((ρ b b).re : ℂ) := fun b =>
    Complex.ext rfl ((Complex.le_def.mp (hρ.diag_nonneg (i := b))).2).symm
  have hff := him false
  have htt := him true
  have htf : ρ true false = star (ρ false true) := (hρ.1.apply true false).symm
  set a := (ρ false false).re
  have hbe : (ρ true true).re = 1 - a := by linarith
  rw [hbe] at hc2 hb htt
  set c := ρ false true
  have hz2 : 0 ≤ 1 - 4 * ‖c‖ ^ 2 := by nlinarith [sq_nonneg (1 - 2 * a)]
  set z := √(1 - 4 * ‖c‖ ^ 2) with hz
  have hz0 : 0 ≤ z := Real.sqrt_nonneg _
  have hzsq : z ^ 2 = 1 - 4 * ‖c‖ ^ 2 := Real.sq_sqrt hz2
  have hz1 : z ≤ 1 := by nlinarith [sq_nonneg ‖c‖]
  have haz : |2 * a - 1| ≤ z := Real.abs_le_sqrt (by nlinarith)
  obtain ⟨hl, hu⟩ := abs_le.mp haz
  obtain ⟨ψ, p1, p2, p3⟩ := exists_pure (r := (1 + z) / 2) (c := c) (by linarith) (by linarith) (by nlinarith)
  obtain ⟨φ, f1, f2, f3⟩ := exists_pure (r := (1 - z) / 2) (c := c) (by linarith) (by linarith) (by nlinarith)
  obtain ⟨q, q0, q1, hq⟩ : ∃ q : ℝ, 0 ≤ q ∧ q ≤ 1 ∧ q * ((1 + z) / 2) + (1 - q) * ((1 - z) / 2) = a := by
    rcases hz0.eq_or_lt with h | h
    · exact ⟨0, le_rfl, zero_le_one, by rw [← h] at hl hu ⊢; linarith⟩
    · refine ⟨(a - (1 - z) / 2) / z, div_nonneg (by linarith) h.le, (div_le_one h).mpr (by linarith), ?_⟩
      field_simp; ring
  refine ⟨q, ψ, φ, q0, q1, by rw [normSq_bool, p1, p2]; ring, by rw [normSq_bool, f1, f2]; ring, p3, f3, ?_⟩
  have key : ∀ χ : Bool → ℂ, χ false * star (χ true) = c → χ true * star (χ false) = star c := fun χ h => by
    rw [← h, star_mul', star_star, mul_comm]
  ext i j
  simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, proj_apply]
  cases i <;> cases j
  · rw [mul_star_self, mul_star_self, p1, f1, hff, ← hq]; push_cast; ring
  · rw [p3, f3]; push_cast; ring
  · rw [key ψ p3, key φ f3, htf]; push_cast; ring
  · rw [mul_star_self, mul_star_self, p2, f2, htt, ← hq]; push_cast; ring

/-- The entropy of a pure state with off-diagonal entry `c` is `E(2|c|)`. -/
lemma entropy_pure {ψ : Bool → ℂ} {c : ℂ} (h1 : normSq ψ = 1) (hc : ψ false * star (ψ true) = c) :
    ∑ b, negMulLog (‖ψ b‖ ^ 2) = E (2 * ‖c‖) := by
  have h := Eh_eq (sq_nonneg _) (sq_nonneg _) (sqrt_norm_eq ψ)
  rw [← normSq_bool, h1, Eh_one, negMulLog_one, sub_zero, hc] at h
  rw [sum_bool, h]

/-! ### Condensates -/

/-- A matrix on `N` sites is bosonic if permuting the sites does nothing: `ω` maps into the symmetric vectors. -/
def IsBosonic {N : ℕ} (ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ) : Prop :=
  ∀ (σ : Equiv.Perm (Fin N)) (x y : Fin N → Bool), ω (x ∘ σ) y = ω x y

lemma isBosonic_power (N : ℕ) (ψ : Bool → ℂ) : IsBosonic (proj (power N ψ)) := fun σ x y => by
  rw [proj_apply, proj_apply]; congr 1
  exact Equiv.prod_comp σ fun k => ψ (x k)

lemma trace_proj {X : Type*} [Fintype X] (χ : X → ℂ) : (proj χ).trace = (normSq χ : ℂ) := by
  simp only [Matrix.trace, Matrix.diag, proj_apply, mul_star_self, normSq, Complex.ofReal_sum]

lemma proj_power_diag {N : ℕ} (ψ : Bool → ℂ) (x : Fin N → Bool) :
    (proj (power N ψ) x x).re = ∏ k, ‖ψ (x k)‖ ^ 2 := by
  rw [proj_apply, mul_star_self, Complex.ofReal_re, power, norm_prod, Finset.prod_pow]

/-- For a product of `N` equal pure states, the mean of `log (N choose K)` is at most `N E(2|c|)`. -/
lemma meanLogChoose_power {N : ℕ} {ψ : Bool → ℂ} {c : ℂ} (h1 : normSq ψ = 1)
    (hc : ψ false * star (ψ true) = c) : meanLogChoose (proj (power N ψ)) ≤ N * E (2 * ‖c‖) := by
  unfold meanLogChoose
  simp only [proj_power_diag]
  rw [← entropy_pure h1 hc, ← entropy_prod N (p := fun b => ‖ψ b‖ ^ 2) h1]
  refine mean_log_choose_le (fun x => by positivity) ?_ fun x y h => ?_
  · rw [sum_prod_words fun _ b => ‖ψ b‖ ^ 2]
    exact Finset.prod_eq_one fun _ _ => h1
  · rw [prod_word fun b => ‖ψ b‖ ^ 2, prod_word (fun b => ‖ψ b‖ ^ 2) y, h]

/-- **Coins, upper bound** (node ln-density / bk-coins). For `N ≥ 1` every state `ρ` on the span of `|00⟩` and `|11⟩`
is the density of a bosonic state of `N` sites with `𝔼 log (N choose K) ≤ N E(s)`, `s = 2|ρ 00,11|`. The state is a
mixture of two condensates. Natural logarithm; the base is immaterial. -/
theorem exists_meanLogChoose_le {N : ℕ} (hN : 1 ≤ N) {ρ : Matrix Bool Bool ℂ} (hρ : ρ.PosSemidef)
    (h1 : ρ.trace = 1) :
    ∃ ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ, ω.PosSemidef ∧ ω.trace = 1 ∧ IsBosonic ω ∧
      density ω = ρ ∧ meanLogChoose ω ≤ N * E (2 * ‖ρ false true‖) := by
  obtain ⟨q, ψ, φ, q0, q1, hψ, hφ, cψ, cφ, hmix⟩ := exists_two_pure hρ h1
  have q1' : 0 ≤ 1 - q := by linarith
  have hpsd : ∀ χ : (Fin N → Bool) → ℂ, (proj χ).PosSemidef := fun χ => posSemidef_vecMulVec_self_star χ
  refine ⟨(q : ℂ) • proj (power N ψ) + ((1 - q : ℝ) : ℂ) • proj (power N φ), ?_, ?_, ?_, ?_, ?_⟩
  · exact ((hpsd _).smul (Complex.zero_le_real.mpr q0)).add ((hpsd _).smul (Complex.zero_le_real.mpr q1'))
  · rw [Matrix.trace_add, Matrix.trace_smul, Matrix.trace_smul, trace_proj, trace_proj, normSq_power hψ,
      normSq_power hφ]
    simp
  · intro σ x y
    simp only [Matrix.add_apply, Matrix.smul_apply, isBosonic_power N ψ σ x y, isBosonic_power N φ σ x y]
  · have hs : ∀ k : Fin N,
        site k ((q : ℂ) • proj (power N ψ) + ((1 - q : ℝ) : ℂ) • proj (power N φ)) = ρ := fun k => by
      rw [site_add, site_smul, site_smul, site_power hψ, site_power hφ, hmix]
    have hN' : (N : ℂ) ≠ 0 := by exact_mod_cast (by omega : N ≠ 0)
    rw [density, Finset.sum_congr rfl fun k _ => hs k, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      ← Nat.cast_smul_eq_nsmul ℂ, smul_smul, inv_mul_cancel₀ hN', one_smul]
  · have h2 := mul_le_mul_of_nonneg_left (meanLogChoose_power (N := N) hψ cψ) q0
    have h3 := mul_le_mul_of_nonneg_left (meanLogChoose_power (N := N) hφ cφ) q1'
    have h4 : meanLogChoose ((q : ℂ) • proj (power N ψ) + ((1 - q : ℝ) : ℂ) • proj (power N φ)) =
        q * meanLogChoose (proj (power N ψ)) + (1 - q) * meanLogChoose (proj (power N φ)) := by
      simp only [meanLogChoose, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun x _ => ?_
      simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, Complex.add_re, Complex.re_ofReal_mul]
      ring
    rw [h4]; linarith

lemma meanLogChoose_nonneg {N : ℕ} {ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ} (hω : ω.PosSemidef) :
    0 ≤ meanLogChoose ω :=
  Finset.sum_nonneg fun x _ => mul_nonneg (re_diag_nonneg hω x)
    (Real.log_nonneg (by exact_mod_cast choose_count_pos x))

/-- The least mean of `log (N choose K)` over the bosonic states of `N` sites with density `ρ` (an infimum). -/
noncomputable def leastMean (N : ℕ) (ρ : Matrix Bool Bool ℂ) : ℝ :=
  sInf {c | ∃ ω : Matrix (Fin N → Bool) (Fin N → Bool) ℂ, ω.PosSemidef ∧ ω.trace = 1 ∧
    IsBosonic ω ∧ density ω = ρ ∧ meanLogChoose ω = c}

/-- **Coins** (node ln-density / bk-coins). Let `N ≥ 1` bosonic pairs have density `ρ`, a state on the span of `|00⟩`
and `|11⟩`, and let `K` be the number of pairs found in `|11⟩`. The least mean of `log (N choose K)` over all such
states lies between `N E(s) - log(N + 1)` and `N E(s)`, where `s = 2|⟨00|ρ|11⟩|`. Natural logarithm; the base is
immaterial, since every term scales with it. -/
theorem coins {N : ℕ} (hN : 1 ≤ N) {ρ : Matrix Bool Bool ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    N * E (2 * ‖ρ false true‖) - log (N + 1) ≤ leastMean N ρ ∧
      leastMean N ρ ≤ N * E (2 * ‖ρ false true‖) := by
  obtain ⟨ω, a, b, c, d, e⟩ := exists_meanLogChoose_le hN hρ h1
  unfold leastMean
  constructor
  · refine le_csInf ⟨_, ω, a, b, c, d, rfl⟩ ?_
    rintro _ ⟨τ, h2, h3, -, rfl, rfl⟩
    exact le_meanLogChoose h2 h3
  · refine le_trans (csInf_le ⟨0, ?_⟩ ⟨ω, a, b, c, d, rfl⟩) e
    rintro _ ⟨τ, h2, -, -, -, rfl⟩
    exact meanLogChoose_nonneg h2

/-! ### Formation -/

/-- The entanglement `h(|ψ 00|²)` of a unit vector on the span of `|00⟩` and `|11⟩`, extended to all vectors by
`F (z ψ) = |z|² F ψ` (`isCost_coinCost`). Natural logarithm. -/
noncomputable def coinCost (ψ : Bool → ℂ) : ℝ :=
  negMulLog (‖ψ false‖ ^ 2) + negMulLog (‖ψ true‖ ^ 2) - negMulLog (normSq ψ)

lemma isCost_coinCost : IsCost coinCost := fun z ψ => by
  simp only [coinCost, isCost_normSq z ψ, Pi.smul_apply, smul_eq_mul, norm_mul, mul_pow, negMulLog_mul]
  rw [normSq_bool]; ring

lemma coinCost_eq (ψ : Bool → ℂ) : coinCost ψ = Eh (normSq ψ) (ψ false * star (ψ true)) := by
  rw [coinCost, normSq_bool, Eh_eq (sq_nonneg _) (sq_nonneg _) (sqrt_norm_eq ψ)]

lemma two_mul_norm_le (ψ : Bool → ℂ) : 2 * ‖ψ false * star (ψ true)‖ ≤ normSq ψ := by
  rw [sqrt_norm_eq, normSq_bool]; exact two_mul_sqrt_le (sq_nonneg _) (sq_nonneg _)

/-- **Coins, formation** (node ln-density / bk-coins). The convex roof of the entanglement of pure states on the span
of `|00⟩` and `|11⟩` is `E(s)`, `s = 2|⟨00|ρ|11⟩|`. Natural logarithm; the base is immaterial. -/
theorem roof_coinCost {ρ : Matrix Bool Bool ℂ} (hρ : ρ.PosSemidef) (h1 : ρ.trace = 1) :
    roof coinCost ρ = E (2 * ‖ρ false true‖) := by
  apply le_antisymm
  · obtain ⟨q, ψ, φ, q0, q1, hψ, hφ, cψ, cφ, hmix⟩ := exists_two_pure hρ h1
    have q1' : 0 ≤ 1 - q := by linarith
    have hn : ∀ {r : ℝ}, 0 ≤ r → ‖((√r : ℝ) : ℂ)‖ ^ 2 = r := fun {r} hr => by
      rw [Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt hr]
    have hp : ∀ {r : ℝ} (χ : Bool → ℂ), 0 ≤ r → proj (((√r : ℝ) : ℂ) • χ) = (r : ℂ) • proj χ := by
      intro r χ hr
      ext i j
      have := mul_star_self ((√r : ℝ) : ℂ)
      rw [hn hr] at this
      simp only [proj_apply, Pi.smul_apply, Matrix.smul_apply, smul_eq_mul, star_mul']
      rw [← this]; ring
    have hcov : cov ![((√q : ℝ) : ℂ) • ψ, ((√(1 - q) : ℝ) : ℂ) • φ] = ρ := by
      rw [cov, Fin.sum_univ_two, ← hmix, ← hp ψ q0, ← hp φ q1']; rfl
    have h := roof_le_of_bound (F := coinCost) (C := 0)
      (fun χ => by rw [zero_mul, neg_zero, coinCost_eq]; exact Eh_nonneg (normSq_nonneg χ) _)
      ![((√q : ℝ) : ℂ) • ψ, ((√(1 - q) : ℝ) : ℂ) • φ]
    rw [hcov, Fin.sum_univ_two] at h
    refine h.trans (le_of_eq ?_)
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    rw [isCost_coinCost, isCost_coinCost, hn q0, hn q1', coinCost_eq, coinCost_eq, hψ, hφ, cψ, cφ, Eh_one]
    ring
  · refine le_roof hρ fun n ψ hψ => ?_
    have h := Eh_sum_le univ (fun k => normSq (ψ k)) (fun k => ψ k false * star (ψ k true))
      fun k _ => two_mul_norm_le (ψ k)
    rw [← re_trace_cov, ← cov_apply, hψ, h1, Complex.one_re, Eh_one] at h
    simpa only [coinCost_eq] using h

end Coins
end ConvexRoofs
