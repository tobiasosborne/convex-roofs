# Review of `explore/book/copies.md`, Section 1 (and the statement of Section 2)

Referee: Claude Opus 5.6, 22 December 2026, probably the same model family as the author, so this is not the different-provider
review that a node needs. Nothing here makes any statement accepted. Checked by hand; no new numerics.
The same proof stands in `explore/book/BOOK.md`, "One pure state decides"; fixes C1 to C3 and C5 apply there too.

**Result.** The theorem is correct and both halves of the proof hold. One equation is false as written (C1, a missing projection; harmless).
The first half is Pomeransky's. If "pure" is dropped, the second half is trivial, so what is left as possibly new is one step:
replacing a mixture by a single pure state of the same density. That exact form was not found in print.

## Part 1. The proof, step by step

| Step | Verdict | Why |
|---|---|---|
| `E_C = inf_n E_F(rho^{⊗n})/n` | correct | `E_F(rho^{⊗n})` is subadditive in `n`, so the limit is the infimum (Fekete); the limit is Hayden, Horodecki, Terhal. Hence `E_C = E_F` forces `E_F(rho^{⊗n}) = n E_F(rho)` for every `n` |
| Best forms `H`, `M` exist | correct | `rho` is an interior point of the states on `V`, `rho^{⊗n}` of those on `V^{⊗n}`; a finite convex function has a supporting plane at an interior point |
| Uniqueness of `H`, `M` | not needed as an input | the argument proves it: it fixes `M` on a spanning set |
| `F` is `C^1`, low Schmidt rank included | correct | `grad F(chi) = -2 (log rho_A ⊗ 1) chi` at unit vectors; in singular values it is `-2 s log s^2`, continuous at `s = 0`. At `chi = 0` use degree two |
| Gradient rule on products | correct | `log(a⊗b) = log a ⊗ 1 + 1 ⊗ log b` on the supports; the terms in `1/ln 2` cancel for unit vectors |
| `M(Psi_1⊗...) = (1/2) grad F = (sum H_k)(...)` | **false as written, fixed by C1** | `F - M` is nonnegative only on `V^{⊗n}`, so only the gradient *along* `V^{⊗n}` vanishes. Example: `rho = psi psi†`, `psi = sqrt p |00> + sqrt q |11>`, `p != q`: `M psi = E(psi) psi`, but `(1/2) grad F(psi)` is not a multiple of `psi` |
| Values of an optimal ensemble span `V` | correct | `E Psi Psi† = rho` has range `V`. Products of spanning vectors span `V^{⊗n}`, and `M`, `sum H_k` are linear |
| `chi` of density `rho` lies in `V^{⊗n}` | correct | each one-pair state is `<= n rho`, so it lives on `V`; then `chi` is in every "pair `k` in `V`", and these intersect in `V^{⊗n}` |
| `E(chi) >= <M> = n tr H rho = n E_F(rho)` | correct | holds for each `n` separately, which is more than the text says (C3) |
| Second half: `D >= 0`, integer trace | correct | `tr D = m (N - sum floor(p_i N))`, an integer, a multiple of `m`, below `m K` if the preparation has `K` members. `K` finite must be said (C2) |
| `rho_i` lives on `V` | correct | `p_i rho_i <= rho` |
| `D + r rho` a sum of `t + r` unit projectors | correct | needs exactly: trace the integer `t + r`, rank `<= t + r`. The rank is `<= r`. Its `t + r` eigenvalues (with zeros) majorise `(1,...,1)`, which is Schur-Horn |
| Count of pairs | correct | `m sum floor(p_i N) + t + r = mN - t + t + r = mN + r`; one-pair states add up to `(mN + r) rho` |
| Entanglement, strictness | correct | product states add. One needs `N (m E_F(rho) - E_F(rho^{⊗m})) > (t+r) log d - r E_F(rho)`; the right side stays bounded |
| `E_* <= E_C <= E_F` | correct | the second half works for every `m`, saving or not, and gives `E_* <= E_F(rho^{⊗m})/m` |
| Symmetric states, weights | correct | the weight is `tr P_sym rho^{⊗n}`, dimension `C(n+r-1, r-1)`, eigenvalues `<= lambda_max^n < 1`. The other half rests on `formation.md`, Section 3, not reviewed here |

**Degenerate cases.** `rho` pure: only `psi^{⊗n}` has density `rho`, both sides false. `rho` separable: `E_F = 0`, both false.
`d = 1`: excluded, and trivially true. `n = 1`: a pure state of density `rho` exists only for pure `rho`, so `n = 1` never decides.

