# rebit/web: the interactive pages of the rebit

## The roof on a circle (`roof.html`)

The page opens on `cos²θ` with `m` on a plain chord. Drag the ring around `m` in the disc (or
click/tap anywhere in it, or use the arrow keys), pick one of the five example costs of
`waves/wave-04-tasks/_numerics-spec.md` (in the order cos²θ, cos 3θ, cos 4θ, quartic, entropy), or edit
the cost's Fourier coefficients up to degree 4. Four plates move together: (1) the curve
`(cos θ, sin θ, f(θ))` and its lower convex hull, the roof, seen from below (drag to turn, double-click
or "Reset view" to come back); (2) the disc cut into chords and flat polygons, the piece under `m` in
the accent, and the cheapest mixture on its rim (dot area = probability, labelled with its angle);
(3) `f(θ)` unrolled, with the supporting plane `y(θ) = a + b₁ cos θ + b₂ sin θ` in the accent;
(4) `f − y`, on the same vertical scale, ≥ 0 and zero at the atoms. Angles are in multiples of π
everywhere; pointing at an atom in any plate lights it, in the accent, in all four.

| file | what |
|---|---|
| `roof.html` | the page source: markup and CSS (the `series` tokens, light and dark) |
| `js/roof.mjs` | all the mathematics: costs, the sampled lower hull, the exact roof at a point with its certificate, the rival eigenstate mixture |
| `js/app.mjs` | drawing (canvas for plate 1, SVG for 2–4) and interaction; no mathematics but formatting |
| `shots/` | the r2 screenshots (below) |
| `build.mjs` | writes the single file `print/out/artifacts/rebit-roof.html` |

**`roof.html` is not self-contained**: it loads `js/app.mjs` as a module and the fonts from
`../../design/fonts/web/`. Chromium refuses module scripts over `file://`, so open it through a
local server (`python3 -m http.server` from the repo root, then `/rebit/web/roof.html`), or open
the built file. **The built file is self-contained**: `node rebit/web/build.mjs` inlines
`roof.mjs` (verbatim but for the word `export`) and `app.mjs` as one module script, and every
house font as a WOFF2 subset (pyftsubset, `.venv/bin/pyftsubset`) in a `data:` URI; it fails if
any other external resource is left. About 290 KiB.

**Method.** (1) The lower hull of 360 samples of the curve, by gift-wrapping across hull edges
(every sample is a hull vertex; the hull triangulates the 360-gon). Triangles none of whose sides
join neighbouring samples are flat faces (coplanar neighbours merged: the square of `cos 4θ`); the
rest are thin pieces of ruled strips. (2) At `m`, Newton's method on the exact conditions, started
from the hull piece over `m`: two atoms on a chord (`g = f − y` and `g′` vanish at both, mean `m`)
or three atoms of a flat face. (3) A certificate for every answer: the ensemble's cost is an upper
bound; the witness `y`, lowered by the least value of `g` on the circle (2048-point grid, then
golden-section search at each grid minimum), is a lower bound. The colophon shows the gap, live. No
closed formula for a roof is used; if Newton fails, the sampled hull is shown with its (larger)
certified gap and the label "sampled hull only".

**Test.** `node --test test/rebit/web/roof.test.mjs` runs `js/roof.mjs` itself on the five costs at
the 577 spec points: every certificate gap < 1e-9 (observed ≤ 2e-14); agreement with
`runs/rebit/core/roof.csv` within 1e-6 (polynomials) and 1e-5 (entropy) (observed ≤ 1e-14 on
2026-12-09, r2); the rival mixture has mean `m` and never costs less than the roof (to 1e-12); the closed forms of `explore/rebit/rebit.md` §5 for `cos²θ` (`R = z²`) and the
entropy (`R = F(|x|)`), and `R = −1` at `m = 0` for `cos 3θ` and `cos 4θ`, all to ≤ 1e-10; and
that the built page inlines `roof.mjs` unchanged.

**Look.** `.venv/bin/python scratch/rebit-web/shoot2.py` renders the built page (system Chrome via
Playwright) into `rebit/web/shots/`: `open-{desk,phone}-{light,dark}.png` (the first screen at
1280×800 and 390×844) and `full-…` (the whole page); `cost-{sq,c3,c4,q4,ent}.png` (one state per
cost, desk, light); `rim.png` (m on the circle); `centre.png` (cos 4θ at m = 0); `linked-dark.png` (an atom pointed at, and the
rival shown). It reports console errors, outside requests and sideways scroll (none).
`scratch/rebit-web/probe2.py` drives the real pointer: hover links an atom in plates 2–4, the ring
drags `m`, a tap in the disc moves `m` on a touch phone, the figures are `touch-action: pan-y`.

## Critique r1: what changed

The critique is `reviews/critic-web-roof-r1.md` (Muse, 7/10). Every finding, in its order:

