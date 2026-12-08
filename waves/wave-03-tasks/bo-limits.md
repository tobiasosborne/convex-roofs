# Task: write node `bo-limits` — wave 3, batch 1, **vital**

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item C6, cost and the order of limits (`plan/plan.tex`, Line C; dag row `bo-limits`).
Vital: last node of the main line.**
1. `\EC(\rho)=\lim_n\frac1n\lim_N L_N^S(\rho^{\otimes n})` (from `bo-formation`, accepted:
   `\EF=\lim_N L_N^S`, applied to `\rho^{\otimes n}`; and the input `in-ecost`, Hayden–Horodecki–Terhal
   Thm. 1, read locally in `refs/`).
2. The limits do not commute: at fixed `N`, `L_N^S(\rho^{\otimes n})/n\le\log_2(N!)/(2Nn)\to0` as
   `n\to\infty` (check the constant and the definition of `L_N^S` on `n` copies: Alice's system is
   `A^{\otimes n}`, the one-particle space `(A\otimes B)^{\otimes n}`).
3. Pure crossover: for a pure block of entropy `S` and `\log_2N/n\to a`,
   `L_N^S(P^{\otimes n})/n\to\min(S,a/2)`.
4. Sufficient diagonal, with no `\lambda_{\min}`: `\log_2N(n)/n\ge\log_2r+2\log_2d_A` (or the true
   threshold your proof gives) suffices for `L_{N(n)}^S(\rho^{\otimes n})/n\to\EC(\rho)`, via
   `bo-lastparticle`'s growing-`k` bound (accepted). Constants explicit. "How many bosons are needed":
   state the answer as a theorem (sufficient) and say what is known about necessity (item 3 gives a
   necessary exponential growth for pure states).
The advisor's question: is there an honest sentence about cost in the Bose picture? This node is
where the bosonic picture of `\EF` stops: say plainly what fails and why (exponentially many bosons).
**Drafted proofs (unreviewed):** `plan/drafts/astra-formation.md` statements 10, 12;
`plan/drafts/astra-bosons.md` statements 13–15; verification `plan/drafts/neon-verify-1.md` V4.
Council: `council/plan/LEDGER.md` M3, A4.
**Accepted nodes you use:** `bo-formation`, `bo-schur`, `bo-lastparticle`, `sh-reference`.
**Smallest-case check:** two qubits, the pure crossover at small `n`, `N` exactly (the Schur sector
weights for a pure product block), and the fixed-`N` bound. Script `test/bo-limits/`, numbers in
`runs/bo-limits/`.

**Paths you may write (nothing else):** `nodes/bo-limits.tex`, `test/bo-limits/`, `runs/bo-limits/`, `scratch/bo-limits/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
