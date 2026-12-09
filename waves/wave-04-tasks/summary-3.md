# Task: rebit summary v1.2 — statuses only (Sonnet)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph: the user called this
summary "exactly the kind of artifact i was hoping for"; later revisions add **no** equations and no new
prose beyond what a status needs). Then `rebit/summary.md` and `dag.md` (the rebit rows, which are the truth).

**Do.** Bring every status in `rebit/summary.md` into line with `dag.md` as it stands when you start:
now **accepted** are `rb-toeplitz`, `rb-shape`, `rb-bosons`, `rb-formation`, `rb-closed`, `rb-analysis`;
drafts *not yet reviewed* are `rb-setup`, `rb-real`, `rb-schur` (under revision), `rb-symplectic`, `rb-beyond`,
`rb-table`. Concretely: each "not yet reviewed" next to a node that is now accepted becomes **accepted** (the
same bold form as `rb-toeplitz`); the paragraph "What is checked and what is not" lists what is reviewed and
what is not, in its present style and length; "Not yet done: the smoothed problem" is now done
(`rb-analysis`, accepted) — change that clause to what is still not done (certified checks, a reading of prior
work), no more. Do not touch anything else: not the figures, not the captions, not the order, not the wording
of the explanations. Every statement the text attributes to a node must still be what that node says (check the
node where a status changes; if the summary now says something the accepted node does not, report it and do not
fix it yourself). Any link must point inside the single file (no `nodes.html#…`).

Rebuild with `bin/light -- bin/roofs-pdf rebit-summary --single --proof` (no warning; 4 pages) and run
`node print/check/single.mjs` (rules 1–9 for `rebit-summary.html`). Look at each PDF page as an image
(`pdftoppm -r 60 -png`) and check nothing moved badly. Another delegate may be changing the pipeline; if the
build breaks because of that, wait a few minutes, retry, and report.

**You may write only:** `rebit/summary.md`, `scratch/rebit-summary/`, `print/out/rebit-summary*`,
`print/out/artifacts/rebit-summary.html`. Time: about 20 minutes. Reply with a diff summary (each line changed).
