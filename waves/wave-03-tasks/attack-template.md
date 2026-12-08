# Task: attack the draft `{ID}` — wave 3 (amendment 11:12Z, item 1)

You are an attacker in the repository `/home/tobias/Projects/convex-roofs` (a shared checkout). The
draft {FILES} was just written by another Claude Opus 5.5 author. You are not its reviewer (a model of
another provider will review it); your job is preparation: find what is false or unproved before the
review does. Read `CLAUDE.md`, `dictionary.tex` (the single database of notation), `reviews/REVIEWER.md`,
`waves/wave-03-tasks/_reviewer-common.md`, the author's task `waves/wave-03-tasks/{TASK}.md`, the
draft, its check in `test/{ID}/` and `runs/{ID}/`, and the accepted nodes it cites.
Do: rerun the check with your own code (sharing nothing with the author's), in the smallest cases and
one size up; hunt for a counterexample to every statement (edge cases, degenerate spectra, rank
deficiency, small `N`); check every constant and every citation (local copy, theorem number); list
undefined notions (the two standards). Write `reviews/{ID}-attack.md`: a list of findings, each marked
**false** (with the counterexample), **gap** (which step, what is missing), **constant**, **standards**,
or **nit**, most severe first, with your numbers and scripts (`scratch/attack-{ID}/`).
Write only `reviews/{ID}-attack.md` and `scratch/attack-{ID}/`. Do not edit the node. No commits, no
`git add/stash/checkout/reset`. Never use Claude Fable. Reply with the count and titles of findings by kind.

**Hard stop (advisor, 11:12Z).** Write your file by 15:30Z; if unfinished, save what you have with a first section "Unfinished" saying exactly what is missing. Nothing may run at or after 16:00Z.