**Is it trivial?** Half of it. Without the word "pure", take `omega = rho^{⊗n}` itself: "some state of density `rho` has
`E_F(omega) < n E_F(rho)`" follows at once when additivity fails. So the converse has content only in passing from the
mixture to one pure state. That step is the block count with the remainder `D`. It uses nothing about entanglement except additivity on products and boundedness.
It is not Shor's equivalence, which quantifies over all states. Relative to `mc-ladder` 3a: a vector that violates 3a has some
density `sigma` on `V`, in general not `rho`; the theorem says that the density can be made `rho`, at the price of more pairs.

**Is `E_* = E_C` strong superadditivity of `E_C`?** At a fixed `rho`, yes, in the averaged form (derived here, not refereed):

> `E_*(rho) = E_C(rho)` if and only if `E_C(omega) >= n E_C(rho)` for every `n` and every state `omega` of `n` pairs with density `rho`.

*If*: apply it to pure `omega`, where `E_C = E`. *Only if*: a preparation of `omega^{⊗k}` is a mixture with density `rho` of states of `nk` pairs, and the
second half turns it into one pure state, so `E_F(omega^{⊗k}) >= nk E_*(rho)`; divide by `k`.

The usual form `E_C(omega) >= E_C(tau_1) + E_C(tau_2)` is stronger. For all states at once, `E_* = E_C` is equivalent to
`E_C(omega) >= E_C(tau_1⊗tau_2)`, `tau_k` the reduced states of `omega`. (*Only if*: put local flags 1, 2 on the two pairs. The density becomes `(tau_1⊕tau_2)/2`,
whose cost is `E_C(tau_1⊗tau_2)/2` by Brandão et al., quant-ph/0702136, Eq. (13). *If*: iterate, use the `n`-term version of their Eq. (12), and drop the flags.)
So the usual strong superadditivity of `E_C` is this plus `E_C(tau_1⊗tau_2) = E_C(tau_1) + E_C(tau_2)`, which that paper calls unknown.

**Statement of Section 2.** Correct as stated. Hoeffding gives `delta <= n^{-2}` with exactly `log d sqrt(n ln n)`; `T n <= 2/sqrt 3` for `n >= 2`;
the level argument is sound. The bound compares `c_n` with `n E_F`, while the limit is `n E_C`, and the proof handles this with blocks. I did not check Section 3.

## Fixes, with replacement text

**C1 (wrong equation).** Replace "so `F - M >= 0` vanishes there, and so does its gradient: `M(Psi_1⊗...⊗Psi_n) = (1/2) grad F = (H_1 + ... + H_n)(Psi_1⊗...⊗Psi_n)`, with `H_k` the form `H` on pair `k`." by

> so `F - M`, which is nonnegative on `V^{⊗n}`, vanishes there, and so does its gradient along `V^{⊗n}`. Let `P` be the projector on `V`. For one pair this says
> `H Psi = (1/2) P grad F(Psi)`, and for `n` pairs `M(Psi_1⊗...⊗Psi_n) = (1/2) P^{⊗n} grad F(Psi_1⊗...⊗Psi_n)`. By the rule for products, and since `P Psi_k = Psi_k`, the right side is
> `(H_1 + ... + H_n)(Psi_1⊗...⊗Psi_n)`, with `H_k` the form `H` on pair `k`.

In `BOOK.md` replace "vanishes there together with its gradient" by "vanishes there together with its gradient along $V^{\otimes n}$", and after the product rule insert
"(project it on $V^{\otimes n}$; the factors $\psi,\varphi$ lie in $V$)".

**C2 (missing words).** Replace "and an optimal preparation, `chi_i` with probability `p_i` and density `rho_i`" by

> and an optimal preparation with finitely many members (Carathéodory), `chi_i` with probability `p_i > 0` and density `rho_i`; `rho_i` lives on `V`, since `p_i rho_i <= rho`

and "The matrix `D + r rho` has rank at most `r` and trace `t + r`, so" by

> The matrix `D + r rho` is positive, has rank at most `r <= t + r` and trace `t + r`, so

**C3 (say what is true for each `n`).** After the first half add

> This used additivity only at this `n`: a pure state of `n` pairs of density `rho` below `n E_F(rho)` already shows `E_F(rho^{⊗n}) < n E_F(rho)`.
> The converse changes the number of pairs, from `m` to `mN + r`.

**C4 ("The theorem is not empty").** Shor and Hastings give two different states. Replace the last sentence of "Sharp" by

> The theorem is not empty. Hastings' counterexample and Shor's equivalence give states with `E_F(rho_1⊗rho_2) < E_F(rho_1) + E_F(rho_2)`. For the
> flagged mixture `rho = (rho_1⊕rho_2)/2` this gives `E_F(rho⊗rho) < 2 E_F(rho)` (Fukuda and Wolf, arXiv:0704.1092, Proposition 4 and Eq. (27)), so `E_C(rho) < E_F(rho)`.

