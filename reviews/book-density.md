# Review of `explore/book/density.md`, Sections 1 and 3 (Section 2 in ten lines)

Referee: Claude Opus 5.6, 22 December 2026. Same model family as the author probably, so this is not the different-provider review that a node needs. Nothing here makes a statement accepted.
I did not read `nodes/bk-density.md` or `waves/wave-08-tasks/density-report.md`. The scope was cut during the work, when `E_* = E_C` was found in print.

**Result.** Section 1: the universal property and its proof are correct. All consequences are correct except the dual form, which is not proved at states without full rank (D1), and three sentences that are
now outdated (D2, D3, D4). Section 3: the statement, the proof, the three citations and all numbers are correct. The range `even d >= 8` can be enlarged (D7).
Almost every consequence is in one of the five preprints of December 2026. We did not find the phrase "greatest extensive function" or the dual form there.

The five, all unrefereed: **W** Wyderka et al. 2612.27106, **S** Schmitt 2612.24962, **M** Mazzola, Renner, Sutter 2612.25104, **P** Parentin, Ganardi 2612.27193, **L** Lami et al. 2612.29274.
Theorem numbers were read in the local copies. I checked the proof of S, Theorem 1.1 with Lemma 1.2, line by line and found no error. I did not check the proofs of the other four.

## Section 1, step by step

P works with `E^{∞,b}(rho)`: the infimum of `E(Omega)/m` over mixed states `Omega` of `m` pairs whose one-pair states all equal `rho`. For `E = E_F` this is `E_*`. *At least*: a preparation of `Omega` by `chi_i` with density
`rho_i` costs at least `m sum p_i E_*(rho_i) >= m E_*(rho)`. *At most*: permute the pairs of `chi` at random. So the results of P on `E^{∞,b}` apply to `E_*` word for word.

