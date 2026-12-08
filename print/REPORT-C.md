# Report C: the PDF from HTML

Status: stopped early on the lead's order (quota), about 11:50Z. See 'Unfinished'.

## For D and B: what the PDF checks have caught so far

1. **Fallback faces (a hard error).** `pdffonts` finds faces that are not house faces:
   - `dictionary`: **Tinos** sets `‾` (U+203E), Temml's glyph for `\overline` (p. 7, 15).
     TeX Gyre Schola Math has U+00AF, U+0305 and U+2015 but not U+203E. Fix in D's math stack
     (add a house maths face that has U+203E, e.g. STIX Two Math or New CM Math, after Schola
     Math) or in B (map U+203E → U+00AF in Temml's `<mo>` for over/underlines).
   - (fixture) `⟨ ⟩` (U+27E8/9) of the step tags are in neither League Spartan nor Schola text:
     every stack that may set a step tag or a cited step (`⟨1⟩2` in running text) must end in
     the maths face. D's `--font-sans` and `--font-serif` already end in "Roofs Math": fine.
2. **The page shape.** B's print documents link only `print.css`; `paginate.js` adds
   `../styles/page-<data-shape>.css` itself when no `page-*.css` is linked (REPORT-D's fallback).
3. **Wide displays: D's section D of print.css differs from the rule I was given.** The lead's
   rule (now in `design/specimens/OVERFLOW.md`): extend into the outer margin up to the page edge
   less 0.25 in; wider still → set smaller to fit, with a report line (warning; `--strict`
   fails). `paginate.js` does this itself with inline margins and the class `.pg-extended`
   (`.pg-extended--verso/--recto`); it never uses `.pg-wide`, so D's `.pg-wide` rules are inert.
   D may delete them or keep them; nothing depends on them.
4. **Running heads.** `paginate.js` emits, on every page but the first,
   `<div class="pg-head pg-head--verso|--recto"><span class="pg-folio">N</span><span class="pg-rh">…</span></div>`
   (same order on both sides; D's `row-reverse` puts the recto folio at the outer corner), and on
   page 1 `<div class="pg-foot pg-foot--first"><span class="pg-folio">1</span></div>`.
   In the node collection the recto's `.pg-rh` holds `<span class="node-id">id</span>`. One-sided
   shapes (`--pg-twoside: 0`, the working page) use the recto head on every page.
   Positions: the head's baseline sits `--pg-headsep` above the text block, the first page's
   folio `--pg-footskip` below it (read from D's `page-<shape>.css`).
5. **CSS injected by paginate.js** (the minimum; D's sheets come first and win everywhere else):
   `.pg-first { margin-top: 0 !important }` (first block on a page), `.pg-head, .pg-foot
   { position: absolute; z-index: 2 }`, `.pg-xpage { white-space: nowrap }` (the " (p. N)" after
   a reference to a node, section or dictionary entry on another spread), `.pg-extended
   { max-width: none !important }`; plus low-priority fallbacks for `.pg-head/.pg-foot/.pg-rh`
   placed *before* D's sheets.

## What works (tested)

- `print/build.mjs` + `print/paginate.js`: serve the build directory, Chromium from
  `~/.cache/ms-playwright`, Paged.js 0.4.3 Previewer, passes repeated until " (p. N)" page numbers
  and display reductions settle, `page.pdf`, pdf-lib outline (title, then node "id — title" or
  h2/h3 nested), metadata (title, subject, producer "convex-roofs print", no author),
  PageMode /UseOutlines.
- Loud checks, each seen to fire: fallback face via `pdffonts` with the guilty characters and
  pages named through `mutool trace` (fixture: DejaVu for ⟨⟩; dictionary: Tinos for U+203E);
  missing page-shape sheet (HTTP 404); text lost off a page / into the overflow column (fixture,
  an equation number, before the display rule was fixed); unresolved references and `.math-error`
  (before pagination; `--tolerant` turns them into warnings); B's `report.json` `unresolved`
  entries filtered by document; page errors, console errors, failed requests, Paged.js "Layout
  repeated" loops; page count Chromium vs Paged.js; empty text layer. A failed PDF is moved to
  `print/.work/<doc>/<doc>.failed.pdf`.
- Wide displays by the rule in `design/specimens/OVERFLOW.md` (rewritten): fixture shows a recto
  display extended right, a verso one extended left, an oversize one set at 59 % with a warning.
- `--proof`: `print/.work/<doc>/pages/p-NNN.png` (110 dpi), contact sheet (spreads, 8 a row) →
  `print/out/<doc>-contact.png`, `print/out/<doc>-p001.png`.
- Page counts so far: **summary 5 pages** (`print/out/summary.pdf`, clean, 0 warnings);
  dictionary 15 pages, **fails** on the Tinos U+203E fallback (item 1 above), 2 displays set at
  94 % on p. 9; fixture 9 pages, clean.
- `bin/roofs-pdf` (written, not yet run end to end): tex2md → render.mjs → fidelity.py (skipped
  with a warning if absent) → build.mjs under `bin/light -m 6`, page counts at the end.

## Unfinished

- **nodes** and **plan** not yet built. A `nodes --tolerant` run was started in the background
  (5 MB HTML; it was still on pass 1 after 2 min); its result, if it finished, is in
  `print/.work/nodes/report.json`. Without `--tolerant` both fail on B's unresolved references
  (308 in nodes, 1 in plan), as they should.
- `print/README.md` not written. Content for it: the header comments of `print/build.mjs` and
  `print/paginate.js`, the flags of `bin/roofs-pdf`, and debugging: `--keep-open`,
  `print/.work/<doc>/report.json`, the fixture (`node print/.work/fixture/make.mjs`, then
  `node print/build.mjs fixture --root=print/.work/fixture --out=print/.work/fixture/out
  --work=print/.work/fixture/work --proof`).
- `print/out/OVERFLOW-html.md` is written by `node print/build.mjs --all` (code in place,
  `overflowList`), never yet run with `--all`.
- Not yet looked at: the proof pages of the real summary/dictionary by eye; the running heads
  with D's styling on the real documents; whether the nodes collection's size needs a longer
  timeout or `-m 6` memory.
- Resume: `bin/roofs-pdf --all --proof --tolerant --skip-md --skip-html`, read the reports, fix,
  then without `--tolerant`.
