# Task: revise rb-schur after review round 1 (Astra, author's side)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the review `reviews/rb-schur.md` (Muse, round 1:
**FIX NEEDED**; nothing false; one major, five minors, six nits), the reviewer's code
`scratch/rb-schur-review/attack.py` (read only), the node `nodes/rb-schur.md`, `print/FORMAT.md`, `dictionary.tex`
§ "The rebit", `nodes/rb-toeplitz.md` (accepted; cite by statement number), and the local copy of Simon,
`refs/simon-2005-opuc-one-foot/`.

**Do.**
1. The major: Statement 3's step that uses Brownian motion, optional stopping and bounded convergence fails the
   elementary standard. Replace it by an elementary argument (for instance the Poisson kernel and the mean-value
   property directly, or the finite-dimensional statement the node needs), or, if the probabilistic route is the
   natural one, state exactly what is used as named hypotheses with a precise citation read in a local source.
   Prefer the elementary route; the claim itself is true.
2. Every minor and nit as the review asks: identify the homeomorphism with Simon's `D^{∞,c}` in the proof; move the
   optimality claim out of Statement 4's Q.E.D. step and cite `rb-toeplitz` Statement 4 where uniqueness is needed;
   cite the maximum principle; warn of the conjugation clash between the house `γ` and Simon's own Schur `γ` in the
   dictionary proposal; make the evidence tracked (move cited scratch scripts into `test/rebit/rb-schur/` or stop
   citing them); the nits as listed.
3. End with "Review r1: responses": each finding number and what changed (or why not).

Keep `status: "draft"`. Rerun the check, writing `runs/rebit/rb-schur/` afresh; `nested-discs.json` will feed a
figure, so its numbers must not move unless a finding requires it (say so if they do).

**You may write only:** `nodes/rb-schur.md`, `test/rebit/rb-schur/`, `runs/rebit/rb-schur/`, `scratch/rb-schur/`.
