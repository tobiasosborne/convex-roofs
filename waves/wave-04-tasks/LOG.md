# Dispatch log, wave 4

Task texts: the files in this folder (`_common.md`, `_numerics-spec.md`, one file per job). All
delegates started with T3 Code's `delegate_task`. Targets: Opus = `claudeAgent` `claude-opus-5-5`
effort high; Astra = `codex` `gpt-6.2-astra` xhigh; Neon = `antigravity` `gemini-4-neon` high;
Muse = `muse` `muse-wonder-full-1.0` high. At most one Neon and one Muse running at any time.

| Time (UTC) | Job | Task file | Target | Task id (suffix) | Outcome |
|---|---|---|---|---|---|
| 09:01 | numerics, core (`src/rebit/`) | num-core.md | Opus | …5accb99 | done 09:26; committed 3f229c0; 23 tests; three methods within core ≤ 4.2e-10; three implementations agree ≤ 1.9e-13; 2-atom gap inside c3 triangle confirmed (≈0 vs −1 at m=0); same for c4 off diagonals |
| 09:01 | numerics, independent (dual exchange) | num-astra.md | Astra | …8770e68 | done 09:07; 2885 rows, err_est ≤ 5.9e-11; closed forms agree to 3.8e-15; 24 tests pass; two seed caveats (affine cost; pure state = 1 atom) |
| 09:01 | numerics, independent (chords and triangles) | num-neon.md | Neon | …a0651e | done 09:12; 2885 rows, interval-certified, err ≤ 2.7e-13; 31 tests; agrees with Astra to 1.8e-13 (q4), ≤ 4.2e-15 elsewhere; c3/c4 outer chords parallel; q4: two flat triangles joined by a ruled bridge |
| 09:01 | pipeline phase 1 (rulings, native Markdown, figures, single file) | pipe-1.md | Opus | …e00c91c | done ≈09:18; committed (see report); native fixture → PDF and single file, no warning; dictionary 0 warnings; nodes 0 unresolved refs; tex2md --all stops on an-curvature.tex:1 (3-argument nodehead) |
| 09:01 | interactive page 1, "The roof on a circle" | web-roof.md | Opus | …502bf5f | done ≈09:15; committed ea30942; 271 KiB single file; Node test vs core ≤ 2.4e-11; 8 tests |
| 09:01 | author rb-toeplitz (vital) | rb-toeplitz.md | Astra | …e57b53e | done 09:09; draft committed 2979a3f; check: 24 cases deg 2–5 vs 4096-grid LP, max diff 3.4e-6; corrects seed (kernel vector may have extra roots: least-degree kernel polynomial gives exactly the atoms; affine cost can have full-rank optimum); both 1/M², 1/G² rates proved with matching examples (irregular grids: depends on largest gap) | review waits for Neon |
| 09:12 | author rb-shape (vital) | rb-shape.md | Astra | …ccea7 | running |
| 09:14 | review rb-toeplitz r1 | review-rb-toeplitz-r1.md | Neon | …2d0 | done; ACCEPT r1 (0 blockers, 0 majors, 6 minors, 4 nits); reran check; independent Clarabel/HiGHS attack suite |
| ≈09:16 | critic of page 1, round 1 | critic-web-roof-r1.md | Muse | …635385 | done ≈09:19; 7/10; top three: link atoms across views, open on cos²θ and a chord, merge disc+mixture and draw f(θ) |
| 09:20 | page 1 revision after critique r1 | web-roof-r2.md | Opus | …6a8bc | done ≈09:33; committed 5916c85; all ten findings acted on; 9 tests; ≤1e-14 vs core |
| 09:25 | rb-toeplitz: apply r1 minors | rb-toeplitz-fix1.md | Astra | …c77c | done; all ten findings applied; check reproduced → rb-toeplitz **accepted** |
| 09:25 | ideas: what the rebit list misses | ideas-neon.md | Neon | …b155 | done ≈09:42; `explore/rebit/ideas-neon.md`, five candidates (unreviewed); #1 steered into rb-bosons |
| 09:28 | figures 1–4 | fig-1.md | Opus | …1c42 | done ≈09:35; committed bb952ef; four SVGs, deterministic, light/dark previews; roofs drawn from above (tiling as shadow) |
| 09:28 | review rb-shape r1 (vital) | review-rb-shape-r1.md | Opus (fresh) | …f42 | done ≈09:46; FIX NEEDED r1: one major (k = 3, 4 not in full; reviewer derived a deltoid criterion for cubics, 150/150), nothing false |
| 09:28 | author rb-bosons (vital) | rb-bosons.md | Astra | …5d | done ≈09:45; draft committed 3950b07; corrects seed §6.2 (main diagonal fixes the Y marginal); Neon idea 1 proved (one k-body operator attains the roof at every N ≥ k); quadratic levels; entropy (log N)/N |
| 09:37 | summary v1 through the pipeline | summary-1.md | Opus | …c7 | done ≈09:47; committed 9e51ecf; 4 pages, PDF no warning, fidelity OK; single file fails checker (inlined SVG titles); 5 pipeline faults reported |
| 09:37 | critic of figures 1–4, round 1 | critic-fig-r1.md | Muse | …87a | done ≈09:41; roof-hull 5, tilings 7, ensemble-dual 5, entropy-roof 4 (of 10) |
| 09:39 | figures revision after critique r1 | fig-r2.md | Opus | …a3ca3 | done ≈09:55; committed c82d501; all 11 findings answered; new ensembles.svg |
| 09:44 | rb-shape: revise after r1 | rb-shape-fix1.md | Astra | …802 | done ≈09:55; committed 146b0a1; Statements 7 (cubic deltoid), 8 (quartic classification, degree-16 root test), 9 (slope tree, singleton count); 96/96 classifications match |
| 09:46 | review rb-bosons r1 (vital) | review-rb-bosons-r1.md | Opus (fresh) | …4a6 | done; ACCEPT r1 (0 blockers, 0 majors, 8 minors, 3 nits); 247 independent checks (full tensor product, no shared code) pass |
| 09:47 | pipeline phase 2 (faults from the summary; --all; determinism; roofs-check; README; SWITCH on a copy) | pipe-2.md | Opus | …081 | done (f47c23a): see REPORT-W4-2; roofs-check fails on source faults only |
| 09:48 | summary v1.1: captions and order for the revised figures | summary-2.md | Opus | …e4e | done; v1.1, 4 pages, no warning; single file passes |
| 09:48 | critic of figures, round 2 | critic-fig-r2.md | Muse | …bae | done; tilings 8 ACCEPT, entropy-roof 8 ACCEPT, ensembles 7, roof-hull 6, ensemble-dual 7 (one blocking change each) |
| 09:51 | figures round 3 (final): three blocking changes | fig-r3.md | Opus | …240 | done; committed 533bcaf; figures final (round 3 of 3) |
| 09:56 | review rb-shape r2 (vital) | review-rb-shape-r2.md | Opus (fresh) | …958 | running |
| 09:56 | author rb-formation (vital) | rb-formation.md | Astra | …33e | done ≈10:05; draft committed cc19762; E_F = E_C = F(|x|); truncation ~ 1/(2 ln2 k²), the seed's log drops out; levels (log N)/N |
| 09:57 | rb-bosons: apply r1 minors | rb-bosons-fix1.md | Astra | …424 | done; all findings applied; checks reproduced → rb-bosons **accepted** |
| 09:58 | film script | film-script.md | Muse | …348 | done ≈10:01; committed a8f585c; silent, 2:46, 9 scenes |
| 09:58 | interactive page 2, Bosons on a circle | web-bosons.md | Opus | …213 | done: page 2 built; 17/17 page tests with page 1, single-file rules 1–9; levels match data to 4e-8 with certificates < 6.4e-9 |
| 09:58 | author rb-analysis | rb-analysis.md | Astra | …798 | done ≈10:08; draft committed; cooling selection rule; cos 4θ at 0 cools to all four corners at 1/4; a continuous cost with two cooling limits; cooling.json for page 3 |
| 10:00 | page 1: readout fault and self-check before publication | web-roof-r2fix.md | Opus | …6b53 | done; committed ec9d7e6; rival readout fixed + four more readout faults; advisor told "ready to publish" |
| 10:00 | (steer) pipe-2: single-file links must resolve inside the file; checker rule | — | Opus (pipe-2) | …081 | steered |
| 10:02 | film v1 from the script | film-1.md | Opus | …df7 | done (ed3c9d7): 2:46 silent, 1080p 4.1 MB, 720p 1.4 MB, captions; every on-screen number asserted against src/rebit and runs/rebit |
| 10:05 | critic of page 1, round 2 | critic-web-roof-r2.md | Muse | …973 | done; 8/10; two blocking (cos 4θ centre: unused corners unmarked; click outside the disc jumps to the rim) |
| 10:05 | author rb-closed | rb-closed.md | Astra | …17f4 | done; draft committed; 4 costs × 577 states vs astra/neon tables ≤ 4.1e-15 |
| 10:05 | author rb-schur | rb-schur.md | Astra | …6de7 | done; draft committed; seed disc centre corrected to a*A^{-1}b; γ_n = conj(α_{n−1}) in Simon's convention; candidate 5 holds for interiors only |
| 10:06 | review rb-formation r1 (vital) | review-rb-formation-r1.md | Neon | …d7b | done; ACCEPT r1 (0 blockers, 0 majors, 5 minors, 4 nits); independent HJW search, LP, SDP, projectors |
| 10:10 | author rb-setup and rb-real | rb-setup-real.md | Astra | …267 | done: drafts; measurement check 1.5e-13, 140 roof comparisons 7.4e-12 |
| 10:15 | rb-shape: apply r2 minors | rb-shape-fix2.md | Astra | …4a4 | done: r2 findings and both simplifications applied; checker 4 examples, 11 family members, 144 random costs, 6 collisions; node accepted |
| 10:15 | page 1 round 3 (final): two blocking changes | web-roof-r3.md | Opus | …8e8 | done (aacf9b5): both blocking changes; tests 10/10, single-file rules 1–9, desk and phone probes clean |
| 10:17 | rb-formation: apply r1 minors | rb-formation-fix1.md | Astra | …ad2 | done: nine findings applied; checks reproduce; node accepted |
| 10:17 | review rb-closed r1 | review-rb-closed-r1.md | Muse | …a0d | done: ACCEPT r1 (0 blockers, 0 majors, 5 minors, 3 nits); own LPs at random states, centre, sides, rim and sphere; F' derivatives at 60 digits |
| 10:22 | critic of page 2, round 1 | critic-web-bosons-r1.md | Astra | …a76429 | done: 6/10, three blocking (entropy wording at the rim; rounded state keys and outside clicks; stale pinned cell when N shrinks) |
| 10:22 | node rb-beyond "What generalises" | rb-beyond.md | Astra | …8671a3 | done: lead 3 proved (all optimal ensembles, repeated λ_min); lead 2 proved; PSD+PPT exact to degree 3, explicit quartic counterexample; no single finite SDP for the degree-6 moment body (Scheiderer); Hilbert 1888 not read; check 19 cases ≤ 2.6e-14 |
| 10:22 | interactive page 3 "Cooling" | web-cooling.md | Opus | …032b | done (622abeb): four plates, six costs (adds "unequal wells"); 7/7 tests; against cooling.json ≤ 1.9e-9, roof.csv ≤ 9e-15; corrected the task text: the price closes like ½τ log(1/τ), not √τ |
| 10:25 | rb-closed: apply r1 minors | rb-closed-fix1.md | Astra | …3b70 | done: all findings applied; check reproduces; node accepted |
| 10:25 | review rb-analysis r1 | review-rb-analysis-r1.md | Muse | …156c | done: ACCEPT r1 (0 blockers, 0 majors, 5 minors, 2 nits); own Gibbs fit by root-finding, cold roof by LPs, von Mises, leading gap, atom rule (square, triangle, unequal wells), chord curvature by finite differences, 15 rows of cooling.json |
| 10:27 | node rb-symplectic (the honest negative, then the disc's hyperbolic symmetry) | rb-symplectic.md | Astra | …dea6 | done: draft; negative half proved; filters act as hyperbolic motions and carry optimal ensembles with an exact reweighting; three leads proved in corrected form; check ≤ 3.4e-6 (grid), 7.1e-15 against the accepted formula |
| 10:27 | page 2 round 2: three blocking + findings 4–8 | web-bosons-r2.md | Opus | …c4fc | done: three blocking fixed, each with a test failing before (probe 2/11 → 11/11); findings 4–8 done; 28/28 page tests |
| 10:34 | rb-analysis: apply r1 minors | rb-analysis-fix1.md | Astra | …b69b | done: seven findings applied; check reproduces (stamps only); node accepted |
| 10:34 | review rb-schur r1 | review-rb-schur-r1.md | Muse | …2e6e | done: FIX NEEDED r1 (0 blockers, 1 major: Brownian step not elementary; 5 minors, 6 nits); nested-discs.json confirmed |
| 10:37 | review rb-beyond r1 (fresh Opus; Neon on hold) | review-rb-beyond-r1.md | Opus | …008d | done: FIX NEEDED r1 (0 blockers; 1 major: the opening; minors, nits); Statements 1–5 true; all citations confirmed by number |
| 10:40 | node rb-table "The same statement four times" | rb-table.md | Astra | …6fb2 | done: 7 rows × 4 columns, 28 cells cited (5 not yet reviewed, 0 open); two gaps; checker 32 citations, 12 heights ≤ 3.5e-15 |
| 10:41 | critic of page 3, round 1 | critic-web-cooling-r1.md | Astra | …9b29 | done: 5/10, four blocking (quartic roof above a feasible mixture at one state; weight fit fails for unequal wells; temperature controls reversed; "narrower wells win less" false off-centre) |
| 10:41 | rb-schur: revise after r1 (one major) | rb-schur-fix1.md | Astra | …100f | done: all 12 findings; Statement 3 now from the Poisson kernel; data reproduce byte for byte |
| 10:41 | review rb-setup and rb-real r1 | review-rb-setup-real-r1.md | Muse | …3f | done: rb-setup ACCEPT r1 (4 minors, 2 nits); rb-real FIX NEEDED r1 (1 major: lower bound in St. 3 step 1 missing; 4 minors, 2 nits); nothing false |
| 10:43 | summary v1.2: statuses only (Sonnet: a cheap job for a bookkeeping change) | summary-3.md | Sonnet | …f38 | done: statuses only; 4 pages, 0 warnings; single file rules 1–9 |
| 10:47 | critic of page 2, round 2 | critic-web-bosons-r2.md | Astra | …7571 | done: 8/10 CHANGES (blocker 1 partly: entropy at m = ±1; new blocker: opening caption; phone label ×8.7 vs ×7.4) |
| 10:49 | figures 4–6: schur-discs, boson-matrix, cooling | fig-4.md | Opus | …aad | done: three figures light and dark, deterministic; caption errors caught by the author (checkerboard; "nested") |
| 10:46 | rb-setup and rb-real: apply r1 | rb-setup-real-fix1.md | Astra | …7705 | done: all findings in both; rb-real lower bound by Jensen; checks reproduce; rb-setup accepted |
| 10:46 | critic of film v1, round 1 | critic-film-r1.md | Muse | …c2f1 | done: 6/10, four blocking (scene 7 false on screen: operator and rescaling unnamed, limit unbounded; scene 7 matrices; scene 4 labels and a negative |q|² mid-motion; scene 6 rings off the chord; pace) |
| 10:50 | page 3 round 2: four blocking + others | web-cooling-r2.md | Opus | …c134 | done (7c79190): four blocking fixed, each with a test failing on r1 (maths 0/6 → 6/6; browser 11/28 → 28/28); 32/32 page tests |
| 10:49 | rb-beyond: revise after r1 (the opening) | rb-beyond-fix1.md | Astra | …c1 | done: all findings; new opening (what replaces the Toeplitz matrix; exact to degree 3, this test fails at 4, no finite programme from 6, 4–5 open); Horodecki Thm 3 fetched and read; check reproduces |
| 10:50 | page 2 round 3 (final): three changes | web-bosons-r3.md | Opus | …8325 | done: three changes, each with a test failing on r2; single file rules 1–9 |
| 10:51 | film round 2: four blocking + others | film-r2.md | Opus | …a77 | done (e68ef52): four blocking fixed; frame-level check in make.py (4980 frames, 0 problems; it found five more faults); caption rule tightened |
| 10:51 | review rb-schur r2 | review-rb-schur-r2.md | Muse | …d0 | done: ACCEPT r2 (major resolved; all minors and nits fixed; one new minor) |
| ≈10:52 | paper v1 "Convex roofs on a circle" | paper-1.md | Opus | …a70e | done (ebdea10): 35 pages, eight figures, 0 warnings, 839 formulas pass fidelity, single file rules 1–9; five pipeline faults reported |
| ≈10:52 | critic of figures 4–6, round 1 | critic-fig4-r1.md | Astra | …9e13 | done: schur-discs 5/10, boson-matrix 7/10, cooling 7/10; labels too small at journal width; all numbers confirmed independently |
| 10:54 | review rb-real r2 | review-rb-real-r2.md | Muse | …5776995 | done: ACCEPT r2 (all resolved; one new nit) |
| 10:58 | review rb-beyond r2 (Neon: the tool says go) | review-rb-beyond-r2.md | Neon | …f8 | done: ACCEPT r2 (all resolved; own checks of Statements 1–3 incl. exact 16D arithmetic; Horodecki Thm 3 says what is used) |
| 10:58 | review rb-symplectic and rb-table r1 | review-rb-symplectic-table-r1.md | Muse | …836d | done: rb-symplectic ACCEPT r1 (5 minors, nits); rb-table ACCEPT r1 (5 minors: a stale mark, four citations one statement off; nits); nothing false |
| 10:59 | pipeline phase 3: split collection, source faults, DAG mismatch list | pipe-3.md | Astra | …f2a6 | done: roofs-check exit 0, 682 pages in 18 documents identical in two builds; 10 family volumes, 258 cross-family links; 16 displays at 100%; rb-table print layout; 20 DAG status mismatches listed (reconciled by the orchestrator) |
| 11:01 | critic of page 3, round 2 | critic-web-cooling-r2.md | Astra | …8d | done: 8/10 CHANGES (#4 partly: entropy width at π; new: corner highlight at the square centre; 360 px clipping of endpoint weights) |
| 11:01 | page 2: fix clipping at 360 px (advisor's request) | web-bosons-clip.md | Opus | …a0 | done: readout two columns, strip wraps; browser check 2298 failures → 0 over 72 states; desktop byte-identical |
| 11:01 | figures 4–6 round 2 | fig-5.md | Opus | …9f | done: all six findings; smallest text 7.0 pt at journal width; deterministic |
| 11:08 | page 3 round 3 (final): three changes | web-cooling-r3.md | Opus | …6f68 | done: blockers 4, 8, 9 fixed with tests that fail on r2 (well at π now tested as a parabola per contact; corner dots by column; two-line end labels); 16 probe checks fail on r2, pass now; 33/33 page tests; two small items left open in README |
| 11:09 | rb-symplectic: apply r1 minors; rb-real depends nit | rb-symplectic-fix1.md | Astra | …85fd | done: six findings; Loustau read locally; 38 comparisons reproduce; rb-real depends fixed; node accepted |
| 11:10 | critic of film, round 2 (Astra: Muse on hold) | critic-film-r2.md | Astra | …299f | done: 8/10 CHANGES; all round-1 blockers resolved; two new (visible weights sum to 2 in a blend at 0:18; a caption calls the roof a matrix at 1:42) |
| 11:14 | independent reading of paper v1 (Astra: Muse on hold) | read-paper-1.md | Astra | …02e4 | done: NOT READY (3 blockers: §9 real density matrices, §10 quadratic contacts, §13 compactness and convergence hypotheses; 6 majors; 4 minors); checker matched 41 table values, 2885 roof rows |
| 11:15 | film round 3 (final): two changes | film-r3.md | Opus | …b2 | done: weights of one mixture at a time through the blend; frame check now rejects shown weights not adding to 1 (tested on the old film); caption at 1:42 ends "…is the roof." at 18.4 chars/s; 4980 frames, 0 problems; findings 7–9, 12 left open |
| ≈11:20 | paper v2 after the reading | paper-2.md | Opus | …a80e | running |
| 11:23 | page 3 critique round 3 (last) | critic-web-cooling-r3.md | Astra | …7ebb | done: 8.5/10 CHANGES (round 3 of 3); round-2 findings 5, 8, 9, 10 resolved, 4 partly (just off the real axis a smooth well is called not a parabola); new: label \"at 1.75π\" lights 1.25π; README open items do not mislead |
| 11:27 | rb-table: the review's five minors | rb-table-fix1.md | Astra | …1b2a | done: minors 1–5 applied (review marks, scope sentence, four citations, weight sentences, local meanings); checker 34 citations, 12 heights ≤ 3.5e-15; rb family volume built, pages 150–156 inspected; **rb-table accepted** |
| 11:27 | film critique round 3 (last) | critic-film-r3.md | Astra | …e2a6 | done: 9/10 ACCEPT; round-2 blockers resolved; 7–9 partly, 12 minor (cue order); 4980 frames pass; found `make.py --check` deletes the 17 stills (originals intact) |
| 11:29 | page 3: the last critique's two fixes (no further round; the critic's probes are the test) | web-cooling-r4.md | Opus | …9ef2 | done: both fixed (kink sentence only for the entropy's real-axis contacts, decided from cost and contact; each end label carries its contact); 3 new tests fail on r3, 36/36 page tests; critic's nearby.py and label-hover.py rerun by the orchestrator: pass; **page 3 final** |
| 11:36 | `summary/summary.tex` up to date with `dag.md` (rule 10; last updated wave 2) | summary-tex.md | Neon | …9980 | running |
| 11:41 | site front page: repository version and one-file version with the published addresses | site-1.md | Opus | …9b | running |
