# Review of qb-hull — round 1
Reviewer: Claude Opus 5.6, the author's own model in a fresh session. So the node stays `draft`, and agreement below counts for little unless it says how it was reached.

Verdict: FIX NEEDED

**No numbered statement was found false.** One sentence of the text is false (Major 1). One question the node calls open is settled by its own steps plus a theorem it already cites (Major 2). The table of random costs misses most of the curves it speaks about (Major 3). All three have replacement text below.

## Map of what was checked

| Statement | Old or new | How it was checked here | Result |
|---|---|---|---|
| 1(a) | Old (Oberman–Silvestre Thm 3.2(4); Uhlmann Prop. 3.6, 3.6.a; both opened) | Re-derived | Holds |
| 1(b) | New as stated, elementary | Re-derived; the counterexample `abs(z)` by hand | Holds. Only the first derivative is needed for "no shared corner" (Minor 8) |
| 2 and its table | Standard construction | Re-derived, every row by hand | Holds |
| 3, bound | Method old. Fulton §5.3 Cor. 1 and §5.4 Thm 2 opened and quoted correctly | Each step re-derived: both multiplicities at infinity, factors, signs, superadditivity | Holds, but is not sharp for `k >= 5` (Major 2) |
| 3, curve plus isolated points | – | Re-derived: 1 further point for `k=3`, 2 for `k=4` | Holds |
| 3, attained for `k=2,3,4` | – | `k=2` by hand. `k=3` and `k=4` by an own exact factorisation | Holds |
| 4(a), 4(b) | Picture old (Lohmayer et al.), cost new | Every formula re-derived; planes under `f_a` for `a=0, 0.3, 0.7, 0.95` on 400000 points (numerical) | Holds |
| 4(c) | New | Axis form exact; tangency by the exact factorisation of the squared condition and by its sign; bounds on the second derivative by hand; plane on 400000 points (numerical) | Holds |
| 5(a) | New here, standard counting | Re-derived in full, `D=2`, `D=3`, `D>=4`; ranks (numerical) | Holds |
| 5(b) | New here | Re-derived; the 12 conditions have rank 12 in degree 5 in 100 of 100 random cases (numerical) | Holds |
| 6(a)–(d) | (a) a standard derivative of a minimum, rest new here | Re-derived, including the step `m_i/eps` in (d) | Holds |
| "At least seven tetrahedra" | New | Rank ten by own arithmetic modulo a prime; the count `10-3` re-derived | Holds |
| 7 | Tool old (Curry–Ghrist–Robinson Lemma 4.1, Thm 4.5, opened); use perhaps a case of Sedykh, unread | Re-derived; own count on the author's 72 random costs by another method (numerical) | Holds under its stated assumption |
| Full generic picture | Sketch | Own argument for part of it, for degree at least 5 (offered below) | Is called a sketch |
| Circle table | – | Compared with rb-shape 1, 2, 3, 5, 8, 9 and rb-toeplitz 1 | Agrees; one row missing (Minor 4) |

## Blockers

None.

## Major issues

**1. A false sentence after Statement 5.** "If $f$ depends on $z$ only, every contact set is a union of latitudes and poles." Take $f=-z^2$. The plane $2\mathbf a\cdot(x,y)-|\mathbf a|^2-1$ with $|\mathbf a|<1$ has gap $(x-a_1)^2+(y-a_2)^2$, so it touches at two points, $(a_1,a_2,\pm\sqrt{1-|\mathbf a|^2})$. The node uses exactly these planes after Statement 7. The sentence is true for a convex function of $z$ and planes in $\mathcal T$, which is all the example of the entropy needs. Replace the two sentences from "If $f$ depends" to "(… Statement 2)." by:

> Let $f=\phi(z)$ with $\phi$ convex and $f$ as in [H2]{.usehyp}. The tangent line of $\phi$ at $s$, $|s|<1$, is a plane under $f$ that touches along the whole latitude $z=s$. So the contact set of every plane in $\mathcal T$ is a union of latitudes and poles, and if $\phi$ is strictly convex every interior state has the laws on its own latitude as its optimal laws. Convexity matters: for $f=-z^2$ the planes touch at two points. The entropy of a rank-two state whose support has a single product state is a convex function of the height along one axis, and there the optimal laws are those on a latitude ([qb-formation]{.node}, Statement 2).

**2. "We do not know whether $\nu(k)$ is attained for $k\ge5$" is settled: it is not.** Every way to reach the bound is excluded.

