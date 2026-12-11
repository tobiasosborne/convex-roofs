# Task: author `mc-infinite` (wave 6)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`.

You are the author (GPT-6.2 Astra). Node: `nodes/mc-infinite.md`. Other authors are writing
`mc-ladder`, `mc-meanfield`, `mc-bosons` now; use the brief's notation. Your subject: the
infinite lattice. The user asked for quantum fields "in the 2nd quantised sense of Bratteli and
Robinson"; this node is where that framework either gives the entanglement cost a home or is
shown not to. It is the node of this wave most likely to contain something new, and the one where
a plausible wrong claim is easiest to write. The reader does not know operator algebras: every
notion is defined on the spot from matrices, with its smallest example.

Sources. Bratteli–Robinson, *Operator Algebras and Quantum Statistical Mechanics*, vol. 1
(2nd ed.), Sections 2.3 (representations and states; the correspondence between positive
functionals below a state and positive operators in the commutant), 2.6 (quasi-local algebras),
4.1–4.2 (decomposition of states: barycentres, orthogonal measures and abelian subalgebras of the
commutant) and vol. 2, Section 6.2 (mean entropy). Try to obtain them legitimately (the authors'
freely available copies); if you cannot, say so, and prove what you need from scratch or from
sources you can fetch (lecture notes on arXiv; Powers 1967 and Araki–Woods 1968 are journals and
may not be reachable: then cite a fetched source that states their theorem, by number). The
advisor's recollections of theorem numbers are not to be trusted.

What is wanted, as numbered statements with structured proofs:

1. **The objects.** The algebra of the infinite ladder (matrices on finitely many rungs, and
   their norm limits), states as consistent families of density matrices, `ω = ρ^{⊗∞}`, pure
   states, and what a **preparation of `ω`** is: a probability measure on states with mean `ω`,
   concentrated on pure states in the sense that must be made precise (the state space is not a
   finite-dimensional ball: say which sense of "concentrated on the pure states" is used and why
   it is the right one). Existence. The finite case is `nodes/fd-ensembles.tex`.
2. **The representation and the third leg.** The representation of `ω` built from a purification
   of each rung; the commutant as the algebra of the purifying leg; preparations of `ω` against
   measurements on that leg: the infinite-volume form of `fd-ensembles` Statement 1 (which
   measures correspond to which families of positive operators in the commutant; the special
   role of commuting families). That the representation is a factor (no centre: the tail of the
   product state is trivial) and its type, cited by theorem number from a source read locally,
   with the definitions in elementary terms and the smallest example (one qubit rung with
   weights `(1+λ)^{-1}(1, λ)`). What changes when `ρ` is pure, or flat on its support.
3. **The cost as a density. The main question.** For a pure state `Ψ` of the infinite ladder,
   candidates for "entanglement between the legs per rung": the entropy of Alice's leg restricted
   to `m` consecutive rungs divided by `m` (it also counts entanglement with the rest of the
   ladder: is that a boundary term?), `liminf`/`limsup`, a version from the window `A_{1..m}`
   against `B_{1..m}` after conditioning, or others. Define the right one and prove

   `E_C(ρ) = inf over preparations of ω of the mean density`,

   or prove one inequality and say exactly what blocks the other, or show it is false and give
   what is true. Each direction separately: (≤) from optimal finite-block preparations (products
   of block preparations are preparations of `ω`; their density is `F_m/m`); (≥) from an
   arbitrary preparation of `ω` to a statement about `F_m` (restricting a pure state of the
   infinite ladder to `m` rungs gives a mixed state: what inequality survives? the lower bound
   `S(A_{1..m}) ≥ E_F` of the restricted state, convexity of `E_F`, and the boundary term).
   Translation-covariant preparations: is the infimum attained on a preparation carried into
   itself by the shift, is the density then almost surely constant (an ergodic theorem), and is
   the least value attained?
4. **What the factor knows.** The type of the representation depends only on the spectrum of `ρ`;
   the binding energy `b(ρ)` depends on how the support sits in `A ⊗ B`. So the type cannot detect
   `b`. Say this as a statement with an example pair (same spectrum, one with `b = 0` proved),
   then ask what does: is there a property of the pair (algebra of Alice's leg inside the ladder
   algebra, the state) that is equivalent to `b = 0` or necessary for `b > 0`? Leads only if
   nothing can be proved; mark them as leads.
5. **Stationary sources.** One paragraph with a precise statement if one is at hand: for a
   translation-invariant state of the ladder that is not a product (a source with memory), the
   same definitions give an entanglement cost density with an honest one-dimensional geometry.
   What is proved in the literature (fetch what you cite), what is not.
6. "On the circle" (the house family on span{00, 11}: the infinite product of real two-level
   rungs; everything explicit, `b = 0`), "Is this the natural form?", and the other closing
   sections.

Read: `nodes/fd-ensembles.tex`, `nodes/sh-reference.md`, `nodes/rf-duality.tex` (statements),
`nodes/bo-limits.tex` (statements), `dag.md` rows `in-ecost`, `fd-ensembles`.

May write: `nodes/mc-infinite.md`, `scratch/mc-infinite/` (and `src/`, `test/`, `runs/` under
`mc-infinite` if a check is worth coding), new folders under `refs/`. Nothing else.

Reply as `_common.md` says.
