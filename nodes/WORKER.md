# Brief for node workers (read this, then your task)

Repo: `/home/tobiasosborne/Projects/convex-roofs`, a shared checkout on one laptop. Read `NORTHSTAR.md`,
`CLAUDE.md`, `dictionary.tex` (or `dictionary.pdf`) and `dag.md` first.

`session/` holds the AI research session this repo starts from. Your node's row in `dag.md` names
the part of it that concerns you. Mine it for ideas, and trust nothing in it: re-derive every
step you take from it, re-check every citation against `refs/`, and never copy its numbers. Its
files use clashing notation; translate into the dictionary's (the table of clashes is at the end
of `dictionary.tex`).

## What you write

- Only the paths your task names: `nodes/<id>.tex` or `nodes/<id>.md`, `src/<id>/`, `test/<id>/`,
  `runs/<id>/`, and scratch under `scratch/<id>/`.
- Do **not** edit `dag.md`, `dictionary.tex`, `CLAUDE.md`, `NORTHSTAR.md`, `summary/`,
  `requirements.txt`, anything under `session/`, or anyone else's files. Do **not** commit; the
  orchestrator commits.
- Write your node file EARLY (statement and skeleton within your first stretch of work) and extend
  it as you go, so partial work survives an interruption.
- Need a new symbol or definition? Put a section "Proposed dictionary entries" at the end of your
  node file.

## Standards

- **The one failure that matters is a confident, plausible, wrong claim.** If something fails or
  only works in a weaker form, say so plainly and precisely; that is a good result. Never shrink
  the task silently: if you cannot finish part of it, record exactly what is missing and why.
- **Prior work.** State the closest result in the literature and what your node adds to it. If
  your statement is already a theorem in a paper, say so: the node becomes an `input`.
- **References.** Read the local copy in `refs/` before citing (index `refs/README.md`); cite by
  theorem or equation number. If a source you need is missing, download it into
  `refs/<firstauthor>-<year>-<shortname>-<arxivid>/` (PDF, `pdftotext` output, abstract) and list
  it in a section "References fetched" at the end of your node file. Never quote from memory.
- **Theory nodes** (`nodes/<id>.tex`): hierarchical Lamport-style proof, format below. Constants
  explicit, with their dependence on `r`, `λ_min(ρ)` and `N`. Every assumption is a named
  hypothesis `\hyp{H1}{...}`. Check formulas numerically where you can, in `scratch/<id>/`.
- **Code nodes**: test against exact results first (closed forms, symmetric instances, small cases
  done by brute force), then against an independent implementation where one exists. A
  certificate is checked in exact arithmetic by code that imports nothing from the solver. Say of
  every reported number whether it is certified or numerical.
- **Results handed on** go to `runs/<id>/` as plain text (CSV or JSON) with a header or sidecar
  giving parameters, seeds, the code path and `git rev-parse --short HEAD`.

## Compute (one machine: 64 threads, 62 GB, no GPU, shared with other projects)

- Python 3.12 in `.venv/` (numpy, scipy, sympy, matplotlib, pytest; pins in `requirements.txt`).
  Ask the orchestrator for anything else.
- Run every test and script under `bin/light -- <cmd>` (2 threads, hard 4 GB cap;
  `bin/light -m 6 -- <cmd>` for up to 6 GB). A node's test suite stays under about two minutes.
- Anything that needs more than 6 GB, more than 2 threads or more than about ten minutes: stop and
  ask the orchestrator before running it.
- LaTeX: `pdflatex`. PDFs: `pdftotext`.

## Theory node format (`nodes/<id>.tex`, compiled inside `nodes/main.tex`, macros `nodes/macros.tex`)

```
\nodehead{<id>}{<title>}{draft}{<dependencies: node ids, dictionary entries, refs with thm/eq numbers>}
\hyp{H1}{<named assumption>}
\begin{statement} ... precise statement, all constants and their dependences explicit ... \end{statement}
\begin{proof}
\step{1}{1} Claim. \pf justification naming earlier steps / nodes / dictionary entries / refs.
\step{2}{1} Sub-claim. \pf ...
\qedstep{1} \pf ...
\end{proof}
\begin{remark} What is NOT established; the closest prior result; where the session differs. \end{remark}
```
No `\documentclass`, no preamble. Use only `nodes/macros.tex` plus amsmath/amssymb/bm; a macro you
cannot avoid is defined inside your file with a name prefixed by your node id letters. Test that it
compiles: copy `nodes/main.tex` to `scratch/<id>/`, add `\input{../../nodes/<id>}` between the
NODES markers, and run pdflatex there (with `\input{../../nodes/macros}`).

## Code, numerical and research node format (`nodes/<id>.md`)

Sections: **Statement** (what the node delivers) · **What was built** (paths) · **How it was
checked** (each test: what it compares, against what exact result or source, the numbers and the
tolerance) · **Results** (tables of numbers, each marked certified or numerical; paths in
`runs/`) · **Domain of validity** (allowed inputs; the code refuses the rest with an error and a
test checks the refusal) · **Unresolved / failed** (plainly) · **Proposed dictionary entries** ·
**References fetched**.

## When you stop

Stop when the node file contains the complete result, or a precise account of exactly where and why
it fails. Reply in 5–15 lines: what is delivered, the key numbers against exact results, what
failed or is unresolved, and every file you wrote.

## The two standards (CLAUDE.md)

- **Elementary.** Your reader knows linear algebra, probability, basic quantum mechanics and what
  a Fock space is. Define anything else where you use it, in those terms, with the smallest
  example. Give the literature's name for it once, in passing. Introduce a definition only if the
  argument needs it.
- **From the Book.** Look for the statement and the proof that feel inevitable. End the node
  with a remark headed "Is this the natural form?": what a better formulation might be, or why
  this one is it.
