---
title: "Convex roofs on a circle"
subtitle: "The whole project on one rebit: pictures, programmes, certificates and bosons"
pagetitle: "Convex roofs, rebit paper"
version: "1.0"
date: "2026-12-09 (wave 4, paper v1)"
---

::: abstract
A *rebit* is a qubit with real amplitudes. Its states fill a disc, its pure states form the rim,
and a way of preparing a state by mixing pure states is a probability measure on the circle whose
average point is the state. Give every pure state a cost; the *convex roof* is the cost of the
cheapest preparation. On the circle everything about the roof can be drawn and most of it can be
proved in a few lines. The roof is the lower surface of the convex hull of a closed curve; the disc
is cut into chords and flat polygons with corners on the circle; for a cost of degree $k$ the roof
is one semidefinite programme of size $k+1$, whose dual certificate is a square $|q|^2$ that
vanishes exactly where the cheapest preparations put their weight; bosons see the same programme
with the condition "constant along diagonals" removed, and the difference is the whole gap between
a boson level and the roof; the entropy cost is the entanglement of formation of real two-qubit
states. We also describe every preparation of every mixed state by the same product of discs,
compare real and complex preparations, smooth and cool the problem, push the disc with its own
symmetry, and end with what carries over to the qubit sphere. Much of the single-particle story is
classical moment theory; we say where, and what the roof reading adds. Every statement is proved
here or cited to its node by number; statements whose node has not passed an independent review
are marked *not yet reviewed*.
:::

