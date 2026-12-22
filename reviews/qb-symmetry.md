# Review of qb-symmetry — round 1

Reviewer: GPT-6.2 Astra  
Verdict: FIX NEEDED

## Blockers

None. Both corrections to the brief are right. The transformed-cost identity holds for every continuous sphere cost. An invertible local filter sends the support ball of $V$ to the support ball of $KV$. For example, $X\otimes I$ sends the canonical support to its orthogonal complement. There is a short repair to the proof about all optimal laws and reproducible failures in the supplied code.

## Major issues

1. **Transport atomless optimal laws.** Statement 4 promises *every* optimal law. Lines 208 and 220–240 move atoms of finite lists. Existence of a finite minimiser proves the value identity but does not transport the uniform law, which is optimal for $f=1$ at the centre. Give the law on events, or equivalently define its forward image $\nu$ by
   $$
   \int h(Q)\,d\nu(Q)=\frac{1}{t_A(\rho)}
          \int t_A(P)h(K_A(P))\,d\mu(P).
   $$
   Testing $h=1,Q,f$ gives its mass, mean and objective. The identity $t_{A^{-1}}(K_A P)t_A(P)=1$ proves that the inverse recovers the whole law. This is the short proof in [rb-symplectic]{.node}, Statement 4. For $A=\operatorname{diag}(2,1)$, weighting the uniform sphere gives the correct output mean $z=3/5$. Merely moving its points gives $5/3-(8/9)\log 4$. An instruction about atoms alone determines neither measure.
2. **State the equal-cost criterion almost surely and retain the zero-cost exception for formation.** In Statement 5 a law on which $f=c_0$ almost surely remains of constant cost precisely when $c_0=0$ or $t_A$ is constant almost surely for that law. The trace weight is strictly positive, and the transformed ray costs $\kappa c_0/t_A(P)$. Testing only the atoms misses a uniform law on the circle $n_x=1/2$ for the affine cost $f=n_x$. It is optimal, $A=\operatorname{diag}(2,1)$ has $\kappa=2$, and the transformed cost varies along its image. The sentence after the proof (line 274) loses the zero-cost case even for two atoms. On the canonical support the two polar product rays have concurrence and entropy zero. The same diagonal logical filter fixes both while their trace factors are $4$ and $1$. Their chord still attains formation. For a chord with two positive endpoint weights and common nonzero concurrence, the stated constant-trace test works.
3. **The numerical push and its domain checks fail on simple inputs.** In `src/qubit/symmetry/ball.py`, `push(1e-200*I, r)` and `push(1e200*I, r)` both return three NaNs at $r=(0.25,-0.2,0.3)$. Both matrices have condition number one, and the exact answer is $r$. Rescale the representative for scale-independent operations before forming the congruence. Keep the actual scale for quantities such as $t_A$ and signal unrepresentable requested results. Also, `hyperbolic_cosh(north,north)` returns NaN on a boundary point and `check_ball([0,0,nan])` succeeds despite the advertised refusal. Explicitly check finiteness and the open-ball condition for the distance. The chart currently identifies a whole cap with infinity: $n=(10^{-7},0,-\sqrt{1-10^{-14}})$ has finite chart approximately $2\times10^7$ and returns infinity. The complementary expression $(1-n_z)/(n_x-i n_y)$ works near the south pole. Add regressions covering the scalar identity, finite chart and refusals.
4. **A small nonzero quadratic is misclassified as an all-product plane.** In `product_rays`, the absolute $10^{-12}$ cutoff produces a false geometric verdict on the orthonormal columns $|00\rangle$ and $(|01\rangle+\epsilon|10\rangle)/\sqrt{1+\epsilon^2}$ with $\epsilon=10^{-13}$. The determinant on the plane is $-\epsilon\beta^2/(1+\epsilon^2)$, so there is exactly **one** product ray, a double root. The routine raises “every ray of this support is a product”. Normalise a resolved nonzero coefficient matrix before computing projective roots and use relative tests there. If roundoff prevents deciding whether all coefficients vanish, explicitly report that uncertainty. Distinguish an unresolved near-zero form from an established all-product form and test both cases. In Statement 6(a), multiplicities likewise concern nonzero forms. When $q_V\equiv0$, the whole sphere maps to the whole product sphere.

## Minor issues and nits

