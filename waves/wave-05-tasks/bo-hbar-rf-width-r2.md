# Task: revise `bo-hbar` and `rf-width` after review round 1 (Opus) — wave 5

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. Astra reviewed both nodes (round 1, **FIX NEEDED**):

**1. `nodes/bo-hbar.tex`**, `reviews/bo-hbar.md`: one blocker: Statement 5(2) calls its constant sharp
at fixed nonzero displacement and says `Ξ_0` cannot be lowered uniformly in `N`; false: the reviewer
gives a strictly smaller coefficient (`5/16` in place of `9/16`) valid for every `s > 0`, `N ≥ 1`, with
proof. What is true: the exact limit `N·distance → (s/2)√(s + 1/2)` for fixed `s`, and no single
multiplier `c < 1` on the printed right-hand side works for all `s, N` at once. Restate the sharpness
claims as exactly that; adopt the better bound if you check its proof (say whose it is); fix the minors.

**2. `nodes/rf-width.tex`**, `reviews/rf-width.md`: no blockers, two majors: (1) the numerical check
gives sampled extrema the force of continuum bounds and contacts (counterexample: the mixed cost
`xz + y³/2`, exact gap one, grid gap 0.99996638): label sampled endpoints as estimates and contacts as
grid contacts in the node, script and generated summary, or give a real global residual bound
(covering radius and Lipschitz constant); (2) Sukhorukova–Ugon–Yost eqs. (5)–(6) as printed have a
sign and set-operation error: cite Theorems 2.2–2.3 in words with the node's own proof, or state the
correction explicitly. Fix the minors.

Append "Round 2" to `reviews/bo-hbar-response.md` and `reviews/rf-width-response.md` (finding →
applied / declined, one line each). Each node must compile inside a copy of `nodes/main.tex` under
`scratch/`; rerun the checks (to `scratch/` unless `--write-runs`; regenerate `runs/` only if numbers
or labels change).

May write: `nodes/bo-hbar.tex`, `nodes/rf-width.tex`, `reviews/bo-hbar-response.md`,
`reviews/rf-width-response.md`, `runs/bo-hbar/`, `runs/rf-width/`, `test/bo-hbar/`, `test/rf-width/`,
`scratch/bo-hbar/`, `scratch/rf-width/`. Nothing else. Reply as `_common.md` says.
