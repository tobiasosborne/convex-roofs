# Typesetting, wave 4, phase 3

## Family volumes and the five source checks

`bin/roofs-pdf nodes` writes one journal PDF per populated ID prefix. Each volume has its own contents, page numbers and outline. The node order comes from the converted DAG order, including companions and source files without their own row. Equations keep their per-node numbers. A citation to another family opens the named destination in the sibling PDF when the files are kept together. The combined HTML remains available for existing links and single-file builds.

The renderer resolves references against the full collection before making the volumes. The fidelity checker reads the HTML used for each family PDF and follows its cross-family references. Each volume gets a fresh Chromium process under `bin/light -m 6`. The determinism check captures the rendered HTML, styles, fonts and first proofs before starting its comparison build. If another author has rebuilt a document between the stress test and the comparison, the checker regenerates its first proof from the captured HTML.

The following source locations are the original line numbers in the phase-2 report. Each edited display was diffed against its original. The ordered TeX symbols, punctuation, equation labels and numbering agree. The check matches each formula's HTML annotation to its pagination scale.

| Node source in `nodes/` | Original display lines |
|---|---|
| `bo-toeplitz.tex` | 41, 168 |
| `bo-rate.tex` | 24 |
| `bo-hbar.tex` | 107, 233 |
| `bo-freebose.tex` | 119 |
| `bo-limits.tex` | 45, 150, 211 |
| `sh-series.tex` | 119, 231 |
| `sh-rates.tex` | 281, 368 |
| `al-entropic.tex` | 124 |
| `al-flow.tex` | 243 |
| `bo-lastparticle-sharp.tex` | 50 |

In `bo-lastparticle-sharp`, H1 and H2 cite `bo-lastparticle`. The two hypothesis declarations match its source byte for byte. In the print edition of `rb-table`, each question heads a two-column table with Geometry, Matrices, Certificates and Bosons beside their answers. The screen edition keeps the five-column comparison. Every source row matches the original byte for byte.

The family builds also exposed three long displays in indented proofs on right-hand pages. They fit once a wide display can use the unused part of the text column to its left. The outer trim clearance and minimum type size still apply. The code nodes' prose and code examples use Unicode exponents that the house faces lack. The print edition sets the corresponding base characters as superscripts in the surrounding face.

The status inventory includes the original legacy Markdown headers as well as native front matter and TeX node heads. Three legacy file declarations are visible only in the sources. The DAG row for `rb-shape` starts with “draft” and ends with “accepted” after the second review. [DAG mismatch list](DAG-MISMATCH.md)

The implementation changes are in `bin/roofs-pdf`, `bin/roofs-check`, `print/render/render.mjs`, `print/render/test/render.test.mjs`, `print/build.mjs`, `print/check/fidelity.py`, `print/paginate.js` and `print/styles/print.css`. The format and command documentation are in `print/FORMAT.md`, `print/README.md` and the future worker instructions in `print/switch.py`. The family PDFs, first pages, contact sheets and overflow inventory are in `print/out/`. The logs and independent source, scale and PDF destination checks are in `scratch/print-3/`.

## Verification

`bin/light -- bin/roofs-check` exited 0. Both builds produced identical images for all 682 pages across 18 documents. The 10 family PDFs contain 49 node sections on 574 pages. Their 17 renderer warnings are status discrepancies. Every family uses embedded house faces. The rebit paper built at its usual path with zero warnings. [Full checker log](../scratch/print-3/check-final.log)

The independent display audit found all 16 at full size. The PDF destination audit followed every cross-family annotation to an existing named destination. The PDF text of the comparison table contains each of the four column labels once per question. [Source and scale audit](../scratch/print-3/audit.py) · [PDF destination audit](../scratch/print-3/links.mjs)

The open handoff is reconciling the recorded DAG statuses. When rasterising the dictionary, Poppler also prints the same “Bad bounding box in Type 3 glyph” diagnostic recorded in phase 2. Its proof pages pass the pixel comparison.
