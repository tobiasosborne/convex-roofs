## Common rules for the three code authors of wave 3 (`co-level`, `co-grid`, `co-interval`)

Repository: `/home/tobias/Projects/convex-roofs` (a shared checkout; many agents write in it at once,
each in its own paths). Read first: `waves/wave-03.md` (section "Code"), `CLAUDE.md` (sections
"Code", rule 6 "Certified, numerical, modelled", "The two standards"), `dictionary.tex` (the single
database of notation: use its symbols in docstrings and the node file; never redefine), and
`nodes/WORKER.md` (the code-node format: a node file `nodes/<id>.md`).

**Deliver**
- `src/<id>/` (Python 3.12, `.venv/`), `test/<id>/` (pytest), `runs/<id>/` (outputs of runs, plain
  data files with parameters, seeds and the exact command), and `nodes/<id>.md`: the question, what
  was built, the domain of validity, how it was checked (exact results first, then an independent
  implementation), the numbers (from `runs/`), what is unresolved.
- A module docstring in every file: the question, the exact command, the checks.
- Inputs outside the validated domain are refused with an error, and each refusal is tested.
- Suite under about two minutes: `bin/light -- .venv/bin/pytest test/<id>`; anything slower is a run
  (`bin/light -- .venv/bin/python src/<id>/... `) with output in `runs/<id>/`.
- "Certified" means: exact (or interval) arithmetic proves the inequality, and a checker that shares
  no code with the solver confirms it. Floating-point numbers are "numerical", with sizes, seeds and
  tolerances. Say which each number is.
- Solvers: `cvxpy` and `clarabel` are being installed into `.venv` by the orchestrator now (check
  with `.venv/bin/python -c "import cvxpy, clarabel"`; if not yet there, wait a few minutes; do not
  install packages yourself, do not edit `requirements.txt`).
- Neon's prototype `plan/scratch/neon-ideas/roof_solver.py` is unreviewed: an idea at most; import
  nothing from it, nor from `session/`.

**Shared interface (all three authors code to it).** Directories with hyphens are not packages, so
each module is a plain file imported after `sys.path.insert(0, "<repo>/src/<id>")`:
- A **cost** is given in one of two forms: (i) polynomial: a pair `(k, K)` with `K` a Hermitian
  `d^k × d^k` numpy array on `V^{⊗k}` (any symmetrisation is applied by the code), meaning
  `f(P) = Tr(K P^{⊗k})`, `P = |z⟩⟨z|`; (ii) general: a Python callable `f(z)` on unit vectors `z`
  (numpy complex array of length `d`), together with `osc` (an upper bound on max f − min f) and
  `lip` (a Lipschitz constant of `f` for the distance on rays defined in `dictionary.tex`), both
  supplied by the caller. Formation is a separate entry point with dimensions `(d_A, d_B)`.
- `src/co-level/level.py`:
  `level_bound(cost, rho, N, kind="pol") -> dict(lower, certified, witness_W, dual_matrix, N, kind, info)`
  for the polynomial level `L_N^pol` (`bo-lift`), and
  `formation_level(rho, dA, dB, N) -> same dict` for the Schur level `L_N^S` (`bo-formation`,
  `bo-schur`). `lower` is a float that is a certified lower bound when `certified` is True (exact
  rational or interval check of the dual certificate done after solving); `witness_W` the one-body
  field; `dual_matrix` the operator whose positivity certifies the bound.
- `src/co-grid/grid.py`:
  `grid_bound(cost, rho, h=None, n_rays=None, seed=0) -> dict(upper, lower, ensemble, h, certified, info)`:
  the grid linear programme of `al-grid` (A8): `upper` the programme's value with the ensemble that
  attains it (weights and rays; `upper` is certified when the ensemble's mean is checked to equal
  `rho` exactly or within a rigorous error that is then accounted for), `lower` the A8 bound
  `U − m_f(h) − h·osc f/(λ_min − h²)` with the covering radius `h` certified (an upper bound on the
  true covering radius, proved by the code's construction or a check).
- `src/co-interval/interval.py`: `roof_interval(cost, rho, budget=...) -> dict(lower, upper, ...)`
  and `formation_interval(rho, dA, dB, budget=...) -> dict(lower, upper, ...)`, combining the two.

**Rules.** Write only your own paths (listed in your task). No git commits, no `git add`, no
`git stash/checkout/reset`. Run everything under `bin/light` (2 threads, 4 GB; `-m 6` for 6 GB).
Never use Claude Fable for anything. Status of your node: `draft` until reviewed.

**When you stop:** reply in 5–15 lines: what is delivered, test results (counts, time), the numbers
that matter, what is unresolved, every file you wrote.

**Hard stop (advisor, 11:12Z).** Write your file by 15:30Z; if unfinished, save what you have with a first section "Unfinished" saying exactly what is missing. Nothing may run at or after 16:00Z.
