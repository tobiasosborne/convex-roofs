# Formation counts coin sequences

Notes, not a node. Nothing here is accepted. Logs are base 2.
`h(p)` is the entropy of a coin, and `F(s) = h((1+sqrt(1-s^2))/2)`: the entropy of a coin `(p,q)` with
`2 sqrt(pq) = s`. With `s = 1/cosh u` one finds `F'(s) = u/(sinh u · ln 2)`, so `F` is increasing and convex,
`F(0)=0`, `F(1)=1`, `F'(1) = 1/ln 2`.

## 1. The coin theorem (the pearl)

**Definition.** `N` bosons live on span{|00>,|11>}. Let `K` be the number of pairs in |11>. A state with `K=k` is the
equal superposition of `|w>|w>` over the `C(N,k)` words `w` with `k` ones, so Alice and Bob share
`log C(N,k)` ebits. The *count yield* of a state is `E log C(N,K)`.

**Statement.** Let `rho` be a density matrix on span{|00>,|11>} and `s = 2|rho_01|`. The least count yield `B_N`
over all `N`-boson states with one-pair density `rho` satisfies

    N F(s) - log(N+1)  <=  B_N  <=  N F(s),      and  E_F(rho) = F(s).

So `E_F(rho) = lim (1/N) min E log C(N,K)`. *(proved here)*

**Proof.** Read all pairs in the basis |00>, |11>; this gives a random word `w`. Words with the same count are
equally likely, so

    H(w) = H(K) + E log C(N,K),      0 <= H(K) <= log(N+1).                         (1)

*Below: `H(w) >= N F(s)`.* Read the bits in order. Given a prefix, the next pair has a density matrix with diagonal
`(p,q)` and off-diagonal entry `c`, and `|c| <= sqrt(pq)`, so the entropy of the next bit is `h(p) >= F(2|c|)`.
Averaged over prefixes, `c` is `rho_01`. By Jensen each conditional entropy is at least `F(2|rho_01|) = F(s)`; add them up.
*Above.* The two unit vectors `(sqrt p, e^{ia} sqrt q)` and `(sqrt q, e^{ia} sqrt p)` with `2 sqrt(pq) = s` have
the same off-diagonal entry, and some mixture of them is `rho`. In the same mixture of their `N`-fold powers `w` is, given the choice, `N`
independent coins, so (1) gives `E log C(N,K) <= N F(s)`. *The roof* is the case `N=1` of `H(w)`: the lower bound
is Jensen, the two vectors attain it. QED

**The idea in a sentence.** The entropy of a coin sequence is the entropy of its count plus the logarithm of a binomial
coefficient, and the count is worth only `log(N+1)`.

**The same, without quantum mechanics.** For a random `K` in `{0,...,N}` with law `p_k` put
`s = (2/N) sum_k sqrt((k+1)(N-k) p_k p_{k+1})`. Then `E log C(N,K) >= N F(s) - log(N+1)`.
(This is the state `sum sqrt(p_k) |k>`; `sqrt((k+1)(N-k))` counts the single flips from `k` to `k+1`.)

**On the circle.** `psi = (cos t/2, sin t/2)` has `s = |sin t|`. For `rho` in the disc `s = |x|`, the two vectors are the
ends of the horizontal chord through `rho`, and the formation is constant along that chord.

**Sharp.** The error is really of order `log N`; Section 2 gives the coefficient 1/2.
- `N=1`: `B_1 = 0`, the gap is all of `F(s)`.
- `N=2`: `B_2 = (1-sqrt(1-s^2))/2 = p`, the smaller probability of the coin, against `2 h(p)`. *(proved here for unprescribed
  diagonal: `E log C(2,K) = P(K=1) = q'` and `s <= 2 sqrt(q'(1-q'))` by Cauchy-Schwarz.)*
- `s=1`: the only state is the Bell power, and the gap is exactly the entropy of a fair binomial count.

