# When is the regularised cost the least cost of a pure state of the same density?

Notes, 22 December 2026, not a node. Nothing here is accepted. Logs are base 2. Marks: `proved here`, `read` (source opened at the place named), `recalled`, `numerical`, `not checked`.

**Missing or unfinished.**
- The first task (refute `E_* = E_C`) was stopped halfway, because the claim is in print. Items 1, 2, 3 and 5 were only thought through (Section 1). No computation and no literature search was made for them.
- Rényi order below 1: the proof of failure needs a state extremely close to a pure one (`eps = 2^-61` for order 1/2). For ordinary states the failure is only `numerical` (up to three pairs, order 0).
- We did not decide whether additivity and asymptotic continuity of the cost are together enough. All our failing costs lack asymptotic continuity.
- Every failure below is for the *exact* state `rho^{⊗n}`. What happens when a vanishing error is allowed was not examined, except for the pair cover cost, where it was only sketched and is not written here.
- Of the printed proofs only Schmitt's Lemma 1.2 and Theorem 1.1 were checked. Not checked: his Sections 2 and 3, the appendices of Wyderka et al., the decorrelation channel of Mazzola et al., the papers of Lami et al. and of Parentin and Ganardi.
- `explore/book/density.md` Section 2, the sketch in `BOOK.md` and `nodes/bk-density.md` were not read. Nobody has reviewed the proofs marked `proved here`.

**Setting.** `c` is a cost of pure states of `n` pairs, additive on products. Its roof at a state is the least average of `c` over preparations. `c_C(rho) = lim roof(rho^{⊗n})/n`. The density of a state of `n` pairs is the average of its
one-pair states. `c_*(rho) = inf c(chi)/n` over all `n` and all pure `chi` of density exactly `rho`. The *statement* is `c_* = c_C`. If `c` is bounded by a constant per pair, `c_* <= c_C` always holds (block construction of `copies.md`, Section 1;
it uses nothing but additivity on products and the bound). So the question is only whether `c_* < c_C` can occur.

## 1. The first task: what was tested

- *Item 1, locking.* `proved here`: the statement holds, even with `E_* = E_C = E_F`, for every state on `span{|xx>}` (Section 2, H2). A flower state is of this kind: `V` consists of the vectors `sum_{j,i} 2^{-1/2} <i|U_j phi> |ij>|ij>`, so locking by a choice of basis cannot give a contradiction.
  The papers on locking and flower states were downloaded and not read; the form of the flower state is `recalled`. Flagged mixtures: no contradiction seen, no calculation.
- *Item 2, Koashi and Winter.* Only the translation: the claim says `S(A^n)_chi >= n (S(A)_rho - C(rho))`, `C` the one-way distillable common randomness between Alice and the purifying system. Codes in which Bob's side is measured in one of several bases are covered by H2. Nothing else was tested.
- *Item 3, capacity.* Only the consequence: a prescribed average input is as good as a prescribed product input, so the capacity is `max_rho [S(N(rho)) - E_C(V rho V†)]`. This is Schmitt, Theorem 2.1 (`read`, proof `not checked`). No contradicting theorem was looked for.
- *Item 5, small cases.* The parity constraint on `span{|00>,|11>}` is covered by H2. Other states of rank two: `E_C = E_F` by Zhen and Wang as quoted in `waves/wave-08-tasks/prior-report.md` (`not checked`). `n` not dividing anything is handled by the padding in `copies.md`. The boundary of the support was not finished.
- No contradiction was found. This is weak evidence, since the attack was not completed.

## 2. For which costs does the statement hold

