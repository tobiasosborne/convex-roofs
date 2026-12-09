# Captions of the rebit figures (wave 4, third showing, after critique r2)

Set in the HTML under each picture (DESIGN.md §7). Order: as listed. Each caption says first what
to see, then what the marks are. Every drawn number comes from `runs/rebit/core/pictures/<cost>.json`
or is computed by the figure's script from `src/rebit/` (see each script's header). Every disc is
the complex plane of `m = z + ix`: `z` to the right, `x` up, `θ = 0` at the right-hand end of the
`z` axis, `θ` increasing anticlockwise. Critiques: `reviews/critic-fig-r1.md`, `reviews/critic-fig-r2.md`; the
round-3 changes (`ensembles`, `roof-hull`, `ensemble-dual`) are not yet reviewed.

**ensembles.** The same state can be mixed from pure states in many ways. Three copies of the disc,
each with the state `m = 0.35 + 0.2i` (ring). Left: two pure states (dots) on a chord through `m`.
Middle: three pure states round `m`. Right: a continuous spread of pure states over the whole
circle, drawn as a comb (named "density") whose length is the density. The printed numbers are the weights; in each
picture they add up to 1 and their weighted mean is `m`. The roof will ask which way of mixing is
cheapest.

**roof-hull.** The roof is the surface spanned by the curve, seen from below: everywhere it is held
up by planes that stay under the curve. Left: the curve `(cos θ, sin θ, cos 3θ)` (black) and the
roof (vermilion), seen from below at a low angle. It has three ruled pieces, each made of straight
segments (a few are drawn), and one flat triangle at height −1 whose corners (dots) are the three
lowest points of the curve. A strip of one plane under the curve (grey) touches the roof along the
chord `z = 0.7` (black), which runs from rim to rim; seen from below, the strip lies in front of the
roof and hides it. Where the roof hides the curve the line is dashed. Right: the same roof
from straight above, as a map of the disc: the same segments, the triangle and the chord
`z = 0.7`; the arrow is the direction of the view on the left.

**tilings.** Each cost cuts the disc differently, into chords and flat polygons. Five costs at one
scale, each named under its disc, and a key (bottom right) with the axes. Over each vermilion
chord the roof is straight: a state on it is best mixed from the chord's two ends. Over each
outlined polygon the roof is flat, and no chords are needed: a state inside is best mixed from its
corners (dots), which lie on the circle. `cos²θ`: chords `z = const`, no flat piece. `cos 3θ`:
one flat triangle. `cos 4θ`: one flat square. The quartic: two flat triangles. The entropy cost:
chords `x = const`. About a tenth of the chords are drawn, evenly spaced.

**ensemble-dual.** The best mixture is certified by a polynomial that touches zero exactly at its
pure states. Left: the state `m = 0.35 + 0.2i` (ring) of the quartic cost, in the flat triangle of
its roof, and its best ensemble: the triangle's three corners (small rings, weights printed).
Right: the cost minus the supporting plane, `t = f − y − e`, against `θ` (blue). It is never
negative (it is `|q|²` for a polynomial `q` of degree 4), and its three zeros are the three atoms,
each with its weight.

**entropy-roof.** For the entropy cost the roof depends on `x` alone. Left: the disc cut into level
chords `x = const`; one of them, joining `θ` and `π − θ` (two pure states with the same cost), in
black. Right, at the same height `x` as each chord: a bar whose length is the roof along that
chord; the bars' ends trace the profile `F(|x|) = h₂((1 + √(1 − x²))/2)`, 0 at `x = 0` and 1 at
`x = ±1`. Rings: the five states of the data, on the disc and at their roof value; the two with the
same `x` and different `z` have the same roof. Read for two qubits, the real states on
span{|00⟩, |11⟩}, `|x|` is the concurrence and `F` is Wootters' formula for the entanglement of
formation.
