# Wave 8: the Book results, refereed, written out and checked in Lean

Started 2026-12-22, 17:30 local. Lead: Claude Opus 5.6 (the thread the user talks to). No advisor's brief; this file
records the user's order and how it is carried out.

**The user, 2026-12-22, 17:28:** "Let's GOOO! I have 2x claude usage, and a claude reset to use up before christmas! Use only
opus 5.6 high or xhigh subagents. Launch an opus orchestrator for each step that can be done in parallel. They may
generically call sol subagents for cross agent review; but ultimately opus is allowed to review opus, that is not too bad,
lean is the ultimate review"

## What this changes, until the user says otherwise

- **Workers and orchestrators:** Claude Opus 5.6 at effort `high` or `xhigh`, nothing else.
- **Reviewers:** GPT-6.2 Sol (`codex`, `gpt-6.2-sol`, effort `xhigh`) or a fresh Opus 5.6 (`xhigh`). An Opus review of an Opus
  node counts. This sets aside "a different provider than the author" in `CLAUDE.md`.
- **Lean is the ultimate review.** A statement proved in `lean/` without `sorry`, whose Lean statement a reviewer has compared with
  the node's, needs no other review of its proof.
- **Pace:** Claude is not held to the weekly pace; the week is meant to be used up before Christmas. Codex is.
  The banked reset is the user's to press.

## Acceptance in this wave

| Kind of node | Accepted when |
|---|---|
| ordinary | one fresh reviewer (Sol or Opus) says ACCEPT, by the rounds of rule 9 |
| vital (★ below) | one Sol review and one Opus review, independent of each other, both ACCEPT; at most three rounds |
| proved in Lean | `bin/roofs-lean gate` is clean, `audit` shows only `propext`, `Classical.choice`, `Quot.sound`, and a reviewer has read the Lean statement against the node |

The `dag.md` row names the reviewers and says "same model" where that is so.

## Tracks

Each has one orchestrator. Its task file is `waves/wave-08-tasks/<track>.md`; `_common.md` binds all.

| Track | Goal | Nodes |
|---|---|---|
| `density` | Does the entanglement cost see only the density? A full proof, or the place where it breaks | ★ `bk-density`, ★ `bk-onepure` |
| `costs` | Two costs at once; the pairing and the slope; inscribed discs | ★ `bk-twocosts`, `bk-pairing`, `bk-vertices` |
| `urns` | Two urns; chords; which costs work for `N ≥ 3` | ★ `bk-urns`, `bk-chords` |
| `formation` | No steep places; coins | `bk-steep`, `bk-coins` |
| `prior` | What of all this is in print | `nv-novelty`, `explore/prior-art/wave-08.md` |
| `lean-core` | The definition, equal means, duality, pairing in Lean | `ln-core` |
| `lean-urns` | Symmetric space, chords, two urns in Lean | `ln-urns` |
| `lean-density` | `E_F`, `E_*`, `E_C`, blocks, coins in Lean | `ln-density` |
| `second-reader` | A second provider's review of the wave 7 drafts and marked passages | the twelve drafts of `wave-07-report.md` |

The lead alone writes `dictionary.tex`, `CLAUDE.md`, `README.md`, `summary/`, `explore/book/BOOK.md`, `nodes/main.tex`. Nothing is published.
