# Task: write node `bo-rate` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Author: you (GPT-6.2 Astra), the hardest step. Dag row `bo-rate`.** The true order of
`\EF(\rho)-L_N^S(\rho)`. The accepted `bo-formation` proves `(\log N/N)^{1/3}` (an artefact of the
route); the numerics (session, and the wave-2 report) say `\log N/N`. Survey 2 §10 (unreviewed)
derives `\Theta_\rho(\log N/N)` for every fixed entangled state and `0` for separable states,
leading coefficient undetermined. Deliver one of: (a) the upper bound `\EF-L_N^S\le C\,\log N/N` with
an explicit constant `C` (dependence on `r`, `d_A`, and `\lambda_{\min}` if unavoidable: say so); or
(b) the matching lower bound `\EF-L_N^S\ge c\,\log N/N` for entangled `\rho`, with explicit `c`; or
both; or (c) a precise statement of what blocks each, with the strongest true bound you can prove
(e.g. `O(\sqrt{\log N/N})` through LNR Thm. 2.1, survey §5, if it is right). Two-qubit case first
if that is where a full proof exists (`bo-twoqubit` row: tridiagonal structure on span{00,11}).
**Read:** `explore/measures-on-cpn-2/report.pdf` §10 (unreviewed), `explore/measures-on-cpn/report.pdf`
§5; the accepted nodes `bo-formation`, `bo-schur`, `bo-lastparticle`, `bo-twobody`, `bo-lift`.
**Smallest-case check:** two qubits, `\rho` on span{00,11}, exact or certified values of `L_N^S` for
`N` up to what runs in two minutes (the sector structure of `bo-schur`), fitted against
`\log N/N`. Script `test/bo-rate/`, numbers in `runs/bo-rate/`.

**Paths you may write (nothing else):** `nodes/bo-rate.tex`, `test/bo-rate/`, `runs/bo-rate/`, `scratch/bo-rate/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
