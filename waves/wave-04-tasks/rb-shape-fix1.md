# Task: revise rb-shape after review round 1 (Astra, author's side)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the review `reviews/rb-shape.md` (fresh
Opus, round 1: **FIX NEEDED**; nothing false; one major, several minors and nits), the reviewer's scripts
and outputs in `scratch/rb-shape-review/` (read only), the node `nodes/rb-shape.md`, `print/FORMAT.md`,
`dictionary.tex` § "The rebit", and `nodes/rb-toeplitz.md` (now **accepted**: cite it by statement number
without "not yet reviewed", and add it to `depends`).

**Do.**
1. The major: work out `k = 3` and `k = 4` in full as numbered statements with structured proofs. For
   cubics, prove (or correct) the reviewer's criterion: a triangle exists exactly when an explicit cubic
   `q` built from `f̂₂, f̂₃` has three distinct roots on the circle, equivalently a point lies inside a
   three-cusped curve (deltoid); the corners are those roots. For quartics, give the list of shapes as a
   numbered statement with a proof; if a complete classification is out of reach, prove what you can,
   state exactly what remains open, and say so in the node's first lines.
2. Every minor and nit, as the review asks (hypotheses named in Statements 2–6; random instances in your
   check; one sentence on the meaning of `f''' + f'` and of `U`; prior-work wording; notation).
3. Optional, only if it comes cheaply and you can prove it: Neon's candidate 2 in
   `explore/rebit/ideas-neon.md` (the witness tree, and "number of single-contact pieces = 2 + Σ(sides − 2)")
   as a remark or statement; otherwise leave it.
4. End with "Review r1: responses": each finding number and what changed (or why not).

Keep `status: "draft"`. Rerun the check, writing `runs/rebit/rb-shape/` afresh.

**You may write only:** `nodes/rb-shape.md`, `test/rebit/rb-shape/`, `runs/rebit/rb-shape/`,
`scratch/rb-shape/`.
