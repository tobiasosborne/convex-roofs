# The entanglement cost sees only a density

Notes, 22 December 2026, not a node. Nothing here is accepted. Every claim carries its mark. Logs are base 2.
**Corrected the same day** after `reviews/book-density.md`: `E_* = E_C` is in print as a corollary of five preprints of 15 to 17 December 2026 (Schmitt 2612.24962; Mazzola, Renner, Sutter 2612.25104; Wyderka et al. 2612.27106;
Parentin, Ganardi 2612.27193; Lami et al. 2612.29274). The node is `bk-density`, with Schmitt's proof. The proof in Section 2 is not needed, and it has a false step (step 4) and two incomplete ones.
`E(chi)` is the entropy of entanglement of a pure state, all of Alice against all of Bob, `d = min(dim A, dim B)`, `D = dim A dim B`. The *density* of a state of `n` pairs `AB`
is the average of its `n` one-pair reduced states. `E_*(rho) = inf { E(chi)/n : n >= 1, chi a pure state of n pairs with density rho }`.
From `copies.md`: `E_* <= E_C <= E_F`, and `E_* < E_F` exactly when `E_C < E_F`.

## 1. The universal property

Call a function `G` of bipartite states *extensive* if `G(omega) >= n G(rho)` for every state `omega` of `n` pairs with density `rho`.

**Statement** (`proved here`). *`E_*` is the greatest extensive function that is at most `E` on pure states. It equals `E` on pure states, and it is convex.*

**Proof.** *Greatest.* If `chi` has density `rho`, then `E(chi) >= G(chi) >= n G(rho)`. Take the infimum.
*Extensive.* Let `omega` have density `rho`, and let `chi` be a pure state of `m` blocks of `n` pairs with block density `omega`. As a state of `mn` pairs it has density `rho`, so `E(chi) >= mn E_*(rho)`.
*Convex.* Tensor `a` copies of `chi_1` with `b` copies of `chi_2`: densities mix, entanglement adds. Irrational weights: the padding in `copies.md`, Section 1.
*Pure states.* If the density is a pure state `psi`, then every one-pair state is `psi` and `chi = psi^{⊗n}`. QED

**Consequences** (`proved here`, given the recalled inputs named).
- A convex superadditive `G` is extensive. So a convex, superadditive `G <= E` on pure states has `G <= E_*` (the seed's (1), correct). With the squashed entanglement (Christandl and Winter;
  recalled) `E_sq <= E_* <= E_C`, so distillable entanglement is at most `E_*`, and `E_* > 0` for entangled states (Brandao, Christandl, Yard; recalled).
- Dual form: let `V` be the support of `rho`. Then `E_*(rho) = max tr H rho` over the Hermitian `H` on `V` with `<H_1 + ... + H_n>_chi <= E(chi)` for all unit vectors `chi` of `V^{⊗n}` and all `n`. *At most*: a `chi` of
  density `rho` lies in `V^{⊗n}`, and `<H_1 + ... + H_n>_chi = n tr H rho`. *Attained*: `E_*` is convex and finite on the states on `V`, and `rho` is an interior point of them, so it has a supporting plane `H` there; for `chi` of density `sigma`, `n tr H sigma <= n E_*(sigma) <= E(chi)`.
- *Subadditive*: `E_*(rho⊗sigma) <= E_*(rho) + E_*(sigma)`. Pair site `k` in copy `a` of `chi_1` with site `a` in copy `k` of `chi_2`: all products `rho_k⊗sigma_l` occur equally often.
  With extensivity, `E_*(rho^{⊗n}) = n E_*(rho)`.
- *Correlations never help*: `E_*(omega_12) >= E_*(rho_1⊗rho_2)` if `omega_12` has reduced states `rho_1, rho_2`, also of different type. Take copies of a pure `chi` with density `omega_12`, and pair site `k` of type 1
  in one copy with site `l` of type 2 in a different copy, all `(k,l)` equally often. The pure state is only regrouped; its density is now `rho_1⊗rho_2`.
- So superadditivity of `E_*` with the individual reduced states is the same as additivity on `rho⊗sigma`. Both are reported to fail for `E_C`, and so for `E_*`: J. Wang, hexagon:2612.01377, Theorem 1,
  a preprint whose proof we have not checked. The equivalence itself is in Parentin and Ganardi, arXiv:2612.27193, Corollary S3.17, and at fixed states in Schmitt, arXiv:2612.24962, Lemma 1.2. The infimum of `E_*` over the states on a subspace `V` is
  `inf_n min E(V^{⊗n})/n`, the regularised minimum output entropy of a channel. So if `E_*` were additive, this number would be additive for two different channels. The seed's "greatest convex superadditive function" needs the same additivity and is false if Wang's result holds; "extensive" is the right word.
- Continuity among states of the same support: if `rho >= (1-t) sigma` then `E_*(rho) <= (1-t) E_*(sigma) + t log d`, by convexity. Across a change of rank this says nothing.

