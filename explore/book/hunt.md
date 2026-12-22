# Free hunt: three small theorems

Notes, 22 December 2026. Nothing here is accepted. Each claim carries its flag.
Conventions of `BRIEF.md`: `f` is a continuous cost on pure states, `F(psi) = |psi|^2 f(psi/|psi|)`,
a preparation of `rho` is a random vector `Psi` with `E |Psi><Psi| = rho`.
`<H>` is short for `<psi|H|psi>`, `psi` a unit vector.

Order of preference: 1, then 3, then 2.

---

## 1. The intermediate value theorem for preparations

**Statement** (proved here). Let `f` be a continuous cost. If `rho` has a preparation with all costs
`<= c`, and another with all costs `>= c`, then it has one with all costs exactly `c`.
Such a `c` always exists.

So the `c` for which `rho` can be made from pure states that all cost exactly `c` form a nonempty
closed interval `[c_-, c_+]`: `c_-` is the least possible worst cost, `c_+` the greatest possible
best cost. In particular *every* mixed state, of any number of parties, is a mixture of pure states
that all have the same entanglement, whatever continuous measure is used.

**Proof.**
1. *Half-spaces of pure states are connected.* Let `A` be Hermitian and `S = {psi : <A> <= 0}` be
   nonempty. Write `psi = u + v`, with `v` in the span of the eigenvectors of positive eigenvalue
   and `u` in the span of the others. If `psi` is in `S` then `u != 0`. Shrinking `v` to `0`
   (and normalising) stays in `S` and ends in the pure states of one subspace, which are connected.
2. Suppose no preparation has all costs equal to `c`. Then `rho` is outside the convex hull of the
   compact set `{f = c}`, so (if that set is empty, with `H = 0`) some `H` with `tr rho H = 0` has `<H> > 0` on all of `{f = c}`.
   On `S = {<H> <= 0}` the function `f - c` has no zero, so by step 1 it has one sign there.
3. In every preparation of `rho` the mean of `<H>` is `0`, so every preparation uses a state of `S`.
   If `f > c` on `S`, no preparation has all costs `<= c`. If `f < c` on `S`, none has all costs
   `>= c`. This proves the first sentence.
4. *Existence.* Take `c = c_-`, the least worst cost; the minimum is attained, by compactness. If
   `c` failed, then `f < c` on `S` by step 3. But `rho` has a preparation inside `S`: the matrix
   `sqrt(rho) H sqrt(rho)` has trace zero, so it has zero diagonal in some orthonormal basis `e_i`,
   and the vectors `sqrt(rho) e_i` prepare `rho` with `<H> = 0` throughout. Its worst cost is below
   `c_-`, a contradiction. QED

**The idea in a sentence.** A plane cuts the set of pure states into only two pieces, so a cost
that avoids the value `c` on one side of the plane is entirely above `c` or entirely below `c` there.

**Three remarks** (proved here).
- The preparation with the smallest worst case can be chosen with no variation at all: `c_-` is
  itself in the interval. Minimising the *average* cost has no such property: for
  `-max(0, cos t)` at the centre of the disc the least average is `-1/2`, the only constant cost is `0`.
- By the separation in step 2, applied to `{f <= c}`:
  `c_-(rho) = sup over H with tr rho H = 0 of min { f(psi) : <H> <= 0 }`.
  This is the duality of the worst case. It has one matrix `H`, as the average case has.
- For a qubit there is always an equal-cost preparation with two states. Turn a chord through `rho`
  by a half turn: its ends change places, so the difference of their costs changes sign.

**On the circle.** For `f(t) = cos 2t` and `rho = (a, b)` in the disc, `{f = c}` is the four corners
of a rectangle with half-sides `sqrt((1+c)/2)` and `sqrt((1-c)/2)`. The rectangle contains `(a, b)`
exactly when `2a^2 - 1 <= c <= 1 - 2b^2`. By theorem 2 the ends are the convex and the concave roof,
so here every attainable average is attainable with no variation.
For `f(t) = max(0, cos t)` at the centre the constant cost is `0` only, while averages fill `[0, 1/2]`.

**Sharp** (proved here).
- Connectedness is what matters. A classical bit has two pure states and one preparation of the
  uniform state; costs `0` and `1` give no constant cost.
- Continuity is needed. On the circle let `f = 0` for `0 <= t < pi` and `f = 1` for `pi <= t < 2 pi`.
  Neither half-open half circle has the centre in its convex hull, so no constant cost exists there.