| Claim | Verdict | Why | In the five preprints? |
|---|---|---|---|
| *Greatest* | correct | `E(chi) >= G(chi) >= n G(rho)`. `G` must be defined for all local dimensions, since `chi` is regarded as a state of one large pair | not found. P, Lemma S2.1 (v) is the nearest: `E >= R` gives `E^{∞,b} >= R^∞` |
| *Extensive* | correct | the average over blocks and then over pairs is the average over all `mn` pairs | W, Corollary 4, Eq. (22) and M, Corollary 3.5, for `E_C` |
| *Convex* | correct | with blocks of different lengths `n_1, n_2` the remainder has integer trace `N - k_1 n_1 - k_2 n_2`, so the padding works. Checked numerically | P, Theorem S2.2 |
| *Equal to `E` on pure states* | correct | each one-pair state is `<= n psi psi†` | P, Lemma S2.1 (ii); M, text after Definition 1.1 |
| Convex and superadditive implies extensive | correct | `G(omega) >= sum G(rho_k) >= n G(rho)` | not stated |
| `E_sq <= E_* <= E_C`, `E_D <= E_*`, `E_* > 0` on entangled states | correct, given the recalled theorems | `E_sq` is convex, superadditive and equals `E` on pure states. The papers on `E_sq` are not in `refs/`. `E_D <= K_D <= E_sq <= E_C` is quoted in 0910.4151, Eq. (5) | outdated with `E_* = E_C`: it is the known bound on `E_C` |
| Dual form | **incomplete**, D1 | the sup over `H` is the lower semicontinuous hull of `E_*`. It equals `E_*` where `rho` has full rank. Elsewhere equality needs lower semicontinuity of `E_*`, which the note does not prove. The trouble is the equality and not only attainment. With `E_* = E_C` and the continuity of `E_C` the equality is true. On the support of `rho` it is true without any input, and attained | not found |
| Subadditive | correct | `n_2` copies of `chi_1` and `n_1` copies of `chi_2` make `n_1 n_2` pairs of pairs. Each is in a product state, since the two factors come from independent systems | P, Lemma S2.1 (iii) |
| `E_*(rho^{⊗n}) = n E_*(rho)` | correct | extensive gives `>=`, subadditive gives `<=` | P, Lemma S2.1 (iii); M, Lemma A.5 |
| Correlations never help | correct, one sentence could say how | a regrouping exists: `C` copies, `C >= 2` a multiple of `n`; pair site `k` of type 1 in copy `c` with site `k + c mod n` of type 2 in copy `c + 1`. This uses every site once and every `(k,l)` equally often. Checked | W, Corollary 4, Eq. (23); S, Theorem 1.1; M, Theorem 2.2; P, Corollary S3.17; L, Theorem 1. S and P use the same regrouping |
| Superadditive with individual states iff additive on `rho⊗sigma` | correct | both directions follow from the two lines above | P, Corollary S3.17 (for all states); S, Lemma 1.2 (at fixed states, for `E_C`; stronger) |
| "Both are `open` here" | **outdated**, D2 | J. Wang 2612.01377, Theorems 1 and 2, reports `E_C(rho⊗sigma) < E_C(rho) + E_C(sigma)`. S, Section 2.1, derives the same from another preprint of Wang. I read how Theorem 1 follows from Lemmas 4 and 5; I did not check the appendix that proves Lemma 5, nor Theorem 2. So: reported, not established | P quotes it after Corollary S3.17, L in the introduction |
| Regularised minimum output entropy | the implication is correct, D3 | `inf` of `E_*` over states on `V` is `inf_n min E(V^{⊗n})/n`, because a state with density on `V` lies in `V^{⊗n}`, and conversely. For `V_1⊗V_2` use superadditivity. `min` over `rho` should be `inf`; it is attained once `E_* = E_C`, by continuity. The premise is reported false | not stated. S, Theorem 2.1 and L, Corollary 10 are the statements on capacity |
| "Greatest convex superadditive function" is not proved | outdated, D3 | if Wang is right, `E_*` is not superadditive, so the phrase is false and not only unproved | no |
| Continuity | the inequality is correct, the heading says too much, D4 | `rho = (1-t) sigma + t tau` and `E_*(tau) <= log d`. If `rho` and `sigma` are different pure states, no `t < 1` exists. So this gives continuity among states of one support and says nothing across a change of rank | P, Corollary S2.3, also for equal supports |

## Section 3, step by step

| Claim | Verdict | Why |
|---|---|---|
| `E_* = E_C = inf min E(V^{⊗n})/n` | correct | the products `g_1⊗...⊗g_n` act irreducibly on `V^{⊗n}`, so the average of `chi` is `rho^{⊗n}`. A finite preparation exists by Carathéodory. With `E_* <= E_C` the chain closes. It needs that the `g⊗h` map `V` to itself (D5) |
| Remark in the proof of Lemma 7 of 0910.4151 | correct, read | "[This is in fact an equality, as any minimizer ... yields an optimal decomposition ...]". It is about `E_F(alpha_d^{⊗n})`, not about pure states of given density |
| `E_C >= log(4/3)`, their Theorem 2 | correct, read | logs base 2, 0.415 |
| `E_sq <= log((d+2)/d)`, their Lemma 6 | correct, read | for odd `d` it gives `(1/2) log((d+3)/(d-1))` |
| `E_sq < E_*` for even `d >= 8` | correct, not the full range, D7 | `d = 6`: the two numbers are equal, `log(4/3)`. `d = 8`: 0.322. Odd `d = 7`: 0.368. For `d = 3`: 0.792 against `E_C = 1` (Yura, as quoted in 0910.4151 after Lemma 7). M, Eq. (143), has the comparison for `d = 3` with the regularised classical squashed entanglement |
| Slater determinant | correct | `d = 4`: all four pairs of one Alice and one Bob particle are in the same state by antisymmetry; three were computed and equal the projector over 6 to `3e-17`. Entropy `log 6 = 2.585` |
| 1, 1.29, limit 2 | correct | 1, 1.2925, 1.5323 (`d = 8`), 1.9585 (`d = 200`) |
| "cannot separate `E_*` from `E_C`" | outdated, D6 | nothing can, by the preprints |

