# Sticks that close to a polygon

Notes of 22 December 2026, topic `polygon`. Not a node; nothing here is accepted. Marks:
`proved here`, `numerical`, `guess`, `false (counterexample)`, `known`.

**Definition used throughout.** For `F >= 0` with `F(z psi) = |z|^2 F(psi)`,
`R_F(rho) = min E F(Psi)` over random vectors `Psi` with `E Psi Psi^dagger = rho`.

**Verdict on the seed.** The polygon formula and its random-sign proof are right, and they are
Uhlmann's (2000), not new. The step from there to the entanglement of formation is wrong as the seed
states it: random signs equalise `F(Psi)` but not `F(Psi)/|Psi|^2`. One more line repairs it
(Theorem 1b). For several forms at once, dimension two is always solvable (Theorem 2), random signs
can fail on `C^3` (numerical), and on `C^4` there is an exact counterexample.

## Theorem 1. The polygon theorem

**Statement.** Let `T` be a complex symmetric matrix, `F(psi) = |psi^T T psi|`, `rho = V V^dagger`, and
`s_1 >= s_2 >= ... >= s_r >= 0` the singular values of `V^T T V`. Then

    (a)  R_F(rho) = max(0, s_1 - s_2 - ... - s_r) =: g.
    (b)  If h is convex and increasing and tr rho = 1, the cost |psi|^2 h(F(psi)/|psi|^2)
         has roof h(g).

**Proof of (a).** A symmetric matrix has the Takagi form `V^T T V = U^T diag(s) U` with `U` unitary.
Write `Psi = V U^dagger x`. The covariance condition becomes `E x x^dagger = 1`, and
`F(Psi) = |sum_k s_k x_k^2|`.
*Lower bound.* `E |sum_k s_k x_k^2| >= E (s_1 |x_1|^2 - sum_{k>1} s_k |x_k|^2) = s_1 - s_2 - ... - s_r`.
*Attained.* Take `x_k = eps_k e^{i t_k}` with pairwise uncorrelated random signs `eps_k`. The signs
disappear from `x_k^2`, so every value of `Psi` costs `|sum_k s_k e^{2 i t_k}|`. Choose the angles so
that the sticks `s_k` close to a polygon, or, if the first is too long, point all the others against
it. What remains is `g`. QED

**Proof of (b).** Jensen with weights `|Psi|^2` (total mean 1) gives `>= h(R_F(rho)) = h(g)`. If
`g = 0`, the vectors above have `F = 0`, and the mean cost is `h(0)`. If `g > 0`, take instead `x = (y_1, i y_2, ..., i y_r)`
with `y` real and `E y y^T = 1`. Then `s_1 y_1^2 - sum_{k>1} s_k y_k^2 - g |Psi|^2 = y^T K y` with `K` real
symmetric and `tr K = g - g = 0`. A real symmetric matrix of trace zero has an orthonormal basis
`e_1, ..., e_r` with `e_j^T K e_j = 0`: the form has mean zero on the sphere, so it vanishes at some
`e_1`, and its restriction to the complement of `e_1` again has trace zero. Let `y = sqrt(r) e_j` with
probability `1/r`. Every value of `Psi` then has `F(Psi) = g |Psi|^2`. QED

If `V` has linearly independent columns, as it may always be chosen, (b) uses `r = rank rho` vectors
for `g > 0`. That is the least possible number.

**The idea in a sentence.** Squaring kills signs, so random signs give the right covariance for
nothing and leave one deterministic question: how nearly do sticks of lengths `s_k` close up?

**Two qubits.** Take `T = Y (x) Y` and `rho = V V^dagger` with `V` a `4 x r` matrix. `F` is the
concurrence, `s_k` are Wootters' four numbers, and (b) with `h(c) = h_2((1 + sqrt(1 - c^2))/2)` is
his formula for `E_F` (that this `h` is convex and increasing is his remark, not redone here). No square root of `rho` is needed. **A two-qubit state is separable exactly when
its four sticks close to a quadrilateral.** `known`

**On the circle.** For `psi = cos(t/2)|00> + sin(t/2)|11>` the cost is `F = |sin t|`. The matrix is
`T = X`, the sticks at Bloch vector `(z, x)` have `s_1 - s_2 = |x|`, so `R_F = |x|` and `E_F = h(|x|)`,
constant along the chords `x = const`. When only real vectors are allowed and `T` and `rho` are
real, the phases `e^{i t_k}` are not available. The sticks then lie on a line with fixed signs, and
the same proof gives `R_F(rho) = |tr T rho|`: `E|y^T D y| >= |tr D|`, with equality for random signs.
This is the two-rebit formula of Caves, Fuchs and Rungta. `known, reproved here`

