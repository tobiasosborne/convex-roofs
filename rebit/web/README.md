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
cost, desk, light); `rim.png` (m on the circle); `centre.png` (cos 4θ at m = 0); `corner.png` (cos 4θ at 0.7 + 0.7i, r3); `linked-dark.png` (an atom pointed at, and the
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

## Bosons on a circle (`bosons.html`)

The second page (task `waves/wave-04-tasks/web-bosons.md`; statements from `nodes/rb-bosons.md`,
reviewed round 1: accept). One idea, in the lede: *a mixture of condensates is a matrix that is constant
along its diagonals; the bosons can do better exactly because they are allowed matrices that are not.*
The reader picks a cost (the five examples, or the coefficients up to degree 4), drags `m` in a small
disc in the rail (the roof's cheapest mixture drawn on its rim, as on page 1), and chooses `N` from 2 (or
the cost's degree) to 24. It opens on cos²θ, `N = 8`, `m = 1/2`: there the bosons' matrix is real and of
rank one, the mixture's is the stripes cos(dπ/3).

1. **Two matrices, one state.** `G` of the bosons' cheapest state (ink) beside the Toeplitz matrix of the
   cheapest mixture of condensates (accent), both as dots: area the size of the entry (proportional up
   to 1, then logarithmically slower, so the corners of `G`, up to ~10⁶ at `N = 24`, stay in their cell),
   a paper-coloured hand for the phase. Each diagonal is drawn as one translucent band as wide as the
   dots it joins: a matrix constant along its diagonals is straight stripes, any other is beads on a
   string. Pointing at (or tapping) an entry lights its diagonal in both and reads both values.
2. **The level rises to the roof.** `L_N` at `m` for every `N`, against `1/N` (infinitely many bosons at
   the left edge), the roof as a red line. The vertical scale is fixed per cost and state (the roof down
   past the level at the third `N`); the few lower levels of the smallest `N` sit on the floor as
   triangles labelled with their values. Clicking a dot chooses its `N`.
3. **The checkerboard.** cos²θ (`Z⊗Z`) at `m = 0` for the current `N`: its `G` (zeros at odd indices)
   and, beside it, how many bosons read 1 under `Z`: exactly half (even `N`), against the binomial
   spread of the roof's mixture (condensates at ±π/2). "Show in plate 1" puts that state in plate 1.

| file | what |
|---|---|
| `bosons.html` | the page source: markup and CSS (the same `series` tokens as `roof.html`, light and dark) |
| `js/bosons.mjs` | the mathematics of the bosons: cost operators, the level by a semidefinite programme with its certificate, `G`, the Toeplitz matrix |
| `js/bosons-costs.mjs` | which `N`-boson operator each example cost uses (those of `runs/rebit/rb-bosons/levels.json`) |
| `js/bosons-app.mjs` | drawing (canvas for the matrices, SVG for the rest) and interaction; no mathematics but formatting |
| `js/roof.mjs` | shared with page 1: the roof and its cheapest mixture |

**Method** (all in `js/bosons.mjs`, no library). Everything is real in the computational occupation basis
`|b⟩` (b bosons in `|1⟩`): the one-body means `Z̄ = dΓ(Z)/N`, `X̄ = dΓ(X)/N` and the cost operator `H_N`
are real symmetric `(N+1)×(N+1)` matrices, and for a real `H_N` a real minimiser exists (average with the
conjugate), whose `⟨Y⟩` is then zero. The level is `min ⟨H_N, Γ⟩` over `Γ ⪰ 0`, `Tr Γ = 1`, `⟨Z̄⟩ = z`,
`⟨X̄⟩ = x`, solved by a primal–dual interior-point method (HKM direction, Mehrotra corrector; Cholesky and
Jacobi eigenvalues written out; it keeps the best iterate, since residuals stall near 10⁻¹¹). Each answer
has a certificate: the dual fields give the lower bound `λ_min(H − y_z Z̄ − y_x X̄) + y_z z + y_x x`; the
primal, clipped to a state and mixed with one condensate to restore its mean exactly, gives an upper
bound; the colophon shows their distance live. On the rim the condensate is returned directly. `G =
D⁻¹ W Γ W† D⁻¹` with `W` the change to circular occupations (`|±⟩ = (|0⟩ ± i|1⟩)/√2`, the coefficient
polynomial of Statement 4 of `rb-bosons`). Cost operators: cos²θ is `Z⊗Z` averaged over pairs (bo-gap's);
the other polynomials and every edited cost use the harmonic extension (Statement 3: frequency `d` read
off diagonal `d` of `G` alone, built in circular occupations and turned real); the entropy is the yield
`M_N` of Statement 9. **No closed formula for a level is used**; the closed forms are only compared in
the test. Speed: a few ms per level at `N = 8`, about 40 ms at `N = 24`; the level at the chosen `N` is
computed at once, the other `N` a few per frame; levels are remembered per (cost, `N`, `m`).

**Build.** `node rebit/web/build.mjs bosons` writes `print/out/artifacts/rebit-bosons.html` (about
300 KiB): `roof.mjs`, `bosons.mjs`, `bosons-costs.mjs` verbatim but for the word `export`, then
`bosons-app.mjs` without its import lines, and the fonts as for page 1. `node rebit/web/build.mjs roof`
builds page 1 alone, with no argument both; page 1's output is byte-identical to the build before the
second page was added (checked by running the old `build.mjs` on the same sources, 2026-12-09).
`node print/check/single.mjs print/out/artifacts/rebit-bosons.html`: rules 1–9 hold.

**Test.** `node --test test/rebit/web/bosons.test.mjs` (about 30 s), on the page's own modules:
(1) 9005 levels of `runs/rebit/rb-bosons/levels.json` (the full grid at `N = 2, 3, 4, 6`, the seven
sample points at every other `N ≤ 24`), within 2·10⁻⁷ of the data, each with its own certificate below
10⁻⁸ (observed on 2026-12-09: largest difference 4.0·10⁻⁸, largest certificate 6.4·10⁻⁹), and the data's
roof column against `roof.mjs`; (2) Statement 1 both ways: the `G` of a three-atom mixture is its
Toeplitz matrix (`N` up to 24), and `2^N Γ` is `exact.json`'s printed matrices (`N = 2, 3, 4`);
(3) Statement 4: the page's minimiser at cos²θ, `m = 0` is `exact.json`'s checkerboard for `N = 2, 3,
4`, and for every `N ≤ 24` the level is −1/(N−1) (even) or −1/N (odd) with the stated zero pattern; the
roof's moments are `exact.json`'s; (4) each operator's value on a condensate is `f(θ)` (37 angles), the
harmonic cos kθ at `N = k`, `m = 0` has level −2^{k−1}, and levels rise with `N` and stay below the roof;
(5) the circular basis is unitary; (6) the built page inlines the three maths modules verbatim. The
harmonic operator was also compared once, at `N = 4`, with the average of `(Z + iX)^{⊗d}` over `d`-sets
built in the full tensor product (`scratch/rebit-web-bosons/harm.py`, which also re-solves four levels
with cvxpy/Clarabel): equal to print precision.

A bug the data caught: the first stopping rule of the interior-point method gave up after five
non-improving steps from the infeasible start, and returned levels 0.8 too high at some quartic states
(their certificates were wide too, so the page would have said so); the test against `levels.json`
failed, cvxpy confirmed the data, and the rule now waits until the residuals are below 10⁻⁷.

**Look.** `.venv/bin/python scratch/rebit-web-bosons/shoot.py` writes `shots/bosons-open-{desk,phone}-
{light,dark}.png` (first screen at 1280×800 and 390×844), `bosons-full-…` (whole page) and
`bosons-cost-{sq,c3,c4,q4,ent}.png` (one state per cost, desk, light; the c3 shot with an entry pointed
at); it reports no console errors, no outside requests, no sideways scroll. What the shots changed:
dots smaller and the diagonals drawn as bands (the first version, threads under large dots, did not
show "constant along diagonals" at a glance); opening at `m = 1/2` instead of a complex `m` (real
entries, a rank-one `G` against stripes); the levels' scale fixed per cost and state with the lowest
levels on the floor (with the full range, the large-`N` levels were crushed against the roof for
cos 3θ and cos 4θ); labels of plate 3 kept inside their box.

Status: first version, not yet seen by a critic of another provider.

## Critique r2: what changed

The critique is `reviews/critic-web-roof-r2.md` (Muse, 8/10); only its two blocking findings were
done, and nothing else.

1. **Every point where the plane touches f is marked.** `contacts()` in `js/roof.mjs` finds all of
   them (every local minimum of f − plane within 10⁻⁷ of the range of f, by the grid and golden-section
   search of the certificate); those the mixture leaves unused are hollow dots, with their angle, in all
   four plates. The captions of plates 2–4 then say the truth: the plane "touches f at four points, all
   the dots; the mixture shown uses the filled ones", plate 4 is "zero at every dot, filled or hollow",
   and "many mixtures tie" is said (here and in the readout) only when it is true: four or more contacts
   with *m* strictly inside their polygon (cos 3θ at *m* = 0.5, on an edge of its triangle, touches at
   three points and has one cheapest mixture). Where nothing is unused, the old captions stand.
   Shots: `centre.png` (cos 4θ at 0) and the new `corner.png` (cos 4θ at 0.7 + 0.7i).
2. **A click or tap outside the disc (radius > 1) is ignored**: *m* stays where it was. A drag of the
   ring past the rim still clamps to it.

Checks (2026-12-09): `node --test test/rebit/web/roof.test.mjs` 10/10 (new: every atom is a contact at
every spec point inside the disc; cos 4θ at 0 touches at exactly 0.25π, 0.75π, 1.25π, 1.75π while the
mixture uses fewer; cos 3θ at 0.5 at three points); `node print/check/single.mjs
print/out/artifacts/rebit-roof.html` rules 1–9 hold; `.venv/bin/python scratch/rebit-web/probe3.py`
(desk and touch phone: four presses outside the disc leave *m*, one inside moves it, the ring clamps;
the captions at cos 4θ / 0, cos²θ, cos 3θ / 0.5): 0 problems; `.venv/bin/python
scratch/rebit-web/shoot3.py` retook every shot in `shots/` (no console errors, outside requests or
sideways scroll). Status: r3, the critic's two blocks done; not reviewed again.
