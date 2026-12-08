# The convex-roofs design package

One look for everything the project makes: papers and notes, web pages, figures, a short film and
its sounds. The look comes from Shannon's own page, the *Bell System Technical Journal* of July 1948,
as read from scans. It is set in free faces and uses one red.

- [`DESIGN.md`](DESIGN.md) is the binding spec.
- [`research/SYNTHESIS.md`](research/SYNTHESIS.md) says where each choice comes from.
- [`specimens/COMPARISON.md`](specimens/COMPARISON.md) explains why this direction was chosen over
  two others.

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
colour passes WCAG contrast.

## Print (LaTeX)

Change the first line of a document, and nothing else:

```latex
\documentclass[journal]{roofs}      % 6 x 9 in, the BSTJ page; or [working] (A4) or [letter]
\shorttitle{Dictionary}\docnumber{CR\,1}\volumeline{Version 0}   % optional, after the class
```

Then delete `\usepackage[T1]{fontenc}`, the `geometry` line and the `hyperref` line, because the
class sets all three.

Build with LuaLaTeX through the wrapper, which puts the class, tokens and fonts on the path:

```sh
design/bin/roofs-latex dictionary.tex     # = latexmk -lualatex with TEXINPUTS/OSFONTDIR set
```

Class options:

- `direction=series|layers` selects one of the alternative looks;
- `house` uses the owner's installed Baskerville 10 Pro and Whitney, falling back to the free faces;
- `twocolumn` sets two columns with a 12 pt gutter. It is unfinished: titles and wide tables do not
  span both columns yet.

`nodes/macros.tex` works unchanged: `\step`, `\pf`, `\hyp`, `\usehyp`, `\nodehead` and `\qedstep`
are restyled by the class.

The specimens are the project's real documents, typeset from copies in every direction:
`bin/light -- .venv/bin/python design/specimens/build_print.py`, writing to
`design/specimens/<direction>/`.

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

## Web (HTML)

```sh
bin/light -- .venv/bin/python design/web/build.py                  # specimen site, all directions
bin/light -- .venv/bin/python design/web/build.py --md NOTE.md --out site/note.html --toc --number
bin/light -- .venv/bin/python design/web/shots.py                  # screenshots + checks
```

Maths goes through pandoc's MathML and is rendered by the browser in the maths face. The node
format (`\step`, `\pf`, `\hyp`, …) converts with `design/web/tex2md.py`. Pages follow the system's
light or dark setting and have a toggle. They make no request to any other site; `build.py` checks
this.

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

This writes `design/specimens/video/sample-journal.mp4`: 26 s at 1920 × 1080 and 30 fps, with
sound at −16 LUFS and open captions. It also writes a WebVTT caption file and stills.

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
| fonts present, with licences | `.venv/bin/python design/fonts/fonts.py --check` |
| data palettes: separation, colour-blind simulation, ramps | `.venv/bin/python design/check/palettes.py` |
| every reference indexed with URL, date, credit and rights | `.venv/bin/python design/check/refs.py --check` |
| side-by-side sheets | `design/specimens/compare.py`, `design/specimens/consistency.py` |

## What is where

| path | contents |
|---|---|
| `tokens/` | the one source (`tokens.toml`), the generator, and the generated `out/` |
| `fonts/` | the free faces with their licence files (OFL, GUST); `web/` holds the WOFF2 versions |
| `tex/roofs.cls`, `bin/roofs-latex` | the LaTeX class and its build wrapper |
| `figures/`, `web/`, `identity/`, `video/`, `sound/` | one folder per medium |
| `specimens/` | built outputs: print PDFs, figures, the web site, the film, comparison and consistency sheets |
| `research/` | six research reports, three artist profiles, the synthesis |
| `refs/` | the downloaded sources (git-ignored, for copyright) and their tracked index `refs/README.md` |
| `fonts-local/` | git-ignored; for local copies of the owner's commercial fonts, which are never committed |
