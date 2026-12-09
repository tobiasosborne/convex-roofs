# Task: review round 1 of the node rb-shape (Opus, fresh) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (the reviewer
brief: verdicts, what counts as blocker / major / minor / nit), `CLAUDE.md` "The two standards" and
rule 9, `print/FORMAT.md` (the house Markdown the node is written in), `dictionary.tex` § "The rebit",
`nodes/rf-duality.tex` (accepted; the node cites it), and then the node `nodes/rb-shape.md`
(author: Astra, another provider; it may cite `rb-toeplitz`, accepted in round 1 with minor fixes), with its check `test/rebit/rb-shape/check_rb_shape.py` and
data `runs/rebit/rb-shape/`.

**Your job.** Decide whether every numbered statement of `rb-shape` is true and proved on the page,
in the house format (structured Lamport proofs, named hypotheses, explicit constants), and whether it
meets the two standards (from the Book; elementary and self-contained, no jargon). Attack it: rerun the
check; try the smallest cases (`k = 1, 2`), degenerate ones (`|m| = 1`, `m = 0`, repeated roots,
`f̂_k = 0`, affine `f`), and random instances with your own code (write it under `scratch/rb-shape-review/`;
do not import from `src/`; `runs/rebit/core/pictures/` holds an independent tiling you may compare with). Check line by line the general structure for degree `k` (the bound on polygon corners and its
sharpness; the rule that finds every chord; what can happen at `|m| = 1`), and the complete tilings for
`k = 2, 3, 4` (closed formulas for the roof off the flat pieces), and the transitions in the quartic family. Check every citation against the local copy
in `refs/` (the node may cite Sanyal–Sottile–Sturmfels, *Orbitopes*, in
`refs/sanyal-2011-orbitopes-0911.5436/`).

**Write** `reviews/rb-shape.md`: a first line `VERDICT: ACCEPT` or `VERDICT: FIX NEEDED` (or
`REJECT`), then the findings numbered, each with its severity (blocker / major / minor / nit), the place
(statement and step), what is wrong and, where you can, the fix. Then a short section "Is this the natural
form?" with your view: is there a shorter or more inevitable statement or proof? Round 1 rule (CLAUDE.md
rule 9): ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-shape.md`, `scratch/rb-shape-review/`. Do not edit the node.
