# Track `prior`: report (kept current)

Started 2026-12-22. Status of each item: `searching`, `draft` (one reader), `checked` (quotation found by a second reader in the source).
Nothing below is a claim of novelty. "Not found" means not found by the searches listed in `explore/prior-art/wave-08.md`, where the quotations and theorem numbers are.

| Item | For node | Status |
|---|---|---|
| 1 two costs constant | `bk-twocosts` | complex case **a corollary of a paper of July 2026**, checked at the source |
| 2 cost as a function of the density | `bk-density` | **in print** (five preprints of 15 to 17 December 2026), checked at the source |
| 3 one pure state decides | `bk-onepure` | hard half **a corollary of item 2**; the version at the same `n` not found for `n >= 3` |
| 4 bosons, squares, chords | `bk-urns`, `bk-chords` | checked at the source: the inequality is a short corollary of a printed lemma, the chord set is **known**, the rest not found |
| 5 slope formula, flow | `bk-pairing` | reviewed: not found for roofs; the ingredients are partly in print |
| 6 Lipschitz bound, coins | `bk-steep`, `bk-coins` | reviewed: a slightly weaker bound is a corollary of a paper of October 2026; coins with `log2(N+1)` a corollary, with half a logarithm not found |

## For track `density`: the main claim is in print (16 December 2026). Read this first

**N. Wyderka, R. Brinster, H. Kampermann, D. Bruß, T. V. Kondra, "Correlations do not decrease entanglement cost", arXiv:2612.27106v1** (local: `refs/wyderka-2026-correlations-do-not-decrease-cost-2612.27106`).
Opened and read by the reader and by the orchestrator (statements, and the main text of the proof; Appendix B not yet checked).
- Theorem 1: if all `m` pair marginals of `tau_m` equal `rho`, then `E_C(tau_m) >= m E_C(rho)`. Corollary 4, part 1, Eq. (22): `E_C(tau_m) >= m E_C(average marginal)`, for any `tau_m`.
- For a pure state `chi` of `n` pairs `E_C(chi) = E(chi)`. So Corollary 4 gives `E(chi) >= n E_C(rho)` for every pure `chi` of density `rho`, that is `E_* >= E_C`. The other direction is our block construction. **Together `E_* = E_C`.** Our claim is a corollary.
- Corollary 4, part 2: `E_C(tau_m) >= E_C(rho_1 ⊗ ... ⊗ rho_m)`. This is also in `density.md` for `E_*`.
- Their proof is two pages and uses no fluctuations and no Young diagrams: hide `k = alpha N` blocks of `tau_m` at random places among copies of `rho`; the purified distance to `rho^{⊗N}` is at most `c alpha` (Lemma 3); the cost changes by at most the *square* of the
  distance times `N log d` (Lemma 2, for states made exactly from Bell pairs); divide by `alpha` and let `alpha -> 0`.
- **G. Mazzola, R. Renner, D. Sutter, "Replica entanglement equals entanglement cost", arXiv:2612.25104v1**, statements read. Theorem 3.1: `E_C(rho) = lim (1/n) min H(A^n)` over all states of `n` pairs, mixed ones included, whose one-pair
  states are all `rho`. Theorem 2.2: `E^inf(rho_12) >= E^inf(rho_1 ⊗ rho_2)` for every `E` with three listed properties, among them the relative entropy of entanglement. Corollary 3.5 is the average-marginal form, Corollary 3.6 the approximate one.
  Proposition 3.2: if the state must also be invariant under permutations of the pairs, the same limit is `E_F(rho)`. This contains our remark that cheap states are never symmetric for large `n`, except for our error term. Corollary 3.3: so the two can differ.
  Their proof builds a cheap "decorrelation channel" from raising operators and Young diagrams; it is the closest to the two sketches of ours.
