# Drawing with and without replacement: the roof as a boson energy

Notes, 22 December 2026. Nothing here is an accepted node. Marks: `proved here`, `numerical`, `guess`.

Notation. `G` is a state of `N` bosons with one-body density `rho` (exactly). For a one-body matrix
`A` let `Abar = (A_1 + ... + A_N)/N` be its average over the particles. A *condensate* is `u^N`,
all particles in the one state `u`. `<A>_u = <u|A|u>`.

The definition that does the work: **draw the two particles with replacement.** For a cost
`f(P) = tr(K P tensor P)`, `K = sum_k A_k tensor A_k`, that is `f = sum_k <A_k>^2`:

    without replacement:  average over pairs i != j  =  tr(K G^(2))
    with replacement:     average over all pairs i,j =  sum_k < Abar_k^2 >_G .

## Theorem 1 (the roof lies between the two urns)

**Statement** (`proved here`). Let `f = sum_k <A_k>^2`. For every `N`-boson state `G` of density `rho`

    R_f(rho) <= sum_k < Abar_k^2 >_G ,        and       min_G tr(K G^(2)) <= R_f(rho).

Drawn without replacement, the best bosons are at or below the roof; drawn with replacement, no
bosons get below it.

**Corollary: the gap** (`proved here`). Put `S = sum_k A_k^2`. The `N` diagonal pairs `i = j`
contribute `tr(S rho)`, the same for every `G`, so with replacement `= (1/N) tr(S rho) + (1-1/N)`
without. Hence

    0 <= R_f(rho) - L_N <= ( tr(S rho) - R_f(rho) ) / (N-1),

and the numerator is the largest mean variance `E sum_k Var_Psi(A_k)` of an ensemble of `rho`.
No dimension, no `lambda_min(rho)`, no unspecified constant.

**Proof.** *Second inequality.* A mixture of condensates `sum_i p_i (u_i u_i^*)^N` with
`sum_i p_i u_i u_i^* = rho` has energy `sum_i p_i f(u_i)`. Take the best ensemble.

*First inequality.* `R_f` is convex and lower semicontinuous, so `R_f(rho)` is the supremum of
`tr(W rho)` over Hermitian `W` with `<W>_u <= f(u)` for all unit `u`. Fix such a `W`. It is enough that
`H = sum_k Abar_k^2 - Wbar >= 0`, since the expectation of `Wbar` in `G` is `tr(W rho)`.
Let `H Psi = b Psi` with `b` the lowest eigenvalue, and let `u^N` be the condensate nearest to `Psi`:
`c = |<u^N|Psi>|` is maximal (it is not zero, condensates span the symmetric space; choose the phase
of `Psi` so that `<u^N|Psi> = c`). Write `[X] = <u^N|X|Psi>/c`. Move `u`.

1. *First order.* Moving `u` towards any `v` orthogonal to `u` changes nothing at first order, so
   `<v u^(N-1)|Psi> = 0`. Therefore `[Bbar] = <B>_u` for every one-body `B`.
2. *Second order.* Rotate every particle by `e^{-itA/N}`. The overlap becomes
   `<u^N| e^{itAbar} |Psi> = c (1 + it<A>_u - t^2 [Abar^2]/2 + ...)`, of squared modulus
   `c^2 (1 + t^2 (<A>_u^2 - Re[Abar^2]) + ...)`. It cannot exceed `c^2`, so `Re[Abar^2] >= <A>_u^2`.

So `b = Re[H] >= sum_k <A_k>_u^2 - <W>_u >= 0`. QED

**The idea in a sentence.** At the nearest condensate the one-body field is seen exactly and a square
is seen as at least its classical value, because a rotation cannot bring the condensate any nearer.

The density constraint costs nothing: `W` is a one-body field, and step 1 is exact for those.
No rounding and no repair of the covariance is needed.

**Every degree-two cost is covered** (`proved here`). On pure states `tr(P^2) = 1`, that is
`sum_a <T_a>^2 = 1` for an orthonormal basis `T_a` of the Hermitian matrices. The form
`X -> tr(K X tensor X)` diagonalises as `sum_j kappa_j <B_j>^2` in some such basis; adding `c`
times the identity above with `c >= -min kappa_j` gives `f + c` as a sum of squares. The shift
adds the same `c` to the roof and to `L_N`, since the swap is 1 on bosons. The variance
numerator does depend on the choice of squares, so choose it well.

