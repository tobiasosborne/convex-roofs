# Task: check the standards revision of the accepted node(s) `bo-lastparticle` and `bo-formation` — wave 2

Read `waves/wave-02-tasks/_reviewer-common.md` first and follow it.

The node(s) `bo-lastparticle` and `bo-formation` (original author GPT-6.2 Astra) were accepted by Claude Opus 5.5 reviewers
(`reviews/{bo-lastparticle,bo-formation}.md`). A further reader then read each for the two standards only
(`reviews/{bo-lastparticle,bo-formation}-standards.md`, FIXES NEEDED), and a fresh Claude Opus 5.5 author has revised them
(task: `waves/wave-02-tasks/revise-bo-lastparticle-standards.md and revise-bo-formation-standards.md`). The accepted versions are in git: `git show HEAD:nodes/{bo-lastparticle,bo-formation}.tex`;
`git diff HEAD -- nodes/ test/` shows the revision.

These are vital nodes on the main line, so the revision must not have introduced a confident wrong
claim. **Your job:**
1. Check every new or changed step from scratch, including every new lemma, reorganised proof, new
   example and every number (recompute them; run the scripts in `test/{bo-lastparticle,bo-formation}/` under `bin/light`).
2. Check that each statement says no more and no less than the accepted version, with every hypothesis
   kept; list any change of content. Check that the labels and statement numbers cited by other nodes
   (`grep -n` the other files in `nodes/`) still point at what those nodes use.
3. Judge whether the standards reader's main items are now met, and whether the node has become
   bloated.

Verdict per node: **ACCEPT** (the node stays accepted; list minor fixes for the orchestrator) or
**FIX NEEDED** (name each wrong or unproved step; the orchestrator will then restore the accepted
version of the affected part). Append "# Check of the standards revision" to `reviews/{bo-lastparticle,bo-formation}.md` for each
node. Scratch: `scratch/review-{bo-lastparticle,bo-formation}-standards-check/`. Do not edit the nodes or anything else; do not
commit. Reply with the verdicts and the important items in 5–15 lines.

**Points to check in particular:** `bo-lastparticle` — the pure-input construction gives the same law
as the accepted version; the mixed case by mixing (the bounds do not depend on the input, so the
triangle inequality closes it) is complete; the one-parameter corollary and its constants
(θ_N ≤ r/(N−1)); the worked qubit example and the Chiribella Bell-pair case. `bo-formation` — the new
proof of the limit (fix k, N → ∞, then k → ∞) without Fekete or superadditivity; the d_A ≤ d_B
relabelling and its justification; that the rate corollary is unchanged; the Husimi route is labelled a
sketch, not proved; the Bell yields 0.501, 0.938, 0.994 at N = 8, 128, 2048 and 0.5203 vs 0.6217 at
N = 512. Note: `nodes/bo-lastparticle-sharp.tex` is wave 3's separate draft; it is not part of this check.
