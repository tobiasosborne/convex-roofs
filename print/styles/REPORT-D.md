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
