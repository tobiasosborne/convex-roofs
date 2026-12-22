# Wave 7 — clear the review queue (2026-12-22)

Run by the orchestrator (Claude Opus 5.6). There is no advisor's brief for this wave; this file records the
user's order and how it is carried out.

**The user, 2026-12-22, 09:25 local:** "please orchestrate work. use only opus 5.6 workers. We have loads of
claude quota to use up before 17:00 local time. Please land work, be aware of merge queue issues and
bottlenecks, get the landing queue humming along. Please also carefully watch resources on this machine (you
are sharing with a lean proof thread)."

## Scope

In: drafts of the general case that wait for a review (`rf-fisher` r2, `al-grid`, `bo-toeplitz`,
`al-entropic`, `al-flow`, `bo-rate`, `sh-series`, `bo-locc`, `an-fieldfit`), the unfinished wave-3 drafts
(`an-curvature`, `an-ldp`, `co-level`, `co-grid`, `co-interval`), and `mc-free` (Part 1 wording, Part 2 review).

Also in, from 09:36 (the user, asked whether to restart the qubit and the algorithm strands: "yes"): the qubit
(`qb-setup` and `qb-symmetry` r2, `qb-bosons`, then the nodes not started, `waves/wave-05-report.md`) and the
algorithm strand (`al-copies`, `al-noise`, `al-race`, in the order of `waves/algorithm-01-report.md`).

Nothing is published; no artifact is republished.

## Who may accept what

Every worker is Claude Opus 5.6, by the user's order, which for this wave sets aside "reviews are by a
different provider". Rule 9's other half stands: the reviewer is a different *model* from the author.

- A node written by Opus 5.5 or by a GPT model, reviewed by a fresh Opus 5.6: may be `accepted`. Its row says
  that the reviewer is of the author's provider where that is so.
- Repairs a reviewer lists word for word may be applied after an ACCEPT, as before.
- New mathematics written today by Opus 5.6 is not accepted on an Opus 5.6 review. It stays `draft`, and the
  row says "reviewed by the same model; needs a review by another model".
- A REJECT waits for the advisor. The orchestrator does not restate nodes.

## Landing

- One shared checkout, disjoint paths, no worktrees (`.venv/` and `refs/` are untracked and exist once).
- Delegates write only their own paths and run no git command that writes. The orchestrator alone writes
  `dag.md`, `dictionary.tex`, `nodes/main.tex`, `README.md`, `summary/`.
- Each delivery is landed when it arrives: paths checked, the node's check rerun, the `dag.md` row updated,
  one commit by path, pushed. PDFs are rebuilt in batches, not per node.
- Last dispatch about 15:45 local, last landing about 16:45.

Tasks and dispatch log: `waves/wave-07-tasks/`.