**Sharp.**

- *Signs do not suffice for (b).* `false (counterexample)`: for a rank-two two-qubit state with
  `g = 0.249`, the two sign vectors have squared norms 1.626 and 0.374, hence normalised concurrences
  0.153 and 0.667 (`t5.py`). Uhlmann's Corollary 4 is supported in the text by the remark that the
  cost is constant on his sign preparation. As I read it that has this gap; the corollary is true.
- *How many vectors when `g = 0`.* Uhlmann (Remark a after Corollary 3) says that a proof is missing
  that his number, the next power of two, cannot be lowered. For `g > 0` it can, to `r`, by (b). For
  `g = 0`, any Hadamard matrix with at least `r` rows does. For `r = 2, 4` that is `r` vectors.
- *Rank three.* `proved here`: let `r = 3`, `s_3 > 0`, `g = 0`. **Three vectors suffice exactly when the
  triangle is degenerate, `s_1 = s_2 + s_3`; otherwise four are needed.** Proof: three vectors
  with `E x x^dagger = 1` are the columns of a unitary `W` up to scale, and cost zero says that the
  symmetric matrix `Z = W^T diag(s) W` has zero diagonal. Rephasing the three columns makes the
  three off-diagonal entries of `Z` nonnegative. Then `Z` is real with trace zero, so its
  eigenvalues are `+-s_k` with sum zero, and `s_1 = s_2 + s_3`. Conversely, if `s_1 = s_2 + s_3`, the
  real matrix `diag(s_1, -s_2, -s_3)` has trace zero, and the basis from (b) works. So a separable
  two-qubit state of rank three generally needs four product vectors
  (that some do is, I recall, in Sanpera, Tarrach and Vidal; not checked).
- *Larger rank.* `numerical`: for six stick lists with `r = 5, 6, 7` and `g = 0`, `r` vectors
  suffice (residual below `2e-15`). Rank three would then be the only exception. `guess`; I recall a
  theorem of Thompson on diagonals of symmetric matrices that would decide it, not checked.

**All optimal preparations.** `proved here`. If `g > 0` and all `s_k > 0`, equality in the one-line
bound holds exactly when, up to a common phase, `x = (y_1, i y_2, ..., i y_r)` with `y` real and
`s_1 y_1^2 >= sum_{k>1} s_k y_k^2`. So the optimal preparations are the real random vectors of
covariance 1 that stay inside one **light cone** (these are the contact rays of `nodes/rf-flat.tex`). If `g = 0` they are the random closed polygons with
sides `s_k |x_k|^2`, whose mean side lengths are `s_k`, with `E x_j conj(x_k) = 0` for `j != k`.

**Known before.** (a), with this lower bound, these phases and Hadamard signs, is Uhlmann 2000,
Theorem 1, Eqs. (20)-(26), Corollary 3. Wootters 1998 uses the same signs for `C = 0`, Eqs. (23)-(24),
and equalises for `C > 0` by exchanging extreme members through continuous rotations (text after
Eq. (18)). Hill and Wootters 1997 did an earlier special case (recalled; not opened today). Two rebits:
Caves, Fuchs, Rungta 2000, Eq. (2.22). The trace-zero line in (b) is a shorter
way to say Wootters' equalisation, not a new fact, and `r` vectors for `g > 0` are also in
`nodes/rf-flat.tex`. The triangle criterion at rank three I have not seen stated; not searched.

**Against `nodes/rf-flat.tex`.** That node proves more (the witness, the contact rays) and needs
`rho^{-1/2}`, the spectral form of `R` and a separate construction for `kappa = 0`. For the formula
alone, the proof above is shorter: Takagi, one inequality, signs, trace zero.

**Checked how.** Scripts are in `scratch/book-polygon/`. `t1.py`: 60 random `(T, V)`, `r` = 2 to 4, `d` = 4 and 6. Sign vectors match covariance
and gap to `1e-9`; the flat preparation is right to `4e-15` in 58 cases with `g > 0`. `t3.py`: 400
two-qubit states, sticks equal Wootters' numbers to `2e-8`; 207 separable ones prepared from four
product vectors to `5e-9`.

## Theorem 2. In dimension two, any number of forms: the determinant is free

