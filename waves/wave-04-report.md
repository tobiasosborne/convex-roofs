# Wave 4 report — IN PROGRESS

Orchestrator: Claude Opus 5.5. Started 2026-12-09 08:55Z. Brief: `waves/wave-04.md` (4411d54).
Dispatch log: `waves/wave-04-tasks/LOG.md`. Pace log: `waves/wave-04-pace.md`. This file is kept
current after every result. Status lives in `dag.md`; nothing below is "proved" unless its row says
accepted.

## How to resume if stopped

Read `waves/wave-04-tasks/LOG.md` (running jobs and their task files); every delegate saves an
"Unfinished" section if stopped. Then the "State" list below.

## Published by the advisor

- 10:35Z: the single-file summary v1.1, privately for the user: https://claude.ai/artifact/8GWao67ubH1gLeCg7gHtVx — republished from `print/out/artifacts/rebit-summary.html` (keep that path).
- `rebit-roof.html` held by the advisor until the garbled rival readout is fixed (Opus fix dispatched ≈10:01Z by this clock; the advisor's message was stamped 10:35Z); the advisor is told when it is ready. **Ready** (ec9d7e6): rival readout now one sentence; a stranger's pass also fixed "pure" inside the rim, `cos 4θ` at the centre (now the flat square, "many mixtures tie"), a lost axis label, a garbled footer; advisor told. Muse round-2 critique (`reviews/critic-web-roof-r2.md`): **8/10**, two blocking changes, then ACCEPT: (1) `cos 4θ` at the centre, plates 3–4 say the zeros are exactly the mixture but the plane touches four corners and only two are marked (hollow dots for the unused corners, a truthful caption); (2) a click or tap outside the disc jumps to the rim (ignore radius > 1). Fix queued for Opus (round 3, final). **Round 3 done (aacf9b5, 10:19 Z by this clock)**: unused contact points drawn hollow in all four plates, captions computed live ("many mixtures tie" only with four or more contacts and `m` strictly inside), clicks outside the disc ignored; tests 10/10, single-file rules 1–9; orchestrator looked at `corner.png` (`cos 4θ`, `m = 0.7+0.7i`): reads correctly. **Ready to republish; advisor told.**
- Page 2, "Bosons on a circle" (Opus): built, `print/out/artifacts/rebit-bosons.html` (304 KiB; single-file rules 1–9). Each level is solved in the page by a small interior-point SDP with a live certificate (dual lower bound, feasible upper bound); against `runs/rebit/rb-bosons/levels.json` within 4e-8 at 9005 points (N ≤ 24), certificates < 6.4e-9; Statement 1 and Statement 4 (checkerboard) of `rb-bosons` checked; the harmonic operator built a second way and four levels re-solved with cvxpy. Plates: G beside the mixture's Toeplitz matrix (diagonals as bands); level against 1/N rising to the roof; the checkerboard at `m = 0`. `node rebit/web/build.mjs [roof|bosons]` builds either page. Astra critique r1 (`reviews/critic-web-bosons-r1.md`): **6/10**, three blocking: (1) entropy at the rim (`m = i`, `N = 2`): matrices coincide, roof one bit, yield zero, yet the page claims agreement: entropy needs its own wording; (2) rounded cache keys let a rim visit leak a level above the roof at a nearby state, and a press outside the disc moves the state; (3) a pinned cell survives `N` shrinking and freezes the readout. Also a false plateau in the level chart and a misleading editor note. Its best idea: open on the two-boson measurement. Nothing false in the node. Round 2 by Opus (3efe9a2): all three blocking fixed, each with a test that fails on the round-1 page (browser probe 2/11 → 11/11); findings 4–8 done: the two-boson experiment ("fair coins that always disagree") opens the page, one diagonal of each matrix as aligned strips of numbers, levels at true heights with an enlargement. 28/28 page tests. Astra critique round 2 (`reviews/critic-web-bosons-r2.md`): **8/10, CHANGES**: blockers 2 and 3 resolved; 1 partly (entropy wording false at `m = ±1`, a product state); new blocker: the opening caption says a condensate has almost nothing in the corners while every displayed entry has magnitude one; a phone label ×8.7 for ×7.4. Round 3 (final, Opus): all three made, each with a test that fails on the round-2 page. **Worth showing; advisor told.** Open polish (not blocking): at 360 px the readout's yield value and the diagonal strip's last column are clipped at the box edge; critic findings 2, 6, 10 (label overlap), 11 unchanged.
- Page 3, "Cooling" (Opus, 622abeb): `print/out/artifacts/rebit-cooling.html` (294 KiB; single-file rules 1–9). Temperature slider (10 to 10⁻⁴, cool slowly / heat); four plates: the spread drawn on the circle, unrolled with the von Mises law dotted, the price and average cost coming down to the roof with the node's leading terms, the weights of each corner (pale bars: every weight a cheapest mixture allows; dots: what cooling picks). A sixth cost "unequal wells" from the node's check. Against `cooling.json` ≤ 1.9e-9, against `roof.csv` ≤ 9e-15. Correction to the orchestrator's task text: the price closes like ½τ log(1/τ) (√τ is the width of each peak); the average cost's τ/2 law is numerical only and labelled so. Its DRAFT mark predates the node's acceptance. Astra critique r1 (`reviews/critic-web-cooling-r1.md`): **5/10**, four blocking: (1) the quartic at `m = 0.6 − 0.1i` prints a roof above a feasible mixture (the page's sampled-hull fallback is wrong there: a false number on screen); (2) unequal wells at `m = −0.35 + 0.6i`: the weight fit fails and four zeros are drawn; (3) the temperature controls run opposite to their marks; (4) "narrower wells win less" fails off-centre. Round 2 by Opus (7c79190): all four blocking fixed, each with a test that fails on round 1 (every roof certified by matching upper and lower bounds to 1e-9 before it is drawn, 6762 states; weights validated; hot left, cold right everywhere; the selection rule stated as `rb-analysis` Statement 4 states it). DRAFT mark now "Accepted". Astra critique round 2 running. Its `build.mjs` entry is committed with page 2 round 2 (the file now also names page 2's new module). Commit 622abeb also carries interim page-2 shots (replaced at page 2 round 2).
- Figures 4–6 (Opus, 23240c1): Astra critique r1 (`reviews/critic-fig4-r1.md`): schur-discs **5/10**, boson-matrix **7/10**, cooling **7/10**; all need larger labels at journal width (cooling's weights at 5.2 pt); Schur peaks need visible tails and a gap between the interior dot and the rim (it reads as a stop); label one boson diagonal, separate the `N = 48` dot from the roof; use cooling's empty slot to show where the chosen mixture lies on the line of ties. Every number confirmed independently. Revision queued for the next free Opus.
- Film v1 "The roof on a circle" (Opus, ed3c9d7): `print/out/rebit-film.mp4` (1080p, 2:46, 4.1 MB), `rebit-film-small.mp4` (720p, 1.4 MB), captions `rebit-film.vtt`; silent (the script says so). The timeline is refused if a hold is under 2.4 s or captions run faster than 20 characters a second; every number on screen asserted against `src/rebit` and `runs/rebit`. Departures from the script listed in `rebit/film/README.md`. Orchestrator's look at scene 7: hairlines still cross digits; the two matrices look like different scales. Muse critique r1 (`reviews/critic-film-r1.md`): **6/10**, four blocking: scene 7 says things that are false on screen (the operator `Z⊗Z` and the rescaling unnamed, "the roof is its limit" unbounded, "matrix positive" for a singular one, "this same matrix"), its matrices and staircase (hairlines through digits, scales not stated), scene 4 (weights as axis labels; `\|q\|²` dips below zero mid-motion), scene 6 (rings off the chord the bar reads), and pace. Round 2 by Opus dispatched 10:51Z with frame-level checks added to `make.py`.
- Summary v1.2 (Sonnet; statuses only, no new equations or prose): six rebit nodes accepted; `print/out/artifacts/rebit-summary.html` rebuilt (4 pages, 0 warnings, single-file rules 1–9). **Ready to republish; advisor told.**
- Advisor stamp 10:50Z: page 1 published privately for the user, as read at ec9d7e6: https://claude.ai/artifact/SpGhMRVxyyhJLW1aBAGqq7 — republished from `print/out/artifacts/rebit-roof.html` (keep that path). The advisor wants word when a later page 1 or summary is ready to republish, and when pages 2–3, the film and the paper are worth showing.
- Advisor message (received 10:55Z by this clock): summary v1.2 republished at its old address; **page 2 "Bosons on a circle" published privately: https://claude.ai/artifact/KpJLq4rJJc8bATinKoCyxR** (from `print/out/artifacts/rebit-bosons.html`; keep that path). "Page 2 is excellent: the fair-coins opening is exactly the summary's register." Fix the 360 px clipping when an Opus is free, then tell. **Done** (Opus): readout in two columns on phones, the diagonal strip wraps; a browser check over 72 states at 320/360/390 px, light and dark, finds 2298 failures on the old build and none now; desktop byte-identical. Advisor told. **Batch republishes**: tell the advisor only when a page is final, or when a published one states something false.

## The user on the summary (relayed by the advisor, 09:57Z)

> "the rebit summary is really good: this is exactly the kind of artifact i was hoping for. right level of
> illustration and intuition vs equations."

(About v1 at 9e51ecf with the v1.1 edits then on disk.) The advisor's ruling: the summary is the **house
reference for register** (ratio of pictures and intuition to equations, length, voice). Later revisions fix
what is wrong and add no equations or prose; the paper opens every section the same way (picture and plain
statement first, then the proof); page texts, the film script and their critics are measured against it.

## State

- 08:55Z: read the brief and its reading list. Added the rebit section to `dictionary.tex`
  (§ "The rebit", from the seed's proposals; `R_f(m)` kept as the seed's final convention, with
  `R^ℝ_f(m)` where both roofs appear) and the `rb-*` rows to `dag.md` (all `open`).
- 09:01Z: first-showing dispatch. Numerics three ways from one written specification
  (`waves/wave-04-tasks/_numerics-spec.md`: five costs, 577 points each, one CSV format): Opus core
  (Toeplitz SDP + grid LP + hull, `src/rebit/`), Astra (the dual by exchange, `src/rebit-astra/`),
  Neon (chords and triangles, no solver, `src/rebit-neon/`); different providers *and* different
  methods. Pipeline phase 1 (Opus): the four rulings, native Markdown, figures, single-file build.
  Interactive page 1 (Opus). Node `rb-toeplitz` (Astra): the summary's central theorem, cheap on
  Codex, so started now although nodes are "breadth"; recorded as a decision.
- 09:09Z: `rb-toeplitz` draft (Astra, 2979a3f). Corrects the seed twice (below). Its review waits for Neon (busy with num-neon; one Neon at a time); a fresh Opus is the fallback.
- 09:12Z: `rb-shape` (vital) dispatched to Astra: second decision to start a node before the first showing, because Codex is idle and wide and the summary's tiling pictures need this statement.
- 09:14Z: Neon's table agrees with Astra's (max 1.8e-13). Neon reviews `rb-toeplitz` r1.
- ≈09:15Z: page 1 "The roof on a circle" done (Opus, ea30942). Four linked views; hull of 360 samples refined by Newton with certified bounds. Muse critic r1 dispatched ≈09:16Z.
- ≈09:18Z: pipeline phase 1 done (Opus; `print/REPORT-W4-1.md`). Four rulings in; DESIGN.md §6 rewritten; `print/check/single.mjs` checks the single-file contract. Phase 2 (old documents, `bin/roofs-check`, README, SWITCH) waits until the first showing.
- 09:26Z: core numerics done (Opus, 3f229c0). Seed's guess "2 atoms can be strictly worse inside the flat triangle of cos 3θ" now computed: true (≈0 against −1 at m = 0); the same for cos 4θ off its diagonals. Figures dispatched 09:28Z.
- Gemini's weekly margin fell from +8.6 to +4.1 in 30 minutes (two Neon jobs): Neon used sparingly from here.
- ≈09:27Z: `rb-shape` draft (Astra, 1642017): sharp bound Σ(r_j − 2) ≤ k − 2 on the corners of flat polygons; explicit roofs for quadratics, cos 3θ, cos 4θ; a quartic family where a square splits into two triangles. Reviewed by a fresh Opus (Neon saved: Gemini margin). `rb-toeplitz` **accepted** after the author's fixes.
- Third decision to start a node early: `rb-bosons` (vital) to Astra, which is otherwise idle and wide.
- ≈09:47Z: summary v1 done (Opus, 9e51ecf). It found five pipeline faults (SVG titles break the single-file contract; `toc:` ignored; figure width hook inert; no keep-with-next before displays; stale `print/build/md`). Pipeline phase 2 dispatched (Opus, `pipe-2.md`): those five, then `--all`, determinism, `bin/roofs-check`, README, SWITCH on a copy.
- ≈10:00Z: **first showing reached.** Summary rebuilt by the orchestrator with the final figures: 4 pages, 0 warnings, single file passes rules 1–8. `rb-bosons` ACCEPT r1 (fresh Opus), minors with the author; `rb-shape` r2 running; `rb-formation` being written.
- ≈10:00Z: advisor told (t3_thread_send delivered). Widening: film script (Muse), page 2 "Bosons on a circle" (Opus), `rb-analysis` (Astra; its data feeds page 3 "Cooling").
- ≈10:01Z: film script (Muse, a8f585c): silent, 2 min 46 s, nine scenes following one state `m = 0.35 + 0.2i` from ensembles through the hull, the tiling, the certificate, the Toeplitz grid and the entropy roof to the bosons ("the same grid with constant diagonals unpinned"). Film v1 dispatched to Opus.
- `rb-bosons` **accepted**. Non-vital nodes started: `rb-closed`, `rb-schur` (Astra).
- ≈10:05Z: `rb-formation` draft (Astra, cc19762): `E_F = E_C = F(|x|)` on the real span, attained by the chord endpoints even among complex preparations; at `N = 48` the Bell state yields 0.86346 ebits per pair (from `runs/rebit/rb-formation/check.json`). Neon reviews.
- 10:06Z pace: Claude's margin is +6.8 and falling about 2 points an hour (I and four Opus delegates). From here: no new Opus job until one of the running four ends; Opus only for page 3, the paper prose and fixes.
- ≈10:08Z: `rb-analysis` draft (Astra): cooling selects, for `cos 4θ` at `m = 0`, all four corners with weight 1/4; a selection rule for every trigonometric polynomial; a continuous cost with two different cooling limits; Neon's curvature/thermal formulas need exactly two nondegenerate contacts. Review queued for Neon; page 3 "Cooling" (Opus) queued until an Opus job ends.
- Next: figures (Opus), then the summary (Opus prose) through the
  pipeline; critics on the figures and the page (Muse / Neon).

## First showing — REACHED ≈10:00Z (summary rebuilt with the final figures; advisor told)

| Part | State |
|---|---|
| numerics three ways | **done** 09:26: core (Opus, SDP+LP+hull, 3f229c0), Astra (dual exchange), Neon (interval-certified tangent search) agree on all 2885 rows to ≤ 1.9e-13; `test/rebit/test_agree.py` |
| 3–4 figures | **done** (bb952ef): `rebit/figures/{roof-hull,tilings,ensemble-dual,entropy-roof}.svg`; Muse critique r1 running |
| summary → HTML → PDF, no warning | **done** (9e51ecf): `rebit/summary.md` → `print/out/rebit-summary.pdf`, 4 pages, no warning, fidelity OK; single file written but its checker fails (inlined SVG `<title>`s), fixed in phase 2; captions to recheck against the revised figures |
| interactive page 1, single file | revised after critique (5916c85); first built (ea30942): `print/out/artifacts/rebit-roof.html`, 271 KiB; its own functions match `runs/rebit/core` to 2.4e-11; Muse critique r1 running |

## Verdicts

| Node | Author | Reviewer | Rounds | Verdict |
|---|---|---|---|---|
| rb-toeplitz (vital) | Astra | Neon | 1 | **accepted**: ACCEPT r1 (0 blockers, 0 majors; 6 minors, 4 nits, applied by the author); `reviews/rb-toeplitz.md` |
| rb-bosons (vital) | Astra | Opus (fresh) | 1 | ACCEPT r1 (`reviews/rb-bosons.md`): 0 blockers, 0 majors, 8 minors, 3 nits; all nine statements true as printed; 247 independent checks (full tensor product) pass — these serve as the independent implementation by another provider. **accepted** after the author's fixes (uniqueness of the tuned square is now Statement 7.1 with full proof) |
| rb-formation (vital) | Astra | Neon | 1 | ACCEPT r1 (`reviews/rb-formation.md`): 0 blockers, 0 majors, 5 minors, 4 nits; `E_F = F(\|x\|)` checked over all complex rays by an independent search (5.6e-10), `k²T_k → 1/(2 ln 2)` to k = 500, citations verbatim against local sources. Minors applied by the author (10:21 Z); **accepted**. The seed's extra logarithm in the truncation error is unnecessary: `T_k ~ 1/(2 ln 2 k²)` |
| rb-closed | Astra | Muse | 1 | ACCEPT r1 (`reviews/rb-closed.md`): 0 blockers, 0 majors, 5 minors, 3 nits; every formula attacked with the reviewer's own LPs (random states, centre, sides, rim, sphere), derivatives of `F` at 60 digits, Uhlmann, Yu, Wootters read locally. Open, numerical only: the clipped rim profile may hold for every `k`. Minors applied by the author; **accepted** |
| rb-analysis | Astra | Muse | 1 | ACCEPT r1 (`reviews/rb-analysis.md`): 0 blockers, 0 majors, 5 minors, 2 nits; nothing false; the reviewer's own Gibbs fit, LPs and finite differences agree (von Mises, leading gap, atom rule on square, triangle and unequal wells, chord curvature). Minors applied by the author; **accepted** |
| rb-schur | Astra | Muse | 1 | FIX NEEDED r1 (`reviews/rb-schur.md`): nothing false; one major (Statement 3 uses Brownian motion and optional stopping without definition or citation: not elementary); 5 minors, 6 nits. The reviewer confirmed every number in `nested-discs.json` and the convention `γ_n = conj(α_{n−1})` against Simon (2.8), (2.17), (2.18), Thms 2.1, 2.3, 3.1; the seed's Prop. C centre is false as the node says. Author revised all 12 findings (Statement 3 now from the Poisson kernel, Brownian picture a remark); `nested-discs.json` unchanged. Round 2 (`reviews/rb-schur-r2.md`): **ACCEPT**, every finding resolved; one new minor (a compressed continuity line resting on Simon). **Accepted** |
| rb-setup | Astra | Muse | 1 | ACCEPT r1 (`reviews/rb-setup.md`): 0 blockers, 0 majors, 4 minors, 2 nits; real measurements built from 60 random measures (up to 400 atoms, near the rim), every Born rule check passed. Minors applied; **accepted** |
| rb-real | Astra | Muse | 1 | FIX NEEDED r1 (`reviews/rb-real.md`): nothing false; one major (Statement 3 step 1 proves the chord cost but not the lower bound); 4 minors, 2 nits; circle against sphere grids, `1 − y²` (roofs 1 and `\|m\|²`), the quadratic gap, the witness criterion and the entropy roof all confirmed. Revised (lower bound by Jensen; a reflected-pair figure). Round 2 (`reviews/rb-real-r2.md`): **ACCEPT**, all resolved; one new nit (rb-formation missing from `depends`). **Accepted** |
| rb-table | Astra | Muse (with rb-symplectic) | 1 | review running; draft, not yet reviewed: seven rows (what the roof is, where its mixtures sit, the examples, the sphere) by four columns (geometry, matrices, certificates, bosons); all 28 cells cited, the Schur atom count and the four sphere cells "not yet reviewed", none open. Gaps: the leading finite-`N` gap coefficients for the cubic and quartic at general interior `m`; one finite programme for all quartic sphere moments. Checker: 32 citations resolve, 12 heights ≤ 3.5e-15 |
| rb-symplectic | Astra | Muse (queued) | — | draft, not yet reviewed: the circle of real pure states carries zero area form, the sphere adds the missing direction; real invertible filters are hyperbolic motions of the disc and carry every optimal ensemble with an exact change of weights; ratio roofs, concurrence (roof `\|x\|`, equal-cost chords horizontal), boosted `cos 3θ`, `cos 4θ` (exact non-polynomial roofs, tilted polygons) proved. Check ≤ 3.4e-6 on atom grids |
| rb-beyond (the user's question) | Astra | fresh Opus (Neon on hold) | — | draft, not yet reviewed: quadratic roof on the Bloch ball proved with every optimal ensemble; sphere moments as a fixed change of basis of the balanced partial transpose; "positive and positive after partial transpose" exact through degree 3, an explicit quartic where it fails (relaxed value 0, true roof > 0); no single finite SDP for the degree-6 moment body (Scheiderer). Hilbert 1888 cited through a survey (not read). Check: 19 cases, ≤ 2.6e-14. Fresh-Opus review r1 (`reviews/rb-beyond.md`): **FIX NEEDED**, nothing false, Statements 1–5 true and proved, every citation confirmed by number in the local copies; one major: the opening does not say what replaces the Toeplitz matrix (the partially transposed `2j`-boson state), suggests fixed-size failure from degree 4 where only degree 6 is proved (Scheiderer; degree 4–5 open for any fixed-size programme), and does not mark proved / read / open; minors (an unread 2⊗3 fact). Reviewer's one-line explanation: Blekherman–Smith–Velasco Thm 1.1. Revised by the author (new opening; Horodecki et al. Thm 3 fetched and read for the 2⊗3 step; check reproduces). Round 2 (`reviews/rb-beyond-r2.md`, Neon): **ACCEPT**, every finding resolved; Neon's own code: Statement 1 by 65 LPs on 25k–100k sphere grids (0 below the formula), Statement 2 for j = 1, 2, 3 (≤ 2.5e-14), Statement 3 in exact arithmetic (degree-4 test value 0, true roof ≥ 8.6e-5; a degree-6 test lifts the bound to 5.1e-4). **Accepted** |
| rb-shape (vital) | Astra | Opus (fresh) | 1 | FIX NEEDED r1 (`reviews/rb-shape.md`): nothing false; one major (k = 3, 4 not worked out in full; the reviewer derived an exact criterion for cubics: a flat triangle iff an explicit cubic has three roots on the circle, i.e. a point inside a deltoid); minors. Round 2 (`reviews/rb-shape-r2.md`): **ACCEPT** — major resolved, Statements 7–9 true and proved (300/300 cubics, 240/240 quartics, 12 hand-picked boundary cases, singleton count on 172 costs); minors (sources as local copies, a floating-point warning for the degree-16 test, wording) applied by the author with both proof simplifications (polygon bound from the slope tree; the quartic test starts from the factor left after three contacts); **accepted** |

## Claims that turned out false or were corrected

- (rb-symplectic, Astra) Neon's notes (`explore/rebit/ideas-neon.md` §3) give the wrong sign for the `rf-ratio` roof as a boosted `cos²θ`; both signs reduce to a filtered squared coordinate plus an affine term. The concurrence roof `\|x\|` is ruled by horizontal chords in the house orientation (the notes say vertical). Not yet reviewed.

- Seed §2 "contact set has at most k points": needs f − y ≢ 0 (an affine cost touches everywhere); seed §5 "quadratics: 2 atoms": needs |m| < 1 (Astra, numerics, 09:07Z). Both are edge-case precisions, not errors of substance (confirmed independently by `rb-shape`).
- Seed §4 Proposition C: the centre of the disc of admissible `c_n` is `a*𝕋^{-1}b`, not `b*𝕋^{-1}a` as written; and `γ_n = conj(α_{n−1})` in Simon's convention (read locally) (`rb-schur`, draft).
- Neon's candidate 5: the triangle *interiors* correspond bijectively; each open edge collapses to one point, and `γ₂` is undefined at a pure vertex (`rb-schur`, draft).
- Seed §5 `[GUESS]` "uniform error of degree-k truncation of the entropy cost ~ log k / k²": the logarithm drops out; the worst truncation error of the cost and of its roof is asymptotic to `1/(2 ln 2 · k²)` (`rb-formation`, draft, ≈10:05Z).
- Seed §6.2 "the one-body constraint involves only the first off-diagonal of G": incomplete. The first off-diagonal fixes `z + ix`, but the main diagonal fixes the `Y` marginal, which is not free (`rb-bosons`, draft, ≈09:45Z).
- Neon's idea 1 holds with a correction: orthogonality to the Toeplitz matrices holds after a rescaling of the observable; the tuned operator erases the minimum-energy gap, but the balanced four-boson state of `bo-gap` has tuned energy 1/3 (`rb-bosons`, draft).
- Seed §2 "the atoms are read off as the roots of a kernel vector": an arbitrary kernel vector of the optimal Toeplitz matrix can have extra roots on the circle; the least-degree kernel polynomial gives exactly the atoms. An affine cost can have a full-rank optimal matrix (`rb-toeplitz`, draft, 09:09Z).
- Seed §3 rates `[GUESS]` 1/M² (polynomial densities) and 1/G² (grids): proved, with matching examples at fixed interior means; for irregular grids the bound depends on the largest gap and adding points alone can leave a fixed error (`rb-toeplitz`, draft).

## Pictures: what the critics said and what changed

- Page 1, "The roof on a circle", critique r1 (Muse, `reviews/critic-web-roof-r1.md`): **7/10**. "The right facts in exemplary `series` dress, but they sit side by side and make the reader do the matching." First three: link the same atoms across all four views; open on `cos²θ` with `m` on a chord (the quartic teaches the exceptional case first); merge disc and mixture and draw `f(θ)` so the dual reads as a subtraction. Also a phone scroll trap and an impossible rim readout. Revision by Opus (5916c85): all ten findings acted on (atoms lit across all views in multiples of π; opens on `cos²θ` with a ring handle; disc and mixture merged; `f(θ)` drawn with the supporting plane, so the dual view is the shaded gap; phone scroll fixed). Rival readout: the two eigenstates of `m` instead of the Poisson mixture. Orchestrator's look at the shot `open-desk-light.png`: the rival readout prints two numbers ("costs 0.6923, 0.4898 more"), garbled: for round 2.

- Figures 1–4, critique r1 (Muse, `reviews/critic-fig-r1.md`): roof-hull 5, tilings 7, ensemble-dual 5, entropy-roof 4 (of 10). First three: re-shoot both roofs from below (from above, a lower hull reads as a hill: the critic rules for the brief); draw the dual curve over open atom rings so the touch at zero is seen; the entropy figure as the profile `F(|x|)`, and a new first figure of ensembles. Revision by Opus (c82d501): roofs from below (`cos 3θ`, low angle, a strip of the supporting plane along `z = 0.7`, the tiling as a map beside it); open atom rings with weights under the zeros; chords thinned to a tenth, flat faces untinted, a key panel; entropy as disc beside the profile `F(|x|)`; new first figure `ensembles`. Two findings done differently (whole supporting plane would hide the roof; the π tick read as "0.172π"). Round 2 (Muse, `reviews/critic-fig-r2.md`): `tilings` 8 and `entropy-roof` 8 **ACCEPT**; `ensembles` 7 (drop the evenly spaced rays, label the density), `roof-hull` 6 (plane strip only under the surface, the touching chord rim to rim), `ensemble-dual` 7 (label or delete the wrapped loop, move θ off the curve). Round 3 (final, Opus, 533bcaf): the three blocking changes made (rays and dashed triangle removed from `ensembles`, comb labelled "density"; `roof-hull` strip made opaque, chord rim to rim — the "slicing" was the see-through strip; wrapped loop deleted from `ensemble-dual`, axes added). Figures are final for printing; the round-3 changes themselves were not critiqued (rule: at most three rounds).

## Pipeline against "robust"

- Phase 2 (Opus, f47c23a; `print/REPORT-W4-2.md`): faults 1–5 and the link rule fixed and tested; four pipeline bugs found and fixed (`@label.` read as a list; native node titles lost; inline maths into the margin; the renderer's report never reached the build); deterministic (599 pages identical in a second build); `bin/roofs-check` added; the switch is one script, `print/switch.py`, run on a copy only. `bin/roofs-check` still exits 1: the stress test fails on **source** faults (16 displays too wide; about 20 `dag.md` rows disagree with their node files; `bo-lastparticle-sharp` cites H1/H2 unstated; `rb-table`'s table too wide; `rb-real` cited a figure not yet written, since written) and the node collection (557 pages) may not print within 6 GB.

| Criterion | State |
|---|---|
| `bin/roofs-pdf --all` clean, no warning | no: `tex2md --all` stops on `nodes/an-curvature.tex:1` (source fault); dictionary and old summary 0 warnings; nodes/plan/overview PDFs not built |
| built twice, same pages | not yet |
| converter, renderer, fidelity tests (native Markdown covered) | pass: renderer 13, converter 3, fidelity 19; fidelity covers native documents (fixture 41/41 formulas) |
| every page of paper and summary looked at | not yet |
| `print/README.md` in ten lines | not yet |
| `print/SWITCH.md` complete, run on a copy | not yet |
| `bin/roofs-check` | not yet |

## Decisions

- 10:57Z: `bin/quota-pace` says Gemini `go` (weekly +0.1, rule: used ≤ elapsed + 1); the hold I set at 10:33 was stricter than the rule. One Neon job, the round-2 review of `rb-beyond`, spares Claude (+5.3 and falling).

- ≈10:52Z: the pipeline's stress test fails on source faults and on memory for the 557-page node collection. Decision: the node collection is to be printed **one family per PDF** (split, not more memory); the source faults (wide displays, `dag.md` rows, unstated H1/H2, the wide `rb-table` table) go to a phase-3 job; Astra was idle at 10:59Z, so it starts now (Astra: +6.4, Claude is the scarce one), told to keep the paper's build working. `dag.md` rows are the orchestrator's to fix, from the job's list.

- 10:33Z: Gemini's weekly margin is −0.2: **Neon on hold**. The review of `rb-beyond` (brief: Neon or a fresh Opus) goes to a fresh Opus.

- 10:27Z: `rb-symplectic` keeps its id and does both halves: the brief's honest negative (the circle is not a phase space; what the sphere's area form adds), then Neon's proposal (`explore/rebit/ideas-neon.md` §3): real 2×2 matrices act on the disc as hyperbolic motions, chords to chords, and carry roofs to roofs. Each of Neon's consequences proved or marked numerical.

- 10:17Z: Gemini's weekly margin is +0.7, so Neon is held. The brief names Neon or a fresh Opus as reviewers of Astra's proofs; for the **non-vital** Astra nodes (`rb-closed`, `rb-schur`, `rb-analysis`, `rb-setup`, `rb-real`) Muse reviews instead (another provider, so CLAUDE.md rule 9 holds), to keep Claude's share for pictures and prose. Vital nodes keep Neon or a fresh Opus.

- 10:35Z (advisor): single-file pages must not link outside themselves (`nodes.html#rf-duality` led nowhere); steered into pipe-2 with a checker rule.

- 10:20Z: advisor's amendment (`waves/wave-04.md`, b21a7ce): node `rb-beyond` ("What generalises", the user's question about the sphere), author Astra, reviewer Neon or a fresh Opus; scheduled after the vital nodes' reviews, before the paper's last section. Task text ready: `waves/wave-04-tasks/rb-beyond.md`.

- ≈09:42Z: Neon's ideas (`explore/rebit/ideas-neon.md`, unreviewed): (1) zero-gap bosonic lifting — steered into the running `rb-bosons` author to prove, refute or leave open; (2) the witness tree and the count of singletons — for `rb-shape` round 2 or a new node; (3) hyperbolic (PSL(2,ℝ)) equivariance, proposed to replace `rb-symplectic` with `rb-hyperbolic` — decided when that node is dispatched; (4) curvature and thermal fluctuations — for `rb-analysis`; (5) a Schur law for chords — for `rb-schur`.

- 09:37Z: **orientation** of every rebit picture and text: the disc is the complex plane of `m = z + ix`, `z` to the right, `x` up (as the page and figures already draw it); chords are named by equation (`z = const`, `x = const`), never "vertical"/"horizontal" (the figure author found the seed's and FINDINGS' "vertical" ambiguous).
- 09:37Z: the figures' 3D roofs are drawn from above (the tiling sits under the roof as its shadow); the brief said "seen from below". Left to the critic's ruling.

- 09:01Z: `rb-toeplitz` started before the first showing (Astra's margin is wide; it is the summary's
  central statement). No other node until the first showing.
- Independent numerics use different methods as well as different providers, so agreement tests the
  mathematics (primal SDP / dual semi-infinite LP / geometric search), not only the code.

## Open

- `refs/NEW-wave04.md` is git-ignored (all of `refs/` except `refs/README.md`): the new sources of this wave must be added to the tracked index `refs/README.md` at the end.

- Queue: reviews of `rb-analysis`, `rb-closed`, `rb-schur` (Neon, when free; or a fresh Opus); page 3 "Cooling" (Opus, when an Opus job ends); `rb-beyond` (Astra, after the vital reviews); the paper (Opus prose, after `rb-shape` and `rb-formation` reviews); nodes `rb-symplectic`/`rb-hyperbolic`, `rb-table`.

- `summary/summary.tex` (CLAUDE.md rule 10) not yet updated for `rb-toeplitz` accepted: to do with the next status change.

## Quota

Start (08:56Z): Claude 1% of week (10.1% elapsed), Codex 39% (53.2%), Gemini 35% (43.6%), Muse no window.
