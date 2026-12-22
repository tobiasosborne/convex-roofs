# How we work

Read `NORTHSTAR.md` first. This file is the whole process. Keep it short.

## The one thing that matters

A confident, plausible, wrong claim is the only real failure. Never write that something is
proved or established unless its node is `accepted`. Say "open", "sketch", "numerical" or "failed"
when that is the truth.

This repo starts from an AI research session (`session/`). It reads well and it is unreviewed.
Mine it for ideas; re-derive and re-check everything you take from it; never copy its numbers.

## The two standards

**From the Book.** We want the statement and the proof that feel inevitable. A node can be
correct and still not be finished: if a reviewer or the advisor sees a more natural statement or
a shorter proof, the node is restated. Each node file ends with a short remark, "Is this the
natural form?", that says what a better formulation might be, or why this one is it.

**Elementary and self-contained.** The reader knows linear algebra, probability, basic quantum
mechanics and what a Fock space is. Nothing else is assumed. A notion beyond that is defined on
the spot in those terms, with the smallest example (usually one qubit, where the pure states are
the Bloch sphere), and only if the argument needs it. The name the literature uses for it is
given once, in passing, so that the reader can look it up. Build as few definitions as possible.
The model is `~/Projects/PicoGPT.jl`.

**The house example.** The rebit runs throughout (`NORTHSTAR.md`, "The example that runs
throughout"): pure states on a circle, states in a disc, measures given by their Fourier
coefficients. Every node says what its main statement becomes on the circle, written out
explicitly, and the overview carries this one example through every section. The qubit is the
second example.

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
| `plan/` | The argument plan: `plan/drafts/` (independent drafts and their common `BRIEF.md`), `plan/plan.tex` (the synthesis). |
| `council/<topic>/` | Reviews of a plan or of a headline result by four models from four providers, with a `LEDGER.md` of scores and findings. |
| `rebit/` | The house example in full (wave 4): `paper.md`, `summary.md`, `figures/`, `web/` (interactive pages), `film/`. Written in the house Markdown of `print/FORMAT.md`; its nodes are `nodes/rb-*.md`, its code `src/rebit/`. |
| `qubit/` | The second house example (wave 5): documents and figures, `summary.md` ("Roofs in a ball"). Not created yet (wave 5 paused before the documents); the seed is `explore/qubit/qubit.md`. Its nodes are `nodes/qb-*.md`, its code `src/qubit/`, its data `runs/qubit/`. |
| `algorithm/` | The algorithm strand (2026-12-10): `summary.md` ("Certified intervals for convex roofs") and `figures/`. Its nodes are `nodes/al-*.md`, its code `src/al-*/`, its runs `runs/al-*/`; briefs `waves/algorithm-01*.md`. |
| `manycopy/` | Many copies as a lattice (wave 6): `paper.md` (the account), `figures/`, `web/` (the explainer with interactive demos). Its nodes are `nodes/mc-*.md`, its code `src/mc-*/` and `src/manycopy/`. |
| `lean/` | Lean 4 proofs (`lean/ConvexRoofs/`), Mathlib shared with other projects of this machine. Run only through `bin/roofs-lean`. Its nodes are `nodes/ln-*.md`. |
| `explore/book/` | The Book strand: `BOOK.md` ("Short proofs about convex roofs", CR 11) and its topic notes, unaccepted. Its nodes are `nodes/bk-*.md` (wave 8). |
| `overview/` | `overview.tex`, the project-wide document ("The entanglement of formation from four points of view"), its example script and numbers; `introduction/` holds the author's introduction (`revision.md`, settled with him) and the edits it was built from. |
| `explore/prior-art/` | What of the synthesis is already in print: six readers' reports, their brief, and the advisor's `LEDGER.md`, which says which quotations were checked. |
| `waves/` | `wave-NN.md`: the advisor's brief for a wave of work. `wave-NN-report.md`: the orchestrator's report. |
| `design/` | The design package. The user chose the direction `series`, without its blue band (2026-12-08). |
| `print/` | The renderer: every document is HTML first, and its PDF is that HTML paginated in a browser, as `~/Projects/PicoGPT.jl` does. LaTeX is not the renderer. `print/README.md` says how to build; `bin/roofs-check` checks the whole pipeline; finished PDFs are in `print/out/`, single-file pages in `print/out/artifacts/`. The rebit and qubit documents are written in the house Markdown (`print/FORMAT.md`). The older `.tex` files remain the sources of the general case until the advisor runs `print/SWITCH.md`. |
| `bin/quota-pace` | Says, per provider, whether usage is at or under pace. Run before every dispatch. |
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
9. **Review: at most three rounds.** The reviewer is a different model from the author, from a
   different provider where possible. Round 1: accept if only minor issues and nits remain (they
   are fixed without another review). Round 2 only if round 1 found a major issue. Round 3 only
   for a result the plan marks as vital, and only if round 2 still found a blocker; it is final.
   A rejected node goes to the advisor, who restates it as `<id>-2`, splits it or reroutes
   around it.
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

**In force since 2026-12-22, until the user says otherwise** (`waves/wave-08.md`): orchestrators and workers are Claude Opus 5.6
at effort `high` or `xhigh`, nothing else; reviewers are GPT-6.2 Sol or a fresh Opus 5.6, and an Opus review of an Opus node
counts; "lean is the ultimate review" (the user); each track has an orchestrator who lands its own paths with
`bin/land`; Claude is not held to the weekly pace. Where the list below differs, this paragraph holds.

Set by the user on 2026-12-08.

- **Advisor and project lead** (Claude Fable 5.2): owns the project and `NORTHSTAR.md`; writes
  the brief for each wave; rules on plans, on rejected nodes and on changes of direction; decides
  what is vital. Fable is never used as a subagent or worker.
- **Orchestrator** (Claude Opus 5.5), one per wave: dispatches workers and reviewers; keeps
  `dag.md`, `dictionary.tex`, `summary/` and this file current; is the only one who commits, and
  stages only the paths of its own wave.
- **Workers, by default**: Claude Opus 5.5 (`claudeAgent`, `claude-opus-5-5`, effort `high`), as
  fresh delegates: node proofs, code, numerics, typesetting, design. The user on 2026-12-08:
  "prioritise claude usage: use opus workers predominantly". Sonnet and Haiku for reading,
  fetching and checking.
- **Prover for the hardest steps, and first reviewer of Opus's proofs**: GPT-6.2 Astra (`codex`,
  `gpt-6.2-astra`, reasoning effort `xhigh`). A node goes to Astra as author when the advisor
  marks it so, or when an Opus proof has failed a review with a blocker.
