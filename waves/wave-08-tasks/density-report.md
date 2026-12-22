# Track `density`: running report

Orchestrator: Claude Opus 5.6. Kept current; a successor starts here. Nothing below is accepted unless it says so.

## State

| Item | Status |
|---|---|
| `E_* = E_C` | **in print** as a corollary (five preprints of 15 to 17 December 2026, unrefereed). Not ours |
| `bk-density` | draft, `nodes/bk-density.md`. Schmitt's proof for `n` pairs, constant explicit, every step checked by the author and, separately, by the referee of the notes. One review, not vital |
| `bk-onepure` | draft, `nodes/bk-onepure.md`. Elementary, no limit, a statement at each fixed `n`. Read in full by the orchestrator. One review, not vital |
| Referee of `explore/book/density.md`, Sections 1 and 3 | done, `reviews/book-density.md`; corrections D1 to D12 |
| Hostile check of the printed proof, and costs for which the statement fails | delegate, see "Wind-up" |
| Third route (Young diagrams, no central limit theorem) | complete by hand only, not written out, not needed. Sketch below |

## What `bk-density` says

1. Three facts on `E_C`. 2. The second-order bound. 3. `E_C(ω) ≥ E_C(ρ_1⊗...⊗ρ_n)` and `E_C(ω) ≥ n E_C(density)`. These are Schmitt's (2612.24962), and in other forms Mazzola, Renner, Sutter; Wyderka et al.; Parentin, Ganardi; Lami et al.
4. (a) `E_C(ρ)` is the infimum of `E(χ)/n` over *one pure state* of density `ρ`. (b) `E_C` is the greatest extensive function below `E` on pure states. (c) `E_C(ρ) = max tr Hρ` over one-pair observables `H` on the support whose sums stay below `E` for all `n`.
   We did not find (a), (b), (c) in print in this form. (a) is one line from the preprints and the block construction. (b) and (c) are short.
5. **Goal 3.** The theorem for every cost with four properties: (h1) concave, (h2) subadditive over blocks, (h3) refreshing `m` systems with probability `ε` raises it by `δ_m(ε) = o(√ε)`, for any number of systems, (h4) additive on products, permutation invariant, bounded.
   Covered: every positive sum of output entropies of channels, and least entropies over local bases. The log of the Schmidt rank fails (h3) only, and for exact preparation the statement is false (Ganardi, 2605.04879).
   Relation to Mazzola, Renner, Sutter, Theorem 2.2: neither contains the other. Capacity at a prescribed mean input: Schmitt, Theorem 2.1, derived in five lines and credited.
6. On the circle: a pure state attains the bound if and only if it is a product of ends of the horizontal chord. So the infimum is attained if and only if `z/√(1-x²)` is rational.

## For track `lean-density`: statement and lemmas (step 1 is checked)

I checked the five steps of "Target 5" in `lean-density-report.md` by hand, line by line. **They are correct**, and the form is better for Lean than the one in the node: no purifications, no binomial law, no regrouping. Keep it. Three remarks:

- *Statement.* `F`, `h` with (h0) to (h3) as in that report. Then for every `ρ` on one site, `E_*(ρ) = E_C(ρ)`. (h3) must hold with one `δ` for all numbers of sites, and only `δ(s)/√s → 0` is used.
- *Constant.* `c` in step 3 may be any number with `|V⟩⟨V| ≤ 2c (R ⊗ 1)`. Such a `c` exists because the range of `V` lies in the support of `R`. The best one is not needed. In the node `c = tr(Δ R⁻¹ Δ R⁻²)`.
- *Lemmas, in the order of use.*
  1. `V R = ω - R`, and the reduced matrix on site `i` of `V (X ⊗ ρ^{⊗(n-1)})` is zero (`ω_i = ρ`, and `ω` lives on the support of `ρ^{⊗n}`).
  2. `Λ` is a sum `Σ_a K_a X K_a†`; `Λ(R) = (1+t) R - t ω`; on `X ⊗ ρ^{⊗(n-1)}` the reduced matrix of `Λ` on site `i` is `(1-s) X + s tr(X) ρ`.
  3. (h2), (h1), then (h3) `N` times: `E_F(σ^{⊗N}) ≤ n E_F(ρ^{⊗N}) + n N δ(s)`.
  4. `E_C` convex, `E_C(ρ^{⊗n}) = n E_C(ρ)`, `E_C(pure) = F`.
  5. `(1+t) R = σ + t ω`; divide by `t`, let `t → 0`.
  6. Entropy: concave, subadditive, `S(X) ≤ S(XY) + S(Y)`, `S(mixture) ≤ mean + h_2`. This gives (h1) to (h3) with `δ(s) = h_2(s) + 2 s log|α|`; `h_2(ct²)/t → 0`.