**On the circle.** Every degree-two cost on the circle is, for a suitable axis `x`,
`a x^2 + (affine)`, `a >= 0`, and its roof in the disc is `a x_0^2 + (affine)`, the ensemble being the
chord `x = x_0`. So take `f = x^2 = <X>^2`, `S = 1`, and the theorem reads

    x_0^2 <= < Xbar^2 >_G ,        0 <= x_0^2 - L_N <= (1 - x_0^2)/(N-1).

The first is Cauchy-Schwarz here. On the diameter `(x_0, 0)` the least value of `<Xbar^2>` is
explicit (`proved here`): the polygon through the points `(x, x^2)`, `x = -1, -1+2/N, ..., 1`, evaluated at `x_0`,
since these `x` are the eigenvalues of `Xbar` and a mixture of two neighbouring Dicke states along `x`
attains it. The roof is the parabola below all these polygons, at distance at most `1/N^2`.
A warning for real bosons: `x^2 + z^2` is the constant 1 on the circle, but the real `N`-boson state
`(|y+>^N + |y->^N)/sqrt2` has density `I/2` and `<Xbar^2 + Zbar^2> = 2/N`. Real bosons see the qubit
roof of the squares one writes down, so write the cost with one square, as above.

**The surprise: the tangle.** For two qubits the squared concurrence is a sum of nine squares,
`C(psi)^2 = ( sum_{i,j=1..3} <sigma_i tensor sigma_j>^2 - 1 )/2`, with `S = 9 I`.
(Schmidt form: `1 + 2 s^2` for `s` the concurrence, and the sum is invariant under local rotations.)
The roof of `C^2` is Wootters' `C(rho)^2` (arXiv:quant-ph/9709029, opened: his best ensemble has all concurrences equal to `C(rho)`, and Jensen does the rest). So any `N` bosonic pairs
of density `rho` satisfy

    sum_{ij} < ( mean of sigma_i tensor sigma_j over the pairs )^2 >  >=  1 + 2 C(rho)^2 ,

and the level of `C^2` is within `(4 - C(rho)^2)/(N-1)` of `C(rho)^2`.

**Sharp.**
- Gap: `f = <Z>^2`, `rho = I/2`, `N` even. `N/2` up and `N/2` down balls: with replacement 0, which is
  the roof; without, `-1/(N-1)`. The corollary gives exactly `(1-0)/(N-1)`.
- First inequality: equality in the same example.
- At a pure `rho = uu^*` the only `G` is the condensate, and there `L_N = R_f`.

## Theorem 2 (the other sign: Fisher information)

