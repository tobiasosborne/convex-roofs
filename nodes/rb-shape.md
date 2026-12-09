---
id: "rb-shape"
title: "The roof as a surface over the disc"
status: "draft"
status_note: "Not yet reviewed."
depends: "The rebit dictionary. [rf-duality]{.node}, Statements 1–4 (convex-hull and supporting-plane arguments)."
source: "nodes/rb-shape.md"
---

For the cost $\cos 4\theta$, four pure states cost $-1$. Their mixtures fill a square. Beyond each side, a single pair of pure states prepares the cheapest mixture, and the pair moves out towards the rim. A quartic can also have two triangular faces. Between them there must be room for other chords, because two different flat faces cannot even share a vertex.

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

Separate points just below $(m,R_f(m))$ from the compact convex hull by their nearest points in $K$. The unit normals directed into $K$ have a convergent subsequence. Its limit gives a lower supporting plane at the lower point with nonnegative vertical coefficient (compare the separating inequality at the lower point itself). A zero vertical coefficient would support the disc at an interior point. Division by the positive coefficient gives $y$. This is the finite-dimensional argument of [rf-duality]{.node}, Statement 2. Integrating the nonnegative gap $f-y$ gives equality exactly for laws carried by its zeros, as in Statement 3(a,b) there.
:::
:::