- One cost only. On the circle the two costs `cos t` and `sin t` are both constant only for a pure state.
- The number of states: `r^2` always suffice (Caratheodory). `r` do not suffice for every `c` in the
  interval. For the odd cost `xyz` on the Bloch sphere at the centre, two states cost `c` and `-c`,
  so two states give only `c = 0`, but the interval contains `1/(3 sqrt 3)` (theorem 2).
- For at least one `c`, `r` states suffice in every dimension. This follows from a theorem of
  Yamabe and Yujobo (1950; Kakutani 1942 for `r = 3`): every continuous function on the unit
  sphere of `R^r` takes one value on some orthonormal basis. Apply it to
  `e -> f(sqrt(rho) e / |sqrt(rho) e|)`. (Recalled, not checked. For `r = 3, 4, 5` equal-value bases
  were found numerically for 10 of 10 random functions each.)

**Known before.** "Flat" roofs, where an *optimal* preparation has constant cost, are Uhlmann's
(`refs/uhlmann-2011-roofs-convexity-1108.3218`, Definitions 2.1b and 2.2). The two-piece property is
a classical notion for embedded surfaces (Banchoff; recalled, not checked). I do not know the theorem
above from the literature; no search was made.

**Checked how.** Circle: 60 random trigonometric costs of degree 5, 60 levels each, 3600 comparisons,
no violation (`t.py`). Real qutrit (body of dimension 5): 300 comparisons, no violation (`t.py`);
12 more random quartic costs, where levels inside `[c_-, c_+]` were all feasible and levels
outside all infeasible (`q.py`). `rho` was kept away from the boundary in `q.py`; a first run with
sparse samples near the boundary could not resolve the interval. Linear programs, floating point.

---

## 3. A random preparation is within Wallis's integral of the worst

**Statement** (proved here). Let `F = |q|` with `q` a complex quadratic form, and let `rho` have rank
`r`. The Gaussian random vector with covariance `rho` costs at least the fraction

    W_r = integral from 0 to pi/2 of sin^r(t) dt  =  1, pi/4, 2/3, 3 pi/16, 8/15, ...

of the most expensive preparation. The constant is sharp for every `r`.