- A pair $H,H^\sigma$ of degrees $(n,1)$ with $n\ge2$ is $\eta q(\zeta)-p(\zeta)$, with $p,q$ coprime because $H$ does not factor, and $\deg q=n$. Its zeros on the sphere solve $\bar\zeta=p/q$, so Khavinson–Neumann, Theorem 1 (opened; hypothesis: coprime, degree above one) gives at most $5n-5$. With $j=n+1\ge5$ this is $5j-10\le(j-1)^2$, since $j^2-7j+11\ge1$.
- A pair with $b,c\ge2$ and $j=b+c$ has at most $j^2-2bc\le j^2-4(j-2)\le(j-1)^2$ zeros for $j\ge4$.
- A real factor has at most $(j-1)^2$.
- Two or more groups of factors of total degrees $i,j$ have at most $\nu(i)+\nu(j)=\nu(i+j)-(2ij-2)\le(i+j-1)^2$ zeros once $i+j\ge3$.

So a finite contact set has at most $(k-1)^2$ points for $k\ge5$. A script confirms the arithmetic for $5\le k<200$. This is the strongest statement I can prove; whether $(k-1)^2$ is attained is open. Replacements:

- After Statement 3, for "We do not know whether $\nu(k)$ is attained for $k\ge5$.":

> For $k\ge5$ the bound $\nu(k)$ is not attained, and a finite contact set has at most $(k-1)^2$ points. A pair of degrees $(n,1)$, $n\ge2$, has at most $5n-5$ zeros on the sphere (Khavinson and Neumann, Theorem 1, for $\bar\zeta=p(\zeta)/q(\zeta)$). With $j=n+1\ge5$ this is $5j-10\le(j-1)^2$. A pair with $b,c\ge2$ has at most $j^2-2bc\le(j-1)^2$ for $j=b+c$, a real factor has at most $(j-1)^2$, and several factors together have at most $\nu(k)-(2ij-2)\le(k-1)^2$, where $i+j=k\ge3$ splits the degree between them. We do not know whether $(k-1)^2$ is attained.

- In "Zeros", for "so $\nu(k)$, $k\ge5$, cannot be reached by a pair of degrees $(k-1,1)$": "and this is why $\nu(k)$ is not attained for $k\ge5$ (after Statement 3)".
- In "On the circle", for "attained for $k\le4$, and open beyond": "attained for $k\le4$ and not beyond, where the best bound we have is $(k-1)^2$".
- In "Is this the natural form?", for "The bound $\nu(k)$ is probably not the final form for $k\ge5$.": "For $k\ge5$ the bound $\nu(k)$ is not sharp, and we do not know the sharp one."
- In `reviews/qb-hull-response.md`, "Open", first item: the same correction.

**3. The survey of random costs misses most curves of triangles, so "ends joined in pairs, in all 48" is evidence for much less than it seems.** I found the one-point contacts of the same 72 costs by a method that follows no curve (below). The numbers of tetrahedra agree in all 72. The ends do not:

| Degree | Costs | Tetrahedra agree | Ends agree | No tetrahedron | Of these, with ends the survey reports as 0 |
|---|---|---|---|---|---|
| 3 | 48 | 48 | 23 | 30 | 25 |
| 4 | 24 | 24 | 13 | 10 | 10 |

Quartic seed 22 has a tetrahedron and 6 ends where the survey has 4. A second check, the sampled hull, finds triangles in all six costs I tried with missed ends (cubics 2, 3, 7, 46, quartics 2, 22) and none in the five cubics with no ends (6, 10, 30, 42, 44). So a curve of triangles that touches no tetrahedron is the rule and not an exception that "happened once". The number of ends I find is even in all 72 costs and is twice the number of arcs of one-point contacts, as Statement 7 requires. All of this is numerical. Repair: head the last column "Ends found, joined in pairs", and replace the paragraph "A tetrahedron with two corners closer …" up to "… lower counts." by:

> A tetrahedron with two corners closer than about 0.4 is missed unless a curve of triangles leads to it, so the numbers of tetrahedra are lower counts. A curve of triangles that touches no tetrahedron is found only when a curve of one-point contacts leads to it, and most are missed. The reviewer searched the same costs for one-point contacts directly, without following curves (`reviews/qb-hull.md`, numerical). The numbers of tetrahedra agreed for every cost. But 25 of the 30 cubics and all 10 quartics without a tetrahedron had such curves of triangles, and so did one quartic with a tetrahedron (seed 22). The last column therefore speaks only of the ends that this code found.

## Minor issues and nits

1. **Opening.** "Then the floor touches at two, three or four points" forgets the floors that touch once, which form whole curves in $\mathcal T$, and does not say which costs. Replace "For almost every cost these are accidents. Then the floor touches at two, three or four points, and" by "For almost every polynomial cost these accidents do not happen. Then the floor touches at no more than four points, four of them never in one plane, and".

