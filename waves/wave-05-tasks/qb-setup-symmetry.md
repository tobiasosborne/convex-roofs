# Task: author `qb-setup` and `qb-symmetry` (wave 5, track B)

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `waves/wave-05.md`, track B (the
rows `qb-setup`, `qb-symmetry`, and "Solid").

You are an Opus author. Two nodes in the house Markdown (models: `nodes/rb-setup.md`,
`nodes/rb-symplectic.md`), in this order:

**1. `nodes/qb-setup.md`** (short). States in a ball, pure states on a sphere, a preparation = a
probability measure on the sphere with mean `𝐫` (dictionary § "The qubit"); the ensembles of `ρ` as
rank-one measurements (`fd-ensembles` on the sphere, as `rb-setup` did on the circle; for `I/2`: the
laws with mean zero). **The support of a rank-two state of any bipartite system is a qubit**, so
everything in `qb-*` is about all rank-two states: say precisely what carries over (the roof of a
cost on the support's rays) and what depends on the embedding (which pure states of the support are
products, local operations). "On the circle": the rebit is `n_y = 0`; cite `rb-setup` by number and
`rb-real` for when the rebit roof and the qubit roof agree.

**2. `nodes/qb-symmetry.md`**: `rb-symplectic` one step up. Invertible `2×2` complex matrices `A`
act on pure states by `ψ ↦ Aψ/‖Aψ‖`; they push the ball onto itself, straight chords to straight
chords (the sphere's projective maps; the open ball is hyperbolic three-space in the same
straight-line picture, the Klein model: name it once). The roof moves with the ball: the rebit
paper's Proposition 19 (`rebit/paper.md` §11, from `rb-symplectic` Statement 4) with complex `A`,
for costs that are homogeneous of the right degree when extended to unnormalised vectors (state the
hypothesis exactly; concurrence is the example, `rb-symplectic` Statement 6 on the circle). Local
filtering of two qubits (`A ⊗ B` on a rank-two support) as such a push: what it does to the support's
sphere and its two product states. Write each statement in elementary terms; the group names
(Lorentz group, Möbius maps) once, in passing. The node `qb-formation` (Astra, being written now)
will use: two distinct points of the sphere can be pushed to the poles, and how a degree-one cost
and the roof transform; make those two statements easy to cite.

Both nodes: a numerical check (a script in `runs/qubit/qb-symmetry/` or `runs/qubit/qb-setup/`,
with header question and exact command; e.g. random `A`, random laws, means and roofs of quadratic
costs before and after the push, against `rb-beyond` Statement 1's closed form), prior work read
locally and cited by number (Verstraete–Dehaene–De Moor,
`refs/verstraete-2001-local-filtering-quant-ph-0011111`; Uhlmann
`refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060`; `refs/loustau-hyperbolic-geometry` for
the Klein model if needed), "On the circle" (citing `rb-symplectic` by statement number), "Is this
the natural form?", dictionary proposals at the end.

Read: `nodes/rb-setup.md`, `nodes/rb-real.md`, `nodes/rb-symplectic.md`, `nodes/rb-beyond.md`,
`nodes/fd-ensembles.tex`, `rebit/paper.md` §11, `nodes/qb-moments.md` (accepted, minors pending).

May write: `nodes/qb-setup.md`, `nodes/qb-symmetry.md`, `src/qubit/symmetry/`,
`test/qubit/symmetry/`, `runs/qubit/qb-setup/`, `runs/qubit/qb-symmetry/`, `scratch/qb-setup/`,
`scratch/qb-symmetry/`. Nothing else.

If time runs short, finish `qb-setup` completely first. Reply as `_common.md` says.
