# Task: author the node rb-table, "The same statement four times" (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then `waves/wave-04.md`
(row `rb-table`: "The same statement four times: one table, every cell citing a node"), `explore/rebit/rebit.md`
§7 (the seed's outline), `nodes/WORKER.md`, `print/FORMAT.md`, `dictionary.tex` § "The rebit", `rebit/summary.md`
(register), and every rebit node: accepted `rb-toeplitz`, `rb-shape`, `rb-bosons`, `rb-formation`, `rb-closed`,
`rb-analysis`; drafts `rb-setup`, `rb-real`, `rb-schur`, `rb-symplectic`, `rb-beyond` (all in `nodes/`), with
`dag.md` for their status.

**The node** `nodes/rb-table.md` (front matter `id`, `title`, `status: "draft"`, `depends`). The rebit's one
statement, *the roof at `m` is the cheapest way of mixing pure states to mean `m`*, said in the four languages the
project has found for it: **geometry** (the lower convex hull of the curve `(cos θ, sin θ, f(θ))`; chords and flat
polygons), **matrices** (one small positive Toeplitz programme; Schur parameters), **certificates** (the
supporting plane: `f − y` a sum of squares, zeros at the atoms), and **bosons** (the level over all positive
matrices against the roof over Toeplitz ones; cooling as a smoothed version if it fits better: decide and say why).
Rows: what the roof is; where its cheapest mixtures sit (atoms, how many, when unique); the examples
(`cos²θ`, `cos 3θ`, `cos 4θ`, the entropy cost); what changes on the sphere (`rb-beyond`). Every cell is a short
plain statement in the summary's register with a citation `[node]{.node}, Statement n`; a cell no node proves
is left empty with "open", never filled by hand; a cell citing a node not yet accepted carries "not yet
reviewed". After the table, a short proof section showing that each row's four cells are equivalent, by citing
the statements that pass between columns (no new mathematics; if a passage between two cells is missing in
every node, list it under "Gaps" instead).

**Check.** `test/rebit/rb-table/check_rb_table.py` (your own code, no import from `src/`, `bin/light`, under a
minute): every citation in the table resolves to an existing node and statement number (parse the node files),
and every example row's numbers agree with `runs/rebit/core/roof.csv` at three points per cost. Data to
`runs/rebit/rb-table/`.

**You may write only:** `nodes/rb-table.md`, `test/rebit/rb-table/`, `runs/rebit/rb-table/`, `scratch/rb-table/`.
