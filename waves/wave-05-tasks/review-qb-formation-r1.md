# Task: review round 1 of `qb-formation` (Opus) — wave 5, vital

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (format,
verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards" and rule 9,
`print/FORMAT.md`, `dictionary.tex` § "The qubit", `waves/wave-05.md` (row `qb-formation`, its six
"Leads" and "Solid"), and the node `nodes/qb-formation.md` (author: Astra, another provider), with
code `src/qubit/formation/`, tests `test/qubit/formation/`, data `runs/qubit/qb-formation/`.

**Your job.** Decide whether every numbered statement is true and proved on the page. In
particular: the concurrence on a two-dimensional support as a quadratic with the two product states
as roots, and the constant `k`; the canonical case span{00, 11} (`E_F = F(√(r_x² + r_y²))`); the
double-root case; the supports with no product state or only products; the general case by a push
of the ball (the node `qb-symmetry` is being written by another author now: check that what this
node uses of a push is proved here or clearly marked as needed from `qb-symmetry`); the claim that
the result agrees with Wootters' formula. Write your own implementation under
`scratch/review-qb-formation/` (import nothing from `src/`): Wootters' formula against the node's
ball formula on random rank-two states, the degenerate supports, states near the rim. Attack the
2×3 section (lead 6 was corrected by the author: check the correction, and the numbers for Flag,
Trine, Ladder and how strongly each is stated). Prior work: check every citation in `refs/` by
equation number (Wootters 1998, Hill–Wootters 1997 newly fetched, Uhlmann 1999,
Verstraete–Dehaene–De Moor 2001, Osborne, Regula–Adesso) and whether the node claims as ours only
the picture and the connections. Check "On the circle" against `rb-formation`, `rb-closed` by
statement number. Run the tests under `bin/light`.

**Write** `reviews/qb-formation.md` in the format of `reviews/REVIEWER.md` (round 1). Round 1 rule:
ACCEPT if only minor issues and nits remain. The node is vital (a third round is possible).

**You may write only:** `reviews/qb-formation.md`, `scratch/review-qb-formation/`. Do not edit the
node. Reply with the verdict line and the titles of the blockers and major issues.
