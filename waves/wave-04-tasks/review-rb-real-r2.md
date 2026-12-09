# Task: review round 2 of the node rb-real (Muse)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md`, your round-1 review
`reviews/rb-real.md` (FIX NEEDED: one major, four minors, two nits) with your code `scratch/rb-setup-real-review/`,
and the revised node `nodes/rb-real.md` (its "Review r1: responses" section lists what changed), its check
`test/rebit/rb-real/check.py` and data `runs/rebit/rb-real/`.

**Your job.** Check each round-1 finding: resolved, partly, or not. Above all the major: Statement 3, step 1 must now prove the lower bound (the author uses Jensen's inequality for every real ensemble, with the chord attaining it). Also check the new figure `runs/rebit/rb-real/reflected-pair.svg` and its generator `test/rebit/rb-real/draw_pair.py`. Check that nothing new is wrong: rerun your attack code (`scratch/rb-setup-real-review/check_review.py`) against the revised node and rerun the author's
check (restore any tracked `runs/` file it rewrites with `git show HEAD:<path> > <path>`).

**Write** `reviews/rb-real-r2.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`; each
round-1 finding with its state; new findings numbered with severity. Round 2 rule: ACCEPT unless a blocker or
major remains.

**You may write only:** `reviews/rb-real-r2.md`, `scratch/rb-setup-real-review/`. Do not edit the node.
