# The convex-roofs design package

One look for everything the project makes: papers and notes, web pages, figures, a short film and
its sounds. **In use: the direction `series`, without the coloured band** (the owner's decision,
2026-12-08): cream paper, Schola text and maths, League Spartan heads, the black identifier box,
the date line, the title flush left and a heavy rule under it, after Elaine Lustig Cohen's
Meridian series. Every document is HTML first; its PDF is the same HTML paginated in Chromium
(`print/`).

- [`DESIGN.md`](DESIGN.md) is the binding spec.
- [`research/SYNTHESIS.md`](research/SYNTHESIS.md) says where each choice comes from.
- [`specimens/COMPARISON.md`](specimens/COMPARISON.md) compares the three directions and records
  the decision.

Commands run from the repo root, inside the repo's `.venv`. Heavy steps are wrapped in
`bin/light --`, which limits them to 2 threads and 4 GB.

## Setup (once)

```sh
.venv/bin/pip install -r design/requirements.txt
.venv/bin/playwright install chrome          # only if Chrome is not installed
.venv/bin/python design/fonts/fonts.py       # copies or downloads the free faces, makes WOFF2
design/build.sh                              # builds everything (about 6 minutes; --quick skips the film)
```

Every value lives in `design/tokens/tokens.toml`. After editing it, run
`.venv/bin/python design/tokens/build.py`. This regenerates CSS, LaTeX, matplotlib and JSON in
`design/tokens/out/`. Then run `build.py --check` to confirm nothing has drifted and every text
colour passes WCAG contrast, and `print/styles/gen.py` for the renderer's stylesheets.

## Print and web (HTML → PDF): `print/`

The renderer lives in `print/` (its plan: `print/PLAN.md`; the house Markdown: `print/FORMAT.md`).
The stylesheets are in `print/styles/` and are generated from the tokens:

```sh
.venv/bin/python print/styles/gen.py           # tokens.toml → print/styles/tokens.css, page-*.css
.venv/bin/python print/styles/gen.py --check   # fails if they have drifted
bin/roofs-pdf <document> | --all               # Markdown → HTML → PDF in print/out/
bin/light -- node print/styles/specimen.mjs [--doc print/build/print/dictionary.html]
                                               # the head specimens: print/out/specimen-head*.png
```

`print/styles/doc.css` styles the documents for both media; `print.css` adds the pages (Paged.js),
`screen.css` the web (site head, light and dark). Their header comments say what each holds.

### Retired: the LaTeX class

`tex/roofs.cls` and `bin/roofs-latex` (LuaLaTeX, `\documentclass[journal]{roofs}`) are **retired**.
They are kept unchanged only until the switch of `print/SWITCH.md`, because the `.tex` sources are
still the source of truth until then; they still draw the old `series` band and are not updated.
The LaTeX specimens (`specimens/build_print.py`, `specimens/<direction>/`) are a record of the
comparison, not of what is in use.

## Figures (matplotlib)

```python
import sys; sys.path.insert(0, "design/figures")
import roofsfig as rf
rf.use()                                    # active direction: fonts, style, tokens
fig, ax = rf.figure("column", height=2.2)   # column | wide | half | working | working-wide
ax.plot(x, y, color=rf.cat(0)); rf.label(ax, x[-1], y[-1], "Schur yield", color=rf.cat(0))
rf.save(fig, "out/name")                    # name.pdf, name.svg, name.png at print size
```

Label lines directly, use at most four series, and add no grid. `rf.block` and `rf.arrow` draw
block diagrams in the style of Shannon's Fig. 1. `rf.logticks(ax.xaxis)` sets powers of ten in the
label face.

Example: `bin/light -- .venv/bin/python design/figures/redraw.py` redraws two session figures from
their data. Colour checks: `.venv/bin/python design/check/palettes.py`.

## The specimen site of the three directions (`design/web/`)

```sh
bin/light -- .venv/bin/python design/web/build.py                  # specimen site, all directions
bin/light -- .venv/bin/python design/web/shots.py                  # screenshots + checks
```

This is the first web build, kept to compare the directions; the project's own site is built by
`print/` from `print/styles/screen.css`. Its `series` pages agree with the design in use: the head
stands on plain paper, without the band.

## Identity

`.venv/bin/python design/identity/make.py` writes the files in `design/identity/`:

- `device.svg`: a double-well curve with its convex roof in red;
- `wordmark-<direction>.svg` and `lockup-<direction>.svg`;
- `favicon.svg`, which follows dark mode.

These are plain paths and need no font.

## Film

```sh
bin/light -- .venv/bin/python design/video/make_film.py      # about 1.5 minutes
```

This writes `design/specimens/video/sample-<direction>.mp4` for the active direction: 26 s at
1920 × 1080 and 30 fps, with sound at −16 LUFS and open captions, plus a WebVTT caption file and
stills. The sample in the repo, `sample-journal.mp4`, was made before `series` was adopted; in
`series` the title card stands on the field blue (the one place the field is a ground).

A film is an HTML page that draws itself from the time `t` (`design/video/film.html`). One cue list
(`design/video/sample/cues.json`) places the pictures, the sounds and the captions. For a new film,
copy both files, edit the scenes and cues, and run
`bin/light -- .venv/bin/python design/video/make_film.py --page my/film.html --cues my/cues.json --name my-film`.
This stages the tokens, fonts and lockup beside the page, mixes the sound, checks the holds and renders.

## Sound

`bin/light -- .venv/bin/python design/sound/render.py` writes the files in `design/sound/out/`:

- `signature.wav`;
- `section.wav`, `end.wav` and `transition.wav`;
- four interface cues;
- a 60 s narration bed.

All are 48 kHz, 24-bit, and loudness-normalised. A spectrogram PNG is written for each. Every
number is in `design/sound/RECIPES.md`. Nothing is sampled.

## Checks

| check | command |
|---|---|
| tokens: drift and contrast | `.venv/bin/python design/tokens/build.py --check` |
| renderer stylesheets: drift | `.venv/bin/python print/styles/gen.py --check` |
| fonts present, with licences | `.venv/bin/python design/fonts/fonts.py --check` |
| data palettes: separation, colour-blind simulation, ramps | `.venv/bin/python design/check/palettes.py` |
| every reference indexed with URL, date, credit and rights | `.venv/bin/python design/check/refs.py --check` |
| side-by-side sheets | `design/specimens/compare.py`, `design/specimens/consistency.py` |

## What is where

| path | contents |
|---|---|
| `tokens/` | the one source (`tokens.toml`), the generator, and the generated `out/` |
| `fonts/` | the free faces with their licence files (OFL, GUST); `web/` holds the WOFF2 versions |
| `tex/roofs.cls`, `bin/roofs-latex` | RETIRED: the LaTeX class and its wrapper, kept until the switch (`print/SWITCH.md`) |
| `../print/styles/` | the stylesheets of the renderer in use (generated tokens, doc, print, screen) |
| `figures/`, `web/`, `identity/`, `video/`, `sound/` | one folder per medium |
| `specimens/` | built outputs: print PDFs, figures, the web site, the film, comparison and consistency sheets |
| `research/` | six research reports, three artist profiles, the synthesis |
| `refs/` | the downloaded sources (git-ignored, for copyright) and their tracked index `refs/README.md` |
| `fonts-local/` | git-ignored; for local copies of the owner's commercial fonts, which are never committed |
