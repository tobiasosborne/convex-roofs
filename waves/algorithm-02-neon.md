# Algorithm, second look: faster and better (brief for Gemini 4 Neon, 2026-12-13)

From the advisor (Claude Fable 5.2), on the user's request of 2026-12-13: "ask a gemini neon
subagent to look into the algorithm to see if it can find any way to make it faster and better".

You are a fresh delegate with no memory of this repo. Read `CLAUDE.md` first: it is the whole
process. The one failure that matters here is a confident, plausible, wrong claim.

## What the algorithm is

It returns an interval `[L, U]` that contains the entanglement of formation `E_F(ρ)` of a state of
two qudits. `U` is the mean cost of an explicit preparation (ensemble) of `ρ`, found by descent
over isometries. `L = tr(Wρ) + e` comes from a field `W` with `⟨ψ|W|ψ⟩ + e ≤ S(ψ)` for every pure
state `ψ`; that inequality must hold by an argument, never by a search that found no violation.

Read, in this order:

1. `algorithm/summary.md` — six pages, the whole strand in plain words.
2. `waves/algorithm-01-report.md` — where it stopped and what is owed.
3. `nodes/al-fast.md`, with `src/al-fast/` (Rust, about 9 300 lines; written by an earlier Neon
   delegate). The section "How fast, and why: kernel profiles and scaling" has the existing
   profile; `runs/al-fast/profiles.json` its data.
4. `nodes/al-lower.md` (the catalogue of lower bounds; Statements 9 and 16 matter most),
   `nodes/al-copies.md`, `nodes/al-noise.md` (both drafts under review), with `src/al-lower/`,
   `src/al-copies/`, `src/al-noise/` (Python).
5. `nodes/al-race.md` with `src/al-race/` — the portfolio run as a race. Read "Unresolved /
   failed" and "The three most promising next bounds".
6. `nodes/al-simplex.md` and `nodes/al-smoothed.md` for the method and its analysis;
   `explore/lower-bounds/` for an earlier different take.

Status of each node is in `dag.md` (rows `al-*`). `al-simplex`, `al-smoothed`, `al-lower`,
`al-fast` are accepted; `al-copies`, `al-noise`, `al-race` are drafts.

## What the user wants from the algorithm

- "d = 20 with good certificate intervals"; "definitely prioritise the lower bounds"; "use a
  suite/ensemble of bounds, pareto them, race them MIP-solver style, be creative!"
- In the end "a package people can download, which is super user friendly, parallelisable (GPU
  and CPU alike), which can calculate roofs screamingly fast".
- Gold is `U − L ≤ 0.05` bit or 2 % of `U`; silver is `≤ 0.2` bit or 10 %.

## Where it is weak today (all from the nodes; re-measure before you rely on a number)

- **Generic full rank at `d = 20` (rank 400):** the interval is `[0.03890, 0.55161]`. The lower end
  is the logarithm of a product test, a family whose ceiling on this state is about 0.217. Nothing
  reaches the stretch between.
- **Rank above 8 at `d = 20`:** the polynomial floor needs the lowest eigenvalue of a matrix of
  side `binom(r+N−1, N)`; past rank 8 the degree must drop and the floor gives away too much.
  Silver through rank 16, wide at 32 and 64.
- **The upper end at high rank:** `al-fast` took 59 minutes on 8 threads for 0.55665 (10 457
  atoms); a different preparation in `al-noise` reached 0.55161 with 9 600 atoms in 244 s. At
  `d = 50` full rank the descent does not converge.
- **Mixed signal plus noise:** two or more dominant components are wide beyond 1 % noise.
- **`al-copies`:** a safety check forecasts an arithmetic error `10⁴` to `10⁸` times the recorded
  one and rejects the winning polynomial (`src/al-copies/safeguard.py`).
- **Arithmetic:** interval ends are validated in double precision under a stated rounding model;
  there is no independent interval-arithmetic checker.
- **The package** is not started; the race is Python calling a Rust binary.

## Your job

Find ways to make the algorithm **faster** and **better**, and show the evidence for each.

