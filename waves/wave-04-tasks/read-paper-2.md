# Task: second reading of the rebit paper, v2 (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then your first reading `reviews/read-paper-1.md` (NOT
READY: three blockers, six majors, four minors) with your checker `scratch/read-paper-1/check.py`, the task the author
worked from `waves/wave-04-tasks/paper-2.md`, and the paper v2: source `rebit/paper.md`, `print/out/rebit-paper.pdf`
(35 pages), with its last section "Responses to the reading". The author's scripts: `scratch/rebit-paper/numbers.py`
and the new `scratch/rebit-paper/status.py` (status words generated from `dag.md`; every rebit node is now accepted).

**Decide**, finding by finding: is each of your round-1 findings resolved, partly, or not (the three blockers first:
§9 real density matrices, §10 quadratic contacts, §13 compactness and the convergence hypotheses); is each answer in
"Responses to the reading" acceptable; did the revision introduce anything false (above all in the eight proofs the
author shortened to fit 35 pages: Lemma 1, Theorems 2, 7, 14, 16, Propositions 8, 11, 12, 20; each must state exactly
what the cited node proves, with its hypotheses); is every status word true against `dag.md`. Rerun your checker (copy
it into `scratch/read-paper-2/`, adapt only paths) and `status.py --check`. Look at every page of the PDF.

**Write** `reviews/read-paper-2.md`: `READY` or `NOT READY` on the first line; each round-1 finding with its state; new
findings numbered and ranked (blocker: a false or unsupported statement; major: a missing hypothesis or a gap a reader
cannot fill from the cited node; minor). This is round 2 of at most 3: mark as blocking only what is false or
unsupported. Separately list layout faults for the pipeline (page holes, split formulas). Under 1200 words.

**You may write only:** `reviews/read-paper-2.md`, `scratch/read-paper-2/`. Do not edit the paper.
