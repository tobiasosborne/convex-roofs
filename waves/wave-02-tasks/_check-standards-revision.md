# Task: check the standards revision of the accepted node(s) `<IDS>` — wave 2

Read `waves/wave-02-tasks/_reviewer-common.md` first and follow it.

The node(s) `<IDS>` (original author GPT-6.2 Astra) were accepted by Claude Opus 5.5 reviewers
(`reviews/<ID>.md`). A further reader then read each for the two standards only
(`reviews/<ID>-standards.md`, FIXES NEEDED), and a fresh Claude Opus 5.5 author has revised them
(task: `waves/wave-02-tasks/<TASK>`). The accepted versions are in git: `git show HEAD:nodes/<ID>.tex`;
`git diff HEAD -- nodes/ test/` shows the revision.

These are vital nodes on the main line, so the revision must not have introduced a confident wrong
claim. **Your job:**
1. Check every new or changed step from scratch, including every new lemma, reorganised proof, new
   example and every number (recompute them; run the scripts in `test/<ID>/` under `bin/light`).
2. Check that each statement says no more and no less than the accepted version, with every hypothesis
   kept; list any change of content. Check that the labels and statement numbers cited by other nodes
   (`grep -n` the other files in `nodes/`) still point at what those nodes use.
3. Judge whether the standards reader's main items are now met, and whether the node has become
   bloated.

Verdict per node: **ACCEPT** (the node stays accepted; list minor fixes for the orchestrator) or
**FIX NEEDED** (name each wrong or unproved step; the orchestrator will then restore the accepted
version of the affected part). Append "# Check of the standards revision" to `reviews/<ID>.md` for each
node. Scratch: `scratch/review-<ID>-standards-check/`. Do not edit the nodes or anything else; do not
commit. Reply with the verdicts and the important items in 5–15 lines.
