# Prior work for the Book nodes of wave 8

Literature notes, begun 2026-12-22, track `prior`.
The readers' full notes are `wave-08-item-1.md`, `wave-08-item-2.md` (items 2 and 3) and `wave-08-item-4.md`. Not a node, nothing here is accepted. It continues `explore/book/prior-work-A.md` and `prior-work-B.md`.

Flags. **[read]** the statement was read in the full text under `refs/` (statements, not proofs, unless said). **[2]** the quotation was found in the file by a second reader.
**[inference]** our own short argument from printed results, checked by nobody else. "Not found" means not found by the searches listed, and nothing more.
Quotations are verbatim from `paper.txt`; `l.` is the line there. Formulas garbled by the text extraction are written out separately.
`A` is the angle of two states, `cos A = tr|sqrt rho sqrt sigma|`; `m` the smaller local dimension.

## Verdicts

| Item | Statement | Verdict | Closest source |
|---|---|---|---|
| 1a | two costs constant on a preparation, complex states | **corollary of** a paper of July 2026, with fewer states | Kumar and Wolf, arXiv:2607.23066, Thm 1 |
| 1b | the same with exactly `r` states, `r` prime; one cost, every `r` | **known** | the same, rank 1; Yamabe and Yujobo 1950, Theorem |
| 1c | two costs, exactly `r` states, `r` composite; four costs over the quaternions; the general form for a compact set | not found, neither proof nor counterexample | |
| 1d | two expectation values, `r` states | **corollary of** | Damm and Faßbender, arXiv:1910.08813, Prop. 13(b) |
| 2a | `E_C(omega) >= n E_C(rho)` for every `omega` of density `rho` | **known** (five preprints, 15 to 17 December 2026) | Wyderka et al., arXiv:2612.27106, Cor. 4, Eq. (22) |
| 2b | `E_* = E_C` | **corollary of** the same | same; Mazzola, Renner, Sutter, arXiv:2612.25104, Thm 3.1 |
| 2c | Holevo capacity with a constraint | known in substance | Schmitt, arXiv:2612.24962, Thm 2.1; Lami et al., arXiv:2612.29274, Cor. 10 |
| 3a | one pure state of density `rho` below `n E_F(rho)` forces `E_C < E_F` | **corollary of** 2a, one line; the sentence not found | Mazzola, Renner, Sutter, Cor. 3.5; relatives below |
| 3b | the same at the same `n`: then `E_F(rho^n) < n E_F(rho)` | not found for `n >= 3`; `n = 2` corollary of | Pomeransky, quant-ph/0305056, Sec. IV |
| 4a | `R_f(rho) <= sum <Abar_k^2>` | not found as stated; **short corollary of** a printed lemma [inference] | Jeronimo, Wu, Xu, arXiv:2608.02590, Lemma 3.3 |
| 4b | the gap, order `1/(N-1)` | not found with `R_f(rho)` in it; worst case known in substance | same, Prop. 3.5; Lewin, arXiv:1510.04407, Eq. (3.3) |
| 4c | covariance matrices of preparations of `r` | **known** | Fialkow and Nie, arXiv:0908.3230, Thm 4.7(a); Tóth and Pitrik, arXiv:2605.03022, Thm S1 |
| 4d | `Var_G(Abar) = (1 + 2/(N(1-abs(r)^2))) Var` for one ensemble | not found as stated; corollary of 4c and the total spin [inference] | same |
| 4e | only squares; the theorem for two bosons | not found; weakest search | |
| 5a | `Q_t` commutes with the roof | not found for roofs; both halves are in print | Liero, Mielke, Savaré, arXiv:1508.07941, Thm 8.11; Gelbrich's bound, arXiv:2112.09959, Thms 1 and 2 |
| 5b | `norm(grad R)^2 = E norm(grad F)^2` | not found | same |
| 6a | `abs(E_F(rho) - E_F(sigma)) <= (log2 m + 1) sin A` | not found as stated; `(log2 m + 2) A` is a corollary of a paper of October 2026 | Tan and Tan, arXiv:2610.25299, Cor. 2 |
| 6b | the greatest slope `pi_m` along pure states | **known** | Reeb and Wolf, arXiv:1304.0036, Thm 8 |
| 6c | coins | known in substance, all parts | Vidal, Dür, Cirac, quant-ph/0112131; Bennett et al., quant-ph/9511030 |


## 1. Two costs at once (`bk-twocosts`)

