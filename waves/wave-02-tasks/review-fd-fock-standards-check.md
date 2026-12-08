# Task: check the standards revision of the accepted node `fd-fock` — wave 2

Read `waves/wave-02-tasks/_reviewer-common.md` first and follow it.

`nodes/fd-fock.tex` (author GPT-6.2 Astra) was accepted in round 1 by Claude Opus 5.5
(`reviews/fd-fock.md`). A standards reader (Muse) then asked for an elementary rewrite and a new
organisation (`reviews/fd-fock-standards.md`). The author has rewritten the node around a finite
orthogonal decomposition `End(Sym^N V) = ⊕_ℓ Λ^{N−ℓ} A_ℓ`, with a new lemma
`Tr_1 Λ K = (r+2ℓ)K/(ℓ+1)²` for `K` with `Tr_1 K = 0` at level ℓ, and moved the all-charge sphere
statement to a cited input. The previous accepted version is in git: `git show HEAD:nodes/fd-fock.tex`.

This is a vital node on the main line, so the rewrite must not have introduced a confident wrong
claim. **Your job:**
1. Check every new or changed step from scratch: the lemma and its constant (prove it yourself, test
   it numerically at r = 2, 3, 4 and ℓ ≤ 3), the orthogonality of the decomposition at every N, the
   polarised identity, the roof isometry corollary, the order of the L² density and completion
   steps, and the citation of Aschieri–Ruba–Solovej (Prop. 4, Eqs. (2.12)–(2.13)) against the local
   copy in `refs/`. Run `test/fd-fock/check_fd_fock.py` and `test/fd-fock/test_fd_fock.py` under
   `bin/light`.
2. Check that each statement says no more and no less than the accepted version (nothing silently
   weakened or strengthened); list any change of content.
3. Judge whether the standards reader's main items are now met (elementary: `L²(ν)`, `V̄`, the ℓ = 1
   case worked; Book: one decomposition carrying both statements; an earned closing remark), and
   whether the node has become bloated.

Verdict: **ACCEPT** (the node stays accepted; list minor fixes for the orchestrator) or **FIX NEEDED**
(name each wrong or unproved step; the orchestrator will then restore the accepted version of the
affected part). Append "# Check of the standards revision" to `reviews/fd-fock.md`. Scratch:
`scratch/review-fd-fock-standards/`. Do not edit the node or anything else; do not commit.
