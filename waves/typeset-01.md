# Typesetting: from HTML to PDF, in the `series` design without the band

Advisor's brief, 2026-12-08. Lead: Claude Opus 5.5. This runs beside wave 3 and shares its hard
stop.

## What the user decided

> everything should be typeset first from html to pdf like picogpt does. I like the "series"
> design, but i do not like the blue bar there

So:

1. **One renderer.** Every document of this repo is HTML first, and its PDF is that same HTML
   paginated in a browser, as `~/Projects/PicoGPT.jl` does (`print/README.md` there: pandoc to
   HTML, maths as MathML by Temml, Paged.js in headless Chromium through Playwright, pdf-lib for
   the outline and metadata; "no LaTeX, no Typst"). LaTeX stops being the renderer here.
2. **The design is `series`** (`design/DESIGN.md`, `design/tokens/tokens.toml`), **without the
   blue bar**: the band of the field colour across the head of the first page in print
   (`\roofs@title@series` in `design/tex/roofs.cls`) and across the head of every page on the
   web (`[data-title="series"] .site-head` in `design/web/roofs.css`). The user disliked only
   the bar. Everything else of `series` stays: the cream paper, Schola text and maths, League
   Spartan heads, the black identifier box, the heavy rule under the title.

## What the advisor decided

- **Sources become pandoc Markdown with TeX maths**, as in PicoGPT, because a source that is
  never compiled by LaTeX should not be written in LaTeX. This holds for nodes, the dictionary,
  the summary, the plan, the overview and the reports.
- **Not today.** Wave 3 has more than twenty authors writing `.tex` until 15:30Z. Until the
  switch, the `.tex` files stay the source of truth and nothing of yours writes into `nodes/`,
  `summary/`, `plan/`, `overview/`, `dictionary.*`, `dag.md`, `CLAUDE.md` or `waves/wave-0*`.
  You build the renderer, a converter that can be rerun, and the procedure for the switch. The
  advisor makes the switch at the start of the next session.

## What to build

Read first: `~/Projects/PicoGPT.jl/print/` (README, `build.mjs`, `paginate.js`),
`~/Projects/PicoGPT.jl/web/src/lib/server/book.js`, `book.lua`, `macros.js`,
`~/Projects/PicoGPT.jl/web/src/lib/styles/print.css`, and that repo's `DESIGN.md` §8. It is the
same owner's code: reuse it, adapted. Then this repo's `design/DESIGN.md`, `design/README.md`,
`design/web/` (a first web build exists: `build.py`, `tex2md.py`, templates, `roofs.css`),
`design/specimens/OVERFLOW.md`, `nodes/WORKER.md` and `nodes/macros.tex`.

1. **The house Markdown format.** One page of specification (`print/FORMAT.md`): how a node is
   written in Markdown so that it keeps everything `nodes/WORKER.md` asks for. Head (id, title,
   status, dependencies), numbered hypotheses that can be cited, statements, the structured
   proof with step tags ⟨1⟩2 and their nesting, "proof" and "qed" steps, numbered displays and
   references to them, references to other nodes and to dictionary entries, remarks, the check
   paragraph. Use pandoc's fenced divs and attributes; keep it small. Macros shared by all
   documents live in one file, as `macros.js` does there.
2. **The converter** `print/tex2md` from the present `.tex` sources to that format. Strict: an
   unknown macro or environment is an error naming file and line, never silently dropped. It is
   rerun, not hand-corrected: its output goes to a build directory. A fidelity check proves, for
   every document, that each formula of the source arrives in the HTML unchanged (same count,
   same TeX after macro expansion), that Temml reports no error, and that no equation number or
   reference is lost.
3. **The renderer.** Markdown to HTML by pandoc with a Lua filter; maths by Temml to MathML in
   Schola Math; one stylesheet for screen and one for print, both generated from the tokens. A
   static site (contents, each node on its own page, the node graph, the dictionary, the
   summary, the plan, the overview, `NORTHSTAR.md`), with no request to any other site.
