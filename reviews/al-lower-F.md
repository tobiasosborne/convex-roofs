# Review of al-lower (Reviewer F: Statements 1–8, costs, first numbers) — round 1
Reviewer: Claude Opus 5.5
Verdict: **FIX NEEDED** (no blockers; two majors, neither about correctness)

Scope: Statements 1–8; "Cost of one candidate at local dimension 20"; "First numbers for the
race"; the corresponding code in `src/al-lower/` (`bounds.py`, `portfolio.py`, `prices.py`,
`api.py`, `interface.py`, `costs.py`, `benchmark.py`, `extra.py`) and tests in `test/al-lower/`.
Statements 9–13 and the sections after "First numbers" belong to the second reviewer. I did not
judge them.

**In one paragraph.** Nothing in my part is false. Every proof either holds as written or has a
gap I could fill (fillings below). Every citation checks against its local source. I attacked
the code with 1,185 states whose value I know by other means. I also fed 3,714 random
"proposals" (axes, bases, filters, test operators, two-copy fields, copy cuts) through the
replay interface. No reported lower bound exceeded the true value. The outward rounding is
real, not cosmetic. On rotated isotropic states the certified value sits 1e-12 to 5e-10 below
the exact one. On near-pure states (`F = 1 − 10⁻¹⁶`) and on states with eigenvalues of order
1e-12 to 1e-16 it stays below. Statement 3, the new logarithmic product test, is correct. Its
data-processing step needs one more sentence, which I give below. What the node lacks:

- the closest prior result for Statement 3, and its natural form: the family is exactly the
  variational dual of the measured relative entropy of entanglement, which also gives its
  ceiling;
- the required closing remark "Is this the natural form?";
- a cleaner presentation for a reader who has not read `al-simplex`.

## Blockers

None in my part.

## Major issues

**M1. Statement 3: the closest prior result is not named, and the natural statement is not the
one written.** *Where:* Statement 3, "Prior work and scope"; there is also no "Is this the
natural form?" remark anywhere in the node (CLAUDE.md, "From the Book", requires one).

*What.* Berta, Fawzi and Tomamichel, Lemma 1, Eq. (4), give a variational formula, due to Petz,
for the measured relative entropy. I fetched the paper into
`refs/berta-2017-variational-1512.02615/`. It is not yet in `refs/README.md`, which the
orchestrator keeps. The formula is

    D_P(ρ‖σ) = sup_{ω>0} [ tr ρ log ω − log tr σω ]

(natural logarithms there). Here `D_P` is the largest classical relative entropy obtainable by
measuring both states in one orthonormal basis. Statement 3's family is

    sup { tr ρ log₂T : T > 0, ⟨ab|T|ab⟩ ≤ 1 for all unit product vectors }.

The product condition says exactly that `tr σT ≤ 1` for every separable σ. Apply Lemma 1's
second, concave form and Sion's minimax theorem: the separable states form a compact convex set,
and the objective is concave in ω and linear in σ. The optimum of the family is then

    min over separable σ of D_P(ρ‖σ)   (in bits),

the measured relative entropy of entanglement. I derived the minimax step myself; the author
should check it.

The node's proof is the special case where ρ is pure and σ = η is its Schmidt-dephased state.
The `Y ⪰ 0, T = I − Y^Γ` subfamily is the same with separable replaced by states with positive
partial transpose. Two consequences belong in the node:

1. **A ceiling.** The family can never exceed the relative entropy of entanglement:
   `D_P ≤ D`, and the minimum of `D(ρ‖σ)` over separable σ is at most `E_F`. On generic
   full-rank states this ceiling may sit far below `E_F`. The node already measures the
   PPT version of this ceiling on the coder's draw (0.2166 bit, "Copy-space and local
   refinements"), but does not connect it to Statement 3's statement.
