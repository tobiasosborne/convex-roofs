# Wave 5 report — PAUSED 2026-12-09 16:00Z

Orchestrator: Claude Opus 5.5. Started 2026-12-09 13:20Z. Brief: `waves/wave-05.md` (cc0c53d).
Dispatch log: `waves/wave-05-tasks/LOG.md`. Pace log: `waves/wave-05-pace.md`. Status lives in
`dag.md`; nothing below is "proved" unless its row says accepted. The first section is the handoff;
the running record kept during the wave follows it.

## Paused 2026-12-09

Paused at 16:00Z on the user's instruction ("please wind up work; update handoffs, commit and push
all work"), relayed by the advisor. Nothing new was dispatched after 15:10Z. A fresh orchestrator can
resume from this section, `dag.md`, `waves/wave-05.md` and `waves/wave-05-tasks/` alone.

### Where things are

Track A (wave-3 drafts, general case; `.tex` nodes) and track B (the qubit; `nodes/qb-*.md`). "r1"
= review round 1. Reviews are `reviews/<id>.md`; author responses `reviews/<id>-response.md`.

| Node | Track | Status (`dag.md`) | Round | Author | Reviewer | Last commit |
|---|---|---|---|---|---|---|
| an-equation (vital) | A | **accepted** | r1 ACCEPT | Opus | Muse | b1e9511 |
| bo-limits (vital) | A | **accepted** (three r2 minors applied) | r1 FIX NEEDED, r2 ACCEPT | Opus | Astra | 7749598 |
| bo-lastparticle sharpening (`nodes/bo-lastparticle-sharp.tex`) | A | **accepted** (row `bo-lastparticle`); nine minors to Astra, **not applied** | r1 ACCEPT | Astra | Opus | 5d43346 |
| bo-hbar | A | draft, fix needed after r1 (blocker), round 2 written | r2 review pending | Opus | Astra | 0a994bc |
| rf-width | A | draft, fix needed after r1 (two majors), round 2 written | r2 review pending | Opus | Astra | 0a994bc |
| al-grid | A | draft, finished for review | r1 pending | Opus | — | 65bba4a |
| bo-toeplitz | A | draft, finished for review | r1 pending | Opus | — | 65bba4a |
| rf-fisher | A | draft, finished for review | r1 pending | Opus | — | 9cfb155 |
| al-entropic | A | draft, finished for review | r1 pending | Opus | — | 9cfb155 |
| al-flow | A | draft, finished for review (its 'Unfinished' remark lists what is unreviewed) | r1 pending | Opus | — | this commit |
| sh-rates | A | draft, untouched in wave 5 (resume: `reviews/sh-rates-response.md`) | — | Opus | — | wave 3 (response file this commit) |
| bo-rate, sh-series, bo-locc, an-fieldfit, an-curvature, an-ldp, co-level, co-grid, co-interval, nv-novelty | A | draft, untouched since wave 3 (read each file's "Unfinished") | — | Opus / Astra (bo-rate) | — | wave 3 |
| qb-setup | B | draft, fix needed after r1 (four majors), round 2 written | r2 review pending | Opus | Astra | 7749598 |
| qb-moments (vital) | B | **accepted**; five minors + five nits to Astra, **not applied**; second implementation by another provider still owed | r1 ACCEPT | Astra | Opus | e6f8a7f |
| qb-formation (vital) | B | **accepted**; eleven minors to Astra, **not applied** (its `depends` line too); the reviewer's own implementation in `scratch/review-qb-formation/` (untracked) | r1 ACCEPT | Astra | Opus | b9bb23e |
| qb-symmetry | B | draft, fix needed after r1 (four majors), round 2 written | r2 review pending | Opus | Astra | 7749598 |
| qb-bosons | B | draft, **unfinished** (statements 1–5 and proofs written; numbers missing; eight `{{…}}` placeholders) | — | Opus | — | this commit |
| qb-hull (vital), qb-symplectic, qb-cooling, qb-table | B | open, not started | — | Astra / Muse or Astra / Opus / — | — | — |

Also: `dictionary.tex` § "The qubit" (6a151e7); `CLAUDE.md` layout row `qubit/`; `nodes/main.tex`
now includes `an-equation`, `bo-limits`; `summary/summary.tex` up to date with `dag.md` at the pause.
`qubit/summary.md` not started.

### Review queue, in order

All need a reviewer of another provider than the author (Opus authors: Astra, Muse or Neon).

1. `bo-hbar` r2 — review `reviews/bo-hbar.md` (r1, blocker), revision task `waves/wave-05-tasks/bo-hbar-rf-width-r2.md`, response `reviews/bo-hbar-response.md` "Round 2". Same reviewer (Astra) preferred.
2. `rf-width` r2 — `reviews/rf-width.md`, task `bo-hbar-rf-width-r2.md`, response `reviews/rf-width-response.md` "Round 2".
3. `qb-setup` r2 — `reviews/qb-setup.md`, task `waves/wave-05-tasks/qb-setup-symmetry-r2.md`, response `reviews/qb-setup-response.md`.
4. `qb-symmetry` r2 — `reviews/qb-symmetry.md`, task `qb-setup-symmetry-r2.md`, response `reviews/qb-symmetry-response.md`.
5. `al-grid` r1, 6. `bo-toeplitz` r1, 7. `rf-fisher` r1, 8. `al-entropic` r1, 9. `al-flow` r1 — responses `reviews/<id>-response.md`; task texts for the finishing jobs `finish-al-grid-bo-toeplitz.md`, `finish-rf-fisher-al-entropic.md`. No review task text is written yet for 1–9: model them on `review-bo-limits-r2.md` (round 2) and `review-bo-hbar-rf-width-r1.md` (round 1).

Round 2 is final for these (none is vital): ACCEPT with only minors, else REJECT to the advisor.

### What was running at the pause, and how it was left

- `qb-bosons` author (Opus, …dab0917a, task `qb-bosons.md`): stopped cleanly at about 16:05Z on
  request. Node written with an "Unfinished" section; its level run (`src/qubit/bosons/levels.py`,
  about 40 minutes under `bin/light`) was killed after 194 of 279 brackets before writing, the
  rounding run never started, so `runs/qubit/qb-bosons/` does not exist; 28 tests pass in 17 s. To
  resume: run the scripts as their headers say, then fill the placeholders with
  `scratch/qb-bosons/tables.py` (untracked: the next author must recreate it if `scratch/` is gone).
  Found false while writing: a degenerate mixture of condensates is not always rounded with zero
  error (split into cat vectors, `e_2 > 0`); Statement 5(c) takes an explicit split.
- `al-flow` + `sh-rates` finishing (Opus, …a70b3024, task `finish-al-flow-sh-rates.md`): told to stop
  at 15:59Z; stopped cleanly at about 16:03Z. `al-flow` is finished for review: self-attack found no false
  statement, two wrong citations fixed (`rf-duality` 3(c), 3(d); uniqueness from `rf-duality` St. 4, not
  `bo-lift`), St. 1(d), 1(e) and H2 sharpened, "On the circle" and "On the sphere" added (the circle
  transfer `τ ln(π/2h)` unreviewed), check passes and `runs/al-flow/check.txt` rewritten. `sh-rates` was
  not started: the file is the wave-3 draft; `reviews/sh-rates-response.md` says where to resume.
- Nothing else was running. No Astra, Muse or Neon delegate was running at the pause.
- `bin/roofs-check`: no print source (`rebit/`, `print/`) changed this wave, so the full check was
  not needed; `bin/roofs-check --quick` was run at the pause anyway and passed (converter, renderer,
  fidelity, single-file contract). The new `qb-*.md` nodes have not been through the print pipeline.

### Next five actions, in order

1. Read `bin/quota-pace`. Dispatch Astra (when Codex is `go`; this wave paused Astra below +1 margin
   by its own rule, see Decisions 14:24Z) for the round-2 reviews of `bo-hbar` + `rf-width`, then of
   `qb-setup` + `qb-symmetry` (queue items 1–4); write the review task texts first.
2. Opus: finish `sh-rates` (from `reviews/sh-rates-response.md`) and `qb-bosons` (run its two
   scripts, fill the placeholders, remove "Unfinished").
3. Round-1 reviews of `al-grid`, `bo-toeplitz`, `rf-fisher`, `al-entropic`, `al-flow` (queue 5–9): Muse or Neon
   when on `go`, else Astra.
4. Astra, one job: apply the minors of its three accepted texts (`reviews/bo-lastparticle-sharp.md`
   nine; `reviews/qb-moments.md` five and five nits; `reviews/qb-formation.md` eleven, with its
   `depends` line); then author `qb-hull` (vital).
5. Neon (when on `go`): the second implementation of `qb-moments` and `qb-formation` sharing no code;
   Astra: the referee reading of `explore/symplectic-2/`; then `qb-symplectic`, `qb-cooling` (Opus),
   `qb-table`, the figures and `qubit/summary.md` (Opus), critiqued by Muse.

### Not started (from the brief)

`qb-hull`, `qb-symplectic`, `qb-cooling`, `qb-table`; `qubit/summary.md` and its figures; the Neon
second implementation and the Neon ideas job; the nine `nv-novelty` corrections to accepted nodes'
prior-work remarks; the Book changes to `rf-duality` and `bo-lift`; the Astra referee reading of
`explore/symplectic-2/`; the wave-3 drafts listed in the table as untouched.

### Every claim found false this wave

1. `an-equation` (wave-3 draft), opening paragraph: "the graph bends up in no direction"; it bends
   *down* in no direction. No numbered statement affected.
2. `bo-limits` (wave-3 draft): a sentence of step ⟨1⟩1 (the middle term vanishes); the value quoted for
   `n = 10` was the `n = 9` value. In round 1: the displayed window bounded successful sequences
   from above (wrong; and when `E_C = 0` every sequence works); the open question about "another
   observable" is answered by a one-boson observable (Astra).
3. **The advisor's brief, lead 6 of `qb-formation`** ("beyond two qubits the entropy is no function of
   a quadratic"): false as stated for the 2×3 examples computed; the pure entropy is still `F(√q)` with
   `q` quadratic; what fails is applying it after the quadratic's roof (example Flag; Osborne Eq. (25)).
4. **The advisor's brief, row `qb-symmetry`** ("local filtering of two qubits is such a push", a push of
   the ball onto itself): a local filter maps the sphere of `V` to the sphere of `KV`, the same ball only
   when `KV = V`. Also: roof covariance under a push needs no homogeneity; homogeneity gives only the
   scaling law (`qb-symmetry`, under review).