2. **Statement 7, last display.** The assumption on arcs is only a sketch in the node, which says so 100 lines earlier but not here. Add after the statement: "That the sets $\mathcal T_1$ and $\mathcal T_3$ have this form for almost every cost is part of the sketch after Statement 5." Or prove it for degree at least 5 with the text offered below.

3. **What the count says.** Granted the picture of arcs, $a_3=a_1+2v_4$ is a count of ends: a tetrahedron has four faces and an arc two ends, so $2a_3=4v_4+2a_1$. It does not feel the sphere. The global content is the other equation, $\chi(\mathcal T_2)=1+a_1+a_3-v_4=1+2a_1+v_4$. Add this after Statement 7. In "Is this the natural form?", "It explains why the circle has a tree and the sphere has none" claims too much, since $\chi(\mathcal T)=1$ in both cases. Replace it by "On the circle it gives back the count of the tree."

4. **Circle table.** Statements 5(b) and 6(c) have no row. Add:

> | Statement 5(b) | Stronger: for almost every trigonometric polynomial of degree at most $D$, $D\ge4$, all contacts in sets of two or more points are nondegenerate, by $6$ equations against $5$ unknowns for a pair. |
> | Statement 6(c) | True with the same proof for $k\le3$, with dimension $3-k$: a triangle survives a small change, and chords form curves. |

5. "(For $k=2$ there are none, by Statement 3.)" needs "for a cost that is not affine": for an affine cost the ball is one solid.

6. **`depends`.** [rb-beyond]{.node}, Statement 1, is listed and never used. [qb-formation]{.node}, Statement 2, is used and not listed.

7. **Ranestad and Sturmfels.** The planes that touch the graph of $z^2$ along circles come from Statement 1 and the table, not from Statement 6(b). Replace "violates that assumption, by Statement 6(b) in the most interesting way" by "violates that assumption: each plane $2sz-s^2$ touches it along a circle".

8. **Statement 1(b)** needs less than H2 for its last sentence. If $f$ is only differentiable, two planes under $f$ through a common contact differ by a multiple of $1-\mathbf p\cdot\mathbf n$, so the lower one has no second contact. This justifies "It holds for differentiable costs" in Prior work, which is not proved in the node. Add one sentence.

9. **A shorter $g_5$.** $(1+|\zeta|^2)^3g_5=4|\zeta^2-\bar\zeta|^2$. The zeros are $0$, the three cube roots of $1$ and the south pole. This shows the pair of degrees $(2,1)$ of the proof and is worth one line.

10. Statement 6(c): say that $v$ satisfies H2.

## Offered, not required: the arcs of Statement 7 for almost every cost of degree at least 5

This is my own argument. **Nobody has reviewed it.** If it is taken, the next reader must check it.

