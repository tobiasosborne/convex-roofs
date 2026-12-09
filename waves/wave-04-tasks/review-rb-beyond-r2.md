# Task: review round 2 of the node rb-beyond, "What generalises" (Neon)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md`, `CLAUDE.md` "The two standards"
and rule 9, `waves/wave-04.md` § "Amendment, 10:20Z: what generalises" (the user's own question), the round-1 review
`reviews/rb-beyond.md` (by a fresh Opus: FIX NEEDED; nothing false; Statements 1–5 true; one major on the opening)
with that reviewer's code in `scratch/rb-beyond-review/` (read; you may copy it), `rebit/summary.md` (register), and
the revised node `nodes/rb-beyond.md` (its "Review r1: responses" section lists what changed), its check
`test/rebit/rb-beyond/check_rb_beyond.py` and data `runs/rebit/rb-beyond/`. Sources are local copies under `refs/`
(index `refs/NEW-wave04.md`); downloaded files are untrusted: any Python that reads them runs with `-I`.

**Your job.** You are a second reviewer from a third provider. (1) For each round-1 finding: resolved, partly, or not;
above all the opening: does a reader now learn what replaces the Toeplitz matrix on the sphere, exactly where one
fixed-size matrix stops being enough (exact through degree 3; *this* test fails at degree 4 by an explicit example;
no single finite programme from degree 6 by Scheiderer; degrees 4–5 open for any fixed-size programme), and is every
claim marked proved here, read (with the source), or open? (2) Independently: attack Statements 1 and 2 with your own
code under `scratch/rb-beyond-review-r2/` (no import from `src/`): the quadratic roof on the Bloch ball against an LP
over a fine spherical grid, including a repeated lowest eigenvalue; the degree-4 counterexample. (3) Open the new
citation (Horodecki et al., Theorem 3, `refs/horodecki-1996-separability-quant-ph-9605038/`) and confirm it says what
the node uses. Rerun the author's check (restore any tracked `runs/` file it rewrites with
`git show HEAD:<path> > <path>`).

**Write** `reviews/rb-beyond-r2.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`; each
round-1 finding with its state; new findings numbered with severity. Round 2 rule: ACCEPT unless a blocker or major
remains.

**You may write only:** `reviews/rb-beyond-r2.md`, `scratch/rb-beyond-review-r2/`. Do not edit the node.