**Proof.**
1. A preparation is `Psi = sqrt(rho) z` with `E z z^dagger = 1`. After a unitary change of `z`
   (Takagi's normal form of a complex symmetric matrix), `q(Psi) = s_1 z_1^2 + ... + s_r z_r^2`
   with `s_i >= 0`.
2. *The maximum is `s_1 + ... + s_r`.* It is an upper bound since `E |z_i|^2 = 1`, and independent
   random signs `z_i = +-1` attain it, since then `z_i^2 = 1`.
3. *Equal `s_i` are the worst case.* For Gaussian `z`, `G(s) = E |sum s_i z_i^2|` is convex and
   symmetric in `s`, so replacing all `s_i` by their mean does not increase it.
   It remains to show `E |z.z| = r W_r`, where `z.z = sum z_i^2`.
4. Let `z = a + ib`, and let `K` be the area of the parallelogram of the real vectors `a`, `b`. Then
   `|z.z|^2 = (|a|^2 - |b|^2)^2 + 4 (a.b)^2 = |z|^4 - 4K^2`. So `|z.z| = |z|^2 sqrt(1 - c^2)` with
   `c = 2K/|z|^2`, and `c` depends only on the direction of `z`, hence is independent of `|z|`.
5. `K^2` is a product of independent Gamma variables, `|a|^2` with parameter `r/2` and the squared
   height with parameter `(r-1)/2`. The duplication formula of the Gamma function gives
   `E (2K)^k = Gamma(r-1+k)/Gamma(r-1)`. Also `E |z|^(2k) = Gamma(r+k)/Gamma(r)`. Dividing,
   `E c^k = (r-1)/(r-1+k)`: **the variable `c^(r-1)` is uniform on `[0,1]`** (`r >= 2`).
6. So `E |z.z| = r * integral of sqrt(1-c^2) d(c^(r-1))`, and one integration by parts with
   `c = sin t` gives `r W_r`. For `r = 1` it is `E |z|^2 = 1`. QED

**The idea in a sentence.** Signs align all the terms, Gaussians do not; and the real and imaginary
parts of a random complex unit vector span an area whose `(r-1)`-th power is uniform.

**Consequence for finite preparations** (proved here). For any cost `F`, the average over random
orthonormal bases `e_i` of the cost of the `r`-state preparation `sqrt(rho) e_i` equals the cost of
the Gaussian one, because length and direction of a Gaussian vector are independent and
`E |z|^2 = r`. So for `F = |q|` some `r` states already reach the fraction `W_r` of the maximum.
For two qubits and `q` the concurrence form: any `rho` has a four-state preparation with average
concurrence at least `3 pi/16 = 0.589` of its concurrence of assistance, and `pi/4` with two
states if the rank is two.

**On the circle.** For real vectors the same argument gives another constant. With `f(t) = |cos t|`
at the centre of the disc, the Gaussian is the uniform angle, and its cost is `2/pi`, against the
maximum `1` (the two points `t = 0, pi`). For every real quadratic form and every `rho` in the disc
the fraction is at least `2/pi`: average the form with eigenvalues `(p, -q)` with the one with
`(q, -p)`; two eigenvalues of equal sign give the fraction `1`.
On the Bloch sphere, `r = 2`, the cost `|psi.psi|` is the distance from an axis, `c` is the absolute
height, and "`c` is uniform" is Archimedes' theorem on the sphere and the cylinder. The mean is `pi/4`.

**Sharp.** Equality for all `s_i` equal, for example `rho = 1/r`, `q = z.z`. The fraction reaches `1`
when only one `s_i` is nonzero. `W_r` falls like `sqrt(pi/(2r))`.
**There is no such constant for the convex roof** (counterexample): for `r = 2`, `s_1 = s_2`, the
vectors `(1, i)` and `(1, -i)` cost nothing, while the Gaussian cost is positive. The ratio is infinite.

**Known before.** The values `sum s_i` (concave roof) and `max(0, s_1 - s_2 - ...)` (convex roof) are
known: Uhlmann, `refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060`, Theorem 1, eq. (11), for
a conjugation. The mean concurrence `3 pi/16` of a random two-qubit pure state is known (recalled, not
checked). The ratio statement and the uniform law I have not seen; no search was made.

**Checked how.** `w.py`: `E|z.z|/r` for `r = 1..6` from 400000 samples agrees with `W_r` within 1.8
standard errors; the uniform law was tested for `r = 2..6` with 20 seeds each (`v.py`, 50000 samples each):
the 100 Kolmogorov-Smirnov p-values have medians between 0.42 and 0.60 and smallest value 0.004, as chance allows. Random signs attain the
maximum for 9 random complex `q`, `rho`; all 9 Gaussian ratios lie above `W_r`.

---

## 2. Degree two needs two states, degree three needs them all

**Statement** (proved here). Let pure states be the unit sphere in `R^d` and `rho` a point `x` of the
ball (circle `d = 2`, qubit `d = 3`). If the cost is a polynomial of degree two, the best preparation
of every `x` needs at most two states. For degree three there is a cost whose best preparation of
the centre needs `d + 1`, the largest number that any cost ever needs.

**Proof.** *Degree two.* Let `f(n) = n.Kn + b.n`, `k` the smallest eigenvalue of `K`, `u` its
eigenvector. On the sphere `f` equals

    g(x) = x.Kx + b.x + k (1 - |x|^2).

`g` is convex, since `K - k >= 0`, so no preparation costs less than `g(x)`. Along `u` the function `g`
is affine, so the two ends of the chord through `x` in direction `u` cost exactly `g(x)`.
Hence `g` is the convex roof.
*Degree three.* Let `v_0, ..., v_d` be the vertices of a regular simplex and `f(n) = - sum_i (v_i.n)^3`.
The numbers `y_i = v_i.n` have fixed sum `0` and fixed sum of squares. At a critical point of
`sum y_i^3` they solve one quadratic equation, so they take two values, one of them `m` times,
`1 <= m <= d`, and `sum y_i^3` is a positive multiple of `(d+1-2m)/sqrt(m(d+1-m))`, with `m` the
multiplicity of the larger value. This decreases in `m`, so the maximum is `m = 1`: `n` is a vertex.
The centre is the mean of the vertices, so the roof there is the minimum of `f`, only vertices may be
used, and they are affinely independent: all `d + 1` are needed. Caratheodory's theorem says that
`d + 1` always suffice. QED

**The idea in a sentence.** A quadratic can be made convex and flat in one direction by adding a
multiple of `1 - |x|^2`, which vanishes on pure states; a cubic can single out a simplex.

**On the circle.** `cos 2t`: two states, roof `2a^2 - 1` at `(a, b)`. `cos 3t`: at the centre the
equilateral triangle, three states. On the Bloch sphere the cubic is `-xyz` up to a factor: four
points, the tetrahedron, and minimum `-1/(3 sqrt 3)`. This is the lowest degree that needs the `r^2 = 4`.

**Sharp.** Degree one needs no choice: all preparations cost the same. So the numbers are
"any, 2, d+1" for degree 1, 2, 3.

**Known before.** The degree-two half is known for a qubit: Osborne,
`refs/osborne-2005-rank-two-quant-ph-0203087`, Theorem 1, eq. (13), with the same function, eq. (19),
for the tangle of rank-two states. The contrast with degree three is the only addition.

**Checked how.** `t.py`: the chord attains the formula to `1e-10` for 18 random costs, `d = 2, 3, 4`, and
linear programs on 20000 points never go below it (they lie above by at most 0.03, the grid error).
The maximum of the cubic was searched from 200 starts for `d = 2, 3, 4, 5, 8`: never above the vertex.

---

## Rejected formulations

Ten candidates were listed. Three are above. The others:
1. "Every average between convex and concave roof is reached with `r` states": **false**. For the odd
   cost `-xyz` at the centre of the Bloch ball every two-state preparation averages exactly `0`, and
   the averages fill `[-1/(3 sqrt 3), 1/(3 sqrt 3)]`.
2. "The Gaussian is within a constant of the convex roof": **false**, see theorem 3.
3. "Two costs can be made constant at once": **false**, `cos t` and `sin t` on the circle.
4. "Every convex function on states is the roof of its values on pure states": **false**. `tr rho^2`
   is convex and equals `1` on all pure states, whose roof is `1`.
5. "The roof of a maximum is the maximum of the roofs": **false**. `cos t` and `-cos t` at the centre
   have roofs `0`, and so has `|cos t|`; but `cos 2t` and `-cos 2t` have roofs `-1` and `-1` there, and
   `|cos 2t|` has roof `0`. Only `>=` holds.
6. Gibbs law, seed (e): **true, one line** (proved here), but standard. If
   `mu = exp(-(f - <H>)/tau) dpsi / Z` has mean `rho`, then for every law `nu` with mean `rho`,
   `[E_nu f + tau D(nu|dpsi)] - [E_mu f + tau D(mu|dpsi)] = tau D(nu|mu) >= 0`, because
   `E_nu <H> = E_mu <H>`. Existence of `H` is not shown here.
7. Many copies, seed (c), as phrased: **not the same statement**. Let `H`, `K` run over the forms below
   the cost of one copy. "`H x 1 + 1 x K` lies below the cost of two copies for all `H`, `K`" says, by
   duality, `f_2(psi) >= R(psi_1) + R(psi_2)` for every pure `psi` with marginals `psi_1`, `psi_2`
   (proved here). That is strong superadditivity, not additivity at a given pair of states. That the two
   are equivalent when asked of all states is Shor's theorem (recalled, not checked).

Other forms of theorem 1 that were tried: with `r` states and one unspecified `c` (needs Yamabe and
Yujobo, no short proof found); as a statement on averages only (true and trivial, by mixing).

## Loose ends

- In theorem 1, how many states does a given `c` need? Between `r` and `r^2`; not settled.
- When is `[c_-, c_+]` the whole interval between the roofs? True for `cos 2t`.
- Theorem 3 for `F = |<psi|A|psi>|`, `A` Hermitian: the maximum is the trace norm of
  `sqrt(rho) A sqrt(rho)`. For rank two the sharp fraction is `1/2`
  (proved here: average `(p, -q)` with `(q, -p)`, as on the circle). For even `r` the guess is the
  central binomial `C(r, r/2)/2^r`, attained by `r/2` eigenvalues `+1` and `r/2` eigenvalues `-1`
  (guess; the value at that example agrees with
  10^6 samples for `r = 2, 4, 6`, `v.py`; that it is the least is not proved).
- For rank above two, how many states does a cost of degree two in `P` need? Not looked at.

Scripts: `scratch/book-hunt/t.py`, `w.py`, `q.py`, `v.py`; each runs under `bin/light`.
