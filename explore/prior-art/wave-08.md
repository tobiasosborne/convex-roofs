# Prior work for the Book nodes of wave 8

Literature notes, begun 2026-12-22, track `prior`. Not a node, nothing here is accepted. It continues `explore/book/prior-work-A.md` and `prior-work-B.md`.

Flags. **[read]** the statement was read in the full text under `refs/` (statements, not proofs, unless said). **[2]** the quotation was found in the file by a second reader.
**[inference]** our own short argument from printed results, checked by nobody else. "Not found" means not found by the searches listed, and nothing more.
Quotations are verbatim from `paper.txt`; `l.` is the line there. Formulas garbled by the text extraction are written out separately.
`A` is the angle of two states, `cos A = tr|sqrt rho sqrt sigma|`; `m` the smaller local dimension.

## Verdicts

| Item | Statement | Verdict | Closest source |
|---|---|---|---|
| 5a | `Q_t` commutes with the roof | not found for roofs; both halves are in print | Liero, Mielke, Savaré, arXiv:1508.07941, Thm 8.11; Gelbrich's bound, arXiv:2112.09959, Thms 1 and 2 |
| 5b | `norm(grad R)^2 = E norm(grad F)^2` | not found | same |
| 6a | `abs(E_F(rho) - E_F(sigma)) <= (log2 m + 1) sin A` | not found as stated; `(log2 m + 2) A` is a corollary of a paper of October 2026 | Tan and Tan, arXiv:2610.25299, Cor. 2 |
| 6b | the greatest slope `pi_m` along pure states | **known** | Reeb and Wolf, arXiv:1304.0036, Thm 8 |
| 6c | coins | known in substance, all parts | Vidal, Dür, Cirac, quant-ph/0112131; Bennett et al., quant-ph/9511030 |

Items 1 to 4: readers at work.

## 5. The flow and the slope (`bk-pairing`)

**The pointwise flow is in print.** M. Liero, A. Mielke, G. Savaré, arXiv:1508.07941, Theorem 8.11, Eqs. (8.45)-(8.47) **[read]**. `X` is a metric space, `C` the cone over it, points `[x, r]`, with
distance `r^2 + r'^2 - 2 r r' cos(d)`, `d` cut off at `pi`. For a function `zeta = xi(x) r^2` the Hopf-Lax formula gives again a function `xi_t(x) r^2`, with `xi_t` explicit, and
`d/dt xi_t + (1/2) abs(D xi_t)^2 + 2 xi_t^2 = 0` if `X` is a length space. Vectors up to a phase are the cone over the pure states with the angle `arccos abs(<phi|psi>)`, and a cost `F` is such a
`zeta`. So this is the first half of `flow.md`, Section 2, up to the factor in `t`, for pure states. Quotation (l. 5037 f.): "Let ξ ∈ Lipb (X) satisfy the uniform lower bound P := inf X ξ + 1/2 > 0 and let us set ζ([x, r]) := ξ(x)r 2 ."
Their Lemma 8.10(iii), Eq. (8.40) **[read]**, `abs(D zeta)^2 = (abs(D xi)^2 + 4 xi^2) r^2`, is the identity behind our `g'^2 + 4 g^2 <= Lambda^2`.
*Difference.* Their marginal of a measure on the cone keeps `x` and integrates `r^2`. Ours, the covariance, forgets `x` too. There is no roof there.

