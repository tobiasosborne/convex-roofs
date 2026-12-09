# Task: author `qb-bosons` (wave 5, track B)

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `waves/wave-05.md`, track B (row
`qb-bosons`, "Solid").

You are an Opus author. Node `nodes/qb-bosons.md`, house Markdown (model: `nodes/rb-bosons.md`).
Content, from the brief: **`N` bosons in two modes: mixtures of condensates among all symmetric
states; level against roof; `bo-gap` and `bo-lastparticle` on the sphere with their numbers; what the
Toeplitz picture of `rb-bosons` becomes.**

Concretely:
1. Picture and plain statement first (register `rebit/summary.md`). `Sym^N C²` (spin `N/2`, Dicke basis,
   dictionary § "The qubit"); which states are mixtures of spin coherent states `|𝐧;N⟩` (the sphere's
   moment test of `qb-moments`, accepted: a mixture of condensates is exactly a state whose
   `2j`-boson marginals pass it, through degree three; beyond, the repair). Cite, do not re-prove.
2. Level against roof: for a cost of degree `k ≤ N`, the level `L_N^pol` over all symmetric states
   against the roof (`bo-lift`, `bo-twobody`); `bo-gap` on the sphere (`f = n_z²`, `ρ = I/2`: level
   `−1/(N−1)` for even `N`, `−1/N` for odd, roof 0): numbers from a script, and a second cost whose
   gap closes differently (e.g. `n_x² + n_y²` or a cubic); the levels against `N` in `runs/qubit/qb-bosons/`.
3. `bo-lastparticle` on the sphere: the rounding law, its two-particle error against the accepted
   bound and the accepted sharpening (`nodes/bo-lastparticle-sharp.tex`, accepted with minors pending),
   with numbers at `r = 2`.
4. What the Toeplitz picture of `rb-bosons` becomes: on the circle mixtures of real condensates are
   `D_a 𝕋 D_a†` (`rb-bosons` Statement 1); on the sphere there is no single structured matrix; say what
   replaces it (the partial-transpose conditions of `qb-moments`, read in the Dicke basis) and what does not.
5. "On the circle" for every statement (`rb-bosons` by number), prior work read locally and cited by
   number (classical spin states, symmetric extensions: `refs/eckert-2002-identical-particles-quant-ph-0203060`,
   `refs/tura-2012-four-qubit-ppt-1203.3711`, `refs/lieb-2012-bloch-coherent-1208.3632` as relevant;
   say what is ours: the reading as levels and roofs), "Is this the natural form?", dictionary proposals.

Code: `src/qubit/bosons/` (small SDPs, cvxpy + clarabel), tests `test/qubit/bosons/` (under two minutes,
two threads; tested against `bo-gap`'s closed forms first), data `runs/qubit/qb-bosons/` (headers with
question and exact command). Reuse nothing from `src/qubit/moments/` except by importing its public
functions if you must (say so).

Read: `nodes/rb-bosons.md`, `nodes/qb-moments.md`, `nodes/bo-lift.tex`, `nodes/bo-gap.tex`,
`nodes/bo-twobody.tex`, `nodes/bo-lastparticle.tex`, `nodes/bo-lastparticle-sharp.tex`,
`nodes/fd-fock.tex`, `dictionary.tex` § "The qubit".

May write: `nodes/qb-bosons.md`, `src/qubit/bosons/`, `test/qubit/bosons/`, `runs/qubit/qb-bosons/`,
`scratch/qb-bosons/`. Nothing else. Reply as `_common.md` says.
