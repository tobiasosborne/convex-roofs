# Captions of the rebit figures (wave 4, first showing)

Set in the HTML under each picture (DESIGN.md §7). Not yet reviewed by a critic. Every number
drawn comes from `runs/rebit/core/pictures/<cost>.json`; the pictures draw the plane of states
with `m = z + ix` as a complex number (z to the right, x up), as the interactive page does.

**roof-hull.** The roof of a cost as a surface. The black line is the curve (cos θ, sin θ, f(θ))
for the quartic cost `q4` of the numerics; the shaded surface spanning it is its lower convex
hull, the roof: straight rulings (every sixth exact chord is drawn) and two flat triangles, edged
in vermilion. Where the roof hides the curve the line is dashed. Below, its shadow on the disc of
states: the same chords and the two triangles, whose corners (thin verticals) stand on the circle.
The roof is flat over a triangle because the cost of mixing its three corners is a plane there.

**tilings.** How the roof cuts the disc, for the five example costs at one scale. Each thin line
is a chord over which the roof is straight: a state on it is best made from the chord's two
ends. Each tinted polygon is a flat piece of the roof, with corners on the circle (dots): a state
inside is best made from its corners, and the roof there is a plane. cos²θ: parallel chords z =
const and no flat piece. cos 3θ: one flat triangle. cos 4θ: one flat square. The quartic: two
flat triangles. The entropy cost: parallel chords x = const. One chord in three is drawn.

**ensemble-dual.** Why the ensemble is optimal. Left: the state m = 0.35 + 0.2i (ring) in the flat
triangle of the quartic's roof that contains it, and its optimal ensemble: three pure states on
the circle (dot area proportional to weight, weight printed) joined to m. The blue line is the
dual polynomial t = f − y − e, the cost minus the witness plane, drawn round the circle at height
proportional to t: it never goes inside the circle and touches it exactly at the three atoms.
Right: the same t over the angle θ; it is |q|² for a polynomial q of degree 4, so it is never
negative, and its zeros are the atoms (t at the atoms ≤ 4.4e-16).

**entropy-roof.** The entropy of a Z measurement as a cost on the circle, h₂((1 + cos θ)/2) (the
black line), and its roof. The rulings are level chords x = const joining θ and π − θ, which have
the same cost, so the roof is a function of |x| alone, F(|x|) = h₂((1 + √(1 − x²))/2), zero on
the z axis and 1 at x = ±1. Read as two qubits: the real states on span{|00⟩, |11⟩}, and F is
their entanglement of formation. Below, the disc cut into the same parallel chords.
