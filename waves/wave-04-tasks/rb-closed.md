# Task: author the node rb-closed (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`nodes/WORKER.md` (`rb-*` nodes are house Markdown, `print/FORMAT.md`), `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit"), the accepted nodes `nodes/rb-toeplitz.md`, `nodes/rf-ratio.tex`, `nodes/rf-flat.tex` (cite by
statement number), the draft `nodes/rb-shape.md` (under review, round 2: it already has explicit roofs for
quadratics, `cos 3θ`, `cos 4θ`; cite it as "not yet reviewed" or prove what you need, and do not duplicate it:
this node collects the closed formulas in their simplest, most memorable form), and `explore/rebit/rebit.md` §5.

**The node** `nodes/rb-closed.md`: *Closed formulas.* All quadratics (`R_f(m) = u_f(m) − 2|f̂₂|(1 − |m|²)`,
parallel chords; the variance of a real observable and the Fisher information, as in `rf-ratio`, and why the
rebit roof equals the qubit roof there); `cos 3θ` and `cos 4θ` in full (the flat face and the chords outside it,
one formula each); the entropy cost `F(|x|)` (the proof by convexity of `F` and Jensen's inequality, with the
derivatives of `F` checked). A short table at the start: cost, roof, picture (which figure of
`rebit/figures/` shows it).

**Standards.** As every `rb-*` node: picture and plain statement first, structured proofs, hypotheses named;
"What the qubit adds", "Is this the natural form?". **Check:** `test/rebit/rb-closed/check_rb_closed.py` (own
code, no import from `src/`; `bin/light`; under two minutes) against `runs/rebit/{astra,neon}/roof.csv`
(read only), data to `runs/rebit/rb-closed/`.

**You may write only:** `nodes/rb-closed.md`, `test/rebit/rb-closed/`, `runs/rebit/rb-closed/`,
`scratch/rb-closed/`.
