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

## Cooling (`cooling.html`)

The third page (task `waves/wave-04-tasks/web-cooling.md`; statements from `nodes/rb-analysis.md`,
Statements 2–5, **accepted** (review r1, minors applied), which the page says under its title and in its
colophon; round 1 of the page said "draft", see "Cooling, critique r1" below).
One idea, in the lede: *give every way of mixing a small entropy bonus and the cheapest one becomes a smooth
spread; cool it and the spread gathers onto the roof's atoms, and where many mixtures tie, the temperature
picks one.* The reader picks a cost (the five examples, and a sixth, "unequal wells", the node's own check
`sin²2θ (1 + 0.6 cos 2θ)`, because no example has a tie between wells of different widths), drags `m` in
plate 1 (clamped to |m| ≤ 0.95: on the rim no spread exists; a click outside the disc is ignored), and sets
the temperature `τ` from 10 to 10⁻⁴ on a logarithmic slider, by "Cool slowly" / "Heat" (about five seconds;
at once under `prefers-reduced-motion`), or by pointing in plates 3–4. It opens on cos²θ, `m = 0.35 + 0.2i`
(the node's data), `τ = 0.032`: two bumps on a chord.

1. **The spread on the circle**: the density drawn outward from the rim (length `log(1 + p)` on a fixed
   scale, so the uniform spread is a thin ring and cold peaks are spikes); the contacts of the roof's plane
   as red dots sized by the weight cooling selects (hollow if it selects none); the roof's piece under `m`
   (chord or polygon) in red, as on page 1.
2. **Unrolled**: the density against θ (1 = uniform), the contacts marked, and dotted the von Mises law
   with the same mean, what every cost gives when very hot.
3. **The price comes down to the roof**: price − roof and average cost − roof against τ (both axes
   logarithmic, hot at the left), with the node's leading terms `½τ log(1/τ) + τ Σ w log(w/A)` as a pale
   dashed band; the current τ marked.
4. **Which atoms survive**: the probability near each contact (every angle goes to the nearest contact)
   against τ; at the cold end (τ = 0) the selected weights as red dots and, where the roof ties, the range
   of each weight over all cheapest mixtures as a pale bar. Pointing at a dot or a line lights that contact
   in plates 1, 2 and 4.

| file | what |
|---|---|
| `cooling.html` | the page source: markup and CSS (the `series` tokens, light and dark, as pages 1–2) |
| `js/cooling.mjs` | the mathematics: the Gibbs fit, the cold limit and its weights, the von Mises law, the sixth cost |
| `js/cooling-app.mjs` | drawing (SVG) and interaction; no mathematics but formatting |
| `js/roof.mjs` | shared with page 1: the roof, its plane, its contacts |

**Method** (all in `js/cooling.mjs`). The cheapest spread at τ is `p = exp((a + b·u − f)/τ)` relative to
dθ/2π; `K = b/τ` minimises `log ∫ e^{K·u − f/τ} dν − K·m` (gradient `E u − m`, Hessian `Cov u`), found by
damped Newton with the exponent shifted by its maximum, integrals by the trapezoid rule on 8192 angles (4096,
to tolerance 10⁻⁹, for the 41 temperatures of plates 3–4); `a = −τ log Z`, price `a + b·m`. The cold limit:
the roof's plane at `m` (`roofAt`), its contacts (`contacts`, 10⁻⁷), the well widths `A_j = (2π g_j″)^{−1/2}`
with `g = f − plane`; if the contacts exceed what a mixture needs and `m` is strictly inside their polygon,
the selected weights are `w_j ∝ A_j e^{λ·u_j}` with mean `m` (Newton on λ, the discrete twin of the fit),
otherwise the roof's own mixture; the ranges of weights over all cheapest mixtures come from the triangles
of corners that contain `m`. The rule needs quadratic wells: where a contact's `g″` is outside
(10⁻⁶, 10⁶), e.g. the entropy on the z axis, the leading terms are not drawn. Speed: about 10 ms for a new
`m` (the 41-temperature sweep), under 1 ms for a new τ.

**Build.** `node rebit/web/build.mjs cooling` writes `print/out/artifacts/rebit-cooling.html` (about
294 KiB): `roof.mjs` and `cooling.mjs` verbatim but for the word `export` (and `cooling.mjs`'s import line:
the page entry's `bare` list), then `cooling-app.mjs` without its import lines, fonts as before. Pages 1 and 2
build byte-identically with the old and the new `build.mjs` (checked 2026-12-09 by
`node scratch/rebit-web-cooling/samebuild.mjs` and an old-build copy, into `scratch/`, without touching
their outputs). `node print/check/single.mjs print/out/artifacts/rebit-cooling.html`: rules 1–9 hold.

**Test.** `node --test test/rebit/web/cooling.test.mjs` (about 3 s), on the page's own modules: (1)
`runs/rebit/rb-analysis/cooling.json`, five costs × twelve temperatures: intercept, slope, price, average
cost within 10⁻⁹, relative entropy 10⁻⁸, density at 720 angles 10⁻⁸ relative (observed 2026-12-09: 5.6·10⁻¹¹,
1.9·10⁻¹⁰, 2.4·10⁻¹¹, 3.0·10⁻¹¹, 6.9·10⁻¹⁰, 1.9·10⁻⁹; the entropy cost is the largest, its kink at θ = 0, π);
(2) `runs/rebit/core/roof.csv`, 2645 points with |m| < 1: roof ≤ 9·10⁻¹⁵, unique cold weights = the data's
atoms ≤ 3.4·10⁻¹³, and at the 369 ties the data's mixture inside the page's ranges; (3)
`runs/rebit/rb-analysis/checks.json`: the square's corner masses at τ = 10⁻⁴ (10⁻⁶) and the node's product
formula ¼(1 + s√2 z)(1 + t√2 x) for the selected weights, the unequal wells (narrow pair 1/3), the von Mises
`k`, the corrected price of cos 4θ at the centre; (4) the statements on the page's functions: price and
average cost fall and relative entropy rises along the sweep; at τ = 10⁻⁵ the price is the leading terms
above the roof to 10⁻⁴ τ (observed ≤ 5·10⁻⁶ τ), the average cost τ/2 above it, the masses the selected
weights to 10⁻⁵, for all six costs (cos 4θ and the wells also at m = 0); at τ = 10⁶ every cost gives the von
Mises law (10⁻⁵); (5) the built page inlines both maths modules.

**What the numbers say beyond the node** (numerical only): the τ-term `τ Σ w log(w/A)` of the price is
proved in the node only inside a flat face (Statement 4); the test finds it also on chords and in the
triangle. The average cost sits τ/2 above the roof when cold, whatever the number of wells (each quadratic
well holds τ/2, as a classical oscillator); the node does not state this. The task's "gap closing like √τ"
is not what the node says: the price closes like ½τ log(1/τ) and the average cost like τ/2; √τ is the
width of each peak.

**Look.** `.venv/bin/python scratch/rebit-web-cooling/shoot.py` writes `shots/cooling-open-{desk,phone}-
{light,dark}.png`, `cooling-full-…` and `cooling-cost-{sq,c3,c4,q4,ent,wells}.png` (c4 at the centre with
the corner 0.75π pointed at); no console errors, no outside requests, no sideways scroll. What the shots
changed: superscript digits in the figures are raised by hand (the label face has none); the tie bars,
identical for every corner of a symmetric square, are drawn once, pale; the density's scale on the circle
is logarithmic (linear, the uniform spread vanished and cold peaks left the box).

Status: round 1 was reviewed by `reviews/critic-web-cooling-r1.md` (Astra, 5/10); round 2 below. Where the
two disagree (the slider runs hot → cold left to right, "narrower wells win less" is gone, the cold weights
are solved and checked as below), round 2 holds.

## Cooling, critique r1: what changed

The critique is `reviews/critic-web-cooling-r1.md` (Astra, 5/10, four blocking). The page the critic saw is
kept as `scratch/rebit-web-cooling/r1-built.html` (sources in `scratch/rebit-web-cooling/r1/`, shots in
`scratch/rebit-web-cooling/shots-r1/`). Each blocking finding has a test that fails there and passes now:
`node scratch/rebit-web-cooling/block-maths.mjs <dir of the maths>` (findings 1, 2 on the modules: 0/6 on
`r1/js`, 6/6 on `rebit/web/js`; outputs `block-maths-r1.txt`, `block-maths-now.txt`) and
`.venv/bin/python scratch/rebit-web-cooling/block.py <built page>` (headless Chrome, real mouse presses at
1280 px and real touch taps at 360 px: 11/28 on `r1-built.html`, 28/28 now; `block-r1-built.txt`,
`block-rebit-cooling.txt`); and section 6 of `test/rebit/web/cooling.test.mjs`.

1. **Every roof shown is certified.** At *m* = 0.6 − 0.1i the quartic's Newton start from the 360-angle hull
   was poor and `roofAt` fell back to the sampled hull (bracket 5·10⁻⁴), so the page printed a roof above a
   feasible mixture. `certifiedRoof` (cooling.mjs) now accepts a roof only when `roofAt`'s two bounds (the
   cost of a mixture with mean *m*, and the plane shifted below the cost) agree to 10⁻⁹, retrying on hulls of
   360, 361, 719, 1440, 2881 angles; if none agrees, the page prints the bracket and draws no cold limit (plates
   3–4 say so). There the roof is now −1.04618695 (three atoms, one of weight 0.0002), below the critic's LP
   mixture −1.04618693. On a grid of 1127 states (|m| ≤ 0.95, step 0.05) for each of the six costs, every roof is
   certified (the test); the retries were needed at 19 of 4511 finer-grid quartic states, all resolved.
2. **Cold weights are solved on their feasible interval and checked.** The dual Newton asked for a residual of
   10⁻¹⁵ that rounding cannot reach near the square's side, returned nothing, and its zeros were drawn. Four
   corners (every tie of the six costs) leave one free weight: `selectWeights` now bisects the derivative of
   Σ w log(w/A) on that interval (it runs from −∞ to +∞), and more corners use the dual Newton, stopping at
   rounding level; `checkWeights` (non-negative, total one, mean *m*) gates every set of weights before it is
   drawn. At −0.35 + 0.6i the weights are 0.0075, 0.6175, 0.3575, 0.0175 (largest at the upper corner, as the
   critic found).
3. **Hot is left, cold is right, everywhere.** The slider holds −log₁₀ τ, so its left end (τ = 10) is hot and its
   right end (10⁻⁴) cold, as labelled; the buttons read "← Heat" and "Cool slowly →" in that order; plates 3
   and 4 each keep their own margins and read a press through the inverse of their own scale (round 1 used
   plate 3's width for plate 4), with "hot" and "cold" under their axes.
4. **The selection rule as the node states it.** "Narrower wells win less" is gone. Plate 4 says what
   Statement 4 proves, with its hypotheses (m inside the polygon of contacts, wells that are parabolas at the
   bottom): among all cheapest mixtures, cooling picks the least Σ w log(w/A); a broad well admits more
   probability at the same cost, and the fixed mean decides how much of that preference the mixture can use
   (the node's own words). Choosing the unequal wells now opens at the centre, where the comparison is fair
   (the narrow pair gets 1/3, computed live), with a "Back to m = …" link; off-centre a "Compare at the centre"
   link, and the live split of narrow and broad. The √τ width is qualified to quadratic wells beside the peak
   ("peak about √(τ/g″) = … wide"; for the entropy's wells at 0 and π: "narrower than √τ: steeper than a parabola").

Then the others, in the critic's order:

5. **Plate 3, prediction against measurement.** The dotted red curve has a key in the empty corner, "cold price
   prediction · the node, quadratic wells" (on a chord also "its τ term is numerical"); the lower curve reads
   "average cost ≈ τ/2 (measured)" only where the page measures it within 5 % at τ = 10⁻⁴; the caption mentions
   the dotted curve only when it is drawn. The footer now says what the node proves: the τ term inside any
   polygon of contacts, the triangle included (round 1 wrongly called the triangle numerical), only the first
   term on a chord.
6. **One arc from spread to weight** (the critic's best idea). Pointing at an atom (in any plate), or tapping or
   focusing one of the new atom buttons under the readout (with its cold weight), shades its arc of the rim in
   plate 1 (every angle counts for the nearest atom), the area under that interval in plate 2 ("shaded area
   0.608"), and lights its line in plate 4 with the same number at the current τ. Plate 2's caption carries the
   idea: an atom's weight is the area under its peak, not its height. In plate 4 coincident curves are one
   label ("four corners · ¼ each" at the square's centre), each tied point has its own pale range bar, left to
   right in angle, and the hollow, zero-weight contact on a face's side is explained in the readout. The Bessel
   formula moved to the footer; the dotted curve is labelled "infinite-temperature limit" on the plot.
7. **The phone.** The lede is in the summary's preparation language (a rebit; rim states with probabilities
   averaging to *m*; the roof as least average cost), shorter; the status history moved to the colophon. At
   360 px the order is cost, temperature, plate 1, readout, plates 2–4 (`display: contents` on the rail), and
   the temperature control is sticky through every plate (`scroll-margin-top` keeps titles clear): the first
   drawing starts at 773 px (was 993), and `scratch/rebit-web-cooling/sticky.py` checks the slider is on screen
   with plates 2, 3 and 4. Plate 1 introduces "atoms" at the red dots and says some cheapest mixture never needs
   more than three.

Not done: no separate "compare" overlay of the centred and off-centre wells (the link moves *m* and back
instead); the readout is not sticky on the phone (only τ is).

**Checks (2026-12-09).** `node --test test/rebit/web/roof.test.mjs test/rebit/web/bosons.test.mjs
test/rebit/web/cooling.test.mjs` (cooling 8/8; section 6: 6762 states certified, 1588 ties, four-corner
solver against dual Newton 7.8·10⁻¹⁶); `node print/check/single.mjs`; `block-maths.mjs`, `block.py`,
`sticky.py` as above; `shoot.py` retook `shots/cooling-*.png` with two new states,
`cooling-cost-wells-off.png` (−0.35 + 0.6i, the upper corner in focus) and `cooling-cost-q4-edge.png`
(the quartic at 0.6 − 0.1i, τ = 10⁻⁴); no console errors, no outside requests, no sideways scroll.

## Cooling, critique r2: what changed

Round 3 (the last, CLAUDE.md rule 9) against `reviews/critic-web-cooling-r2.md` (8/10, three blocking). Each
change has a test that fails on the r2 page and passes now: the Node test is section 7 of
`test/rebit/web/cooling.test.mjs` (run on the r2 maths by `scratch/rebit-web-cooling/r3/before-js/`, output
`r3/block4-r2.txt`); the browser probe is `scratch/rebit-web-cooling/r3/probe.py` (r2 page `r3/before.html`:
16 failures, `r3/probe-r2.txt`; this page: 0, `r3/probe-r3.txt`).

1. **The width of a peak (r1 #4, blocking).** The page asked a floating-point g″ whether a well is a parabola,
   and `tan(π/2)` is finite in floating point, so at *m* = −0.2 the entropy's peak at π was labelled
   "√(τ/g″) = 0.001 wide". Now `cooling.mjs` decides per contact (`quadraticWell`, a field `quad` on each
   contact): g″ must be finite and positive *and* the well's second differences at two step sizes must agree
   with it. The label and the caption read that field. Where the well is not a parabola (the entropy at 0 and
   π, its whole real axis) the label says "well not a parabola: the node does not say how wide", and the
   caption no longer calls those peaks narrower (the node does not say so). Across all six costs on the
   0.05 grid only those real-axis contacts change (`r3/quadwells.mjs`).
2. **The square's four end dots (new #8, blocking).** Pointing at an end dot of plate 4 now finds the dot by
   its column and its height (all four heights are equal at the centre); on the labels it still goes by
   height. The probe points at each of the four dots and tabs to each point's button, and checks that point,
   and only it, is lit in plates 1, 2 and 4 and the list.
3. **End labels on a phone (new #9, blocking).** The end labels of plate 4 take two lines, number first
   ("0.33 each" / "two corners", "0.42" / "at 0.31π"), at every width: on the desktop they also ran past the
   plate ("four corners · ¼ ea…"). The probe measures every text of plates 2–4 against its plate and the
   viewport at 320, 360, 390 and 1280 px, light and dark, for eleven states of all six costs at two
   temperatures. It also found the width label of plate 2 running off the left edge at 320–360 px (as in r2);
   that label is now placed on whichever side of its peak it fits.
4. **One-line fixes of r2.** #5: on a chord the plate-3 caption now says the second term is numerical, as its
   key does. #10: plate 1's caption says a dot is never drawn smaller than visible.

Open (non-blocking, not one-line): on the quartic at the right edge, the "infinite-temperature limit" label
of plate 2 can overlap "uniform"; hovering coincident *lines* in plate 4 (as opposed to their end dots) at the
square's centre still lights the first of them, since the lines are one drawn curve there (the end dots and
the buttons pick each point).

**Checks (2026-12-09).** `node rebit/web/build.mjs cooling`; `node --test test/rebit/web/roof.test.mjs
test/rebit/web/bosons.test.mjs test/rebit/web/cooling.test.mjs` (33/33; cooling 9/9); `node
print/check/single.mjs` (all pages, rules 1–9); the critic's four round-2 probes copied to
`scratch/rebit-web-cooling/r3/critic/` (paths only changed): `links.json` gives "well not a parabola" at ±0.2,
each end dot lights its own angle, the phone labels end at 323 of 360 px, and the reference errors are
unchanged; `shoot.py` retook `shots/cooling-*.png` (no console errors, no outside requests, no sideways
scroll; the r2 shots are kept in `scratch/rebit-web-cooling/shots-r2/`).

## Page 2, critique r1: what changed

The critique is `reviews/critic-web-bosons-r1.md` (Astra, 6/10). The three blocking findings are fixed, each
with a test that fails on the page the critic reviewed and passes now:
`scratch/rebit-web-bosons/block.py` drives the built page in headless Chrome (real mouse presses; real touch
taps at 360 px) and prints 2/11 checks passing on `scratch/rebit-web-bosons/r1-built.html` (a copy of that
page) and 11/11 on the new build (`block-r1-built.txt`, `block-rebit-bosons.txt` beside it); the Node tests
(`test/rebit/web/bosons.test.mjs`, section 6) check the same rules through the new module
`js/bosons-view.mjs`, which holds everything the page says and how it reads input, with no DOM.

1. **The entropy has its own words.** At *m* = i, *N* = 2 the two matrices coincide, the entropy roof is one
   bit and the yield per pair is zero; the page now says so, and says the gap is the finite number of copies,
   not the shape of a matrix. The readout reads "Entropy roof" and "Yield per pair"; plate 3 is "The yield per
   pair rises toward the entropy roof", with Statement 9's claims only (a gap of order (log *N*)/*N*; no fall
   from *N* to 2*N*, 3*N*, …; between neighbouring *N* the dots are computed values); the rail explains the
   logical pair |00⟩, |11⟩ and Alice's measurement. The lede and the footer limit "the bosons win only by
   matrices that are not constant along diagonals" to the polynomial costs, measured by one fixed operator.
2. **Exact keys, one rim test, page 1's hit test.** Levels and the series are remembered under the state's
   coordinates exactly as given (`stateKey`); "pure" is said exactly when the solver is on the rim
   (`onRim` in `bosons.mjs`, the tolerance of `roof.mjs`), and between 0.9995 and the rim the state reads
   "*m* = 0.9997 e^{i·φ}". A press outside the disc is ignored; only a drag of the ring clamps (`discPress`,
   `discDrag`).
3. **A selection is checked against N** (`validSel`) before anything is drawn, and the readout is drawn first.
   Tested with real taps at 360 px: the bottom-right entry at *N* = 8, then the slider's low end.

Findings 4–8, in the critic's order of change:

4. **Plate 3 (was 2): every level at its height.** The axis starts at the first admissible *N*; the crowded
   approach to the roof (*N* ≥ 8) has its own enlarged panel, outlined in the main one and labelled with its
   vertical factor (shown only when those levels would fill under a quarter of the height). "Click or tap a
   dot"; the mouse only previews.
5. **Plate 2: "Two preparations, the same one-particle state"**, with one diagonal of each matrix as two
   aligned strips of numbers above the matrices (initially the main diagonal; at the two-boson centre they
   read 2.00, 0, 2.00 and 1.00, 1.00, 1.00), each labelled with its cost (level, roof). A tap or click on a dot,
   the ‹ › buttons, or the arrow keys on a matrix change it. The circular-basis exponential is in a disclosure
   ("How the matrix is made"), which also says what a blank cell is. The disc's hint defines *m* as the mean of
   the red rim points and the roof as their least average cost. On the phone the two matrices sit side by side,
   under the strips.
6. **The two-boson measurement opens the page** (plate 1, "Fair coins that always disagree"): each boson a fair
   coin; the black state always one of each (product −1), the red mixture two independent tosses (mean product
   0); the vertical axis is "probability", with the probabilities on the occupied bars; odd *N* gives the actual
   counts ("1 or 2, each with probability ½"). The experiment keeps its own − *N* + control; its matrix is no
   longer repeated: a link sets plate 2 to the same state (cos²θ, *m* = 0, that *N*, the main diagonal). The
   page now opens there (cos²θ, *m* = 0, *N* = 2), so plate 2 shows the experiment's own state. In dark the
   text says "white" for the bosons' bars, which are drawn in ink.
7. **Labels.** SVG text colours are classes (`ink`, `acc`), so the vermilion of "roof" and the mixture's labels
   is no longer overridden; the matrix key and axis numbers use secondary ink; the cost list's geometric
   subtitles are gone.
8. **The coefficient editor** says that moving a slider from cos²θ changes both the circle function and the
   rule that measures it on the bosons (*Z*⊗*Z* → the harmonic operator), and the rail always shows the rule in
   use under the formula.

**Build.** `node rebit/web/build.mjs bosons` now inlines `js/bosons-view.mjs` too (my page's entry only; the
file's header comment, shared with page 3's author, still lists the r1 modules). 323 KiB.

Checks (2026-12-09): `node --test test/rebit/web/bosons.test.mjs` 11/11 (the 9005 levels as before, largest
difference 4.0·10⁻⁸; new: section 6); `node --test test/rebit/web/roof.test.mjs` (page 1 unchanged);
`node print/check/single.mjs print/out/artifacts/rebit-bosons.html`: rules 1–9 hold; `block.py` 11/11;
`scratch/rebit-web-bosons/critic-probe-r2.py` (the critic's probe, copied so that it writes beside itself and
not into the critic's folder; one tap moved to the bottom-right entry wherever it now is): no page errors, no
sideways scroll, the near-rim state 0.9898 both after the rim and cold, presses outside the disc ignored on
desk and phone; `shoot.py` retook `shots/bosons-*.png` (the r1 shots are in `scratch/rebit-web-bosons/shots-r1/`)
with the new `bosons-ent-rim.png`, `bosons-exp-3.png`, `bosons-levels-c4.png`; no console errors, outside
requests or sideways scroll.

**Not done, and why.** The experiment's chart sits below its text on the phone (the text is the experiment;
the chart confirms it). The levels' title says "rises" for the polynomial costs because there it is proved
(a state of *N* + 1 bosons with one forgotten is a state of *N*); for the entropy it says "toward". Status: r2,
not yet reviewed again.

## Page 2, critique r2: what changed

The critique is `reviews/critic-web-bosons-r2.md` (Astra, 8/10, CHANGES). Round 3 is the last (CLAUDE.md
rule 9) and makes exactly its three changes, each with a test in `test/rebit/web/bosons.test.mjs`, section 7,
that fails on the r2 page and passes now (`scratch/rebit-web-bosons/r3-tests-before.txt`, `r3-tests-after.txt`).

1. **The product endpoints.** At *m* = ±1 every pair is |00⟩ or |11⟩, a product state: the readout and the
   matrix caption now say so, and that yield per pair and entropy roof are both zero (Statement 9: at
   *x* = 0 both are zero), instead of "entangled" and "below". The test is the critic's route (the disc's
   arrow keys reach *x* = ±1, *y* = 0 exactly; the product test is |Im *m*| < 10⁻¹², the rim test's own
   tolerance) at *N* = 2, 3, 4, 8, and every rim point: on a grid of angles that includes 10⁻⁹, 10⁻⁶ and
   10⁻³ from the endpoints, wherever yield and roof print the same the page says they agree to four
   places, and says "below" only where they print differently. The rail no longer calls every pair
   entangled ("none at θ = 0 and π"), and the footer qualifies "less than its entanglement": never more;
   strictly less at *m* = i (Statement 9's lower bound); both zero at *m* = ±1.
2. **The matrix caption (new blocker 9).** "Their dots grow toward the corners, where a condensate has almost
   nothing" is gone: in the drawn, rescaled matrices a condensate has every entry of modulus one. The caption
   now says what the strips show: along some diagonal the bosons' numbers change, while the mixture repeats
   one number along each. The test computes both matrices for the square at *m* = 0 (*N* = 2–12) and
   *m* = 0.2, cos 4θ and cos 3θ, and checks the caption against them: a diagonal of *G* varies by more than
   10⁻³, no diagonal of the Toeplitz matrix by more than 10⁻⁹.
3. **The enlargement label.** Its factor is now measured on the drawing (`zoomFactor` in `bosons-view.mjs`:
   pixels per unit in the enlarged plot over pixels per unit in the main one, from the two rendered plot
   heights), and `levelsPlan` no longer carries a factor that assumed equal heights. The test checks the
   factor against the drawn distance between the *N* = 8 and 24 marks: ×7.4 at the critic's 360 px panels,
   ×8.7 on the desktop.

**Checks.** `node rebit/web/build.mjs bosons`; `node --test test/rebit/web/bosons.test.mjs
test/rebit/web/roof.test.mjs test/rebit/web/cooling.test.mjs`: 31 tests, 30 pass; the one failure is
cooling's "the built page inlines the modules" (page 3's sources are being edited by another agent and its
page was not rebuilt here). `node print/check/single.mjs`: rules 1–9 hold for `rebit-bosons.html`. The
critic's probe, run as a copy writing to `scratch/rebit-web-bosons/probe-r3/` (`critic-probe-r3.py`):
at *m* = ±1 "|00⟩ / |11⟩, a product state … both zero"; the label reads 7.4 against a measured 7.40 on the
phone and 8.7 against 8.74 on the desktop; no page errors. Shots retaken (`scratch/rebit-web-bosons/shoot.py`)
and three new ones at 360 px (`shoot-r3.py`): `bosons-ent-product.png`, `bosons-ent-product-read.png`,
`bosons-levels-c4-phone.png`, `bosons-matrices-phone.png`. Findings 2's "mixed" suggestion and 6, 10's label
contact and 11 were not in this round's task and are unchanged. Status: r3, not yet reviewed.

## Cooling, critique r3: what changed

Round 4 against `reviews/critic-web-cooling-r3.md` (Astra, 8.5/10, two blocking); round 3 was the last critique,
so this round is checked by the critic's own probes, not reviewed again. The r3 page and its sources are kept in
`scratch/rebit-web-cooling/r4/before.html` and `r4/before-js/`. Two new tests, sections 8 and 9 of
`test/rebit/web/cooling.test.mjs`, fail on the r3 page and pass now: run on a copy of the tree with the r3 sources
and page (`r4/before-tree/`), 9 pass and 3 fail (`r4/tests-before.txt`); on this page 12 of 12 pass
(`r4/tests-after.txt`).

1. **Finding 4, between grid points.** "Well not a parabola" is now decided from the cost and the contact, not
   from difference steps. `cooling.mjs` gives each contact a kind of well (`wellOf`): `kink` when the contact
   is one of the cost's kinks (`kinksOf`: the entropy at 0 and π; the trigonometric costs have none), which
   for the entropy means *m* on its real axis (there the contacts lie on the kinks to rounding,
   `r4/kinkdist.txt`); otherwise the curvature check runs with steps that stay on the contact's side of the
   nearest kink (at most an eighth of the way), and the well is `parabola` if it passes, `unsure` if it fails
   or would need steps too small to trust. What plate 2 may say (`peakWidth`): the sentence only at a kink;
   a width only for a checked parabola whose peak, √(τ/g″), is at most a quarter of the way to the nearest
   kink; else nothing, and the caption says that close to the kinks the page cannot check. At the critic's
   keyboard state (Im *m* = −0.00054945) both contacts are smooth wells of curvature 10.387, but at τ = 10⁻⁴ the
   peak is wider than its distance to the kink, so the page draws no width and no sentence.
2. **New, label hover.** Each two-line end label of plate 4 now carries its contact (`data-j`) and its own band
   of height; pointing at either line lights that contact (the r3 page went by the height of the nearest dot, and
   labels are nudged apart, so the second line of "0.05 / at 1.75π" sat at the height of 1.25π). For cos 4θ at
   *m* = 0.69 + 0.64i, either line lights 1.75π with shaded area 0.047 at 1280, 360 and 320 px.

**Checks (2026-12-09).** `node rebit/web/build.mjs cooling`; `node --test test/rebit/web/roof.test.mjs
test/rebit/web/bosons.test.mjs test/rebit/web/cooling.test.mjs` (36/36, `r4/page-tests.txt`); `node
print/check/single.mjs print/out/artifacts/rebit-cooling.html` (rules 1–9, `r4/single.txt`). The critic's two
r3 probes, copied to `scratch/rebit-web-cooling/r4/critic/` (paths only changed): `nearby.json` has no
"not a parabola" and no width at the keyboard state or at Im *m* = 0.001–0.004 (the sentence stays at Im *m* = 0),
and every hovered end label at 320, 360 and 1280 px lights its own angle (on the r3 page 1 of 12 did, wrongly);
`label-hover.json` lights 1.75π with shaded area 0.047 at all three widths. The round-3 probe (`r4/probe-r3.py`,
`r4/probe-r4.txt`) and the critic's four round-2 probes (`r4/critic-r2/`) pass as before (links and edge cases
identical to round 3; the inspection differs only in its mid-animation snapshot). `shoot.py` into `r4/shots/`:
no console errors; every existing shot is unchanged (at most 4 pixels of anti-aliasing), so none was replaced;
three new ones: `shots/cooling-near-axis.png` (plate 2 at the critic's keyboard state),
`cooling-label-hover-320.png` and `cooling-label-hover-1280.png` ("at 1.75π" pointed at).

Left open (not in this round's task): the last end label of plate 4 ("<0.01 / at 1.25π" for cos 4θ at
0.69 + 0.64i) ends a little below the plot box, inside the figure (`r4/critic/nearby.json`, field `bottom`; flagged `clipped`, as in
round 3); the two round-3 open items (the quartic's legend over "uniform"; the square's shared trace) are unchanged.

## Site (`site.html`): the front page

One front page in the register of the summary: the title "Convex roofs on a circle", four sentences and one
picture (`rebit/figures/png/roof-hull-{light,dark}.png`) saying what the roof of a rebit is and what was found,
each taken from `rebit/summary.md`; then seven ruled rows (film, summary, the three pages, paper, nodes), each
with one line on what a reader gets and how long it takes; a last line on review and where code and data live.

- **Two versions from one source.** `node rebit/web/build.mjs site` (the builder is `js/site-build.mjs`) writes
  `print/out/site/index.html`, every link a relative path into `print/out/` (the film by reference,
  `../rebit-film.mp4`), and `print/out/artifacts/rebit-site.html`, one self-contained file whose links are the
  published addresses. Fonts (subset), the picture, the film's still and its captions are inline in both.
- **Addresses** are constants at the top of `js/site-build.mjs`. The paper is not yet published: `PAPER = null`
  gives it a place marked "the paper (being revised)"; putting its address there links it (one line).
- **Numbers** are read at build time, not typed: the page counts with `pdfinfo`, the film's length with
  `ffprobe`.
- **The film** in the single file is `print/out/rebit-film-small.mp4` (1.4 MB) as a data URI, with
  `rebit-film.vtt` as a caption track (not on by default: the captions are also burnt into the picture). Over
  4 MB the builder puts a still and a sentence instead.
- **Checks.** `node print/check/single.mjs print/out/artifacts/rebit-site.html` (rules 1–9); and
  `node rebit/web/js/site-check.mjs`: every relative link of the local version names a file that exists; the
  single file's addresses are exactly the four published ones; the film decodes with its 20 caption cues in
  both versions; no sideways scroll and a 16 px gutter at 320, 360 and 390 px, light and dark; Tab reaches the
  theme switch, the film and every link; then the shots `shots/site-{360,1280}-{light,dark}.png`.
- **Critique round 1 (Neon, 8/10), fixed.** Item 6 now says what the paper does (main results proved on the page, the others a proof idea cited to the accepted node); "like a soap film"; "up to 24 bosons" (the cap `NMAX` in `js/bosons-app.mjs`); one orientation line under "What is here"; bosons glossed at first use; the summary's link text is "Convex roofs on a circle, the summary", so it differs from the paper's.
- **Phone.** At ≤ 560 px the date is hidden, so the theme switch gets `margin-left: auto` and stays at the right end of the bar.
- **Known.** In the headless shots a loading spinner sits over the film's still; in a browser the still shows
  with a play button. The film is cream in dark mode too: it was rendered on the light paper.