## 2. The density decides the cost

**Statement** (in print, see the top; the route below is a `sketch` with a false step 4, see `reviews/book-density.md`). *`E_* = E_C`. The entanglement cost of `rho` is the least entanglement per pair of a pure state of many pairs with density `rho`.*

So `E_C(omega) >= n E_C(rho)` for every state of `n` pairs with density `rho`, and `E_C` is the greatest extensive function below `E`.

**Proof.** Let `chi` be pure on `n` pairs, density `rho`, `e = E(chi)/n`. To show: `E_C(rho) <= e`. By convexity of `E_*` and `E_C` we may assume that `rho` is invertible on its support `V` with
distinct eigenvalues `r_1 > r_2 > ...` (mix in a little and take it out again).

1. *Low rank survives few-site operations.* `v = chi^{⊗N}`, `M = nN` pairs, is within `2^{-cM}` of a vector of Schmidt rank `2^{M(e+delta)}`. A sum of `M^{O(L)}` operators, each on `O(L)` pairs, multiplies the Schmidt rank by at most
   `2^{O(L log M)}`. This is `2^{o(M)}` if `L <= M^{0.95}`. Superposition is free here, because rank is subadditive. Call such vectors *cheap*; their `E` is at most `M(e + delta + o(1))`.
2. *Highest weights.* For an orthonormal basis `u` of `V` put `E_ij = sum_k (|u_i><u_j|)_k`, `N_i = E_ii`, `R = sum_{i<j} E_ij^* E_ij`. The kernel of `R` consists of the highest weight vectors `hw_l⊗y`, `y` in the
   permutation factor of the Young diagram `l`. The projectors onto the kernels, averaged over `u`, dominate `1/poly(M)`. So for some `u`, `|P_ker v|^2 >= 1/poly(M)`.
   One-body sums have fluctuations `O(sqrt M)` in `v`, with exponentially small tails, and also in `hw_l⊗y`. So on all but a negligible part `l/M` is close to `(r_i)` and `u` to the eigenbasis of `rho`.
3. *The projection is cheap.* `R` commutes with the `N_i`, and `|R| = O(M^2)`. On weights near `M r` its first nonzero eigenvalue is at least `cM`: on weight `n` the Casimir identity gives `2R = |l+g|^2 - |n+g|^2`, `g` the half sum of positive roots, `l` the diagram, so `R >= min_i (n_i - n_{i+1}) + 2` unless `l = n`.
   Weights far from `M r` carry exponentially little of `v`. So a Chebyshev polynomial of
   degree `sqrt(M) polylog M`, bounded by 1 on the whole spectrum, gives `P_ker v` up to `2^{-polylog M}`. A filter `h(N_i - n_i)` of width `M^{0.2}` is an integral of `exp(i t N_i)` with `|t| <= M^{-0.1}`, a Taylor
   series of degree `O(M^{0.9})`. For some `n_i` the result still has weight `1/poly`. This gives a cheap `w = sum_l hw_l⊗y_l` with all `l` within about `M^{0.2}` of one `n`.
4. *All typical diagrams.* Add `M^{0.9}` pairs in basis vectors `u_i`, `k_i` of each kind, a product vector `x`. Then `|R^{1/2}(w⊗x)|^2 <= D k`, `k = sum k_i`, against the gap `cM`: up to `o(1)` the vector `w⊗x` is again of
   highest weight, with diagram `l + k`. Repeat the projection of step 3 to bring the error down to `2^{-polylog M}`. (False as written: `k = l' - n` with `l'` a diagram of `s^{⊗M}` has sum zero. Take `l'` from `s^{⊗(M+K)}`, `K` near `M^{0.9}`.) Draw `k = l' - n`, with `l'` distributed as the diagram of `s^{⊗M}`, `s` the state with eigenvalues `r_i` in the basis `u`. That law is smooth on the scale `sqrt M`, so a
   shift by `M^{0.2}` does not matter.
5. *Away from the highest weight.* In `s^{⊗M}` the state in the factor `U_l` is diagonal, with weights `prod (r_j/r_i)^{m_ij}` for `m_ij` lowerings. Up to a small error finitely many `m` suffice, and the vectors
   `prod E_ji^{m_ij} hw_l`, divided by `prod sqrt(m_ij! (l_i - l_j)^{m_ij})`, are orthonormal in the limit. These are few-site operations of norm at most `poly(M)`, so the small error survives them, and `l_i` may be replaced by `n_i + k_i` in the constants.
6. *Average over permutations of the pairs.* This costs nothing, removes the coherence between diagrams and makes the permutation factor maximally mixed. So `s^{⊗M}` is, up to `o(1)` in trace norm, a mixture of cheap
   vectors, and by continuity of `E_F` `E_C(s) <= e + delta + o(1)`. As `s -> rho`, `rho = (1-t) s + t tau` with `t -> 0`, and convexity of `E_C` gives `E_C(rho) <= e + delta`. QED