**Statement** (`proved here`, given Yu's theorem). For every `N`-boson state of density `rho`, `N >= 2`,

    < Abar^2 >_G  <=  tr(A^2 rho) - (1 - 2/N) F(rho,A)/4 ,

`F` the quantum Fisher information, and some `G` has `<Abar^2>_G >= tr(A^2 rho) - F/4`.

**Proof.** Same `u`, but push by `e^{tA/N}` instead of rotating. The overlap divided by the norm of the pushed
condensate is `c (1 + t^2 ( Re[Abar^2] - <A>_u^2 )/2 - t^2 Var_u(A)/N + ...)` in modulus, so
`Re[Abar^2] <= <A>_u^2 + 2 Var_u(A)/N = (1-2/N)<A>_u^2 + (2/N)<A^2>_u`. With `W` above the right side
for all `u`, the lowest eigenvalue of `Wbar - Abar^2` is nonnegative as before; optimising `W` gives
`(1-2/N) C + (2/N) tr(A^2 rho)`, `C` the largest `E <A>^2`. Yu: `C = tr(A^2 rho) - F/4`.
A mixture of condensates gives at least `C`. QED

**The idea in a sentence.** The nearest condensate traps the weak value of `Abar^2` in the window
`[ <A>_u^2 , <A>_u^2 + 2 Var_u(A)/N ]`: rotations give the left end, imaginary time the right.
**Sharp**: not known to be. In the tests the maximum lay strictly below the bound; at a pure `rho` the truth is
`<A>^2 + Var/N` and the bound has `2 Var/N`.
**On the circle**: `F` for `A = X` at `(x_0, z_0)` is `4 z_0^2`, the bound `1 - (1-2/N) z_0^2`.

## Degree k and the entropy

- **Degree `k`** (`sketch`): `L_N >= R_f - O(1/N)` by the same proof. The field has no component with two or
  more particles out of `u`, and Cauchy's estimate for `h -> <(u+hv)^N|Psi>`, bounded by
  `c(1+|h|^2)^(N/2)`, on `|h| = N^(-1/2)` makes the amplitude with `j` particles out `O(c N^(-j/2))`; `j = 1` vanishes, so `j = 2` leads.
- **Entropy**: it is not a polynomial and the rate changes to `log N / N` for every fixed entangled state (node `bo-rate`, Statement 1, cited from its
  statement, not rederived); nothing here improves that.
- **All convex functions at once** (`guess`, supported by the numerics below): for convex `phi_k`,
  `sum_k < phi_k(Abar_k) >_G >= roof of sum_k phi_k(<A_k>)`. For one `k` it is Jensen plus an ensemble
  with constant `<A>`. If true, it is the natural form of Theorem 1.

## Known before

- The nearest-condensate argument for the unconstrained maximum is Jeronimo, Wu, Xu, arXiv:2608.02590, Lemma 3.3 and
  Prop. 3.5 (opened): they bound the amplitude with two particles out by `c/(N-1)` and get `tau(M)/(N-1)`.
  New to these notes: moving by `e^{itA}` instead, which gives a one-sided inequality with no error term
  for squares, and the with-replacement form. I have not searched for either elsewhere.
- Here, `nodes/bo-twobody.tex` has the gap `t(K)/(N-1)` at fixed density, by duality and the same lemma. The corollary replaces `t(K)` by a variance that
  depends on `rho`. Neither bound is claimed to imply the other.
- The urn value `-1/(N-1)` is classical; see `nodes/bo-gap.tex` for its sources.
- That the roof of the variance is `F/4`: Yu, arXiv:1302.5311 (abstract read today, proof not). The
  concave roof of the variance: Toth and Petz, arXiv:1109.2831 (from the index line in `refs/README.md`).

## Checked how

Scripts in `scratch/book-bosons/` (floating point, seeds fixed in the scripts).
- `test.py`: `lambda_min(sum Abar_k^2 - Wbar) - min_u(sum <A_k>_u^2 - <W>_u) >= 0` in 12 random cases for each of
  `r = 2` (`N = 2..6`) and `r = 3, 4` (`N = 2..4`); smallest slack `0.0010`. Step 1 to `3e-8` and both ends of the
  window on 60 random vectors, `N = 2..6`.
- `sdp.py qubit`: least `sum <Abar_k^2>` over all `G` in the Dicke basis, `N = 2..6`, for `<Z>^2` at `I/2` and three random
  triples of squares at random `rho`, against the closed-form qubit roof: all 20 inside `[R, R + (tr S rho - R)/N]`.
  `<Z>^2` gives `0, 1/9, 0, 1/25, 0`.
- `sdp.py pair`: the nine squares, four full-rank two-qubit `rho`, `N = 2, 3`, against Wootters' formula: all inside.
  The solver warned of reduced accuracy once here and once in the qubit run.
- `rank2.py`: the same for four random rank-two `rho`, on the support, `N = 2..6`: all 20 inside. The upper end is close
  (for example roof 1.3082, computed 2.5822, upper end 2.5902 at `N = 6`).
- `sdp.py fisher`: Theorem 2 for three random pairs `(A, rho)`, `N = 2, 3, 4`: all hold.

- `convex.py`, `adv.py`: the convex-function guess, as an operator inequality with a random field `W`: 2384 random cases
  (`r = 2, 3`; exponential, smoothed absolute value, smoothed hinge, quartic) and 212 local searches for a violation (qubit,
  smoothed hinge, two or three functions, `N = 2..6`). Smallest slack `-6e-11`, which is zero at this accuracy. Evidence, not proof.

## Rejected formulations

- *Measure all but one particle.* It keeps the density exactly and gives a primal ensemble, but the
  error is an estimate of how well the outcome predicts the last particle. Measuring the others in the eigenbasis of `A` fails outright:
  in the balanced urn the other `N-1` colours reveal the last one, so the ensemble costs 1 and the roof is 0.
- *Normal order against antinormal order.* One commutator, but the Husimi law has density
  `(N rho + I)/(N+r)`, not `rho`, and the constant acquires the dimension. The with-replacement energy is the right middle ordering: it is on the correct side with no commutator.
- *The two-out amplitude bound* `c/(N-1)`, applied to `sum_k A_k tensor A_k`. It gives the same corollary, but
  the exact inequality of Theorem 1 is then hidden inside a calculation.

## Loose ends

- A primal proof: from `G`, construct the ensemble that beats `sum <Abar_k^2>`. Duality says it exists; I have no recipe.
- The convex-function guess above. The proof here uses only second derivatives, so it does not reach it.
- Which way of writing `f + c` as squares minimises `tr(S rho)`: a small semidefinite programme, not looked at.
