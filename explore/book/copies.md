# Many copies: one pure state decides, and flat preparations

Notes, 22 December 2026, not a node. Nothing here is accepted. Every claim carries its mark. Logs are base 2.
`rho` is a state of one pair `A⊗B`, `d = min(dim A, dim B) >= 2`, `r` its rank, `V` its support. `E(chi)` is the entanglement entropy of a pure state,
all of Alice against all of Bob. `E_C(rho) = lim E_F(rho^{⊗n})/n = inf E_F(rho^{⊗n})/n` (Hayden, Horodecki, Terhal; `in-ecost`).
The *density* of a state of `n` pairs is the average of its `n` one-pair reduced states.

## 1. One pure state decides

**Statement** (`proved here`). *`E_C(rho) < E_F(rho)` if and only if, for some `n`, some single pure state of `n` pairs
with density `rho` has entanglement below `n E_F(rho)`.*

The left side is about mixtures that reproduce all of `rho^{⊗n}`, for `n` to infinity. On the right there are no copies,
no mixture and no limit: only the average one-pair density of one vector is prescribed.

**Proof.** Put `F(chi) = |chi|^2 E(chi/|chi|)`. It is continuously differentiable (its singular part is `s^2 log s^2` in the Schmidt coefficients `s`),
and for unit vectors `grad F(psi⊗phi) = grad F(psi)⊗phi + psi⊗grad F(phi)`.

*If the costs are equal, no pure state is cheaper.* Now `E_F(rho^{⊗n}) = n E_F(rho)` for all `n`. Let `H` on `V` and `M` on `V^{⊗n}`
be best quadratic forms below `F` for `rho` and `rho^{⊗n}`; they exist, since these states have full rank there. Let `Psi_1, ..., Psi_n` be independent
optimal unit vectors for `rho`. Then `Psi_1⊗...⊗Psi_n` is optimal for `rho^{⊗n}`, so `F - M`, which is nonnegative on `V^{⊗n}`, vanishes there, and so does its gradient along `V^{⊗n}`. Let `P` be the projector on `V`. For one pair this says
`H Psi = (1/2) P grad F(Psi)`, and for `n` pairs `M(Psi_1⊗...⊗Psi_n) = (1/2) P^{⊗n} grad F(Psi_1⊗...⊗Psi_n)`. By the rule for products, and since `P Psi_k = Psi_k`, the right side is
`(H_1 + ... + H_n)(Psi_1⊗...⊗Psi_n)`, with `H_k` the form `H` on pair `k`. The values of `Psi` span `V`,
so `M = H_1 + ... + H_n`. If `chi` has density `rho`, all its reduced states live on `V`, and `E(chi) >= <M>_chi = n tr H rho = n E_F(rho)`.
This used additivity only at this `n`: a pure state of `n` pairs of density `rho` below `n E_F(rho)` already shows `E_F(rho^{⊗n}) < n E_F(rho)`.
The converse changes the number of pairs, from `m` to `mN + r`.

*If copies are cheaper, some pure state is.* Take `m` with `E_F(rho^{⊗m}) < m E_F(rho)` and an optimal preparation with finitely many members (Carathéodory), `chi_i` with probability `p_i > 0` and density `rho_i`; `rho_i` lives on `V`, since `p_i rho_i <= rho`. For large `N` take `floor(p_i N)` blocks in the state `chi_i`. Their one-pair states add up to `m N rho - D`, where
`D = m sum_i (p_i N - floor(p_i N)) rho_i >= 0` has bounded integer trace `t`. The matrix `D + r rho` is positive, has rank at most `r <= t + r` and trace `t + r`, so it is a sum of
`t + r` projectors on unit vectors of `V` (Schur and Horn). Put `t + r` further pairs in these pure states. The product of everything is a pure state of
`m N + r` pairs with density exactly `rho` and entanglement at most `N E_F(rho^{⊗m}) + (t + r) log d`, below `(m N + r) E_F(rho)` for large `N`. QED

**The idea in a sentence.** Where the roof is additive its supporting plane is the sum of the one-pair planes, and a sum of
one-pair observables sees only the density.

