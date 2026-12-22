# `qb-cooling`: what was tried against the first draft

Author: Claude Opus 5.6, 2026-12-22. First the answers to review round 1 (`reviews/qb-cooling.md`, another instance of
the same model: FIX NEEDED, no numbered statement false), then the author's own attacks on the first draft, then one
list of what the next reader must read. The node is a `draft`.

# Answers to round 1

Every repair was re-derived before it went in. Where the text differs from the reviewer's, the reason is given.

## Major 1: the conjecture of `al-entropic`. Accepted, with a different and stronger repair

The objection is right: H6 asked for more than the conjecture does, so the claim was false as written. The reviewer's
repair (raise the cost to a constant away from the charged contacts) is correct, and it needs continuous second
derivatives near the contacts. That still leaves a gap to the conjecture, which only asks that they exist.

What I did instead. Smoothness of the cost was used in one place only, to show that a push of size `o(√τ)` across the
plane of the contacts costs `o(τ)`. At isolated contacts this follows directly from the second-order expansion of the gap.
- H5 now has two conditions: (i) the old integral condition, (ii) small pushes are cheap. Statement 3, step ⟨2⟩3, shows
  that (ii) holds for every twice continuously differentiable cost, so Statement 5 is unchanged.
- H6 now asks only for a continuous cost with `g = ½ v·G_j v + o(|v|²)` at each contact, `G_j > 0`. A cost twice
  differentiable at the contacts satisfies this.
- Statement 4, step ⟨1⟩2, proves (ii) from H6. In step ⟨1⟩5 the added `χ` need only be continuous.
- The clause on `O(τ^{3/2})` now asks for the remainder `O(|v|³)` at the contacts, not for three derivatives on the sphere.
  So texts 1a–1e were not needed. 1f is adapted.

**Which part of the conjecture is covered:** all of it at rank two, for every mean of full rank, including contacts that
lose their weight, plus the constant of order `τ`. Nothing at rank above two. This also closes the reviewer's optional
minor 8. The claim is as strong as the node, which is a draft.

**Test on the creased example** (`al-entropic`, Statement 5(b), strengths times eight): at the centre the pair `±x` gets
2/3, and price and weights agree to 1e-9. At `(0.2, −0.1, 0)` with the strengths `(1, 4, ½, 2)` of its check, times
eight, the difference is −1.1e-6 at τ=1e-5 and −1.1e-8 at 1e-7.

*A fault found by this test.* With the original strengths the difference stopped falling at 3e-6. The widest well reached
the edge of its patch and its tail was cut off. `warm_patches` now refuses such wells, and the test suite checks the
refusal. All other examples and the random attack were rerun with the guard: no number changed.

## Major 2: old results. Accepted

The conversions were checked by hand (cap radius `sin(h/2)`, `rλ_min = 1 − |r|`, `κ`, half the covariance, the field
bound).
- Statement 1: the derivatives are cited from `an-fieldfit`, Statement 2; the slope bound is replaced by its Statement 1(iii).
- Statement 2: a paragraph "What is old here" follows it. I went further than text 2a: the proof of the first display and
  the Lipschitz example are now citations of `al-entropic` 3(a) and 3(e)(i). Only the step to `Mh²/4` and the explicit
  constant are proved here.
- The header lists what is used. Since `al-entropic` is now used in Statement 2, "no proof here uses that node" (text 2e)
  would be wrong and is not adopted. Statements 3 to 6 do not use it, except that Statement 4, step ⟨1⟩5, uses the first
  display of Statement 2 (the mean cost tends to the roof).

## Major 3: the circle. Statement 7, with a proof

The statement is in the node with a structured proof. It lists every replacement, under the same weak hypothesis as H6.
Checked: the reviewer's list of replacements is complete, and the cited places of `rb-analysis` (step ⟨1⟩1 of
Statement 1, Statements 2 and 3) say what is needed. Numbers: the chord (−3.2e-6 at τ=1e-5), and new in `study.py` and
the tests, the open side of a triangle with three unequal wells (−7.0e-5 at 1e-5, −1.3e-6 at 1e-7; the third weight falls
to 1.4e-7).

## Minor points

1. Stale "(draft)": removed.
2. "exactly `s`": done.
3. Crossing contact curves: added to "What is not covered" with a short derivation. Rederived with the exact average
   over the azimuth, `e^{−a/2} I_0(a/2)`. `study.py` finds the slope 0.28209 in `log(1/τ)`, and `1/(2√π) = 0.28209`.
4. Statement 3(e), "with this `y`, `α` and `κ`": done.
5. Law of sines and the acute angle: done.
6. `E ≠ {0}`: done.
7. The formula for the degenerate example: added. The bound is 0.67517, the solver has 0.67512 at τ=1e-7. The node says
   that attainment is not proved.
