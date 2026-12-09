VERDICT: ACCEPT

# Review of rb-analysis — round 1

Reviewer: Muse (muse-wonder-full-1.0). Author: Astra, another provider.
Node: `nodes/rb-analysis.md`.
Check: `test/rebit/rb-analysis/check_rb_analysis.py`, data in `runs/rebit/rb-analysis/`.
My own code: `scratch/rb-analysis-review/attack.py`, output in `scratch/rb-analysis-review/attack-out.txt`.

I found no false numbered statement, and no blocker or major issue.
Every statement is true, and each proof gives a complete argument,
because the few compressed steps below are all short standard facts.
The node is in the house format, with named hypotheses H1–H4 and
structured steps, and it meets the two standards, subject to the
notes below. The statement numbers in accepted `rf-duality`
(Statements 1–3) and `rb-toeplitz` (Statement 4) are the right ones.
What remains is minor and can be fixed without a second round.

## Blockers

None.

## Major issues

None.

## Findings

1. **[minor] Statement 1, Step 1 (lines 50–54): the citation is by
analogy, and the supporting plane is compressed.** `rf-duality`,
Statements 1–3, are stated for all rays and states of a Hilbert
space, but here `f` lives only on the circle, so they do not apply
word for word. The text says "the arguments of", and that is the
truth, but the front matter lists the statements as dependencies.
Inside the step, the hull in three dimensions, its compactness, the
supporting plane, the contact description and rim continuity share
one step. The sentence "A vertical limiting plane would support
the disc at an interior point" stops before it says that this is
impossible, and it omits the convergent subsequence of unit
normals. *Fix:* split Step 1 into sub-steps, adapt the
nearest-point argument of `rf-duality`, Statement 2, Step 5, to
the hull of `(u, f)`, and write the dependence as that argument.
No statement changes, because each fact is true.

2. **[minor] Statement 1 (lines 38 and 66): the test form of the
equation needs three words made exact.** "Touching" is not defined
in the node, but it is the dictionary touching test, so the
statement should name that entry and say that the Hessian is at
the point of contact. The characterisation also needs equality on
the rim, because a convex function far below the roof can pass
both tests with only an inequality on the rim. In the uniqueness
step, "take a supporting plane `y` there" must say that `y`
supports the roof at `m`, not the competitor, since only then does
`\phi` lie above `v(m)` and below `v` on the rim. *Fix:* add these
three precisions. The argument itself is correct, and it is the
argument of Oberman–Silvestre, Definition 2.1, in reverse order.

3. **[minor] Lines 34 and 146: two symbols clash with the
dictionary.** The dictionary reserves `\lambda_{\min}` for a state
on its support and writes the least eigenvalue of any other
Hermitian matrix as `\lambda_{\rm low}` ("Least eigenvalues"), so
`\lambda_{\min}(D^2 R_f)` should be `\lambda_{\rm low}(D^2 R_f)`.
It also reserves `\omega` for a frequency and writes a modulus of
continuity as `m_f` ("Oscillation, modulus" and the table of
clashes), so the angular modulus `\omega(h)` needs a local name
such as `m_f^{\rm ang}(h)`, defined as here. The constant
`B = \max f - \min f` is the dictionary `\operatorname{osc} f`.
*Fix:* rename these three symbols. Nothing else changes.

4. **[minor] Statements 3 and 5 (lines 178 and 319): two
variational identities are used one step past their proof.**
Statement 3 takes its lower bound from "the same relative
entropy identity as in Statement 2", but Statement 2 fixes the
mean, and the bound drops that constraint, so the minimiser there
is the density proportional to `e^{-g/\tau}` itself.
Statement 5 says "Equivalently `dR_{f,\tau}/d\tau = D` by the
price formula", but the envelope step for a change in `\tau` is
not the `m`-derivative proved in Statement 2. *Fix:* one sentence
each. Both identities are true, and I checked the second by
finite differences, so no new proof is needed.

5. **[minor] Statement 6 (line 341): the slope whose velocity is
`n` is not defined in the statement.** The ratio
`\theta'_1/(-\theta'_2) = \gamma_2/\gamma_1` belongs to the curve
of slopes along which the two well heights stay equal, which the
proof constructs but the statement never names. A reader of the
statement alone cannot tell which motion of the slope is meant.
*Fix:* name that curve in the statement, or move the ratio to the
proof as a step claim. The number is correct.