**C5 ("Known before").** Replace the paragraph by

> **Known before.** The first half is Pomeransky's theorem (quant-ph/0305056, Section IV, Eqs. (33)-(34), with (46) for the sum of the planes): if `E_F` is additive at
> `rho_1⊗rho_2`, it is strongly superadditive at every state with these two reduced states. Here it is used for `n` pairs, and with the average of the reduced states in place of each of them.
> Holevo and Shirokov have a related equivalence for two fixed channels (quant-ph/0306196, Theorem 1), and Shirokov one at two fixed average states (quant-ph/0308168, Theorem 2).
> There the comparison is with mixtures. For mixtures the converse is immediate, because `rho^{⊗n}` is itself a state of density `rho`. What we did not find in print is that a single pure state suffices.

**C6 (loose end "Is `E_* = E_C`").** Add: "At fixed `rho` this holds exactly when `E_C(omega) >= n E_C(rho)` for all states `omega` of `n` pairs with density `rho` (`reviews/book-copies.md`)."

**C7 ("Checked how").** Add: "For two qubits additivity is claimed as a theorem by Dong et al. (arXiv:2611.40180, Theorem 1 and Eq. (6), a preprint), so no saving can be expected there."

**C8 (optional).** "no mixture and no limit" is right, but the number of pairs is not bounded. Add: "How large `n` must be is not controlled."

## Part 2. Prior work

**Verdict: known in one direction.** "`E_C = E_F` implies no cheaper pure state" is Pomeransky's. The converse with one pure state, and the equivalence as
stated, were **not found**. This rests on a dozen web searches and the papers below, not on a complete survey. Safe wording: "we did not find it in print", not "new".

| Source | Read | What it says |
|---|---|---|
| Pomeransky, quant-ph/0305056 | full proof, local | Theorem of Section IV: for any state `rho` with reduced states `rho_1, rho_2`, (33) `E_F(rho_1⊗rho_2) = E_F(rho_1) + E_F(rho_2)` implies (34) `E_F(rho) >= E_F(rho_1) + E_F(rho_2)`. Stated at fixed reduced states. Eq. (46): the optimal `H` is `H_1⊗1 + 1⊗H_2` between vectors of `V_1⊗V_2`. Eq. (15): enough to test pure states, but over *all* pure states, not those of a given density. No regularisation, no average |
| Shor, quant-ph/0305035 | abstract, Section 6 up to the case of few signal states | the four conjectures are "either all true or all false". Section 6 proves strong superadditivity at a pure state from additivity at its two reduced states, by the same linear function `f_T = f_1 + f_2`, Eq. (17) |
| Audenaert, Braunstein, quant-ph/0303045 | statements only | Lemma 1, Theorem 1: strong superadditivity is equivalent to subadditivity of the conjugate on sums `H_1⊗1 + 1⊗H_2`. For all states at once |
| Matsumoto, Shimono, Winter, quant-ph/0206148 | Section 5 | Theorem 4: superadditivity implies additivity. "it is sufficient to prove superadditivity for a pure state". For all states at once |
| Holevo, Shirokov, quant-ph/0306196 | Theorem 1 and its proof | for two *fixed* channels: additivity under all constraints on the average input is equivalent to superadditivity of the roof of the output entropy, (iv), Eq. (10), at all states. Fixed supports, all densities |
| Shirokov, quant-ph/0308168 | Theorem 2 and its proof | the closest in form. For two fixed channels and two *fixed* states: additivity of the constrained capacity holds iff the least mean output entropy over all ensembles *whose average has these two reduced states* is the sum of the two separate minima. Ensembles, not one pure state; one copy of each |
| Brandão, Horodecki, Plenio, Virmani, quant-ph/0702136 | full | Proposition 1: `E_C` is fully additive iff it is linear on locally flagged mixtures. Eq. (13) as used above. No strong superadditivity, no pure-state criterion |
| Fukuda, Wolf, arXiv:0704.1092 | Proposition 4 and its proof | weak additivity (equal states) for all states implies additivity for all pairs. For all states at once |
| Dong et al., arXiv:2611.40180 (preprint) | main text, first two pages | Theorem 1: strong superadditivity when one pair is two qubits; Eq. (6): `E_C = E_F` for two qubits |
| Kumar, arXiv:2109.10211 | headings only | sufficient conditions for strong superadditivity |
| Hastings, arXiv:0809.3972 | not opened in this review | counterexample to additivity of the least output entropy; used only through Shor |

"Strong superadditivity of the entanglement cost": the searches found no paper that treats it, and none that separates or identifies `E_*` and `E_C`.
