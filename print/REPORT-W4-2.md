# Typesetting, wave 4, phase 2: robust

Delegate pipe-2 (Opus), 2026-12-09. Task: `waves/wave-04-tasks/pipe-2.md`. Nothing committed.

## Faults 1–5 (the rebit summary's)

1. **SVG `<title>`s**: the renderer strips them (`inlineSvg`); the first becomes the picture's
   `aria-label` (`role="img"`). The checker (`print/check/single.mjs`, rule 2) counts only the
   `<title>` in `<head>`.
2. **`toc:`** decides: `false` never sets a contents list, `true` always, unset keeps the old rule
   (three numbered sections). The bug: YAML `false` reached Lua as a boolean and was lost.
3. **Figure width** (`print/FORMAT.md`, "Figures"; DESIGN §7): `{width=60%}` or a length
   (`3in`, …) sets the picture's width in both media, the caption keeping at least 24 em;
   `{width=wide}` takes the outer margin in print, as a wide display does, its caption keeping the
   measure; on a phone a narrowed figure takes the full width. Any other value is a warning.
4. **Keep-with-next**: a display never opens a page alone after its lead-in. The lead-in's last
   line goes over with it (a two-line paragraph goes whole); a note per case; the audit warns if
   it still happens. With it: a figure that would open a page after a hole floats (the text after
   it moves ahead, never past a heading of level 1, another figure, a statement, a proof).
5. **Stale intermediates**: the converter deletes every output it did not write this run, and the
   old output of a file that fails; the renderer writes `<doc>.report.json` beside each page and
   removes both before rendering; `bin/roofs-pdf <doc>` renders only that document; `--skip-md`
   refuses if a source is newer than `print/build/md/`; `print/build.mjs` refuses a missing or
   stale report.

`bin/roofs-pdf rebit-summary --single`: 4 pages, 0 warnings; the single file passes rules 1–9.
**Advisor's addition**: `print/single.mjs` turns every link that does not resolve inside the page
(`nodes.html#rf-duality`) into a `<span>` keeping its text (8 in the rebit summary); rule 9 of
the checker fails on any relative href that does not resolve inside the file. Path unchanged:
`print/out/artifacts/rebit-summary.html`.

## 6 The stress test, `bin/roofs-pdf --all --proof`

`nodes/an-curvature.tex`: its "Unfinished" paragraph stood between the 3rd and 4th arguments of
`\nodehead`. Moved below the head, text unchanged (11 lines move, not one; backup in
`scratch/print/an-curvature.tex.bak`).

dictionary 17 pages, summary 5, plan 13, overview 14, rebit-summary 4: **0 warnings each**, no
fallback face (the font list is checked), no unresolved reference, no display set smaller
without a report line. The fixtures: native 3 pages, layout 17, 0 warnings. **nodes fails, on
faults of the sources only**, each named by its source line:

- **16 displays too wide even at 85 %** (`print/.work/nodes/report.json`): bo-toeplitz.tex:41
  (82 %), :168 (63 %); bo-rate.tex:24 (55 %); bo-hbar.tex:107 (77 %), :233 (81 %);
  bo-freebose.tex:119 (83 %); bo-limits.tex:45 (76 %), :150 (77 %), :211 (73 %);
  sh-series.tex:119 (65 %), :231 (65 %); sh-rates.tex:281 (53 %), :368 (63 %);
  al-entropic.tex:124 (77 %); al-flow.tex:243 (81 %); bo-lastparticle-sharp.tex:50 (77–83 %,
  with the page it lands on). The cure is a line break in each. The pages as they came out are
  kept in `print/.work/nodes/nodes.failed.pdf`.
- **Status rows of `dag.md` that differ from the node file** (warnings): "open" in `dag.md`,
  "draft" in the file for rf-width, rf-fisher, al-grid, bo-toeplitz, bo-rate, bo-hbar, bo-limits,
  sh-series, sh-rates, bo-locc, an-fieldfit, an-equation, an-curvature, al-entropic, al-flow,
  an-ldp; and rb-shape, rb-closed, rb-symplectic, rb-beyond, which other delegates were writing
  while I worked.