8. Closed, see major 1.

# The author's attacks on the first draft

## The mistake of the first `al-entropic`, and why it is not repeated here

That draft claimed a rate from the number of rising directions alone. Here the rate is claimed only under H4 (the mean is
in the relative interior of the hull of the footprint) or for isolated nondegenerate contacts. Both counterexamples
known from that node and its review were run against the statements:

| Cost and mean | Hypothesis that fails | Slope of the excess (numerical) | Count of directions |
|---|---|---|---|
| `(z²−1/4)²` at `(√3/2,0,0)` | H4 | 0.7502 | 0.5 |
| `z²(1−z)` at `(0,0,0.4)` | H4 | 0.7000 | 0.5 |
| `z²(1−z)` at `(0.3,0,0)` | none (Statement 5 with `F` = the pole) | constant agrees to 9e-7 at τ=1e-7 | 0.5 |

These examples are cited from `al-entropic`; no proof here rests on them.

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

- `dag.md`, depends: `qb-setup, rf-duality, al-flow, an-fieldfit, al-entropic, rb-analysis`.
- `dag.md`, row: "for costs twice differentiable on the whole sphere" can become "for continuous costs twice
  differentiable at the contacts, which is the whole conjecture of `al-entropic` at rank two (draft)". Add Statement 7.
  The suite has 17 tests; the designed examples in the table are 12.
- The remark after the conjecture in `al-entropic` could point here once this node is accepted.

# What the next reader, from another provider, must read

All in `nodes/qb-cooling.md`. Nobody but its author has read the passages marked **new**.

1. **H5 and Statement 3 with its whole proof**, above all step ⟨1⟩4: the two-stage choice in ⟨2⟩1, ⟨2⟩2, ⟨2⟩3, and the
   QED step, which now uses H5(ii). The split of H5 into (i) and (ii) is **new**.
2. **H6 and Statement 4 with its whole proof.** **New:** the weak form of H6; step ⟨1⟩2, condition (ii); the continuous
   `χ` in step ⟨1⟩5; the last step under a remainder `O(|v|³)`. Question: does the expansion alone carry every step?
3. **"Prior work", "In this repository"**, against the conjecture in `nodes/al-entropic.tex` after Statement 5: is it the
   same assertion at rank two (factor 4 in the Hessian, twice differentiable, zero weights)? **New.**
4. **Statement 7 and its proof** (the circle). The statement is the reviewer's; the weak hypothesis and the written proof
   are **new**. Question: does any step of Statements 3 and 4 use the sphere and is missing from the list?
5. **Statement 2**: "What is old here", and steps ⟨1⟩1 and ⟨1⟩2, which now rest on the proof of `al-entropic` 3(a). **New
   wording.**
6. **Statement 1**, step ⟨1⟩2, and the slope bound in the paragraph after it: the conversions from `an-fieldfit`. **New
   wording.**
7. **Statement 5(a)**, steps ⟨1⟩1 to ⟨1⟩3, and **5(b)**. Read by one reviewer; 5(a) has no numerical check but the author's.
8. **Statement 6**: the weights and the constant.
9. **"What is not covered"**: contact curves that cross (**new**), and the degenerate contact with exponent ¾.
10. The paragraph on **prior work** in print: the search was short, and Hwang (1980) is known only second-hand.

# Round 3

Answers to the second reader (GPT-6.2 Sol, `reviews/qb-cooling.md`, round 3), by Claude Opus 5.6, 2026-12-22. Every
finding was checked before it was applied. No finding was rejected. Four are applied in a form other than the
reviewer's, and the table says where.

