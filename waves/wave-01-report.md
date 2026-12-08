# Wave 1 report

Orchestrator: Claude Opus 5.5. Date: 2026-12-08, 07:36Z–09:10Z. Brief: `waves/wave-01.md`, plus the
advisor's addition on the Duistermaat–Heckman theorem (commit 2cfd219).

## What was done, and by whom

| Stage | Work | Who | Output | Outcome |
|---|---|---|---|---|
| A | Six drafts of a research plan from four points of view | GPT-6.2 Astra ×5 (measures, bosons, formation, symplectic, analysis); Muse Wonder Full (alternative take) | `plan/drafts/astra-*.md`, `muse-alt.md` | complete |
| A | Ideas, algorithms, prototype solver | Gemini 4 Neon | `plan/drafts/neon-ideas.md` | **failed**: Antigravity sent nothing for 15 min and T3 stopped it; a 461-word outline and four probe scripts remain. Not resumed: Gemini on hold since. |
| B | Independent re-derivation and numerics of twelve claims from five drafts (four on Duistermaat–Heckman) | Gemini 4 Neon ×2 | `plan/drafts/neon-verify-1.md`, `-2.md` | ten hold, two fail (below) |
| C | First node `fd-ensembles` | Astra (worker), Neon (reviewer) | `nodes/fd-ensembles.tex`, `reviews/fd-ensembles.md` | round 1: FIX NEEDED, no blockers, three majors; Astra revised (303 → 248 lines, all fixed). **Round 2 not run: Gemini on hold.** Status `draft`. |
| D | Synthesis | orchestrator | `plan/plan.tex`, `plan/plan.pdf` (9 pp.), `plan/dag-proposal.md` | version 0, revised through three council rounds |
| E | Council on the plan, three rounds | Astra, Muse, Opus 5.5 (fresh each round); Neon seat empty (Gemini on hold) | `council/plan/round-{1,2,3}/`, `council/plan/LEDGER.md` | Astra 6 → 7 → 8, Muse 6 → 8 → 9, Opus 7 → 8 → 9; Neon no result. every finding ruled and fixed; closed at the three-round limit with no seat satisfied (the last six fixes came after the round-3 freeze) |
| — | Index of the 21 sources the drafters fetched | Sonnet reader | `refs/README.md` Part 4 | duplicate Nielsen folder; four loose citations |
| — | Dictionary amended | orchestrator | `dictionary.tex` | ten entries added after council round 1 |
| F | Summary and this report | orchestrator | `summary/summary.tex`, this file | |

## The plan in half a page

`plan/plan.pdf` (9 pages) tells one story in five steps and checks it from four points of view.

1. **A way of mixing is a measurement.** The laws μ on pure states with average ρ are exactly the
   rank-one measurements, after conjugating by ρ^{-1/2}; for finitely many states this is the known
   unitary freedom of ensembles. Every ensemble of ρ is the image of one of I/r with weight r Tr(ρQ).
   (Node `fd-ensembles`, drafted and reviewed once.)
2. **A roof is a linear programme** with a dual (the best observable below f), both attained; the
   roof is continuous across ranks; the width of the unseen moments is 2 min_W ‖f − y_W‖∞ (verified).
