# Track `second-reader`: report

Orchestrator: Claude Opus 5.6. Wound up on 22 December 2026, on the user's order, before the list was done. Readers were GPT-6.2 Sol at `xhigh`, repairs by Opus 5.6.

## State

No node was accepted in this track. Five nodes were read; all five stay `draft`.

| Node | Verdicts of the second reader (GPT-6.2 Sol) | State and reason |
|---|---|---|
| `fd-field` ★ | r2 FIX NEEDED (six majors, no blocker; constants re-derived), repaired; **r3 ACCEPT**, minors applied after the verdict | draft: a vital node also needs a fresh Opus ACCEPT of the present text, not started |
| `qb-cooling` | r3 FIX NEEDED, repaired; **r4 REJECT** (final). No fault in the seven statements or their proofs in either round. The four majors of r4 (two silent solver errors, a row of the table for the circle, three transport credits) are repaired after the verdict | draft: the lead rules |
| `qb-hull` (vital, †) | r3 FIX NEEDED (passage marked † accepted), repaired; **r4 REJECT** (final): the repaired mathematics holds, four faults in `src/qubit/hull/hull.py` | draft: **the four solver faults are not repaired**, listed at the top of `reviews/qb-hull-response.md` |
| `an-ldp` | r2 FIX NEEDED (3(c) lacked `Pr(E) > 0`, two definitions, three credits), repaired; **r3 REJECT**: no blocker, one major, a sentence on Dupuis–Laschos–Ramanan, corrected after the verdict | draft: the lead rules |
| `an-smoothed-ef` | r2 (Sol's first) **FIX NEEDED**: no blocker, four majors | draft: **nothing repaired**, listed at the top of `reviews/an-smoothed-ef-response.md` |

No reader has seen the edits made after the last verdict on `fd-field`, `qb-cooling` and `an-ldp`.

A slip of mine: rounds 3 of `fd-field` and 4 of `qb-cooling` and `qb-hull` were first filed with the text of the round before. Corrected in commit 7504178; the verdicts in `dag.md` were right throughout.

**Not started** (rows in `dag.md` unchanged, all still drafts or passages marked † ‡): `bo-locc` †, `al-noise` †, `al-race` ‡, `bo-sectors`, `qb-bosons`, `mc-free`, `bo-twoqubit`, `bo-omega`, `bo-holevo`, `bo-dictionary` ★;
`bo-doublet`; a new review of `co-level`; writing the proposals below.

## Next step for a successor

1. `an-smoothed-ef`: make the four repairs (replacement texts are in the review), then a confirming round.
2. `qb-hull`: repair the solver, or separate it from the theorem node (the lead's choice), then decide on a further review.
3. `fd-field`: one fresh Opus review of the present text. If it accepts, the node is accepted.
4. The lead's ruling on `qb-cooling` and `an-ldp`: accept, or one more look at the passages changed after the last verdict.
5. The list "Not started", in its order. The brief below and `scratch/second-reader/file_review.py` can be used again; the script takes the name of the folder, so a later round needs `<id>-r3 3 <id>`.

## For other tracks

- `prior`: J. A. Zeiss, "No Particle Left Behind", hexagon:2612.03079v2, Theorem 4 (exact density, positive partial transpose across one balanced cut, all `k` at once, `1/N^4`), is in `refs/` and credited in `fd-field`. Only the theorem was read, not its proof.
- `prior`: Sedykh, Mosc. Math. J. 3 (2003) 1097. Sol says it read an author-posted full text and that Table 2, codimension three, gives `a₃ = a₁ + 2v₄` for generic families (`reviews/qb-hull.md`, round 3). Our own attempts to fetch it were refused (403, 402), so the node does not cite the table.
- `fd-field`: for a polynomial cost the spread of an optimal field grows at most like `λ_min^{-1/2}`, not `1/λ_min` (`reviews/fd-field.md`, round 2, major 5, with a proof in a few lines). Not in a node.

## The brief the readers got

>
> Repo `/home/tobiasosborne/Projects/convex-roofs`, a shared checkout. Do the work yourself, start no subagents. No commits, no git command that writes.
>
> 1. Read `CLAUDE.md`, `reviews/REVIEWER.md` (your instructions and the format of the verdict), then the node and the passages your task names, then what they cite: other nodes in `nodes/`, `dictionary.tex`, papers in `refs/`.
> 2. You are an independent reader. **Do not open** anything in `reviews/` except `REVIEWER.md`, nor `waves/wave-07*`. The node and its row in `dag.md` mention earlier verdicts and what an earlier reader confirmed: give that no weight, and do not repeat it as evidence. "Another reader re-derived it" is not a justification.
> 3. Try to refute. Re-derive each step yourself before you agree with it. Check that every cited statement exists, says what it is used for, and that its hypotheses hold where it is used; check whether the cited node is `accepted` in `dag.md`. Look at the edges (rank 1, small N, degenerate cases, equality cases, real versus complex, bits versus nats, ranges of parameters). Test the statements numerically with a script of your own that imports nothing from the node's code (`bin/light -- .venv/bin/python ...`, about a minute each, at most two at once).
> 4. Write **only** under `scratch/second-reader/<id>/`: your review is `scratch/second-reader/<id>/review.md` (not `reviews/<id>.md`; the orchestrator files it). Start the file early and extend it. Your scripts go next to it. Do not touch the node.
> 5. For every finding: where (label, step or line), what is wrong, a concrete counterexample or the missing argument, and the exact replacement text where you can give one. Keep blocker / major / minor honest: a false sentence in a statement is at least major; a wording nit is minor. If a passage is right, say so and say how you checked it, step by step in one line each.
> 6. The verdict is about the passages in scope. An error you see elsewhere in the node is also reported, under its own heading.
> 7. Stop when the review is complete. Reply with the verdict line, the titles of blockers and major issues, and the path.
> 8. Write files that contain LaTeX with a single-quoted heredoc or an editor tool, never through a Python or shell string that eats backslashes; reread the file once.
> 9. If your task says "round N, after a repair": the section "Where to look first" of the task names the changed passages; the rest of the node is still in scope.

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
