# Typesetting, wave 4, phase 1: native Markdown with figures → PDF and single file

Delegate pipe-1 (Opus), 2026-12-09. Task: `waves/wave-04-tasks/pipe-1.md`. Nothing committed (the
orchestrator commits). Every claim below was checked by running the command given with it.

## What works now

A document written natively in the house Markdown, with SVG figures, goes Markdown → HTML → PDF
with no warning and to one self-contained HTML file that passes its contract checker:

```sh
cd ~/Projects/convex-roofs
.venv/bin/python print/test/fixtures/native/make_figures.py            # the fixture's two SVGs
bin/roofs-pdf native-fixture --single --proof --skip-md                # see "What fails" for --skip-md
#   → print/out/native-fixture.pdf (3 pages, 0 warnings, house faces only)
#   → print/out/artifacts/native-fixture.html (661 kB; rules 1–8 of print/check/single.mjs hold)
#   fidelity: native-fixture: 41 formulas, 4 numbered, 11 refs — OK
bin/roofs-pdf rebit-summary --single                                    # the same, once rebit/summary.md exists
```

1. **The four rulings.**
   - (1) Wide displays: `design/DESIGN.md` §6 says the rule; `print/paginate.js` extends into the
     outer margin, then sets smaller down to 85 % (`MIN_SCALE`); `print/build.mjs` writes a
     *report line* for a scaled display (`report.json` → `scaled`, and a log line; not a warning)
     and **fails the build naming the source line** below 85 %. `print/styles/print.css` §D now
     describes this and its inert `.pg-wide` rules are gone. Tested on a scratch document: a
     display needing 46 % fails with `wide.md:7: display eq-huge … would have to be set at 46 %
     (the least allowed is 85 %); break it in the source`; one needing 87 % builds with the line
     `wide.md:8: p. 1: display eq-mid extended 111.9 pt into the outer margin; set at 87 %`.
   - (2) U+203E → U+00AF in Temml's MathML (`render.mjs`, `makeTex`; the TeX annotation is left
     alone). The dictionary now builds: **17 pages, 0 warnings, no fallback face** (it failed on
     Tinos for U+203E before).
   - (3) Document numbers: dictionary CR 1, summary CR 2, nodes CR 3, plan CR 5, overview CR 6,
     rebit paper CR 7, rebit summary CR 8 (fixture CR 0). `print/FORMAT.md` corrected; the
     converter's own table (`tex2md.py`, plan/overview) corrected too, so the renderer's
     "docnumber differs" warnings go at the next `print/tex2md --all`.
   - (4) `\|` in tables. The dag reader (`read_dag`) already split only at unescaped `|`, and
     `_order.json` statuses are right now (fd-fock, rf-continuity, bo-freebose, bo-schur:
     accepted). What was still wrong: a bare `|` in the *text* of a converted tabular cell ended
     the pipe-table cell. `escape_cell_pipes` writes it `\|` (maths and code spans untouched).
     Tests: `print/test/test_tex2md.py` (3 tests: dag cells with `\|`, the escaper, a tabular
     with `|` in maths, code and text stays one 2-column table through pandoc).
2. **Native documents.** `DOCS` in `print/render/render.mjs` has `rebit-paper` (CR 7, journal,
   `rebit/paper.md`), `rebit-summary` (CR 8, working, `rebit/summary.md`), `native-fixture`;
   `render.mjs --doc <name>` and `--all` (natives only if their source exists; never the
   fixture) render them straight from the source. `bin/roofs-pdf` accepts the three names;
   `print/build.mjs --all` builds the rebit ones when their HTML exists. Native nodes
   `nodes/rb-*.md` go through the converter's existing `.md` path into the collection (not yet
   exercised: none exists). The article and each node section carry `data-source`.
   **Fidelity**: `print/check/fidelity.py` checks the native documents source against HTML
   (formulas, numbers, references, now including `@fig-…` and step references); `--doc`
   no longer reports the whole-build total as a failure (E's open item 3).
3. **Figures.** `![caption](figures/x.svg){#fig-x}` → `<figure class="figure" id="fig-x">`, the
   SVG inlined (ids prefixed, `<style>` scoped, palette colours → `var(--…)` so figures follow
   dark mode, figure text mapped to the house font stacks), caption "**Fig. 1** …" under it;
   `@fig-x` → "Fig. 1", `[-@fig-x]` → "1". Missing file, non-SVG, no viewBox, a colour that is
   not the palette's, text in another face: build error (`FigureError`; `--tolerant` makes them
   warnings). Unresolved `@fig-…`: the existing unresolved-reference failure. Hooks `web=`,
   `film=`, `url=`, `width=` are carried as `data-*` and documented in FORMAT.md "Figures";
   nothing is built from them.
