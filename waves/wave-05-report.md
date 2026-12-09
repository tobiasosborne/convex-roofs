# Wave 5 report — RUNNING

Orchestrator: Claude Opus 5.5. Started 2026-12-09 13:20Z. Brief: `waves/wave-05.md` (cc0c53d).
Dispatch log: `waves/wave-05-tasks/LOG.md`. Pace log: `waves/wave-05-pace.md`. This file is kept
current after every result. Status lives in `dag.md`; nothing below is "proved" unless its row
says accepted. Stop: tracks A and B have verdicts, or the user or advisor says stop, or
2026-12-12 15:00Z.

## Where things are (13:30Z)

| Thing | Where | State |
|---|---|---|
| Track A: wave-3 drafts | `nodes/*.tex`, table below | 2 of 18 with a verdict (also the `bo-lastparticle` sharpening, accepted, minors to Astra): `an-equation` (vital) **accepted** (Muse r1); `bo-limits` (vital) being revised by Opus |
| Track B: qubit nodes | `nodes/qb-*.md`, `dag.md` (rows added) | `qb-moments` (vital) **accepted** (Astra; Opus r1, 13:54; minors to Astra; second implementation pending); `qb-formation` (vital) **accepted** (Astra; Opus r1 14:17; 11 minors to Astra); `qb-setup`, `qb-symmetry` drafts (Opus, 3786930), Astra r1 **FIX NEEDED** for both (no blockers), round 2 done (14:56, 7749598) → round-2 reviews wait for Astra; `qb-bosons` Opus writing (14:58); others not started |
| Dictionary | `dictionary.tex` § "The qubit" | added 13:24Z (orchestrator): Bloch vector `𝐫` (bold; plain `r` stays the rank), `P(𝐧)`, preparations, qubit roof `R_f(𝐫)`, degree on the sphere, spin coherent states; the rebit is `n_y = 0` |
| Qubit summary | `qubit/summary.md` | not started |
| Layout | `CLAUDE.md` | `qubit/` row added |

**Verdicts:** `an-equation`, `bo-limits` (both vital wave-3 nodes), `qb-moments`, `qb-formation` accepted; `bo-lastparticle` sharpening accepted (minors pending). **False claims found:** none yet. **Quota used:** see the end.

## How to resume if stopped

Read `waves/wave-05-tasks/LOG.md` (running jobs, their task files and task id suffixes). Every
delegate saves an "Unfinished" first section if stopped. Then the queue below, in order.

## Queue (the orchestrator's plan; changes are recorded under "Decisions")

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

## Verdicts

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

## Claims that turned out false or were corrected

1. `an-equation` draft, opening paragraph: "the graph bends up in no direction" is false (its own trough example bends up vertically); it is "bends down in no direction" (author, 13:30Z). No numbered statement affected.
2. `bo-limits` draft: one sentence of step ⟨1⟩1 false (the middle term vanishes; the inequality holds); the value quoted for n = 10 was the n = 9 value (0.32 now, from the run). No statement affected.
3. The advisor's lead 6 for `qb-formation` ("beyond two qubits the entropy is no function of a quadratic"): false as stated for the two 2×3 examples computed: there the pure entropy is still `F(√q)` with `q` quadratic (Alice has two eigenvalues and her Bloch vector is affine in `𝐧`). What fails is the step after mixing: `F(√R_q)` can exceed the formation (example Flag: `R_q = 2/5` and the pole mixture costs 2/5 bits, below `F(√(2/5))`); in example Trine marginal purity loses information even on pure rays (Astra, `qb-formation`, draft, not yet reviewed).
4. The brief's row `qb-symmetry`: "Local filtering of two qubits is such a push" is not right as stated: a local filter `A ⊗ B` maps the sphere of the support `V` to the sphere of `KV`, the same ball only when `KV = V`. And the roof's covariance under a push (the rebit paper's Proposition 19 with complex `A`) needs no homogeneity hypothesis; homogeneity (degree two in the amplitudes and `g(Aψ) = κ g(ψ)`) gives only the scaling law `R_f(K_A 𝐫) = κ R_f(𝐫)/t_A(𝐫)` (Opus, `qb-symmetry`, draft, not yet reviewed).
5. `bo-hbar`, Statement 5(2), as revised in wave 5 (applying attack finding F10): "the constant cannot be lowered" at fixed nonzero displacement is false; Astra (r1) proves the coefficient 9/16 can be replaced by 5/16 for every `s > 0`, `N ≥ 1`. What is true: the exact limit `N·distance → (s/2)√(s + 1/2)` and that no single multiplier below one works for all `s, N`.
6. `rf-width` check: the script's sampled extrema were stated as continuum bounds and contacts; for the mixed cost `xz + y³/2` the exact gap is 1 and the grid gives 0.99996638 (Astra r1). The node's statements (i)–(v) hold.
7. Sukhorukova–Ugon–Yost, Eqs. (5)–(6) as printed (cited by `rf-width`): `conv(G⁺ ∩ G⁻)` cannot contain the origin; the right set is `conv(G⁺ ∪ (−G⁻))` (Astra r1). An error in the source, not in our node's own proof.
8. `qb-setup` draft: the sentence after Statement 4 allowed a two-qubit support with no product state; false: every two-qubit plane contains a product ray (Astra r1; the node's own proof gives it). Also its larger-support search reported lower bounds on minimum Schmidt weights where a sampled minimum gives only upper bounds.
9. `al-entropic` draft (wave 3), a closing remark: the cooling rate claim is false; on a qubit with `f = min(z², 2(1−abs(z)))` at Bloch `(0,0,s)` the rate is `(½ + s/2) τ ln(1/τ)`, depending on the state (found by the wave-3 attack, confirmed numerically in wave 5). No numbered statement affected.

## Decisions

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

## Open

- **Review queue** (14:58Z), all needing a reviewer of another provider than Opus: `al-grid` r1, `bo-toeplitz` r1, `bo-hbar` r2, `rf-width` r2, `qb-setup` r2, `qb-symmetry` r2, `rf-fisher` r1, `al-entropic` r1. Muse and Gemini have been on hold all wave; Astra paused since 14:44Z at Codex +0.6–0.8 (decision of 14:24Z). Next Astra job, when Codex is back above +1: these reviews, two at a time, then Astra's minors on its three accepted texts, then `qb-hull`.

## Quota

Start, 13:23Z (`bin/quota-pace`): Claude weekly 9% (elapsed 12.7%, +3.7); Codex 54% (55.9%,
+1.9); Gemini 49% (46.3%, −2.4, hold; cache 11:49Z); Muse 37% (36.5%, −0.5, go; cache 11:08Z).