6. **[nit] Lines 440 and 442: one stale status claim and one
loose citation.** "The shape catalogue in `rb-shape` is a separate
draft, not yet reviewed" is no longer true, because `dag.md`
records `rb-shape` as accepted after round 2. Status lives in
`dag.md` in any case, so the parenthetical can go. The `dag.md`
row for this node also lists `rb-shape` as a dependence, but the
node does not use it, so the orchestrator should align the row
with the front matter. At line 442, "`bo-freebose`, Statement 1"
points to a statement with no printed number, because its title
is "The same fixed rays at finite occupation and in the limit".
The first statement is meant, and its display (1) there, with
eigenvalues `k, -k`, does give `\sinh(k)/k`. *Fix:* drop the
stale sentence, and cite `bo-freebose` by that title or display.

7. **[nit] Statement 4 (lines 201–210) and the check: two scopes
to state plainly.** The expansion with `\alpha_*` and `H_A` is
proved only when `m` is in the two-dimensional interior of the
contact polygon, because Step 3 corrects the mean inside a disc
around `m`. On a chord the statement gives the weights only, so
the expansion should not be quoted there from H3 alone, and
page 3 should not show it there. H2 also defines `D` only
against `\nu`, but the proofs use `D(\mu \Vert \sigma)`, so one
line should give the general pair. In the check, line 130 asserts
that a grid linear programme lies below the continuum mean cost.
That is not a theorem, because a grid programme bounds the roof
from above, and it holds here only because the grid error is
smaller than the thermal gap. *Fix:* say the three scopes, and
label that assertion as a property of these grids, as the node
already labels the checks numerical.

## The two standards

**Elementary.** Weak convergence is defined where it is used
(Statement 4), and the Bessel functions are defined by their
integral (Statement 2), with the von Mises name given once in
passing. The Monge–Ampère name is given once, and the equation
itself is stated as the two touching tests, which need only
second derivatives along lines. The only tools past the baseline
are named theorems of first analysis and probability courses:
the implicit and inverse function theorems, and sequential
compactness of laws on a compact circle. No notion is used
without a definition here or in the dictionary, apart from the
touching test in finding 2, which the dictionary does define.

**From the Book.** See the last section.

## Checked

1. **By hand, every proof.** Statement 1: the segment from
transferring weight between two contacts, the rim estimate
`\int |u-v|^2 d\mu = 2(1-m\cdot v)`, the uniqueness test with
`\phi = y + \epsilon(|w|^2-1)`, the unique slope from a chord
and a tangent at one contact, and the cubic seam, where the
one-variable function that is `-1` then `4z^3-3z` is convex and
lies below `\cos 3\theta` on the rim. Statement 2: the arc bound
`K \cdot (u-m) \ge |K|(1-r)/2`, the price identity with
`a_\tau = -\tau \log Z_\tau`, and `dm = \operatorname{Cov}(u)
db_\tau/\tau`. Statement 3: the two corrections and their costs,
the blur factor `\sin h / h` and density bound `\pi/h`, the
constant `1/5` from `s \ge 5/6`, and the Laplace constant
`(2\pi g'')^{-1/2}` per quadratic zero. Statement 4: the arc
identity in Step 2 by direct expansion, the `o(1/L)` correction
of the observed weights, the product weights on the square, and
`H_A = \tfrac12 \log(2\pi)` at the centre. The oscillating wells
in the remark also check: with `L = \log(1/t)`, the half-width
has `dW/dL = e^{-L/2}(-(2+\sin\log L)/2 + (\cos\log L)/L)`, whose
bracket is at most `-1/3` for `L \ge 6`, so the width increases
strictly in `t`. Statement 5: `CK' = v` and the orthogonality
that makes the residual an affine-fit residual. Statement 6:
`\theta'_j = (n\cdot u'_j)/\gamma_j`, the two projections are
`\pm\sin\delta`, the normal speed `A = \sum_j p_j
(n\cdot u'_j)^2/\gamma_j`, and the signed-first-moment argument
that bounds `|b_\tau - b_0|` by a multiple of `\tau`.
The prior-work numbers also check in the local copies:
Oberman–Silvestre, Definition 2.1, Theorem 2.2, §2.3 Lemma 1 and
Theorem 3.2, and Wainwright–Jordan, Proposition 2, equations
(3.41a,b) and Theorem 1, say what the node says they say.

