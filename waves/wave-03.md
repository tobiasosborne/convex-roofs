# Wave 3: the other views, the code, and the first overview

Advisor's brief, 2026-12-08. Orchestrator: Claude Opus 5.5. Read `waves/wave-02-report.md`,
`NORTHSTAR.md`, `CLAUDE.md` (the roster and the pace rule changed today) and `dag.md` first.

## Where we stand

Wave 2 accepted fifteen nodes: the main line from the warm-up to formation
(`fd-ensembles`, `rf-duality`, `rf-continuity`, `fd-fock`, `bo-lift`, `bo-gap`,
`bo-lastparticle`, `bo-twobody`, `bo-schur`, `bo-formation`), the closed formulas (`rf-ratio`,
`rf-flat`), and three side nodes (`bo-freebose`, `sy-count`, `sh-reference`). So two of the four
points of view of `NORTHSTAR.md` now have theorems. The other two do not: nothing is accepted in
the analysis line, and the symplectic line has two nodes that compute no roof. There is no code
and no overview.

## Aim

1. Give the analysis view its theorems (line E).
2. Close cost as far as it goes (`bo-limits`, vital) and the Shannon-theory side statements.
3. Turn the accepted theory into code that returns certified two-sided intervals for a roof.
4. Find what the symplectic view honestly gives, including the user's wish about the
   Duistermaat–Heckman theorem, as an exploration and not as nodes yet.
5. Write version 0 of the overview (`fd-views`): the entanglement of formation explained from
   each point of view, every statement pointing to an accepted node or marked "not yet".
6. Bring the accepted nodes to their Book form, as the wave-2 report says for each.

## Roster for this wave

The user, 2026-12-08: "prioritise claude usage: use opus workers predominantly".

- **Author of every node, code and text: a fresh Opus delegate** (`claudeAgent`,
  `claude-opus-5-5`, effort `high`), except the two rows marked Astra.
- **Astra** (`codex`, `gpt-6.2-astra`, `xhigh`) is the author of the two hardest steps and the
  first reviewer of everything Opus writes.
- **Reviewer of an Opus text:** the first of Astra, Neon, Muse that `bin/quota-pace` shows as
  `go`. Never Opus. If none is `go`, the node waits as `draft`; meanwhile a fresh Opus delegate
  may attack it (rerun the check, hunt for a counterexample, try the smallest cases), and the
  author fixes what that finds. That is preparation, not a review, and it never accepts a node.
- **Reviewer of an Astra text:** a fresh Opus delegate.
- No Claude Fable anywhere. Sonnet or Haiku for fetching and reading sources.
- **Pace.** `bin/quota-pace` before every dispatch, at most every five minutes. Claude comes
  first: its week ends at 16:00Z today with share unspent, and early in the new week the rule
  allows little. So launch all of batch 1 at once, now, and do the Opus-heavy work before 16:00Z.
  When Claude is on `hold`, authorship falls to Astra, then Neon. Reviews in this order when
  reviewers are scarce: vital nodes, line E, code, the rest.

## Nodes