- In Statement 3(c), $\mathbf r=0$ gives the identity, which fixes every diameter. The proof divides by $|\mathbf r|$ in this case. In 3(b), the stated $t_A$ belongs to the displayed representative: multiplying $A$ by $\lambda$ multiplies $t_A$ by $|\lambda|^2$.
- In the circle paragraph (line 399), a negative-determinant real matrix reverses orientation on the disc and swaps sides in the ball. A general such map need not be a reflection of order two or a rotation about the ball's centre. For $A=\operatorname{diag}(2,-1)$ the centre moves to $z=3/5$ and $K_A^2=K_{\operatorname{diag}(4,1)}$. Also specify the real ensemble domain when identifying Statement 4 with the circle result. Taking a real matrix and real mean still permits complex preparations in the sphere problem, as [rb-real]{.node}, Statement 1, explains.
- At line 367 the vertical chord through a pure point usually has a second endpoint. Its **attaining law** is the point mass there. At line 9, qualify the price rescaling for concurrence by the root-preserving or physical local-filter hypothesis. The logical Hadamard in Statement 7 gives the counterexample for unrestricted pushes.
- For Statement 6(c), $A,B$ are arbitrary invertible matrices in H3. A common reduction in scale realises the same normalised push by a physical success operator with $K^\dagger K\le I$. A prescribed *unnormalised* logical matrix, such as $2I$, need not itself be a success operator.
- On the circle, add a sentence about Statements 5 and 6. The same trace reweighting applies to real laws and a real filter in real input/output bases gives a real push between the two discs. The real canonical rescalers already appear in [rb-symplectic]{.node}, Statement 6. At line 416 use “within numerical precision” for the computed images of product rays. The exact conclusion comes from Statement 6(a).
- For the arbitrary two-product-generator case of Statement 7, Uhlmann, Example 4, Eqs. (45), (51)–(52), also computes the concurrence directly. The filter presentation offers a different derivation. The node already credits Eq. (10) for the canonical result and disclaims priority for 6(c).

## The two standards

**Elementary.** The quadratic form $s^2-|\mathbf v|^2$, its positive sheet, the distance, straight chords, and the sign of the Jacobian explain the geometry. The group names at line 120 are optional identifications. The same paragraph can avoid relying on Euler angles: use a $z$-rotation and a $y$-rotation to send the north pole to its desired image, then the remaining rotation fixes that pole. For the new law the event or test-function definition in major issue 1 gives its meaning for a reader who knows probability.

**From the Book.** Keep the boxed unnormalised identity. The bijection of vector lists proves it immediately. Adding the corresponding one-line integral also transports diffuse laws and the witness gaps. The two independent local factor bases in 6(c) give the natural converse, and the vertical chord gives a direct proof of the canonical roof.

## Checked

- Statements 1–3. Congruence preserves rank and gives the stated fractional weight on chords. Fixing three ordered rays determines a push. Polarising the determinant gives the Klein distance, and an isometry fixing zero preserves all dot products. The orientation-reversing component is obtained by conjugation. I checked Loustau's local book, Theorem 8.28 (projection of the sheet), Proposition 8.31, Eq. (8.6) (distance), Theorem 8.34 (straight chords), Theorem 8.36 (isometry group), and Corollary 9.46 with its following identification (fractional linear maps of the sphere).
- Statements 4–5. The value and witness identities hold even for signed continuous costs. At pure states the fixed-cost scaling law implies the eigenfunction condition $g(A\psi)=\kappa g(\psi)$, so the extra hypothesis is also necessary when the law is required everywhere. The missing law argument and the flat-cost exceptions are above.
- Statements 6–7. I checked $KU=U'L$, the determinant identity, transport of the two product rays in either order, the converse construction on the two local bases, the canonical transverse norm and the trace formula for its transformed roof. Verstraete–Dehaene–De Moor, Theorem 1, Eq. (2), has precisely the determinant and trace factors. Theorem 2, Eqs. (4)–(6), gives the action on the two-qubit four-by-four coefficient matrix. Uhlmann (1999), Eq. (10), gives the transverse norm, Eqs. (11)–(12) give decompositions into unnormalised vectors for his conjugation cost, and Eq. (14) gives homogeneity in the positive operator. Wootters, Eqs. (9)–(10), gives formation and concurrence. These locally checked precedents support the node's attribution. The determinant law already appears in [qb-formation]{.node}, Statement 4.
- The circle references [rb-symplectic]{.node}, Statements 1 (area), 2 (distance and chords), 3 (rim boost), 4 (law and plane transport), and 6 (canonical rescalers), match. The real chart is $\tan(\theta/2)$ and the real canonical concurrence roof is $|x|$. [rb-setup]{.node}, Statement 1, specifies the real law domain.
- I ran `bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/qubit/symmetry` from the repo root: **5 passed**. I reran the author’s `runs/qubit/qb-symmetry/check.py` under the same Python and limiter, redirecting only the final JSON write to `scratch/review-qb-symmetry/author-check.json`. Every field apart from the checkout commit matched the supplied run. With seed 77141 the relative distance error was $5.98\times10^{-14}$ in 60 trials, the two-point pole error $9.85\times10^{-14}$ in 40, and the largest pulled-back cost error $5.68\times10^{-14}$ over 24 quadratics. The concurrence-law and canonical-roof errors were $1.69\times10^{-8}$ and $1.67\times10^{-15}$. I called the production functions separately to reproduce major issues 3–4.
- Independent command: `bin/light -- .venv/bin/python -B scratch/review-qb-symmetry/independent.py`. No project imports, seed 57613, 72 trials. A generalised-eigenvalue distance check agreed to $1.56\times10^{-15}$, triple matching to $2.86\times10^{-15}$. Two independent finite linear programmes per trial on corresponding 56-ray sets with a signed, non-polynomial cost agreed after scaling to $1.71\times10^{-12}$. Witness transport agreed to $1.43\times10^{-14}$. The two-column singular-value concurrence test and logical-filter identities agreed within $2.85\times10^{-14}$, the canonical trace formula within $2.67\times10^{-15}$ and the prescribed local realisations within $8.01\times10^{-15}$. The script also checks a continuous preparation, the common-zero chord, and a filter carrying its input plane to an orthogonal output plane.

