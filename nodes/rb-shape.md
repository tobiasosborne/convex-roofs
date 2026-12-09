---
id: "rb-shape"
title: "The roof as a surface over the disc"
status: "accepted"
status_note: "Round 2 returned ACCEPT. The author's responses follow the node."
depends: "The rebit dictionary. [rf-duality]{.node}, Statements 1–2 (convex hulls and supporting planes). [rb-toeplitz]{.node}, Statements 1 and 4 (nonnegative gaps and optimal laws)."
source: "nodes/rb-shape.md"
---

For the cost $\cos 4\theta$, four pure states cost $-1$. Their mixtures fill a square. Beyond each side, a single pair of pure states prepares the cheapest mixture, and the pair moves out towards the rim. A quartic can also have two triangular faces. Between them there must be room for other chords, because two different flat faces cannot even share a vertex. Statements 7 and 8 decide the shape from the coefficients for every cubic and quartic, including collisions of contacts. Cubics have a single inequality. Quartics have a finite polynomial root test. On the curved pieces the general answer gives the chord through each rim point. Closed roof formulas here cover quadratics and the special costs in Statements 4 and 5.

::: {.hyp #H1}

Write $m=z+ix$ for the Bloch number of $\rho=(I+zZ+xX)/2$, identify the plane with $\mathbb C$, and put $p_\theta=e^{i\theta}$. A probability measure on the circle has mean $m$ when $\int p_\theta\,d\mu=m$. Its cost is $\int f(\theta)\,d\mu$. The least such cost is $R_f(m)$.

:::

::: {.hyp #H2}

The real cost $f$ is a trigonometric polynomial, with $\widehat f_\ell=(2\pi)^{-1}\int_0^{2\pi}f(\theta)e^{-i\ell\theta}\,d\theta$. Unless the affine case is specified separately, its actual degree is $k\ge2$.

:::

## The pieces and their supporting planes

::: {.statement title="1. Chords, polygons and the rim"}

Under [H1]{.usehyp} and [H2]{.usehyp}, the graph of $R_f$ is the lower boundary of the convex hull of $(\cos\theta,\sin\theta,f(\theta))$. A plane $y(m)=a+\operatorname{Re}(\bar b m)$ below the circle graph has *contacts* at the circle points where $y=f$. The full set where $R_f=y$ is the convex hull of its contacts.

Each point of the **open** disc lies in exactly one such full contact hull for a plane attaining the roof there. It is either a chord with two contacts, or a flat polygon with $r$ contacts as vertices, $3\le r\le k$. This convention assigns polygon sides to their polygon. On a two-contact chord and on the open side of a polygon the unique optimal law has the two endpoints with the usual linear weights. Inside a polygon all laws on its vertices with the prescribed mean are optimal, and some such law uses at most three vertices. The weights are unique in a triangle and nonunique at every interior point of a polygon with four or more vertices.

At each mixed state the roof is affine on a segment passing through the state in its relative interior. Wherever the roof has a Hessian, that matrix has a zero eigenvalue.

Every point on the circumference has the unique law concentrated there and roof value $f(\theta)$. A boundary point belongs to at most one contact hull with more than one vertex. The roof approaches each rim value continuously. An affine cost has its own single piece, the entire disc, and every feasible law is optimal.

:::

::: proof

::: {.step #s1}

Lift means and costs together.

::: pf

Finite ensembles give exactly the convex hull $K$ of the space curve. In $\mathbb R^3$, any finite average reduces to at most four points by affine dependence and deletion of a weight ([rf-duality]{.node}, Statement 1, first proof step). Hence $K$ is compact. A general law is approximated in mean and cost by finite sums, by uniform continuity, so gives a point in $K$ too. Each vertical section is a closed interval and its bottom is the minimum. At $|m|=1$, the identity $\int|p_\theta-m|^2\,d\mu=1-|m|^2$ forces the point mass. More generally, for a fixed rim point $p$ and a law of mean $m$, $\int|w-p|^2\,d\mu=2(1-\operatorname{Re}(\bar p m))$. Factoring $w^n-p^n$ gives $|f(w)-f(p)|\le L|w-p|$ in circle-point notation, with $L=2\sum_{n=1}^k n|\widehat f_n|$. Averaging and using Cauchy–Schwarz bounds the deviation of the cost from $f(p)$ by $L\sqrt{2(1-\operatorname{Re}(\bar p m))}$.
:::
:::

::: {.step #s2}

There is an affine supporting plane at every lower point above the open disc.

::: pf

Separate points just below $(m,R_f(m))$ from the compact convex hull by their nearest points in $K$. The unit normals directed into $K$ have a convergent subsequence. Its limit gives a lower supporting plane at the lower point with nonnegative vertical coefficient (compare the separating inequality at the lower point itself). A zero vertical coefficient would support the disc at an interior point. Division by the positive coefficient gives $y$. This is the finite-dimensional argument of [rf-duality]{.node}, Statement 2. For a supporting plane, [rb-toeplitz]{.node}, Statement 4, characterises the optimal laws as exactly the feasible laws carried by its contacts.
:::
:::

::: {.step #s3}

The contact hull and all its optimal laws follow from the zeros.

::: pf

For a non-affine cost, [rb-toeplitz]{.node}, Statement 1, bounds the number of zeros of the nonnegative gap by $k$. By Step 2 their convex hull is precisely the set where the plane attains the roof. Strict convexity of the disc makes every contact a vertex. The three-atom bound is [rb-toeplitz]{.node}, Statement 4. A triangle's barycentric weights are unique by affine independence. To give every vertex positive weight at an interior mean of an $r$-gon, subtract a small share of the vertex centroid and renormalise the remaining mean, which is still inside. For $r>3$ an affine dependence then permits small weight changes in both directions. On an open side only its two endpoints can receive mass, by evaluating the linear function maximised on that side.
:::
:::

::: {.step #s4}

Two contacts determine the plane uniquely, even if only one of them is known in advance to be common to two contact hulls.

::: pf

At a given contact $p_\alpha$, all touching affine functions have the same value and the same angular derivative $f'(\alpha)$. Writing $u=\operatorname{Re}(\bar b p_\alpha)$ for their radial slope, they restrict to
$$
y(p_{\alpha+d})=f(\alpha)+f'(\alpha)\sin d-u(1-\cos d).
$$
At every $d\not\equiv0$ this is strictly decreasing with $u$. If a lower plane meets a second point, every larger slope gives only the first contact and every smaller slope violates the bound. So only one lower plane through $p_\alpha$ can have another contact. At a mixed state every optimal ensemble has at least two distinct support points. Any two attaining planes contain those same lifted points by Step 2, hence coincide. For affine $f$, the boundary data themselves extend to the stated plane.
:::
:::

::: {.step .qed}

::: pf

Steps 1–4 give the covering and uniqueness. Any open part on which the roof agrees with an affine function lies in a single contact hull because a supporting plane at an interior point of that part must agree with the affine function in both slope directions. At every mixed state the roof is affine along a nontrivial segment passing through the state in its relative interior. The second derivative in that direction is zero. Convexity makes the Hessian positive semidefinite wherever it exists, so the direction belongs to its kernel.
:::
:::
:::

::: {.statement title="2. How many flat polygons"}

Assume [H1]{.usehyp} and [H2]{.usehyp} with actual degree $k\ge2$. When at least one polygon is present, let $r_j$ be the vertex counts of the distinct polygons and $U$ the number of local minima of $f+f''$ around the circle. Then
$$
\sum_j(r_j-2)\ \le\ U-2\ \le\ k-2 .
$$
Here $U$ counts upward sign changes of the derivative $f'''+f'$. Adding an affine cost changes $f+f''$ only by a constant. For the lifted curve $\gamma=(\cos\theta,\sin\theta,f)$, expanding $\det(\gamma',\gamma'',\gamma''')$ gives $f'''+f'$. Dividing by the positive $|\gamma'\times\gamma''|^2$ gives the torsion, which measures the signed twist of the curve. In particular there are at most $k-2$ polygons. The count with weights is sharp, and the count of polygons is sharp as well.

:::

::: proof

::: {.step #p2-s1}

Count the leaves of the supporting-slope tree.

::: pf

By Statement 9, $\sum_j(r_j-2)=\#\{\text{singletons}\}-2\le U-2$, since every singleton is a distinct minimum of $f+f''$. Upward and downward sign changes of $f'''+f'$ alternate among at most $2k$ zeros, so $U\le k$.
:::
:::

::: {.step #p2-s2}

Both bounds can be attained.

::: pf

For $f=\cos k\theta$ the plane of height $-1$ gives one $k$-gon when $k\ge3$, attaining the weighted count.

For the unweighted count, start with these $k$ equally spaced minima and perturb the cost to $\cos k\theta+\epsilon v(\theta)$. Choose the trigonometric polynomial $v$ to equal $-1$ at the first minimum $\alpha$ and $0$ at the other minima, for instance $v=-|\sum_{\ell=0}^{k-1}e^{i\ell(\theta-\alpha)}|^2/k^2$. On the finite set of vertices these first-order heights give $k-2$ strict triangular lower faces. Indeed the plane through the lowered vertex and either consecutive pair among the other $k-1$ is zero on that pair's line and negative at every remaining vertex. Here a triangulation by diagonals from one vertex is used only for the finite set.

For each of those triangles, adjust its three angles and its plane so that values and angular slopes agree. At $\epsilon=0$ the linearised value equations in the plane coefficients are invertible because the three vertices are noncollinear. The angular changes drop out of these equations at the minima. In the three derivative equations their coefficients are $k^2$ on the diagonal. Thus the six equations $G(X,\epsilon)=0$ give nearby adjusted angles and plane coefficients $X$. For the local existence argument take the invertible derivative $J=G_X(X_0,0)$ and iterate $X\mapsto X-J^{-1}G(X,\epsilon)$ on a small closed ball about the old solution $X_0$. By continuity its derivative in $X$ has norm below $1/2$ there, and for small $\epsilon$ it moves the centre by less than half the radius. Iteration stays inside and converges by a geometric series to the unique zero. The displacement is $O(\epsilon)$ by the same series. Expanding $G$ at $(X_0,0)$ then gives the first derivative of the solution there. The plane's first derivative in $\epsilon$ is the finite triangular plane just described. Around every old minimum the residual still has positive second derivative. Its local minimum is zero at the three chosen contacts, and at each other old minimum its local minimum value has strictly positive first derivative in $\epsilon$. Away from these neighborhoods the original residual has a positive minimum. Thus all $k-2$ triangles are true lower faces for sufficiently small $\epsilon>0$. For $k=2$ the bound is attained by every genuine quadratic.
:::
:::

::: {.step .qed}

::: pf

This gives the degree bound and its sharpness for every $k\ge2$.
:::
:::
:::

## Following a chord from the circumference

::: {.statement title="3. The other end of the chord"}

Under [H1]{.usehyp} and [H2]{.usehyp} with $k\ge2$, fix a rim angle $\alpha$. The other contacts can be found by maximising a single trigonometric polynomial of degree $k-1$ in the relative angle $d$.
$$
\begin{aligned}
B_\alpha(d)&=\frac{f(\alpha)+f'(\alpha)\sin d-f(\alpha+d)}{1-\cos d},
& B_\alpha(0)&=-f''(\alpha),\\
B_\alpha(d)&=2\operatorname{Re}\sum_{n=1}^{k}\widehat f_n e^{in\alpha}
\left(n+2\sum_{j=1}^{n-1}(n-j)e^{ijd}\right).
\end{aligned}
$$
The plane through $p_\alpha$ with radial slope $\max B_\alpha$ has precisely $p_\alpha$ and the $p_{\alpha+d}$ for its nonzero maximisers as contacts. Thus a rim point either has a unique partner, is a polygon vertex, or is an endpoint where chords shrink to a point. Call the latter a *singleton*. The rule includes contacts of order four or more.

Remove the polygon vertices and the singletons from the circle. The remaining open arcs are paired. On a paired pair of arcs, the chord endpoints move continuously in opposite circular orders, from one limiting chord or point to the other. The limiting objects are polygon sides and singletons. The motion is smooth when both contact zeros are double. Chords in one family can change direction. No open part of the non-affine roof is ruled by chords all sharing a boundary point. In the affine case all chords are optimal and an open disc can indeed be swept by chords from a fixed rim point.

:::

::: proof

::: {.step #p3-s1}

The maximum is the smallest admissible radial slope.

::: pf

Subtract the plane in Statement 1, Step 4, from the cost. The difference is $(1-\cos d)(u-B_\alpha(d))$. Taylor expansion gives the value at zero. For $v=e^{id}$, apply the quotient to the $n$th exponential and use
$$
\frac{2v(v^n-1)-n(v^2-1)}{(v-1)^2}
=n+2\sum_{j=1}^{n-1}(n-j)v^j.
$$
This gives the displayed polynomial, whose top coefficient is nonzero. Its maximum can be found among the zeros of its derivative, obtained by multiplying by $v^{k-1}$ and keeping the unit roots of the resulting polynomial of degree $2k-2$. The contact rule follows. The maximum is continuous in $\alpha$ by uniform continuity of $B$ on the two circles.
:::
:::

::: {.step #p3-s2}

Each gap between successive contacts of a plane contains a local minimum of $f+f''$. There are finitely many polygons and singletons, and the singletons are exactly the limits of shrinking chords.

::: pf

Rotate the angle so $t=\tan(\theta/2)$ stays finite on the closed arc. In these coordinates $h(t)=(1+t^2)(f-y)(2\arctan t)$ is positive inside and has an even-order zero at each end. Thus $h''$ is positive just inside each end and negative somewhere between them, since $h'$ takes positive then negative values. Consequently $h'''$ takes a negative value followed by a positive one. Differentiating gives
$$
h'''(t)=\frac{8}{(1+t^2)^2}(f'''+f')(2\arctan t).
$$
The zeros of this nonzero trigonometric polynomial in the angle are isolated, so the arc contains an upward sign change of $f'''+f'$.

There are finitely many polygons. For each polygon mark a minimum in each of three different gaps between its vertices. Another polygon has all its vertices in one gap of the first by Statement 1. At least two of the three marks therefore lie in the same gap of the other polygon. The triple identifies the first polygon, and there are only finitely many triples.

At a point with no partner the only maximum occurs at $d=0$. The supporting residual $f-y$ then vanishes to order at least four there, by the quotient in Step 1 and nonnegativity. Its first and third derivatives vanish, giving $f'''+f'=0$ there because $y'''+y'=0$. Hence there are at most $2k$ such points.

Suppose two endpoints tend to the same $p$. The short open arc between them contains one of the finitely many zeros of $f'''+f'$, so for all sufficiently late chords $p$ itself lies in that open arc. Any chord from $p$ to a different fixed boundary point would then cross these chords in the open disc, contradicting uniqueness in Statement 1. Thus $p$ has no partner. Conversely, approaching a singleton through ordinary rim points forces their partners to tend to it, by Step 1 and compactness.
:::
:::

::: {.step #p3-s3}

The remaining arcs are continuously paired, and their limiting chords bound the polygons.

::: pf

After the polygon vertices and the finitely many singletons are removed, each remaining point $p$ has exactly one partner $q$. For a sequence of ordinary points tending to $p$, Step 2 excludes convergence of their partners to $p$. Every subsequential partner limit must be $q$ by continuity of the plane in Step 1. Thus the partner map is continuous, and it is its own inverse. If the removed set were empty, the continuous separation of paired points would have a positive minimum. At a chord of least shorter angular separation, a point strictly inside its shorter arc must have its partner in that same arc to avoid crossing, contradicting minimality.

It follows that the map permutes the open arc components. An arc mapping to itself would give a continuous one-to-one self-map of an interval, hence a monotone map. An increasing involution fixes every point, and a decreasing involution has a fixed point by the intermediate value theorem. Either is impossible. Between distinct paired arcs the circular orders are opposite, since alternating endpoints give crossing chords. The monotone maps have endpoint limits. By Step 2 an equal pair of limits is a singleton. Distinct limits must be contacts of one plane by Step 1 and must be polygon vertices, since each limit is a removed point. The approximating chords avoid the polygon interior, so their limit cannot contain a point of the open polygon. Its endpoints must therefore be consecutive vertices. Varying the mixture weight fills each straight chord, and Statement 1 accounts for every point left outside the closed polygons.

In particular, at a polygon vertex the one-sided limits of the partner are its two neighbors. Each approaching chord stays in the corresponding gap because the polygon sides cannot be crossed.

At a double contact at the second endpoint, $B_\alpha''(d)=-(f-y)''(\alpha+d)/(1-\cos d)<0$. With double contacts at both ends the maximum is isolated from competitors, including $d=0$. The derivative $B_\alpha'$ is strictly decreasing near its zero there. Taking difference quotients for its unique nearby zero gives $d'=-(\partial_\alpha B_\alpha')/B_\alpha''$, and repeated differentiation gives all higher derivatives. A higher-order contact must be a zero of $f'''+f'$, so only finitely many rim points can be such exceptions.
:::
:::

::: {.step .qed}

::: pf

The lifted mixtures interpolate both coordinates and cost on one line. The unique multi-contact plane at a fixed rim point has at most $k$ circle contacts by Statement 1. Thus even allowing internal polygon diagonals gives only finitely many optimal pure-endpoint chords through a fixed pure state.
:::
:::
:::

## Quadratics, the triangle and the square

::: {.statement title="4. All quadratics and the two regular polygons"}

Assume [H1]{.usehyp} and [H2]{.usehyp}. For actual degree $k=2$, choose $\alpha$ so $\widehat f_2=|\widehat f_2|e^{-2i\alpha}$ and put $u=\operatorname{Re}(e^{-i\alpha}m)$. Then
$$
R_f(m)=\widehat f_0+2\operatorname{Re}(\widehat f_1 m)
       -2|\widehat f_2|+4|\widehat f_2|u^2 .
$$
The optimal chords are the parallel slices $u=\text{constant}$. In particular $R_{\cos^2\theta}(m)=z^2$.

For $f=\cos n\theta$, $n=3,4$, set $t_j=\operatorname{Re}(e^{-2\pi i j/n}m)$, $0\le j<n$, $t=\max_j t_j$, and $b_n=\cos(\pi/n)$. The polygon of height $-1$ has vertices at angles $(2j+1)\pi/n$. On the whole disc,
$$
R_f(m)=
\begin{cases}
-1 & t\le b_n,\\
4t^3-3t & t>b_n,\quad n=3,\\
8t^4-8t^2+1 & t>b_n,\quad n=4 .
\end{cases}
$$
Beyond side $j$ the chords $t_j=t$ are parallel to it, with endpoints at angles $2\pi j/n\pm\arccos t$. The chord on the side itself also gives the limiting optimal law there.

:::

::: proof

::: {.step #p4-s1}

A quadratic depends, up to affine terms, on the square of one real coordinate.

::: pf

On the rim the second harmonic is $2|\widehat f_2|(2u^2-1)$. The mean of a square is at least the square of its mean, with equality only at constant $u$. The endpoints of that slice attain equality for every state on it. Since $2u^2=|m|^2+\operatorname{Re}(e^{-2i\alpha}m^2)$, this is also the seed's harmonic extension minus $2|\widehat f_2|(1-|m|^2)$. At a rim point the single atom always suffices.
:::
:::

::: {.step #p4-s2}

A convex function gives the claimed values for the polygons and their caps.

::: pf

Write $T_3(s)=4s^3-3s$, $T_4(s)=8s^4-8s^2+1$, so $T_n(\cos d)=\cos nd$. Extend the restriction of $T_n$ on $[b_n,1]$ to $[-1,b_n]$ by the constant $-1$. Since $T_n'(b_n)=0$ and $T_n''$ is $24s$ or $96s^2-16$, positive on the specified interval, the extension $H_n$ is convex and nondecreasing. Thus $\max_j H_n(t_j)$ is convex on the disc. On the circle the closest axis has angular distance $d\le\pi/n$, giving $T_n(\cos d)=f$, hence a lower bound for every mean.

The half-planes $t_j\le b_n$ meet in the stated regular polygon. Every point there is a mixture of the minima. The circular caps outside its sides have disjoint interiors. In a cap a line of fixed $t_j$ joins the two stated circle points of the same cost and fills the slice by mixing them. This attains the convex lower bound throughout.
:::
:::

::: {.step .qed}

::: pf

Statement 1 gives the optimal laws and excludes other two-dimensional pieces. The strict curvature of $T_n$ on each cap also shows directly that a planar patch cannot extend past its side.
:::
:::
:::

## A square splits and the triangles disappear

::: {.statement title="5. A quartic transition, including the intervening chords"}

Under [H1]{.usehyp} and [H2]{.usehyp}, take the degree-four cost $f_t(\theta)=-\cos4\theta+t\cos2\theta$, $t\in\mathbb R$. At $t=0$ the square has corners $1,i,-1,-i$ and Statement 4 applies after rotation. For $0<t<20$, let $a\in(0,1)$ solve $t=8a+12a^2$ and let $\eta=\arccos a$. The right triangle has vertices at angles $0,\eta,-\eta$, and the left triangle is its negative. On each, the roof is the plane interpolating the three costs. The open strip $|z|<a$ between them is ruled by the parallel chords $z=\text{constant}$, with roof
$$
F_t(z)=-8z^4+(8+2t)z^2-1-t .
$$

In the cap between angles $0$ and $\eta$, write the two ends of a chord as $\beta-\delta,\beta+\delta$. The full family from the side to the rim is
$$
\cos(\eta/2)\le s\le1,\qquad
\delta=\arccos s,\qquad
\beta=\tfrac12\arccos\!\left(\frac{t}{24s^2-4}\right).
$$
The roof on each chord linearly interpolates its endpoint costs. Reflection in the coordinate axes gives the other three caps. For $t\ge20$ the entire roof is $F_t(z)$ and all chords have constant $z$. For negative $t$ rotate the tiling for $|t|$ by $\pi/2$.

As $t$ approaches zero from a fixed side, the triangles converge to the two halves of the square. The separating strip opens along one diagonal for $t>0$ and along the other for $t<0$. At $|t|=20$ each triangle shrinks to a rim point. Inside a cap for $0<t<20$ the direction of the chord changes with $s$.

:::

::: proof

::: {.step #p5-s1}

A factorisation gives both triangular planes and all the middle chords.

::: pf

On the rim $f_t=F_t(z)$. The tangent line $L$ to $F_t$ at $z=a$ satisfies
$$
F_t(z)-L(z)=8(1-z)(z+1+2a)(z-a)^2 .
$$
The quartic and quadratic coefficients agree by the equation for $a$, the cubic coefficients vanish, and value and derivative agree at $a$. The gap is nonnegative on $[-1,1]$ with exactly the zeros $1,a$, giving three circle contacts. Reflection gives the other triangle. On $[-a,a]$ the second derivative $16+4t-96z^2$ is positive, since its minimum there is $16(1-a)(1+3a)$. Extend $F_t$ from this interval by its two tangent lines. The result is convex and below the rim cost, and is attained by vertical chords in the middle strip. At $t\ge20$ the second derivative is nonnegative on all of $[-1,1]$, positive on its interior, so the same argument gives the entire roof including the threshold.
:::
:::

::: {.step #p5-s2}

The two triangles leave four caps in addition to the strip. Each cap has the stated chords.

::: pf

There is no room in Statement 2 for another polygon. In the cap bounded by the triangle side joining angles $0,\eta$, the endpoints of every full chord lie in $(0,\eta)$, since no chord can cross the side or share its endpoints. Write them as $\beta\pm\delta$. Equality of the heights and derivatives of one affine function at the two ends requires
$$
(f_t(\beta+\delta)-f_t(\beta-\delta))\cos\delta
=(f_t'(\beta+\delta)+f_t'(\beta-\delta))\sin\delta .
$$
This follows by writing the affine function as $A+B\cos(\theta-\beta)+C\sin(\theta-\beta)$. For $\cos n\theta$ the difference of the two sides is $2\sin(n\beta)$ times $n\cos(n\delta)\sin\delta-\sin(n\delta)\cos\delta$. This last expression is $-\sin^3\delta$ times the derivative, in $s=\cos\delta$, of $\sin(n\delta)/\sin\delta$. For $n=2,4$ the two ratios are $2s$ and $8s^3-4s$. Consequently $t=(24s^2-4)\cos2\beta$, using $0<\beta<\eta<\pi/2$.

All intermediate $s$ occur. As an interior mean moves in the cap, its chord endpoints vary continuously as an unordered pair. Indeed any limiting pair must span its limiting mean and must be contacts of one plane by Statement 3, Step 1. An interior mean in the cap has only one such chord. At the open side the two limiting endpoints must be the endpoints of the side. The rim arc contains a singleton, since otherwise the partner map would be a fixed-point-free involution of this same open interval, excluded in Statement 3. Approaching that singleton shrinks the chord. The cap is connected, so $s$ ranges from $\cos(\eta/2)$ to $1$, including the two limits. As $s$ increases, $t/(24s^2-4)$ decreases from $t/(8+12a)=a$ to $t/20$, with $0<t/20<a<1$. At the side $\beta=\delta=\eta/2$. At each $s$ the equation has precisely one $\beta$ in the cap. This proves sufficiency as well as necessity.
:::
:::

::: {.step .qed}

::: pf

The limit $a\downarrow0$ gives the two halves of the square and $a\uparrow1$ collapses the triangles. A quarter turn preserves $\cos4\theta$ and changes the sign of $\cos2\theta$.
:::
:::
:::

## The generic quartic in the project table

::: {.statement title="6. Two different triangles for the specified cost"}

Under [H1]{.usehyp} and [H2]{.usehyp}, take the quartic $\mathtt{q4}$ defined by the `cost` entry in `runs/rebit/core/pictures/q4.json`. Write it as $f(\theta)=\operatorname{Re}\sum_{n=1}^4 A_n w^n$, $w=e^{i\theta}$, with $A_n=2\widehat f_n$ and
$$
(A_1,A_2,A_3,A_4)
=\left(\tfrac1{10},\,\tfrac{4-3i}{10},\,\tfrac{5+2i}{10},\,\tfrac{12-5i}{20}\right).
$$
Its lower hull has exactly two triangles. Their angles can be found as the jumps of the partner in Statement 3 at their vertices. The exact face count below uses rational inequalities. The angles and the sampled chords in the run file are numerical.

:::

::: proof

::: {.step #p6-s1}

There is an elementary test that a mean lies inside a polygon.

::: pf

Take a mean $m$ in the open disc and a chord through it with direction $d$, $|d|=1$. Both endpoints $w$ satisfy $w-d^2\bar w=m-d^2\bar m$. Set $v=d^2$. Multiplication by $w$ and averaging the resulting quadratic recurrence give all chord moments:
$$
c_0=1,\quad c_1=m,\qquad
c_n=(m-v\bar m)c_{n-1}+v c_{n-2}.
$$
Every $|v|=1$ gives a line through $m$ and the endpoints have uniquely determined weights. Thus its price $C_m(v)=\operatorname{Re}\sum A_n c_n$ accounts for every two-atom law. If one feasible ensemble is cheaper than all these prices, Statement 1 puts $m$ in the interior of a polygon.
:::
:::

::: {.step #p6-s2}

Two rational trial ensembles pass this test, and their means cannot share a plane.

::: pf

Put $u=(3+4i)/5$ and $w_0=(-4+3i)/5$. Use equal weights on $(u,\bar u,w_0)$ and on $(w_0,-u,\bar u)$, with means $m_1,m_2$ and prices $T_1,T_2$. Use the two trial affine lower bounds
$$
y_1=-21/20+x/10,\qquad y_2=-27/20-z-9x/10 .
$$
The four strict inequalities used here are $C_{m_j}(v)-T_j>0$ and $f-y_j>0$ on their respective unit circles, $j=1,2$. They are checked by the following finite rational calculation, reproduced in the Check file. For each of these real polynomials write $H(v)=\operatorname{Re}\sum b_\ell v^\ell$, expanding the recurrence in Step 1 when needed, and set $D=\sum\ell(|\operatorname{Re}b_\ell|+|\operatorname{Im}b_\ell|)$. For $L=1024$, take all points
$$
v=i^s\frac{1+i j/L}{1-i j/L},\qquad 0\le s<4,\quad 0\le j\le L.
$$
The argument of the fraction has derivative $2/(1+t^2)$ in $t=j/L$, so each angle lies within $1/L$ of the grid. For $(C_{m_1}-T_1,f-y_1,C_{m_2}-T_2,f-y_2)$ the resulting lower bounds $\min_{\rm grid}H-D/L$ exceed $1/3,1/200,1/16,1/32$, respectively. The four exact minima and derivative bounds are stored as fractions under **q4_exact_inequalities** in the run file. This check uses rational arithmetic even at the endpoints.

Finally set $m_*=(m_1+m_2)/2$. The chord price at the midpoint gives the strict gap
$$
\frac{y_1(m_1)+y_2(m_2)}2-C_{m_*}(-i)=\frac{567}{6250}>0 .
$$
The two lower bounds and this feasible midpoint chord show $R_f(m_*)<(R_f(m_1)+R_f(m_2))/2$.
:::
:::

::: {.step .qed}

::: pf

Step 1 puts both means in polygon interiors. Step 2 forces distinct polygons. Two triangles exhaust the entire quartic budget in Statement 2.
:::
:::
:::

## Deciding the shape from the coefficients

::: {.statement title="7. The triangle of a cubic"}

Under [H1]{.usehyp} and [H2]{.usehyp} with actual degree $k=3$, form
$$
S=-\frac{\widehat f_2}{2\widehat f_3},\qquad
P=-\frac{\overline{\widehat f_3}}{|\widehat f_3|},\qquad
q(w)=w^3-Sw^2+P\bar S w-P .
$$
There is a flat triangle exactly when $q$ has three distinct unit roots. Equivalently,
$$
D(S,P)=|S|^4-8\operatorname{Re}(S^3\bar P)+18|S|^2-27<0 .
$$
Its corners are the roots and its plane on the circle is $y=f-|\widehat f_3||q|^2$. The inequality describes the interior of a three-cusped curve (a deltoid) in the $S$-plane. On the smooth part of the curve two corners coincide and the contact hull of this plane is a chord. At a cusp they all coincide at a singleton. Outside the curve the roof has only chords and their rim limits. Statement 3 gives the intervening chords in every case.

:::

::: proof

::: {.step #p7-s1}

Three contacts determine the squared factor and its scale.

::: pf

By [rb-toeplitz]{.node}, Statement 1, the gap of a triangular plane is a positive multiple of $|q|^2$, where the monic cubic $q$ has the three contacts as roots. If their sum is $S$ and product is $P$, their pairwise products sum to $P\bar S$, giving the displayed $q$. On the circle $\overline{q(w)}=-\bar P w^{-3}q(w)$. The top two coefficients of $|q|^2$ are therefore $-\bar P$ and $2\bar P S$, in decreasing order. Matching them to $\widehat f_3,\widehat f_2$ fixes the positive multiplier, $P$ and $S$ as stated. Conversely, for these choices the same polynomial identity holds by its coefficients. Subtracting $|\widehat f_3||q|^2$ leaves only the constant and first harmonics. This is a lower plane, and its contacts are exactly the unit roots. Statement 1 identifies their hull.
:::
:::

::: {.step #p7-s2}

The discriminant separates the circle-root configurations.

::: pf

Choose any $\eta^3=P$ and write $w=\eta v$, $A=S/\eta$. The new monic polynomial is $v^3-Av^2+\bar A v-1$. Its roots come in pairs $v,1/\bar v$, counting multiplicity. Expanding the product of the three squared pairwise differences (the discriminant) gives $|A|^4-8\operatorname{Re}(A^3)+18|A|^2-27=D(S,P)$. At a repeated root the discriminant vanishes. Such a root $u$ must be on the circle since a repeated off-circle pair would require degree four. The third root is $u^{-2}$, so the zero set is exactly $S=\eta(2u+u^{-2})$, $|u|=1$.

Along the ray $A=R e^{i\phi}$ the radial derivative of $D$ is $4R((R-3)^2+6R(1-\cos3\phi))$. Thus $D$ increases strictly from $-27$ to infinity on each ray. The parametrisation has three cusps at $u^3=1$ (there $2e^{it}+e^{-2it}=3-3t^2+it^3+O(t^4)$ after rotation). Away from the boundary the roots are simple. A unit root stays on the circle because its reciprocal conjugate must be the same nearby root. The interior is connected by radial paths to $A=0$, where all three roots are unit. The exterior is connected too. Each exterior point can move radially out to a circle of radius greater than three, beyond the whole deltoid. There three unit roots are impossible because their sum has modulus at most three, so the same holds throughout the exterior.
:::
:::

::: {.step .qed}

::: pf

Steps 1 and 2 give the sign test and the corners. With exactly two distinct unit roots the limiting plane has two contacts. At a triple root its gap has order six, so its slope equals $B_\alpha(0)=-f''(\alpha)$ at its only contact. Statement 3 makes that point a singleton. Both open regimes occur, for instance at $S=0$ and at $|S|>3$.
:::
:::
:::

::: {.statement title="8. All quartic shapes and a finite test for their corners"}

Under [H1]{.usehyp} and [H2]{.usehyp} with actual degree $k=4$, the possibilities are no polygon, one triangle, two triangles, or one quadrilateral. All four occur.

Choose $\phi$ with $e^{4i\phi}\widehat f_4=|\widehat f_4|$ and put $g(\theta)=f(\theta+\phi)/|\widehat f_4|$. Then $\widehat g_n=e^{in\phi}\widehat f_n/|\widehat f_4|$ and $\widehat g_4=1$. On this rim a lower plane $y$ supports a polygon exactly when its gap factors as
$$
g-y=|Q(w)|^2\bigl(2r-2\operatorname{Re}(pw)\bigr),\qquad w=e^{i\theta},
$$
where the monic cubic $Q$ has three distinct unit roots, $p$ is their product and $r\ge1$. The roots give three corners. At $r=1$ the remaining factor also vanishes at $\bar p$, which is a fourth corner if distinct.

Put $b=\widehat g_3/2$, $c=\widehat g_2$. A quadrilateral occurs exactly when $h=(c-b^2)/2$ is real and
$$
w^4+bw^3+hw^2+\bar b w+1
$$
has four distinct unit roots. They are its corners.

To find all the polygons, match the harmonics of the factored gap. Put
$$
\begin{aligned}
a(p)&=2(bp+p^4),&
d(p)&=(c-b^2)p^2+2\bar b p^3-1,\\
S&=-b-r\bar p,&
Q(w)&=w^3-Sw^2+p\bar S w-p .
\end{aligned}
$$
Keep exactly the solutions with $|p|=1$, $r\ge1$ of
$$
3r^2+a(p)r+d(p)=0,\qquad D(S,p)<0 ,
$$
where $D$ is the real polynomial of Statement 7. Step 2 lists the finite set of candidates. Count each distinct corner set once, rotate it back by $e^{i\phi}$ and restore the cost scale for the heights. Off the polygons, Statements 1 and 3 give the price by linear interpolation of the chord ends. At each rim angle the equation for the stationary points of $B_\alpha$ has polynomial degree six for quartics and four for cubics.

:::

::: proof

::: {.step #p8-s1}

Three chosen contacts leave a nonnegative factor of degree one.

::: pf

By [rb-toeplitz]{.node}, Statement 1, the gap is the squared modulus of a quartic. Factor out the monic cubic $Q$ with three chosen contacts as roots, of product $p$ and sum $S$. What remains in the gap is the squared modulus of a linear polynomial. Its first harmonic must have coefficient $-p$, since the top coefficients of the gap and $|Q|^2$ are $1$ and $-\bar p$. Writing its constant as $2r$, its minimum is $2r-2$, so $r\ge1$.

As in Statement 7, $|Q|^2=-\bar p w^{-3}Q^2$. Multiplying by the remaining factor gives the third and second coefficients of the gap as
$$
-2S-2r\bar p,\qquad
S^2+2p\bar S+4r\bar p S+\bar p^2 .
$$
Setting these equal to $2b,c$, substituting $S=-b-r\bar p$, and multiplying the second equation by $p^2$ gives the quadratic in $r$. Conversely, $D<0$ puts three distinct roots on the circle. Matching the three highest harmonics and their conjugates makes $y$ affine, and $r\ge1$ makes it a lower plane. At $r=1$ the residual zero $\bar p$ either doubles a root of $Q$, giving order-four contact, or supplies a fourth corner.

For four distinct contacts write the gap as $t|V|^2$ with $V$ monic and $t>0$. The top coefficient is $t$ times the conjugate of the root product, hence $t=1$ and the product is $1$. Thus $V=w^4+Bw^3+Hw^2+\bar B w+1$ with $H$ real. On the circle $|V|^2=w^{-4}V^2$, whose next coefficients $2B,B^2+2H$ force $B=b,H=h$. Conversely, four distinct unit roots in this short test make $g-|V|^2$ an affine lower plane with those contacts.
:::
:::

::: {.step #p8-s2}

One polynomial of degree sixteen lists all candidate products $p$.

::: pf

For a polynomial $h$ put $h^*(p)=\overline{h(1/\bar p)}$, a polynomial in $p^{-1}$. Set $L=a-a^*$ and $M=d-d^*$. For unit $p$, subtraction of the conjugate quadratic gives $Lr+M=0$. Every candidate is a unit root of the ordinary polynomial
$$
E(p)=p^8\bigl(3M^2-aML+dL^2\bigr).
$$
Indeed, for $L\ne0$ this is the quadratic with $r=-M/L$ substituted and denominators cleared. For $L=0$ the equations require $M=0$, in which case take all real roots of the original quadratic. In both cases enforce the original equation, $r\ge1$ and $D<0$.

Reflection symmetry can give double roots of $E$ at $L=M=0$, and an order-four corner can give a triple root or higher. Remove repeated factors exactly when possible, or keep near-unit candidates with a loose tolerance and refine $(r,\arg p)$ in the real and imaginary parts of the original quadratic. Decide $D<0$ exactly or with a stated error margin, leaving signs within the margin unresolved.

To check the degree even for special inputs, $L=-2p^{-4}+O(p^{-1})$, $M=O(p^{-3})$, $a=O(p)$ and $d=-1+O(p^2)$ at zero. Thus the lowest term in parentheses is $-4p^{-8}$. The expression in parentheses is fixed by the star operation: replacing $a,d$ by $a-L,d-M$ and $L,M$ by $-L,-M$ leaves it unchanged. The highest term is therefore $-4p^8$. In particular the candidate polynomial never vanishes identically.
:::
:::

::: {.step #p8-s3}

Each possible list of polygons occurs.

::: pf

By Statement 2 the sum of the numbers of corners minus two per polygon is at most two. Statement 5 supplies a quadrilateral, two triangles and no polygon. For a single triangle take $f=(1-\cos3\theta)(1+\epsilon\cos\theta)$ with $\epsilon>0$ sufficiently small. Its zero plane contacts exactly the three cube roots of unity for $\epsilon<1$. At $\epsilon=0$ the function $f'''+f'$ is $-24\sin3\theta$, with six simple zeros. Choose disjoint short closed intervals about them on which its derivative has constant strict sign. On the complement its absolute value has a positive minimum. The perturbed function and its derivative converge uniformly to the original ones. Consequently each interval still contains exactly one crossing (opposite endpoint signs and strict monotonicity) and the complement contains none. Hence $U=3$, and Statement 2 allows only the displayed triangle. The product has actual degree four for $\epsilon>0$.
:::
:::

::: {.step .qed}

::: pf

Step 1 recovers every polygon from any three of its corners and constructs a supporting plane from every retained solution. Step 2 gives a finite calculation including multiple roots. Step 3 exhausts the possibilities. The chord calculation uses Statement 3, Step 1, at the actual degree.
:::
:::
:::

## Counting the singletons

::: {.statement title="9. The supporting slopes form a tree"}

Under [H1]{.usehyp} and [H2]{.usehyp} with $k\ge2$, take the slope $b$ of the plane with radial slope $\max B_\alpha$ in Statement 3 at each rim point. These slopes form a finite tree embedded in the $b$-plane. Each paired family of chords gives one edge, an $r$-gon gives a vertex of degree $r$, and the leaves correspond one-to-one to singletons. Consequently
$$
\#\{\text{singletons}\}=2+\sum_j(r_j-2).
$$
Each singleton is a local minimum of $f+f''$. A tangent to a smooth edge, wherever its velocity is nonzero, is perpendicular to the corresponding chord.

:::

::: proof

::: {.step #p9-s1}

The sets of rim points giving the same slope are exactly the contact sets of Statement 3.

::: pf

The slope at $\alpha$ is $b(\alpha)=p_\alpha(\max B_\alpha+i f'(\alpha))$, continuous by Statement 3. Once $b$ is given, touching the rim fixes the plane's constant to $\min_\theta(f(\theta)-\operatorname{Re}(\bar b p_\theta))$. Thus equal slopes give equal planes. Conversely, at any vertex of a contact hull with at least two vertices, Statement 1, Step 4, forces that plane to be the one selected by Statement 3. Singletons give the remaining one-point sets.
:::
:::

::: {.step #p9-s2}

The paired arcs give the edges and determine their endpoint degrees.

::: pf

By Statement 3 there are finitely many pairs of open arcs. One arc from each pair maps injectively to the slopes of its chords by Step 1, and its partner maps onto the same set. Its two limits are sides of polygons or singletons. Take one closed interval for each pair and identify endpoints giving the same limiting slope. Step 1 and continuity give a continuous bijection from this compact graph onto the slope image in the plane, hence a homeomorphism.

At a singleton, the two adjacent arcs must be paired because their partners tend to that same point and no arc pairs with itself. They give a single incident end. At an $r$-gon, the two arcs approaching the endpoints from outside any one side pair there, by the one-sided limits in Statement 3. Each side gives one incident end, and these use all the approaches to the $r$ vertices.
:::
:::

::: {.step #p9-s3}

Every open edge disconnects the graph when cut at an interior point.

::: pf

The image of the whole circle is connected. The inverse image of an interior edge point consists of the two ends of its chord. Removing them cuts the circle into two nonempty open arcs. Their images are disjoint: a contact set meeting both arcs would span a chord crossing the removed chord, contrary to Statement 1. Each image is closed relative to the graph with the edge point deleted, since the only extra limits from the closed rim arc could be the deleted slope. Thus the cut disconnects the graph. A connected finite graph with this property has no cycle and is a tree.
:::
:::

::: {.step .qed}

::: pf

A finite tree has one fewer edge than vertices, and each edge contributes twice to the sum of the degrees. Hence $\sum_v(2-\deg v)=2$. With the degrees from Step 2 this gives the stated leaf count. At a singleton the nonnegative gap $g=f-y$ has a zero of even order $j\ge4$ by Statement 3, Step 2. In the local angular coordinate $t$ its leading term is $Ct^j$ with $C>0$. Thus $g'''+g'=f'''+f'$ changes from negative to positive there, giving the minimum. Along a smoothly moving pair of contacts $w_1,w_2$, differentiate $a+\operatorname{Re}(\bar b w_j)=f(\arg w_j)$. Tangency cancels the terms involving the motion of $w_j$. Subtracting the two identities gives $\operatorname{Re}(\overline{b'}(w_2-w_1))=0$.
:::
:::
:::

## Prior work and checks

Sanyal, Sottile and Sturmfels, *Orbitopes*, Theorem 5.2 and Corollary 5.3, represent the convex hull of a trigonometric curve as a linear image of a set of positive matrices. Their Corollary 5.4 indexes the faces before projection by subsets of at most $k$ circle points. Figure 3 (left) is exactly the quadratic lift $(\cos\theta,\sin\theta,\cos2\theta)$ of Statement 4. The right panel and its accompanying text describe triangular faces of a different space curve. In our projection, the lower plane leaves every harmonic above the first unchanged in its gap. Statements 7 and 8 use those prescribed coefficients to recover the corners. [Local copy, §5.1](../refs/sanyal-2011-orbitopes-0911.5436/paper.pdf)

The prior-work search covered *Orbitopes* and the literature on Sedykh's four-vertex theorem, torsion sign changes and supporting polygons. For a circle partition with noncrossing parts, Ghomi bounds the weighted count $T=\sum_j(r_j-2)$ by the number of one-component parts minus two. His Note 2.5 gives Umehara’s equality criterion. The parts must be closed, only finitely many may have one component, and limits of pairs from a common part must again belong to a common part. Statement 9 is that equality for the roof. Indeed, the parts are finite contact sets, their hulls are disjoint by Statement 1, and equal slopes stay equal in the limit by continuity of $b(\alpha)$. Statement 3 gives finiteness of the singletons. Ghomi also describes the tree of centres of maximal inscribed circles for a generic boundary and gives at least $2(T+2)$ torsion sign changes in his maximal-cap theorem. For the roof, Statement 9 identifies the tree in the slope plane, and Statement 2 gives the sharp bounds in terms of the Fourier degree. [Ghomi, Lemma 2.2, Notes 2.5–2.6 and Theorem 6.16](../refs/ghomi-2015-boundary-torsion/paper.pdf)

The deltoid for sums of three unit numbers of product one is also classical. Bakry and Zribi use the average $Z=(u_1+u_2+u_3)/3$. With $A=3Z$ their boundary polynomial $P(Z,\bar Z)$ satisfies $D(A,1)=-108P(Z,\bar Z)$. In Statement 7 the cost fixes the sum and product, so the interior of this same curve detects a flat triangle. [Bakry and Zribi, equations (3.1), (3.2) and (3.4)](../refs/bakry-2015-deltoid/paper.pdf)

::: check

**Check.** From the repository root run `bin/light -- .venv/bin/python -B test/rebit/rb-shape/check_rb_shape.py`. The output is `runs/rebit/rb-shape/tilings.json`. The script computes the partner from Statement 3, independently builds the lower convex hull of 6,144 sampled graph points, and compares faces, chord endpoints and heights. It checks the closed formulas for the square cost and regular polygons, follows the changing directions in Statement 5, and checks a rotated quadratic, a cubic without a polygon and a quartic with one triangle. For the project's generic quartic it locates each triangle from the jumps of the partner, matches the three heights and tangents, and checks the gap at its stationary angles. The separate rational calculation in Statement 6 uses none of the numerical faces.

The largest height differences against the sampled hull were $2.18\times10^{-6}$ or less for the four named costs and $1.28\times10^{-5}$ or less for the eleven family members, against a tolerance of $2\times10^{-5}$. The largest distance between tested ruling endpoints and sampled facet vertices for the four named costs was below $7.11\times10^{-4}$ in the unit disc. The run lists the vertices and representative ruling angles, including at the transitions, and records the tolerances and the point selections. These discrepancies and the computed coordinates are numerical. The four rational lower bounds and the strict midpoint gap are exact.

The same file records the seed and all trials in **random_count_check**. For 48 costs at each of degrees three, four and five, the script counts well-separated triangles of the sampled lower hull (an $r$-gon contributes $r-2$). It counts the local minima of $f+f''$ from the roots of its derivative and checks each for a unique radial maximum at zero. Both the bound of Statement 2 and the equality of Statement 9 held in all 144 trials. In 32 trials the bound was strict. In the 96 cubic and quartic trials the coefficient tests of Statements 7 and 8 also matched the hull count, with largest corner displacement below $5.11\times10^{-4}$ on the unit disc.

The boundary cases in **root_collision_fixtures** include an ordinary point and a cusp of the cubic deltoid, a square, an asymmetric quadrilateral, a triangle with a repeated contact root, and a chord with two order-four contacts. For the rational quartics the check removes repeated factors of the candidate polynomial exactly before locating its roots numerically. It checks the short quadrilateral criterion separately. The asymmetric example tests the phases of the complex coefficients. The full quartic test also recovers the corners for the project's generic cost.

:::

**Domain and seed corrections.** The covering and count use a non-affine trigonometric polynomial. For an affine cost the touching gap may vanish identically, giving infinitely many contacts and optimal laws with densities. Even for a genuine quadratic, the two distinct atoms in the seed's §5 occur only in the open disc. The flat triangle and square in §5 are correct.

**Proposed dictionary entries.** None. The radial slope and partner map are defined locally.

## What the qubit adds

For a qubit the graph lies over a sphere and means fill a ball. A smooth non-affine cost can agree with a plane along an entire circle. For example $f(P)=\operatorname{Tr}(ZP)^2$ has the tangent lower bound $2sz-s^2$ at height $z=s$, and mixes of that latitude fill a whole horizontal disc of value $s^2$ ([rf-duality]{.node}, opening example and Statement 3). For $|s|<1$ the rebit slice meets that latitude in two points, producing exactly the chord of Statement 4.

## Is this the natural form?

For a mean already in hand, the useful object is its optimal ensemble. To draw the whole surface, start at a pure state instead. Its value and tangential derivative are given, leaving just the radial slope to determine. The first slope that clears the whole boundary gives the other endpoint or all the corners at once. Counting the changes of sign of $f'''+f'$ then bounds how often those corners can occur, before a single plane has been computed.

## Review r1: responses

1. Replaced the low-degree sketch with Statements 7 and 8. The cubic discriminant locates the deltoid and distinguishes a collision on its smooth boundary from a triple collision at a cusp. For quartics the short four-corner test and the degree-sixteen candidate polynomial decide all four shapes, including multiple contacts. Each shape has an example. Statement 3 supplies the chords for general coefficients. Statement 9 develops candidate 2 of `explore/rebit/ideas-neon.md`, the tree of supporting slopes and its singleton count.
2. Added [rb-toeplitz]{.node} to the dependencies. Statement 1 cites its Statements 1 and 4 for the zero count and optimal laws.
3. Named [H1]{.usehyp}, [H2]{.usehyp} and the degree or fixed cost in Statements 2–9. Statement 2 specifies when the selection of polygons must be nonempty.
4. Added seeded random tests of the weighted bound, the singleton count and both coefficient tests, with collision cases tested separately. The run identifies its base commit and the digest of the actual check script.
5. Statement 2 identifies $U$ with the local minima of $f+f''$ and relates its derivative to the signed twisting of the lifted curve.
6. Added Figure 3 of *Orbitopes*, the Bose-type counts in Ghomi and the classical deltoid parametrisation. The prior-work paragraph records the search and attributes the counting principle.
7. Renamed the perturbation in Statement 2, specified contact order in Statement 3 and removed the projection aside. Statement 1 now states the Hessian consequence and uses positive semidefiniteness in its proof.
8. The ratio decreases as $s$ increases, so the interval proposed in finding 8 has its endpoints reversed. Statement 5 gives the range $[t/20,a]$ and evaluates $\beta=\delta=\eta/2$ at the side.
9. Statement 6 identifies the source record for the generic quartic and gives $A_n=2\widehat f_n$.

## Review r2: responses

1. Added local copies of Ghomi and Bakry–Zribi. The numbered citations identify Umehara's equality for the contact partition and give the scaling between the two deltoid equations.
2. Statement 8, Step 2 now treats double and triple candidate roots explicitly and gives a numerical decision rule near $D=0$.
3. Statement 9, Step 2 uses compactness to identify the finite graph with its image in the plane.
4. Statement 7, Step 2 gives the radial paths that connect the exterior.
5. Statement 8 fixes the rotation and scale by giving $g$ and its Fourier coefficients.
6. The check preserves the recorded base commit when the script and results match the previous run.
7. Statement 2 reads the bound from the leaves of Statement 9. Statement 3 proves finiteness directly from the minima between contacts, so the tree construction is independent of the bound. Statement 8 begins with the factor left after three contacts have been removed. Its zero explains both the fourth corner and the order-four contact before any elimination.
