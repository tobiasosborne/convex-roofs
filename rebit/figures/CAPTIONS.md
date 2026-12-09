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

## The last three figures (wave 4, fig-4; revised after critique r1, not yet re-reviewed)

Numbers drawn come from `runs/rebit/rb-schur/nested-discs.json`, `runs/rebit/rb-bosons/exact.json`
and `levels.json`, and `runs/rebit/rb-analysis/cooling.json`; what each script computes itself, and
checks against those files, is in its header.

**schur-discs.** Every way of mixing one mixed state is a list of points, each free in its own disc,
and the discs are the same for every mixed state (a pure state has one ensemble and no free choice).
Each row is one ensemble of `m = 0.35 + 0.2i` (ring), on the left as it sits on the circle: a
continuous spread drawn as a band outward from the circle whose length is the logarithm of the
density (one scale for both rows: the rim is 1/100 of the uniform density, the dotted circle the
uniform density, the band's full length 100 times it), or pure states (dots) with their weights. To
its right, its next choices `γ₂`, `γ₃`, `γ₄`, each rescaled to a point of a unit disc (`γ₁ = m` is
fixed by the state). Top: the Poisson spread, the place where a Brownian path from `m` first meets
the circle, is the centre of every disc. Middle: two narrow Poisson peaks; the band shows their thin
tails all round the circle. Its first choice lies near the rim but inside it (enlarged, with its
modulus), and since the spread covers the whole circle no choice ever reaches the rim. Bottom: four
pure states; the fourth choice lies on the rim, and a choice on the rim ends the list: the ensemble
has exactly four pure states. (Each disc is the true disc of possible next moments, rescaled to one
size. The true discs never grow, but they need not shrink or lie inside one another: in the top row
they keep one radius and move their centres.)

**boson-matrix.** Bosons pay less than any mixture of condensates because their matrix need not be
constant along its diagonals; with more bosons the advantage fades. The cost is `cos²θ` (on the
bosons, `Z⊗Z` averaged over pairs) at the state `m = 0`. (a) Each matrix is an `N`-boson state
written in a basis suited to the circle and rescaled (the matrix `G` of the bosons page). A dot's
area is proportional to the size of its entry, solid if positive, an open ring if negative; a pale
band joins the dots along each diagonal; the values of the main diagonal are printed beside its dots.
Below, in vermilion, the cheapest mixture of condensates, the roof's mixture: every diagonal is one
straight stripe (the main one all 1), and its cost is the roof, 0. Above, in black, the bosons'
cheapest state: its odd diagonals are zero too, but along the main diagonal the entries change
(`N = 3`: 3, 1/3, 1/3, 3; at even `N` whole rows vanish), and its cost, the level, is below the
roof. (b) The level against `1/N` (`N` along the top; infinitely many bosons at the left edge):
−1 at `N = 2`, rising in pairs (`N = 3` and 4 share one level, joined by a short line, as do 5 and 6,
…) toward the roof, the vermilion line. Dots are the computed levels (every `N` to 12, then 16, 20,
24, 32, 48). The corner near the roof is enlarged: every level, the last included, stays below it.

**cooling.** Reward every mixture a little for spreading out, then take the reward away: the
cheapest spread gathers onto the roof's corners, and where many mixtures tie for the roof the
cooling picks one. The cost is `cos 4θ`, the state `m = 0.35 + 0.2i` (ring) lies in the flat square
of its roof (vermilion). Top: the cheapest spread at four temperatures `τ`, drawn as a band outward
from the circle whose length grows with the logarithm of the density (the scale of the cooling
page). Hot, it covers the whole circle; cold, it is four narrow peaks at the corners. The probability
in the upper right quarter of the coldest spread (marked by an arc) is printed in bold; it is the
same number as the bold weight of the upper right corner below. Bottom: at `τ = 0` the mixtures of
the four corners with mean `m` all cost the roof, −1. They form a segment, drawn under the first two
discs, whose ends are the two three-corner mixtures shown above it. Cooling ends at one point of the
segment (the ring on it, its position printed); the leader takes it to that mixture, drawn under the
coldest spread: it weights each corner as an independent choice of left/right and up/down. The
coldest spread holds these weights in its four quarters to within 0.001.
