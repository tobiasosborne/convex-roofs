# Task: review round 1 of `bo-limits` (Astra) — wave 5, vital

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (format,
verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards" and rule 9,
`dictionary.tex`, the `dag.md` rows `bo-limits`, `in-ecost`, `in-mh`, `bo-formation`, and the node
`nodes/bo-limits.tex` (author: Opus, another provider). History: drafted in wave 3, attacked
(`reviews/bo-limits-attack.md`, 14 findings), revised in wave 5 (`reviews/bo-limits-response.md`:
13 applied, one declined). An earlier round-1 review by you was stopped with no verdict
(`reviews/bo-limits.md`, "Unfinished": overwrite it). Check: `test/bo-limits/`, `runs/bo-limits/`.

**Your job.** Decide whether every numbered statement is true and proved on the page: Statement 1
(`E_C = lim_n (1/n) lim_N L_N^S(ρ^{⊗n})`, the interchange of limits), the fixed-`N` bound
`log₂(N!)/(2Nn)`, the pure crossover and its finite bounds, the sufficient threshold now with
`min(r_A, r_B)` (it rests on a paragraph of the accepted `bo-formation`: check that paragraph
really gives it), the necessary bound involving `2E_C`, and the **new Statement 5 on the circle**
(about `4^n` bosons suffice for real states on span{00, 11}; window [2F(|x|), 2] bits per use), which
has never been attacked: attack it. Check the declined finding and whether its reason holds.
Check Hayden–Horodecki–Terhal (`refs/hayden-2000-entanglement-cost-quant-ph-0008134`), Vidal–Dür–Cirac
and Mkrtchyan in `refs/` by number, and the citations of `rb-formation` by statement number. Rerun
both checks under `bin/light`; break things with your own small scripts under
`scratch/review-bo-limits/` (import nothing from `src/` or `test/`).

**Write** `reviews/bo-limits.md` in the format of `reviews/REVIEWER.md` (round 1). Round 1 rule:
ACCEPT if only minor issues and nits remain. The node is vital (a third round is possible).

**You may write only:** `reviews/bo-limits.md`, `scratch/review-bo-limits/`. Do not edit the node.
Reply with the verdict line and the titles of the blockers and major issues.
