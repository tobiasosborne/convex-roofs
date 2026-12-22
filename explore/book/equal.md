# Equal preparations: one, two, four costs at once

Notes, 22 December 2026, not a node. Nothing here is accepted. Every claim carries its mark.
The seed survives. Its proof is replaced by a shorter one that needs no filter, no count of
degenerate matrices and no perturbation.

Setting. `K` is the real numbers, the complex numbers or the quaternions, and `d = 1, 2, 4` is its
real dimension. `X` is the set of pure states `|psi><psi|` of `K^r`. `<H>` is `<psi|H|psi>`.
A preparation of `rho` is a finite mixture of pure states equal to `rho`.

## 1. The theorem

**Statement** (`proved here`). *Let `rho` be any state on `K^r` and let `f_1, ..., f_d` be any `d`
continuous real functions on the pure states. Then `rho` is a mixture of pure states on which each
`f_j` is constant. With `d+1` functions this is false for every mixed `rho`.*

So over the complex numbers any **two** costs can be made constant at once: every mixed state of any
number of parties is a mixture of pure states that agree in two entanglement measures, whichever two
continuous measures are chosen.

**Proof.** Write `F = (f_1, ..., f_d) : X -> R^d`, and let `D` be a closed simplex in `R^d` containing `F(X)`.
1. *Half-spaces of pure states.* Let `S = {<A> <= 0}` be nonempty. Write `psi = u + v`, `v` in the span of the eigenvectors of `A`
   with positive eigenvalue, `u` in the span `W` of the others. Then `u != 0`, and shrinking `v` to `0` stays in `S`. So `S` shrinks onto
   the pure states of `W`, a projective space over `K`. There every map of a sphere of dimension `k < d` contracts to a point:
   made smooth, it misses some hyperplane (they have codimension `d`), and the complement of a hyperplane is a flat space.
2. *If the claim fails*, then for every `c` in `D` some `H` has `h(psi) := <H> - tr rho H > 0` on the compact set `F^-1(c)` (`H = 0` if it is empty).
   The same `H` serves all `c'` near `c`, and for fixed `c` the good `H` form a convex set. A partition of unity on `D`
   glues them to a continuous `c -> H_c`. By compactness `h_{F(psi)}(psi) >= delta > 0` for all `psi`.
3. *There is a continuous `s : D -> X` with `h_c(s(c)) < delta` for all `c`.* Cut `D` into simplices so small that `h_c` changes by less than
   `eps = delta/(2d+2)` within each. At a vertex `c` choose `s(c)` with `h_c <= 0`: it exists, since `h_c` has mean `0` in every preparation of `rho`.
   Extend over edges, triangles, up to dimension `d`: if `h_c(s(c)) <= m` on the boundary of a simplex with vertex `v`, then `s` maps this boundary into
   `{h_v <= m + eps}`; by step 1 it extends over the simplex inside this set, and there `h_c(s(c)) <= m + 2 eps`. At the end the bound is `2 d eps < delta`.
4. `c -> F(s(c))` maps the simplex `D` to itself and has a fixed point `c*` (Brouwer). The state `psi* = s(c*)` has `F(psi*) = c*`,
   so `h_{c*}(psi*) >= delta` by step 2 and `< delta` by step 3. QED

*Failure for `d+1`.* First let `rho = 1/r`. Take a two-level block and its `d+1` Pauli means
(`sigma_z` and `[[0,u],[conj(u),0]]`, `u` a unit of `K`). If they are constant over a preparation, they equal
their averages, which are `0`. But for a state with component `phi` in the block they form a vector of length
`|phi|^2`. So no state touches the block, a contradiction. For a general `rho` of rank `r >= 2`, work in its
support and use the functions `psi -> G(rho^(-1/2) psi / |rho^(-1/2) psi|)`, `G` the Pauli means: if
`rho = sum p_i |psi_i><psi_i|`, the vectors `rho^(-1/2) psi_i` prepare a multiple of the identity on the support. (Extend these
functions continuously from the pure states of the support to all of `X`; preparations of `rho` never leave the support.)

**The idea in a sentence.** If every value `c` could be cut off by a plane, one could choose for every `c` a
pure state on the wrong side of the plane, continuously in `c`, because half-spaces of pure states have no
holes of dimension below `d`; Brouwer's fixed point is then a state on both sides of its own plane.

**On the circle.** `d = 1`: one cost, and step 1 says that a chord cuts the circle into two connected arcs.
This is the intermediate value theorem of `hunt.md`, Section 1. Two costs fail: `cos t` and `sin t`. On the
Bloch sphere a plane cuts off a cap, which is simply connected, so two costs work and the three
coordinates fail.

