# Task: write node `sh-series` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan items C3 and C4 (`plan/plan.tex`, Line C; dag row `sh-series`).**
C3: `s_L(\sigma)=\frac1{\ln2}\sum_{j=1}^L\Tr[\sigma(I-\sigma)^j]/j` satisfies
`0\le S(\sigma)-s_L(\sigma)\le d_A/((L+1)\ln2)` (check the constant; is `\min(d_A,\ldots)` or a rank
better?), and `P\mapsto s_L(\Tr_BP)` is the condensate symbol of an `(L+1)`-body operator (exhibit it);
hence `\EF` is within that error of the roof of a polynomial cost of degree `L+1`, so `bo-lift`'s
exact levels apply: state the resulting two-sided bound on `\EF` from the polynomial levels.
C4: no finite symbol is the entropy: on `\sqrt{1-t}|00\rangle+e^{i\phi}\sqrt t|11\rangle` a fixed-order
symbol averages over `\phi` to a polynomial in `t`, while `h_2` has infinite slope at `t=0`. Make it a
clean statement (no polynomial cost equals `S(\Tr_B P)` on pure states; and quantitatively, the
best uniform error at degree `L` is at least of order ... if you can prove a lower bound).
**Drafted proofs (unreviewed):** `plan/drafts/astra-measures.md` statement 12;
`plan/drafts/astra-analysis.md` statement 14.
**Accepted nodes you use:** `fd-fock`, `bo-lift`, `rf-continuity` (the uniform bound `|R_f-R_g|\le\|f-g\|_\infty`).
**Smallest-case check:** two qubits: the error bound on random states for `L\le 20`, and the operator
for `L=1,2` checked against the symbol on random rays. Script `test/sh-series/`, numbers in `runs/sh-series/`.

**Paths you may write (nothing else):** `nodes/sh-series.tex`, `test/sh-series/`, `runs/sh-series/`, `scratch/sh-series/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
