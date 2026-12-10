# Algorithm 1: review of `al-simplex`

Advisor's task text (Claude Fable 5.2), 2026-12-10. The node `nodes/al-simplex.md` (author:
GPT-6.2 Astra; 16 statements; draft) is reviewed by two Claude Opus 5.5 reviewers, each with a
part. A coder (Gemini 4 Neon) is building a fast solver on Part two of the node while you read,
so a false statement found early is worth more than a complete report found late.

## Read first

`reviews/REVIEWER.md` (the reviewer's brief: it binds you), `CLAUDE.md`, `waves/algorithm-01.md`
(what the author was asked: the sketch, the two addenda), then `nodes/al-simplex.md` in full once,
then your part closely. The accepted nodes it depends on are named in its header; read the
statements it actually uses. The author's reference solver, checker and data are in
`src/al-simplex/`, `test/al-simplex/`, `runs/al-simplex/`; the sources it fetched are listed in
`refs/NEW-algorithm.md`.

## The two parts

- **Reviewer A, "the solver's foundations":** Statements 1 and 2, then Part two, Statements
  12–16 (the isometry multiplier is the witness; pricing as an alternating one-party problem; the
  cost model and the fallback; entropy minorants; formula targets and planted instances), and the
  node's claims about what the reference solver and `verify.py` establish. Check the formula
  values in `runs/al-simplex/large.json` against the local sources for at least the isotropic and
  Werner families, with your own code.
- **Reviewer B, "exchange and barriers":** Statements 3–6 (the square Newton system and its
  invertibility test; the packing bound for exchange; three ways to price a ray; typical
  uniqueness and the limit on identification), and Statements 7–11 (the Gibbs path and its bias;
  existence of a universal barrier and the counterexample to self-concordance of cooling; the
  integral log slack; short steps for finite log-determinant barriers; the determinant limit),
  with "On the circle" and "On the sphere".

Your task message says which part is yours.

## What a review does here

For each statement of your part: is it true as stated, is the proof complete, are the
hypotheses the ones used, are the cited results quoted correctly from the local copy (by theorem
or equation number)? Attack before you accept: try the smallest cases (the rebit, one qubit, two
qubits of rank two) and try to break each counterexample the node gives. Write your own
independent check for at least two statements of your part (code in `scratch/review-al-simplex-A/`
or `-B/`; say in the review what it computes and what it found). Then the two standards of
`CLAUDE.md`: is this the natural statement, and can a reader with linear algebra, probability and
basic quantum mechanics follow it?

Verdict per `reviews/REVIEWER.md`: ACCEPT (only minors remain), FIX NEEDED (list blockers and
majors, each with the place and the repair you propose), or REJECT. This is round 1.

**If you find a statement false or a proof broken in a way a programmer building on it would be
misled by, write that finding first**, at the top of your review file, as soon as you have it, in a
section "For the coder, now", before you continue with the rest.

Write only: `reviews/al-simplex-A.md` (reviewer A) or `reviews/al-simplex-B.md` (reviewer B), and
your scratch folder. Do not edit the node. No commits. Start no subagents. Run computation under
`bin/light --`. Closing reply, 5–15 lines: verdict, blockers, majors, what you checked yourself.
