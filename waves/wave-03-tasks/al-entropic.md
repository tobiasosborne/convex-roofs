# Task: write node `al-entropic` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item E3, cooling (`plan/plan.tex`, Line E; dag row `al-entropic`).** With the smoothed roof
`\roof_\tau` of `an-fieldfit` (being written in parallel by another author: define the smoothed
problem in your node exactly as the dictionary does, or, if the dictionary lacks it, as
`\min\{\int f p\,d\nu+\tau\int p\ln p\,d\nu: p\,\nu\in\mathcal M(\rho)\}`, and prove here what you need
of it — existence of a minimiser is enough; do not rely on the Gibbs form unless you prove it):
for a cap radius `0<h^2<r\lambda_{\min}` with `h<1`:
`0\le\roof_\tau(\rho)-\roof_f(\rho)\le m_f(h)+\kappa\,\osc f+2(r-1)\tau\ln(1/h)`,
`\kappa=h^2(1-r\lambda_{\min})/[r\lambda_{\min}(1-h^2)]`, `m_f` the modulus of continuity of `f`
in the distance the dictionary uses for rays. Weak limits of minimisers as `\tau\to0` are optimal
measures; the limit need not be atomic (give the example). Say what the limit law is when it is
unique, if you can prove it, and otherwise what is open. Make every constant explicit and check
the radius condition (`h^2<r\lambda_{\min}`) is what the proof uses. Give the rate in `\tau` that
the bound yields after optimising `h` for Lipschitz `f`.
**Drafted proof (unreviewed):** `plan/drafts/astra-analysis.md` statement 7. Council:
`council/plan/LEDGER.md` A10 (r2) (radius condition), M13 (`\kappa`).
**Accepted nodes you use:** `rf-duality`, `rf-continuity`, `fd-ensembles`.
**Smallest-case check:** one qubit, one Lipschitz cost: compute `\roof_\tau` numerically on a fine
grid of the sphere for several `\tau` and compare with the exact roof (choose a cost whose roof
you know exactly, e.g. from `rf-ratio`), against the bound. Script `test/al-entropic/`, numbers
in `runs/al-entropic/`.

**Paths you may write (nothing else):** `nodes/al-entropic.tex`, `test/al-entropic/`, `runs/al-entropic/`, `scratch/al-entropic/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