4. **Single file.** `print/single.mjs <doc>` (or `bin/roofs-pdf <doc> --single`) →
   `print/out/artifacts/<doc>.html`: screen.css with imports inlined, house WOFF2 inline (text faces
   subset to the page by `print/subset_fonts.py`; the maths face whole), inline theme toggle,
   `<title>` from front matter `pagetitle` (fails unless 2–4 words). Checker
   `print/check/single.mjs` verifies the eight rules of the contract mechanically, in text and in
   Chromium at 360/390 px light, 360 px dark and 1280 px; a deliberately broken copy (1-word
   title, external image, `url(x.png)`, `p { color: #fff }`, a colour property outside `:root`)
   fails on each.
5. **Fixture** `print/test/fixtures/native/`: `fixture.md` (sections, a hypothesis, a statement,
   a two-level structured proof with Q.E.D. steps and step references, numbered displays, a wide
   display, an `align` with numbered lines, a table with pipes, two figures with references, a
   check paragraph, a front-matter macro), `make_figures.py` → `figures/{cost,chord}.svg`.
   Pages looked at (PDF p. 1–2, web at 375 px light and 1100 px dark); fixed what was wrong:
   - `align` columns were not aligned and its numbers sat beside the formula: Temml's layout CSS
     was never loaded. Now `print/styles/temml.css` (Temml 0.14.0's rules, its script face and
     maths font stack removed) is imported by print.css and screen.css, and
     `print/render/eqtags.js` spreads the tag column to the measure (Chromium ignores Temml's
     `width:100%` on `mtable`); paginate.js and the single file call it.
   - the hole audit ignored figures (a false "59 % empty" warning): figures now count.
   - on screen a wide display was clipped inside its box: it now scrolls sideways as a whole,
     its number with it (the page never does).
   - the figure label overlapped the curve: moved.
6. **Old documents still build** (resume sequence, far enough): `render.mjs --all` on the
   existing Markdown: nodes 14 586 formulas and **0 unresolved** (308 at the last report),
   dictionary 641, summary 94, plan 521, overview 503; PDFs `bin/roofs-pdf dictionary summary
   --skip-md --skip-html --proof`: dictionary 17 pages, summary 5 pages, both 0 warnings;
   `fidelity.py --doc dictionary --doc summary`: OK. Tests: renderer 13/13 (one regex widened
   for the new `data-source` attribute), converter 3/3, fidelity 19/19.

## What fails

- **`print/tex2md --all` stops on `nodes/an-curvature.tex:1: missing argument (found par)`**: that
  node calls `\nodehead` with three arguments, not four (no "depends"); LaTeX would take the
  following `\paragraph` as the fourth. A source fault, outside my paths; until it is fixed,
  `bin/roofs-pdf` needs `--skip-md` (the other 43 files convert, and the Markdown already in
  `print/build/md/` is used).
- `pdftoppm` prints "Bad bounding box in Type 3 glyph" twice on the dictionary: not a build
  warning, not investigated.
- nodes, plan, overview PDFs not built in this phase (phase 2).

## For phase 2

1. Fix `nodes/an-curvature.tex` (its author) and rerun `print/tex2md --all` without `--skip-md`.
2. The rebit summary through the chain as soon as `rebit/summary.md` exists:
   `bin/roofs-pdf rebit-summary --single --proof`; give it a `pagetitle:` of 2–4 words.
3. The hooks: interactive figure on the web (`web=`) and film with still and address (`film=`,
   `url=`; print the address under the caption); `width="wide"` figures into the margin.
4. The full stress test: `bin/roofs-pdf --all --proof`, then `--strict`; the "built twice, same
   pages" check; `bin/roofs-check`; `print/README.md`; the page checkers on the proof PNGs.
5. Wide displays on screen: today they scroll inside their box; consider breaking or scaling on
   narrow screens. The scratch test of the 85 % rule should become a permanent test document.
6. Figures at web size: labels drawn at 7.5 pt print size get small on a phone; consider a
   minimum label size in the single-file page or a second drawing for narrow screens.
7. `design/specimens/OVERFLOW.md` still says the older rule (I may write only DESIGN.md §6, §7):
   align it with DESIGN.md §6.
8. Native `nodes/rb-*.md` in the collection: exercise once the first exists (status from dag.md,
   fidelity by `node_sources()`).

## Files written

`bin/roofs-pdf`; `design/DESIGN.md` (§6 wide displays and multi-line numbers, §7 captions and
figures in documents); `print/FORMAT.md`; `print/build.mjs`; `print/paginate.js`;
`print/single.mjs` (new); `print/subset_fonts.py` (new); `print/render/render.mjs`,
`house.lua`, `eqtags.js` (new), `test/render.test.mjs`; `print/convert/tex2md.py`;
`print/check/fidelity.py`, `single.mjs` (new); `print/styles/doc.css`, `print.css`,
`screen.css`, `temml.css` (new); `print/test/test_tex2md.py` (new),
`print/test/fixtures/native/` (new); outputs in `print/out/` (native-fixture, dictionary,
summary PDFs and proofs; `artifacts/native-fixture.html`).
