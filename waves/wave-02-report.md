# Wave 2 report

Orchestrator: Claude Opus 5.5. Date: 2026-12-08, 09:10Z–(see end). Brief: `waves/wave-02.md`.
Dispatch log: `waves/wave-02-tasks/LOG.md` (every task text is in `waves/wave-02-tasks/`).
Pace log: `waves/wave-02-pace.md`.

## Outcome

All fifteen nodes of the brief's table were written, reviewed and **accepted**. None was rejected.
`rf-continuity` is a separate node (the brief allowed it). `bo-formation` became final once
`bo-lastparticle` was accepted. `sh-reference` has a theory part (`.tex`) and a research note (`.md`),
both accepted. `nodes/main.pdf` (55 pp.), `dictionary.pdf` (v3, 7 pp.) and `summary/summary.pdf` are
current. The "two standards" readers for the vital nodes are reported in their own section below.

## What was done, and by whom

Author of every node: GPT-6.2 Astra (`codex`, xhigh). Reviewer of every node: Claude Opus 5.5
(`claudeAgent`, high), a fresh session each time. Gemini was on `hold` for the whole wave, so Neon
reviewed nothing; Muse was `go` once (09:40Z) and read `fd-fock` for the two standards. Minor fixes
after an ACCEPT were applied by the orchestrator (decision recorded in the pace log), except for
`fd-ensembles` (Astra) and the `fd-fock` standards rewrite (Astra, then checked by Opus). At 10:58Z
the advisor changed the roster at the user's request (Opus workers first); by that amendment the
four remaining two-standards readers were fresh Opus delegates that had not seen their node.

| Node | Plan | Vital | Rounds | Verdict | Path |
|---|---|---|---|---|---|
| fd-ensembles | A1 | no | r2 (r1 Neon in wave 1) | ACCEPT | `nodes/fd-ensembles.tex` |
| rf-duality | A2, A3 | yes | r1 FIX NEEDED, r2 | ACCEPT | `nodes/rf-duality.tex` |
| rf-continuity | (A2) | no | r1 FIX NEEDED, r2 | ACCEPT | `nodes/rf-continuity.tex` |
| fd-fock | B1 | yes | r1; standards rewrite checked | ACCEPT | `nodes/fd-fock.tex` |
| bo-lift | B4 | yes | r1 | ACCEPT | `nodes/bo-lift.tex` |
| bo-gap | B5 | no | r1 | ACCEPT | `nodes/bo-gap.tex` |
| bo-freebose | B9 | no | r1 FIX NEEDED, r2 | ACCEPT | `nodes/bo-freebose.tex` |
| sy-count | D4 + weights | no | r1 FIX NEEDED, r2 | ACCEPT | `nodes/sy-count.tex` |
| bo-lastparticle | B6 | yes | r1 | ACCEPT | `nodes/bo-lastparticle.tex` |
| bo-twobody | B7 | no | r1 | ACCEPT | `nodes/bo-twobody.tex` |
| bo-schur | C1 | no | r1 | ACCEPT | `nodes/bo-schur.tex` |
| rf-ratio | A5 | no | r1 | ACCEPT | `nodes/rf-ratio.tex` |
| rf-flat | A7 | no | r1 FIX NEEDED, r2 | ACCEPT | `nodes/rf-flat.tex` |
| sh-reference | question (j) | no | theory r1; note r1 FIX NEEDED, r2 | ACCEPT | `nodes/sh-reference.tex`, `.md` |
| bo-formation | C2 via B6 | yes | r1 | ACCEPT | `nodes/bo-formation.tex` |

Other duties: `dag.md` reorganised by the proposal with the advisor's amendments (commit 2d42ef2) and
kept current; `dictionary.tex` v2 (start of wave) and v3 (entries proposed by the accepted nodes);
`refs/README.md` gained the five sources fetched in this wave; every node has a check script in
`test/<id>/` run under `bin/light` and a closing remark "Is this the natural form?".

## Each accepted node: what it says, and is it the statement from the Book?

- **fd-ensembles.** The mixtures of pure states with average ρ are exactly the rank-one measurements
  conjugated by ρ^{-1/2}, for arbitrary laws through an isometry into L² of the outcome. *Book:* yes,
  and it is the house model; it would be more so with the measurement-on-a-purification picture as
  its first sentence rather than its corollary.
- **rf-duality.** The roof is a linear programme whose dual (best observable below the cost) is
  attained on the support, with optimal ensembles exactly the laws on a contact set, r² rays
  sufficing and sometimes needed, and a sharp witness bound osc f/λ_min. *Book:* nearly; the duality
  is Carrijo et al.'s, so the node's own content is the contact characterisation and the sharp bound,
  and leading with those would make it so.
