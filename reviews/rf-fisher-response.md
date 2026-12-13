# rf-fisher — author's response (wave 5)

Author: Claude Opus 5.5 (the wave-3 author's provider). Applies `reviews/rf-fisher-attack.md`
(an Opus attack, stopped "Unfinished"; nothing false found), finishes its two missing checks as far
as was cheap, and adds "On the circle" and "On the sphere". Status stays `draft`, not yet reviewed.

## Findings → action

| # | Finding (attack) | Action |
|---|---|---|
| 1 | Step ⟨2⟩6 of Statement 3 and the head cite `bo-lift` Statement 2 for the exactness test and the uniqueness of the optimal witness; both are Statement 3 | applied: head now "Statement 1 (level ordering) and Statement 3 (exactness test, uniqueness)"; step ⟨2⟩6 cites Statement 3 (and, through it, `rf-duality` Statement 4) and says why its `W` is optimal |
| 2 | The space of `K_A` and `Sep(ρ,ρ)` is unstated; the dictionary's literal reading (`K_{A_V}` on `V⊗V`) changes the value to `F_Q(ρ,A_V)/4` | applied: H2 now says `K_A` is built from the ambient `A` on `H⊗H`, `Sep(ρ,ρ)` lives on `H⊗H` (hence on `V⊗V`), only the compression `K_2 = K_{A_V} + ½(Λ⊗I + I⊗Λ)` matters, and with `A_V` every value becomes `F_Q(ρ,A)/4 − Tr(ρΛ)`. Dictionary amendment proposed below |
| 3 | 3(c): strictness is governed by `[A_V, ρ_V]`, not `[A, ρ]`; the edge case with only `V`–`ker ρ` blocks has `F_Q > 0` and no drop | applied: one sentence and the example in 3(c), its proof in step ⟨1⟩8; checked by SDP (below) |
| 4 | 3(b): `bo-twobody` applied to `−f` gives `−L_N(−f) ≤ Var + t/(N−1)`, sharper when `Var > t` | applied: the upper line is now `Var + min{Var, t}/(N−1)`, proved in step ⟨1⟩5; a case with `Var > t` is in the check |
| 5 | Closing remark: the optimal rays are the eigenvectors of the non-Hermitian `A_V − (i/2)L = √ρ X ρ^{-1/2}` | applied |
| 6 | Example at N = 2: `Σ(√ρ)_ij|ij⟩` is symmetric only for real `√ρ`; for jointly real `(ρ, A)` it gives `L_2 ≤ I_WY`; say the qutrits were complex | applied: the Example now states the bound for jointly real pairs with its one-line proof, and the qutrit evidence for both kinds |
| U1 | Unfinished: Statement 3 by an SDP of one's own | done: `test/rf-fisher/check_rf-fisher_w5.py`, sharing no code with the wave-3 check (symmetric subspace by averaging permutations; `F_Q` by a Sylvester solve and by the eigenbasis sum) |
| U2 | Unfinished: the qutrit PPT question of Statement 2(b) | not settled: a second, independent solver code again ends 1.7·10⁻⁸ to 1.3·10⁻⁷ below `F_Q/4` with status "inaccurate". Left open as Remark (4), with the exact test that would settle it |
| U3 | Unfinished: the author's check not rerun, 130 unconfirmed | done: rerun, 130 `[ok]`, output identical to wave 3 except the commit hash (about 10 s, not 50 s; the node now says so) |
| U5 | Unfinished: Yu and Tóth–Moroder–Gühne not compared by equation number | done: Yu Eq. (1) (`F` and its quarter), Eq. (4), Eqs. (13)–(14); TMG Eqs. (5)–(7), Observation 1 and the sentence with footnote [23], all as the node cites them |

## New in wave 5 (not in the attack)

**Statement 4 (two bosons of a qubit), new, proved here, not yet reviewed.** For every qubit state
with Bloch vector **r** and every `A = a₀I + a·σ`:

`L_2^pol(Var(A); ρ) = |a×r|² / (1 + √(1−|r|²)) = Tr(ρA²) − Tr(√ρ A √ρ A)`,

and `F_Q/4 = |a×r|²`. Proof: rotate to `A = X`, **r** in the rebit plane; on two bosons (spin one)
`K_X = 2 − 2J_x²`; in the `J_x` eigenbasis a 2×2 positivity bound and one substitution give the lower
bound, a real vector attains it; the skew information is a two-line computation. This turns the wave-3
remark "L_2 ≥ skew information for qubits is only numerical" into a proof (for qubits), and the
wave-3 numerical observation `L_2 = 1 − √(1−s²)` at diagonal `ρ` into a special case. Checked on
twelve rebits and twelve complex qubits, largest error 4.4·10⁻⁹.

**On the circle.** `rb-closed` Statement 4 gives the Fisher roof `(a_z x − a_x z)²` and its chords;
Statements 1–2 read as "the two ends of the chord parallel to `(a_z, a_x)`". On two or more bosons,
`K_A` is the square of `rb-bosons` H3 plus `C·Y⊗Y` (`K_X = Z⊗Z + Y⊗Y` on symmetric vectors), the case
`λ = C` of `rb-bosons`' "Other quadratic representatives": its Statements 5–6 (for `λ = 0`) do not
apply, and at the centre `K_A ⪰ 0` saves nothing where `Z⊗Z` saves `1/(N−1)` (`rb-bosons` Statement 4).
Statement 4 is the two-boson formula there: the roof divided by `1 + √(1−|m|²)`.

**On the sphere.** Nothing differs: every qubit pair `(ρ, A)` is a rebit pair after a rotation; the
roof is `|a|²` times the squared distance from the axis along **a**, the chords are parallel to **a**.
The first difference is the qutrit, and nothing about `d ≥ 3` is claimed from the qubit.

**Real qutrits (numerical, open).** At `N = 2` the minimum equals `I_WY` to 2·10⁻⁸ in six random real
cases and is strictly above it in six random complex cases (and in wave 3's three). Recorded as
Remark (2); only `L_2 ≤ I_WY` (jointly real) is proved.

## Every statement changed

- **H2**: now fixes the space of `K_A` and `Sep(ρ,ρ)` (finding 2). No value changes.
- **Statement 3(b)**: upper line `N Var/(N−1)` → `Var + min{Var, t}/(N−1)` (stronger; finding 4).
  `t = (a₊−a₋)²/4` is now named.
- **Statement 3(c)**: one added sentence and example (finding 3); no claim changed.
- **Statement 4**: new.
- Statements 1, 2 unchanged. Nothing in the node turned out false.

## Proposed dictionary amendment

"Two-copy observable": `K_A = ½(A⊗I − I⊗A)²` on `H⊗H` with `A` on the ambient space `H`;
`Sep(ρ,ρ)` the separable states on `H⊗H` with both marginals `ρ` (they are supported on `V⊗V`).

## Checked, and how

- `bin/light -- .venv/bin/python test/rf-fisher/check_rf-fisher_w5.py --write-runs` →
  `runs/rf-fisher/check_rf-fisher_w5.txt`: all checks pass (Statement 3(b) with the new line and 3(c)
  for a complex qubit at N = 2..6, complex, real and rank-two qutrits at N = 2..4; the edge case,
  `F_Q/4 = 0.556`, level equal at N = 2, 3, 4 to 10⁻¹⁰; the `Var > t` case; the balanced qubit at
  N = 2..7; Statement 4; the qutrit comparisons; the PPT relaxation).
- `bin/light -- .venv/bin/python test/rf-fisher/check_rf-fisher.py` rerun: 130 checks pass.
- Statement 4 and the new steps were derived by hand twice (the spin-one bound, the substitution
  `q = (u + x²/u)/2`, the trace of `√ρX√ρX` via `X(n·σ)X = n'·σ`).
- The node compiles inside a copy of `nodes/main.tex` (`scratch/rf-fisher/main.tex`), no errors or
  undefined references.

## Round 2 (response to `reviews/rf-fisher.md`, Muse, round 1, FIX NEEDED)

Author's successor: Claude Opus 5.5, 2026-12-13. No numbered statement changed in content. Statement 4
now opens "Assume H4" (the review's minor), and its title says the node is not yet accepted.

### Major 1: the weights on the optimal chord ("On the circle")

Agreed: the weights are equal only when the state is the midpoint of its chord. Changed in
`nodes/rf-fisher.tex`, paragraph "On the circle". It now gives the weights and proves them. Each end of
the chord parallel to `(a_z, a_x)` (`rb-closed`, Statement 4) has mean
`y_± = a_0 ± sqrt(a_z² + a_x² − F_Q/4)`, by Pythagoras: the end is at distance 1 from the centre and at
the state's distance from the line through the centre. Every law in `M(ρ)` gives `y_A` the mean
`Tr(ρA)`, so `p_± = ½(1 ± (Tr(ρA) − a_0)/sqrt(a_z² + a_x² − F_Q/4))`. These are the `rb-closed` chord
weights (the paragraph after its H1, `p = |m − w₋|/|w₊ − w₋|`, unique by its Statement 1 proof). They are
equal exactly when `Tr(ρA) = a_0`, the diameter perpendicular to `(a_z, a_x)`. The opening example is such
a case. The paragraph also gives the reviewer's counterexample in exact form, `½(1 ± 0.2/√0.91)`, and the
classical spread `p₊p₋(y₊ − y₋)² = (a_z² + a_x²)(1 − |m|²)`, which depends only on `|m|`. Checked against
`rb-closed` by statement number: Statement 4 (the chord, `|m| < 1`), Statement 1 (the unique optimal
law), and the paragraph after H1 (the weights). `rb-bosons` has no chord-weight statement for this cost.
Its Statement 5 (the square) uses the chord ends only for the roof `s²`, and the node's existing reading
of `rb-bosons` ("Other quadratic representatives", `λ = C`) is unchanged.

Numerical check, my own code, nothing imported from `src/` or `test/`. The script is
`scratch/rf-fisher-r2/check_weights.py`, run with
`bin/light -- .venv/bin/python scratch/rf-fisher-r2/check_weights.py`. Its output is
`scratch/rf-fisher-r2/check_weights.txt`. The script takes 2000 random disc points and observables
(seed 20261213). It finds the chord ends by solving `|m + t d|² = 1`, takes the weights from the
`rb-closed` rule, and computes `F_Q` from the eigenbasis sum. Largest errors: weight against the formula
5.2e-15, mean 4.0e-16, mean variance against `F_Q/4` 6.6e-15, `F_Q/4` against `(a_z x − a_x z)²` 7.1e-15,
`y_±` 3.3e-15, spread 8.4e-15, spread plus within-noise against `Var_ρ(A)` 6.7e-15. On the
perpendicular diameter the weights are 0.5 to 1e-12. For `A = Z` at `(0.2, 0.3)` the weights are
0.6048 and 0.3952, as the review says. In the opening example (s = 0.2, 0.6, 0.8) the weights are 0.5.
`scratch/` is untracked. The orchestrator may want to move the script into `test/rf-fisher/`.

### Major 2: what Tóth and Pitrik already have ("Closest prior results")

Agreed, and more is in print than the review found. I read every source below locally and cite each by
equation number. The remark is rewritten:

- **Statement 2(b) has been in print since 2022.** Tóth and Pitrik, arXiv:2209.09925 (Quantum 7, 1143,
  2023; already in `refs/`). Observation 1, Eq. (64), is `F_Q = min 2 Tr[(H⊗I − I⊗H)² ω]` over separable
  `ω` with both marginals `ρ`. Eq. (63) is the same minimum over symmetric separable states. Their proof,
  Eqs. (65)–(71), uses the Cauchy–Schwarz inequality. Observation 2, Eq. (72), is the largest end of
  Statement 1(c). Example 1, Eqs. (73)–(77), shows that the largest value over all separable couplings
  can exceed the variance. Eqs. (61)–(62) cover the symmetric PPT relaxation. The 2026 paper credits this
  form to the 2022 paper (its Ref. [17], in the sentence after Eq. (S42)). The review did not mention the
  2022 paper.
- **The 2026 paper, sharpened as the review asks.** Eq. (3) is Statement 2(b) again, for every local
  dimension. The display before Eq. (3) is the node's own argument in steps ⟨1⟩3–⟨1⟩4. Eq. (6) with
  (S62)–(S63) gives `(1 − 1/N) F_Q/4 ≤ L_N^all ≤ F_Q/4` over `D_N(ρ)`. (S77)–(S80) give monotonicity in
  `N`. The sentence after Eq. (6), with Eqs. (S61) and (S74), gives the spectral bound
  `F_Q/4 − L_N^all ≤ Var/N ≤ t_amb/N`. The remark now says plainly that their Theorem 2 states all of this
  only for the ground-state marginal, which depends on `N`. Our "every `ρ`" is a re-reading of
  (S67)–(S73), as `nv-novelty` already says.
- **The constant comparison, corrected.** The old remark said "neither is smaller in every case". That
  hides the main point, and the remark now states it. Since `F_Q/4 ≤ Var_ρ(A) ≤ t_amb`, the re-read
  bound is `L_N^pol ≥ (1 − 1/N) F_Q/4`. For full-rank `ρ` (where `t = t_amb ≥ F_Q/4`) it is at least as
  strong as the lower line of Statement 3(b) at every `N`, and strictly stronger when `t > 0`. The node's
  `t/(N−1)` is the smaller constant only for rank-deficient `ρ` with narrow `A_V` and large transitions out
  of `V`. The remark gives an exact example: `ρ = diag(0.6, 0.4, 0)`, `A_V = εσ_x`, the `V`–`ker ρ` entries
  equal to 1. Then `t = ε²`, `F_Q/4 ≥ Tr(ρΛ) = 1`, and the node's constant is smaller once
  `ε² < 1 − 1/N`. Numerical confirmation: `scratch/rf-fisher-r2/compare_constants.py`, output
  `compare_constants.txt`. On 500 random full-rank qutrits at `N = 2..7` the node's constant is never the
  smaller one. In the rank-two example with `ε = 0.1`, `F_Q/4 = 1.0004`.
- **The largest-noise line.** Table II(b) and Eq. (S100) give the largest noise over condensate mixtures,
  `Var_ρ(A)`. That is Statement 1(c) again, not the bosonic line of 3(b), which was not found.
- **Table I(c).** The words "their derivation, in their SM2, was not read here" are replaced. Eq. (S40)
  says the result is proved for two qubits in their Ref. [26], arXiv:2605.03027, which is not in
  `refs/` and was not read. If it holds, the lower bound of Statement 4 follows from it. What Statement 4
  adds is attainment by a two-boson state and the closed form.
- **The closing list is now narrow.** It is headed "Not found in the sources read" and names the sources
  and sections read. The word "new" is not used.

### Minors and nits

| Review item | Action |
|---|---|
| St. 4, ⟨1⟩4: `u = 0`, `u ≥ |x|`, monotonicity of `q` | applied: `u ≥ q ≥ |x|` from `u = q + sqrt(q² − x²)`; the case `u = 0` (then `x = z = 0`, claim `2 ≥ 0`); `g(u) = (u + x²/u)/2` has derivative `(1 − x²/u²)/2 ≥ 0` on `u ≥ |x|`, and `u_* ≥ 1 ≥ |x|` |
| St. 4, ⟨1⟩5: `q ≤ 1`, `sign(0)` | applied: `g(ū) = 1` at `ū = 1 + sqrt(1 − x²)` because `ū² + x² = 2ū`; at `z = 0`, `u_* = ū`, so `1 − q = 0` |
| St. 2, ⟨1⟩1: `Sep` read with limits | applied: Carathéodory's theorem is now stated on the spot; the products of rays form a compact set, so their convex hull is closed and the closure adds nothing |
| St. 3, ⟨2⟩3: atoms have positive mass | applied: `p_i = ⟨u_i|ρ|u_i⟩ ≥ λ_min(ρ|_V) > 0` |
| Dictionary amendment promised but not listed | applied: item (iv) under "Proposed dictionary entries" |
| `dag.md` row lists fewer dependencies than the head | for the orchestrator: the head also cites `bo-twobody`, `bo-gap`, `rb-closed`, `rb-bosons` |
| St. 4 assumptions inline | applied: named hypothesis H4; the statement opens "Assume H4" |
| Largest end of St. 1(c) credited to Yu | applied: Tóth and Petz (2013), Theorem 1, Eq. (5), read locally; Yu credits it to them (his Ref. [6]) |
| Elementary: Carathéodory, partial transpose, "Sylvester solve" | applied: Carathéodory stated in one line; the partial transpose defined in one line in Remark (4); "Sylvester solve" replaced by "a direct linear solve of the dictionary's equation" |
| From the Book: promote `Var_Γ(dΓ(A)/N) = Var_ρ(A) − (1 − 1/N) n(Γ)` to the headline | declined here: it would restate the numbered statements, and the review itself would not do that. Left for the advisor; the closing remark already gives this form |

### For the advisor

1. The lower line of Statement 3(b) is true, but for full-rank `ρ` it is weaker than
   `L_N^pol ≥ (1 − 1/N) F_Q/4`, which Tóth and Pitrik (2026, Eq. (6)) give when read for every `ρ`. A
   restatement could take the better of the two bounds. Proving `(1 − 1/N) F_Q/4` inside the node would
   need their argument through monotonicity of the Fisher information under partial trace (S67)–(S73), or
   an elementary replacement for it. I did not change the statement.
2. A lead for Remark (2), not followed. Tóth and Pitrik (2022), Eq. (3), quote De Palma and Trevisan
   (their Ref. [46], not in `refs/`). For jointly real `(ρ, A)` the least `Tr(K_A ω)` over all
   two-particle states with marginals `ρ` would be `I_WY`. That gives `L_2^pol = I_WY` for every jointly
   real pair in every dimension, which would settle Remark (2). The source should be fetched before
   anyone relies on it.
3. Two sources are missing from `refs/`: Tóth and Pitrik, arXiv:2605.03027 (the proof behind Table I(c)
   in the 2026 paper), and De Palma and Trevisan (quantum Wasserstein distance).

### Checked

- `nodes/` copied to `scratch/rf-fisher-r2/build/`. A `solo.tex` with only `\input{rf-fisher}` between
  the NODES markers compiles with pdflatex (two passes): no errors, no undefined references, no overfull
  boxes. The HEAD version also had none. No pdflatex was run in `nodes/`.
- The node has no em dashes.
