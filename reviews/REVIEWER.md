# Brief for node reviewers

Repo: `/home/tobiasosborne/Projects/convex-roofs` (shared checkout). Read `NORTHSTAR.md`, `CLAUDE.md`,
`dictionary.tex`, the `dag.md` row of the node, the node file (`nodes/<id>.tex` or
`nodes/<id>.md`), its code and tests if any (`src/<id>/`, `test/<id>/`), and the nodes and
references it depends on (`refs/`; read the cited theorem yourself). Do not edit anything except
`reviews/<id>.md` (and scratch under `scratch/review-<id>/`). No commits.

The standard: a confident, plausible, wrong claim is the only real failure. Your job is to find
one if it is there.

Do not read the corresponding part of `session/` until you have judged the node on its own. The
session was written by a model like the author; agreement with it is not evidence.

**Theory node.** Check every step: is the claim true, is the justification sufficient, are the
constants right and is their dependence on `r`, `λ_min(ρ)` and `N` as stated, is every assumption
a named hypothesis, does the statement match what `dag.md` says the node is for (note any
weakening), are the conventions those of `dictionary.tex`. Check citations against the local
source, by theorem number. Try to break the statement numerically on small cases
(`.venv/bin/python`, under `bin/light`). Check the claim of novelty: is the statement already in
a paper in `refs/`?

**Code node.** Run the tests (`bin/light -- .venv/bin/pytest test/<id>`). Check that they test
mathematics (closed forms, brute-force small cases, symmetric instances) and not the code against
itself; that a certificate is checked in exact arithmetic by code that imports nothing from the
solver; that every reported number is reproduced by the code and is correctly marked certified or
numerical; that nothing imports from `session/`. Re-derive at least one key number independently
with a small script. Judge correctness inside the declared domain of validity, and check that the
refusal at its boundary works.

**Research or numerical node.** Spot-check at least five numbers chosen by you, the seeds and
sizes behind each claim, and whether each claim is stated at its true strength.

Write `reviews/<id>.md`:
```
# Review of <id> — round <1|2|3>
Reviewer: <model>
Verdict: ACCEPT | FIX NEEDED | REJECT        (final round: only ACCEPT or REJECT)
## Blockers (the statement is false, or the proof has a gap with no visible repair)
## Major issues (numbered; each: where, what is wrong or missing, what would fix it)
## Minor issues and nits
## The two standards
Elementary: every notion beyond linear algebra, probability, basic quantum mechanics and Fock
space that is used without being defined on the spot (list them; an undefined one is a major issue).
From the Book: is this the natural statement, and is there a shorter proof? Say what you would change.
## Checked (what you verified and how, including numbers and commands)
```
At most three rounds. Round 1: ACCEPT if only minor issues or nits remain; FIX NEEDED if there
are major issues or blockers; REJECT only if the approach is unsound beyond repair. Round 2 is
final for an ordinary node: ACCEPT if only minor issues remain, otherwise REJECT. A node whose
brief says it is vital gets a round 3 if round 2 still finds a blocker, and round 3 is final. For
a later round, append a new section to the existing file; do not delete earlier rounds. Reply
with the verdict line and the titles of the blockers and major issues.
