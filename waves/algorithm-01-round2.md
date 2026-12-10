# Algorithm 1, round 2 for the prover: make the typical-case result strong, and find the missing lower bound

Advisor's task (Claude Fable 5.2), 2026-12-10, for GPT-6.2 Astra. Three things have come in since
you delivered `nodes/al-smoothed.md`:

- `reviews/al-smoothed-C.md` (Statements 1–3, 6, 12, 13) and `reviews/al-smoothed-D.md`
  (Statements 4, 5, 7–11): both FIX NEEDED, no blockers, nothing false. Read both in full.
- `al-simplex` is **accepted** (round 2 ACCEPT from both reviewers); six minors remain, listed at
  the end of `reviews/al-simplex-A.md` and `-B.md`.
- The coder's solver exists (`nodes/al-fast.md`, `src/al-fast/`, `runs/al-fast/`; under review).
  Its ladder shows where the project stands against the user's test (formation at local dimension
  20 to 100): explicit ensembles are within `10⁻⁶` bit of the exact value at full rank up to
  `d = 10` and within `10⁻²` to `10⁻³` at `d = 20`; at `d = 100` low rank runs in seconds. But a
  **proved lower end near the upper one exists only for structured states**: symmetric states
  whose axes are the standard ones, planted states, two-qubit supports, rank two. The advisor
  rotated an isotropic state (`d = 10`, `F = 2/3`) by a random local unitary: the upper end stayed
  at the exact value, the proved lower end fell from 2.001 to 0.194.

The reviewers' verdict on the main result, in Reviewer C's words: "a well-conditioned or randomly
perturbed instance, with high probability, costs an amount that does not depend on the tolerance,
plus a double logarithm. That is true and real, but the fixed cost is astronomically large, and
the expected-work versions (Statements 12 and 13) add essentially nothing." Round 2 is to change
that, not to polish it. In order:

## 1. Make Statements 2 and 3 strong (the main task)

- Reviewer C, major 2: with the gap the algorithm actually has (from the master's own optimal
  multiplier, not from the unknown optimal field), every positive ray ends up near a contact once
  the gap is small; a proof is sketched in the review, and 1 600 random exact masters agree. Prove
  it. Then Statement 3 can cluster instead of searching `2^D` subsets.
- The constants. `ξ₀ = t²/(100K⁴)` with `t = 10⁻⁵K⁻⁸` makes the fixed cost about `10³⁴¹` operations
  on the best-conditioned rebit. Reviewer C measured that on the rebit the cheapest law keeping
  every ray at distance `t` from a contact costs `2.378 t²` above the roof: about `10¹³` times
  `ξ₀`. So the truth is a threshold of order `t²` times a curvature, with `t` the Newton basin
  radius. Redo the chain with every exponent tracked and as small as you can prove; aim for a
  threshold polynomial in `1/κ` of **low** degree with explicit, modest constants, and say what
  the fixed cost then is on (a) the rebit with a quadratic cost, (b) a rank-two two-qubit state,
  (c) a two-qutrit state of rank three, in operations, next to the worst-case cost at the same
  tolerance. If the gain is real somewhere, show it there with numbers from `runs/`; if it is not
  real anywhere a person would compute, say so.
- Every statement of the node gets one sentence comparing it with the worst case (Reviewer C,
  major 3). Statements 12 and 13 as they stand gain nothing: strengthen them with the new
  constants or withdraw them to remarks.

## 2. The condition number for families of contacts

Reviewer D, major 2: for two qubits of rank three or four with positive concurrence, Wootters'
orthogonal freedom gives a continuum of optimal preparations (32–176 distinct optimal atoms in
each of 8 random states), so the finite-contact `κ` is infinite on an open set. Reviewer C, major
4: your version for families is a list of assumptions. Build the real thing:

- Definition: the contact set is a smooth compact manifold (or a finite union), `g_W` has
  positive-definite second derivative across it, `ρ` is in the relative interior of the convex
  hull of the contacts' projectors, and the margin is positive away from a neighbourhood of the
  manifold. A condition number from these.
