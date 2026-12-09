VERDICT: FIX NEEDED

# Review of rb-real — round 1
Reviewer: Muse (muse-wonder-full-1.0). Author: Astra. No statement was found false, and my own grids confirm every formula. One major proof gap remains, so round 1 cannot accept yet.

## Blockers
None. The gap below has a one-sentence repair, so the approach is sound.

## Major issues

1. **Major — Statement 3, step ⟨1⟩1: the lower bound $R_f^{\mathbb R}\ge H$ is never stated or proved, so $H$ is shown attainable but not shown to be the real roof.** The step proves that a chord mixture costs exactly $H(v)$, which gives $R_f^{\mathbb R}(m)\le H(v)$. No step claims the reverse inequality, yet step ⟨1⟩2 uses $H$ as $R_f^{\mathbb R}$ in the test of Statement 2, and the QED step subtracts as if both heights were roofs. Fix: add the missing sentence to step ⟨1⟩1 — $H$ equals $f$ on the rim and $H$ is convex, so for every real ensemble the mean cost is the mean of $H$ at its atoms, which is at least $H$ at their mean (the same convexity step as [rf-duality]{.node} Statement 1(d)). With that sentence the statement, the exact gap $\max\{0,\lambda-d\}(1-|m|^2)$, and both later uses are complete.

## Minor issues (numbered; fix in the same round)

2. **Minor — attainment and convexity of the rebit roof are used without a citation that covers the circle, and `depends:` omits [rb-setup]{.node}.** Statement 1 step ⟨1⟩1 says both minima are attained by [rf-duality]{.node} Statement 1(a,c), which is literal for the sphere but is the circle-graph transfer for the rebit, and Statement 2 uses that the rebit roof is convex because its attaining ensembles can be mixed. [rb-setup]{.node} Statement 1 is where the circle case is set up, and the `dag.md` row already lists it as the dependency, so add it to `depends:` and cite it at both places.
3. **Minor — [H2]{.usehyp} breaks two dictionary conventions.** It writes $\lambda=\lambda_{\min}(Q)$, but the dictionary reserves $\lambda_{\min}$ for $\rho$ on its support and $\lambda$ without a subscript for Young diagrams, and it names $\lambda_{\rm low}(H)$ for the least eigenvalue of any other Hermitian $H$. Write $\lambda_{\rm low}(Q)$ throughout Statement 3 (or a declared local letter that is not $\lambda$).
4. **Minor — the variance and ratio paragraph omits the support restriction.** [rf-ratio]{.node} Statement 1 takes $A,B,C$ Hermitian on $V=\operatorname{supp}\rho$ with $C$ positive definite there, and its Statement 2 warns that for a variance the second coefficient is $\Pi A^2\Pi$, not $(\Pi A\Pi)^2$. The paragraph should say $C>0$ on $V$, that the matrices are read on $V$ with a real basis of $V$ (so conjugation still fixes the unique $X$), and, for the variance, quote the $\Pi A^2\Pi$ form. The conclusion is true also at a pure $\rho$, but as written the citation only matches the full-rank case. In the same paragraph the symbols $y_A,y_B,y_C$ reuse the node's letter $y$ for the third Bloch coordinate; one clause pointing at the dictionary symbol $y_W$ would prevent a misreading.
5. **Minor — the entropy paragraph compresses two steps and cites a proof step as a statement.** The lower bound needs the chain $\int c\,d\mu\ge\int|x|\,d\mu\ge|\operatorname{Im}m|$, and only its first link is on the page. That the entropy on a ray is $F(c)$ with $F$ convex and increasing is step ⟨1⟩1 of the proof of [rf-flat]{.node} Statement 2, not the statement itself, so cite it that way, with Statement 1 there for the flat law. The formula $F(|\operatorname{Im}m|)$ and the chord are correct, and my grids confirm them.

## Nits

6. **Nit — no picture.** The opening coins-and-poles paragraph is memorable, but this is the one rebit node a reader cannot see. One small figure in the house style — disc, the two poles over a point $m$, and a reflected pair with its projection — drawn from data under `runs/`, would bring it to the register of the summary. Recorded as a wish, not a condition.
7. **Nit — check wording.** "140 comparisons" counts the 140 rows of the run file, each holding a real and a qubit value, so 280 numbers are compared with the analytic values. Say "140 cases" to match the script's own output line.

## The two standards
Elementary: nothing beyond the dictionary entries on witnesses and concurrence is used undefined, subject to findings 4 and 5. From the Book: see below. The Vollbrecht–Werner citation is accurate: I read equations (38)–(39) in the local copy, and they do define the symmetry-average minimum and then take its convex hull, as the node says.

## Is this the natural form?
Yes, and Statement 2 is the memorable one: for a reflection-invariant cost, test each sphere point against the real roof at its projection, because the reflected pair already prepares that projection. Statement 1 earns its place beside it, because the free slope $t$ explains in one letter why $g=y$ needs a tilted plane and why the rim can have no plane at all. After finding 1 is fixed, Statement 3 is the right third act, since $g=1-y^2$ and $g=z^2$ then read as its two ends. I would not restate anything.

## Checked
- Read [rf-duality]{.node} Statements 1–3, [rf-ratio]{.node} Statements 1–2 and [rf-flat]{.node} Statements 1–2 in full, the dictionary entries on the rebit, witnesses and concurrence, and Vollbrecht–Werner equations (38)–(41) locally. The cited statement numbers exist and support the uses made of them, subject to findings 1, 2, 4 and 5.
- Reran the author's check: `bin/light -- .venv/bin/python test/rebit/rb-real/check.py` printed 140 comparisons with maximum absolute error $7.42\times10^{-12}$, as the node quotes. It rewrote only the checkout field of its run file, which I restored from `HEAD`.
- Own code, independent of `src/` and of the author's script: `scratch/rb-setup-real-review/check_review.py`. Linear programmes over 720 circle points against a sphere grid of the circle plus two reflected Fibonacci grids of 3,000 points each, at random states: for 12 random cubic costs the sphere value never exceeded the circle value; for $g=1-y^2$ the values were $1$ and $|m|^2$ (error at most $2.7\times10^{-12}$ with the polar pair present, and the bare grid stayed above $|m|^2$); for 16 random quadratics with random eigenbases and $d$ on both sides of $\lambda$, the grid values matched $H$ and the exact gap to $8.2\times10^{-10}$; the extending plane for $z^2$ had nonnegative slack on the whole grid, $g=y$ needed $t=1$, and the Statement 2 test failed exactly at the poles for $1-y^2$; for the entropy cost both grids matched $F(|\operatorname{Im}m|)$ to $2.9\times10^{-13}$, and 200 random sphere ensembles all satisfied mean entropy $\ge F(\text{mean }c)\ge F(|\text{mean }x|)$.
