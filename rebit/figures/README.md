# `rebit/figures/`: the static rebit figures (wave 4, first showing)

Four SVG figures, each written by a script from `runs/rebit/core/pictures/*.json` and `src/rebit/`,
at the A4 working measure (`roofsfig.width("working")`, 126 mm), in the `series` palette.

| figure | script | one idea |
|---|---|---|
| `roof-hull.svg` | `make_roof_hull.py` | the roof is the membrane spanning the curve; its shadow is the tiling |
| `tilings.svg` | `make_tilings.py` | the disc cut into chords and flat polygons, five costs |
| `ensemble-dual.svg` | `make_ensemble_dual.py` | the dual polynomial touches zero exactly at the atoms |
| `entropy-roof.svg` | `make_entropy_roof.py` | the entropy roof is ruled by level chords: F(\|x\|) |

Captions: `CAPTIONS.md`. Previews: `png/<name>-light.png`, `png/<name>-dark.png` (2×).

## Remake all (repo root)

```sh
for f in roof_hull tilings ensemble_dual entropy_roof; do bin/light -- .venv/bin/python rebit/figures/make_$f.py; done && node rebit/figures/preview.mjs
```

`preview.mjs` is also the check: it passes each SVG through the renderer's own `inlineSvg`
(`print/render/render.mjs`) and fails on a colour outside the palette, a face that is not a house
face, or a missing viewBox; then it screenshots the figure on the page's paper, light and dark.

## Colour and dark mode

The SVGs are written with the **light** palette values only (`--c-*`, `--cat-*` of
`print/styles/tokens.css`), as `print/FORMAT.md` "Figures" asks; the renderer turns each into its
custom property, so one SVG serves print, light and dark. Opacity is used for the roof's shading
(vermilion over paper), so it holds in both modes. Meanings: vermilion (accent) = the roof
(membrane, rulings, flat pieces) and nothing else; blue (`--cat-1`) = the dual polynomial; ink =
the curve, the states and the ensemble; `rule` and `ink_3` = the floor disc and the circle.

## Craft notes

The 3D pictures (`figkit.Roof3D`) are an orthographic view from above of the lower convex hull
of 1440 samples of the curve (Qhull, as `src/rebit/hull.py`), facets in painter's order, shaded
by a fixed light; rulings and flat faces are the exact chords and corners of the tiling data;
hidden parts of lines are dashed (a ray test against the membrane). The view is from above
rather than from below, so that the roof's shadow on the disc of states (fig. 2) can be drawn
under it; the convexity reads from the shading. Lineage: the hairline ruled-surface drawings of
descriptive geometry (Hilbert and Cohn-Vossen's *Anschauliche Geometrie*), in the house palette.
