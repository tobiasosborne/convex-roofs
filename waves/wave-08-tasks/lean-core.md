# Track `lean-core`: the convex roof in Lean

**First hour: the interface.** Replace the stub `lean/ConvexRoofs/Basic.lean` and land it, because `lean-urns` and `lean-density` import it. Suggested: vectors `ι → ℂ` with `ι` finite; an ensemble of `ρ` is a finite family `ψ : Fin n → ι → ℂ` with
`∑ i, vecMulVec (ψ i) (star (ψ i)) = ρ`, weights absorbed in the length of the vectors; a cost is `F` with `F (z • ψ) = ‖z‖² F ψ`; `roof F ρ` is the infimum of `∑ i, F (ψ i)`. Choose what makes the proofs short; keep it to one small file with docstrings, then do not change it without telling the two
other tracks through your report file. State mathematics, not encodings: a physicist must recognise each statement.

Then, each in its own file, in this order. Read `explore/book/BOOK.md` Sections 1, 2, 5, 10 and the accepted node `rf-duality`.
1. The lemma of Section 1 (preparations of `K K†` are `K Ξ`), filters, convexity, the infimum attained for continuous `F`, at most `r²` members (Carathéodory).
2. Equal means: a Hermitian matrix of trace zero has zero diagonal in some orthonormal basis; then for two Hermitian matrices (Toeplitz and Hausdorff: the numerical range is convex; Mathlib does not have it), and the corollary: a state of rank `r` is a mixture of `r` pure states with the same two expectation values.
3. Duality: `roof F ρ = sup { tr W ρ : W Hermitian, ⟨ψ|W|ψ⟩ ≤ F ψ for all ψ }`, attained for `ρ` positive definite.
4. The pairing: the root fidelity is the largest `E⟨Ψ|Φ⟩` over joint preparations; the Lipschitz lemma for roofs in the Bures angle if it is short.
5. If all that stands: "two continuous costs at once" from an explicitly named topological hypothesis (Brouwer is not in Mathlib v4.36.0; check), never from an `axiom`.

Rules for all Lean tracks: no `sorry`, `axiom` or `native_decide` in a landed file (work in `scratch/`); every main theorem has a docstring with the mathematical statement and the node it belongs to; `bin/roofs-lean audit` for the axioms;
a fresh reviewer (Sol or Opus) compares each main Lean statement with the text and looks for vacuous hypotheses and wrong quantifiers; its verdict goes to `reviews/ln-*.md`. Mathlib style and small general lemmas; search Mathlib before proving. The skills under `lean4-theorem-proving` may help.
Node file `nodes/ln-core.md`: the list of Lean theorems, each with its plain statement, its file and its axioms.

Paths: `lean/ConvexRoofs/Basic.lean`, `lean/ConvexRoofs/Core/`, `nodes/ln-core.md`, `reviews/ln-core.md`, `scratch/ln-core*/`, `waves/wave-08-tasks/lean-core-report.md`.