- **bo-lastparticle-sharp.tex** cites H1 and H2 and never states them (it is a fragment for
  bo-lastparticle, without `\nodehead`): two warnings, and the fidelity check fails on it.
- The `rb-*` nodes were being written by other delegates during this work; their statuses and
  figures moved under me.

**Faults of the pipeline found by the stress test and fixed**:

- The converter read `@label.` or `(@label)` at a line start as a pandoc example list, which
  renumbers every `@label` in the file: ten nodes printed wrong equation numbers (an-fieldfit,
  bo-rate, bo-lift, bo-lastparticle, bo-freebose, bo-formation, sh-rates, …). Now bracketed, and
  the renderer warns if one is left.
- References in the front matter (`depends:`) were left as placeholders ("(-eq:bof-limit)" in
  bo-locc). Resolved now, and a surviving placeholder is an error.
- **Native nodes lost their front matter**: the converter rebuilt it from `dag.md`, so every
  `rb-*` node printed its id as its title and lost `status_note`, its own `depends` and `macros`.
  A file already in the house format is now taken as written.
- Inline formulas ran up to 173 pt into the margin: Temml turns its line breaking off when it
  writes the TeX annotation, and Chromium never breaks inside one `<math>`. The renderer now cuts
  an inline formula at Temml's break points into several `<math>` (the first carries the TeX).
- Program output (`pre`) "ran off the page" by 1137 pt: a trailing newline made a line in the
  overflow column. Trimmed on each page.
- `print/build.mjs` read renderer reports from paths that never existed, so unresolved
  references and Temml errors never reached the PDF build; it dropped paginate's notes; it named
  the converted file, not the `.tex`, for a too-wide display. All fixed.
- The fidelity check: maths inside text macros (overview's `\exresid`), cross-node labels,
  companion notes never checked, native totals counted as nodes: false failures, fixed.
- A figure followed by a hypothesis could not float (rb-closed, a 24 % hole): hypotheses no
  longer stop a float.
- With `--all`, a failed fidelity check stopped the run before any PDF; now the PDFs are still
  built and the run fails at the end, so one run lists every fault.

## 7 Determinism

`bin/roofs-check` builds every document a second time from the same HTML into a temporary
directory and compares each page image at the proofs' 110 dpi (`cmp`, then ImageMagick's pixel
count if the bytes differ). Run 2 (the node collection then failing but printed, 525 pages):
**6 documents, 599 page images, identical**. Paged.js in Chromium is deterministic here; nothing
needed fixing. A document that fails on its sources has no pages; for it the two builds must
make the same decisions (each error, warning and note names its page).

**Memory.** Run 3 was killed by the OOM killer of `bin/light -m 6` while printing the failing
node collection, which other delegates had grown to 557 pages during the afternoon; the crash
took the later documents with it. Fixed what I could: each document has a browser of its own (a
crash takes down only its document), and printing a failing document is opt-in
(`--keep-failed`). **Unresolved**: a 557-page collection is near 6 GB when it prints at all; once
its sources are fixed and it succeeds, it may not fit. A split of the collection (by node group)
or `bin/heavy` is the advisor's call.

## 8 `bin/roofs-check`

Steps: converter tests (9), renderer tests (18), fidelity tests (21, native Markdown included),
the stress test, the fixtures (`--strict --proof`, and the layout fixture must show each rule
firing: a lead-in line kept, a lead-in paragraph kept, a figure floated, a wide figure in the
left and in the right margin), determinism, and the single-file checker on every file in
`print/out/artifacts/`. Each step runs whatever the one before did; non-zero exit on any
failure, named at the end; `--quick` for the tests and the single-file checker.

