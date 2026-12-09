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