## Round 2

Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5), 2026-12-22. Final round.  
Verdict: ACCEPT (minors only; the replacement texts below need no further review)

I derived Statements 1–7 from the node before reading round 1 and the response of this node. I did not use `scratch/review-qb-symmetry-r2/`.

### Blockers

None.

### Major issues

None. Statements 1–7 are true as stated.

### Minor issues, with replacement text

1. **Entropy and local filters** (after Statement 5). "Its extension of degree two, $\|\psi\|^2S(\psi)$, is not rescaled by a constant under a local filter" is false for a local unitary, or a multiple of one, which rescales it by a constant. Replace the sentence by: "Its extension of degree two, $\|\psi\|^2S(\psi)$, is in general not rescaled by a constant under a local filter. For $\operatorname{diag}(2,1)\otimes I$ with $S$ in bits the factor is $\tfrac52h_2(\tfrac45)\approx1.80$ at $(|00\rangle+|11\rangle)/\sqrt2$ and $\tfrac85/h_2(\tfrac15)\approx2.22$ at $(|00\rangle+2|11\rangle)/\sqrt5$, where $h_2$ is the binary entropy."
2. **Order of push and reflection** (Statement 2, QED step). The proof reaches $F=K_S\circ\tau\circ K_W$, with $\tau$ the reflection $n_y\to-n_y$ in the middle. The statement puts it last. After "If $\det O=-1$, then $O$ followed by $n_y\to-n_y$ is a rotation." insert: "Write $\tau$ for this reflection, $\rho\mapsto\bar\rho$. Then $O=\tau K_W$ for a unitary $W$. Since $\overline{A\rho A^\dagger}=\bar A\bar\rho\bar A^\dagger$, $K_S\tau=\tau K_{\bar S}$, so $F=\tau K_{\bar SW}$, a push followed by the reflection."
3. **$V'$ in Statement 6(c).** [H3]{.usehyp} sets $V'=KV$, while (c) starts from two planes and finds the filter. Replace "Suppose $V$ and $V'$ each have exactly two product points. A logical matrix $L$ (any invertible $2\times2$ matrix) multiplies" by "Here let $V$ and $V'$ be any two planes with exactly two product points each, with logical bases $U,U'$, and let $L$ be any invertible $2\times2$ matrix. It multiplies".
4. **Hadamard** (after Statement 7). "is a push that rescales nothing" can be read as "keeps every cost". Replace by "is a push that does not rescale concurrence".
5. **The first item of "Not claimed" can be settled** (optional; the present text is true but weaker than need be). Replace its first two sentences by: "Statement 6(c) also holds when $V$ and $V'$ each have exactly one product point. Let $a\otimes b$ be the product point of $V$, and complete $a$ and $b$ to bases $a,a'$ and $b,b'$. Then $V$ is spanned by $a\otimes b$ and some $w=\beta\,a\otimes b'+\gamma\,a'\otimes b+\alpha\,a'\otimes b'$. In these bases the coefficient matrix of $s\,a\otimes b+t\,w$ has determinant $\alpha st-\beta\gamma t^2$, so a double root at $t=0$ means $\alpha=0$ and $\beta\gamma\ne0$. Rescaling $a'$ and $b'$ gives $w=a\otimes b'+a'\otimes b$. So an invertible local filter carries span$\{|00\rangle,|01\rangle+|10\rangle\}$ onto $V$, and another carries it onto $V'$. On that plane upper triangular $A,B$ with $a_{11}b_{22}=a_{22}b_{11}$ give every invertible upper triangular logical matrix, and these are all the logical matrices that fix its product point." This was checked on 200 random pairs of such planes (error $2.3\times10^{-14}$). The final sentence of that section stays.

