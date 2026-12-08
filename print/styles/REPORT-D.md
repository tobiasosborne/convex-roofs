# Report D: the stylesheets and the head without the band

Status: in progress (written early so that B, C and F can read the interface).

## Interface for B, C and F (read this first)

Files in `print/styles/` (B copies the whole directory to `print/build/styles/`; fonts to
`print/build/fonts/` from `design/fonts/web/*.woff2`):

| file | what | who links it |
|---|---|---|
| `tokens.css` | generated: @font-face (`../fonts/<file>.woff2`), every custom property, light + dark, named `@page journal` / `@page working` | imported by `doc.css`'s users; never linked alone |
| `doc.css` | the HTML contract of PLAN.md: title block, contents, node head, hypotheses, statements, Lamport proof, displays, references, tables, lists, code, check paragraphs | imported by `print.css` and `screen.css` |
| `print.css` | `@import "tokens.css"; @import "doc.css";` + print sizes in pt + Paged.js furniture. Works in **screen** media (Paged.js drops other @media) | every print document |
| `page-journal.css`, `page-working.css` | generated: the **unnamed** `@page` (size, margins, :left/:right) of that shape, and `--pg-*` geometry on `:root` | **every print document links `../styles/page-<shape>.css` after `print.css`**, `<shape>` = its `data-shape` |
| `screen.css` | `@import "tokens.css"; @import "doc.css";` + the web: site head, measure, light/dark, toggle | every web page (F) |
| `gen.py` | writes `tokens.css` and `page-*.css`; `--check` for drift | — |

Why a second link: Paged.js hands Chromium only the size of the *unnamed* `@page` (build.mjs
prints with `preferCSSPageSize`), and CSS cannot choose an unnamed `@page` by an attribute. If B
cannot add the link, C may inject it before paginating (`<link rel="stylesheet"
href="../styles/page-${article.dataset.shape}.css">`). Without it the PDF comes out on US letter.

For C (`paginate.js`): page geometry is on `:root` as `--pg-w --pg-h --pg-top --pg-bottom
--pg-inner --pg-outer --pg-headsep --pg-footskip --pg-measure --pg-textheight --pg-twoside`
(lengths as written in the tokens: `in`, `mm`, `pt`). Running heads: style the classes
`.pg-head`, `.pg-foot`, `.pg-folio`, `.pg-rh` (already styled in `print.css`, sans spaced
capitals, `--fs-micro`; first page: no head, folio centred at the foot, class `.pg-foot--first`).

For F (site head on plain paper), the markup `screen.css` styles:

```html
<html lang="en" data-direction="series">            <!-- data-theme="light|dark" set by the toggle script -->
<body class="site">
<header class="site-head">
  <a class="site-name" href="index.html">Convex roofs</a>
  <nav class="site-nav" aria-label="Pages"><a href="…" aria-current="page">Nodes</a> …</nav>
  <button class="theme-toggle" type="button" hidden>Dark</button>
</header>
<main class="site-main"> <article class="doc" data-doc="…">…</article> </main>
<footer class="site-foot">…</footer>
```

The toggle script of `design/web/templates/head-common.html5` works unchanged (it sets
`data-theme` on `<html>` and keeps it in localStorage).

## Done (stopped 11:48Z on the lead's order)

- `design/tokens/tokens.toml`: `active = "series"`; new tokens `[direction.series.head]` (masthead
  rule 0.6 pt, title rule 2.4 pt, box padding, gaps) and `[direction.series.html]` (font fallback to
  the package faces, statement/display/hypothesis spacing, code scale, inline-maths leading).
  `design/tokens/build.py` and `--check`: ok (20 files, active = series).
- `print/styles/gen.py` → `tokens.css`, `page-journal.css`, `page-working.css` (`--check` works).
- `doc.css` (shared), `print.css` (Paged.js, screen media), `screen.css` (web, light/dark, toggle):
  the whole PLAN.md contract. Checked by eye on `fixture.html` (real text of rf-duality and
  spec-convex): head, contents, node head, hypotheses, statements, nested Lamport proof, qed steps,
  numbered display, check paragraph, table.
- `print/out/specimen-head.png`, `specimen-head-web-light.png`, `specimen-head-web-dark.png` made
  from `fixture.html` by `node print/styles/specimen.mjs` (B's dictionary.html did not exist yet).
- `design/web/roofs.css`: the series band removed (head on an ink rule; the date shown; heavier
  title rule). `design/DESIGN.md` rewritten for series without band + HTML renderer (LaTeX class
  marked RETIRED); `design/README.md` and `design/specimens/COMPARISON.md` updated.

## Unfinished

1. **Re-render the specimens** after the last two edits to `doc.css` (qed step: no gap before
   "Proof:") and `screen.css` (no repeated project name on the web): run
   `bin/light -- node print/styles/specimen.mjs --doc print/build/print/dictionary.html` (B's file
   now exists in `print/build/print/`; check it links `page-journal.css` — the script injects it).
2. **Read `print/REPORT-C.md`** (exists, not yet read) and supply the CSS C asks for; align the
   running-head classes (`.pg-head`, `.pg-foot`, `.pg-rh`, `.pg-folio`, `.pg-foot--first`).
3. **Wide displays: conflict to settle.** C's rule in `design/specimens/OVERFLOW.md` (extend into
   the outer margin up to 0.25 in from the trim, then *shrink with a report*) differs from what I
   wrote in `design/DESIGN.md` §6 and `print.css` §D (extend up to the margin-note width, never
   scale). C's paginate.js is the implementation: change DESIGN.md §6 to quote OVERFLOW.md, and
   drop `.pg-wide` from `print.css` §D if paginate.js sets widths itself.
4. The page-size link: B must link `../styles/page-<shape>.css` after `print.css` (or C injects it);
   check B's `render.mjs`/`doc.mjs` does.
5. Not done: rebuilding the old specimen site (`design/web/build.py`) to show the band-free series
   pages; a second eye (Muse) on the look — the lead may dispatch if `bin/quota-pace` says go.