**On the circle.** Correct, given additivity of `E_F` on the span: `E_F = E_C`, and then `copies.md`, Section 1, gives `E_* = E_F`.

## Fixes, with exact replacement text

**D1.** Replace "Dual form: `E_*(rho) = sup { ... }` (`E_*` is convex and bounded; at a boundary `rho` the sup need not be attained)." by

> Dual form: let `V` be the support of `rho`. Then `E_*(rho) = max tr H rho` over the Hermitian `H` on `V` with `<H_1 + ... + H_n>_chi <= E(chi)` for all unit vectors `chi` of `V^{⊗n}` and all `n`. *At most*: a `chi` of
> density `rho` lies in `V^{⊗n}`, and `<H_1 + ... + H_n>_chi = n tr H rho`. *Attained*: `E_*` is convex and finite on the states on `V`, and `rho` is an interior point of them, so it has a supporting plane `H` there; for `chi` of density `sigma`, `n tr H sigma <= n E_*(sigma) <= E(chi)`.

**D2.** Replace "Both are `open` here." by

> Both are reported to fail for `E_C`, and so for `E_*`: J. Wang, arXiv:2612.01377, Theorems 1 and 2, a preprint whose proof we have not checked. The equivalence itself is in Parentin and Ganardi, arXiv:2612.27193, Corollary S3.17, and at fixed states in Schmitt, arXiv:2612.24962, Lemma 1.2.

**D3.** Replace "If they hold, the regularised minimum output entropy is additive for two different channels: `min E_*` over states on a subspace `V` is `inf min E(V^{⊗n})/n`. The seed's "greatest convex superadditive function" is therefore not proved; "extensive" is the right word." by

> The infimum of `E_*` over the states on a subspace `V` is `inf_n min E(V^{⊗n})/n`, the regularised minimum output entropy of a channel. So if `E_*` were additive, this number would be additive for two different channels. The seed's "greatest convex superadditive function" needs the same additivity and is false if Wang's result holds; "extensive" is the right word.

**D4.** Replace "Continuity: if `rho >= (1-t) sigma` then" by

> Continuity among states of the same support: if `rho >= (1-t) sigma` then

and add at the end of that line "Across a change of rank this says nothing. There use `E_* = E_C` and the continuity of `E_C` (Winter, arXiv:1507.07775, Corollary 4, as quoted by Schmitt)."

**D5.** Replace "If a group of local unitaries `g⊗h` acts irreducibly on a subspace `V`" by "If a group of local unitaries `g⊗h` maps a subspace `V` to itself and acts irreducibly on it".

**D6.** Replace "This family cannot separate `E_*` from `E_C`." by "For this family `E_* = E_C` needs none of the December preprints."

**D7.** Replace "Their Lemma 6 gives `E_sq <= log((d+2)/d)` for even `d`. So `E_sq < E_*` for even `d >= 8`, and" by

> Their Lemma 6 gives `E_sq <= log((d+2)/d)` for even `d` and `E_sq <= (1/2) log((d+3)/(d-1))` for odd `d`. So `E_sq < E_*` for every `d >= 7`, and for `d = 3`, where `E_C = 1` (Yura, quant-ph/0302163, as quoted there), and

**D8.** In "Consequences", after "Correlations never help ... its density is now `rho_1⊗rho_2`." add

> (For example `C` copies, `C >= 2` a multiple of `n`: site `k` of type 1 in copy `c` with site `k + c mod n` of type 2 in copy `c + 1`.) In print for `E_C`: Schmitt, Theorem 1.1; Mazzola, Renner, Sutter, arXiv:2612.25104, Theorem 2.2; Wyderka et al., arXiv:2612.27106, Corollary 4; Parentin and Ganardi, Corollary S3.17; Lami et al., arXiv:2612.29274, Theorem 1.

