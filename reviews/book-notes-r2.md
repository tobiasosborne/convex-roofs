# Second review of `explore/book/BOOK.md` (version 0.4)

Referee: Claude Opus 5.6, 22 December 2026. Same model as the author, so this is not the different-provider review a node needs.
Nothing here makes any statement accepted. Only what is new since `reviews/book-notes.md` was checked.
Own scripts, untracked, in `scratch/book-review/`: `r2_bound.py` (exact integers), `r2_urns.py` (floating point).

**Result.** No false theorem found. The constant `log₂m + 1` survives a line-by-line reading and an independent exact check.
"Only squares" is right, but its proof is incomplete as written in both limits. Both gaps close in a few lines (G1).
One attribution is worded wrongly (G4). The rest are missing half-lines and stale text.

**Not covered.** `BOOK.md` became version 0.5 (uncommitted) during this review. Its new section "One pure state decides", the new item
under "Open" and `copies.md` were **not reviewed**. Everything else in 0.5 is the text of 0.4.

| Item | Verdict | Why |
|---|---|---|
| **1. The nineteen corrections** | | |
| F1–F12, F14, F15, F17–F19 | applied correctly | re-read against the first review; constants in step 3 of "Two costs" recomputed (`δ/4, δ/2, 3δ/4`) |
| F13 (constant) | replaced by a stronger claim | theorem is now `log₂m + 1`; see part 3 |
| F16, Sticks: `W`, `D − C Re Y†Y` | correct, nit | `W` = Takagi unitary times `diag(1,i,i,i)`; trace is `C − C·tr ρ = 0`; for real orthogonal `O` the imaginary part of `Y†Y` drops out, so `y_iᵀTy_i = C‖y_i‖²`. Checked on 5 random states. `V` must have four columns (G6) |
| Fidelity, both directions | correct | scaling `F(Φ) = ⟨Φ\|Ψ⟩ = F*(Ψ)` is possible; zero and infinite values do no harm |
| Slope | correct | `4 tr H²ρ`, minus `4R²` on trace one, recomputed |
| Coins | correct | `H(w)` given the choice is used; `E_F = E(s)` has its own line |
| **2. Two urns** | | |
| One ensemble: statement | correct | |
| closed convex set | correct with a half-line | true because preparations by unit vectors form a compact set, and compact plus closed cone is closed; not said (G3) |
| separating functional | correct | nonnegative on nonnegative forms means `q ↦ tr Mq`, `M ≥ 0`, so a finite sum `Σ q(A_k)`; the separation is strict |
| unit or random vectors | correct | rescaling the weights turns any random vector into unit vectors at the same cost `F`; the text says unit vectors |
| dimension | correct | everything is finite-dimensional; no bound on the size of the ensemble is claimed |
| Only squares: expansion on the circle | correct | `(C+p)³+(C−p)³−2C³ = 6pCp+2C`, quartic mean `1`, total `h⁴(d/24 − c²/18b)`: by hand and by matrices |
| Only squares: `min f` | correct with a half-line | the bound needed is on `jx`, not on `x`: `f ≤ const` at the minimiser bounds `jx` since `φ` is convex and not affine, so `x → 0`, and `f ≥ F` (G2) |
| Only squares: end argument | correct | `9w^{7/3}g″ = 4w′² − 3ww″` with `w = φ″`; `g → ∞` at a finite end contradicts concavity |
| limit `j → ∞` | **gap** | convergence of matrix elements and bounded exponential moments are stated; missing are the bound itself, and the step from them to `⟨φ(a+hS)⟩` for an unbounded `S` (G1) |
| limit `h → 0` | **gap** | an operator Taylor expansion of `φ` at an unbounded `C ± p` has no meaning by itself; it must be done in the spectral distribution, with moments bounded uniformly in `h` (G1) |
| finite `N` | numerical, agrees | `x⁴`, `h = 0.8`, `N = 328`: lowest eigenvalue `36.6937` against `min f = 36.8832` on a grid |
| BOOK's sketch of it | correct with a fix | omits "where `φ″ > 0`"; "gains energy" can be read the wrong way; affine `φ` must count as quadratic (G5) |
| **3. Constant `log₂m + 1`** | | |
| reduction to `(q,(1−q)/(m−1),…)` | correct | interior maximum; two values `1 ± s`; `p(l−c)²` is convex where `l − c < 1`, so only one entry can be the large one |
| `m ≥ 75`, `q ≤ 0.06` | correct | identity `Λ ≤ M ⇔ qs(M−s) ≥ (1−q)w(M+w)` and all four small inequalities re-derived; `0.75 s ≥ 0.061 s` |
| (B) implies the claim, `q ≥ 0.06` | correct | `0 ≤ w ≤ b`, `s = M − a`, `M ≥ ln 150`, positive denominator |
| `xK2` | upper bound | derivative is `y(y−2)`, `y = K − ln x`, so increasing for `y ≥ 2`; that is what the code tests |
| `Bf` near `q = 1` | upper bound | `u(−ln u)` and `u ln²u` increase below `e⁻¹`, `e⁻²`; the code asks `u ≤ 0.1` |
| comparisons | safe | an undecided comparison gives `None`, which counts as "not certified" |
| dyadic points, `m = 2` | correct | grain at least `2⁻⁵¹`, so `1 − q` is exact; `ln(m−1) = [0,0]` |
| coverage | complete | (A): `m = 2..74`, all `q`; hand: `m ≥ 75`, `1/m ≤ q ≤ 0.06`; (B): `m ≥ 75`, `q ≥ 61/1024 < 0.06`. Smaller `q < 1/m` is excluded by the reduction |
| rerun | reproduced | 3217 and 129 intervals, 11 s |
| independent check | **agrees** | integer arithmetic, own logarithm, other cells: (A) 1707 cells, (B) 127 cells, all certified |
| control test | weaker than its text | it shows that the checker does not certify `log₂3 + 0.9` *at this one `c`*. It does not prove that constant false, and it does not test (B). Mine: `0.93` refused, `0.94` certified (G7) |
| "constant `log₂m` is not enough" | correct | hand proof in `lipschitz.md` re-derived for `m ≥ 3`; `m = 2` by the number `1.325 > 0.693` |
| **4. Credits** | | |
| Léka–Petz, Weis–Shirokov | **wrong wording** | "with the same argument about faces" fits only Weis and Shirokov; Léka and Petz lower the rank step by step (`prior-work-A.md`, part 2) (G4) |
| Fillmore, Crabb–Jaworowski, Jeronimo–Wu–Xu | match | |
| the two new urn statements | **missing** | no search was made for them (`urns.md`, "Known before"); BOOK's line covers only the second inequality (G8) |
| Streltsov et al.; Alberti | match, one omitted | `prior-work-B.md` also asks for Regula, Proposition 23 (G9) |
| Wilde | correct with a fix | his range `δ ≤ 1 − 1/m` is omitted, and `δ = sin A` is the reader's own reading (G10) |
| Liu et al. | correct with a fix | the bound for `E_F` is our inference, not in the paper (G10) |
| Hildebrand | not in BOOK, rightly | concerns `polygon.md` only |
| Four vertices, Ghomi | matches `circle.md` | not covered by the two prior-work files |

