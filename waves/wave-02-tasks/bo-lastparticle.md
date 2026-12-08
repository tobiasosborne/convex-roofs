# Task: write node `bo-lastparticle` — wave 2, batch 2, vital

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`bo-lastparticle`: "keep the last particle", the construction that brings an arbitrary `N`-boson
state back to an ensemble of pure states with **exactly** the right average. It is the engine of
the theorem of step 4 (the advisor: "the lowest energy over all `N`-boson states at fixed one-body
density tends to the roof, with error at most an explicit constant over `N`") and of the main-line
node `bo-formation`. Vital.

**Statement target (plan `plan/plan.tex`, Line B, item B6).** For any state `\Gamma` on `\Sym^NV`
(`N\ge2`): measure `N-1` of the bosons with the condensate measurement `D_{N-1}P_z^{\otimes(N-1)}d\nu(z)`
(dictionary: Toeplitz operator / Husimi density; prove that it is a measurement, i.e. integrates to
the identity on `\Sym^{N-1}V`), obtaining a ray `z`; then draw a pure state `w` from the conditional
state of the last particle (it may be mixed: take its spectral ensemble, or any pure decomposition;
say which and why the choice does not matter). Let `\mu` be the law of `w`. Prove:
1. `\int P\,d\mu=\Gamma^{(1)}` exactly (no error, no `\lambda_{\min}`).
2. `\E\,\mathrm{dist}(w,z)^2=\theta_N` exactly, `\theta_N=(r-1)/(N+r-1)` (dictionary: Error terms).
3. **Fixed-`k` bound:** `\norm{\Gamma^{(k)}-\Gamma_k[\mu]}_1\le\min\{2,\,2k(k-1)\theta_N+4rk(k-1)/(N-1)\}`
   for `1\le k<N` (zero for `k=1`). Check the constants yourself; if you find a better one, use it
   and say so.
4. **Growing-`k` bound:** `\norm{\Gamma^{(k)}-\Gamma_k[\mu]}_1\le2rk/(N-1)+2\sqrt{k\theta_N}` (the plan
   tags this "drafted", not verified; no verifier has checked it — check it with particular care,
   including numerically, and prove it or correct it).
5. **Consequence (the limit theorem of step 4 for polynomial costs):** for a cost of degree `k`,
   `0\le\roof_f(\rho)-L_N^{\rm pol}(f;\rho)\le` (bound of 3) `\times\min_{c\in\R}\norm{K_k-cI}_{\rm op}`
   (check the factor: trace-norm distance times operator norm, or half of it with the best constant
   `c`), with no `\lambda_{\min}`; state also the version with the bound of 4.
The input: Chiribella 2010, Thm. 3, eq. (13) (`refs/chiribella-2010-estimation-cloning-1010.1875/`):
the measure-and-prepare de Finetti bound `2rj/M` with an untouched auxiliary system. Read it and
quote exactly what it says, including its norm (diamond norm) and its hypotheses; the node must
say in elementary terms what is used ("with an arbitrary untouched auxiliary system" = the bound
holds for the joint state of the measured particles and the last particle).

**Drafted proof** (unreviewed): `plan/drafts/astra-bosons.md` statement 6 (steps ⟨1⟩1–⟨1⟩3 and the
growing-`k` remark) and the consequence paragraph after it; verification
`plan/drafts/neon-verify-1.md` V3 (fixed-`k` bound; note its remark that the bound needs the
`\min\{2,\cdot\}`). Council corrections (`council/plan/LEDGER.md`): A4 (the conditional pure-state
draw for mixed inputs; the growing-order estimate; this node is separate from the shifted-mean
Husimi construction of C2(i)), M3, C3. Prior work to compare: Lewin–Nam–Rougerie 2014 Thm. 2.1 and
2.2 (`refs/lewin-2013-definetti-bosonic-1310.2200/`; Husimi rounding with a shifted mean, which
depends on `\lambda_{\min}`); state exactly what is new here (exact mean, no `\lambda_{\min}`).
You cite node `fd-fock` (draft) for symbols if needed and `bo-lift` (draft) for `L_N^{\rm pol}`,
`H_N` and the inequality `L_N^{\rm pol}\le\roof_f`.

**Smallest-case check:** qubit, `N=2,\dots,8`: random (seeded) states `\Gamma` on `\Sym^N\C^2` and the
two Dicke-type examples; compute `\mu` by numerical quadrature over the Bloch sphere (or exactly for
the qubit, where the condensate measurement can be discretised by a design), check 1 and 2 to
machine precision, and check 3 and 4 against the true trace distances for `k=2,3`; also one `r=3`
case. Report the worst ratio of true distance to bound. Script in `test/bo-lastparticle/`.

**Paths you may write:** `nodes/bo-lastparticle.tex`, `test/bo-lastparticle/`,
`scratch/bo-lastparticle/`, new folders under `refs/`.
