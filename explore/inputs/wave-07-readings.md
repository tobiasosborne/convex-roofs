# Readings of the literature inputs (wave 7, 2026-12-22)

One reader (Claude Opus 5.6), one reading; nothing here has been checked by a second model. "Read" means the statement,
its hypotheses and its proof were read in the local `paper.txt`, and page images were used where the text extraction
loses a symbol. The sources' proofs were followed, not refereed. Line numbers are those of the working tree of this
date. The searches were `grep -i` for the authors' names in `nodes/*.tex`, `nodes/*.md` and `dictionary.tex`.

| Row | Result | Uses in nodes |
|---|---|---|
| `in-chiribella` | can become `input` | all correct |
| `in-jwx` | can become `input`; the row's description should say what is bounded (an energy, not a state) | all correct |
| `in-matsumoto07` | can become `input`; Theorem 2 and Eqs. (5), (7), (22) are also used and belong in the row | all correct; one difference about how `E_d` is defined |
| `in-devetakwinter` | can become `input` | all correct |
| `in-schmidt` | can become `input` | **no node cites Cor. 5.16 yet**; three other places in the same paper are cited correctly |
| `in-prior` | every fact true; one phrase ("flat leaves") is not the paper's | – |

No theorem or equation number used in a node was found wrong. **Two rows of `refs/README.md` are wrong** (Chiribella and
Matsumoto 2007, see the last section); no node repeats either error.

Fetched from arXiv today, into the folder names the index gives: `jeronimo-2026-argmax-definetti-2608.02590`,
`matsumoto-2007-symmetric-entanglement-0708.3129`, `devetak-2003-distillation-quant-ph-0306078`,
`christandl-2014-marginal-distributions-1204.0741`. Chiribella was already here.

## 1. `in-chiribella`

**Source.** G. Chiribella, arXiv:1010.1875v4, §1.4, Theorem 3, Eq. (13), with Eqs. (1), (4), (9). (The proof in the
arXiv text is headed "Proof of Theorem 2".)

**What it says, in our notation.** Let `dim V = r ≥ 2` and `1 ≤ k ≤ N`. Let `U_{N,k}` measure `N` bosons with the
condensate measurement `D_N P^{⊗N} dν(P)` and prepare `k` copies of the outcome, and let `T_{N,k}` trace out `N−k`
particles, both on operators on `Sym^N V`. Then `‖U_{N,k} − T_{N,k}‖_⋄ ≤ 4(1 − √(D_{N−k}/D_N)) ≤ 2rk/N`. The norm is the
diamond norm built on the full trace norm `Tr|A|` (Eq. (9)), so the bound holds with any untouched system entangled with
the bosons. The mean of the measured ray is not fixed by the theorem; Eq. (6) at `k = 1` gives it as `(NΓ^(1) + I)/(N+r)`.

**Hypotheses worth recording.** The paper does not state `r ≥ 2`. Its last step uses `(1−x)^α ≥ 1 − αx` for `α ≥ 1`
with `α = r/2`, so the printed proof needs `r ≥ 2`; at `r = 1` the two maps coincide. `bo-lastparticle` already says
this. Numerical check: the second inequality holds in all 35640 cases `2 ≤ r ≤ 12`, `k ≤ N ≤ 80`
(`scratch/inputs/check.py`).

