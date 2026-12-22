# Only squares: which convex functions respect the roof

Notes, 22 December 2026. Nothing here is an accepted node. Marks: `proved here`, `numerical`, `guess`.
Notation as in `bosons.md`: `G` is a state of `N` bosons of density `rho`, `Abar = (A_1 + ... + A_N)/N`,
`<A>_u = <u|A|u>`, and `R_f` is the convex roof of `f`.

The guess of `bosons.md` was: for all convex `phi_k`, with `f = sum_k phi_k(<A_k>)`,

    sum_k < phi_k(Abar_k) >_G  >=  R_f(rho).                                      (J)

It is **false**. Theorem 1 breaks it with two bosons and `|x|`. Theorem 2 says that nothing but the square survives
all `N`: also `x^4`, `e^x` and `|x|^3` fail. So Theorem 1 of `bosons.md` is already the full truth on the qubit.

## Theorem 1 (two bosons and the modulus)

**Statement** (`proved here`). Let `t >= 1` and `f = |<tX+Y>| + |<tX-Y>| + |<tX+Z>| + |<tX-Z>|`. Then `f >= 2` on every pure
qubit state, so its roof is at least 2. The two-boson state `G = (|+-> + |-+>)/sqrt2` has `sum_k <|Abar_k|>_G = 4/sqrt(1+t^2)`.

So (J) fails for `t^2 > 3`, and the ratio of the two sides can be made as large as one likes.

**Proof.** Let `(x,y,z)` be the Bloch vector of `u`. Then `f/2 = max(t|x|,|y|) + max(t|x|,|z|)`, and the square of this is at least
`y^2 + z^2 + 2 t^2 x^2 >= 1`. For the bosons: `Xbar G = 0` and `<Ybar^2> = <Zbar^2> = 1`, so `<Abar_k^2> = 1`
for each `k`. The eigenvalues of `Abar_k` are `0, s, -s` with `s = sqrt(1+t^2)`, so `|Abar_k| = Abar_k^2/s`, of mean `1/s`. QED

**The idea in a sentence.** The balanced pair has `Xbar = 0` sharply; turn the axis by a small angle `e`, and the pair answers
"not 0" with probability `sin^2 e`, while a unit vector orthogonal to `x` moves by order `e`.

**Sharp.** The density is `I/2` and the poles `±y` have `f = 2`, so the roof is exactly 2. One boson cannot
fail (Jensen for each member of an ensemble). On the complex qubit two observables cannot fail (`balanced.md`). Three can:
`3|x| + |cx+sy| + |cx+sz|` with `c = cos e`, `s = sin e` is at least `s`, and the pair gives `2 s^2 < s` for `s < 1/2`.

**Every even `N`** (`proved here`). Take the state with `Xbar = 0`. Its density is `I/2`. The eigenvalues of `Abar_k` are `s m/j`, `j = N/2`,
`m` an integer, so `|m| <= m^2`, and `<J_y^2> = <J_z^2> = j(j+1)/2` gives `sum_k <|Abar_k|>_G <= (N+2)/sqrt(1+t^2)`, below 2 for large `t`.

**On the circle.** `G = (|00> - |11>)/sqrt2` is real. For the two real observables `tX ± Z` the cost is `2 max(t|x|,|z|) >= 2t/sqrt(1+t^2)`
on the circle, and `G` gives `2/sqrt(1+t^2)`. The ratio is `t`. (With real states (J) already fails for two squares, see `bosons.md`.)

## Theorem 2 (only squares)

**Statement** (`proved here`; the numbers below agree). Let `phi` be convex on the line and grow at most exponentially. If (J) holds with all
`phi_k = phi`, for all `N` and all finite families of qubit observables, then `phi(x) = p x^2 + q x + r` with `p >= 0`.

The converse is Theorem 1 of `bosons.md`, in every dimension.

**Proof.** *Smoothing.* (J) passes to averages of translates of `phi` (shift the `A_k` by constants) and to limits. So let `phi` be smooth. Fix `a` with
`b = phi''(a) > 0`, and put `c = phi'''(a)`, `d = phi''''(a)`. I show that (J) forces `3 b d >= 4 c^2`.