| Finding | Verdict | What changed |
|---|---|---|
| Major 1: overlapping patches count mass twice | Right, reproduced (8.5164 against 9.2095) | `warm_patches` refuses contacts at an angle of at most `2 * reach * sqrt(2 tau)`. Test with the reviewer's four contacts, and with a pair just inside and just outside the limit. The node states the limit. |
| Major 2: `warm_band` drops points before the fit | Right, reproduced (187.4938 against 186.9760; mean height 0.7 refused as outside the hull) | No point is dropped. The fit is repeated on a rule with 3/2 as many points each way, and a change above 1e-6 in the price over τ, the mean of `g/τ` or a second moment is refused. The height 0.135 now gives the closed form to 1e-9. The height 0.7 does so with `heights=[0, 0.7]` and is refused with `[0]`. All of this is tested. |
| Major 3: costs that are not finite | Right, reproduced | One check on every evaluated cost, in all three solvers and on the rotated grid of `warm`. Tests with NaN and infinity. |
| Major 4: Weed's Theorem 1 | Right. The local copy says `cᵀx_η − min cᵀx ≤ Δ exp(−ηΔ/R₁ + (R₁+R_H)/R₁)` for `η ≥ (R₁+R_H)/Δ`: the linear cost at the penalised minimiser, with Δ over the vertices that are not optimal | The paragraph is rewritten. It compares with our mean cost, `ατ + o(τ)`. |
| Statement 3, step ⟨1⟩4: transverse bound, ball map | Right | `e·Me = \|e\|² − (r·e)² ≥ (1−\|r\|²)\|e\|²` replaces the case distinction. The contraction maps the ball into itself, and the iteration is written out. Statement 7 uses the same bound. |
| Statement 4, error term | Right | Reworded: divide by `√τ`, the odd integral vanishes, the error is `O(√τ)`. |
| Statement 5(a), the strip is one-to-one | Right | The compactness argument is written out. |
| "Warm at every temperature" after Statement 5 | Right. The coefficient `3π/8 = 1.17810` was checked by quadrature: 1.17793 at x = 0.05 | Now a statement about the limit `τ → 0` only, with the hot end as the counterexample. |
| Contact sets on the circle; the two exponents; the edge example | Right | Table row, the sentence after the table and the sentence on Statement 4 changed. |
| Rebit coordinates, `R_f^ℝ` | Right | The order `(z,x)` is stated, and the circle roof is written `R_f^ℝ` in Statement 7. |
| Transport citations | Right, each checked in `refs/` | Hypotheses added for Carlier–Pegon–Tamanini, Nutz–Zhong, Aryan–Ghosal and Carlier–Malamut–Sylvestre. De March: what the theorem compares, and the reference densities in (5.7), which are constant for our `ν`. |
| Scope of the numerics; `laplace_weight` | Right | The node says what the off-axis test does and that a narrow feature can escape every grid. `laplace_weight` refuses a matrix that is not symmetric and positive definite. Test with `diag(−1,−1)`. |
| Opening example | Right | "A nonnegative price that vanishes exactly at the six corners". |
| "From the Book": 3(d) by a supporting line | Good | Applied. The proof no longer differentiates and no longer cites `al-flow`. |

Applied differently: Major 2 (a refusal and a list of heights, not a whole-sphere rule), Major 4 (own wording), the
strip in 5(a) and the paragraph after Statement 5 (own wording).

**Found on the way.** `warm_patches` had the same fault as Major 2. A mean that pulls the law to the edge of a patch gave
a wrong price without a warning: for `g = n_y² + n_z²`, contacts `±x`, `r = (0,0,0.085)` and `τ = 1e-4` it returned
82.5716, and the whole-sphere rule gives 82.1498. The solver now refuses when the fitted density at the edge is within
`e^{-18}` of its maximum. Tested. `study.py` also dropped points with `g/τ ≥ 200` in the circle example with the open
side; it no longer does.

**Reruns.** `study.py` and the three runs of `attack.py` were repeated with the repaired solvers. No run was refused. All
134 numbers of the attack files are identical. In `study.json` 47 of 991 numbers changed, by at most 7.4e-15. No number
quoted in the node moves. The files now also hold the SHA-256 of `cooling.py`, because the commit they name is the one
checked out during the run, before these repairs were committed. The comparison is
`scratch/second-reader-cooling/compare.py`. The suite has 22 tests and passes in about 12 seconds.

**Left for the orchestrator.** `status_note` in the head of the node still says that no other provider has read it. The
task said not to touch the status.

# Round 4: REJECT, and what was done with it

By the orchestrator of the track `second-reader` (Claude Opus 5.6), 2026-12-22. The verdict was final and is not overruled here: the node stays a draft. The reviewer found no fault in the seven numbered statements or
their proofs, in this round or in round 3. The four majors are right and are repaired, so that the lead can decide on a clean text.

| Finding | What changed |
|---|---|
| Major 1, `warm_patches` misses mass outside the patches | the rest of the sphere is sampled at the fitted slope and the solver refuses if more than 1e-7 of the mass is there; the node states what the sampling cannot see; the reviewer's cost is a test |
| Major 2, `warm_band` with one azimuth | at least 16 azimuths, second rule with shifted azimuths; tests: the reviewer's mean `(−0.975, 0, 0)` against an independent one-dimensional fit, and an aliased cost |
| Major 3, circle table, mean cost | the row carries its condition, and an example where it fails follows the table |
| Major 4, Nutz–Zhong, Aryan–Ghosal, Carlier–Malamut–Sylvestre | the missing hypotheses, read in the local copies (Definition 1.2; (H1)–(H5); the hypotheses of Aryan and Ghosal as the reviewer gives them) |
| Minors | all three applied |

The suite has 24 tests and passes. All four run files were made again: only the commit and the hash of the solver changed.
