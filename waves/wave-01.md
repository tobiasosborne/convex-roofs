# Wave 1: the plan

Advisor's brief, 2026-12-08. Orchestrator: Claude Opus 5.5.

## Aim

Turn the thesis of `NORTHSTAR.md` into an argument plan: for each point of view, the chain of
statements we will try to prove, the bridges between the points of view, and the node graph that
follows from them. Prove the warm-up (`fd-ensembles`) on the way, as the first node and as the
model of how a node should read.

This wave follows how `~/Projects/almost-idempotent-positive-maps` began: independent drafts,
verification of the claims the plan leans on, a synthesis, a council on the synthesis. Look at
that repo's `plan/`, `council/` and early `git log` if a step here is unclear.

## Roster and how to dispatch

Use `delegate_task` (call `orchestrator_capabilities` once first). Targets:

| Role | Provider instance | Model | Options |
|---|---|---|---|
| Prover (Astra) | `codex` | `gpt-6.2-astra` | `reasoningEffort: xhigh` |
| Ideas, proofs, code (Neon) | `antigravity` | `gemini-4-neon` | `thought_level: high` |
| A different take (Muse) | `muse` | `muse-wonder-full-1.0` | `reasoningEffort: high` |
| Design, code, typesetting | `claudeAgent` | `claude-opus-5-5` | — |
| Reading, fetching, checking | native `Agent` | `sonnet` or `haiku` | — |

Never use Claude Fable for any subagent. Give every delegate the absolute repository path, the
files to read, the one file to write, and the rules of `plan/drafts/BRIEF.md` or
`nodes/WORKER.md` or `reviews/REVIEWER.md` as fits.

**Pace.** Run `bin/quota-pace` before every dispatch. Dispatch to a provider only on `go`. On
`hold`, do not move that work to another provider; do the stages that can run, or wait and check
again (not more often than every 15 minutes). Muse: one job at a time. If a provider stays on
`hold` for more than three hours, write down what is missing in the report and carry on without
it. Never spend reset credits or paid extra usage.

## Stage A: seven independent drafts

All drafters get `plan/drafts/BRIEF.md` and write `plan/drafts/<name>.md`. If Codex cannot take
five at once at pace, run them in the order below.

| Name | Model | Point of view |
|---|---|---|
| `astra-measures` | Astra | Probability and convexity. Measures with a fixed average; the warm-up; the roof as a linear programme; duality; the structure of optimal measures; closed formulas and why they exist. Questions (a), (b), (h). |
| `astra-bosons` | Astra | Many bosons and quantum fields. Functions on pure states and Fock space; the roof with creation and annihilation operators; which many-boson states are mixtures of condensates and what the others mean. Questions (b), (c), (d). |
| `astra-formation` | Astra | Quantum Shannon theory. The entanglement of formation and the entanglement cost as statements about a Bose system; why the asymptotic theory of many identical copies makes this natural; local operations; the failure of additivity; distillable entanglement as the next target. Questions (d), (g). |
| `astra-symplectic` | Astra | Symplectic geometry. Pure states as a phase space; the average map and the unitary group; the classical limit with `ħ = 1/N`; what the convexity and stability theorems of that geometry say about roofs. Question (e). Uses `explore/measures-on-cpn-2/` if it has landed. |
| `astra-analysis` | Astra | Analysis and differential equations. The roof as a convex envelope and the equation it solves; smoothing flows and the zero-temperature limit; transport of measures with a fixed average; large deviations for many copies; diffusion-like algorithms. Question (f). |
| `neon-ideas` | Neon | Across all points of view. Fifteen to twenty candidate theorems and connections, each stated precisely, ranked by how natural and how plausible it is, each probed with a small numerical experiment or a short argument. New algorithms for computing roofs, with a prototype of the most promising one in `plan/scratch/neon-ideas/`. |
| `muse-alt` | Muse | A different take. Reads only `NORTHSTAR.md`, `CLAUDE.md` and `dictionary.tex`; does not read the session, the surveys or `dag.md`. Proposes its own formulation of the whole story, says where it expects the thesis to be weaker than hoped, and names the points of view we have missed. |