*The family.* Let `N = 2j`, `P = J_x`, `Y = J_y/j`, `Z = J_z/j`, and let `Y_1 = Y`, `Y_2`, `Y_3` be the components along three axes at 120 degrees in the `(y,z)`
plane. For small `h > 0` take the twelve terms

    phi(a + h(Y+P)) + phi(a + h(Y-P)) + 2 phi(a - hY) + 2 sum_{i=2,3} [ phi(a + h Y_i) + phi(a - h Y_i) ].

*Unit vectors.* `P` is the number `jx`. By convexity the first two terms are at least `2 phi(a+hy)`, so `f` is at least `F = 2 sum_i [phi(a+hy_i) + phi(a-hy_i)]`. On the circle
`y^2+z^2 = 1` the odd orders of `F` cancel, and `sum y_i^2 = 3/2`, `sum y_i^4 = 9/8` are constant, so `F = const + o(h^4)` there. As `j -> infinity`, `min f` tends to the
minimum of `F` on the circle: at a minimiser `f` is bounded, and `phi` is convex and not affine, so `jx` stays bounded and `x -> 0`; and `f >= F`.

*Bosons.* On states with a few units of `P` the spin becomes a particle on a circle: `P -> p = -i d/dtheta`, `Y -> C = cos theta`, `Z -> sin theta`. The terms without `P`
add up to `F` again. What the bosons pay above `F` is `D = phi(a+h(C+p)) + phi(a+h(C-p)) - 2 phi(a+hC)`. Expand, using
`(C+p)^3 + (C-p)^3 - 2C^3 = 2(Cp^2 + pCp + p^2 C) = 6pCp + 2C`:

    D = b h^2 p^2 + (c h^3/3)(3pCp + C) + (d h^4/24)[ (C+p)^4 + (C-p)^4 - 2C^4 ] + ...

Take the wave function `1 + h k C`, normalised. The three terms have means `b k^2/2`, `c k/3`, `d/24` times `h^4`, up to `o(h^4)`; the last
because `||(C ± p)^2 1||^2 = <C^4> + <sin^2>`. With `k = -c/(3b)` the total is

    h^4 ( d/24 - c^2/(18 b) ) ,

which is negative if `3bd < 4c^2`. Fix such a small `h`, then take `j` large: the bosons are below `min f`, hence below the roof. This contradicts (J).

*The end.* So `3 phi'' phi'''' >= 4 (phi''')^2` where `phi'' > 0`. This says exactly that `g = (phi'')^(-1/3)` is concave there. At a finite end of an interval of positivity `phi'' -> 0`, so
`g -> infinity`, which a concave function cannot do. So `phi'' > 0` on the whole line or nowhere, and a positive concave function on the whole line is constant. QED

*The two limits* (text of the second referee, `reviews/book-notes-r2.md`, G1). Take `j` an integer, `S_j = P ± Y`, `S = p ± C`. (i) In the eigenbasis of `P` the matrix of `S_j` is tridiagonal and its entries converge, so all moments of
`S_j` in a fixed state on `|m| ≤ 1` converge to those of `S`. The off-diagonal entries of `Y` are at most `λ/2`, `λ = 1 + 1/(2j)`. Comparing the exponential
series entry by entry, `<e^{κS_j}>` is at most a constant times the largest entry, `|m|,|m'| ≤ 1`, of `e^{|κ|(p+λC)}` or of its mirror image `p → −p`. This is finite, uniformly in `j`: `p + λC` is `p` conjugated by
`e^{−iλ sin θ}`, whose Fourier coefficients fall faster than any exponential. So the distributions of `S_j` converge weakly with all
exponential moments, and `<φ(a+hS_j)> → <φ(a+hS)>` for every continuous `φ` of exponential growth. For the terms in `Y_i` alone, which are bounded, this is immediate.
(ii) Let `μ_h` be the distribution of `S` in the state `1 + hkC`, normalised. Its exponential moments are bounded uniformly for small `h`. On `|s| ≤ 1/h` Taylor's
formula to fourth order has error at most `const·h⁵|s|⁵`; the part `|s| > 1/h` contributes less than any power of `h`. So
`<φ(a+hS)> = Σ_{i≤4} φ^{(i)}(a) h^i <S^i>/i! + O(h⁵)`, and the moments are those computed above.

