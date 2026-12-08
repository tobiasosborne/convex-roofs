# Task: write nodes `rf-ratio` and `rf-flat` — wave 2, batch 2

You are a node author (worker) in a mathematical research project on convex roofs. Your nodes are
`rf-ratio` and `rf-flat`: the two classical closed formulas (the quantum Fisher information and the
two-qubit entanglement of formation) **from one mechanism**: a global inequality `f\ge y_W+c` that
the freedom of ensembles (node `fd-ensembles`) can saturate ray by ray.

**Statement targets (plan `plan/plan.tex`, Line A, items A5 and A7, and §1 item 6 "Closed formulas").**
1. `rf-ratio` (A5): for `f=y_B-y_A^2/y_C` with `C>0` (all Hermitian, on `V`), with `D=\sqrt\rho C\sqrt\rho`,
   `E=\sqrt\rho A\sqrt\rho`, and `X` the solution of `DX+XD=2E` on `V`:
   `\roof_f(\rho)=\Tr\rho B-\Tr DX^2`, because `f-y_W=\min_t\norm{D^{1/2}(X-t)\rho^{-1/2}z}^2\ge0` for the
   right `W` (completing the square), with equality on the images of the eigenrays of `X` under the
   ray map (dictionary: Ray map `F_\rho`), which form an ensemble of `\rho` (by `fd-ensembles`
   Statement 3, or directly). Check every formula; state the hypotheses (full rank of `\rho` on `V`?).
   Corollary: `\roof_{\Var(A)}=\FQ(\rho,A)/4` (`C=I`, `B=A^2`), Yu 2013 eqs. (4), (8)
   (`refs/yu-2013-qfi-convex-roof-variance-1302.5311/`; read it; dag row `in-yu`).
2. `rf-flat` (A7): if an optimal ensemble of a cost `c` is flat (`c` constant on its rays), then
   `\roof_{h\circ c}=h(\roof_c)` for every increasing convex `h`; with Wootters' concurrence this gives
   the two-qubit `\EF` (Wootters 1998 eqs. (5)–(13), `refs/wootters-1998-formation-quant-ph-9709029/`;
   read it; say exactly which facts are taken from it, e.g. the existence of a flat optimal
   ensemble for the concurrence, and which are proved here).
3. A short common remark: both closed formulas are instances of one mechanism — a global affine
   minorant (a witness) whose contact set carries an ensemble of `\rho`. Make this precise if you
   can (both are "saturation" statements of the duality of node `rf-duality`); this is the seed of
   the question `rf-class` (which costs have closed roofs). Do not overclaim a classification.

**Drafted proofs** (unreviewed): `plan/drafts/astra-measures.md` statements 13 and 15;
`plan/drafts/astra-symplectic.md` statement 15; survey 2 §3 (`explore/measures-on-cpn-2/report.tex`,
unreviewed). Council: nothing specific. You cite `rf-duality` (draft, in progress) for duality and
`fd-ensembles` (draft, in review) for the ray map.

**Smallest-case checks:** `rf-ratio`: qubit and qutrit, random (seeded) `A,B,C,\rho`: compare the
formula with a numerical roof (fine-grid linear programme for the qubit; for the qutrit, check that
the explicit ensemble has the stated cost and mean and that `f-y_W\ge0` on many random rays) and
`\FQ/4` against the SLD formula of the dictionary. `rf-flat`: two qubits, Wootters' formula against
a numerical minimisation over ensembles for a few seeded states. Scripts in `test/rf-ratio/`,
`test/rf-flat/`.

**Paths you may write:** `nodes/rf-ratio.tex`, `nodes/rf-flat.tex`, `test/rf-ratio/`, `test/rf-flat/`,
`scratch/rf-ratio/`, `scratch/rf-flat/`, new folders under `refs/`.