**More levels.** The proof uses neither two levels nor bosons. For any permutation-invariant state on
`span{|ii> : i<=d}^{⊗N}` with one-pair density `rho`, `N E_F(rho) - (d-1) log(N+1) <= E log (multinomial coefficient)`,
and the least value is `<= N E_F(rho)`. The next letter has entropy `>= E_F` of its conditional density, `E_F` is convex. *(proved here)*

**Known before.** In this repo the lower half is `nodes/rb-formation.md`, Statement 3, steps 1.2 and 1.3 (same chain
rule), for the reading by permutation type; what is different here is the reading by the count, which removes Young diagrams from
statement and proof. The count yield is entanglement concentration (Bennett, Bernstein, Popescu, Schumacher; recalled,
not checked). `F` is Wootters' function (recalled, not checked). Additivity on this span: Vidal, Dür, Cirac (as quoted in that node).

**Checked how.** `scratch/book-formation/coins.py` (tridiagonal eigenvalue problem, `N` = 1 to 2048, four `s`; diagonal of `rho` left free) and
`words.py` (`H(w) >= sum F` for 20000 random states with no symmetry; (1) at `N=5`; `B_2`). Floating point.

| N | 2 | 8 | 32 | 128 | 512 | 2048 | limit `F(s)` |
|---|---|---|---|---|---|---|---|
| `B_N/N`, s=0.6 | 0.0500 | 0.2462 | 0.3773 | 0.4376 | 0.4592 | 0.4661 | 0.4690 |
| `B_N/N`, s=0.9 | 0.1410 | 0.5158 | 0.7365 | 0.8203 | 0.8469 | 0.8549 | 0.8582 |

## 2. The right constant: half a logarithm

**Statement.** `H(Bin(N,p)) <= N F(s) - B_N <= (1/2) log(12(N+1))`, where `2 sqrt(p(1-p)) = s`.
For fixed `s > 0` the left side is `(1/2) log N + O(1)`, so the gap is `(1/2) log N + O(1)`. *(proved here)*

**Proof.** Left: the binomial law in the proof above. Right: put `X = (K+1/2)/(N+1)`.
*(a) Geometry.* `|Gamma_{k,k+1}| <= (p_k+p_{k+1})/2` and Cauchy-Schwarz give
`N s <= E[ sqrt((K+1)(N-K)) + sqrt(K(N-K+1)) ] <= E 2 sqrt((K+1/2)(N-K+1/2)) = (N+1) E 2 sqrt(X(1-X))`,
so `E h(X) = E F(2 sqrt(X(1-X))) >= F(Ns/(N+1)) >= F(s) - s F'(s)/(N+1)`.
*(b) Counting.* `C(N,k) >= 2^{(N+1) h(x)} / sqrt(2 pi (N+1))` with `x = (k+1/2)/(N+1)`.
Indeed `k! <= sqrt(2 pi) ((k+1/2)/e)^{k+1/2}`: the ratio of the two sides increases with `k` (by concavity `ln k` is at least
the mean of `ln` over `[k-1/2, k+1/2]`) and tends to 1. Use it for `k!` and `(N-k)!`, and Stirling's lower bound for
`(N+1)! = (N+1) N!`.
Together `B_N >= (N+1)F(s) - sF'(s) - (1/2) log(2 pi (N+1))`, and `sF' - F <= 1/ln 2 - 1 < 0.443` (it increases in `s`). QED

**The idea in a sentence.** Count half a coin extra on each side and both estimates, the square roots and the binomial,
become exact to the order needed, uniformly up to `k=0`.

**A proof of (b) by the circle, with a worse constant.** `2^{-(N+1)h(x)}` is the maximum over `t` of
`t^{k+1/2} (1-t)^{N-k+1/2}`. A maximum is at least the average; average over `t = sin^2(a/2)`, `a` uniform on the circle: a Beta
integral, equal to `1/(pi (N+1) C(N,k))`. Hence `C(N,k) >= 2^{(N+1)h(x)}/(pi(N+1))`. *(proved here)*