**The complex theorem.** N. Kumar, M. M. Wolf, "The Ruskai-Audenaert conjecture & equipartitions of positive operators", arXiv:2607.23066v1 (25 July 2026), Theorem 1 **[read, with proof; 2]**.
For `P >= 0` on a finite-dimensional complex space, `f` continuous from the Hermitian matrices to `R^k`, `n` prime and `rank P <= r n`, there are positive `P_1..P_n` of rank at most `r` with sum `P` and equal `f`, if `r = n^a q`
(`q` coprime to `n`) and `k <= 2(n^(a+1)-1)/(n-1)`. Quotation (l. 269): "(i) r = 1 and n prime leads to k ≤ 2." The case `n = 2` is done there with Borsuk-Ulam, as in `equal.md`.
- *Exactly `r` states, `r` our rank, prime* [inference]: work on the support, `P = rho`, `f(P) = F(P/tr P)`. The parts are `rho^(1/2) Q_i rho^(1/2)` with orthogonal projectors `Q_i`, of trace at least `lambda_min(rho)`, so `f` extends continuously.
- *Every rank* [inference, read by two of us]: `n` the smallest prime at least `r`, `rho` embedded in `C^n`, the theorem applied to `(1-eps) rho + eps tau`, then `eps -> 0` along a subsequence. The limit states with positive weight lie in the support.
  So `n < 2r` states suffice (Bertrand).
- The authors leave composite `n` open (l. 371 f.): "While we do not know to what extent the restriction to prime n in Cor.3 or the nonlinear case of Cor.4 is necessary, the following implication is an example".
- Their Corollary 4 has what we do not have: equal *weights* and one continuous cost equal, for `N` prime and at least the rank.

*Topology behind it.* S. Basu, B. Kundu, "The index of equidimensional flag manifolds", arXiv:2207.13302, Theorem A, Theorem 5.4, Theorem 1.1(a) **[read; 2]** (l. 79): "For every proper convex body C ⊂ Cpn , there exist p mutually orthogonal".
Their earlier paper, arXiv:2103.02500, is weaker for us: for two functions it needs dimension `2p-1`. On other numbers it has (l. 914): "significantly weaker results for prime powers, and no results for non prime powers."

**One cost.** H. Yamabe, Z. Yujobo, "On the continuous function defined on a sphere", Osaka Math. J. 2 (1950) 19-22, Theorem (l. 182) **[read, with proof; 2]**: a continuous real function on a sphere is equal at the points of some orthonormal basis, in every dimension.
Applied to `t -> f(rho^(1/2) t)` normalised, it gives `r` states with one cost equal, for real, complex and quaternionic states [inference]. For complex bases it is Kumar and Wolf, Proposition 4.

**Two expectation values.** T. Damm, H. Faßbender, arXiv:1910.08813, Proposition 13(b) **[read]** (l. 585): "(b) There exists a unitary matrix V ∈ Cn×n such that V ∗ AV and V ∗ BV are hollow,". Hollow means zero diagonal. They credit the case of
one matrix to Fillmore 1969; C. de Seguins Pazzis, arXiv:1207.0631 (l. 58), credits to Fillmore plain similarity only. Fillmore was not seen.

**Not found.** The hull of a fibre for a general compact set; four functions over the quaternions; two functions and `r` composite; the elementary proof by a partition of unity and Brouwer. The known counterexamples to Knaster's question use special point sets, not
orthonormal bases (Karasev and Volovikov, arXiv:0905.2047, introduction read).
**Library.** Crabb and Jaworowski 2009, see the end.
*Searches* (reader, about 20 on the web, arXiv listing, two of 40 papers in Consensus, citing papers of Crabb-Jaworowski and Basu-Kundu): Kakutani and Dyson for unitary frames, flags and Borsuk-Ulam, hull of a level set, waist and central point, KKM, Knaster,
connected level sets, equal-entanglement decompositions, belief splitting. Not opened: Kakutani 1942, Dyson 1951, Yang, Floyd 1955, Volovikov 1992, Makeev.

## 2. The cost sees only the density (`bk-density`)

**Known since mid December 2026.** Five preprints, none refereed; four of them cite each other as concurrent. Several state that a language model helped with the proofs.
1. N. Wyderka, R. Brinster, H. Kampermann, D. Bruß, T. V. Kondra, arXiv:2612.27106v1 (16 December) **[read, with proofs, by two readers: no gap found; 2]**. Theorem 1, Eq. (7), all marginals equal; Corollary 4, Eq. (22): `E_C(tau_m) >= m E_C(average marginal)` for every `tau_m`; Eq. (23): the product of the
   marginals costs no more, "i.e., any form of correlation can only increase the" cost (l. 248).
