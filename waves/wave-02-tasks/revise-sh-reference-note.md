# Task: revise the research note `nodes/sh-reference.md` after review round 1 — wave 2

Read `waves/wave-02-tasks/_author-common.md` first and follow it.

You (GPT-6.2 Astra) wrote `nodes/sh-reference.tex` (theory) and `nodes/sh-reference.md` (research
note on question (j)). Claude Opus 5.5 reviewed both in round 1 (`reviews/sh-reference.md`). The
theory node is **accepted**; the orchestrator has already applied its minor fixes 1–3 and 9 — do
**not** edit `nodes/sh-reference.tex`. The note is **FIX NEEDED**; the next review of it is
round 2 and final (ACCEPT or REJECT).

Fix in `nodes/sh-reference.md`:
- **Major 1.** The "condensate of n bosons" reading is a relabelling. Check the reviewer's
  argument yourself: (a) ψ^{⊗n} lies in the symmetric subspace for any vector; (b) the Fock space
  over A⊗B⊗R has no separate "R modes" (that would need a direct sum of one-particle spaces);
  (c) permutation-invariant rank-one effects lie in the symmetric or antisymmetric subspace, so
  for n ≥ 3 they cannot form a complete measurement, and at n = 2 they amount to reading the swap
  sector first, which Statement 2 prices at ½ bit for the fair two-letter source. If you agree,
  change the answer to the advisor accordingly: the Koashi–Winter form
  `E_C = S(ρ_A) − C_cr^{R→A}` is the natural, non-exponential statement of cost, but read literally
  as a Bose system the answer is no. If you disagree, give a proof, not an assertion.
- **Major 2.** The paragraph on the content of `bo-formation` and `bo-limits` is tagged "Proved
  here" but rests on unreviewed drafts, which are themselves mis-tagged "Cited, read locally".
  Retag it as a sketch conditional on those drafts, name the drafts, and fix the mis-tags.
- **Minor 4–8** of the review: the Devetak–Winter role mapping (DW's sender = R here, receiver = A;
  `D(∞)` as a supremum over rates; the block limit after DW Eq. (24) is unnumbered text); rewrite or
  delete the three obscure sentences listed; one sentence fixing `n` (copies) versus `N` (auxiliary
  bosons); replace the Schur-orthogonality size bound by `Σ_λ (f^λ)^2 = N!` and mark it as a part of
  `bo-limits` (C6); frame the wave-3 proposal as the test of Major 1 (the reviewer's numerical upper
  bounds: 0.25 per copy at n = 2, at most ≈ 0.30 at n = 3 for the fair two-letter source with the
  global type read first).
- Add a short "Changes after review round 1" section at the end. Lead the note's answer with the
  finite-block identity `E_F(ρ^{⊗n}) + J(A^n|R^n) = n S(ρ_A)`.

Write only `nodes/sh-reference.md`, `test/sh-reference/`, `scratch/sh-reference/`. No commits.
Reply in 5–10 lines: what changed, your verdict for the advisor, anything you could not do.
