# Task: review round 1 of `an-equation` (Muse) — wave 5, vital

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (the
reviewer brief: format, verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards"
and rule 9, `dictionary.tex` (touching test, face, least eigenvalues, convex roof; § "The rebit",
§ "The qubit"), the `dag.md` row `an-equation`, and the node `nodes/an-equation.tex` (author: Opus,
another provider). It was attacked in wave 3 (`reviews/an-equation-attack.md`, eleven findings, all
applied); its check is in `runs/an-equation/` and `test/an-equation/`.

**Your job.** Decide whether every numbered statement is true and proved on the page (structured
proofs, named hypotheses), and whether the node meets the two standards. Attack it: the qubit (the
ball), the qutrit example of the full-rank part, faces of every rank, segments of zero length, the
sharp count `d² − 4`. Rerun the check; write your own small scripts under
`scratch/review-an-equation/` (do not import from `src/`). Check every citation against the local copy
in `refs/` by number (Oberman–Silvestre 2011; Uhlmann 2010; Bucicovschi–Lebl, Thm. 1.4, Ex. 5.6) and
against the accepted nodes `rf-duality`, `rf-continuity`, `rb-analysis`, `rb-shape`, `rb-beyond` by
statement number. The author flags two claims of the new paragraph "On the circle" as proofs carried
over to the disc rather than cited statements (that the convexity hypothesis of `rb-analysis` is
automatic there; the disc version of Statement 2(b)): check that carry-over.

**Write** `reviews/an-equation.md` in the format of `reviews/REVIEWER.md` (round 1). Round 1 rule:
ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/an-equation.md`, `scratch/review-an-equation/`. Do not edit the node.
Reply with the verdict line and the titles of the blockers and major issues.