2. **A cheaper parametrisation.** For any `T > 0`, the number `c = λ_max(T^Γ)` bounds the product
   maximum, because `⟨ab|T|ab⟩ = ⟨a b̄|T^Γ|a b̄⟩`. So `log₂ T − log₂ c · I` is always feasible, and
   one can optimise `tr ρ log₂ T − log₂ λ_max(T^Γ)` over all `T > 0` with no constraint. On the
   stored d = 20 field, `λ_max(T^Γ) = 1` exactly (Y has a kernel), so this gains nothing there.
   An alternating search found product expectations only up to 0.9938: there is about 0.009 bit
   of slack that a sharper certified product maximum could collect.

*Fix.* Restate Statement 3 as "`E_F(ρ) ≥ min_{σ separable} D_P(ρ‖σ) = sup_T tr ρ log₂T`", or keep
the field form and add this as its first remark. Cite BFT Lemma 1 for the variational formula,
and name the relative entropy of entanglement as the closest prior result and the ceiling.
(`E_F ≥ E_R` is Vedral–Plenio, which is not in `refs/`: read it before citing.) Add the closing
"Is this the natural form?" remark for the whole node.

**M2. The elementary standard: the dual inequality and several notions are used without a
line of definition.** The dictionary defines witness or field `W`, `y_W`, `e(W)` and dual value,
so their use is legitimate under rule 3. But the node never states the one inequality everything
rests on: `E_F(ρ) ≥ tr Wρ + e(W)` for every Hermitian W, by averaging `S − y_W ≥ e(W)` over any
preparation. The following are also used without definition:

- "price" (= `e(W)`; used throughout; not in the dictionary);
- "globally feasible field" (= `e(W) ≥ 0`);
- "product test" and "product maximum" (a Hermitian operator's largest expectation on unit
  product vectors);
- "aligned twirl" and "isotropic bound";
- "replay";
- "Schur-concave";
- "average local monotonicity on pure rays" (Statement 1: `f(ψ) ≥ Σ_k p_k f(ψ_k)` for every
  local measurement);
- "symbol" (Statement 6);
- "Ritz value";
- "two-boson lower price";
- "entropy-versus-field graph" (Statement 8);
- `D_2`, used in Statement 3 for the relative entropy in bits before Statement 11 defines it.
  It also clashes with the usual name of the order-two Rényi divergence, and Statement 9 uses
  `H_2^Renyi`. Use `D(·‖·)` and say "in bits".

*Fix.* Add a five-line "Notation" paragraph after H1 that gives the dual inequality and
these terms. Add one clause at each remaining first use.

## Minor issues and nits

1. **Statement 3, data processing and singular states (gap; here is the filling).** Ruskai's
   Theorem 6 is stated for positive definite ρ₁₂, γ₁₂. Here P is rank one and η has rank at
   most d. An isometry followed by a partial trace also produces singular operators on the
   larger space, so "regularisation on the support" needs to be done in two places. A shorter
   route:
   - Measuring in T's eigenbasis `{|j⟩}` and keeping the outcome is the pinching
     `Δ(X) = N⁻¹ Σ_k Z^k X Z^{−k}`, where Z is the clock unitary diagonal in that basis.
   - Joint convexity (Ruskai, Theorem 7) and unitary invariance give `D(Δρ‖Δσ) ≤ D(ρ‖σ)`.
     For positive definite inputs this is immediate.
   - For `P_ε = (1−ε)P + εI/N` and `η_ε` likewise, `D(P_ε‖η_ε) → D(P‖η)` because
     `supp P ⊆ supp η` and `ε log ε → 0`. The classical side is lower semicontinuous.

   Or cite BFT's chain `tr P log T ≤ D_P(P‖η) ≤ D(P‖η)` after M1.
2. **Statement 3: say that "strictly positive" is a claim about the family, not the code.** The
   proof is right: the derivative at t = 0 is `−tr(ρ^Γ P₋)/ln 2 > 0`. But `ppt_log` returned 0
   on 3 of 547 weakly-NPT states in my attack, where the true optimum is about 3e-5 bit. These
   were embedded two-qubit states with `E_F ≈ 2·10⁻⁴`. The cause is that the grid starts at
   `t = 0.03/λ_max`, together with the `margin > 1e-5` rule.