**Sharp.** The coefficient 1/2 of `log N`. The constant `sqrt(2 pi)` in (b) is best possible (large `k`, `N-k`).
Lemma (b) checked for all `N < 400`: slack between 0.0009 and 0.21 bits.

**Known before.** `nodes/bo-rate.tex`, second statement, has `(1/2) log N + O_s(1)` for the reading by permutation type, with a longer
proof and constants that depend on `s`. Here the constant on the right does not depend on `s`.

## 3. All bipartite states: one mechanism, short proof of the limit

Alice's `N` halves split as a sum over Young diagrams `l` of `U_l ⊗ [l]`; permutations act on `[l]`, of dimension `f_l`.
`a = dim A`, `b = dim B`.

**Statement (exact identity).** For every pure state of `N` bosons on `A⊗B`, product or not,

    S(Alice) = H(l) + E log f_l + E S(rest_l),   0 <= S(Alice) - E log f_l <= ((a-1)(a+2)/2) log(N+1).

*(proved here)* **Proof.** Alice's state commutes with permutations, so by Schur's lemma it is
`⊕ p_l (tau_l ⊗ I/f_l)`; take the entropy. The rest `⊕ p_l tau_l` lives in dimension `sum_l dim U_l`, the number of semistandard tableaux with `N` boxes and
letters `<= a`. Such a tableau is fixed by the numbers `n_ij` (`i<=j`) of letters `j` in row `i`: `a(a+1)/2` numbers in `0..N`
with sum `N`. QED
For `psi^{⊗N}` this reads `0 <= E(psi) - yield <= c log(N+1)/N`, `c = (a-1)(a+2)/2`; for a qubit `c = 2`. Seed (1) is right.
It is `bo-schur` with the restriction to products removed.

