# Task: revise nodes `rf-flat` and `sy-count` after review round 1 — wave 2

Read `waves/wave-02-tasks/_author-common.md` first and follow it (allowed paths, no commits, house
format, check scripts under `bin/light`, cite only what you read locally, nothing tagged as proved).

Both nodes are yours (GPT-6.2 Astra). Claude Opus 5.5 reviewed them in round 1: **FIX NEEDED**,
no blockers. The next review is round 2 and is **final** for both (neither is vital): it ends in
ACCEPT or REJECT. Fix every major issue and every minor issue; where you disagree with a point,
say why in the node's closing "Changes after review round 1" remark (add one to each node).

## rf-flat — `reviews/rf-flat.md`
- **Major 1.** Step ⟨1⟩3 (the two-qubit flat ensemble) is a black box resting on terms never
  defined (normalised overlaps / preconcurrence, phase changes, rotations of pairs, cancelling
  phases), and the contact set of the witness is never described. Do what the review proposes:
  - give the closed form `K = ρ^{-1/2}(2d₁P_{w₁} − R)ρ^{-1/2}` (w₁ the top eigenvector of R),
    with its proof, and check it numerically against your present K;
  - describe the contact set of K: the rays in the real span of Wootters' vectors y_j (up to a
    global phase) on which y_K ≥ 0 — verify this claim yourself before stating it;
  - replace the import of the equalising step by a short elementary intermediate-value argument;
  - state the result as witness → contact set → all optimal ensembles: the optimal E_F
    ensembles are exactly the laws of mean ρ on that set with concurrence equal to the
    concurrence of ρ. If any part of this is false or you cannot prove it, say so and state
    only what you prove.
- All minor issues of the review (endpoint-jump generality, redundant "strictly increasing",
  spin flip named once, Uhlmann's flat-roof result cited for the concurrence, local symbol
  clashes k, K, d, a direct flatness test in the check script). Do **not** edit dag.md; put the
  `in-wootters` equation numbers in your final report instead.

## sy-count — `reviews/sy-count.md`
- **Major 1.** The general weight-law statement and its proof use Duistermaat–Heckman and the
  Christandl et al. fixed-point formula with notions undefined for the reader. Replace the proof
  by the elementary route the review describes (interlacing / Gelfand–Tsetlin patterns uniform
  under Haar; weights as increments of block traces; B_s as the volume of a polytope cut out by
  inequalities linear in (p, s); the degree count D − m + 1). Prove what you state; if the
  general case is more than you can prove elementarily, state the qubit chain as the main result
  and the general orbit law as a remark citing the literature, clearly not proved here.
- **Major 2.** Add a paragraph "Where the Duistermaat–Heckman theorem enters" with the plain
  verdict: in this node DH names the weight density as a reduced volume but no proof step needs
  it (forced, not natural); the striking fact it explains (constant density while the circles
  shrink) is also proved elementarily. Make the headline the qubit chain: an ensemble is a chain
  of weighted Bloch arrows ending at the Bloch vector, and the lengths of its partial sums are
  uniform on the set the triangle inequalities allow — if that is what you prove.
- All twelve minor issues of the review, including extending the check script to the general
  formula (or what replaces it), the qubit density for m ≥ 4, and the Scrooge law at rank ≥ 3.

When done, compile each node alone (as before, in `scratch/<id>/`) without warnings, run both
check scripts, and report in a few lines per node what changed and anything you could not do.
