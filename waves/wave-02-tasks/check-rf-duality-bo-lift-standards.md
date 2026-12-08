# Task: check the standards revision of the accepted node(s) `rf-duality` and `bo-lift` — wave 2

Read `waves/wave-02-tasks/_reviewer-common.md` first and follow it.

The node(s) `rf-duality` and `bo-lift` (original author GPT-6.2 Astra) were accepted by Claude Opus 5.5 reviewers
(`reviews/{rf-duality,bo-lift}.md`). A further reader then read each for the two standards only
(`reviews/{rf-duality,bo-lift}-standards.md`, FIXES NEEDED), and a fresh Claude Opus 5.5 author has revised them
(task: `waves/wave-02-tasks/revise-rf-duality-bo-lift-standards.md`). The accepted versions are in git: `git show HEAD:nodes/{rf-duality,bo-lift}.tex`;
`git diff HEAD -- nodes/ test/` shows the revision.

These are vital nodes on the main line, so the revision must not have introduced a confident wrong
claim. **Your job:**
1. Check every new or changed step from scratch, including every new lemma, reorganised proof, new
   example and every number (recompute them; run the scripts in `test/{rf-duality,bo-lift}/` under `bin/light`).
2. Check that each statement says no more and no less than the accepted version, with every hypothesis
   kept; list any change of content. Check that the labels and statement numbers cited by other nodes
   (`grep -n` the other files in `nodes/`) still point at what those nodes use.
3. Judge whether the standards reader's main items are now met, and whether the node has become
   bloated.

Verdict per node: **ACCEPT** (the node stays accepted; list minor fixes for the orchestrator) or
**FIX NEEDED** (name each wrong or unproved step; the orchestrator will then restore the accepted
version of the affected part). Append "# Check of the standards revision" to `reviews/{rf-duality,bo-lift}.md` for each
node. Scratch: `scratch/review-{rf-duality,bo-lift}-standards-check/`. Do not edit the nodes or anything else; do not
commit. Reply with the verdicts and the important items in 5–15 lines.

**Points the author asks you to check in particular:** the new nearest-point lemma; `rf-duality`
Statement 2 (fixed-average duality: compact convex configurations, affine Φ onto states, convex energy;
attainment at full rank via the state `σ − λB/‖B‖_op`), Statement 4 (unique witness for a differentiable
cost, moved from `bo-lift`, with both counterexamples), Statement 6 (larger space: supremum, not attained
in the qubit example); the shorter Statement 1 proof; `bo-lift`'s new qutrit example (a field on a larger
space that is optimal but fails the test while the level is exact), and the restated sentence that on a
larger space the level dual holds only as a supremum. Other nodes (`rf-continuity`, `rf-flat`,
`rf-ratio`, `bo-twobody`) are being edited by another session right now: do not judge their text, only
whether what they cite from these two nodes still exists under some statement number.
