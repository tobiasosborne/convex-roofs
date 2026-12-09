# Task: the film v1, "The roof on a circle" (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`waves/wave-04.md` ("Pictures": the film), the script `rebit/film/SCRIPT.md` (Muse; follow it, including
its list "What the renderer must draw"; where it is wrong or cannot be computed honestly, change it and
say why in `rebit/film/README.md`), `design/DESIGN.md` §§10–11, `design/README.md` "Film" and "Sound",
the existing film machinery `design/video/` (`film.html`, `make_film.py`, `render.py`, `sample/cues.json`),
`src/rebit/README.md` (the library every picture is drawn from), `rebit/figures/` (the static pictures:
the film must look like them, one visual language) and `rebit/web/js/roof.mjs` (page 1's maths in JS, if
drawing in the browser helps). If your session lists the `design` skill, load it first.

**Make** the film as the house makes films: a page that draws itself from the time `t`
(`rebit/film/film.html` or similar), one cue list (`rebit/film/cues.json`) driving pictures, captions and
any sound, frames rendered deterministically, encoded with `ffmpeg`. Every shape is computed from
`runs/rebit/` and `src/rebit/` (export what the page needs as JSON into `rebit/film/data/` by a script with
the usual header), never sketched. Captions as WebVTT (`rebit/film/rebit-film.vtt`) and open captions on
the picture as the house grammar says. Sound only if it adds something (the script argues for silence: honour
that unless you find a strong reason). Outputs: `print/out/rebit-film.mp4` (1080p master, 30 fps),
`print/out/rebit-film-small.mp4` (under 12 MB), the `.vtt` beside them, and review stills: one PNG per scene
at its finished frame into `rebit/film/stills/`. One command remakes everything (`rebit/film/README.md`), run
under `bin/light`. Check: the holds (≥ 2.4 s before every cut), the timing against the script, and look at
every still yourself and improve what you see.

**You may write only:** `rebit/film/`, `print/out/rebit-film*`, `scratch/rebit-film/`. Do not edit
`design/video/` (copy what you need). Time: about two hours; if you must stop, stop with a coherent shorter
cut rather than a broken long one, and say so.
