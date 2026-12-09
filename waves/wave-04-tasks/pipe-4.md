# Task: pipeline phase 4: the paper's layout faults (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `print/REPORT-W4-3.md` (your phase 3), `print/README.md`,
`print/FORMAT.md`, `print/paginate.js`, `print/build.mjs`, `print/styles/print.css`, `design/DESIGN.md` §§6–7, and the
layout sections of the three readings of the paper: `reviews/read-paper-1.md`, `read-paper-2.md`, `read-paper-3.md`
("Pipeline layout"), and the author's lists in `waves/wave-04-report.md` (paper bullet). The paper is
`rebit/paper.md` → `print/out/rebit-paper.pdf` (35 pages); its text is final: **change no word of `rebit/paper.md`**.

**Fix in the pipeline, in this order, each with a test in `print/render/test/` or a fixture page that fails before:**
1. **Repeated lines** (the worst: a reader sees text twice). Pages 11–12 print three lines twice, beginning "which
   needs an affine cost". Find why the paginator duplicates content across a break and fix it; then scan every page of
   every document for repeated lines (a check in `bin/roofs-check` that compares each page's last lines with the next
   page's first lines in the PDF text).
2. **Tables across pages:** repeat the header row on the continuation page (the formation table, pp. 26–27), and never
   leave a header row alone at a page foot (the §12 table, p. 31).
3. **Statements and proofs:** a statement's title never at a page foot alone; a figure placed between a statement and
   its proof is moved after the proof; the end-of-proof mark never alone at a page top (p. 15 in v2).
4. **Inline formulas** never broken across a page (or line) break: `P(θ)` pp. 2–3 and the others the readings list.
5. **Page holes:** a page ending more than 30 % empty because the next block is kept together gets a warning in the
   build report naming the block; where a figure can float to fill it without separating a statement from its proof,
   let it.
6. The build of the final text (eb5bcb5) warns twice: "cross-reference page numbers, display reductions or floating
   figures did not settle after 6 passes" and "p. 21: page 24 % empty at the foot" (log
   `scratch/rebit-paper/build-apply-final.log`). The build must settle and end with no warning.
7. From the first paper's report: `@thm-` references failing the fidelity check; the space lost after a bold run-in
   ending in a colon; a display scaled down without a warning (each: test, fix).

**Then** rebuild everything with `bin/light -- bin/roofs-check` (exit 0; two builds identical), look at every page of
the paper and of `print/out/rebit-summary.pdf`, and rebuild the summary's single file
`print/out/artifacts/rebit-summary.html` (its source changed by one phrase) and the paper's
`print/out/artifacts/rebit-paper.html`; both pass `node print/check/single.mjs`. Write `print/REPORT-W4-4.md`: each fault,
cause, fix, test; what remains.

**You may write only:** `print/` (not `print/out/site/`, not the other `print/out/artifacts/rebit-*.html`), `bin/roofs-pdf`,
`bin/roofs-check`, `scratch/print-4/`. Not `rebit/`, not `nodes/`. Time: about 2 hours.
