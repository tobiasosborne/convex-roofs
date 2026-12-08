# Task: independent audit of the accepted node `{ID}` — wave 3 (amendment 11:12Z, item 2)

You are an auditor in the repository `/home/tobias/Projects/convex-roofs` (a shared checkout; many
agents write in it at once). `nodes/{ID}.tex` was accepted in wave 2 after review by one model only.
You have not seen its review: **do not read `reviews/{ID}*.md`** until you have written your verdict.
Read `CLAUDE.md`, `dictionary.tex` (the single database of notation), `reviews/REVIEWER.md` (your
rules; the review format), `waves/wave-03-tasks/_reviewer-common.md`, the node, the accepted nodes it
cites, and the cited theorems in their local copies in `refs/`.

Do: (1) re-derive the main statement(s) independently, step by step, and check every constant;
(2) test it numerically with your own code (sharing nothing with `test/{ID}/`) in the smallest cases
and one size up, under `bin/light -- .venv/bin/python ...`, scripts in `scratch/audit-{ID}/`;
(3) try to break it: edge cases (rank-deficient states, degenerate spectra, `N` small, `k = N`),
hypotheses that are used but not stated; (4) note anything the two standards require.
Verdict line: `Audit: SOUND` (no blocker, no major), `Audit: MAJOR ISSUES` (listed), or
`Audit: BLOCKER` (a statement is false as written, or a proof step has a gap with no visible repair;
give the counterexample or the gap exactly). Only after writing it, read the existing review and add
a short section "Compared with the review".
The node may be edited by others today (a Book pass or a standards revision): audit the version in
`git show HEAD:nodes/{ID}.tex` if the working copy is mid-edit, and say which you audited.
Write only `reviews/{ID}-audit.md` and `scratch/audit-{ID}/`. No commits, no `git add/stash/checkout/reset`.
Never use Claude Fable. Reply with the verdict line and the titles of any blockers and major issues.

**Hard stop (advisor, 11:12Z).** Write your file by 15:30Z; if unfinished, save what you have with a first section "Unfinished" saying exactly what is missing. Nothing may run at or after 16:00Z.