- *After that, short.* Greatest extensive function (Statement 4b, three lines). `E_C(ω) ≥ E_C(⊗ρ_k)` from 4a and the cyclic regrouping. For it the sites must be groups, so (h3) is needed for the refreshment of a group. The dual form 4c needs a supporting plane of a finite convex function at an interior point.

## Proposed texts

**`BOOK.md`, Section 7**, after "Only the density matters" (the present text is correct). Two sentences may be added:

> The same proof gives the statement for every cost of pure states that is concave and subadditive on mixed states and rises by less than the order of $\sqrt\varepsilon$ when one pair is refreshed with probability $\varepsilon$. The rank does not have this property, and for exact preparation the statement is false (Ganardi, arXiv:2605.04879).

> On the circle the least value is attained by a pure state exactly when $z/\sqrt{1-x^2}$ is rational. The pure states that attain it are products of the two ends of the horizontal chord.

**`dictionary.tex`**, two entries:

> *Density of a state of $n$ pairs.* The average $\overline\omega=\frac1n\sum_k\omega_k$ of its $n$ one-pair reduced states.
>
> *$E_*(\rho)$.* The infimum of $E(\chi)/n$ over $n\ge1$ and pure states $\chi$ of $n$ pairs with density $\rho$. It equals $E_C(\rho)$ (in print; [bk-density]).

**`explore/book/density.md`**: corrections D1 to D12 with exact texts are in `reviews/book-density.md`. All but D6 to D9 in their long form are applied (22 December); D7 and D8 only enlarge true sentences and are left to the lead. `copies.md`, "Loose ends", first item, is corrected.

**`summary/`**: one sentence: "The entanglement cost of a state is the least entanglement per pair of a pure state of many pairs with that average one-pair state. This follows from five preprints of December 2026; the project's node has the shortest of their proofs and is under review."

## The third route, in ten lines (not needed; unreviewed; similar in spirit to Mazzola, Renner, Sutter)

No central limit theorem and no fluctuations, only laws of large numbers on the scale `ηM`.
`σ = U diag(s) U*`, `s` the distinct eigenvalues of `ρ`, `U` near 1. `H_Λ ⊂ V^{⊗M}`: the vectors on which every upper triangular `T` acts by `T^{⊗M} x = Π T_ii^{Λ_i} x`; projector `P_Λ`.
1. *Exact preparation.* `σ^{⊗M} = Σ_Λ ∫ dW D_Λ Π t_i(W)^{2Λ_i} Q(W)^{⊗M} P_Λ Q(W)^{*⊗M}`, `σ^{1/2} W = Q T`. The law of `(Λ, W)` sits at `Λ/M ≈ s`, `Q(W)` near diagonal, up to exponentially small weight.
2. *Product operators near 1 are cheap.* `(1+G)^{⊗M}` with `|G| ≤ η` is, up to `2^{-k}`, a sum of operators on `k = 2eηM` pairs.
3. *Highest weight vectors are cheap to reach.* A positive combination of `D_{m+j}^{-1} P_{m+j}` over `|j| ≤ M^α` is, up to a tiny error, an integral of `U^{⊗M}` over `U` near scalars only. Apply it to `χ^{⊗N}`.
4. *Any diagram.* `H_λ ⊗ H_c ⊂ H_{λ+c}` with products of columns `u_1∧...∧u_j`. So `ηM` extra pairs reach every typical `Λ`.
5. Permute the pairs, rotate by `Q(W)`. The mixture is `σ^{⊗M'}` up to the change of the law in 1 under a shift by `j`, which is `o(1)`. Continuity of `E_F` and of `E_C` finishes.

## Wind-up, 22 December 2026, about 18:00 (order of the user)

- **Accepted:** nothing.
- **Draft, no completed review:** `bk-density`, `bk-onepure`. Both landed, tests pass (9 and 15).
- **Failed:** nothing among the nodes. The older sketch in `explore/book/density.md`, Section 2, has a false step (step 4) and is marked so.
- **Reviews** (GPT-6.2 Sol, round 1) were asked to hand in what they have. What arrived is in `reviews/bk-density.md` and `reviews/bk-onepure.md`; a file that says "incomplete" does not count as the review.
- **Hunt for failing costs:** asked to hand in `explore/density-attack/attack.md`.

## Next steps for a successor

1. If a review is missing or incomplete, give the node to a fresh reviewer (one review, not vital). Then repair, and set the status in `dag.md` and in the front matter.
2. In `bk-density` the parts with least independent reading are Statement 4c (dual form), Statement 5 (the four properties) and Statement 6 (attainment on the circle). They were written on 22 December and only the author has checked them. Schmitt's part has had two readers.
3. Lean: `lean-density` has the plan. Nothing in it waits for this track.