5. `bo-hbar`, St. 5(2) as revised in wave 5: "the constant cannot be lowered" at fixed displacement is
   false (Astra: 9/16 → 5/16 for every `s, N`).
6. `rf-width` check: sampled extrema stated as continuum bounds (mixed cost `xz + y³/2`: exact gap 1,
   grid 0.99996638).
7. Sukhorukova–Ugon–Yost Eqs. (5)–(6) as printed (cited by `rf-width`): sign and set error in the
   source.
8. `qb-setup` draft: allowed a two-qubit support with no product state (every two-qubit plane has
   one); reported lower bounds where a sampled minimum gives upper bounds.
9. `al-entropic` (wave-3 draft), a closing remark's cooling rate: it depends on the state
   (`(½ + s/2) τ ln(1/τ)` on a qubit example).
10. `qb-bosons` (while writing): "a mixture of condensates is always rounded with zero error" holds only
    for its split into condensates.
11. Earlier wave-3 review note on `bo-lastparticle-sharp` ("the quadrature sweep was unfinished"): it
    had finished (Opus reviewer).

No accepted node and no published page was found to state something false.

### Quota at the pause, and rule slips

`bin/quota-pace` at 15:59Z: Claude weekly 12% (elapsed 14.3%, +2.3, go); Codex 56% (57.4%, +1.4,
go); Gemini 49% (47.8%, −1.2, hold; cache 14:44Z); Muse 39% (38.1%, −0.9, go by a cache of 13:37Z).
**Used this wave** (13:23Z → 15:59Z): Claude 9% → 12% (+3 points; margin +3.7 → +2.3); Codex 54% →
56% (+2; +1.9 → +1.4); Gemini not used (on hold all wave); Muse 37% → 39% (+2; one review). No Claude
Fable delegate; no reset credits or paid extra usage.

