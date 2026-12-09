# rebit/web: the interactive pages of the rebit

## The roof on a circle (`roof.html`)

Drag the state `m` in either disc, pick one of the five example costs of
`waves/wave-04-tasks/_numerics-spec.md`, or edit the cost's Fourier coefficients up to degree 4.
Four plates move together: (1) the curve `(cos θ, sin θ, f(θ))` on its cylinder and its lower
convex hull, the roof, seen from below (drag to turn); (2) the disc cut into chords and flat
polygons, with the piece under `m` in the accent; (3) the optimal ensemble, dot area = weight;
(4) `f − y_W − e`, which is ≥ 0 and vanishes at the atoms.

| file | what |
|---|---|
| `roof.html` | the page source: markup and CSS (the `series` tokens, light and dark) |
| `js/roof.mjs` | all the mathematics: costs, the sampled lower hull, the exact roof at a point with its certificate |
| `js/app.mjs` | drawing (canvas for plate 1, SVG for 2–4) and interaction; no mathematics |
| `build.mjs` | writes the single file `print/out/artifacts/rebit-roof.html` |

**`roof.html` is not self-contained**: it loads `js/app.mjs` as a module and the fonts from
`../../design/fonts/web/`. Chromium refuses module scripts over `file://`, so open it through a
local server (`python3 -m http.server` from the repo root, then `/rebit/web/roof.html`), or open
the built file. **The built file is self-contained**: `node rebit/web/build.mjs` inlines
`roof.mjs` (verbatim but for the word `export`) and `app.mjs` as one module script, and every
house font as a WOFF2 subset (pyftsubset, `.venv/bin/pyftsubset`) in a `data:` URI; it fails if
any other external resource is left. About 270 KiB.

**Method.** (1) The lower hull of 360 samples of the curve, by gift-wrapping across hull edges
(every sample is a hull vertex; the hull triangulates the 360-gon). Triangles none of whose sides
join neighbouring samples are flat faces (coplanar neighbours merged: the square of `cos 4θ`); the
rest are thin pieces of ruled strips. (2) At `m`, Newton's method on the exact conditions, started
from the hull piece over `m`: two atoms on a chord (`g = f − y` and `g′` vanish at both, mean `m`)
or three atoms of a flat face. (3) A certificate for every answer: the ensemble's cost is an upper
bound; the witness `y`, lowered by the least value of `g` on the circle (2048-point grid, then
golden-section search at each grid minimum), is a lower bound. The readout shows the gap. No
closed formula for a roof is used; if Newton fails, the sampled hull is shown with its (larger)
certified gap and the label "sampled hull only".

**Test.** `node --test test/rebit/web/roof.test.mjs` runs `js/roof.mjs` itself on the five costs at
the 577 spec points: every certificate gap < 1e-9 (observed ≤ 2e-14); agreement with
`runs/rebit/core/roof.csv` within 1e-6 (polynomials) and 1e-5 (entropy) (observed ≤ 2.4e-11 on
2026-12-09); the closed forms of `explore/rebit/rebit.md` §5 for `cos²θ` (`R = z²`) and the
entropy (`R = F(|x|)`), and `R = −1` at `m = 0` for `cos 3θ` and `cos 4θ`, all to ≤ 1e-10; and
that the built page inlines `roof.mjs` unchanged.

**Look.** `.venv/bin/python scratch/rebit-web/shoot.py` renders the built page at 1280×800 and
390×844, light and dark (system Chrome via Playwright), into `scratch/rebit-web/shots/`, and
reports console errors, outside requests and sideways scroll.

Status: not yet reviewed by a critic of another provider.