> Let $D\ge5$. For almost every $f\in\mathcal P_D$, $\mathcal T_4$ is finite and $\mathcal T_3$ and $\mathcal T_1$ are finite unions of open arcs and closed curves. So $a_3=a_1+2v_4$.
>
> *$\mathcal T_3$.* By 5(b) its contacts are nondegenerate. By 6(c) with $v=0$, and because the contacts of a nearby plane lie near the old ones, $\mathcal T_3$ is near each of its points a smooth curve. It is described by polynomials, so it has finitely many components.
>
> *$\mathcal T_1$.* Let $\mathbf p$ be the only contact of $\ell_{\mathbf p}$. If the gap had a positive second derivative in every direction at $\mathbf p$, a slightly smaller $u$ would still give a plane under $f$. So it vanishes in a direction $\mathbf u$, and with it the third derivative along $\mathbf u$. These are $6$ equations, affine in $f$, for $7$ unknowns ($\mathbf p$, $\mathbf u$, $\ell$). For almost every $f$ their solutions form a smooth curve (Sard's theorem). Three further things happen for almost no $f$, by step ⟨1⟩2 of Statement 5. (i) The whole second derivative vanishes: then all third derivatives do, $10$ equations for $6$ unknowns. (ii) With coordinates $s$ along $\mathbf u$ and $y$ across it, and gap $Ay^2+cs^2y+ds^4+\dots$, $A>0$, the least value over $y$ has no $s^4$ term. Put $y=\alpha s^2$ with $2A\alpha+c=0$. Then $A\alpha^2+c\alpha+d=0$, and the $s^5$ term along this curve vanishes too, since the gap is nonnegative. For fixed $\alpha$ these are $3$ more equations affine in $f$, $9$ for $8$ unknowns, and degree $5$ prescribes all derivatives up to order five. So the $s^4$ term is positive, solutions near a point of $\mathcal T_1$ again give planes under $f$ with one contact, and $\mathcal T_1$ corresponds one to one to a relatively open part of the curve.

## The two standards

*Elementary.* Contact set, multiplicity, Euler number and nondegenerate contact are defined on the spot. The implicit function theorem and Carathéodory's theorem are used by name. That is acceptable here.

*From the Book.* Statements 1, 5 and 6(b) are the natural ones. Statement 3 would be better with the bound $(k-1)^2$ for $k\ge5$ in the statement itself. Statement 7 reads better with the second equation of Minor 3 beside the first.

## The questions of the task, answered

- *Statement 5: "almost every" where, and for all states at once?* In the $(D+1)^2$ coefficients. The exceptional set is the set of $p$ for which **some** plane has a dependent contact set. The plane, the points and the circle are among the unknowns of the count, so the set has volume zero once, for all states together. Costs with a contact set in a circle or a plane are not avoided by the argument. They are what it counts: any set that is not affinely independent, infinite ones included, contains four points on a circle or five points not all on one, and each of these gives one equation more than unknowns. In degree 3 interpolation fails for four points on a circle, and the separate argument through Statement 3 is correct ($12$ and $15$ parameters in dimension $16$).
- *Statement 7: are the pairings proved?* The displayed identities need only finite contact sets, which holds for almost every cost by 5(a). The last line needs the arcs, a sketch in the node. The map need not be continuous for Theorem 4.5: the paper says so in its §3.
- *Sedykh.* Still unread, by me too. The node says plainly that Statement 7 may be known.
- *Sketch and open.* The generic picture is called a sketch where it is stated. See Minor 2 for the one place that needs the word again. For `k >= 5` see Major 2.

## Checked

Scripts in `scratch/review-qb-hull/`, nothing imported from `src/` or `test/`. Run each with `nice -n 10 bin/light -- .venv/bin/python scratch/review-qb-hull/<name>`.

- `exact_check.py` (exact, except the two decimal values it prints). $(1+\zeta\eta)^3g_5=4(\zeta^2-\eta)(\eta^2-\zeta)$. $(1+\zeta\eta)^4g_{10}=\frac1{64}HH^\sigma$ with $H=8\zeta^3\eta-3\eta-8\zeta^2$. The ten zeros are distinct modulo $1031$, where $13$ and $3$ are squares; $g_{10}$ vanishes at all of them; the matrix of 25 monomials has rank $10$ there. A rank modulo a prime is at most the true rank, so the true rank is ten. The author computed it in the number field, so the routes differ. The axis form of $-xyz$ has difference $0$. The squared tangency condition is $(t+1)(3t-1)(36t^2+12t-23)$. The bounds of Major 2 for $k<200$.
- `planes_check.py` (numerical, seed 1). Planes of 4(b) and 4(c) on 400000 points: least gap positive, small only near the stated corners. The two contacts of Major 1. Ranks for values and gradients in degree 4: five points 15, four on a circle 12, five on a circle 14 (300 random sets each; points on a circle kept apart, because with nearly equal points the numerical rank dropped in a first run). Rank 15 of $(\ell,H)\mapsto\ell+|H|^2$ in dimension 16 (50 of 50).
- `count.py 3 0 48`, `count.py 4 0 24` (numerical; outputs `count3.out`, `count4.out`). Mesh of 12000 points; crossings of the third derivative along the softest direction, refined by bisection; the plane tested on 20000 points. The coefficients follow the author's recipe. Tetrahedra from the hull of 5000 points and an own Newton iteration. An arc shorter than the mesh would be missed.
- `triangles.py` (numerical): facets of the sampled hull with three separated clusters of corners.
- Numbers compared with `runs/qubit/hull/`: shares 0.078, 0.187, 0.175, 0.123; histograms 30, 18 and 10, 11, 2, 1; cuts of the ten points 8 to 17 with 13 most frequent (1212); cube 86 and 3914; five points 502 and 498; largest 15 in 12 costs. All agree.
- Sources opened at the cited place: Fulton, Curry et al., Khavinson–Neumann, Oberman–Silvestre, Uhlmann, Osborne, Ranestad–Sturmfels, Ghomi, Osterloh 2025, Lohmayer et al. What the node says of them is right, except Minor 7.
- `reviews/qb-hull-response.md` was read after the judgement above. Its first open item is Major 2.

**Not checked.** The 22 tests were not repeated. Sedykh's papers. The argument in Osterloh 2025 on zero-state locking (the node uses nothing from it). Osterloh, arXiv:1609.08537, only by a search for its Fig. 1; Osterloh, Siewert and Uhlmann, arXiv:0710.5909, not opened.

**For the next reader, from another provider.** Most worth a second pair of eyes: Statement 3, steps 2 to 4; Statement 5, step 4; Statement 6(d), step 5; Major 2; and the offered argument, if it is taken.
