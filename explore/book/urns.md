# Jensen fails for bosons, and what is left of it

Notes, 22 December 2026. Nothing here is an accepted node. Marks: `proved here`, `numerical`, `guess`.
Notation as in `bosons.md`: `G` is a state of `N` bosons of density `rho`, `Abar = (A_1 + ... + A_N)/N`,
`<A>_u = <u|A|u>`, and `R_f` is the convex roof of `f`.

The guess of `bosons.md` was: for all convex `phi_k`, with `f = sum_k phi_k(<A_k>)`,

    sum_k < phi_k(Abar_k) >_G  >=  R_f(rho).                                      (J)

It is **false**, already for two bosons on a qubit and `phi(x) = |x|`. It can hold for all `N` only if `phi''` is
convex as well as `phi`. Whether that is enough is the open question.

## Theorem 1 (the counterexample)

**Statement** (`proved here`). Let `t >= 1` and `f = |<tX+Y>| + |<tX-Y>| + |<tX+Z>| + |<tX-Z>|`. Then `f >= 2` on every pure
qubit state, so its roof is at least 2. The two-boson state `G = (|+-> + |-+>)/sqrt2` has `sum_k <|Abar_k|>_G = 4/sqrt(1+t^2)`.

So (J) fails for `t^2 > 3`, and the ratio of the two sides can be made as large as one likes.

**Proof.** Let `(x,y,z)` be the Bloch vector of `u`. Then `f/2 = max(t|x|,|y|) + max(t|x|,|z|)`, and the square of this is at least
`y^2 + z^2 + 2 t^2 x^2 >= 1`. For the bosons: `Xbar G = 0` and `<Ybar^2> = <Zbar^2> = 1`, so `<Abar_k^2> = 1`
for each `k`. The eigenvalues of `Abar_k` are `0, s, -s` with `s = sqrt(1+t^2)`, so `|Abar_k| = Abar_k^2/s`, of mean `1/s`. QED

**The idea in a sentence.** The balanced pair has `Xbar = 0` sharply; turn the axis by a small angle `e`, and the pair answers
"not 0" with probability `sin^2 e`, while a unit vector orthogonal to `x` moves by order `e`.

**Sharp.** The density is `I/2` and the poles `±y` have `f = 2`, so the roof is exactly 2. One boson cannot
fail (Jensen for each member of an ensemble). On the qubit two observables cannot fail either (`balanced.md`), so
some third observable is needed; I use four for symmetry. Three also do: `3|x| + |cx+sy| + |cx+sz|` with `c = cos e`, `s = sin e` is at
least `s`, and the pair gives `2 s^2`, which is less for `s < 1/2`.

**Every even `N`** (`proved here`). Take the state with `Xbar = 0`. Its density is `I/2`. The eigenvalues of `Abar_k` are `s m/j`, `j = N/2`,
`m` an integer, so `|m| <= m^2`, and `<J_y^2> = <J_z^2> = j(j+1)/2` gives

    sum_k < |Abar_k| >_G  <=  (N+2)/sqrt(1+t^2) ,

which is below 2 once `1 + t^2 > (N/2+1)^2`. No finite `N` saves the guess.

**On the circle.** `G = (|00> - |11>)/sqrt2` is real. For the two real observables `tX ± Z` the cost is `2 max(t|x|,|z|) >= 2t/sqrt(1+t^2)`
on the circle, and `G` gives `2/sqrt(1+t^2)`. The ratio is `t`. (On the circle (J) already fails for two squares, see `bosons.md`.)

## Theorem 2 (the fourth derivative must be nonnegative)

**Statement** (`proved here`). Let `phi` be convex and four times differentiable with continuous derivatives on the line. If (J) holds
with all `phi_k = phi`, for all `N` and all finite families of qubit observables, then `phi'''' >= 0`.

**Proof.** Suppose `phi''''(a) < 0`. If `phi''(a)` were 0, `phi''` would have its minimum 0 at `a`, and `phi''''(a) >= 0`. So `phi''(a) > 0`.
Take `N = 2j` even, `G` the state with `Xbar = 0`, a step `h > 0`, and the observables

    a + jh (cos e X ± sin e Y),   a + jh (cos e X ± sin e Z),   and L copies of a + jh X.

Subtract the affine part of `phi` at `a`; it adds the same to both sides. So let `phi(a) = phi'(a) = 0`.
- *Bosons.* The averages have eigenvalues `a + hm`. The copies cost 0. In each other term `m = ±1` has probability `e^2 j(j+1)/4` each,
  up to `O(e^4)`, and larger `|m|` has `O(e^4)`. The total is `e^2 j(j+1) [phi(a+h) + phi(a-h)] + O(e^4)`.
