# Task: referee the two preprints behind "mean field is exact on two qubits" (wave 6)

Read `waves/wave-06-tasks/_common.md` and follow its rules for delegates. Then `waves/wave-06.md`
for context and `reviews/mc-ladder.md` (major issue M1).

You are a referee (Claude Opus 5.5). Two nodes of this wave (`nodes/mc-ladder.md` Statement 6,
`nodes/mc-meanfield.md`, the closing paragraph of its section "When there is no binding") rest the
claim "the entanglement cost of every two-qubit state equals its entanglement of formation" on
unrefereed preprints of 2026:

- `refs/dong-2026-two-qubit-cost-2611.40180` (Dong, Song, Ye, Adesso, Wang): Theorem 1, Eq. (3),
  strong superadditivity of the entanglement of formation for a qubit pair against any
  finite-dimensional partner; supplementary Lemma 2, Eqs. (S23)–(S24). Its acknowledgements say
  the proof of Theorem 1 was developed with GPT-6 Astra. Our node's author is of the same model
  family, which is why you, of another provider, are asked.
- `refs/fang-2026-depolarization-2610.00187` (Fang): Theorem 7, Eq. (40), Bell-diagonal states;
  it depends on arXiv:2606.17729, Theorem 3.14, which is not local: fetch it (generic client
  name) into `refs/` and read that theorem and its proof.

The user asked today what the status of additivity of the entanglement of formation is. The
answer for two qubits depends on whether these proofs are right. Your job is to say, as a careful
referee would, **how far each proof can be trusted**:

1. Read the proof of Dong et al. Theorem 1 line by line, main text and supplement. Reconstruct the
   chain of lemmas. For each step say: verified by you (how), plausible but not verified, or a
   gap (what is missing). Pay most attention to the step the `mc-meanfield` author flagged as not
   independently verified (a matrix norm estimate) and to supplementary Lemma 2.
2. Attack numerically, with your own code (`scratch/referee-dong/`): the theorem's inequality
   `E_F(A_1A' : B_1B') ≥ E_F(A_1 : B_1) + E_F(A' : B')` on pure states of two qubits with partners
   of dimension 2×2, 2×3, 3×3 and what fits (the left side is then an entropy; the right side needs
   two-qubit formation by Wootters' formula and a formation of the partner marginal: use rank-two
   or otherwise computable partners, or upper-bound the right side from below soundly: say exactly
   which side each numerical bound is on, so that a reported "no violation" means something); and
   each intermediate lemma that is a checkable inequality, on random and on adversarial inputs
   (optimise for a violation, do not only sample). The reviewer of `mc-ladder` already attacked the
   all-qubit case (minimum gap 4·10⁻¹¹): go beyond it.
3. The same for Fang's Theorem 7 and the theorem it imports, more briefly.
4. Is either result contradicted or anticipated by anything else local (`refs/`, e.g.
   `refs/audenaert-2003-strong-superadditivity-quant-ph-0303045`, the Holevo and Shirokov 2026
   preprints on the entanglement of formation in `refs/`)? Has either preprint a later version,
   a comment or a published version you can find (search by title; say what you searched)?
5. A verdict for each of the two results, in one of these words, with reasons: **checked in full
   by you**; **checked except for named steps**; **not checkable in the time**; **a gap found**;
   **an error found**. And the sentence our documents may use about two qubits, exactly as strong
   as your verdict allows.

Write `explore/two-qubit-cost/referee.md` (house Markdown; plain language; every claim marked
verified / cited / numerical) and code in `scratch/referee-dong/`. Nothing else. No commits, no
subagents. Closing reply, 5–15 lines: the two verdicts, what you verified yourself, what you did
not.
