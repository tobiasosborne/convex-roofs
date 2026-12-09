# Critique: "The roof on a circle", round 1 (Muse)

**Score: 7/10.** A handsome, exact plate in the house `series` dress, and the four
views are the right four facts. But they sit side by side rather than speaking to
each other, so the reader must do the matching the page should do. Good, not yet
extraordinary. I drove the built file in headless Chromium (dragged *m*, switched
costs, moved sliders, phone width in dark); my shots are in
`scratch/critic-web-roof/`.

The one idea, per view: **1** the roof *is* a surface — the tight skin under the
curve. **2** that surface is only chords and flat polygons. **3** at your *m*, two
or three pure states attain it. **4** a nonnegative polynomial proves nothing is
cheaper. That is a real argument in four pictures. Everything below is about
making the reader *see* that it is one argument.

## Findings, ranked

1. **The same atoms appear in all four views and are never identified as the
   same.** View 3 labels them in degrees (56°, 309°), view 4's axis is in
   multiples of π, views 1–2 do not label them at all. The reader must convert
   units and hunt. *Change:* one unit everywhere (fractions of π), and linked
   highlighting — touching or dragging near an atom marks that atom, its corner
   in 1–2 and its zero in 4 at the same instant, in the accent. This single link
   turns four plates into one instrument.
2. **The page opens on its hardest case.** Default: the generic quartic, *m*
   inside a flat triangle — the exceptional configuration, before the reader has
   met a plain chord. *Change:* open on cos²θ with *m* off-centre on a chord
   (the whole idea in one line), order the costs as a curriculum
   cos²θ → cos 3θ → cos 4θ → quartic → entropy, and give *m* a visible handle
   (a small ring) so the first drag is obvious.
3. ***f* itself is never drawn, and view 3 largely repeats view 2.** Both are a
   disc with *m*; meanwhile the cost exists only as a formula, nine sliders and a
   3D curve height. *Change:* merge the atoms and weights onto view 2's rim, and
   give the freed panel to the unwrapped graph of *f*(θ) with the supporting
   plane's values marked at the atoms. View 4 then reads as the subtraction the
   reader has just seen, instead of a new object from nowhere.
4. **The disc's orientation is stated only in the footer.** Horizontal is *z*,
   vertical is *x*, but the figures show just one "θ = 0" tick; every MSc reader
   will read the axes as *x* right, *y* up. *Change:* tiny `z →` and `x ↑` labels
   on the rim of views 2–3 and `m = z + ix` in the opening paragraph, not the
   colophon.
5. **View 2's colour and hatching mean things the caption never says.** Vermilion
   = the chord or face containing *m*; grey (slate-blue in dark) = other flat
   faces; dense hatching = chord families. Unstated, the grey looks like a second
   data series and the hatching like texture; at phone width it moirés into grey
   wash. *Change:* caption adds "red: the piece *m* is in"; halve the hatch
   density; draw other flat faces in `paper-2` only, no second hue.
6. **View 1 cannot be measured and two of its marks mislead.** No *f* scale
   anywhere; the label `f(θ)` sits under a corner atom, not on the curve; the
   dotted base ellipse is unexplained; the cylinder's vertical ruling competes
   with the roof's ruling; and free rotation (no reset) lets the reader lose
   θ = 0 for good — I did. *Change:* a small vertical *f* bar with min/max;
   label the curve mid-arc; drop the cylinder ruling to four seam lines; double-
   click or a "reset view" word restores the opening angle.
7. **Phone use is broken in one specific way.** Every `.fig`, including the
   non-interactive view 4, has `touch-action: none`, and each figure is nearly a
   screen tall: a thumb that lands on a figure cannot scroll the page. Also the
   phone readout hides the Mixture line (the core fact), and the sliders sit
   after all four views, so an edit's effect is off-screen. *Change:*
   `touch-action: pan-y` on view 4 and drag-by-handle on 2–3; keep Mixture in
   the sticky readout; move Coefficients above the views in a collapsed
   disclosure. (No sideways scroll anywhere — that part passes.)
8. **View 4's notation arrives before its meaning.** `y_W`, `e`, `q` are
   undefined until the footer; the vertical scale auto-fits with a single top
   tick (2.0, 2.5, 3.0 across costs), so heights silently rescale while
   dragging; at a pure *m* it degenerates to a spike scaled 0.020. *Change:*
   lock the scale per cost with a mid tick; caption the curve in words ("cost
   minus the plane that holds the roof up"); keep `= |q|²` for the footer; at
   |*m*| = 1 print "on the circle no proof is needed" instead of the spike.
9. **"Least" is asserted, never felt.** The readout's "bounds agree to 10⁻¹⁵"
   and the footer's method paragraph serve the author, not the reader. *Change:*
   show a rival — "the spread-out (Poisson) mixture costs 0.41" beside the roof's
   −0.99 — or one draggable rival atom. Method: one colophon sentence.
10. **Small exactness and rail faults.** At the rim the readout prints
    `m = 1.00 + 0.02i`, a state outside the disc as printed (rounding); print
    three decimals or "|m| = 1" there. The formula line merely restates the
    sliders — delete one of them. Sliders show no zero tick and no −1/+1 ends,
    and the 12 px thumbs are under touch size; after a slider move all examples
    correctly un-press, but nothing says "your cost" or offers a way back.

## The plain-words paragraph

Nearly right in tone and length, three gaps for an MSc physicist who has never
seen a roof: (a) *why* a circle — say the Bloch vector is confined to the
*x*–*z* plane because the amplitudes are real; (b) what a mixture is in the lab —
prepare the pure states with probabilities, average cost Σ *pᵢf*(θᵢ); (c) *m* is
used before it is defined. Fund all three by cutting the coordinate triple
"(cos θ, sin θ, f(θ))", which view 1 already shows. Add also, for the entropy
example, that *h*₂ is the binary entropy of the *Z* outcome.

## House design

Mostly exemplary: `series` tokens verbatim, no band, correct head zones, dark
genuinely inverting (I checked both). Two breaches of "one meaning per mark":
the accent also underlines the selected cost (make that ink; keep vermilion for
roof objects and the section numbers, where DESIGN allows it), and view 4's
beige fill vanishes in dark, so the figure's semantics change with the theme.
Cost changes and face crossings pop with no transition; a 0.32 s `step` morph
on cost change only would teach that the roof moves continuously.

## The three changes I would make first

1. **Link the atoms** across all four views, in one angular unit (finding 1).
2. **Open on cos²θ and a chord**, with a visible handle on *m* (finding 2).
3. **Merge views 2–3 and draw *f*(θ) flat** in the freed panel (finding 3).
