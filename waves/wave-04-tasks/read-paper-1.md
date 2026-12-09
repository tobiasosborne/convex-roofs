# Task: an independent reading of the rebit paper v1 (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `CLAUDE.md` "The two standards" (from the Book;
elementary and self-contained), `waves/wave-04.md` ("Super solid", "What the advisor does not want"), `rebit/summary.md`
(the house register: every section of the paper should open the way the summary does, picture and plain statement
first), `dag.md` (rebit rows: the truth about status **now**; several nodes were accepted after the paper was written),
and then the paper itself: `print/out/rebit-paper.pdf` (35 pages; render pages to PNG if you read better that way) with
its source `rebit/paper.md`. The nodes it cites are `nodes/rb-*.md`; the numbers come from `runs/rebit/` via
`scratch/rebit-paper/numbers.py`. The brief gave this reading to Muse; Muse is on hold, and you did not write the paper.

**Your job.** Read it as a referee who must decide whether it meets the two standards, and as the student it is written
for. Report: (1) every statement that is false, or proved on the page with a gap (check the hard ones against the node
and, where cheap, by your own code under `scratch/read-paper-1/`); (2) every place where the paper's status words are
wrong against `dag.md` now (a "not yet reviewed" on a node now accepted, or the reverse); (3) every section that does not
open picture-and-plain-statement first, or uses a name (Toeplitz, Verblunsky, Fejér–Riesz, Monge–Ampère) before the
plain statement; (4) every citation not by number or to a source not read locally; (5) every number typed by hand
rather than read from `runs/rebit/`; (6) where the reader gets lost (a symbol used before it is defined, a step too
compressed); (7) the pages where the typesetting fails the reader (holes, splits, overflow): list page and fault; (8) the
three changes that would most improve it.

**Write** `reviews/read-paper-1.md`: a verdict line (`READY`, `CHANGES`, or `NOT READY`), then findings numbered by
section with severity (blocker / major / minor / nit), then the three changes. Under 1500 words.

**You may write only:** `reviews/read-paper-1.md`, `scratch/read-paper-1/`. Do not edit the paper.