| Place | Attributed | Does the paper say it? |
|---|---|---|
| `nodes/bo-lastparticle.tex:4`, `:105` | Thm. 3, Eq. (13): `‖U_{M,j} − T_{M,j}‖_⋄ ≤ 4(1 − √(D_{M−j}/D_M)) ≤ 2rj/M`, full trace norm, `r ≥ 2` | yes |
| `nodes/bo-lastparticle.tex:259` | translation of his notation; the heading "Proof of Theorem 2"; the one-qubit value `U_{1,1}(X) = (X + Tr X I)/3` | yes; the example is the node's, and agrees with Eq. (6) |
| `nodes/bo-lastparticle.tex:279` | bound linear in `k`, `2kr/M` | yes |
| `nodes/bo-lastparticle.tex:282`, `nodes/bo-toeplitz.tex:587` | Lewin–Nam–Rougerie's (2.8) "first derived by Chiribella" | this is their attribution; Chiribella's Eq. (6) at `k = 1` does give the mean `(NΓ^(1) + I)/(N+r)` |
| `nodes/bo-lastparticle-sharp.tex:178` | Eq. (13) bounds the error when the measured ray is copied | yes |
| `nodes/bo-toeplitz.tex:9`, `:288` | the same display with `M = N`, `j = k` | yes |
| `nodes/mc-bosons.md:175`, `:196` | Eq. (13) with untouched systems, `2rk/N` in full trace norm | yes |
| `nodes/mc-bosons.md:207` | Eq. (6) at `k = 1`: output `tX + (1−t) I Tr X/r`, `t = N/(N+r)` | yes |
| `nodes/mc-bosons.md:493` | list of papers read | – |
| `nodes/nv-novelty.md:30`, `:316`, `:335` | Thm. 3, Eq. (13), a shifted mean, no exact-mean version | yes |
| `nodes/qb-bosons.md:588` (draft) | Thm. 3, Eq. (13), distance of a marginal from mixtures of condensates, mean not fixed | yes; Thm. 3 is about channels, and applied to a state gives this |

**Statement cell.**

> Measure `N` bosons with the condensate measurement and prepare `k` copies of the outcome: this differs from tracing out `N−k` particles by at most `4(1 − √(D_{N−k}/D_N)) ≤ 2rk/N` in diamond norm (full trace norm, so any untouched system is allowed), for `r ≥ 2`, `k ≤ N` (Chiribella 2010, Theorem 3, eq. (13)). The mean of the measured ray is shifted, to `(NΓ^(1) + I)/(N+r)` (eq. (6) at `k = 1`)

**Status cell.**

> input (one reader, 2026-12-22; statement and proof read; `r ≥ 2` is needed by the printed proof and is not stated there; the proof is headed "Proof of Theorem 2" in the arXiv text)

## 2. `in-jwx`

**Source.** F. G. Jeronimo, P. Wu, H. Xu, arXiv:2608.02590v1 (preprint), §3.1: Theorem 3.1, Lemmas 3.2–3.3, Fact 3.4,
Proposition 3.5, Eqs. (3.1)–(3.21).

**What it says, in our notation.** Let `N, r ≥ 2`, let `M` be Hermitian on `Sym² V`, let `M^[N]` be its average over
pairs on `Sym^N V`, and let `h(M)` be the maximum of `⟨z;2|M|z;2⟩` over unit `z`. Then
`λ_max(M^[N]) − h(M) ≤ t(M)/(N−1) ≤ √(r−1) ‖M‖_op/(N−1)` (Eqs. (3.17), (3.18)). Here `t` is the dictionary's two-body
excitation norm; the paper's `τ(M)` (Eq. (3.16)) is defined with the projective norm, which Fact 3.4, Eq. (3.15),
identifies with the sum of singular values. Neither side fixes a one-body density. By duality (Lemma 3.2) Theorem 3.1
turns this into states: every two-particle marginal of an `N`-boson state is within `√(r−1)/(N−1)` of a mixture of
condensates in full trace norm, which the paper writes as `√(r−1)/(2(N−1))` in its halved trace distance (Eq. (2.1)).

