# Task: code node `co-grid` — wave 3

You are a code author in the repository `/home/tobias/Projects/convex-roofs`. Read
`waves/wave-03-tasks/_code-common.md` first and follow it exactly.

**Question.** The grid programme of plan item A8 (node `al-grid`, being written in parallel by
another author as `nodes/al-grid.tex`; read it when it appears, and meanwhile the statement in
`plan/plan.tex`, Line A, item A8, and the draft `plan/drafts/astra-measures.md` statement 17,
unreviewed): for `r > 1` and a finite set of rays with covering radius `0 < h < √λ_min` (on the
support of `ρ`), `U − m_f(h) − h·osc f/(λ_min − h²) ≤ R_f(ρ) ≤ U`, `U` the value of the linear
programme `min Σ w_i f(z_i)` over `w ≥ 0` with `Σ w_i P_{z_i} = ρ`. Return the upper bound with its
ensemble (weights and rays) and the lower bound. Make the upper bound certified: the returned
ensemble must have mean exactly `ρ` (rationalise the weights and repair the mean exactly, or bound
the residual and account for it via `rf-continuity`'s estimate — say which), and the value `Σ w_i f(z_i)`
evaluated with a rigorous error. Make `h` certified: an upper bound on the true covering radius of
your grid, proved by construction (e.g. a structured net on the sphere of the support with a proved
radius) or by a check. Refine the upper bound by local optimisation of the atoms (moving rays keeps
it an upper bound if the mean stays exact) — optional, but say what it gains.
Work on the support of `ρ` (rank `r`); `λ_min` is the least positive eigenvalue.
**Read:** `nodes/rf-duality.tex`, `nodes/rf-continuity.tex`, `nodes/fd-ensembles.tex`,
`nodes/rf-flat.tex` (exact two-qubit `E_F` for tests), `dictionary.tex` (distance on rays).
**Tests (exact results first):** a qubit cost with known roof (e.g. the variance, roof `F_Q/4` by
`rf-ratio`; `(Tr ZP)²` at `I/2`, roof 0); two-qubit `E_F` of the `rf-flat` family: interval contains
the exact value; the two-pole qubit counterexample of A8 (the lower end exceeds the upper when
`h² ≥ λ_min`: the code must refuse such `h`); an independent check of the LP value for one case.
State honestly how the width scales with the grid size (it will be poor for `r ≥ 3`; say how poor).
**Paths you may write:** `src/co-grid/`, `test/co-grid/`, `runs/co-grid/`, `scratch/co-grid/`, `nodes/co-grid.md`.