**`known` (added after the literature search, 22 December 2026).** This is Hildebrand, arXiv:quant-ph/0612064, Theorem 6.2 and
Corollary 6.4, which are more general and give the concave roof too; see `prior-work-B.md`, Section 4. The proof below is kept.

**Statement.** Let `F(x) = |q(x)|` (Euclidean norm), where `q: C^2 -> C^m` or `q: R^2 -> R^m` is
homogeneous quadratic, and let `M` be the quadratic form on Hermitian (real symmetric) matrices
with `F(x)^2 = M(x x^dagger)`. Then `R_F(rho) = sqrt( M(rho) + 4 l det rho )`, with `l` the largest
number for which `M + 4 l det` is positive semidefinite. Two vectors suffice.

Here `M(rho) = sum_a tr(rho conj(T_a) rho^T T_a)` if `q_a(x) = x^T T_a x`; for real vectors `M(rho)`
is `sum_a (tr T_a rho)^2`.

**Proof.** Such `l` exist. In the real case `l = 0` works. In the complex case, one form with Takagi
values `s_1, s_2` and `rho = [[a, b], [conj b, c]]` in its Takagi basis has
`M - 2 s_1 s_2 det = (s_1 a - s_2 c)^2 + 4 s_1 s_2 (Re b)^2`; add these up. There is a largest `l`, since
`det < 0` somewhere. Put `P = M + 4 l det` for it.
*Lower bound.* `det` vanishes on `x x^dagger`, so `F(x) = sqrt P(x x^dagger)`. As `sqrt P` is a
seminorm, `E F(Psi) >= sqrt P(rho)`.
*Attained.* As `l` is largest, for every `e > 0` some unit `N` has `P(N) + e det N < 0`. In the limit
there is `N_0 != 0` with `P(N_0) = 0` and `det N_0 <= 0`, and `sqrt P` is constant along `N_0`. Let
`rho > 0` (rank one is trivial). If `det N_0 < 0`, the line `rho + t N_0` leaves the positive matrices
on both sides of `rho`, at rank-one matrices `x x^dagger` and `y y^dagger`. `rho` is a mixture of the
two, and `F(x) = F(y) = sqrt P(rho)`. If `det N_0 = 0`, then `N_0 = +-y y^dagger` with `F(y) = 0`, and
`rho = x x^dagger + t y y^dagger` for some `x` and `t > 0`, with `F(x) = sqrt P(rho)`. QED

**The idea in a sentence.** The determinant is zero on pure states, so add as much of it as
convexity allows; when it can take no more, a flat direction has opened, and its two ends are the
preparation.

**On the circle.** Take `q(x) = (x_1^2 - x_2^2, 2 b x_1 x_2)` with `0 <= b <= 1`. The cost is
`f(t) = sqrt(cos^2 t + b^2 sin^2 t)`, the distance from the centre to a point of an ellipse. With
`z = cos t` the first Bloch coordinate, `M = z^2 + b^2 x^2` and `4 det = 1 - z^2 - x^2`, so `l = b^2` and

    R_f(z, x) = sqrt( b^2 + (1 - b^2) z^2 ),

constant along vertical chords. At `b = 1` the cost and the roof are 1. The roof is not `|q|`
extended to the disc, which is 0 at the centre.

**Sharp.** From dimension three on I have no formula, and even the best random signs can fail; see below. The roof of
`h(F)` is `h(R_F)` when `tr N_0 = 0`, since the two end vectors then have equal norm. If
`tr N_0 != 0` this proof does not give it. For one form, `l = -s_1 s_2 / 2` and the formula is
`(s_1 - s_2)^2`: two sticks.

**What it gives.** `F(psi)^2 = 2(|psi|^4 - tr rho_A^2)`, the squared I-concurrence, is a sum of squared
moduli of quadratic forms (the 2 x 2 minors). So Theorem 2 gives the convex roof of the
I-concurrence for **every state of rank two, in any dimensions**, with two vectors.

**Known before.** Osborne 2002 (`refs/osborne-2005-rank-two-quant-ph-0203087`), Theorem 1, Eq. (13), is
the same idea for the *square* of the cost: `tr(rho rho~) + 2 lambda_min (1 - tr rho^2)`, and
`2(1 - tr rho^2) = 4 det` at rank two. There convexity is asked at trace one only (a 3 x 3 matrix);
here `sqrt P` must be a seminorm (a 4 x 4 matrix), so our `l` is at most his. A formula for the
unsquared rank-two concurrence may be in Hildebrand, "Concurrence revisited" (recalled, not checked).
**Do not call Theorem 2 new before that paper is read.** The geometry for one form is in Regula and
Adesso 2016, Eqs. (11)-(18).

