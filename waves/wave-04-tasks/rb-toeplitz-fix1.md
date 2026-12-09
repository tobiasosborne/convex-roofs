# Task: apply the round-1 review of rb-toeplitz (Astra, author's side)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the review `reviews/rb-toeplitz.md`
(Neon, round 1: **ACCEPT**, no blockers, no majors; six minor issues and four nits, to be fixed without
another review, CLAUDE.md rule 9), the node `nodes/rb-toeplitz.md`, `print/FORMAT.md`, and
`dictionary.tex` § "The rebit" (the rebit symbols are now in the dictionary: use them; drop proposals
that are already there; use `osc f` for the oscillation, not `ω`).

**Do:** fix every minor issue and every nit in `nodes/rb-toeplitz.md` exactly as the review asks (or, if
you disagree with one, leave it and say why in one line at the end of the node under "Review r1:
responses"). Under that heading list each finding number and what you changed. Do not change the content
of any statement beyond what a finding asks; if a fix needs a statement to grow (finding 4: the sharpness
formulas proved in Proof 5 ⟨1⟩6), add it to Statement 5 and its Q.E.D. step. Keep `status: "draft"` (the
orchestrator sets the status). Rerun your check if anything it tests changed.

**You may write only:** `nodes/rb-toeplitz.md`, `test/rebit/rb-toeplitz/`, `runs/rebit/rb-toeplitz/`,
`scratch/rb-toeplitz/`.
