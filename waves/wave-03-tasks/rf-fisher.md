# Task: write node `rf-fisher` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Bridge Br3 (`plan/plan.tex`, Section "Bridges"; dag row `rf-fisher`, which merges `bo-fisher`): the
Fisher roof is the least noise inside the condensates.**
For a law `\mu\in\mathcal M(\rho)` and Hermitian `A`:
`\Var_{\Gamma_N[\mu]}(\dG(A)/N)=\Var_\mu(y_A)+N^{-1}\int\Var_P(A)\,d\mu`, the second term equals
`N^{-1}\Tr(K_A\Gamma_2[\mu])` with `K_A=(A\otimes1-1\otimes A)^2/2` (check the constant), and its least
value over `\mathcal M(\rho)` is `\FQ(\rho,A)/(4N)` (`rf-ratio`, accepted, gives `\roof_{\Var(A)}=\FQ/4`).
Council `council/plan/LEDGER.md` A2/M1/C7: the factor `1/N` on the second term. Also the session's
form (dag row): the least `\Tr(K_A\omega)` over separable `\omega` on `V\otimes V` with both marginals
`\rho` is `\FQ(\rho,A)/4`; is that true (is "separable with both marginals `\rho`" the same as
`\Gamma_2[\mu]`, `\mu\in\mathcal M(\rho)`? No: separable two-party states need not be symmetric
mixtures of `P\otimes P`; decide what is true, with a counterexample or a proof). And the
complementary statement: over all bosonic `N`-particle states with one-body density `\rho` (not just
condensate mixtures), how low can the within-condensate noise term go? (`bo-gap` is the case
`A=Z`, `\rho=I/2`; relate.) Physical sentence: the variance of the collective observable splits into
the spread between condensates (classical) and the noise within (quantum, `1/N`), and the Fisher
information is the least possible quantum part.
**Drafted proof (unreviewed):** bridges paragraph of `plan/drafts/astra-bosons.md`; session notes
(read `session/README.md` only for where they are; nothing from the session is trusted).
**Accepted nodes you use:** `bo-lift`, `rf-ratio`, `fd-fock`, `bo-gap`; input `in-yu` (dag).
**Smallest-case check:** qubit and qutrit, random `\rho`, `A`: compute both sides exactly or to
`10^{-10}` (the optimal ensemble from `rf-ratio`). Script `test/rf-fisher/`, numbers in `runs/rf-fisher/`.

**Paths you may write (nothing else):** `nodes/rf-fisher.tex`, `test/rf-fisher/`, `runs/rf-fisher/`, `scratch/rf-fisher/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
