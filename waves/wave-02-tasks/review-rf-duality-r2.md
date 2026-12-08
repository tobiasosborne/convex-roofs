# Task: review nodes `rf-duality` and `rf-continuity`, round 2 — wave 2

Read `waves/wave-02-tasks/_reviewer-common.md` first and follow it.

You review round 2 of two nodes by GPT-6.2 Astra. Round 1 (Claude Opus 5.5) found FIX NEEDED for
both: `reviews/rf-duality.md` and `reviews/rf-continuity.md`. The author revised both nodes
(`nodes/rf-duality.tex`, `nodes/rf-continuity.tex`; each ends with a remark "Changes after review
round 1") and their check scripts (`test/rf-duality/`, `test/rf-continuity/`). A new local
reference was added: `refs/shirokov-2010-state-space-0804.1515/` (read Corollary 2 yourself).

**Your job, for each node:**
1. Go through every round-1 blocker, major and minor issue one by one: fixed / not fixed / partly.
2. Review the revised node in full from scratch as in `reviews/REVIEWER.md`: every step, every
   constant, every citation checked against the local copy in `refs/` (Carrijo et al., Uhlmann,
   Bucicovschi–Lebl, Shirokov, and whatever else is cited). Try to break each statement on small
   cases with your own script under `bin/light`. Look especially at:
   - `rf-duality`: the compactness and finite-approximation steps; the claim that full rank rules
     out vertical supporting planes; the bound on every normalised optimal witness; the qubit
     example said to refute Uhlmann's Eq. (35) at rank-deficient states — is the refutation
     correct and fairly stated?
   - `rf-continuity`: the new quantitative bound
     `|R_f(σ) − R_f(ρ)| ≤ (osc f + Lip f)·‖σ − ρ‖_1^{1/2}` in every dimension — every constant,
     the meaning of `Lip f` (which metric on pure states? defined in `dictionary.tex`?), and the
     claim that the diagonal qubit family shows the exponent 1/2 cannot be improved; the claim
     that Bucicovschi–Lebl's entanglement argument is incomplete — check it against their paper.
3. The two standards, concretely.

**Verdicts.** `rf-duality` is **vital**: ACCEPT (only minor issues left), FIX NEEDED only if a
*blocker* remains (then a third and last round follows), or REJECT. `rf-continuity` is not vital,
so round 2 is final for it: ACCEPT or REJECT. Reaching the round limit is never a reason to accept.

Append a section "# Review of <id> — round 2" to `reviews/rf-duality.md` and to
`reviews/rf-continuity.md` (keep round 1), in the format of `reviews/REVIEWER.md`. Your scratch:
`scratch/review-rf-duality-r2/`. Do not edit nodes, dag.md or anything else; do not commit.