| Place | Attributed | Does the paper say it? |
|---|---|---|
| `nodes/bo-twobody.tex:4` | Prop. 3.5, Lemma 3.3, Fact 3.4, Eqs. (3.6)–(3.21) | yes |
| `nodes/bo-twobody.tex:62`, `:64`, `:126`, `:145`, `:164` | Prop. 3.5, Eqs. (3.16)–(3.18), for `N, r ≥ 2`, and its use | yes; the node also re-derives it |
| `nodes/bo-twobody.tex` "their overlap argument (Lemma 3.3 and Eqs. (3.19)–(3.21))" | the argument | yes |
| `nodes/bo-twobody.tex:220` | Prop. 3.5; Fact 3.4 with Eqs. (3.12)–(3.15); Thm. 3.1 with the constant and the halving of Eq. (2.1); no fixed-marginal version | yes; none was seen in the parts read (§§1.2, 2.2, 3.1), and the whole paper was not read for this |
| `nodes/bo-twobody.tex:276` | "the constant of Jeronimo–Wu–Xu" | yes |
| `nodes/bo-lift.tex:262` | Eqs. (1.1), (1.3) compare the two sets without a prescribed density | yes |
| `nodes/nv-novelty.md:36`, `:335`, `:421`, `:425` | Prop. 3.5, Fact 3.4, Thm. 3.1, constant `√(r−1)/(N−1)`, any first marginal | yes |
| `dictionary.tex:215` | Eqs. (3.12), (3.16) for `t(K_2)` | yes; the identification with singular values is Eq. (3.15), which could be added |

**Difference in the row, not in a node.** The present cell calls Prop. 3.5 the "two-body error of the de Finetti
rounding". It bounds a gap of energies; the error of states is Theorem 3.1.

**Statement cell.**

> For Hermitian `M` on `Sym² V`, `N, r ≥ 2`: `λ_max(M^[N]) − max_z ⟨z;2\|M\|z;2⟩ ≤ t(M)/(N−1) ≤ √(r−1)‖M‖_op/(N−1)`, `M^[N]` the average over pairs (Jeronimo–Wu–Xu 2026, Proposition 3.5, eqs. (3.16)–(3.18), proof (3.19)–(3.21) with Lemma 3.3 and Fact 3.4). For states: the two-particle marginals of `N` bosons are within `√(r−1)/(N−1)` in full trace norm of the mixtures of condensates (Theorem 3.1, eq. (3.1), stated there in half trace norm). No one-body density is fixed

**Status cell.**

> input (one reader, 2026-12-22; arXiv v1, a preprint; the proof of Proposition 3.5 was followed, and `bo-twobody` re-derives it)

## 3. `in-matsumoto07`

**Source.** K. Matsumoto, arXiv:0708.3129v1. Theorem 2; §3, Eq. (5); §4, Eq. (7) and Theorem 5; §5, Lemma 7 and
Theorem 9; Appendix B, Eq. (22).

**What it says, in our notation.** Let `ω_N` be any sequence of states on `Sym^N(A⊗B)` with `dim A = dim B = d` fixed,
`p_λ = Tr(Π_λ^A ω_N)`, and draw `λ` with probability `p_λ`; put `X_N = −N^{-1} log_2(p_λ/f^λ)`. The cost of the
sequence is the upper limit in probability of `X_N` (Theorem 5: the least `x` with `Pr[X_N ≤ x] → 1`), and its
distillable entanglement is the lower limit in probability (Theorem 9: the greatest `x` with `Pr[X_N ≥ x] → 1`). The
protocol acts on the single state `ω_N`, not on copies of it. Distillation needs no message and no knowledge of the
state (Lemma 7). For a general sequence of bipartite states, Theorem 2 gives the cost as an infimum over sequences of
pure-state ensembles of the upper limit in probability of `−N^{-1} log_2 p_{j|i}`, `p_{j|i}` the Schmidt weights.

**The two limits.** `pdftotext` drops the bars, so in `paper.txt` Theorems 5 and 9 look the same. The page images show
an upper bar in Theorem 5 (p. 10) and a lower bar in Lemma 7 (p. 11) and Theorem 9 (p. 13). The nodes have it right.

**Two limits of the source.** (a) `E_c` is defined through the optimal fidelity, inside the proof of Lemma 4. No formal
definition of `E_d` was found; it is implicit in the yield of Lemma 7 and in §6. (b) The upper bound in Theorem 9 rests
on the converse for pure states, which the paper cites (its ref. [6], M. Hayashi, IEEE Trans. Inf. Theory 52, 1904 (2006),
not read) and does not prove.