**The idea in a sentence.** The unit vectors see a flat valley, `p = 0` with `theta` free; the bosons see in it the small potential `(c h^3/3) cos theta`, left over because `cos theta` and `p` do not commute, and
a particle on a circle always gains energy from a potential of mean zero.

**What it says for degree `k`.** `x^4` fails. So for a cost of degree four, drawing four particles with replacement does *not* put the bosons above the roof. The neat statement about two urns belongs to degree two.
What remains is the two-sided `O(1/N)` of `bosons.md`, sketched there.

**Sharp.** The number `4/3` is what this family gives; I do not claim it is the best. Any number above 1 would do for the last step. `e^x` has `phi'' phi'''' = (phi''')^2`, so it fails, but narrowly.

**On the circle.** The proof uses all three axes: `y^2 + z^2` constant is what makes the valley flat.

## Theorem 3 (what is true: one ensemble for all squares)

**Statement** (`proved here`, given Theorem 1 of `bosons.md`). For every `N`-boson state `G` of density `rho` there is one
ensemble of `rho` with `E <A>_Psi^2 <= <Abar^2>_G` for all Hermitian `A` at once.

**Proof.** Let `q_G(A) = <Abar^2>_G`. The quadratic forms `A -> E <A>_Psi^2 + (nonnegative form)`, over all ensembles, are a closed convex set.
If `q_G` were outside it, a linear functional would separate them. It must be nonnegative on nonnegative forms, so
it is `q -> sum_k q(A_k)`, and `sum_k <Abar_k^2>_G < min E sum_k <A_k>_Psi^2`, against Theorem 1 there. QED

**For two bosons the ensemble is a coin toss** (`proved here`). Every pure state of two bosons is `G = sum_i sqrt(l_i) e_i e_i` in a
suitable orthonormal basis (Takagi), and `rho = diag(l)`. Toss signs: `Psi = sum_i ± sqrt(l_i) e_i`. Then with `A_ij = R_ij + i I_ij`

    <Abar^2>_G - E<A>_Psi^2 = Var_l(A_ii) + sum_{i<j} [ I_ij^2 (sqrt l_i - sqrt l_j)^2/2 + R_ij^2 ( (sqrt l_i + sqrt l_j)^2/2 - 4 l_i l_j ) ],

`Var_l` the variance of the diagonal under the weights `l`. All terms are nonnegative: the last bracket is at least `2p - 4p^2` with `p = sqrt(l_i l_j) <= 1/2`.
This is the primal proof that `bosons.md` asks for, for `N = 2` (mix the ensembles if `G` is mixed). For `N >= 3` I have no recipe.

**On the circle.** `rho = diag(l_1,l_2)`, `Psi = (sqrt l_1, ± sqrt l_2)`: the chord perpendicular to the axis of `rho`.

## Theorem 4 (at fixed N more can survive)

**Statement** (`proved here`). Two bosons on a qubit with density `I/2`: (J) holds whenever all `phi_k` and `phi_k''` are convex.

This is the setting of Theorem 1, so there the condition on `phi''` makes the difference. By Theorem 2 it cannot suffice for all `N`.

**Proof.** Replace the ensemble of Theorem 3 by the even mixture of itself and its antipodes (Bloch vector `v -> -v`). The density is still `I/2`
and the second moments of `v` are the same. Write `A = a + b n.sigma`, `Y = n.v`, and let `g(y) = [phi(a+by) + phi(a-by)]/2`. Then `g''` is
even and convex, so it grows with `|y|`. Hence `g'(y)/y` grows for `y > 0`, that is, `g` is a convex function of `y^2`, and `g(y) <= (1-y^2) g(0) + y^2 g(1)` on
`[-1,1]`. So `E phi(<A>) = E g(Y) <= g(0) + E Y^2 (g(1)-g(0))`. The average of `n.sigma` over the bosons has eigenvalues `-1, 0, 1` and mean zero, so
`<phi(Abar)>_G = g(0) + M (g(1)-g(0))`, with `M` its second moment. Finally `E Y^2 <= M` and `g(1) >= g(0)`. QED

