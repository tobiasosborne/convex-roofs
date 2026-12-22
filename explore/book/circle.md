# The circle: inscribed discs, and a vertex between any two neighbours

Notes, 22 December 2026, topic `circle`. Nothing here is accepted. `f` is the cost as a function of
the Bloch angle `θ`, `p_θ = (cos θ, sin θ)`, `m` a point of the disc, `R_f` the roof. A *touching
function* is an affine `q(p) = r + c·p` with `q ≤ f` on the circle and equality somewhere; the points
of equality are its *contacts*. An optimal ensemble of a mixed state consists of contacts of one
touching function (`nodes/rb-shape.md`, Statement 1). `f` is three times continuously differentiable
unless said otherwise. "Up-change" means a sign change of `f''' + f'` from minus to plus, going round
with `θ`.

**The definition that does the work.** `r + c·p_θ` is the support function of the disc with centre
`c` and radius `r`. So the affine functions below `f` are the discs inside an oval.

## 1. The roof is the largest inscribed disc

**Statement.** Add a constant to `f` so that `f + f'' ≥ 0` (the roof goes up by the same constant), and let `O` be the convex oval with support
function `f`. Then `R_f(m) = max { r + c·m : the disc with centre c and radius r lies in O }`.
In particular the roof at the maximally mixed state is the inradius of `O`. `[proved here]`

**Proof.** The roof is the largest value at `m` of an affine function `q ≤ f` (convex duality), and for
`r ≥ 0` the function `q = r + c·p` is the support function of the disc. One convex body lies in another
exactly when its support function is nowhere larger, so `q ≤ f` says that the disc lies in `O`. It
remains to see that `r < 0` never wins at a mixed state. The winner has two contacts `α < β` with
`β - α ≤ π`. With `h = f - q` and `h(α) = h'(α) = 0`, `h(β) = ∫_α^β sin(β-s) (h + h'')(s) ds`, and
`h + h'' = f + f'' - r > 0`, so `h(β) > 0`, a contradiction. (At a pure state take discs of radius zero,
the points of `O`.) ∎

**The idea in a sentence.** The optimal ensemble of the maximally mixed state is where the largest
inscribed circle touches; other states tilt the competition by `c·m`.

**On the circle.** The centres of the discs that win for some `m` are the medial axis of `O` (the
points with more than one nearest boundary point, and their limits). Chords of the roof are its
edges, `r`-cornered polygons its branch points, and its ends are centres of curvature. This is the
"tree of slopes" of `rb-shape`, Statement 9.

## 2. A vertex between any two neighbours

**Statement.** Between any two neighbouring contacts of a touching function, `f''' + f'` changes sign
from minus to plus. Hence polygons of the roof with `r_1, r_2, ...` corners satisfy
`2 + Σ (r_j - 2) ≤ U`, the number of up-changes. `[proved here]`

**Proof.** Put `t = tan(θ/2)` and `φ(t) = (1+t²) f`, the cost of the unnormalised vector `(1,t)`. Then

    φ''' = 8 (f''' + f') / (1+t²)² ,                                                    (*)

because both sides are third-order linear operators on `f` that vanish on `1, cos θ, sin θ` (which
become `1+t², 1-t², 2t`), and the coefficients of `f'''` agree. Rotate so that the arc between the two
contacts is a bounded interval `a < t < b`. Let `h = (1+t²)(f - q)`. Then `h''' = φ'''`, `h > 0` inside
and `h = h' = 0` at both ends. So `∫ h'' = 0` over `[a,b]`, while `h'' ≥ 0` at both ends. As `h''` is
not zero throughout, it is negative somewhere: it goes down and later comes up, so `h'''` is negative
somewhere and positive later.

*The count.* Two touching functions `q ≠ q'` with two or more contacts each share none: at a shared
contact both are tangent to `f`, so `q - q' = const·(1 - cos(θ-θ_0))` has one sign and is zero only
there, which leaves one of them no second contact. Since `q - q'` is `≥ 0` on the contacts of `q` and
`≤ 0` on those of `q'`, a line separates the two polygons. Call a side of a polygon *free* if no other
polygon lies behind it. The arcs behind free sides are disjoint and each contains an up-change. There
are at least `2 + Σ(r_j - 2)` of them: some polygon `P` has all the others behind one side (take the
side with the most polygons behind it), so `P` has `r_P - 1` free sides, and removing `P` creates at
most one new one. Induct. ∎

**The idea in a sentence.** A nonnegative function with two double zeros must be convex, concave,
convex in between, and in the right chart its third derivative is that of the cost alone.

**On the circle, four consequences.**

- *Four vertex theorem.* If `f` is not affine, `f''' + f'` changes sign at least four times.
  `[proved here]` Take the touching function at the centre of the disc. Two or more separate groups of
  contacts give two disjoint arcs with an up-change each, and ups and downs alternate. (If the contacts
  form one arc, `h''` vanishes at both ends of the remaining arc and is orthogonal to `1` and `t`, so
  it is `+,-,+` and `h'''` is `+,-,+,-`: again four.)