**Two levels: Borsuk and Ulam.** For `r = 2`, `X` is the sphere `S^d` around a ball and `rho` a point of
the ball. If `rho` is inside, send each pure state to the other end of its chord through `rho`. The filter
`rho^(-1/2)` turns these chords into diameters. So Borsuk-Ulam on `S^d` says exactly: *two* pure states with
equal `F` suffice for every state of a two-level system. The theorem above gives for `r = 2` only some preparation
(at most `d+2` states), which is weaker than Borsuk-Ulam. For `r > 2` there is no involution, and the statement
about hulls of fibres is what survives.

**Sharp.** The number `d` (above). Continuity and connectedness are needed already for `d = 1` (`hunt.md`).
Pure states are needed: `(|00><00| + |11><11|)/2` has only one preparation by product states, so
"separable, with one cost constant over product states" is false.

**Number of states.** Caratheodory gives `r + d r(r-1)/2` (complex: `r^2`). See Section 3 for `r`.

**Known before.** Recalled, not checked: Borsuk-Ulam (`r = 2`); Kakutani, Yamabe-Yujobo and Dyson on equal
values of a function at orthonormal frames (`d = 1`, with `r` states); von Neumann and Wigner's codimension
`d+1` of matrices with a double eigenvalue, which gives the same number (see Rejected formulations); waist theorems
(Gromov: a map `S^n -> R^k` has a large fibre), similar in form, but about volume and not hulls. Continuous
selection from sets without low-dimensional holes is Michael's idea. I do not know the theorem from the
literature; no search was made.

**Checked how.** See the end of Section 3.

## 2. What may be prescribed

**Observables may be among the functions** (`proved here`). If `f_j = <A>` is constant over a preparation, the
constant is `tr rho A`: it is prescribed at no cost. So any mixture of `k` observables and `d - k` costs is
allowed. All observables: this is Theorem 1 of `balanced.md` (without its count of `r` states).
One of each, complex: **every state is a mixture of pure states that all have the same energy, `tr rho H`, and all have
the same entanglement.**

**Then the last constant fills an interval** (`proved here`). *Fix `d-1` observables and one cost `f`. The `c`
for which `rho` is a mixture of pure states with the same `d-1` means as `rho` and with `f = c` form a nonempty closed
interval.* For `d = 1` this is the interval `[c_-, c_+]` of `hunt.md`; for complex states one mean may be fixed.

*Proof.* Nonempty: the theorem. Closed: compactness. Let `Y` be the set of pure states with the prescribed
means. *`Y` cut by a half-space `<H> <= b` is connected:* two of its points span a two-level system, whose pure states
are a sphere `S^d`; `d-1` equations cut out of it a sphere of dimension at least 1, and a half-space cuts from that a cap or an arc.
Now let `c_1 < c < c_2`, the outer two attained, and `rho` outside the hull of `{f = c}` in `Y`. Separate: `h > 0` on
`{f = c}`, mean of `h` zero. On `{h <= 0}` in `Y`, connected, `f - c` has one sign. Both the preparation with
`f = c_1` and the one with `f = c_2` have a member there, a contradiction. QED

**A value of a general cost may not be prescribed** (counterexample). Bloch sphere, `rho` the centre, costs
`f_1 = xyz` and `f_2 = x`. Alone, `f_1` can be held at any value in `[-1/(3 sqrt 3), 1/(3 sqrt 3)]`. Together with
`f_2`: `x` is constant with mean `0`, so `x = 0` and `f_1 = 0`. Only `c = (0, 0)` is possible.

**The possible `c` can be disconnected** (counterexample to an "interval" for two general costs). Same `rho`, `f_1 = xyz`,
`f_2 = x max(0, 1/10 - xyz)`. If `f_1 = c_1 >= 1/10`, then `f_2 = 0`, and every such `c_1` up to `1/(3 sqrt 3)` occurs. If `c_1 < 1/10`, then
constant `f_2` means constant `x`, so `x = 0` and `c_1 = 0`. The set is `{0}` and `[1/10, 1/(3 sqrt 3)]`, each times `{0}`.

## 3. Do `r` states suffice?

The question: is there an orthonormal basis `e_i` of `K^r` with `F(sqrt(rho) e_i / |sqrt(rho) e_i|)` equal for all `i`?
- `r = 2`: yes for `d = 1, 2, 4`, by Borsuk-Ulam.
- `d = 1`: yes for all `r`, Yamabe-Yujobo (recalled, not checked).
- `d = 2`, `r = 3`: yes (`sketch`, below; not checked by a second reader).
- otherwise: `guess` yes, with the numerical evidence below.

