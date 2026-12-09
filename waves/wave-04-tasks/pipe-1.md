# Task: typesetting pipeline, phase 1 — native Markdown with figures to PDF and single file (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then, in order: `waves/wave-04.md`
"Track 2: typesetting" (binding), `waves/typeset-01.md`, `print/REPORT.md` (where it stopped and the
"Resume here" commands), `print/PLAN.md`, `print/FORMAT.md`, `design/DESIGN.md`, and the part
reports it names (`print/convert/REPORT-A.md`, `print/render/REPORT-B.md`, `print/REPORT-C.md`,
`print/styles/REPORT-D.md`, `print/check/FINDINGS.md`). If your session lists a `design` skill,
load it before you change anything visible.

**Goal of this phase** (the first showing of the wave, within about 90 minutes): a document written
natively in the house Markdown, with SVG figures, goes Markdown → HTML → PDF with **no warning**, and
also to **one self-contained HTML file**. The rebit summary (`rebit/summary.md`, being written by
another delegate; do not write it) will be the first real customer; you work with your own fixture.

1. **The four rulings of the advisor** (wave brief, Track 2), implemented: (1) a wide display extends
   into the outer margin; if it still does not fit it is scaled to no less than 85 % with a line in the
   build report; below that the build fails and names the source line; edit `design/DESIGN.md` §6 to
   say exactly this, and make `print.css` agree; (2) U+203E is mapped to U+00AF in the renderer's
   output, no fallback maths face; (3) document numbers: plan CR 5, overview CR 6, the rebit paper
   CR 7 and the rebit summary CR 8; correct `print/FORMAT.md`; (4) the converter's table parser handles
   cells that contain `\|`.
2. **Native Markdown documents**: a source that is already house Markdown (no `.tex` behind it) is
   rendered directly. The rebit documents live in `rebit/` (`rebit/summary.md` doc CR 8, shape
   `working`; `rebit/paper.md` CR 7, shape `journal`) and their nodes are `nodes/rb-*.md`. Register
   them with the renderer and with `bin/roofs-pdf` (`bin/roofs-pdf rebit-summary` →
   `print/out/rebit-summary.pdf`). Make the fidelity check (`print/check/fidelity.py`) cover native
   Markdown: formula for formula, the source against the HTML.
3. **Figures**: `![caption](rebit/figures/name.svg){#fig-name}` (or a fenced div, your choice; document
   it in `print/FORMAT.md`) gives a numbered figure "Fig. 3" with its caption set in the HTML (DESIGN.md
   §7), cross-referenced as `@fig-name`; the SVG is inlined or embedded so it shows in both media; an
   unresolved figure reference or missing file fails the build. Leave a hook for what comes later and
   document it, without building it now: an interactive figure on the web that becomes its static SVG
   in print, and a film shown on the web with a still and its address in print.
4. **Single-file build**: `bin/roofs-pdf --single <doc>` (or a separate command; your choice) writes
   `print/out/artifacts/<doc>.html` to the contract of the wave brief ("The single-file pages"): one
   file; `<title>` of two to four words; every colour a custom property on `:root`, redefined for dark
   under `@media (prefers-color-scheme: dark)` guarded by `:root:not([data-theme="light"])` and again
   under `:root[data-theme="dark"]`; explicit `body` background; scripts inline; house fonts inline as
   WOFF2 (subset them if that keeps the file small); no other external resource; usable at phone width
   with a 16 px gutter and no sideways scroll; under 16 MB. Write a checker that verifies this contract
   mechanically (`print/check/single.mjs` or `.py`) and run it.
5. **Fixture**: `print/test/fixtures/native/` with a short native document that exercises every
   element the rebit documents need (sections, statements, a structured proof, numbered displays, a
   table, two SVG figures with references, a check paragraph). Build it to PDF and single file with no
   warning; render its pages as PNG and look at them yourself; fix what looks wrong.

Run the "Resume here" sequence of `print/REPORT.md` far enough to know the old documents still build
(dictionary and summary at least); the full stress test of the old documents is phase 2, not now.

**You may write:** `print/` (everything except `print/out/site/` if it exists), `bin/roofs-pdf`,
`design/DESIGN.md` §6 and §7 only, `print/styles/`, `scratch/print/`. Not `rebit/`, not `nodes/`.

**Deliver** also `print/REPORT-W4-1.md`: what works now, the exact commands, what fails, and the list
for phase 2. Keep it current as you go.
