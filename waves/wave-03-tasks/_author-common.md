## Common rules for every node author in wave 3 (read carefully)

Repository: `/home/tobias/Projects/convex-roofs` (a shared git checkout on one laptop; other agents
work in it at the same time, each in its own paths).

**Read first, in this order:** `waves/wave-03.md` (the advisor's brief for this wave), `CLAUDE.md` (binding rules), `NORTHSTAR.md` (the target),
`dictionary.tex` (the single database of notation: use it, never redefine it), `nodes/WORKER.md`
(your brief: format, standards, compute rules), `nodes/fd-ensembles.tex` (the first node, the
house style to follow: elementary, self-contained, Lamport-style structured proof), then the parts
of `plan/plan.tex` and the drafts in `plan/drafts/` named in your task, and the rows of
`council/plan/LEDGER.md` named in your task (the council's corrections to the plan; they bind).

**What you deliver**
- `nodes/<id>.tex` in the theory-node format of `nodes/WORKER.md` (`\nodehead{<id>}{title}{draft}{deps}`,
  named hypotheses `\hyp{H1}{...}`, `statement`, structured proof with `\step`, `\pf`, `\qedstep`).
  Constants explicit, with their dependence on `r`, `\lambda_{\min}` and `N`.
- A check of the main statement in the smallest case (one qubit, or two qubits for line C), exact
  where possible, numerical otherwise (sizes, seeds, tolerances stated): a script
  `test/<id>/check_<id>.py` (or pytest file `test/<id>/test_<id>.py`) with a header giving its
  question and its exact command, run as `bin/light -- .venv/bin/python test/<id>/check_<id>.py`
  (or `bin/light -- .venv/bin/pytest test/<id>`), under two minutes. Report its output in the
  node (a short "Check" paragraph) and in your reply.
- The node must compile: copy `nodes/main.tex` to `scratch/<id>/`, point its `\input`s at
  `../../nodes/macros` and `../../nodes/<id>`, run `pdflatex` there (under `bin/light`).
- End the node with `\begin{remark}[Is this the natural form?] ... \end{remark}`: what a better
  formulation might be, or why this one is it.
- A section (remark) "Proposed dictionary entries" at the end for every symbol or term you need
  that `dictionary.tex` lacks. Do not edit `dictionary.tex` yourself.

**You may write only:** `nodes/<id>.tex` (and the second node file your task names, if any),
`test/<id>/`, `scratch/<id>/`, `runs/<id>/`, and new folders under `refs/` for sources you fetch.
Nothing else: not `dag.md`, `dictionary.tex`, `summary/`, `plan/`, `CLAUDE.md`, other nodes, or
anything under `design/` or `session/`.

**Rules**
- No git commits, no `git add`. The orchestrator commits.
- Tag nothing as proved or accepted. The node's status is `draft`; only an independent review can
  change it. Write "open", "sketch", "numerical", "failed" where that is the truth.
- The one real failure is a confident, plausible, wrong claim. If a statement of the plan is false
  or only holds in a weaker form, say so precisely, with the counterexample, and prove the
  strongest true statement. Never shrink the task silently.
- The drafts in `plan/drafts/` are unreviewed. Re-derive every step you take from them. Do not
  rely on anything a draft or the plan tags `[GUESS]` or `guess`; prove it or leave it open.
- Cite a paper only after reading the cited theorem in its local copy in `refs/` (index
  `refs/README.md`), by theorem or equation number. Nothing from memory. Fetch a missing source
  into `refs/<firstauthor>-<year>-<short>-<arxivid>/` and list it at the end of the node.
- **Cite only accepted nodes** (status `accepted` in `dag.md`): fd-ensembles, rf-duality,
  rf-continuity, fd-fock, bo-lift, bo-gap, bo-freebose, sy-count, bo-lastparticle, bo-twobody,
  bo-schur, rf-ratio, rf-flat, sh-reference, bo-formation. Say exactly which numbered statement of
  theirs you use. If you need a statement of a node still being written in this wave, prove what
  you need yourself, or state it as a named hypothesis and say so plainly.
- **Numbers live in `runs/<id>/`** (CLAUDE.md rule 6): the check script writes its output to a
  plain data file in `runs/<id>/` (with its parameters, seeds and the exact command); the node's
  "Check" paragraph names that file and quotes only what it needs. No number typed by hand.
- **Shared checkout.** Many agents write in this repository at once, each in its own paths. Never
  run `git add`, `git commit`, `git stash`, `git checkout` or `git reset`. Do not touch other
  agents' files. Never use or spawn Claude Fable (any `claude-fable-*` model) for anything; for
  fetching or reading sources you may use a Sonnet or Haiku subagent. No personal details of anyone
  in any request to an outside service; fetches use a generic client name.
- Elementary and self-contained (CLAUDE.md, "The two standards"): the reader knows linear
  algebra, probability, basic quantum mechanics and what a Fock space is. Define anything beyond
  that on the spot, in those terms, with the one-qubit example; give the literature's name once,
  in passing. No jargon. Build as few definitions as possible. Never refer the reader to
  `plan/drafts/` or the session: a node stands on its own.
- Say what is known: name the closest prior result (read locally) and what the node adds.
- Run everything under `bin/light` (2 threads, 4 GB).

**When you stop:** reply in 5–15 lines: what is delivered, where the statement differs from the
plan (and why), the check's numbers, what is unresolved, and every file you wrote.

**Hard stop (advisor, 11:12Z).** Write your file by 15:30Z; if unfinished, save what you have with a first section "Unfinished" saying exactly what is missing. Nothing may run at or after 16:00Z.