## Replacement text

**G1.** `urns.md`, "The two limits":
"Take `j` an integer, `S_j = P ± Y`, `S = p ± C`. (i) In the eigenbasis of `P` the matrix of `S_j` is tridiagonal and its entries converge, so all moments of
`S_j` in a fixed state on `|m| ≤ 1` converge to those of `S`. The off-diagonal entries of `Y` are at most `λ/2`, `λ = 1 + 1/(2j)`. Comparing the exponential
series entry by entry, `<e^{κS_j}>` is at most a constant times the largest entry, `|m|,|m'| ≤ 1`, of `e^{|κ|(p+λC)}` or of its mirror image `p → −p`. This is finite, uniformly in `j`: `p + λC` is `p` conjugated by
`e^{−iλ sin θ}`, whose Fourier coefficients fall faster than any exponential. So the distributions of `S_j` converge weakly with all
exponential moments, and `<φ(a+hS_j)> → <φ(a+hS)>` for every continuous `φ` of exponential growth. For the terms in `Y_i` alone, which are bounded, this is immediate.
(ii) Let `μ_h` be the distribution of `S` in the state `1 + hkC`, normalised. Its exponential moments are bounded uniformly for small `h`. On `|s| ≤ 1/h` Taylor's
formula to fourth order has error at most `const·h⁵|s|⁵`; the part `|s| > 1/h` contributes less than any power of `h`. So
`<φ(a+hS)> = Σ_{i≤4} φ^{(i)}(a) h^i <S^i>/i! + O(h⁵)`, and the moments are those computed above."