- **L. Schmitt, "A marginal bound on entanglement cost and classical capacity", arXiv:2612.24962v1**, statements and the proof of the main theorem read. Theorem 1.1: `E_C(omega) >= E_C(rho_1 ⊗ rho_2)`. **This is the shortest proof, one page:** Pomeransky's argument
  works for `E_C` (Lemma 1.2: additivity on `rho_1 ⊗ rho_2` gives superadditivity for all couplings); then take two copies of `omega` and regroup, so that both marginals are `rho_1 ⊗ rho_2`, where additivity is automatic.
  The regrouping is the one in `density.md`, Section 1. *Goal 3 is there too:* Theorem 2.1, `C(N) = max over rho of [H(N(rho)) - E_C(V rho V^dagger)]`, `V` the isometry of the channel.
- M. Parentin, R. Ganardi, "All about entanglement cost", arXiv:2612.27193v1, Theorem 2 (correlated catalysts do not lower the cost), abstract and introduction read.
- *Additivity on different states and superadditivity with the separate states* (both open in `density.md`; equivalent by Parentin and Ganardi, Corollary S3.17): Schmitt, Section 2.1, deduces that `E_C(rho_1 ⊗ rho_2) < E_C(rho_1) + E_C(rho_2)` occurs, from a preprint of J. Wang (hexagonmath.org 2612.00345). We have not read that one. It is unrefereed and made with much help of a
  language model. Do not cite the non-additivity as established.
- **What is left to us.** (1) *One pure* state, with only the *average* fixed, instead of mixed states with all marginals fixed. The step is the block construction and `E_C(chi) = E(chi)`: a corollary. (2) `bk-onepure`: the hard half is one line from the same papers. **What stays ours is the version at the same `n`:** one pure state of `n` pairs of density `rho` below `n E_F(rho)` gives `E_F(rho^{⊗n}) < n E_F(rho)`. Not found for `n >= 3`; for `n = 2` it follows from
  Pomeransky, quant-ph/0305056, Section IV. State the node in this form and credit Pomeransky, Shor (quant-ph/0305035, Section 6), Shirokov (quant-ph/0308168, Theorem 2) and Polloreno (arXiv:2611.33129, Lemma 12, same proof for another cost). (3) The universal property ("greatest extensive function below `E`"): not seen so far.
- **A fifth one:** L. Lami, Y. Li, B. Regula, X. Wang, C. Zhu, arXiv:2612.29274v1 (17 December), Theorem 1, by convex splitting; Corollary 10 is the constrained capacity (goal 3). It lists the other four as concurrent.
- **Two that say when nothing can be gained by many pairs (statements read, proofs not checked).** Adesso and Fang, arXiv:2612.26557v1 (16 December), Theorem 1: `E_C = E_F` for every state of a qubit and a qudit. Zhen and Wang, arXiv:2612.35180v1 (21 December), Theorem 1, Corollaries 3 and 4: `E_F` is strongly
  superadditive if one marginal has rank at most two, or only Schmidt rank at most two in its support; so `E_C = E_F` for **every state of rank two**. For `bk-onepure` and for numerics: an example with `E_C < E_F` needs rank three and a vector of Schmidt rank three in the support.
- *Warning from the exact cost:* Ganardi, arXiv:2605.04879, Propositions 1, 2: with zero error the statement is false. A proof that would also work for exact Schmidt ranks is wrong.
- *Suggestion to the track:* stop the long proof. Make the theorem an `input` with these sources, or write Schmitt's one-page proof with credit. All four papers are preprints of 15 and 16 December 2026, none refereed, so a check of one proof by us, or in Lean, has value.

## For track `formation`