- **rf-continuity.** The roof is continuous on all states across rank changes, 1-Lipschitz in the
  cost, and K_f-Lipschitz in the Bures distance (hence ½-Hölder, sharp, in trace norm). *Book:* the
  Bures form is the natural statement and should replace the trace-norm display as the headline.
- **fd-fock.** Operators on N bosons are exactly the polynomials of degree ≤ N in the pure state,
  through one orthogonal decomposition End(Sym^N V) = ⊕ Λ^{N−ℓ}A_ℓ; L²(ν) is the charge-zero,
  pair-free Fock space over V ⊕ V̄; roofs see only the uniform norm, isometrically. *Book:* yes after
  the standards rewrite; the all-charge sphere theorem (cited, `fd-fock-sphere` proposed) is its
  natural parent.
- **bo-lift.** For a polynomial cost the roof is the least energy over condensate mixtures at fixed
  one-body density; over all bosons the level rises to it; both are duals with a one-body field that
  differ in one word, and since the optimal witness is unique for a smooth cost, exactness is
  positivity of one matrix. *Book:* yes in the two-line form now in its closing remark, which should
  become the statement.
- **bo-gap.** For (Tr ZP)² at I/2 the bosonic level is −1/(N−1) (even N) or −1/N (odd N) against
  roof 0. *Book:* yes; the identity dΓ(Z)² = N + N(N−1)H_N is the whole content and is now in the
  statement.
- **bo-freebose.** The free N-boson thermal state is exactly a condensate mixture with explicit
  density; its classical limit is within (rΔ + Δ²/8)/(2N) on the whole state; Z₁ is the limit of the
  exact finite trace term by term. *Book:* yes; it answers the DH question honestly (see below).
- **sy-count.** Weights of random-frame ensembles have an explicit piecewise polynomial law, by
  interlacing; for a qubit an ensemble is a chain of Bloch arrows with uniformly distributed partial
  lengths. *Book:* the qubit chain is the natural headline; the general law would read better as its
  first generalisation rather than the reverse.
- **bo-lastparticle.** Measure N−1 bosons, keep the last: the law of its ray has mean exactly Γ^{(1)}
  and approximates every k-marginal with explicit bounds free of λ_min. *Book:* not yet; the bounds
  have the wrong shape in k (numerics say k/N), and the statement it wants is e_k ≤ C r k/N.
- **bo-twobody.** Every N-boson state with one-body density ρ has two-body marginal within
  √(r−1)/(N−1) of a condensate-pair mixture with exactly that density; the energy gap is at most
  t(K₂)/(N−1). *Book:* yes if led by the marginal (fixed-density de Finetti) form, as its remark now
  says.
- **bo-schur.** On a condensate the Schur yield misses the entanglement entropy by at most δ_N^S → 0,
  and N·L_N^S is superadditive. *Book:* yes; the two lemmas are the minimal input of the formation
  limit.
- **rf-ratio.** For y_B − y_A²/y_C the roof is Tr ρB − Tr DX² with X from one linear equation, with
  every optimal ensemble; the Fisher identity for the variance follows. *Book:* yes; the completed
  square, and the measurement-view second proof (the optimal ensemble is the optimal estimator's
  measurement) now in its remark.
- **rf-flat.** A flat optimal law transfers through increasing convex maps; for two qubits, a
  closed-form witness, its contact set and all optimal formation ensembles. *Book:* yes, as witness →
  contact set → optimal laws; stating it for any symmetric J (Uhlmann's antilinear maps) would make it
  more so.
- **sh-reference.** Covariant reference measurements suffice with polynomially many kinds of starting
  vector; reading a permutation sector first costs extra; answer to (j) below. *Book:* the note's
  finite-block identity E_F(ρ^{⊗n}) + J(Aⁿ|Rⁿ) = n S(ρ_A) should lead the theory node.
- **bo-formation.** E_F(ρ) = sup_N L_N^S(ρ) = lim_N L_N^S(ρ), each level a semidefinite lower bound,
  with an explicit gap bound uniform in the spectrum. *Book:* yes for the sup = lim statement; the
  (log N/N)^{1/3} rate is an artefact of the route, not part of the Book statement.

## Claims that turned out false

1. **Prior-work remark of `rf-duality` (r1):** the duality, attainment and contact criterion are
   already in Carrijo, Cardoso and Avelar (2021); the node first presented them as new.
2. **Uhlmann (2010), Eq. (35),** an affine minorant touching the roof at every state, is false at
   rank-deficient states on the ambient space (qubit example in `rf-duality`); his Prop. 3.6 survives.
3. **Bucicovschi–Lebl (2013), §6:** the pure states are the whole boundary of the state space only for
   d = 2, so their argument for Thm. 6.1 covers no system with entanglement. `rf-continuity` first
   relied on it.
4. **`bo-freebose` (r1):** the Duistermaat–Heckman step was circular; DH is not the reason for Z₁.
5. **The plan's claim** that Duistermaat–Heckman is "used naturally and as a proof step" in Z₁: false;
   it names the formula, the reason is partial fractions exact at finite N.
6. **`bo-lift`:** "optimal witnesses are unique up to a scalar" holds only for differentiable costs on
   the support; false for f = |n_z| at I/2 (every cZ, |c| ≤ 1, is optimal) and for ambient witnesses,
   where "every optimal witness passes the test" also fails. Now stated with its hypotheses.
7. **`sh-reference` note (r1):** the "condensate of n bosons" reading of a purified source is a
   relabelling; the author's "yes" to (j) as a Bose system is false (permutation-invariant rank-one
   reference effects are incomplete for n ≥ 3). A sketch was tagged as proved; retagged.