- *Degree.* For a trigonometric polynomial of degree `k`, `Σ(r_j - 2) ≤ k - 2`. `[proved here; already
  accepted as rb-shape, Statement 2]`
- *Four vertices mean chords.* If `f''' + f'` has exactly four zeros, every mixed state has exactly one
  optimal ensemble, and it has two members. `[proved here]`
- *The entropy.* For `f = S`, the entropy of the outcomes `cos²(θ/2), sin²(θ/2)` in nats,
  `S''' + S' = -cot θ`. `[proved here]` Four sign changes, at `0, π/2, π, 3π/2`. So only chords; by the
  mirror symmetry `z → -z` and uniqueness, the chord through a mixed state on the axis `z = 0` is its own
  mirror image, hence perpendicular to the axis (it cannot lie along the axis, whose pure ends have the
  largest entropy). So `R_S(z,x) = S` at the pure state with the same `x`. This is the known formula for
  the rebit, got from one derivative. (`S''` is `+∞` at `θ = 0, π`. The proof above only uses that `h'`
  is the integral of `h''` and that `h''` is continuous with values in `(-∞, ∞]`, which holds.)

**Sharp.** `cos kθ` has `k` up-changes and one `k`-gon, so equality holds for every `k ≥ 2`. Smallest
case with a polygon: `cos 3θ`, one triangle, six vertices.

## 3. The line from the end

**Statement.** Let `f''' + f' ≥ 0` on an arc shorter than the circle, and let only pure states of the
arc be allowed. Then every such cost has the same cheapest preparation: draw the line from the first
end point of the arc through the state until it meets the arc again. `[proved here]`

**Proof.** In the chart the arc is `[a,b]` and `φ''' ≥ 0`. Let the line give the members `a` and `c`,
and let `q` be the quadratic polynomial with `q(a) = φ(a)`, `q(c) = φ(c)`, `q'(c) = φ'(c)`.
By the error formula for interpolation `φ(t) - q(t) = φ'''(ξ)(t-a)(t-c)²/6 ≥ 0`. A law on `[a,b]` and
the two-member law with the same state give the same average of `q`. So no law costs less. ∎

**The idea in a sentence.** A state is a mean and a variance of `t`, and `(t-a)(t-c)²` does not know
which cost it is certifying.

**On the circle.** In numbers, `c = μ + v/(μ-a)` for mean `μ` and variance `v`. The dearest preparation
uses the other end `b`, and for `f''' + f' ≤ 0` the ends swap. For the entropy and amplitudes
`ψ_0 ≥ ψ_1 ≥ 0`, `-cot θ ≤ 0`, so the cheapest preparation always contains `|+⟩`. With `a = 0`, `b = ∞`
and `φ = t^s`, `0 < s < 1`, the statement is `E T^s ≥ (E T)^{2-s} (E T²)^{s-1}`, Lyapunov's inequality.

**Sharp.** One sign is needed. By Result 2, an arc where `f''' + f'` has one sign never contains two
members of an unrestricted optimal ensemble unless `f` is affine between them, so for the full circle
the same condition gives the opposite conclusion.

## 4. The sphere

**Statement.** Let `f` be a real analytic cost on the Bloch sphere. If on every circle drawn on the
sphere `f` has at most four vertices (sign changes of `f''' + f'` in the angle of that circle), or is
affine, then every qubit state has an optimal ensemble of at most two pure states. `[proved here]`

**Proof.** Suppose a touching function has three contacts. They lie on a circle `K`, and affine functions
restrict to `K` as combinations of `1, cos, sin`. If `f - q` is not zero throughout `K`, Result 2 gives
an up-change in each of the three arcs, so six vertices, which is excluded. So all of `K` is in contact.
Hence the contacts are at most two points, or a whole circle, or (if there is one more point `p`: use the
circles through `p` and two points of `K`) the whole sphere. In each case a chord through the state
has both ends in contact. ∎

**Examples.** Every quadratic cost: its restriction has degree two, so at most four vertices.
The entropy `S` of a measurement along `z`: on a circle where `z = c + d cos θ`, with `u = cos θ`,
`f''' + f'` has the sign of `sin θ · P(u)`, `P = -3u(1-z²) + 2d(1-u²)z`, and this cubic has leading
coefficient `d² > 0`, `P(-1) ≥ 0`, `P(1) ≤ 0`, so exactly one zero inside `(-1,1)`: four vertices on
every circle. (`S` is not analytic at the poles, but `S''= +∞` there is harmless as in Result 2.) So
two pure states always suffice. For a mixed state in the plane `z = 0` the contacts are again their own
mirror image, and they cannot all lie on the equator, where `S` is largest; so they are the ends of the
vertical chord, and `R_S(x,y,z) = S(√(1-x²-y²))`, a known formula.
**Sharp:** `f = xyz` touches at the four corners of a tetrahedron, and the centre needs all four; on the
circle through three corners it is `cos 3θ` up to an affine function, with six vertices.

