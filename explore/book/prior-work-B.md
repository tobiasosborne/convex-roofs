# Prior work B: continuity, fidelity, the definition, rank two

Literature notes of 22 December 2026. Not a node; nothing here is accepted. "Read" means that the
statement was opened in the arXiv text; proofs were not checked unless this file says so. "Not found"
means not found in about 25 web searches made in under an hour, no more.
`Fid = (tr|sqrt rho sqrt sigma|)^2`, `sin A = sqrt(1 - Fid)`, `m` the smaller local dimension, bits.

| Question | Verdict |
|---|---|
| 1. Bound `(log2 m + 1) sin A` for `E_F` | not found as stated; a Lipschitz bound in the angle, with a larger constant, follows in two lines from Liu et al. 2022 |
| 2. `max_sigma Fid/R_F` = concave roof of `F*` | known up to normalisation: Streltsov, Kampermann, Bruss, Theorem 2, for the convex set `R_F <= 1` |
| 2'. Hopf-Lax or Moreau envelope of a roof | known in trace norm for `E_F` (Shirokov 2026); in the Bures distance not found |
| 3. Roof as least cost at given covariance | ingredients known, the definition in these words not found |
| 3'. Slope formula `norm(grad R)^2 = E norm(grad F)^2` | not found |
| 4. `polygon.md`, Theorem 2 | **known**: Hildebrand 2006, Theorem 6.2 and Corollary 6.4 |

## 1. Continuity of the entanglement of formation

**Best bound found with the entropy term.** Wilde, arXiv:1909.01755v2, Corollary 2, Eq. (27), read: if
`(1/2)||rho - sigma||_1 <= eps`, `eps` in `(0, 1 - sqrt(2d-1)/d]`, `d = min(d_A, d_B)`, then

    |E_F(rho) - E_F(sigma)| <= delta log2(d - 1) + h2(delta),   delta = sqrt(eps(2 - eps)).

The range of `eps` is `delta <= 1 - 1/d`. What Wilde calls optimal is the conditional entropy bound
(Proposition 1), not the corollary for `E_F`. It improves Winter, arXiv:1507.07775, Corollary 4, read:
`delta log d + (1 + delta) h(delta/(1 + delta))`.
*In the sine distance.* Winter's proof uses only the fidelity, so `delta` may be replaced by `sin A`
(my reading). Shirokov, arXiv:2505.00882v1, Remark 15, says this of his one-sided bound, Proposition 10(A), read:
`E_F(rho) - E_F(sigma) <= delta ln(rank rho_A) + h^(delta)` (nats; `h^` is his nondecreasing version of `h`).

**Later papers.** Berta, Lami, Tomamichel, arXiv:2408.15226, Proposition 8, read: the entanglement *cost*,
`delta log(d^2 - 1) + h2(delta)`. For `E_F` they point to Wilde (Sec. III.C). Audenaert et al., arXiv:2408.15306: a
text search finds no mention of the entanglement of formation. I found nothing after Wilde that
improves the uniform bound.

**Comparison** (floating point, this file's own evaluation; Wilde with `delta = sin A`, and `log2 m` once
`delta >= 1 - 1/m`). "Hand" is the constant `log2 m + 2/ln 2`. "Angle" is `u(m) A` from Liu et al., below.

| m | sin A | `(log2 m + 1) sin A` | hand | Wilde | Winter | angle | trivial `log2 m` |
|---|---|---|---|---|---|---|---|
| 2 | 0.01 | **0.020** | 0.039 | 0.081 | 0.091 | 0.023 | 1 |
| 2 | 0.1 | **0.200** | 0.389 | 0.469 | 0.583 | 0.233 | 1 |
| 2 | 0.5 | 1.000 | 1.943 | 1.000 | 1.877 | 1.216 | 1 |
| 2 | 0.9 | 1.800 | 3.497 | **1.000** | 2.796 | 2.600 | 1 |
| 10 | 0.01 | **0.043** | 0.062 | 0.112 | 0.114 | 0.066 | 3.322 |
| 10 | 0.1 | **0.432** | 0.621 | 0.786 | 0.816 | 0.666 | 3.322 |
| 10 | 0.5 | **2.161** | 3.104 | 2.585 | 3.038 | 3.479 | 3.322 |
| 10 | 0.9 | 3.890 | 5.587 | **3.322** | 4.886 | 7.440 | 3.322 |
| 1000 | 0.01 | **0.110** | 0.128 | 0.180 | 0.181 | 0.199 | 9.966 |
| 1000 | 0.1 | **1.097** | 1.285 | 1.465 | 1.480 | 1.997 | 9.966 |
| 1000 | 0.5 | **5.483** | 6.426 | 5.982 | 6.360 | 10.436 | 9.966 |
| 1000 | 0.9 | 9.869 | 11.566 | **9.437** | 10.865 | 22.319 | 9.966 |

