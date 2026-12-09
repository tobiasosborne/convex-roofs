# Task: review round 1 of `qb-moments` (Opus) — wave 5, vital

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (format,
verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards" and rule 9,
`print/FORMAT.md`, `dictionary.tex` § "The qubit", `waves/wave-05.md` (row `qb-moments` and
"Solid"), and the node `nodes/qb-moments.md` (author: Astra, another provider), with its code
`src/qubit/moments/`, tests `test/qubit/moments/`, data `runs/qubit/qb-moments/`.

**Your job.** Decide whether every numbered statement is true and proved on the page, whether the
printed degree-2 and degree-3 matrices are right entry by entry (rebuild them yourself from random
spinors by direct tensor products, in your own code under `scratch/review-qb-moments/`; import
nothing from `src/`), whether exactness through degree three is proved (check the citations of
Eckert et al. Thm. 6.2 and Horodecki 1996 in `refs/` by number, and of `rb-beyond` Statements 1–5),
and whether the quartic at the centre is right: rerun the exact certificate, recompute the relaxed
value at four bosons and the roof bracket independently (a grid or exchange method of your own),
and check the five-boson number and how strongly it is stated (the author reports reduced solver
accuracy at levels five to seven). Check the claim about which quartic is "smallest". Check that
"On the circle" cites `rb-toeplitz`, `rb-bosons` correctly, and that what is claimed as ours is
only the reading, not the mathematics. Run the tests under `bin/light`.

**Write** `reviews/qb-moments.md` in the format of `reviews/REVIEWER.md` (round 1). Round 1 rule:
ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/qb-moments.md`, `scratch/review-qb-moments/`. Do not edit the node.
Reply with the verdict line and the titles of the blockers and major issues.
