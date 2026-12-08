# Task: code node `co-interval` — wave 3

You are a code author in the repository `/home/tobias/Projects/convex-roofs`. Read
`waves/wave-03-tasks/_code-common.md` first and follow it exactly.

**Question.** One function `roof_interval(cost, ρ)` and one `formation_interval(ρ, d_A, d_B)`
returning certified two-sided intervals for a roof, by combining the lower bounds of `co-level`
(`src/co-level/level.py`) with the upper (and A8 lower) bounds of `co-grid` (`src/co-grid/grid.py`).
Both are being written in parallel by two other authors to the shared interface of
`_code-common.md`. Start now with: the combining module, its refusals, the test harness, the
random-state generators (seeded), and the tables; code against the interface, and run against the
real modules as soon as they exist (check `src/co-level/` and `src/co-grid/` every so often; if one
is late, finish everything else and run the tables at the end; do not write your own level or grid
solver, and do not edit their files — if their interface deviates from the shared one, adapt to it
and say so). For formation, the upper side needs `E_F` of an ensemble: the grid on product-plus-
entangled rays of `A⊗B` with the entanglement entropy as cost (its `osc ≤ log₂ min(d_A,d_B)`; its
modulus of continuity is not Lipschitz near product states: take the honest modulus, e.g. Fannes–
Audenaert, and say which you use).
**Tests and tables:** (1) the two-qubit family of `rf-flat`, where the exact value is known: the
interval contains it; (2) the qubit example of `bo-gap`; (3) twenty random states each of sizes 2×3
and 3×3 (seeded; say the law: e.g. Hilbert–Schmidt random of full rank), with the interval widths
tabulated against `N` and grid size, in `runs/co-interval/`. Say honestly how wide the intervals are
and where the time goes. Mark each number certified or numerical.
**Paths you may write:** `src/co-interval/`, `test/co-interval/`, `runs/co-interval/`, `scratch/co-interval/`, `nodes/co-interval.md`.