**The lifting lemma is in print.** V. A. Nguyen, S. Shafiee, D. Filipović, D. Kuhn, arXiv:2112.09959, Theorem 1 (Gelbrich's bound) and Theorem 2 (equality) **[read]**: the transport distance of two
laws is at least the distance `min norm(L - K)` of their covariances (means equal), with equality if one law is the image of the other under the positive linear map between the covariances. Quotation (l. 519):
"Theorem 1 (Gelbrich bound [46, Theorem 2.1])." Gelbrich 1990 itself was not opened. Their Proposition 1 **[read]**: the mean-covariance pairs of a transport ball are exactly a ball in this distance.
Real vectors, with means; ours are complex with the mean left in.

**The two together [inference].** The covariance maps balls onto balls (the word for this is submetry), so for any function `G` of laws the function "least `G` at given covariance" commutes with the Hopf-Lax formula. Apply this
to `G(law) = E F`. `flow.md` says the same under "Equidistant fibres". For quotients by a group the submetry statement on laws is Corollary 3.6 of Galaz-García, Kell, Mondino, Sosa, arXiv:1704.05428 **[read]**.
We found the commutation stated neither for roofs nor for costs under a moment constraint.

**The slope formula** was not found. The right side is Otto's expression for the squared slope of the linear function `law -> E F`; the new content is that an optimal law has the same slope as the roof, which holds because
there the gradient is one linear map, `grad F(Psi) = 2 H Psi`.
*Suggested wording for the node:* "The ingredients are known: the flow on costs is a case of Liero, Mielke and Savaré, Theorem 8.11, the lift is Gelbrich's. We did not find the statement for roofs, or the slope formula, in print."

*Searches.* Hopf-Lax with Bures distance and convex roof; quotient of transport space, density matrices, Riemannian submersion, covariance (two forms); submetry with Hopf-Lax; Gelbrich and moment sets;
Moreau envelope in the Bures-Wasserstein distance; worst-case expectation under a covariance penalty; gradient of the entanglement of formation in the Bures metric. All standard web searches, one page of results each.
Not followed: papers citing Gelbrich, and Afham and Tomamichel, arXiv:2602.14732 (projections in the Bures distance; seen only as a search result).

## 6. Continuity of the entanglement of formation, and coins

### 6a. The Lipschitz bound (`bk-steep`)

**A paper of October 2026 is close.** M. S. Tan and E. Y.-Z. Tan, "Fully quantum fidelity-based entropic continuity bounds", arXiv:2610.25299v1, Corollary 2, Eqs. (69), (70) **[read, with the proof strategy]**, natural logarithms:

    H(X|Y)_rho - H(X|Y)_sigma <= 2 A ln(d + sqrt(d^2 - 1)),        d = dim X, Y arbitrary quantum,
    H(X|Y)_rho - H(X|Y)_sigma <= 2 A ln(sqrt d + sqrt(d - 1))       if both states are classical on X.

Quotations: "it is natural, in the spirit of [23], to take the reduced great-circle path between Uhlmann purifications of ρAB and σAB" (l. 248 f.; `[23]` is Liu et al., arXiv:2210.04874); "Dimension-dependent
bounds on the entropy variance were previously obtained in [26] for the unconditional entropy, and in [27] for the conditional entropy" (l. 251 f.). The entanglement of formation is not mentioned (search of the text).

*Consequence for `E_F` [inference].* Winter's proof (arXiv:1507.07775, Corollary 4, proof read) measures an optimal preparation of one state on the purifying system and gets `E_F(sigma) - E_F(rho) <= H(A|X)_sigma - H(A|X)_rho`
with a classical register `X`; the two register states are at angle at most `A`. For each `x` measure in the eigenbasis of the state of `rho`. This leaves `H(A|X)_rho` as it is, raises `H(A|X)_sigma`, and does not raise the angle. Now
both states are classical, so

    abs(E_F(rho) - E_F(sigma)) <= 2 A log2(sqrt m + sqrt(m - 1)) < (log2 m + 2) A      bits, without remainder.

This replaces the consequence of Liu et al. (`2 log2 m`) in `prior-work-B.md` as the nearest bound for `m >= 4`.

| `m` | ours, times `sin A` | Tan and Tan with the step above, times `A` | Liu et al., times `A` | `pi_m`, no smaller constant possible |
|---|---|---|---|---|
| 2 | 2 | 2.543 | 2.322 | 1.912 |
| 3 | 2.585 | 3.307 | 3.284 | 2.518 |
| 4 | 3 | 3.800 | 4.022 | 2.919 |
| 10 | 4.322 | 5.247 | 6.644 | 4.140 |
| 1000 | 10.966 | 11.965 | 19.932 | 10.363 |

(Floating point, from the formulas.) **What is left to `bk-steep`:** the constant is smaller by up to one bit, the sine replaces the angle, and the bound is stated for `E_F`. The leading term `log2 m` and the absence of a remainder
are not ours alone. The method, a great circle and a bound on the variance of `ln 1/p`, is that of Sekatski et al. (arXiv:2009.01784, Eqs. (147)-(153), **[read]**), Liu et al., and Tan and Tan.

**Fidelity in Wilde's bound is in print.** M. E. Shirokov, arXiv:2201.11477, after Proposition 28 **[read]**, says that Eq. (200), `delta ln(d-1) + h2(delta)`, holds with `delta = sqrt(1 - Fid)`. Quotation (l. 3738): "may be significantly sharper".
So `BOOK.md` need not say "by our reading of the proof". This replaces the reference to arXiv:2505.00882 for this point.

**Conditional entropy, sharp in trace distance.** Berta, Costa Rico, Kossmann, Lami, Zeiss, arXiv:2607.24687v2, Theorem 1.1 **[read]**: `h2(delta) + delta log(d^2 - 1)`, tight. They name "bounds parameterized by fidelity or purified distance" (l. 328) as open.

**The cost `E_C` (goal 3 of the track).** Printed: Winter, Corollary 4, and Berta, Lami, Tomamichel, arXiv:2408.15226, Proposition 8, Eq. (55) **[read]**: `delta log(d^2 - 1) + h2(delta)`, `delta = sqrt(eps(2 - eps))`, `eps` the trace distance.
*[inference]* Put Tan and Tan's first bound into the last line of Winter's proof, where his Proposition 5 gives root fidelity at least `1 - eps`:

    abs(E_C(rho) - E_C(sigma)) <= 2 arccos(1 - eps) log2(m + sqrt(m^2 - 1)),       eps = trace distance <= sin A.

There is no entropy term, and the dimension enters only through a logarithm. But the bound goes like `sqrt eps`, so it is not Lipschitz in `A`. This route cannot do better: for commuting states a coupling of `p` and `q` has probability at least
`eps` off the diagonal, so the square of its root fidelity with the purification is at most `1 - eps`.

### 6b. The steepest pure state

D. Reeb and M. M. Wolf, arXiv:1304.0036, Theorem 8, Eqs. (7), (20), (21) **[read]**: over states of dimension `d` the variance of `-log rho` is at most `N(d) = max over r of r(1-r) (ln((1-r)(d-1)/r))^2`, attained exactly at the spectrum
`1 - r, r/(d-1), ..., r/(d-1)`; and `N(d) < (1/4) (ln(d-1))^2 + 1`. Quotation (l. 435): "Our main theorem here places a tight upper bound on the variance of the surprisal". So `pi_m = 2 sqrt(N(m))` of `lipschitz.md`, and its maximiser, are known. Checked
by formula for `m = 2` to `10^6`: `pi_m` stays below `sqrt((ln(m-1))^2 + 4)` nats, as their bound demands. That `pi_m > ln m` is not in their Theorem 8 or Eq. (22), which give only `pi_m > ln(m-1)`.
The number `Lambda` of `lipschitz.md` is the same maximum for a mixture (a register that tells which spectrum). Tan and Tan's Proposition 3 bounds it, not sharply. We did not find its exact value.

### 6c. Coins (`bk-coins`)

- *Additivity on the span of `|00>, |11>`.* G. Vidal, W. Dür, J. I. Cirac, quant-ph/0112131, Theorem and Eqs. (16), (19) **[read, with the proof]**: for `V` whose reduction to one side destroys entanglement, `E(Psi) >= E_F(rho_V) + E_F(pi_ab)` for
  every pure `Psi` on `V` and any other pair `ab`. Repeated `N` times with convexity it is our lower bound `H(w) >= N E(s)`. The same for the entropy of measurement outcomes: C. L. Liu, Q.-M. Ding, D. M. Tong, arXiv:1809.05475, Section 4.1 **[read, with the proof]**:
  "the coherence of formation is superadditive". Their proof is the chain rule, as ours. A. Winter and D. Yang, arXiv:1506.07975, Theorem 9 **[read]**: "Both Cf and Cr are additive under tensor products".
- *The count costs a logarithm.* C. H. Bennett, H. J. Bernstein, S. Popescu, B. Schumacher, quant-ph/9511030, Eq. (8) and the sentence after it (l. 323) **[read]**: "Because the entropy of the binomial distribution of k values increases only logarithmically
  with n, the fraction of the original entanglement nE captured as concentrated entanglement approaches 1 in the limit of large n." Their Eq. (8) is `E log2 binom(n, k)` for `n` equal pure pairs.
- *What is left.* The two-sided inequality for all bosonic states of given density, that is, the two known facts joined. We did not find it displayed. It should be called a corollary.

*Searches for item 6.* Lipschitz continuity of the entanglement of formation in the Bures, purified and angular distance (standard and extended); superadditivity of convex-roof coherence measures; conditional varentropy bounds; reference lists of
arXiv:2610.25299 and 2607.24687.
