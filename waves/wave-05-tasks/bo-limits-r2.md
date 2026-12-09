# Task: revise `bo-limits` after review round 1 (Opus) — wave 5, vital

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. The node `nodes/bo-limits.tex` (revised earlier today by an Opus author:
`reviews/bo-limits-response.md`) was reviewed by Astra: `reviews/bo-limits.md`, round 1, **FIX
NEEDED**: all five numbered statements hold, no blockers, three major issues and some minors:
1. the window in "What is not established" (1) wrongly bounds successful sequences; state the two
   implications of Statement 4 separately; qualify the headline by `E_C > 0` (when `E_C = 0` every
   sequence works); state `N ≳ 4^n` at exponential order; the "exactly the smaller" sentence holds
   only in the scaled limit;
2. an unrestricted observable already estimates cost with one boson carrying `n` uses (the reviewer's
   construction); remove the open claim about "another observable", or say which operational
   properties an alternative must have (the Schur measurement is an entanglement yield);
3. the circle check must define the fillings it counts and justify that the count equals
   `Tr(Π_λ P_t)/f^λ` (the reviewer gives the repair through Christandl–König–Mitchison–Renner,
   Lemma III.1 and Eq. (16): read the local copy in `refs/` and cite by number).

Apply every major and minor finding, or decline with a reason. Append a section "Round 2" to
`reviews/bo-limits-response.md` (finding → applied / declined, one line each). The node must compile
inside a copy of `nodes/main.tex` under `scratch/`; rerun the checks.

May write: `nodes/bo-limits.tex`, `reviews/bo-limits-response.md`, `runs/bo-limits/`,
`test/bo-limits/`, `scratch/bo-limits/`. Nothing else. Reply as `_common.md` says.