8. **`sy-count` (r1 reviewer):** the reviewer's product description of the fibres was wrong (the
   stabiliser varies); the author was right.
9. **`bo-twobody`:** "sharp" was unqualified; attainment is shown only for the balanced qubit at even
   N (odd N gives 1/N); open for r ≥ 3.
10. **`bo-formation`:** nothing false, but the proved rate (log N/N)^{1/3} is not the truth (computed
    gaps ~ log N/N), and the bounds say nothing for two qubits until N ≈ 300.
11. **Standards revision of `rf-duality` (Opus):** the family offered to approach the ambient supremum
    in Statement 6, `H_h = W_h + e(H_h)I`, is not feasible (it exceeds the cost by 1/8 at h = −1,
    q = 1/4); the right shift is `e(W_h)`. Caught by Astra.
12. **Standards revision of `bo-lift` (Opus):** silently dropped the accepted claim that the ambient
    level supremum can fail to be attained, and attributed to the non-smooth example `|y_Z|` a
    conclusion about the polynomial test it cannot support (it has no polynomial symbol). Caught by
    Astra, who supplied a two-boson polynomial example; restored.
13. **Review tooling:** the `rf-continuity` r2 reviewer's first Bures ratio of 3.4·10⁷ was rounding in
    the fidelity (50-digit arithmetic: 0.489); one `bo-lift` review line was left as a placeholder and
    filled by the orchestrator from the reviewer's own output file.

## Answers to the advisor's questions

- **(j) Is there a natural Bose system for cost?** No, read literally: exchange symmetry does not give
  access to labelled references, and invariant reference measurements are incomplete from three
  copies on. The natural, non-exponential statement of cost is Koashi–Winter's
  E_C = S(ρ_A) − C_cr^{R→A}. Reading only the global permutation type first costs exactly
  ½ + ¼ log₂3 bits at three copies for the fair two-letter source (proved by the r2 reviewer); whether
  it costs a positive amount per copy asymptotically is open (proposed `sh-reference-sectors`).
- **Duistermaat–Heckman (`sy-dh`).** Both candidates are decided: in `bo-freebose` and in `sy-count`
  the theorem names the result and predicts its shape, but no proof step needs it. The remaining place
  where localisation does real work is the Harish-Chandra–Itzykson–Zuber average over the orbit of a
  density matrix of rank > 1. The user's wish is not met yet.

## The two standards: further readers for vital nodes

Each vital node, once accepted, was read for "The two standards" only by a reader that had not seen it.

| Node | Reader | Verdict | Main items | Revision | Check |
|---|---|---|---|---|---|
| fd-fock | Muse (09:40Z) | FIXES NEEDED | one orthogonal decomposition `End(Sym^N V) = ⊕ Λ^{N−ℓ}A_ℓ` carrying both statements; all-charge sphere cited, not claimed | Astra | Opus: ACCEPT, nine minor fixes |
| rf-duality | fresh Opus (10:59Z) | FIXES NEEDED | dual as "best linear lower bound", attained; shorter full-rank step; one nearest-point lemma; closing remark that answers its question | fresh Opus, together with bo-lift: one fixed-average duality lemma proved once | Astra: FIX NEEDED (one infeasible family); corrected as specified, verified; stays accepted |
| bo-lift | fresh Opus (10:59Z) | FIXES NEEDED | the closing remark's form as the statement (gap bound first, for every optimal witness); no repeated separation argument; smallest example (qubit, I/2, N = 2) | same Opus author | Astra: FIX NEEDED (dropped ambient non-attainment); restored with Astra's polynomial example, verified; stays accepted |
| bo-lastparticle | fresh Opus (10:59Z) | FIXES NEEDED | pure input first, mixed by mixing; worked qubit example and Chiribella's small case; one parameter x = r(k−1)/(N−1) | fresh Opus, together with bo-formation | Astra: ACCEPT (wording nits applied) |
| bo-formation | fresh Opus (10:59Z) | FIXES NEEDED | limit without the rate or Fekete (fix k, N → ∞, k → ∞); honest closing remark (Husimi route has the better exponent at fixed ρ); smallest case named | same Opus author | Astra: FIX NEEDED (opening ebit count, N = 3 optimality, threshold); repaired as specified, verified; stays accepted |

