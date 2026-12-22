<!-- Reader's note of track prior, wave 8, kept as evidence. The verdicts that count are in wave-08.md; where the two differ, wave-08.md holds. -->

# Items 2 and 3: the density and the entanglement cost

Reader: Claude Opus 5.6, 22 December 2026. Directories are under `refs/`; line numbers are those of the local `paper.txt`. Formulas are rewritten by hand where the extraction garbles them.
`E_*(rho)` is the infimum of `E(chi)/n` over pure states `chi` of `n` pairs with density `rho`. "Density" is the average of the one-pair reduced states.

## Summary

| Statement | Verdict | Where |
|---|---|---|
| 2(b) `E_C(omega) >= n E_C(rho)` for every `omega` of density `rho` | **known** (five preprints, 15 to 17 December 2026) | Mazzola, Renner, Sutter arXiv:2612.25104, Cor. 3.5; Wyderka et al. arXiv:2612.27106, Cor. 4 |
| 2(a) `E_* = E_C` | **known in substance** | the same; the printed formula uses mixed states with fixed marginals, not one pure state |
| 2(b') `E_C(omega_12) >= E_C(rho_1⊗rho_2)` | **known** | Schmitt arXiv:2612.24962, Thm 1.1; Lami et al. arXiv:2612.29274, Thm 1; also the other three |
| usual strong superadditivity of `E_C` | equivalent to additivity on products (printed); **reported false** (an AI-generated, unrefereed preprint) | Parentin, Ganardi, Cor. S3.17; Wang, Hexagon 2612.01377 |
| 2(c) correlated codewords with mean input `rho` do not beat `chi^∞(rho)` | **known** | Lami et al., Cor. 10 with Eqs. (71)-(76); Schmitt, Thm 2.1 |
| 2(d) methods | hiding, marginal bound and decorrelation are printed; the normal-approximation and highest-weight routes were **not found** for entanglement | below |
| 3(e) `E_C < E_F` iff one pure state of density `rho` is cheaper | **corollary of** 2(b), one line for the hard half; the sentence itself **not found**; before December 2026 only relatives | Pomeransky, Sec. IV; Shirokov, Thm 2; Polloreno arXiv:2611.33129, Lemma 12 |

Nothing in print contradicts (a). The analogue for the **exact** (zero-error) cost is false in print (Ganardi arXiv:2605.04879), so a proof must use the vanishing error.

## Item 2 (a), (b): the density alone fixes the entanglement cost

**Verdict: known.** Our sketch is not contradicted. It is a theorem in five preprints, of 15 to 17 December 2026, with three distinct proofs (Wyderka, Parentin and Lami share one idea).
None is refereed. All five declare help from a language model. They cite each other as concurrent.
What I checked by hand: Theorem 1 of Wyderka et al. with its Lemmas 2 and 3, and Theorem 1 of Lami et al. with its lemmas. I found no gap. Not checked there: a formula Wyderka et al. take from Buscemi and Datta (their Lemma 1), and their Theorem 8.

### The five sources

1. **Wyderka, Brinster, Kampermann, Bruss, Kondra, "Correlations do not decrease entanglement cost"**, arXiv:2612.27106v1, 16 Dec 2026, `wyderka-2026-correlations-do-not-decrease-cost-2612.27106`.
   Read: everything; which proofs I checked is said above.
   - Theorem 1 (l. 104-114): if every one-pair marginal of `tau_m` is `rho`, then `E_C(tau_m) >= m E_C(rho)`, Eq. (7).
   - Corollary 4 (l. 234): for any `tau_m` with marginals `rho_i`, `E_C(tau_m) >= m E_C(rhobar)`, `rhobar` the average, Eq. (22). **This is our (b), word for word.** Part 2, Eq. (23):
     `E_C(tau_m) >= E_C(rho_1⊗...⊗rho_m)`, "i.e., any form of correlation can only increase the" cost (l. 248).
   - Corollary 5: the "marginal entanglement cost" equals `E_C`. Corollary 6: so does the cost with a correlated catalyst. Theorem 8: exponential strong converse.
2. **Mazzola, Renner, Sutter, "Replica entanglement equals entanglement cost"**, arXiv:2612.25104v1, 15 Dec 2026, `mazzola-2026-replica-entanglement-2612.25104`.
   Read: statements, Section 2 up to the proof of stability, all of Section 3. Not checked: Section 2.3.
   - Theorem 3.1 (l. 1499), Eq. (121): `E_C(rho)` is the limit, and the infimum, of `(1/n) min H(A^n)` over states of `n` pairs whose one-pair marginals are all `rho`.
     **This is the formula closest to `E_* = E_C`.** They call it a novel characterisation of the cost.
   - Corollary 3.5 (l. 1759), Eq. (144): `E_C(sigma) >= n E_C(rhobar)`, `rhobar` the average marginal. Again our (b).
   - Theorem 2.2 (l. 331): `E^∞(rho_12) >= E^∞(rho_1⊗rho_2)` for the regularisation of any `E` that is convex, monotone under local operations and classical communication, subadditive, and
     has a local continuity bound. Examples (l. 321): formation, classical squashed entanglement, relative entropy of entanglement.
   - Method, the relative of `density.md`, Section 2: a channel that turns any state with marginal `sigma^{⊗n}` into `sigma^{⊗n}⊗zeta_R` and raises the entanglement by `O(sqrt n log^2 n)`. It appends
     about `sqrt(n) log n` pairs in eigenvectors of `sigma` with random counts, permutes, and lets collective one-body couplings run against a small thermal bath. They too assume "full rank and simple spectrum" first.
     This is our step 4 (extra pairs in eigenvectors) and our "second route" (one-body fluctuations are cheap), with a bath in place of polynomials in the raising operators.
3. **Schmitt, "A marginal bound on entanglement cost and classical capacity"**, arXiv:2612.24962v1, 15 Dec 2026, `schmitt-2026-marginal-bound-cost-capacity-2612.24962`. Read: everything.
   - Theorem 1.1 (l. 38): "Every coupling ω of the states ρ1 and ρ2 satisfies" `E_C(omega) >= E_C(rho_1⊗rho_2)`.
   - Proof: Pomeransky's theorem carried over to `E_C` (Lemma 1.2, l. 74: `E_C` additive at `rho_1⊗rho_2` iff every coupling costs at least the sum), by convexity and a second-order perturbation; then
     two copies of the coupling, regrouped, have two *equal* marginals `rho_1⊗rho_2`, where `E_C` is additive. This is the shortest road and the natural one for our text: it is `BOOK.md`, Section 7, first half, applied to `E_C`.
   - The averaged form is said in words (l. 55-56): "often we can randomly permute the systems for free. In this case, every marginal is the average of the original marginals."
4. **Parentin, Ganardi, "All about entanglement cost"**, arXiv:2612.27193v1, 16 Dec 2026, `parentin-2026-all-about-entanglement-cost-2612.27193`. Read: the Letter, Sections S3.4 to S3.6 of the supplement.
   - Theorem 2 (l. 245) and Eq. (31): the same for LOCC and for operations that preserve positive partial transpose.
   - Corollary S3.17 (l. 2685): "In particular, EC,O is strongly superadditive if and only if it is additive on arbitrary tensor products."

5. **Lami, Li, Regula, Wang, Zhu, "The cost of independence in quantum state preparation and channel simulation"**, arXiv:2612.29274v1, 17 Dec 2026, `lami-2026-cost-of-independence-2612.29274`.
   Read: Sections I, II with proofs, Section V up to Corollary 10 with proof. Statements only: Theorems 4, 6, 11.
   - Theorem 1 (l. 205): `E_C(rho_{A1B1A2B2}) >= E_C(rho_{A1B1}⊗rho_{A2B2})`. Eq. (18) (l. 525): the same for `k` pairs.
   - Corollary 8 (l. 1112): "Consequently, the broadcast and ordinary regularizations agree," that is `lim B_n(sigma)/n = E_C(sigma)`, `B_n` the least `E_F` of a state of `n` pairs with all marginals `sigma`. This is (a) with mixed states.
   - Theorem 4 (l. 568): the same for the cost of simulating channels. Theorem 6: with correlations the strong converse exponent can drop, by a factor at most the number of pairs.
   - Section I (l. 87-88) lists what was believed: "measures turn out to be strongly superadditive, such as the distillable entanglement", then squashed entanglement, and says for the cost that it "has been recently claimed to fail".
   - A companion note, not opened, claims decoupling by local operations and classical communication with `o(n)` Bell pairs.

### Why the printed results give ours
- *(b)*: Corollary 4 (Wyderka) and Corollary 3.5 (Mazzola) are the statement.
- *`E_* >= E_C`*: for a pure `chi` of density `rho`, `E(chi) = E_C(chi) >= n E_C(rho)`.
- *`E_* <= E_C`*: our block construction (`copies.md`, Section 1). In print the easy direction uses a mixture: Mazzola et al. take `sum p_i psi_i^{⊗n}` and get `H(A^n) <= n E_F + H(p)`.
- *Universal property* (`density.md`, Section 1): with (b), `E_C` is extensive; that it is the greatest such function below `E` is then one line. I did not find that sentence in print.

### The exact difference
- They fix every marginal, or the average marginal, and allow mixed states. We fix the average marginal and ask for one **pure** state. A pure state with *every* marginal equal to a mixed `rho` is a different and stronger demand.
  Mazzola et al., Lemma A.3, show that optimal states have joint entropy `o(n)`, that is "nearly pure". The word "pure" with an exactly prescribed average was not found in any of the five.
- Constants: Wyderka et al. have an explicit finite-size step (Lemmas 2 and 3), which we do not have.
- Their proofs are shorter than ours. Wyderka: put `k = alpha N` copies of `tau_m` among `N - mk` copies of `rho`, permute; the distance to `rho^{⊗N}` is at most linear in `alpha`, because all one-pair marginals agree (Lemma 3);
  the price of removing an error `P` is quadratic, `N P^2 log d` (Lemma 2); divide by `alpha` and let `alpha -> 0`. **Section 2 of `density.md` can be replaced by this page.**

### Same question in older words, and what limits it
- The states with all marginals `rho` were called "broadcast copies", and the infimum per copy the "broadcast regularization": Piani, Christandl, Mora, Horodecki, arXiv:0901.1280 (`piani-2009-broadcast-copies-0901.1280`), done there for the mutual
  information. Their Theorem 3 with [24] of the same paper defines it for any function. No statement on formation or on the cost. For convex functions the infimum over states of density `rho` is the same as over broadcast copies (mix the cyclic shifts).
- The question for the cost was open in print until this month: Mazzola, Renner, arXiv:2610.02025 (`mazzola-2026-operational-rates-2610.02025`, l. 570-576): "that case, Question 4 reads:" is `E_C~ = E_C` for all states?
  Ganardi, Kondra, Streltsov, arXiv:2305.03488, Prop. 3 and 4, prove that marginal and catalytic rates agree (any target, distillable source) and that marginal and ordinary rates agree for *pure* targets only.
- **The exact cost behaves the other way.** Ganardi, "Catalytic advantage in asymptotic entanglement manipulation", arXiv:2605.04879 (`ganardi-2026-catalytic-advantage-asymptotic-2605.04879`), Prop. 1, 2 and Cor. 3: with zero error the cost with two
  correlated copies can be strictly below that of two independent copies, because the exact cost is not convex. Example under PPT operations: half `Phi_d`, half maximally mixed. So any argument for (a) that would also work for exact Schmidt ranks is wrong.
  (For LOCC their Prop. 4 argues from the jump of the Schmidt rank on pure states. A convex function may jump at extreme points, so that argument looks incomplete to me; I did not check the claim itself.)
- Logarithmic negativity also fails: Wyderka, Eq. (8), `E_N(tau_2) = 1 < 2 log(3/2)`.
- **Usual strong superadditivity of `E_C`** (sum of the separate costs on the right) is equivalent to additivity on products (Parentin, Ganardi, Cor. S3.17; Schmitt, Lemma 1.2 at fixed marginals). Additivity is reported false:
  J. Wang, "Entanglement cost is extensively nonadditive", Hexagon preprint 2612.01377v1, 12 Dec 2026, Theorem 1 (`wang-2026-cost-nonadditive-hexagon-2612.01377`). Its page says "Primarily AI-generated text" and "The basic argument has been
  checked by me. The details are left for lean." Read: the statement only. Schmitt, Section 2.1, derives the same from a second Hexagon preprint (2612.00345). Treat as reported, not as known.
  So the two items left `open` in `density.md`, Section 1 (additivity of `E_*` on `rho⊗sigma`, superadditivity with the individual reduced states) are reported to be **false**.

### The same property for other quantities
"Averaged" means: `G(omega) >= n G(rho)` for `omega` of density `rho`, or `G(omega_12) >= G(rho_1⊗rho_2)`. "Separate" means: `G(omega_12) >= G(rho_1) + G(rho_2)`, the usual strong superadditivity.

| Quantity | Averaged | Separate | Source |
|---|---|---|---|
| distillable entanglement | yes | yes | Ganardi, Kondra, Streltsov arXiv:2305.03488, Prop. 9 (l. 912), read |
| squashed entanglement | yes | yes | Lami et al. 2612.29274, l. 87-88 `[second-hand there, from Christandl and Winter]` |
| conditional entanglement of mutual information | yes | yes | Yang, Horodecki, Wang arXiv:0804.3683: "in that the conditional entanglement is naturally super-" additive (l. 153, a remark); proof in Lami, Regula, Streltsov arXiv:2305.03489, l. 765-775, read |
| relative entropy of entanglement, one copy | not looked for | no, because it is not additive | Matsumoto, Shimono, Winter quant-ph/0206148, l. 358-360, a remark |
| its regularisation | **yes** | not found | Mazzola, Sutter, Renner arXiv:2605.16500 (May 2026), Prop. 5.1 (l. 1437), Cor. 5.2 (l. 1645), Eq. (208); proof by the exponential de Finetti theorem. Read: statements and the last steps |
| regularisation of any convex, monotone, subadditive `E` with a local continuity bound | **yes** | not claimed | Mazzola, Renner, Sutter 2612.25104, Thm 2.2 (l. 331) |
| logarithmic negativity | no | no | Wyderka et al., Eq. (8) |
| exact cost under PPT operations | no | no | Ganardi arXiv:2605.04879 |

- So the averaged form for one regularised quantity was printed in May 2026, seven months before the cost.
- Brandao, Horodecki, Plenio, quant-ph/0702136 (`brandao-2007-flags-quant-ph-0702136`): for regularisations of convex, subadditive, asymptotically continuous monotones, full additivity is equivalent to full monotonicity. For the cost and the regularised
  relative entropy it was then not "known whether they are also fully additive" (l. 63, two-column text). Nothing there on superadditivity, averaged or separate.
- Berta, Lami, Tomamichel arXiv:2408.15226: Proposition 8 improves Winter's continuity bound for `E_C`. Nothing on superadditivity of the cost.

## Item 2 (c): the capacity with a prescribed average input

**Verdict: known.** Codewords of `n` letters, entangled or not, whose average one-letter input is `rho` never beat `chi^∞(rho) = lim chi(rho^{⊗n})/n`, at any `n`, and they reach it in the limit.
Same preprints as above. `omega_rho = V rho V^*` is the state of output and environment, `V` the Stinespring isometry.

- **Lami et al., Corollary 10** (l. 1415; read with proof, checked). Eq. (71): `chi^∞(rho) = S(N(rho)) - E_C(omega_rho)`. Eqs. (75), (76), for every average input `rho_{A^n}` with mean marginal `rho`:
  `(1/n) chi(rho_{A^n}) <= chi^∞(rho) - (1/n) D(beta || N(rho)^{⊗n})`, `beta` the average output of the block. They ask our question in our words: "Can a correlated average improve the asymptotic rate?" (l. 1411).
- **Schmitt, Theorem 2.1** (l. 266; read with proof): `C(N) = max_rho [ H(N(rho)) - E_C(V rho V^*) ]`. The fixed-average statement is inside the proof, Eqs. (36)-(40); it is not stated on its own.
- *Why this gives ours.* A code with `M` words and error `eps` has `(1-eps) log M <= chi(rho_{A^n}) + 1` by Holevo's bound and Fano's inequality, and Eq. (75) bounds the right side by the mean marginal. The other direction is the coding theorem for blocks of `rho^{⊗m}`.
  This last step is mine. The preprints state it for the maximum over `rho`, not as a capacity with the mean prescribed.
- *What is needed is only 2(b).* Output entropy is subadditive and concave, and `E_F(V rho_{A^n} V^*) >= n E_C(omega_rho)`.

**Older relatives.**
- The identity (71) is older: Huang, arXiv:1305.5941, Eq. (22) (`huang-2014-discord-complexity-1305.5941`, l. 316), and he names it "regularized constrained Holevo capacity". Read: the statement.
- **The one-block form of the question is Shirokov's "assumption A"**, quant-ph/0402178 (`shirokov-2004-optimal-sets-tensor-quant-ph-0402178`), Eq. (12) (l. 753-760): `chi(omega^H⊗omega^K) >= chi(omega)` for all `omega`.
  He calls it weaker than additivity: "average. This assumption implies neither additivity of the minimal output" entropy nor of the capacity (l. 46-47). The December preprints prove its regularised form for all channels. For one block I found neither a proof nor a counterexample.
- Shirokov, quant-ph/0308168, Corollary 7, and Holevo, Shirokov, quant-ph/0306196, Theorem 1: capacities with arbitrary constraint sets for the average input, `{rho}⊗{sigma}` included. One use of each of two channels, additivity as hypothesis or as equivalent. No regularised statement.
- Matsumoto, Shimono, Winter, quant-ph/0206148, Eqs. (11), (12) and Theorem 4 (l. 349): under strong superadditivity of `E_F` entangled words do not help under a linear cost constraint either.
- Holevo, quant-ph/9705054, Propositions 2 and 3 (l. 131, 252; read): with product letters and an additive constraint the average letter distribution decides. The classical ancestor; no entangled words.
- Entanglement-assisted capacity: here the mean input decides for one letter already. Holevo, quant-ph/0211170 (`holevo-2003-assisted-constrained-quant-ph-0211170`, l. 466-478; read there): "Indeed, by subadditivity of quantum mutual information," and by its concavity,
  `I(rho_n, N^{⊗n}) <= n I(rhobar, N)`.
- Energy constraints: Wilde, Qi, arXiv:1609.01997 (`wilde-2018-energy-constrained-1609.01997`), Theorems 1 to 3: regularised formulas for quantum and private capacities under a mean energy constraint. Read: abstract and statements. Nothing on fixing the whole mean state.
- Constant composition: only codes for classical-quantum channels turned up (listed under searches, not opened). They have no entangled codewords.

## Item 2 (d): methods

**1. Printed proofs of 2(b), in order of length.**
- *Pomeransky for `E_C`, then regroup two copies* (Schmitt, Sec. 1; read). Convexity, a second-order perturbation, and `E_C(rho⊗rho) = 2E_C(rho)`. It is the shortest.
- *Hide a few correlated copies among many product copies* (Wyderka et al.; Parentin, Ganardi; Lami et al., who name the convex split lemma of Anshu et al.). Disturbance linear in the fraction, price quadratic.
- *Decorrelate by a cheap channel* (Mazzola, Renner, Sutter, Lemma 2.3, l. 356). Collective one-body operators, a small thermal bath, extra pairs in random numbers; `O(sqrt n log^2 n)` more entanglement. **Closest to both routes of `density.md`.**
- *De Finetti route.* Works for the regularised relative entropy (2605.16500, Prop. 5.1). For the cost, Mazzola, Sutter, Renner arXiv:2603.15792 state it as Question 5.3 for sources that are almost independent copies, and say (l. 1218 ff.) that neither direction was known.
  Datta, arXiv:2606.06392 (`datta-2026-robustness-almost-iid-2606.06392`), Theorem 27, give the upper bound `<= E_C(rho)` for such sources `[abstract and statement]`. Wyderka et al., Corollary 7 (l. 364): preparing such a source instead of exact copies costs `E_C(rho)` again, for all the usual definitions.
  A bound `sigma_n <= poly(n) tau_n` by a universal state (Christandl, Koenig, Renner, arXiv:0809.3019, Theorem 1 and its lemma; read) was not found applied to the cost. I do not see how it alone would give 2(b), since the marginal of a mixed symmetric state does not fix that state.

**2. Normal approximation of fluctuations.** Kahn, Guta, arXiv:0804.3876 (`kahn-2009-local-asymptotic-normality-0804.3876`): on a typical Young diagram an isometry maps basis vectors
"almost into number vectors |mi of the multimode Fock space" (l. 305), and the block state is "close (in trace norm) to the Gaussian product state" (l. 310), uniformly over typical diagrams. Read: Section 1 only.
This is the estimate that step 5 of `density.md`, Section 2, needs, for `s^{⊗M}`, and the trace-norm step that its second route lacks. It speaks of independent copies `rho^{⊗n}` near a fixed `rho`; for `chi^{⊗N}` one still needs a central limit theorem for blocks.
Yamagata, Fujiwara, Gill, arXiv:1210.3749: downloaded, not read. **No use of either, or of a quantum central limit theorem, for entanglement measures or conversion was found** (searches below).

**3. Few-body operations are cheap.** In the area-law literature: Arad, Kitaev, Landau, Vazirani, arXiv:1301.1162 (`arad-2013-area-law-1301.1162`), Section 4: a Chebyshev polynomial of the Hamiltonian approximates the ground-state projector and raises the
"entanglement rank" by a controlled factor (Lemma 4.2, l. 275). This is the tool of step 3 of `density.md`. There the operators are local on a line, ours are collective. Not found for permutation-invariant states or for the cost.

**4. Average quantities deciding an asymptotic conversion.** Khanian, Bera, Riera, Lewenstein, Winter, arXiv:2011.08020, Theorem 4 (l. 332; statement read): two sequences of product states whose mean entropies and mean charges agree in the limit are related by an almost
commuting unitary with an ancilla of dimension `2^{o(n)}`. Same flavour, other question: no entanglement, products only.

**5. Preparing a state on average.** Natur, Pereg, arXiv:2412.17119 ("empirical coordination"): "We require the empirical average state to converge into the desired state" (l. 99). This is our density. Target states there are separable and the resource is classical communication `[abstract and definitions]`.

## Item 3 (e): one pure state decides

Statement: `E_C(rho) < E_F(rho)` iff for some `n` one pure state of `n` pairs with density `rho` has entanglement below `n E_F(rho)`.

**Verdict: corollary of the December preprints for the hard half. The sentence itself was not found.**
- *A cheap pure state forces `E_C < E_F`.* Let `chi` be pure with density `rho` and `E(chi) < n E_F(rho)`. Mazzola, Renner, Sutter, Cor. 3.5: `n E_C(rho) <= E_C(chi) = E(chi) < n E_F(rho)`. One line.
- *If `E_C < E_F`, there is one.* Take an optimal preparation of `rho^{⊗m}` and use its members in proportion. Elementary, ours. In Mazzola et al. the witness is a mixed state of `n` pairs with all marginals `rho` and `H(A^n) < n E_F(rho)` (Theorem 3.1).
  Their Corollary 3.3 (l. 1674) with Proposition 3.2: some `rho` has such states, and the best ones are not symmetric. That is our remark on symmetric states.
- *What stays ours, before and after December.* The proof in `copies.md` works at fixed `n`: a pure state of `n` pairs of density `rho` below `n E_F(rho)` already shows `E_F(rho^{⊗n}) < n E_F(rho)` **at the same `n`**. The route through `E_C` loses this. Not found in print for `n >= 3`.
  For `n = 2` it follows from Pomeransky: the mixture of `chi` and `chi` with its pairs exchanged has both marginals `rho` and costs at most `E(chi)`.
  For `n >= 3` his theorem cannot simply be iterated: at the second step it needs additivity at `rho_1⊗omega_{2..n}`, which is not given.

**The older sources, one by one.** "Local" means: additivity is assumed only at the states in question.

| Source | What it says | Local? | One state? | Same `rho`? |
|---|---|---|---|---|
| Pomeransky, quant-ph/0305056, Sec. IV, Eqs. (33), (34) | `E_F` additive at `rho_1⊗rho_2` implies `E_F(omega) >= E_F(rho_1) + E_F(rho_2)` for every `omega` with these marginals | yes | any `omega`, so also one pure state | yes, two pairs, fixed marginals |
| Shor, quant-ph/0305035, Sec. 6, Thm 1 (iii), (iv) | additivity for all states iff strong superadditivity for all | statement global; the proof assumes additivity at the two marginals of one pure state | proof: "a quadripartite pure state" (l. 610) | proof: yes |
| Audenaert, Braunstein, quant-ph/0303045, Thm 1 (l. 289), Prop. 2 | strong superadditivity iff the conjugate function is subadditive | global | Prop. 2: a violating state gives a violating pair of operators and back | no: the state changes |
| Matsumoto, Shimono, Winter, quant-ph/0206148, Thm 4, l. 367 | strong superadditivity implies additivity of `E_F` and of the capacity; "it is sufficient to prove superadditivity for a pure state" | global | reduction to pure states, trivial direction | no |
| Holevo, Shirokov, quant-ph/0306196, Thm 1 (l. 262) | for two fixed channels: additivity for all constraint sets iff (10), strong superadditivity of the roof of output entropy at all states | local in the channels, not in the state; proof of (i) => (iv) local in the state | mixed states and ensembles | all states of the two inputs |
| Shirokov, quant-ph/0308168, Thm 2 (l. 725) | at fixed average states `rho`, `sigma`: additivity iff no ensemble with these mean marginals has smaller mean output entropy | **yes, and an equivalence** | **ensembles, not one state** | yes, two inputs, fixed marginals |
| Polloreno, arXiv:2611.33129 (24 Nov 2026), Lemma 12 (l. 588), App. G | for another cost `F` (visible compression): additive at `sigma_1⊗sigma_2` implies the bound for every `tau` with these marginals and pure conditional signals. Used backwards: one witness gives `F(sigma^{⊗2}) < 2F(sigma)` | yes | **yes, one witness** | yes, two copies |

- So the nearest relatives are Pomeransky (hard half, `n = 2`), Shirokov's Theorem 2 (an equivalence at fixed states, but for ensembles) and Polloreno (one witness, same state, other cost). In all of them the marginals are fixed one by one, not only on average, and the number of systems is two.
- In Shirokov's theorem the converse is immediate because the optimal ensemble of `rho⊗sigma` is allowed as witness. Our converse, from an ensemble to one state, is what is added. It costs more pairs.
- Polloreno's Appendix G has the same proof as ours: optimal vectors saturate the plane, `s^2 log s^2` is continuously differentiable, so the plane for the product is the sum of the planes; then the inequality is applied to one vector. Read with proof. It credits Shor, Sec. 6, and Pomeransky, Sec. IV.
- Quotations. Pomeransky l. 261: "If for these two density matrices ρ1 and ρ2 the EoF is additive"; l. 382: "additivity for its reduced density matrices ρ1 and ρ2 only and does not require the additivity for all states."
  Shor l. 609: "We now show that additivity of EF implies strong superadditivity of EF". Polloreno l. 588: "then every state τ classical on".
  Newer papers quote Pomeransky globally, for example Dong et al. arXiv:2611.40180, l. 61-62. His theorem is local.

**Counterexample literature.**
- Hastings, arXiv:0809.3972, Theorem 1: minimum output entropy. Existence of a state with non-additive `E_F` is by Shor's equivalence. Brandao, Horodecki, arXiv:0907.3210, l. 72-100: the same with proofs; they define `E_C` and cite the equivalence, no local statement.
  Aubrun, Szarek, Werner, arXiv:1003.4925, Theorem 1; Fukuda, King, Moser, arXiv:0905.3697: again output entropy. In none did I find a statement at a given `rho` or with one pure state as criterion. Read for this: introductions and statements.
- Fukuda, Wolf, arXiv:0704.1092, Proposition 4 (l. 253) with Eqs. (25), (27): a convex monotone that is additive on `rho⊗rho` for all `rho` is additive. The proof gives one state `(rho_1⊕rho_2)/2` with `E_F(rho⊗rho) < 2E_F(rho)`. This is what makes the theorem not empty.
- Kumar, arXiv:2109.10211, l. 68: in 2021 the author had not "witnessed any" explicit violation of strong superadditivity; three simple sufficient conditions and a numerical test on random pure states of four qubits. No equivalence.
- Hayden, Penington, arXiv:2012.07861, and Amosov, Mancini, arXiv:0803.0452, Amosov, arXiv:0707.1097: use or prove strong superadditivity for classes. No local equivalence (searched by keyword, not read through).

## For the orchestrator: other places in the repo that these papers touch
- `density.md`, Section 1, the two items marked `open` (additivity on `rho⊗sigma`, superadditivity with separate states) are equivalent in print and reported false.
- `formation.md`, Section 3, symmetric states cost `E_F`: printed as Proposition 3.2 of Mazzola, Renner, Sutter (l. 1524), for permutation-invariant mixed states and `H(A^n)`, limit only.
- `copies.md`, Section 3, "Paying a fraction": for dilution from Bell pairs the strong converse, there marked recalled, is now printed (Wyderka, Thm 8; Schmitt, Sec. 3; Parentin, Thm 4). With a catalyst that may stay correlated, Parentin, Ganardi, Thm 5 (l. 319):
  best fidelity `min{1, R/E_C}`. The lower end `x` of our interval has the same form. The settings differ: ours bounds the entropy of pure members and has no catalyst.
- `E_C = E_F` for a qubit with any other system (Adesso, Fang, arXiv:2612.26557) and for states of rank two (Zhen, arXiv:2612.35180) `[abstract only]`. So by 3(e) no pure state of density `rho` is cheaper for these `rho`.
- `refs/` holds some papers twice under different names (arXiv ids 1105.4345, 1210.5048, 2610.37785, quant-ph/9909060). Not mine, not touched.

## Searches made
- *arXiv API:* "entanglement cost" with marginals, superadditivity, correlations and copies, permutation, de Finetti, Schur-Weyl, convex split; "strong superadditivity" with regularized, output entropy; "broadcast regularization"; "local asymptotic normality" with entanglement;
  "quantum central limit theorem" with entanglement; "fluctuation operators" with entanglement; "average state" with capacity and constraint; "entanglement of formation" with additivity and pure state.
  The two searches on normality and on the central limit theorem returned nothing at all, which for the broader form is suspicious; a web search on the same words gave only the statistics papers. Read "not found" there as weak.
- *Web:* catalytic cost and marginal transformations; empirical coordination; strong superadditivity with regularised quantities; per-copy error criteria; broadcast regularisation; constrained classical capacity with average input; constant composition codes with entangled words; normal approximation and
  entanglement conversion; Chebyshev projectors and permutation symmetry.
- *Citing papers (Semantic Scholar):* Pomeransky (44), Shirokov 0308168 (1), Holevo and Shirokov (66), Ganardi et al. 2305.03488 (25), Lami et al. 2305.03489 (13), arXiv:2010.00044 (47). Titles of all were read, the relevant ones opened.
- *Not obtained:* citing papers of 2605.04879 and of 0901.1280 (the server refused, HTTP 429). Not opened: hits on codes for classical-quantum channels, arXiv:2612.12406, 2611.10827, 1401.6039, 1811.10599, 2002.11414, 1509.00715; Goderis, Verbeure, Vets; Petz; Cushen, Hudson (central limit theorems, not needed once no application was found).

## Needs a library copy
None. Everything cited above was open.

## New directories in `refs/`
December 2026 results: `wyderka-2026-correlations-do-not-decrease-cost-2612.27106`, `mazzola-2026-replica-entanglement-2612.25104`, `schmitt-2026-marginal-bound-cost-capacity-2612.24962`, `parentin-2026-all-about-entanglement-cost-2612.27193`,
`lami-2026-cost-of-independence-2612.29274`, `wang-2026-cost-nonadditive-hexagon-2612.01377`, `wang-2026-capacity-superadditive-hexagon-2612.00345`, `zhen-2026-strong-additivity-qubit-input-2612.35180`, `adesso-2026-cost-qubit-qudit-2612.26557`.
Almost independent copies, rates: `mazzola-2026-operational-rates-2610.02025`, `mazzola-2026-almost-iid-2603.15792`, `mazzola-2026-robust-stein-2605.16500`, `girardi-2026-almost-iid-2605.15114`, `datta-2026-robustness-almost-iid-2606.06392`, `datta-2026-state-merging-almost-iid-2611.32065`.
Catalysis and marginals: `ganardi-2023-catalytic-asymptotic-equivalence-2305.03488`, `ganardi-2026-catalytic-advantage-asymptotic-2605.04879`, `lami-2023-catalysis-bound-entanglement-2305.03489`, `ao-2026-correlated-catalytic-marginal-2611.06573`, `streltsov-2026-catalysis-beyond-rate-2610.13602`,
`masajada-2026-catalysis-strong-converse-2611.03148`, `rubboli-2022-correlated-catalytic-2111.13356`, `kondra-2021-catalytic-pure-2102.11136`, `lipkabartosik-2023-catalysis-review-2306.00798`, `datta-2022-catalysis-entanglement-review-2207.05694`.
Average states, other measures: `piani-2009-broadcast-copies-0901.1280`, `piani-2009-relative-entropy-restricted-measurements-0904.2705`, `yang-2008-conditional-entanglement-0804.3683`, `brandao-2008-reversible-theory-0710.5827`, `brandao-2010-stein-lemma-0810.2319`, `berta-2024-continuity-integral-2408.15226`,
`berta-2013-cost-of-channels-1108.5357`, `natur-2024-empirical-coordination-2412.17119`, `natur-2024-coordination-capacity-2404.18297`, `natur-2026-quantum-coordination-2608.09540`, `shimono-2006-analysis-cost-quant-ph-0610178`.
Capacities and additivity: `holevo-1997-constrained-inputs-quant-ph-9705054`, `holevo-2003-shor-extension-quant-ph-0306196`, `holevo-2003-assisted-constrained-quant-ph-0211170`, `shirokov-2003-additivity-constrained-quant-ph-0308168`, `shirokov-2004-optimal-sets-tensor-quant-ph-0402178`,
`shirokov-2006-convex-closure-output-entropy-quant-ph-0608090`, `wilde-2018-energy-constrained-1609.01997`, `wu-2026-entanglement-help-nature-2610.40585`, `polloreno-2026-visible-compression-2611.33129`, `kumar-2021-strong-superadditivity-2109.10211`,
`hayden-2020-black-hole-additivity-2012.07861`, `amosov-2007-depolarizing-superadditivity-0707.1097`, `amosov-2008-decreasing-relative-entropy-0803.0452`.
Methods: `kahn-2009-local-asymptotic-normality-0804.3876`, `yamagata-2013-local-asymptotic-normality-1210.3749`, `christandl-2009-postselection-0809.3019`, `arad-2013-area-law-1301.1162`, `khanian-2020-non-commuting-charges-2011.08020`.
