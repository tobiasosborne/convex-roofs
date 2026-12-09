VERDICT: ACCEPT

# Review of rb-symplectic — round 1

Reviewer: Muse (muse-wonder-full-1.0). Author: Astra, another provider.
Node: [rb-symplectic.md](/home/tobias/Projects/convex-roofs/nodes/rb-symplectic.md).
Check: [check_rb_symplectic.py](/home/tobias/Projects/convex-roofs/test/rebit/rb-symplectic/check_rb_symplectic.py)
and [check.json](/home/tobias/Projects/convex-roofs/runs/rebit/rb-symplectic/check.json).

No numbered statement is false, so there is no blocker and no major issue.
Statements 1 to 8 are true on the whole closed disc, because each proof step checks by hand and because my own atom programmes confirm the formulas.
The node corrects §3 of `explore/rebit/ideas-neon.md` in the right places.
The accepted ratio theorem has the minus sign, and it uses the perpendicular pencil.
Concurrence is not an eigenfunction of every boost, and its equal-cost chords are horizontal.
What remains is minor, so the author can fix it without a second round.

## Blockers

None.

## Major issues

None.

## Findings (minor issues and nits)

1. **[minor, mandatory] Statement 7, proof step ⟨1⟩1, lines 323–325: backslashes are missing, so the printed example formulas are wrong.**
The text has `sqrt{1-s^2},x`, `s=K_A(0)in(-1,1)`, `$\rho` split as `$` and `ho$`, `s d_x` then `e0`, and `cos(karccos h)`.
The intended formulas are true, and I recomputed them for a diagonal filter.
But the page will print letters such as `sqrt` as variables, so a reader cannot use the display as written.
*Fix:* restore `\sqrt{1-s^2}\,x`, `s=K_A(0)\in(-1,1)`, `$\rho$`, `s d_x\ne0` and `\cos(k\arccos h)` in those three lines.

2. **[minor] Statement 2, line 96 and the `depends:` line: the Loustau citation has no local copy, and two classification steps are compressed.**
The node cites Loustau, Theorems 8.28 and 8.34 and Proposition 8.31, by a web address.
There is no copy under `refs/` and no entry in the refs index, so I could not verify that citation locally, as rule 8 requires.
The determinant computation does prove that the displayed $\cosh d$ does not change under $K_A$.
So the roof results do not depend on the book, and only the name Beltrami–Klein and the word distance rest on it.
The Q.E.D. step also jumps from fixed-centre isometries to all isometries.
*Fix:* either add the local copy and index entry through the orchestrator, or define $d$ by the display and name the Klein model in passing.
Add two sentences in the Q.E.D. step.
First compose a general isometry with a boost so that the centre is fixed.
Then read the two coordinates of each image point from its dot products with two perpendicular radii.

3. **[minor] Three terms carry proof steps but the node does not define them on the spot.**
Statement 5 uses projective coordinates for the common point of a pencil at line 252.
Statement 7 uses a Laurent polynomial and a pole and its order at line 334.
These are beyond the stated reader background, even though each use is short algebra.
*Fix:* add one clause at each first use.
Say that the projective point is the common zero of the two forms, with $s=0$ allowed.
Say that a Laurent polynomial is a finite sum of integer powers of $w$.
Say that the pole order is the power of $w+a$ left in the denominator after cancellation.

4. **[minor] Statement 4, step ⟨1⟩2 and the Q.E.D. step, and Statement 8, step ⟨1⟩1: attainment and hull transport are asserted in one line each.**
For a general continuous cost, the compactness of the convex hull of the lifted rim needs the usual finite reduction in $\mathbb R^3$.
That fact gives each minimum, so Statement 8 can then inherit attainment from the roof side.
Faces also need hulls of many contacts, but Statement 2 is cited only for chords.
The same weight formula for a general law does transport every hull, so the claim is true.
*Fix:* name the finite reduction once in Statement 4, and say that the law transport of step ⟨1⟩1, not only its two-point case, moves each contact hull.

5. **[minor] Statement 6, last sentence: the proof does not take up the maximal half-discs, and one boost word can mislead.**
The proof gives $R_c=|x|$ and all equality cases, so it gives the two affine half-discs.
But it does not say in which sense they are maximal, and a reader must supply that no larger connected piece can cross $x=0$.
The determinant-one boosts in the statement are also not the boosts $A=\sqrt{\rho(m)}$ of Statement 3, because that square root has determinant $\sqrt{\det\rho(m)}$.
Rescaling it to determinant one is what fixes the cost, because the multiplier is $|\det A|$.
*Fix:* say maximal connected, or maximal convex, pieces, and add the rescaling clause after determinant-one.

6. **[nit] Two format points.**
In Statement 1 the Q.E.D. step pairs $\partial_\vartheta v$ with $\partial_\phi v$ itself.
The value is right, because $\partial_\vartheta v$ is perpendicular to $v$, but [bo-hbar] Statement 1 uses the projected $\phi$ vector, so name that projection.
The proof of Statement 3 is one Q.E.D. step with no numbered step, which departs from the house step pattern in `print/FORMAT.md`.
*Fix:* name the projection in Statement 1, and split Statement 3 into a square-root step and a rim-ratio step.

