# Wave 3 report — PAUSED, NOT FINISHED

**Paused at 11:47Z on the user's instruction ("we are about to hit quota for claude. please send out a
general windup/pause for all agents"), relayed by the advisor.** Claude's weekly window read 99% at
11:46Z. Nothing was accepted in this wave: every wave-3 node below is `draft` (or unfinished), and
`dag.md`, `dictionary.tex`, `summary/` and `nodes/main.tex` were not edited (wave 2 had not made its
final report commit, so the brief did not yet allow it). All work on disk was committed at 8c8628a
and after; files saved by stopped delegates carry a first section "Unfinished".

## How to resume

1. Read the dispatch log `waves/wave-03-tasks/LOG.md` (task id suffixes) and the table below.
2. For each node marked "attack done": the author applies the attack file `reviews/<id>-attack.md`
   (the revision of `an-equation`, `bo-hbar`, `rf-width` was in progress when stopped: diff against
   its draft commit), then a reviewer of another provider (Astra, Neon or Muse) reviews round 1.
3. For each node marked "attack stopped": rerun the attacker or go straight to review.
4. Reviews in flight when stopped: Astra `bo-limits` r1 (vital), Astra check of the Book pass,
   Opus review of Astra's `bo-lastparticle` sharpening; the Muse review of `al-grid` failed to start
   (provider session error) and must be redispatched.
5. Not yet started: `an-smoothed-ef` (batch 2), the Astra referee of the symplectic explorers, the
   overview's revision (to the rebit as running example, advisor 11:37Z) and its review, the audits,
   drafts of the remaining dag rows and session-code ports of the 11:12Z amendment, the nv-novelty
   question "Has the boson picture been explored?" (advisor 11:37Z, not yet sent), the "On the circle"
   paragraph for new tasks (advisor 11:37Z), the application of nv-novelty's nine corrections to the
   accepted nodes' prior-work remarks, and the Book changes to `rf-duality` and `bo-lift` (after wave 2's
   standards revision is committed; listed at the end of `waves/wave-03-tasks/book-pass-CHANGES.md`).


