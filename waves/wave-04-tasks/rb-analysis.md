# Task: author the node rb-analysis (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`nodes/WORKER.md` (`rb-*` nodes are house Markdown, `print/FORMAT.md`), `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit", § "Entropic regularisation"), `nodes/rb-toeplitz.md` (accepted), `nodes/rb-shape.md`
(draft under review: cite as "not yet reviewed" or prove what you need), the accepted nodes
`nodes/rf-duality.tex` and `nodes/bo-freebose.tex` (cite by statement number), `explore/rebit/rebit.md` §7
and `explore/rebit/ideas-neon.md` candidate 4 (unreviewed ideas).

**The node** `nodes/rb-analysis.md`: *The roof as the largest convex function below `f`.* (1) The equation
it solves on the disc: zero determinant of the second derivative off the flat pieces, linear along chords
(the literature's name, Monge–Ampère, once in passing), with the precise sense in which it holds (where the
roof is smooth; what happens on the boundary of a flat piece). (2) The smoothed problem: the Gibbs density
`e^{(y − f)/τ}/Z` with first coefficient `m`; for `f = 0` the von Mises law and a Bessel function `I₀`, `I₁`
(say exactly how `m` fixes the parameter); the smoothed value and how it tends to the roof as `τ → 0`, with
the rate (proved, measured or open). (3) Cooling to atoms: the density concentrates on the atoms of an
optimal ensemble (which one, when the optimum is not unique — e.g. `cos 4θ` at `m = 0`: find out). (4) The
reweighting path (what it is, whether it is monotone). Neon's candidate 4 (curvature as a harmonic mean;
thermal fluctuations) if you can prove it.

**Standards.** As every `rb-*` node: picture and plain statement first, structured proofs, hypotheses
named, constants explicit; "What the qubit adds", "Is this the natural form?". Cite only what you read
locally in `refs/` by number.

**Check.** `test/rebit/rb-analysis/check_rb_analysis.py` (your own code, no import from `src/`; `bin/light`;
under two minutes), writing `runs/rebit/rb-analysis/*.json`, including the data a cooling page needs: for
each of the five costs of `waves/wave-04-tasks/_numerics-spec.md` and `m = 0.35 + 0.2i`, the Gibbs density
on a grid of 720 angles at 12 temperatures from 1 down to 1e-3, its parameters `(a, b)` and value.

**You may write only:** `nodes/rb-analysis.md`, `test/rebit/rb-analysis/`, `runs/rebit/rb-analysis/`,
`scratch/rb-analysis/`, new folders under `refs/`, and `refs/NEW-wave04.md`.
