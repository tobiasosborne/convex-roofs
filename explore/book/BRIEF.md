# Brief: proofs from the Book

22 December 2026. The user: "find the most elegant definitions, theorem formulations, proof ideas.
Emphasis on results and math that would take pride of place in Erdos' book."
Seven short jobs, one topic each. Your task message names your topic, your file and a seed.

## What is wanted

One or two theorems that a mathematician would want to tell a colleague at lunch, each with
- a statement of at most three lines, no hypotheses that are only there for the proof;
- a complete proof of at most about ten lines that explains why it is true;
- the picture or the one idea, in one sentence;
- what it gives on the circle (rebit: `psi = (cos t/2, sin t/2)`, states in the unit disc);
- what is sharp in it, with the smallest example.
Look for the right definition first. A definition that makes three proofs trivial is worth more
than a new bound. Try at least three formulations and keep the best; say in two lines what the
rejected ones were and why. Surprise counts. Length counts against you.

The seed in your task is a guess by the orchestrator. **It may be wrong.** Check it first, and
drop or repair it freely. A clean counterexample to it is a good result.

## The common definition to try

For a cost `f` on pure states put `F(psi) = |psi|^2 f(psi/|psi|)`, so `F(z psi) = |z|^2 F(psi)`.
Then `R_f(rho) = min { E F(Psi) : Psi a random vector with E |Psi><Psi| = rho }`: the least
expected cost of a random vector with given covariance. No normalisation, no projective space.

## Rules

- A confident, plausible, wrong claim is the only real failure. Mark every claim: `proved here`,
  `numerical`, `guess`, `false (counterexample)`. Nothing here is "accepted"; these are notes.
- Test each statement by a small random experiment before you trust it (Python, `.venv/bin/python`,
  under `bin/light --`, seconds not minutes, scripts in `scratch/book-<topic>/`).
- Prior work: say what you know is classical. Cite by number only what you opened in `refs/`;
  anything recalled from memory is written "recalled, not checked". No web searches.
- Reader: linear algebra, probability, basic quantum mechanics. Plain flat style. No em dashes.
- Read only what your task names, plus what you must. Do not read the whole repo. The machine and
  the quota are shared and nearly used up: be economical, no subagents.
- Write only your own file `explore/book/<topic>.md` and your scratch directory. No commits.
- **Write the file early** (statement and proof sketch within your first ten minutes) and improve
  it in place. **Be finished by 16:42 local time** (`date`); at that time stop, whatever the state,
  and make the file say truthfully what is done. Your reply: at most ten lines.

## File format

`# title`, then for each result: **Statement**, **Proof**, **The idea in a sentence**, **On the
circle**, **Sharp**, **Known before**, **Checked how**. Then **Rejected formulations** and
**Loose ends**.