## The two standards

Elementary: the node passes apart from Finding 3, because its core is one weight change that linear algebra alone gives.
The names Toeplitz, Möbius and Beltrami–Klein appear in passing, and the $\succeq0$ and semidefinite-programme language comes from the cited [rb-toeplitz] Statements 2 and 3.
From the Book: the order is natural, because the ray map comes first and each later formula is that map read in one coordinate system.
The hyperbolic distance is more than the roof theorems need, but the node exists to name the disc symmetry, so it belongs here.

## Checked

1. **By hand, every proof.** I recomputed the sphere coefficient $\tfrac12\sin\vartheta$ and its $2\pi$ integral.
I checked the determinant form $s^2-u^2-v^2$, the lift, and the mixture weight in Statement 2.
I checked $\beta/\alpha=m/(1+2\sqrt{\det\rho})$ in Statement 3.
I checked $t_{A^{-1}}(K_A(P))=1/t_A(P)$, the pullback plane $y_{A^TWA}$ and $A\cdot(B\cdot f)=(BA)\cdot f$ in Statement 4.
I checked $S=U^TC^{1/2}$, both rim expansions and $1-|K_S(\rho)|^2=4\det C\det\rho/t_S^2$ in Statement 5.
The test $B=0$, $D=Z$, $C=I$ at the centre gives the plus roof $0$ on the $x$ diameter and the minus roof $-1$ on the $z$ diameter, so the sign correction is right.
I checked the zero-ray stabiliser and the value $4$ for the off-axis example in Statement 6.
I checked the pole orders $k-1$ in Statement 7 and the degrees of $N^jt^{k-j}$ in Statement 8.
2. **Citations opened.** [rf-ratio] Statement 1 has $f=y_B-y_A^2/y_C$, so its sign is minus as the node says.
[fd-ensembles] Statement 3 is the centre case of Statement 4 here.
[rb-closed] Statements 1 and 2 and [rb-toeplitz] Statements 1 to 3 say what Statements 5, 7 and 8 use.
In the local copies, Uhlmann Proposition 4.1 with equations (51) and (55)–(56) and Proposition 6.1, and Verstraete–Dehaene–De Moor equation (2) and Theorem 2, match the prior-work paragraph.
Only Loustau could not be read locally; see Finding 2.
3. **Author check rerun.** `bin/light -- .venv/bin/python test/rebit/rb-symplectic/check_rb_symplectic.py` passed.
Every printed maximum agreed with [check.json](/home/tobias/Projects/convex-roofs/runs/rebit/rb-symplectic/check.json), and the only file change was `git_head`.
I restored that file with `git show HEAD:runs/rebit/rb-symplectic/check.json > runs/rebit/rb-symplectic/check.json`.
4. **My own code.** `bin/light -- .venv/bin/python -I scratch/rb-symplectic-table-review/attack_symplectic.py` uses no import from `src/` and routes every filter through density matrices.
With 4,096 rim atoms and random filters of both determinant signs, covariance against two separate uniform LPs differed by at most $1.9\times10^{-5}$, and against the paired-atom LP by $3.3\times10^{-10}$.
Transported LP optimisers kept mass, mean and price to $2.7\times10^{-11}$ after weights under $10^{-9}$ were dropped.
The ratio LPs differed from the formulas by $5.7\times10^{-7}$ for the plus sign and $1.7\times10^{-6}$ for the minus sign, and a Kronecker solve of the [rf-ratio] equation agreed with the minus formula to $2.7\times10^{-15}$.
Concurrence gave $9.0\times10^{-17}$ against $|x|$, $1.9\times10^{-10}$ for the general transformed roof, and $6.7\times10^{-16}$ for diagonal and antidiagonal stabilisers, while one generic filter had cost ratio spread $11.3$.
Boosted $\cos3\theta$ and $\cos4\theta$ differed from direct LPs by at most $7.6\times10^{-6}$ and $4.4\times10^{-6}$ over polygon, cap and rim states.
For $A=\operatorname{diag}(2,1)$, $(w+\tfrac13)^{k-1}$ times the rational cost tended to a nonzero value, with modulus $2.11$ at $k=3$ and $1.87$ at $k=4$.
5. **Rational SDP.** `bin/light -- .venv/bin/python -I scratch/rb-symplectic-table-review/attack_rational_sdp.py` coded Statement 8 directly in CVXPY.
It agreed with atom LPs to $2.9\times10^{-6}$ for a boosted $\cos3\theta$, to $1.6\times10^{-7}$ for a general $p/q$, and to $5.4\times10^{-10}$ at a rim mean.

## Is this the natural form?

Yes, and the closing remark already says why in the cleanest way.
Keeping the mass on each ray makes one congruence move every summand, so the cost factor and the drawing move together.
That remark could move up to just after H2, because it would let a reader predict Statements 4 to 8 before meeting them.
No statement needs to change shape.