| Cost of a pure state | Statement | Status |
|---|---|---|
| H1. entropy of entanglement | holds | `read` (Schmitt), proof checked in Section 3 |
| H1'. `c` additive on products, whose roof satisfies the three assumptions of Mazzola, Renner, Sutter | holds | their Theorem 2.2, `read`, proof `not checked` |
| H2. entropy of the outcomes in a fixed product basis (coherence; `E` on `span{\|xx>}`) | holds, no gain from copies | `proved here` |
| H3. minus the entropy of entanglement (assistance) | holds, although copies do help | `proved here` from a theorem that was `read` |
| H4. stabiliser nullity of qubits | holds, although it is not continuous | `proved here` |
| F1. Rényi entropy, order above 1, also the largest Schmidt coefficient | **fails** | `proved here`, `numerical` check |
| F2. Rényi entropy, order in `[0,1)`, also the averaged log of the Schmidt rank | **fails** | `proved here`, lemma checked `numerical`ly |
| F3. exact cost: log of the Schmidt number, regularised | **fails** | `proved here` |
| F4. variance of a sum of one-pair observables | **fails** | `proved here` from printed formulas, `numerical` check |
| F5. number of pairs not covered by fixed two-pair states | **fails** | `proved here` |
| F6. logarithmic negativity (not a roof) | **fails** | `read` (Wyderka et al., Eq. (8)), recomputed |

So among the Rényi entropies the statement holds for all states at order 1 only.

**H1'.** Assumptions (`read`, their Section 2): (1) convex, not increasing under LOCC; (2) subadditive, and `log D` on a maximally entangled state; (3) a continuity bound `4 eps log d + ...` in which only the dimension of the *changed* part of Bob's system enters.
Theorem 2.2: `E^inf(rho_12) >= E^inf(rho_1 ⊗ rho_2)`. With the convexity over permutations it gives `c(chi) >= n c_C(rho)` for pure `chi` of density `rho`. By the uniqueness theorem for entanglement measures (`recalled`), an additive `c` with these properties is the entropy itself.
The theorem also covers the relative entropy of entanglement. That is not a roof: the least cost of a pure state is then still `E_C`, which can be larger than its regularisation. "Superadditive" and "decided by pure states" are different properties.

**H2.** `c(chi) = H(s)`, `s` the string of outcomes. `H(s) = sum_k H(s_k | s_1..s_{k-1}) >= sum_k H(s_k | all others)`. Given the other outcomes, site `k` is in a pure state, and the average of these pure states is the reduced state `rho_k`. So each term is at least `roof(rho_k)`,
and convexity gives `c(chi) >= n roof(rho)`. QED

**H3.** `c = -E`. Smolin, Verstraete, Winter (quant-ph/0505038, Theorem 1, `read`): the regularised entanglement of assistance is `min(S(rho_A), S(rho_B))`. For pure `chi` of density `rho`, `E(chi) = S(A^n) <= sum_k S(A_k) <= n S(rho_A)`, and the same for Bob. So `c_* >= c_C`. QED

**H4.** `nu(chi) = n - log|Stab chi|` (Beverland, Campbell, Howard, Kliuchnikov, 1904.01124, Definition 2.2, `read`). One pair is here one qubit. Call a qubit *bad* if its reduced state is outside the octahedron spanned by the six stabiliser states. Then at least two of its Pauli means are nonzero.
A Pauli operator with nonzero mean commutes with `Stab chi`. Modulo `Stab chi` and phases these operators form the Pauli group of `nu` qubits. Each bad qubit gives an anticommuting pair there, and pairs of different qubits commute. Hence there are at most `nu(chi)` bad qubits.
So `rho` is a mixture with weight at most `nu(chi)/n` outside the octahedron, and the least such weight is the one-qubit roof. QED `numerical`: 400 random Clifford+T states of 2 to 4 qubits, no violation, equality with `nu > 0` in 92.

### F1. Order above 1

On `span{|00>,|11>}` write states as qubit states. Let `0 < x < 1`, `rho = (1 + xX)/2`, `t = sqrt(1-x^2)`. `E_a` is the Rényi entropy of the Schmidt coefficients. **Then `c_*(rho) = 0`, but `c_C(rho) >= -log((1+t)/2) > 0`, for every order `a` in `(1, inf]`.** At `a = inf` this is an equality for every `n`.

