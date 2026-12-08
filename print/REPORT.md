# Typesetting (waves/typeset-01.md): report — PAUSED, NOT FINISHED

Stopped at 11:50Z on the advisor's wind-up order (Claude quota), after about 35 minutes of work by
six Opus delegates (A converter, B renderer, C PDF, D design, E fidelity, F site). Everything on
disk in `print/`, `design/` and `bin/roofs-pdf` is committed. Each part has its own report with
an "Unfinished" section that says exactly where to resume:
`print/convert/REPORT-A.md`, `print/render/REPORT-B.md`, `print/REPORT-C.md`,
`print/styles/REPORT-D.md`, `print/check/FINDINGS.md`, and `print/render/REPORT-F.md` if F wrote it.
The interfaces between the parts are in `print/PLAN.md`; the format is in `print/FORMAT.md`.

## What works

- **Converter** `print/tex2md --all`: strict, token by token; an unknown macro or environment
  stops it with file:line. Every current source converts with 0 errors into `print/build/md/`:
  dictionary, summary, plan, overview, 35 nodes, the companion note `sh-reference-note`
  (renamed for the id collision with `sh-reference.tex`), `nodes/_order.json` and the two
  `explore/` reports. Shared maths macros: `print/macros.js`.
- **Renderer** `node print/render/render.mjs --all`: pandoc + `house.lua`, maths by Temml
  (MathML, annotated with the TeX). Wrote `print/build/print/{dictionary,nodes,summary,plan,overview}.html`
  (11:40Z build; the node collection has 13,611 formulas and 89 numbered displays). 13/13 tests.
- **Fidelity check** `print/check/fidelity.py` (independent of the converter; 19 tests): at the
  11:40Z build, 30 of 39 documents match the source formula for formula, including the
  dictionary (587), summary (94) and plan (521). It caught one converter bug (truncated `\eqref`
  labels), fixed by A. No converter or renderer fault in the formulas is known now; the remaining
  failures are stale sources and the checker's own known false positives (FINDINGS.md).
- **PDF** `print/build.mjs` + `print/paginate.js` (Paged.js 0.4.3 in Chromium 1248, pdf-lib
  outline and metadata, running heads and folios, the wide-display rule of
  `design/specimens/OVERFLOW.md`, proof PNGs and contact sheets). Built from HTML:
  **`print/out/summary.pdf`, 5 pages, no warnings.** The checks work: the dictionary (15 pages)
  fails correctly on a fallback font (Temml's `‾` U+203E for `\overline` is not in Schola Math).
- **Design**: `active = "series"`; the band is gone from print and web (`design/web/roofs.css`
  too); new head on plain paper (black identifier box on a fine rule, date line, title flush
  left in League Spartan Bold, 2.4 pt rule). Stylesheets generated from the tokens
  (`print/styles/gen.py` → `tokens.css`, `page-journal.css`, `page-working.css`; `doc.css`,
  `print.css`, `screen.css`). `design/DESIGN.md`, `README.md`, `COMPARISON.md` rewritten; the
  LaTeX class marked retired. Specimens: `print/out/specimen-head.png`,
  `specimen-head-web-light.png`, `-dark.png` (from D's fixture, one CSS edit behind).

## Half-built

- `nodes` and `plan` PDFs: not built. B's HTML had 308 unresolved references in `nodes` and 1 in
  `plan` at 11:40Z; B's later fixes (cross-node labels, `[-@x]`) were not yet rerun through `--all`.
- Static site (F): `print/render/site.mjs`, templates and a stub stylesheet exist; it was being
  run when stopped. Not checked.
- `bin/roofs-pdf` is written and never run end to end. `print/README.md` is not written.
- `print/SWITCH.md` is a skeleton only: **not ready to run.**
- Converter tests (`print/test/test_tex2md.py`) not written. Reports' figures not looked at.

## Decisions waiting for the lead

1. Wide displays: C implemented "extend into the outer margin, then scale with a report line";
   D's DESIGN.md §6 and `print.css` §D say "never scale". Take C's rule (it is the brief's);
   edit DESIGN.md §6 and drop `.pg-wide` from `print.css`.
2. U+203E: map it to U+00AF in B's Temml output (preferred: keeps Schola Math), or add a
   fallback maths face to D's stack.
3. CR numbers: FORMAT.md says plan CR 3 / overview CR 4; B used 5 / 6 (CR 3 is the nodes). Use B's.
4. `_order.json` statuses are wrong where `dag.md` cells contain `\|`; B reads `dag.md` itself.
   Fix A's table parser.

## Resume here (in this order)

```sh
cd ~/Projects/convex-roofs
print/tex2md --all
node --test print/render/test/*.test.mjs && bin/light -- node print/render/render.mjs --all
.venv/bin/python print/check/fidelity.py --all          # after the four fixes in FINDINGS.md
bin/roofs-pdf --all --proof --tolerant --skip-md --skip-html
# fix what fails (U+203E, unresolved refs), then again without --tolerant
bin/light -- node print/styles/specimen.mjs --doc print/build/print/dictionary.html
node print/render/site.mjs
```

Then: per-document page checkers on the proof PNGs; the list of places where the HTML page is
worse than the LaTeX page (not yet assessed); `print/SWITCH.md` in full, tested on a copy.

## Quota

Six Opus delegates for about 35 minutes each, plus the lead. No other provider was used.
