# print/: every document as HTML first, its PDF that HTML paginated in a browser

- **Everything:** `bin/roofs-pdf --all` → `print/out/<doc>.pdf`. Add `--proof` for page PNGs (`print/.work/<doc>/pages/`) and contact sheets, `--strict` to fail on warnings, `--tolerant` while sources are in flux.
- **One document:** `bin/roofs-pdf dictionary` (also `summary`, `plan`, `overview`, `rebit-paper`, `rebit-summary`). For the collection, `bin/roofs-pdf nodes` writes `print/out/nodes-<family>.pdf` for each ID prefix, including companion notes. The `--single` option still writes and checks the combined HTML for `nodes`.
- **The steps:** `print/tex2md --all` (sources → house Markdown in `print/build/md/`, `print/FORMAT.md`) → `node print/render/render.mjs` (HTML, `print/build/print/`) → `print/check/fidelity.py` (every formula of the source is in the HTML) → `node print/build.mjs` (Paged.js in Chromium, `print/paginate.js`).
- **Check it all:** `bin/roofs-check` (tests, the full build, the fixtures, a PDF-text scan for repeated lines at every page turn, a PDF-text scan that finds every table row of the HTML (`print/check/table_rows.py`), a second build that must give the same page images, the single-file contract); `--quick` for the tests alone.
- **Read the report:** `print/.work/<doc>/report.json` (errors, warnings, notes, displays set smaller), `print/out/OVERFLOW-html.md` (wide displays).
- **Faults name the source line** (`nodes/x.tex:41`); the cure is in the source, never in `print/build/`.
- **Needs:** Node with `print/node_modules` (`npm ci` in `print/`), pandoc 3, `.venv/bin/python`, poppler (`pdftotext`, `pdftoppm`), ImageMagick for proofs.
- **Rules of the page:** `design/DESIGN.md` §§6, 7, 9 and `design/specimens/OVERFLOW.md`; the format: `print/FORMAT.md`; the switch from `.tex`: `print/SWITCH.md`.
