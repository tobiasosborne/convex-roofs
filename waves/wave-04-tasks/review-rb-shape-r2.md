# Task: review round 2 of the node rb-shape (Opus, fresh) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/review-rb-shape-r1.md`
(the round-1 brief: its standards and method hold), `reviews/REVIEWER.md`, `CLAUDE.md` rule 9, the round-1
review `reviews/rb-shape.md` (FIX NEEDED: one major, k = 3, 4 not worked out in full; minors and nits) with
its scripts in `scratch/rb-shape-review/`, and the revised node `nodes/rb-shape.md` (author Astra; its
section "Review r1: responses" says what changed; new: Statement 7, the cubic criterion via a three-cusped
curve; Statement 8, a classification of quartics by a finite root test of degree 16; Statement 9, the tree of
supporting slopes and the count of single-contact pieces, after `explore/rebit/ideas-neon.md` candidate 2),
with its check `test/rebit/rb-shape/check_rb_shape.py` and data `runs/rebit/rb-shape/`.

**Your job.** Round 2: decide whether the major is resolved and whether the new Statements 7–9 are true and
proved on the page. Attack them with your own code under `scratch/rb-shape-review-r2/` (no import from
`src/`): random cubics and quartics against an independent hull, the degree-16 test on hand-picked
boundary cases (a square about to split; corners merging; repeated roots), and Statement 9's count on
random costs of degree 3–6. If the check rewrites a tracked file in `runs/`, restore it with
`git show HEAD:<path> > <path>` (never `git checkout`).

**Write** `reviews/rb-shape-r2.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or
`VERDICT: REJECT`; then the status of each round-1 finding (resolved / not, one line each); then new
findings with severity; then "Is this the natural form?". Rule 9: round 3 happens only if round 2 still finds
a blocker (the node is vital); accept with minor fixes otherwise.

**You may write only:** `reviews/rb-shape-r2.md`, `scratch/rb-shape-review-r2/`. Do not edit the node.
