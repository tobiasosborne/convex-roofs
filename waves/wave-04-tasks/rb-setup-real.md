# Task: author two short nodes, rb-setup and rb-real (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph: these two nodes open
the paper, so the picture and the plain statement come first). Then `nodes/WORKER.md`, `print/FORMAT.md`,
`dictionary.tex` (§ "The rebit"), the accepted nodes `nodes/fd-ensembles.tex`, `nodes/rf-duality.tex`,
`nodes/rb-toeplitz.md` (cite by statement number), `explore/rebit/rebit.md` §§1, 6 ("Real versus complex
roof"), and `rebit/summary.md` (register).

**`nodes/rb-setup.md`**: *States in a disc, pure states on a circle.* The rebit, its disc and circle; a way of
mixing = a probability measure with first Fourier coefficient `m`; the warm-up of `fd-ensembles` specialised:
ensembles of `ρ` as real rank-one measurements (for `I/2` the condition is `Σ w_i e^{iθ_i} = 0`: the weights
balance on the circle), written out explicitly with the smallest examples.

**`nodes/rb-real.md`**: *Rebit roof against qubit roof.* The roof over real ensembles `R^ℝ_f(m)` against the
roof over all rays of `ℂ²` at a real state: always `≥`; a sufficient condition for equality that covers the
cases this wave uses (quadratics by `rf-ratio`, the entropy cost by `rf-flat`: cite, do not reprove) and, if
true, a clean general criterion (e.g. via the witness: equality iff some optimal real witness stays below the
cost's natural extension on the whole sphere — find the right statement); the example where they differ
(`f = 1` on the circle as the restriction of `1 − y²`, seed §6), and the general lesson in one paragraph.

**Standards and checks** as every `rb-*` node: structured proofs, hypotheses named; "What the qubit adds",
"Is this the natural form?". One check script per node under `test/rebit/rb-setup/`, `test/rebit/rb-real/`
(own code, no import from `src/`; `bin/light`; under two minutes), data to `runs/rebit/rb-setup/`,
`runs/rebit/rb-real/`.

**You may write only:** `nodes/rb-setup.md`, `nodes/rb-real.md`, `test/rebit/rb-setup/`, `test/rebit/rb-real/`,
`runs/rebit/rb-setup/`, `runs/rebit/rb-real/`, `scratch/rb-setup/`, `scratch/rb-real/`.