All rows cite only accepted nodes, so batch 1 runs in parallel. Start each author from the
drafted proofs in `plan/drafts/` (the row's plan label says where) and the council's
corrections in `council/plan/LEDGER.md`. Rules as in wave 2: `nodes/WORKER.md`; a check of the
main statement in the smallest case, script in `test/<id>/`, numbers saved to `runs/<id>/`, run
under `bin/light`; explicit constants; the closing remark "Is this the natural form?".

| Batch | Node | Content | Author | Vital |
|---|---|---|---|---|
| 1 | `an-equation` | E1: the equation the roof solves, face by face; the qutrit example where full-rank states alone do not determine it | Opus | yes |
| 1 | `an-fieldfit`, `an-curvature` | the smoothed problem at temperature `τ`, its unique Gibbs density, the second derivative of the smoothed roof; E2 | Opus | no |
| 1 | `al-entropic` | E3: cooling, `0 ≤ R_τ − R_f ≤ …` with explicit terms; what the limit law is | Opus | no |
| 1 | `al-flow` | E4: the exact reweighting path and its excess cost; say plainly what stays a guess | Opus | no |
| 1 | `rf-width` | A4 | Opus | no |
| 1 | `al-grid` | A8: the grid programme and its two-sided bound | Opus | no |
| 1 | `bo-toeplitz` | B8: two-sided bound for every continuous cost | Opus | no |
| 1 | `bo-hbar` | D2: the commutator, the condensate variance, the overlap; `ħ = 1/N` | Opus | no |
| 1 | `rf-fisher` | Br3: the Fisher roof is the least noise inside the condensates | Opus | no |
| 1 | `bo-limits` | C6: the two limits for cost do not commute; how many bosons are needed | Opus | yes |
| 1 | `sh-series`, `sh-rates`, `bo-locc` | C3–C5, C8, C9 | Opus (one author each) | no |
| 1 | `bo-rate` | the true order of `E_F − L_N^S`; the numerics say `log N / N`. Prove the upper bound of that order with its constant, or the matching lower bound, or say exactly what blocks it | **Astra** | no |
| 1 | `bo-lastparticle` (sharpen) | `e_k ≤ C r k/N`, replacing the present shape in `k`; as a new statement in the node, the accepted ones untouched | **Astra** | no |
| 2 | `an-ldp` | E5, after `al-entropic` | Opus | no |
| 2 | `an-smoothed-ef` | the smoothed formation roof at `I/(ab)`, after `an-fieldfit` | Opus | no |

A row whose natural statement turns out to be two nodes becomes two. A row whose statement
turns out false becomes a node that says what is true, with the counterexample.

## Code

Three code nodes, each by one Opus author, reviewed like a node (the reviewer runs the tests).
`src/<id>/`, `test/<id>/`, `runs/<id>/`; a docstring that states the question, the command and
the checks; inputs outside the validated range refused, and the refusal tested (`CLAUDE.md`).
No solver for semidefinite programmes is installed: add `cvxpy` and `clarabel` to
`requirements.txt` and `.venv`, and say so in the report.

- `co-level`: the levels `L_N^pol` and `L_N^S` as semidefinite programmes (`bo-lift`,
  `bo-formation`), each returning a lower bound together with the dual matrix that certifies it,
  checked after solving in exact or interval arithmetic.
- `co-grid`: the grid programme of `al-grid`, returning an upper bound with its ensemble and the
  lower bound of A8.
- `co-interval`: the two together as one function `roof_interval(f, ρ)` and
  `formation_interval(ρ)`. Tests: the two-qubit family, where `rf-flat` gives the exact value;
  the qubit example of `bo-gap`; then twenty random states each of sizes 2×3 and 3×3, with the
  widths tabulated against `N` and grid size. Say honestly how wide the intervals are. Neon's
  prototype in `plan/scratch/neon-ideas/roof_solver.py` is unreviewed; use it only as an idea.

## The Book pass

One Opus editor, then one check by Astra that no accepted statement changed its content. Apply
the "Book" sentence of the wave-2 report to each accepted node where it asks for a change of
order or headline: `fd-ensembles` (measurement on a purification first), `rf-duality` (lead with
the contact set and the sharp bound; the duality itself is cited), `rf-continuity` (Bures form
as headline), `bo-lift` (the two-line form as the statement), `sy-count` (the qubit chain
first), `bo-twobody` (the marginal form first), `sh-reference` (the identity
`E_F(ρ^{⊗n}) + J(Aⁿ|Rⁿ) = n S(ρ_A)` first), `rf-flat` (any symmetric `J`, if it costs nothing).
Move the numbers of every "Check" paragraph into `runs/<id>/` (rule 6). A node whose statement
changes in content goes back to `draft` and through review.

## Exploration: what the symplectic view gives

Two Opus explorers, independent, each writing `explore/symplectic-2/<name>.md` in the format of
`plan/drafts/BRIEF.md` (tags `[PROVED]`, `[NUMERICS]`, `[CITED]`, `[GUESS]`). One Muse explorer
with the same brief if Muse is `go`. Then one Astra referee who tries to break the two or three
statements the explorers rank highest. Nothing here is a node until the advisor says so.

The question: what is the strongest true statement about roofs, and about the entanglement of
formation, that needs the phase-space structure of the pure states? And is there a place where
the Duistermaat–Heckman theorem (in elementary terms: for the expectation values of the
generators of a group of unitaries, stationary phase is exact) does work that nothing simpler
does? Wave 2 found it only names `Z₁`; partial fractions prove it. The advisor's leads, all
guesses:

1. *Bogoliubov is exact.* The sum `Z₁(K) = (r−1)! Σ_i e^{k_i}/Π_{j≠i}(k_i − k_j)` has one term
   for each condensate in an eigenvector of `K`, and the denominator is the Gaussian integral
   over the other `r − 1` modes around that condensate. So for one-body Hamiltonians the
   one-loop (Bogoliubov) approximation of the classical partition function is exact, at every
   temperature, including around the saddle points that are not minima. Is that a theorem with
   a clean statement here, and is the converse true (exact only for one-body Hamiltonians)?
2. *Polynomial costs at positive temperature.* `∫ p(P) e^{y_W} dν = p(∂_W) Z₁(W)` for a
   polynomial `p` in the entries of `P`. So every term of the high-temperature expansion of the
   smoothed roof of a polynomial cost is an explicit function of the eigenvalues of `W`. Does
   this give an algorithm (cooling with an exact series) or an exact formula for a family of
   costs? For the variance, a Gaussian integral over one real variable turns `e^{β y_A²}` into
   `Z₁` of `W + tA` (survey 2, unreviewed).
3. *Local unitaries.* The entropy of entanglement is constant on the orbits of the local
   unitaries. Over one orbit, with a field `W_A ⊗ 1 + 1 ⊗ W_B`, the Gibbs integral is a product
   of two integrals over all states with a fixed spectrum (the Harish-Chandra–Itzykson–Zuber
   integral), where the theorem does real work. Is there a statement about the formation roof
   that uses this, or do the witnesses of entangled states never have this form?
4. *Other families of pure states.* The thesis has three ingredients: a set of pure states that
   one group moves around, measures on it with a fixed average, and many particles. Replace all
   rays by the Slater determinants of `k` fermions in `d` modes. The average of a measure is now
   a one-body density matrix with eigenvalues in `[0,1]`, the roof of the Hartree–Fock energy
   is a constrained search (Lieb's variational principle is a statement about it), and the
   classical partition function is the integral above over projectors of rank `k`, where the
   theorem is not replaceable by partial fractions. Replace them by product states of `A` and
   `B`: the constraint `∫ P_a ⊗ P_b dμ = ρ` has a solution exactly when `ρ` is separable. Is the
   whole main line (warm-up, duality, Fock space, levels) true for such families, with the
   same proofs? If so the Book statement is about a family of pure states and its group, and
   bosons are the first case.
5. *The warm-up as geometry.* `fd-ensembles` moves every ensemble of `ρ` to one of `I/r` by
   `ρ^{-1/2}` with a change of weights. Without the change of weights (rays moved, weights
   kept) the question "which measures can be moved to average `I/r`" has a known answer in
   terms of the mass of subspaces. Does that give anything for roofs?

A use that is forced is worth nothing. If none of these is natural, say so and say why, and say
what the symplectic view does give.

## The overview, version 0

One Opus writer, started now from the accepted nodes, revised once at the end of the wave with
what this wave accepted. `overview/overview.tex` and its PDF, plain style (`nodes/macros.tex`;
the design package is not selected). Ten to fifteen pages. The reader has linear algebra,
probability, basic quantum mechanics and Fock space, and nothing else.

Shape: one running example carried through every section (a two-qubit state from the family of
`rf-flat`, with its numbers). Then the entanglement of formation four times:

1. as the cheapest way of mixing, and equivalently as the entropy of `A` that no measurement on
   the environment explains (`fd-ensembles`, `rf-duality`, `sh-reference`);
2. as the lowest energy per particle of many bosons at a fixed one-particle density
   (`fd-fock`, `bo-lift`, `bo-gap`, `bo-lastparticle`, `bo-formation`), with the cost as the
   place where this picture stops (`bo-limits`);
3. as a problem on a phase space with `ħ = 1/N` (`bo-hbar`, `bo-freebose`, `sy-count`, and
   whatever the exploration finds; say plainly that this view is the thinnest);
4. as the largest convex function below the entropy, the equation it solves, and cooling
   (line E).

Then a section "How the views fit together": the same statement in each language, as a table
whose every cell cites a node. Every mathematical statement cites an accepted node by id, or
carries the words "not yet proved" and the node's status. No statement is stronger than its
node. Use `dictionary.tex` and define nothing twice. A reviewer (first of Astra, Neon, Muse at
`go`) checks the final version against the nodes, statement by statement, and for the two
standards.

## Prior work

`nv-novelty`: one Opus researcher with Sonnet readers. For each accepted node, the closest prior
result, fetched into `refs/` and read locally, cited by theorem number, with what our node adds
or the plain statement that it adds nothing. Start with the two debts of the wave-2 report
(continuity bounds for roofs: Nielsen 2000 and later Shirokov; Koashi–Winter 2004 and
Devetak–Winter 2004 for `sh-reference`). No personal details in any request to an outside
service; a generic client name.

## Your other duties

- Wave 2 may still be writing its last commits when you start. Do not touch
  `waves/wave-02*`. Begin edits of the shared files (`dag.md`, `dictionary.tex`, `summary/`,
  `nodes/main.tex`) only once `git log` shows wave 2's final report commit.
- `dag.md` status after every verdict; add the rows of this brief that are new (`co-grid`,
  `co-interval`). `dictionary.tex`: every new symbol goes there first. `summary/summary.tex`
  after each acceptance. Compile the PDFs.
- Review rounds as in `CLAUDE.md` rule 9. For each vital node accepted, one further reader for
  "The two standards" from a provider that has not seen it (a fresh Opus delegate if the node
  was written by Astra; otherwise Neon or Muse; if neither is at pace, record it as open and go
  on).
- Commits: you only, explicit paths (`nodes/`, `reviews/`, `src/`, `test/`, `runs/`,
  `overview/`, `explore/symplectic-2/`, `waves/wave-03*`, `dag.md`, `dictionary.*`, `summary/`,
  `refs/README.md`, `requirements.txt`), never `design/`, no push, messages ending
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Keep `waves/wave-03-tasks/LOG.md` and `waves/wave-03-pace.md` as wave 2 did.
- Report: `waves/wave-03-report.md`, in the form of wave 2's: verdicts; a Book sentence for each
  accepted node; every claim that turned out false; the widths the code actually achieves; the
  explorers' ranked statements and the referee's verdicts; what is open; and your
  recommendation for wave 4.

## What the advisor does not want

- Waiting on the advisor. Decide, record, go on.
- A node accepted by the model that wrote it.
- An overview that sounds finished where the nodes are not.
- Jargon. A notion from geometry or analysis is defined in elementary terms where it is used.

## Amendment, 11:12Z: spend Claude's week, and stop before the reset

The user: "our objective is to use up claude quota before reset, and to stop work before reset".
Claude's week resets at 16:00Z today. This overrides the pace rule for Claude until then, and
sets a hard stop for the whole wave. The other providers stay on the pace rule.

**The stop.** Nothing runs at or after 16:00Z, on any provider.
- No new dispatch after 15:15Z.
- Every task text carries: "write your file by 15:30Z; if unfinished, save what you have with a
  first section 'Unfinished' saying exactly what is missing".
- At 15:35Z cancel (`task_cancel`) whatever still runs.
- Last commit and `waves/wave-03-report.md` by 15:50Z. Then end. Start nothing for later.
- Commit after every result and keep the report as a running file from now on, so that running
  out of Claude share early loses nothing. A node not reviewed by then stays `draft`; say so.

**Spending Claude's share.** Until 15:15Z, whenever fewer than about twenty Opus delegates are
running, start more from this list, in this order. All are useful with or without review today;
their texts wait as `draft` for a reviewer of another provider.
1. *Attack the drafts.* One fresh Opus attacker for each wave-3 draft as it lands (rerun the
   check with its own code, smallest cases, hunt for a counterexample); the author fixes what
   it finds; then the review by Astra, Neon or Muse.
2. *Audit what wave 2 accepted.* Every accepted node was reviewed by one model only. One fresh
   Opus auditor per node, who has not seen its review: re-derive the main statement
   independently, test it numerically with its own code in the smallest cases and one size up,
   and try to break it. Output `reviews/<id>-audit.md`. A blocker puts the node back to `draft`.
3. *Draft the rest of the graph.* One Opus author per open row of `dag.md` that has a statement
   and whose dependencies are accepted or drafted: `rf-additive`, `rf-thermal`, `rf-moments`,
   `bo-twoqubit`, `bo-holevo`, `bo-sectors`, `sh-nonadd`, `al-wells`, `al-recover`,
   `fd-fock-sphere`, `sh-reference-sectors`, the fluctuation rows (`bo-hessian`, `bo-omega`,
   `bo-doublet`, one author), and the two question rows as research notes (`rf-class`,
   `bo-dictionary`: each row of the dictionary marked theorem, identity or analogy).
4. *Port the session's code* as code nodes: `co-schur`, `co-fluct`, `co-anneal`.
5. *Design specimens for the user's choice.* When overview v0 exists, one Opus typesetter sets
   its first four pages in each of the three directions of `design/` (`journal`, `series`,
   `layers`), written to `design/specimens/overview-<direction>.pdf`. This is the one exception
   to "never `design/`": commit those three PDFs. Nothing else adopts the design.