**Sketch for the qutrit.** Let `M` be the set of orthonormal bases of `C^3` up to phases and cyclic order; it is
`U(3)/N`, `N` the diagonal unitaries extended by cyclic permutations. With `g = f_1 + i f_2` and `w = exp(2 pi i/3)`, the numbers
`sum_i w^(ij) g(e_i)`, `j = 1, 2`, are a section of a complex bundle of rank 2 over `M`, zero exactly at the bases wanted. Its Euler
class modulo 3 is `x . 2x = 2x^2`, where `x` in `H^2` comes from the cyclic group. The kernel of
`H^4(BN; F_3) -> H^4(M; F_3)` is spanned by `c_2`, `c_1^2` and `c_1 x`, the `c_j` being the Chern classes of `C^3`. Here `c_1 x = 0`, and on
the diagonal unitaries `c_2` and `c_1^2` restrict to independent polynomials while `x` restricts to `0`. So `x^2` is
not in the kernel, the class is not zero, and every section has a zero.

**Checked how** (`numerical`, floating point, scripts and outputs in `scratch/book-equal/`).
- *Bases* (`bases.py`). Random `rho`, `d` random costs of degree 4 or 6 in `psi`, nonlinear least squares over orthonormal bases of `K^r`,
  counted as found when the costs agree to `1e-10`. Every case with `r >= 3` was solved: `d = 1` and `d = 2` with `r = 3, 4, 5` (20 cases each),
  `d = 4` with `r = 3` (10 cases). States pure and `rho` reproduced to `1e-13`. This tests the theorem and the question at the same time.
- *Misses.* For `r = 2`, where Borsuk-Ulam guarantees a solution, the solver missed 8 of 50 cases on the first run. Most have a nearly pure `rho`, for which the
  costs are very steep in the basis. All 8 were solved from starting points spread over the states instead of the bases (`miss.py`).
  So a miss of this solver means nothing, and random costs are a mild test.
- *Interval* (`interval.py`). Complex qutrit, one observable and one cost of degree 6, 8 cases, 3 levels each between two attained ones, 9-state
  preparations: 23 of 24 solved to `1e-14`, the last one on a retry with more starts (`interval4.py`).
- *Disconnected set* (`xyz.py`). Linear programs at 11 values of `c_1` agree with the text.
- Not tested: the qutrit sketch as such, the orbits of Section 4, and step 3 as an algorithm.

## 4. Where else the proof works

**General form** (`proved here`; it is the proof of Section 1 read again). *Let `X` in `R^n` be compact, and let every nonempty
piece cut from `X` by a closed half-space have no holes of dimension below `d` (every map of a sphere of dimension
`< d` into it contracts). Then for any continuous `F : X -> R^d` every point of the convex hull of `X` lies in the convex hull of one fibre of `F`.*
- The sphere `S^d` in `R^(d+1)`, for every `d`, not only 1, 2, 4.
- Orbits (`sketch`, uses recalled facts of Bott and Atiyah: on an orbit of a compact connected group in its Lie algebra, linear functions
  have simply connected minimum sets and only even indices). Then `d = 2` holds. For the unitary group: if `rho` is a mixture of
  states with a given spectrum, it is a mixture of states with that spectrum that agree in any two continuous costs.

## Rejected formulations

- *The seed's proof.* Take for `s(c)` the lowest eigenvector of `H_c`. It is continuous once the lowest level of `H_c`
  is simple for all `c`, and this can be arranged: matrices with a double lowest level form the image of a manifold of codimension
  `d+1` (lowest value, a 2-plane, any larger matrix on the complement; higher multiplicity is included), so
  smoothing `c -> H_c` and adding a small constant matrix avoids them. Correct (`proved here`), also for `r = 1, 2` and quaternions,
  and explicit; but it needs Sard's lemma in its easy case and a dimension count. It says where 1, 2, 4 comes from in another way.
- *Filter to `rho = 1/r` first.* Not needed: with `h = <H> - tr rho H` nothing uses the rank of `rho`.
- *An interval of `c` for general costs, or one general cost at a prescribed value.* False, Section 2.

## Loose ends

- `r` states for `d = 2`, `r >= 4`, and `d = 4`, `r >= 3`.
- For primes `r >= 5` the same Euler class is `-x^(r-1)`; whether it survives in `M` I did not decide.
- Which other sets of pure states have half-spaces without low holes. Product states do not.
