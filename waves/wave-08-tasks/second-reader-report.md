# Track `second-reader`: report

Orchestrator: Claude Opus 5.6. How it works: each reader follows `scratch/second-reader/BRIEF.md` (untracked), writes `scratch/second-reader/<id>/review.md` without
seeing the earlier reviews; the orchestrator reads it, appends it to `reviews/<id>.md` as the next round, repairs, sets the row in `dag.md`.

## State (2026-12-22, evening)

| Item | Reader | State |
|---|---|---|
| `fd-field` ★ | Sol xhigh | running |
| `qb-hull` (vital, †) | Sol xhigh | running |
| `qb-cooling` | Sol xhigh | r3 FIX NEEDED: all statements stand; three faults in the solver code, one wrong sentence on Weed; repair running (Opus 5.6) |
| `an-ldp`, `an-smoothed-ef`, `bo-locc` †, `al-noise` †, `al-race` ‡, `bo-sectors`, `qb-bosons`, `mc-free`, `bo-twoqubit`, `bo-omega`, `bo-holevo`, `bo-dictionary` ★ | – | waiting, in this order |

Next step: file the finished reviews, repair, start the next in the list; never more than three delegates.

## Proposals left in the wave 7 reviews (point 3 of the task): first sorting

| Proposal | Where | Worth it? |
|---|---|---|
| Cut entropy series as an average over orderings; spread `1 + O(1/L)` for two qubits | `reviews/sh-series.md`, "Proposed addition" | **yes, first choice**: makes Statement 3 of `sh-series` explicit for two qubits; read twice by Opus 5.6, exact checks exist |
| Statement 7: local operations can raise the bosonic level for every `N ≥ 3` | `reviews/bo-locc.md`, shorter step in `bo-locc-response.md` | **yes**: `bo-locc` proves only `N = 3` |
| Grid: threshold `h²` is the best constant (A), a feasible programme can miss by the whole range for `r ≥ 3` (B), the cube-root bound for a qubit (C), the steepness (D) | `reviews/al-grid.md` | **yes**: settles the three open items of the node |
| `(1 − 1/N) F_Q/4` | `reviews/rf-fisher.md` | small; to be looked at |
| M5: only `I/r` matters | `reviews/an-curvature.md` | small; a short paragraph |
| M6: wide directions become flat ones; M4: half the constant in the field bound; 6(c) for one product point; the extension of `bo-rate` | `an-curvature`, `al-flow`, `qb-symmetry`, `bo-rate` | to be decided |

None of these is in a node yet.