*Below.* `E_a >= E_inf = -log max_s |<s|w>|^2`, `s` a string. Let `y = 1 - uX` with `u = (1-t)/x`. By Cauchy and Schwarz `|<s|w>|^2 <= <w|y^{⊗n}|w> <s|(y^{-1})^{⊗n}|s>`, and `<s|(y^{-1})^{⊗n}|s> = (1-u^2)^{-n}`.
For any preparation `{p_j, w_j}` of `rho^{⊗n}` the average gives `sum_j p_j max_s |<s|w_j>|^2 <= ((1-ux)/(1-u^2))^n = ((1+t)/2)^n`. The logarithm is concave, so the average of `E_inf` is at least `-n log((1+t)/2)`. The two ends of the horizontal chord give equality.
*Above.* Let `a0 = (1-x)/(1+x)` and `chi = N^{-1/2} (sqrt(a0) |0..0> + sqrt(1-a0) |+..+>)` on `n` pairs, with `floor(a0 n)` further pairs in `|1>`. The sum of the one-pair states is a multiple of `rho` up to a bounded error, which a bounded number of further pairs in pure states repairs exactly (`copies.md`).
The largest Schmidt probability of `chi` is at least `a0/N`, so `E_a(chi) <= (a/(a-1)) log(N/a0)`. This stays bounded while the number of pairs grows. QED

*Second route*, `numerical`: by Streltsov, Kampermann, Bruß (1006.3077, Theorem 1, `read`) the best value of `sum_j p_j max_s|<s|w_j>|^2` is the largest fidelity with a diagonal state. As a semidefinite program for `n = 1, 2, 3`, `x = .3, .6, .9`, it agrees with `((1+t)/2)^n` within `1e-7`.
Ascent over preparations up to `n = 6` never exceeded the bound. The crossing needs many pairs: with `x = .9`, `n = 16` (16 pairs, none in `|1>`) `E_inf(chi) = 4.20` against at least 7.65 for copies, but `E_2(chi) = 8.40` is not yet below.

### F2. Order below 1

Same span. `psi = sqrt(p)|0> + sqrt(q)|1>`, `p > q`, `psi'` orthogonal to it, `rho = (1-eps) psi psi† + eps psi' psi'†`. **For every `a` in `[0,1)` and all small enough `eps > 0`: `c_*(rho) <= h(q) < c_C(rho)`**, `h` the binary entropy.

*Above.* `psi` and `psi'` both have entanglement `h(q)`, so `E_F(rho) <= h(q)`. Take products of optimal states for `E_F` and cut them to the strings of typical weight. The Schmidt rank becomes `2^{m(h+o(1))}`, the density changes by an exponentially small amount, and a bounded number of pairs repairs it.
So `c_*(rho) <= E_F(rho)`, for `a = 0` too.

*Below, for `0 < a < 1`.* Let `Z = p^a + q^a`, so `E_a(psi) = log Z/(1-a)`. Fix `kappa < 1/2`, `d = kappa n`, `N_d = sum_{k<=d} C(n,k) <= 2^{n h(kappa)}`, `B^2 = (p/q)^a`.
1. *Lemma.* If `u` is a combination of products with at most `d` factors `psi'` and the others `psi`, then `sum_s |u_s|^{2a} >= Z^n |u|^{2a} / (N_d B^{2d})`.
   Let `g = u/psi^{⊗n}`, a function on strings, a sum of functions of at most `d` sites. Let `m` be the product measure with one-site weights `p^a/Z, q^a/Z`, and `f` the function of one site of mean 0 and variance 1 for it; `|f| <= B`. Expand `g` in products of at most `d` factors `f`.
   Cauchy and Schwarz give `max|g|^2 <= N_d B^{2d} m(g^2)`. Also `max|g| >= |u|`, because `|u|^2` is an average of `g^2`. So `sum_s |u_s|^{2a} = Z^n m(|g|^{2a}) >= Z^n m(g^2)/max|g|^{2-2a} >= Z^n max|g|^{2a}/(N_d B^{2d})`.