3. **"First numbers" displays lower bounds rounded to nearest, not down.** The node's own rule
   elsewhere is "outward displayed". In the table:
   - 0.03891 (certified 0.0389057 in `bench.json`, 0.03890593 in the replay record);
   - 0.03715 (certified 0.0371474);
   - 0.03868 (certified 0.0386773);
   - 2.48467 (certified 2.4846668);
   - 1.95838 (certified 1.9583756);
   - 1.27738 (certified 1.2773766).

   Each displayed value is above its certificate. The prose gives 1.95837 and 1.27737, rounded
   down, so the prose and the table also disagree. The "Coder upper" column rounds 1.1251450 and
   0.0798004 down. None of these comes near the true value, but the user's first rule makes the
   convention matter: lower bounds should be rounded down and upper bounds up, everywhere.
   Also, the 20/64 row comes from `extra.json` (`boson64`), not `bench.json`. Say so in the
   table.
4. **Wootters equation numbers.** Statement 1 cites Wootters Eqs. (9)–(10). The function
   `E(C)` that the code evaluates (`ef2`) is Eq. (8). Cite (8)–(10).
5. **Proof steps carry cost remarks.** Statement 1 step 1 ends with Gram sizes; Statement 2's QED
   step and Statement 6's QED step are half cost accounting. Move these into the cost table, so
   that each proof step is a single claim and its reason.
6. **Statement 2, QED.** "On a rotated isotropic state choose the true axis …" uses the
   claim `‖ρ_F^Γ‖₁ = dF` for `F ≥ 1/d`, which CAF quote from their refs [22, 26]. For
   `F ≤ 1/d` you need `Λ = 1`, which holds because isotropic states with `F ≤ 1/d` are
   separable. Give both one line each (I checked: realignment gives `dF` for
   `1/d² ≤ F ≤ 1/d`, and at most 1 below).
7. **Statement 4, last paragraph.** The least concave majorant of the bound list is valid: it
   lies above the bounds, and its differences are sorted, so they form a dominating vector. But
   it is not the tightest admissible choice. Say "a valid choice", not the canonical one.
8. **Statement 6** ends with "For another pure cost one may use any verified scalar minorant by a
   two-copy polynomial, with the corresponding sign of its extreme eigenvalue". That is too vague
   to check. Either state it (minorant `f ≥ a − b·q` with `b ≥ 0` gives `R_f ≥ a − b·q_H`) or
   drop it.
9. **Statement 8, QED.** "A small grid on the hardest full-rank draw gave zero" is a measured
   number inside a proof. Move it to the numbers section, citing `runs/al-lower/extra.json`
   (`resolvent: 0.0`).