3. **Functions on pure states are a Fock space with the modes doubled.** Square-integrable functions
   are the charge-zero, pair-free part of the Fock space over V ⊕ V̄ (known: Aschieri's thesis, ch. 4);
   equivalently, operators on N bosons. The user's step 3 holds as stated once antiparticles are
   added; roofs need the uniform norm, where polynomials are dense.
4. **A roof is a many-boson ground-state problem.** Exact over condensate mixtures (known), strictly
   lower over all bosonic states at every finite N (qubit: −1/(N−1), verified), and back within
   O(k²/N) by keeping the last particle, with exact mean and no λ_min (verified); two-body error
   t(K₂)/(N−1), attained (verified).
5. **Formation is a condensate problem; cost is a second limit.** L_N^S → E_F, routed through step 4
   so that no λ_min enters (the explicit bound is a guess for its node). The entanglement cost needs a
   second index; the limits do not commute, and a positive cost read with the Schur observable needs
   exponentially many bosons (verified crossovers min(1, c/2), min(S, a/2)).

Main line for wave 2: `rf-duality` → `fd-fock` → `bo-lift` → `bo-lastparticle` → `bo-formation` →
`bo-limits` (`plan/dag-proposal.md`, 26 new rows; existing rows kept, restated or merged). The Duistermaat–Heckman
section is below. Five questions for the advisor close the plan, each with our proposed answer.

## Claims that failed verification

1. `muse-alt` S1(d): the weight that moves an ensemble of ρ to one of I/r is ‖ρ^{-1/2}z‖^{+2}/r, not
   ‖ρ^{-1/2}z‖^{-2}/r. Counterexample ρ = diag(3/4, 1/4), μ = ¾δ₀ + ¼δ₁: the reversed weights have
   total mass 5/16 (`neon-verify-1` V6). Its converse in §3.1 also omits the ray map F_ρ.
2. `muse-alt` W3: the entanglement entropy on pure states is not "non-differentiable with infinite
   Lipschitz constant" at product states. It is continuously differentiable with zero derivative
   there, Lipschitz (constant ≤ 3.0 for two qubits), and not twice differentiable
   (`neon-verify-2` V5).
3. Found by the council, not by the verifiers, in statements the synthesis had compressed:
   - E5 (large deviations) at fixed temperature — false for f = 0; the draft's τ_m, ε_m → 0 restored.
   - A8 (grid bound) without h² < λ_min — lower end can exceed the upper.
   - Br3 missing a factor 1/N; the story's odd-N gap.
   - Br5's extension of free-boson Gibbs laws to nonlinear costs (free fields give only affine log
     densities; interacting bosons do it, Gottlieb Prop. 4).
   - C9's heading "distillation is a different roof" (distillable entanglement from copies of ρ is not a roof).
   - The plan's own "correction" of the thesis' step 3 ("operators, not vectors"): false opposition;
     step 3 holds with doubled modes (Aschieri's thesis ch. 4, Props. 4–5).
   - A traceless-witness convention introduced in round 1 broke A4; a new d_λ definition broke D3.
     Both caught in round 2 and fixed.
   - The plan's first Duistermaat–Heckman verdicts: free bosons and the smoothed formation roof were
     listed as natural uses; their proofs never use the theorem. Re-sorted as forced.

None of the failed claims was on the plan's main line after correction.

## Open findings

- Council: none open. Every finding of the three rounds is ruled and fixed (`council/plan/LEDGER.md`).
  Caveat: the last six fixes (C14 = M17 = A14, M18 = A15, A12, A17) were made after the round-3 freeze
  and no seat has re-read them. No seat declared itself satisfied.
- The Neon seat gave no result in any round; the plan has had three reviewers from three providers,
  not four.
- `fd-ensembles`: round-1 verdict FIX NEEDED (no blockers); revised; **round 2 not run** (Gemini on
  hold). It is not accepted. Status `draft` in `dag.md`.
- `neon-ideas`: incomplete (outline). Its scratch folder holds a prototype solver with tests,
  `plan/scratch/neon-ideas/roof_solver.py`, which nobody has run or reviewed; committed as found.
- Statements the plan tags guess and wave 2 must prove or drop: the λ_min-free explicit bound in C2;
  the continuous-cost Gibbs corollary in Br5; the growing-k bound in B6 (drafted, unverified).
- Questions for the advisor (plan §8): restate step 3 with antiparticles; which statement is step 4;
  exponentially many bosons for cost; C5 as headline (our answer: no, as first written); merge line D.

## The Duistermaat–Heckman theorem (the advisor's addition)

Natural and a proof step: one use, the closed form of the one-body partition function
Z₁(K) = (r−1)! Σ e^{k_i}/Π(k_i−k_j), from the hat-box law (uniform populations of a random pure
state), which is the theorem for the diagonal unitaries. Forced (elementary proofs; the theorem
only names the limit law): free-boson thermal states as condensate mixtures (B9, verified), the
smoothed formation roof at I/(ab) (verified; the exponent is the codimension of the product
states), the lattice formula for the formation operator's sector weights (verified; Weyl's
dimension formula). Failed as a roof tool: counting ensembles with given weights; the
subgroup/whole-group criterion. The theorem has computed no roof. Recommendation: merge line D into
lines B and E, unless wave 2 writes the Z₁ node with the theorem as its proof step.

## Quota

| Provider | Start (07:36Z) | End (09:05Z) |
|---|---|---|
| Claude weekly | 86% used / 95.0% elapsed (Fable weekly 42%) | 88% / 95.9% (go) |
| Codex weekly | 28% / 38.2% | 33% / 39.0% (go) |
| Gemini weekly | 23% / 28.5% (5-h window 0%) | 35% / 29.4%, 5-h window 45% (**hold**) |
| Muse | no window published | weekly 21% / 19.7%, session 15% (**hold** since about 09:03Z) |

Gemini: `go` at the start; `hold` from 07:57Z (brief `go` at 08:12Z, when the two verifiers and the
reviewer were dispatched); weekly usage then ran 5.7–5.9 points ahead of elapsed time, which at
≈0.6 points per hour projects a return to `go` around 17:00Z. The Neon council seat, review round 2
of `fd-ensembles` and the resumption of `neon-ideas` were not run. No other provider was substituted.
No reset credits or paid extra usage were used.

Pace-rule slips: `bin/quota-pace` was run twice less than five minutes after the previous run
(07:38Z, two minutes after 07:36Z; 07:57Z, three minutes after 07:54Z). One further run at 08:35Z
was seven minutes after the previous one and reused a cached Gemini reading (no breach of the
five-minute rule, but less than the 15 minutes the brief sets for Gemini re-checks while on hold).

## Recommendation for wave 2

1. **Finish `fd-ensembles` first**: review round 2 by Neon when Gemini returns to `go` (projected
   about 17:00Z today). It is the style exemplar; nothing downstream depends on it.
2. **Write the main line in order**, one node at a time, Astra as worker and a different provider
   as reviewer: `rf-duality` (with `rf-continuity`), then `fd-fock` (both forms, citing Aschieri),
   then `bo-lift` with `bo-gap`, then `bo-lastparticle` (vital; include the pure-state draw and the
   growing-k bound), then `bo-formation` through B6. Each is short and its proof is drafted.
3. **One Duistermaat–Heckman node only**, `bo-freebose` with Z₁ proved from the fixed-ray sum, so
   that the theorem is a proof step at least once; then decide whether line D survives.
4. **Wave 2 needs Gemini back** for reviews: plan reviewers on Opus and Muse as well, since the
   reviewer must differ from the author and Gemini is unlikely to be available for the whole wave.
5. **Do not start on entanglement cost** (`bo-limits`) before `bo-formation` is accepted: its
   sufficient diagonal rests on B6's growing-k bound, which no verifier has checked.
