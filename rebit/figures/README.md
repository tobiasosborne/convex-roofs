# `rebit/figures/`: the static rebit figures (wave 4, third and final showing)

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
| `schur-discs.svg` | `make_schur_discs.py` | every ensemble of one state is a list of points in the same discs (fig-4) |
| `boson-matrix.svg` | `make_boson_matrix.py` | bosons beat mixtures by breaking the diagonals; the level rises to the roof (fig-4) |
| `cooling.svg` | `make_cooling.py` | cooling gathers the spread onto atoms and picks among tied mixtures (fig-4) |

Captions: `CAPTIONS.md`. Previews: `png/<name>-light.png`, `png/<name>-dark.png` (2×).
Shared drawing code: `figkit.py`. The first-showing scripts and PNGs are kept in
`scratch/rebit-figures/` (`*.r1.py`, `png-r1/`).

## Remake all (repo root)

```sh
for f in ensembles roof_hull tilings ensemble_dual entropy_roof schur_discs boson_matrix cooling; do bin/light -- .venv/bin/python rebit/figures/make_$f.py; done && node rebit/figures/preview.mjs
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

## Critique r2: what changed

Critique: `reviews/critic-fig-r2.md` (`tilings` and `entropy-roof` accepted and left untouched:
their SVGs are byte-identical to round 2). The one blocking change of each other figure, and the
small findings that cost nothing:

- **`ensembles` (N2, N4).** The 40 evenly spaced rays from the rim to `m` in the right panel are
  gone (they carried no weight, so their ends did not average to `m`). The comb outside the circle
  is named in the figure: "density", with a short leader, at its lower right. The dashed triangle
  of the middle panel (hairline `rule`, invisible in dark mode, a repeat of the three spokes) is cut.
- **`roof-hull` (N1).** The plane strip is drawn only where it lies under the surface: a point of the
  strip is kept when the ray from it away from the camera meets the roof before it leaves the
  cylinder (`backed` in the script); row by row that is one interval, all of the strip but a sliver
  at the far rim. Seen from below, that part is *in front* of the roof (checked for every point), so
  it is now drawn opaque, after the rulings and the hidden curve, which it covers; before, rulings
  and the dashed curve showed through the translucent strip, which is what made it look as if it cut
  through the ruled piece. The black chord `z = 0.7` is drawn on top of the strip and below the
  curve, so it runs visibly from rim to rim; the leader of "touches the roof along `z = 0.7`" ends at
  the chord's midpoint. The layout (frame, map, labels) is unchanged.
- **`ensemble-dual` (N3, and #3 there).** The blue loop wrapped round the circle on the left is
  deleted, not labelled: it repeated the right panel in a harder code with an unstated scale. With
  it gone, the `θ` key no longer meets a blue line, and blue means one thing, the graph of `t` on the
  right. The disc now has its `z`, `x` axes (it was the one figure without them). The figure is
  shorter by the space the loop took.

Captions changed for `ensembles` (the comb's name), `roof-hull` (rim to rim; the strip in front)
and `ensemble-dual` (the loop is gone). Not done: N5 (`tilings`, the quartic's two thin triangles)
and N6 (`entropy-roof`, upper branch unnamed), both non-blocking on accepted figures; the "pale
band" on the `roof-hull` map (N1, last sentence) could not be found in the round-2 PNGs and was
left. Checks: `preview.mjs` passes for the three figures; two runs of all five scripts give
byte-identical SVGs (`scratch/rebit-figures/md5-3a`, `md5-3b`); each PNG was looked at, light and
dark, with zooms of the strip in `scratch/rebit-figures/r3-rh-zoom-*.png`.

## Craft notes

The 3D picture (`figkit.Roof3D`) is an orthographic view of the lower convex hull of 720 samples
of the curve (Qhull, as `src/rebit/hull.py`), facets in painter's order; rulings and the flat face
are the exact chords and corners of the tiling data; hidden parts of the curve are dashed (a ray
test against the roof), hidden parts of rulings are not drawn. Lineage: the hairline ruled-surface
drawings of descriptive geometry (Hilbert and Cohn-Vossen's *Anschauliche Geometrie*), in the
house palette.

## The last three figures (fig-4, first showing; superseded in part by the next section)

`schur-discs`, `boson-matrix` and `cooling` read `runs/rebit/rb-schur/`, `runs/rebit/rb-bosons/` and
`runs/rebit/rb-analysis/` (not `core/pictures`), at the same measure and with the same `figkit`. They are
the printed siblings of `rebit/web/bosons.html` and `cooling.html`: the matrix is drawn with the page's
dots (area by its `dotFrac`, a paper-coloured hand for the sign, a tinted band along each diagonal), the
cooling band with the page's logarithmic length (full at density 1000). Colour meanings as above:
vermilion is the roof (the roof's mixture matrix, the roof line, the flat square); ink is the bosons,
the spreads and the atoms. `boson-matrix` is one figure with two panels and one caption: (a) says
why the bosons pay less, (b) how much less as `N` grows, for the same cost and state; (b) without (a)
is a number with no reason, so they are not split. What changed after looking (PNG, light and dark):
weight labels on the left of `schur-discs` were clipped and are now anchored outward; the "×" of the
product runs on to "⋯"; in `boson-matrix` a key for the hand (sign) was added and the "N = 3 and 4"
note moved off the curve; in `cooling` an arbitrary "between" mixture was cut from the tie row (it sat
next to the picked one and read as a second answer), the hot/cold arrow no longer collides with the
row below, and the `τ` labels were set at label size. Checks: each script asserts its data (see its
header); two runs give byte-identical SVGs (`scratch/rebit-figures-4/md5-a`, `md5-b`); the previews
were made with a copy of `preview.mjs` that keeps its temporary pages in `scratch/rebit-figures-4/`,
and pass the same renderer checks.

## Figures 4–6, critique r1: what changed

Critique: `reviews/critic-fig4-r1.md` (schur-discs 5/10, boson-matrix 7/10, cooling 7/10). The round-1
scripts, SVGs and PNGs are kept in `scratch/rebit-figures-5/r1/`. Every finding, in its order:

1. **Schur: the middle row reads as two stops.** The comb (which dropped most small arcs and scaled
   each row to its own maximum) is replaced by a continuous band, one logarithmic scale for both
   Poisson rows (rim = 1/100 of uniform, dotted circle = uniform, full length = 100 times uniform), so
   the two peaks' thin tails show all round the circle (the script asserts the thinnest tail is over
   1 pt). The near-rim first choice (modulus 0.92) is shown in a 6× enlargement above its disc, with
   clear paper between dot and rim (asserted > 5 pt), and labelled with its modulus; the rim choice of
   the bottom row is labelled `|γ₄| = 1` opposite it. At true size the gap (1.4 pt) is smaller than any
   readable dot, which is why an enlargement and not a smaller dot.
2. **Schur wording.** Heading: "rescaled choices: the same discs for every mixed m"; columns labelled
   `γ₂`, `γ₃`, `γ₄` one by one; the "×" signs are gone. Caption: free only for mixed states; the true
   discs never grow but need not shrink or nest (top row: one radius, moving centres). The centre of
   the second disc in the data is `m²` (unconjugated), as the critic found; the figure uses only the data.
3. **Legibility at the journal column.** All three figures are now drawn at `roofsfig.width("column")`
   (4.30 in = 309.6 pt), so sizes in the SVG are printed sizes. No text is under 7 pt (checked by
   listing every `font-size` in the three SVGs: 7, 7.5, 8, 8.5, 9). Subscripts, which `figkit.text`
   sets at 0.7 of the size, are raised to 7 pt in `schur-discs` by a local wrapper (`subtext`).
   `boson-matrix` says "roof 0" once, in the row heading.
4. **Boson: N = 48 touches the roof.** Panel (b) has an enlargement of the corner near `N = ∞`
   (`N ≥ 11`), where the last dot is labelled "N = 48: level −1/47" (the fraction recovered from the
   data) and sits more than 6 pt under the roof line (asserted). The connecting polyline is gone:
   dots only, with a short tie between the two members of a pair where both were computed (`N` up
   to 12); beyond 12 the data has even `N` only, and nothing is drawn between them.
5. **Boson: scale and sign.** Dot area is now proportional to the size of the entry on one scale for
   all six matrices (largest 6); the sign is solid (positive) or an open ring (negative), readable on
   every nonzero entry in both themes; the paper-coloured hands are gone. The main diagonal of each
   matrix is labelled with its values (exact, from `exact.json`), each one cell to the right of its
   dot, in a cell that is zero (asserted): 2, 0, 2; 3, 1/3, 1/3, 3; 6, 0, 2/3, 0, 6; and 1s for the
   mixture. This departs from the bosons page's `dotFrac` and hands, on purpose: print needs a scale
   that can be stated in one line.
6. **Cooling.** The empty slot is used: under the two end mixtures a segment joins them, with a ring
   where cooling's choice lies (computed in the script: 35.9 % of the way from the first end; the
   critic's figure reproduced) and a leader to that mixture, which stays under the coldest spread.
   The upper right quarter of the coldest spread is marked by an arc and its mass printed in bold
   (from the data's density: 0.479), repeated in bold at the matching atom below (the script asserts
   the two agree to three decimals). End weights are now set above and below their corners, so the
   two end discs' labels no longer meet at column width.

Checks: `preview.mjs` checks pass for the three figures (run from a copy,
`scratch/rebit-figures-5/preview.mjs`, that keeps its temporary pages in `scratch/rebit-figures-5/`);
two runs give byte-identical SVGs (`scratch/rebit-figures-5/md5-a`, `md5-b`); every PNG was looked at,
light and dark, at print width, and changed after looking (the end weights of `cooling` collided; the
`N = 48` label overlapped a dot; the enlargement first cut the `N = 10` dot at its edge; subscripts
were under 7 pt).