Gemini was on hold for the whole wave and Muse only briefly, so the four later readers were fresh Opus
delegates (advisor's amendment of 10:58Z). No reader questioned the mathematics; all four asked for a
more natural statement, and in each case the reader's statement was adopted.

## What is still open

- `bo-rate`: the true order of E_F − L_N^S (numerics: log N/N).
- `bo-lastparticle`: e_k ≤ C r k/N?
- `bo-twobody`: is √(r−1) attained for r ≥ 3?
- `sh-reference-sectors`: per-copy penalty of reading the global permutation type.
- `fd-fock-sphere`: elementary proof of the all-charge sphere theorem.
- `bo-limits` (C6, vital): now unblocked, since `bo-formation` is accepted.
- Quantitative prior continuity bounds for roofs (Nielsen 2000, later Shirokov) not read; until then
  `rf-continuity`'s estimate is not claimed new.
- `bo-lift`'s check script does not yet test the dual where the level is not exact; `bo-lastparticle`'s
  tests k = N only at N = 2 (the reviewers' sweeps cover both).
- Numbers in node "Check" paragraphs are console output of the named scripts, not files in `runs/`
  (rule 6); each node now names the command.

## Recommendation for wave 3

1. **Algorithms and code first** — the theory now gives certified two-sided bounds, so the code nodes
   can be written against accepted statements:
   - `co-level`: the semidefinite programme for L_N^pol and L_N^S (bo-lift, bo-formation): every level
     is a certified lower bound on the roof / on E_F; with the Gram certificate as output.
   - `co-roof` / `al-grid`: the grid linear programme with its explicit lower bound (A8) for the upper
     side; together they give certified intervals.
   - Test on the two-qubit family (exact) and on random qutrit-qutrit states.
2. **The analysis line**, now that `rf-duality` and `rf-continuity` are accepted: `an-fieldfit` (the
   smoothed problem and its Gibbs density), then `an-equation` (the roof equation on faces, qutrit
   counterexample), then `an-curvature`. These are drafted in the plan and need only the accepted
   duality.
3. **Cost:** `bo-limits` (C6, vital) is unblocked; write it with B6's growing-k bound. In parallel,
   `sh-reference-sectors` as an exploratory node, since its answer decides whether any Bose system
   computes cost.
4. **Sharpen what was just proved:** `bo-rate` (log N/N) and the k/N form of last-particle rounding are
   the two places where numerics say the accepted bounds are loose; both are good single nodes.
5. **Who does what (roster of 10:58Z, "prioritise claude usage: use opus workers predominantly"):**
   every node of wave 3 is written by a fresh Opus delegate and reviewed first by Astra; Astra
   authors only a step on which an Opus proof has failed (in wave 3 the likely candidates are the
   k/N form of last-particle rounding and the lower bound in `bo-rate`). Gemini or Muse, when at
   pace, give the second reading and the two-standards reading of vital nodes.
6. **Cost of wave 3 (estimate):** wave 2 used 5 points of the Codex weekly window (33% → 38%) for
   15 nodes and their revisions, as author of everything, and 3 points of Claude's (88% → 91%) as
   reviewer of everything. Claude's week resets at 16:00Z today, so a wave of 8–10 nodes (three
   code, three analysis, two cost) with Opus authors fits comfortably in the new Claude week; Astra as
   reviewer costs roughly a third of what Astra as author cost in wave 2, which leaves the Codex
   margin (+2.2 now) intact.

## Quota

(start and end readings; see the end of this file.)

## Paused (11:57Z, advisor's wind-up: Claude quota)

- No delegate of wave 2 is running; nothing was dispatched after the wind-up. No final pace reading was taken.
- `rf-duality`, `bo-lift`: standards revision complete on disk; checked by Astra (FIX NEEDED, specific); the orchestrator applied Astra's corrections and verified them (commit 3d9c6f4, after the advisor's snapshot 9eede86).
- `bo-lastparticle`: revision complete; Astra ACCEPT; wording nits applied (c64b14a).
- `bo-formation`: revision complete; Astra FIX NEEDED (three local items), repaired as specified and verified (c64b14a).
- So `dag.md`'s "accepted" now refers to the revised texts, each checked by Astra with its corrections applied by the orchestrator but not re-read by Astra after those corrections.
- Open: citation pointers in other nodes (`waves/wave-02-tasks/citation-updates.md`); Astra's minor Book-pass items in the four reviews; `nodes/main.pdf`, `dictionary.pdf`, `summary/summary.pdf` not rebuilt after these revisions; the report's Quota section has only the start reading (09:10Z) and the in-wave readings in `waves/wave-02-pace.md`.
