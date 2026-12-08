# REPORT-B — the renderer (house Markdown → HTML)

Delegate B, 2026-12-08. Files: `print/render/house.lua` (pandoc filter), `render.mjs` (pandoc +
filter, Temml, assembly, CLI), `macros-stub.js` (used only if `print/macros.js` is missing; A's
exists and is used), `fixtures/`, `test/render.test.mjs`.

## What works

- `node print/render/render.mjs --all [--tolerant]` on A's real `print/build/md/`. Last full run
  (11:40Z, before the latest additions) exited 0: dictionary 587 formulas; nodes 13 611 formulas
  and 89 numbered displays; summary 94; plan 521; overview 503 and 1 numbered display. It writes
  `print/build/print/<doc>.html` + `report.json` and copies the stylesheets (`print/styles/*.css`)
  and fonts into `print/build/`.
- Contract of PLAN.md: title block, contents nav, `section.node` with status from dag.md, hyps,
  statements ("1\. Title" → "Statement 1 (Title)"), remarks, check, proof/step/pf with tags
  ⟨level⟩n from the nesting and ⟨L⟩<span class="sc">qed</span>, numbered displays per node (single line:
  `span.eqno`; align/gather/equation/multline: `\tag{n}` per numbered line, annotation keeps the TeX as written),
  refs `@eq` `@sec` `[-@x]` `@node:label`, bare labels of another node (global in LaTeX)
  resolved across the collection, `[H1]{.usehyp}`, `.node`, `.dict`, `enum label=`, footnotes as
  `span.footnote`. Ids are prefixed with the node id. Temml errors are build errors (doc and formula);
  `--tolerant` gives `span.math-error`.
- API for F: `renderDoc`, `renderCollection`, `printDocument`, `buildAll`, `resolveAcrossNodes`.
- Tests: `node --test print/render/test/*.test.mjs` (13 passed at 11:45Z; a directory argument does not work in Node 24).

## Findings for A (its files, not changed)

- `_order.json` status column was wrong for fd-fock, rf-continuity, bo-freebose and bo-schur ("f", "z", …):
  dag.md cells contain escaped pipes `\|`. The renderer reads dag.md itself (splitting at unescaped `|`) and uses that, with a warning.
- `bo-limits` `depends:` contains the control characters U+0003/U+0004 around `@eq:bof-limit` (a converter placeholder that leaked).
- `nv-novelty.md` contains a placeholder `@@SUMMARY@@`.
- FORMAT.md gives plan CR 3 and overview CR 4; my brief says plan CR 5 and overview CR 6 (build_print.py). The renderer uses 5 and 6, and warns.

## Unfinished

Stopped at 11:46Z on the lead's order (Claude quota).
- The latest additions (enum labels, bare numbers `[-@x]`, check with its own heading, `toc: true`, `status_note`,
  `companion`) passed a fixture run but were not run through the test suite or `--all` on the real Markdown. Resume with:
  `node --test print/render/test/*.test.mjs` then `bin/light -- node print/render/render.mjs --all`.
- No tests yet for `enum` and `[-@x]` (fixture lines exist in `fixtures/summary.md`).
- The reports (`print/build/md/reports/`) are not rendered; `doc: report` has no CR number.
- Not done: a check of the output pages by eye, and timing. `--all` takes minutes at the present machine load.
