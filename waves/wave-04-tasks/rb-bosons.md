# Task: author the node rb-bosons (Astra) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it. Then: `nodes/WORKER.md` (node format and
standards; `rb-*` nodes are written in the house Markdown of `print/FORMAT.md`, not LaTeX),
`print/FORMAT.md`, `dictionary.tex` (§ "The rebit" and § "The bosonic side"), `nodes/rb-toeplitz.md`
(accepted in round 1, minor fixes being applied: cite it by statement number), the accepted nodes you
will cite — `nodes/bo-lift.tex`, `nodes/bo-gap.tex`, `nodes/fd-fock.tex`, `nodes/bo-lastparticle.tex`
(status in `dag.md`; cite by statement number), and `explore/rebit/rebit.md` §6 (the seed; unchecked; its
"top risk" 2 is the tridiagonality argument of §6.2: check it by computation).

**The node** `nodes/rb-bosons.md` (front matter: `id`, `title`, `status: "draft"`, `depends`):
*Bosons on a circle.* (1) Mixtures of real condensates `|θ;N⟩` are exactly the states `D_a 𝕋_N(c) D_a†`
with `𝕋_N(c) ⪰ 0`: a state is such a mixture iff `G = D_a^{-1} Γ D_a^{-†}` is constant along its
diagonals. (2) The level `L_N` and the roof `R_f` as the same programme over all positive matrices `G`
and over positive Toeplitz `G`, with the one-body constraint and the energy written explicitly in `G`
(which diagonals each touches: prove it, do not argue it from tridiagonality alone). (3) The matrices for
`N = 2, 3, 4` printed (exact, from a script). (4) `bo-gap` as a checkerboard: for `f = cos²θ` at `m = 0`
the level minimiser's `G` has a checkerboard of zeros; its energy against the roof. (5) What `fd-fock`
becomes on the circle: which operators the real condensates can and cannot tell apart (the symbol map
restricted to real condensates; its kernel). (6) The level for a quadratic cost at every `m` and every
`N`, in closed form if it has one (find out). (7) Last-particle rounding on the circle (what
`bo-lastparticle` gives here, with its constant). (8) The rate at which the level rises to the roof:
proved where you can, measured (labelled "numerical") where you cannot, open otherwise. Say for each part
whether the rebit level equals the qubit level and why.

**Standards.** Elementary and self-contained; Fock space is known to the reader, nothing else of
many-body theory; names given once in passing. Hypotheses named H1, H2, …; structured Lamport-style
proofs; constants explicit with their dependence on `N`. End with "What the qubit adds" and "Is this the
natural form?". Prior work: cite only what you read locally in `refs/` (index `refs/README.md`) by number;
fetch a missing source into `refs/<firstauthor>-<year>-<short>/` and list it in `refs/NEW-wave04.md`.

**Check.** `test/rebit/rb-bosons/check_rb_bosons.py` (header: question, exact command; under `bin/light`,
under two minutes; exact arithmetic where you can), writing `runs/rebit/rb-bosons/*.json`: the matrices,
the diagonal structure for `N ≤ 8`, the checkerboard, the quadratic levels against your formula, and the
levels against the roof for the five costs of `waves/wave-04-tasks/_numerics-spec.md` for `N` up to what
runs in two minutes (the roof values are in `runs/rebit/core/roof.csv`; your level code is your own: do
not import from `src/`). The node's "Check" paragraph names the data files.

**You may write only:** `nodes/rb-bosons.md`, `test/rebit/rb-bosons/`, `runs/rebit/rb-bosons/`,
`scratch/rb-bosons/`, new folders under `refs/`, and `refs/NEW-wave04.md`.