`(log2 m + 1) sin A` is below Wilde up to `sin A = 0.50, 0.73, 0.772` for `m = 2, 10, 1000`; for large `m`
the crossing is at `h2(s) = s`, `s = 0.773`. The constant proved by hand wins only up to `0.17, 0.28, 0.31`.
Above the crossing Wilde is better. The constant `log2 m + 1` itself still rests on floating-point values. So the claim is "better at small and moderate distance", not
"better than Wilde".

**Is a Lipschitz bound known?** Nearly.
- Liu, Kanitschar, Arqand, Tan, arXiv:2210.04874v2, Theorem 1, Eq. (9), read: for quantum-classical states
  `|H(A|B)_rho - H(A|B)_sigma| <= u(d_A) arccos F(rho, sigma)`, `F` the root fidelity, with (nats)
  `u(d) = 2 ln d` for `d >= 5` and `sqrt(8 (ln x0/x0)(d - 1))`, `x0 = 4.922`, for `d <= 4`.
  The proof follows a great circle between unit vectors, as ours does. A search of the text finds no entanglement of formation.
- Sekatski et al., arXiv:2009.01784, Eq. (44), read: the same for the entropy of one system.
- *Consequence, my inference, not in print as far as I found.* Take Winter's register: purify with overlap
  `sqrt Fid`, measure an optimal preparation of `sigma` on the purifying system. The register states have
  root fidelity at least `sqrt Fid`, so `|E_F(rho) - E_F(sigma)| <= u(m) A`, without remainder.
- What remains ours, if it stands: the constant `log2 m + 1` instead of `2 log2 m` (the shift `c`), the sine
  instead of the angle, and the statement for `E_F` itself.
- Holevo and Shirokov, arXiv:2609.12667v3, Proposition 2 and Corollary 4, read: for `rho` pure with `d` equal
  Schmidt numbers, `E_F(rho) - E_F(sigma) <= K_d (1 - Fid)`, `K_2 = 2`, `K_d = d ln(d-1)/(d-2)` (nats), sharp.
  One-sided and at special states, but quadratic in `sin A`. Footnote 4 there: the von Neumann entropy is
  Lipschitz in the Bures distance, citing Sekatski et al.
- In trace distance no such bound can hold: Holevo and Shirokov, Eq. (7), citing arXiv:2608.27363.
- For a general convex roof with a Lipschitz cost: not found. Synak-Radtke and Horodecki, arXiv:quant-ph/0507126 (in `refs/`),
  Proposition 4, statement read: the roof of a subextensive, asymptotically continuous function is asymptotically continuous. Bucicovschi and Lebl, arXiv:1012.5796, Example 5.5, read, is a smooth
  function on a curve in the plane whose roof is not Lipschitz in the Euclidean distance.

## 2. Fidelity is the pairing

**Closest source.** Streltsov, Kampermann, Bruss, arXiv:1006.3077. Theorem 1, Eq. (17), read:
`max over separable sigma of F(rho, sigma) = max over preparations of sum p_i F_s(psi_i)`. **Appendix A, Theorem 2,
Eq. (A5), read:** the same for *any* convex set: if `C` is the set of convex combinations of a set `X` of states,
`F_C(rho) = max sum_i p_i F_X(rho_i)` over decompositions of `rho`. The proof is purifications plus Cauchy and Schwarz, as ours.
Regula, arXiv:1707.06298v6, Proposition 23, Eq. (93), read, restates it for any set `S+` of pure free states in the language of gauges
(`F_X` is the squared polar gauge).

**Our theorem from theirs** (my inference). Let `X` be the matrices `phi phi^dagger / F(phi)`. Their convex hull,
with 0, is `{R_F <= 1}`, and `max over X` of the fidelity with `psi` is `F*(psi)`. Since `Fid/R_F` does not change when `sigma` is scaled,
the left side is `F_C(rho)`. Their theorem is stated for normalised states, but the proof does not use the trace of `sigma`.
So the general cost is a change of normalisation, not a new theorem. The form with `R_F` in the denominator I have not seen.
Credit Theorem 2 of the paper, not only the separable case.

**Alberti's formula.** Alberti and Uhlmann, arXiv:math-ph/0202038, Theorem 2(1), read: with `sqrt P` the root fidelity,
`P(nu, rho) = inf over x > 0 of nu(x) rho(x^-1)`. The proof is referred to their [1]. The case `F = <A>` in
`BOOK.md` is the easy half of this; the recollection there is right.