- **Ideas, second reviewer, all-round work**: Gemini 4 Neon (`antigravity`, `gemini-4-neon`).
- **A different take**: Muse (`muse`, `muse-wonder-full-1.0`), asked for an independent view.
- **Reviews** are by a different provider than the author: for an Opus node, the first of Astra,
  Neon, Muse that is at pace.
- **Workers and reviewers** write only in their own node's paths (`nodes/<id>.*`, `src/<id>/`,
  `test/<id>/`, `runs/<id>/`, `scratch/<id>/`, or the paths their brief names). No commits.

## Pace

Work at quota pace on Claude, Codex, Gemini and Muse: over each weekly window, the share used
follows the share of the week that has passed. Run `bin/quota-pace` before every dispatch.
Dispatch to a provider only when it says `go`. Claude comes first: spend its share before the
others'. When Claude is on `hold`, a worker's job goes to Astra, then Neon, and returns to Opus
when Claude is `go` again; a review never goes to the author's provider. Reset credits and paid
extra usage are the user's to spend, never ours.

Gemini and Muse burn fast: **at most one Neon delegate and at most one Muse delegate running at
any time** (the user, 2026-12-09). Every delegate, of every provider, is started and managed with
T3 Code's `delegate_task` and its thread and task tools, never with the built-in Agent tool or a
provider's command line (the user, 2026-12-09).

## Housekeeping

Commit small and often on `main`, with `bin/land` when several tracks run (one lock, named paths only). No hooks, no gates, no issue tracker. PDFs of `dictionary.tex`,
`nodes/main.tex` and `summary/summary.tex` are committed alongside their sources.
