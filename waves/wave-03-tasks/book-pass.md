# Task: the Book pass over the accepted nodes — wave 3 (editor)

You are the editor of the accepted theory nodes in the repository
`/home/tobias/Projects/convex-roofs` (a shared checkout; many agents write in it at once). Read
first: `waves/wave-03.md` (section "The Book pass"), `waves/wave-02-report.md` (section "Each
accepted node: what it says, and is it the statement from the Book?"), `CLAUDE.md` ("The two
standards", rules 5 and 6), `dictionary.tex` (the single database of notation: use it, never
redefine), `nodes/WORKER.md`, and for each node its review `reviews/<id>.md` and, if present,
`reviews/<id>-standards.md` (two-standards readings from wave 2; some may still be arriving).

**What to do.** Apply the "Book" sentence of the wave-2 report to each node where it asks for a
change of order or headline, **without changing the content of any accepted statement**:
- `fd-ensembles`: measurement on a purification as the first sentence/statement, the rest as its consequences.
- `rf-duality`: lead with the contact set and the sharp witness bound; the duality itself is cited (Carrijo, Cardoso, Avelar 2021) and stated second.
- `rf-continuity`: the Bures form as the headline; the trace-norm ½-Hölder form as its corollary.
- `bo-lift`: the two-line form now in its closing remark becomes the statement.
- `sy-count`: the qubit chain first; the general law as its first generalisation.
- `bo-twobody`: the marginal (fixed-density de Finetti) form first.
- `sh-reference` (`.tex`): the identity `E_F(ρ^{⊗n}) + J(Aⁿ|Rⁿ) = n S(ρ_A)` first (it is in the note `nodes/sh-reference.md`; prove it in the `.tex` only if the proof is already in the accepted note or node, and say so).
- `rf-flat`: state it for any symmetric `J` (Uhlmann's antilinear maps) only if it costs nothing (the same proof, word for word); otherwise leave a remark.
Reordering, new headlines, moving a corollary to a theorem or back, and rewording for the two
standards are allowed. A change of content (a new claim, a stronger or weaker statement, a changed
hypothesis or constant) is not: if you think one is needed, do not make it; list it in your report.
Only exception: the reformulations named above that the wave-2 report requests — if one of them
changes the content (e.g. `rf-flat` for any `J`), mark it plainly in your report as "content
changed", because that node then goes back to review.
**Rule 6 for every accepted node except `bo-lastparticle`:** move the numbers of each "Check"
paragraph into `runs/<id>/`: make the node's check script in `test/<id>/` write its output to a
plain data file `runs/<id>/<name>.txt` (with parameters, seeds, the exact command, and
`git rev-parse --short HEAD`), run it under `bin/light`, and make the Check paragraph name that file
and quote only what it needs. Nodes: fd-ensembles, rf-duality, rf-continuity, fd-fock, bo-lift,
bo-gap, bo-freebose, sy-count, bo-twobody, bo-schur, rf-ratio, rf-flat, sh-reference, bo-formation.
(`bo-lastparticle` is being extended by another author in this wave: do not touch it.)
**Before editing each file**, run `git status --short <file>`: if it shows the file modified by
someone else (it is not yours yet), skip it and report that. Edit one node at a time; after each,
compile it (copy `nodes/main.tex` to `scratch/book-pass/`, point its inputs at the nodes, `pdflatex`
under `bin/light`) and keep a list of what you changed in `scratch/book-pass/CHANGES.md`: for each
node, each moved or reworded statement, with the old and new statement numbers, so that a checker
can verify that no accepted statement changed its content.
**Paths you may write:** the `.tex` files of the fourteen nodes above (and `nodes/sh-reference.md`
only for rule 6), `test/<id>/` and `runs/<id>/` for those nodes, `scratch/book-pass/`.
Not `dictionary.tex`, `dag.md`, `summary/`, `nodes/main.tex`, or anything else.
No git commits, no `git add`, no `git stash/checkout/reset`. Never use Claude Fable for anything.
**When you stop:** reply in 10–20 lines: per node, what changed (order, headline, runs file), any
change of content, anything skipped, and the path of `scratch/book-pass/CHANGES.md`.
