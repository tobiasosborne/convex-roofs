# Task: pipeline phase 3: the stress test's source faults and the split collection (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `print/REPORT-W4-2.md` (what phase 2 found: the stress
test fails only on source faults and on memory), `print/README.md`, `print/FORMAT.md`, `bin/roofs-check`,
`bin/roofs-pdf`, `print/build.mjs`, and `design/DESIGN.md` §7 (displays, overflow).

**Do.**
1. **Split the node collection by family** (orchestrator's decision: one PDF per family, not more memory): the families
   are the id prefixes in `dag.md` (`fd-`, `rf-`, `bo-`, `rb-`, …). `bin/roofs-pdf nodes` builds `print/out/nodes-<family>.pdf`
   for each, one browser per document, each within the 6 GB limit under `bin/light`; `bin/roofs-check` uses them.
   Keep every other document's build and output path unchanged.
2. **The 16 too-wide displays** listed in the report (e.g. `nodes/bo-rate.tex:24`): break each across lines at a
   relation or a sum, in the source, so it fits at 100 %; change no symbol and no meaning (diff each against the
   original and say so).
3. **`bo-lastparticle-sharp`** cites H1/H2 without stating them: state them in the node's hypothesis block exactly as the
   node it takes them from states them (cite it); change nothing else.
4. **`rb-table`'s table** runs into the margin: make it fit the page (the pipeline's table rules, or a narrower layout
   in the source with the same cells); change no cell's content.
5. **`dag.md` rows that disagree with their node files**: do not edit `dag.md` (the orchestrator owns it): write the
   list to `print/DAG-MISMATCH.md` (row id, what `dag.md` says, what the node file says).
Then `bin/light -- bin/roofs-check` must exit 0, or you report exactly what still fails and why. Another delegate is
writing `rebit/paper.md` and building `rebit-paper` now: keep that build working at every save, and do not touch
`rebit/`.

**You may write only:** `print/` (code, styles, tests, `print/out/`, `print/DAG-MISMATCH.md`, a section in
`print/REPORT-W4-3.md`), `bin/roofs-pdf`, `bin/roofs-check`, the display lines of the 16 named node files,
`nodes/bo-lastparticle-sharp.tex` (hypotheses only), `nodes/rb-table.md` (table layout only), `scratch/print-3/`.
