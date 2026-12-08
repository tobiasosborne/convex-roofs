# Task: the overview, version 0 (`fd-views`) — wave 3, writer

You are the writer of the overview of the research project in `/home/tobias/Projects/convex-roofs`
(a shared checkout; many agents write in it at once). Read first: `waves/wave-03.md`, section "The
overview, version 0" (your brief: shape, reader, the four views, the table); `NORTHSTAR.md`;
`CLAUDE.md` ("The two standards", rule 1); `dictionary.tex` (use it; define nothing twice — the
overview may `\input` or restate dictionary definitions verbatim, but never a second, different
definition); `dag.md` (status: only rows marked **accepted** count); `waves/wave-02-report.md`; and
every accepted node in `nodes/`: fd-ensembles, rf-duality, rf-continuity, fd-fock, bo-lift, bo-gap,
bo-freebose, sy-count, bo-lastparticle, bo-twobody, bo-schur, rf-ratio, rf-flat, sh-reference
(`.tex` and `.md`), bo-formation. `summary/summary.tex` shows the current house register.

**Deliver** `overview/overview.tex` and its PDF `overview/overview.pdf`, plain style (`\input` the
macros of `nodes/macros.tex`; the design package in `design/` is not selected: do not use it), ten
to fifteen pages, compiled under `bin/light` (`pdflatex`, twice). One running example carried
through every section: a two-qubit state from the family of `rf-flat`, with its numbers computed by
a script `overview/example.py` whose output is saved in `overview/example.txt` (rule 6: no number
typed by hand). The reader has linear algebra, probability, basic quantum mechanics and Fock space,
and nothing else: define every other notion on the spot in elementary terms; no jargon.
**The firm rule:** every mathematical statement cites an accepted node by id (e.g.
"(`bo-lift`, Statement 2)"), or carries the words "not yet proved" and the node's status (e.g. "not
yet proved; `bo-limits` is being written"). No statement is stronger than its node: copy hypotheses
and constants exactly. An overview that sounds finished where the nodes are not is the failure to avoid.
The nodes of this wave (analysis line, `bo-limits`, `bo-hbar`, the symplectic exploration) are being
written now: for them write the section with "not yet proved" and the dag status, and leave a
clearly marked place; you will be asked to revise once at the end of the wave with what was
accepted. Say plainly that the symplectic view is the thinnest.
**Write only** `overview/` (create it). No git commits, no `git add`. Never use Claude Fable.
**Reply** in 10 lines: page count, sections, the running example's numbers, and every statement you
had to mark "not yet proved".