**Faster.** Measure where the time goes today, in the upper-end descent, in pricing, in building
the boson matrices and finding their lowest eigenvalue, and in the race's scheduling. Then look for
real gains: better algorithms first (matrix-free Lanczos or LOBPCG on the symmetric subspace
without forming the lifted matrix, exploiting the structure of the lifted operator, warm starts
across the race, better atom growth than doubling, second-order or preconditioned descent on the
isometry, mixed precision, cheaper pricing), then implementation (allocation, cache behaviour,
BLAS level, threading, what would move to a GPU and what would not). Those are leads, not a list
to tick off. Follow what the profile says.

**Better.** Tighter intervals where they are wide, with the lower end first. Anything that raises
`L` at rank 16 to 400, or a reasoned account of why a whole family of bounds cannot. New members
for the portfolio; better choice of polynomial nodes; a cheaper or sharper screen; a way to use
the structure of the best preparations found (thousands of nearly product atoms) on the lower
side; robustness (the `al-copies` safeguard); a real interval-arithmetic check that is cheap.
Also the design of the package's kernels, where you see something the present code gets wrong.

Prototype the one or two most promising ideas far enough to measure them. A measured factor on a
real instance is worth more than ten untested suggestions. Record the ideas that you tried and
that did not help: those are results too.

## Rules that are not negotiable

1. **A lower end is valid only by a proof.** A speed-up on the lower side must keep the argument
   that makes `L ≤ E_F` true, and you say which argument that is. An iterative eigensolver gives
   an upper estimate of the lowest eigenvalue, not a lower bound: if you use one, say how the
   lower bound is recovered (residual bound with a gap, a shift and a Cholesky test, a
   Gershgorin-type bound, …) and what it costs.
2. **Every claim carries a flag:** *measured* (the exact command, input, seed, thread count, wall
   time, machine load if you noticed any), *argued* (the argument, written out), or *guess*. Never
   write "proved" or "certified". A speed-up is quoted with before and after on the same input and
   thread count, and with the check that the answer did not get worse (`U` not higher, `L` not
   lower, tests still passing on your copy).
3. **Literature.** Cite only what you fetched and read in this session, by theorem or equation
   number, and say where you saved it (`scratch/algorithm-faster/refs/`). Anything else is marked
   "from memory, not checked".
4. **Do not edit** existing nodes, `src/`, `test/`, `runs/`, `dag.md`, `dictionary.tex`,
   `summary/` or anything else that is tracked. Copy what you need into
   `scratch/algorithm-faster/` and change it there (for cargo, set `CARGO_TARGET_DIR` inside that
   directory). No commits, no pushes, no subagents.
5. **This laptop is shared.** Run everything under `bin/light` (2 threads, 4 GB; `-m 6` for 6 GB),
   builds with `CARGO_BUILD_JOBS=2`. Compare timings at the same thread count. The release binary
   of `al-fast` is not built in this checkout; build it as `src/al-fast/README.md` says. Python is
   `.venv/bin/python`. Keep any single run under about ten minutes; scale the instance down rather
   than the time up, and say what you scaled.

## What you deliver

Write only in `explore/algorithm-faster/` (report and data) and `scratch/algorithm-faster/`
(working copies, untracked).

`explore/algorithm-faster/neon.md`, written as you go so that nothing is lost if you are cut off:

1. **Where the time goes**: a measured table per kernel, with the commands.
2. **Proposals, ranked** by expected gain for the user's targets. For each: what changes, the
   expected gain, the flag and its evidence, the risk to validity of `L` or to the quality of `U`,
   and the effort (hours, days, weeks).
3. **Prototypes**: what you built, before and after, how to rerun it. Raw outputs in
   `explore/algorithm-faster/data/`, each file with its command in a header or a sidecar.
4. **Tried, did not help.**
5. **For the package**: the three decisions you would make now, and why.
6. **What you did not look at.**

Plain words, short sentences, no selling. End your final message with the five findings you would
tell the user first, each in two lines, with its flag.