- *Unit vectors.* The copies cost at least `L k x^2` for some `k > 0`, since `phi''(a) > 0` and `phi` is convex. For `L` large this absorbs all terms in `x^3`
  and `|x| e^2`. What is left is `e^2 j^2 h^2 phi''(a) (y^2+z^2)`, so `f >= e^2 j^2 h^2 phi''(a) - O(e^4)` everywhere.

Let `e -> 0`. Then (J) forces, before subtracting,

    (1 + 1/j) [ phi(a+h) + phi(a-h) - 2 phi(a) ]  >=  h^2 phi''(a).

Let `j -> infinity`, then expand in `h`: the first surviving term is `h^4 phi''''(a)/12`, so `phi''''(a) >= 0`. QED

**The idea in a sentence.** At a sharp value of one average the bosons see a second difference of `phi` where the
condensates see its second derivative.

**What it kills and what it leaves.** Killed: `|x|`, the hinge `(x)_+`, `(x)_+^2`, `sqrt(1+x^2)`, `log(1+e^x)`, `|x|^p` for `1 <= p < 2` and `2 < p < 3`
(for the nonsmooth ones use the displayed inequality at a suitable `a`). Left: `x^2`, `e^x`, `|x|^p` for `p >= 3`, even powers, `(x)_+^3`.
The proof uses observables of any size. For one fixed `phi` on a bounded interval that contains all spectra it does not apply.

## Theorem 3 (what is true: one ensemble for all squares)

**Statement** (`proved here`, given Theorem 1 of `bosons.md`). For every `N`-boson state `G` of density `rho` there is one
ensemble of `rho` with `E <A>_Psi^2 <= <Abar^2>_G` for all Hermitian `A` at once.

So (J) holds for every convex quadratic function of any number of averages, jointly, with an ensemble that does not depend on the function.

**Proof.** Let `q_G(A) = <Abar^2>_G`. The quadratic forms `A -> E <A>_Psi^2 + (nonnegative form)`, over all ensembles, are a closed convex set.
If `q_G` were outside it, a linear functional would separate them. It must be nonnegative on nonnegative forms, so
it is `q -> sum_k q(A_k)`, and `sum_k <Abar_k^2>_G < min E sum_k <A_k>_Psi^2`, against Theorem 1 there. QED

**For two bosons the ensemble is a coin toss** (`proved here`). Every pure state of two bosons is `G = sum_i sqrt(l_i) e_i e_i` in a
suitable orthonormal basis (Takagi; `rho = diag(l)`). Toss signs: `Psi = sum_i ± sqrt(l_i) e_i`. Then with `A_ij = R_ij + i I_ij`

    <Abar^2>_G - E<A>_Psi^2 = Var_l(A_ii) + sum_{i<j} [ I_ij^2 (sqrt l_i - sqrt l_j)^2/2 + R_ij^2 ( (sqrt l_i + sqrt l_j)^2/2 - 4 l_i l_j ) ],

`Var_l` the variance of the diagonal under the weights `l`. All terms are nonnegative: the last bracket is at least `2p - 4p^2` with `p = sqrt(l_i l_j) <= 1/2`. This proves Theorem 1 of
`bosons.md` for `N = 2` by exhibiting the ensemble (mix the ensembles if `G` is mixed), without duality.
It is the primal proof asked for there, for `N = 2` only. For `N >= 3` I have no recipe.

**On the circle.** `rho = diag(l_1,l_2)`, `Psi = (sqrt l_1, ± sqrt l_2)`: the chord perpendicular to the axis of `rho`.

## Theorem 4 (the smallest case where the new condition suffices)

**Statement** (`proved here`). Two bosons on a qubit with density `I/2`: (J) holds whenever all `phi_k` and `phi_k''` are convex.

This is the setting of Theorem 1, so there the condition on `phi''` is what makes the difference.

**Proof.** Take the ensemble of Theorem 3 and replace it by the even mixture of itself and its antipodes (Bloch vector `v -> -v`). The density is still `I/2`
and the second moments of `v` are the same. Write `A = a + b n.sigma`, `Y = n.v`, and let `g(y) = [phi(a+by) + phi(a-by)]/2`. Then `g` is even and `g''` is
even and convex, so it grows with `|y|`. Hence `g'(y)/y` grows for `y > 0`, that is, `g` is a convex function of `y^2`, and `g(y) <= (1-y^2) g(0) + y^2 g(1)` on
`[-1,1]`. Now `E phi(<A>) = E g(Y) <= g(0) + E Y^2 (g(1)-g(0))`. The average of `n.sigma` over the bosons has eigenvalues `-1, 0, 1` and mean zero, so
`<phi(Abar)>_G = g(0) + M (g(1)-g(0))`, with `M` its second moment. Finally `E Y^2 <= M` and `g(1) >= g(0)`. QED

