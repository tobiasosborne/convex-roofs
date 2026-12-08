# Task: write node `bo-twobody` — wave 2, batch 2

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`bo-twobody`: the sharp error of the bosonic relaxation for two-body costs.

**Statement target (plan `plan/plan.tex`, Line B, item B7).** For a cost of degree 2,
`f(z)=\bra{z\otimes z}K_2\ket{z\otimes z}`, and `N\ge2`:
`0\le\roof_f(\rho)-L_N^{\rm pol}(f;\rho)\le t(K_2)/(N-1)` (dictionary: Two-body excitation norm
`t(K_2)`; read its labelled-coefficient convention), with `t(K_2)` computed after subtracting the
best one-body part (explain why a one-body field `\dG(W)` does not change the double-excitation
part); the bound is attained at every even `N` by the example of node `bo-gap`
(qubit, `f=\Tr(ZP)^2`, `\rho=I/2`, `L_N^{\rm pol}=-1/(N-1)`). Also the coarser corollary
`t(K_2)\le\sqrt{r-1}\,\inf_W\norm{K_2-\dG(W)|_{\Sym^2V}/2}_{\rm op}` if it is right (check), and the
equivalent statement about two-particle marginals, if it is right.
The input: Jeronimo–Wu–Xu 2026, Prop. 3.5, eqs. (3.16)–(3.21), Fact 3.4
(`refs/jeronimo-2026-argmax-definetti-2608.02590/`): the **unconstrained** gap between the largest
eigenvalue and the largest condensate expectation. Read it; quote exactly what it says and under
which hypotheses; explain in elementary terms the step from the unconstrained statement to the
constrained one (fixed one-body density), which goes through the dual of node `bo-lift`
(`L_N^{\rm pol}=\max_W\{\Tr W\rho+\lambda_{\rm low}(H_N-\dG(W)/N)\}`) and an optimal witness of the
roof (node `rf-duality`). If you can give a self-contained proof of the JWX estimate in our
setting (second variation at the best condensate), do so; it is short in their paper.

**Drafted proof** (unreviewed): `plan/drafts/astra-bosons.md` statements 7–8; verification
`plan/drafts/neon-verify-1.md` V2. Council: M13 (the coefficient convention of `t(K_2)`,
JWX eq. (3.12)). You cite `bo-lift`, `bo-gap`, `rf-duality` (drafts, in progress) by statement.

**Smallest-case check:** qubit and qutrit, random (seeded) two-body costs and random `\rho`:
compute `L_N^{\rm pol}` by a semidefinite programme or exact diagonalisation of the dual for
`N\le8` (if no SDP solver is installed, minimise the dual over `W` numerically: the dual value is a
concave function of `W`) and the roof by a fine-grid linear programme (qubit), and compare the gap
with `t(K_2)/(N-1)`; check attainment on the `bo-gap` example. Script in `test/bo-twobody/`.

**Paths you may write:** `nodes/bo-twobody.tex`, `test/bo-twobody/`, `scratch/bo-twobody/`, new folders under `refs/`.