**`bk-steep`.** A paper of 18 October 2026 is close: Tan and Tan, arXiv:2610.25299, Corollary 2, bounds conditional entropies by the angle, without remainder. With Winter's register and one measurement in an eigenbasis (our inference, not
in print; please check it, it is four lines in `wave-08.md`, 6a) it gives `|E_F(rho) - E_F(sigma)| <= 2 A log2(sqrt m + sqrt(m-1)) < (log2 m + 2) A`. So the leading term `log2 m` and the missing remainder are not ours alone.
Ours keeps: up to one bit in the constant, the sine, the statement for `E_F`. The great-circle method is Sekatski et al. (2009.01784), Liu et al. (2210.04874), Tan and Tan: credit it.
The constant `pi_m` and its maximiser are **known**: `pi_m = 2 sqrt(N(m))`, Reeb and Wolf, arXiv:1304.0036, Theorem 8. Cite it, do not reprove it.
Wilde's bound with `delta = sqrt(1 - Fid)`, for `delta <= 1 - 1/d`, is printed: Shirokov, arXiv:2201.11477, after Proposition 28.
**Goal 3, `E_C`.** Tan and Tan's first bound in the last line of Winter's proof of his Corollary 4 gives (our inference) `|E_C(rho) - E_C(sigma)| <= 2 arccos(1 - T) log2(m + sqrt(m^2 - 1))`, `T` the trace distance. Dimension-only and without entropy term, but like `sqrt T`.
The angle of Winter's coupling alone cannot give a bound linear in `T` or in the angle: for commuting states it loses a square root. The reviewer (Sol) checked both deductions, for `E_F` and for `E_C`.

**`bk-coins`.** Known in substance. The lower bound is Vidal, Dür, Cirac, quant-ph/0112131, Eqs. (16), (19), repeated; also Liu, Ding, Tong, arXiv:1809.05475, Section 4.1, with the same chain rule. The logarithm for the count is Bennett et al., quant-ph/9511030, after Eq. (8).
Write "a corollary of two known facts" for the inequality with loss at most `log2(N+1)`; displayed we did not find it. **The uniform bound with half a logarithm, `(1/2) log2(12(N+1))`, is not in these sources** and stays yours.

## For track `costs`

**`bk-pairing`.** Pairing: credits as in `prior-work-B.md`. For bounded Lipschitz costs the flow on pure states is a case of Liero, Mielke, Savaré, arXiv:1508.07941, Theorem 8.11. The lifting lemma is printed for *real* vectors, centred covariances and, for balls onto balls, a positive definite centre (arXiv:2112.09959, Theorems 1, 2, Proposition 1).
Our complex form with singular `rho` needs its own short proof: keep it in the node (one is in `wave-08.md`, item 5).
That the flow commutes with the roof, and the slope formula, we did not find in print. Wording proposed in `wave-08.md`, item 5.
**`bk-twocosts`: the complex theorem is a corollary of a printed one.** N. Kumar and M. M. Wolf, "The Ruskai-Audenaert conjecture & equipartitions of positive operators", arXiv:2607.23066v1 (25 July 2026), Theorem 1, opened by the reader and by the orchestrator.
For a positive `P` of rank at most `n`, `n` prime, and a continuous map `f` from Hermitian matrices to the plane, `P` is a sum of `n` positive matrices of rank at most one with equal `f` (their remark (i): "r = 1 and n prime leads to k <= 2").
- *Your question of `r` states, `r` prime (2, 3, 5, 7, ...):* known. Take `P = rho` on its support and `f(P) = F(P/tr P)`, extended continuously. So the sketch for `r = 3` is not needed. The topology is Basu and Kundu, arXiv:2207.13302, Theorem 1.1(a) and Theorem 5.4 (`n = 1`).
- *Every rank* (our deduction, read by two of us, not in print): put `rho` into `C^n`, `n` the smallest prime at least `r`; apply the theorem to `(1-eps) rho + eps tau` of full rank; let `eps -> 0`. So `n < 2r` pure states suffice, instead of `r^2`.
- *One function, every `r`, exactly `r` states:* known, Yamabe and Yujobo, Osaka Math. J. 2 (1950) 19-22 (open copy in `refs/`), for real, complex and quaternionic states. Kumar and Wolf, Proposition 4, say it for bases.
- *Two expectation values, `r` states:* a corollary of Damm and Faßbender, arXiv:1910.08813, Proposition 13(b). Do not credit the unitary statement to Fillmore 1969 until his paper is seen: another source credits to him similarity only.
- **Not found in print:** the general form for a compact set `X` whose half-space sections have no low holes; four functions over the quaternions; the failure for one function more; the elementary proof with Brouwer; `r` states for two functions and composite `r` (4, 6, 8, ...), neither proof nor counterexample. **That last one is
  your open problem now.** Kumar and Wolf leave the same restriction open. For `r` not a prime power, symmetry of the basis alone probably cannot decide it.