**What it says about symmetry (seed b).** A pure state of `n` pairs of density `rho` that is symmetric under exchange of the pairs has entanglement at least
`n E_F(rho) - o(n)` (`formation.md`, Section 3). So:
- *If additivity fails at `rho`, there are pure states of the same density `rho` with entanglement below `n (E_F(rho) - eps)`, for a fixed `eps > 0` and
  arbitrarily large `n`, and for large `n` none of them is symmetric.* (`proved here`, given that section.) (Repeat the state above.)
- *But "prepare the copies by symmetric states" is empty* (seed b as a statement about preparations is `false`). In any preparation of `rho^{⊗n}` the symmetric pure states have
  total weight at most `tr P_sym rho^{⊗n} <= C(n+r-1, r-1) lambda_max^n`, which tends to `0` exponentially for every mixed `rho`. States that change sign
  have weight `0` for `n > r`. The permutation group has no other one-dimensional sectors. So the symmetric bound says nothing directly about `E_C`; it speaks only through the theorem.

**On the circle.** `E_F` is additive on span{|00>,|11>} (Vidal, Dür, Cirac, as quoted in `rb-formation`). So every pure state of `n` pairs on this span, real
or complex, symmetric or not, with average Bloch vector `(x, z)` in the disc has entanglement at least `n E(|x|)`, and products of the two ends of the horizontal chord come arbitrarily close.

**Sharp.** Let `E_*(rho)` be the infimum of `E(chi)/n` over all `n` and all pure `chi` of density `rho`. The second half of the proof gives `E_* <= E_C <= E_F`, and the theorem says that
`E_* < E_F` exactly when `E_C < E_F`. The sizes of the two savings are not compared: whether `E_* < E_C` can happen is open. "Pure" is not needed: when the costs are equal, `E_F >= n E_F(rho)` also
for mixed states of `n` pairs of density `rho`, by averaging `<M>`. The theorem is not empty. Hastings' counterexample and Shor's equivalence give states with `E_F(rho_1⊗rho_2) < E_F(rho_1) + E_F(rho_2)`. For the
flagged mixture `rho = (rho_1⊕rho_2)/2` this gives `E_F(rho⊗rho) < 2 E_F(rho)` (Fukuda and Wolf, arXiv:0704.1092, Proposition 4 and Eq. (27)), so `E_C(rho) < E_F(rho)`.

**Known before.** The first half is Pomeransky's theorem (quant-ph/0305056, Section IV, Eqs. (33)-(34), with (46) for the sum of the planes): if `E_F` is additive at
`rho_1⊗rho_2`, it is strongly superadditive at every state with these two reduced states. Here it is used for `n` pairs, and with the average of the reduced states in place of each of them.
Holevo and Shirokov have a related equivalence for two fixed channels (quant-ph/0306196, Theorem 1), and Shirokov one at two fixed average states (quant-ph/0308168, Theorem 2).
There the comparison is with mixtures. For mixtures the converse is immediate, because `rho^{⊗n}` is itself a state of density `rho`. What we did not find in print is that a single pure state suffices.

**Checked how.** `scratch/book-copies/density.py` (floating point): the gradient rule holds to `1e-15`, with a factor of low Schmidt rank. For 8 random full-rank
two-qubit `rho`, `H` the slope of Wootters' formula, the least `E(chi) - <H_1 + H_2>` over pure states of two pairs (40 starts) is zero within `2e-9`.
This only tests the first half in a case where nothing is saved. A first run with nearly singular `rho` gave a wrong `H` by finite differences (it already failed for one pair)
and was replaced. `more.py`: on span{|00>,|11>}, 4000 pure states of 2 to 6 pairs, never below `n E(s)` beyond rounding, `s` twice the off-diagonal entry of the density; the
remainder `D` is positive and the density comes out exact. No example with a saving was computed. For two qubits additivity is claimed as a theorem
by Dong et al. (arXiv:2611.40180, Theorem 1 and Eq. (6), a preprint), so no saving can be expected there.

## 2. Flat preparations