Rule slips: `bin/quota-pace` was read three times less than five minutes after the previous reading
(13:25Z, 13:44Z, 14:23Z; two to three minutes); recorded in the pace log. Two task texts were committed
one step after their dispatch (untracked files left out of a pathspec commit, fixed at e6f8a7f and
58b2b28). The orchestrator applied the six wording minors of `an-equation`'s round-1 ACCEPT itself
(a small fix, recorded under Decisions). Limits of two Opus, one Astra, one Neon, one Muse were never
exceeded.

## Running record (kept during the wave)

### How to resume if stopped

Read `waves/wave-05-tasks/LOG.md` (running jobs, their task files and task id suffixes). Every
delegate saves an "Unfinished" first section if stopped. Then the queue below, in order.

### Queue (the orchestrator's plan; changes are recorded under "Decisions")

Track A, each: author's provider finishes (attack applied, "On the circle"), then one review by
another provider, at most three rounds; `dag.md` and `summary/summary.tex` on each verdict.

| # | Node | Author | State at start | Next |
|---|---|---|---|---|
| 1 | an-equation (vital) | Opus | attack applied; read-through missing | finished 13:30 (d1ab657): opening sentence false ("bends up" → "bends down"), a gap in St. 3 ⟨1⟩2 closed, On the circle/sphere added → Muse r1 **ACCEPT**; six minors applied by the orchestrator → **accepted** |
| 2 | bo-limits (vital) | Opus | attack saved, not applied; Astra r1 stopped with no verdict | revised 13:50 (0220b11): 14 findings applied, one declined (`reviews/bo-limits-response.md`); threshold `min(r_A, r_B)`; honest sizes (Schmidt (4/5, 1/5): first positive bound at n = 43, ≈ 2^62 bosons); **new Statement 5 on the circle** (≈ 4^n bosons suffice, window [2F(abs x), 2] bits per use), unattacked → Astra r1 **FIX NEEDED** (14:10): all five statements hold, no blockers; majors: the window wrongly bounds successful sequences (and `E_C = 0` makes every sequence work); an unrestricted observable already estimates cost with one boson (so the open question must name the operational properties wanted); the circle check must justify its tableau counts → round 2 by Opus done (14:32, 373aba9: two implications of St. 4 with the least exponent γ_* ∈ [2E_C, log₂ r + 2 log₂ min(r_A, r_B)], every N(n) works when E_C = 0, the one-boson observable as a remark, circle check's fillings justified by Christandl–König–Mitchison–Renner Lemma III.1) → Astra round 2 **ACCEPT** (14:44) → **accepted**; three minors (applied 14:56) (Matsumoto 2007 Eqs. (5), (7) for the yield on mixed bosonic states; "does not determine the cost in general"; the least exponent for general mixed inputs open) to the author |
| 3 | bo-lastparticle-sharp | Astra | Opus r1 provisional ACCEPT, checks killed | Opus r1 **ACCEPT** (13:43); nine minors (On the circle, unsimplified bound, the remark's 1.077 at N=12, k=7, wording) → Astra applies after `qb-formation` |
| 4 | bo-hbar | Opus | attack applied; one overfull line | finished 14:06 (f4b0345; F10 applied, F11 declined; On the circle/sphere) → Astra r1 **FIX NEEDED** (14:22): blocker, St. 5(2)'s sharpness claim (added in wave 5 when applying the attack's F10) is false: the reviewer proves the coefficient 9/16 can be 5/16 for every `s, N`; true: the exact limit for fixed `s`, and no single multiplier `c < 1` works for all `s, N` → round 2 done (≈14:50: false claims removed, 5/16 adopted with credit) → round-2 review waits for Astra |
| 5 | rf-width | Opus | attack saved; fixes listed, not applied | finished 14:06 (f4b0345; all fixes; On the circle: width of cos²θ is 1−abs(m)², cos kθ widest on a regular 2k-gon) → Astra r1 **FIX NEEDED** (14:22): no blockers; majors: sampled extrema stated as continuum bounds (mixed cost `xz + y³/2`: exact gap 1, grid 0.99996638), Sukhorukova–Ugon–Yost eqs. (5)–(6) printed with a sign error → round 2 done (≈14:50: a real grid bound for the upper side, sampled numbers labelled estimates; SUY in words) → round-2 review waits for Astra |
| 6 | al-grid | Opus | attack cancelled (no file) | finished 14:45 (header citations corrected, two rigour gaps closed, boundary `h² = λ_min` now in Statement 5, On the circle = `rb-toeplitz` St. 5's grid estimate) → review waits |
| 7 | bo-toeplitz | Opus | attack saved | finished 14:45 (M1 proved as a new Statement 5: the level of abs(y_Z) at I/2 is binom(2m+1, m)/2^(2m+1); S1 local letters; S2 as a proposed dictionary entry; qutrit sandwich test) → review waits |
| 8 | rf-fisher | Opus | attack stopped 'Unfinished' (nothing false) | finished 15:07 (9cfb155): new Statement 4 for qubits (least two-boson noise is the skew information), unreviewed; qutrit PPT question left open → review waits |
| 9 | al-entropic | Opus | attack stopped 'Unfinished' (a remark false) | finished 15:07: F1 confirmed numerically (the remark's rate is false: it depends on the state), 3(c) reproved without Prokhorov → review waits |
| 10 | al-flow | Opus | attack cancelled | Opus finishing with sh-rates (15:10; self-attack, On the circle) → review |
| 11 | sh-rates | Opus | attack cancelled | Opus finishing (15:10; consistent with accepted `bo-limits`) → review |
| 12– | an-fieldfit/an-curvature, bo-locc, co-level, co-grid, co-interval, bo-rate (Astra), an-ldp, nv-novelty | various | stopped at the pause; read each file's "Unfinished" | finish → review |
| — | nv-novelty's nine corrections to accepted nodes' prior-work remarks | Opus | — | one job |
| — | Book changes to `rf-duality`, `bo-lift` (`waves/wave-03-tasks/book-pass-CHANGES.md`) | Opus | — | one job, then a check by another provider |
| — | Astra referee of `explore/symplectic-2/` | Astra | — | feeds `qb-symplectic` |

Track B: `qb-moments` (Astra, running) → `qb-hull` and `qb-formation` (Astra) with `qb-setup`,
`qb-symmetry` (Opus) alongside; then `qb-bosons`, `qb-cooling` (Opus), `qb-symplectic` (Muse or
Astra after the referee), `qb-table`; second implementation by Neon; figures and the summary
(Opus), critiqued by Muse.

### Verdicts

| Node | Author | Reviewer | Rounds | Verdict |
|---|---|---|---|---|
| qb-formation (vital) | Astra | Opus | 1 | ACCEPT (14:17Z): every statement checked; the reviewer's own code matches Wootters on 3000 random rank-two states (≤ 7e-15), degenerate supports, rim; unique chord by grid; the 2×3 correction confirmed (it is Osborne's Eq. (25); Flag shows his upper bound (27) strict); minors: cite Eq. (25), proof steps as claims, say "positive partial transpose", complete depends (uses neither qb-setup nor qb-symmetry), Uhlmann Eqs. (48)–(49) sign slip; Book: restate Statement 2 as `c = abs(L(n))` with `L` affine |
| qb-moments (vital) | Astra | Opus | 1 | ACCEPT (13:54Z): four printed matrices rebuilt from tensor products (≤ 2e-15), Tura list rebuilt, roof at the centre recomputed by another reduction (inside the node's bracket), five-boson certificate rebuilt; minors: "smallest" as an explicit remark (least degree), credit Tura et al. for impossibility (the two-latitude proof is new), letter clashes, two wording slips in On the circle, solver values above five bosons carry nothing beyond 1e-9, two terms glossed (Sturm sequence, nonsingular affine real surface) |
| qb-setup | Opus | Astra | 1 | FIX NEEDED (14:33Z): four majors (the partner's effect is a transpose; every two-qubit plane has a product ray; `rb-real` hypotheses dropped; search figures are upper bounds) |
| qb-symmetry | Opus | Astra | 1 | FIX NEEDED (14:33Z): four majors (covariance proof for atomless optimal laws; equal-cost criterion a.s. with the zero-cost exception; code fails on scalar matrices and near the rim; small quadratic vs all-product plane) |
| bo-hbar | Opus | Astra | 1 | FIX NEEDED (14:22Z): blocker (sharpness claim false) |
| rf-width | Opus | Astra | 1 | FIX NEEDED (14:22Z): two majors (numerics labelled as bounds; a cited formula's sign) |
| bo-limits (vital) | Opus | Astra | 2 | r1 FIX NEEDED (14:10Z), r2 **ACCEPT** (14:44Z): three minors; in `nodes/main.tex` |
| bo-lastparticle-sharp | Astra | Opus | 1 | ACCEPT (13:43Z): every step re-derived, exact Dicke checks to N = 30, qutrit to (5,5,5); nine minors to the author; best coefficient open (≈ 1.08 numerically) |
| an-equation (vital) | Opus | Muse | 1 | ACCEPT (13:38Z); six minors (leaf wording; subsolution on rank-d states; each count attained in its own case; X = 0; order of choosing ρ₀; convex envelope defined, Hessian off the kinks) applied by the orchestrator; in `nodes/main.tex` |

### Claims that turned out false or were corrected

1. `an-equation` draft, opening paragraph: "the graph bends up in no direction" is false (its own trough example bends up vertically); it is "bends down in no direction" (author, 13:30Z). No numbered statement affected.
2. `bo-limits` draft: one sentence of step ⟨1⟩1 false (the middle term vanishes; the inequality holds); the value quoted for n = 10 was the n = 9 value (0.32 now, from the run). No statement affected.
3. The advisor's lead 6 for `qb-formation` ("beyond two qubits the entropy is no function of a quadratic"): false as stated for the two 2×3 examples computed: there the pure entropy is still `F(√q)` with `q` quadratic (Alice has two eigenvalues and her Bloch vector is affine in `𝐧`). What fails is the step after mixing: `F(√R_q)` can exceed the formation (example Flag: `R_q = 2/5` and the pole mixture costs 2/5 bits, below `F(√(2/5))`); in example Trine marginal purity loses information even on pure rays (Astra, `qb-formation`, draft, not yet reviewed).
4. The brief's row `qb-symmetry`: "Local filtering of two qubits is such a push" is not right as stated: a local filter `A ⊗ B` maps the sphere of the support `V` to the sphere of `KV`, the same ball only when `KV = V`. And the roof's covariance under a push (the rebit paper's Proposition 19 with complex `A`) needs no homogeneity hypothesis; homogeneity (degree two in the amplitudes and `g(Aψ) = κ g(ψ)`) gives only the scaling law `R_f(K_A 𝐫) = κ R_f(𝐫)/t_A(𝐫)` (Opus, `qb-symmetry`, draft, not yet reviewed).
5. `bo-hbar`, Statement 5(2), as revised in wave 5 (applying attack finding F10): "the constant cannot be lowered" at fixed nonzero displacement is false; Astra (r1) proves the coefficient 9/16 can be replaced by 5/16 for every `s > 0`, `N ≥ 1`. What is true: the exact limit `N·distance → (s/2)√(s + 1/2)` and that no single multiplier below one works for all `s, N`.
6. `rf-width` check: the script's sampled extrema were stated as continuum bounds and contacts; for the mixed cost `xz + y³/2` the exact gap is 1 and the grid gives 0.99996638 (Astra r1). The node's statements (i)–(v) hold.
7. Sukhorukova–Ugon–Yost, Eqs. (5)–(6) as printed (cited by `rf-width`): `conv(G⁺ ∩ G⁻)` cannot contain the origin; the right set is `conv(G⁺ ∪ (−G⁻))` (Astra r1). An error in the source, not in our node's own proof.
8. `qb-setup` draft: the sentence after Statement 4 allowed a two-qubit support with no product state; false: every two-qubit plane contains a product ray (Astra r1; the node's own proof gives it). Also its larger-support search reported lower bounds on minimum Schmidt weights where a sampled minimum gives only upper bounds.
9. `al-entropic` draft (wave 3), a closing remark: the cooling rate claim is false; on a qubit with `f = min(z², 2(1−abs(z)))` at Bloch `(0,0,s)` the rate is `(½ + s/2) τ ln(1/τ)`, depending on the state (found by the wave-3 attack, confirmed numerically in wave 5). No numbered statement affected.

### Decisions

- 14:46Z: advisor told (moment 1: both vital wave-3 nodes have verdicts).

- 14:24Z: Codex used about two points in the first hour against about 0.6 refilled (margin +1.9 → +0.5). After the qb-setup/qb-symmetry reviews Astra pauses until the margin is back above +1, unless it is the only possible reviewer of a vital node.

- 14:20Z: advisor told (moment 2: `qb-formation` has a verdict).

- 13:57Z: the minors of Astra's two accepted texts (`bo-lastparticle-sharp`, `qb-moments`) go to Astra in one job after `qb-formation`; `bo-limits`' review is Astra's next review. Opus takes `qb-setup` and `qb-symmetry` together (qb-formation needs the push).

- 13:46Z: Astra goes to `qb-formation` (vital, the headline of track B) before `qb-hull`; `qb-moments`' review goes to the first free reviewer of another provider (Opus if Muse and Neon stay on hold).

- 13:38Z: minors of a round-1 ACCEPT that are wording only are applied by the orchestrator (rule 9: fixed without another review), to keep Opus slots for authors.

- 13:24Z: dictionary § "The qubit" written by the orchestrator (conventions only, from
  `rb-beyond`'s notation), so that `qb-*` authors can start.
- 13:26Z: Astra starts on `qb-moments` (track B, vital) rather than waiting to review; the first
  track-A reviews go to Muse (on `go`) or to Astra when free.

### Open

- **Review queue** (14:58Z), all needing a reviewer of another provider than Opus: `al-grid` r1, `bo-toeplitz` r1, `bo-hbar` r2, `rf-width` r2, `qb-setup` r2, `qb-symmetry` r2, `rf-fisher` r1, `al-entropic` r1. Muse and Gemini have been on hold all wave; Astra paused since 14:44Z at Codex +0.6–0.8 (decision of 14:24Z). Next Astra job, when Codex is back above +1: these reviews, two at a time, then Astra's minors on its three accepted texts, then `qb-hull`.

### Quota

Start, 13:23Z (`bin/quota-pace`): Claude weekly 9% (elapsed 12.7%, +3.7); Codex 54% (55.9%,
+1.9); Gemini 49% (46.3%, −2.4, hold; cache 11:49Z); Muse 37% (36.5%, −0.5, go; cache 11:08Z).
