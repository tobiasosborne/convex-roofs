# The roof on a circle — film script

Silent, 2 min 46 s, 1920 × 1080 at 30 fps, direction `series`. One HTML page drawn from the time
`t` alone (copy `design/video/film.html`); one cue list drives pictures, sounds and the `.vtt`
captions. Every frame is computed from `runs/rebit/` and `src/rebit/`; every numeral on screen is
read from the data file named under its scene at build time — none is typed here.

**Thread.** One ring, the state `m = 0.35 + 0.2i`, in one disc that never turns: `z` right, `x` up,
`θ = 0` east. The film asks three times, harder each time: *what is the cheapest way to mix this
state — how do you know nothing is cheaper — what if many particles must agree?* The bosons come
last because the matrix that answers the second question *is*, entry for entry, the state that
answers the third. They are not a new topic; they are the same picture with one rule removed.

**Words.** Captions only, in the voice of [the summary](/home/tobias/Projects/convex-roofs/rebit/summary.md)
(picture and plain statement first), plus labels on the things they name — no legends, no formula
longer than one short line. No narrator: a voice would only read the captions, which must ship
anyway, would force the narration bed for 166 s, and would set a pace the pictures do not need.
Each scene is understood by watching one thing move.

**Grammar** (`design/DESIGN.md` §§10–11). One element per cue, arriving over `build` (0.8 s,
`ease_out`), then still. Only the paper wipe (0.6 s, accent edge) between scenes; no zooms, pans
or camera moves. Every finished frame held ≥ `hold` (2.4 s); durations below include holds. Each
scene has exactly one continuous motion — the motion *is* the idea — with everything else locked.
Captions foot at 86 % height on a paper plate; sounds described in brackets in the same stream.
Vermilion = roof and the ring's current piece only; blue = the gap `|q|²` only (as in summary
Fig. 4); field blue is a ground only on the two cards. Stills at each hold serve review and
reduced motion. **Sound:** five cues in all (`design/sound/out/`, mix −16 LUFS): `signature` once,
`transition` under three wipes, `ui-confirm` at the three "locks", `section` once, `end` once.
No bed (it exists for narration). *Silence* below is a choice, not an omission.

## 0 · Title — 0:00–0:08 (8 s)

Field blue full frame. The house device traced like a beam; its vermilion bridge snaps in; name
fades up: *The roof on a circle* / CONVEX ROOFS · THE REBIT. Caption 0:01: `[tones settle into
one chord]`. Sound: `signature` once — noise narrowing onto exact tones, the film in miniature,
though the film never says so. **Idea:** a curve, and the straight line that beats it.
*Data:* `design/identity/device.svg`; template `#s-title`.

## 1 · One state, many ways to mix it — 0:08–0:30 (22 s)

One large disc; hairline cross; `z`, `x`, `θ = 0` written once. Ring `m` builds in. Then in
turn, each held: two rim dots joined by their chord through the ring, weights printed beside
them; three dots joined to the ring, new weights; the comb of summary Fig. 1, tick length =
density, labelled `density` once. Foot line throughout: `weights add to 1 · their average point
is m`. **Motion:** the morph two → three → comb (dots travel the rim, resize with weight, split);
ring never moves. **Captions:** 0:10 `A rebit is a qubit with real amplitudes. Its states fill a
disc; its pure states form the rim.` · 0:17 `One state, mixed from pure states on the rim: from
two, from three, from a spread over the whole circle.` · 0:25 `Give each pure state a cost.
Which way of mixing is cheapest?` **Sound:** silence (reading pace; signature still in the ear).
**Idea:** mixing is averaging rim points, and there are always many ways — so "cheapest" bites.
*Data:* `runs/rebit/core/pictures/*.json` (`states[0]` is this `m` for every cost);
`src/rebit/common.py:caratheodory`. Comb from a computed density with `c₁ = m`, not freehand.

## 2 · Lift the rim; the roof from below — 0:30–0:52 (22 s)