![One state $m=0.35+0.2i$ (ring), mixed three ways; on each disc $z$ is to the right and $x$ up. Left: from two pure states (dots) on a chord through $m$. Middle: from three. Right: from a continuous spread over the circle, drawn as a comb whose length is the density. The printed numbers are weights: they add up to 1 and their weighted mean is $m$. The roof asks which way of mixing is cheapest.](figures/ensembles.svg){#fig-ensembles}

## The question {#sec-intro}

A rebit state is a real $2\times2$ density matrix $\rho=(I+zZ+xX)/2$. We write it as one
complex number, its *Bloch number* $m=z+ix$, and draw it in the complex plane, $z$ to the right
and $x$ up. Positivity of $\rho$ is $|m|\le1$, so the states fill the closed unit disc. The pure
states $P(\theta)=(I+\cos\theta\,Z+\sin\theta\,X)/2$ project onto
$(\cos(\theta/2),\sin(\theta/2))^{T}$ and sit on the rim at $m=e^{i\theta}$.

A state can be prepared in many ways by mixing pure states (@fig-ensembles). A *preparation*, or
*ensemble*, of $\rho$ is a probability measure $\mu$ on the circle whose average point is $m$.
Give every pure state a real cost $f(\theta)$. The question of this paper is: which preparation is
cheapest, and what does it cost? The answer is the *convex roof*
$$
R_f(m)=\min_\mu\Bigl\{\int f\,d\mu\;:\;\int e^{i\theta}\,d\mu=m\Bigr\},
$$ {#eq-roof}
the minimum over probability measures $\mu$ on the circle.
Roofs are how entanglement measures, the quantum Fisher information and many other quantities are
defined for mixed states; the project behind this paper studies them for general quantum systems,
and the rebit is its house example: the smallest case in which every object can be drawn.

**Conventions.** These hold throughout, and are the rebit section of the project's dictionary.

::: {.hyp #H1}
A probability measure $\mu$ on the circle has *Fourier coefficients* (moments)
$c_\ell=\int e^{i\ell\theta}\,d\mu(\theta)$, so $c_0=1$ and $c_{-\ell}=\overline{c_\ell}$; it prepares
$\rho$ exactly when $c_1=m$. A real cost $f$ has coefficients
$\hat f_\ell=\frac1{2\pi}\int_0^{2\pi}f(\theta)e^{-i\ell\theta}\,d\theta$, so that
$f=\sum_\ell\hat f_\ell e^{i\ell\theta}$ and $\int f\,d\mu=\sum_\ell\hat f_\ell c_\ell$. A point of
the circle is also written $w=e^{i\theta}$. The cost has *degree* $k$ if $\hat f_\ell=0$ for
$|\ell|>k$; equivalently it is a polynomial of degree $k$ in $\cos\theta$ and $\sin\theta$, that
is, in the entries of $P(\theta)$. The letter $k$ is a degree, $\ell$ a frequency, $N$ a number of
bosons.
:::

**Five example costs** run through the paper, with the same short names as the data files in
`runs/rebit/`: the square $\cos^2\theta$ (`sq`), $\cos3\theta$ (`c3`), $\cos4\theta$ (`c4`), one
quartic with no symmetry (`q4`, its four coefficients are in @sec-shape-cubic), and the entropy of
a $Z$ measurement, $h_2\bigl((1+\cos\theta)/2\bigr)$ with $h_2$ the binary entropy in bits (`ent`).

**What is classical and what is new.** The statement that a list $(1,c_1,\dots,c_k)$ is the start
of the moment sequence of a measure exactly when a certain matrix is positive is the
Carathéodory–Toeplitz theorem; that a nonnegative trigonometric polynomial is a square is the
Fejér–Riesz lemma; the description of all measures by a sequence of points in discs is Verblunsky's
theorem; reading atoms off a kernel polynomial is Pisarenko's method. All of this is classical
moment theory, and we prove the first two on the page because the paper rests on them. What the
roof reading adds is the meaning of these objects for mixing a quantum state, the geometry of the
cut of the disc (how many flat pieces, where their corners are, how the chords move), the boson
picture in which the one condition "constant along the diagonals" is the whole difference between
a boson level and the roof, and the entanglement of formation as one example among others.

**How to read the status words.** Each statement below names the node of the project where it is
stated and proved in full ([rb-toeplitz]{.node}, …), with its statement number there. A node is
**accepted** when a reviewer from another model provider has accepted its proof; the status is
taken from the project's `dag.md`. A statement whose node is not accepted carries the words
*not yet reviewed*. Numerical checks are floating-point checks, never proofs, and every number in
the text names the file in `runs/rebit/` it comes from.

## Preparations are measures with a given first moment {#sec-setup}

Put weights on the rim of a circle. Their centre of mass is the state they prepare. Moving the
weights can leave the state exactly where it was; the roof asks for the cheapest arrangement.

::: {.lemma #lem-moment number="1" title="The first moment fixes the state"}
([rb-setup]{.node}, Statement 1; **accepted**.) Under [H1]{.usehyp}, the states fill $|m|\le1$, the
pure states are the rim points $e^{i\theta}$, and a probability measure $\mu$ on the circle averages
to $\rho$ exactly when $c_1=m$. At every $m$ some measure attains the minimum in @eq-roof, for every
continuous cost $f$; at a rim point the only preparation is the point mass there.
:::

::: proof
::: {.step #s1}
The distance from the centre decides the rank.

::: pf
With $z=\rho_{00}-\rho_{11}$ and $x=2\rho_{01}$, the eigenvalues of
$\rho=\frac12\begin{pmatrix}1+z&x\\x&1-z\end{pmatrix}$ are $(1\pm|m|)/2$. Positivity gives the
disc and rank one the rim; the outer product of $(\cos(\theta/2),\sin(\theta/2))$ has $z=\cos\theta$,
$x=\sin\theta$.
:::
:::

::: {.step #s2}
Averaging $P(\theta)$ averages the point $e^{i\theta}$, and every point of the disc is an average.

::: pf
$\int P\,d\mu=(I+\operatorname{Re}c_1\,Z+\operatorname{Im}c_1\,X)/2$ by linearity. A point
$m=se^{i\alpha}$ is the average of $\pm e^{i\alpha}$ with weights $(1\pm s)/2$.
:::
:::

::: {.step .qed}
::: pf
The lifted points $(\cos\theta,\sin\theta,f(\theta))$ form a compact curve; the averages of its points
form its convex hull, which is compact (an average in three dimensions needs at most four points,
by Carathéodory's theorem on convex hulls), and every measure gives a point of it. The section of the
hull above $m$ is a nonempty compact interval, so its lowest point is attained. At $|m|=1$,
$\int|e^{i\theta}-m|^2\,d\mu=1-|m|^2=0$ forces the point mass.
:::
:::
:::

Two opposite rim points with equal weights prepare $I/2$; so do three equally spaced points with
weight $1/3$ each. Every preparation of $\rho$ is also the outcome of a measurement on half of a
purification of $\rho$: for an atom of weight $p_i$ at $P_i$ the measurement element is
$M_i=p_i\rho^{-1/2}P_i\rho^{-1/2}$, real and of rank one, and conversely
$p_i=\operatorname{Tr}(\rho M_i)$, $P_i=\sqrt\rho M_i\sqrt\rho/p_i$ ([rb-setup]{.node}, Statement 2,
**accepted**, which also treats continuous labels; this is the real case of the project's
[fd-ensembles]{.node}). At the centre the rule reads $M_i=2p_iP(\theta_i)$, and the condition that
the $M_i$ add up to $I$ is exactly $\sum_ip_i=1$, $\sum_ip_ie^{i\theta_i}=0$.

## The roof is the lower hull of a curve {#sec-hull}

Lift the rim to the height of the cost: the points $(\cos\theta,\sin\theta,f(\theta))$ form a closed
curve in space (@fig-hull). A preparation puts weights on points of the curve; their average lies in
the convex hull of the curve, straight above the state it prepares, at the height of its average
cost. So **the roof is the lower surface of the convex hull of the curve**, like a soap film on a
bent wire ring seen from below. Every point of it is held up by a plane that stays under the curve.

![The roof of $\cos3\theta$, seen from below. Left: the curve $(\cos\theta,\sin\theta,\cos3\theta)$ (black, dashed where hidden) and the roof (vermilion): three ruled pieces of straight segments (a few drawn) and a flat triangle at height $-1$ whose corners (dots) are the curve's lowest points. Grey: a strip of a plane under the curve, touching the roof along the chord $z=0.7$ (black). Right: the same roof from straight above, as a map of the disc; the arrow is the direction of the view.](figures/roof-hull.svg){#fig-hull width=85%}

A plane over the disc is $y(u)=a+\operatorname{Re}(\bar b\,u)$ with $a$ real and $b$ complex; on
the rim it is the expectation $\operatorname{Tr}(WP)$ of the real observable
$W=aI+(\operatorname{Re}b)Z+(\operatorname{Im}b)X$, a *witness*. A plane lies *under the curve* if
$y(e^{i\theta})\le f(\theta)$ for all $\theta$; its *contacts* are the rim points where equality holds.

::: {.hyp #H2}
The real cost $f$ is a trigonometric polynomial of actual degree $k\ge2$ ([H1]{.usehyp}).
:::

::: {.theorem #thm-hull number="2" title="Chords and flat polygons"}
([rb-shape]{.node}, Statement 1; **accepted**.) Under [H1]{.usehyp} and [H2]{.usehyp}, the graph of
$R_f$ is the lower boundary of the convex hull of the curve $(\cos\theta,\sin\theta,f(\theta))$. For a
plane under the curve, the set where $R_f$ equals the plane is the convex hull of its contacts. Each
point of the open disc lies in exactly one such contact hull of a plane that attains the roof
there, and that hull is either a **chord** with two contacts or a **flat polygon** with $r$ corners
on the circle, $3\le r\le k$ (the sides of a polygon are counted with the polygon). On a chord, and
on an open side of a polygon, the cheapest preparation is unique: the two ends with the weights that
average to $m$. Inside a polygon every preparation by its corners is cheapest, and some uses at
most three of them. At every mixed state the roof is straight along a segment through the state;
wherever it has a second derivative, that matrix has a zero eigenvalue.
:::

::: proof
::: {.step #p2-s1}
At every point of the open disc a plane under the curve touches the roof.

::: pf
Let $K$ be the compact convex hull of the curve, and $P=(m,R_f(m))$ its lowest point above $m$. For
$\epsilon>0$ the point $P_\epsilon$ at height $R_f(m)-\epsilon$ lies outside $K$; let $Q_\epsilon$ be
the point of $K$ nearest to it. Moving from $Q_\epsilon$ towards any point $X$ of $K$ cannot decrease
the distance to $P_\epsilon$, which says that the unit vector $n_\epsilon$ from $P_\epsilon$ to
$Q_\epsilon$ satisfies $n_\epsilon\cdot(X-Q_\epsilon)\ge0$ on $K$. Taking $X=P$ shows that its vertical
component is positive. A limit of the $n_\epsilon$ gives a unit normal $(d,s)$, $s\ge0$, with
$d\cdot(v-m)+s(t-R_f(m))\ge0$ for all $(v,t)\in K$. If $s$ were $0$ the line through $m$ in the
direction $-d$ would leave the disc at once, impossible for an interior $m$. Dividing by $s$ gives
the plane.
:::
:::

::: {.step #p2-s2}
The cheapest preparations are exactly those carried by the contacts, and there are at most $k$
contacts.

::: pf
The excess cost of a preparation over the plane is $\int(f-y)\,d\mu\ge0$, zero exactly when $\mu$
lives on the zeros of $f-y$. The gap $f-y$ is a nonnegative trigonometric polynomial of degree $k$,
not identically zero because $\hat f_\ell\ne0$ for some $\ell\ge2$; by Lemma 4 below it has at most
$k$ zeros. Hence the set where the roof meets the plane is the convex hull of the contacts. Strict
convexity of the disc makes every contact a corner, and three corners suffice for any point of a
polygon by Carathéodory's theorem in the plane.
:::
:::

::: {.step #p2-s3}
Two attaining planes at a mixed state coincide.

::: pf
At a contact $e^{i\alpha}$ every plane under the curve that touches there has the value $f(\alpha)$
and the slope $f'(\alpha)$ along the rim; only its radial slope $u$ is free, and on the rim it reads
$f(\alpha)+f'(\alpha)\sin d-u(1-\cos d)$ at the angle $\alpha+d$, strictly decreasing in $u$ for every
$d\ne0$. So only one plane through a given contact can have a second contact. A cheapest preparation
of a mixed state has at least two atoms, and every attaining plane contains both.
:::
:::

::: {.step .qed}
::: pf
Steps [-@p2-s1]–[-@p2-s3] give the cut of the disc into contact hulls and the cheapest preparations on
each. Moving a little weight between two atoms of a cheapest preparation keeps it cheapest and moves
its mean along a segment through $m$, on which the roof is therefore straight; a convex function with a
second derivative has a positive semidefinite Hessian, and this direction is in its kernel.
:::
:::
:::

![How five costs cut the disc (key: bottom right). Over a vermilion chord the roof is straight: a state on it is best mixed from the chord's two ends. Over an outlined polygon it is flat: a state inside is best mixed from the corners (dots). Chords $z=\text{const}$ for $\cos^2\theta$ and $x=\text{const}$ for the entropy cost; a flat triangle for $\cos3\theta$, a square for $\cos4\theta$, two triangles for the quartic. About a tenth of the chords are drawn.](figures/tilings.svg){#fig-tiling}

The cut of the disc answers the question "how should I mix $\rho$?" directly: find the piece that
contains $m$, and mix its ends or corners with the weights that average to $m$ (@fig-tiling). The
condition on a single point (the Hessian has a zero eigenvalue) is the homogeneous Monge–Ampère
equation; @sec-cooling returns to it.

How many flat pieces can there be? Look at the torsion of the lifted curve, which measures how it
twists out of its osculating plane: expanding $\det(\gamma',\gamma'',\gamma''')$ for
$\gamma=(\cos\theta,\sin\theta,f)$ gives $f'''+f'$. Between two consecutive corners of a flat piece
the curve must first bend away from the plane and then back to it, and this forces a sign change of
$f'''+f'$ from minus to plus there.

::: {.proposition #prop-count number="3" title="How many flat polygons"}
([rb-shape]{.node}, Statements 2, 3 and 9; **accepted**.) Under [H2]{.usehyp}, let $r_j$ be the
numbers of corners of the flat polygons and $U$ the number of local minima of $f+f''$ round the
circle. Then
$$
\sum_j(r_j-2)\;\le\;U-2\;\le\;k-2,
$$ {#eq-count}
so there are at most $k-2$ flat polygons, and both counts are attained for every $k\ge3$. The ends of
the chords that shrink to a point on the rim (the *singletons*) are local minima of $f+f''$; the
slopes of the supporting planes form a finite tree in the plane whose leaves are the singletons,
whence $\#\{\text{singletons}\}=2+\sum_j(r_j-2)$. From a rim point $e^{i\alpha}$, the other end of its chord (or
the other corners of its polygon) is where an explicit trigonometric polynomial $B_\alpha$ of degree
$k-1$, the smallest radial slope of a plane through $e^{i\alpha}$ that clears the curve, takes its maximum.
:::

We do not repeat the proof, three pages in the node. Each gap between consecutive
contacts contains an upward sign change of $f'''+f'$, and Euler's formula for the tree of slopes
turns the count of leaves into @eq-count. Ghomi's counting lemma for noncrossing partitions of a
circle (Lemma 2.2 and Notes 2.5–2.6 of his paper on boundary torsion) is the closest prior result;
the node shows that the roof meets its hypotheses and adds the Fourier-degree bound.

## One small semidefinite programme {#sec-sdp}

For a cost of degree $k$ the average cost is $\sum_{|\ell|\le k}\hat f_\ell c_\ell$: only the first $k$
moments of a preparation matter. At the centre a fair coin between two opposite rim points always
has $c_1=0$; for $\cos^2\theta$ the pair at $z=0$ costs nothing and the pair at $x=0$ costs one, and
it is the second moment $c_2$ that tells them apart. So the question becomes: **which lists
$(1,c_1,\dots,c_k)$ come from a measure on the circle?** For complex numbers $v_0,\dots,v_k$,
$$
\int\Bigl|\sum_jv_je^{ij\theta}\Bigr|^2d\mu=v^*\,\mathbb T_k(c)\,v\ge0,
\qquad[\mathbb T_k(c)]_{jl}=c_{l-j}\quad(0\le j,l\le k),
$$ {#eq-toeplitz}
so the $(k+1)\times(k+1)$ matrix $\mathbb T_k(c)$, constant along each diagonal (a *Toeplitz*
matrix), is positive semidefinite. The two lemmas below say that this is also enough, and that its
dual is a square. Both are classical; we prove them because everything after rests on them.

::: {.lemma #lem-fr number="4" title="A nonnegative polynomial on the circle is a square"}
([rb-toeplitz]{.node}, Statement 1; **accepted**.) A real trigonometric polynomial $t$ of degree at
most $k$ is nonnegative at every angle if and only if $t(\theta)=|q(e^{i\theta})|^2$ for an ordinary
polynomial $q$ of degree at most $k$. A nonzero nonnegative $t$ has at most $k$ zeros on the circle.
:::

::: proof
::: {.step #p3-s1}
The roots of the associated polynomial come in pairs $r,1/\bar r$.

::: pf
Let $d\ge1$ be the actual degree of $t$ (a constant is its own square). The polynomial
$p(w)=\sum_{\ell=-d}^d\hat t_\ell w^{d+\ell}$ has degree $2d$, a nonzero constant term, and
$p(w)=w^{2d}\overline{p(1/\bar w)}$ because $\hat t_{-\ell}=\overline{\hat t_\ell}$. So a root $r$ off the
circle comes with $1/\bar r$, with the same multiplicity.
:::
:::

::: {.step #p3-s2}
A root on the circle has even multiplicity.

::: pf
Near a root $e^{i\theta_0}$ of multiplicity $s$, $t(\theta_0+u)=e^{-id(\theta_0+u)}p(e^{i(\theta_0+u)})$ is
real with leading term $Cu^s$, $C\ne0$; $C$ is real because $t(\theta_0+u)/u^s$ is. An odd $s$ would
give $t$ opposite signs on the two sides.
:::
:::

::: {.step .qed}
::: pf
Let $Q$ be monic with one root from each off-circle pair and half of each circle root, counted with
multiplicity; it has degree $d$, and $Q^\sharp(w)=w^d\overline{Q(1/\bar w)}$ has the complementary roots, so
$p=C\,QQ^\sharp$. On the circle $Q^\sharp(w)=w^d\overline{Q(w)}$, hence $t=C|Q|^2$, and $C>0$ at any point
where $t>0$. Take $q=\sqrt C\,Q$. Its circle zeros are among its at most $k$ roots.
:::
:::
:::

::: {.lemma #lem-ct number="5" title="Which moment lists come from measures"}
([rb-toeplitz]{.node}, Statement 2; **accepted**.) Given $c_0=1$, $c_1,\dots,c_k$ and
$c_{-\ell}=\overline{c_\ell}$, there is a probability measure on the circle with these moments if and only
if $\mathbb T_k(c)\succeq0$. A finite measure always suffices.
:::

::: proof
::: {.step #p4-s1}
The moment vectors of finite measures form a closed convex cone $K$.

::: pf
In real coordinates the vectors $s(w)=(1,w,\dots,w^k)$, $|w|=1$, lie in a space of dimension $2k+1$;
by Carathéodory's theorem every average of them is an average of at most $2k+1$, so their convex hull
$B$ is the continuous image of a compact set. The cone $K=\{sb:s\ge0,\,b\in B\}$ is convex, and closed
because the first coordinate of $sb$ is $s$.
:::
:::

::: {.step #p4-s2}
A list outside $K$ fails the matrix test.

::: pf
Let $c\notin K$ and $x$ its nearest point in $K$. As in Step [-@p2-s1], $h(y)=(x-c)\cdot y$ is
nonnegative on $K$ and $h(c)<0$. On the curve, $t(\theta)=h(s(e^{i\theta}))\ge0$ is a real trigonometric
polynomial of degree at most $k$, and $h(c)=\sum_\ell\hat t_\ell c_\ell$. Lemma 4 writes $t=|q|^2$,
and multiplying out, $\sum_\ell\hat t_\ell c_\ell=q^*\mathbb T_k(c)q$, which is therefore negative.
:::
:::

::: {.step .qed}
::: pf
Necessity is @eq-toeplitz. Sufficiency is Step [-@p4-s2]: a positive list lies in $K$, and the first
coordinate $c_0=1$ makes its representing measure a probability measure.
:::
:::
:::

::: {.theorem #thm-sdp number="6" title="The roof is one programme of size $k+1$"}
([rb-toeplitz]{.node}, Statement 3; **accepted**.) Under [H1]{.usehyp}, for a real cost of degree
at most $k$,
$$
R_f(m)=\min\Bigl\{\hat f_0+2\operatorname{Re}\sum_{\ell=1}^k\hat f_\ell c_\ell\;:\;c_0=1,\ c_1=m,\ \mathbb T_k(c)\succeq0\Bigr\}.
$$ {#eq-sdp}
The objective and the matrix are affine in the real unknowns $c_2,\dots,c_k$: this is a
*semidefinite programme*. Its dual is the best plane under the curve,
$$
R_f(m)=\max\bigl\{y(m)\;:\;y(u)=a+\operatorname{Re}(\bar b u),\ f(\theta)-y(e^{i\theta})\ge0\text{ for all }\theta\bigr\},
$$ {#eq-dual}
and both optima are attained on the whole closed disc.
:::

::: proof
::: {.step #p5-s1}
The programme @eq-sdp is the roof.

::: pf
By [H1]{.usehyp} the cost of a measure is the objective; by Lemma 5 the feasible lists are exactly the
moment lists of preparations of $m$. The feasible set is compact and nonempty (Lemma 1), so the
minimum is attained.
:::
:::

::: {.step #p5-s2}
Every plane under the curve bounds every preparation from below.

::: pf
$\int f\,d\mu-y(m)=\int(f-y)\,d\mu\ge0$, because $y$ is affine and $\mu$ averages to $m$.
:::
:::

::: {.step .qed}
::: pf
At an interior point Step [-@p2-s1] gives a plane under the curve that touches the roof, so the two
optima agree. At a rim point $e^{i\theta_0}$ a direct plane works: with
$B_0=\max|f''|+|f'(\theta_0)|$, the plane whose rim values are
$f(\theta_0)+f'(\theta_0)\sin t-\tfrac{\pi^2}4B_0(1-\cos t)$ at $\theta_0+t$ lies under the curve, because
$1-\cos t\ge2t^2/\pi^2$ on $|t|\le\pi$ and Taylor's theorem bounds $f$ from below by its quadratic
expansion with constant $B_0$; it touches at $\theta_0$.
:::
:::
:::

The dual says: raise a plane under the curve as high as possible above $m$. The gap $t=f-y$ that it
leaves is a nonnegative trigonometric polynomial of degree $k$, so by Lemma 4 it is a square
$|q(e^{i\theta})|^2$ with $q$ of degree $k$. **The gap is zero exactly at the zeros of $q$, and the
cheapest preparations live there** (@fig-dual). The matrix form of the dual asks for a positive
Hermitian matrix $D$ whose diagonal sums are the coefficients of $f-y$, and $D=qq^*$ is one.

![The best preparation and its certificate, for the quartic of @fig-tiling. Left: the state $m=0.35+0.2i$ (ring) in a flat triangle of the roof, mixed from the triangle's corners (small rings, weights printed). Blue: the gap $t=f-y-e$ between the cost and the supporting plane, drawn round the circle at a height proportional to $t$; it meets the circle only at the three rings. Right: $t=|q|^2$ against $\theta$, $q$ of degree 4: never negative, and zero exactly at the three atoms.](figures/ensemble-dual.svg){#fig-dual}

::: {.theorem #thm-atoms number="7" title="Where the atoms are"}
([rb-toeplitz]{.node}, Statement 4; **accepted**.) Under [H1]{.usehyp}, fix an optimal plane in
@eq-dual and write $f-y=|q|^2$. A preparation of $m$ is cheapest exactly when it lives on the zeros
of $q$; then $\mathbb T_k(c^*)\,q=0$ for its moment list $c^*$. For a cost that is not affine,
every cheapest preparation at every point of the closed disc has at most $k$ atoms, so **no cheapest
preparation has a density**; some cheapest preparation has at most three atoms, and two atoms can be
strictly worse. If $\mathbb T_k(c)$ is singular, the list $c$ has exactly one representing measure:
its atoms are the roots of the monic polynomial of least degree in the kernel, and its weights solve
a linear system.
:::

::: proof
::: {.step #p6-s1}
Zero excess gives contact and the kernel equation.

::: pf
The excess is $\int|q|^2\,d\mu=q^*\mathbb T_k(c^*)q$ by @eq-toeplitz. It vanishes exactly when $\mu$
lives on the zeros of $q$, and, $\mathbb T_k(c^*)$ being positive, exactly when $q$ is in its kernel.
For a cost that is not affine, $q\ne0$, so there are at most $k$ zeros (Lemma 4), a set of length zero.
:::
:::

::: {.step #p6-s2}
Three atoms suffice; two can cost more.

::: pf
The mean of a cheapest finite preparation lies in the convex hull of its atoms in the plane, and
Carathéodory's theorem keeps at most three. For $\cos3\theta$ at $m=0$ the three minima with equal
weights cost $-1$, while every two-atom preparation of the centre is a fair antipodal pair and costs
$0$.
:::
:::

::: {.step .qed}
::: pf
For a singular list, a kernel vector $v$ gives $\int|v(w)|^2d\mu=0$, so any representing measure lives
on the finitely many roots of $v$, say at $r\le k$ distinct points $w_i$. A vector is in the kernel
exactly when its polynomial vanishes at all $w_i$, so $h(w)=\prod_i(w-w_i)$ is the kernel polynomial
of least degree. The columns $(1,\bar w_i,\dots,\bar w_i^k)$ are independent (a Vandermonde determinant),
so the first $r$ moments fix the weights.
:::
:::
:::

For $\cos4\theta$ at the centre the plane $y=-1$ leaves the gap $|1+w^4|^2/2$, with four zeros at the
corners of a square; all preparations $(p,\frac12-p,p,\frac12-p)$ on those corners are cheapest, and at
$p=0$ or $p=\tfrac12$ only two of the four zeros carry weight. Numerically (`runs/rebit/core/checks.json`,
quoted through `scratch/rebit-paper/numbers.py`), for $\cos3\theta$ at $m=0.35+0.2i$ the best two-atom
preparation costs $-0.8785$ against the roof $-1$.

**Restricted preparations.** Polynomial densities of degree $M$, or atoms on a grid of $G$ angles,
miss the roof by at most a constant times $M^{-2}$ or $G^{-2}$, both sharp; three free atoms give it
exactly ([rb-toeplitz]{.node}, Statement 5, **accepted**).

**Prior work.** Sanyal, Sottile and Sturmfels (*Orbitopes*, Theorem 5.2 and Eqs. (5.2), (5.4))
describe the convex hull of the trigonometric moment curve by exactly this matrix, with the square
factorisation as the dual; their Corollaries 5.3 and 5.4 treat convex hulls of trigonometric curves
and their faces. The roof takes the slice $c_1=m$ of that hull and minimises a linear function of the
remaining moments. Recovering atoms from a kernel polynomial is Pisarenko's method; the extremal
density in the degree-$M$ bound is the Fejér–Korovkin kernel.

## Closed forms {#sec-closed}

For a quadratic cost, draw the chord through the state in the direction in which the cost is
cheapest; both its ends then cost the same as a chord of any other direction would on average, and
no preparation can do better. For $\cos3\theta$ and $\cos4\theta$, first join the lowest points of
the rim: over their polygon the roof is flat; beyond a side, draw the chord parallel to the side and
read the cost at either end. For the entropy, keep $x$ fixed. Each of these is a convex function on
the disc that agrees with the cost on the rim and is attained by an explicit chord, so it is the
roof.

::: {.proposition #prop-quad number="8" title="Every quadratic"}
([rb-closed]{.node}, Statement 1; **accepted**.) Let $f(\theta)=\hat f_0+2\operatorname{Re}(\hat f_1w+\hat f_2w^2)$
and let $u_f(m)$ be the same expression with $m$ in place of $w$. Then
$$
R_f(m)=u_f(m)-2|\hat f_2|\,(1-|m|^2).
$$ {#eq-quad}
If $\hat f_2\ne0$, choose a unit $d$ with $\hat f_2d^2=-|\hat f_2|$; at every interior $m$ the unique
cheapest preparation uses the two ends of the chord $m+\mathbb Rd$. All optimal chords are
parallel. For $\cos^2\theta$, $R=z^2$ on the chords $z=\text{const}$.
:::

::: proof
::: {.step #p7-s1}
Only the second moment about the mean can change the price.

::: pf
At fixed $c_1=m$, the cost minus $u_f(m)$ is $2\operatorname{Re}\bigl(\hat f_2\,\mathbb E[(w-m)^2]\bigr)$,
and $|\mathbb E(w-m)^2|\le\mathbb E|w-m|^2=1-|m|^2$.
:::
:::

::: {.step .qed}
::: pf
Equality in $\operatorname{Re}(\hat f_2(w-m)^2)\ge-|\hat f_2||w-m|^2$ holds exactly when $w-m$ is a real
multiple of $d$; the two ends of the chord satisfy it, and any cheapest preparation must live on
them. For $\cos^2\theta$, $\hat f_0=\frac12$, $\hat f_2=\frac14$, so $u_f-\frac12(1-|m|^2)=z^2$.
:::
:::
:::

Mixing the two perpendicular chord preparations through $m$ with equal weights costs exactly
$u_f(m)$: the term $2|\hat f_2|(1-|m|^2)$ in @eq-quad is precisely what the best chord saves. For the
variance of a real observable $A=a_0I+a_zZ+a_xX$ the same proposition gives the roof
$(a_zx-a_xz)^2$, which is a quarter of the quantum Fisher information $F_Q(\rho,A)$, and the qubit
roof is the same ([rb-closed]{.node}, Statement 4, **accepted**; the general formula is the project's
[rf-ratio]{.node}).

::: {.proposition #prop-poly number="9" title="The triangle and the square"}
([rb-closed]{.node}, Statement 2, and [rb-shape]{.node}, Statement 4; **accepted**.) For
$f=\cos k\theta$, $k=3,4$, let $s_j=\operatorname{Re}(e^{-2\pi ij/k}m)$ be the projections of $m$ on the
outward normals of the regular $k$-gon with corners $e^{(2j+1)\pi i/k}$, and
$t_k=\max(\cos(\pi/k),s_0,\dots,s_{k-1})$. Then
$$
R_{\cos k\theta}(m)=\cos(k\arccos t_k);
$$
explicitly $t_3=\max\bigl(\tfrac12,z,\tfrac{\sqrt3|x|-z}2\bigr)$ and $t_4=\max\bigl(\tfrac1{\sqrt2},|z|,|x|\bigr)$.
The roof is $-1$ on the polygon. Beyond side $j$ the unique cheapest preparation uses the ends
$e^{2\pi ij/k}\bigl(s_j\pm i\sqrt{1-s_j^2}\bigr)$ of the chord parallel to that side.
:::

::: proof
::: {.step #p8-s1}
Each side gives a convex lower bound.

::: pf
Let $S=\operatorname{Re}(e^{-2\pi ij/k}w)$. The multiple-angle identity gives $f=T_k(S)$ with
$T_3(s)=4s^3-3s$, $T_4(s)=8s^4-8s^2+1$. The function $H(s)=T_k(\max(\cos\frac\pi k,s))$ is $-1$ on the
left, has $T_k'(\cos\frac\pi k)=0$, and $T_k''$ ($24s$ or $96s^2-16$) is positive on the right: $H$ is
convex and nondecreasing, and $H(S)\le f$ on the rim since the nearest normal is at angle at most
$\pi/k$. Jensen gives $\int f\,d\mu\ge H(s_j)$ for every $j$.
:::
:::

::: {.step .qed}
::: pf
Inside the polygon the corners (where $f=-1$) attain $-1$. Beyond side $j$ the two stated ends both
have $S=s_j$, so they cost $T_k(s_j)$ and average to $m$.
:::
:::
:::

![For the entropy cost the roof depends on $x$ alone. Left: level chords $x=\text{const}$; in black, the one joining $\theta$ and $\pi-\theta$, two pure states of equal cost. Right, at the height of each chord: a bar as long as the roof on it; the bars' ends trace $F(|x|)$. Rings: five computed states, on the disc and at their roof value; the two at the same height $x$ have the same roof.](figures/entropy-roof.svg){#fig-entropy}

::: {.proposition #prop-ent number="10" title="The entropy cost"}
([rb-closed]{.node}, Statement 3; **accepted**.) For $f(\theta)=h_2\bigl((1+\cos\theta)/2\bigr)$ and
$F(s)=h_2\bigl((1+\sqrt{1-s^2})/2\bigr)$,
$$
R_f(m)=F(|x|),
$$ {#eq-ent}
and the unique cheapest preparation mixes the two ends $\pm\sqrt{1-x^2}+ix$ of the chord
$x=\text{const}$ (@fig-entropy).
:::

::: proof
::: {.step #p9-s1}
$F$ is increasing and strictly convex on $[0,1]$.

::: pf
With $q=\sqrt{1-s^2}$ and $L(q)=\frac12\ln\frac{1+q}{1-q}$,
$F'(s)=sL(q)/(q\ln2)>0$ and $F''(s)=(L(q)-q)/(q^3\ln2)>0$ since
$L(q)-q=\int_0^qv^2/(1-v^2)\,dv$.
:::
:::

::: {.step .qed}
::: pf
Since $\theta$ and $\pi-\theta$ cost the same, $f=F(|\sin\theta|)$ on the rim. Jensen and monotonicity
give $\mathbb EF(|\sin\theta|)\ge F(\mathbb E|\sin\theta|)\ge F(|x|)$, and the two ends of the chord, both
at height $x$, attain both inequalities. Strict convexity and monotonicity force any cheapest
preparation onto that chord.
:::
:::
:::

### Deciding the shape from the coefficients {#sec-shape-cubic}

For a cubic there is at most one flat piece, a triangle, and a single inequality decides whether it is
there. For a quartic there are four possibilities. The project's generic quartic `q4` is
$f=\operatorname{Re}\sum_{n=1}^4A_nw^n$ with
$(A_1,A_2,A_3,A_4)=\bigl(\tfrac1{10},\tfrac{4-3i}{10},\tfrac{5+2i}{10},\tfrac{12-5i}{20}\bigr)$; it has two
flat triangles (@fig-tiling, @fig-dual).

::: {.proposition #prop-cubic number="11" title="The triangle of a cubic"}
([rb-shape]{.node}, Statement 7; **accepted**.) For a cost of actual degree $3$ put
$S=-\hat f_2/(2\hat f_3)$, $P=-\overline{\hat f_3}/|\hat f_3|$ and $q(w)=w^3-Sw^2+P\bar Sw-P$. The roof has a
flat triangle exactly when
$$
|S|^4-8\operatorname{Re}(S^3\bar P)+18|S|^2-27<0,
$$
the inside of a three-cusped curve (a deltoid) in the $S$-plane; its corners are the roots of $q$, and
the plane is $f-|\hat f_3||q|^2$.
:::

::: proof
::: {.step #p10-s1}
Three contacts fix the square factor.

::: pf
A triangle's gap is a positive multiple of $|q|^2$ with $q$ monic, its roots the corners (Lemma 4).
With root sum $S$ and product $P$ on the circle, the pairwise products sum to $P\bar S$, and the two top
coefficients of $|q|^2$ are $-\bar P$ and $2\bar PS$; matching them to $\hat f_3,\hat f_2$ fixes the
multiplier, $P$ and $S$. Conversely, subtracting $|\hat f_3||q|^2$ from $f$ leaves only frequencies
$0,\pm1$, a plane, which lies under the curve.
:::
:::

::: {.step .qed}
::: pf
After a rotation $w=\eta v$, $\eta^3=P$, the cubic is $v^3-Av^2+\bar Av-1$ and its discriminant is the
displayed polynomial with $A=S/\eta$. Along every ray $A=Re^{i\phi}$ its derivative
$4R\bigl((R-3)^2+6R(1-\cos3\phi)\bigr)$ is positive, so it vanishes once per ray, on the deltoid
$A=2u+u^{-2}$, $|u|=1$; at $A=0$ all three roots are on the circle, and for $|A|>3$ they cannot be.
:::
:::
:::

For quartics ([rb-shape]{.node}, Statement 8, **accepted**) there is no polygon, one triangle, two
triangles or one quadrilateral, all four occur, and a finite root test decides which. In the family
$-\cos4\theta+t\cos2\theta$ (Statement 5) the square of $t=0$ splits along a diagonal into two triangles
for $0<t<20$, separated by a strip of chords $z=\text{const}$, and the triangles shrink to rim points at
$t=20$. That `q4` has exactly two triangles is proved in exact rational arithmetic (Statement 6).

## All preparations of a state, as a product of discs {#sec-schur}

Fix a point $m$ inside the disc. Draw a chord through it and put just enough weight at each end for
the average to return to $m$. Turn the chord through half a turn: its direction, counted at twice the
angle, traces a whole circle, and every point of that circle names a two-point preparation of $m$.
The inside of the new circle has a meaning too, and inside it the next choice is again a point in a
disc. **Every preparation of a mixed state is a list of points, each in its own disc, and the
instructions are the same for every mixed state** (@fig-schur). The results of this section are
*not yet reviewed* ([rb-schur]{.node} is a revised draft awaiting its second review).


::: {.proposition #prop-disc number="12" title="The disc of possible next moments"}
([rb-schur]{.node}, Statement 1; *not yet reviewed*.) Suppose $c_1,\dots,c_{n-1}$ are given with
$\mathbb T_{n-1}(c)$ positive definite, $n\ge2$. The possible next moments $c_n$ fill a closed disc,
$$
c_n=s_n+R_n\gamma_n,\quad|\gamma_n|\le1,\qquad
R_n=\frac{\det\mathbb T_{n-1}}{\det\mathbb T_{n-2}},\qquad R_{n+1}=R_n(1-|\gamma_n|^2),
$$
with a centre $s_n$ computed from the earlier moments; a choice on the rim of the disc fixes all later
moments. In particular $\gamma_1=m$ and $c_2=m^2+(1-|m|^2)\gamma_2$.
:::

::: proof
::: {.step #p11-s1}
Only the corner entries of the matrix are new.

::: pf
Write $\mathbb T_n$ in blocks of sizes $1,n-1,1$ with middle block $A=\mathbb T_{n-2}\succ0$, outer
columns $a=(\bar c_1,\dots,\bar c_{n-1})^T$, $b=(c_{n-1},\dots,c_1)^T$ and the new corner entry $c_n$.
Minimising the quadratic form over the middle coordinates leaves the $2\times2$ matrix with diagonal
entries $1-a^*A^{-1}a$, $1-b^*A^{-1}b$ and off-diagonal entry $c_n-a^*A^{-1}b$; $\mathbb T_n\succeq0$ exactly
when it is.
:::
:::

::: {.step .qed}
::: pf
Both diagonal entries equal $\det\mathbb T_{n-1}/\det A=R_n$ (adjoining either end to $A$ gives
$\mathbb T_{n-1}$), so the condition is $|c_n-s_n|\le R_n$ with $s_n=a^*A^{-1}b$. The same elimination
gives $\det\mathbb T_n=\det A\,(R_n^2-|c_n-s_n|^2)$, hence the recursion for the radii. On the rim
$\mathbb T_n$ is singular, and Theorem 7 fixes the measure and so all its moments. For $n=2$, $A=(1)$,
$s_2=m^2$, $R_2=1-|m|^2$.
:::
:::
:::

![Every way of mixing one state is a list of points, each free in its own disc. Each row is one preparation of $m=0.35+0.2i$ (ring), on the left as it sits on the circle (a continuous spread as a comb, or pure states with weights), to its right its next choices $\gamma_2,\gamma_3,\gamma_4$, each a point of a unit disc. Top: the Poisson spread is the centre of every disc. Middle: two narrow Poisson peaks; the list never reaches the rim. Bottom: four pure states; the fourth choice lies on the rim and ends the list. The discs are drawn at one size: each is the true disc of possible next moments, rescaled.](figures/schur-discs.svg){#fig-schur width=85%}

The seed of this project had the two columns $a,b$ interchanged in the centre, which gives $\bar m^2$
in place of $m^2$ at $n=2$; the formula above is the corrected one. With the theorem of Verblunsky
(in the form of Simon's Theorem 2.3, "OPUC on one foot") for infinite lists,
[rb-schur]{.node}, Statement 2 (*not yet reviewed*), concludes: **for every $m$ in the open disc the
preparations of $m$ correspond one to one, and continuously, to the same space of tails
$(\gamma_2,\gamma_3,\dots)$**, each $\gamma_n$ in the closed unit disc, a list ending at its first rim
entry; a list that ends at $\gamma_n$ is a preparation with exactly $n$ atoms. Our $\gamma_n$ is the
complex conjugate of Simon's Verblunsky coefficient $\alpha_{n-1}$.

Choosing the centre of every disc gives one distinguished preparation (Statement 3 of the node,
*not yet reviewed*): the Poisson measure $d\mu_m=\frac{1-|m|^2}{|e^{i\theta}-m|^2}\frac{d\theta}{2\pi}$, with
moments $c_\ell=m^\ell$. It is where a Brownian path started at $m$ first hits the circle, and its
average cost is the harmonic extension $u_f(m)=\hat f_0+2\operatorname{Re}\sum_{\ell\ge1}\hat f_\ell m^\ell$ of
the cost into the disc. The first free choice also has a direct meaning (Statement 4): draw two points
$w,v$ independently from a preparation; then
$\gamma_2=\mathbb E[(w-v)^2]/\mathbb E|w-v|^2$ is the average of the doubled chord directions, weighted
by squared chord length.

These coordinates count preparations but price them badly: at $m=0$ with $\gamma_3=1$ the average of
$\cos3\theta$ is $1-\gamma_2^2$, not convex in $\gamma_2$. For the roof the moments of @sec-sdp remain
the right coordinates.

## Real against complex preparations {#sec-real}

Two opposite points of the real circle prepare its centre; so do the two poles of the qubit sphere
above and below the centre. If every point of the circle costs one and the two poles are free, a real
preparation must pay one, while a qubit preparation tosses a fair coin and pays nothing. So the
rebit roof and the qubit roof can differ, and whether they do depends on what the cost is on the
complex pure states, which the circle does not see. Everything in this section is *not yet reviewed*
([rb-real]{.node}, a revised draft).

Let $g(u,y)$ be a cost on the qubit sphere, $u=z+ix$, $|u|^2+y^2=1$, with restriction $f(w)=g(w,0)$ to
the real circle; write $R^{\mathbb R}_f$ for the rebit roof and $R_g$ for the qubit roof at the real
state with Bloch number $m$. Always $R_g\le R^{\mathbb R}_f$, since real preparations are qubit
preparations.

::: {.proposition #prop-real number="13" title="When a circle witness extends to the sphere"}
([rb-real]{.node}, Statements 1 and 2; *not yet reviewed*.) At an interior $m$ the two roofs agree
exactly when there are a plane $L(u)=a+\operatorname{Re}(\bar bu)$ with $L(m)=R^{\mathbb R}_f(m)$ and a
real slope $t$ such that $L(u)+ty\le g(u,y)$ on the whole sphere. If $g(u,y)=g(u,-y)$, one can take
$t=0$, and then the roofs agree at every real state exactly when
$$
g(u,y)\ \ge\ R^{\mathbb R}_f(u)\qquad\text{for every point }(u,y)\text{ of the sphere.}
$$
:::

*Idea of the proof.* Averaging $L(u)+ty$ over any qubit preparation of the real state gives $L(m)$;
for a reflection-invariant cost, average the inequality at $(u,\pm y)$, and test with the reflected pair
$(u,\pm y)$, which prepares $u$ at cost $g(u,y)$.

For a reflection-invariant quadratic $g=\ell(v)+v^TQv+dy^2$, $v=(z,x)$, the saving from complex rays is
exactly $\max\{0,\lambda_{\min}(Q)-d\}(1-|m|^2)$ ([rb-real]{.node}, Statement 3, *not yet reviewed*).
The opening example is $g=1-y^2=|u|^2$: real roof $1$, qubit roof $|m|^2$. For the variance of a real observable and for the entropy the two roofs agree
(Proposition 8, @sec-formation).

## Bosons on a circle {#sec-bosons}

A preparation can also be read as a state of many bosons: draw a pure state from the preparation and
put all $N$ bosons into it. Such *real condensates* $(\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle)^{\otimes N}$
and their mixtures are the bosonic states that the roof can see. A general symmetric state of $N$
bosons with one-particle state $\rho$ need not be such a mixture, and it can be cheaper. **In a basis
adapted to the circle the difference is visible at a glance: mixtures of real condensates are exactly
the matrices that are constant along their diagonals** (@fig-boson).

Use the modes $|\mp\rangle=(|0\rangle\mp i|1\rangle)/\sqrt2$, in which a rotation of the real circle by
$\theta$ is diagonal, and label the $N$-boson occupation states by $j=0,\dots,N$, the number of
particles in $|+\rangle$. Put $a_j=\sqrt{\binom Nj/2^N}$ and $D_a=\operatorname{diag}(a_0,\dots,a_N)$.

::: {.theorem #thm-bosons number="14" title="Mixtures of real condensates"}
([rb-bosons]{.node}, Statement 1; **accepted**.) A state $\Gamma$ of $N$ bosons in two modes is a
mixture of real condensates if and only if
$$
\Gamma=D_a\,\mathbb T_N(c)\,D_a^\dagger,\qquad\mathbb T_N(c)\succeq0,\ c_0=1,
$$ {#eq-bosons}
that is, $G=D_a^{-1}\Gamma D_a^{-\dagger}$ is constant along each diagonal. The one-particle state then
has Bloch number $c_1$.
:::

::: proof
::: {.step #p13-s1}
A condensate is a matrix of powers.

::: pf
Rotating $|0\rangle^{\otimes N}$ by $\theta$ multiplies its component $j$, of size $a_j$, by
$e^{-i(j-N/2)\theta}$. So the rescaled projector of the condensate at $\theta$ has entries
$e^{i(l-j)\theta}$, and averaging over $\mu$ gives $c_{l-j}$.
:::
:::

::: {.step .qed}
::: pf
All $a_j$ are positive, so $\Gamma\succeq0$ exactly when $G\succeq0$. If $G$ is constant along its
diagonals, $\operatorname{Tr}\Gamma=c_0\sum_ja_j^2=c_0$, and Lemma 5 gives a measure with these
moments; Step [-@p13-s1] rebuilds $\Gamma$ from it.
:::
:::
:::

The rescaled matrices for $N=2,3,4$ are printed in [rb-bosons]{.node} (generated in
`runs/rebit/rb-bosons/exact.json`). Tracing out bosons averages the entries along each diagonal with
binomial weights ([rb-bosons]{.node}, Statement 2): on a constant diagonal it returns the same moment,
so $\mathbb T_N(c)$ goes to $\mathbb T_k(c)$. Hence, for an energy that averages a $k$-body operator
whose expectation in a real condensate is $f(\theta)$, the **boson level** $L_N$ (the least energy of
any $N$-boson state with one-particle state $\rho$) and the **roof** are the same semidefinite
programme in the same unknown $G$, the level over all positive $G$ and the roof over positive $G$
constant along diagonals. Mixtures of condensates are feasible for the level, so $L_N\le R_f$.

**Which operators the circle sees.** The expectation of a $k$-body operator $K$ in a real condensate
reads one weighted sum from each diagonal of $D_a^\dagger KD_a$; every trigonometric polynomial of
degree $k$ occurs, and the operators whose expectation vanishes on every real condensate form a space
of real dimension $k^2$ ([rb-bosons]{.node}, Statement 3, **accepted**). So a cost on the circle does
not fix the boson energy. For $\cos^2\theta$ the natural two-body operator is $Z\otimes Z$; another one
with the same values on real condensates is $Z\otimes Z+\lambda\,Y\otimes Y$.

::: {.proposition #prop-checker number="15" title="The checkerboard at the centre"}
([rb-bosons]{.node}, Statement 4, from the project's [bo-gap]{.node}; **accepted**.) For $K=Z\otimes Z$
at $m=0$ the roof is $0$, and the level is $-1/(N-1)$ for even $N$ and $-1/N$ for odd $N$. The unique
minimiser has $G_{jl}\ne0$ only when both indices are even ($N$ even), or when they have the same
parity ($N$ odd): a checkerboard, not constant along its diagonals.
:::

The minimiser has exactly $\lfloor N/2\rfloor$ particles in $|1\rangle$ (an equal mixture of the two
nearest occupations for odd $N$), so its $Z$ outcomes are anticorrelated; no real condensate can do
this, because its pair correlation $\cos^2\theta$ is never negative.

![Bosons pay less than any mixture of condensates because their matrix need not be constant along its diagonals; with more bosons the advantage fades. Cost $\cos^2\theta$ (on the bosons, $Z\otimes Z$ averaged over pairs) at $m=0$. (a) The rescaled $N$-boson matrices $G$; a dot's area is the size of the entry, its white hand the sign, a pale band joins each diagonal. Below, vermilion: the cheapest mixture of condensates, every diagonal one stripe, cost $0$. Above, black: the bosons' cheapest state, whose even diagonals change along their length, cost below the roof. (b) The level against $1/N$: $-1$ at $N=2$, rising in pairs toward the roof (vermilion line).](figures/boson-matrix.svg){#fig-boson width=85%}

**A lift that attains the roof.** The freedom in the operator can be used the other way. Take the
optimal plane $y$ at $m$ and the square $f-y=|q|^2$; the operator
$K^*=\mathrm d\Gamma_k(W)/k+D_{a}^{-\dagger}qq^\dagger D_a^{-1}$, with $W$ the witness of $y$, has the right
values on real condensates, and its level equals the roof $R_f(m)$ for every $N\ge k$
([rb-bosons]{.node}, Statement 7, **accepted**). For $\cos^2\theta$ at a state with $z=s$ it is the
real two-body operator $Z\otimes Z+(1-s^2)\,Y\otimes Y$, and at interior points it is the only real
two-body choice with this property (Statement 7.1); so no single real two-body operator attains the
roof on the whole disc.

**How fast the level rises.** For a fixed operator the level rises to the roof of its own symbol on
the qubit sphere at rate $O(1/N)$ by last-particle rounding (the project's [bo-lastparticle]{.node};
[rb-bosons]{.node}, Statement 8, **accepted**); for the harmonic extensions used here that sphere roof
equals the circle roof. For $\cos^2\theta$ the gap is at most $(1-z^2)/(N-1)$ and $N$ times the gap
tends to $1-z^2$ (Statement 6). The table gives the gap roof minus level for the five costs at $m=0.6\,e^{2\pi i\cdot5/48}$
(`runs/rebit/rb-bosons/levels.json`, field `example_gaps`, numerical; read by
`scratch/rebit-paper/numbers.py`). The leading coefficients for the three higher harmonics are open.

| Cost | $N=4$ | $N=8$ | $N=16$ | $N=48$ |
|:--|--:|--:|--:|--:|
| $\cos^2\theta$ | 0.2375 | 0.1039 | 0.0490 | 0.0160 |
| $\cos3\theta$ | 0.9699 | 0.1805 | 0.0623 | 0.0179 |
| $\cos4\theta$ | 4.5073 | 0.6720 | 0.1721 | 0.0459 |
| quartic | 3.1335 | 0.4080 | 0.1257 | 0.0339 |
| entropy | 0.1825 | 0.1383 | 0.1002 | 0.0533 |

**Prior work.** Tóth, Moroder and Gühne (Eq. (10) of their paper on evaluating convex roof
entanglement measures) set up the search over symmetric separable states with a fixed marginal; the
change to circular occupations identifies the Toeplitz matrices of *Orbitopes* with those states and
gives their partial traces entry by entry. The quadratic level is the ensemble problem for two-site
bosons studied by Benavides-Riveros, Wolff, Marques and Schilling.

## The entropy cost and the entanglement of formation {#sec-formation}

The entropy cost of @fig-entropy is not an arbitrary example. The pure rebit at angle $\theta$ can be
read as the two-qubit state $\cos\frac\theta2|00\rangle+\sin\frac\theta2|11\rangle$, and its entropy of
entanglement is $h_2(\cos^2\frac\theta2)=f(\theta)$. So the roof of the entropy cost is the
entanglement of formation $E_F$ of the real states on the span of $|00\rangle$ and $|11\rangle$. Along
a chord $x=\text{const}$, at one end Alice is more likely to find $0$ than $1$, at the other end the
probabilities are exchanged; their entanglement is the same, and mixing them in any proportion keeps
$E_F$ constant.

::: {.theorem #thm-ef number="16" title="The chord of equal entanglement"}
([rb-formation]{.node}, Statement 1; **accepted**.) Identify the rebit with the span of
$|00\rangle,|11\rangle$ in two qubits. For every state $\rho$ there,
$$
R_f(m)=E_F(\rho)=F(|x|),\qquad F(s)=h_2\Bigl(\frac{1+\sqrt{1-s^2}}2\Bigr),
$$
the minimum over complex preparations being no smaller than over real ones. The two ends $\pm a+ix$,
$a=\sqrt{1-x^2}$, with weights $(1\pm z/a)/2$, attain both.
:::

::: proof
::: {.step #p14-s1}
Every preparation has mean concurrence at least $|x|$.

::: pf
Every ray of a preparation lies in the span almost surely. For $\alpha|00\rangle+\beta|11\rangle$ the
concurrence is $2|\alpha\beta|$, the modulus of twice the off-diagonal entry of its projector, so by
the triangle inequality the mean concurrence is at least $2|\rho_{00,11}|=|x|$. Both chord ends have
concurrence exactly $|x|$.
:::
:::

::: {.step .qed}
::: pf
The entanglement of a ray of concurrence $c$ is $F(c)$, increasing and convex (Proposition 10, Step
[-@p9-s1]); Jensen and Step [-@p14-s1] bound every preparation by $F(|x|)$, and the chord attains it.
This is the flat-ensemble rule of the project's [rf-flat]{.node}, and Wootters' formula for $E_F$ as a
function of the concurrence restricted to this span.
:::
:::
:::

Two finite approximations approach this roof. **Truncating the cost** to its Fourier modes through
$k$ and solving the programme of @sec-sdp exactly: the even coefficients are
$\hat f_\ell=-1/(|\ell|(\ell^2-1)\ln2)$, the odd ones vanish, and all discarded terms have the same sign
at the product states, so the worst error over the whole disc is the same for the cost and for its
roof, $T_k=\frac1{\ln2}\int_0^1\frac{t^d(1-t)}{1+t}dt$ with $d=2\lfloor k/2\rfloor$, and $k^2T_k\to1/(2\ln2)$
([rb-formation]{.node}, Statement 2, **accepted**; the seed's guess $(\log k)/k^2$ was too
pessimistic). **Bosons:** with $N$ pairs in a symmetric state, Alice measures the permutation type of
her $N$ qubits and keeps the entanglement it yields; the least mean yield per pair is the formation
level $L_N^S$. It rises to $E_F$ with worst gap of order $(\log N)/N$:
with $D_N=(\lfloor N/2\rfloor+1)(N+1-\lfloor N/2\rfloor)$,
$$
0\le F(|x|)-L_N^S(\rho)\le\frac{\log_2D_N}N,\qquad
1-L_N^S\ge\frac{\log_2(\lfloor N/2\rfloor+1)}{2N}\ \text{at}\ m=i
$$
([rb-formation]{.node}, Statement 3, **accepted**). The proof is an exact accounting: if $w$ is the
word obtained by measuring every pair in the basis $|00\rangle,|11\rangle$, its entropy is at least
$NF(|x|)$, and it equals $N$ times the mean yield plus the entropy of two integer labels (the number of
ones and the permutation type), which take at most $D_N$ values. The table compares the two approximations at the same matrix size $N=k$, at the mixed state
$m=0.8i$ (roof $F(0.8)=0.721928$ bits) and at the Bell state $m=i$ (roof one bit); numerical, from
`runs/rebit/rb-formation/check.json` through `scratch/rebit-paper/numbers.py`.

| $N=k$ | $L_N^S$ at $0.8i$ | $L_N^S$ at $i$ | Fourier error $T_k$ |
|--:|--:|--:|--:|
| 2 | 0.00000 | 0.00000 | 0.07641 |
| 3 | 0.08128 | 0.16667 | 0.07641 |
| 4 | 0.14018 | 0.25414 | 0.02832 |
| 8 | 0.31629 | 0.50140 | 0.00885 |
| 16 | 0.46761 | 0.68881 | 0.00249 |
| 32 | 0.57403 | 0.81339 | 0.00066 |
| 48 | 0.61682 | 0.86346 | 0.00030 |

**The cost of many copies.** On this span formation is additive: discarding Bob's share measures the
logical bit, an entanglement-breaking map, and Vidal, Dür and Cirac (Example 1 and Eq. (12)) then give
$E_F(\rho\otimes\sigma)=E_F(\rho)+E_F(\sigma)$ for every companion $\sigma$. With Hayden, Horodecki and
Terhal (Theorem 1) the entanglement cost is $E_C(\rho)=F(|x|)$ ([rb-formation]{.node}, Statement 4,
**accepted**). Distillation is a different question: on the diameter $z=0$, $\rho=(I+(1-2p)X)/2$ with $0<p<\tfrac12$, Vidal, Dür and Cirac give
$E_D=1-h_2(p)<E_C$.

## Smoothing and cooling {#sec-cooling}

Lay a straightedge along a chord of the roof (@fig-hull). Its ends are two pure states; moving the
state along it changes their weights and interpolates their costs exactly. Inside a flat piece the
straightedge can point in any direction. This gives an equation for the height of the roof. There is a
second way to find the straightedge: keep the state fixed, spread the preparation over the whole rim,
and slowly lower the reward for spreading; the spread gathers where the supporting plane touches the
rim.

::: {.proposition #prop-ma number="17" title="The roof as the largest convex function below the cost"}
([rb-analysis]{.node}, Statement 1; **accepted**.) For continuous $f$, $R_f$ is the largest convex
function on the closed disc whose rim values are at most $f$; it is continuous, equals $f$ on the rim,
and at each interior point is straight along a segment through the point. Wherever it has a second
derivative,
$$
D^2R_f\succeq0,\qquad\det D^2R_f=0,
$$
the homogeneous Monge–Ampère equation on its convex branch, which together with the rim values
characterises the roof among continuous convex functions (in the sense of touching test functions,
also across the sides of flat pieces). If $f$ is continuously differentiable, the slope of the roof is
continuous across every side; its curvature can jump.
:::

For $\cos3\theta$, across the side $z=\frac12$ of the triangle the second derivative normal to the
side jumps from $0$ inside to $12$ outside, where the roof is $4z^3-3z$. Prior result: Oberman and
Silvestre (Definition 2.1, Theorem 2.2, Theorem 3.2) treat this boundary-value problem for convex
envelopes in general.

**The warm problem.** Add $\tau$ times the relative entropy $D(\mu\Vert\text{uniform})$ to the
cost. The cheapest preparation at temperature $\tau$ is a Gibbs density whose exponent is the cost
minus a plane,
$$
p_\tau(\theta)=\frac{\exp\bigl((b_\tau\cdot u(\theta)-f(\theta))/\tau\bigr)}{Z_\tau},\qquad u(\theta)=(\cos\theta,\sin\theta),
$$
with exactly one slope $b_\tau$ that gives the mean $m$; the smoothed roof is
$R_{f,\tau}=-\tau\log Z_\tau+b_\tau\cdot m$ and its Hessian is $\tau$ times the inverse covariance of
$u$ ([rb-analysis]{.node}, Statement 2, **accepted**). For $f=0$ this is the von Mises law
$e^{k\cos(\theta-\phi)}/I_0(k)$, where $I_1(k)/I_0(k)=|m|$ and $I_j$ are modified Bessel functions. As
$\tau\to0$ the smoothed roof falls to the roof, with error $\frac12\tau\log(1/\tau)+O(\tau)$ for smooth
costs (Statement 3); along the way the mean cost decreases at the rate minus the mean square of the
part of $f$ that no plane fits (Statement 5).

![Cooling gathers the spread onto the roof's corners and picks among tied preparations. Cost $\cos4\theta$, state $m=0.35+0.2i$ (ring) in the flat square (vermilion). Top: the cheapest spread at four temperatures $\tau$, as a band outward from the circle whose length grows with the logarithm of the density; hot, it covers the circle, cold, it is four narrow peaks at the corners. Bottom: at $\tau=0$ all preparations of $m$ by the four corners cost $-1$ (left, the two three-corner preparations); cooling ends on one of them (right), the one that weights each corner as an independent choice of left/right and up/down.](figures/cooling.svg){#fig-cooling width=85%}

::: {.proposition #prop-select number="18" title="Which preparation cooling selects"}
([rb-analysis]{.node}, Statement 4; **accepted**.) As $\tau\to0$ every limit of the warm preparations
is a cheapest preparation. If the cheapest preparation is unique (on a chord, on a triangle) the warm
preparations converge to it. Inside a polygon with four or more corners, where the gap $f-y$ has
quadratic zeros, the limit is the unique preparation on the corners that minimises
$\sum_jw_j\log\bigl(w_j\sqrt{2\pi g''(\theta_j)}\bigr)$: each corner is weighted by the width of its
well. For $\cos4\theta$, all four wells are alike and the limit is
$$
w_{s,t}=\tfrac14\bigl(1+s\sqrt2\,z\bigr)\bigl(1+t\sqrt2\,x\bigr)\qquad(s,t=\pm1),
$$
the product of the left/right and up/down choices (@fig-cooling); at the centre both diagonal pairs
are optimal, and cooling picks their equal mixture.
:::

For a continuous cost with infinitely flat or oddly shaped wells the selection can fail: the node
constructs four isolated minima whose warm preparations oscillate between two limits. Across a chord
with two quadratic contacts the roof has curvature $\kappa$ normal to the chord with
$1/\kappa=\sin^2\delta\,(p_1/\gamma_1+p_2/\gamma_2)$, where $2\delta$ is the angle subtended by the chord,
$p_j$ the weights and $\gamma_j$ the curvatures of the two wells, and the same $\kappa$ appears as the
limit of $\tau$ over the variance of the warm preparation across the chord (Statement 6,
**accepted**). The derivatives of the log-partition function used here are those of exponential
families (Wainwright and Jordan, Proposition 2); the selection rule and the curvature formula are new
as far as the node's search goes.

## The symmetry of the disc {#sec-symmetry}

For a qubit the pure states form a sphere, a phase space with its own area form, and much of the
project's large-$N$ analysis uses it. **The circle is not a phase space**: at a real ray every real
tangent vector is a multiple of one vector, so any alternating form vanishes, and the qubit's area form
restricts to zero on the real circle. What the disc does have is a larger symmetry. Every result of this
section is *not yet reviewed* ([rb-symplectic]{.node}, a draft).

Push the disc: for an invertible real $2\times2$ matrix $A$ let
$K_A(\rho)=A\rho A^T/t_A(\rho)$ with $t_A(\rho)=\operatorname{Tr}(A^TA\rho)$. This maps the disc onto itself,
the rim onto the rim and every chord onto a chord; it preserves the distance
$\cosh d(m,n)=\frac{1-\operatorname{Re}(\bar mn)}{\sqrt{1-|m|^2}\sqrt{1-|n|^2}}$, so **the open disc of
rebit states is the hyperbolic plane in the Beltrami–Klein picture**, where straight chords are the
lines (Statement 2, *not yet reviewed*). On the rim the push that moves the centre to $m$ is the Möbius
map $w\mapsto(w+a)/(1+\bar aw)$, $a=m/(1+\sqrt{1-|m|^2})$ (Statement 3).

::: {.proposition #prop-filter number="19" title="The roof moves with the disc"}
([rb-symplectic]{.node}, Statement 4; *not yet reviewed*.) For a continuous cost $f$ put
$(A\cdot f)(P)=t_A(P)\,f(K_A(P))$. At every state,
$$
R_{A\cdot f}(m)=t_A(m)\,R_f\bigl(K_A(m)\bigr),
$$
and the cheapest preparations, chords and flat polygons for $A\cdot f$ are those for $f$ moved back by
$K_{A^{-1}}$, with the weights changed by the factor $t_A$.
:::

*Idea of the proof.* Multiply the mass at $P$ by $t_A(P)/t_A(\rho)$ and move $P$ to $K_A(P)$: since
$t_A(P)K_A(P)=APA^T$ this is a preparation of $K_A(\rho)$, of cost $\int t_A f\circ K_A\,d\mu/t_A(\rho)$, and
the inverse push undoes it; a plane under the curve pulls back to the plane of $A^TWA$.

So every tiling of @fig-tiling comes in a three-parameter family of exact solutions. The pushed costs
are no longer trigonometric polynomials: a push of $\cos3\theta$ or $\cos4\theta$ that moves the centre
has a pole off the circle, and its roof is rational on each piece (Statement 7). Yet one positive
Toeplitz matrix still computes it: for a cost $p/q$ with $q>0$ on the rim, absorb the denominator into
the measure, and the roof is the minimum of $L(p)$ over positive $\mathbb T_d(b)$ with $L(q)=1$ and
$L(wq)=m$ (Statement 8, *not yet reviewed*). The same push explains the two signs in the project's ratio
theorem [rf-ratio]{.node}: for $f_\pm=y_B\pm y_D^2/y_C$ the optimal chords form two different pencils,
and the accepted theorem is the minus sign (Statement 5).

## The same statement four times {#sec-table}

Every result of this paper is one statement seen four ways: as the bottom of a convex hull, as a
positive matrix constant along its diagonals, as a plane under the curve with a square gap, and as a
mixture of real condensates. The table, after the draft [rb-table]{.node} (*not yet reviewed*), lines them up; its cells cite
statements of this paper, all accepted except Propositions 12 and 20 and the last row.

| View | What the roof is | Where the weight sits |
|:--|:--|:--|
| Geometry | the bottom of the convex hull of $(\cos\theta,\sin\theta,f)$ (Theorem 2) | the ends of a chord or the corners of a flat polygon (Theorem 2) |
| Matrices | the least cost over $\mathbb T_k(c)\succeq0$ with $c_1=m$ (Theorem 6) | the roots of the least kernel polynomial (Theorem 7); the first rim entry of the $\gamma_n$ counts them (Proposition 12) |
| Certificates | the highest plane under the curve; the gap is $\lvert q\rvert^2$ (Theorem 6) | the zeros of $q$, at most $k$ (Theorem 7) |
| Bosons | the level programme with constant diagonals (Theorem 14) | condensates at the contacts (Theorem 14) |
| The sphere | positive, and positive after partial transposition; exact through degree three (@sec-beyond) | for a quadratic, a chord along a lowest eigenvector (Proposition 20) |

## What generalises {#sec-beyond}

The circle case is so clean because on the circle **every nonnegative polynomial of degree $k$ is a
square of a polynomial of degree $k$** (Lemma 4). The Toeplitz matrix is the matrix of averages of
products $\bar w^jw^l$, and testing it for positivity tests exactly the averages of squares. On any set
cut out by polynomials the same matrix of second moments exists, and its positivity describes the
possible moments exactly when every nonnegative polynomial in the relevant space is a sum of squares
there. This section, from the draft [rb-beyond]{.node}, is *not yet reviewed* (its first review asked
for changes to the opening and found nothing false; the author is revising); it proves the first two
statements below and for the rest reports what the literature proves, read locally.

On the qubit sphere a state has Bloch vector $\mathbf r$, $|\mathbf r|\le1$, and a preparation is a
measure on the unit sphere with mean $\mathbf r$.

::: {.proposition #prop-ball number="20" title="Every quadratic cost on the Bloch ball"}
([rb-beyond]{.node}, Statement 1; *not yet reviewed*.) For $f(\mathbf n)=a+\mathbf b\cdot\mathbf n+\mathbf n^TQ\mathbf n$,
the possible second moments of preparations of $\mathbf r$ are exactly
$\mathbb E(\mathbf n\mathbf n^T)=\mathbf r\mathbf r^T+(1-|\mathbf r|^2)D$ with $D\succeq0$, $\operatorname{tr}D=1$, and
$$
R_f(\mathbf r)=a+\mathbf b\cdot\mathbf r+\mathbf r^TQ\mathbf r+(1-|\mathbf r|^2)\,\lambda_{\min}(Q),
$$
attained by the chord through $\mathbf r$ along a lowest eigenvector of $Q$; a preparation is cheapest
exactly when it lives on the plane through $\mathbf r$ spanned by the lowest eigenspace.
:::

::: proof
::: {.step #p16-s1}
Every preparation spends the same total variance $1-|\mathbf r|^2$, and one chord can put all of it in
any chosen direction.

::: pf
The covariance is positive and its trace is $\mathbb E|\mathbf n-\mathbf r|^2=1-|\mathbf r|^2$. The chord
through $\mathbf r$ along a unit $\mathbf v$, with its two ends weighted to average to $\mathbf r$, has
covariance $(1-|\mathbf r|^2)\mathbf v\mathbf v^T$; mixing such chords along the eigenvectors of any $D$
realises $D$.
:::
:::

::: {.step .qed}
::: pf
The excess over the displayed value is $\mathbb E\bigl[(\mathbf n-\mathbf r)^T(Q-\lambda_{\min}I)(\mathbf n-\mathbf r)\bigr]\ge0$,
zero exactly when $\mathbf n-\mathbf r$ lies in the lowest eigenspace.
:::
:::
:::

This is the twin of $c_2=m^2+(1-|m|^2)\gamma_2$ of @sec-schur. A double lowest eigenvalue lets a whole
circle of pure states carry an optimal preparation, which never happens on the rebit; Osborne's
rank-two tangle formula (Theorem 1 of that paper) already subtracts the least eigenvalue along the
parallel chord. For the variance of $\mathbf h\cdot\boldsymbol\sigma$ the roof is
$|\mathbf h\times\mathbf r|^2=F_Q/4$.

**What takes the place of the Toeplitz matrix.** For the sphere, let $\Gamma_{2j}=\int P^{\otimes2j}d\mu$
be the $2j$-boson state of a preparation. Up to a fixed change of basis, the matrix of averages of
products of sphere polynomials of degree at most $j$, one factor conjugated, is the **partial transpose
of $\Gamma_{2j}$ on its first $j$ bosons** ([rb-beyond]{.node}, Statement 2, *not yet reviewed*): one
pure state's projector, partially transposed, is the projector onto $\bar\psi^{\otimes j}\otimes\psi^{\otimes j}$,
whose entries are exactly those products. So the sphere's Toeplitz condition is "positive, and positive
after partial transposition". It is exact through degree three (Statement 3, using Eckert, Schliemann,
Bruß and Lewenstein, Theorem 6.2: a symmetric three-qubit state with positive partial transpose is a
mixture of condensates), and fails at degree four: the four-qubit state of Tura, Aloy, Quesada,
Lewenstein and Sanpera (2018, Example E.1) passes every partial-transpose test at the centre, and the
node builds a quartic cost, strictly positive on the sphere, to which that state assigns cost zero.
More bosons repair this for each cost and state (Scheiderer 2006, Corollary 3.4; Statement 5),
but from degree six on no single finite semidefinite programme describes all sphere moments
(Scheiderer, *Spectrahedral shadows*, Corollary 4.24); on general compact sets the relaxations of
Laraki and Lasserre (Theorem 3.2) converge to the convex envelope from below.

## What is checked and what is not {#sec-checked}

**Computed three ways.** The roof of the five example costs at 577 states each was computed by three
implementations written by different authors that share no code. Each value is bracketed by an actual preparation above and a plane under the curve
below. The three agree to $1.9\times10^{-13}$, the bracket is at most $3.7\times10^{-14}$, and the closed
forms $z^2$ and $F(|x|)$ hold to $10^{-14}$ (`runs/rebit/{core,astra,neon}/roof.csv` and
`runs/rebit/core/checks.json`, read by `scratch/rebit-paper/numbers.py`). These are floating-point
checks, not proofs; the minimum of $f-y$ over the circle is not yet computed with certified error
bounds.

**Reviewed.** [rb-setup]{.node}, [rb-toeplitz]{.node}, [rb-shape]{.node}, [rb-closed]{.node},
[rb-bosons]{.node}, [rb-formation]{.node} and [rb-analysis]{.node} are **accepted**, each by a reviewer
from another provider. **Not yet reviewed**: [rb-schur]{.node} and [rb-real]{.node} (revised drafts,
second review queued), [rb-symplectic]{.node} and [rb-table]{.node} (drafts), [rb-beyond]{.node} (under
revision). **This paper itself** has not been reviewed.

**Corrections the reviews made**, stated here in their corrected forms: the centre of the moment disc
(@sec-schur); the error of truncating the entropy cost is of order $k^{-2}$, not $(\log k)/k^2$; a
quadratic has two atoms only in the open disc; a cubic's triangle is decided by the deltoid test, a
quartic's polygons by a finite root test (@sec-shape-cubic); the uniform formation gap is
$(\log_2D_N)/N$, smaller than the general bound of the project's [bo-formation]{.node} on this span.

## Sources {.unnumbered #sec-sources}

Each source was read in a local copy by the author of the node that cites it, at the place given there:
Sanyal, Sottile and Sturmfels, *Orbitopes* (arXiv:0911.5436), Theorem 5.2, Eqs. (5.2), (5.4),
Corollaries 5.3–5.4 ([rb-toeplitz]{.node}, [rb-shape]{.node}, [rb-bosons]{.node}); Simon, "OPUC on one
foot" (arXiv:math/0502485), Theorems 2.1, 2.3, 3.1 ([rb-schur]{.node}); Ghomi on boundary torsion,
Lemma 2.2, Notes 2.5–2.6, and Bakry and Zribi on the deltoid ([rb-shape]{.node}); Uhlmann, *Roofs and
convexity* (arXiv:1108.3218) ([rb-closed]{.node}, [rb-symplectic]{.node}); Halvorson
(quant-ph/0310001), Theorem 1 ([rb-setup]{.node}); Oberman and Silvestre (arXiv:1007.0773), Wainwright
and Jordan, Proposition 2 ([rb-analysis]{.node}); Tóth, Moroder and Gühne (arXiv:1409.3806), Eq. (10),
Benavides-Riveros, Wolff, Marques and Schilling (arXiv:2002.06943), Wang and Mølmer (quant-ph/0106145)
([rb-bosons]{.node}); Wootters (1998), Vidal, Dür and Cirac (2002), Hayden, Horodecki and Terhal (2001)
([rb-formation]{.node}); Vollbrecht and Werner (quant-ph/0010095) ([rb-real]{.node}); Loustau,
*Hyperbolic geometry*, Verstraete, Dehaene and De Moor (quant-ph/0011111) ([rb-symplectic]{.node});
Osborne, PRA 72, 022309 (2005), Eckert, Schliemann, Bruß and Lewenstein (2002), Tura, Aloy, Quesada,
Lewenstein and Sanpera (2018), Scheiderer (2000, 2006, *Spectrahedral shadows*), Laraki and Lasserre
(2008), Blekherman, Smith and Velasco, Doherty, Parrilo and Spedalieri ([rb-beyond]{.node}).
