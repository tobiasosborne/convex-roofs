# Task: apply the round-2 review of rb-shape (Astra, author's side)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the review `reviews/rb-shape-r2.md` (fresh
Opus, round 2: **ACCEPT**; the round-1 major is resolved; new findings minor or nits, fixed without another
review, CLAUDE.md rule 9) and the node `nodes/rb-shape.md`.

**Do:** fix every minor and nit as the review asks: fetch the Ghomi and Bakry–Zribi sources into
`refs/<firstauthor>-<year>-<short>/` (arXiv or the publisher's open copy; generic client name; list them in
`refs/NEW-wave04.md`; Python reading them runs with `-I`), read the cited places, and cite them by number
instead of web links; add the warning sentence on floating-point use of the degree-16 test (double and triple
roots on symmetric costs); the three wording nits. Make the check stop rewriting `git_head` in the tracked run
file when nothing else changed (or write that field to a separate untracked file). If you agree with the
reviewer's "natural form" suggestions (Statement 2 from Statement 9 in one line; Statement 8 by the factor
left after removing a triangle) and they shorten the node without changing content, make them; otherwise say
why not. Add "Review r2: responses" at the end. Keep `status: "draft"` (the orchestrator sets the status).

**You may write only:** `nodes/rb-shape.md`, `test/rebit/rb-shape/`, `runs/rebit/rb-shape/`, `scratch/rb-shape/`,
new folders under `refs/`, and `refs/NEW-wave04.md`.