2. In a preparation of `rho^{⊗n}` the average weight of `w_j` on more than `d` factors `psi'` is `Pr[Bin(n,eps) > d] <= 2^{-n D}`, `D = D(kappa||eps)` the relative entropy. So, except for total probability `1/n`, `w_j = u + r` with `|r|^2 <= n 2^{-nD}`.
3. `sum_s |r_s|^{2a} <= 2^{n(1-a)} |r|^{2a}`. If `a D > (1-a) - log Z + h(kappa) + kappa a log(p/q)`, this is exponentially smaller than the bound of the lemma (use `|x+y|^{2a} >= |x|^{2a} - |y|^{2a}` for `2a <= 1`, the triangle inequality of the `2a`-norm otherwise). Hence

   **(L)** `c_C(rho) >= E_a(psi) - [h(kappa) + kappa a log(p/q)]/(1-a)`.
4. `E_a(psi) > h(q)` since `p != q`. Choose `kappa` small, then `eps` so small that the condition in 3 holds; `D -> inf` as `eps -> 0`. For `a = 0` use `E_0 >= E_a`. QED

Explicit, `p = .9`, `h(q) = .4690` (computed from the formulas): order 1/2, `kappa = .01`, `eps = 2^-61`, bound .4848. Order 1/4: `2^-97`, .7077. Order 3/4: `kappa = .001`, `2^-178`, .5046. Order .9: `kappa = .0001`, `2^-588`, .4846.
`numerical`: the lemma was tested for `n = 8, 10`, `d = 1, 2, 4`, `a = 1/4, 1/2, 3/4`; it was never violated, and the least ratio of the two sides was 8.7.

*At ordinary `eps`*, `numerical`: the averaged log of the Schmidt rank for `n = 1, 2, 3` copies, as a semidefinite program over all supports, `p = .9`. For `eps = .02` the value per copy is .83103 for all three `n`, while `c_* <= E_F = .4407`. For `eps = .1` it is .50000 for all three, and `E_F = .3328`.
This suggests that this roof is additive here and that the gap is large. It is not a proof for `n -> inf`.

*What it says about H1'.* For `a < 1` the roof is convex, subadditive, equal to `log D` on maximally entangled states and not increasing under LOCC (the last because the Rényi entropy is concave for `a < 1`; `recalled`). So assumption (3), continuity, is the only one that fails, and Theorem 2.2 is false without it.

### F3. The exact cost

The Schmidt number `SN(rho)` is the least, over preparations, of the largest Schmidt rank used. The exact LOCC cost is `lim log SN(rho^{⊗n})/n` (Ganardi, 2605.04879, Section II, `read`). Let `rho* = (Phi + |22><22|)/2`, `Phi` a Bell pair on levels 0, 1 (the state of Wyderka et al.).
- If Alice projects each pair on levels 0, 1, she gets `Phi^{⊗n}` with probability `2^{-n}`. This cannot raise the Schmidt number, so `SN(rho*^{⊗n}) = 2^n` and the exact cost is **1**.
- `Phi ⊗ |22>` is a pure state of two pairs, has density `rho*` and Schmidt rank 2. So `c_* <= 1/2`. **Fails**, `proved here`. A proof of the theorem that would also work for exact Schmidt ranks is wrong.
- Here the worst member of a preparation is charged. If the average is charged instead, `rho*` costs 1/2 and is no counterexample; F2 with `a = 0` is.

*Ganardi, Propositions 1, 2, 4* (`read`). For PPT operations his `rho = Phi_d/2 + 1/(2d^2)` and `mu = (Phi_d ⊗ 1/d^2 + 1/d^2 ⊗ Phi_d)/2` have equal logarithmic negativity; recomputed for `d = 2, 3`: .3219 and .7370, equal to rounding. That the binegativity is positive was `not checked`.
**The proof of Proposition 4 (LOCC) has a gap.** It infers that the cost is not midpoint-convex because it is bounded and not continuous on pure states. The theorem of Jensen gives continuity only inside an interval, and pure states are extreme points.
The inference is false in general: the averaged roof of the log of the Schmidt rank is convex, bounded and not continuous at pure states. The conclusion of Proposition 4 is still true: `rho*` proves it with his Proposition 1, since `mu = (Phi ⊗ |22><22| + |22><22| ⊗ Phi)/2` has Schmidt number 2.

