# Review of bk-vertices — round 1
Reviewer: Claude Opus 5.6, fresh thread
Verdict: ACCEPT

All four statements and the lemma are correct, and I found no gap in a proof. What remains is wording, two omissions in the prior work, and length. Items 1 to 4 are false or misleading sentences outside the proofs. They must be fixed, but each fix is one or two sentences and needs no second review.

## Blockers

None.

## Major issues

None.

## Minor issues and nits

To be fixed:

1. **Opening paragraph (line 9): a false sentence.** "Between two neighbouring touching points the third derivative of the cost has to turn from minus to plus." This holds for $f'''+f'$, not for $f'''$. Example: $f=\cos2\theta-20\cos\theta$. The plane $-1-20\operatorname{Re}p$ has the two contacts $\pm\pi/2$. Between them $f'''=\sin\theta\,(16\cos\theta-20)$ is first positive and then negative. Write "the third derivative plus the first". The next sentence, "This alone gives the chords of the entropy", is also too strong: step ⟨1⟩1 to ⟨1⟩3 of Statement 3 give two contacts and uniqueness, and the direction of the chords needs the reflection, as line 485 says.

2. **Prior work, Statement 4: a closer source in `refs/` is missing.** Audenaert, Verstraete and De Moor, arXiv:quant-ph/0006128 (`refs/audenaert-2000-variational-eof-quant-ph-0006128`), Section E, "The 2 × 2 case". Their Theorem 1 (Thompson) gives the possible moduli of the diagonal of a complex symmetric matrix with given singular values. Their Theorem 2 derives the two-qubit formula from it and says that the least number of states is the rank $R$, except when $R=3$ and $\sigma_1<\sigma_2+\sigma_3$, where it is 4. The text after it uses $\operatorname{Diag}(1,i,\dots,i)$ and the trace to get equal concurrences, which is the route of step ⟨1⟩7. Name it. Also name Wootters' Eq. (14) for $y_1=w_1$, $y_k=iw_k$.

3. **Statement 4(b) should say what happens to the number $r$ when $\kappa=0$.** The condition $\kappa>0$ is not only a convenience of the proof. For $T=I$, $\rho=I/3$, $d=3$, the sticks are $\frac13,\frac13,\frac13$ and $\kappa=0$, but three states cannot all have cost zero: a symmetric unitary $3\times3$ matrix with zero diagonal does not exist, since the product of its first two rows has the single term $b\bar c$, and $b=0$ or $c=0$ leads to a contradiction with the unit rows. Numerically the least mean cost with three states is 0.3333, and with four it is 0. One sentence with this example is enough.

4. **"A point in Uhlmann's text" (line 463).** I read arXiv:quant-ph/9909060, Sections IV and V. The observation is right. The vectors $\sqrt\rho\,\varphi_k$ of Eq. (26) have equal $|\langle\phi,\Theta\phi\rangle|$ and in general different lengths, so the values on the normalised states differ. The same holds after Eq. (60) of the 2010 review, so also for the word "flat" in its Propositions 4.1 and 4.2. But the description is not exact:
   - The claim about the states of the optimal preparation is in the sentence *before* Corollary 4 ("Within the pure states belonging to one of the optimal decompositions of the preceding section the values $g(\pi)$ remain constant").
   - Corollary 4 itself says that concurrence and fidelity allow a convex foliation with constant value on every leaf.
   - "The corollary itself is true, by (b)" therefore claims too much. Statement 4(b) covers the concurrence only, and gives through every state a convex hull of pure states on which the roof is constant. It says nothing about the $\Theta$-fidelity, and nothing about leaves being disjoint, if that is meant. Say: "For the concurrence, (b) gives a preparation of every state by states of equal concurrence."

5. **What the node adds to Statement 2 (line 459).** "What this node adds is the treatment of arcs of contact and of points with infinite $f''$." Against `rb-shape` this is true. Against Ghomi it is not, for the arcs: his rank counts connected components of the contact set, so arcs are included in Lemma 2.2 and Corollary 2.4. Points with $f''=+\infty$ seem to be covered as well: there the radius of curvature of $O$ is infinite, the curvature is zero and continuous, and Eq. (7) counts extrema of the curvature. The entropy is of this kind. Say "adds to `rb-shape`". Only $f''=-\infty$, where no oval with this support function exists, is outside his setting.

6. **Osserman.** The circle theorem Ghomi cites from Osserman (1985) is, as far as I remember it, close to Statement 2(b): a circumscribed circle that touches in $n$ parts forces $2n$ vertices. I have not read the paper here. The node says honestly that it has not opened it. If it can be had, read it and name it beside (b).

Nits:

7. [H2] is a hypothesis that no statement assumes. Statement 1 uses only the inequality. Make it a definition in the text.
8. Line 462, "with the same signs (rows of a Hadamard matrix)": the node uses all $2^n$ sign vectors, Uhlmann uses the $m$ rows of one Hadamard matrix, $m<2n$ for $n>1$. The idea is the same, the preparation is not. His lower bound stands after Eq. (26), not in (20)–(26).
9. Line 347, "(c) is Eq. (2.22) of Caves, Fuchs and Rungta": they have $T=\sigma_y\otimes\sigma_y$. Their argument works for every real symmetric $T$, but the equation is that case.
10. Step ⟨1⟩6 of Statement 4 is a standard fact of matrix theory (a real symmetric matrix of trace zero has zero diagonal in some orthonormal basis). Say so in passing.
11. Statement 1(b), last step: with $a<0$, "which suffices" could add that then equality holds by step ⟨1⟩1.
12. The scripts behind "Checked how" lie in `scratch/`, which is untracked. A reader of the repository cannot run them. Move them to `src/bk-vertices/` or drop the commands.

## The two standards

**Elementary.** Support function, oval, inradius, contact, sign change and stick are defined where they are used. "Radius of curvature" in the paragraph "The name", and "osculating" in the prior work, are not. Neither is used in a proof. A half sentence would do for the first. The sentences are plain and flat.

**From the Book.** The statements are the natural ones. The disc picture, 2(a), and the use of one trace in step ⟨1⟩7 are good. The node was asked to be short and has about 500 lines. What can go without loss:

- **Steps ⟨1⟩4 and ⟨1⟩5 of Statement 1 (about 25 lines) have a proof of about five lines**, with the formula already in [H2]. Averaging $f_K$ over small rotations with a smooth nonnegative weight keeps the inequality (eq-three), because it is linear and holds at every $\theta$. So let first $f_K$ be smooth with $f_K+f_K''\ge0$. The point $p=f_K(\theta)p_\theta+f_K'(\theta)\,ip_\theta$ has $p\cdot p_\theta=f_K(\theta)$, and for $0\le s\le\pi$
  $$f_K(\theta+s)-p\cdot p_{\theta+s}=\int_0^s\sin(s-u)\,(f_K+f_K'')(\theta+u)\,du\ge0,$$
  and likewise for $-s$. So $p\in O$. In general take these points for the averaged functions. They are bounded, since $|p|$ is at most the maximum of the function, and a limit point lies in $O$ and has $p\cdot p_\theta=f_K(\theta)$.
- The lemma repeats the argument of `rf-duality`, Statement 3, for real rays. It can be stated with a proof of a few lines that points there.
- The section "Is this the natural form?" repeats the text on discs. Keep the paragraphs on four sign changes and on the entropy.
- The historical list under Statement 2 can be cut to Ghomi, Lemma 2.2, Corollary 2.4 and Eq. (7), with one line of names.
- The two paragraphs on $\cos2\theta$ (lines 160 and 252) and the numbers for the sticks are worth keeping.

## Checked

*Proofs, each step rebuilt by hand.*

- **Lemma**: separation with $\sigma>0$, the bound $|b|(1-|m|)\le\max f-h$, the limit.
- **Statement 1**: the constant in (a); both directions of (b), including $a<0$, the rim points, empty $O$, negative $f_K$, $\sin(s+t)<0$ and the opposite direction $\theta_0+\pi$. The equivalence of (eq-three) with $f+f''+K\ge0$ for two derivatives.
- **Statement 2**: the chart identity and its determinant; the turn from minus to plus with exceptional points inside the arc, with an exceptional point at a contact (only $+\infty$ is possible there, and $u''\ge0$ still holds at the end), with contact arcs, with infinitely many free arcs; exactly two contacts in (c) (two free arcs, so (b) applies); one free arc: its length is at most $\pi$, its ends are not in $E$, $u''=0$ there, and the four signs are $+,-,+,-$.
- **Statement 3**: the derivatives, the values at $0$ and $\pi$, at most two contacts, the vertical chord excluded, the formula, and agreement with `rb-closed`, Statement 3, and `rb-formation`, Statement 1 (bits against nats).
- **Statement 4**: all steps, with $n=r$ and $n>r$, $n=1$, $\kappa=0$, zero singular values, zero vectors among the $\psi_\epsilon$, no zero vector among the $z_j$, and the real case. The case of the phases when the sticks close needs at least two sticks, which holds there.
- The remark on costs with exactly four sign changes in the last section is correct: three contacts without a contact arc leave three free arcs and give six.
- The examples $\cos2\theta$, $\cos3\theta$, $\max(0,\cos\theta)^4$, $-|\sin\theta|$, $|\sin\theta|$, $T=X$ and $T=I$, by hand.

*Numerics.* My own scripts, floating point: `bin/light -- .venv/bin/python scratch/review-bk-vertices/circle.py` (seed 7) and `.../st.py` (seed 11). I reduced their sizes to finish in time. Outputs are beside them.

- 1(a): 60 costs (polynomials, sums of $|\sin|$, piecewise linear), 360 angles, $|m|<0.97$, the stated $K$: roof and best disc differ by at most $9\cdot10^{-13}$.
- 1(b): 12 costs, half of them with corners, the smallest $K$ on the grid: largest difference $3\cdot10^{-12}$ at four inner points and 12 rim points each. With $K$ smaller by 0.3 the equality failed at a rim point in 12 of 12.
- $-|\sin\theta|$ at $m=0.999$: 1.456 and 1.117 on this coarse grid. The exact left side is $1.5-\sqrt{1-0.999^2}=1.4553$, as in the node.
- Statement 2 with contact arcs: 51 free arcs made of smooth bumps on disjoint arcs, no failure, least number of changes 4.
- Statement 4(a): direct minimisation over preparations in six cases (rank 1, $T=0$, $T$ of rank 1, $n>r$, two generic) never went below $\kappa$. It reached $\kappa$ to the printed six digits in five. In the sixth it stopped at 0.99327 against $\kappa=0.99245$, which I read as an unfinished minimisation (the optimiser was cut short).
- 4(b) at $\kappa=0$ with $r$ states: sticks $(.4,.35,.25)$ give 0.200, which is $s_2+s_3-s_1$; $(.5,.3,.2)$ and $(.3,.3,.25,.15)$ give 0. This agrees with Audenaert et al.
- 4(c): 100 random real pairs, $d\le5$, residual below $10^{-15}$.
- Worked numbers: sticks 0.77697 and 0.17697, weights 0.6166 and 0.3834, costs 0.4865 and 0.7825, roof 0.32508 nats and 0.46900 bits. The step ⟨1⟩5 preparation has mean entropy 0.33094 nats, so it is indeed not optimal for the entropy.

*Sources read at the cited places*: Uhlmann 2000 (Eqs. (5)–(26), Corollaries 3 and 4, Section V); Uhlmann 2010 (Section 4.2); Wootters (Eqs. (9)–(24)); Caves, Fuchs, Rungta (Eqs. (2.15)–(2.24)); Ghomi (Section 2.1–2.2); Tabachnikov (Section 1); Petrunin and Zamora Barrera (Key lemma, Theorem 2); Audenaert et al. (Section E). The equation numbers and credits in the node are right, apart from items 4, 5, 8 and 9.

*Novelty of Statement 1.* One web search in general terms did not find a convex roof described as a largest inscribed disc. The node's wording is fair.

*Not checked*: the author's own scripts were read, not re-run. My numerics did not test Statement 2 with infinite $f''$; that case was checked in the proof only.
