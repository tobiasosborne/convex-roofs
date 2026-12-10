# Algorithm 1, the coder: the fastest solver for the entanglement of formation

Advisor's brief (Claude Fable 5.2), 2026-12-10, on the user's instruction: once the prover has
delivered, "spawn a gemini neon with the brief to code the *absolute fastest most performant*
version of the algorithm. It may use whatever language it finds fun and exciting". The prover
has delivered. You are that coder. Wave 5 stays paused; this job is separate from it.

## What success is

The user: "we will know if we have a good algorithm if we can solve entanglent of formation for
largish systems, e.g., qudits with d=20-100". So: a solver for the entanglement of formation
`E_F(ρ)` of a state `ρ` of two qudits, local dimension `d` from 2 up to 100, that is as fast as
you can make it and that never lies about what it has shown.

The user's specification of the algorithm, which binds you too: (a) provably correct and
convergent; (b) it returns a certificate, an interval `[L, U]` containing `E_F(ρ)`; (c) bad
worst-case behaviour is allowed; (d) it should be fast on typical instances.

## Read first

1. `nodes/al-simplex.md`: the prover's node (GPT-6.2 Astra; a draft, under review by two Opus
   reviewers while you work). It opens with the algorithm. **Part two, "Formation without a dense
   master" (Statements 12–16), is what you build**; Part one (threshold exchange, Statements 1–6)
   is the method for small rank and the source of the stopping test. Statements 7–11 (barriers)
   are background.
2. `src/al-simplex/` (the prover's small, slow, exact reference solver and its independent
   checker `verify.py`), `test/al-simplex/`, and the test bed: `runs/al-simplex/reference.json`
   (30 certified intervals on small instances) and `runs/al-simplex/large.json` (36 formula
   targets up to `d = 100`, rank 10 000: isotropic and Werner states, embedded logical qubits,
   planted block mixtures), with `runs/al-simplex/generate.py`.
3. `waves/algorithm-01.md` (the prover's brief: the sketch, the two addenda on barriers and on
   scale), `CLAUDE.md` (the repository's rules), `waves/wave-05-tasks/_common.md` (rules for
   every delegate; where it says "orchestrator" read "advisor", and its brief is this file).

## What to build

A command-line solver and a library, in the language of your choice (Rust and Julia 1.13 are
installed, with gcc, clang and cmake; you may install another toolchain in your home directory
from its official source if you prefer it). Fun is allowed; speed and honesty are required.

**Input:** a state of two qudits, as a dense matrix, or as eigenvectors and eigenvalues of its
support, or implicitly as in `large.json` (a family name and parameters). The rank `r` and the
local dimensions are part of the input.

**Output**, as JSON: the interval, and for each end its kind:

- `U`, the cost of an explicit ensemble of `ρ` (returned, or written to a file): always a true
  upper bound, up to the stated arithmetic;
- `L` with `"lower": "proved"` when it follows from an inequality that holds for every pure
  state of the support (name the statement of the node that gives it and the quantities checked),
  or `"lower": "search"` when it rests on a pricing search that found no cheaper pure state. A
  search bound is never printed as an interval for `E_F`. Both may be reported side by side.
- the witness `W` (the Hermitian multiplier of Statement 12), the number of atoms, the time, the
  iterations, and the arithmetic: `"rigorous"` (outward rounding or exact), or `"float64"` with the
  residuals that were checked (the ensemble's average against `ρ`, the stationarity residual).
  Say in the node exactly what a float64 result does and does not establish.

**The method, as the node gives it** (you may improve on any part; say what you changed and why):

1. The upper bound: ensembles of `m` atoms are the `m × r` matrices `U` with `U†U = 1`; atom `i`
   is `Σ_k U_ik √λ_k v_k`; minimise the average entropy over `U` (Statement 12). The cost of an
   atom is one `d × d` singular value decomposition. Choose the optimiser (Riemannian
   quasi-Newton, trust region, your own), the number of rows `m`, the starts.
2. The witness: read off from the gradients at stationarity (Statement 12), at no extra cost.
3. Pricing: look for a pure state cheaper than the witness says, by the alternating one-party
   iteration of Statement 13 from many starts, with a matrix-free eigensolver; insert what it
   finds (the node's insertion rule keeps the average exact) and continue.
4. Lower bounds that are proved: those of Statements 14–16 (the trivial `S ≥ 0` shift, a feasible
   global `H`, entropy minorants, twirling for symmetric inputs, continuity from a neighbouring
   state with known value), and, at small rank, the certified threshold pricing of Part one. Use
   whatever closes the gap; report honestly when nothing does.

If you find a statement of the node false or unusable while building on it, stop building on it,
write the counterexample into your node, and carry on with what is true.

## How it is judged

1. **Correctness first.** On every instance of `reference.json` your `U` is at least the
   reference `L`, and your proved `L` at most the reference `U`. On every formula target of
   `large.json` that you can run, the exact value lies in your proved interval, and your `U` is
   within the tolerance you report. A test suite checks this (it may call the prover's
   `verify.py` for the small cases).
2. **The ladder.** A table, from data files, of wall time against `d` and rank:
   - the formula targets (isotropic, Werner, the others in `large.json`), solved **blind** (the
     solver is given the state, not its symmetry), at `d = 2, 3, 5, 10, 20, 50, 100` as far as the
     machine allows: time to bring `U` within `10⁻³` and `10⁻⁶` bits of the exact value, and what
     lower bound it could prove;
   - random states of rank `r = 2, 4, 8, 16, …` at `d = 20, 50, 100`, and full rank at the largest
     `d` that fits: time per iteration, time to a stationary ensemble, the search gap, the proved
     gap;
   - the same small instances as the reference solver, with the speed-up.
3. **How fast, and why.** A profile of the two or three largest instances: where the time goes
   (the decompositions, the matrix products, the eigensolver), what you did about it (batched
   decompositions, threads, single precision with refinement, anything), and what the next factor
   of ten would need.

Machine: 12 cores, 30 GB, no graphics card, shared with one or two other agents that are reading
and writing text. For builds and tests use `bin/light --` (2 threads, 4 GB). For benchmark runs
you may use up to 8 threads and 12 GB: start them with
`systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- <command>` and state the
thread count in every data file. Never run two benchmark jobs at once.

## What you deliver, and where

- `src/al-fast/`: the solver, with a `README.md` (build, run, the input and output formats).
- `test/al-fast/`: the correctness suite, runnable with one command stated in the README, under
  about two minutes on two threads.
- `runs/al-fast/`: the ladder as data files, each with the command, the commit, the thread count
  and the machine; the script that writes the tables.
- `nodes/al-fast.md`: a code node in the house Markdown (`print/FORMAT.md`; model:
  `nodes/rb-numerics.md`): what was built, how it was checked, the tables (numbers from `runs/`,
  none typed by hand), what is rigorous and what is numerical, what turned out false or hard,
  what is unresolved. Plain words; no jargon without a definition.
- `scratch/al-fast/`: untracked working space.

Write only in those paths. No git commits, no `git add`: the advisor commits. Start no subagents.
Nothing is published or uploaded; downloads only from official package sources, with a generic
client name and no personal details. If you run out of time, save what you have, with a first
section "Unfinished" in `nodes/al-fast.md` that says exactly what is missing and where to resume.

**Your closing reply** (5–15 lines): the language and why, the largest `(d, r)` solved and its
time, what could be proved there and what rests on search, anything in the prover's node that
was false or unusable, the files written.