**G2.** `urns.md`, last sentence of *Unit vectors*: "At a minimiser `f` is bounded, and `φ` is convex and not affine, so `jx` stays bounded and `x → 0`. Since `f ≥ F`, `min f` tends to the minimum of `F` on the circle."

**G3.** BOOK, "One ensemble", first sentence: "... over all preparations by unit vectors, are a closed convex set, since these preparations form a compact set."

**G4.** BOOK, "Two costs", *Known*: "... is in Léka and Petz (2013, proof of Theorem 3.1), who lower the rank step by step, and in Weis and Shirokov (arXiv:2003.14302, Corollary 11), by the argument about faces used here."

**G5.** BOOK, "Only squares". Statement: "*Then `φ` is a polynomial of degree at most two.*" Sketch, from "but the bosons see": "but the bosons see a small potential `cos θ`, left over because position and momentum do not commute, and a particle on a circle lowers its energy in such a potential. For smooth `φ` this puts the bosons below the roof unless `3φ''φ'''' ≥ 4(φ''')²` wherever `φ'' > 0`. That says that `(φ'')^{-1/3}` is concave there. It cannot become infinite at a finite point, so `φ'' > 0` everywhere or nowhere, and a positive concave function on the whole line is constant."

**G6.** BOOK, Sticks: "Let `ρ = VV†` have trace one, `V` with four columns, and `C = ...`"

**G7.** `lipschitz_interval.py`, control: comment "at this `c` the inequality with `ln 3 + 0.9 ln 2` is false, so the checker must refuse it"; the control does not cover (B).
BOOK, proof: replace "by hand to finitely many cases, and these are checked with interval arithmetic" by "and then to 74 inequalities in one variable, one for each `m ≤ 74` and one for all `m ≥ 75`. These are checked with interval arithmetic, and again by a second program in integer arithmetic". (Move `scratch/book-review/r2_bound.py` to a tracked place first.)
`lipschitz.md` is stale in four places: "which uses floating-point values" (Theorem), "not interval arithmetic" (*m ≤ 74*), "`numerical`, grid" (part (b)), and "interval arithmetic for the numbers used" (Loose ends).

**G8.** BOOK, "Two urns", *Known*, add: "For *One ensemble* and *Only squares* no search was made."

**G9.** BOOK, "Fidelity", *Known*, after the first sentence: "Regula (arXiv:1707.06298, Proposition 23) restates it with gauges."

**G10.** BOOK, "Formation", *Known*: "... Corollary 2): `δ log₂(m−1) + h(δ)` for `δ ≤ 1 − 1/m`, where by our reading of the proof `δ` may be `sin A`." And: "From it we infer one for `E_F` with `2 log₂ m` in place of our constant, for `m ≥ 5`."

**G11.** BOOK, introduction: "refereed twice by another copy of the same model (`reviews/book-notes.md`, `reviews/book-notes-r2.md`)", once G1 to G10 are in.
