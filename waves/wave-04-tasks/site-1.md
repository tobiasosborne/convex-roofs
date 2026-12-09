# Task: the site front page (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04.md` (the table of things: **Site**,
"Paper, summary, pages and film linked from one front page", `print/out/site/`; and its register), `design/DESIGN.md`,
the house summary `rebit/summary.md` (the register to match: pictures and plain statements first; the advisor called
it "exactly the kind of artifact I was hoping for"), and the three pages `rebit/web/{roof,bosons,cooling}.html` with
`rebit/web/build.mjs` (how a page becomes one self-contained file), and `print/check/single.mjs` (its rules 1–9).

**Make two things from one source.**

1. `print/out/site/index.html` and what it needs beside it, for reading from the repository: one front page that
   links, by relative path, the paper (`../rebit-paper.pdf` and `../artifacts/rebit-paper.html`), the summary
   (`../rebit-summary.pdf`, `../artifacts/rebit-summary.html`), the three pages (`../artifacts/rebit-*.html`), the film
   (`../rebit-film.mp4` with `../rebit-film.vtt`), and the node volume `../nodes-rb.pdf`.
2. `print/out/artifacts/rebit-site.html`: the same page as one self-contained file (passes `node
   print/check/single.mjs`), for the advisor to publish. In it the links go to the published addresses:
   summary `https://claude.ai/artifact/8GWao67ubH1gLeCg7gHtVx`, page 1 "The roof" `https://claude.ai/artifact/SpGhMRVxyyhJLW1aBAGqq7`,
   page 2 "Bosons on a circle" `https://claude.ai/artifact/KpJLq4rJJc8bATinKoCyxR`, page 3 "Cooling"
   `https://claude.ai/artifact/DZ6dgAcKhUveh9xaKaY5xg`. The paper is not yet published: give it a visible place marked
   "the paper (being revised)" and keep its address in one constant at the top of the source so that adding it later is
   a one-line change. The film: embed the 720p copy `print/out/rebit-film-small.mp4` (1.4 MB) with its captions, if the
   file stays under 4 MB; otherwise a poster still and a sentence.

**What the page is.** Not a menu: a short front page in the summary's register. Its title "Convex roofs on a circle".
Opening: three or four sentences and one picture (choose from `rebit/figures/png/`, light and dark) saying what the roof
of a rebit is and what was found, each claim taken from `rebit/summary.md` and no stronger. Then each item with one line
saying what a reader gets from it and how long it takes (pages: what you can do; film: 2:46, silent with captions; paper:
35 pages, everything proved or cited; summary: 4 pages). A last line: every statement was reviewed by a model from a
different provider than its author, and where the code and data live (`src/rebit/`, `runs/rebit/`). No new equations,
no jargon, no claims of novelty. Light and dark, phone (320–390 px) and desk, keyboard; no outside requests except the
links themselves (fonts embedded as the pages embed them).

**Check:** `node print/check/single.mjs` on the single file; a probe that every link in each version resolves (relative
files exist; the published addresses are exactly the four above); shots at 360 and 1280 px, light and dark, into
`rebit/web/shots/site-*.png`, and look at them. A source and builder beside the pages are fine (`rebit/web/site.html`,
an entry in `rebit/web/build.mjs`). Add a short "Site" section to `rebit/web/README.md`.

**You may write only:** `rebit/web/site.html`, `rebit/web/js/site*.mjs`, `rebit/web/build.mjs` (one entry),
`rebit/web/README.md`, `rebit/web/shots/site-*`, `print/out/site/`, `print/out/artifacts/rebit-site.html`,
`scratch/rebit-site/`. Do not touch the other pages or their outputs. Time: about 1 hour.