Orchestrator: Claude Opus 5.5. Date: 2026-12-08, from 11:03Z. Brief: `waves/wave-03.md` with the
amendment of 11:12Z (spend Claude's week; hard stop before 16:00Z). Dispatch log:
`waves/wave-03-tasks/LOG.md`. Pace log: `waves/wave-03-pace.md`.

(Below: the running file as kept during the wave.) This file was kept current after every result, so that nothing is lost if work stops early.
Status lives in `dag.md`; nothing below is "proved" unless its row says accepted.

## State (updated as results arrive)

- 11:09Z: 23 jobs dispatched (13 Opus node authors, 2 Astra, 3 code, Book pass, 2 explorers, overview, prior work).
- 11:12Z: Book pass and Astra's `bo-lastparticle` sharpening steered off the four nodes that wave 2 is revising for the two standards.

- 11:19Z: `an-equation` draft landed (commit 4b3f50a). Plan correction: full-rank states alone fail to determine the roof only for d ≥ 3; for a qubit they suffice. Attacker dispatched 11:20Z.
- 11:20Z: `rf-width` draft landed (8b0ec5e): plan's A4 holds as written; lower bound 2λ_min·a never attained for a > 0 but λ_min cannot be enlarged (bump example). Attacker dispatched.
- 11:21Z: `al-grid` draft landed (927c3cc): A8 as planned, plus a sharper form (osc f → M_G − U), O(h²) for smooth costs, a certified computable lower end for co-grid; the width is dominated by the lower end (U − R ≈ 6e-8, R − L ≈ 1e-3 at 8192 qubit rays). Attacker dispatched.
- 11:22Z: `bo-hbar` draft landed (829eecf): commutator exact, variance, overlap, coherent-state limit with a sharp 1/N rate; the node says nothing in it is a new theorem (Lieb–Solovej, Nam–Seiringer read locally). Attacker dispatched.
- 11:24Z: `bo-limits` (vital) draft landed (d1894d8): E_C = lim_n lim_N L_N^S(ρ^⊗n)/n; fixed-N bound log₂(N!)/(2Nn) holds; pure crossover min(S, a/2) with explicit finite bounds; sufficient diagonal log₂r + 2log₂r_A (only Alice's support matters), necessary liminf log₂N/n ≥ 2E_C; pure states exact at 2S. Attacker dispatched.
- 11:24Z: Book pass done on eleven nodes (0653185); rf-flat not restated for every symmetric J (not the same proof), and its remark that it 'holds verbatim' was too strong and was replaced. Astra checks that no statement changed content.
- 11:25: `al-flow` draft (d34ef73): exact path, excess = tail integral of the residual variance, a computable dual-gap certificate, field bound giving O((r−1)τ ln(1/τ)) for Lipschitz costs; the transport/diffusion flow of the session is stated as a guess with what is missing. Attacker dispatched.
- 11:25: Astra's sharpening of `bo-lastparticle` (96ae765, separate fragment): e_k ≤ min{2, (2+√2)(r−1)k/N} for all k ≤ N, no λ_min; optimal coefficient between 2 and 2+√2; 1,572 checks to N = 30. Review by a fresh Opus.
- 11:26: `sh-rates` draft (e522e87): C5 as planned in the council's order of limits; the other order differs (distillation → least ray entanglement in the support, 0 for ρ_s; preparation ≥ E_F with equality iff a flat optimal law exists); C9 for every s ∈ (0,1) with exact gap; the upper bound on E_D(ρ_s) is cited (Rains eq. (47)), not re-derived. Attacker dispatched.
- 11:28: `bo-toeplitz` draft (5414170): exact sandwich R_f(σ̃_N) ≤ L_N^T ≤ R_{B_N f}; two-sided bound with b_N free of λ_min; O(1/N) for polynomial costs. **Plan claim false:** the Toeplitz levels do not converge monotonically from one side (the gap takes both signs for a linear cost whenever ρ ≠ I/r). Attacker dispatched.
- 11:32: attack on `an-equation`: 11 findings, none against Statements 1–3; Statement 4 false as written (segments of length zero), fixed by requiring positive length; wrong statement numbers in citations; prior work (Uhlmann Def. 2.1a/2.2, Prop. 3.1) understated. Author revising.
- 11:34: `rf-fisher` draft (20e68da): Br3 holds with the 1/N factor; within-condensate noise ranges over [F_Q/4, Var_ρ(A)]. **Session form corrected:** Sep(ρ,ρ) is strictly larger than the set of lifts Γ₂[μ] for every mixed ρ (ρ⊗ρ has antisymmetric weight), though the minimum F_Q/4 is the same. Over all bosonic states the noise drops strictly below F_Q/4 iff [A,ρ] ≠ 0; bo-gap is the other (maximal) end. Attacker dispatched.
- 11:38: `al-entropic` draft (efc6f9c): E3 holds as planned (h² ≤ rλ_min is exactly κ ≤ 1); Lipschitz rate 2(r−1)τ ln(1/τ) with sharp leading constant; exact excess split, (r−1)τ ln(1/τ) for smooth costs; limit not fixed by the optimal set (qubit example); a selection conjecture, tagged as such. Attacker dispatched; batch-2 `an-ldp` dispatched.
- 11:38: attack on `bo-hbar`: statements and proofs sound; two remark claims false (the qubit count does not fix the area-form scale; the 'sharp 1/N rate for all polynomials' is only an upper bound and fails at v = 0); dictionary clashes. Author revising.

## Verdicts

| Node | Author | Reviewer | Rounds | Verdict |
|---|---|---|---|---|

## Cancelled at the pause (11:50Z, task_cancel; id suffixes as in LOG.md)

Cancelled while running: symplectic explorer opus-b (…cf68c9b1), attacks of al-grid (…f04aa521),
al-flow (…dd9a71cc), sh-rates (…894dbc95), the Opus review of the bo-lastparticle sharpening
(…6841c2e3), author an-ldp (…657511b3). Already ended when cancelled: an-fieldfit/an-curvature
(…be661d1c), bo-locc (…e392eae3), co-level (…f88a7b60), co-grid (…4a273501), co-interval (…9961bfcf),
explorer opus-a (…d73dae1b), bo-rate (Astra, …a2a07f42), attack al-entropic (…89e38ec2). The Muse
review of al-grid (…49868d54) failed to start (provider session). Their files on disk are committed
as they stood; whether each is complete must be read from the file (an "Unfinished" first section, or
none). Their completion messages did not reach this orchestrator before the pause, so the table below
does not summarise them.

## Drafts and research so far (all `draft`: none reviewed by another provider yet)

| Node | Author | Commit | Attack | Next |
|---|---|---|---|---|
| an-equation (vital) | Opus | 4b3f50a; revised 575406f | 11 findings; Statement 4 false as written (zero-length segments) | all 11 fixed by the author (sharp count d²−4 now proved); 'Unfinished': a final read-through; ready for review |
| rf-width | Opus | 8b0ec5e | nothing false; prior work Jiao et al. Lemma 10 | stopped before fixing: 'Unfinished' section lists the planned fixes |
| al-grid | Opus | 927c3cc | running | Muse review r1 running |
| bo-hbar | Opus | 829eecf; revised 4f1102e | statements sound; 2 remark claims false | all findings applied; 'Unfinished': one overfull line, no reread; ready for review |
| bo-limits (vital) | Opus | d1894d8 | 14 findings, none against a main statement (one false sentence in a proof step, conclusion unaffected) | Astra review r1 stopped 'Unfinished' (no verdict) |
| al-flow | Opus | d34ef73 | running | — |
| sh-rates | Opus | e522e87 | running | — |
| bo-toeplitz | Opus | 5414170 | saved (`reviews/bo-toeplitz-attack.md`) | — |
| rf-fisher | Opus | 20e68da | stopped 'Unfinished': nothing false; wrong bo-lift statement number; space of K_A unstated | — |
| al-entropic | Opus | efc6f9c | stopped 'Unfinished' (by hand only): no numbered statement affected; a remark's rate claim false (qutrit torus example); wrong rf-duality statement numbers; Prokhorov avoidable | — |
| bo-lastparticle (new statement, fragment `nodes/bo-lastparticle-sharp.tex`) | Astra | 96ae765 | — | Opus review r1 running |
| nv-novelty (research note) | Opus | d78a86c | — | — |
| Book pass (eleven accepted nodes) | Opus | 0653185 | — | Astra: **CONTENT UNCHANGED** (`reviews/book-pass-check.md`); stale references in al-grid, an-equation, nv-novelty |

Symplectic exploration: Muse's file `explore/symplectic-2/muse.md` (9e4e1fa); the two Opus explorers are running.

## Claims that turned out false or were corrected (so far)

1. Plan E1: "full-rank states alone lose uniqueness" holds only for d ≥ 3; for a qubit the full-rank states and the sphere determine the roof (`an-equation`).
2. Plan B8: "the Toeplitz levels converge from one side" is false; even for a linear cost the gap takes both signs when ρ ≠ I/r (`bo-toeplitz`). The exact sandwich replaces it.
3. Session (dag row `rf-fisher`): "separable with both marginals ρ" is not the set of two-body marginals of condensate mixtures (strictly larger for every mixed ρ), though the minimum F_Q/4 is the same (`rf-fisher`).
4. `an-equation` draft, Statement 4 as first written: false with zero-length segments (attack).
5. `bo-hbar` draft, two closing remarks: the qubit count does not fix the area-form scale; the sharp 1/N rate is only an upper bound (attack).
6. `rf-flat` (accepted), closing remark: "holds verbatim for every symmetric J" was too strong; replaced by the Book pass (Astra checks).
7. Prior-work remarks of accepted nodes (nv-novelty): `rf-continuity` "none in refs/" false (Nielsen 2000, Synak-Radtke–Horodecki Prop. 4); `rf-duality`'s ambient counterexample and its refutation of Uhlmann Eq. (35) are in Holevo–Shirokov Prop. 3; `bo-gap`'s identity is Wang–Mølmer Eq. (10); `rf-flat` should cite Uhlmann 2000; `sy-count` should cite Olshanski and Cantarella–Shonkwiler. Not yet applied to the nodes.

## Decisions

- `cvxpy` 1.9.4 and `clarabel` 0.11.1 added to `requirements.txt` and `.venv` (11:06Z).
- Clash with wave 2's standards revisions resolved by scope (pace log, 11:12Z).

## Open

## Quota at the pause

Last `bin/quota-pace` reading, 11:46Z: Claude weekly 99% (91% at 11:03Z start: about 8 points this
wave), Codex weekly 39% (38% at start: about 1 point), Gemini weekly 34% (not used: on hold all wave),
Muse weekly 22% (cache of 09:48Z; one exploration run, one review that failed to start).
No reset credits or paid extra usage were used by this orchestrator.

## Open questions from the advisor not yet acted on

- 11:37Z: the running example of the overview is to be the rebit (`NORTHSTAR.md`, "The example that
  runs throughout"; `CLAUDE.md`, "The house example"); the overview writer had already finished v0
  with the two-qubit family ρ_s, s = 0.6 (e54b7c4) and was not told before the pause.
- 11:37Z: the nv-novelty question "Has the boson picture been explored?" (leads: symmetric extensions,
  de Finetti, Lewin–Nam–Rougerie, bosonic RDMFT, classical spin states) was not dispatched. nv-novelty
  itself already found that `L_N^pol` is the bosonic RDMFT functional of Benavides-Riveros et al. 2020
  (Eq. (4), (B9)–(B11)) and Liebert–Schilling (Eq. (5)); see `nodes/nv-novelty.md`.
- New tasks were to carry an "On the circle" paragraph; none was dispatched after 11:37Z except the
  attack/review tasks already listed.