- *They have something we do not:* Corollary 4, equal *weights* and one continuous cost equal, for `N` prime and at least the rank. With one cost the weights can be made equal too.
- *Suggestion:* keep the node for its general form and its short proof, and say in the first paragraph that the complex case is a corollary of Kumar and Wolf. It should no longer count as a vital priority claim.
- Crabb and Jaworowski (2009) is closed and no theorem number could be seen. See the list for the library.

## For track `urns`

**`bk-urns`.**
- *`R_f(rho) <= sum <Abar_k^2>`:* not found as stated, but a short corollary of Jeronimo, Wu, Xu, arXiv:2608.02590, Lemma 3.3 (three lines, in `wave-08.md`, item 4). Credit the nearest condensate and its second-order condition to them. For commuting squares and a real one-particle term it is the
  classical mean-field bound: Lewin, arXiv:1510.04407, Lemmas 3.2, 3.3, Eq. (3.3). With one or two squares it is Cauchy-Schwarz, since the roof is then `sum <A_k>^2`: the content begins with three squares.
- *One ensemble for all squares:* not found in dimension three or more. Do **not** use Fannes and Vandenplas, quant-ph/0605216, Theorem 2: it is about mixed products and false as printed from local dimension five on (our counterexample is in `wave-08.md`).
- *The gap:* the rate `1/(N-1)` is known for the worst case (Jeronimo, Wu, Xu, Proposition 3.5). The form with `R_f(rho)` was not found.
- ***The bound from above should be changed.*** The proof of Tóth and Pitrik, arXiv:2605.03022, Theorem 2 (SM4) gives, for every permutation-invariant state of density `rho`, bosons or not:
  `<Abar^2> <= tr(A^2 rho) - (1-1/N)^2 F(rho,A)/4`. Ours has `1-2/N`, which is weaker. Four lines: let `G = A_1 - (1/(N-1)) sum_{n>=2} A_n`. Tracing out all but the first particle gives `F(rho,A) <= F(G) <= 4 <G^2> = (4N/(N-1)) (tr(A^2 rho) - C)`, `C` the mean over unequal pairs;
  and `<Abar^2> = tr(A^2 rho)/N + (1-1/N) C`. Checked by two of us.
- *Only squares; two bosons on a qubit:* not found. The weakest search of all; write "we did not find it in print".
- *A lead, not a claim:* Nam and Seiringer, arXiv:1402.1153 (2014), say they cannot show that `H_N - N e_H` is bounded below when the Hartree minimiser is degenerate. For bounded continuous interactions of positive type our inequality gives it; the step to infinite dimension is sketched in the review (`wave-08.md`, item 4). Their interactions are more general. Ask an expert first.

**`bk-chords`.** *Which covariance matrices occur* is **known**: Fialkow and Nie, arXiv:0908.3230, Theorem 4.7(a), on spheres of every dimension; Tóth and Pitrik, Theorem S1, for the qubit roof. Also Usha Devi et al., quant-ph/0601035 (separability of two symmetric qubits).
The equality with `1 + 2/(N(1-|r|^2))` was not found; it follows from that theorem and the total spin. The proof by random chords is ours.

## For the lead: texts for `BOOK.md` (credits only)

1. *Two costs at once:* "For complex states and one or two costs this is a corollary of a theorem of N. Kumar and M. M. Wolf (arXiv:2607.23066, Theorem 1), who use the topology of flag manifolds; for one cost it goes back to H. Yamabe and Z. Yujobo (1950). The general form for a compact set, the four costs over the quaternions and the proof by Brouwer we did not find in print."
2. *Two expectation values, `r` states:* replace the credit to Fillmore by "T. Damm and H. Faßbender, arXiv:1910.08813, Proposition 13(b)".
3. *The density decides (Section 7):* "That correlated pairs cannot be cheaper than `n E_C(rho)` was shown in December 2026 by five groups at about the same time: L. Schmitt (arXiv:2612.24962), G. Mazzola, R. Renner and D. Sutter (2612.25104), N. Wyderka et al. (2612.27106), M. Parentin and R. Ganardi (2612.27193), L. Lami et al. (2612.29274). The statement with
   one pure state follows from theirs and the construction above."
