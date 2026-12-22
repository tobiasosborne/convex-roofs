# Wave 8: report

22 December 2026, 17:34 to about 18:15 local, wound up on the user's order. Lead: Claude Opus 5.6. Brief: [`wave-08.md`](wave-08.md). Each track has its
own report in [`wave-08-tasks/`](wave-08-tasks/), written for a successor. Workers were Opus 5.6; reviewers GPT-6.2 Sol and fresh Opus 5.6.

## In one paragraph

One node was accepted (`bk-vertices`). Two of the statements we thought strongest are in print, one of them since a week. Most of the Book strand now has a Lean proof with standard axioms only, but only `ln-core` has had
a reader compare statement and text. Everything else is a draft: written, landed, and waiting for a first or second review.

## In print

- *The entanglement cost sees only the density*: corollary of five preprints of 15 to 17 December 2026 (Schmitt 2612.24962; Mazzola, Renner, Sutter 2612.25104; Wyderka et al. 2612.27106; Parentin, Ganardi 2612.27193; Lami et al. 2612.29274).
- *Two costs at once*, complex amplitudes: corollary of Kumar and Wolf, 2607.23066 (July 2026), Theorem 1.
- Evidence for all items: `explore/prior-art/wave-08.md`, checked by Sol.

## State of the nodes

| Node | State | What it needs |
|---|---|---|
| `bk-vertices` | **accepted** (Opus r1) | nothing |
| `ln-core` | proved in Lean; r1 (Sol) FIX NEEDED on the text only, repaired | round 2, with the new Statement 12 |
| `ln-urns` | proved in Lean | a first reader for the statements |
| `ln-density` | proved in Lean, but not `E_C ≤ E_*` | a first reader; then the plan in the track's report |
| `bk-twocosts` | r1 (Sol) FIX NEEDED, repaired | a short round 2 |
| `bk-density`, `bk-onepure` | r1 (Sol) FIX NEEDED, no blocker, repaired | round 2 |
| `bk-steep` | r1 (Sol) FIX NEEDED, partly repaired | the open points, then round 2 |
| `bk-rstates` | written: `r` states for two continuous costs when `r` is a prime power; open at `r = 6` | two readers, one not Opus |
| `bk-urns` (vital), `bk-chords` | written; the open question for three and more bosons is answered "no" | first reviews |
| `bk-pairing`, `bk-coins` | written | first reviews |
| `fd-field` ★ | r3 (Sol) ACCEPT | a fresh Opus review, since it is vital |
| `qb-hull` (vital) | r4 (Sol) REJECT: mathematics holds, four faults in `src/qubit/hull/hull.py`, now named in its header | repair the solver, or separate it from the theorem |
| `qb-cooling` | r4 (Sol) REJECT: statements hold, the four faults repaired since | a ruling, or one more reading |
| `an-ldp` | r3 (Sol) REJECT for one sentence on prior work, corrected since | a ruling, or one more reading |
| `an-smoothed-ef` | r2 (Sol) FIX NEEDED, nothing repaired | repair |

Not started: the other ten items of the `second-reader` track.

## For the user

1. Library copies: Crabb and Jaworowski, J. Fixed Point Theory Appl. 5 (2009) 227–236, first of all; the rest of the list is in `wave-08-tasks/prior-report.md`.
2. Rulings on `qb-hull`, `qb-cooling` and `an-ldp`, which have used up their rounds.

## Known defects

- `lean/ConvexRoofs/Urns/Symmetric.lean` and `lean/ConvexRoofs/Density/Sites.lean` define the same names, so no file can import both. The fix is in `wave-08-tasks/lean-urns-report.md`.
- Scripts and working copies named in some reports are in untracked `scratch/` folders on this machine only.
- `dictionary.tex`, `summary/` and the older PDFs do not contain this wave. The proposed entries are in the track reports.