**D9.** In "Known before" replace "I made no literature search for `E_* = E_C`." by

> `E_* = E_C` follows from Wyderka et al., Corollary 4, Eq. (22), or Mazzola, Renner, Sutter, Corollary 3.5, applied to a pure state, with the block construction of `copies.md` for the other direction. Convexity, the value on pure states, subadditivity and `E_*(rho^{⊗n}) = n E_*(rho)` are in Parentin and Ganardi, Lemma S2.1 and Theorem S2.2. We did not find the universal property or the dual form in these five papers; no wider search was made.

**D10.** In "Rejected formulations" replace "needs superadditivity with individual reduced states, which is open for `E_*`" by "needs superadditivity with individual reduced states, which is reported to fail (Section 1)".

**D11.** In "Loose ends" replace both items by

> - Monotonicity: `E_* = E_C` cannot increase under a local protocol that ends in one state. The average over the outcomes of a local measurement can increase, if Wang's result holds (his Theorem 3).

**D12.** In the paragraph after the Statement of Section 2 replace "So, if the proof stands: `E_C(omega) >= n E_C(rho)`" by "So `E_C(omega) >= n E_C(rho)`". The heading of that Statement should name the source, not "`sketch`".

`copies.md`, "Loose ends", first item, "Not known to me", is outdated in the same way and needs the sentence of D9.

## Section 2 and the sketch formerly in `BOOK.md`: what I had found

1. `density.md`, step 4, is **false as written**: `k = l' - n` with `l'` a diagram of `s^{⊗M}` has sum zero, so some `k_i < 0` unless `k = 0`. Repair: `l'` from `s^{⊗(M+K)}`, `K` the integer nearest `M^{0.9}`; then `k_i` is near `K r_i > 0`.
2. Step 2, the centre at `rho`, is incomplete and can be filled: `hw_l⊗y` and `v` both have exponentially small tails, for a one-body sum, around `tr A sigma`, `sigma = sum (l_i/M) |u_i><u_i|`, and around `tr A rho`. So `|P v|^2` is exponentially small unless `sigma` is near `rho`.
3. Step 5 is incomplete only in the order of limits: first `M`, at fixed cut-off on `m` and fixed `delta`; then the cut-off; then `delta`. The overlaps of the normalised vectors are `O(M^{-1/2})` (computed for three levels).
4. I found no other gap in steps 1 to 6. Squeezed or sharp numbers, or a parity, do not break them: `|P v|^2` was 0.56 to 0.72 in three such examples, and the random `k_i` remove the parity. This is one reading, not a proof check to the standard of a node.
5. `BOOK.md`, old step 3, is a **false inference**: equal limits of the fluctuations do not give closeness in trace norm. Example: `rho^{⊗M}` conditioned on an even number of pairs in one eigenvector has the same limit and stays at trace distance 1/2.
6. It can be filled: the random numbers of added pairs must have a law that is smooth from one integer to the next, and only finitely many excitations matter. Old step 1 also needs a lower bound on the norm of the superposition.

The new text of `BOOK.md`, "Only the density matters", as it stands in the working copy tonight: the corollary and the idea of the proof are correct.

## Checked how
`bin/light -- .venv/bin/python scratch/review-book-density/check.py` (floating point, seed 7; output in `out.txt` beside it): the numbers of Section 3, the Slater determinant for `d = 4`, the regrouping for `(n, C) = (3,3), (4,8), (5,10)`,
its density on a random vector, the padding for blocks of 3 and 5 pairs, and the examples in the last section. Theorem numbers: the local texts in `refs/`. Yura's paper and Winter's corollary were not opened; they are cited through 0910.4151 and Schmitt.