1. **Atoms linked, one unit.** All angles are in multiples of π (disc rim, atom labels, both strips'
   axes, plate 1's seams). Pointing at an atom (or near it) in any plate turns it to the accent in
   all four and drops a dotted guide through plates 3–4; pointing at any other angle marks that
   angle on the rim, on the 3D curve and in the strips, with `f` there.
2. **Opens on cos²θ, a chord**, at `m = 0.45 + 0.30i`; examples in the curriculum order, each with a
   two-word note of what its roof has ("chords only", "a flat triangle", …); `m` carries a ring, which
   is the drag handle.
3. **Plates 2 and 3 merged** (pieces and mixture on one disc); the freed plate draws `f(θ)` itself
   with the supporting plane in the accent and the gap between them shaded; plate 4 is that gap, on
   the *same* pixels per unit, so it reads as the subtraction just seen.
4. **Orientation**: a small `z →`, `x ↑` key in the disc's corner, quarter ticks labelled with θ, and
   `m = z + ix` in the opening paragraph.
5. **Colour and hatching** are said in the caption ("over each grey polygon flat; in red, the piece
   that m is in"); chord hatching halved (every 12th sample); other flat faces in `paper-2` only.
6. **Plate 1**: an `f` rule with min, max (and 0) beside the cylinder; `f(θ)` labelled mid-arc, clear
   of atoms and `m`; the floor ellipse labelled "disc of states"; the cylinder ruling cut to four
   seams labelled with θ; double-click, Home, or "Reset view" eases back to the opening angle.
7. **Phone**: figures are `touch-action: pan-y` (a thumb scrolls the page); only the ring around `m`
   (a 44 px handle) captures a drag; a tap in the disc moves `m`; plate 1 turns on a sideways drag.
   The sticky readout keeps State, Roof and Mixture; the coefficients sit above the plates in a
   collapsed "show" disclosure. On phone the disc comes first, then the 3D view.
8. **Plate 4's notation**: captioned in words; its label is "f − plane ≥ 0"; `|q|²` and Fejér–Riesz
   are in the footer only. The scale is locked per cost (room for the lowest plane met by states with
   |m| ≤ 0.75, capped at 1.25 ranges of f), shared with plate 3, with value ticks; steeper planes near
   the rim are clipped and the plate says "rises above this scale". At |m| = 1 plate 4 says "On the
   circle no proof is needed".
9. **"Least" felt**: the readout gives a rival, the mixture of the two eigenstates of `m` (the ends of
   the diameter through it), and how much more it costs; pointing at that line draws the diameter in
   the disc. I chose the eigenstate mixture over the critic's Poisson one because it is the mixture
   a physicist writes down first (the spectral decomposition of ρ). The method is now one sentence
   in the colophon, and the certified gap lives there ("at this m they agree to within 10⁻¹⁵").
10. **Rail**: three decimals, and at the rim "m = e^{i·0.31π}, pure"; the slider value column is gone
    (the formula line carries the numbers); sliders have a zero tick, −1/0/+1 ends, 18 px thumbs on
    30 px rows; editing a slider shows "your cost" in the list and says how to go back.

**Plain words**: rewritten to say why a circle (real amplitudes keep the Bloch vector in the x–z
plane), what a mixture is in the lab (prepare θᵢ with probability pᵢ; cost Σ pᵢ f(θᵢ)), and m = z + ix
before m is used; the coordinate triple is gone. The entropy's formula line says `h₂` is the binary
entropy of the Z outcome.

**House**: the selected cost is underlined in ink; the accent is kept for roof objects (the piece over
`m`, the plane, an atom pointed at) and the section numbers. The fills of plates 3–4 are ink at 7 %
in both themes, so they mean the same in dark.

**Not done, and why.** (a) Face crossings still change at once, without a morph: `m` follows the
finger, and a morph would make the answer lag the hand; the 0.32 s morph on a change of cost stays.
(b) On phone the rival line is hidden, to keep the sticky readout to two lines; it is in the desk
rail. (c) Slider thumbs are 18 px, under the 44 px touch guideline, but each row is 30 px tall and
the whole track is the hit area. (d) On touch, plate 1 does not tilt (a vertical drag scrolls the page).

## Before publication

A stranger's pass over the built page (five costs; centre, inside, |m| = 0.9997, rim; desk and phone,
light and dark) found and fixed these, and nothing was redesigned:

1. **The rival line said two numbers with no relation** ("instead costs 0.6923, 0.4898 more"). It is
   now one sentence: "Mixing the two eigenstates of *m* instead costs 0.6923, which is 0.4898 more than
   the roof." (or "…, the same as the roof." when they agree to four decimals; at m = 0, "|0⟩ and |1⟩
   equally").
2. **"pure" near the rim.** The State line said "m = e^{i·φ}, pure" for |m| ≥ 0.9995, while the mixture
   line said "two pure states" there. "pure" now appears exactly when m is on the circle; between 0.9995
   and 1 it reads "m = 0.9997 e^{i·φ}" (three-decimal Cartesian form showed "1.000 + 0.000i").
3. **cos 4θ at the centre** was reported as "two pure states, on a chord" with only the diagonal in red:
   the solver returns two opposite corners of the flat square. When the two atoms are opposite corners
   of a flat face with four or more corners, the page now shows the face and says "a flat face with 4
   corners; many mixtures tie" (`corners()` in `app.mjs`; presentation only, the roof is unchanged).
4. **Plate 4 on the rim** lost its "0" axis label (skipped for an atom whose own label is not drawn there).
5. The colophon's "the plane lowered by the least value of f minus it bounds it" now reads "the plane,
   lowered by the least value of f − plane, bounds it"; "m" is italic in "none needed: m is pure".
6. The page `<title>` is "Roof on a circle" (the single-file checker's rule 2 asks for 2–4 words; the
   heading is unchanged).

Checks (2026-12-09): `node --test test/rebit/web/roof.test.mjs` 9/9;
`node print/check/single.mjs print/out/artifacts/rebit-roof.html` rules 1–9 hold;
`.venv/bin/python scratch/rebit-web/check-r2fix.py` reads every readout for the five costs at eight
states (centre, inside, near the rim, rim) and checks the rival's form and its difference (= rival −
roof to 1.5·10⁻⁴), "pure" ⇔ no mixture, and no NaN: 0 problems; `shoot2.py` and `probe2.py`: no
console errors, no outside requests, no sideways scroll, hover/drag/tap still work.

Status: r2 with the fixes above, not yet reviewed by a critic of another provider.
