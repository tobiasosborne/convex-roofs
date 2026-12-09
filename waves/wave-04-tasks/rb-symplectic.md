# Task: author the node rb-symplectic, "No phase space on a circle; the disc's own symmetry" (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`waves/wave-04.md` (the row for `rb-symplectic`: "What the phase-space view becomes on the circle. The circle
is the set of real points of the sphere, not a phase space; if the honest answer is 'nothing, and here is
why, and here is what the qubit will add', the node says that"), `nodes/WORKER.md`, `print/FORMAT.md`,
`dictionary.tex` (§ "The rebit" first), `explore/rebit/ideas-neon.md` §3 and its last section (Neon's
proposal to widen this node into the hyperbolic symmetry of the disc: every claim there is untested and
tagged; treat each as a lead), the accepted nodes `nodes/rb-toeplitz.md`, `nodes/rb-shape.md`,
`nodes/rb-closed.md`, `nodes/fd-ensembles.tex`, `nodes/rf-ratio.tex`, and whatever node of the project holds
the phase-space view (search `nodes/` and `dag.md`; cite it by statement number).

**Decision (orchestrator).** Keep the id `rb-symplectic` (the brief names it) and do both halves, in this
order. (1) The honest negative, short: why the circle of real pure states carries no phase-space structure
of the kind the project uses on the sphere, stated and proved in a few lines, and what exactly the qubit adds
(the sphere's area form). (2) What the disc does carry instead: the real invertible 2×2 matrices act on
rebits by `ρ ↦ AρAᵀ / Tr(AρAᵀ)`, chords to chords (the disc as the Beltrami–Klein model of the hyperbolic
plane), with the matching action on costs `(A·f)(P) = Tr(AᵀA P) f(K_A(P))` that carries roofs to roofs.
Prove the covariance of the roof exactly; then what it buys: which of Neon's three consequences (ratio
roofs of `rf-ratio` as boosted `cos²θ`; concurrence as a boost eigenfunction with its chord roof; boosted
`cos 3θ`, `cos 4θ` as exact non-polynomial roofs) are true, each proved or marked numerical, and the
smallest example where a claim in the notes fails, if one does. A short opening in the summary's register
(one picture in words: the same tiling, pushed by a boost).

**Check.** `test/rebit/rb-symplectic/check_rb_symplectic.py` (your own code, no import from `src/`;
`bin/light`; under two minutes): covariance of the roof against a direct LP over atoms for random `A`,
costs and states; each consequence you claim. Data to `runs/rebit/rb-symplectic/`.

**You may write only:** `nodes/rb-symplectic.md` (front matter `id`, `title`, `status: "draft"`,
`depends`), `test/rebit/rb-symplectic/`, `runs/rebit/rb-symplectic/`, `scratch/rb-symplectic/`.