### Round-1 findings

- **Major 1 (laws without atoms): resolved.** The weighted image is defined on test functions and on events. $h=1$, the coordinates and $f$ give mass, mean and cost. $t_{A^{-1}}(K_A(P))\,t_A(P)=1$ gives the inverse.
- **Major 2 (equal cost almost surely, zero cost): resolved.** The weight is positive and bounded, so null sets correspond, and $c_0=0$ is kept. Both examples are right.
- **Major 3 (push and domain checks): resolved.** Scale, finiteness, the boundary refusal and the southern chart are in the code and in its regression tests.
- **Major 4 (small form against all products): resolved.** The code separates nonzero, exactly zero and undecided, and the three cases are tested. Statement 6(a) gives multiplicities only for $q_V\not\equiv0$.
- **Minors: all applied.** The circle bullets are correct, including $K_A^2=K_{\operatorname{diag}(4,1)}$ for $A=\operatorname{diag}(2,-1)$ and the restriction to real laws.

### Attacks named in the brief

- **Singular matrix.** Excluded by [H1]{.usehyp}, and needed: for $A=|0\rangle\langle0|$ the trace $t_A$ vanishes at the south pole and every other state goes to the north pole. No statement uses a singular $A$, and `push` refuses one.
- **Matrix of determinant other than one.** $K_A$ does not change under $A\to\lambda A$, while $t_A$, $\kappa$ and $R_{A\cdot f}$ each gain $|\lambda|^2$, so every displayed identity is consistent. The constant in Statements 6 and 7 is the determinant's modulus, as it should be.
- **Local filtering.** $KU=U'L$ with $V'=KV$. The filter is a push from the sphere of $V$ to the sphere of $KV$, not a map of one ball, and it is one ball only when $KV=V$. Statement 6 says this correctly, and so does [qb-setup]{.node}, "What carries over".

### The two standards

**Elementary.** The distance, the sheet and orientation are given by formulas. The group names are asides. **From the Book.** The boxed list identity is the natural form and its proof is one line. With minor 5, Statement 6(c) covers every plane that is not made of products only.

### Checked

- Every step by hand. For Statement 1 the chart map and the chord weight; for Statement 3 $\tanh s=|\mathbf r|$; for Statement 7 the trace formula.
- Independent script, no project imports: `nice -n 10 bin/light -- .venv/bin/python -B scratch/review-qb-r2/symm_check.py` (seed 777). 300 random complex $A$, with scales from $10^{-3}$ to $10^3$: chord weight to $3.4\times10^{-16}$, chart to $5.6\times10^{-15}$, distance to a relative $5.7\times10^{-14}$. The numerical Jacobian determinant agrees with $|\det A|^4/t_A^4>0$, a direct check of orientation. Statement 3 to $2.7\times10^{-15}$. Statement 4 by two linear programmes on corresponding 3000-point sets, for a non-polynomial cost and 10 matrices with $|\det A|\ne1$, to a relative $3.8\times10^{-14}$. Statement 6(a) to $1.8\times10^{-14}$ and (b), with Wootters' formula, to $2.3\times10^{-8}$ (square roots of near-zero eigenvalues) on 100 random planes and filters. Statement 6(c), both orders of the product points, with $A$ and $B$ recovered by factorising, to $9.6\times10^{-14}$. Statement 7 against a linear programme to $9.5\times10^{-13}$. The heights $3/5$ and $0.4344$ of the uniform law.
- `scratch/review-qb-r2/extra_check.py` (seed 99) gives the numbers of minors 1 and 5.
- `test/qubit/symmetry`: 9 passed. The author's `check.py`, rerun in full with only its output path changed, reproduces `runs/qubit/qb-symmetry/check.json` in every field except the commit. The numbers quoted in the node match the file, among them $1.1\times10^{-13}$, $0.29$, $9.1\times10^{-9}$, $0.0068$, $7.1\times10^{-28}$ and $3.4\times10^{-15}$.
- Read locally: Loustau, Theorems 8.28, 8.34, 8.36, Proposition 8.31 with Eq. (8.6), Corollary 9.46 and the identification after it; Verstraete, Dehaene and De Moor, Theorems 1 and 2, Eq. (2) and the line before it; Uhlmann (1999), Eqs. (2), (10), (11), (14), (45)–(52); Wootters, Eqs. (9)–(10). All are cited correctly.
