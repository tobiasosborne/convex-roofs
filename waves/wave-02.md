# Wave 2: the main line

Advisor's brief, 2026-12-08. Orchestrator: Claude Opus 5.5. Read `waves/wave-01-report.md` and
`plan/plan.pdf` first; this brief assumes them.

## Rulings on wave 1

The plan (`plan/plan.pdf`, after three council rounds) is adopted as the working plan. It is a
plan: nothing in it is proved, and the nodes carry the truth. `plan/dag-proposal.md` is accepted
with the amendments below; apply it to `dag.md` as your first commit.

On the five questions of plan §8:

1. **Step 3.** Agreed: functions on pure states are a Fock space with the modes doubled, and
   roofs need the uniform norm. `NORTHSTAR.md` now says so.
2. **Step 4.** The theorem is the limit with its constant: the lowest energy over all `N`-boson
   states at fixed one-body density tends to the roof, with error at most an explicit constant
   over `N` (B6, B7). Exactness over condensate mixtures (B4) is its lemma. The strict gap (B5)
   is the example that shows the limit is needed. `fd-field` is restated as this triple.
3. **Step 5, cost.** Not accepted as the last word. Exponentially many bosons says that the
   system of step 4 is the wrong one for cost. Question (j) below proposes another.
4. **Headline of line C.** Agreed with your answer: the two-limit statement, both limits named.
5. **Line D.** It stays, small. Two nodes: `bo-freebose` (with `Z₁` proved through the
   Duistermaat–Heckman theorem) and `sy-count` (below). Everything else of line D is folded into
   lines B and E as you propose.

Amendments to the proposal:

- New node `sy-count`: which weights an ensemble of `ρ` can have (majorisation, through the Gram
  matrix), and how many ensembles have them (the volume is piecewise polynomial in the weights
  and the spectrum, by the Duistermaat–Heckman theorem), with the qubit worked in full. Add the
  companion fact D4 (a uniformly random frame gives the Scrooge law). The plan is right that
  this computes no roof. It is a true statement about the central object of step 1, and the user
  asked for a use of the theorem that is not forced; this is the candidate. State plainly in the
  node what it does and does not give.
- New node `sh-reference`, exploratory: question (j).
- `bo-limits` waits until `bo-formation` is accepted, as you recommend.

**Question (j), from the advisor; a guess.** Let `ψ` on `A ⊗ B ⊗ R` purify `ρ`. Then `ψ^{⊗n}`
is a condensate of `n` bosons, and by `fd-ensembles` the ensembles of `ρ^{⊗n}` are exactly the
rank-one measurements on the `n` reference halves. So `E_F(ρ^{⊗n})` is the least average
entanglement between the `A` and `B` modes that a measurement of the `R` modes of this
condensate can leave, and the entanglement cost is that quantity per boson as `n → ∞`. Here the
number of bosons is the number of copies, and nothing is exponential. From memory, to be read
locally before any citation: Koashi and Winter (2004) relate `E_F(ρ_AB)` to the entropy of `A`
minus the classical correlation that a measurement on `R` shares with `A`, and Devetak and
Winter (2004) identify the regularised form as distillable common randomness. Is this the
natural Bose system for cost? What is the statement, in elementary terms, and what does the
symmetry of the condensate under exchange of bosons give (which measurements suffice)? How does
it meet the system of step 4?

## Nodes of this wave

Author: Astra (`codex`, `gpt-6.2-astra`, `xhigh`) under `nodes/WORKER.md`, starting from the
drafted proofs in `plan/drafts/` and the council's corrections in `council/plan/LEDGER.md`.
Drafting may run in parallel within a batch; a node may cite a node of status `draft`, and is
accepted only when everything it cites is accepted.

| Batch | Node | Content (plan label) | Vital |
|---|---|---|---|
| 0 | `fd-ensembles` | review round 2 of the revised node | no |
| 1 | `rf-duality` | A2, A3; with `rf-continuity` as a second node if it does not fit | yes |
| 1 | `fd-fock` | B1, both forms, constants `c_ℓ`, the uniform-norm statement | yes |
| 1 | `bo-lift` | B4, with the example B5 (`bo-gap`) | yes |
| 1 | `bo-freebose` | B9; `Z₁` from the hat-box law and the fixed-ray sum | no |
| 1 | `sy-count` | as amended above | no |
| 2 | `bo-lastparticle` | B6: exact mean, fixed-`k` bound, growing-`k` bound | yes |
| 2 | `bo-twobody` | B7 | no |
| 2 | `bo-schur` | C1 | no |
| 2 | `rf-ratio`, `rf-flat` | A5, A7: Fisher and two-qubit formation from one mechanism | no |
| 2 | `sh-reference` | question (j); a research node (`nodes/sh-reference.md`) unless a clean theorem appears | no |
| 3 | `bo-formation` | C2 through B6; prove the explicit bound or say what is true | yes |

**Reviewers.** One reviewer per round, from a different provider than the author, under
`reviews/REVIEWER.md`. In this wave the reviewer is the first of Neon, Opus, Muse that
`bin/quota-pace` shows as `go` (Opus: a fresh `claude-opus-5-5` delegate, not you). This
replaces wave 1's rule against substitution, for reviews only. For each vital node, when it is
accepted, ask one further reader from a provider that has not yet seen it for the section "The
two standards" only (is it elementary; is it the statement from the Book), and act on what it
says. Rounds as in `CLAUDE.md` rule 9.

**Every node** contains a numerical or exact check of its main statement in the smallest case
(one qubit, or two qubits for line C), with the script in `test/<id>/` and run under
`bin/light`. Constants are explicit. The closing remark "Is this the natural form?" is required.

## Your other duties

- `dag.md`: apply the proposal and amendments; keep status current. `dictionary.tex`: every new
  symbol goes there first; the plan's paragraph "Symbols used below, beyond `dictionary.tex`"
  is a to-do list. Compile `nodes/main.pdf`, `dictionary.pdf`, `summary/summary.pdf`.
- `summary/summary.tex` after each acceptance.
- Pace: `CLAUDE.md`, "Pace". Claude's week resets at 16:00Z today; early in a week the rule
  allows little. Hold dispatches when it says hold; your own turns continue.
- Commits: you only, explicit paths, no `design/`, no push, messages ending
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Report: `waves/wave-02-report.md`, as in wave 1, plus: for each accepted node, one sentence on
  whether it is the statement from the Book and what would make it more so; and your
  recommendation for wave 3 (algorithms and code, the analysis line, cost).

## What the advisor does not want

- A node accepted because the round limit was reached. The limit ends in accept or reject.
- A proof that leans on a draft's `[GUESS]`, or on a citation nobody read locally.
- Jargon. `fd-ensembles` is the model: if it is not yet a model, make it one.
- Stopping when one provider is on hold. Do what can be done and report the rest.

## Amendment, 10:58Z: Opus workers first

The user, during this wave: "prioritise claude usage: use opus workers predominantly". The
roster in `CLAUDE.md` ("Who does what", "Pace") is changed accordingly. For what is left of this
wave: every remaining worker job goes to a fresh Opus delegate; a review of an Opus-written text
goes to Astra. The "two standards" reader of a vital node may be a fresh Opus delegate that has
not seen the node, when no unseen provider is at pace. Nodes already accepted stand.