2. **Author's check, rerun.** `bin/light -- .venv/bin/python -I
test/rebit/rb-analysis/check_rb_analysis.py` passes. It rewrote
only the commit stamp in both files under `runs/rebit/rb-analysis/`,
because HEAD had moved, and every number was identical. I
restored both tracked files with `git show HEAD:<path> > <path>`.
Every number quoted in the node's check section matches
`checks.json`: the reintegration errors, the derivative error
`1.36\times10^{-10}`, the angle-ratio error `7.35\times10^{-11}`,
the curvature `1.69634702` and the thermal value `1.69635259`
at `\tau = 10^{-5}`. The check imports no project solver, and
its refusal of `\tau \le 0` and of a rim mean is tested.

3. **My own code, an independent way throughout**
(`scratch/rb-analysis-review/attack.py`, no import from `src/`).
The Gibbs slope is solved by root-finding on the mean equations
with continuation in `\tau`, on grids of my own sizes, and the
cold roof by a linear programme over 7200 or 14400 atoms. The
von Mises case at radii `0, 0.3, 0.8, 0.98` matched the node's
slope, price and density to at most `2.2\times10^{-12}`, with
the Bessel ratio re-evaluated from the node's own integral. For
a random cubic cost at `m = 0.35 + 0.2i`, the fitted price fell
towards the linear-programme roof from above, the mean cost lay
between them, and the explicit Statement 3 bound held at each
`\tau`. At the centre for `\cos 4\theta` the fitted price equalled
`-\tau\log I_0(1/\tau)` to twelve places, and the corrected
constant reached `0.918813` at `\tau = 10^{-3}` against
`\tfrac12\log(2\pi) = 0.918939`. At the centre for
`\cos 3\theta` it reached `0.918876` at `\tau = 5\times10^{-4}`.
For atoms: the off-centre square weights matched the product
formula to `8.7\times10^{-7}`, the triangle weights matched the
barycentric weights to `2.1\times10^{-6}`, wells of curvatures
`12` and `4` split `0.36604` to the narrow pair against the
predicted `0.36603`, and the quartic pair in the unequal-order
cost took `0.9067` then `0.9684` of the mass as `\tau` fell from
`10^{-3}` to `10^{-5}`. For bending: second differences of
linear-programme roofs across the chord gave `1.69589` and
`1.69677` at steps `0.01` and `0.02`, against the formula's
`1.69635`, with no bending along the chord, and
`\tau/\operatorname{Var}(n\cdot u)` gave `1.696403` at
`\tau = 10^{-4}`. On the cubic seam the programme matched the
piecewise formula to `1.6\times10^{-7}`, with second differences
`0` inside the triangle and `12.72` centred at `z = 0.53`, as
`24z` gives. The reweighting derivative matched minus the
residual mean square to eight places, and finite differences of
the price in `\tau` matched `D`. Reintegrating 15 sampled rows
of `cooling.json` on my own grid, from the stored `a` and `b`
alone, gave a worst error of `7.7\times10^{-11}` in mass, mean,
value and mean cost, so page 3 can trust the documented form
density `= \exp((y-f)/\tau)` with first coefficient `m`.

## Is this the natural form?

Yes. One object runs through the node: a supporting plane and
its gap `g` on the rim. The zeros of `g` are the cold atoms, the
orders and widths at those zeros choose between them on cooling,
and the two widths at the ends of a chord fix how the roof bends
across it. That is the form a reader can hold, and the node's
own closing remark already says it. I would make two small
sharpenings in the same spirit. Statement 4, Step 2 of the
selection is the feasible weight closest in relative entropy to
the normalised widths `A_j/\sum_j A_j`, since `H_A` differs from
that relative entropy only by the constant `\log \sum_j A_j`.
That sentence is the memorable form of the second choice, and
the expansion then prices exactly that distance.
Statement 6 says that the reciprocal curvature is affine along
a chord, and one clause more would name the mechanism: the two
endpoint compliances `p_j/\gamma_j` add, times the lever
`\sin^2\delta`, as compliances in series do. The explicit
constant in Statement 3 is not beautiful, but its use is a
guarantee at fixed `\tau`, and the node rightly puts the sharp
leading term first. I would not restate anything.
