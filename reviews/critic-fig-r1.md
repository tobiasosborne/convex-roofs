# Critique of the first four rebit figures, round 1

I viewed all eight light and dark PNGs, plus zoomed and print-size grey copies in
`scratch/critic-fig/`. The set is one handsome family, but two figures ask the caption to
prove what the eye cannot see, and the 3D view fights the word "roof" throughout.

## Scores

| Figure | Score | One idea, and whether it lands |
|---|---|---|
| `roof-hull` | 5/10 | A membrane under a curve, its shadow the tiling. Membrane lands; "under" and "lower" do not. |
| `tilings` | 7/10 | Five costs cut the disc five ways. Lands at a glance; detail then obstructs. |
| `ensemble-dual` | 5/10 | The dual touches zero exactly at the atoms. Best idea here; the touching is hidden. |
| `entropy-roof` | 4/10 | The roof depends on `\|x\|` alone. A 3D surface is the worst way to show one variable. |

## Findings, ranked

**1. From above inverts the roof. Reject it as the main view.** `roof-hull`,
`entropy-roof`. The brief asked for the surface seen from below, where a support touches a
convex roof. From above, high rims hide the low middle and both read as saddle, tent or
leaf, so the eye sees a hill where the maths has a lower hull. The gain, a shadow disc
underneath, is layout, not idea. Change: low side view from below, shadow disc beside the
surface at the same bearing, one supporting plane touching along one chord. Keep the top
view only as a small locator.

**2. The dual never visibly touches zero.** `ensemble-dual`, both panels. Each blue minimum
stops inside a large dot, above the axis (see my zoom), so the eye reads "near zero". The
caption then asserts the exact touching the figure exists to show. In dark mode the dots
become white discs that punch holes in the curve. Change: draw the curve over small open
atom rings, on a firm zero line, with one minimum kissing it in full view.

**3. No figure gives a compass.** All four. No `z`/`x` axes on any disc, no `θ = 0` on any
circle, no height scale on either surface, no cost named in `roof-hull`. So in `tilings`,
`z = const` for `cos²θ` and `x = const` for entropy differ only by an unexplained rotation.
In `entropy-roof`, "`F = 0` on the `z` axis" labels an axis drawn nowhere. Change: one
small compass per disc, a `θ = 0` tick per circle, one valued height tick per surface, the
cost named inside every figure.

**4. Rulings are dense enough to become false shading.** `roof-hull`, `tilings`,
`entropy-roof`. Chords bunch and merge into dark bands, so density looks like data, against
"no colour that carries no meaning". At 126 mm print size my copies show hairlines merging
or vanishing. Change: about a quarter of the present chords, heavier and even, each one
followable rim to rim.

**5. `entropy-roof` is redundant and buries its result.** It repeats the `roof-hull`
construction and the fifth tiling, but never draws its new content, the profile `F(|x|)`.
Its striping even suggests variation along `z`, which is false. The caption's entanglement
of formation reading is shown by no mark. Change: cut the surface; draw `F` against `|x|`,
0 to 1, beside a small disc with one pair `θ`, `π − θ` joined by one chord.

**6. `roof-hull` opens with the hardest case and mislabels its centre.** The unnamed
quartic is the least legible cost for a first picture. "roof" sits on the one clear flat
triangle, so only that piece may be read as the roof; the caption's second triangle cannot
be counted, and the dashed hidden curve is an orphan fragment like stitching. Change: open
with `cos 3θ` (one flat triangle), label the whole surface at its edge, and name the flat
face as such.

**7. In `tilings`, flat and ruled differ only by tint.** Corner dots promised by the
caption are about a pixel at print size, so "corners on the circle" is invisible; in grey
or weak colour vision the two regions are hard to separate. "a quartic" also gives no
formula a reader could check. Change: ink corner dots at atom size, flat faces left
untinted so flat reads as "no chords needed", and every cost named by formula.

**8. The panels of `ensemble-dual` cannot be matched.** With no `θ = 0`, no direction of
increasing `θ` and no shared ticks, no atom on the left can be tied to a zero on the right.
Weights 0.17 + 0.46 + 0.36 = 0.99, which an MSc reader will check, and dot area encodes
weight a second, weaker time beside the printed number. Change: equal dots, weights summing
to 1.00, shared angle ticks and a curved `θ` arrow on the circle.

**9. Captions name marks well but overclaim.** `CAPTIONS.md` meets DESIGN §7 on what marks
are, but says less about what to see first, and asserts the invisible in three places: two
triangles, exact touching, entanglement of formation. Change: lead with the one thing to
see, then the marks, and cut sentences the picture cannot support alone.

**10. Dark mode passes but turns muddy.** Roofs go brown, the `roof-hull` flat face
near-black, and the vermilion word "roof" sits on brown at low contrast. The fixed-light
shading is in effect the banned gradient, doing work the view angle should do. Change:
after the view change, use at most two or three flat tones and check every in-figure word
against its local ground in both modes.

**11. The set lacks a first picture.** Order now: hard 3D surface, five tilings, ensemble
with dual, application. Nothing first sets up disc, pure rim, one `m` built from rim
points, and cost as height over the rim; the figure that nearly does this arrives third,
overloaded. Change: a simple ensemble figure first, then surface, then tilings, then the
dual as the reason that ensemble is best.

## The three changes to make first

1. Re-shoot both roofs from below at a low side angle, one supporting plane and one chord
   picked out, shadow discs beside their surfaces at the same bearing.
2. Make the touching in `ensemble-dual` visible: curve over small open rings, firm zero
   line, shared `θ = 0`, weights summing to 1.00.
3. Replace the `entropy-roof` surface with the `F(|x|)` profile and one level-chord pair,
   and spend the saved space on a true first figure: disc, rim, one `m`, its rim points.