2. G. Mazzola, R. Renner, D. Sutter, arXiv:2612.25104v1 (15 December) **[read: statements, part of the proofs; 2]**. Theorem 3.1, Eq. (121): `E_C(rho) = lim (1/n) min H(A^n)` over all states of `n` pairs whose one-pair states are all `rho`. Corollary 3.5, Eq. (144): the average marginal.
   Theorem 2.2: the same for other regularised measures, the relative entropy of entanglement among them. Proposition 3.2: with permutation symmetry the limit is `E_F(rho)`.
3. L. Schmitt, arXiv:2612.24962v1 (15 December) **[read, with proofs; 2]**. Theorem 1.1 (l. 38): "Every coupling ω of the states ρ1 and ρ2 satisfies" `E_C(omega) >= E_C(rho_1 x rho_2)`. The shortest proof: Pomeransky's argument for `E_C` (Lemma 1.2), then two copies regrouped.
4. M. Parentin, R. Ganardi, arXiv:2612.27193v1 (16 December) **[read: main text]**. Theorem 2, for LOCC and for PPT operations. Corollary S3.17 (l. 2685): "In particular, EC,O is strongly superadditive if and only if it is additive on arbitrary tensor products."
5. L. Lami, Y. Li, B. Regula, X. Wang, C. Zhu, arXiv:2612.29274v1 (17 December) **[read: statements]**. Theorem 1, the same by convex splitting; Theorem 4 for channels; Theorem 6: correlations can lower the strong converse exponent.

*Why ours follows* [inference]. A pure `chi` of `n` pairs has `E_C(chi) = E(chi)`, so Corollary 4 of 1 gives `E(chi) >= n E_C(rho)`, that is `E_* >= E_C`. The other direction is our block construction (`copies.md`, Section 1).
*What differs.* They allow mixed states and fix every marginal or the average. We ask for one pure state with an exactly prescribed average. This form was not found in print, and neither was the sentence that `E_C` is the greatest extensive function below `E`.
*The Holevo side.* Schmitt, Theorem 2.1 **[read]**: the classical capacity is the maximum over one-use inputs `rho` of `H(N(rho)) - E_C(V rho V^dagger)`, `V` the isometry of the channel. Lami et al., Corollary 10, say the same with a product average.

**Limits of the statement in print.**
- *Exact cost.* R. Ganardi, arXiv:2605.04879, Propositions 1, 2 and Corollary 3 **[read by one reader]**: with zero error, two correlated copies can cost strictly less than two independent ones. So a proof must use the vanishing error.
- *Different states.* Superadditivity with the separate costs on the right is equivalent to additivity on products. Its failure is reported by J. Wang, Hexagon preprints 2612.01377 and 2612.00345 **[statement read only]**, unrefereed, and said there to be mainly AI-generated. Lami et al. write (l. 87 f.) that it
  "has been recently claimed to fail". Reported, not known.
- *When the cost is the formation.* G. Adesso, K. Fang, arXiv:2612.26557v1 (16 December), Theorem 1 **[abstract and statement read]**: `E_C = E_F` for every state of a qubit and a qudit. G. Zhen, X. Wang, arXiv:2612.35180v1 (21 December), Theorem 1 and Corollaries 3, 4 **[statements read; the proof of Theorem 1 is
  in a supplement and was not checked]**: `E_F` is strongly superadditive as soon as one of the two marginals has rank at most two, or only vectors of Schmidt rank at most two in its support; so `E_C = E_F` for **every state of rank two**, in any dimension (l. 23 f.): "including every rank-two state, entanglement cost equals".

**More, from the second pass of the reader.** Regularised relative entropy: the same marginal bound is said to be in arXiv:2605.16500 (May 2026) **[one reader]**. The inequality with the product of the marginals at *one* block, for the constrained capacity, is
"assumption A" of M. E. Shirokov, quant-ph/0402178, Eq. (12) **[read]**: `chi(omega_H x omega_K) >= chi(omega)`; no proof and no counterexample was found. Lami et al., Corollary 10 with Eqs. (74)-(76) **[read, with proof]**, settle it in the limit: correlated codewords with mean input `rho` never beat the regularised value.
Normal approximation or a central limit theorem used for entanglement was not found, but two of these queries came back empty for no visible reason, so this says little.

## 3. One pure state decides (`bk-onepure`)

