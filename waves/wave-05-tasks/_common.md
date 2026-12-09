## Common rules for every delegate of wave 5 (read carefully)

Repository: `/home/tobias/Projects/convex-roofs` (a shared git checkout on one laptop; other agents
work in it at the same time, each in its own paths). Use absolute paths.

**Read first:** `waves/wave-05.md` (the advisor's brief), `CLAUDE.md` (binding rules),
`dictionary.tex` (sections "The rebit" and "The qubit" fix the conventions: Bloch vector `𝐫`,
`P(𝐧) = (I + 𝐧·σ)/2`, the rebit is the great circle `n_y = 0`, `z` to the right, `x` up), then
the files your task names. `rebit/summary.md` is the house reference for register (pictures and
plain statements first, few displayed equations).

**Rules**
- No git commits, no `git add`, `stash`, `checkout`, `reset`. The orchestrator commits. Write only
  the paths your task lets you write.
- Do the work yourself. Start no subagents (except, if your task allows it, one Sonnet or Haiku
  helper for fetching or reading sources). Never use Claude Fable for anything.
- Nothing is "proved" or "accepted" because you say so: only a review by another provider accepts
  a node. Write "open", "sketch", "numerical", "failed", "not yet reviewed" where that is the
  truth. A confident, plausible, wrong claim is the one real failure. If a statement of a draft,
  of the brief or of the advisor's leads is false, say so precisely, with the counterexample, and
  give the strongest true statement.
- Every general statement says what it is on the circle (citing the accepted `rb-*` node and its
  statement number) and, where it differs, on the sphere (citing the `qb-*` node when it exists).
  Nothing about `d ≥ 3` on the strength of the qubit.
- Prior work: read the local copy in `refs/` before citing it; cite by theorem or equation
  number; say exactly what is old and what, if anything, is ours. Nothing from memory.
- Numbers live in `runs/`: no number is typed by hand into a text; it comes from a data file
  written by a script whose header gives its question and its exact command.
- Run everything heavy under `bin/light --` (2 threads, 4 GB; `-m 6` for 6 GB). Python is
  `.venv/bin/python` (3.12; numpy, scipy, sympy, cvxpy 1.9.4, clarabel, matplotlib). Code that
  reads a downloaded file runs with `python -I`.
- New nodes and documents are in the house Markdown (`print/FORMAT.md`; model: `nodes/rb-*.md`).
  Old `.tex` nodes stay `.tex`. Status words in documents are generated, never typed
  (`scratch/rebit-paper/status.py`).
- Elementary and self-contained (CLAUDE.md, "The two standards"). Names like Lorentz group,
  Möbius map, moment map, Duistermaat–Heckman are given once, in passing; the statement is made
  in elementary terms. No jargon.
- No personal details of anyone in any request to an outside service; a generic client name.
  Nothing is published anywhere (no uploads, pushes, gists, artifacts).
- If you are stopped or run out of time, save what you have, with a first section "Unfinished"
  that says exactly what is missing and where to resume.

**When you stop:** reply in 5–15 lines: what is delivered (every file you wrote), what was checked
and how, anything that turned out false, what is unresolved.
