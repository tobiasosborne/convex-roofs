# Task: finish round 1 of the review of `bo-lastparticle-sharp` (Opus) — wave 5

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md`.

The fragment `nodes/bo-lastparticle-sharp.tex` (author: Astra) sharpens the accepted node
`nodes/bo-lastparticle.tex`: `e_k ≤ min{2, (2+√2)(r−1)k/N}` for all `k ≤ N`, with no `λ_min`; it says
the optimal coefficient lies between 2 and 2+√2. A round-1 review by an Opus was stopped in wave 3
with a provisional ACCEPT: `reviews/bo-lastparticle-sharp.md`, section "Unfinished" (two checks were
killed before output: `scratch/review-bo-lastparticle-sharp/exact_dicke.py`, `labelled_steps.py`).

**Your job.** Finish that review: read the fragment and the earlier reviewer's notes yourself (do not
take them on trust), run the two checks (fix and finish the scripts if needed, under `bin/light`),
check every step of the proof, and settle the verdict. Add a paragraph to the review saying what the
sharpening becomes on the circle (`nodes/rb-bosons.md`, last-particle rounding) if the fragment does
not say it; that is a finding for the author, not something you write into the node.

**Write** `reviews/bo-lastparticle-sharp.md`: replace the "Unfinished" section by the finished round-1
review in the format of `reviews/REVIEWER.md` (keep the earlier reviewer's notes you confirm, mark
which you checked). Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/bo-lastparticle-sharp.md`, `scratch/review-bo-lastparticle-sharp/`.
Do not edit the node. Reply with the verdict line and the titles of the blockers and major issues.
