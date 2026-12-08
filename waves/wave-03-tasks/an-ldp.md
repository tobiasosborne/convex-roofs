# Task: write node `an-ldp` — wave 3, batch 2

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item E5, large deviations (`plan/plan.tex`, Line E; dag row `an-ldp`).** For `m` independent
rays drawn from the normalised law `\propto e^{-f/\tau_m}\nu`, with `\tau_m\downarrow0`,
`\epsilon_m\downarrow0`, `m\epsilon_m^2\to\infty`:
`-\frac{\tau_m}m\ln\Pr\{\|\bar P-\rho\|_2<\epsilon_m\}\to\roof_f(\rho)-\min f`, `\bar P` the sample mean
of the `m` projectors. At fixed `\tau` it fails (`f=0`): give that counterexample. Council
`council/plan/LEDGER.md` A1, C1 (the schedule and shrinking target are essential). Say plainly that
`m` counts independent classical draws, not bosons and not copies of `\rho`, and that this is not
the entanglement cost (plan bridge Br6). State the hypotheses on the schedule exactly (is
`m\epsilon_m^2\to\infty` the right condition, or is a relation between `\tau_m`, `\epsilon_m` and `m`
needed? find what the proof needs and prove it), with explicit error terms where you can.
The cooling node `al-entropic` (draft, `nodes/al-entropic.tex`, written this wave) contains
estimates you may need; it is not accepted, so you may not cite it: prove what you need here (the
smoothed problem and a cap-smearing estimate are short), or state it as a named hypothesis and say so.
**Drafted proof (unreviewed):** `plan/drafts/astra-analysis.md` statement 9.
**Accepted nodes you use:** `rf-duality`, `rf-continuity`.
**Smallest-case check:** one qubit, one cost with known roof: estimate the probability by exact
or importance-sampled computation for a few `(m,\tau_m,\epsilon_m)` along a schedule and show the
trend toward `\roof_f(\rho)-\min f`; the fixed-`\tau` failure with `f=0`. Script `test/an-ldp/`,
numbers in `runs/an-ldp/`.

**Paths you may write (nothing else):** `nodes/an-ldp.tex`, `test/an-ldp/`, `runs/an-ldp/`, `scratch/an-ldp/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
Write your file by 15:30Z; if unfinished, save what you have with a first section "Unfinished" saying exactly what is missing.
