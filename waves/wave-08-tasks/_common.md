# Wave 8: rules for every track

Repo: `/home/tobiasosborne/Projects/convex-roofs`, one shared checkout on `main`, no worktrees (`.venv/`, `refs/`, `lean/.lake/` exist once).
Read `CLAUDE.md`, `NORTHSTAR.md`, `waves/wave-08.md`, then your track's file. `CLAUDE.md` binds, except where `wave-08.md` says the user changed it.

## You are the orchestrator of one track

- **You own the outcome**: plan, brief, judge, repair, land. Do the thinking on the hardest step yourself.
- **Delegates.** Start them with T3 Code's `delegate_task`, mode `async`, and end your turn while they run; their completion wakes you.
  Your task permits this. Workers: `target {providerInstanceId: "claudeAgent", model: "claude-opus-5-6", options: {effort: "high"}}`, or `"xhigh"` for hard proofs.
  Reviews by another provider: `target {providerInstanceId: "codex", model: "gpt-6.2-sol", options: {reasoningEffort: "xhigh"}}`; run
  `bin/quota-pace` first and send only when `codex` says `go` (at most one poll in ten minutes; if refused, use the last answer). No other models.
- **At most three delegates of yours at a time**, and none below you may delegate: say in each task "do the work yourself, start no subagents".
  Before starting one, `free -g`: under 12 GB available, wait.
- **A brief is short and complete**: goal, files to read, paths it may write, what is already ruled out, how it is checked, when to stop. Point to `nodes/WORKER.md` or
  `reviews/REVIEWER.md`. Give a reviewer the node, not your opinion of it. A reviewer never sees the author's thread and never edits the node.
- Prove hard things twice by different routes, or have one delegate look for a counterexample while another writes the proof.

## Writing

- Nodes: `nodes/<id>.md` in the house Markdown (`print/FORMAT.md`; model `nodes/qb-formation.md`), Lamport-style proof, named hypotheses, constants explicit, what it says on the circle,
  "Is this the natural form?", prior work, "Checked how". Reviews: `reviews/<id>.md`.
- `explore/book/` holds the notes you start from. They are unaccepted and may be wrong. Leave the topic notes as they are, except to correct a false sentence.
- Plain flat sentences. No em dashes, no flourishes, no praise of our own results. "We did not find it in print", never "new". A reader knows linear algebra, probability, basic
  quantum mechanics, Fock space. Everything else is defined on the spot.
- **A confident, plausible, wrong claim is the only real failure.** "It breaks at step 4, here is why" is a full success.

## Landing

- Land early and often: `bin/land -m "track: what" path ...`. It takes a lock, commits exactly those paths, pushes. No other git command that writes; no `git stash`, no `checkout`, no `add -A`.
- Only your own paths. In `dag.md` you may change your own rows, by one scripted replacement of whole rows, landed at once.
- For `dictionary.tex`, `BOOK.md`, `summary/`, `README.md`: put the exact proposed text in your report. The lead writes them.
- Keep `waves/wave-08-tasks/<track>-report.md` current from your first hour: what is accepted, what is draft, what failed, what is running, next step. It must let a
  fresh orchestrator take over at any moment.

## Machine (64 threads, 62 GB, shared with another project's Lean builds)

- Python under `bin/light --` (2 CPUs, 4 GB); scripts finish in about a minute; independent parts at the same time, at most four at once per track.
- Lean only through `bin/roofs-lean` (read its header). Four slots for the whole repo. Never `lake update`, `lake clean`, `lake exe cache`, never touch `~/.cache/aipm-lean`.
- Disk: nothing above 100 MB without asking the lead. Clean your own `scratch/<id>/`. Delete nothing you did not make.

## Outside world

Web and literature searches are fine, with general terms. Never put the user's name, address, the repo or unpublished text of ours in a query, header or form. No mail, no comments, no
publishing, no artifacts, no pull requests or issues. Downloads go to `refs/` as `nodes/WORKER.md` says, with a row in `refs/README.md` (append only, land at once).

## When to stop

When your goals are met or honestly shown out of reach, or when Claude's week reaches 97 % (`bin/quota-pace`, at most once an hour): then land everything, bring your report up to date and finish.
Your final reply to the lead: at most twenty lines, first the results with their status, then what failed, then proposed texts by path, then the next step.
