# print/ — the build plan and the interfaces between its parts

Written by the typesetting lead, 2026-12-08 11:40Z, for the delegates of `waves/typeset-01.md`.
Every delegate reads this file and `waves/typeset-01.md`. The interfaces below are fixed: if one
of them is wrong for your part, write the problem into your report and keep to the interface;
do not change another delegate's files.

## Layout

| path | owner | what |
|---|---|---|
| `print/FORMAT.md` | A | the house Markdown format (one page) |
| `print/macros.js` | A | the one table of maths macros shared by every document (ESM, `export const MACROS = {...}`, as PicoGPT's `macros.js`); built from `nodes/macros.tex` |
| `print/tex2md` (+ `print/tex2md.py` or a package `print/convert/`) | A | the strict converter, `.tex` → house Markdown, Python 3.12 (`.venv/bin/python`) |
| `print/build/md/` | A writes, B reads | converter output: `dictionary.md`, `summary.md`, `plan.md`, `overview.md` (only if `overview/overview.tex` exists), `nodes/<id>.md` (one per node file present in `nodes/`, `.tex` converted, `.md` copied through the same normaliser), `nodes/_order.json` (ids in `dag.md` row order, with the status cell's first word from `dag.md`) |
| `print/render/` | B | `house.lua` (pandoc filter), `render.mjs` (Markdown → HTML: pandoc + filter, maths by Temml, numbering, references), `doc.mjs` (assembles one print document) |
| `print/render/site.mjs` + `print/render/templates/` | F | the static site → `print/build/site/` |
| `print/build/print/<doc>.html` | B writes, C reads | one complete HTML file per printed document: `dictionary`, `nodes`, `summary`, `plan`, `overview` |
| `print/styles/` | D | `tokens.css` (generated from `design/tokens/tokens.toml`), `screen.css`, `print.css`, `gen.py` (the generator); fonts are referenced from `design/fonts/web/` and copied into the build |
| `print/build.mjs`, `print/paginate.js`, `bin/roofs-pdf` | C | the PDF: Paged.js in Chromium, checks, pdf-lib outline and metadata, proof PNGs |
| `print/check/fidelity.py` | E | the fidelity check, `.tex` source vs. built HTML |
| `print/out/` | C writes | tracked: `<doc>.pdf`, `<doc>-proof/contact-sheet.png`, a few named page PNGs, `specimen-head.png` (D) |
| `print/SWITCH.md`, `print/REPORT.md` | lead | the switch procedure; the report |

`print/package.json` is installed (`print/node_modules/`: temml 0.14.0, pagedjs 0.4.3,
playwright 1.64.1 = the Chromium in `~/.cache/ms-playwright/chromium-1248`, pdf-lib 1.17.1).
Add a dependency only by telling the lead in your report; do not edit `package.json` yourself
(several delegates share it). pandoc is 3.13 on the PATH. Node is v24.

Commands (the end state):

```sh
print/tex2md --all                      # .tex → print/build/md/   (strict; error = file:line)
node print/render/render.mjs --all      # md → print/build/print/<doc>.html
node print/render/site.mjs              # md → print/build/site/  (static, no outside request)
.venv/bin/python print/check/fidelity.py --all   # fails loudly
bin/roofs-pdf <doc> | --all [--proof]   # all of the above as needed, then the PDF into print/out/
```

## The house Markdown format (A specifies it fully in FORMAT.md; this much is fixed)

Pandoc Markdown with TeX maths (`$…$`, `$$…$$`), YAML front matter, fenced divs.

```markdown
---
id: rf-duality                      # node files only
title: The least cost at a fixed average
status: accepted                    # node files: the status argument of \nodehead
depends: "Dictionary entries on states, …"   # node files: inline Markdown
doc: dictionary                     # non-node documents: dictionary | summary | plan | overview
shorttitle: Dictionary              # running head
docnumber: "CR 1"                   # the identifier box
date: "2026-12-08 …"                # the date line
macros:                             # document-local macros, TeX bodies, merged over print/macros.js
  '\src': '\mathrm{src}'
---

::: {.hyp #H1}
$\rho$ is a density matrix of finite rank $r\ge1$ and $V=\supp\rho$.
:::

::: {.statement title="Graph, witnesses and optimal laws"}
…
:::

::: proof
::: {.step #s1}                     ⟨1⟩1 — the tag is computed from the nesting, never written
Claim.

::: pf
Justification.
:::

::: {.step #s1-1}                   ⟨2⟩1 — a child step is a div inside its parent step
…
:::
:::
::: {.step .qed}                    ⟨1⟩Q.E.D. (the step ending a level)
::: pf
…
:::
:::
:::

$$
\roof_f(\rho)=\max_W\{\Tr(W\rho)+e(W)\}
$$ {#eq-witness}                    a numbered display: attribute right after the closing $$

::: remark
…
:::
```

- **Numbered displays.** `$$ … $$ {#eq-name}`: B's filter numbers them in document order (in a
  node: per node; in the node collection: per node too, printed as (1), (2), … within each node).
  A multi-line numbered display (`align`) keeps its TeX environment inside `$$ … $$`; each
  numbered line is numbered (Temml supports `\tag`; the filter assigns `\tag{n}` per line).
  A cited line's label stays a `\label{eq-name}` inside the TeX, A emits it as written.
- **References.** `@eq-name` → "(3)"; `@sec-name` → "§2"; `[H1]{.usehyp}` → bold **H1**, linked to
  the hypothesis of the same node; node ids → `[rf-duality]{.node}` (A converts `\texttt{id}`
  when `id` is a row of `dag.md`); dictionary entries → `[text]{.dict ref="entry-id"}` where the
  source names one by label. An `@ref` that does not resolve renders as
  `<a class="ref unresolved">` and makes the PDF build fail.
- **Step tags** ⟨level⟩number are computed by B from the nesting. A source written as flat
  `\step{2}{1}` sequences is nested by A; if the source's own numbering disagrees with the
  nesting (a skipped number, a level jump), A fails with file:line.
- A `.tex` construct A does not know is an error naming file and line. Nothing is dropped silently.

## The HTML contract (B emits; D styles; C paginates; E and F read)

Every `<math>` is Temml output with `annotate: true`, so it carries
`<annotation encoding="application/x-tex">` with the TeX as it was in the Markdown (before macro
expansion). Temml runs with `throwOnError: true`; a formula Temml refuses is a build error naming
document and formula, unless `--tolerant`, when it becomes `<span class="math-error" data-tex="…">`.

```html
<article class="doc" data-doc="nodes|dictionary|summary|plan|overview" data-shape="journal|working"
         data-shorttitle="…">
  <header class="titleblock">                       <!-- the head of the first page / web page -->
    <p class="idbox">CR 3</p>                       <!-- the black identifier box -->
    <p class="dateline">Version … · 8 December 2026</p>
    <h1 class="title" id="title">…</h1>
    <p class="subtitle">…</p>                       <!-- optional -->
    <hr class="title-rule">                         <!-- the heavy rule under the title -->
  </header>
  <nav class="contents">…</nav>                     <!-- collection and long documents -->
  <section class="node" id="rf-duality" data-status="accepted|draft|…">
    <header class="nodehead">
      <span class="node-id">rf-duality</span>
      <h2 class="node-title">The least cost at a fixed average</h2>
      <dl class="node-meta"><dt>Status</dt><dd class="status" data-status="accepted">accepted</dd>
                            <dt>Depends on</dt><dd class="depends">…</dd></dl>
    </header>
    <div class="hyp" id="rf-duality-H1"><span class="hyp-tag">H1</span><div class="hyp-body">…</div></div>
    <div class="statement" id="…"><p><span class="env-label">Statement</span>
         <span class="env-title">(Graph, witnesses and optimal laws)</span>. …</p>…</div>
    <div class="proof">
      <p class="proof-label">Proof</p>               <!-- optional, D decides if shown -->
      <div class="step" data-level="1" id="rf-duality-s1">
        <span class="step-tag">⟨1⟩1.</span>
        <div class="step-body"><p>Claim.</p>
          <div class="pf"><span class="pf-label">Proof:</span> …</div>
          <div class="step" data-level="2" id="rf-duality-s1-1">…</div>
        </div>
      </div>
      <div class="step qed" data-level="1">…<span class="step-tag">⟨1⟩<span class="sc">qed</span>.</span>…</div>
      <span class="qed-mark" aria-hidden="true"></span>
    </div>
    <div class="equation" id="rf-duality-eq-witness"><math display="block">…</math><span class="eqno">(3)</span></div>
    <div class="remark"><p><span class="env-label">Remark</span>. …</p></div>
    <div class="check">…</div>                       <!-- the "Check." paragraphs -->
  </section>
  <h2 id="sec-…"><span class="secno">2</span> Heading</h2>  <!-- ordinary documents -->
  <a class="ref ref-eq" href="#…">(3)</a> <a class="ref ref-sec">§2</a>
  <a class="ref ref-node" href="#rf-duality">rf-duality</a> <a class="ref ref-dict" href="…">…</a>
  <strong class="usehyp"><a href="#rf-duality-H1">H1</a></strong>
</article>
```

Ids are unique across the whole collection (node id as prefix). Headings that should be in the
PDF outline are `h1`/`h2`/`h3` with an id and without `.no-outline`.

A print document `print/build/print/<doc>.html` is standalone: `<link>`s to `../styles/print.css`
(copied by B from `print/styles/` into `print/build/styles/`) and fonts by relative URL under
`print/build/fonts/`; no script except what C injects; `<html lang="en" data-direction="series">`.
C paginates that file served from `print/build/` on a localhost port.

## Design (D, binding for everyone)

`active = "series"`; no coloured band anywhere (print head, web head, table heads, callouts,
status strip). Paper `#fbf5eb`, ink `#161514`, Schola text and Schola Math, League Spartan heads,
Courier Prime code; the black identifier box, the date line, the title flush left in League
Spartan, the heavy rule under it. Page shapes from `[direction.series.page.*]`: dictionary and
nodes `journal` (6 × 9 in), summary, plan and overview `working` (A4).

## Time

Hard stop at 16:00Z. Every delegate: **write your files by 15:30Z; if unfinished, add a section
'Unfinished'** to your report file. The lead commits; delegates do not commit.