| Place | Attributed | Does the paper say it? |
|---|---|---|
| `nodes/sh-rates.tex:15` | Eqs. (5), (7), Lemma 7, Thms. 5, 9 | yes |
| `nodes/sh-rates.tex:109` | the one-block rates are his `E_d`, `E_c` ("Sec. 2 and the proofs of his Lemmas 4 and 7") | with a difference: exact for `E_c`; for `E_d` the node's fixed-target definition is its own reading. The node handles this at `:331` (it proves achievability itself and uses Thm. 9 only for the upper bound) |
| `nodes/sh-rates.tex:222`, `:228` | Eq. (5); Eq. (7), the state `σ^n`, and Lemma 7 | yes |
| `nodes/sh-rates.tex:316` | Thm. 5 upper limit, Thm. 9 lower limit, `H_A ≃ H_B`, `b = p_λ/f^λ` | yes |
| `nodes/sh-rates.tex:331` | Lemma 7 is the type measurement of each party, with no message | yes |
| `nodes/sh-rates.tex:972`, `:1045`, `:1123` | "Matsumoto's variable `X_N`", "Matsumoto's limits", his `E_d`, `E_c` | yes, as above |
| `nodes/sh-rates.tex:1026` | Thms. 5, 9 for any sequence of symmetric states | yes |
| `nodes/bo-formation.tex:63`, `:65` | Eqs. (5), (7): the protocol applies to every state on `Sym^N V` | yes |
| `nodes/bo-formation.tex:246` | Thms. 5, 9: preparation and distillation rates of a specified sequence | yes |
| `nodes/bo-formation.tex:304` | Eq. (22): `dim U_{(k−j,j)} = k−2j+1` | yes (Eq. (22) at `d = 2`) |
| `nodes/bo-limits.tex:511`–`:516` | Eq. (5) and Eq. (7) | yes |
| `nodes/mc-infinite.md:464`, `:466` | Theorem 2, the general formula | yes |
| `nodes/nv-novelty.md:31`, `:339` | Thms. 5, 9 | yes |

The other hits for "Matsumoto" are different papers (Matsumoto–Hayashi, Matsumoto–Shimono–Winter, Matsumoto–Yura,
Hayashi et al.) and were not checked here.

**Statement cell.**

> For any sequence of states on `Sym^N(A⊗B)`, `dim A = dim B` fixed, one block at a time: the entanglement cost is the upper limit in probability, and the distillable entanglement the lower limit in probability, of `−N^{-1} log_2(p_λ/f^λ)`, with `λ` drawn with probability `p_λ = Tr(Π_λ^A Γ_N)` (Matsumoto 2007, Theorems 5 and 9). Every state on `Sym^N(A⊗B)` leaves `Φ_{f^λ}` after the measurement of `λ` (eqs. (5), (7)), so distillation needs no message (Lemma 7). General sequences: the cost is an infimum over sequences of ensembles (Theorem 2). `dim U_λ`: eq. (22)

**Status cell.**

> input (one reader, 2026-12-22; upper and lower limits read from the page images, since `paper.txt` drops the bars; the upper bound of Theorem 9 rests on a cited converse for pure states, and `E_d` is not formally defined in the paper)

## 4. `in-devetakwinter`

**Source.** I. Devetak, A. Winter, arXiv:quant-ph/0306078v1, §III: the definition of `D_→` before Theorem 10, and
Theorem 10 with its proof. Not to be confused with their quant-ph/0304196 (common randomness), which `sh-reference` uses.

**What it says, in our notation.** For every state `ω` of a finite-dimensional pair `AB`,
`D_→(ω) ≥ S(ω_B) − S(ω)`. `D_→` is the supremum of the rates of maximally entangled pairs from copies of `ω`, by local
operations and messages from Alice to Bob only, with fidelity tending to one. Entropies are in bits. The right side may
be negative, and the statement is then empty. Finite dimension is not written into the theorem; the paper's estimates
use `log d_A`, `log d_B`, `log d_E`.