**Checked how.** `t1.py`: 12 real and 12 complex random instances, `m` = 1 to 3, against a linear
programme over 2001 real or 20000 complex rays. The programme lies above the formula by at most
`2e-5` (real) and `7e-4` (complex), as a grid should. `t4.py`: the ellipse, six cases, to `1e-7`.

## Counterexample. Two forms on C^4: the sticks must change length

`false (counterexample)`: "random signs with the best phases are optimal for several forms at once".
Take `rho = 1` on `C^4` and

    F(x) = | ( x_1^2 + x_3^2 + x_4^2 ,  x_2^2 + x_3^2 - x_4^2 ) |.

**The roof is 0.** The vectors `(+-sqrt2, 0, +-i, +-i)` and `(0, +-sqrt2, +-i, +-1)`, all signs
independent and each family with probability 1/2, have covariance 1 and `F = 0`.
**With `|x_k| = 1` for all `k`, `F >= 2 - sqrt2`.** Put `w = (x_3^2 + x_4^2, x_3^2 - x_4^2)`, so
`|w_1|^2 + |w_2|^2 = 4` and `|w_1| + |w_2| <= 2 sqrt2`. Then
`F^2 >= (|w_1| - 1)^2 + (|w_2| - 1)^2 >= 6 - 4 sqrt2 = (2 - sqrt2)^2`. The bound is attained. `proved here`

In words: the sticks are now vectors in the plane `C^2`. Two different lists of lengths close up,
their average is the list we were given, and that list does not close. With one form this cannot
happen, because the polygon gap is a convex function of the lengths.

For forms that are diagonal in one basis, `F(x) = |sum_k x_k^2 v_k|` with `v_k` in `C^m`, the roof at 1 is the convex
envelope, at `p = (1, ..., 1)`, of `G(p) = min over phases of |sum_k p_k e^{i a_k} v_k|`. `proved here`
(condition on `|x_k|^2 = p_k`; random signs attain `G(p)`.)

*Where failures begin.* `numerical` (`t2.py`, 60 random instances each): random signs were beaten by more than `1e-4` in
21 cases for `r = 3, m = 2`, in one for `r = 3, m = 3`, in 45 for `r = 4, m = 2`. One `r = 3, m = 2`
instance was repeated on a full phase grid: 1.119 with signs, 0.995 with two lists of lengths, grid
error at most 0.022. For `r = 2` and diagonal forms signs are optimal, because `G(p)^2` is
`|v_1|^2 p_1^2 + |v_2|^2 p_2^2 - 2|<v_1, v_2>| p_1 p_2`, a positive semidefinite form. `proved here`

*The polygon lower bound fails earlier than the signs do.* Each unit vector `w` in `C^m` gives one
form `sum_a w_a q_a` and hence a polygon lower bound. Already for `F = sqrt(|x_1|^4 + |x_2|^4)` on
`C^2` the best of these at `rho = 1` is 1, while the roof is `sqrt2`. `proved here`

## Rejected formulations

1. *"All values cost the same, so `R_{h(F)} = h(R_F)`."* The seed. Same `F`, different norms; replaced
   by the trace-zero basis.
2. *Wootters' equalisation by continuous rotations.* Correct, but it hides that only a trace vanishes.
3. *`R_F = max over w` of the polygon gaps for several forms.* False already on `C^2`, as above.
4. *Theorem 2 through the S-lemma, for any quadratic form nonnegative on pure states.* More general,
   but it needs a cited theorem where the sum of explicit squares needs none.

## Loose ends

- Read Hildebrand, then decide what of Theorem 2 is new.
- An exact failure of the signs on `C^3`; so far only numerical.
- `r` vectors for `g = 0` and `r >= 5`: look up Thompson's theorem.
- When does the rank-two I-concurrence have `tr N_0 = 0`? Each such state gets a closed `E_F` if its
  Schmidt rank is at most two (qubit times qudit).
- The equal-length preparations of a separable state (`|x_k| = 1`) form a space of planar polygons: a
  one-parameter four-bar linkage for `r = 4`, up to rotation. Not pursued.
- Cantarella and Shonkwiler (random polygons in three dimensions) was not opened. Ours are planar.