## The open question

**Guess.** (J) holds, for all `N` and all dimensions, whenever every `phi_k` and `phi_k''` is convex.

Equivalently (by the separation argument of Theorem 3): every `G` has one ensemble of its density with
`E phi(<A>_Psi) <= <phi(Abar)>_G` for all `A` and all such `phi`. Up to limits these `phi` are sums, with nonnegative weights, of affine functions,
`x^2`, `(x-c)_+^3` and `(c-x)_+^3`. So only squares and cubic hinges need to be tested.

- *Degree `k`, drawing `k` with replacement.* The guess contains `phi(x) = x^k`, `k` even: `sum_k <Abar^k> >= R_f`. By the sketch in `bosons.md`,
  the level without replacement is within `O(1/N)`. So this would be the degree-`k` form of the two urns. It is **open** for `k = 4`, except as in Theorem 4.
- *Why the old proof stops.* The nearest condensate `u^N` controls `[X] = <u^N|X|Psi>/<u^N|Psi>` only through `|[e^{itAbar}]| <= 1`. That gives the sign of `[(Abar-<A>_u)^2]`
  and not that of a fourth power. For `N = 4` on the qubit the vector with overlaps `1 - 2z^2 - z^4` along `u + z v` has `u^N` nearest at least along the real, imaginary and
  diagonal lines I checked by hand, and `[cosh(sX)]` falls below 1. So more than nearness is needed.
- *Two bosons.* The coin toss of Theorem 3 seems to work for the whole class (`numerical`, below), and for squared hinges it does not. A proof of that is the natural next step.

## Known before

Theorem 1 of `bosons.md` is used as proved there. The Takagi form of a symmetric matrix is classical. I made no search for (J) or for its failure elsewhere.

## Checked how

Scripts in `scratch/book-urns/`, floating point, fixed seeds.
- `cx.py`: Theorem 1 at `t = 1.5, 2, 3, 10`: bosons `2.2188, 1.7889, 1.2649, 0.3980`, least `f` over 400000 points `2`. `even.py`: `N = 2, 4, 6, 10` at `t = N/2+1`: below the stated
  bound and below 2.
- `smooth.py`: Theorem 2 for `sqrt(1+x^2)`, `h = 1`, 20 copies, tilts `0.02` and `0.05`: at `N = 20` the bosons are below the least `f` by `0.0033` and `0.0121`; at `N = 6` the
  (0.02) example does not violate, as the displayed inequality predicts (`(1+1/3) 0.828 > 1`).
- `two.py`: the identity in Theorem 3 to `3e-15` for 400 random cases, `r = 2..5`.
- `signs2.py`: the coin toss for `N = 2`. Qubit, a grid over `rho`, `A` and `c`: least slack `-0.045, -0.028, -0.013, 0, 0` for `(x-c)_+^p`, `p = 2, 2.5, 2.8, 3, 3.5`. For `r = 2, 3, 4`, 4000 random cases and 8 local searches
  each for the cubic hinge, `(x-c)^4` and exponentials: no violation beyond rounding.
- `seesaw.py`: search for a violation on the qubit over `G`, directions and weights at once (squares and `p`-hinges).
  SEESAW_LINE
- Why the 2600 tests of `bosons.md` missed it: `NOT EXAMINED`; the violation needs one average nearly sharp and other axes tilted slightly from it, which random choices rarely give.

## Rejected formulations

- *All convex functions.* False, Theorem 1.
- *Joint convex functions.* False, since sums are a special case. Joint convex quadratics are fine, Theorem 3.
- *Bounding `phi` below by quadratics.* `phi(Abar) >= q(Abar)` is true, but one `q` per observable has to serve all pure states at once, and this loses.
- *Taking a particle away.* For one `A` the average over `N-1` of the particles is spread more than the average over `N`. So energies fall when a state can be extended to more bosons, and
  for those that extend for ever (J) is trivial. The states that break (J) are those that do not extend, and the step says nothing about them.

## Loose ends

- The guess above; first the coin toss for `N = 2`, then `x^4` for `N = 3` or 4.
- Odd `N >= 3` in Theorem 1 (the same tilt should work at `m = 1/2`; not written out).
- How large the failure can be for Lipschitz `phi` and observables of norm 1, as a function of `N`.
