# `qb-setup`: response to review round 1 (Astra)

Author of the revision: Claude Opus 5.5, 2026-12-09. Review: `reviews/qb-setup.md` (FIX NEEDED, no
blockers). Revised node: `nodes/qb-setup.md` (the round-1 text is in git at commit 65bba4a). Script:
`runs/qubit/qb-setup/check.py`, rerun with `bin/light -- .venv/bin/python -B runs/qubit/qb-setup/check.py`;
data `runs/qubit/qb-setup/check.json` (seed 50921 unchanged; the new checks use no random numbers or come
after the old ones, so every earlier number is unchanged). Pandoc parse: `pandoc -f markdown
nodes/qb-setup.md -t native` exits 0, no stray `:::` or `$` (`scratch/qb-setup/native.txt`).

## Findings

| Finding | Verdict | What changed |
|---|---|---|
| M1 (effect on the partner is the transpose) | applied | Statement 2 now names the physical effect $F(B)$ on the partner and states $\sqrt\rho\,F(B)^{\mathsf T}\sqrt\rho=\int_BP\,dq$; transpose = mirror image $n_y\to-n_y$ in the basis $\|0\rangle,\|1\rangle$. Label space and events as in `fd-ensembles` H2, assignments equal a.s. identified; with rays as labels, the outcome must prepare its own ray. Atoms: $F_i=(p_i\rho^{-1/2}P_i\rho^{-1/2})^{\mathsf T}$, rank one; for a continuous law only the density is rank one, and an event (a hemisphere) can have a rank-two effect. Bell example added: measuring $P_{+y}$ prepares $P_{-y}$; to prepare $P_{+y}$ measure $P_{-y}$ (checked in `check.json`, `S2.bell_y_example`). The off-centre equator example now has phase $e^{-i\varphi}$. |
| M2 (two qubits always have a product; $q_V\equiv0$ has no multiplicities) | applied | Statement 4(c) and its proof: two zeros with multiplicity only when $q_V\not\equiv0$; $q_V\equiv0$ means all products. The sentence after Statement 4 now says only three of the four cases occur for two qubits; the empty case needs a larger system ($2\times3$ example). |
| M3 (hypotheses of `rb-real` St. 1–3) | applied | "On the circle" is now a three-item list: St. 1 at an **interior** real mean (rim: roofs agree, witness may fail); St. 2 at **every** real mean at once, with the reviewer's $g=z^2(1-y^2)$ example; St. 3 for reflection-invariant quadratics, plus the general quadratic: saving $(\lambda_{\rm low}(Q)-\lambda_{\min}(Q_3))(1-\|m\|^2)$ from `rb-beyond` St. 1 and `rb-real` St. 3, with $g=2yz$ (real roof 0, full roof $-1$). `depends` gains `rb-beyond` St. 1. |
| M4 (search gives upper bounds) | applied | Check paragraph: the smallest weights seen ($0.0187$, $0.0471$) are called upper bounds on each plane's least weight. Added an exclusion test: for each random plane (as stored) the coefficient vectors $(s^2,st,t^2)$ of all $2\times2$ minors span $\mathbb C^3$; third singular value $\ge0.105$ ($2\times3$) and $\ge0.229$ ($3\times3$) against a rounding bound $\le3.8\times10^{-15}$. |
| m1 (five → four, sharp) | applied | Statement 1: attained by a law on at most four points (`rf-duality` St. 5(b)); four can be needed (tetrahedron price, argued exactly; LP check in `S1.tetrahedron`: weights 0.25 at each corner). A parenthesis keeps $r^2+1=5$ as the bound for arbitrary points of the hull. `depends` now cites `rf-duality` St. 1 and 5. |
| m2 (factor 1/2 in the minors) | applied | Minors now $s^2/2$, $st/2$, $t^2/2$. |
| m3 (filter injective on $V$; embedding in the closing paragraph) | applied | "A local filter $A\otimes B$ with $A$ and $B$ invertible"; added the collapsing example (projecting onto $\|0\rangle$), and that the new plane can be $V$ itself (diagonal filter) or orthogonal to it ($X\otimes I$). "Is this the natural form?" now says two things need the embedding: the restricted cost and the product points. |
| m4 (rim uniqueness is not a change) | applied | "On the circle": one thing changes (off-circle preparations of a mixed real state), one does not (the rim point mass, on circle and sphere alike). |
| Elementary / Book remarks | kept | The proof of Statement 3 still turns on the single identity $\mathbb E\|(I-UU^\dagger)\psi\|^2=0$. |

## Statements changed

- **Statement 1**: "at most five points" → "at most four points. Four can be needed."
- **Statement 2**: rewritten around the physical effect $F(B)$, with the transpose; label space, a.s. identification, rays as labels, rank one for atoms and for densities only.
- **Statement 4(c)**: multiplicities only for $q_V\not\equiv0$; $q_V\equiv0$ means every point is a product.
- Not statements, but claims: the remark after Statement 4 (three cases for two qubits), the rank-two filter remark, the circle comparisons, the numerical paragraph.

Nothing in the node turned out false beyond what the review listed.
