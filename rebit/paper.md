---
title: "Convex roofs on a circle"
subtitle: "The whole project on one rebit: pictures, programmes, certificates and bosons"
pagetitle: "Convex roofs, rebit paper"
pagesearch: "A paper, with proofs, on convex roofs for one rebit, a qubit with real amplitudes whose states fill a disc. It treats the cheapest way to prepare a mixed state from pure states as a linear programme over probability measures on a circle, solves it by one small semidefinite programme, and reads the same problem as bosons with a fixed one-particle state. A long typeset paper with figures; cream paper, light and dark themes. Also: entanglement of formation of two rebits, Toeplitz matrices, convex hull of a trigonometric curve."
version: "3.1"
date: "2026-12-13 (v3.1: the introduction's running example and prior work added; no statement changed)"
---

::: abstract
A *rebit* is a qubit with real amplitudes: its states fill a disc and its pure states form the
rim. A way of preparing a state by mixing pure states is a probability measure on the circle whose
average point is the state. Give every pure state a cost; the *convex roof* is the cost of the
cheapest preparation. On the circle the roof can be drawn, and most of it is proved in a few lines.
It is the lower surface of the convex hull of a closed curve; for a polynomial cost that is not
affine this surface cuts the disc into chords and flat polygons with corners on the circle. For a cost of degree $k$ it is one semidefinite programme
of size $k+1$; its dual certificate is a squared modulus $|q|^2$, and a cheapest preparation can put
weight only at zeros of $q$. Bosons see the same programme with the condition "constant along
diagonals" removed. We also treat formation, all preparations as points in discs, real against complex,
cooling, the disc's symmetry and the qubit sphere; every statement is proved here or cited to its node.
:::

