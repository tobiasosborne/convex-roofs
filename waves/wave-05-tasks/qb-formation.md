# Task: author `qb-formation` (wave 5, track B, vital)

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `waves/wave-05.md`, track B, the
row `qb-formation` and **"Leads for `qb-formation`"** (six leads: the advisor's, derived in one
sitting or remembered; each is to be proved in the node or read locally and cited by number, and
none is a fact until then).

You are the author (Astra). Node: `nodes/qb-formation.md`, house Markdown (models:
`nodes/rb-formation.md`, `nodes/rb-closed.md`, `nodes/qb-moments.md`). Headline: **the
entanglement of formation of every rank-two two-qubit state, drawn in the ball.** The support of a
rank-two state is a two-dimensional subspace; its pure states form a Bloch sphere (the dictionary's
§ "The qubit", with a basis of the subspace chosen); the cost is the entanglement entropy of the
pure state, and `E_F` is its roof on the ball.

What is wanted:
1. The picture and the plain statement first (register: `rebit/summary.md`): two marked points on
   the sphere (the product states of the subspace), the chords they organise, the formation as a
   function of one distance. Then the statements, each with a structured proof.
2. Lead 1: concurrence on the support is the modulus of a quadratic in `(α, β)`; its roots are the
   product states; `C²` as a quadratic cost on the sphere in terms of the two product states'
   Bloch vectors (check the constant and the exact form yourself; the advisor's
   `(1 − n·a₁)(1 − n·a₂)` may be wrong as written, e.g. it ignores the case of a subspace with no
   product state, or the normalisation). Its roof from `rb-beyond` Statement 1 (or the rebit
   paper's Proposition 20 if you can tie it to a node), compared with Osborne's formula
   (`refs/osborne-2005-rank-two-quant-ph-0203087`, read locally, by equation number).
3. Lead 2, the canonical case span{00, 11}: `C = √(n_x² + n_y²)`, convex extension, chords parallel
   to the axis, and with `rf-flat` the formation `F(√(r_x² + r_y²))`: the rebit's formation theorem
   (`rb-formation`, `rb-closed`, by statement number) turned about the axis.
4. Lead 3, the degenerate case of one double root (e.g. span{00, (01+10)/√2}): is `C` affine on
   the sphere, and is `E_F = F((1 − r_z)/2)`? Prove or correct.
5. Lead 4, the general case by a push of the ball (invertible 2×2 complex matrices acting on the
   support, local filtering): state exactly what transforms and how; the node `qb-symmetry` (Opus,
   later) will hold the general push, so prove here only what you use, and say what you need from
   it. Read Verstraete–Dehaene–De Moor (`refs/verstraete-2001-local-filtering-quant-ph-0011111`),
   Uhlmann (`refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060`), Wootters
   (`refs/wootters-1998-formation-quant-ph-9709029`). Hill–Wootters 1997 (arXiv quant-ph/9703041) is
   not in `refs/`: fetch it into `refs/hill-1997-entanglement-quant-ph-9703041/` (generic client
   name, nothing personal in the request; read it with `python -I` tools) or say it is missing.
   Also the subspaces with no product state, or only one: say what happens there.
6. Lead 5, prior work: much or all of items 2–5 is in those papers in other words. Say so exactly,
   by equation number. What is ours is the one picture and the connections (hull, matrix
   condition via `qb-moments`, certificate, bosons): say which, and nothing more.
7. Lead 6, beyond two qubits (rank-two states of larger systems, e.g. a 2×3 subspace): the entropy
   is no function of a quadratic; compute the roof on a few named examples with `qb-moments`'
   relaxations and with a grid with a certified lower bound, and say what is seen. Numerics only,
   marked so. Nothing about `d ≥ 3` beyond what is computed.
8. "On the circle": what each statement becomes at `n_y = 0` (`rb-formation` by number).
   "Is this the natural form?" and dictionary proposals at the end.

Code: `src/qubit/formation/`, tests `test/qubit/formation/` (pytest, under two minutes on two
threads, tested against Wootters' formula on random rank-two states first), data
`runs/qubit/qb-formation/` (script headers with question and exact command). A figure script may
write an SVG into `runs/qubit/qb-formation/` for the summary later.

Read: `nodes/rb-formation.md`, `nodes/rb-closed.md`, `nodes/rb-beyond.md`, `nodes/qb-moments.md`
(draft, not yet reviewed: cite it as a draft), `nodes/rf-flat.tex`, `nodes/rf-ratio.tex`,
`rebit/paper.md` §§9, 11 (formation; symmetry of the disc), `dictionary.tex` § "The qubit".

May write: `nodes/qb-formation.md`, `src/qubit/formation/`, `test/qubit/formation/`,
`runs/qubit/qb-formation/`, `scratch/qb-formation/`, `refs/hill-1997-entanglement-quant-ph-9703041/`.
Nothing else.

Reply as `_common.md` says.