4. **The PDF.** Paged.js in headless Chromium, as in PicoGPT: Chromium from
   `~/.cache/ms-playwright`; running heads and folios; the outline; fonts embedded; a build that
   fails loudly when text or a display is lost off a page, a font is missing or a reference is
   unresolved. A display wider than the measure is handled by a stated rule (`OVERFLOW.md`),
   not by shrinking silently. Proof pages as PNG and a contact sheet for each document.
   One command: `bin/roofs-pdf <document>` and `bin/roofs-pdf --all`.
5. **The design without the band.** Set `active = "series"`. Redesign the head of the first
   page and the web head on plain paper: keep the series system (identifier box, date line,
   title flush left in League Spartan, heavy rule), no coloured band anywhere, in light and in
   dark mode. The field colour may remain in the tokens for the film title card and for data;
   it is no longer a bar on a page. Check the whole direction once for anything else that reads
   as a blue bar (table heads, callouts, the node status strip) and remove it. Update
   `design/DESIGN.md`, `design/README.md` and the specimens so that they describe what is now
   in use; mark the LaTeX class as retired, kept only until the switch.
6. **The proof of the pudding.** By the stop, built from HTML and committed under
   `print/out/`: the dictionary, the collection of all nodes present in `nodes/` (accepted and
   draft, each marked with its status from `dag.md`), the summary, the plan, and the overview
   if `overview/overview.tex` exists. For the user's eyes: `print/out/specimen-head.png`, the
   first page of the node collection, and one page with a long structured proof.
7. **The switch**, prepared and not run: `print/SWITCH.md` with the exact commands that convert
   every source once, move the Markdown next to where the `.tex` was, delete the `.tex`, the
   LaTeX build products and `nodes/macros.tex`, and the text changes needed in `CLAUDE.md`,
   `nodes/WORKER.md` and `reviews/REVIEWER.md`. The advisor runs it.

## How to work

- You may run up to eight Opus delegates at a time (`delegate_task`: provider instance
  `claudeAgent`, model `claude-opus-5-5`, option `effort: high`; call
  `orchestrator_capabilities` once first). A sensible split: format and converter; renderer and
  site; pagination and PDF checks; the head and the stylesheet; then one checker per document
  who reads every page of the proof PNGs against the source. Never Claude Fable.
- A second eye from another provider on the design and on the fidelity of the maths, when
  `bin/quota-pace` shows it as `go` (Muse for the look, Astra for the formulas). Codex, Gemini
  and Muse stay on the pace rule. Claude does not today: its week resets at 16:00Z and the user
  wants it spent.
- **Hard stop.** Nothing runs at or after 16:00Z. No new dispatch after 15:15Z; every task text
  says "write your files by 15:30Z; if unfinished, add a section 'Unfinished'"; cancel what
  still runs at 15:35Z (`task_cancel`); last commit and `print/REPORT.md` by 15:45Z; then end.
  Commit after every working step so that nothing is lost if Claude's share runs out first.
- **Commits.** You are the only committer of `print/`, `design/`, `bin/roofs-pdf` and
  `requirements.txt` additions. The wave-3 orchestrator commits in the same checkout at the same
  time: always commit by path, `git commit -m "…" -- <paths>`, so that you never take its
  staged files. No push. Messages end with
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
  `node_modules`, the build directory and browser caches are ignored, not committed.
- Installing packages from npm or PyPI is fine. No personal details of the user in any request
  to an outside service.
- Run heavy steps under `bin/light`; the laptop is shared with more than twenty other agents
  today.

## Report

`print/REPORT.md`: what works, with the page count of each PDF; what the fidelity check found;
every place where the HTML page is worse than the LaTeX page was (maths spacing, line breaking,
hyphenation, proof layout) and what you did about it; what is unfinished; quota used.