**Statement (limit).** For every `N`-boson state with one-pair density `rho`, pure or mixed, with `rho' = (N rho + I)/(N+ab)`,

    E log f_l  >=  (N+ab) E_F(rho')  -  C log(N+ab+a),     C = ab + a - 1 + a(a-1)/2.

Since `E_F` is continuous, `(1/N) min E log f_l -> E_F(rho)`. *(proved here, given the classical facts named below)*
**Proof.** Measure the bosons with the condensates `z^{⊗N}` (they resolve the identity on the symmetric space). Then
`E |z><z| = rho'`, so `E S(z_A) >= E_F(rho')`. The left side is `Tr(G K)` for a fixed matrix `K` that commutes with all
`U⊗V`. *Under `U(A)×U(B)` the boson space splits into inequivalent pieces, one for each `l`*, so `K` is a number `K_l` on
each. Read `K_l` off the highest weight vector, where Alice's one-particle density is `diag(l)/N`: by concavity of entropy
`K_l <= S(t)`, `t_i = (l_i+b)/(N+ab)`. Finally `2^{-(N+ab)S(t)}` is the maximum of `prod x_i^{l_i+b}` over probability vectors, hence at
least its average, a Dirichlet integral `(a-1)! prod (l_i+b)! / (N+ab+a-1)!`; with `f_l >= (N!/prod l_i!) (N+a)^{-a(a-1)/2}`
(hook formula) this gives `(N+ab) S(t) <= log f_l + C log(N+ab+a)`. QED

**The idea in a sentence.** Symmetry leaves the expected entropy no freedom: on bosons it can only be a function of the diagram, and
that function is `log f_l` up to a logarithm.

**What is short and what is not** (seed 2).
- Short: the limit (above), and the rate `O(log N/N)` for every `rho` of full rank on `A⊗B`, since a convex function is
  Lipschitz near an interior point; the constant then depends on `lambda_min(rho)`. *(proved here)*
- Not short: the same rate uniformly, or at `rho` of lower rank. There `rho'` leaves the support of `rho`, and I found no
  direct bound `E_F(rho) - E_F(rho') = O(log N/N)`. `nodes/bo-rate.tex` avoids the shift by measuring only `N-1` bosons and keeping the last,
  so that the ensemble has mean exactly `rho`. The step that uses symmetry is the same.
- The chain rule of Section 1 does not carry over. There the prefix is a classical word, conditioning on it leaves the next pair
  in a definite density matrix, and these average to `rho`. In general Alice's earlier particles are quantum, and
  `S(A_i | A_1..A_{i-1})` is not an average of entropies of densities averaging to `rho`. Replacing the prefix by a
  measurement of it raises the conditional entropy, which is the wrong direction.
- Consequence worth telling: with both statements, a pure boson state of `N` pairs has entanglement at least
  `N E_F(rho) - o(N)`. For general states of `N` pairs the corresponding superadditivity of `E_F` is false
  (Hastings, through Shor's equivalence; recalled, not checked). *(first sentence proved here)*

**On the circle.** On span{|00>,|11>} use diagonal unitaries in place of `U(A)×U(B)`: the counts `k` are again inequivalent, one-dimensional
pieces, and `log f_l` becomes `log C(N,k)`. The law of `|z_1|^2` given count `k` is Beta`(k+1,N-k+1)` with mean `(k+1)/(N+2)`, Laplace's
rule of succession.

**Checked how.** `scratch/book-formation/sector.py`: two qubits, `N` = 2, 5, 10, 30, Monte Carlo over 400000 condensates: `K_l <= S(t)` and the
inequality for `f_l` hold in all sectors tried. The inequality for `f_l` has much room (`C` is not optimised).
**Known before.** Classical and used without proof: resolution of the identity by condensates with mean `(N rho+I)/(N+ab)`, the splitting
of `Sym^N(A⊗B)` (Schur-Weyl, Cauchy), hook formula, continuity of `E_F`. The limit itself is `nodes/bo-formation.tex`; only the proof differs.

## The one line

*Formation is the entropy of a coin sequence that knows only its count:* `E_F(rho) = lim (1/N) min E log C(N,K)` on the circle, and
`E_F(rho) = lim (1/N) min E log f_l` in general.

## Rejected formulations
- "The least entanglement per pair of a condensate that permutation symmetry alone can see." True in content, but "can see" needs a
  definition longer than the theorem.
- Standard Young tableaux on span{|00>,|11>}: given count `k` the diagram is random with weights `f_j/C(N,k)`, `f_j = C(N,j)-C(N,j-1)`. Its yield
  is lower by `H(j|k)`, at most `log(N/2+1)`; the same limit, a second random variable, nothing gained.
- Typical sets in place of (1): an epsilon and a limit where an identity will do.
- Stating the coin theorem with the full gap `log(12(N+1))/2` first: sharper, but it hides the two-line proof.

## Loose ends
- *(numerical, with a heuristic derivation)* For fixed `0<s<1`, diagonal of `rho` left free, the gap `N F(s) - B_N` appears to be
  `(1/2) log(2 pi N) + sF' - F - (1/s) sqrt(F'(F' - s/ln 2)) + o(1)`. The last term is the zero-point energy of a harmonic oscillator: the
  law of `K` spreads by `sqrt N` around `pN`. At `N=2048` the constant beyond `(1/2) log(2 pi N)` is -1.893, -0.790, -0.0054 for
  `s` = 0.3, 0.6, 0.9; the formula gives -1.889, -0.789, -0.0058. No proof. The limits `s->1` and `N->infinity` do not commute.
- Is `E_F(rho) - E_F((N rho+I)/(N+ab)) = O(log N/N)` for singular `rho`? It would make Section 3 a complete proof of the rate.
- `B_N` at prescribed diagonal obeys the same two bounds; its dependence on the diagonal at finite `N` was not computed.
