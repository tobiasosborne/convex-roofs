# Council brief — the wave-1 plan for convex roofs

Round: ROUND (of at most 3). Frozen copies for this round are in `council/plan/round-ROUND/`.

## What the project is

The repository `/home/tobias/Projects/convex-roofs` studies the convex roof
`R_f(ρ) = min { ∫ f dμ : μ a probability measure on pure states with ∫ P dμ = ρ }`.
The user's thesis (`NORTHSTAR.md`) is that the roof has a natural home in probability measures on
pure states, hence in functions on pure states, hence in a system of many bosons, and that the
entanglement of formation and its relatives are statements about that Bose system. The plan under
review is the synthesis of seven independent drafts and two independent verifications.

## What to read

All paths are under `/home/tobias/Projects/convex-roofs/`.

- `council/plan/round-ROUND/NORTHSTAR.md` — the thesis and targets (frozen copy).
- `council/plan/round-ROUND/plan.pdf` (source `plan.tex`) — the plan under review (frozen copy).
- `council/plan/round-ROUND/dictionary.tex` — the notation and definitions the plan uses (frozen copy).
- `council/plan/round-ROUND/dag-proposal.md` — the node graph the plan proposes (frozen copy).
- From round 2 on: `council/plan/LEDGER.md` — earlier findings and what was done about each.
- Background, to consult as needed: the drafts the plan was synthesised from, `plan/drafts/*.md`
  (sources `meas`, `bos`, `form`, `symp`, `anal`, `muse`, `neon`), the verifications
  `plan/drafts/neon-verify-1.md` and `neon-verify-2.md`, the first node `nodes/fd-ensembles.tex`
  with its review `reviews/fd-ensembles.md`, and the literature in `refs/` (index `refs/README.md`;
  read the local copy before relying on any citation).

## The four questions

1. **Is each statement true as stated, or honestly tagged?** The plan's status words are
   accepted / verified / drafted / numerics / cited / guess / failed. A statement tagged drafted or
   verified that is false, or whose constants or hypotheses are wrong, is a blocker. A guess
   presented as more than a guess is a blocker.
2. **Is the architecture the natural one?** The standard is "from the Book": the formulation that
   makes the result feel inevitable. Is the main line (ensembles → duality → functions as operators
   → the bosonic ground-state problem → keep the last particle → formation → the two limits) the
   right spine? Is a step forced, or a detour? Is the Duistermaat–Heckman section honest about
   which uses are natural and which are forced?
3. **What is missing?** A needed step, a known result that settles or kills a step, a better route,
   a point of view nobody took.
4. **Is it elementary?** The reader knows linear algebra, probability, basic quantum mechanics and
   Fock space, nothing else. Every other notion must be defined where it is used, with the smallest
   example. List undefined notions.

Out of scope: typography; the working process; line-by-line refereeing of each draft's proofs (each
statement gets its own node and review later).

## Rules for seats

- Read-only. No edits, commits or pushes anywhere in the repository except your one output file and
  scratch files in `council/plan/round-ROUND/scratch-<seat>/`. Do not touch `design/` or
  `explore/measures-on-cpn-2/`. Nothing sent to outside services. Never use Claude Fable.
- Do not read the other seats' files of the current round.
- Small numerical probes are welcome (Python 3.12 in `.venv`, every run under
  `bin/light -- .venv/bin/python <script>`). Say for each finding whether you ran something or only
  read.
- Write the result file early and extend it after each finding.

## Output format (`council/plan/round-ROUND/<seat>.md`)

```markdown
Score: 7/10
Satisfied: no

| ID | Severity | Where | Finding | How to check |
|---|---|---|---|---|
| A1 | blocker | plan §2, line B6 | one sentence, at most 30 words | command, input and result, or "read only" |

### A1
**Claim.** Two to four plain sentences; every term defined where first used.
**Smallest example.** A concrete input with expected and actual result, or the exact command and its output.
**Suggested fix.** One or two sentences. The seat does not write the fix.
```

- **Score**: how ready the plan is to guide wave 2 as it stands, out of 10.
- **Satisfied**: `yes` when the seat has no blocker or major finding left.
- **Severity**: `blocker` (false, or must change before use), `major` (a real improvement in scope:
  missing step, wrong architecture, undefined notion), `minor`. Sections are written for blockers
  and majors only.
- At most ten findings. IDs carry the seat's letter (A Astra, G Neon, M Muse, C Opus) and stay the
  same across rounds; in round 2 and 3 say for each earlier finding of yours whether it is fixed.
