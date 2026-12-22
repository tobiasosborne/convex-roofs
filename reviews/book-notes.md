# Review of `explore/book/BOOK.md` (version 0.1)

Referee: Claude Opus 5.6, 22 December 2026. The author is the same model, so this is not the
different-provider review that a node needs. Nothing here makes any statement accepted.
Checked by hand; numerical spot checks in `scratch/book-review/t.py`, `t2.py`, `t3.py` (untracked; `t3.py` tests F6, F12, F16).
No literature was opened; attributions were not checked.

**Result.** No theorem is wrong at its core. Three sentences are false as written (Section 4 "the case N = 1",
Section 6 "for any m", first open question), and three more are false under a natural reading
(Section 3 on the circle, Section 5 slope on normalised states, last item of "What turned out false").
The rest are missing hypotheses or missing half-lines. Fix numbers refer to the list below.

| § | Claim | Verdict | Why |
|---|---|---|---|
| title | "eight theorems, each with its whole proof" | wrong | Sections 2 to 9 hold nine; Section 6 leans on `lipschitz.md` and floating point, Section 7 on `circle.md` (F1) |
| 1 | Definition, minimum attained | correct | `f` continuous, finite dimension, Carathéodory |
| 1 | Lemma | correct with a fix | true for every `K`, also singular, if "covariance" is `E ΨΨ†` without subtracting the mean; this must be said (F2) |
| 1 | Filters, joint preparation, root fidelity | correct | `E⟨KΞ\|LΞ⟩ = tr K†L`; `K = √ρ`, `L = √σ U` gives the root fidelity |
| 1 | Bloch vector is `E Ψ²`; Chebyshev | correct with a fix | the Chebyshev cost is an indicator, not continuous (F3) |
| 2 | Theorem, two costs | correct | all four steps hold; also for rank one and for empty `{F = c}` |
| 2 | Step 1 | correct | `u ≠ 0` in a nonempty half-space, so the shrinking is defined; it ends in a complex projective space |
| 2 | Step 2 | correct | good `H_c` stay good nearby because `{F = c'}` cannot leave a neighbourhood of `{F = c}`; `h_{F(ψ)}(ψ)` is continuous |
| 2 | Step 3 | correct with a fix | the constants close with oscillation `≤ δ/4`: edges `≤ δ/4`, triangles `≤ δ/2`, end `≤ 3δ/4`; write it (F4) |
| 2 | Step 4 | correct | Brouwer on a triangle |
| 2 | "two entanglement measures, whichever" | correct with a fix | only continuous ones; the Schmidt rank is not (F5) |
| 2 | Sharp; reals one, quaternions four; Borsuk-Ulam | correct | projective spaces over the three fields have no holes below dimension 1, 2, 4 |
| 2 | `r` states with the means of `A`, `B` | correct | `s² − 3 ≥ 1` for `s ≥ 2`; the rank drops by exactly one |
| 3 | Every degree-two cost is a sum of squares up to a constant | correct | add a multiple of `tr P² = 1`; linear terms times `tr P = 1` |
| 3 | `L_N ≤ R_f` | correct with a fix | needs `N ≥ 2` (F6) |
| 3 | `R_f ≤ Σ⟨Ā_k²⟩` | correct with a fix | proof valid for `N ≥ 1`, singular `ρ`, degenerate ground states; two half-lines missing, and it is **false for real amplitudes** (F6, F7) |
| 3 | Overlap non-zero | correct with a fix | true because condensates span the symmetric space; not said (F7) |
| 3 | Step 1, step 2, real part | correct | expansion recomputed: `1 + t²(⟨A⟩² − Re[Ā²])`; `b = [H]` is real since `Ψ` is an eigenvector |
| 3 | Supremum, not maximum | correct | `b ≥ 0` is shown for each `W`, then the supremum is taken |
| 3 | Gap formula | correct | from `W_N = T/N + (N−1)L/N` with `T = tr ρΣA_k²`; `T − R_f` is the largest average variance |
| 3 | Sharp example | correct with a fix | `N` even (F8) |
| 4 | Lower bound | correct | measuring earlier pairs does not change the mean of `c`; `E` increasing and convex |
| 4 | Upper bound | correct with a fix | must use `H(w)` *given the choice*, where words of equal count are still equally likely; unconditional `H(w)` can exceed `N E(s)` (F9) |
| 4 | "The case `N = 1` is the formula for `E_F`" | wrong | `N = 1` gives `E(s) − 1 ≤ 0 ≤ E(s)`; `E_F = E(s)` is true but needs its own line (F9) |
| 4 | "The number `C(N,K)` is the entanglement" | correct with a fix | its logarithm is (F10) |
| 5 | Theorem | correct with a fix | `F` must be lower semicontinuous, or maximiser and optimum may not exist; `σ ≠ 0` (F11) |
| 5 | Partner in the lemma; equality case | correct with a fix | partner must be the one with root fidelity; equality needs `√Fid ≥ E⟨Φ\|Ψ⟩` for every joint pair, not said (F11) |
| 5 | Two cases | correct | second needs `A > 0` |
| 5 | Slope | correct with a fix | true on *all positive matrices*, false on normalised states: `F = ‖ψ‖²` has `E‖∇F‖² = 4` and constant roof. Uniqueness of `H` is also needed (F12) |
| 6 | Bound with `log₂m + 2/ln2` | correct | inequality re-derived; checked numerically up to `m = 10⁸` |
| 6 | Bound with `log₂m + 1` | correct with a fix | not proved here: rests on floating point, so it may not stand as the theorem (F13) |
| 6 | Sine argument up to `A = π/2` | correct | `sin a − sin b ≤ 2 sin(\|a−b\|/2)` with `\|a−b\|/2 ≤ A ≤ π/2`; where `2g/Λ = ±1` enlarge `Λ` slightly |
| 6 | "`log₂m` alone is not enough for any `m`" | wrong | for `m = 1` it is enough (`E_F = 0`). True for all `m ≥ 2` by the slope along pure states (F13) |
| 6 | 1.9123 bits for two qubits | correct | reproduced: upper constant and pure-state slope agree to ten digits; numerical |
| 7 | Discs | correct with a fix | some constant works only if `f'' + f` is bounded below; `f = −\|sin θ\|` has none (F14) |
| 7 | `r < 0` never wins | correct | one line, no need for `circle.md` (F14) |
| 7 | Minus to plus between neighbours | correct with a fix | false if `f` is affine on the arc between them; needs three derivatives (F15) |
| 7 | `φ''' = 8(f'''+f')/(1+t²)²` | correct with a fix | equal kernels are not enough; the leading coefficients must agree, and do (F15) |
| 7 | At least four sign changes | correct | two contact groups: as written; one contact arc: `circle.md`, checked |
| 8 | Theorem | correct | also rank one, zero sticks, `V` with extra columns |
| 8 | Two qubits; equal concurrence | correct with a fix | `T` and the trace-zero matrix are not named (F16) |
| 9 | Theorem, uniqueness half | correct | supporting `ℓ` exists on the support; extreme points of `{S = ℓ}` are pure |
| 9 | "The roof has these properties" | correct with a fix | only straightness is argued; continuity and convexity are not (F17) |
| false list | Random signs; `xyz` at the centre | correct | two states at the centre average 0, the roofs are `∓1/(3√3)` |
| false list | Best quadratic form | correct with a fix | it *can* fail at singular states, it need not (F18) |
| false list | Gaussian factor `∫ sin^r` | correct with a fix | true for `\|ψᵀTψ\|`; for `\|⟨ψ\|Z\|ψ⟩\|`, `r = 2`, the ratio is `1/2 < π/4` (F18) |
| open | "Is the inequality true for all convex functions?" | wrong | not open: `urns.md` has a counterexample, confirmed here (F19) |