**The idea in a sentence.** After averaging over permutations only polynomially many dimensions are left, and one moves around in them with operations on few pairs, which cannot raise the Schmidt rank much.

**Weakest steps, for a referee.** Step 2 (that the state found has its centre at `rho`), the uniformity in `l` in step 5, and the order of limits (`M` before the cut-off on `m`, before `delta`).
Convexity of `E_C` is used (recalled; the argument by typical words is short).

**A second route** (`sketch`, by the orchestrator, not refereed). `BOOK.md`, Section 7, has a shorter argument with the same idea and no highest weights: `exp(i Ahat)` for a one-body fluctuation `Ahat` of
order `M^{-1/2}` raises the Schmidt rank only by `2^{o(M)}`; the fluctuations of `chi^{⊗N}` and of `rho^{⊗M}` obey the same commutation relations in the limit, because these depend on the density only; so cheap operators
turn one state of the fluctuations into the other. What is missing there: the passage from the central limit theorem to trace norm. Expected way: finitely many excitations carry almost all the weight, on them weak and norm
convergence agree, and the `O(sqrt M)` extra pairs in random numbers make the law of the diagrams smooth on the scale of the lattice.

## 3. Where symmetry decides, without Section 2

**Statement** (`proved here`). *If a group of local unitaries `g⊗h` maps a subspace `V` to itself and acts irreducibly on it, and `rho` is the normalised projector on `V`, then `E_*(rho) = E_C(rho)`: both are `inf_n min E(V^{⊗n})/n`.*

**Proof.** A pure `chi` of `n` pairs with density `rho` lies in `V^{⊗n}`. Conversely, turn any unit vector of `V^{⊗n}` by independent group elements on the `n` pairs: the average is `rho^{⊗n}` (Schur) and the entanglement does not change.
So `n E_C(rho) <= E_F(rho^{⊗n}) <= min E(V^{⊗n}) <= E(chi)`. QED

**The antisymmetric state** (`V` antisymmetric in `C^d⊗C^d`, `d >= 3`). The argument for `E_C` is the remark in the proof of Lemma 7 of Christandl, Schuch, Winter (0910.4151, opened). Their Theorem 2, `E_C >= log(4/3)`, therefore bounds
every pure state with this density: `E(chi) >= n log(4/3)`. Their Lemma 6 gives `E_sq <= log((d+2)/d)` for even `d`. So `E_sq < E_*` for even `d >= 8`, and the lower bound of Section 1 by `E_sq` can be far from sharp.
For this family `E_* = E_C` needs none of the December preprints.
A natural candidate agrees (`proved here`): for even `d` the Slater determinant of all `d` levels, `d/2` particles with Alice and `d/2` with Bob, has every pair in exactly the normalised antisymmetric projector.
Its entanglement is `log C(d, d/2)`, so `(2/d) log C(d, d/2)` per pair: 1 for `d = 2`, 1.29 for `d = 4`, tending to 2. That is worse than one singlet per pair, which costs 1.

## On the circle
`E_F` is additive on span{|00>,|11>}, so `E_* = E_C = E_F`: a pure state of `n` pairs with average Bloch vector `(x, z)` has entanglement at least `n E(|x|)` (`copies.md`; there without Section 2).

## Known before
Regularisations and conditional entanglement (Yang, Horodecki, Wang: superadditive by construction) resemble it; recalled, not checked. Pomeransky's equivalence of additivity and strong superadditivity is the one-copy relative of Section 1.
Schur-Weyl duality, highest weights and polynomial approximation of projectors are standard tools. `E_* = E_C` is in print, see the top. The universal property and the dual form were not found in the five preprints.

## Checked how
Mostly by hand. `scratch/book-density/hw.py` (floating point, three levels, 4 to 6 sites): the first nonzero eigenvalue of `R` on strictly dominant weights is never below smallest gap + 2, and equals it for 5 and 6 sites;
`<R>` on `w⊗x` equals the number of possible raisings in `x`, so it is at most `D k` (step 4). The other steps, the limit theorem in step 5, and the statement itself were **not** tested; no state with `E_C < E_F` is available to test on.

## Rejected formulations
- *"Greatest convex superadditive function"*: needs superadditivity with individual reduced states, which is reported to fail (Section 1).
- *`E_* = E_C` by random permutations of `chi^{⊗N}` alone*: all small marginals approach `rho^{⊗k}`, but that does not bound `E_F(rho^{⊗k})`, since `E_F` can jump when one qubit is added (locking; recalled).
- *Exact projection on one diagram*: needs polynomials of degree of order `M`, too expensive; the narrow filter in step 3 replaces it.

## Loose ends
- Monotonicity: `E_* = E_C` cannot increase under a local protocol that ends in one state. The average over the outcomes of a local measurement can increase, if Wang's result holds (his Theorem 3).