**The last run** (`scratch/print/check-5.log`), exit 1: converter, renderer and fidelity tests
pass; the fixtures pass (5 rules fire, 0 warnings); determinism passes (7 documents, 73 page
images identical); the single-file contract holds for all four files in `print/out/artifacts/`
(native-fixture, rebit-bosons, rebit-roof, rebit-summary). **The stress test fails, on sources
only**: `nodes/rb-real.md` cites `runs/rebit/rb-real/reflected-pair.svg`, which its delegate has
not written yet, so the collection does not render at all in that run; in the run before it
(check-4) the collection rendered and failed on the 16 displays above, the statuses, and a new
node `rb-table` whose five-column table of prose runs 17–27 pt into the margin on a 4.3 in
measure (a fault of that source: fewer columns, or the working page). The other five documents:
0 warnings. Earlier runs found and led to the fixes of items 6–7: `node --test` wants files, not
a directory; `--skip-md` tripped over other delegates' new nodes in the fixtures step; a failed
render or fidelity check no longer hides the other documents' faults.

`print/out/artifacts/rebit-summary.html` rebuilt last against the current `rebit/summary.md`:
4 pages, 0 warnings, rules 1–9 hold, 20 links to other documents kept as text.

## 9 `print/README.md`

Ten lines.

## 10 The switch (`print/SWITCH.md`, `print/switch.py`)

`print/SWITCH.md` is complete: one script, `print/switch.py` (a dry run by default, `--go` to do
it), converts, writes each converted file where its `.tex` was, `git rm`s the `.tex`, the LaTeX
frame (`nodes/main.tex`, `nodes/macros.tex`) and the LaTeX PDFs, changes the text of `CLAUDE.md`,
`nodes/WORKER.md` and `reviews/REVIEWER.md` (each passage must be found, or nothing changes), then
converts again from the Markdown and compares.

**Run on a copy**, `scratch/print-switch/repo` (rsync of the working tree with its own `.git`;
its working state committed there first so the clean-tree check passes; never run on the
repository). What it did: 37 Markdown sources written, 44 files removed, 3 briefs changed; the
Markdown converted again is the same as the `.tex` conversion, file for file (58 files, `source:`
lines aside). Then `bin/roofs-pdf --all --proof` in the copy: dictionary, summary, plan,
overview, rebit-summary give **53 pages identical image for image** to the build from `.tex`;
the node collection fails on the same 16 displays at the same sizes, now named by `.md` line
(`nodes/bo-rate.md:36`); fidelity fails on the same bo-lastparticle-sharp.

The first attempt failed, usefully: `bo-lastparticle-sharp.tex` has no `\nodehead`, so its
Markdown had no `id:` and was rebuilt differently after the switch. The converter now always
writes a node's `id:`. To make the switch possible the converter and the fidelity check also
take the Markdown sources after it (`dictionary.md` beside a missing `dictionary.tex`, a note
named by `companion:` in its front matter), with tests.

Left for after the switch (in `print/SWITCH.md` §8): `overview/example.py` writes
`example-numbers.tex`, which nothing will read; its numbers become the `macros:` of
`overview/overview.md`, and the script should write that instead.

## Files written

- `nodes/an-curvature.tex` (the move above)
- `print/convert/tex2md.py`, `print/render/render.mjs`, `print/render/house.lua`,
  `print/paginate.js`, `print/build.mjs`, `print/single.mjs`, `print/check/single.mjs`,
  `print/check/fidelity.py`, `print/styles/doc.css`, `print/styles/screen.css`
- tests: `print/test/test_tex2md.py`, `print/render/test/pipe2.test.mjs` (new),
  `print/check/test_fidelity.py`; the layout fixture `print/test/fixtures/layout/`
  (`make_layout.py`, `layout.md`, `figures/wide.svg`; new)
- `bin/roofs-pdf`, `bin/roofs-check` (new); `print/build.mjs` also gained `--keep-failed`
- `print/README.md` (new), `print/SWITCH.md`, `print/switch.py` (new), `print/FORMAT.md`,
  `print/REPORT-W4-2.md` (this)
- `design/DESIGN.md` §§7 and 9 (§6 already stated the 85 % rule), `design/specimens/OVERFLOW.md`
- built: `print/out/*.pdf`, `print/out/*-contact.png`, `*-p001.png`, `print/out/OVERFLOW-html.md`,
  `print/out/artifacts/rebit-summary.html`; scratch in `scratch/print/`, `scratch/print-switch/`
