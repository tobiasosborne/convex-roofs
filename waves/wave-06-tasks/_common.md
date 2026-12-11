## Common rules for every delegate of wave 6 (read carefully)

Repository: `/home/tobias/Projects/convex-roofs` (a shared git checkout on one laptop; other agents
work in it at the same time, each in its own paths). Use absolute paths.

**Read first:** `waves/wave-06.md` (the advisor's brief; its notation is binding), `CLAUDE.md`
(binding rules), `nodes/WORKER.md` or `reviews/REVIEWER.md` (your role's brief), `NORTHSTAR.md`,
then the files your task names. `rebit/summary.md` is the house reference for register (pictures
and plain statements first, few displayed equations).

**Rules**
- No git commits, no `git add`, `stash`, `checkout`, `reset`. The advisor commits. Write only the
  paths your task lets you write.
- Do the work yourself. Start no subagents. Never use Claude Fable for anything.
- Nothing is "proved" or "accepted" because you say so: only a review by the other provider accepts
  a node. Write "open", "sketch", "numerical", "failed", "not yet reviewed" where that is the
  truth. A confident, plausible, wrong claim is the one real failure. **If a statement of the
  brief or of the advisor's leads is false, say so precisely, with the counterexample, and give
  the strongest true statement.** Two of the advisor's leads were false in wave 5.
- Keep proved, cited and computed apart, each marked. A statement from the literature is cited by
  theorem or equation number from the local copy in `refs/` after reading it; if the source is
  missing, fetch it into `refs/<firstauthor>-<year>-<shortname>-<arxivid>/` (PDF, `pdftotext`
  output, abstract) and list it under "References fetched". If it cannot be fetched (a book, a
  journal behind a wall), say so and use a source that can, or prove the statement. Nothing from
  memory. Requests to outside services carry no personal details and a generic client name.
- Say what is known: before a statement is called ours, name the closest prior result, read
  locally, and the difference.
- Every general statement says what it becomes on the house example (real states on
  span{00, 11}: `nodes/rb-formation.md`, `nodes/qb-formation.md`), written out.
- New nodes are in the house Markdown (`print/FORMAT.md`; models `nodes/rb-formation.md`,
  `nodes/qb-formation.md`): numbered statements, structured proofs with numbered steps each
  naming what it uses, named hypotheses, explicit constants. Each node ends with "Is this the
  natural form?", "Unresolved / failed", "Proposed dictionary entries", "References fetched".
- Elementary and self-contained: the reader has linear algebra, probability, basic quantum
  mechanics and the idea of Fock space. Any notion beyond that (factor, commutant, quasi-local
  algebra, Kronecker coefficient, de Finetti theorem, Rényi entropy) is defined on the spot in
  those terms with its smallest example; the literature's name is given once, in passing.
  Plain words: no jargon, no coined labels left undefined.
- Numbers live in `runs/`: no number is typed by hand into a text; it comes from a data file
  written by a script whose header gives its question and its exact command. A floating-point
  number is "numerical", with sizes, seeds and tolerances; "certified" only for exact arithmetic
  with an independent checker.
- Run everything heavy under `bin/light --` (2 threads, 4 GB; `-m 6` for 6 GB). Python is
  `.venv/bin/python` (3.12; numpy, scipy, sympy, cvxpy, clarabel, matplotlib). Code that reads a
  downloaded file runs with `python -I`. Tests: `bin/light -- .venv/bin/python -B -m pytest -q
  test/<dir>`, under two minutes.
- Nothing is published anywhere (no uploads, pushes, gists, artifacts).
- Write your node file early (statements and skeleton first) and extend it, so partial work
  survives. If you are stopped or run out of time, save what you have, with a first section
  "Unfinished" that says exactly what is missing and where to resume.

**When you stop:** reply in 5–15 lines: what is delivered (every file you wrote), what was checked
and how, anything that turned out false (the advisor's leads included), what is unresolved.
