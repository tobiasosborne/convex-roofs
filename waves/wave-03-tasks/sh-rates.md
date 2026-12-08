# Task: write node `sh-rates` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan items C5 and C9 (`plan/plan.tex`, Line C; dag row `sh-rates`).**
C5: three operational rates for a source that emits independent copies of the `N`-boson block
`\Gamma_N[\mu]` (name the source precisely: council `council/plan/LEDGER.md` A8, M8, A8 (r2): the
order of limits is repetition limit, then minimum, then `N`), with `s(P)=S(\Tr_BP)`: per-particle rate
between `\int s\,d\mu-\log_2D_N/N` and `\int s\,d\mu` for one-way distillation, `E_D`, `\EC`, `\EF`;
one growing block gives `\operatorname{ess\,inf}s` for distillation and `\operatorname{ess\,sup}s` for
preparation (define the essential infimum on the spot). Hence `\EF(\rho)=\lim_N\frac1N\inf\{Q(\Gamma):\Gamma^{(1)}=\rho\}`
for each of these `Q`, with both limits named. Cite only what you read locally: Matsumoto 2007
Thms. 5, 9 (dag `in-matsumoto07`), Devetak–Winter Thm. 10 (`in-devetakwinter`); fetch them if missing.
Positive-cost hypotheses where needed (A8 r2).
C9: distillation from copies of `\rho` is not a roof: on `\rho_s` (the dictionary's two-qubit family;
check), `E_D<\EF=\EC`; a roof equals its cost on pure states; `E_D` is a different functional.
Cite Vidal–Dür–Cirac (dag `in-ecost`) by equation number, read locally.
If C5 as stated is false or the two-limit form needs a different order, say so with the reason.
**Drafted proofs (unreviewed):** `plan/drafts/astra-formation.md` statements 9, 13, 16.
**Accepted nodes you use:** `bo-formation`, `bo-schur`, `sh-reference`.
**Smallest-case check:** two qubits: the bounds of C5 for small `N` on an explicit `\mu` (two
condensates), and the C9 numbers at `s=1/2`. Script `test/sh-rates/`, numbers in `runs/sh-rates/`.

**Paths you may write (nothing else):** `nodes/sh-rates.tex`, `test/sh-rates/`, `runs/sh-rates/`, `scratch/sh-rates/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
