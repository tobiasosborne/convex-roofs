# `qb-symmetry`: response to review round 1 (Astra)

Author of the revision: Claude Opus 5.5, 2026-12-09. Review: `reviews/qb-symmetry.md` (FIX NEEDED, no
blockers). Revised node: `nodes/qb-symmetry.md` (the round-1 text is in git at commit 65bba4a). Code:
`src/qubit/symmetry/ball.py`; tests `test/qubit/symmetry/test_ball.py` (9 tests, 4 new). Script:
`runs/qubit/qb-symmetry/check.py`, rerun with `bin/light -- .venv/bin/python -B runs/qubit/qb-symmetry/check.py`;
data `runs/qubit/qb-symmetry/check.json` (seed 77141). The two new blocks (S4b, S6a) run before S5 and
draw from the same generator, so the S5 numbers come from new random cases; S1–S4 numbers changed only
through the rescaled push and the new chart. Every number in the node was copied again from the new JSON.
Pandoc parse: `pandoc -f markdown nodes/qb-symmetry.md -t native` exits 0, no stray `:::` or `$`
(`scratch/qb-symmetry/native.txt`). Tests: `bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider
test/qubit/symmetry`: 9 passed, 0.6 s.

## Findings

| Finding | Verdict | What changed |
|---|---|---|
| M1 (transport laws without atoms) | applied | Statement 4 now defines the weighted image $A_*\mu$ by $\int h\,d(A_*\mu)=\int t_A(P)h(K_A P)\,d\mu/t_A(\mathbf r)$ (and on events), and states: it is a law of mean $K_A(\mathbf r)$, a one-to-one correspondence (inverse: the weighted image under $A^{-1}$), dividing costs by $t_A(\mathbf r)$; so $\mu$ is optimal for $A\cdot f$ iff $A_*\mu$ is optimal for $f$. New proof step $\langle1\rangle3$ tests $h=1$, the Bloch coordinates and $f$, and uses $t_{A^{-1}}(K_AP)\,t_A(P)=1$. Remark after the statement: the uniform law under $\operatorname{diag}(2,1)$, weighted mean height $3/5$ against $5/3-(8/9)\ln4\approx0.434$ unweighted; cites `rb-symplectic` St. 4. Numerics: `S4b` (uniform sphere; uniform circle optimal for $n_z^2$ under 10 random $A$, LP finds nothing cheaper to $1.7\times10^{-12}$). |
| M2 (equal cost almost surely; zero cost) | applied | Statement 5: for a law with $f=c_0$ a.s., $f$ stays constant a.s. under $A_*$ iff $c_0=0$ or $t_A$ is constant $\mu$-a.s.; proof says why null sets correspond. The concurrence paragraph: a chord with two positive-weight ends of common concurrence $c_0$ stays equal-cost iff $c_0=0$ or $t_A$ agrees at the two ends; the polar chord with $\operatorname{diag}(2,1)\otimes I$ (trace factors 4 and 1) as the $c_0=0$ example; the circle $n_x=1/2$ for the price $n_x$ as the atomless example. |
| M3 (code: scalars, sphere boundary, chart, NaN) | applied | `push` and `mobius` divide $A$ by its largest singular value first, so $10^{\pm200}I$ push like $I$; `trace_factor` keeps the scale and refuses a $t_A$ that over- or underflows. `check_ball` and `check_matrix` refuse non-finite input. `hyperbolic_cosh` refuses points with $1-\|r\|^2<10^{-8}$. `chart` uses $(1-n_z)/(n_x-in_y)$ on the southern half: the reviewer's point gives $2\times10^7$. Domain written in the module docstring. Regression tests: scalar matrices at five scales, trace-factor refusals, finite chart near the south pole and agreement with $\psi_1/\psi_0$, NaN/inf refusals, distance refusals, dependent columns. |
| M4 (small form vs all-product plane) | applied | `product_rays` counts $q_V$ nonzero only where an entry of $S=U^{\mathsf T}(Y\otimes Y)U$ exceeds the bound $16\epsilon\,\|U\|^{\mathsf T}\|YY\|\|U\|$; then it divides $S$ by its largest entry and takes both roots in homogeneous, cancellation-free form, without a cutoff. Exactly zero with zero bound → `AllProducts`; below the bound but not established zero → `Undecided` (both subclasses of `ValueError`). Tests and `S6a`: the reviewer's $\epsilon=10^{-13}$ plane gives the double root $\|00\rangle$; span$\{\|00\rangle,\|01\rangle\}$ → all products; the same after a random local unitary → undecided. Text: Statement 6(a) separates $q_V\not\equiv0$ (multiplicities) from $q_V\equiv0$ (whole sphere to whole sphere); a paragraph of the check reports `S6a`. |
| m1 (3(c) at $\mathbf r=0$; 3(b) representative) | applied | 3(c): for $\mathbf r=0$ the push is the identity; proof treats it first. 3(b): "for this representative (multiplying $A$ by $\lambda$ multiplies $t_A$ by $\|\lambda\|^2$)". |
| m2 (negative determinant on the circle; real law domain) | applied | First circle bullet: $A^{\mathsf T}YA=(\det A)Y$, so negative determinant reverses the disc and swaps sides; not an involution nor a rotation about the centre ($\operatorname{diag}(2,-1)$: centre to $3/5$, $K_A^2=K_{\operatorname{diag}(4,1)}$). Third bullet: `rb-symplectic` St. 4 is Statement 4 restricted to real laws; the sphere allows complex preparations of a real mean (`rb-real` St. 1). |
| m3 (vertical chord at a pure point; opening sentence) | applied | Statement 7 proof: the chord can have a second end; the only law is the point mass. Opening: the constant rescaling of concurrence is for a push from a local filter, and can fail otherwise. |
| m4 (6(c): arbitrary invertible; physical branch) | applied | Paragraph after 6(c): a common reduction in scale gives $K^\dagger K\le I$ with the same push, $K_*\rho$ and (b); a prescribed unnormalised logical matrix like $2I$ need not be a success branch. |
| m5 (circle: Statements 5–6; "within numerical precision") | applied | New circle bullet: same reweighting for real laws; real filter, real logical bases → real push between two discs; real rescalers are `rb-symplectic` St. 6. Check paragraph: images of the roots are product rays "within numerical precision; the exact statement is Statement 6(a)". |
| m6 (Uhlmann Example 4) | applied | After Statement 7: Uhlmann's Example 4, Eqs. (45), (51)–(52) (read in `refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060/paper.txt`), computes the concurrence for any plane spanned by two product vectors; the filter is a different route. |
| Elementary (Euler angles) | applied | Statement 2 proof: a $y$-turn and a $z$-turn move the north pole; the rest fixes it, so it is a $z$-turn. |
| Book (boxed identity) | kept | The boxed list identity stays the centre of Statement 4; the weighted image is its one-line integral form. |

## Statements changed

- **Statement 3(b), (c)**: representative-dependence of $t_A$; the case $\mathbf r=0$.
- **Statement 4**: the law part is now the weighted image $A_*\mu$ for every law (atoms or not), with its inverse and the cost identity; new proof step $\langle1\rangle3$.
- **Statement 5**: the equal-cost criterion holds almost surely and keeps $c_0=0$.
- **Statement 6(a)**: multiplicities only for $q_V\not\equiv0$; $q_V\equiv0$ case added. A paragraph after 6(c) on scale and physical branches.
- In proofs and remarks: Statement 2 proof (no Euler angles), Statement 7 proof (pure point), the concurrence paragraph, the opening, the circle bullets, the numerical check.

Nothing in the node turned out false beyond what the review listed. The code faults were real: before
the fix, `push(1e-200*I, r)` returned NaN, `check_ball([0,0,nan])` passed, and the $\epsilon=10^{-13}$
plane was misreported as all products.
