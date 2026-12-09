# Task: apply the round-1 reviews of rb-setup and rb-real (Astra, author's side)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the reviews (Muse, round 1):
`reviews/rb-setup.md` (**ACCEPT**: four minors, two nits, to be fixed without another review, CLAUDE.md rule 9) and
`reviews/rb-real.md` (**FIX NEEDED**: nothing false; one major — Statement 3, step 1 proves the chord cost but not
the lower bound: the missing convexity argument — four minors, two nits), the reviewer's code
`scratch/rb-setup-real-review/check_review.py` (read only), the nodes `nodes/rb-setup.md` and `nodes/rb-real.md`,
`print/FORMAT.md`, and `dictionary.tex` § "The rebit" (use its symbols; resolve the clashes the review names).
Accepted rebit nodes now: `rb-toeplitz`, `rb-shape`, `rb-bosons`, `rb-formation`, `rb-closed`, `rb-analysis`;
cite them by statement number where useful.

**Do.** In each node fix every finding exactly as its review asks: for `rb-real` first the major (prove the lower
bound in Statement 3, step 1, as a structured step), then the minors and nits; for `rb-setup` the minors and nits.
Change no statement's content beyond what a finding asks. End each node with "Review r1: responses": each finding
number and what changed (or, if you disagree, why). Keep `status: "draft"` in both. Rerun both checks.

**You may write only:** `nodes/rb-setup.md`, `nodes/rb-real.md`, `test/rebit/rb-setup/`, `test/rebit/rb-real/`,
`runs/rebit/rb-setup/`, `runs/rebit/rb-real/`, `scratch/rb-setup/`, `scratch/rb-real/`.
