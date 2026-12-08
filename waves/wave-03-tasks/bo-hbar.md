# Task: write node `bo-hbar` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item D2, `\hbar=1/N` (`plan/plan.tex`, Line D; dag row `bo-hbar`, which merges `bo-coherent`).**
1. `[\dG(A)/N,\dG(B)/N]=\dG([A,B])/N^2`: the one-body observables per particle commute up to `1/N`.
2. On a condensate `|z;N\rangle`: mean `y_A(z)`, variance `\Var_P(A)/N` of `\dG(A)/N`.
3. Overlap of two condensates: `|\langle z;N|w;N\rangle|^2=(1-\mathrm{dist}^2)^N` in the dictionary's
   distance (check the convention: `|\langle z|w\rangle|^2=1-\mathrm{dist}^2`?).
4. Near a ray `z_*`: the states `|z_*+v/\sqrt N;N\rangle` (normalised) converge, as `N\to\infty`, to
   oscillator coherent states of `r-1` modes (state precisely in what sense: matrix elements of
   normally ordered polynomials in the `r-1` transverse modes rescaled by `\sqrt N`; give the rate
   if you can). The phase space is the set of rays with its natural area form, and `\hbar_{\rm eff}=1/N`.
   Define the area form elementarily (signed area `2\,\mathrm{Im}\langle u,v\rangle`, plan item D1),
   one-qubit example: the Bloch sphere with area `4\pi` scaled how.
Say in words why this is the classical limit, and what is new vs standard (coherent spin states,
Holstein–Primakoff; read a local source before citing, or fetch one).
**Drafted proof (unreviewed):** `plan/drafts/astra-symplectic.md` statement 14; bridges in
`plan/drafts/astra-bosons.md`. Muse's take in `plan/drafts/muse-alt.md` S8.
**Accepted nodes you use:** `fd-fock` (symbols), `bo-freebose` (if useful).
**Smallest-case check:** one qubit (spin `N/2`), exact matrices for `N\le 40`: commutator identity,
variance, overlap; convergence of item 4 numerically for two values of `v`. Script
`test/bo-hbar/`, numbers in `runs/bo-hbar/`.

**Paths you may write (nothing else):** `nodes/bo-hbar.tex`, `test/bo-hbar/`, `runs/bo-hbar/`, `scratch/bo-hbar/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