The disc stays small and dotted at the foot as a map. Above it the rim lifts into the black curve
`(cos θ, sin θ, cos 3θ)` in exactly the Fig. 2 view from below: `f(θ) = cos 3θ` on the curve,
`θ = 0, f = 1` at the high point, three lowest points dotted. The vermilion skin settles under
it — three ruled pieces (a few rulings drawn) and the flat triangle — labelled `roof` and `flat
face, f = −1` on themselves. A plumb line from the ring in the map stops on the skin inside the
triangle; beside it one word: `cheapest`. **Motion:** the lift, then the skin rising like a soap
film until it touches the curve. Camera fixed, so print figure and film frame are one object.
**Captions:** 0:32 `Lift the rim to the height of the cost. A mixture is an average of points of
this curve.` · 0:40 `The cheapest mixture of each state lies on the lowest skin under the curve.
That skin is the roof.` · 0:47 `[a short rising tone as the skin meets the curve]` **Sound:** one
`ui-confirm` at first contact — lock 1. **Idea:** the roof is one surface, the lower hull of one
curve, not a state-by-state search. *Data:* cost key `c3`; `src/rebit/hull.py:lower_facets`,
`rebit/web/js/roof.mjs:buildHull`, `app.mjs:drawRoof`, checked against `pictures/c3.json`.

## 3 · From above: chords and flat polygons — 0:52–1:12 (20 s)

Straight from above: the `cos 3θ` tiling (Fig. 3), fine chords outside, flat triangle heavy in
the middle, corners dotted. Ring inside the triangle, three spokes, weights printed. It slides
east at `x = 0.2`, crosses the triangle's edge, and stops at `0.7 + 0.2i` on one heavy chord; at
the crossing, three spokes become two. Label travelling with it: `mix the ends — or the corners`.
**Motion:** that slide only, slow enough to catch the frame where the spoke count changes; the
tiling is complete from the first frame. **Captions:** 0:54 `From above, the roof cuts the disc
into chords and flat polygons with corners on the circle.` · 1:01 `To mix a state most cheaply,
find its piece, and mix the ends of its chord — or the corners of its polygon.` **Sound:**
`transition` under the wipe, then silence, so the crossing is seen, not announced. **Idea:** the
answer for all states at once is a map. *Data:* `runs/rebit/rb-shape/tilings.json`,
`src/rebit/hull.py:tiling`, `app.mjs:drawDisc`; re-solve along the path each frame
(`roof.mjs:locate`, `roofAt`) so the spokes change where the data puts the edge.

## 4 · Why nothing is cheaper — 1:12–1:34 (22 s)

