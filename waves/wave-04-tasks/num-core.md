# Task: the rebit numerics, core implementation (Opus) — wave 4, first showing

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/_numerics-spec.md`
(your output contract), `explore/rebit/rebit.md` §§2–5, and `nodes/WORKER.md` (the code-node rules:
header with question and exact command, domain of validity with refusal tested).

**Goal.** Build `src/rebit/`, the library every rebit number and picture in this wave comes from,
and the first data in `runs/rebit/`. It must be correct beyond doubt and pleasant to import:
the figures, the interactive pages and the film are drawn from it.

1. `src/rebit/` (a Python package; import as `sys.path.insert(0, "src")` then `import rebit`):
   - the five costs of the spec as exact objects (Fourier coefficients where the cost is a
     trigonometric polynomial; a callable always);
   - **three methods** for `R_f(m)`: (a) the Toeplitz semidefinite programme of size `k+1`
     (`explore/rebit/rebit.md` §2, Theorem A), with the optimal atoms read off the kernel and the
     dual witness `(a, b)` and the polynomial `q` with `f − y − e = |q|²`; (b) the linear programme
     over atoms on a grid of `G` angles, refined near the optimal atoms; (c) the lower convex hull
     of the sampled curve `(cos θ, sin θ, f(θ))` (scipy's Qhull is fine), which also gives the
     **tiling of the disc**: the chords and flat polygons (faces of the lower hull, merged where
     coplanar, with their corners on the circle). The entropy cost is not a polynomial: methods
     (b) and (c) only, plus an SDP on a truncation if you want it, labelled as such;
   - the closed formulas of the seed (§5: quadratics, flat faces of `cos 3θ` and `cos 4θ`, the
     entropy `F(|x|)`) in a separate module `closed.py`, used only to check.
2. `runs/rebit/core/roof.csv` and `README.md` exactly as the spec says, from a script
   `src/rebit/run_table.py` (header: question and exact command). The value you report is the
   best of your methods; `err_est` from the spread between them and the solver tolerances.
3. Data for the pictures, plain files in `runs/rebit/core/` (JSON is fine), each with its
   parameters and commit: for each of the five costs, the tiling of the disc (every chord and
   flat polygon as its list of corner angles), the sampled curve, and for a few chosen states
   (state `m = 0.35 + 0.2i` and `m = 0` at least) the optimal ensemble, the witness and the
   polynomial `f − y_W − e` sampled on the circle.
4. `test/rebit/` (pytest, under two minutes under `bin/light`): the three methods agree to the
   spec's tolerance on random states (seeded) and on the degenerate cases (`|m| = 1`, `m = 0`,
   repeated roots, `f̂_k → 0`); the closed formulas agree; refusals (|m| > 1, unknown cost) tested.
   Also `test/rebit/test_agree.py`: reads `runs/rebit/{core,astra,neon}/roof.csv` that exist,
   and fails if two disagree beyond the spec's tolerance; it reports the largest difference per
   cost and pair; it skips an implementation whose file is missing (saying so).
5. A short `runs/rebit/core/FINDINGS.md`: what agreed, the largest differences, and every claim of
   `explore/rebit/rebit.md` §§2–5 your numbers confirm or refute (the seed's atom counts; the
   non-uniqueness for `cos 4θ` at `m = 0`; the claim that 2 atoms can be strictly worse than 3
   inside the flat triangle of `cos 3θ`, with the numbers). Quote numbers from the data files.

**You may write only:** `src/rebit/`, `test/rebit/` (not `test/rebit/web/`), `runs/rebit/core/`,
`scratch/rebit-core/`. Do not read `src/rebit-astra/`, `src/rebit-neon/`, `runs/rebit/astra/`
or `runs/rebit/neon/` except through `test_agree.py`: the three implementations must stay
independent.

**Standard.** Clean, small, documented code; the API a figure maker would want
(`rebit.roof(cost, m)`, `rebit.tiling(cost)`, `rebit.ensemble(cost, m)`, `rebit.witness(cost, m)`
or similar: your choice, documented in `src/rebit/README.md`). Time: aim to deliver within about
75 minutes; the figures wait for you.
