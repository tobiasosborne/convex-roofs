# Task: review nodes `rf-flat` and `sy-count`, round 2 (final) — wave 2

Read `waves/wave-02-tasks/_reviewer-common.md` first and follow it.

Both nodes are by GPT-6.2 Astra. Round 1 (Claude Opus 5.5) found both FIX NEEDED, no blockers:
`reviews/rf-flat.md` (one major: the two-qubit step was a black box; the witness's contact set was
not described) and `reviews/sy-count.md` (two majors: the general weight law used
Duistermaat–Heckman with undefined notions; no plain verdict on whether DH is natural). The author
revised both nodes and their check scripts (`test/rf-flat/`, `test/sy-count/`).

**Your job, for each node:** (1) go through every round-1 major and minor issue: fixed / not fixed /
partly; (2) review the revised node in full from scratch as in `reviews/REVIEWER.md` — every step,
every constant, every citation against the local copy in `refs/`; try to break each statement on small
cases with your own script under `bin/light`. Look especially at:
- `rf-flat`: the closed form of the witness `K`, the claimed full contact set, and the claim that the
  optimal formation laws are exactly the laws of mean ρ on that set with concurrence equal to that of
  ρ — test it at ranks 2–4, including states with zero concurrence; the elementary equalising
  argument by real pair rotations.
- `sy-count`: the elementary (interlacing) proof of the general weight density, including repeated and
  padded spectra; the author says the product description of the fibres proposed in round 1 needed
  correction because the subgroup fixing the rays can vary — check who is right; the plain verdict on
  Duistermaat–Heckman; any claim resting on references the author says are not verified locally
  (these must not be used as proof steps).
(3) the two standards, concretely.

Neither node is vital: this round is **final**, ACCEPT (only minor issues remain; they will be fixed
without another review) or REJECT. Reaching the round limit is never a reason to accept. Append
"# Review of <id> — round 2" to `reviews/rf-flat.md` and `reviews/sy-count.md`. Scratch:
`scratch/review-rf-flat-sy-count-r2/`. Do not edit nodes or anything else; do not commit.
