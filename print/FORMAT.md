# The house Markdown format

Pandoc Markdown (pandoc 3, default extensions) with TeX maths, YAML front matter and fenced divs.
It is what `print/tex2md` writes to `print/build/md/` today, what sources will be written in
after the switch, and what the rebit documents are written in now (native sources, below).
Interfaces fixed by `print/PLAN.md`; this page settles the details.

## Deviations from and additions to PLAN.md

1. **Cross-node references** (LaTeX sees every node in one `main.tex`, so a node cites another's
   equation): `@bo-schur:eq-bo-schur-formation` = node id, colon, id inside that node. B resolves
   it against the collection.
2. **Bare numbers**: `\ref{x}` becomes `[-@eq-x]` / `[-@sec-x]` (pandoc's suppress-author form):
   the number alone, no parentheses or §, as in "Section [-@sec-formation]". `\S\ref` and `\eqref`
   give `@sec-x` (§2) and `@eq-x` ((3)). A bare `@id` directly followed by a letter is bracketed
   `[@id]`. So is one that starts a line and is followed by `.` or `)`: pandoc reads `@id.` or
   `(@id)` at a line start as an example list, which turns every `@id` in the file into a
   number; the renderer warns if it still finds one. References in the front matter
   (`depends:`) are resolved as in the text.
3. **Status**: `status:` is the first word of `\nodehead`'s status argument; any rest goes to
   `status_note:`. Every file also has `source:` (the path it came from).
4. **Several proofs in one node**: step ids of the second and later proofs are prefixed `p2-`,
   `p3-` (`#p2-s1-1`), so ids stay unique. Q.E.D. steps carry no id.
5. **Unlabelled numbered equations** get a generated id `{#eq-auto-1}`, … (LaTeX numbers them).
6. **Label keys are normalised**: `eq:fd-event` → `eq-fd-event`, `sec:clashes` → `sec-clashes`;
   inside a multi-line display the `\label{...}` keeps its place with the normalised key.
7. **Companion notes**: when `nodes/<id>.tex` and `nodes/<id>.md` both exist, the `.tex` is node
   `<id>` and the `.md` becomes `<id>-note` with `companion: <id>`; it follows its node in
   `_order.json`.
8. **Extra divs**: `::: {.enum label="A1"}` around an ordered list whose items are labelled A1,
   A2, … (enumitem `label=A\arabic*`; the pattern shows item 1), `::: enum` around a definition
   list for items with irregular explicit labels, `::: box` (a framed paragraph), `::: abstract`,
   `::: center`, and fenced code `{.output src="runs/…"}` for a program output the source inputs.
9. **A restated node in the file of the node it restates**: when the head of `nodes/<id>.tex` (or
   the `id:` of `nodes/<id>.md`) is `<id>-<n>`, the file holds node `<id>-<n>` (the advisor's
   restatement, its own row of `dag.md`), and keeps its name so that links to it stay good. It is
   built as `<id>-<n>.md` with `restates: "<id>"`, placed and given its status by the row
   `<id>-<n>`; its section is `#<id>-<n>`, and its head also carries the anchor `#<id>`, so a link
   to the restated node reaches it. The fidelity check files it under `<id>-<n>` too.
10. **Unicode super- and subscripts in inline code**: the code face (Courier Prime) has only
   ¹ ² ³ ⁴. In an inline code span, a run of Unicode superscripts or subscripts that holds a
   character the face lacks is set as `<sup>` or `<sub>` of the characters' NFKC forms, in the
   code face: `‖·‖₁` → `‖·‖<sub>1</sub>`, `λ_max(W)₊` → `…<sub>+</sub>`, `2⁻⁵³` →
   `2<sup>−53</sup>`, `σⁿ` → `σ<sup>n</sup>`; `r²` stays (print/render/house.lua,
   `code_scripts`). Fenced code blocks and `.output` blocks are not touched. In print,
   paginate.js already sets every run of ⁰–⁹ ⁺ ⁻ ⁽ ⁾ ᵀ outside maths as a superscript.

## Front matter

```yaml
---
id: "rf-duality"                 # node files: from \nodehead
title: "The least cost at a fixed average"   # inline Markdown
status: "accepted"
status_note: "(with its companion …)"        # optional
depends: "Dictionary entries on …"           # inline Markdown
companion: "sh-reference"        # companion notes only
doc: "dictionary"                # non-node documents: dictionary | summary | plan | overview | report
shorttitle: "Dictionary"         # running head
docnumber: "CR 1"                # identifier box; the renderer's table wins (below)
pagetitle: "The rebit in brief"  # native documents: the <title> of the single-file page, 2 to 4 words
date: "2026-12-08 (v3, …)"       # the date line, inline Markdown
author: "…"                      # only if the source has one
toc: true                        # true: a contents list; false: none; absent: one if ≥ 3 numbered sections
source: "dictionary.tex"
macros:                          # document-local maths macros, merged over print/macros.js
  "\\src": "\\texttt{#1}"
---
```

Values are JSON-style double-quoted strings (valid YAML). Shared macros live in
`print/macros.js` (Temml syntax, `#1` for arguments); `node print/macros_dump.mjs` prints them as JSON.

**Document numbers** (the identifier box; `DOCS` in `print/render/render.mjs` is the one table,
and a front-matter `docnumber` that differs is overruled with a warning): dictionary CR 1,
summary CR 2, node collection CR 3, (CR 4 the survey report, not printed), plan CR 5, overview
CR 6, the rebit paper CR 7, the rebit summary CR 8, the algorithm summary CR 9 (`algorithm/summary.md`, document `algorithm-summary`, shape `working`), the many-copy account CR 10 (`manycopy/paper.md`, document `manycopy-paper`, shape `journal`), the short proofs CR 11 (`explore/book/BOOK.md`, document `book-notes`, shape `working`). The fixture of the native format is CR 0.

## Native documents

A native source is written in this format directly; no `.tex` is behind it and the converter does
not touch it. The rebit documents are the first: `rebit/paper.md` (document `rebit-paper`, CR 7,
page shape `journal`) and `rebit/summary.md` (`rebit-summary`, CR 8, shape `working`); the test
document is `print/test/fixtures/native/fixture.md` (`native-fixture`). They are registered in
`DOCS` of `print/render/render.mjs` (with `src:`), rendered straight from the source, and built
with `bin/roofs-pdf rebit-summary` → `print/out/rebit-summary.pdf`; `--single` adds
`print/out/artifacts/rebit-summary.html`. Their front matter is that of an ordinary document
(`title`, `subtitle`, `date`, `pagetitle`, `macros`); `doc:` and `docnumber:` are not needed.
Native nodes (`nodes/rb-*.md`) are node files as above (`id`, `title`, `status`, `depends`); the
converter copies them into the collection, and the fidelity check reads them as their own source.
A native document cites a node as `[rb-toeplitz]{.node}` and another node's display as
`@rb-toeplitz:eq-name`.

## Figures

```markdown
![The cost $\cos 3\theta$ over one turn. The line is the formula, sampled at 721 points.](figures/cost.svg){#fig-cost}

… as @fig-cost shows (→ "Fig. 1"); the bare number: [-@fig-cost] (→ "1").
```

- An image alone in its paragraph, with an id `{#fig-name}`, is a numbered figure: "Fig. 1",
  "Fig. 2", … in document order (per node in a node file). Its caption is the image's text, inline
  Markdown with maths; the renderer sets it in the HTML under the picture (DESIGN.md §7).
- The file is an SVG written by a script (for the rebit: `rebit/figures/`, from `runs/rebit/`).
  Its path is read relative to the Markdown file, else relative to the repository root. The SVG
  is inlined into the HTML (ids prefixed with the figure's id, its `<style>` scoped to it), so it
  shows in print, on the web and in the single-file page.
- Colours: only the palette's (`print/styles/tokens.css`, light values: `--c-*`, `--cat-*`,
  `--seq-*`, `--div-*`); the renderer turns each into its custom property, so the figure follows
  dark mode. Text: SVG text in the house faces (`design/figures/roofsfig.py` writes it so:
  League Spartan, TeX Gyre Schola), mapped to the page's font stacks.
- **The build fails** on a missing file, a file that is not an SVG, an SVG without a `viewBox`, a
  colour that is not the palette's, text in another face, and an `@fig-…` that names no figure.
  `--tolerant` turns the figure faults into warnings.
- **Width**, an attribute on the image, the same in print and on the web:
  - `{#fig-x width=60%}` (up to 100 %) or a length (`width=3in`, `cm`, `mm`, `pt`, `px`, `em`):
    the picture is set at that width, never wider than the measure; the caption keeps at least
    24 em. On a phone (under 30 rem) the picture takes the whole width.
  - `{#fig-x width=wide}`: in print the picture may use the outer margin as a wide display does
    (`design/specimens/OVERFLOW.md`), to its drawn width; the caption keeps the measure. On the
    web it is set at the measure.
  - Any other value is a warning, and the figure is set at the measure.
- **Where a figure lands in print.** A figure that would open a page after a gap of more than
  12 % may move later in its section. The location advances one eligible block at a time until
  the figure fits or the remaining gap falls to 30 % or less. A later figure that fits can move
  up into a gap above 30 %. The paginator keeps a statement with its proof in reading order
  and a lead-in with its display. The build reports each move and names the next block when
  more than 30 % of a continuing page remains empty.
- **Hooks, not built yet** (phase 2): attributes on the image are carried to the HTML as
  `data-*` on the `<figure>`:
  - `web="rebit/web/roof.html"`: an interactive page that takes the picture's place on the web;
    in print the SVG is its static picture.
  - `film="rebit/film/roof.mp4" url="https://…"`: a film; on the web the player takes the
    picture's place; in print the SVG is its still, and the address `url` is printed under the
    caption.

  Today each of these shows the SVG in both media and changes nothing else.

## Blocks

- **Hypothesis**: `::: {.hyp #H1}` … `:::`; cited as `[H1]{.usehyp}`.
- **Statement / remark / definition**: `::: {.statement title="Graph, witnesses and optimal laws"}`,
  `::: remark`, `::: {.definition title="…"}`; the title is inline Markdown (maths allowed). An
  optional `#id` comes from a `\label` at the start of the environment.
- **Proof**: `::: proof` (or `::: {.proof title="Proof of Statement 2"}`). Inside, steps nest as
  divs; the tag ⟨level⟩number is computed from the nesting by the renderer, never written:

  ```markdown
  ::: {.step #s1}           ⟨1⟩1: claim paragraph(s), then its proof, then its child steps
  Claim.

  ::: pf
  Justification.
  :::

  ::: {.step #s1-1}         ⟨2⟩1
  …
  :::

  ::: {.step .qed}          ⟨2⟩Q.E.D.
  …
  :::
  :::
  ```

  The converter checks that the source's own numbers agree with this nesting: ⟨L⟩n must follow
  ⟨L⟩(n−1) under the same parent, a level may grow by one only, nothing follows a Q.E.D. step of
  its level; otherwise it fails with file:line.
- **Check**: `\paragraph{Check.}` (also "Check (numerical).", "Exact check.") opens `::: check`,
  which holds the run-in heading `**Check.**` and every paragraph up to the next heading,
  `\paragraph`, step, hypothesis, environment or the end of the enclosing block.
- **Other run-in headings**: `**The qubit.** text` (from `\paragraph`).
- **Sections**: `## Title {#sec-name}` (`\section`), `###` (`\subsection`), `{.unnumbered}` when
  starred. The document title is in the front matter, never a `#` heading.
- **Lists**: `-` (itemize), `1.` / `(a)` / `(i)` (enumerate, pandoc's fancy lists), definition
  lists for `description` (`Term.` then `:   text`). Continuation lines are indented to the item
  text (at least four spaces).
- **Tables**: pipe tables; the row before `\midrule`/`\hline` is the header; `p{0.47\textwidth}`
  columns set relative widths through the dashes of the separator line. A `|` in a cell's text is
  written `\|`; inside maths (`$\|x\|$`, `$|x|$`) and code spans it stays as it is (pandoc keeps
  those whole). The converter escapes a text `|` itself. For a table with several columns
  of prose, wrap it in `::: {.compact-table}` and a closing `:::`. The first column holds
  the question. In print each question heads a two-column table, with each original
  column label beside its answer. The screen edition keeps the full matrix. In print the header
  stays with the first data row and repeats on each continuation page.
- **Quotes**: `>`; code: `` `x` `` (from `\texttt`, `\verb`, `\path`); `[text]{.tt}` for
  typewriter text that holds markup; `[x]{.smallcaps}` (`\textsc`); `[x]{.sf}` (`\textsf`).

## Maths

- Inline `$…$` (spaces at its ends trimmed, so pandoc reads it); display `$$ … $$` on lines of
  its own, inside the paragraph it belongs to (no blank lines around it, as in LaTeX).
- A numbered display (`equation`) is `$$ … $$ {#eq-name}`: the attribute right after the closing
  `$$`; the `\label` is removed from the TeX. `equation*`, `\[…\]` and `$$…$$` are unnumbered
  `$$ … $$` (a `\tag` stays in the TeX). `align`, `gather`, `multline` (starred or not) keep their
  environment inside `$$ … $$`: `$$\begin{align}…\end{align}$$`.
- The PDF keeps an inline formula and its following punctuation on one line. An expression
  wider than the measure gets a line of its own. It may also use the space towards the inner
  margin if necessary to meet the 85 % minimum size and the 18 pt trim clearance on both sides.
  Every display reduction produces a warning with the source, page, and final size.
- Maths is otherwise the source's TeX, character for character, except that TeX comments
  (`% …`) and blank lines are removed. Macros are expanded by Temml, from `print/macros.js` and
  the front matter.
- References: `@eq-name` → (3); `@sec-name` → §2; `[-@id]` → the number alone; `@node:eq-name`
  → an equation of another node.

## Inline text

`*emph*`, `**bold**`, node ids `[rf-duality]{.node}` (any `\texttt{id}` whose id is a row of
`dag.md` or a node file), dictionary entries `[text]{.dict ref="entry-id"}` (no source uses one
yet), footnotes `^[…]`. Typographic characters are written out: “ ” ‘ ’ – — … §, `~` as a
no-break space (U+00A0), `\,` as a narrow no-break space (U+202F), accents as precomposed
letters. Characters Markdown would read as syntax are backslash-escaped (`\*`, `\[`, `\@`, …,
and a line start such as `(1) ` or `2. ` that would open a list).

## Ordinary documents

The dictionary, summary, plan, overview and the two reports: front matter with `doc:`, then
sections, paragraphs, lists and tables as above; theorem-like blocks where the source has them.
Layout commands (`\medskip`, `\noindent`, `\small`, `\vspace{…}`, `\raggedright`, …) are dropped,
because they only change spacing. Any other command or environment the converter does not know
is an error `file:line: unknown macro \foo`; nothing is dropped silently.
