# Report of delegate A (format and converter), stopped early on the lead's order

## What works (state at the stop, about 11:55Z)

- `print/tex2md --all` converts every current source with **0 errors**: 42 files in
  `print/build/md/`: dictionary, summary, plan, overview, 35 node files (`.tex` converted, `.md`
  normalised with front matter), `nodes/sh-reference-note.md` (companion, see collisions),
  `nodes/_order.json` (dag.md row order, first word of the status cell, `in_dag`, `companion`),
  `reports/measures-on-cpn.md`, `reports/measures-on-cpn-2.md`.
- `print/tex2md <file.tex> [-o out.md]` for one file. It is a tokenizer plus a recursive parser
  (`print/convert/tex2md.py`); an unknown macro or environment is `file:line: unknown macro \foo`,
  exit 1. Lamport steps are nested from `\step{L}{n}` / `\qedstep{L}` and the source numbering is
  checked against the nesting (skipped number, level jump, step after Q.E.D. → file:line).
- `print/FORMAT.md` (the format, with "Deviations from and additions to PLAN.md" at the top),
  `print/macros.js` (shared table from `nodes/macros.tex`), `print/macros_dump.mjs` (JSON for Python).
- Checks: `print/test/pandoc_raw.sh` (no RawInline/RawBlock in any output: passed) and
  `print/test/pandoc_lint.py` (pandoc JSON: no stray `:::`, `$`, backslash, loose `{#…}`, or
  non-reference citation: **0 problems** on the run before the reports were added).

## Constructs handled

`\nodehead`, `\hyp`, `\usehyp`, statement/remark/definition/proof with `[title]`, `\step`, `\pf`,
`\qedstep`, `equation`(`*`), `align`/`gather`/`multline`(`*`), `\[ \]`, `$ $`, `$$ $$`, `\( \)`,
`\label` (equations, sections, figures), `\eqref`, `\ref`, `\S\ref`, cross-node equation
references (`@node:eq-…`), `\section`/`\subsection`(`*`), `\paragraph` (Check… → `::: check`),
itemize/enumerate (enumitem `label=`, explicit `\item[(a)]`), description, tabular/tabularx with
booktabs rules (pipe tables), center, quote, minipage, abstract, figure + `\caption`, tikzpicture
(compiled to SVG with the document's preamble, `reports/fig/`), thebibliography/`\bibitem`/`\cite`
(numbered links), `\emph \textit \textbf \textsc \textsf \textup \textrm \texttt` (node ids →
`[id]{.node}`), `\verb \path \url \href \footnote`, `{\bf …}`-style switches, accents, quotes and
dashes, `~ \, \\ \quad`, local `\newcommand/\providecommand/\renewcommand` (expanded in text; those
used in maths go to front matter `macros:`), `\input` of `.tex` (converted in place) and of `.txt`
(fenced code `{.output}`), `\InputIfFileExists`, `\IfFileExists`, `\catcode`, `\fbox`/`\parbox`
(`::: box`), preamble commands (title with subtitle after `\\`, author, date, packages, colours).

## Id collisions

`nodes/sh-reference.tex` and `nodes/sh-reference.md`: the `.md` became `sh-reference-note`
(`companion: sh-reference`), placed after its node in `_order.json`.

## Unfinished

- **Tests not written**: `print/test/test_tex2md.py` (nesting, qed, numbered display with label,
  unknown macro → error with line, local macros → front matter) does not exist yet. Resume there.
- The last `--all` (with the reports) passed, but `pandoc_lint.py` was **not rerun** after the
  report support (figures, citations `\[[n](#ref-k)\]`, tabularx) was added; rerun it first.
- The two reports were never read through by eye; TikZ SVGs were compiled but not looked at.
- `docnumber` values (CR 1–4) are my guess; `\today` is hard-coded to 8 December 2026.
- Figure references are resolved by the converter itself (B need not know figures); equation and
  section references are left to B as PLAN says.
