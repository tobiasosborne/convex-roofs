# `rebit/figures/`: the static rebit figures (wave 4, second showing)

Five SVG figures, each written by a script from `runs/rebit/core/pictures/*.json` and `src/rebit/`,
at the A4 working measure (`roofsfig.width("working")`, 126 mm), in the `series` palette. Order of
reading: as listed.

| figure | script | one idea |
|---|---|---|
| `ensembles.svg` | `make_ensembles.py` | one state, many ways of mixing it (new) |
| `roof-hull.svg` | `make_roof_hull.py` | the roof is the surface spanned by the curve, seen from below |
| `tilings.svg` | `make_tilings.py` | each cost cuts the disc into chords and flat polygons |
| `ensemble-dual.svg` | `make_ensemble_dual.py` | the dual polynomial touches zero exactly at the atoms |
| `entropy-roof.svg` | `make_entropy_roof.py` | the entropy roof depends on `x` alone: the profile F(\|x\|) |

Captions: `CAPTIONS.md`. Previews: `png/<name>-light.png`, `png/<name>-dark.png` (2×).
Shared drawing code: `figkit.py`. The first-showing scripts and PNGs are kept in
`scratch/rebit-figures/` (`*.r1.py`, `png-r1/`).

## Remake all (repo root)

```sh
for f in ensembles roof_hull tilings ensemble_dual entropy_roof; do bin/light -- .venv/bin/python rebit/figures/make_$f.py; done && node rebit/figures/preview.mjs
```

`preview.mjs` is also the check: it passes each SVG through the renderer's own `inlineSvg`
(`print/render/render.mjs`) and fails on a colour outside the palette, a face that is not a house
face, or a missing viewBox; then it screenshots the figure on the page's paper, light and dark.
The scripts are deterministic (checked: two runs give byte-identical SVGs).

## Colour and dark mode

The SVGs are written with the **light** palette values only (`--c-*`, `--cat-*` of
`print/styles/tokens.css`), as `print/FORMAT.md` "Figures" asks; the renderer turns each into its
custom property, so one SVG serves print, light and dark. Meanings, the same in every figure:
vermilion (accent) = the roof (its surface, rulings, chords, flat pieces, the profile F) and
nothing else; blue (`--cat-1`) = the dual polynomial; ink = the curve, the states, the ensembles,
and one picked-out chord; `rule` and `ink_3` = axes and the circle. Atoms are equal small ink dots
(open rings where a curve must be seen to pass through them); the state `m` is an open ring.

## Orientation

Every disc is the complex plane of `m = z + ix`, `z` to the right, `x` up; `θ = 0` is marked on
every circle, and a small key (axes `z`, `x`, an arrow for increasing `θ`) appears once per figure.
Chords are named by their equation.

## Critique r1: what changed

Critique: `reviews/critic-fig-r1.md`. Every finding, in its order:

1. **View from above inverts the roof.** `roof-hull` is re-shot from below at a low angle
   (azimuth −45°, elevation −20°). The tiling is no longer a shadow under the surface; it is a map
   beside it, seen from straight above in the standard orientation, with an arrow for the bearing
   of the view, so the reader can match the two. One supporting plane is drawn: a strip of the
   witness plane of `src/rebit` (`rebit.witness`) at `m = 0.7`, touching the roof along the chord
   `z = 0.7`, which is picked out in ink on the surface and on the map. `entropy-roof` no longer
   has a surface at all (finding 5).
2. **The dual never visibly touches zero.** The atoms are small open rings drawn *under* the
   curve, on a firm zero line (`ink_2`, 0.7 pt, valued `0`); each minimum visibly passes through
   its ring (zoom checked in `scratch/rebit-figures/dual-zoom.png`). In dark mode the rings stay
   open, so nothing punches holes in the curve.
