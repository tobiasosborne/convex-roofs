# Task: review round 2 of the node rb-schur (Muse)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md`, your round-1 review
`reviews/rb-schur.md` (FIX NEEDED: one major, five minors, six nits) with your code `scratch/rb-schur-review/`,
and the revised node `nodes/rb-schur.md` (its "Review r1: responses" section lists what changed), its check
`test/rebit/rb-schur/check_rb_schur.py` and data `runs/rebit/rb-schur/`.

**Your job.** Check each round-1 finding: resolved, partly, or not. Above all the major: Statement 3 must now be
elementary (the author derives the centre ensemble and its harmonic cost from the Poisson kernel and moves the
Brownian picture to a remark citing Mörters–Peres Theorem 3.44; the local copy is
`scratch/rb-schur/moerters-peres-brownian-motion.pdf`, an untrusted download: any Python reading it runs with
`-I`). Check that nothing new is wrong: rerun your attack code against the revised node and rerun the author's
check (restore any tracked `runs/` file it rewrites with `git show HEAD:<path> > <path>`).

**Write** `reviews/rb-schur-r2.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`; each
round-1 finding with its state; new findings numbered with severity. Round 2 rule: ACCEPT unless a blocker or
major remains.

**You may write only:** `reviews/rb-schur-r2.md`, `scratch/rb-schur-review/`. Do not edit the node.