**The hard half is a corollary since December 2026.** If `chi` is pure with density `rho` and `E(chi) < n E_F(rho)`, then `n E_C(rho) <= E_C(chi) = E(chi) < n E_F(rho)` by item 2 [inference, one line]. The converse is the elementary block construction. The sentence itself was not found.
**What stays ours** is the version at fixed `n`: the same `chi` shows `E_F(rho^n) < n E_F(rho)` for the product of `n` copies, and the route through `E_C` loses that. For `n = 2` it follows from Pomeransky (mix `chi` with its exchanged copy). For `n >= 3` it was not found.

*Older relatives.*
- A. A. Pomeransky, quant-ph/0305056, Section IV, Eqs. (33), (34) **[passages read; 2]**: if `E_F` is additive on `rho_1 x rho_2`, then `E_F(omega) >= E_F(rho_1) + E_F(rho_2)` for every `omega` with these marginals. It is local: (l. 382) "additivity for its reduced density matrices ρ1 and ρ2 only and does not require the additivity for all states."
  Newer papers quote it for all states at once.
- P. W. Shor, quant-ph/0305035, Section 6 **[one reader]**: the same argument starting from one pure state of two pairs, stated for all states.
- M. E. Shirokov, quant-ph/0308168, Theorem 2 **[one reader]**: an equivalence at two fixed average states, with ensembles in place of one state.
- A. M. Polloreno, arXiv:2611.33129 (November 2026), Lemma 12 (l. 588) and Appendix G **[statement read; proof by one reader]**: for another cost (visible compression) additivity on `sigma_1 x sigma_2` gives the bound for every state with these marginals, by the tangent-plane argument of `copies.md`; it is used backwards, one witness gives
  `F(sigma^2) < 2F(sigma)`.
In all of these there are two systems, and each marginal is fixed, not only the average.
*That the theorem is not empty:* M. Fukuda, M. M. Wolf, arXiv:0704.1092, Proposition 4 **[one reader]**: a non-additive pair `rho_1, rho_2` gives one state, their direct sum with equal weights, that is not additive with itself.

*Searches for items 2 and 3* (reader): arXiv listing on the entanglement cost with marginals, superadditivity, permutations, de Finetti, convex split, broadcast regularisation, asymptotic normality; the web on catalytic and marginal transformations, coordination, constrained capacity, constant composition codes; titles of the papers
citing Pomeransky (44), Holevo and Shirokov (66), Shirokov (1), Ganardi et al. (25) and others. The papers citing arXiv:2605.04879 and 0901.1280 could not be listed.

## 4. Bosons, squares, chords (`bk-urns`, `bk-chords`)

**The inequality `R_f(rho) <= sum <Abar_k^2>`.** Not found as stated. F. G. Jeronimo, P. Wu, J. Xu, arXiv:2608.02590v1, Lemma 3.3 **[read, with proof; 2]** (l. 1375: "Lemma 3.3 (Complex-sphere argmax estimate)."): at the condensate `u^N` nearest to `Psi`, overlap `c`,
the contraction of `Psi` with `N-2` copies of `u` is `c u^2 + zeta`, `zeta` in the symmetric square of the complement of `u`, and `abs(<v^2, zeta>) <= c/(N-1)` for unit `v` orthogonal to `u`.
*From there to ours* [inference, checked by two of us and on random states]. Write `A u = a u + delta`. Counting equal and unequal pairs, `<u^N|Abar^2|Psi>/c = a^2 + Var_u(A)/N + ((N-1)/N) <delta^2, zeta>/c`, and the last term is at most `Var_u(A)/N` in modulus.
So the real part lies between `a^2` and `a^2 + 2 Var_u(A)/N`. This is the step in our proof; duality in a one-particle field does the rest. They have the bound with an error and no density constraint, no replacement, no roof.

*Known case.* M. Lewin, arXiv:1510.04407v1, Lemmas 3.2, 3.3 and Eq. (3.3) **[read, with proofs; 2]**, for commuting squares and a real one-particle operator that preserves positivity: `<H_N> >= N e_Hartree - N w(0)/(2(N-1))`. The last term is the energy of the equal pairs, so with
these counted no bosons get below the Hartree energy. Quotation (l. 378): "We start with the well-known case of a positive-definite". The proof uses the square root of the density and does not reach operators that do not commute. The same lemma is in
N. Rougerie, arXiv:2002.02678, Lemma 2.6.
*One or two squares*: `R_f(rho)` is then `sum <A_k>_rho^2` (Tóth and Pitrik, arXiv:2605.03022v3, Eq. (S26c) **[read; 2]**), and the inequality is Cauchy-Schwarz. Content begins with three squares.
*A lead.* P. T. Nam, R. Seiringer, arXiv:1402.1153v2 (l. 477 f.) **[passage read; 2]**, for degenerate Hartree minimisers: "we cannot / show that HN − N eH is bounded from below uniformly in N". For bounded `w` of positive type our inequality would give the bound `-N w(0)/(2(N-1))` [inference];
the infinite-dimensional version with an unbounded one-particle operator is not written out, and later papers were looked through by title only. Ask an expert before saying anything.