**Statement** (`proved here`). *For every `n`, `rho^{⊗n}` is exactly a mixture of pure states that all have exactly the same entanglement `c_n`, with `c_n/n -> E_C(rho)`.
One can take* `n E_C(rho) <= c_n <= n E_F(rho) + log d · sqrt(n ln n) + 2 log d + 1` *(`n >= 2`).*

So in the many-copy limit the worst case costs no more than the average, with no error in the state.

**Proof.** *Nearly flat.* Draw `n` independent optimal states for `rho`. The entanglement of the product is a sum of `n` independent numbers in `[0, log d]`, so by Hoeffding
it exceeds `n E_F(rho) + log d sqrt(n ln n)` with probability `delta <= n^{-2}`. Let `a` be the product conditioned on not exceeding, `b` an independent one conditioned
on exceeding, `eps = ±1` a fair sign. The vector
`Phi = sqrt(1-delta) a + eps sqrt(delta) b` (not of unit length; its squared length becomes a weight) has covariance `(1-delta) E aa† + delta E bb† = rho^{⊗n}`: the sign hides the expensive states inside the cheap ones.
The sine of the angle between `Phi` and `a` is at most `T = sqrt(delta/(1-delta)) <= 1/sqrt(n^2-1)`, so by the inequality of Fannes and Audenaert
`E(Phi) <= E(a) + T n log d + 1`, and `T n <= 2`.
*Exactly flat* (`hunt.md`, Section 1). Let `c` be the least number with `rho^{⊗n}` in the hull of `{E <= c}`. Suppose `rho^{⊗n}` is not in the hull of `{E = c}`. A plane separates:
`h > 0` on `{E = c}`, `h = <K> - tr K rho^{⊗n}`. The set `{h <= 0}` is connected, so `E < c` on it, since `h > 0` on all of `{E <= c}` is excluded. The same `h` works for `c' < c` close to `c`:
`h > 0` on `{E >= c'}`. By the choice of `c` there is `h'` of this kind with `h' > 0` on `{E <= c'}`. Every `h_t = (1-t) h + t h'` is positive on `{E = c'}`, so the nonempty connected set `{h_t <= 0}`
lies on one side of the level `c'`. By compactness the side cannot change with `t`; but it is below at `t = 0` and above at `t = 1`. So `rho^{⊗n}` is in the hull of `{E = c}`.
*The limit.* `c_n >= E_F(rho^{⊗n}) >= n E_C`. For the other side use blocks: apply the first step to `rho^{⊗m}` in place of `rho`, and prepare fewer than `m` left-over copies by anything; then let `m` grow. QED

**The idea in a sentence.** Rare expensive states need not be prepared: add them, with a random sign, as a tiny amplitude to the cheap ones.

**More than one cost** (`proved here`, same proof). The nearly flat preparation can be chosen so that every member has, up to `o(n)`, entanglement `n E_C`, energy `n tr rho H` for a one-pair
`H`, and density `rho + o(1)`: call a product atypical if any of these finitely many averages is off.

**A dual form** (`proved here`, separation of `rho^{⊗n}` from the hull of `{E <= cn}`). *`E_C(rho)` is the least `c` such that for every `c' > c`, every large `n` and every observable `K` on `n` pairs, some
pure state of entanglement at most `c'n` has `<K> >= tr K rho^{⊗n}`.*