**What survives and what does not, honestly.** Result 1 survives word for word: after adding a constant,
`f` is the support function of a convex body in space, the roof at the centre is its inradius, and the
touching functions are its maximal inscribed balls. The count does not survive as a count. On the
sphere the ends of chord families are not isolated: at each point the touching function with one contact
can be degenerate in one direction, and vanishing of one third derivative is one condition on a
two-dimensional sphere, so these points form curves (heuristic here; `nodes/qb-hull.md` treats it).
What replaces "leaves minus two" is an Euler characteristic, `χ = 1` for the space of centres, and
`Σ (k-2) χ(T_k) = 0`, where `T_k` is the set of touching functions with `k` contacts (`qb-hull`,
Statement 7, a draft). It constrains topology and gives no bound on the number of tetrahedra from the
number of vertices of `f`. We found no bound of that kind. The obstruction that does survive is the
one above: every circle through two members of an optimal ensemble carries an up-change on both arcs
(unless `f - q` vanishes along one of them).

## Known before

- **Result 2 on the circle is classical in content.** Ghomi, arXiv:1501.07626 (opened), Lemma 2.2: for a
  partition of the circle into parts that do not cross, the singular (connected) parts number at least
  `T + 2`, `T = Σ(rank - 2)`. Corollary 2.4 and (7) apply it to maximal discs inside a closed curve: at
  least `2(T+2)` vertices, credited there to Bose (1932) for convex curves, with H. Kneser (1922) and
  Osserman (1985). By Result 1 the count for the roof *is* Bose's theorem for the oval `O`. Theorem 6.16
  is the same count for torsion sign changes of the boundary of a locally convex surface and its maximal
  caps; the graph of the roof is of that kind and `f''' + f'` is the torsion up to a positive factor
  (`rb-shape`, Statement 2). Note 2.5 gives equality with the number of singular parts, due to Umehara;
  Note 2.6 the medial axis as a tree. His proof that each arc contains a singular part is by nested
  intervals. Ours skips singular parts: two integrations in the chart give the sign change directly.
  We have not seen that short proof written down, but it is close to standard arguments, and we do
  not claim it.
- **Sedykh** (1994, only as reported by Ghomi, §1, reference [61]): the four vertex theorem for a space curve on the boundary
  of any convex body. Not opened.
- Formula (*) is a case of Bol's lemma (recalled, not checked). Result 3 is the Chebyshev–Markov–Krein
  theory of extremal laws (recalled, not checked). Result 1 is standard convex geometry.
- For the sphere, Ghomi's reference [34], Houston and van Manen, "A Bose type formula for the internal
  medial axis of an embedded manifold" (2009), has by its title the count for the body in space. It is
  not in `refs/` and should be read before anything is said about `qb-hull`, Statement 7.
- The two entropy formulas are known (recalled, not checked). The circle criterion of Result 4 is not in
  the files we opened; no search was made.

## Checked how

Scripts in `scratch/book-circle/`, all numbers numerical unless said.

- `check.py`: (*) exact for harmonics 1 to 5; `S''' + S' = -cot θ` to `1e-15` at two angles.
  60 random costs at each degree 2 to 7, lower hull of 1500 points: no gap between neighbouring contacts
  without an up-change; `2 + Σ(r_j - 2) ≤ U` always, with equality reached at each degree.
  Roof at the centre against inradius and against the distance to the drawn oval: `2e-5`.
  Result 3 with four costs and both ends: `3e-6`. Entropy roof on the disc: `4e-6`.
- `sphere.py`: 1000 random circles each: random quadratic costs and the entropy always had two up-changes.
- `twopoint.py`: 12 random quadratic costs on the sphere: the best chord through a random mixed state was
  never dearer than a linear program over 6000 random points (an upper bound for the roof), and at most
  `2.2e-3` below it, which is the grid error. For `xyz` at the centre every chord costs 0, the program
  gives `-0.1922`, and four points give `-1/√27 = -0.19245`.
- `rank2.py`: circles on the state space of a rank-two two-qubit support. Concurrence: two up-changes on
  all 1462 circles kept (38 near a singularity skipped). Entropy of formation: three up-changes on 37 of
  1468. So Result 4 does not apply to `E_F` directly, though two members do suffice there (Wootters; recalled, not checked).
  **The criterion is sufficient and not necessary.**

## Rejected formulations

- *Caps are vertices* (seed 1): follow chords to the rim, where contact is of fourth order. True and proved in
  `rb-shape`, Statement 9, for polynomials, but for a smooth `f` it needs limits and care with arcs of caps
  and infinitely many polygons. Result 2 never mentions caps and needs none of this.
- *Use the concave roof for the other two vertices* (seed 1). Unnecessary: ups and downs alternate.
- *`φ'''` of one sign on an arc determines the roof there* (seed 2). False for the unrestricted roof: such
  an arc never holds two members of an optimal ensemble. True when the ensemble is confined to the arc.

## Loose ends

- Is `U = 2` on every circle true for the concurrence of any rank-two support? Numerical only.
- "Cap" equality `caps = 2 + Σ(r_j - 2)` for a smooth `f` with finitely many caps: Umehara's criterion via Ghomi's
  Note 2.5 should give it. Not checked here.
- Is there a bound on the number of tetrahedra on the sphere by a count of special points of `f`? Open.