### F4. Variance

One pair is a qubit, `c(chi)` the variance of `X_1 + ... + X_n`, `rho = (1 + zZ)/2`, `0 < z < 1`. The roof is a quarter of the quantum Fisher information (Yu, 1302.5311, Eq. (4), `read`), which is additive (`recalled`; `numerical` up to four copies). So `c_C = z^2`.
But `c_* = 0`: in the space of spin `n/2` take real symmetric amplitudes on the `X` eigenvalues `|m| <= M` of the total spin. The variance is at most `4M^2`, for every `n`; the density is `(1 + z'Z)/2`; with equal amplitudes `z' -> 2M/(2M+1)`; with `m = 0` alone (`n` even) `z' = 0`.
By continuity every `z < 2M/(2M+1)` is reached exactly for large `n`. These are spin-squeezed states. `numerical`: `n = 1000`, `M = 5`: `z' = .910`, `c/n = .040`, against `z'^2 = .828`.
This cost is not bounded per pair, but on one pair it is at most 1, which is all the block construction needs for the padding. Here the roof is additive and the statement still fails. So additivity of the roof alone does not give it: the proof in `copies.md` needs in addition
that the gradient of the cost at a product is the sum of the one-pair gradients. This is true for the entropy; the variance has a cross term `2 (A - <A>)(B - <B>)`.

### F5. Pair cover

One pair is a qubit. `c(chi) = n - 2 (number of tensor factors of chi equal to Phi = (|00>+|11>)/sqrt 2 on two sites)`. It is additive on products, invariant under permutations and between 0 and `n`. For `rho = 1/2`: `c_* = 0`, by copies of `Phi`.
In `1/2^n` the operator `(X_1 + ... + X_n)^2/4` has mean `n/4`. In a state with `m` factors `Phi` its mean is at least `m`. So a preparation of `1/2^n` has on average at most `n/4` such factors, and `c_C >= 1/2`. **Fails.** So additivity, symmetry and boundedness are not enough.

### Which property matters

- Not needed: additivity of the roof (H3). Continuity is not necessary in every case (H4).
- Not enough: additivity, symmetry, boundedness (F5). Those together with convexity and LOCC monotonicity (F2). A smooth cost with an additive roof (F4).
- Enough: the three assumptions of Mazzola, Renner, Sutter, if their proof is right. In Schmitt's proof the property used is: if each of the `n` pairs is replaced with probability `t^2`, the cost rises by `o(t) n`. For the entropy the rise is `O(t^2 log(1/t)) n`.
- *Classical analogue.* If the pure states are strings and the cost is additive and symmetric, it is a sum over the letters, and there is nothing to prove.

## 3. The proof of Schmitt, arXiv:2612.24962v1, Lemma 1.2 and Theorem 1.1

**Result: every step is correct. We found no gap that matters.** Read line by line; the steps were derived again by hand (`proved here` where a reason is given).

