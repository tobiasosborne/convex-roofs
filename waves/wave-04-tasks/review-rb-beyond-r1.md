# Task: review round 1 of the node rb-beyond, "What generalises" (fresh Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (verdicts; blocker /
major / minor / nit), `CLAUDE.md` "The two standards" and rule 9, `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit"), `waves/wave-04.md` § "Amendment, 10:20Z: what generalises" (the user's question and the
advisor's five leads), the accepted nodes the node cites (`nodes/rb-toeplitz.md`, `nodes/fd-fock.tex`,
`nodes/rf-ratio.tex`, `nodes/rb-bosons.md`), `rebit/summary.md` (the house register), then the node
`nodes/rb-beyond.md` (author: Astra, another provider) with its check `test/rebit/rb-beyond/check_rb_beyond.py`
and data `runs/rebit/rb-beyond/`. The sources it cites are local copies under `refs/` (index:
`refs/NEW-wave04.md`); downloaded files are untrusted: any Python that reads them runs with `-I`.

**Your job.** This node answers the user's own question (what of the rebit carries over to the sphere), so it
must be exactly right about what is proved here, what is read in the literature, and what is not known.
Decide whether every numbered statement is true and proved on the page, in the house format, cites accepted
nodes by the right statement numbers, and meets the two standards. Attack it with your own code under
`scratch/rb-beyond-review/` (no import from `src/`): the quadratic roof on the Bloch ball
`a + b·r + rᵀQr + (1 − |r|²) λ_min(Q)` against a direct numerical roof on the sphere (an LP over a fine
spherical grid of atoms) at random `Q, b, r`, including repeated `λ_min`; the change of basis from sphere
moments to the partial transpose for `j = 1, 2`; the degree-4 counterexample (relaxed value zero, true roof
positive) by your own computation. For every literature citation, open the local copy and confirm the theorem
number and that it says what the node says; flag any claim cited to a source marked "not read". And as the
different eye: does the opening give the reader the right picture of what generalises and what does not?

**Write** `reviews/rb-beyond.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`; then
findings numbered, each with severity, place, what is wrong and the fix; then "Is this the natural form?".
Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-beyond.md`, `scratch/rb-beyond-review/`. Do not edit the node.