10. **Tests do not cover the node's own claims.** The 21 tests pass, but none checks any of the
    following. My `scratch/review-al-lower-F/attack.py` with `n = 5` runs in about 3 s and
    would cover most of it.
    - the trace-norm bound against Wootters on random embedded two-qubit states;
    - Statement 3's positivity on an NPT state;
    - separable states giving 0;
    - states with tiny eigenvalues;
    - the refusal of `d_A ≠ d_B` in `prepare` (CLAUDE.md: "the code refuses … and a test checks
      the refusal").
11. **`aligned_werner` tries one alignment.** It applies `polar(lowest PT vector)` on A only. On
    non-Werner states, also trying `Ū`, `Uᵀ` and `U†` raised the bound by up to 0.37 bit in my
    runs (pure `d = 6` states). Each is a local unitary, so each is valid. This is a cheap
    tightness gain, not an error.
12. Two nits:
    - H1 says "An amplitude factor G denotes GG†/tr GG†". Write "an amplitude factor G represents
      the state GG†/tr GG†".
    - Statement 2 calls `G_d` "the isotropic formation function in al-simplex, Statement 16".
      Give its three branches in one display. The whole statement depends on them, and the
      reader should not need another file.

## The two standards

**Elementary.** See M2. Statements 1, 4, 7 and 8 are short and use only linear algebra, the
partial trace and the Schmidt decomposition once the dual inequality is stated. Statement 3's
proof is elementary apart from data processing. The "measurement in T's eigenbasis" idea is
exactly right for this reader. Statement 5's second step (maximally correlated fields) is dense:
the convex hull of phase-permuted singular vectors and Thompson-type facts in two sentences.
Give the smallest example, d = 2, where the diagonal is `(s₁e^{iθ₁}, s₂e^{iθ₂})`. The house
examples (rebit, qubit) are not carried through Statements 1–8. "On the circle and sphere" covers
only Statements 11 and 12. At minimum, say what Statements 2 and 3 become for two qubits: the
trace-norm bound is Wootters' value on Werner-type states, and for a pure two-qubit state
Statement 3's explicit field gives `D(F‖ν_max)` with `F = 1`, i.e. `−log₂ ν_max`. That is the
min-entropy of the Schmidt vector, below `E_F`.

**From the Book.** Statement 2 is the natural form; it is CAF's theorem plus the exact
isotropic envelope. Statement 3 is not yet: see M1. Restated as the dual of the measured relative
entropy of entanglement, it becomes inevitable and its ceiling becomes visible. Statement 1
would read better as two statements: conditional entropy, then local measurement trees. The
second has nothing to do with marginals.

## Checked (what I verified and how)

All scripts are in `scratch/review-al-lower-F/`. They import nothing from `src/` except where
marked "node code". Everything ran under `bin/light` (2 threads, 4 GB).

- **Tests.** `bin/light -- .venv/bin/python -B -m pytest -q test/al-lower`: **21 passed** in
  1.9 s.
- **Proofs, line by line, Statements 1–8.** All hold; the gaps are minors 1, 6 and 7.
  - *Statement 1.* Conditional-entropy bound; the measurement tree via concavity of the B
    marginal's entropy over outcomes; equality on locally flagged blocks; odd singleton blocks.
  - *Statement 2.* Pure-state spectra of `ρ^Γ` and `R(ρ)`, both giving `(Σ√p)²`; the
    domination `d⟨Φ_U|ρ|Φ_U⟩ ≤ ‖ρ^Γ‖₁` via `‖dP_Φ^Γ‖ = 1`; the antisymmetric endpoint, where
    `‖ρ^Γ‖₁ = ‖R(ρ)‖₁ = 1 + 2/d` while the Werner bound gives 1, and `G_3(5/9) ≈ 0.34`.
  - *Statement 3.* `D(P‖η) = H(μ)`; the Donsker–Varadhan step; the product condition for
    `I − Y^Γ`; the derivative `−tr(ρ^Γ P₋)/ln 2`; the explicit field `αP_ξ − log₂[1 + (2^α−1)ν]`,
    whose optimum is the binary relative entropy `D(F‖ν)`.
  - *Statement 4.* The `h₁` exchange of maxima; the packed vector majorises; the bound
    `[(j+1)u − (j−1)l]/2` (positive and negative traces `(1±τ)/2`, `τ ≤ j`).
  - *Statement 5.* Von Neumann alignment; Cauchy–Schwarz; the vertices of the sorted simplex
    with weights `j(p_j − p_{j+1})`; the `−P_MC` counterexample; `e(cI + BB†) = −c +
    min_u e(|Bu⟩⟨Bu|)`.
  - *Statement 6.* The purity symbol of the compressed swap and Jensen; the 2×2 completion
    bound.
  - *Statement 7.* Winter's modulus; support compression.
  - *Statement 8.* The weighted Cauchy–Schwarz step and the cell pricing.
- **Citations, read locally.**
  - Chen–Albeverio–Fei, Theorem, Eqs. (6)–(7). They state Eq. (12) only for m = 2, 3 ("strong
    evidence" otherwise), which the node reports correctly. `co` is the largest convex function
    below R.
  - Terhal–Vollbrecht, Lemmas 1–2 and Theorem 1, Eqs. (21)–(24); the `d > 3` formula is
    conjectured there, and Wang et al. (`refs/wang-2015-renyi-1504.03909`), Appendix D,
    Eqs. (D1)–(D21), proves it.
  - Wootters, Eqs. (8)–(10).
  - Vollbrecht–Werner, Eq. (56): `E_F = H₂(½(1 − √(1−f²)))` for `f = tr ρ·Swap ≤ 0`.
  - Winter, Corollary 4: `ε = ½‖ρ−σ‖₁`, `δ = √(ε(2−ε))`, `δ log d + (1+δ)h(δ/(1+δ))`, d the
    smaller dimension. This matches the node and `api.py`.
  - Ruskai, Theorem 6: monotonicity under partial trace for positive definite operators; see
    minor 1.
  - The `(log₂d + 3√(2d))√t` modulus is in accepted `al-simplex` (line 674) and
    `rf-continuity`, Corollary. I checked `3√(2d)` against the gradient bound
    `4√d/(e ln 2) · √2`.
  - Fetched: `refs/berta-2017-variational-1512.02615/` (for M1).
- **Independent implementations** (`ref.py`): exact values for Wootters (Takagi/singular-value
  form), the isotropic envelope and Vollbrecht–Werner. Bounds from the statements' text:
  conditional entropy, CAF, aligned Werner, logarithmic test with `Y = P₋`, the support bound,
  the two-copy floor with `H = 0`, and pair blocks.
- **Attack** (`attack.py`, seeds 11 and 12, 704 states, d = 2–6).
  - The states: rotated isotropic and Werner states (including `F = 1`, `1/d`, `4(d−1)/d²`,
    `w = −1`); random two-qubit states of rank 1–4 embedded in d = 2–6 by local isometries
    (rank-deficient marginals); two-qubit and isotropic states tensored with a Bell pair (value
    +1, d = 4, 6); pure states, including low Schmidt rank; random separable mixtures;
    two-qubit states plus 1e-13 to 1e-9 of noise, checked against a convexity upper bound.
  - The node code called: `search`, `ppt_log`, `subspace`, `target_field`, `two_copy` (plain
    and polygon), `schmidt_resolvent`.
  - Result: largest node excess over `E_F` 6.4e-16, which is my reference's rounding on product
    states. Every separable state gave 0. My own bounds agree: CAF to 5e-10, except at `F = 1`, where my float reference returned NaN; conditional
    entropy, where the node is lower by up to 3e-7 because of its outward entropy enclosures;
    support; two-copy.
  - The trace-norm bound is exact on rotated isotropic states and the Werner alignment on
    rotated Werner states. Gaps of 1e-12 to 5e-10, all on the safe side.
- **Edge cases** (`edge.py`, 156 states plus 25 interface calls).
  - Rotated isotropic and Werner at `F = 1 − 10⁻ᵏ`, `w = −1 + 10⁻ᵏ`, k = 4…16, d up to 10.
    Exact values in 40-digit `mpmath` for the factor actually passed: nothing above.
  - Embedded two-qubit states with three extra columns of size `√ε`, ε = 1e-12…1e-16: nothing
    above, worst −6.7e-14.
  - `interface.roof` on 25 dense densities: every interval contains the exact value.
  - Refusals checked: `d_A ≠ d_B` factor, zero, NaN, rectangular `roof`, eigenvalue −1e-6. An
    eigenvalue of −1e-17 is accepted as roundoff, as documented.
- **Random proposals through `api.evaluate`** (`fuzz.py`, 300 states, 3,714 evaluations).
  Random unitary axes, axes up to 3% off unitary, random local bases with random attenuation
  filters, random targets, random `Z` with steps up to `1 − 10⁻⁶` of the admissible maximum,
  random two-copy fields and copy cuts, and continuity. No value above `E_F`. `target_price`
  was below a 4,000-point brute force on 300 random targets.
- **Floating point.** Every eigenvalue, singular value or trace norm enters only through:
  - a residual `‖A − V Λ V*‖_F` computed with a `γ_n|A||B|` product-error model;
  - the orthogonality defect of V, bounding the distance to its polar factor;
  - Weyl, and `√N × Frobenius` for trace norms;
  - `mpmath` intervals for every logarithm or entropy.

  The operator-log Lipschitz step in `_log_score` (`t·err/margin`, ×2 ≥ 1/ln 2) is right.
  `norm` cannot underflow dangerously: below 1e-154 the `+1e-140` floor dominates. The stated
  assumption, "binary64 kernels with the stated dot-product error model", is honest and holds
  for any summation order.
- **Run files.**
  - Every number in "First numbers" matches `bench.json` and `extra.json`, apart from the
    display rounding (minor 3).
  - Rerun (`rerun.py`): wishart-3-9, 5-25, 20-2, 20-32, rotated-Werner-20,
    rotated-isotropic-20 and wishart-20-400 reproduce the stored values to 6e-11, in about
    1 minute.
  - The coder's d = 20 field (`replay_log.py`): my float evaluation of `tr ρ log₂(I − tY^Γ)` on
    the stored Z gives 0.03890634, by eigh and by `logm`; certified 0.03890593. The margin
    `λ_min(T) = 0.456`.
  - Two-copy floors, independent dense code (`twocopy_check.py`): 1.958381 (r = 32) and
    1.277407 (r = 64), against certified 1.958376 and 1.277377.

## For the coder, now

**Trust inside a solver today, with these guards:**

1. **Conditional entropy, the trace norms (CAF) and the aligned isotropic and Werner twirls.**
   - Use `bounds.py` as is.
   - Square local dimensions only.
   - Dense up to `d² = 400` (one 400×400 eigensolve and one SVD).
   - Exact on rotated isotropic and Werner states, to about 1e-9 at d = 20.
   - Race the Werner alignment as well. The trace norm does not dominate it (0.15 against 0.47
     bit at d = 3).
   - Add the extra alignments of minor 11.
2. **The logarithmic product test (`ppt_log`, `_log_score`).** Correct and rigorously rounded.
   It is the best bound on generic full-rank draws (0.0389 at d = 20). Guards:
   - Replay the stored `(Z, t)` with `_log_score`, never trust the search value.
   - Require `1 − t·λ_max(Y^Γ)` well above its error (the code's `1e-5` margin).
   - Expect a ceiling: it can never exceed the relative entropy of entanglement, measured with
     respect to states with a positive partial transpose for this subfamily (≤ 0.2166 bit on
     the coder's draw). Do not spend long optimising it at full rank.
   - Optimise `tr ρ log₂T − log₂λ_max(T^Γ)` (M1) if you want the full family.
3. **The two-copy purity floor (`two_copy`).** Trustworthy where it is dense. It is the best
   bound at d = 20 for ranks 2 to 32, and the r = 64 run needs `max_symmetric = 2080`
   (25 s). Never use a Lanczos or Ritz value as the floor (Statement 6, QED). Beyond rank about
   64, it needs a checked complement bound, which is not implemented.
4. **Pair blocks, filters, the support bound and the rank-one target.** Valid; they rarely win
   (support at low rank). Cheap enough to always run.
5. **Continuity.** Valid with Winter's modulus. Use it only with an independently verified
   trace distance and a reference lower bound that has its own proof.
6. **Resolvent comparison (Statement 8).** Valid, but it gave 0 on the hard draw. Leave it out of
   the default race.

**Do not** report a table value above its certificate (minor 3). Keep the stored
`bench.json`/record value as the reported L, and round it down for display.
