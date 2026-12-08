# Task: write node `an-equation` — wave 3, batch 1, **vital**

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item E1 (`plan/plan.tex`, Line E).** The equation the roof solves, face by face.
Target: `\roof_f` is the unique continuous function on states that equals `f` on pure states and
satisfies `\lambda_{\rm low}(D^2u)=0` in the touching-test sense (define it on the spot: `u` is
touched from below at `\rho` by a smooth `\varphi` if `\varphi\le u` near `\rho` with equality at
`\rho`; and from above likewise) in the interior of every face of rank `\ge 2` (a face = the states
supported in a fixed subspace; its interior = the full-rank states there); lower tests have `r-1`
nonpositive eigenvalues. Imposing the equation on full-rank states only loses uniqueness: give the
qutrit example explicitly, with the second solution, and check it. Explain in elementary terms why
the equation must be imposed on every face (the roof of a face is the roof of the restricted problem).
Say exactly which hypotheses on `f` you need (continuous? `C^2`?), and the precise sense of
"solves" (both inequalities in the touching sense); prove existence (the roof is a solution, by
`rf-duality` and `rf-continuity`) and uniqueness (a comparison principle, proved here, elementary).
If a part is false as stated, give the strongest true statement and the counterexample.
**Drafted proofs (unreviewed):** `plan/drafts/astra-analysis.md` statements 3–4 (and 1–2 for
context). Prior work: Oberman–Silvestre 2011 (the convex envelope as a viscosity solution of
`\lambda_{\min}(D^2u)=0` with boundary data); fetch and read it locally if not in `refs/`
(check `refs/README.md`), and state precisely what is theirs and what is new here (the face-by-face
structure, the boundary being the pure states of every face).
**Accepted nodes you use:** `rf-duality`, `rf-continuity` (and `fd-ensembles` if helpful).
**Smallest-case check:** one qubit (the roof of a cost on the Bloch sphere is the convex envelope on
the ball; check the equation numerically at interior points for two costs, one with a flat piece)
and the qutrit example (exhibit the two different solutions that agree on full-rank states'
equation and differ on a face). Script `test/an-equation/`, numbers to `runs/an-equation/`.

**Paths you may write (nothing else):** `nodes/an-equation.tex`, `test/an-equation/`, `runs/an-equation/`, `scratch/an-equation/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