## Replacement text

**F1.** Subtitle: "One definition and nine theorems, with short proofs".

**F2.** After the definition: "Here and below the *covariance* of `Ψ` is `E ΨΨ†`; the mean is not subtracted."

**F3.** Last sentence of Section 1: "... and Chebyshev's inequality is the value of a roof, for a cost that is
the indicator of an open interval (lower semicontinuous, not continuous)."

**F4.** Step 3, from "Cut": "Cut `D` into triangles so small that `h_c` changes by at most `δ/4` within each. At each corner choose
`s(c)` with `h_c(s(c)) ≤ 0`, which exists because `h_c` has mean `0` in every preparation of `ρ`. Fix a corner `v` of an edge or
triangle. By step 1, `s` extends over the edge inside `{h_v ≤ δ/4}`, and then over the triangle inside `{h_v ≤ δ/2}`.
So `h_c(s(c)) ≤ 3δ/4` everywhere."

**F5.** "... that agree in two continuous entanglement measures, whichever two are chosen."

**F6.** "Take `N ≥ 2` bosons ..." and, after the theorem: "The amplitudes must be complex. For real amplitudes the second
inequality is false: `x² + z²` is `1` on the circle, but the real state `(|y₊⟩^{⊗N} + |y₋⟩^{⊗N})/√2`, `N ≥ 3`, has density `1/2` and
`⟨X̄² + Z̄²⟩ = 2/N`."

**F7.** "It is enough that `H = ΣĀ_k² − W̄` has no negative eigenvalue on the symmetric space. Let `Ψ` be its ground state there, with energy
`b`, and `u^{⊗N}` the condensate nearest to `Ψ`. Their overlap is not zero, because condensates span the symmetric space."