## Known before

Theorem 1 of `bosons.md` is used as proved there. The Takagi form of a symmetric matrix is classical, and so is the limit of a large spin near `J_x = 0` as a particle on a circle (recalled, not checked).
I made no search for (J) or for its failure elsewhere.

## Checked how

Scripts in `scratch/book-urns/`, floating point. In all of them "violation" is `min f` over unit vectors minus the lowest eigenvalue of the sum of operators; positive means (J) fails.
The minimum over unit vectors is taken on a grid.
- `cx.py`: Theorem 1 at `t = 1.5, 2, 3, 10`: bosons `2.2188, 1.7889, 1.2649, 0.3980`, least `f` over 400000 points `2`. `even.py`: `N = 2, 4, 6, 10` at `t = N/2+1`, below the stated bound and below 2.
- `only.py`, Theorem 2, the family above. Particle on a circle, violation divided by `h^4`, at `h = 0.05`, against `(4c^2/b - 3d)/72`: `x^4` at `a = 1`: `1.6640` against `1.6667`; `e^x`: `0.0139` against `0.0139`;
  `|x|^3` at 1: `0.3336` against `0.3333`; `cosh` at 2: `0.0375` against `0.0375`.
  Actual bosons, `h = 0.8`: `x^4`, `N = 328`: `36.6937` against `min f = 36.8832`; `|x|^3`, `N = 556`: `23.4576` against `23.5200`.
  `only2.py`: over a coarse grid of `h` and tilt, `x^4` first fails at `N = 80` (not at 40 or 60).
  `expo.py`: `e^x`, `h = 0.8`: no failure at `N = 800`; at `N = 2000` the bosons have `13.99498` against `min f = 13.99804`. (`J_x` cut at `|m| <= 20` and `26`, same digits. The `exp`
  part of `only2.py`, and the `exp` and `cosh` finite-`N` lines of `only.py`, are spoiled by rounding, truncation or too small an `N`, and are not used.)
- `cubic.py`: an earlier family with squares and the cubic hinge `(x)_+^3`, `N = 240`: bosons `21.1668`, `min f = 21.3120`.
- `two.py`: the identity in Theorem 3 to `3e-15` for 400 random cases, `r = 2..5`.
- `signs.py`, `signs2.py`: for `N = 2` the coin toss gave no violation for the cubic hinge, `(x-c)^4` and exponentials (`r = 2, 3, 4`, random and local searches; for the qubit cubic hinge also a grid). It fails for
  `(x-c)_+^p`, `p = 2, 2.5, 2.8`.
- `seesaw.py`: a search over `G`, directions and weights on the qubit. It finds violations for hinges and squared hinges, and none for cubic hinges at `N = 2, 3, 4, 6, 10`. **A warning**: this looked like
  good evidence that convex `phi''` suffices, and it is false. The failures for smooth `phi` that I found need `N` in the tens or hundreds. The 2600 passed tests of `bosons.md` had `N <= 6`.

## Rejected formulations

- *(J) for all convex functions, or jointly convex ones.* False, Theorems 1 and 2.
- *(J) when `phi''` is convex.* My first repair: a sharp `Xbar` and a small tilt show that `phi'''' >= 0` is needed, and small `N` agrees. False by Theorem 2.
- *Taking a particle away.* For one `A` the average over `N-1` of the particles is spread more than the average over `N`. So energies fall when a state can be extended to more bosons, and
  for those that extend for ever (J) is trivial. The states that break (J) do not extend, and the step says nothing about them.

## Loose ends

- For fixed `N`, which `phi` satisfy (J)? For `N = 2` a natural guess is: `phi` and `phi''` convex, with the coin toss as the ensemble. Proved only at density `I/2` on the qubit.
- The error in (J) for a fixed smooth `phi` and observables of norm 1. In the family above the observables have norm of order `N`, so nothing here excludes a good bound.
- The growth hypothesis in Theorem 2, and the two limits written out with all constants if this is to become a node.
