# Task: the first interactive page, "The roof on a circle" (Opus) — wave 4, first showing

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04.md` ("Pictures" and
"The single-file pages", both binding), `explore/rebit/rebit.md` §§1–5, `design/DESIGN.md` (§§1–3, 7,
9, 10), `print/styles/tokens.css` and `design/tokens/tokens.toml` (the house tokens, direction
`series`, no band), `design/web/` for what exists. If your session lists the `design`, `dataviz` or
`artifact-design` skills, load them before drawing anything.

**The page.** *The roof on a circle*: the reader drags the state `m` in the disc, edits the Fourier
coefficients of the cost (degree up to 4 at least) or picks one of the five example costs of
`waves/wave-04-tasks/_numerics-spec.md`; four views move together:
(1) the curve `(cos θ, sin θ, f(θ))` on its cylinder and its lower convex hull, the roof, seen from
below (a 3D view the reader can turn; draw it yourself in SVG or canvas; a small library from an
allowed CDN with an exact version is allowed but not needed); (2) the disc cut into chords and flat
polygons with corners on the circle, the state on it; (3) the optimal ensemble: its atoms on the
circle, sized by weight, joined to `m`; (4) the dual polynomial `f − y_W − e = |q|²` over `θ`,
touching zero exactly at the atoms. Everything computed in the page (the lower hull of the sampled
curve in JS is a fine method), fast enough to follow a dragging finger.

**Taste.** The user asked for "extraordinary tasteful and elegant visualisations"; a page that is
merely correct is a draft. One idea per view; labels on the thing they name; no legend where a label
will do; no grid that carries no meaning; colour only where it means something (the accent is the
roof); calm motion (nothing moves after it has arrived; respect `prefers-reduced-motion`). Light and
dark both designed, not inverted. Phone width works. A short paragraph of plain words under the title
says what the reader is looking at; no jargon.

**Build and test.**
- Source in `rebit/web/` (e.g. `rebit/web/roof.html` plus `rebit/web/js/*.mjs` if you split the
  maths out); a build script `rebit/web/build.mjs` writes the single file
  `print/out/artifacts/rebit-roof.html` to the contract of the wave brief, "The single-file pages"
  (one file, title of two to four words, colours as custom properties with the dark rules exactly as
  stated, body background, scripts inline, house fonts inline as subset WOFF2 from
  `design/fonts/web/`, no other external resource, phone width with 16 px gutter, under 16 MB). If
  `rebit/web/roof.html` itself is not self-contained, say so in `rebit/web/README.md`.
- A Node test `test/rebit/web/roof.test.mjs` (`node --test`) that runs **the page's own functions**
  (the same module code that is inlined) on the five costs at the spec's points and compares with
  `runs/rebit/core/roof.csv` (tolerance 1e-6 for the polynomials, 1e-5 for the entropy, or what your
  sampling honestly reaches: state it). That file is being written right now by another delegate;
  if it does not exist when you finish, the test skips with a clear message and you say so.
- Look at your page yourself: render it headless (Playwright is in `.venv`; Chromium is installed) at
  1280×800 and 390×844, light and dark, save PNGs under `scratch/rebit-web/shots/`, and improve what
  you see. Report the paths of the final PNGs.

**You may write only:** `rebit/web/`, `test/rebit/web/`, `print/out/artifacts/rebit-roof.html`,
`scratch/rebit-web/`. Time: aim for about 90 minutes.