**F8.** "One qubit, `N` even, ..."

**F9.** Replace *Above*: "The two pure states with off-diagonal entry `⟨00|ρ|11⟩` prepare `ρ`. Take the same mixture of their condensates.
Given the choice, `w` is a sequence of `N` independent coins of entropy `E(s)`, and words with the same count are still equally likely.
So `E log C(N,K) ≤ H(w | choice) = N E(s)`. *Formation.* A pure state on the span with off-diagonal entry `c` has
entanglement `E(2|c|)`. By convexity every preparation of `ρ` costs at least `E(s)`, and the two pure states above cost `E(s)`. ∎"

**F10.** "The number `log C(N,K)` is the entanglement ..."

**F11.** "For a lower semicontinuous cost `F > 0` (the value `+∞` is allowed) put ...", "`max` over `σ ≠ 0`". Proof: "Let `R_F(σ)` be finite, `Φ`
optimal for `σ` and `Ψ` its partner for `ρ` with `E⟨Φ|Ψ⟩ = √Fid`." At the end: "Let `σ` be the covariance of `Φ`. Any joint pair has
`|E⟨Φ|Ψ⟩| ≤ √Fid(ρ,σ)`, so `√Fid ≥ S_{F*}(ρ)`, while `R_F(σ) ≤ E F(Φ) = S_{F*}(ρ)`. ∎"

**F12.** "*... the slope of `R_F` being taken over all positive matrices, not only those of trace one, in the Bures distance
`min‖L−K‖₂`.* (On states of trace one subtract `4R_F(ρ)²` from the right side.)" In the proof, after `∇F(Ψ) = 2HΨ`: "The values of `Ψ` span the
space, so this fixes `H`. A convex function with one supporting plane is differentiable, so `R_F` has the slope of `σ ↦ tr Hσ`."

**F13.** "**Theorem.** `|E_F(ρ) − E_F(σ)| ≤ (log₂m + 2/ln 2) sin A` *bits, and for `m ≥ 2` the constant `log₂m` is not enough.*
*Numerical.* The constant `log₂m + 1` also suffices; this uses floating-point values of explicit functions of one variable (`lipschitz.md`)."
Add to the proof: "*Not enough.* Between nearby pure states with the same Schmidt bases the slope of `E_F` reaches
`2 max_p (Var ln(1/p))^{1/2}` nats, which exceeds `ln m` for every `m ≥ 2` (`lipschitz.md`)."

**F14.** "*Let `f'' + f` be bounded below, and add a constant to `f` so that `f'' + f ≥ 0`. Then `f` is the support function of an oval `O`, and the
roof at the centre is ...*" Replace the bracket on `r < 0`: "If `r < 0`, then `r + c·(cos θ, sin θ) ≤ f` says that `c` is within `|r|` of a
point `c'` of `O`. The disc of radius `0` at `c'` gives `c'·x ≥ c·x − |r|`, at least as much."

**F15.** "*Let `f` have three continuous derivatives. Between any two neighbouring members of an optimal preparation, `f''' + f'` changes sign from minus to
plus, unless `f` is affine on the arc between them. ...*" Proof: "... because both sides are third-order operators with the same leading
coefficient `8/(1+t²)²`, and both vanish on ...". "Then `φ − q` is nonnegative between the two members, not identically zero, and
vanishes at both with its first derivative."

**F16.** "With `T = σ_y ⊗ σ_y`, two qubits are separable exactly when their four sticks close." Then: "Let `C = s₁ − s₂ − s₃ − s₄ > 0`, let `Y` be `V` in Takagi's
basis, and `D = diag(s₁, −s₂, −s₃, −s₄)`. The real symmetric matrix `D − C Re Y†Y` has trace zero, so it has zero diagonal in some
orthonormal basis, and that basis gives a preparation by states of concurrence `C`. If the sticks close, random signs already give
concurrence `0`."

**F17.** "The roof has these properties. It is convex, since preparations can be mixed. It is lower semicontinuous, since the
preparations form a compact set, and upper semicontinuous, since `√ρ Ξ` with a fixed `Ξ` prepares nearby states at nearby cost. It is affine
on the hull of an optimal preparation."

**F18.** "It can fail at states without full rank." and "for costs `|ψᵀTψ|` and rank `r`".

**F19.** Delete the first open question and add to "What turned out false": "*Section 3 holds for all convex functions of the averages.* Not for
`|x|`: `f = Σ|⟨A_k⟩|` with `A = tX ± Y, tX ± Z` is at least `2`, but two bosons in `(|+−⟩ + |−+⟩)/√2` give `4/√(1+t²)`,
which is less for `t > √3` (`urns.md`)."
The question left in `urns.md` may replace the old one under "Open": is it enough that `φ` and `φ″` are both convex?