**Hopf-Lax, Moreau envelope.** Shirokov, arXiv:2609.30246 (in `refs/`), Eq. (14), read:
`E^lambda(rho) = inf over sigma of E_F(sigma) + (1/lambda)(1/2)||rho - sigma||_1`, called the Moreau-Yosida approximation.
It uses the trace norm, not squared, not the Bures distance. An envelope of a roof in the Bures distance, or the statement that it is again a roof
(`flow.md`): not found.

## 3. The definition and the slope

- *Covariance.* Goldstein, Lebowitz, Tumulka, Zanghi, arXiv:quant-ph/0309021v4, read in part: the density matrix of a
  measure on wave functions is called its covariance matrix (mean zero), and Gaussian vectors with
  covariance `rho` are used. No cost is minimised in the parts I read. Tumulka, arXiv:2602.19993v2, read in part: for a
  Gaussian vector `phi`, `L phi` has covariance `L rho L^dagger`. That is the easy half of the Lemma in `BOOK.md`.
- *Transport.* Borsoni, arXiv:2512.01722 (in `refs/`), Definition 1.2 and Proposition 1.4, read: the roof is the least integral of
  the cost over measures on the extreme points with given barycentre, and roofs of costs on pairs are quotients
  of Kantorovich costs. Same linear programme, normalised states, no covariance.
- The roof defined as the least expected cost of an unnormalised random vector with given covariance: not found in these words.
  It is the usual definition with weights absorbed in the norm. Call it a formulation, not a result.
- The slope formula, or a gradient formula for roofs in the Bures metric: not found. One search only.

## 4. Rank two

**`polygon.md`, Theorem 2, is in print.** Hildebrand, "Concurrence of Lorentz-positive maps", arXiv:quant-ph/0612064v1.
*Theorem 6.2, read:* `J` a quadratic form on `R^n` of signature `(+ - ... -)`, `K` one of the two cones `J >= 0`, `P` a quadratic form with
`P - lambda J >= 0` for some real `lambda`. Let `lambda_1 >= ... >= lambda_n` be the generalised eigenvalues of `P - lambda J`. Then the largest convex
function on `K` equal to `2 sqrt P` on the boundary is `2 sqrt(P - lambda_2 J)`, the smallest concave one is
`2 sqrt(P - lambda_n J)`, and two boundary points suffice for each.
*Corollary 6.4, read:* for a bipartite matrix of rank at most two, `C = sqrt(Q1 - lambda_2 Q2)`, with
`Q1 = 2((tr X)^2 - tr (tr_1 X)^2)`, `Q2 = (tr X)^2 - tr X^2`: the I-concurrence, in any dimensions.

Match: `J = det` on Hermitian (`n = 4`) or real symmetric (`n = 3`) 2 x 2 matrices, `P = M`, `4l = -lambda_2`
(his Lemma 4.2(ii): `P - lambda J >= 0` exactly for `lambda_2 <= lambda <= lambda_1`, so the least such `lambda` is `lambda_2`). His theorem is more general than
ours: `P` need not be a sum of squares, any `n`, and it gives the concave roof too. The attainment argument, a flat direction with two ends,
is the same. Ours has at most a shorter lower bound (a seminorm).
"Concurrence revisited", J. Math. Phys. 48, 102108, was **not opened**: no arXiv version found. Uhlmann's
"Roofs and Convexity" (in `refs/`) cites it and this preprint as two items, [17] and [16], for the concurrence of rank-two states.

Osborne, quant-ph/0203087, Theorem 1, Eq. (13), read: the roof of the *square*,
`tr(rho rho~) + 2 lambda_min (1 - tr rho^2)`. `polygon.md` describes it correctly.

## What to change in the drafts

1. `polygon.md`, Theorem 2: mark `known`, credit Hildebrand 2006, Theorem 6.2 and Corollary 6.4.
2. "Fidelity is the pairing": credit Theorem 2 of Streltsov, Kampermann and Bruss, and Regula's Proposition 23.
3. "Formation has no steep places": cite Wilde's Corollary 2 with the crossing points, and Liu et al., Theorem 1.

## Files added to `refs/` (index not edited)

`wilde-2019-optimal-conditional-entropy-1909.01755`, `streltsov-2010-distance-convex-roof-1006.3077`,
`hildebrand-2006-lorentz-positive-quant-ph-0612064`, `liu-2022-lipschitz-qc-entropy-angular-2210.04874`,
`holevo-2026-log-sobolev-eof-2609.12667`. Each has `paper.pdf`, `paper.txt`; `abstract.txt` holds the citation only.
Read but not filed: arXiv:2408.15226, 2505.00882, 2009.01784, 1707.06298, math-ph/0202038,
quant-ph/0309021, 2602.19993 (relevant passages only).
