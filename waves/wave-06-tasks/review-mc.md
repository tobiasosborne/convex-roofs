# Task: review a node of wave 6 (round 1 unless your message says otherwise)

Read `waves/wave-06-tasks/_common.md` and follow its rules for delegates (no commits, no
subagents, plain language, nothing from memory). Then `reviews/REVIEWER.md`: it binds you. Then
`waves/wave-06.md` (the advisor's brief: its notation and its leads; the leads are expectations
and some are false) and the author's task text `waves/wave-06-tasks/<id>.md` (what was asked).
Your message names the node `<id>`.

The node is `nodes/<id>.md` with code in `src/<id>/`, tests in `test/<id>/`, data in `runs/<id>/`.
You are of the other provider than the author. The family `mc-*` makes a new claim about a much
studied subject (additivity of the entanglement of formation, entanglement cost): a plausible
wrong statement here would be embarrassing in a way a wrong constant is not.

For each numbered statement: is it true as stated; is the proof complete, each step justified by
what it names; are the hypotheses the ones used; is each cited result quoted correctly from the
local copy in `refs/` (open the file, find the theorem or equation by number; for a source the
author fetched this wave, check also that the file is the paper it is said to be and that the
result is used within its hypotheses); is each statement marked at its true strength (proved
here, cited, numerical, lead). Check the claim of novelty against the sources: what is old must
be called old.

Attack before you accept. Try the smallest cases (the house family on span{00, 11}; two qubits;
a qutrit pair). Write your own independent check for at least two statements, sharing no code
with the author (`scratch/review-<id>/`), and say in the review what it computes and what it
found. Run the author's tests. Spot-check at least five numbers of the node against `runs/`.

Then the two standards of `CLAUDE.md`: is this the natural statement and the short proof; can a
reader with linear algebra, probability, basic quantum mechanics and the idea of Fock space
follow it without other sources; is each notion beyond that defined on the spot. And one more
question for this family: **where the node disagrees with the brief's leads, who is right?**

Verdict per `reviews/REVIEWER.md`: ACCEPT (only minors and nits remain; list them), FIX NEEDED
(blockers and majors, each with its place and the repair you propose), or REJECT. If you find a
statement false, write that finding first, at the top of the review file, as soon as you have it.

Write only `reviews/<id>.md` and `scratch/review-<id>/`. Do not edit the node.
Closing reply, 5–15 lines: verdict, blockers, majors, what you checked yourself, what you did not.