3. **No compass.** `figkit.compass`: every circle has a `θ = 0` tick; one key per figure gives the
   axes `z`, `x`, `θ = 0` and an arrow for increasing `θ`. `roof-hull` has valued heights on the
   surface (`θ = 0, f = 1` at the top; `flat face, f = −1`) and names its cost in the figure.
   `tilings` has the key in its sixth place. The "z axis" of the old entropy figure is gone with
   the surface.
4. **Rulings dense enough to read as shading.** All chord drawing goes through
   `figkit.even_chords`: a chord is kept only when one of its ends is at least a fixed arc
   (2π/44 in `tilings`, 2π/34 on the surface, 2π/40 in `entropy-roof`) from the last kept one, so
   the chords are even and each can be followed rim to rim; about a tenth of the chords, at
   0.45 pt instead of 0.3 pt.
5. **`entropy-roof` buries its result.** Rewritten as the profile: the disc with level chords on
   the left, and on the right, at the same heights `x`, bars whose length is the roof on each chord;
   their ends trace `F(|x|)`. One pair `θ`, `π − θ` is picked out. The five data states are marked
   on the disc and at their roof value, and the two with the same `x` and different `z` are shown
   to have the same roof, which is the figure's claim made by data. The script checks the closed
   form of F against every state's roof (≤ 1e-9). The entanglement of formation is kept in the
   caption only as a reading, with the name of its formula (Wootters), not as something the figure
   shows.
6. **`roof-hull` opens with the hardest case.** It now shows `cos 3θ`: one flat triangle and three
   ruled pieces. "roof" labels the surface at its edge (the left ruled piece); the flat face is
   named as such with its height.
7. **In `tilings`, flat and ruled differ only by tint.** Flat faces are untinted, outlined, and
   carry no chords, so flat reads as "no chords needed"; corners are ink dots of 1.8 pt radius;
   the quartic is named by its formula (typeset from the data's own label).
8. **The panels of `ensemble-dual` cannot be matched.** Equal rings; weights printed to three
   decimals with a largest-remainder rounding (`figkit.wfmt`), so they add to 1.000; the same
   weights are printed under the zeros on the right, which is what ties each atom to its zero; a
   `θ = 0` tick and an arrow for increasing `θ` on the circle, `0` and `2π` on the axis. A `π`
   tick was tried on both panels and removed: under the axis it sat against a weight and read as
   "0.172π".
9. **Captions overclaim.** Rewritten (`CAPTIONS.md`): each leads with the one thing to see, then
   the marks. "Two triangles" is gone (the quartic is no longer the 3D example); "exact touching"
   is now visible; the `t at the atoms ≤ 4.4e-16` number is gone from the caption (it is in the
   data); the entanglement of formation is stated as a reading.
10. **Dark mode muddy.** The fixed-light shading is gone. The surface has three flat tones with a
    meaning each (the underside of the ruled pieces, their top side where the view runs over the
    rim, and the flat face), each drawn as one group at one opacity so no facet seams show. Large
    tint fills are gone from `tilings`; the triangle in `ensemble-dual` keeps a light tint (10 %).
    Words on the surface were checked against their local ground in both modes.
11. **The set lacks a first picture.** New `ensembles.svg`: one state, three ways to mix it (two
    pure states on a chord, three round it, a continuous spread with the Poisson density, whose
    mean is exactly `m`). The suggested order is now ensembles, roof-hull, tilings, ensemble-dual,
    entropy-roof.

Not done: a supporting plane over the whole disc (it runs far below the curve and covers the roof;
a strip of it around the chord shows the touching without hiding the surface). A second, small
top view as "locator" beside the 3D surface is the map itself.

## Craft notes

The 3D picture (`figkit.Roof3D`) is an orthographic view of the lower convex hull of 720 samples
of the curve (Qhull, as `src/rebit/hull.py`), facets in painter's order; rulings and the flat face
are the exact chords and corners of the tiling data; hidden parts of the curve are dashed (a ray
test against the roof), hidden parts of rulings are not drawn. Lineage: the hairline ruled-surface
drawings of descriptive geometry (Hilbert and Cohn-Vossen's *Anschauliche Geometrie*), in the
house palette.