**On the circle.** The two ends of the horizontal chord have equal entanglement, so `c_n = n E(|x|)` for all `n`, with no correction. The same holds for two qubits whenever `E_F` is additive there
(Wootters' preparation is flat).

**Sharp: a correction can be needed for every `n`** (`proved here`). Let `rho` be `|00>` or a Bell pair, each with probability 1/2, with a label that both Alice and Bob can read. Then
`E_F(rho^{⊗n}) = n/2`. A pure state with amplitude `a_w` on label word `w` has entanglement `sum |a_w|^2 |w| + H(|a|^2)`. A flat preparation at `n/2` would need `H = 0` and
`|w| = n/2` always, which is not `rho^{⊗n}`. So `c_n > n/2`. And `c_n <= n/2 + 1`: superpose each word with its complement, with a random sign. So here the correction
is bounded. Whether `sqrt(n ln n)` can be replaced by `O(1)` or `O(log n)` in general is open.

**Known before.** The block coding and the law of large numbers are the standard proof that `E_C <= E_F` (Hayden, Horodecki, Terhal, Lemma 2, opened: they keep the typical part and accept a small error in the state).
The exactness, by the sign and by the levels, is what I have not seen; no literature search was made. This is a statement about entropies of pure states and not about zero-error dilution from Bell pairs,
which is governed by Schmidt ranks.

**Checked how.** `scratch/book-copies/flat.py` (floating point): 5 pairs of qubits, two non-orthogonal vectors with weights .95 and .05: covariance exact to `4e-16`, largest entanglement falls from
1.06, 3.78, 0.82 to 0.32, 0.96, 0.40 (averages 0.09, 0.27, 0.16), Fannes-Audenaert bound never violated. The step to exact levels: 8 random rank-2 states of two qutrits on a grid of 6000 pure states, equal-cost preparation
found at the least worst level (band 0.03) in all 8, none 0.06 below.

## 3. Paying a fraction

**Statement** (`proved here`, using the continuity theorem of `BOOK.md`, "Formation has no steep places"). *Let `0 < x < 1` and allow only pure states of entanglement at most `n x E_C(rho) + o(n)`. The best fidelity of their mixtures with `rho^{⊗n}` stays between `x` and
`1 - ((1-x) E_C(rho)/log d)^2` as `n -> infinity`.* With this currency, underpaying does not make the fidelity go to zero.

**Proof.** *Below.* Take a flat preparation `psi` from Section 2, with Schmidt vectors `e_i⊗f_i`, and `Phi = sqrt(x) psi + eps sqrt(1-x) e_1⊗f_2`. The two terms are orthogonal, and the added one changes only a 2×2 block of the Schmidt
matrix, so `E(Phi) <= x E(psi) + 3`: the block has two Schmidt probabilities of sum at most 1 and costs at most
1.6 bits, the others are `x p_i` and cost at most `x E(psi) + 0.6`. The random sign gives the mixture `sigma = x rho^{⊗n} + (1-x) tau >= x rho^{⊗n}`, so `Fid >= x`.
*Above.* `E_F(sigma) <= n x E_C + o(n)` and `E_F(rho^{⊗n}) >= n E_C`, so `(n log d + 2/ln 2) sin A >= n (1-x) E_C - o(n)`, with `sin^2 A = 1 - Fid`. QED

**Known before.** In dilution from Bell pairs one expects a strong converse instead (recalled, not checked). The difference is that here the resource is an average over Schmidt coefficients.

**Checked how.** `more.py`: in 4000 random cases `E(Phi) - x E(psi)` was at most about one bit (the bound is 3).

## Rejected formulations
- *"Preparations of `rho^{⊗n}` by symmetric states cost `n E_F`."* True only because there are none (Section 1).
- *Flat up to `o(n)`, with a small error in the state.* The classical typical-set argument; the sign removes the error at no cost.
- *Slope theorem for copies (seed c).* If `E_F` is additive at `rho^{⊗n}`, then `H_n = sum H_k`; conversely, if `H_n = sum H_k` is a best form, then
  `E_F(rho^{⊗n}) = tr H_n rho^{⊗n} = n E_F(rho)` at once. (`proved here`.) The budget `4 tr H_n^2 rho^{⊗n}` is then `4 n Var + 4 n^2 E_F^2`, `Var` the variance of `H` in `rho`. True, and only a corollary; Section 1 is its better form.

## Loose ends
- Is `E_* = E_C`, that is, does the density alone fix the asymptotic cost also when additivity fails? Yes: in print since December 2026, see `nodes/bk-density.md`. At fixed `rho` this holds exactly when
  `E_C(omega) >= n E_C(rho)` for all states `omega` of `n` pairs with density `rho` (`reviews/book-copies.md`).
- The size of `c_n - E_F(rho^{⊗n})`: bounded in the example above, at most of order `sqrt(n ln n)` when `E_F` is additive at `rho`.
- Not examined: seed (d), a constant for the continuity of `E_C` by exchanging one copy at a time (the gradient bound for `n` pairs gives only `n log d` per step, so it needs another idea), and seed (e).
