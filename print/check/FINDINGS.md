# Fidelity check — findings (delegate E)

State at 11:50Z, 2026-12-08. The lead stopped the work early because the quota was running out.

## The tool

`print/check/fidelity.py` uses only the standard library. It imports nothing from `print/convert`,
`print/tex2md` or `print/render`. Tests: `print/check/test_fidelity.py`, 19 tests, all pass
(`bin/light -- .venv/bin/python -m pytest -q print/check/test_fidelity.py`).

- `--all` / `--doc <name>`, `--json <path>`, `-v` prints every problem.
- `--stage md` checks the source against the converter's Markdown (`print/build/md/`) instead of
  the HTML. Running both stages tells a converter fault from a renderer fault.
- Normalisation, the same on both sides:
  - expand the macros (`nodes/macros.tex` on the source side, `print/macros.js` on the HTML
    side, plus the document's local `\newcommand`s);
  - drop `\label`, `\tag`, `\nonumber` and `\notag`;
  - drop whitespace in maths; in `\text{…}` keep each run of spaces as one space;
  - unwrap a whole-display `equation`, and treat starred and unstarred forms as the same
    (numbering is checked separately).
- `\input` and `\IfFileExists` are followed, as LaTeX would.
- Each line is marked `[source newer than the build]` when its source changed after the build.
  Wave 3 is editing the sources live, so a mismatch on such a line is staleness, not a fault.
- Check 2 looks for `merror`, `.math-error` and `temml-error`, and also for Temml's red
  `mtext style="color:#b22222"`. That last one is what Temml emits for an unknown macro when
  `throwOnError` is false, and it is not an `merror`.

## Results on the real build (HTML of 11:40Z, Markdown of 11:43Z)

HTML stage: **30 of 39 documents pass exactly** (same count, same TeX, same numbers, same
references). These include the dictionary (587 formulas), the summary (94), the plan (521) and
26 nodes. The failures:

| doc | what | whose |
|---|---|---|
| overview, an-curvature, bo-locc, sh-series | formula differences | stale: the source was edited after the build |
| bo-formation | 4 "label not an id" | **my false positive**: for cross-node `\eqref` I searched only the node's own section; needs all ids (fix below) |
| sh-rates | `\eqref{eq:shr-wrong}` at lines 319, 331, 460 has no resolved link in the HTML | **renderer** (likely): the Markdown has `@eq-shr-wrong` and `{#eq-shr-wrong}`, yet no matching link was found; not yet diagnosed |
| bo-limits (83), bo-lastparticle-sharp (12) | reference problems | not yet inspected (probably cross-node refs, as in bo-formation) |
| nodes (report.json) | renderer counts 13611 `<math>`, my node sections 13345 | explained: the section `sh-reference-note` (266 maths) is built from `nodes/sh-reference.md`, because both `sh-reference.md` and `.tex` exist. My check maps nodes by file stem, so it skipped that section. The renderer is not at fault |

Converter stage, fixed during the session by A: `\eqref` labels were cut short
(`[@eq-bof-blo]ck` for `\eqref{eq:bof-block}`, `[@sec-veri]fy`). A fixed this at 11:37Z. Since
then every non-stale document agrees with the source at the Markdown stage. Cross-node
references are written `@node:eq-label`, and the checker accepts that form.

Temml errors (check 2): none were reported in the 11:40Z build. The run that would have listed
them per file was cut off.

## Unfinished

Works: extraction from `.tex` and `.md`; normalisation; checks 1, 2 and 3; the md stage; the
JSON output; the tests.

Half-built, and where to resume in `fidelity.py`:

1. `compare_refs`, the final "every referenced label is an id" loop: test `all_ids` (the whole
   document), not `html.ids`. This removes the bo-formation false positives.
2. `check()`: map HTML node sections to their sources through the `source:` field of
   `print/build/md/nodes/<id>.md`. That covers `sh-reference-note` → `nodes/sh-reference.md`.
   Also list every section that has no source.
3. `cross_check_report`: compare the `nodes` total only in `--all` mode, since `--doc` gives a
   false difference.
4. Cross-node `\eqref` number check: look the label up in the other node's source labels. Today
   it is unchecked when the label is not local.
5. Diagnose `eq:shr-wrong` in sh-rates. Inspect bo-limits and bo-lastparticle-sharp with `-v`.
6. Speed: `html.parser` takes about 20 s on the 5 MB `nodes.html`, and each `--doc` run parses
   it again. Parse it once per run (as `--all` already does), or cache.
7. Re-run `--all` on a fresh build after 15:15Z and update this file.