![One state $m=0.35+0.2i$ (ring), mixed three ways; on each disc $z$ is to the right and $x$ up. Left: from two pure states (dots) on a chord through $m$. Middle: from three. Right: from a continuous spread over the circle, drawn as a comb whose length is the density. The printed numbers are the weights, rounded: they add up to 1 and their weighted mean approximates $m$. The roof asks which way of mixing is cheapest.](figures/ensembles.svg){#fig-ensembles}

## The running example {.unnumbered #sec-running}

The project's introduction (`overview/introduction/revision.md`) is the author's own account of
why the project exists. Of the rebit it says:

> Essentially all the ideas can be understood in terms of a very simple running example, that of
> two rebits in a state of rank two (in the worked example, a real mixture supported on the span
> of $|00\rangle$ and $|11\rangle$). Such a state lives on a single rebit, whose pure states form a
> circle and whose mixed states fill a disc, so here everything can be visualised, and the
> equations solved. The higher-dimensional situation is more intricate, but the main thing that
> breaks is easy to name. On the circle the moments of a probability measure form a Toeplitz
> matrix, and for a polynomial cost the positivity of that matrix settles everything. Already on
> the sphere of a single qubit the matrix that takes its place is exact only up to degree three,
> which is why we lose an easy bound.

The introduction then states the structure of the project in nine numbered points. This paper
carries out the first eight on the circle:

| Point of the introduction | On the circle | Here |
|:--|:--|:--|
| (1) a decomposition of $\rho$ is a probability distribution on the pure states | a probability measure on the circle with first moment $c_1=m$ | Lemma 1 |
| (2) a pure-state measure is a function on the pure states | a cost $f(\theta)$; the entropy cost is the entanglement of $\cos\frac\theta2\lvert00\rangle+\sin\frac\theta2\lvert11\rangle$ | @sec-intro, @sec-formation |
| (3) the roof is the least average over distributions with barycentre $\rho$ | $R_f(m)$ of @eq-roof, the lower hull of a curve | @sec-hull |
| (4) the roof is an infinite-dimensional linear programme | for a cost of degree $k$, one semidefinite programme of size $k+1$ | Theorem 6 |
| (5) convex duality gives lower bounds | the highest plane under the curve; its gap is a square $\lvert q\rvert^2$ | Theorems 6 and 7 |
| (6) functions on the pure states are a bosonic system | a cost of degree $k$ is the value of a $k$-body operator on real condensates | @sec-bosons |
| (7) the search space is a field problem | mixtures of real condensates are the rescaled positive Toeplitz matrices | Theorem 14 |
| (8) a bosonic density functional at fixed one-particle state, the roof in the limit of many bosons | the level $L_N$ at one-particle state $\rho$ lies below the roof and rises to it | @sec-bosons, @sec-formation |

On the circle most of these parts are in print. The introduction's apology, which sets what this
paper may claim, reads in full (bracketed numbers refer to the introduction's list of references):

> An apology is in order. These ideas have been out there for some time, and I claim no real
> priority. Ensembles as probability measures with a given barycentre, and the convex roof as a
> minimum over them, are in Halvorson [21] and Shirokov [22], and the dual of point (5) is already
> in Audenaert and Braunstein [23]. The formula for the running example is that of Caves, Fuchs
> and Rungta for two rebits [24]. Tóth, Moroder and Gühne [20] wrote the roof of a polynomial as a
> minimum over symmetric states of many copies with one marginal held fixed, and van Cleemput,
> Gühne and Rico [25] have just extended this to the entanglement of formation, which is in essence
> how the lower bounds here are built. Neither paper reads the problem as one of bosons with a
> fixed one-particle density matrix. The closest I know to that reading is Tóth and Pitrik [26],
> who show for one cost (the variance, whose roof is the quantum Fisher information) that the
> lowest energy at a fixed one-particle state tends to the roof, with an error of order $1/N$.
> Benavides-Riveros and coauthors [18] find the same limit for a model with two modes, without
> calling it a roof, and Cotar, Friesecke and Pass [27] proved the classical version in full. The
> synthesis is fascinating to me still and, I think, novel: as far as I could find, the chain from
> measures through bosons to a density functional has not been written down for a general cost,
> nor for the entanglement of formation, nor used to compute it with certificates. I would be glad
> to be corrected.

**What is known on the circle.** Each item is cited again where it is used, with the place in
the source. Preparations as measures with a given barycentre and the roof as a minimum over them:
Halvorson and Shirokov (@sec-setup). The test for moment lists and the squared-modulus form of
nonnegative trigonometric polynomials are the classical theorems of Carathéodory–Toeplitz and
Fejér–Riesz, and the convex hull of a trigonometric curve is already described by the Toeplitz
matrix in *Orbitopes* by Sanyal, Sottile and Sturmfels (@sec-sdp). The closed form for the entropy
cost is the formula of Caves, Fuchs and Rungta for two rebits (@sec-formation). Mixtures of
equatorial condensates as rescaled Toeplitz matrices are in Qian and Zhang; the two-site boson
problem behind the square cost, with its limit of many bosons on this very disc, is in
Benavides-Riveros, Wolff, Marques and Schilling; the variance cost at a fixed one-particle state is
in Tóth and Pitrik (@sec-bosons). The equation for the roof is Oberman and Silvestre's
(@sec-cooling). The sphere's moment matrix as a partial transpose, its exactness through degree
three and its failure at four are in Bohnet-Waldraff, Braun and Giraud, Eckert et al. and Tura et
al., for separability (@sec-beyond). What the searches recorded in `explore/prior-art/LEDGER.md`
did not find is the roof of a trigonometric cost stated as the Toeplitz programme, the disc with
preparations on its rim drawn as a picture of a roof, and, for costs other than quadratic ones, the
roof read as the limit of the lowest energy of bosons at a fixed one-particle state (that
relaxations by symmetric extensions converge is noted by Tóth, Moroder and Gühne after their
Observation 2).
Those searches were partial, and absence there is weak evidence.

## The question {#sec-intro}

A rebit state is a real $2\times2$ density matrix $\rho=(I+zZ+xX)/2$. We write it as one
complex number, its *Bloch number* $m=z+ix$, and draw it in the complex plane, $z$ to the right
and $x$ up. Positivity of $\rho$ is $|m|\le1$, so the states fill the closed unit disc. The pure
states $P(\theta)=(I+\cos\theta\,Z+\sin\theta\,X)/2$ project onto
$(\cos(\theta/2),\sin(\theta/2))^{T}$ and sit on the rim at $m=e^{i\theta}$.

A state can be prepared in many ways by mixing pure states (@fig-ensembles). A *preparation*, or
*ensemble*, of $\rho$ is a probability measure $\mu$ on the circle whose average point is $m$.
Give every pure state a real, continuous cost $f(\theta)$. The question of this paper is: which
preparation is cheapest, and what does it cost? The answer is the *convex roof*
$$
R_f(m)=\min_\mu\Bigl\{\int f\,d\mu\;:\;\int e^{i\theta}\,d\mu=m\Bigr\},
$$ {#eq-roof}
the minimum over probability measures $\mu$ on the circle; for a continuous cost it is attained
(Lemma 1). Entanglement measures and the quantum Fisher information are roofs; the rebit is the
project's house example, the smallest case in which every object can be drawn.

**Conventions.** These hold throughout, and are the rebit section of the project's dictionary.

::: {.hyp #H1}
A probability measure $\mu$ on the circle has *Fourier coefficients* (moments)
$c_\ell=\int e^{i\ell\theta}\,d\mu(\theta)$, so $c_0=1$ and $c_{-\ell}=\overline{c_\ell}$; it prepares
$\rho$ exactly when $c_1=m$. A real continuous cost $f$ has coefficients
$\hat f_\ell=\frac1{2\pi}\int_0^{2\pi}f(\theta)e^{-i\ell\theta}\,d\theta$. When they are absolutely
summable (for every trigonometric polynomial, and for the entropy cost below),
$f=\sum_\ell\hat f_\ell e^{i\ell\theta}$ uniformly and $\int f\,d\mu=\sum_\ell\hat f_\ell c_\ell$ for every
$\mu$. Without continuity the coefficients do not even fix the cost: the indicator of one point has
all of them zero. The cost has *degree at most* $k$ if $\hat f_\ell=0$ for $|\ell|>k$, that is, it is a
polynomial of degree at most $k$ in $\cos\theta$ and $\sin\theta$ (in the entries of $P(\theta)$); its
*actual* degree is the largest $|\ell|$ with $\hat f_\ell\ne0$. A point of the circle is also written
$w=e^{i\theta}$. The letter $k$ is a degree, $\ell$ a frequency, $N$ a number of bosons.
:::

**Five example costs** run through the paper, with the same short names as the data files in
`runs/rebit/`: the square $\cos^2\theta$ (`sq`), $\cos3\theta$ (`c3`), $\cos4\theta$ (`c4`), one
quartic with no symmetry (`q4`, its four coefficients are in @sec-shape-cubic), and the entropy of
a $Z$ measurement, $h_2\bigl((1+\cos\theta)/2\bigr)$ with $h_2$ the binary entropy in bits (`ent`).

**What is classical.** The matrix test for moment lists, the squared-modulus form of nonnegative
trigonometric polynomials, the description of all measures by points in discs, and reading atoms off a
kernel polynomial are classical moment theory; we prove the first two because the paper rests on them.
The closed form for the entanglement of formation in @sec-formation is that of Caves, Fuchs and
Rungta. What the roof reading adds is their meaning for mixing a state, the geometry of the cut of
the disc and the boson levels, within the limits set out in @sec-running.

**Status words.** Each statement names the node that proves it in full, with its statement number,
and the node's status in `dag.md` (*accepted* after an independent review from another model
provider), generated by `scratch/rebit-paper/status.py`. Numerical checks are floating-point, never
proofs.

## Preparations are measures with a given first moment {#sec-setup}

Put weights on the rim of a circle. Their centre of mass is the state they prepare. Moving the
weights can leave the state exactly where it was; the roof asks for the cheapest arrangement.

::: {.lemma #lem-moment number="1" title="The first moment fixes the state"}
([rb-setup]{.node}, Statement 1; **accepted**.) Under [H1]{.usehyp}, the states fill $|m|\le1$, the
pure states are the rim points $e^{i\theta}$, and a probability measure $\mu$ on the circle averages
to $\rho$ exactly when $c_1=m$. At every $m$ some measure attains the minimum in @eq-roof, for every
continuous cost $f$; at a rim point the only preparation is the point mass there.
:::

*Idea of the proof.* The eigenvalues of $\rho$ are $(1\pm|m|)/2$, and averaging $P(\theta)$ averages
$e^{i\theta}$ by linearity. The lifted points $(\cos\theta,\sin\theta,f(\theta))$ form a compact curve whose
convex hull is compact (Carathéodory: four points suffice in three dimensions), so its lowest point
above $m$ is attained; at $|m|=1$, $\int|e^{i\theta}-m|^2d\mu=1-|m|^2=0$ forces the point mass.

Every preparation of $\rho$ is also the outcome of a measurement on half of a
purification of $\rho$: for an atom of weight $p_i>0$ at $P_i$ the measurement element is
$M_i=p_i\rho^{-1/2}P_i\rho^{-1/2}$, with $\rho^{-1/2}$ inverted on the support of $\rho$, real and of
rank one, and conversely $p_i=\operatorname{Tr}(\rho M_i)$, $P_i=\sqrt\rho M_i\sqrt\rho/p_i$ for every
outcome of positive probability ([rb-setup]{.node}, Statement 2; **accepted**; it also treats
continuous labels; this is the real case of the project's [fd-ensembles]{.node}, Statement 1). At the
centre the rule reads $M_i=2p_iP(\theta_i)$, and the condition that the $M_i$ add up to $I$ is exactly
$\sum_ip_i=1$, $\sum_ip_ie^{i\theta_i}=0$.

**Prior work.** Halvorson (*Remote preparation of arbitrary ensembles*, the paragraph after his
Eq. (2)) considers "all measures with barycenter $\rho$, and not just those with finite support",
and his Theorem 1, Eq. (6), gives for each such measure a measurement on the purifying system
that prepares it, in the general form of the rule above. Shirokov (arXiv:0804.1515, Eq. (10))
defines the roof of a function on pure states as the infimum over all probability measures
supported by pure states with barycentre $\rho$, which is @eq-roof.

## The roof is the lower hull of a curve {#sec-hull}

Lift the rim to the height of the cost: the points $(\cos\theta,\sin\theta,f(\theta))$ form a closed
curve in space (@fig-hull). A preparation puts weights on points of the curve; their average lies in
the convex hull of the curve, straight above the state it prepares, at the height of its average
cost. So **the roof is the lower surface of the convex hull of the curve**, like film shrunk tight
around a bent wire ring, seen from below. Over every point of the open disc it is held up by a plane that stays
under the curve. On the rim this needs more than continuity: the curve of $-|\sin\theta|$ has a
downward kink at $\theta=0$, and no plane under it touches there. For a trigonometric polynomial a
touching plane exists at every rim point too (Theorem 6).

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

*Idea of the proof.* Below the lowest point of the hull above an interior $m$, the nearest-point
argument of Lemma 5, Step 2, gives a supporting plane, not vertical because $m$ is interior. Its gap
$f-y$ is a nonzero nonnegative polynomial of degree $k$, so it has at most $k$ zeros (Lemma 4), and a
preparation is cheapest exactly when it lives on them; strict convexity of the disc makes each contact
a corner, and Carathéodory's theorem in the plane keeps three. A plane through a contact has one free
number, its radial slope $u$, and its rim values decrease strictly in $u$ away from the contact
(@eq-balpha below), so at most one plane through a contact touches again (none, at a singleton). Moving weight between two
atoms of a cheapest preparation moves its mean along a segment on which the roof is straight.

![How five costs cut the disc (key: bottom right). Over a vermilion chord the roof is straight: a state on it is best mixed from the chord's two ends. Over an outlined polygon it is flat: a state inside is best mixed from the corners (dots). Chords $z=\text{const}$ for $\cos^2\theta$ and $x=\text{const}$ for the entropy cost; a flat triangle for $\cos3\theta$, a square for $\cos4\theta$, two triangles for the quartic. Of the 2,155 sampled chords 123 are drawn (`scratch/rebit-paper/numbers.py`).](figures/tilings.svg){#fig-tiling}

The cut of the disc answers the question "how should I mix $\rho$?" directly: find the piece that
contains $m$, and mix its ends or corners with the weights that average to $m$ (@fig-tiling). The
condition on a single point (the Hessian has a zero eigenvalue) is an equation for the roof's height,
the homogeneous Monge–Ampère equation; @sec-cooling returns to it.

How do the pieces fit together? Follow one rim point $e^{i\alpha}$. A plane under the curve that
touches there has the cost's value and rim slope at $\alpha$ and one free number, its radial slope $u$;
at the rim angle $\alpha+d$ it reads $f(\alpha)+f'(\alpha)\sin d-u(1-\cos d)$. It stays under the curve
exactly when $u\ge B_\alpha(d)$ for every $d$, where
$$
B_\alpha(d)=\frac{f(\alpha)+f'(\alpha)\sin d-f(\alpha+d)}{1-\cos d},\qquad B_\alpha(0)=-f''(\alpha),
$$ {#eq-balpha}
a trigonometric polynomial of degree $k-1$ in $d$ ([rb-shape]{.node}, Statement 3; **accepted**).
Every $u\ge\max B_\alpha$ works (for $\cos^2\theta$ at $\alpha=0$, $B_0=1+\cos d$ and every $u\ge2$);
only $u=\max B_\alpha$ can touch again, at the nonzero maximisers $d$: the other end of the chord or
the other corners. Without such $d$ the chords shrink to $e^{i\alpha}$, a *singleton*.

How many flat pieces can there be? The lifted curve twists out of its osculating plane at the rate
$\det(\gamma',\gamma'',\gamma''')=f'''+f'$, and between two consecutive corners of a flat piece it must
bend away from the plane and back, which forces an upward sign change of $f'''+f'$.

::: {.proposition #prop-count number="3" title="How many flat polygons"}
([rb-shape]{.node}, Statements 2, 3 and 9; **accepted**.) Under [H2]{.usehyp}, let $r_j$ be the
numbers of corners of the flat polygons and $U$ the number of local minima of $f+f''$ round the
circle. Then
$$
\sum_j(r_j-2)\;\le\;U-2\;\le\;k-2,
$$ {#eq-count}
so there are at most $k-2$ flat polygons, and both counts are attained for every $k\ge3$. The
singletons are local minima of $f+f''$. At each rim point $e^{i\alpha}$ take the plane of least radial
slope $\max B_\alpha$; its slope vector $b(\alpha)=e^{i\alpha}\bigl(\max B_\alpha+if'(\alpha)\bigr)$, the
$b$ of $y(u)=a+\operatorname{Re}(\bar bu)$, traces a finite tree in the $b$-plane: each family of chords is
an edge, an $r$-gon a vertex of degree $r$, and the leaves are the singletons. Hence
$\#\{\text{singletons}\}=2+\sum_j(r_j-2)$.
:::

The proof (three pages in the node) counts these sign changes and the leaves of the tree of slopes
with Euler's formula. Ghomi's counting lemma for noncrossing partitions of a circle (Lemma 2.2, Notes
2.5–2.6 of his paper on boundary torsion) is the closest prior result.

## One small semidefinite programme {#sec-sdp}

For a cost of degree $k$ the average cost is $\sum_{|\ell|\le k}\hat f_\ell c_\ell$: only the first $k$
moments of a preparation matter. At the centre a fair coin between two opposite rim points always
has $c_1=0$; for $\cos^2\theta$ the pair at $z=0$ costs nothing and the pair at $x=0$ costs one, and
it is the second moment $c_2$ that tells them apart. So the question becomes: **which lists
$(1,c_1,\dots,c_k)$ come from a measure on the circle?** For complex numbers $v_0,\dots,v_k$,
$$
\int\Bigl|\sum_jv_je^{ij\theta}\Bigr|^2d\mu=v^*\,\mathbb T_k(c)\,v\ge0,
\qquad[\mathbb T_k(c)]_{jl}=c_{l-j},
$$ {#eq-toeplitz}
with $0\le j,l\le k$, so the $(k+1)\times(k+1)$ matrix $\mathbb T_k(c)$, constant along each diagonal
(a *Toeplitz* matrix), is positive semidefinite. The two lemmas below say that this is also enough,
and that its dual is a squared modulus. Both are classical (Carathéodory–Toeplitz and Fejér–Riesz);
we prove them because everything after rests on them.

::: {.lemma #lem-fr number="4" title="A nonnegative polynomial on the circle is a squared modulus"}
([rb-toeplitz]{.node}, Statement 1; **accepted**.) A real trigonometric polynomial $t$ of degree at
most $k$ is nonnegative at every angle if and only if $t(\theta)=|q(e^{i\theta})|^2$ for an ordinary
polynomial $q$ of degree at most $k$. A nonzero nonnegative $t$ has at most $k$ zeros on the circle.
:::

::: proof
::: {.step #p3-s1}
The roots of the associated polynomial come in pairs $r,1/\bar r$.

::: pf
A nonnegative constant $t$ is $|q|^2$ with the constant $q=\sqrt t$. Otherwise let $d\ge1$ be the
actual degree of $t$. The polynomial $p(w)=\sum_{\ell=-d}^d\hat t_\ell w^{d+\ell}$ has degree $2d$, a
nonzero constant term, and $p(w)=w^{2d}\overline{p(1/\bar w)}$ because $\hat t_{-\ell}=\overline{\hat t_\ell}$.
So a root $r$ off the circle comes with $1/\bar r$, with the same multiplicity.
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
In real coordinates the vectors $s(w)=(1,w,\dots,w^k)$, $|w|=1$, lie in the affine hyperplane
$c_0=1$ of a real space of dimension $2k+1$ (one real and $k$ complex entries); by Carathéodory's
theorem in that $2k$-dimensional hyperplane every average of them is an average of at most $2k+1$, so
their convex hull $B$ is the continuous image of a compact set. The cone $K=\{sb:s\ge0,\,b\in B\}$ is
convex, and closed because the first coordinate of $sb$ is $s$.
:::
:::

::: {.step #p4-s2}
A list outside $K$ fails the matrix test.

::: pf
Let $c\notin K$ and $x$ its nearest point in $K$; then $(x-c)\cdot(y-x)\ge0$ for all $y\in K$. Since $K$
is a cone, $y=0$ and $y=2x$ are allowed, and they give $(x-c)\cdot x=0$. So $h(y)=(x-c)\cdot y$ is
nonnegative on $K$ and $h(c)=-|x-c|^2<0$. On the curve, $t(\theta)=h(s(e^{i\theta}))\ge0$ is a real
trigonometric polynomial of degree at most $k$, and $h(c)=\sum_\ell\hat t_\ell c_\ell$. Lemma 4 writes
$t=|q|^2$, and multiplying out, $\sum_\ell\hat t_\ell c_\ell=q^*\mathbb T_k(c)q$, which is therefore negative.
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
at most $k$, $k\ge1$ (a constant cost is its own roof),
$$
R_f(m)=\min\Bigl\{\hat f_0+2\operatorname{Re}\sum_{\ell=1}^k\hat f_\ell c_\ell\;:\;c_0=1,\ c_1=m,\ \mathbb T_k(c)\succeq0\Bigr\}.
$$ {#eq-sdp}
The objective and the matrix are affine in the real and imaginary parts of the unknowns
$c_2,\dots,c_k$: this is a *semidefinite programme*. Its dual is the best plane under the curve,
$$
R_f(m)=\max\bigl\{y(m)\;:\;f(\theta)\ge y(e^{i\theta})\text{ for all }\theta\bigr\},
$$ {#eq-dual}
over planes $y(u)=a+\operatorname{Re}(\bar bu)$, and both optima are attained on the whole closed disc.
:::

::: proof
::: {.step #p5-s1}
The programme is the roof, and every plane under the curve bounds it.

::: pf
By [H1]{.usehyp} the cost of a measure is the objective, and by Lemma 5 the feasible lists are exactly
the moment lists of preparations of $m$, a compact nonempty set. For a plane under the curve,
$\int f\,d\mu-y(m)=\int(f-y)\,d\mu\ge0$.
:::
:::

::: {.step .qed}
::: pf
At an interior point Theorem 2 gives a plane under the curve that touches the roof for a nonaffine cost, while $y=f$ works for an affine cost. At a rim point
$e^{i\theta_0}$, $g(t)=f(\theta_0+t)-f(\theta_0)-f'(\theta_0)\sin t$ has $g(0)=g'(0)=0$ and
$|g''|\le B_0=\max|f''|+|f'(\theta_0)|$, so $g(t)\ge-B_0t^2/2\ge-\tfrac{\pi^2}4B_0(1-\cos t)$ on
$|t|\le\pi$; the plane with rim values $f(\theta_0)+f'(\theta_0)\sin t-\tfrac{\pi^2}4B_0(1-\cos t)$ lies
under the curve and touches at $\theta_0$.
:::
:::
:::

The dual says: raise a plane under the curve as high as possible above $m$. The gap $t=f-y$ that it
leaves is a nonnegative trigonometric polynomial of degree at most $k$, so by Lemma 4 it is a squared
modulus $|q(e^{i\theta})|^2$, with $q$ of degree at most $k$. Here $q=0$ exactly when $y=f$, which
needs an affine cost; at a rim point other planes are optimal too (for $f=0$ at $m=1$ the plane
$y=z-1$ leaves $|q|^2=1-\cos\theta$).
**A cheapest preparation can put weight only where $q$ vanishes** (@fig-dual), but it need not use
every zero: at the centre of the square of $\cos4\theta$ a diagonal pair leaves two of the four zeros
unused. The matrix form of the dual asks for a positive Hermitian matrix $D$ whose diagonal sums are
the coefficients of $f-y$, and $D=qq^*$ is one.

![The best preparation and its certificate, for the quartic of @fig-tiling. Left: the state $m=0.35+0.2i$ (ring) in a flat triangle of the roof, mixed from the triangle's corners (small rings, weights printed). Right, in blue: the gap $t=f-y-e=|q|^2$ between the cost and the supporting plane against $\theta$, $q$ of degree 4, where $e$ is the solver's slack, zero up to rounding (`runs/rebit/core/pictures/q4.json`). It is never negative, and zero exactly at the three atoms.](figures/ensemble-dual.svg){#fig-dual}

::: {.theorem #thm-atoms number="7" title="Where the atoms are"}
([rb-toeplitz]{.node}, Statement 4; **accepted**.) Under [H1]{.usehyp}, for a real cost of degree at
most $k$, $k\ge1$, fix an optimal plane in @eq-dual and write $f-y=|q|^2$. A preparation of $m$ is cheapest exactly when it lives on the zeros
of $q$; then $\mathbb T_k(c^*)\,q=0$ for its moment list $c^*$. For a cost that is not affine,
every cheapest preparation at every point of the closed disc has at most $k$ atoms, so **no cheapest
preparation has a density**; some cheapest preparation has at most three atoms, and two atoms can be
strictly worse. If $\mathbb T_k(c)$ is positive semidefinite and singular, the list $c$ has exactly one
representing measure: its atoms are the roots of the monic polynomial of least degree in the kernel,
and its weights solve a linear system.
:::

*Idea of the proof.* The excess of a preparation is $\int|q|^2d\mu=q^*\mathbb T_k(c^*)q$, zero exactly when
$\mu$ lives on the zeros of $q$, that is, when $q$ is in the kernel; a nonzero $q$ has at most $k$ zeros.
Carathéodory's theorem in the plane keeps three atoms; for $\cos3\theta$ at $m=0$ the three minima cost
$-1$, every fair antipodal pair $0$. For a singular positive list, a kernel vector $v$ forces every
representing measure onto its roots $w_i$; the least kernel polynomial is $\prod_i(w-w_i)$, and the
columns $(1,\bar w_i,\dots,\bar w_i^k)$ are independent (Vandermonde), so the moments fix the weights.

For $\cos4\theta$ at the centre the plane $y=-1$ leaves the gap $|1+w^4|^2/2$, with four zeros at the
corners of a square; all preparations $(p,\frac12-p,p,\frac12-p)$ on those corners are cheapest, and at
$p=0$ or $p=\tfrac12$ only two of the four zeros carry weight. Numerically (`runs/rebit/core/checks.json`,
quoted through `scratch/rebit-paper/numbers.py`), for $\cos3\theta$ at $m=0.35+0.2i$ the best two-atom
preparation costs $-0.8785$ against the roof $-1$.

**Restricted preparations.** Fix an interior mean $|m|<1$. Polynomial densities of degree at most $M$
can prepare it once $|m|\le\cos(\pi/(M+2))$, and then miss the roof by at most a constant times
$M^{-2}$; atoms on a regular grid of $G$ angles can prepare it once $|m|<\cos(\pi/G)$, and then miss by
at most a constant times $G^{-2}$ ([rb-toeplitz]{.node}, Statement 5; **accepted**; the constants are
there). A density prepares no rim point, and a grid prepares only the rim
points on it. Three free atoms give the roof exactly (Theorem 7).

**Prior work.** Sanyal, Sottile and Sturmfels (*Orbitopes*, Theorem 5.2, Eqs. (5.2), (5.4),
Corollaries 5.3–5.4) describe the convex hull of the trigonometric moment curve by this matrix, with
the square factorisation as dual (their Eq. (5.4), which they name the Fejér–Riesz theorem); they
trace these hulls to Carathéodory (their §5 and ref. [8]). The roof takes the slice $c_1=m$ and the
lower boundary of the hull over it. That step was not found stated in the searches of
`explore/prior-art/` (partial); it is one step from their Corollary 5.3.

## Closed forms {#sec-closed}

Each closed form below is proved the same way: a convex function of the mean that lies under the
cost on the rim bounds every preparation (Jensen), and one explicit preparation attains it. The
attaining preparation is not "the chord with the cheapest ends": for $\cos^2\theta$ at the centre the
vertical pair costs $0$ and the horizontal pair $1$; for $\cos3\theta$ every antipodal pair costs $0$ but
the triangle of minima costs $-1$; and an affine term moves no chord yet gives the two ends of an optimal
chord different costs.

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

*Proof.* At fixed $c_1=m$ the cost minus $u_f(m)$ is $2\operatorname{Re}\bigl(\hat f_2\,\mathbb E[(w-m)^2]\bigr)\ge
-2|\hat f_2|\,\mathbb E|w-m|^2=-2|\hat f_2|(1-|m|^2)$, with equality, when $\hat f_2\ne0$, exactly when $w-m$ is a real multiple
of $d$ almost surely: on the two ends of the chord. For $\cos^2\theta$, $\hat f_0=\frac12$, $\hat f_2=\frac14$.

The term $2|\hat f_2|(1-|m|^2)$ in @eq-quad is what the best chord saves. For the
variance of a real observable $A=a_0I+a_zZ+a_xX$ the same proposition gives the roof
$(a_zx-a_xz)^2$, which is a quarter of the quantum Fisher information $F_Q(\rho,A)$, and the qubit
roof is the same ([rb-closed]{.node}, Statement 4; **accepted**; the general formula is the project's
[rf-ratio]{.node}, Statement 2). The variance is the cost for which Tóth and Pitrik
state the boson reading at a fixed one-particle state (see the end of @sec-bosons).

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
convex and nondecreasing, and $H(S)\le f$ on the rim since $T_k\ge-1$. Jensen gives
$\int f\,d\mu\ge H(s_j)$ for every $j$.
:::
:::

::: {.step .qed}
::: pf
Inside the polygon the corners (where $f=-1$) attain $-1$. Beyond side $j$, $s_j>\cos\frac\pi k$; the two
stated ends both have $S=s_j$, so they cost $T_k(s_j)$ and average to $m$. They are the only cheapest
preparation: the tangent line of $H$ at $s_j$ touches $H$ only there ($H$ is strictly convex to the right
of $\cos\frac\pi k$ and constant to its left), so Jensen's inequality is strict unless $S=s_j$ almost
surely.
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
$F$ is continuous on $[0,1]$. For $0<s<1$, with $q=\sqrt{1-s^2}$ and
$L(q)=\frac12\ln\frac{1+q}{1-q}$, $F'(s)=sL(q)/(q\ln2)>0$ and $F''(s)=(L(q)-q)/(q^3\ln2)>0$ since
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

Uhlmann (*Roofs and convexity*, Example 2.1, Eqs. (6)–(10)) gives the parallel-chord construction on
the Bloch ball and the entropy roof of the qubit's diagonal channel; Proposition 10 is its real slice,
with uniqueness of the cheapest preparation.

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

*Idea of the proof.* A triangle's gap is a positive multiple of $|q|^2$ with $q$ monic and its roots
at the corners (Lemma 4); matching the two top coefficients to $\hat f_3,\hat f_2$ fixes $S$, $P$ and the
multiplier, and what is left of $f$ has frequencies $0,\pm1$ only, a plane under the curve. After a
rotation the displayed polynomial is the discriminant of $q$. The roots of $q$ come in pairs $r,1/\bar r$,
so a simple root on the circle can leave it only by meeting another root. Along every ray from $S=0$
(where the roots are on the circle) the displayed polynomial increases, with derivative zero only at
$S=0$ and at the three cusps, and it changes sign once, on the deltoid; beyond, the roots are not all on the circle.

For quartics ([rb-shape]{.node}, Statement 8; **accepted**) a finite root test decides between no
polygon, one or two triangles and one quadrilateral; all four occur. In the family
$-\cos4\theta+t\cos2\theta$ (Statement 5) the square of $t=0$ splits along a diagonal into two triangles
for $0<t<20$, separated by a strip of chords $z=\text{const}$, and the triangles shrink to rim points at
$t=20$. That `q4` has exactly two triangles is proved in exact rational arithmetic (Statement 6).

## All preparations of a state, as points in discs {#sec-schur}

Fix a point $m$ inside the disc. Draw a chord through it and put just enough weight at each end for
the average to return to $m$. Turn the chord through half a turn: its direction, counted at twice the
angle, traces a whole circle, and every point of that circle names a two-point preparation of $m$.
The inside of the new circle has a meaning too, and inside it the next choice is again a point in a
disc. **Every preparation of a mixed state is a list of points, each in its own closed disc, that
stops at its first point on a rim; the space of such lists is the same for every mixed state**
(@fig-schur).

![Every way of mixing one state is a list of points, each free in its own disc. Each row is one preparation of $m=0.35+0.2i$ (ring), on the left as it sits on the circle (a continuous spread as a band whose length grows with the log of the density; pure states with weights), to its right its next choices $\gamma_2,\gamma_3,\gamma_4$, each a point of a unit disc. Top: the Poisson spread is the centre of every disc. Middle: two narrow Poisson peaks; the list never reaches the rim. Bottom: four pure states; the fourth choice lies on the rim and ends the list. The discs are drawn at one size: each is the true disc of possible next moments, rescaled.](figures/schur-discs.svg){#fig-schur width=75%}

::: {.proposition #prop-disc number="12" title="The disc of possible next moments"}
([rb-schur]{.node}, Statement 1; **accepted**.) Suppose $c_1,\dots,c_{n-1}$ are given with
$\mathbb T_{n-1}(c)$ positive definite, $n\ge2$. The possible next moments $c_n$ fill a closed disc,
$$
c_n=s_n+R_n\gamma_n,\quad|\gamma_n|\le1,\qquad
R_n=\frac{\det\mathbb T_{n-1}}{\det\mathbb T_{n-2}},\qquad R_{n+1}=R_n(1-|\gamma_n|^2),
$$
with a centre $s_n$ computed from the earlier moments; a choice on the rim of the disc fixes all later
moments. In particular $\gamma_1=m$ and $c_2=m^2+(1-|m|^2)\gamma_2$.
:::

*Idea of the proof.* In $\mathbb T_n$ only the corner entry $c_n$ is new. Eliminating the middle block
$\mathbb T_{n-2}$ leaves a $2\times2$ matrix whose diagonal entries both equal $R_n$ and whose
off-diagonal entry is $c_n-s_n$; and $\det\mathbb T_n=\det\mathbb T_{n-2}\,(R_n^2-|c_n-s_n|^2)$ gives
the recursion. On the rim $\mathbb T_n$ is singular, and Theorem 7 fixes the measure.

With Verblunsky's theorem (Simon's Theorem 2.3, "OPUC on one foot") for infinite lists, the node
concludes ([rb-schur]{.node}, Statement 2; **accepted**): **for every $m$ in the open disc the
preparations of $m$ correspond one to one to the same space of tails**. A tail is a list
$(\gamma_2,\gamma_3,\dots)$ of points of the closed unit disc, two lists being the same tail when they
agree up to and including their first entry on the rim (the later entries are then unused). A tail
whose first rim entry is $\gamma_n$ is a preparation with exactly $n$ atoms; a tail with no rim entry
has infinite support. The correspondence is continuous both ways, for measures against every
continuous cost and for tails in the entrywise topology with the unused entries collapsed (a quotient):
lists converge to a tail that stops at $\gamma_n$ when their entries through $\gamma_n$ converge, whatever
the later entries do. Our $\gamma_n$ is the conjugate of Simon's $\alpha_{n-1}$.

Choosing the centre of every disc gives one distinguished preparation ([rb-schur]{.node}, Statement 3;
**accepted**): the Poisson measure $d\mu_m=\frac{1-|m|^2}{|e^{i\theta}-m|^2}\frac{d\theta}{2\pi}$, with
moments $c_\ell=m^\ell$ for $\ell\ge0$ (and their conjugates for $\ell<0$). It is where a Brownian path started at $m$ first hits the circle (Mörters and
Peres, Theorem 3.44), and its average cost is the harmonic extension
$u_f(m)=\hat f_0+2\operatorname{Re}\sum_{\ell\ge1}\hat f_\ell m^\ell$ of the cost into the disc. The
first free choice also has a direct meaning (Statement 4): draw two points $w,v$ independently from a
preparation; then $\gamma_2=\mathbb E[(w-v)^2]/\mathbb E|w-v|^2$ is the average of the doubled chord
directions, weighted by squared chord length.

These coordinates price preparations badly: at $m=0$, $\gamma_3=1$, the average of $\cos3\theta$ is
$1-|\gamma_2|^2$, concave in $\gamma_2$ ($3/4$ at $\gamma_2=i/2$). For the roof, moments remain the right
coordinates.

## Real against complex preparations {#sec-real}

Two opposite points of the real circle prepare its centre; so do the two poles of the qubit sphere
above and below the centre. If every point of the circle costs one and the two poles are free, a real
preparation must pay one, while a qubit preparation tosses a fair coin and pays nothing. So the
rebit roof and the qubit roof can differ, and whether they do depends on what the cost is on the
complex pure states, which the circle does not see.

Let $g(u,y)$ be a continuous cost on the qubit sphere, $u=z+ix$, $|u|^2+y^2=1$, with restriction
$f(w)=g(w,0)$ to the real circle; write $R^{\mathbb R}_f$ for the rebit roof and $R_g$ for the qubit
roof at the real state with Bloch number $m$. Always $R_g\le R^{\mathbb R}_f$, since real preparations
are qubit preparations, and on the rim the two agree.

::: {.proposition #prop-real number="13" title="When a circle witness extends to the sphere"}
([rb-real]{.node}, Statements 1 and 2; **accepted**.) At an interior $m$ the two roofs agree
exactly when there are a plane $L(u)=a+\operatorname{Re}(\bar bu)$ with $L(m)=R^{\mathbb R}_f(m)$ and a
real slope $t$ such that $L(u)+ty\le g(u,y)$ on the whole sphere. If $g(u,y)=g(u,-y)$, one can take
$t=0$, and then the roofs agree at every real state exactly when
$$
g(u,y)\ \ge\ R^{\mathbb R}_f(u)\qquad\text{for every point }(u,y)\text{ of the sphere.}
$$
:::

*Idea of the proof.* Sufficiency: averaging $L(u)+ty$ over any qubit preparation of the real state
gives $L(m)$, so no qubit preparation costs less. Necessity: the qubit roof is a convex function on the
Bloch ball, and a supporting plane of it at the interior real state is an affine function
$L(u)+ty$ with the value $R_g=R^{\mathbb R}_f$ there, lying under $R_g\le g$ on the sphere. With reflection
symmetry average over $\pm y$; the pair $(u,\pm y)$ prepares $u$ at cost $g(u,y)$.

For a reflection-invariant quadratic $g=\ell(v)+v^TQv+dy^2$, $v=(z,x)$, the saving from complex rays is
exactly $\max\{0,\lambda_{\min}(Q)-d\}(1-|m|^2)$ ([rb-real]{.node}, Statement 3; **accepted**). The
opening example is $g=1-y^2=|u|^2$: real roof $1$, qubit roof $|m|^2$. For the variance of a real
observable and for the entropy the two roofs agree (Proposition 8, @sec-formation).

## Bosons on a circle {#sec-bosons}

A preparation can also be read as a state of many bosons: draw a pure state from the preparation and
put all $N$ bosons into it. Such *real condensates* $(\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle)^{\otimes N}$
and their mixtures are the bosonic states that the roof can see. A general symmetric state of $N$
bosons with one-particle state $\rho$ need not be such a mixture, and it can be cheaper. **In a basis
adapted to the circle, and after a fixed rescaling, the difference is visible at a glance: mixtures
of real condensates are exactly the matrices that are constant along their diagonals** (@fig-boson).

![Bosons pay less than any mixture of condensates because their rescaled matrix need not be constant along its diagonals; with more bosons the advantage fades. Cost $\cos^2\theta$ (on the bosons, $Z\otimes Z$ averaged over pairs) at $m=0$. (a) The rescaled $N$-boson matrices $G$; a dot's area is the size of the entry, solid if positive and an open ring if negative; a pale band joins each diagonal. Below, vermilion: the cheapest mixture of condensates, every diagonal one stripe, cost $0$. Above, black: the bosons' cheapest state, whose diagonals change along their length, cost below the roof. (b) The level against $1/N$: $-1$ at $N=2$, rising in pairs toward the roof (vermilion line).](figures/boson-matrix.svg){#fig-boson width=80%}

Use the modes $|\mp\rangle=(|0\rangle\mp i|1\rangle)/\sqrt2$, in which a rotation of the real circle by
$\theta$ is diagonal, and label the $N$-boson occupation states by $j=0,\dots,N$, the number of
particles in $|+\rangle$. Put $a_j=\sqrt{\binom Nj/2^N}$ and $D_a=\operatorname{diag}(a_0,\dots,a_N)$. For
two bosons $D_a=\operatorname{diag}(\frac12,\frac1{\sqrt2},\frac12)$, and a mixture of condensates
has $\Gamma=D_aGD_a$ with
$$
G=\begin{pmatrix}1&c_1&c_2\\\bar c_1&1&c_1\\\bar c_2&\bar c_1&1\end{pmatrix}.
$$ {#eq-twoboson}
So $\Gamma$ itself is not constant along its diagonals: a single condensate has physical diagonal
$(1,2,1)/4$. The test is on $G$.

::: {.theorem #thm-bosons number="14" title="Mixtures of real condensates"}
([rb-bosons]{.node}, Statement 1; **accepted**.) A state $\Gamma$ of $N$ bosons in two modes is a
mixture of real condensates if and only if
$$
\Gamma=D_a\,\mathbb T_N(c)\,D_a^\dagger,\qquad\mathbb T_N(c)\succeq0,\ c_0=1,
$$ {#eq-bosons}
that is, $G=D_a^{-1}\Gamma D_a^{-\dagger}$ is constant along each diagonal. The one-particle state then
has Bloch number $c_1$.
:::

*Proof.* Rotating $|0\rangle^{\otimes N}$ by $\theta$ multiplies its component $j$, of size $a_j$, by
$e^{-i(j-N/2)\theta}$, so the rescaled projector of a condensate has entries $e^{i(l-j)\theta}$ and the
mixture has $c_{l-j}$. Conversely, $G\succeq0$ exactly when $\Gamma\succeq0$, trace one is $c_0=1$ because
$\sum_ja_j^2=1$, and Lemma 5 gives a measure with moments $c$.

Tracing out bosons averages the entries along each diagonal with binomial weights ([rb-bosons]{.node},
Statement 2; **accepted**; the matrices for $N=3,4$ are printed there): on a constant diagonal it
returns the same moment, so $\mathbb T_N(c)$ goes to $\mathbb T_k(c)$. Hence, for an energy that averages
a $k$-body operator whose expectation in a real condensate is $f(\theta)$, the **boson level** $L_N$
(the least energy of any $N$-boson state with one-particle state $\rho$) and the **roof** are the same
semidefinite programme in the same unknown $G$, the level over all positive $G$ and the roof over
positive $G$ constant along diagonals. Mixtures of condensates are feasible for the level, so
$L_N\le R_f$. For the square extension of a quadratic cost ([rb-bosons]{.node}, Statement 5; **accepted**), two neighbouring occupations give an explicit level in part of the disc, and radicals suffice throughout at $N=2$. Elsewhere in the open disc the node maximises a lowest eigenvalue plus a linear function of the two fields. An elementary closed form at general $N$ remains open here.

**Which operators the circle sees.** A $k$-body operator's expectation in a real condensate reads one
weighted sum from each diagonal of $D_a^\dagger KD_a$; the operators invisible on real condensates form
a space of real dimension $k^2$ ([rb-bosons]{.node}, Statement 3; **accepted**). So a cost on the circle does
not fix the boson energy. For $\cos^2\theta$ the natural two-body operator is $Z\otimes Z$; another one
with the same values on real condensates is $Z\otimes Z+\lambda\,Y\otimes Y$.

::: {.proposition #prop-checker number="15" title="The checkerboard at the centre"}
([rb-bosons]{.node}, Statement 4; **accepted**; from the project's [bo-gap]{.node}, *The gap at both
parities*.) For $K=Z\otimes Z$ at $m=0$ the roof is $0$, and the level is $-1/(N-1)$ for even $N$
and $-1/N$ for odd $N$. The unique minimiser has $G_{jl}\ne0$ only when both indices are even ($N$
even), or when they have the same parity ($N$ odd): a checkerboard, not constant along its diagonals.
:::

The minimiser has $N/2$ particles in $|1\rangle$ for even $N$, and is the equal mixture of the
occupations $(N\pm1)/2$ for odd $N$: its $Z$ outcomes are anticorrelated, which no real condensate
($Z$ pair correlation $\cos^2\theta\ge0$) can do.

**A lift that attains the roof.** The freedom in the operator can be used the other way. Take the
optimal plane $y$ at $m$, its witness $W$, and the square $f-y=|q|^2$. Write
$\mathrm d\Gamma_k(W)=\sum_{i=1}^kW_i$ for the sum of the one-particle operator $W$ over $k$ particles,
$D_{a,k}$ for the matrix $D_a$ at $k$ particles, and $q$ also for its coefficient column. The
$k$-body operator $K^*=\mathrm d\Gamma_k(W)/k+D_{a,k}^{-\dagger}qq^\dagger D_{a,k}^{-1}$ has the right
values on real condensates, and its level equals the roof $R_f(m)$ for every $N\ge k$
([rb-bosons]{.node}, Statement 7; **accepted**). For $\cos^2\theta$ at a state with $z=s$ it is the
real two-body operator $Z\otimes Z+(1-s^2)\,Y\otimes Y$, and at interior points it is the only real
two-body choice with this property (Statement 7.1); so no single real two-body operator attains the
roof on the whole disc.

**How fast the level approaches the roof.** For a fixed $k$-body operator the level tends to its sphere roof at
rate $O(1/N)$ by last-particle rounding (the project's
[bo-lastparticle]{.node}, Statements 1 and 3; [rb-bosons]{.node}, Statement 8; **accepted**); for
the operators used here that sphere roof equals the circle roof. For $\cos^2\theta$ with $Z\otimes Z$
the gap is at most $(1-z^2)/(N-1)$, and at every fixed *interior* state $N$ times the gap tends to
$1-z^2$ (Statement 6). On the rim the gap is zero for every $N$: at $m=i$ the only state with that
marginal is the pure condensate, although $1-z^2=1$ there. The table gives the gap, roof minus level,
at $m=0.6\,e^{2\pi i\cdot5/48}$ (`runs/rebit/rb-bosons/levels.json`, field `example_gaps`, numerical;
read by `scratch/rebit-paper/numbers.py`). The lifts are $Z\otimes Z$ for $\cos^2\theta$; for the
three higher harmonics, the $k$-body operator whose expectation on every qubit pure state is the
harmonic extension of the cost ([rb-bosons]{.node}, Statement 3); for the entropy, the permutation
yield of @sec-formation, which is not a fixed $k$-body operator: its row lies outside the $O(1/N)$
argument; its rate, of order $(\log N)/N$, is in @sec-formation. The leading coefficients for the
three higher harmonics are open.

| Cost | $N=4$ | $N=8$ | $N=16$ | $N=48$ |
|:--|--:|--:|--:|--:|
| $\cos^2\theta$ | 0.2375 | 0.1039 | 0.0490 | 0.0160 |
| $\cos3\theta$ | 0.9699 | 0.1805 | 0.0623 | 0.0179 |
| $\cos4\theta$ | 4.5073 | 0.6720 | 0.1721 | 0.0459 |
| quartic | 3.1335 | 0.4080 | 0.1257 | 0.0339 |
| entropy | 0.1825 | 0.1383 | 0.1002 | 0.0533 |

**Prior work.** Tóth, Moroder and Gühne (Eq. (10)) set up the search over symmetric separable
states with a fixed marginal. Circular occupations identify the mixtures of *real* condensates among
them, after the rescaling by $D_a$, with the Toeplitz matrices of *Orbitopes*. General symmetric
separable states include more: the equal mixture of the two circular-mode condensates has $G=\operatorname{diag}(2,0,2)$
at $N=2$. Qian and Zhang (arXiv:2611.24473, Definition 1, Eq. (1) and Proposition 2) call mixtures
of products of equatorial condensates *Toeplitz states*; for one group of qubits and a positive
measure, after the rotation that takes the real circle to the equator, this is Theorem 14. They
treat separability, not costs.

The quadratic level is the ensemble problem for two-site bosons studied by Benavides-Riveros,
Wolff, Marques and Schilling (their Eqs. (A2)–(A3)). Their interaction $\sum_jn_j(n_j-1)$ is, per
ordered pair of bosons, $(1+Z\otimes Z)/2$, and their one-particle matrices are real, so their
one-particle states are this disc. Their App. B 2, Eqs. (B9)–(B11), find that the
ensemble functional divided by $N^2/2$ tends to $1+4(\gamma_{LL}-\frac12)^2=1+z^2$, and that "the pure
and ensemble functionals coincide in the limit $N\to\infty$": the level of $Z\otimes Z$ tends to the
roof $z^2$ of $\cos^2\theta$ (Proposition 8), without the word roof. Their Eq. (B10) at
$\gamma_{LL}=\frac12$ is the even-$N$ level of Proposition 15. Tóth and Pitrik (arXiv:2605.03022) treat
the two-body energy $\pm h\otimes h$ at a fixed one-particle state. For the sign of $Z\otimes Z$
used here, their Eq. (10) gives the minimum over mixtures of condensates as $\langle h\rangle_\rho^2$,
which for $h=Z$ is the roof $z^2$. For the opposite sign the cost on condensates is $-\langle h\rangle^2$,
the variance of $h$ less the linear term $\operatorname{Tr}(Ph^2)$, so its roof is a quarter of the
quantum Fisher information less $\operatorname{Tr}(\rho h^2)$; for it their Eqs. (5), (6) and (S74)
show that the lowest energy over all $N$-particle states with that one-particle state tends to the
roof with an error of order $1/N$, for the one-particle states of ground states of the fully
connected model. Their rate is not stated for the sign used here; [rb-bosons]{.node}, Statement 6,
gives it.

## The entropy cost and the entanglement of formation {#sec-formation}

The entropy cost of @fig-entropy is not an arbitrary example. The pure rebit at angle $\theta$ can be
read as the two-qubit state $\cos\frac\theta2|00\rangle+\sin\frac\theta2|11\rangle$, and its entropy of
entanglement is $h_2(\cos^2\frac\theta2)=f(\theta)$. So the roof of the entropy cost is the
entanglement of formation $E_F$ of the *real* states on the span of $|00\rangle$ and $|11\rangle$. Along
a chord $x=\text{const}$, at one end Alice is more likely to find $0$ than $1$, at the other end the
probabilities are exchanged; their entanglement is the same, and mixing them in any proportion keeps
$E_F$ constant.

::: {.theorem #thm-ef number="16" title="The chord of equal entanglement"}
([rb-formation]{.node}, Statement 1; **accepted**.) Identify the rebit with the span of
$|00\rangle,|11\rangle$ in two qubits. For every *real* density matrix $\rho$ there,
$$
R_f(m)=E_F(\rho)=F(|x|),\qquad F(s)=h_2\Bigl(\frac{1+\sqrt{1-s^2}}2\Bigr),
$$
the minimum over complex preparations being no smaller than over real ones. For $a=\sqrt{1-x^2}>0$
the two ends $\pm a+ix$, with weights $(1\pm z/a)/2$, attain both; at $|x|=1$ the state is the single
ray $(|00\rangle\pm|11\rangle)/\sqrt2$.
:::

*Proof.* Every ray of a preparation lies in the span; for $\alpha|00\rangle+\beta|11\rangle$ the
concurrence is $2|\alpha\beta|$, twice the modulus of the off-diagonal entry of its projector, so the mean
concurrence is at least $2|\rho_{00,11}|=|x|$, with equality at both chord ends. A ray of concurrence
$c$ has entanglement $F(c)$, increasing and convex (Proposition 10), and Jensen finishes. This is the
flat-ensemble rule of the project's [rf-flat]{.node}, Statement 1, and Wootters' formula (his Eqs.
(6)–(10)) restricted to this span.

**Prior work.** For real states the formula is that of Caves, Fuchs and Rungta for two rebits
(*Entanglement of formation of an arbitrary state of two rebits*, Eqs. (3.1)–(3.2)):
$E=h_2\bigl((1+\sqrt{1-C^2})/2\bigr)$ with $C=|\operatorname{tr}(\rho\,\sigma_y\otimes\sigma_y)|$. On
the span, $\sigma_y\otimes\sigma_y$ sends $|00\rangle$ to $-|11\rangle$ and $|11\rangle$ to $-|00\rangle$,
so it acts as $-X$ on the logical qubit, $C=|x|$, and their $E$ is $F(|x|)$. Their minimising
ensemble has every member of the same preconcurrence (their Eqs. (2.18)–(2.24)); on the circle
these members are the two ends of the chord. What Theorem 16 adds is the drawing on the disc and
the statement that complex preparations do no better, which on this span is Wootters' formula.

**Reality matters.** The ray $(|00\rangle+i|11\rangle)/\sqrt2$ lies in the same complex span, has
$z=0$ and $x=2\operatorname{Re}\rho_{00,11}=0$, and carries one ebit, while $F(0)=0$. On the complex span
the same proof gives $E_F(\rho)=F(2|\rho_{00,11}|)$, which is $F(|x|)$ exactly for real $\rho$.

Two finite approximations approach this roof. **Truncating the cost** to its Fourier modes through
$k$ and solving the programme of @sec-sdp exactly: $\hat f_0=2-1/\ln2$, the odd coefficients vanish, and
for even $\ell\ne0$, $\hat f_\ell=-1/(|\ell|(\ell^2-1)\ln2)$. All discarded terms have the same sign at
the product states, so the worst error over the whole disc is the same for the cost and for its roof,
$T_k=\frac1{\ln2}\int_0^1\frac{t^d(1-t)}{1+t}dt$ with $d=2\lfloor k/2\rfloor$, and $k^2T_k\to1/(2\ln2)$
([rb-formation]{.node}, Statement 2; **accepted**; the seed's guess $(\log k)/k^2$ was too pessimistic).
**Bosons:** with $N$ pairs in a symmetric state, Alice measures the permutation type $j$ of her $N$
qubits, $0\le j\le\lfloor N/2\rfloor$; outcome $j$ leaves a maximally entangled factor of dimension
$f_j=\binom Nj-\binom N{j-1}$ and yields $\log_2f_j$ ebits. The least mean yield per pair is the formation
level $L_N^S$. It tends to $E_F$, and its worst gap over the disc is of order $(\log N)/N$: with
$D_N=(\lfloor N/2\rfloor+1)(N+1-\lfloor N/2\rfloor)$,
$$
0\le F(|x|)-L_N^S(\rho)\le\frac{\log_2D_N}N,\qquad
1-L_N^S\ge\frac{\log_2(\lfloor N/2\rfloor+1)}{2N}\ \text{at}\ m=i
$$
([rb-formation]{.node}, Statement 3; **accepted**). The proof is an exact accounting. Measure every pair
in the basis $|00\rangle,|11\rangle$ to get a word $w$. Given the earlier bits, the next logical qubit has
probability $q$ of a one and $X$-mean $v$ with $|v|\le2\sqrt{q(1-q)}$, so its conditional entropy
$h_2(q)$ is at least $F(|v|)$; the $v$ average to $x$, and convexity gives $H(w)\ge NF(|x|)$. And $H(w)$
is $N$ times the mean yield plus the entropy of two labels (number of ones, permutation type) with at
most $D_N$ values. The table compares both approximations at $N=k$, at $m=0.8i$ (roof
$F(0.8)=0.721928$ bits) and at the Bell state $m=i$ (one bit); numerical, from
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
logical bit, an entanglement-breaking map, and Vidal, Dür and Cirac (Example 1, Eqs. (7)–(10), and
Eq. (12)) then give $E_F(\rho\otimes\sigma)=E_F(\rho)+E_F(\sigma)$ for every companion $\sigma$. By
induction along multiples $E_F(\rho^{\otimes n})=nF(|x|)$, and Hayden, Horodecki and Terhal (Theorem 1,
Eq. (7)) identify the entanglement cost with $\lim_nE_F(\rho^{\otimes n})/n$, so $E_C(\rho)=F(|x|)$
([rb-formation]{.node}, Statement 4; **accepted**). Distillation is a different question: on the
diameter $z=0$, $\rho=(I+(1-2p)X)/2$ with $0<p<\tfrac12$, Vidal, Dür and Cirac (Eqs. (2)–(4)) give
$E_D=1-h_2(p)<E_C$.

## Smoothing and cooling {#sec-cooling}

Lay a straightedge along a chord of the roof (@fig-hull): moving the state along it interpolates the
costs of its two ends exactly, and inside a flat piece it can point any way. This gives an equation for
the roof. A second way to find the straightedge: keep the state fixed, spread the preparation over the
rim, and slowly lower the reward for spreading; the spread gathers where the supporting plane touches.

::: {.proposition #prop-ma number="17" title="The roof as the largest convex function below the cost"}
([rb-analysis]{.node}, Statement 1; **accepted**.) For continuous $f$, $R_f$ is the largest convex
function on the closed disc whose rim values are at most $f$; it is continuous, equals $f$ on the rim,
and at each interior point is straight along a segment through the point. Wherever it has a second
derivative,
$$
D^2R_f\succeq0,\qquad\det D^2R_f=0,
$$
the homogeneous Monge–Ampère equation; with the rim values it characterises the roof among
continuous convex functions by touching tests in the open disc, also across the sides of flat pieces: a twice
differentiable function that touches the graph from above has a positive semidefinite Hessian at the
point of contact, and one that touches from below has a direction of nonpositive second derivative there.
:::

For $\cos3\theta$ the second derivative across the side $z=\frac12$ jumps from $0$ to $12$ (outside,
the roof is $4z^3-3z$). Oberman and Silvestre (Definition 2.1, Theorems 2.2, 3.2) treat this problem
for convex envelopes in general.

**The warm problem.** Fix an interior state, $|m|<1$, and let $\nu=d\theta/2\pi$ be the uniform law on
the circle. Add $\tau$ times the relative entropy $D(\mu\Vert\nu)$ (infinite unless $\mu$ has a density)
to the cost. The cheapest preparation at temperature $\tau>0$ is a Gibbs density whose exponent is a
plane minus the cost,
$$
p_\tau=\frac{\exp\bigl((b_\tau\cdot u-f)/\tau\bigr)}{Z_\tau},\qquad Z_\tau=\int\exp\bigl((b_\tau\cdot u-f)/\tau\bigr)\,d\nu,
$$
with $u(\theta)=(\cos\theta,\sin\theta)$ and exactly one slope $b_\tau$ that gives the mean $m$; the smoothed
roof is $R_{f,\tau}=-\tau\log Z_\tau+b_\tau\cdot m$ and its Hessian is $\tau$ times the inverse covariance
of $u$ ([rb-analysis]{.node}, Statement 2; **accepted**). On the rim there is no warm problem: the
only preparation is the point mass, which has no density, and the warm value is infinite. For $f=0$
this is the von Mises law $e^{\kappa\cos(\theta-\phi)}/I_0(\kappa)$, where $I_1(\kappa)/I_0(\kappa)=|m|$
and $I_j$ are modified Bessel functions.

As $\tau\to0$ the smoothed roof falls to the roof. For a $C^2$ cost at a fixed interior state,
$R_{f,\tau}-R_f\le\frac12\tau\log(1/\tau)+O(\tau)$ (Statement 3). This is an upper bound, not the size
of the error: for $f=0$ at $m=0$ the uniform law is already optimal and the error is zero. When a
supporting gap $g=f-y$ at $m$ has finitely many zeros, all quadratic ($g''>0$ there), the error is
exactly $\frac12\tau\log(1/\tau)+O(\tau)$ (Statement 3). Along the way the mean cost decreases as the inverse temperature $\beta=1/\tau$ grows:
its derivative in $\beta$ is minus the mean square of the part of $f$ that no plane fits under $p_\tau$
(Statement 5).

![Cooling gathers the spread onto the roof's corners and picks among tied preparations. Cost $\cos4\theta$, state $m=0.35+0.2i$ (ring) in the flat square (vermilion). Top: the cheapest spread at four temperatures $\tau$, as a band outward from the circle whose length grows with the logarithm of the density; hot, it covers the circle, cold, it is four narrow peaks at the corners. Bottom: at $\tau=0$ all preparations of $m$ by the four corners cost $-1$; they form a segment whose ends are the two three-corner preparations (left). Cooling ends at one point inside the segment (right), a preparation that uses all four corners and weights each as an independent choice of left/right and up/down.](figures/cooling.svg){#fig-cooling width=85%}

::: {.proposition #prop-select number="18" title="Which preparation cooling selects"}
([rb-analysis]{.node}, Statement 4; **accepted**.) As $\tau\to0$ every limit of the warm preparations
is a cheapest preparation. If the cheapest preparation is unique (on a chord, on a triangle) the warm
preparations converge to it. If $m$ lies inside a polygon with four or more corners and the gap $f-y$
has quadratic zeros there, the limit is the unique preparation on the corners that minimises
$\sum_jw_j\log\bigl(w_j\sqrt{2\pi g''(\theta_j)}\bigr)$: each corner is weighted by the width of its
well. For $\cos4\theta$, all four wells are alike and the limit is
$$
w_{s,t}=\tfrac14\bigl(1+s\sqrt2\,z\bigr)\bigl(1+t\sqrt2\,x\bigr)\qquad(s,t=\pm1),
$$
the product of the left/right and up/down choices (@fig-cooling); at the centre both diagonal pairs
are optimal, and cooling picks their equal mixture.
:::

With infinitely flat wells the selection can fail (the node builds an oscillating example). **The curvature
of a chord.** Let $f$ be three times continuously differentiable, and let the supporting plane at $m$
have exactly two contacts, with wells of positive curvature $\gamma_j=g''(\theta_j)$ and positive weights
$p_j$. Then the roof has curvature $\kappa$ normal to the chord with
$1/\kappa=\sin^2\delta\,(p_1/\gamma_1+p_2/\gamma_2)$, where $2\delta$ is the angle subtended by the chord,
and the same $\kappa$ is the limit of $\tau$ over the variance of the warm preparation across the chord
([rb-analysis]{.node}, Statement 6; **accepted**). The hypotheses matter: a side of a flat triangle has
a third contact, and there the curvature jumps (from $0$ to $12$ for $\cos3\theta$). The log-partition derivatives are those of exponential families (Wainwright and Jordan,
Proposition 2); the selection rule and curvature formula are derived in the node, and their
priority is open.

## The symmetry of the disc {#sec-symmetry}

The qubit's pure states form a sphere with an area form (an area for every small patch), which the
project's large-$N$ analysis uses. **The circle has none**: an area needs two independent directions,
and a real ray has only one. What the disc has instead is a larger symmetry.

Push the disc: for an invertible real $2\times2$ matrix $A$ let
$K_A(\rho)=A\rho A^T/t_A(\rho)$ with $t_A(\rho)=\operatorname{Tr}(A^TA\rho)$. This maps the disc onto itself,
the rim onto the rim and every chord onto a chord; it preserves the distance
$\cosh d(m,n)=\frac{1-\operatorname{Re}(\bar mn)}{\sqrt{1-|m|^2}\sqrt{1-|n|^2}}$, so **the open disc of
rebit states is the hyperbolic plane in the Beltrami–Klein picture**, where straight chords are the
lines ([rb-symplectic]{.node}, Statement 2; **accepted**). The push by the positive matrix
$A=\sqrt{\rho(m)}$ moves the centre to $m$, and on the rim it is the Möbius map
$w\mapsto(w+a)/(1+\bar aw)$, $a=m/(1+\sqrt{1-|m|^2})$ (Statement 3).

::: {.proposition #prop-filter number="19" title="The roof moves with the disc"}
([rb-symplectic]{.node}, Statement 4; **accepted**.) For a continuous cost $f$ put
$(A\cdot f)(P)=t_A(P)\,f(K_A(P))$. At every state,
$$
R_{A\cdot f}(m)=t_A(m)\,R_f\bigl(K_A(m)\bigr).
$$
The cheapest preparations of $m$ for $A\cdot f$ are those of $K_A(m)$ for $f$, pulled back: move each
pure state $Q$ to $K_{A^{-1}}(Q)$ and multiply its mass by
$t_{A^{-1}}(Q)/t_{A^{-1}}(K_A(m))$. Chords and flat polygons move the same way.
:::

*Idea of the proof.* Multiply the mass at $P$ by $t_A(P)/t_A(\rho)$ and move $P$ to $K_A(P)$: since
$t_A(P)K_A(P)=APA^T$ this is a preparation of $K_A(\rho)$, of cost $\int t_A f\circ K_A\,d\mu/t_A(\rho)$; the
same rule with $A^{-1}$ undoes it, because $t_{A^{-1}}(K_A(P))=1/t_A(P)$. A plane under the curve pulls
back to the plane of $A^TWA$.

So every tiling comes in a three-parameter family of exact solutions. Rotations keep the degree. For
$\cos3\theta$ and $\cos4\theta$ every push that moves the centre gives a cost with no finite Fourier
expansion whose roof is rational on each piece and not a polynomial (Statement 7); for other costs this
is not claimed (a push of $f=1$ gives the affine $t_A$). One positive Toeplitz matrix still computes
such roofs. For a cost $p/q$ with real trigonometric polynomials $p,q$,
$q>0$ on the rim, choose $d\ge\max(\deg p,1+\deg q)$ and let $L_b(g)=\sum_\ell\hat g_\ell b_\ell$ be the
value that a moment list $b$ assigns to a polynomial $g$ of degree at most $d$. Then the roof is the
minimum of $L_b(p)$ over $\mathbb T_d(b)\succeq0$ with $L_b(q)=1$ and $L_b(wq)=m$ (Statement 8): absorb the
denominator into the measure. The same push explains the two signs in the project's ratio theorem
([rf-ratio]{.node}, Statement 1). For real symmetric $B,C,D$ with $C$ positive definite and
$y_B(\rho)=\operatorname{Tr}(B\rho)$, and likewise $y_C,y_D$, the costs $f_\pm=y_B\pm y_D^2/y_C$ have optimal
chords in two different pencils (unless $D$ is a multiple of $C$, when both costs are affine), and the
accepted theorem is the minus sign (Statement 5).

## The same statement four times {#sec-table}

Take one state in a flat triangle of the quartic (@fig-dual) and read its answer four ways: it lies
over a flat piece of the hull; its moment matrix is positive and singular; the plane's gap is $|q|^2$
with zeros at the corners; and three condensates, one per corner, mix to a boson state whose rescaled
matrix $G$ is constant along its diagonals. The table, after [rb-table]{.node}, now **accepted**, lines
these views up for a nonaffine polynomial cost; its cells cite statements of this paper.

| View | What the roof is | Where the weight can sit |
|:--|:--|:--|
| Geometry | the bottom of the convex hull of $(\cos\theta,\sin\theta,f)$ (Theorem 2) | the ends of a chord or the corners of a flat polygon; a corner may carry zero weight (Theorem 2) |
| Matrices | the least cost over $\mathbb T_k(c)\succeq0$ with $c_1=m$ (Theorem 6) | the roots of the least kernel polynomial (Theorem 7); the first rim entry $\gamma_n$ gives $n$ atoms ([rb-schur]{.node}, Statement 2) |
| Certificates | the highest plane under the curve; the gap is $\lvert q\rvert^2$ (Theorem 6) | among the zeros of $q$, at most $k$ (Theorem 7) |
| Bosons | the level programme with constant diagonals (Theorem 14) | condensates at the contacts (Theorems 7 and 14) |
| The sphere | positive, and positive after partial transposition; exact through degree three (@sec-beyond) | for a quadratic, a chord along a lowest eigenvector (Proposition 20) |

## What generalises {#sec-beyond}

A chord through a state in the Bloch ball spends all its variance $1-|\mathbf r|^2$ in one
direction; for a quadratic cost the roof only asks which direction is cheapest. On the circle the
theory rests on one fact: **every nonnegative polynomial of degree at
most $k$ is the squared modulus $|q|^2$ of one polynomial of degree at most $k$** (Lemma 4).  This section is from the node ([rb-beyond]{.node}; **accepted**); beyond Proposition 20 it reports
what the literature proves, read locally.

**When one matrix suffices.** Let $K$ be a nonempty *compact* set, $h$ a finite column of independent
continuous complex functions on $K$ whose span contains $1$, and $U$ the real span of the real and
imaginary parts of the products $h_s\bar h_t$, which must contain the cost and the coordinates of the
mean. Then every candidate list (a real linear rule $L$ on $U$ with $L(1)=1$, extended complex
linearly) passing $L(hh^\dagger)\succeq0$ comes from a probability measure on $K$ if and only if every
$p\in U$ that is nonnegative on $K$ is a sum of squared moduli of combinations of the entries of $h$
([rb-beyond]{.node}, Statement 4; **accepted**). Compactness matters. On the whole line every
nonnegative quartic is a sum of squares of quadratics, yet the list $(1,0,0,0,1)$ for the averages of
$1,x,\dots,x^4$ passes the matrix test, while zero variance would force the point mass at $0$ and a
zero fourth moment.

On the qubit sphere a state has Bloch vector $\mathbf r$, $|\mathbf r|\le1$, and a preparation is a
measure on the unit sphere with mean $\mathbf r$.

::: {.proposition #prop-ball number="20" title="Every quadratic cost on the Bloch ball"}
([rb-beyond]{.node}, Statement 1; **accepted**.) For
$f(\mathbf n)=a+\mathbf b\cdot\mathbf n+\mathbf n^TQ\mathbf n$ with real symmetric $Q$, the possible second
moments of preparations of $\mathbf r$ are exactly
$\mathbb E(\mathbf n\mathbf n^T)=\mathbf r\mathbf r^T+(1-|\mathbf r|^2)D$ with $D$ real symmetric,
$D\succeq0$, $\operatorname{tr}D=1$, and
$$
R_f(\mathbf r)=a+\mathbf b\cdot\mathbf r+\mathbf r^TQ\mathbf r+(1-|\mathbf r|^2)\,\lambda_{\min}(Q),
$$
attained by the chord through $\mathbf r$ along a lowest eigenvector of $Q$; a preparation is cheapest
exactly when it lives on the affine subspace through $\mathbf r$ spanned by the lowest eigenspace.
:::

*Proof.* The covariance of every preparation is positive with trace $\mathbb E|\mathbf n-\mathbf r|^2=
1-|\mathbf r|^2$, and chords along the eigenvectors of any $D$ realise it. The excess over the displayed
value is $\mathbb E[(\mathbf n-\mathbf r)^T(Q-\lambda_{\min}I)(\mathbf n-\mathbf r)]\ge0$.

In the open ball, a double lowest eigenvalue lets a whole circle of pure states carry an optimal preparation; on the
rebit that happens only for an affine cost. Osborne's rank-two tangle formula (Theorem 1) already
subtracts the least eigenvalue along the parallel chord.

**What takes the place of the Toeplitz matrix.** Before any measure is known, a *candidate* list of
sphere moments through degree $2j$ is a linear rule $L$ on polynomials of degree at most $2j$,
polynomials that agree on the sphere counted as one, with $L(1)=1$ and $L(\bar p)=\overline{L(p)}$; apply it entry by entry to the $2j$-boson projector to get $\Gamma_{2j}=L(P^{\otimes2j})$, which
for a true preparation is $\int P^{\otimes2j}d\mu$. Up to a fixed change of basis, the matrix of averages
of products of sphere polynomials of degree at most $j$, one factor conjugated, is the **partial
transpose of $\Gamma_{2j}$ on its first $j$ bosons** ([rb-beyond]{.node}, Statement 2; **accepted**;
Bohnet-Waldraff, Braun and Giraud give it in Pauli coordinates, their 2016 paper, Eqs. (14), (25),
and in the language of the truncated moment problem, their 2017 paper, Sec. IV C): one pure state's
projector, partially transposed, is the projector onto $\bar\psi^{\otimes j}\otimes\psi^{\otimes j}$, whose
entries are exactly those products. So the sphere's Toeplitz condition is "positive, and positive after
partial transposition". At degree three it is exact on the cut of one boson against two:
$\Gamma_3\succeq0$ and $\Gamma_3^{T_1}\succeq0$ characterise the sphere moments (Statement 3, using Eckert,
Schliemann, Bruß and Lewenstein, Theorem 6.2; as a moment theorem on the sphere this is
Bohnet-Waldraff, Braun and Giraud 2017, Sec. V, Theorem 3 and Eq. (39)). At degree four it fails: the four-qubit state of Tura,
Aloy, Quesada, Lewenstein and Sanpera (2018, Example E.1) passes positivity, the balanced cut $2|2$ and
the unbalanced cut $1|3$ at the centre, and the node builds a quartic cost, strictly positive on the
sphere, to which that state assigns cost zero. This rules out the four-copy test only: whether some
other finite semidefinite programme describes the sphere moments of degree four or five is left open by the cited results. From
degree six on none does (Scheiderer, *Spectrahedral shadows*, Corollary 4.24, applied to the projection
onto the disc).

For one fixed polynomial cost and one fixed state, more bosons repair the test: at some finite order
$j$, depending on the cost and the state, the relaxation gives the roof exactly (Statement 5, from
Scheiderer 2006, Corollary 3.4). For separability, with no cost, the hierarchy of more bosons is the
PPT symmetric extension of Tóth and Gühne (2009) and the moment hierarchy of Bohnet-Waldraff, Braun
and Giraud (2017, Sec. III C, Theorem 2, and Sec. III D); what is stated here and in the node is its use for a
roof. On a compact set cut out by finitely many polynomial inequalities
$g_i\ge0$ with a boundedness certificate (Assumption 3.1 of Laraki and Lasserre, supplied by adding
$R^2-|x|^2\ge0$ for a containing ball), their Theorem 3.2(a) gives increasing semidefinite lower
bounds that converge to the convex envelope of a polynomial cost at each mean.

## What is checked and what is not {#sec-checked}

**Computed three ways.** The roofs of the five example costs at 577 states were computed by three
implementations sharing no code, each interior value bracketed by a preparation above and
a plane below. The three agree to $1.9\times10^{-13}$, the
core bracket is at most $3.8\times10^{-14}$, and the closed forms $z^2$ and $F(|x|)$ hold to $10^{-14}$
(`runs/rebit/{core,astra,neon}/roof.csv` and `runs/rebit/core/checks.json`, read by
`scratch/rebit-paper/numbers.py`). These are floating-point estimates, not proofs (the
mean is met to solver tolerance, the minimum of $f-y$ is not certified), and cover the five roofs only.

**Reviewed.** [rb-setup]{.node}, [rb-toeplitz]{.node}, [rb-shape]{.node}, [rb-schur]{.node}, [rb-closed]{.node}, [rb-real]{.node}, [rb-bosons]{.node}, [rb-formation]{.node}, [rb-analysis]{.node}, [rb-symplectic]{.node}, [rb-table]{.node} and [rb-beyond]{.node} are **accepted** in `dag.md`: an independent reviewer from another model provider accepted the proof. Every status word in this paper is generated from `dag.md` by `scratch/rebit-paper/status.py`. **This paper itself** had three independent readings by a model from another provider; the third found no false statement once the eleven sentence edits it named were made, and they are made here.

## Sources {.unnumbered #sec-sources}

Read in local copies by the node authors, at these places:
Sanyal, Sottile and Sturmfels, *Orbitopes* (arXiv:0911.5436), Theorem 5.2, Eqs. (5.2), (5.4),
Corollaries 5.3–5.4 ([rb-toeplitz]{.node}, [rb-shape]{.node}, [rb-bosons]{.node}); Simon, "OPUC on one
foot" (arXiv:math/0502485), Theorems 2.1, 2.3, 3.1, and Mörters and Peres, *Brownian motion*, Theorem
3.44 ([rb-schur]{.node}); Ghomi on boundary torsion, Lemma 2.2, Notes 2.5–2.6, and Bakry and Zribi on
the deltoid, Eqs. (3.1), (3.2), (3.4) ([rb-shape]{.node}); Uhlmann, *Roofs and convexity* (arXiv:1108.3218), Example 2.1, Eqs.
(6)–(10) ([rb-closed]{.node}), Proposition 4 ([rb-symplectic]{.node}); Halvorson (quant-ph/0310001),
Theorem 1 ([rb-setup]{.node}); Oberman and Silvestre (arXiv:1007.0773), Definition 2.1, Theorems 2.2,
3.2, Wainwright and Jordan, Proposition 2 ([rb-analysis]{.node}); Tóth, Moroder and Gühne
(arXiv:1409.3806), Eq. (10), Benavides-Riveros, Wolff, Marques and Schilling (arXiv:2002.06943), Eqs.
(A2)–(A3), Wang and Mølmer (quant-ph/0106145) ([rb-bosons]{.node}); Wootters (1998), Eqs. (6)–(10),
Vidal, Dür and Cirac (2002), Example 1, Eqs. (2)–(4), (7)–(12), Hayden, Horodecki and Terhal (2001),
Theorem 1, Eq. (7) ([rb-formation]{.node}); Vollbrecht and Werner (quant-ph/0010095)
([rb-real]{.node}); Loustau, *Hyperbolic geometry*, Verstraete, Dehaene and De Moor (quant-ph/0011111)
([rb-symplectic]{.node}); Osborne, PRA 72, 022309 (2005), Theorem 1, Bohnet-Waldraff, Braun and Giraud,
PRA 94, 042343 (2016) (arXiv:1606.07635), Eqs. (14), (25), Eckert, Schliemann, Bruß and Lewenstein (2002), Theorem 6.2, Tura, Aloy, Quesada,
Lewenstein and Sanpera (2018), Example E.1, Scheiderer (2006), Corollary 3.4, and *Spectrahedral
shadows*, Corollary 4.24, Laraki and Lasserre (2008), Assumption 3.1, Theorem 3.2, Blekherman, Smith and
Velasco, Theorem 1.1, Doherty, Parrilo and Spedalieri, Theorem 1 ([rb-beyond]{.node}).

Added on 2026-12-13 from the prior-art survey (`explore/prior-art/`), read in local copies under
`refs/` at these places. C. M. Caves, C. A. Fuchs and P. Rungta, "Entanglement of formation of an
arbitrary state of two rebits", *Found. Phys. Lett.* **14**, 199–212 (2001), arXiv:quant-ph/0009063,
Eqs. (2.18)–(2.24), (3.1), (3.2) (@sec-formation). H. Halvorson, "Remote preparation of arbitrary
ensembles and quantum bit commitment", *J. Math. Phys.* **45**, 4920–4931 (2004),
arXiv:quant-ph/0310001, Eq. (2) and the paragraph after it; M. E. Shirokov, "On properties of the
space of quantum states and their application to the construction of entanglement monotones",
*Izv. Math.* **74**, 849–882 (2010), arXiv:0804.1515, Eq. (10) (@sec-setup). C. L. Benavides-Riveros,
J. Wolff, M. A. L. Marques and C. Schilling, "Reduced density matrix functional theory for bosons",
*Phys. Rev. Lett.* **124**, 180603 (2020), arXiv:2002.06943, App. B 2, Eqs. (B9)–(B11); G. Tóth and
J. Pitrik, "Quantum Fisher information and separable energy minima in spin systems",
arXiv:2605.03022 (2026), Eqs. (5), (6), (10), (S74); L. Qian and T. Zhang, "Bound entanglement as a
trigonometric moment problem", arXiv:2611.24473 (2026), Definition 1, Eq. (1), Proposition 2
(@sec-bosons). F. Bohnet-Waldraff, D. Braun and O. Giraud, "Entanglement and the truncated moment
problem", *Phys. Rev. A* **96**, 032312 (2017), arXiv:1704.02277, Sec. III C, Theorem 2, Sec. III D,
Sec. IV C, Sec. V, Theorem 3, Eq. (39); G. Tóth and O. Gühne, "Entanglement and permutational
symmetry", *Phys. Rev. Lett.* **102**, 170503 (2009), arXiv:0812.4453, the definition of the PPT
symmetric extension (@sec-beyond). The introduction's full list of references is in
`overview/introduction/revision.md`.