::: {.step #s3}

The contact hull and all its optimal laws follow from the zeros.

::: pf

Multiplying $g=f-y$ by $w^k$, $w=e^{i\theta}$, gives a nonzero polynomial in $w$ of degree $2k$. Every circle zero has even multiplicity, since $g$ is real and nonnegative and $dw/d\theta=iw\ne0$. Thus there are at most $k$ distinct contacts. This is also the zero count of [rb-toeplitz]{.node}, Statement 1 (not yet reviewed). Strict convexity of the disc makes every contact a vertex of their hull. Step 2 gives the characterisation of laws. A polygon triangulates from any one vertex. A triangle's barycentric weights are unique by affine independence. To give every vertex positive weight at an interior mean of an $r$-gon, subtract a small share of the vertex centroid and renormalise the remaining mean, which is still inside. For $r>3$ an affine dependence then permits small weight changes in both directions. On an open side only its two endpoints can receive mass, by evaluating the linear function maximised on that side.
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

Steps 1–4 give the covering and uniqueness. Any open part on which the roof agrees with an affine function lies in a single contact hull because a supporting plane at an interior point of that part must agree with the affine function in both slope directions. At every mixed state the roof is affine along a nontrivial segment passing through the state in its relative interior. Thus wherever a Hessian exists it has a zero direction, even when the transverse curvature is positive.
:::
:::
:::

::: {.statement title="2. How many flat polygons"}

Let $r_j$ be the vertex counts of the distinct polygonal pieces. If $U$ is the number of changes from negative to positive of $f'''+f'$ around the circle in increasing angle, then
$$
\sum_j(r_j-2)\ \le\ U-2\ \le\ k-2
$$
when at least one polygon is present. In particular there are at most $k-2$ polygons. The count with weights is sharp, and the count of polygons is sharp as well.

:::

::: proof

::: {.step #p2-s1}

Each open arc between consecutive contacts of one plane contains a change from negative to positive of $f'''+f'$.

::: pf

Rotate the angular origin so that a pole of $t=\tan(\theta/2)$ lies outside the closed arc. Its endpoints now have increasing finite coordinates $a<b$. Put $h(t)=(1+t^2)(f-y)(2\arctan t)$ in these rotated coordinates. Then $h>0$ inside, with zeros of even order at both ends. Its second derivative is positive just inside both endpoints and negative somewhere between them (the first derivative takes positive then negative values). Thus $h'''$ takes a negative value followed by a positive one. Direct differentiation gives
$$
h'''(t)=\frac{8}{(1+t^2)^2}(f'''+f')(2\arctan t).
$$
Indeed $(1+t^2)y$ is quadratic in $t$, and differentiating the $f$ term gives the displayed formula. A nonzero trigonometric polynomial has isolated zeros, so there is an upward sign change inside the arc.
:::
:::

::: {.step #p2-s2}

For any nonempty finite selection of polygons there are at least $2+\sum_j(r_j-2)$ disjoint arcs of this kind.

::: pf

Cut the open disc along all sides of the selected polygons. The relative interiors of sides are disjoint by Statement 1. Each successive cut splits exactly one region in two, because the side is a full chord. Form a graph with one vertex for each region and one edge for each cut, joining the two regions it separates. It is connected, and it has one fewer edge than vertices, hence is a tree. The region inside polygon $j$ has degree $r_j$. A region of degree one is bounded by one side and its outside circle arc. That arc is the gap between consecutive contacts on the side away from the polygon. These leaf arcs have disjoint interiors. In a finite tree with an edge, the number of leaves is $2+\sum_{d\ge3}(d-2)$, summing over vertices of degree $d$, as one sees by counting each edge twice. Keeping just the polygon vertices of the tree gives the bound.
:::
:::

::: {.step #p2-s3}

The degree controls the total, and both bounds can be attained.

::: pf

The nonzero trigonometric polynomial $f'''+f'$ has at most $2k$ zeros. Upward and downward sign changes alternate. Steps 1 and 2 give the bound for every finite selection, so also finiteness. For $f=\cos k\theta$ the plane of height $-1$ gives one $k$-gon when $k\ge3$, attaining the weighted count.

For the unweighted count, start with these $k$ equally spaced minima and perturb the cost to $\cos k\theta+\epsilon h(\theta)$. Choose the trigonometric polynomial $h$ to equal $-1$ at the first minimum $\alpha$ and $0$ at the other minima, for instance $h=-|\sum_{\ell=0}^{k-1}e^{i\ell(\theta-\alpha)}|^2/k^2$. On the finite set of vertices these first-order heights give $k-2$ strict triangular lower faces. Indeed the plane through the lowered vertex and either consecutive pair among the other $k-1$ is zero on that pair's line and negative at every remaining vertex. Here a triangulation by diagonals from one vertex is used only for the finite set.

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

For an angle $\alpha$, the other contacts can be found by maximising a single trigonometric polynomial of degree $k-1$ in the relative angle $d$.
$$
\begin{aligned}
B_\alpha(d)&=\frac{f(\alpha)+f'(\alpha)\sin d-f(\alpha+d)}{1-\cos d},
& B_\alpha(0)&=-f''(\alpha),\\
B_\alpha(d)&=2\operatorname{Re}\sum_{n=1}^{k}\widehat f_n e^{in\alpha}
\left(n+2\sum_{j=1}^{n-1}(n-j)e^{ijd}\right).
\end{aligned}
$$
The plane through $p_\alpha$ with radial slope $\max B_\alpha$ has precisely $p_\alpha$ and the $p_{\alpha+d}$ for its nonzero maximisers as contacts. Thus a rim point either has a unique partner, is a polygon vertex, or is an endpoint where chords shrink to a point. Call the latter a *singleton*. These three possibilities and the maximisation rule include multiple roots.

Remove the polygon vertices and the singletons from the circle. The remaining open arcs are paired. On a paired pair of arcs, the chord endpoints move continuously in opposite circular orders, from one limiting chord or point to the other. The limiting objects are polygon sides and singletons. The motion is smooth when both contact zeros are double. Chords in one family can change direction. Each lifted chord is straight, as is every affine projection of it (a projection can also be a point). No open part of the non-affine roof is ruled by chords all sharing a boundary point. In the affine case all chords are optimal and an open disc can indeed be swept by chords from a fixed rim point.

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
This gives the displayed polynomial, whose top coefficient is nonzero. Its maximum can be found among the zeros of its derivative, obtained by clearing negative powers of $v$ and keeping roots on the unit circle. The contact rule follows. The maximum is continuous in $\alpha$ by uniform continuity of $B$ on the two circles.
:::
:::

::: {.step #p3-s2}

Singletons are finite. A shrinking sequence of full two-contact chords can tend only to a singleton.

::: pf

At a point with no partner the only maximum occurs at $d=0$. The supporting residual $f-y$ then vanishes to order at least four there, by the quotient in Step 1 and nonnegativity. Its first and third derivatives vanish, giving $f'''+f'=0$ there because $y'''+y'=0$. Hence there are at most $2k$ such points.

Suppose two endpoints tend to the same $p$. The short open arc between them has a zero of $f'''+f'$ by Statement 2, Step 1. There are finitely many such zeros, so for all sufficiently late chords $p$ itself lies in that open arc. Any chord from $p$ to a different fixed boundary point would then cross these chords in the open disc, contradicting uniqueness in Statement 1. Thus $p$ has no partner. Conversely, approaching a singleton through ordinary rim points forces their partners to tend to it, by Step 1 and compactness.
:::
:::

::: {.step #p3-s3}

The remaining arcs are continuously paired, and their limiting chords bound the polygons.

::: pf

There are finitely many removed points by Step 2 and Statement 2. At every remaining point $p$ there is exactly one partner $q$ and its plane has exactly these two contacts. For a sequence of ordinary points tending to $p$, Step 2 excludes convergence of their partners to $p$. Every subsequential partner limit must be $q$ by continuity of the plane in Step 1. Thus the partner map is continuous, and it is its own inverse. If the removed set were empty, the continuous separation of paired points would have a positive minimum. At a chord of least shorter angular separation, a point strictly inside its shorter arc must have its partner in that same arc to avoid crossing, contradicting minimality.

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

For $k=2$, choose $\alpha$ so $\widehat f_2=|\widehat f_2|e^{-2i\alpha}$ and put $u=\operatorname{Re}(e^{-i\alpha}m)$. Then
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

**Possible shapes in low degree.** A cubic has zero or one triangle. A quartic has zero polygons, one triangle, one quadrilateral, or two triangles. These exhaust Statement 2 and all occur. To realise a genuine cubic with no polygon, add a sufficiently small nonzero multiple of $\cos3\theta$ to $\cos2\theta$. To realise a quartic with just one triangle, perturb $\cos3\theta$ by a sufficiently small nonzero multiple of $\cos4\theta$. Its triangle persists by the same value-and-slope argument as Statement 2, Step 3. In both perturbations the number of upward changes of $f'''+f'$ stays that of the initial harmonic. Indeed outside small neighborhoods of its simple zeros its sign persists, and within each neighborhood the derivative keeps its sign and the endpoint values have opposite signs. The remaining cases follow from Statements 4 and 5. For arbitrary coefficients in these degrees, Statement 3 gives all vertices, chords and prices, including tilted triangles.

## A square splits and the triangles disappear

::: {.statement title="5. A quartic transition, including the intervening chords"}

Let $f_t(\theta)=-\cos4\theta+t\cos2\theta$, $t\in\mathbb R$. At $t=0$ the square has corners $1,i,-1,-i$ and Statement 4 applies after rotation. For $0<t<20$, let $a\in(0,1)$ solve $t=8a+12a^2$ and let $\eta=\arccos a$. The right triangle has vertices at angles $0,\eta,-\eta$, and the left triangle is its negative. On each, the roof is the plane interpolating the three costs. The open strip $|z|<a$ between them is ruled by the parallel chords $z=\text{constant}$, with roof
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

All intermediate $s$ occur. As an interior mean moves in the cap, its chord endpoints vary continuously as an unordered pair. Indeed any limiting pair must span its limiting mean and must be contacts of one plane by Statement 3, Step 1. An interior mean in the cap has only one such chord. At the open side the two limiting endpoints must be the endpoints of the side. The rim arc contains a singleton, since otherwise the partner map would be a fixed-point-free involution of this same open interval, excluded in Statement 3. Approaching that singleton shrinks the chord. The cap is connected, so $s$ ranges from $\cos(\eta/2)$ to $1$, including the two limits. At each $s$ the equation has precisely one $\beta$ in the cap. This proves sufficiency as well as necessity.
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

Write the project's $\mathtt{q4}$ as $f(\theta)=\operatorname{Re}\sum_{n=1}^4 A_n w^n$, $w=e^{i\theta}$, with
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

## Prior work and checks

Sanyal, Sottile and Sturmfels, *Orbitopes*, Theorem 5.2 and Corollary 5.3, represent the convex hull of a trigonometric curve as a linear image of a set of positive matrices. Their Corollary 5.4 describes the faces before projection, indexed by subsets of at most $k$ circle points. Our three coordinates keep the first harmonic and the chosen cost. For this projection a lower plane must leave all harmonics of $f$ above the first unchanged in its gap. Statements 2 and 3 count and locate the faces surviving that constraint. The underlying moment and convex-hull descriptions are classical. [Local copy, §5.1](../refs/sanyal-2011-orbitopes-0911.5436/paper.pdf)

::: check

**Check.** From the repository root run `bin/light -- .venv/bin/python -B test/rebit/rb-shape/check_rb_shape.py`. The output is `runs/rebit/rb-shape/tilings.json`. The script computes the partner from Statement 3, independently builds the lower convex hull of 6,144 sampled graph points, and compares faces, chord endpoints and heights. It checks the closed formulas for the square cost and regular polygons, follows the changing directions in Statement 5, and checks a rotated quadratic, a cubic without a polygon and a quartic with one triangle. For the project's generic quartic it locates each triangle from the jumps of the partner, matches the three heights and tangents, and checks the gap at its stationary angles. The separate rational calculation in Statement 6 uses none of the numerical faces.

The largest height differences against the sampled hull were $2.18\times10^{-6}$ or less for the four named costs and $1.28\times10^{-5}$ or less for the eleven family members, against a tolerance of $2\times10^{-5}$. The largest distance between tested ruling endpoints and sampled facet vertices for the four named costs was below $7.11\times10^{-4}$ in the unit disc. The run lists the vertices and representative ruling angles, including at the transitions, and records the tolerances and the point selections. These discrepancies and the computed coordinates are numerical. The four rational lower bounds and the strict midpoint gap are exact.

:::

**Domain and seed corrections.** The covering and count use a non-affine trigonometric polynomial. For an affine cost the touching gap may vanish identically, giving infinitely many contacts and optimal laws with densities. Even for a genuine quadratic, the two distinct atoms in the seed's §5 occur only in the open disc. The flat triangle and square in §5 are correct. Independent review of this node is pending.

**Proposed dictionary entries.** None. The radial slope and partner map are defined locally.

## What the qubit adds

For a qubit the graph lies over a sphere and means fill a ball. A smooth non-affine cost can agree with a plane along an entire circle. For example $f(P)=\operatorname{Tr}(ZP)^2$ has the tangent lower bound $2sz-s^2$ at height $z=s$, and mixes of that latitude fill a whole horizontal disc of value $s^2$ ([rf-duality]{.node}, opening example and Statement 3). For $|s|<1$ the rebit slice meets that latitude in two points, producing exactly the chord of Statement 4.

## Is this the natural form?

For a mean already in hand, the useful object is its optimal ensemble. To draw the whole surface, start at a pure state instead. Its value and tangential derivative are given, leaving just the radial slope to determine. The first slope that clears the whole boundary gives the other endpoint or all the corners at once. Counting the changes of sign of $f'''+f'$ then bounds how often those corners can occur, before a single plane has been computed.