**One ensemble for all squares.** Not found in dimension three or more. For a qubit it follows from the chords.
M. Fannes, C. Vandenplas, quant-ph/0605216v1, Theorem 2 **[read, with proof; 2]** (l. 95): "A symmetric state ω on Md (C) ⊗ Md (C) is exchangeable iff" `omega(B x B) >= 0` for all Hermitian `B`. This looks stronger but is about mixtures of *mixed* products, for which ours is empty. As printed it is false for local dimension five and more
[inference, checked by two of us]: take the diagonal state with weights proportional to the 5 by 5 matrix with 1 on the diagonal, `(sqrt5-1)/2` between neighbours on the 5-cycle and 0 elsewhere. It is positive semidefinite, but the Horn form, nonnegative on nonnegative vectors, gives
`10 - 5 sqrt5 < 0` on it. The proof assumes that one can always arrive at an invertible minimiser. Do not use it as a tool.

**The gap.** Jeronimo, Wu, Xu, Proposition 3.5, Eq. (3.17) **[read by one reader]**, and Lewin (3.3) have the rate `1/(N-1)` with the worst case over all states. The form with `R_f(rho)` and the largest average variance of preparations of the given `rho` was not found.

**The bound from above: a printed argument is better than ours.** Tóth and Pitrik, Theorem 2, Eq. (6), proof in SM4, Eqs. (S70)-(S73) **[read, with proof; 2]**: `F(rho,h) <= (4N/(N-1)) (tr(h^2 rho) - C_N)`, `C_N` the mean of `h x h` over unequal pairs, from `F <= 4 Var` and monotonicity
under the partial trace. They state it for ground states of one model; the argument uses only invariance under permutations [inference, checked by two of us]. Hence for every permutation-invariant state of density `rho`

    <Abar^2>  <=  tr(A^2 rho) - (1-1/N)^2 F(rho,A)/4 .

`bosons.md`, Theorem 2, has `1-2/N` in place of `(1-1/N)^2`, which is weaker, and needs bosons. Replace it.

**Covariance matrices.** L. Fialkow, J. Nie, arXiv:0908.3230v2, Theorem 4.7(a) **[read, with proof; 2]** (l. 1186): "Suppose q(x) is quadratic and S(q) is compact and nonempty." A list of moments up to degree two comes from a measure on the set `q = 0` if and only if its moment matrix is positive
semidefinite and it annihilates `q`. With `q = 1-abs(x)^2` this says: the covariance matrices of laws on the sphere with mean `r` are exactly the `P >= 0` with `tr P = 1-abs(r)^2`, in every dimension of the sphere. For the qubit Tóth and Pitrik, Theorem S1, have the necessary conditions and the two extreme
chords: (l. 710) "satisfies K ≥ 0 and Tr K = 1 − |⃗r|2". The engine in Fialkow and Nie is Sturm and Zhang, "On cones of nonnegative quadratic functions", Corollary 4 **[read by one reader]**.
In other words it is in A. R. Usha Devi, M. S. Uma, R. Prabhu, A. K. Rajagopal, quant-ph/0601035: a symmetric state of two qubits is separable if and only if `T - s s^T >= 0` **[read by one reader]**.
*The factor `1 + 2/(N(1-abs(r)^2))`*: not found as stated. The covariance matrix of the averaged Pauli matrices is positive semidefinite with trace `1-abs(r)^2+2/N`, by the total spin; rescale it and apply the theorem [inference]. Ours is the proof by random chords and the reading as one ensemble.

**Only squares.** Not found, neither the theorem nor the theorem for two bosons. The statement has no standard name, so this search says little.

*Searches* (reader, about 20 on the web and 15 in OpenAlex): Hartree energy as a lower bound, positive-definite interactions, rotating bosons, product states on the symmetric space, collective spin and coherent states, Berezin-Lieb, rank-one decompositions, moment problems on spheres,
covariance matrices of ensembles, de Finetti with exact marginals, Jensen inequalities for collective spin. Not searched: Reznick, real Waring decompositions, Hall-Post bounds.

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
