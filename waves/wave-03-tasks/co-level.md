# Task: code node `co-level` — wave 3

You are a code author in the repository `/home/tobias/Projects/convex-roofs`. Read
`waves/wave-03-tasks/_code-common.md` first and follow it exactly.

**Question.** Compute the levels `L_N^pol(f;ρ)` (node `bo-lift`, accepted) and `L_N^S(ρ)` (nodes
`bo-formation`, `bo-schur`, accepted) as semidefinite programmes, each returning a lower bound on the
roof (resp. on `E_F`) together with the dual matrix that certifies it, checked after solving in exact
rational or interval arithmetic (round the dual witness `W` and the value to rationals, form the
certificate operator `H_N − dΓ(W)/N − e·I` on `Sym^N V` exactly, and prove it positive semidefinite
exactly, e.g. by an exact LDLᵀ with a small safety shift `e` lowered from the floating value; the
certified bound is `Tr(Wρ) + e`). Use the dual form of `bo-lift` Statement (the max over `W`), which
needs only the least eigenvalue: so for small `D_N` you may even avoid the SDP and maximise the
concave function `W ↦ Tr Wρ + λ_low(H_N − dΓ(W)/N)` directly; the SDP is the general route. For
`L_N^S`: read `bo-formation` and `bo-schur` for the operator (`M_N` / Schur yield operator) and its
block structure; exploit the symmetry (Schur sectors) to keep sizes small, and state the largest
`(d_A, d_B, N)` that runs in two minutes and in ten.
**Read:** `nodes/bo-lift.tex`, `nodes/bo-gap.tex`, `nodes/bo-formation.tex`, `nodes/bo-schur.tex`,
`nodes/fd-fock.tex` (symbols), `nodes/rf-flat.tex` (exact two-qubit `E_F`), `dictionary.tex`.
**Tests (exact results first):** `bo-gap` (qubit, `f = (Tr ZP)²`, `ρ = I/2`: `L_N^pol = −1/(N−1)`
even, `−1/N` odd, roof 0); an affine cost, where the level is exact at every `N`; `L_N^S ≤ E_F` on
the two-qubit family of `rf-flat` against Wootters' value, monotone behaviour in `N` where
`bo-formation` proves it; an independent implementation for one case (e.g. brute force over states
for tiny `N`, sharing no code). Refusals: wrong shapes, non-Hermitian `K`, `ρ` not a state, `N < k`,
sizes beyond the validated range.
**Paths you may write:** `src/co-level/`, `test/co-level/`, `runs/co-level/`, `scratch/co-level/`, `nodes/co-level.md`.
