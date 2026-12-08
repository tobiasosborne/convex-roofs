# Task: write node `bo-lastparticle-sharpen` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Author: you (GPT-6.2 Astra), the hardest step. Node `bo-lastparticle` (accepted, vital).**
The accepted bounds of last-particle rounding have the wrong shape in `k`: for fixed `k`,
`\|\Gamma^{(k)}-\Gamma_k[\mu]\|_1\le\min\{2,2k(k-1)\theta_N+4rk(k-1)/(N-1)\}`, and for growing `k`
`\le2rk/(N-1)+2\sqrt{k\theta_N}`. Numerics say `k/N`. Target: `e_k:=\|\Gamma^{(k)}-\Gamma_k[\mu]\|_1\le C\,r\,k/N`
(or `C r k/(N-k+1)`, whatever is true) for the same rounding, with explicit `C` and no `\lambda_{\min}`;
or the strongest true statement with a counterexample to the conjecture if it fails (state the
worst case you find numerically).
**Add it as a new statement in `nodes/bo-lastparticle.tex`** (a new numbered statement with its own
structured proof, clearly marked as new in wave 3, status of that statement: draft), leaving every
accepted statement and its proof untouched (do not edit them; you may add a remark that the new
statement supersedes a bound, if it does). Also move the numbers of the node's existing "Check"
paragraph into `runs/bo-lastparticle/` (rule 6: the check script writes a data file; the paragraph
cites it), without changing any accepted statement. Do not edit any other node.
**Read:** `nodes/bo-lastparticle.tex`, `reviews/bo-lastparticle.md`, and
`reviews/bo-lastparticle-standards.md` if it exists; Chiribella 2010 Thm. 3 (dag `in-chiribella`,
local in `refs/`); `nodes/bo-twobody.tex` (the `k=2` sharp form `\sqrt{r-1}/(N-1)`).
**Smallest-case check:** qubit and qutrit, random symmetric `N`-boson states and Dicke states,
`N\le 30`, `k\le N`: compute `e_k` exactly against the bound. Script in `test/bo-lastparticle/`
(add a new file, keep the existing ones), numbers in `runs/bo-lastparticle/`.

**Paths you may write (nothing else):** `nodes/bo-lastparticle.tex` (adding only, as said above), `test/bo-lastparticle/` (new files), `runs/bo-lastparticle/`, `scratch/bo-lastparticle/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