| Place | Attributed | Does the paper say it? |
|---|---|---|
| `nodes/sh-rates.tex:16`, `:93` | the definition of `D_→` before Thm. 10, "with fidelity in place of `d_B`" | yes |
| `nodes/sh-rates.tex:264` | `D_→(Γ) ≥ S(Γ_{B^N}) − S(Γ)` for a block | yes |
| `nodes/sh-rates.tex:564` | the value `1 − h_2(p)` on `ρ_s` | yes (the theorem at `S(ρ_B) = 1`) |
| `nodes/sh-rates.tex:610` | `D_→(P) ≥ s(P)` on a pure state | yes |
| `nodes/sh-rates.tex:695`, `:751`, `:842` | the theorem on products, on a feasible `Γ`, on correlated supports | yes |
| `nodes/sh-rates.tex:1028` | "is the hashing bound" | yes (the paper's title for it is "Hashing inequality") |
| `nodes/sh-rates.tex:1035` | just before Thm. 10, the relative entropy of entanglement (their ref. [51]) is listed among the known upper bounds | yes |
| `nodes/mc-largen.md:279`, `:390` | Thm. 10, one-way hashing | yes |
| `nodes/sh-reference.md:62` | Thm. 13: one-way distillation has its own one-way optimisation over local operations | yes: `D_→(ω) = lim_n D^(1)(ω^{⊗n})/n`, `D^(1)` a maximum over Alice's instruments (statement read, not the proof) |

The other hits in `nodes/sh-reference.tex`, `nodes/sh-reference.md` and `nodes/nv-novelty.md` attribute their claims to
quant-ph/0304196, and were not checked here.

**Statement cell.**

> `D_→(ω) ≥ S(ω_B) − S(ω)` for every state `ω` of a finite-dimensional pair `AB`, in bits, with messages from Alice to Bob only (Devetak–Winter, "Distillation of secret key and entanglement from quantum states", Theorem 10, the hashing inequality; `D_→` is defined just before it)

**Status cell.**

> input (one reader, 2026-12-22; arXiv v1; the proof was read for its structure, not for gaps)

## 5. `in-schmidt`

**Source.** M. Christandl, B. Doran, S. Kousidis, M. Walter, arXiv:1204.0741, §5.4, Lemma 5.14, Corollaries 5.15–5.16.

**What it says, in our notation.** Let `a = dim A ≤ b = dim B` and draw a pure state of `A⊗B` from the unitarily
invariant law `ν`. The ordered eigenvalues `λ_1 ≥ … ≥ λ_a` of Alice's reduced state have a density proportional to
`∏_j λ_j^{b−a} ∏_{j<k} (λ_j − λ_k)²` with respect to Lebesgue measure on the ordered part of the simplex. These are the
squared Schmidt coefficients. The constant is not given. The paper calls the formula well known and cites its refs. [24]
and [78] (not read). `a ≤ b` is assumed in the running text of §5.4, not in the corollary.

**Check.** The mean purity from this density agrees with `(a+b)/(ab+1)` by quadrature for `(a,b) = (2,2), (2,3), (2,5)`
(to `10^{-12}`) and by sampling for `(3,4)` (`0.53842` against `0.53846`, 400000 draws, seed 1);
`scratch/inputs/check.py`. The value `(a+b)/(ab+1)` was supplied from memory, not from a source, so this is a
plausibility check only.

| Place | Attributed | Does the paper say it? |
|---|---|---|
| any node | Cor. 5.16 | **not cited in any node.** Only the `dag.md` row of `an-smoothed-ef` (being written) depends on it. The "Thm. 5.16" of `nodes/sh-rates.tex:20`, `:384`, `:1034` is Datta–Leditzky |
| `nodes/sy-count.tex:369`, `:494` | Thm. 4.1 and Eq. (4.1): a signed sum of projected orthant volumes | yes; the theorem assumes finitely many fixed points of the torus |
| `nodes/mc-bosons.md:69` | §7.1, Eq. (7.2), Remark 7.1: the multiplicities by restricting the group action | yes |

**Statement cell.**

> For a uniformly random pure state of `A⊗B`, `a = dim A ≤ b = dim B`, the ordered eigenvalues of Alice's state have density proportional to `∏_j λ_j^{b−a} ∏_{j<k}(λ_j − λ_k)²` on the simplex (Christandl–Doran–Kousidis–Walter 2014, Corollary 5.16; the constant is not given, and the paper calls the formula well known)

**Status cell.**

> input (one reader, 2026-12-22; `a ≤ b` is in the text of §5.4, not in the corollary; cited by no node yet, needed by `an-smoothed-ef`)

## 6. `in-prior` (lighter)

| Fact in the row | Verdict | Place |
|---|---|---|
| Tóth–Moroder–Gühne: the roof of a degree-`N` polynomial is exactly a minimum over symmetric, fully separable `N`-copy states with first marginal `ρ` | true | Eqs. (9), (10). Their polynomials are sums of powers of expectation values, `Σ c_mn ⟨A_m⟩^n`, `n ≤ N` |
| … relaxed to PPT symmetric extensions for lower bounds | true, with a difference | For two copies: positive partial transpose first, then `n:1` PPT symmetric extensions, whose convergence they cite (their ref. [51]). For the three-tangle (four copies) they use only positivity of the partial transposes |
| Carrijo–Cardoso–Avelar: the semi-infinite dual | true | Eq. (4) |
| … no duality gap | true | §III.A, text after Eq. (4); no numbered theorem. Also without continuity of the cost, by a theorem they cite. The cost is assumed nonnegative |
| … a cutting-plane algorithm tested on three qubits | true | §III.B, §IV: three-tangle and π-tangle, two families of states |
| … "2021" | not checked | the local copy is the 2020 arXiv version |
| Uhlmann 2010: roofs and their flat leaves | true, with a difference | The paper has flat roofs (Definition 2.2) and convex leaves (Definition 3.2, Proposition 3.6). "Flat leaves" is not its term: a leaf is where the roof is affine. Its Eq. (35), a supporting affine function on the whole state space, fails at some rank-deficient states (`rf-duality`, remark) |
| Audenaert–Braunstein 2004: `E_F` as a convex closure and its conjugate function | true | Eqs. (2)–(3) closure, (4) conjugate, (5)–(6) duality. Eq. (5) writes "max" over all operators; the attainment has the same exception |
| … "2004" | not checked | the local copy is arXiv v2 of June 2003 |
| Zhu–Zhang–An–Zeng: optimisation over Stiefel manifolds | true | Eqs. (2)–(4); gives upper bounds |
| … "2025" | not checked | the local copy is arXiv v1 of June 2024 |

Suggested wording for the Uhlmann fact: "Uhlmann 2010: flat roofs, and the convex leaves on which a roof is affine
(Definitions 2.2, 3.2, Proposition 3.6)". The row is a research node, so no `input` cell is proposed.

## 7. Folders named by the ten accepted nodes with the most outside sources

**How the ten were chosen** (`scratch/inputs/folders.py`, output `folders.txt`): a source counts once per node if the
node gives its arXiv number or its folder, or, for a first author not yet counted, names that author with a co-author or
the year close by. The count is a heuristic, and good to a few sources. Places nine to twelve tie at 10, so twelve nodes
are listed. Nothing was fetched for this section.

| Node | Sources | Folders named | Missing here |
|---|---|---|---|
| `mc-meanfield` | 32 | 26 | King 2002 quant-ph/0103156; Shor 2002 quant-ph/0201149; Fannes et al. 1980, Raggio–Werner 1989, Yaffe 1982 (no arXiv number in the folder name) |
| `mc-edge` | 32 | 30 | 2408.15226, 2012.08759, 2412.00593, 2405.16026, 1311.7571, math-ph/0111047, 0901.1652, 1811.08847, 0706.0556, 1906.11682, 0707.2929, 2210.04874, 2409.03626, 2302.02943, 2410.04481, 1601.07678, 1603.08476, chao-dyn/9609007 |
| `mc-largen` | 27 | 24 | 1512.02615, 1612.09598, 1810.08001, 2111.02438, 1112.5271, 0901.1280, 1606.09421, quant-ph/0506138, 2102.07394; Raggio–Werner 1989 |
| `mc-ladder` | 19 | 18 | quant-ph/9803033, quant-ph/0307009 |
| `sh-rates-2` | 16 | 11 | 1512.02615, 1403.2543, quant-ph/9707002 |
| `mc-fluct` | 17 | 17 | 0905.2313, 1403.2543, 1609.05680, 0911.2515, quant-ph/0512075, 0804.3876; Goderis et al. 1989 |
| `mc-renyi` | 12 | 11 | 0712.3628, 0911.2515, quant-ph/0203003, 1002.2511; two folders named as 2026 manuscripts (`wang-2026-antisymmetric-cost-manuscript`, `wang-2026-qutrit-determinant-manuscript`) |
| `mc-infinite` | 12 | 8 | quant-ph/0209081; Araki 1968, Connes 1973, Mosonyi 2005, Steele 1989, Tomita 1959 |
| `sh-reference` | 10 | 9 | quant-ph/0304196 (Devetak–Winter on common randomness) |
| `al-lower` | 10 | 3 | 1512.02615, quant-ph/0502031, 1604.02189 |
| `rb-beyond` | 10 | 3 | none |
| `al-simplex` | 10 | 0 | none named |

`sh-rates-2` and `mc-infinite` were short of Matsumoto 2007, and `sh-rates-2`, `mc-largen` and `sh-reference` of
Devetak–Winter quant-ph/0306078, until today's fetch. Cited by name without a folder, and also absent: for `rb-beyond`,
Blekherman et al. 1308.0751, Laraki–Lasserre 2008, Scheiderer 2000 and 2006; for `mc-meanfield`, Diaconis–Freedman 1980.

**Present under another name.** These folders are named in a node but exist here with a different name, so the links
break although the paper is on disk:

| Named in a node | Folder on this machine |
|---|---|
| `aubrun-2010-hastings-1003.4925` | `aubrun-2010-hastings-dvoretzky-1003.4925` |
| `brandao-2009-elementary-hastings-0907.3210` | `brandao-2009-hastings-counterexamples-0907.3210` |
| `christandl-2006-one-and-a-half-finetti-quant-ph-0602130` | `christandl-2006-one-and-a-half-definetti-quant-ph-0602130` |
| `dong-2026-two-qubit-cost-2611.40180` | `dong-2026-2611.40180` |
| `dong-2026-qubit-tensorization-2606.17729` | `dong-2026-tensorization-2606.17729` |
| `fang-2026-depolarization-2610.00187` | `fang-2026-2610.00187` |
| `fukuda-2009-hastings-0905.3697` | `fukuda-2009-hastings-comments-0905.3697` |
| `fukuda-2014-additivity-rates-1411.6881` | `fukuda-2014-additivity-rates-ppt-1411.6881` |
| `gour-2016-local-renyi-1601.00982` | `gour-2016-local-additivity-renyi-1601.00982` |
| `hayden-2008-renyi-counterexamples-0807.4753` | `hayden-2008-pnorm-counterexamples-0807.4753` |
| `lami-2024-ppt-cost-2405.09613` | `lami-2024-ppt-entanglement-cost-2405.09613` |
| `matsumoto-2003-antisymmetric-cost-quant-ph-0306009` | `matsumoto-2003-antisymmetric-quant-ph-0306009` |
| `pomeransky-2003-strong-additivity-quant-ph-0305056` | `pomeransky-2003-strong-superadditivity-quant-ph-0305056` |
| `ruskai-2021-local-additivity-2111.11385` | `ruskai-2021-local-additivity-simplified-2111.11385` |
| `shor-2003-additivity-quant-ph-0305035` | `shor-2003-equivalence-additivity-quant-ph-0305035` |
| `terhal-2000-isotropic-quant-ph-0005062` | `terhal-2000-eof-isotropic-quant-ph-0005062` |

## 8. Proposed changes to `refs/README.md`

**Two corrections.**

1. Row `chiribella-2010-estimation-cloning-1010.1875`. It has "`4(1 - ...)^{1/2}`" and "it beats eq. (11) when
   M(k-1) ≤ d²". The square root is inside the bracket, and the comparison is the other way round: by the paper's
   Observation, `2kd/M` is *larger* than the bound (11) exactly when `M(k−1) ≤ d²` (confirmed in the same 35640 cases).
   Proposed text:
   > Thm. 3, eq. (13): ‖MeasPrep_{M,k} − Tr_{M−k}‖_⋄ ≤ 4(1 − √(d₊^{(M−k)}/d₊^{(M)})) ≤ 2kd/M, full trace norm. Thm. 2, eq. (11): ≤ 2k(d+k−1)/(M+d), which is the smaller of the two when M(k−1) ≤ d². Eq. (6): the channel as a mixture of losses followed by cloning; at k = 1 it gives the shifted mean.
2. Row `matsumoto-2007-symmetric-entanglement-0708.3129`. It says "Thm. 9 …: E_d = the same p-lim". Theorem 5 has the
   upper limit and Theorem 9 the lower limit. Proposed text:
   > Thm. 2 (any sequence): E_c is an infimum over sequences of ensembles of an upper limit in probability. Thm. 5 (states on the symmetric subspace): E_c = the upper limit in probability of −(1/n) log b_{λl}, b = tr(ρ W_λ)/d_λ. Lemma 7 and Thm. 9: E_d = the lower limit in probability of the same quantity. Eqs. (5), (7): the standard form and the state after the measurement of λ. Eq. (22): dim U_λ. `paper.txt` drops the bars that tell the two limits apart.

**Rows for "Added in wave 7".**

| Folder | Source | Fetched for | Read |
|---|---|---|---|
| `jeronimo-2026-argmax-definetti-2608.02590` | F. G. Jeronimo, P. Wu, H. Xu, "Optimal Quantum de Finetti Theorems via Argmax Rounding", arXiv:2608.02590v1 | `in-jwx` | fetched again; §3.1 to Theorem 3.1 with proofs, Eqs. (1.1)–(1.4), (2.1), (2.5)–(2.12) |
| `matsumoto-2007-symmetric-entanglement-0708.3129` | K. Matsumoto, "Entanglement cost and distillable entanglement of symmetric states", arXiv:0708.3129v1 | `in-matsumoto07` | fetched again; §§1–5 with proofs, part of §6, Appendix B |
| `devetak-2003-distillation-quant-ph-0306078` | I. Devetak, A. Winter, "Distillation of secret key and entanglement from quantum states", arXiv:quant-ph/0306078v1 | `in-devetakwinter` | fetched again; §III to Remark 11, and the statement of Theorem 13 |
| `christandl-2014-marginal-distributions-1204.0741` | M. Christandl, B. Doran, S. Kousidis, M. Walter, "Eigenvalue Distributions of Reduced Density Matrices", arXiv:1204.0741 | `in-schmidt` | fetched again; §5.4, Theorem 4.1, Eqs. (2.5), (4.1), (7.2), Remark 7.1 |

The same four names can leave the list "Indexed above but absent from this checkout".

## 9. Not checked

- No second reading. The proofs were followed, not refereed.
- References that these papers cite were not opened: the converse in Matsumoto's Theorem 9, refs. [24] and [78] for
  the Schmidt law, and the semi-infinite programming theorems behind Carrijo et al.
- Citations outside `nodes/` and `dictionary.tex` (the documents, `plan/`, `reviews/`) were not compared.
- Journal years and page numbers are not in the local copies, and were left as the index has them.