Fig. 4, live. Left: disc at half size, cost now the quartic (key `q4`, labelled only `a quartic
cost` — no formula), ring back at `0.35 + 0.2i` in a flat triangle, three open corner rings,
weights printed. Right: the circle unrolled, `θ` from `0` to `2π`; black cost curve, its
supporting plane under it, shaded gap between (web plates 3–4). The plane slides down until it
*is* the axis; what remains is the blue `f − y − e = |q|²`, never below zero, kissing it at three
points, each tied by a hairline to its corner ring and carrying the same weight. Labels: `|q|²`
on the curve, `zero only at the mix` at the axis. **Motion:** the plane's descent only.
**Captions:** 1:14 `A plane held under the curve, touching it, proves no mixture of this state
can cost less.` · 1:22 `The gap between cost and plane is a square, |q|². It is zero exactly at
the pure states to mix.` · 1:29 `[a short rising tone as the curve touches zero]` **Sound:** one
`ui-confirm` as the three zeros land — lock 2. **Idea:** "cheapest" carries a visible
certificate. (This is the film's one independently accepted result, `rb-toeplitz`; see end card.)
*Data:* `pictures/q4.json` (`states[0]`: witness, `t_on_circle`, atoms);
`src/rebit/common.py:fejer_riesz`, `app.mjs:drawCost`, `drawGap`.

## 5 · Only a few numbers matter — 1:34–1:50 (16 s)

The unrolled axis stays at the foot. Above it a 5 × 5 grid builds diagonal by diagonal —
`𝕋₄(c)` for the quartic. Cells carry no digits; each completed diagonal is swept once in
vermilion and headed by its one number: `c₀ = 1`, `c₁ = m`, `c₂`, `c₃`, `c₄` (values from data).
Under it, one line: `cost = Σ f̂ c — same along every diagonal, matrix positive`. At right, the
small disc and ring, unchanged, for `c₁ = m` to point at. Hold the finished grid a full 3 s: it
must be recognisable when it returns, larger, in Scene 7. **Captions:** 1:36 `A mixture is more
than the roof needs. For a cost of degree four, five numbers decide everything.` · 1:43 `They
fill a matrix that is constant along its diagonals. The roof is the cheapest such matrix.`
**Sound:** `transition` under the wipe, then silence — no tone per diagonal; five small sounds
would jingle the film's most important object. **Idea:** infinitely many mixtures collapse to one
small matrix with one visible rule, planted here with no physics attached, so that breaking it
later is a physical act. *Data:* `src/rebit/sdp.py:solve_sdp`, `atoms_from_toeplitz`;
`costs.py:COSTS["q4"].fourier`. (For the record only: Carathéodory–Toeplitz, `rb-toeplitz`.)

## 6 · One cost is entanglement — 1:50–2:04 (14 s)

Full disc, entropy cost `h₂((1 + cos θ)/2)`, labelled in words `the entropy of a Z measurement`.
Horizontal chords `x = const` rule the disc (Fig. 5); one heavy chord joins dotted ends `θ` and
`π − θ`. Right: bars at chord heights, their ends tracing `F(|x|)` in vermilion. Two rings at
one height, different `z`, slide a short way along their chord toward each other and stop level
with a single bar: `same height, same roof`. **Motion:** that slide only; the bar does not change
while the state moves. **Captions:** 1:52 `For one cost — the entropy of a measurement — the roof
is an old friend: the entanglement of formation.` · 1:58 `It depends on the height x alone. Two
states at one height share one roof.` **Sound:** silence — a held breath that earns the physics
of the next question. **Idea:** the roof can *be* entanglement, so "many copies at once" is a
physical question, not a generalisation. *Data:* `src/rebit/closed.py:F`, `pictures/ent.json`
(closed form not yet reviewed; film shows the computed chords).

## 7 · Many particles, the same matrix — 2:04–2:38 (34 s)

Four beats, one motion and one hold (≥ 2.4 s) each. **(a)** Scene 5's grid returns at the same
place and size — then grows: degree gives way to `N = 2, 3, 4`, cells fill with the exact entries
of `2^N Γ_N` (`1, √2 c₁, c₂ …`), the weights `D_a` as a shallow dome of scale bars above it.
Label on the grid: `N bosons, all in states on the rim`. **(b)** The dome lifts; diagonals unpin
into the checkerboard at the centre — cost `cos²θ`, `m = 0`, exact `G₂, G₃, G₄` with true zeros
left empty — beside a hairline number line: their levels `−1, −1/3, −1/3` below the roof's `0`.
**(c)** The number line widens to the lower frame: the square's level at the centre stairs up
with `N` (`−1, −1/3, −1/3, −1/5, −1/5, …`), slowing, last steps `N = 16, 32, 48` from data at
the sample state, gap shrinking like `1/N`. **(d)** Freeze one step below the roof line; at left
the small disc and ring return, untouched since Scene 1. **Captions:** 2:06 `Now prepare N bosons
together, each pair feeling the same cost. If every particle sits in a state on the rim, their
joint state is this same matrix.` · 2:16 `But bosons need not share one rim state. Let the
diagonals vary, and at the centre they do better than any mixture: a checkerboard no mixture can
make.` · 2:27 `The advantage is the level below the roof. As N grows it climbs back, step by
step, and the roof is its limit.` **Sound:** `section` once as (a) completes and `bosons` first
stands on screen; one quiet `ui-confirm` on the first stair only — lock 3, a *settling*, not an
arrival. Last steps silent: the climb does not finish in the film and the sound must not pretend
otherwise. **Idea:** the bosons were on screen since Scene 5. Rim condensates mixed *are* a
constant-diagonal matrix, `Γ = D_a 𝕋 D_a†`; general bosons are the same programme with that rule
dropped — hence the undercut, and hence its death as `N` grows. Caveat for the stills' caption
file, not the film: a level belongs to a chosen operator (`Z ⊗ Z` here), not to the cost alone
(`rb-bosons` Statements 2–4, not yet reviewed). *Data:* `runs/rebit/rb-bosons/exact.json`
(`gamma_numerator`, `checkerboard`, energies), `levels.json` (cost `sq` at `r = 0`;
`example_gaps` at `0.6 e^{2πi·5/48}`); claims bounded by `nodes/rb-bosons.md` Statements 1, 4, 6.

## 8 · End card — 2:38–2:46 (8 s)

Wipe to the field. Device and lockup small, centred. One line: `Every picture computed from data
in this repository.` Smaller, beneath: `What is proved, what is computed and what is not yet
reviewed: the summary, CR 8.` Fade to field over the last second; no black frame. Caption 2:40:
`[a falling tone settles on the opening chord]`. Sound: `end`, resolving onto Scene 0's chord.
**Idea:** one disc, one ring, one matrix — and the paper trail named once, plainly.

If time must be cut, take it from holds in Scenes 3 and 6 (never under 2.4 s), never from
Scene 5's finished grid or Scene 7's last steps: recognition and the unfinished climb are the film.

## What the renderer must draw

Page and cue list copied from `design/video/film.html` and `design/video/sample/cues.json`;
`make_film.py` stages tokens, fonts and lockup, enforces holds, mixes sound, writes `.vtt` and
hold stills. Each item a pure function of `(t, data)`:

1. **Furniture:** field cards, device beam-trace + bridge snap, paper wipe (only transition),
   caption plate that steps aside for labels in its band.
2. **Disc unit** (one component, three sizes, never rotated): rim, cross, `z`/`x`/`θ = 0`, ring
   `m`, rim dots with area = weight and numerals beside them, chords, spokes, polygon outline.
   Inputs from `pictures/<key>.json` or live `roof.mjs:roofAt`.
3. **Density comb** (tick length ∝ computed density) and the dot→dot→comb morph by interpolating
   computed ensembles.
4. **Curve and skin:** lifted closed curve in the fixed Fig. 2 view (hidden part dashed), lower
   hull as ruled pieces + flat faces, the rise-to-first-contact settle, plumb line to the plan
   disc. Reuse `buildHull`/`drawRoof`; check against `pictures/c3.json`.
5. **Tiling from above:** ~a tenth of chords + heavy faces (`tilings.json`); live re-solve along
   an `m`-path (`locate`) so spoke counts change on the true edge; in-place cost change via
   `roof.mjs:mixCost`.
6. **Unrolled circle:** cost, supporting plane, shaded gap, plane-to-axis slide, blue `|q|²` with
   marked zeros, hairlines to disc corners. Reuse `drawCost`/`drawGap`; data `pictures/q4.json`.
7. **Matrix grid:** digit-free cells, one label per diagonal, diagonal builds with single
   vermilion sweep; in-place growth degree → `N`; symbolic entries from `exact.json` in the maths
   face; `D_a` scale-bar dome; unpinning into `exact.json:checkerboard`, zeros as empty cells.
8. **Entropy plate:** level chords, one heavy `θ`/`π − θ` chord, bars tracing `closed.py:F`, two
   rings sliding on one chord against a fixed bar.
9. **Level staircase:** roof line + steps `N = 2, 3, 4, …` from `levels.json`, exact fractions
   where given, `N` on each step, each step built then held; must end visibly below the line.
10. **Numbers discipline:** all numerals staged from the JSON above by a script whose header gives
    its command; no literal results in the page; Node check of `roof.mjs` against
    `runs/rebit/core/roof.csv` gates the render, as for the web pages.

Not to be built: camera moves, gradients, shadows, textures, music, voice. If a motion above
cannot be computed from these files, re-cut the scene — never fake the picture to save the script.