## Stage B: check what the plan will lean on

Read the seven drafts. Pick the claims the synthesis would rest on that are tagged `[PROVED]` or
`[NUMERICS]` and look either decisive or doubtful; pick at least four, across at least three
drafts. Give them to two Neon verifiers (`plan/drafts/neon-verify-1.md`, `neon-verify-2.md`), who
re-derive each one independently and test it numerically, and report for each: holds, fails (with
the counterexample), or unclear. Where the drafts contradict each other, the contradiction goes
to a verifier too.

## Stage C: the first node

`fd-ensembles`, the warm-up of `NORTHSTAR.md`. Take the best statement from the drafts
(question (a) of the brief). Worker: Astra, writing `nodes/fd-ensembles.tex` under
`nodes/WORKER.md`. Reviewer: Neon, under `reviews/REVIEWER.md`. It is not marked vital. This node
sets the style for everything after it: it must be readable by a student with linear algebra,
probability and basic quantum mechanics, and it must be the statement from the Book. If the
natural statement turns out to be two nodes, make two.

## Stage D: the synthesis

You write `plan/plan.tex` (compiled, PDF committed), version 0. It contains:

1. The story, in order, in elementary terms, in at most three pages.
2. For each point of view, the chain of statements: statement, depends on, tag, source draft.
3. The bridges between points of view, as precise statements.
4. The candidates for "from the Book": the five to ten statements the project should be built
   around, and for each the closest prior result.
5. What the verifiers found, including what failed.
6. A proposed node graph, in `plan/dag-proposal.md`: the existing rows of `dag.md` kept, merged,
   restated or retired, each with a reason, and the new rows. Mark which nodes are vital. Do not
   rewrite `dag.md` itself beyond status changes for `fd-ensembles`; the advisor rules on the
   proposal.
7. The dictionary. `dictionary.tex` is the single database of notation and definitions: each
   symbol and each term is defined there once, and every draft, node, review and the plan use it
   and do not redefine it. Version 0 was built from the session's notation. Bring it to the two
   standards: each entry defined from linear algebra, probability and basic quantum mechanics,
   with the one-qubit example where it helps; add what the plan needs; remove what nothing uses.
   Definitions only, no theorems. Record every change of an existing symbol in its table of
   clashes.
8. Open questions for the advisor.

Typeset with the existing `nodes/macros.tex` style. The design package in `design/` is not yet
selected by the user; do not adopt it.

## Stage E: council on the plan

Four reviewers from four providers read `plan/plan.pdf` with the same brief: Astra, Neon, Muse and
a fresh Opus. Each writes `council/plan/round-N/<model>.md` with a score out of 10 and numbered
findings (blocker, major, minor). The brief asks four things: is each statement true as stated or
honestly tagged; is the architecture the natural one; what is missing; is it elementary. Keep
`council/plan/LEDGER.md` with the scores and one row per finding and what was done about it.
Revise the plan after each round. Stop when no blocker or major finding is open, and after three
rounds at the latest.

## Stage F: report

Write `waves/wave-01-report.md`: what was done, by whom; what the plan now says in half a page;
every claim that failed verification; open findings; quota used per provider (from
`bin/quota-pace` at start and end); what you recommend for wave 2. Update
`summary/summary.tex` to the new north star and the state after this wave.

## Commits

You are the only one who commits in this wave. Commit small and often, with
`git add <explicit paths>` only: `plan/`, `council/`, `waves/`, `nodes/fd-*`, `reviews/`,
`dag.md`, `dictionary.*`, `summary/`, and new entries of `refs/README.md`. Two other agents are
writing in `design/` and `explore/measures-on-cpn-2/`; never stage or touch those. No remote
exists; do not push. End commit messages with
`Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## What the advisor does not want

- A synthesis that averages the drafts. Choose. Say which formulation is the natural one and why.
- Claims promoted on the way from a draft to the plan. A `[GUESS]` stays a guess.
- Jargon. If the plan needs a notion from geometry or analysis, it defines it in elementary terms.
- Waiting on the advisor. Decide what you can, record what you decided, and raise the rest in
  the report.