| Step | Verdict | Reason |
|---|---|---|
| Theorem from the lemma, (4), (5) | correct | after the swap each group is `rho_1 ⊗ rho_2` from *different* copies, hence a product; `E_C(tau ⊗ tau) = 2 E_C(tau)` for every `tau`, so (i) holds automatically |
| (ii) implies (i) | correct | subadditivity |
| (6), `sigma_t` a state | correct | `supp omega` lies in the product of the supports; it also follows from (11), (12) |
| (7) | correct | `rho_1⊗rho_2 = (sigma_t + t omega)/(1+t)` and convexity. Convexity of `E_C`: expand `(l rho + (1-l) sigma)^{⊗n}`, use convexity and subadditivity of `E_F` and the law of large numbers |
| (8), (9) | correct | write `Delta = omega - rho_1⊗rho_2`. `tr_R \|v><phi\| = Delta`. Tracing out `A_2 B_2 R_2` leaves `(tr_2 Delta) rho_1^{-1} phi_1 = 0`, since `omega` has the marginal `rho_1`. The trace gives `<phi\|v> = 0` |
| (10) | correct | the cross term has the factor `t/2`, twice |
| `c` exists | correct | `dim R_i = rank rho_i`, so `v` lies in the support of `W`; `c = <v\|W^{-1}\|v>` works. It does not depend on `t` or `n`, which is essential |
| (11), positivity | correct | `(phi - t v)(phi - t v)† >= 0` gives cross term `<= phi/2 + t^2 \|v><v\|/2 <= phi/2 + c t^2 W/2`. What remains is `(1/2 - c t^2) phi + c t^2 W/2 >= 0` if `c t^2 <= 1/2` |
| (12) | correct | `W` has the marginals `rho_1⊗rho_2` and `rho_i ⊗ tr phi_i`. The first-order term vanishes in the second line by (9). This is the point of the proof |
| (14), (15) | correct | rank-one measurements on the purifying system give exactly the pure-state preparations |
| (16) | correct | `C` with `R_1^n R_2^n` purifies `sigma_t^{⊗n}`, and a product of rank-one measurements has rank one |
| (17), (19) | correct | dropping a classical condition does not lower the entropy |
| (18) | correct | subadditivity for each value of the outcomes |
| (20) | correct | the replacement acts on `A_i B_i` only and preserves the trace, so it commutes with the measurement on `R_i^n` and leaves `p_{i,x}` unchanged; the marginal of `n` copies is a product, so positions are replaced independently |
| (21) to (23) | correct | product state; `H(J^c) <= H(all) + H(J)`, which is Araki and Lieb; `H <= \|J\| log dim A_i`, twice |
| (24), (25) | correct | entropy of a mixture is at most the average plus the entropy of the label; the mean of `\|J\|` is `n c t^2` |
| (26) to (29) | correct | `n` binary entropies of `c t^2`, which is `O(t^2 log 1/t)` |
| last step | correct | the order of limits is right: first `n -> inf` at fixed `t`, then divide by `t` and let `t -> 0`. The second order in (12) beats the first order in (7) |

**What a write-up should add.** (a) Eq. (3) for many pairs: in step `k` read the state as a coupling of the `k` pairs already separated and the rest; then the product of the separated pairs is kept. (b) For a prescribed *average*, first permute at random; this does not raise `E_C`, by convexity.
(c) For a pure `chi`, `E_C(chi) = E(chi)`. With (a) and (b): `E(chi) >= n E_C(rho)` for every pure `chi` of density `rho`.
**Inputs from outside:** `E_C = lim E_F(rho^{⊗n})/n` (Hayden, Horodecki, Terhal), only needed if `E_C` is defined by protocols. With `E_C` *defined* as this limit the proof is self-contained and uses only finite-dimensional entropy inequalities.

**Checked how.** `numerical`, `scratch/bk-density-attack/schmitt_check.py`: 24 random couplings of two pairs of qubits, 12 of them with a marginal of rank two, three values of `t` each. Eqs. (9), (10), (12) hold within `3e-13`; the least eigenvalue of (11) is above `-4e-16`.
The chain (16) to (28) holds at every step for `n = 1` with random rank-one measurements. (24), (25) hold for `n = 2` in 300 random cases. This tests the algebra, not the limits.

## Files

`scratch/bk-density-attack/`: `costs_check.py` (F1, F2, F6), `other_costs.py` (F4, F5, H4), `params.py` (constants of F2), `schmitt_check.py` (Section 3), each with its output `*.out`. Untracked. The row "explicit parameters" in `costs.out` for orders 3/4 and .9 used too large a `kappa` and shows no gap; `params.out` has the right values.
