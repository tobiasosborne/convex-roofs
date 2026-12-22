# `qb-cooling`: what was tried against the first draft

**Not yet reviewed.** Author: Claude Opus 5.6, 2026-12-22. There is no review to answer. This file lists the
author's own attacks, what they changed, and where a reviewer should press. The node is a `draft`.

## Where to press first

1. **Statement 3(c), step ⟨1⟩4.** Everything else is Laplace's method or bookkeeping. The new step is the push
   `φ_d(n) = (n+d)/|n+d|` that corrects the mean across the plane of the contacts. It needs `d = o(√τ)`; the two-stage
   choice of `x_τ` in ⟨2⟩1 is there to get that from H5 although the error inside the plane is only `o(1)`.
2. **Statement 4, step ⟨1⟩5** (contacts that get weight zero). The upper bound raises the cost away from the charged
   contacts; the lower bound is a compactness argument on the weights.
3. **The O(τ^{3/2}) error** (Statement 4, last step). The numbers show O(τ²) when every contact is charged; only
   O(τ^{3/2}) is claimed.
4. **"On the circle".** The expansion on a chord is claimed by the same proof, not written out line by line, with one
   numerical check. It goes beyond the accepted `rb-analysis`, Statement 4.

## The mistake of the first `al-entropic`, and why it is not repeated here

That draft claimed a rate from the number of rising directions alone. Here the rate is claimed only under H4 (the mean is
in the relative interior of the hull of the footprint) or for isolated nondegenerate contacts. Both counterexamples
known from that node and its review were run against the statements:

| Cost and mean | Hypothesis that fails | Slope of the excess (numerical) | Count of directions |
|---|---|---|---|
| `(z²−1/4)²` at `(√3/2,0,0)` | H4 | 0.7502 | 0.5 |
| `z²(1−z)` at `(0,0,0.4)` | H4 | 0.7000 | 0.5 |
| `z²(1−z)` at `(0.3,0,0)` | none (Statement 5 with `F` = the pole) | constant agrees to 9e-7 at τ=1e-7 | 0.5 |

The proofs do not use `al-entropic`. It is cited for the first coefficient above, for the form of the second, and for
its conjecture, which Statement 4 proves for the qubit only.

## Attacks

| Tried | Outcome |
|---|---|
| Is H5 needed? A degenerate well whose centre is bent: `g = (z−h+y²)² + y⁴` at `(0,0,h)`. | Yes. H1–H4 hold and the expansion is false: constant 0.6752 against 0.5835. Now in "What is not covered", with a proof that it is strictly larger. |
| Means on an edge and on a face of the octahedron, where four or three contacts must lose all weight. | Statement 4 holds; convergence is a little slower (6.7e-7 and 1.6e-6 at τ=1e-7). No error rate is claimed there. |
| Contacts in a plane and on a chord, wells with odd third-order terms. | Agree (2.1e-7 and 5.8e-8 at τ=1e-7). |
| 24 random quartics at random means, contacts found numerically (`src/qubit/cooling/attack.py`). | 18 resolved, all agree. 6 unresolved by the search: no test. |
| A contact curve that is not planar; two contact circles with the mean inside. | Agree. |
| Equator with uneven walls, mean off the centre. | Agree (5.7e-8 at τ=1e-7), and so does the second moment of the limit law. |
| Two solvers sharing only the Newton step (whole sphere; patches at the contacts). | Same price to 1e-6, same slope to 1e-4 at τ=5e-4. |
| Statement 2 at 8 means, 3 temperatures, 2 costs with known roofs. | No violation. |
| The rebit on a chord with unequal wells. | Agrees (−3.2e-6 at τ=1e-5). |

A numerical fault found on the way: the first grid did not resolve the pole at τ=1e-7 (mean cost over τ 0.744 where the
trend said 0.700). The heights are now refined at scale τ near a pole and √τ near a circle.

## Not done

- No proof for contact sets of different dimension that must share the weight, for means on the edge of the hull of a
  contact curve, or for degenerate contacts in a plane. The node lists them.
- No statement at rank above two.
- Hwang (1980), the usual reference for Laplace's method on manifolds of minimisers, could not be obtained; it is cited
  through De Bortoli and Desolneux, and the node says so. The new sources were read at the cited statements, not in
  their proofs. The search for prior work on a fixed *mean* was short; no priority is claimed.
- The node was not run through `bin/roofs-pdf` (it writes outside this task's paths). Pandoc reads it and Temml sets all
  its formulas without an error.

## For the orchestrator

The `dag.md` row lists `qb-setup, rb-analysis`; the proofs also use `rf-duality` (3, 3(a)) and `al-flow` (1(a)–(d), 2).
`refs/README.md` needs rows for the five folders named in the node's last section.