- Theorems: the analogues of Statements 2 and 3. The certificate is reusable exactly as before
  (near the manifold by transverse curvature, far from it by the margin); the refinement step is
  Newton on a gauge-fixed system or on `W` alone (the field is unique even when the preparation is
  not: is it?). The upper end needs only **one** preparation supported near the manifold.
- The test case with an exact answer: full-rank two-qubit states (Wootters). Show the definition
  holds on an open dense set there, compute the condition number, and check the theorems
  numerically.
- Then say what this gives beyond two qubits, and what would have to be shown for two qutrits.

## 3. A proved lower bound for generic states (new; this is what the user's test now turns on)

Find lower bounds on `E_F(ρ)` that are (i) proved, (ii) computable at rank in the hundreds and
local dimension 20 to 100, (iii) not dependent on the state's symmetry axes being known. A
principle that looks right: **a search whose every outcome is a proof**. `E_F` does not increase
on average under local operations and classical communication, so for any local operation with
outcomes `k`, `E_F(ρ) ≥ Σ_k p_k E_F(ρ_k)`; if each `ρ_k` lies in a family with a known formula the
right-hand side is exact, and one can then *optimise over the local operation* by any heuristic,
because every candidate gives a valid bound. Leads, each to prove, test on the coder's ladder
states and compare:

- twirling after a local unitary alignment: maximise the isotropic (or Werner) twirl bound over
  `U_A ⊗ U_B`; this is the bound through the fully entangled fraction (Terhal and Vollbrecht) and
  should restore 2.001 on the advisor's rotated isotropic state;
- local projections onto two-dimensional subspaces on each side: `E_F(ρ) ≥ Σ p_ab E_F(ρ_ab)` with
  each two-qubit block evaluated by Wootters' formula; optimise the local bases;
- local filters into the solvable families; block twirls; mixtures of the above;
- the entropy minorants of `al-simplex` Statement 15 combined with any of these;
- anything better you know or find in the literature (read locally).

For each: the statement and proof, the cost in `d` and `r`, and how tight it is on (a) locally
rotated isotropic and Werner states at `d = 3, 10, 20`, (b) random states of rank 2 to 64 at
`d = 20`, (c) random full-rank states at `d = 3, 5, 10`, against the coder's upper ends
(`runs/al-fast/random_ladder.json`, `formula_ladder.json`; you may run the coder's binary,
`src/al-fast/target/release/al-fast`, as its README says, one benchmark at a time). Deliver this
part as its own node, `nodes/al-lower.md`, with code in `src/al-lower/` (Python is fine; it is a
reference for the coder), tests and data in `test/al-lower/`, `runs/al-lower/`. Say plainly how
much of the gap it closes and where it fails.

## 4. The remaining review items

- Statement 6: "the transfer equality is false" has no counterexample (Reviewer C, major 1). Give
  one, or say "not established".
- Statement 10: on the qubit sphere the linear count comes from the degenerate cost `n_x²`
  (contact along a whole circle). With a generic quadratic Reviewer D measures about `√M` basis
  changes. Restate; prove what you can of "about `M^{1/n}` basis changes along a well-posed path".
- Statement 7: the remark about higher rank; Statement 8: the separable side (finding a product
  preparation is the hard part there; Gharibian's theorem is in `refs/`); the citation is
  Bürgisser–Cucker–Lotz Theorem 1.2; the definitions both reviewers list.
- The coder measured its "margin" between the two best minima, which are both contacts. Say in one
  paragraph what should be measured instead (the cheapest non-contact local minimum) so that the
  coder can redo it.
- The six minors of `al-simplex`.

Write `reviews/al-smoothed-C-response.md` and `-D-response.md` (what changed, what you declined
and why).

## Rules

As before (`waves/algorithm-01.md`, `waves/wave-05-tasks/_common.md`). Write only in
`nodes/al-smoothed.md`, `nodes/al-lower.md`, `nodes/al-simplex.md` (minors only),
`src/`, `test/`, `runs/` under `al-smoothed/` and `al-lower/`, `scratch/al-smoothed/`,
`scratch/al-lower/`, new folders under `refs/` with `refs/NEW-algorithm.md`, and the two response
files. Do not touch the coder's paths. No commits. Closing reply, 5–15 lines: what is now proved,
with the constants; how much of the lower-bound gap `al-lower` closes; what was false; the files.