4. *Two urns:* "The nearest condensate and its second-order condition are Lemma 3.3 of F. G. Jeronimo, P. Wu and J. Xu (arXiv:2608.02590); the inequality follows from it by counting equal pairs. For commuting squares and real one-particle terms it is the classical mean-field bound (M. Lewin, arXiv:1510.04407, Eq. (3.3)). We did not find the general inequality in print."
5. *Fisher bound for bosons:* replace the constant `1-2/N` by `(1-1/N)^2`, for every permutation-invariant state, and credit G. Tóth and J. Pitrik, arXiv:2605.03022, Theorem 2 and its proof.
6. *Covariance matrices of preparations:* "known: L. Fialkow and J. Nie, arXiv:0908.3230, Theorem 4.7(a), on spheres of every dimension; for the roof of a qubit G. Tóth and J. Pitrik, arXiv:2605.03022, Theorem S1."
7. *Lipschitz bound:* cite M. S. Tan and E. Y.-Z. Tan, arXiv:2610.25299, Corollary 2, for the method and the leading term; D. Reeb and M. M. Wolf, arXiv:1304.0036, Theorem 8, for `pi_m`; M. E. Shirokov, arXiv:2201.11477, after Proposition 28 (range `delta <= 1 - 1/d`), in place of "by our reading of the proof".
8. *Coins, loss `log2(N+1)`:* "a corollary of two known facts" with G. Vidal, W. Dür and J. I. Cirac, quant-ph/0112131, Eqs. (16), (19), and C. H. Bennett et al., quant-ph/9511030, Eq. (8).
9. *Slope and flow:* the wording is in `wave-08.md`, item 5.

## What only a library copy can settle

1. **M. C. Crabb, J. Jaworowski, "Theorems of Kakutani and Dyson revisited", J. Fixed Point Theory Appl. 5 (2009) 227-236, doi 10.1007/s11784-008-0099-9.** The theorem on complex frames and the complex version of Dyson's theorem. How many real functions, how many orthogonal vectors, only prime dimensions or all, functions of vectors or of lines.
   It may settle `r` states for two costs and composite `r`.
2. The same authors, "Aspects of the Borsuk-Ulam theorem", J. Fixed Point Theory Appl. 13 (2013) 459-488, doi 10.1007/s11784-013-0130-7: does it restate that theorem.
3. P. A. Fillmore, "On similarity and the diagonal of a matrix", Amer. Math. Monthly 76 (1969) 167-169: is the unitary statement there.
4. E. H. Lieb, "The classical limit of quantum spin systems", Commun. Math. Phys. 31 (1973) 327-340, doi 10.1007/BF01646493: an inequality for a single square without error.
5. F. Trimborn, R. F. Werner, D. Witthaut, J. Phys. A 49 (2016) 135302, doi 10.1088/1751-8113/49/13/135302: one-sided bounds on the ground energy.
6. The journal version of Fannes and Vandenplas (J. Phys. A, 2006): does Theorem 2 stand there.
7. M. Gelbrich, Math. Nachr. 147 (1990) 185-203 (low priority, cited through arXiv:2112.09959); C.-T. Yang, Ann. of Math. 60 (1954) 262-282 (low priority).

## Takeover

Full notes of the readers: `explore/prior-art/wave-08-item-1.md`, `-2.md`, `-4.md`. Brief for readers `scratch/prior-08/BRIEF.md`, their notes `scratch/prior-08/item-<k>.md`, quotation check `python3 -I scratch/prior-08/check.py FILE` (untracked). Evidence `explore/prior-art/wave-08.md`.
The review by GPT-6.2 Sol (48 claims, corrections taken in) is `explore/prior-art/wave-08-review.md`. Nothing is left open in this track except the library list.
