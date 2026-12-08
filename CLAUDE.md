# How we work

Read `NORTHSTAR.md` first. This file is the whole process. Keep it short.

## The one thing that matters

A confident, plausible, wrong claim is the only real failure. Never write that something is
proved or established unless its node is `accepted`. Say "open", "sketch", "numerical" or "failed"
when that is the truth.

This repo starts from an AI research session (`session/`). It reads well and it is unreviewed.
Mine it for ideas; re-derive and re-check everything you take from it; never copy its numbers.

## Layout

| Path | What it is |
|---|---|
| `NORTHSTAR.md` | The target. Changed only by the user or the advisor. |
| `session/` | The directional prompt: the session package, verbatim, in `session/package/`. `session/README.md` says what it is, what was re-run and what the first reading found. Not trusted. Never edited. |
| `dictionary.tex` | Every symbol, definition and convention, each stated exactly once. |
| `dag.md` | The node graph: id, one-line statement, depends on, status, worker, reviewer. |
| `nodes/<id>.tex` | Theory nodes: statement and structured proof (macros in `nodes/macros.tex`, compiled by `nodes/main.tex`). |
| `nodes/<id>.md` | Code, numerical and research nodes: what was built or found, how it was checked, the numbers, what is unresolved. |
| `reviews/<id>.md` | Review verdicts. `reviews/REVIEWER.md` is the reviewer brief; `nodes/WORKER.md` the worker brief. |
| `refs/` | Local copies of the literature (untracked); `refs/README.md` is the tracked index. |
| `src/<node>/`, `test/<node>/` | Code; each code node owns its own subdirectory. Created when the first code node starts. |
| `runs/<node>/` | Outputs that nodes hand to each other: plain data files with their parameters and the commit that made them. |
| `summary/summary.tex` | The current state for an MSc physics student who has never seen this repo. |
| `explore/<topic>/` | Research notes and surveys that are not nodes. Each claim in them carries its own verification flag; a `dag.md` row may point to one. |
| `scratch/<node>/` | Untracked working space. |

## Rules

1. **No wrong confident claims.** Nothing is "proved" unless its node is `accepted`.
2. **The session is a prompt.** A statement taken from `session/` enters as a node with status
   `open`. Its row in `dag.md` says where it came from and how strong it was there (proof
   written, sketch, stated, numerical). Code from the session is ported into `src/<node>/` by a
   code node and tested there; nothing imports from `session/`.
3. **Dictionary.** A symbol or term is defined once, in `dictionary.tex`. Nodes use it and do not
   redefine it; a node that needs a new entry proposes it at the end of its file. The session's
   files disagree with each other on notation; the dictionary's table of clashes is binding.
4. **DAG.** Work is segmented by `dag.md`. A node is a real lemma or a real piece of code that a
   strong worker handles in one sitting. Tens of nodes. One node, one file.
5. **Structured proofs.** Every proof is a hierarchical Lamport-style proof: numbered steps
   ⟨1⟩1, ⟨1⟩2, …, each with its claim and a justification naming the earlier steps, nodes,
   dictionary entries or references it uses; sub-steps ⟨2⟩k where a step is not immediate; a
   final QED step. Constants are tracked explicitly, with their dependence on `r`, on
   `λ_min(ρ)` and on `N`. Every assumption is a named hypothesis (H1, H2, …).
6. **Certified, numerical, modelled.** A number is *certified* when exact arithmetic proves an
   inequality and a checker that shares no code with the solver confirms it. A floating-point
   number is *numerical*, with sizes, seeds and tolerances stated. A code node is tested against
   exact results first, then against an independent implementation. No number is typed by hand
   into a node or the summary: it comes from `runs/`, or it is quoted as the session's, with the
   file it came from.
7. **Say what is known.** Much of this subject is close to existing work. Before a node is
   called new, its file names the closest prior result, read locally, and states the difference.
8. **References.** Read the local source in `refs/` before citing it; cite by theorem or
   equation number. Nothing is quoted from memory. If a source is missing, fetch it or say so.
9. **Review: at most two rounds.** The reviewer is a different model from the author. Round 1:
   accept if only minor issues remain (they are fixed without another review). Round 2 only if
   round 1 found major issues, and it is final: accept or reject. Never a third round. A rejected
   node goes to the advisor, who restates it as `<id>-2`, splits it or reroutes around it.
10. **Summary.** `summary/summary.tex` is updated whenever a node changes status. It says plainly
    what is proved, what is numerical, what is open and what failed.

## Node status

`open` → `draft` → `accepted` or `rejected`. `input` marks a result taken from the literature; it
names the source and the theorem number, and the source has been read locally. Status lives in
`dag.md` and nowhere else is authoritative.

## Code

Python 3.12 in `.venv/` (`uv venv .venv && uv pip install --python .venv -r requirements.txt`).
Each code node has `src/<node>/` and `test/<node>/`, run with
`bin/light -- .venv/bin/pytest test/<node>`. A node's suite stays under about two minutes on two
threads; anything slower is a run, with its output in `runs/<node>/`. Every script header states
its question and its exact command. A code node states its domain of validity, refuses input
outside it with an error, and tests the refusal. Run everything under `bin/light` (2 threads,
4 GB cap, `-m 6` for 6 GB): this laptop is shared with other agents.

## Who does what

The roster is carried over from `~/Projects/FQHE`; change it here if it changes.

- **Advisor** (Claude Fable 5.2): owns `NORTHSTAR.md`; rules on rejected nodes and changes of
  direction; states the nodes that are still questions.
- **Orchestrator** (Claude Opus 5.5): dispatches workers and reviewers; keeps `dag.md`,
  `dictionary.tex`, `summary/` and this file current; is the only one who commits.
- **Workers and reviewers**: write only in their own node's paths (`nodes/<id>.*`, `src/<id>/`,
  `test/<id>/`, `runs/<id>/`, `scratch/<id>/`, or the paths their brief names). No commits.

## Housekeeping

Commit small and often on `main`. No hooks, no gates, no issue tracker. PDFs of `dictionary.tex`,
`nodes/main.tex` and `summary/summary.tex` are committed alongside their sources.
