# Task: review a node (wave 7)

Follow `waves/wave-07-tasks/_common.md` and `reviews/REVIEWER.md`. Your message names the node and the round.

You are a different model from the author but of the same family, so agreement comes cheap: judge the node before
you read any earlier attack, response or review of it, and re-derive each step yourself. For every numbered statement: is it true as stated; is each
step justified by what it names; are the hypotheses the ones used; are the constants right, with their dependence
on `r`, `λ_min(ρ)` and `N`; is each citation right (open the file, find the number); is what is old called old.

Try to break it: smallest cases first, then the boundary (rank change, `N` small, ties, zero weights). Write your own
check for at least two statements, importing nothing from `src/` or `test/`, in `scratch/review-<id>/`. Rerun the
author's checks and spot-check five numbers against `runs/`. If you find a statement false, write that first, at the
top of the review file, as soon as you have it.

Give each repair as the exact replacement text, so that it can be applied without another round. Verdict per
`reviews/REVIEWER.md`; round 2 is final for a node that is not vital.

Write only `reviews/<id>.md` (a later round is a new section at its end) and `scratch/review-<id>/`.
