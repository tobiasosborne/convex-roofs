---
id: "qb-hull"
title: "Which pure states share a plane"
status: "draft"
status_note: "New mathematics of 2026-12-22. Reviewed twice by another instance of the author's model, which accepts it, and in round 3 by a second reader, GPT-6.2 Sol, whose findings are repaired here."
depends: "[qb-setup]{.node}, Statement 1. [rf-duality]{.node}, Statement 3. [qb-formation]{.node}, Statement 2, for an example. [rb-toeplitz]{.node}, Statement 1. [rb-shape]{.node}, Statements 1–3, 5, 8 and 9, for comparison. Fulton, Algebraic Curves, §5.3, Corollary 1, and §5.4, Theorem 2. Khavinson and Neumann, Theorem 1. Curry, Ghrist and Robinson, Lemma 4.1 and Theorem 4.5."
source: "nodes/qb-hull.md"
---

Write a price on every point of the sphere and push a flat floor up from below until it touches the graph. The pure states it touches are the ones to mix. On the circle the floor touches at two points, or at the corners of a polygon, and the degree of the cost limits the corners. On the sphere it can touch along a whole latitude, or at five points for a cubic, or at ten for a quartic. For almost every polynomial cost these accidents do not happen. Then the floor touches at no more than four points, four of them never in one plane, and each state has exactly one cheapest preparation. Change a cost that touches along a latitude by a little, and to first order the roof on the disc inside that latitude is the roof of a rebit.

::: {.hyp #H1}

The cost $f$ is a continuous real function on the unit sphere. A *plane* is an affine function $\ell(\mathbf n)=a+\mathbf b\cdot\mathbf n$. It lies *under* $f$ when $\ell\le f$ on the sphere, and then its *contact set* is $C(\ell)=\{\mathbf n:f(\mathbf n)=\ell(\mathbf n)\}$. The convex hull of a set $S$, all averages of its points, is written $\operatorname{conv}S$. A law is a probability measure on the sphere, and $R_f(\mathbf r)$ is the least cost of a law of mean $\mathbf r$ ([qb-setup]{.node}, [H1]{.usehyp}).

:::

::: {.hyp #H2}

$f$ is the restriction to the sphere of a function with continuous second derivatives in a neighbourhood of it.

:::

::: {.hyp #H3}

$f$ is the restriction to the sphere of a real polynomial. $\mathcal P_k$ is the space of such functions of degree at most $k$. Its dimension is $(k+1)^2$.

:::

The smallest example is $f=z^2$. The plane $2sz-s^2$ lies under it, because $z^2-2sz+s^2=(z-s)^2$. Its contact set is the latitude $z=s$, and $R_f(\mathbf r)=r_z^2$.

## One plane for each state

::: {.statement title="1. The ball is divided among the contact sets"}

(a) Under [H1]{.usehyp}, every interior state $\mathbf r$ has a plane $\ell$ under $f$ with $\ell(\mathbf r)=R_f(\mathbf r)$. For any plane $\ell$ under $f$, the states with $R_f=\ell$ are exactly those of $\operatorname{conv}C(\ell)$, and the optimal laws of such a state are exactly the laws on $C(\ell)$ with that mean. Some optimal law has at most four points. Points $\mathbf n_i$ are *affinely independent* when $\sum c_i=0$ and $\sum c_i\mathbf n_i=0$ hold only with all $c_i=0$. On the sphere this means one point, two points, three points, or four points not in a plane. For nonempty $C(\ell)$, every state of $\operatorname{conv}C(\ell)$ has only one optimal law exactly when the points of $C(\ell)$ are affinely independent.

(b) Under [H2]{.usehyp}, let $\mathbf p$ be a pure state and $\nabla f(\mathbf p)\perp\mathbf p$ the gradient of $f$ along the sphere. The planes that lie under $f$ and touch it at $\mathbf p$ are
$$
f(\mathbf p)+\nabla f(\mathbf p)\cdot\mathbf n-u\,(1-\mathbf p\cdot\mathbf n),\qquad u\ge u(\mathbf p),\qquad
u(\mathbf p)=\sup_{\mathbf n\ne\mathbf p}\frac{f(\mathbf p)+\nabla f(\mathbf p)\cdot\mathbf n-f(\mathbf n)}{1-\mathbf p\cdot\mathbf n}<\infty .
$$ {#eq-hull-slope}
For $u>u(\mathbf p)$ the plane touches only at $\mathbf p$. Write $\ell_{\mathbf p}$ for the plane with $u=u(\mathbf p)$, and $\mathcal T$ for the set of all planes $\ell_{\mathbf p}$. **Every state of the closed ball lies in $\operatorname{conv}C(\ell)$ for exactly one $\ell\in\mathcal T$.** In particular a pure state belongs to at most one contact set with more than one point, so two different pieces never share a corner, an edge or a face. For this last sentence it is enough that $f$ is differentiable.

:::

::: proof

::: {.step #s1}

Part (a).

::: pf

The plane exists by [rf-duality]{.node}, Statement 3. Let $\ell$ be under $f$ and let $\mu$ have mean $\mathbf r$. Since $\int\ell\,d\mu=\ell(\mathbf r)$, the cost of $\mu$ is $\ell(\mathbf r)+\int(f-\ell)\,d\mu$. The integrand is continuous and nonnegative. So $R_f\ge\ell$, and $\mu$ costs $\ell(\mathbf r)$ exactly when it is carried by $C(\ell)$. An optimal law exists ([qb-setup]{.node}, Statement 1), so $R_f(\mathbf r)=\ell(\mathbf r)$ exactly when some law on $C(\ell)$ has mean $\mathbf r$. The means of laws on the compact set $C(\ell)$ are the points of $\operatorname{conv}C(\ell)$. The bound of four points is [qb-setup]{.node}, Statement 1. If $C(\ell)$ is affinely independent, a mean determines the weights. If not, there are points $\mathbf n_i\in C(\ell)$ and numbers $c_i$, not all zero, with $\sum c_i=0$ and $\sum c_i\mathbf n_i=0$. The positive and the negative $c_i$, rescaled, are two different laws with the same mean.

:::
:::

::: {.step #s2}

The planes through one contact.

::: pf

If $\ell\le f$ with equality at $\mathbf p$, then $f-\ell$ has a minimum at $\mathbf p$, so $\ell$ has the value and the gradient of $f$ there. The affine functions with this value and gradient form the family displayed, since an affine function that vanishes at $\mathbf p$ with zero gradient along the sphere is a multiple of $1-\mathbf p\cdot\mathbf n$. Such a plane is under $f$ exactly when $u$ is at least the quotient at every $\mathbf n\ne\mathbf p$. By Taylor's formula and [H2]{.usehyp} the numerator is at most $M|\mathbf n-\mathbf p|^2=2M(1-\mathbf p\cdot\mathbf n)$ for a constant $M$, so the supremum is finite. For $u>u(\mathbf p)$ no other point gives equality.

:::
:::

::: {.step #s3}

A plane under $f$ with at least two contacts is $\ell_{\mathbf p}$ for each of its contacts $\mathbf p$.

::: pf

By step $\langle1\rangle2$ it is in the family of $\mathbf p$ with $u\ge u(\mathbf p)$. A second contact makes the quotient equal to $u$ there, so $u\le u(\mathbf p)$.

If $f$ is only differentiable, two different planes under $f$ through a common contact $\mathbf p$ still have the same value and gradient there. So they differ by a multiple of $1-\mathbf p\cdot\mathbf n$, and the lower one is strictly below $f$ away from $\mathbf p$. Hence $\mathbf p$ is in at most one contact set with a second point.

:::
:::

::: {.step .qed}

::: pf

*Existence.* A pure state $\mathbf p$ is in $C(\ell_{\mathbf p})$. For an interior $\mathbf r$ take $\ell$ from (a). An optimal law of $\mathbf r$ is carried by $C(\ell)$ and has at least two points, since $\mathbf r$ is not pure. So $\ell\in\mathcal T$ by step $\langle1\rangle3$. *Uniqueness.* Let $\ell,\ell'\in\mathcal T$ both have $\mathbf r$ in the convex hull of their contacts. For $\mathbf r$ interior, an optimal law is carried by $C(\ell)\cap C(\ell')$ and has two points or more, and $\ell=\ell_{\mathbf p}=\ell'$ for any one of them. For $\mathbf r=\mathbf p$ pure, $\mathbf p$ itself is in both contact sets, as a point of the sphere is no average of other points of the ball. Write $\ell=\ell_{\mathbf q}$. If $\mathbf q\ne\mathbf p$ the plane has two contacts, and $\ell=\ell_{\mathbf p}$ by step $\langle1\rangle3$. The same holds for $\ell'$.

:::
:::
:::

So the ball is divided into points of the sphere, chords, flat pieces and solids. Differentiability matters. For $f=|z|$ the planes $cz$ with $|c|\le1$ all touch along the equator. At $c=1$ the contact set is the closed northern hemisphere and at $c=-1$ the southern one, and these two pieces share a face.

## Nothing is excluded without a hypothesis

::: {.statement title="2. Every closed set occurs"}

Every nonempty closed subset of the sphere is the contact set of a plane under some infinitely differentiable cost. The nonempty contact sets of planes under polynomial costs are exactly the nonempty real algebraic subsets of the sphere, that is, the zero sets of real polynomials. A set $\{q=0\}$ with $q\in\mathcal P_a$ occurs for the cost $q^2$ of degree at most $2a$.

:::

::: proof

::: {.step .qed}

::: pf

Let $C$ be closed. Its complement is a union of countably many open caps $\mathbf n\cdot\mathbf c_i>t_i$. Let $\beta_i=\exp(-1/(\mathbf n\cdot\mathbf c_i-t_i))$ in the $i$th cap and $0$ elsewhere, an infinitely differentiable function. Divide $\beta_i$ by $2^i$ times a bound on its derivatives up to order $i$ and add. The sum is infinitely differentiable, nonnegative, and zero exactly on $C$. The plane $0$ has contact set $C$. For a polynomial cost, $C(\ell)$ is the zero set of the polynomial $f-\ell$. Conversely the plane $0$ lies under $q^2$ and touches it where $q=0$.

:::
:::
:::

**Examples.** Here $w=x+iy$, so $\operatorname{Re}w^3=x^3-3xy^2$. The plane is constant in each row but two: in the second it is $2sz-s^2$, and in the last it is $f$ itself. Its values are the roof on the convex hull of the contacts.

| Contact set | Its hull | Cost | Roof there | Why |
|:------------------|:------------------|:------------------|:------------|:------------------|
| the poles | a chord | $-z^2$ | $-1$ | $z^2\le1$ |
| the latitude $z=s$ | a disc | $z^2$ | $r_z^2=s^2$ | $(z-s)^2\ge0$ |
| three points of the equator | a triangle | $z^2-\operatorname{Re}w^3$ | $-1$ | $\operatorname{Re}w^3\le1$, with equality only on the equator |
| four points of the equator | a square | $z^2-\operatorname{Re}w^4$ | $-1$ | $\operatorname{Re}w^4\le1$, the same |
| $(1,1,1)/\sqrt3$ and its images under two sign changes | a regular tetrahedron | $-xyz$ | $-1/(3\sqrt3)$ | $\lvert xyz\rvert\le1/(3\sqrt3)$ |
| $\pm$ the three axes | an octahedron | $-(x^4+y^4+z^4)$ | $-1$ | $x^4+y^4+z^4\le(x^2+y^2+z^2)^2$ |
| $(\pm1,\pm1,\pm1)/\sqrt3$ | a cube | $x^4+y^4+z^4$ | $1/3$ | Cauchy–Schwarz |
| the latitude $z=s$ and the south pole | a cone | $(z-s)^2(1+z)$ | $0$ | both factors are nonnegative |
| the latitudes $z=\pm s$ | a cylinder | $(z^2-s^2)^2$ | $0$ | a square |
| the whole sphere | the ball | any affine $f$ | $f$ | |

## What the degree allows

On the circle a nonzero gap $f-\ell\ge0$ of degree $k$ has at most $k$ zeros ([rb-toeplitz]{.node}, Statement 1). On the sphere it can vanish on a curve, and it can have more than $k$ isolated zeros.

::: {.statement title="3. Curves come from a squared factor, and the isolated contacts are few"}

Let $g\in\mathcal P_k$ be nonnegative and not identically zero on the sphere, $k\ge1$. Then $g=F^2h$ on the sphere, where $F$ and $h$ are real polynomials, $\deg F\le a$ and $\deg h\le k-2a$ for some integer $a\ge0$ with $2a\le k$. The factor $h$ is nonnegative with finitely many zeros, and $F$ has infinitely many zeros or is the constant $1$ (when $a=0$). The number of zeros of $h$ is at most $\nu(k-2a)$, where
$$
\nu(0)=0,\qquad \nu(j)=(j-1)^2+1\ \ (1\le j\le4),\qquad \nu(j)=(j-1)^2\ \ (j\ge5).
$$
Hence a contact set of a cost in $\mathcal P_k$ is the zero set of $F$ together with at most $\nu(k-2a)$ further points, unless it is the whole sphere. A finite contact set has at most $\nu(k)$ points, which is $2,5,10$ for $k=2,3,4$ and $(k-1)^2$ for $k\ge5$. For small degree:

- $k=2$. At most two points, or a circle.
- $k=3$. At most five points, or a circle and at most one further point.
- $k=4$. At most ten points, or a circle and at most two further points, or the zero set of one quadratic polynomial.

We do not know whether $(k-1)^2$ is attained for any $k\ge5$. The bounds two, five and ten are attained, by $-z^2$, by
$$
g_5=x^2+y^2-\operatorname{Re}w^3\ \ge0,
$$
which vanishes at the two poles and at three points of the equator, and by
$$
g_{10}=\tfrac14z^2(1-z)^2+\tfrac9{1024}(1+z)^3(1-z)+\tfrac3{32}\,z\operatorname{Re}w^3\ \ge0 .
$$ {#eq-hull-ten}

:::

The proof turns the sphere into the plane and counts the points where two curves meet. Two facts about plane curves over the complex numbers are used, and one about rational functions. A *curve* is the zero set of a polynomial in two complex variables, of degree $n$ say, completed by its points at infinity. Its *multiplicity* at a point is the order to which the polynomial vanishes there. For the points at infinity of $P(\zeta,\eta)$, of degree $n$, write $P^{\rm hom}(X,Y,Z)=Z^nP(X/Z,Y/Z)$, a polynomial whose terms all have degree $n$. The points are the triples $[X:Y:Z]\ne0$ up to a common factor, and those at infinity have $Z=0$. The multiplicity at $[1:0:0]$, the direction of the $\zeta$ axis, is the least degree of a term of $P^{\rm hom}(1,Y,Z)$. At $[0:1:0]$, the direction of the $\eta$ axis, use $P^{\rm hom}(X,1,Z)$.

- **B1** (Bézout; Fulton, §5.3, Corollary 1). If curves of degrees $m$ and $n$ have no common factor, the products of their multiplicities, summed over all common points, are at most $mn$.
- **B2** (Fulton, §5.4, Theorem 2). For a curve of degree $n$ whose polynomial does not factor, the numbers $m_P(m_P-1)/2$, summed over its points, are at most $(n-1)(n-2)/2$.
- **B3** (Khavinson and Neumann, Theorem 1). Let $p,q$ be polynomials in one variable without common factor, and let the larger of their degrees be $n>1$. Then $\bar\zeta=p(\zeta)/q(\zeta)$ has at most $5n-5$ solutions $\zeta\in\mathbb C$.

::: proof

::: {.step #p3-s1}

A polynomial on the sphere is a polynomial in two variables.

::: pf

Turn the sphere so that $g\ne0$ at the south pole. The point with $\zeta=(x+iy)/(1+z)$ has $x+iy=2\zeta/(1+|\zeta|^2)$ and $z=(1-|\zeta|^2)/(1+|\zeta|^2)$. So $(1+\zeta\bar\zeta)^kg=G(\zeta,\bar\zeta)$ for one polynomial $G(\zeta,\eta)$ of degree at most $k$ in each variable. A polynomial in $\zeta,\eta$ that vanishes whenever $\eta=\bar\zeta$ is zero, so $G$ is unique. Its coefficient of $\zeta^k\eta^k$ is the value of $g$ at the south pole, which is not zero. Conversely every polynomial of degree at most $a$ in each variable, divided by $(1+|\zeta|^2)^a$, is a complex polynomial of degree at most $a$ on the sphere: both spaces have dimension $(a+1)^2$, and the map from the second to the first is linear and one-to-one. For a polynomial $H(\zeta,\eta)$ let $H^\sigma(\zeta,\eta)=\overline{H(\bar\eta,\bar\zeta)}$. On the sphere, where $\eta=\bar\zeta$, $H^\sigma$ is the complex conjugate of $H$. As $g$ is real, $G^\sigma=G$.

:::
:::

::: {.step #p3-s2}

Factor $G$ into polynomials that do not factor further. After multiplying by constants, the factors are of two kinds: *real* ones $K=K^\sigma$, of the same degree $a\ge1$ in $\zeta$ and in $\eta$, and pairs $H,H^\sigma$ with $H^\sigma$ not a multiple of $H$, of degrees $(b,c)$ and $(c,b)$ with $b+c\ge1$. With multiplicity, the numbers $a$ and $b+c$ add to $k$.

::: pf

$H\mapsto H^\sigma$ exchanges the two degrees and keeps products, so it permutes the factors up to constants. If $H^\sigma=cH$, applying the map twice gives $|c|=1$, and a multiple of $H$ by a square root of $c$ is real. The product of the leading terms is the nonzero coefficient of $\zeta^k\eta^k$, so each factor of degrees $(b,c)$ contains $\zeta^b\eta^c$, and the degrees add to $(k,k)$.

:::
:::

::: {.step #p3-s3}

A pair $H,H^\sigma$ has at most $b^2+c^2$ zeros on the sphere, and at most $\nu(b+c)$.

::: pf

At a zero of $H$ on the sphere, $H^\sigma$ vanishes too. The curve $H=0$ has degree $b+c$. At infinity it has multiplicity at least $c$ at the point in the direction of the $\zeta$ axis, and at least $b$ at the one in the direction of the $\eta$ axis, because no power of $\zeta$ above $b$ and no power of $\eta$ above $c$ occurs: a term $\zeta^i\eta^j$ gives $Y^jZ^{b+c-i-j}$ at the first point, of degree $b+c-i\ge c$, and likewise at the second. For $H^\sigma$ the two are exchanged. B1 gives at most $(b+c)^2-2bc=b^2+c^2$ common points elsewhere. 

Put $j=b+c$. If $b$ or $c$ is zero, the other is $1$, since a polynomial in one variable splits into linear factors, and the count is $1=\nu(1)$. If $b,c\ge2$, then $(b-2)(c-2)\ge0$ gives $bc\ge2(j-2)$. So $b^2+c^2\le j^2-4(j-2)$, which is at most $(j-1)^2$ because $2j\ge7$. If one of them is $1$, exchange $H$ and $H^\sigma$ if necessary, so that the degrees are $(n,1)$ with $n=j-1$. For $j\le4$ the count is $n^2+1=\nu(j)$. For $j\ge5$ write $H=\eta\,q(\zeta)-p(\zeta)$. By step $\langle1\rangle2$, $H$ contains $\zeta^n\eta$, so $\deg q=n$, and $\deg p\le n$. A common factor of $p$ and $q$ would be a factor of $H$, so there is none. At a zero on the sphere $\bar\zeta q(\zeta)=p(\zeta)$, and $q(\zeta)\ne0$, since otherwise $p(\zeta)=0$ as well. The south pole, $\zeta=\infty$, is not a zero by the choice in step $\langle1\rangle1$. So B3 bounds the number by $5n-5=5j-10$. This is at most $(j-1)^2$, because $j^2-7j+11\ge1$ for $j\ge5$.

:::
:::

::: {.step #p3-s4}

A real factor $K$ with finitely many zeros on the sphere has at most $(a-1)^2$ of them. A real factor with infinitely many zeros changes sign across all but finitely many of them.

::: pf

On the sphere $K$ is a real function. Call a zero *singular* when both partial derivatives of $K$ in $\zeta$ and $\eta$ vanish, which on the sphere means that its real gradient vanishes. The curve $K=0$ has degree $2a$, has multiplicity at least $a$ at two points at infinity as in step $\langle1\rangle3$, and multiplicity at least $2$ at a singular zero. By B2, the number of singular zeros is at most $(2a-1)(2a-2)/2-a(a-1)=(a-1)^2$. If the zeros are finitely many, $K$ keeps one sign in a small disc without its centre around each of them. So each is a local maximum or minimum, hence singular. If there are infinitely many, all but $(a-1)^2$ of them have a nonzero gradient, and $K$ changes sign across such a zero.

:::
:::

::: {.step #p3-s5}

The real factors with infinitely many zeros on the sphere occur to an even power in $G$.

::: pf

Let $K$ be one, to the power $m$. By B1 it has finitely many zeros in common with each other factor. So some zero has nonzero gradient and lies on no other factor. Near it $g$ is $K^m$ times a function without zeros. As $g\ge0$ and $K$ changes sign, $m$ is even.

:::
:::

::: {.step #p3-s6}

$g=F^2h$ with the stated bound on the zeros of $h$.

::: pf

Let $F$ be the product of the factors of step $\langle1\rangle5$, each to half its power, divided by the power $(1+|\zeta|^2)^a$, with $a$ its degree in $\zeta$. Let $h$ be what remains, divided by $(1+|\zeta|^2)^{k-2a}$. Both are real polynomials of the stated degrees by step $\langle1\rangle1$. $h\ge0$ where $F\ne0$. The zeros of $F$ contain no open set of the sphere, so $h\ge0$ everywhere by continuity. The zeros of $h$ lie on factors of the two finite kinds. By steps $\langle1\rangle3$ and $\langle1\rangle4$ they number at most a sum of terms $\nu(j_i)$ with $j_i\ge1$ and $\sum j_i=k-2a$, since a real factor of degree $j$ has at most $(j-1)^2\le\nu(j)$. Finally $\nu(i)+\nu(j)\le\nu(i+j)$ for $i,j\ge1$. For $i+j\le4$ the cases are $1+1\le2$, $1+2\le5$, $1+5\le10$ and $2+2\le10$. For $i+j\ge5$, $\nu(i)+\nu(j)\le(i-1)^2+(j-1)^2+2=(i+j-1)^2-(2ij-3)$, and $2ij>3$.

:::
:::

::: {.step #p3-s7}

The lists for $k\le4$, and the examples.

::: pf

If $a=1$, $F$ is affine with infinitely many zeros, so they form a circle, and $h$ has degree $k-2$ with at most $\nu(k-2)$ zeros. If $a=2$ and $k=4$, $h$ is a positive constant. For $a=0$ the bound is $\nu(k)=2,5,10$ for $k=2,3,4$. For $k=1$ it is $\nu(1)=1$, attained by $1-z$.

With $\varrho=|w|$ and $w=\varrho e^{i\varphi}$, $g_5=\varrho^2(1-\varrho\cos3\varphi)$. It vanishes for $\varrho=0$ and for $\varrho=\cos3\varphi=1$. In the variable $\zeta$, $(1+|\zeta|^2)^3g_5=4\,|\zeta^2-\bar\zeta|^2$: one pair of degrees $(2,1)$ and $(1,2)$, with the zeros $0$, the three cube roots of $1$, and the south pole.

For $g_{10}$ put $\alpha=\cos(\vartheta/2)$ and $\beta=e^{i\varphi}\sin(\vartheta/2)$, so $z=\alpha^2-|\beta|^2$ and $w=2\alpha\beta$. Then
$$
g_{10}=\Big|\,z\,\beta^2+\tfrac38\,\bar\beta\,\alpha^3\Big|^2 ,
$$
as one sees by expanding, with $|\beta|^2=(1-z)/2$, $\alpha^2=(1+z)/2$ and $\alpha^3\operatorname{Re}\beta^3=\operatorname{Re}w^3/8$. It vanishes at the north pole $\beta=0$ and not at the south pole. Elsewhere put $\zeta=\beta/\alpha\ne0$ and multiply the condition by $\zeta$: it becomes $\zeta^3(|\zeta|^2-1)=\tfrac38|\zeta|^2$. So $\zeta^3$ is real. With $|\zeta|=t$ and $\zeta^3=\pm t^3$ the condition is $\pm t(t^2-1)=\tfrac38$. The upper sign has the one positive solution $t=(\sqrt{13}+1)/4$, because $t^3-t-\tfrac38=(t+\tfrac12)(t^2-\tfrac t2-\tfrac34)$. The lower sign has two, $t=\tfrac12$ and $t=(\sqrt{13}-1)/4$, because $t^3-t+\tfrac38=(t-\tfrac12)(t^2+\tfrac t2-\tfrac34)$. Each of the three values gives three points. With the pole this makes ten.

All ten zeros are nondegenerate: the second derivative of $g_{10}$ is positive there in every direction. For $g_{10}=|H|^2$ with $H=0$ at the point, this says that the derivative of $H$ along the sphere, as a real linear map of the plane, is invertible. At the pole $H=\frac38\bar\beta$ to first order. At the others $H$ is a function without zeros times $E(\zeta)=\zeta^3(|\zeta|^2-1)-\frac38|\zeta|^2$. Turning $\zeta$ at fixed $t$ changes $E$ by the imaginary amount $3i\zeta^3(t^2-1)\neq0$. Changing $t$ on the ray changes it by the real amount $t^2(\pm(3t^2-1))$, because $E=t^2(\pm(t^3-t)-\frac38)$ there. It is not zero, as $t^2=\frac13$ at none of the three values.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ to $\langle1\rangle7$, applied to $g=f-\ell$.

:::
:::
:::

For $k\ge5$ the largest number of points in a finite contact set lies between $5k-10$ and $(k-1)^2$. For the lower number let $m=k-2\ge3$ and $H=\eta\,\zeta(\zeta^m-A)-(1+\varepsilon)\zeta^m+\varepsilon A$ with small $A,\varepsilon>0$. The cost $|H|^2/(1+|\zeta|^2)^k$ has degree $k$. On the rays $\zeta^m=\sigma t^m$, $\sigma=\pm1$, $t>0$, the condition $H=0$ is $P_\sigma(t)=t^2(\sigma t^m-A)-(1+\varepsilon)\sigma t^m+\varepsilon A=0$. For $\varepsilon=0$ and $t>0$ it says $\sigma(t^m-t^{m-2})=A$. This has one solution for $\sigma=1$, beyond $t=1$, and two for $\sigma=-1$ if $A$ is less than the maximum of $t^{m-2}-t^m$ on $[0,1]$. $P_\sigma$ changes sign at each, so for small $\varepsilon$ there are still solutions near them. Two more lie near $0$, one for each sign: $P_\sigma(0)=\varepsilon A>0$ and $P_\sigma(2\sqrt\varepsilon)=-3\varepsilon A+O(\varepsilon^{3/2})<0$. Each of the five gives $m$ points, together $5m=5k-10$. By B3 there are no others, as the degree is $n=m+1$. That B3 is attained for every $n>1$ is due to Rhie, arXiv:astro-ph/0305166, who quotes $n=2$ and $n=3$ as known before. The example is Rhie's: after rescaling $\zeta$, $H=0$ is the lens equation (9) there, $m$ equal masses on a circle and a small one at the centre. Rhie counts the images to lowest order in the small mass; the count by changes of sign is ours. The list for $k=3$ says what can occur, not that every number of points from one to five does.

## A cost with a threefold axis

One cubic shows triangles, tetrahedra and the five points together, with the roof in closed form.

::: {.statement title="4. Triangles between two tetrahedra, and the wall where they meet"}

(a) Let $f=\chi(z)-\kappa\operatorname{Re}w^3$ with $\chi$ continuous and $\kappa>0$. Put $\phi(z)=\chi(z)-\kappa(1-z^2)^{3/2}$ on $[-1,1]$ and let $\breve\phi$ be the largest convex function below $\phi$. Then $R_f(\mathbf r)\ge\breve\phi(r_z)$ at every state. If a line $\ell$ lies below $\phi$, the plane $\ell(z)$ lies under $f$, and its contacts are the points with $\phi(z)=\ell(z)$ that are a pole or have $\operatorname{Re}w^3=(1-z^2)^{3/2}$.

(b) For $a\ge0$ let $f_a=a(x^2+y^2)-\operatorname{Re}w^3$. For $0\le a<1$ let $t=t_a$ be the solution in $(0,\frac12]$ of
$$
\sqrt{1-t^2}\;\frac{1-2t}{1-t}=a ,
$$
which is unique, with $t_0=\frac12$ and $t_a\to0$ as $a\to1$. Among the contact sets of $f_a$ are

- the three points at height $s$ with $\operatorname{Re}w^3=(1-s^2)^{3/2}$, for each $|s|<t_a$, with roof $\phi_a(s)=(1-s^2)\big(a-\sqrt{1-s^2}\big)$ on their triangle,
- two tetrahedra, each formed by a pole and the triangle at the height $\pm t_a$ on its side.

At $a=1$ the two tetrahedra have met, and the plane $0$ touches $f_1=g_5$ at five points. For $a>1$ the plane $0$ touches only at the two poles. For $a>1$ close to $1$, three tetrahedra have corners near the two poles and two of the three equatorial points.

(c) The cost $-xyz$ has at least five tetrahedra. One is regular, with roof $-1/(3\sqrt3)$. The other four are its images in the following sense: along each of the four axes through a corner $\mathbf c$ of the regular one, there is a tetrahedron with one corner at $-\mathbf c$ and three at the height $\mathbf n\cdot\mathbf c=-(1+2\sqrt6)/6$. A family of triangles joins its base to a face of the regular one.

:::

::: proof

::: {.step #p4-s1}

Part (a).

::: pf

$\operatorname{Re}w^3\le|w|^3=(1-z^2)^{3/2}$, so $f\ge\phi(z)\ge\breve\phi(z)$. Averaging over a law of mean $\mathbf r$ and using convexity gives the bound. If $\ell\le\phi$ then $f-\ell=(\phi-\ell)+\kappa(|w|^3-\operatorname{Re}w^3)$ is a sum of two nonnegative terms and vanishes where both do.

:::
:::

::: {.step #p4-s2}

The function $\phi_a(z)=(1-z^2)(a-\sqrt{1-z^2})$ and the solution $t_a$.

::: pf

With $\sigma=\sqrt{1-z^2}$, $\phi_a'=-2az+3z\sigma$ and $\phi_a''=-2a+3(2\sigma-1/\sigma)$. The function $\sigma$ is concave in $z$ and $1/\sigma$ is convex, so $\phi_a''$ is concave, and it is even. The line through $(1,0)$ and $(t,\phi_a(t))$ has slope $-\phi_a(t)/(1-t)=-(1+t)(a-\sigma)$. Setting it equal to $\phi_a'(t)$ gives $a(1-t)=\sigma(1-2t)$. The left side of the displayed equation is $1$ at $t=0$ and $0$ at $t=\frac12$. The derivative of its logarithm is $-2/(1-2t)+1/(1-t^2)$, negative on $(0,\frac12)$ since the first term is at most $-2$ and the second at most $\frac43$. So there is exactly one solution for $0\le a<1$. At it,
$$
\phi_a''(t)=\frac{3(1-2t^2)-2(1+t)(1-2t)}{\sigma}=\frac{1+2t-2t^2}{\sigma}>0 .
$$
A concave even function that is positive at $\pm t$ is positive between them.

:::
:::

::: {.step #p4-s3}

Part (b) for $a\le1$.

::: pf

Let $0\le a<1$, $t=t_a$. On $[t,1]$ the difference $D$ between $\phi_a$ and the line of step $\langle1\rangle2$ has $D(t)=D'(t)=0=D(1)$. Its second derivative is concave, positive at $t$ and tends to $-\infty$ at $1$, so it changes sign once. $D$ increases from $0$ while it is convex. After that it is concave and ends at $0$. So $D>0$ on $(t,1)$. The same holds on $[-1,-t]$. The function that equals $\phi_a$ on $[-t,t]$ and the two lines outside is therefore convex, lies below $\phi_a$, and touches it exactly on $[-t,t]$ and at $\pm1$. Its tangent line at $s\in(-t,t)$ touches $\phi_a$ only at $s$, by strict convexity on $[-t,t]$. The tangent line at $t$ touches $\phi_a$ exactly at $t$ and $1$. Part (a) lists the contacts: three points, or three points and a pole. For $a=1$ use $f_1=g_5$, Statement 3.

:::
:::

::: {.step #p4-s4}

Part (b) for $a>1$.

::: pf

$f_a=\varrho^2(a-\varrho\cos3\varphi)$ with $\varrho\le1<a$ vanishes only at $\varrho=0$. For the tetrahedra apply Statement 6(d) to $f_1$, $v=x^2+y^2$ and $\varepsilon=a-1$. The five contacts of $f_1$ are nondegenerate in the sense defined there: near a pole $f_1=\varrho^2+O(\varrho^3)$, and near an equatorial contact at azimuth $\varphi_0$, $f_1=\frac12z^2+\frac92(\varphi-\varphi_0)^2$ to second order. The values of $v$ are $0$ at the poles and $1$ at the equatorial points $\mathbf e_1,\mathbf e_2,\mathbf e_3$. The affine function $-2\,\mathbf e_3\cdot\mathbf n$ agrees with $v$ at the poles and at $\mathbf e_1,\mathbf e_2$, where $\mathbf e_3\cdot\mathbf e_i=-\frac12$, and it is $-2<1$ at $\mathbf e_3$. The other two choices are alike.

:::
:::

::: {.step #p4-s5}

Part (c).

::: pf

The regular tetrahedron is in the table of Statement 2. Take $\mathbf c=(1,1,1)/\sqrt3$ and write $\mathbf n=q\,\mathbf c+X(2,-1,-1)/\sqrt6+Y(0,1,-1)/\sqrt2$ and $w=X+iY$, so $q=\mathbf n\cdot\mathbf c$ and $X^2+Y^2=1-q^2$. Multiplying the three coordinates gives
$$
-xyz=-\frac{q^3}{3\sqrt3}+\frac{q\,(X^2+Y^2)}{2\sqrt3}-\frac{X^3-3XY^2}{3\sqrt6}=\chi(q)-\kappa\operatorname{Re}w^3,
\qquad \chi=\frac{3q-5q^3}{6\sqrt3},\quad \kappa=\frac1{3\sqrt6}.
$$
Let $\phi$ be as in (a). Since $-xyz\ge-1/(3\sqrt3)$, $\phi\ge-1/(3\sqrt3)$, with equality at $q=-\frac13$ and $q=1$. So the constant line gives the regular tetrahedron.

Now the line through $(-1,\phi(-1))$ that touches $\phi$ at $t$. The condition is $5(2t-1)(1+t)=\sqrt2\,\sqrt{1-t^2}\,(1+2t)$. Squaring and dividing by $1+t$ gives $108t^3-81t+23=(3t-1)(36t^2+12t-23)=0$. The root $t_*=-(1+2\sqrt6)/6$ satisfies the condition with its sign, as both sides are negative.

Write $s=-q$. For $q<0$, $\phi''=5s/\sqrt3-(2s^2-1)/(\sqrt6\sqrt{1-s^2})$. Here $(2s^2-1)/\sqrt{1-s^2}=1/\sqrt{1-s^2}-2\sqrt{1-s^2}$ is convex in $s$, so $\phi''$ is concave in $s$ on $[0,1)$. It is positive at $s=\frac13$, where $2s^2<1$. At $s=-t_*$ one has $0.98<s<0.984$, so $\sqrt{1-s^2}>0.17$. The first term is then above $2.8$ and the second below $1/(0.17\sqrt6)<2.5$, so $\phi''>0$ there too, and hence between the two. Beyond $-t_*$ it changes sign once, on its way to $-\infty$. As in step $\langle1\rangle3$, the line lies strictly below $\phi$ between $-1$ and $t_*$, and the function made of this line, of $\phi$ on $[t_*,-\frac13]$ and of the constant $-1/(3\sqrt3)$ is convex and below $\phi$. The line touches $\phi$ at $-1$ and $t_*$ only, which gives the tetrahedron, and the tangents in between give the triangles. The sign changes of two coordinates carry this axis to the other three.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ to $\langle1\rangle5$. The five planes in (c) are different, because their slopes point along different directions or vanish.

:::
:::
:::

## Almost every cost

"Almost every $p\in\mathcal P_D$" means: outside a set of volume zero in the $(D+1)^2$-dimensional space of coefficients. A contact is *nondegenerate* when the second derivative of the gap $f-\ell$ at it, along the sphere, is positive in every direction.

::: {.statement title="5. Two, three or four points, and one cheapest preparation"}

(a) Let $D\ge2$. For almost every cost $f\in\mathcal P_D$, every nonempty contact set of a plane under $f$ is affinely independent: a point, two points, three points, or four points not in a plane. So **for almost every polynomial cost every state has exactly one optimal law, on at most four pure states.** If $D\ge4$ the same holds for $f_0+p$, with any fixed $f_0$ satisfying [H2]{.usehyp} and almost every $p\in\mathcal P_D$.

(b) Let $D\ge5$ and let $f_0$ have continuous fourth derivatives. For almost every $p\in\mathcal P_D$, all contacts of $f_0+p$ in contact sets of three or four points are nondegenerate.

:::

::: proof

::: {.step #p5-s1}

Values and gradients can be prescribed at $N$ distinct points by a polynomial of degree at most $N$. For five points not all on one circle, degree $4$ suffices.

::: pf

Let $T_j=1-\mathbf n\cdot\mathbf n_j$. It is affine, vanishes at $\mathbf n_j$ with zero gradient along the sphere, and is positive elsewhere. The product of the $T_j$ with $j\ne i$ and one affine function has value and gradient zero at the other points and arbitrary value and gradient at $\mathbf n_i$. Its degree is $N$.

Let $N=5$ and use degree $4$. The product $\prod_{j\ne i}T_j$ gives a nonzero value at $\mathbf n_i$. For the gradient, split the other four points into $j,k$ and $l,m$. Let $L$ be an affine function vanishing on the circle through $\mathbf n_i,\mathbf n_j,\mathbf n_k$, and $M$ one vanishing at $\mathbf n_j,\mathbf n_k$ but not at $\mathbf n_i$. Then $T_lT_mLM$ has value and gradient zero at the four points, value zero at $\mathbf n_i$, and there a nonzero gradient perpendicular to the circle. If these gradients, for all pairs $j,k$, were parallel, all the circles would have the same tangent at $\mathbf n_i$. Project the sphere stereographically from $\mathbf n_i$. The circles become the lines through pairs of the four image points, and these lines would be parallel. Then the four image points lie on one line, and the five points on one circle.

:::
:::

::: {.step #p5-s2}

Counting: suppose a set of polynomials $p\in\mathcal P_D$ is described by $e$ equations $E(p,\xi)=0$, where $\xi$ ranges over an open set of $\mathbb R^m$, $E$ is affine in $p$ with continuously differentiable coefficients in $\xi$, the linear part of $E$ in $p$ is onto $\mathbb R^e$ for each $\xi$, and $m<e$. Then the set of $p$ for which some $\xi$ solves the equations has volume zero.

::: pf

Near a given $\xi_0$ write $\mathcal P_D=W\oplus W'$ with $W$ of dimension $e$ on which the linear part is invertible. It stays invertible for $\xi$ near $\xi_0$, and the equations give the component of $p$ in $W$ as a continuously differentiable function of $\xi$ and of the component in $W'$. So the set is locally the image of a continuously differentiable map from a space of dimension $m+\dim\mathcal P_D-e<\dim\mathcal P_D$, and such an image has volume zero. Countably many neighbourhoods cover all $\xi$.

:::
:::

::: {.step #p5-s3}

Part (a) for $D\ge4$, with or without $f_0$.

::: pf

Three distinct points of a sphere are never on a line. So a contact set that is not affinely independent contains four points on one circle, or five points not all on one circle. At each contact the gap $f_0+p-\ell$ and its gradient along the sphere vanish: three equations, affine in $p$. *Four points on a circle.* There are $12$ equations. The unknowns are the circle ($3$ numbers), four angles and $\ell$ ($4$ numbers), $11$ in all. Step $\langle1\rangle1$ with $N=4$ makes the linear part onto. *Five points not all on one circle.* There are $15$ equations and $10+4=14$ unknowns, and step $\langle1\rangle1$ applies with $D\ge4$. Step $\langle1\rangle2$ finishes both cases. The function $f_0$ enters the constant term through its value and gradient, which are continuously differentiable under [H2]{.usehyp}.

:::
:::

::: {.step #p5-s4}

Part (a) for $D=3$ and $D=2$.

::: pf

Let $D=3$ and let a contact set of $f\in\mathcal P_3$ be affinely dependent, with gap $g\ne0$. If it is infinite, Statement 3 gives $g=L^2h$ with $L,h$ affine. So $f=\ell+L^2h$ is a polynomial function of $4+4+4=12$ numbers. If it is finite with four points on a circle, $g$ restricted to that circle is a trigonometric polynomial of degree at most $3$, nonnegative with four zeros, hence zero on the circle ([rb-toeplitz]{.node}, Statement 1), which is a contradiction. If it is finite with five points, the bounds in the proof of Statement 3, steps $\langle1\rangle3$ and $\langle1\rangle4$, leave one possibility. The factors have total degree $3$; a real factor contributes $(a-1)^2\le4$, a pair with $b+c\le2$ at most $2$, and the only way to reach five is one pair of degrees $(2,1)$ and $(1,2)$. Then $(1+|\zeta|^2)^3g=|H|^2$ on the sphere, after absorbing a positive constant in $H$. $H$ has six complex coefficients, and one nonzero coefficient can be made positive by a phase. So $f=\ell+g$ is, for each choice of that coefficient, a polynomial function of $4+11=15$ numbers. The dimension of $\mathcal P_3$ is $16$. The cost $f\equiv\ell$ is a set of dimension $4$. Images of smooth maps from lower dimension have volume zero. Statement 3 used a turn of the sphere that brings a point with $g\ne0$ to the south pole. Fix six turns that bring six different points there. As $g$ has five zeros, at least one of the six points is not a zero, and its turn will do. Each turn acts linearly on $\mathcal P_3$, so the exceptional set is contained in six images of this kind.

For $D=2$, Statement 3 leaves two points or a circle. In the second case $f=\ell+cL^2$ with $c>0$, which can be absorbed in $L$, so $f$ depends on $8$ numbers. The costs $f\equiv\ell$ again depend on $4$. The dimension of $\mathcal P_2$ is $9$.

:::
:::

::: {.step #p5-s5}

Part (b).

::: pf

Let $\mathbf n_1,\mathbf n_2,\mathbf n_3$ be three contacts, the first degenerate. At $\mathbf n_1$ the gap $g$ has a minimum with value zero, so its second derivative is a nonnegative quadratic form, and a direction $\mathbf u$ in which it vanishes is in its kernel. Along the great circle in the direction $\mathbf u$, $g\ge0$ vanishes with its first two derivatives, so its third derivative vanishes too. That is $3+2+1=6$ equations at $\mathbf n_1$ and $3$ at each of the others, $12$ together. The unknowns are three points, the angle of $\mathbf u$ and $\ell$, $6+1+4=11$. A polynomial of degree at most $3$ can have any derivatives up to order three at $\mathbf n_1$, because two of the coordinate functions perpendicular to $\mathbf n_1$ are local coordinates of the sphere there. Multiplied by $T_2T_3$ it has degree at most $5$ and does not affect the other two points. With step $\langle1\rangle1$ the linear part is onto. The third derivative of $f_0$ is continuously differentiable. Apply step $\langle1\rangle2$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle3$ to $\langle1\rangle5$. One optimal law for each interior state follows from Statement 1(a), and a pure state has only the point mass.

:::
:::
:::

What "almost every" does not say. A class of costs with a symmetry is itself a set of volume zero, and there the exceptions can be the rule. Let $f=\phi(z)$ with $\phi$ convex and $f$ as in [H2]{.usehyp}. The tangent line of $\phi$ at $s$, $|s|<1$, is a plane under $f$ that touches along the whole latitude $z=s$. By Statement 1(b) it is $\ell_{\mathbf p}$ for every $\mathbf p$ on that latitude. At a pole the gradient of $f$ along the sphere is zero, so $\ell_{\mathbf p}$ depends on $z$ only there too. So the contact set of every plane in $\mathcal T$ is a union of latitudes and poles. If $\phi$ is strictly convex, the optimal laws of every interior state are the laws on its own latitude with the right mean. Convexity matters: for $f=-z^2$ the plane $2(a_1x+a_2y)-a_1^2-a_2^2-1$ with $a_1^2+a_2^2<1$ has the gap $(x-a_1)^2+(y-a_2)^2$ and touches at two points. For a rank-two state of two qubits whose support has a single product state, the entropy of the pure states of the support is a strictly convex function of the height along one axis. As a function of the height its second derivative is infinite at the product state. On the sphere it is like $\varrho^4\log(1/\varrho)$ at distance $\varrho$ from that state, so [H2]{.usehyp} holds, and the optimal laws of an interior state are those on its latitude ([qb-formation]{.node}, Statement 2). Two qubits are needed. In a qubit and a qutrit take the span of $|00\rangle$ and $(|01\rangle+|12\rangle)/\sqrt2$, with $|00\rangle$ at $z=1$. The only product state is $|00\rangle$, but the smaller eigenvalue is $(1-z)/4$, and the entropy $h_2((1-z)/4)$ is strictly concave in $z$. At the centre the two poles cost $\frac12$ bit on average and the equator costs $h_2(\frac14)>\frac12$.

*Sketch, not proved here.* Counting equations also suggests the rest of the picture for almost every smooth cost. The planes with $k$ nondegenerate contacts form a set of dimension $4-k$ (Statement 6(c) proves this near each of them), the planes with one contact in $\mathcal T$ form curves (for polynomials of degree at least 5 an argument is given in the passage marked † after Statement 7), and the curves end at isolated planes. At a tetrahedron with nondegenerate contacts four curves of triangles end, one for each choice of three contacts: by Statement 6, step $\langle1\rangle4$, the four values $m_i$ are coordinates for the planes near it, and three of them vanish while the fourth is positive. This much is proved. The rest is a guess: every other end of a curve of triangles is an isolated plane with two contacts, one of them degenerate, and a curve of one-point contacts ends there too.

## A small change of the cost

::: {.statement title="6. What a contact set becomes"}

Let $\ell_0$ be a plane under $f$ with contact set $C$, and let $v$ be a second cost.

(a) Let $f$ and $v$ satisfy [H1]{.usehyp} and let $\mathbf r\in\operatorname{conv}C$. Then
$$
\lim_{\varepsilon\downarrow0}\frac{R_{f+\varepsilon v}(\mathbf r)-R_f(\mathbf r)}\varepsilon
=\min\Big\{\int v\,d\mu:\ \mu\text{ a law on }C\text{ with mean }\mathbf r\Big\} .
$$ {#eq-hull-first}
If $\mu_\varepsilon$ is an optimal law for $f+\varepsilon v$ at $\mathbf r$ on at most four points, every limit of the $\mu_\varepsilon$ as $\varepsilon\downarrow0$ attains the minimum on the right.

(b) **A latitude becomes a rebit.** If $C$ is the latitude $z=s$, $|s|<1$, the right side of @eq-hull-first at $\mathbf r=(r_x,r_y,s)$ is the rebit roof $R^{\mathbb R}_{v_s}(m)$ of the cost $v_s(\theta)=v(\sqrt{1-s^2}\cos\theta,\sqrt{1-s^2}\sin\theta,s)$ at $m=(r_x+ir_y)/\sqrt{1-s^2}$. For $f=z^2$,
$$
R_{z^2+\varepsilon v}(\mathbf r)=r_z^2+\varepsilon\,R^{\mathbb R}_{v_{r_z}}(m)+o(\varepsilon)\qquad(\varepsilon\downarrow0,\ |r_z|<1).
$$

(c) Let $f$ satisfy [H2]{.usehyp} and let $C$ consist of $k\le4$ affinely independent nondegenerate contacts. For every $v$ satisfying [H2]{.usehyp} that is small enough together with its first two derivatives, the planes near $\ell_0$ that lie under $f+v$ and touch it at $k$ points form a continuously differentiable surface of dimension $4-k$: one plane for $k=4$, a curve for $k=3$, a surface for $k=2$, a solid region for $k=1$. So a nondegenerate tetrahedron survives every small change of the cost.

(d) Let $f$ and $v$ satisfy [H2]{.usehyp} and let $C$ be finite with all contacts nondegenerate. Let four points of $C$, not in a plane, and an affine $\lambda$ be such that $\lambda=v$ at the four points and $\lambda<v$ at the other points of $C$. Then for all small $\varepsilon>0$ the cost $f+\varepsilon v$ has a contact set of four points that tend to the given four as $\varepsilon\downarrow0$.

:::

::: proof

::: {.step #p6-s1}

Part (a).

::: pf

Let $V$ be the minimum on the right, which exists for the following reason. The pair (mean, average of $v$) of a law on $C$ is a point of the convex hull of the compact set $\{(\mathbf n,v(\mathbf n)):\mathbf n\in C\}$ in $\mathbb R^4$, so by Carathéodory's theorem a law on at most five points of $C$ has the same pair. The laws on at most five points of $C$ with mean $\mathbf r$ form a compact set, on which $\int v\,d\mu$ is continuous. A minimising law costs $\ell_0(\mathbf r)+\varepsilon V$ for $f+\varepsilon v$, so the quotient is at most $V$. Let $\mu_\varepsilon$ be optimal for $f+\varepsilon v$, on at most four points. Since $f\ge\ell_0$, $R_{f+\varepsilon v}(\mathbf r)\ge\ell_0(\mathbf r)+\varepsilon\int v\,d\mu_\varepsilon$. Any sequence $\varepsilon\to0$ has a subsequence along which the four points and weights converge, to a law $\mu_0$ of mean $\mathbf r$. Its cost is $\int f\,d\mu_0=\lim\int f\,d\mu_\varepsilon\le\lim(R_{f+\varepsilon v}(\mathbf r)+\varepsilon\max|v|)=\ell_0(\mathbf r)$, so $\mu_0$ is carried by $C$. Hence $\lim\int v\,d\mu_\varepsilon=\int v\,d\mu_0\ge V$ along the subsequence. With the upper bound, the quotient tends to $V$ and $\int v\,d\mu_0=V$.

:::
:::

::: {.step #p6-s2}

Part (b).

::: pf

Laws on the latitude with mean $(r_x,r_y,s)$ are, after division of the horizontal coordinates by $\sqrt{1-s^2}$, the laws on the unit circle with mean $m$. For $f=z^2$ and $\mathbf r$ with $|r_z|<1$ take $\ell_0=2sz-s^2$, $s=r_z$.

:::
:::

::: {.step #p6-s3}

The lowest points of the gap near the old contacts.

::: pf

The implicit function theorem says: if $N$ equations in $N+d$ unknowns hold at a point, and their derivative there has rank $N$, then the solutions near it form a smooth surface of dimension $d$, on which $N$ of the unknowns are functions of the other $d$. Let $\mathbf n_i$ be a nondegenerate contact. By this theorem, for $\ell$ near $\ell_0$ and $v$ small with two derivatives, $f+v-\ell$ has exactly one critical point $\mathbf n_i(\ell,v)$ in a small disc around $\mathbf n_i$, a minimum. Let $m_i(\ell,v)$ be its value. At a critical point only the explicit dependence counts, so the derivative of $m_i$ in $\ell$ is $\delta\ell\mapsto-\delta\ell(\mathbf n_i(\ell,v))$, which is continuous. If $C$ is finite and nondegenerate, $f+v-\ell$ is positive outside the discs. So $\ell$ is under $f+v$ exactly when all $m_i\ge0$, and it touches near $\mathbf n_i$ exactly when $m_i=0$.

:::
:::

::: {.step #p6-s4}

Part (c).

::: pf

Affine independence means that $\delta\ell\mapsto(\delta\ell(\mathbf n_1),\dots,\delta\ell(\mathbf n_k))$ is onto $\mathbb R^k$. Add $4-k$ linear functions of $\ell$ so that the map $\Phi_v(\ell)=(m_1,\dots,m_k,\text{these})$ has an invertible derivative at $\ell_0$ for $v=0$. The derivative of $\Phi_v$ is within any prescribed distance of that one for $\ell$ in a fixed neighbourhood and $v$ small, and $\Phi_v(\ell_0)\to\Phi_0(\ell_0)$ as $v\to0$. By the inverse function theorem with these uniform bounds, $\Phi_v$ is a continuously differentiable change of coordinates from a neighbourhood of $\ell_0$ onto a set that contains a fixed neighbourhood of $\Phi_0(\ell_0)$. The planes in question are $m_1=\dots=m_k=0$.

:::
:::

::: {.step #p6-s5}

Part (d).

::: pf

For affine $\lambda'$ in a bounded set consider $M_i(\lambda',\varepsilon)=m_i(\ell_0+\varepsilon\lambda',\varepsilon v)/\varepsilon$. The function $m_i(\ell,\varepsilon v)$ has continuous second derivatives in $(\ell,\varepsilon)$, because its first derivatives are the values of $-\delta\ell$ and $v$ at the critical point, which moves differentiably. It vanishes at $(\ell_0,0)$. So $M_i$ extends to $\varepsilon=0$ with continuous first derivatives and $M_i(\lambda',0)=v(\mathbf n_i)-\lambda'(\mathbf n_i)$. For the four given contacts the equations $M_i=0$ have the solution $\lambda$ at $\varepsilon=0$, with invertible derivative in $\lambda'$. By the implicit function theorem there is a solution $\lambda'(\varepsilon)\to\lambda$. At the other contacts $M_i(\lambda'(\varepsilon),\varepsilon)\to v(\mathbf n_i)-\lambda(\mathbf n_i)>0$. By step $\langle1\rangle3$ the plane $\ell_0+\varepsilon\lambda'(\varepsilon)$ is under $f+\varepsilon v$ and has exactly four contacts.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$, $\langle1\rangle2$, $\langle1\rangle4$ and $\langle1\rangle5$.

:::
:::
:::

Part (d) says that a small change cuts a solid with many corners into tetrahedra, as a creased sheet hung from the corners at heights $v$ would. The five contacts of $g_5$ can be cut in two ways, into two tetrahedra that share the equatorial triangle or into three around the axis. Statement 4(b) is exactly this. The eight corners of the cube, lifted to the heights of a random quartic, had a lower hull of five or six tetrahedra in every one of the trials reported below (numerical).

The ten zeros of $g_{10}$ give many solids at once. They are nondegenerate (Statement 3, step $\langle1\rangle7$), and polynomials $v$ of degree three already take any prescribed values at them. For the second fact, the ten points are a pole and three rings of three, at four different heights. Ten numbers are one value at the pole and, on each ring, a mean and three deviations that add to zero. The deviations on a ring are the values of one combination $\beta x+\gamma y$. So take $v=p_0(z)+x\,p_1(z)+y\,p_2(z)$, with $p_0$ of degree three through the four means and $p_1,p_2$ of degree two through the three values of $\beta$ and $\gamma$. For almost every choice of the ten values the ten points are cut into tetrahedra, each with a $\lambda$ as in (d). All ten points are corners, since no point of a sphere is an average of others. Go through the tetrahedra one after another across shared faces. The first has four corners and each new one adds at most one, so there are at least $10-3=7$. **So some quartic costs have at least seven tetrahedra**, where a quartic on the circle has at most two polygons.

## Counting pieces

On the circle the slopes of the planes form a tree, and counting its ends gives a sharp bound on the polygons ([rb-shape]{.node}, Statements 2 and 9). The tree is gone, but the count that stood behind it survives.

Take a set that can be cut into finitely many pieces, each a deformed open cube: a point, an open interval, an open square, an open cube. Its *Euler number* $\chi$ is the number of pieces of even dimension minus the number of odd dimension. It does not depend on the cutting. A closed interval has $\chi=2-1=1$, an open interval $-1$, a circle $1-1=0$, a sphere $1+1=2$ and a closed ball, or any compact convex set, $1$. All sets below are described by finitely many polynomial equations and inequalities, and quantifiers over real numbers. Such sets can be cut in this way (Curry, Ghrist and Robinson, §3). Two rules hold. $\chi$ adds over disjoint unions (their Lemma 4.1). And if $X$ is compact and a map $X\to Y$ of this kind is given, $\chi(X)$ is the sum over pieces of $Y$ on which the fibre's Euler number is a constant $c$, of $c$ times the Euler number of the piece (their Theorem 4.5). That sum is written $\int_Y\chi(\text{fibre})\,d\chi$.

::: {.statement title="7. The count that replaces the tree"}

Under [H3]{.usehyp}, with $\mathcal T$ as in Statement 1,
$$
\chi(\mathcal T)=1,\qquad \int_{\mathcal T}\chi\big(C(\ell)\big)\,d\chi(\ell)=2 .
$$
The number of solids, that is, of planes in $\mathcal T$ whose contacts do not all lie in one plane of space, is finite. If all contact sets are finite and $\mathcal T_k$ is the set of planes in $\mathcal T$ with exactly $k$ contacts,
$$
\sum_{k\ge1}(k-2)\,\chi(\mathcal T_k)=0 .
$$ {#eq-hull-count}
Suppose in particular that no plane has more than four contacts, that $\mathcal T_4$ consists of $v_4$ planes, and that $\mathcal T_3$ and $\mathcal T_1$ consist of $a_3$ and $a_1$ open arcs and any number of closed curves. Then
$$
a_3=a_1+2v_4,\qquad \chi(\mathcal T_2)=1+a_1+a_3-v_4=1+2a_1+v_4 .
$$ {#eq-hull-arcs}
For almost every $f\in\mathcal P_D$ with $D\ge5$ the sets have this form, by the passage marked † below. For smaller degree and for other costs this is part of the sketch after Statement 5.

:::

::: proof

::: {.step #p7-s1}

The two maps.

::: pf

By Statement 1(b) every state $\mathbf r$ of the closed ball lies in $\operatorname{conv}C(\ell)$ for exactly one $\ell=:\pi(\mathbf r)\in\mathcal T$. (An affine $f$ has $\mathcal T=\{f\}$, and the statement holds.) The definitions of $u(\mathbf p)$, $\mathcal T$ and $\pi$ use only polynomials, inequalities and quantifiers over real numbers, the convex hull being given by at most four points and weights. So $\pi$ is a map of the kind required. The fibre of $\pi$ over $\ell$ is $\operatorname{conv}C(\ell)$, a nonempty compact convex set with $\chi=1$. The fibre of its restriction to the sphere is $C(\ell)$, because a point of the sphere in the hull of $C(\ell)$ is in $C(\ell)$.

:::
:::

::: {.step #p7-s2}

The two sums and @eq-hull-count.

::: pf

The second rule for the ball gives $1=\int_{\mathcal T}1\,d\chi=\chi(\mathcal T)$. For the sphere it gives $2=\int_{\mathcal T}\chi(C(\ell))\,d\chi$. If the contact sets are finite, these read $\sum_k\chi(\mathcal T_k)=1$ and $\sum_kk\,\chi(\mathcal T_k)=2$. Subtract twice the first from the second. In the last case $\chi(\mathcal T_1)=-a_1$, $\chi(\mathcal T_3)=-a_3$, $\chi(\mathcal T_4)=v_4$, and the sum is $a_1-a_3+2v_4$. The first equation then reads $-a_1+\chi(\mathcal T_2)-a_3+v_4=1$.

:::
:::

::: {.step #p7-s3}

Finitely many solids.

::: pf

The set of $\ell\in\mathcal T$ whose contacts do not lie in a plane is again of the kind above, so it is cut into finitely many open cubes. The hulls of these contact sets are disjoint, and each contains a point with rational coordinates in its interior. So there are at most countably many. Hence all the cubes are points.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ to $\langle1\rangle3$.

:::
:::
:::

† *This passage was checked by a second reader, GPT-6.2 Sol, in round 3.*

::: {.statement title="† The arcs of Statement 7, for degree at least 5"}

Let $D\ge5$. For almost every $f\in\mathcal P_D$, no plane in $\mathcal T$ has more than four contacts, $\mathcal T_4$ is finite, and $\mathcal T_3$ and $\mathcal T_1$ are finite unions of open arcs and closed curves.

:::

::: proof

::: {.step #p8-s1}

$\mathcal T_4$ and $\mathcal T_3$.

::: pf

By Statement 5(a) there are at most four contacts, and four are never in one plane. So $\mathcal T_4$ is finite by Statement 7. Let $\ell_0\in\mathcal T_3$. Its contacts are nondegenerate by Statement 5(b). By step $\langle1\rangle3$ of Statement 6, a plane under $f$ near $\ell_0$ has all its contacts in small discs around the three old ones, at most one in each. So the planes of $\mathcal T_3$ near $\ell_0$ are those with $m_1=m_2=m_3=0$, and by Statement 6(c) with $v=0$ they form a curve. $\mathcal T_3$ is described by polynomials, inequalities and quantifiers, so it has finitely many connected pieces. A connected set that is a curve near each of its points is an open arc or a closed curve.

:::
:::

::: {.step #p8-s2}

Let $\mathbf p$ be the only contact of $\ell_{\mathbf p}$, and $g=f-\ell_{\mathbf p}$. There is a tangent direction $\mathbf u$ at $\mathbf p$ such that $(\mathbf p,\mathbf u,\ell_{\mathbf p})$ solves the six equations: $g=0$, the gradient of $g$ is zero ($2$), the second derivative of $g$ applied to $\mathbf u$ is zero ($2$), and the third derivative along the great circle in the direction $\mathbf u$ is zero. For almost every $f$ the solutions $(\mathbf p,\mathbf u,\ell)$ of these equations form a smooth curve.

::: pf

Suppose the second derivative of $g$ at $\mathbf p$ were positive in every direction. Then $g\ge\delta(1-\mathbf p\cdot\mathbf n)$ near $\mathbf p$ for some $\delta>0$, and for smaller $\delta$ also elsewhere, as $g$ is positive there. So the plane with $u=u(\mathbf p)-\delta$ would be under $f$, against the definition of $u(\mathbf p)$. As $g\ge0$, the second derivative then has a direction $\mathbf u$ in its kernel, and the third derivative along $\mathbf u$ vanishes, as in Statement 5, step $\langle1\rangle5$.

The unknowns are $\mathbf p$ ($2$), the angle of $\mathbf u$ and $\ell$ ($4$), seven in all. For fixed unknowns the six equations are affine in $f$ with linear part onto $\mathbb R^6$, since degree three prescribes all derivatives up to order three at a point. So the set $Z$ of all $(f,\mathbf p,\mathbf u,\ell)$ that solve them is a smooth surface of dimension $\dim\mathcal P_D+1$ in $\mathcal P_D\times\mathbb R^7$ (locally in $\mathbf p$ and $\mathbf u$). Consider the projection of $Z$ to $\mathcal P_D$. Sard's theorem says that for a smooth map the images of the points where its derivative is not onto form a set of volume zero. By Sard's theorem, for almost every $f$ its derivative is onto at every point of $Z$ over $f$. At such a point, every change $\delta f$ comes with a change $\delta\xi$ of the seven unknowns that together keep the equations. So the derivative of the equations in the unknowns has in its range the range of the derivative in $f$, which is $\mathbb R^6$. The implicit function theorem gives a smooth curve of solutions for this $f$. Countably many neighbourhoods cover all $\mathbf p,\mathbf u$ and $\ell$.

:::
:::

::: {.step #p8-s3}

Let $s=\mathbf n\cdot\mathbf u$ and $y=\mathbf n\cdot(\mathbf p\times\mathbf u)$, coordinates of the sphere near $\mathbf p$. In them, at a solution of the six equations,
$$
g=Ay^2+c\,s^2y+d\,s^4+\text{(terms }s^iy^j\text{ with }i+2j\ge5).
$$
For almost every $f$, every $\ell_{\mathbf p}$ with $\mathbf p$ as its only contact has $A>0$ and $d-c^2/(4A)>0$.

::: pf

The six equations remove the terms $1,s,y,s^2,sy$ and $s^3$. On the great circle $y=0$, so the last one is indeed the coefficient of $s^3$. The other terms not displayed have $i+2j\ge5$. Now let $\ell=\ell_{\mathbf p}$, so $g\ge0$.

*(i) $A=0$.* Then $g$ begins with its terms of order three, which change sign with $(s,y)$, so they are zero. These are $1+2+3+4=10$ equations for the six unknowns $\mathbf p,\ell$, with linear part onto, since degree three prescribes these derivatives. By Statement 5, step $\langle1\rangle2$, this happens for almost no $f$.

*(ii) $A>0$ and $d-c^2/(4A)\le0$.* Let $\alpha=-c/(2A)$. On the curve $y=\alpha s^2$, $g=(d-c^2/(4A))s^4+e\,s^5+O(s^6)$ with $e=b_{12}\alpha^2+b_{31}\alpha+b_{50}$, where $b_{ij}$ is the coefficient of $s^iy^j$. As $g\ge0$, both coefficients vanish. This gives, beside the first six equations,
$$
2A\alpha+c=0,\qquad A\alpha^2+c\alpha+d=0,\qquad b_{12}\alpha^2+b_{31}\alpha+b_{50}=0 .
$$
For fixed $\mathbf p,\mathbf u,\alpha$ they are affine in $f$ and $\ell$. The nine equations are independent. The seventh contains $c$, the eighth $d$ and the ninth $b_{50}$, each with coefficient $1$ and absent from the equations before it. And degree five prescribes all derivatives up to order five. There are $8$ unknowns, the seven and $\alpha$. By Statement 5, step $\langle1\rangle2$, this happens for almost no $f$.

:::
:::

::: {.step #p8-s4}

For almost every $f$, let $\ell_0=\ell_{\mathbf p_0}\in\mathcal T_1$, with direction $\mathbf u_0$. Every solution $(\mathbf p,\mathbf u,\ell)$ of the six equations near $(\mathbf p_0,\mathbf u_0,\ell_0)$ has $\ell=\ell_{\mathbf p}\in\mathcal T_1$.

::: pf

The numbers $A$ and $d-c^2/(4A)$ at the solution are close to those at $\mathbf p_0$, hence above a common positive bound. So $Ay^2+cs^2y+ds^4\ge\kappa(y^2+s^4)$ with one $\kappa>0$ for all solutions near the given one. By Taylor's formula to order four, with a remainder of order five, the sum of the other terms is in absolute value at most $K(|s|+|y|^{1/2})^5$ with one $K$, for $|s|,|y|$ below a fixed bound. And $y^2+s^4\ge\frac18(|s|+|y|^{1/2})^4$. So there is one radius $2\delta_0$ such that $g=f-\ell$ is positive in the disc of that radius around $\mathbf p$ except at $\mathbf p$, for all these solutions. For $\mathbf p$ close to $\mathbf p_0$ this disc contains the fixed disc of radius $\delta_0$ around $\mathbf p_0$. Outside the fixed disc, $f-\ell_0$ has a positive minimum, and $f-\ell$ is close to it. So $\ell$ is under $f$ and touches only at $\mathbf p$. For $\delta>0$ the plane with $u$ smaller by $\delta$ has the second derivative $-\delta$ along $\mathbf u$ in its gap, so it is not under $f$. Hence $\ell=\ell_{\mathbf p}$.

:::
:::

::: {.step .qed}

::: pf

Step $\langle1\rangle1$ treats $\mathcal T_4$ and $\mathcal T_3$. For $\mathcal T_1$, send $\ell\in\mathcal T_1$ to its contact $\mathbf p$ and its direction $\mathbf u$, which is unique up to sign, because $A>0$. Near a given plane, with direction $\mathbf u_0$, choose the sign with $\mathbf u\cdot\mathbf u_0>0$. Both then depend continuously on $\ell$: a limit of contacts is a contact of the limit, and a limit of kernel directions is a kernel direction. Changing the sign of $\mathbf u$ keeps the six equations. So near each of its points $\mathcal T_1$ is, by steps $\langle1\rangle2$ and $\langle1\rangle4$, the same as a piece of the smooth curve of solutions. It is described by polynomials, inequalities and quantifiers, and the end of step $\langle1\rangle1$ applies.

:::
:::
:::

For $f=z^2$ the planes are $2sz-s^2$ with $-1\le s\le1$, a closed interval. The two ends touch at a pole and the others along a circle, so the second integral is $1+1+0\cdot(-1)=2$. For $f=-z^2$ the planes are $2(a_1x+a_2y)-a_1^2-a_2^2-1$ with $a_1^2+a_2^2\le1$, a closed disc. Given $\mathbf p$, take $(a_1,a_2)=(p_x,p_y)$. If $p_z\ne0$ the plane has a second contact, so it is $\ell_{\mathbf p}$. If $p_z=0$, the second derivative of its gap along the meridian is zero, and a smaller $u$ would make it negative, so it is $\ell_{\mathbf p}$ too. The interior of the disc has two contacts for each plane and its rim one, and $2\cdot1+1\cdot0=2$.

The two equations of @eq-hull-arcs say different things. If the sketch after Statement 5 is right, an arc of triangles ends at a face of a tetrahedron or where an arc of one-point contacts ends. A tetrahedron has four faces and an arc two ends, so $2a_3=4v_4+2a_1$. In that picture the first equation is a count of ends and does not feel the sphere. The proof of Statement 7 does not use the picture. The sphere is in the second equation. Neither bounds the number of solids. On the circle the one-point contacts are isolated and are counted by the degree, which gives the bound. On the sphere they come in curves, and we know no sharp bound on the number of solids in terms of the degree. We only know that it is finite, at least three for some cubics near $f_1$, at least five for $-xyz$, and at least seven for some quartics (up to 15 were seen numerically).

## What was computed

::: check

**Check.** Code in `src/qubit/hull/`, tests in `test/qubit/hull/`, outputs in `runs/qubit/hull/`. The first item is exact computer algebra. Everything after it is floating point and proves nothing.

*Exact* (`exact.json`). The formula for $g_{10}$ as a squared modulus, its ten zeros, the interpolation at them used after Statement 6 (rank ten, for cubics and for quartics), the form of $-xyz$ about a threefold axis, the height $-(1+2\sqrt6)/6$, and the signs of $\phi''$ in Statement 4, step $\langle1\rangle5$, by inequalities between fractions.

*The code against closed forms.* The solver takes the lower hull of the graph over 2000 points, solves for the contacts by Newton's method, and follows the curves of triangles and of one-point contacts. It reproduces the two tetrahedra of $f_0$ and $f_{0.9}$ at the heights $\pm t_a$, three tetrahedra for $f_{1.1}$, and five for $-xyz$, with a curve of triangles from the regular one to each of the other four. For these four symmetric costs the tetrahedra fill 0.078, 0.187, 0.175 and 0.123 of the ball (`survey.json`).

*Random costs* (`survey.json`). The coefficients are independent standard normal numbers on the monomials $x^iy^jz^k$ with $k\le1$. In the last column, the ends of the curves of triangles that the code found were joined in pairs by curves of one-point contacts, as the first equation of @eq-hull-arcs requires.

| Degree | Costs | With 0, 1, 2, 3 tetrahedra | Largest share of the ball in tetrahedra | Ends found, joined in pairs |
|:-------|:------|:--------------|:--------------|:--------------|
| 3 | 48 | 30, 18, 0, 0 | 0.112 | in all 48 |
| 4 | 24 | 10, 11, 2, 1 | 0.103 | in all 24 |

A tetrahedron with two corners closer than about 0.4 is missed unless a curve of triangles leads to it, so the numbers of tetrahedra are lower counts. A curve of triangles that touches no tetrahedron is found only when a curve of one-point contacts leads to it, and most are missed. A second search of the same costs (`direct.json`) looks for one-point contacts on 12 random great circles, follows the curve of each to an end and opens a triangle there. It found such curves of triangles in 25 of the 30 cubics and in all 10 quartics without a tetrahedron, and in one quartic with a tetrahedron (seed 22). Each opened triangle passed a test at 20000 points. The last column therefore speaks only of the ends that the first search found, and for the 30 cubics and 10 quartics without a tetrahedron it found none. The code also needed two corrections on the quartics, a wider tolerance for matching ends and the search from unmatched ends, before all the ends it found were paired.

*Cutting many contacts* (`exact.json`, `attack-ten.json`). The first three counts are lower hulls of the contacts, lifted to the heights $v$. For 4000 random quartic $v$ the ten points of $g_{10}$ gave 8 to 17 tetrahedra, most often 13, and the corners of the cube gave 5 (86 times) or 6 (3914 times). For 1000 random cubic $v$ the five points of $g_5$ gave 2 (502 times) or 3 (498 times). A finite $\varepsilon$ was tried for $g_{10}$ only. For 12 random quartics $v$ and $\varepsilon=10^{-6}$ every tetrahedron so predicted for $g_{10}+\varepsilon v$ was then found by solving for its contacts, and its plane lay under the cost at 40000 points. The largest number was 15.

*One-point contacts in degree 5* (`attack-arcs.json`). For 8 random costs, 299 candidate planes with one contact, from random great circles, passed a test at 20000 points. At each the six equations of the passage marked † had rank six in their seven unknowns, and the number $d-c^2/(4A)$ of its step $\langle1\rangle3$ was at least 0.54. The nine and the ten conditions of its two exceptional cases had full rank at 500 random points.

*The first-order law* @eq-hull-first is tested on a latitude of $z^2$ against an independent rebit roof.

:::

## On the circle

| Here | On the circle |
|:------------------|:------------------------------------|
| Statement 1 | [rb-shape]{.node}, Statement 1 (disjoint contact hulls, none sharing a corner) and Statement 3 (the slope $u(\mathbf p)$ is $\max B_\alpha$). The pieces are points, chords and polygons. |
| Statement 2, smooth costs | The same, with the same proof: every closed subset of the circle occurs. |
| Statement 2, polynomials | A nonzero trigonometric polynomial has finitely many zeros, so only finite sets occur, and the whole circle for an affine cost. |
| Statement 3 | [rb-toeplitz]{.node}, Statement 1: at most $k$ contacts, for every $k$, attained by $\cos k\theta$. A curve of contacts does not exist. |
| Statement 4 | [rb-shape]{.node}, Statement 5: a square opens into two triangles. The five points of $g_5$ play the part of the square, but they open in two different ways on the two sides. |
| Statement 5(a) | True on the circle, by the same proof with $8$ equations against $7$ unknowns for four contacts ($D\ge4$) and at most $D$ contacts for $D\le3$: for almost every trigonometric polynomial of degree at most $D$, $D\ge2$, the pieces are chords and triangles and every state has one optimal law. |
| Statement 5(b) | Stronger: for almost every trigonometric polynomial of degree at most $D$, $D\ge4$, all contacts in sets of two or more points are nondegenerate, by $6$ equations against $5$ unknowns for a pair. |
| Statement 6(a), (d) | True with the same proofs. Statement 6(d) is the step in [rb-shape]{.node}, Statement 2, that cuts the $k$-gon of $\cos k\theta$ into $k-2$ triangles. Statement 6(b) has no analogue. |
| Statement 6(c) | True with the same proof for $k\le3$, with dimension $3-k$: a triangle survives a small change, and chords form curves. |
| Statement 7 | The circle has $\chi=0$, so $\int\chi(C)\,d\chi=0$ and $\chi(\mathcal T)=1$. If the cost is not affine, all contact sets in $\mathcal T$ are finite and $\sum(k-2)\chi(\mathcal T_k)=-2$. For an affine cost $\mathcal T=\{f\}$ and its one contact set is the circle. With finitely many singletons and polygons this is $\#\mathcal T_1=2+\sum_j(r_j-2)$, [rb-shape]{.node}, Statement 9. |

Two sharp counts of the rebit have no analogue that we know. The first is the bound $k$ on the contacts of one plane: on the sphere a finite contact set has at most $\nu(k)$ points, attained for $k\le4$, and for $k\ge5$ we do not know whether the bound $(k-1)^2$ is attained. The second is the bound $\sum_j(r_j-2)\le k-2$ on all polygons together. On the sphere nothing sharp is known to us about the number of solids for any $k\ge3$. (For $k=2$ and a cost that is not affine there are none, by Statement 3.)

## Prior work

**The hull of the contacts.** Oberman and Silvestre, *The Dirichlet problem for the convex envelope*, arXiv:1007.0773, Theorem 3.2, prove for boundary data on any compact domain that the set where the envelope meets a supporting plane is the convex hull of its boundary points. With the ball as domain this is the first half of Statement 1(a). Uhlmann, *Roofs and Convexity*, arXiv:1108.3218, Propositions 3.6 and 3.6.a, has the same for the states of any system: each state lies in a complete convex leaf, generated by the pure states of its optimal decompositions. The length given there is $d^2$, here four. Osborne, *Convex hulls of varieties and entanglement measures based on the roof construction*, quant-ph/0402055, §2 (after Proposition 2.6), describes the roof as a union of polytopes with pairwise empty intersection. Under [H2]{.usehyp}, Statement 1(b) divides the closed ball into disjoint hulls of full contact sets. They are polytopes when the contact sets are finite. For $z^2$ they are discs. If $f$ is only differentiable, hulls with more than one contact are still disjoint, but a pure state may have no last plane: for $-(1-z)^{3/4}$ the quotient in @eq-hull-slope is unbounded at the north pole. The two hemispheres of $|z|$ show what can happen without a derivative.

**Tetrahedra in the Bloch ball.** Lohmayer, Osterloh, Siewert and Uhlmann, quant-ph/0606071, Fig. 2 and the section "Convex roofs", found for the three-tangle on the span of the GHZ and W states two simplices on the threefold axis with a family of triangles between them. That is the picture of Statement 4(b) for another cost. Osterloh, arXiv:2501.07084, Fig. 1, describes the whole ball for the square root of the three-tangle: five tetrahedra, families of triangles, and chords elsewhere. There the outer tetrahedra share faces with the inner one. Statement 1(b) does not forbid it, because that cost is not differentiable at its zeros. The zeros of a polynomial tangle in a Bloch sphere, and the polytope they span, are in Osterloh, Siewert and Uhlmann, arXiv:0710.5909, and in Osterloh, arXiv:1609.08537, Fig. 1. The same Fig. 1 of arXiv:2501.07084 and its §II rest on a property called zero-state locking. We have not checked that argument and use nothing from it.

**Hulls of varieties.** Ranestad and Sturmfels, arXiv:1004.3018, Theorem 1.1, treat a smooth compact real algebraic variety that spans the space. They describe the smallest algebraic set containing the boundary of its convex hull, by the hyperplanes tangent at $k$ points. They assume that only finitely many hyperplanes are tangent at infinitely many points to the variety completed by its complex points and its points at infinity. The graph of $z^2$ over the sphere violates that assumption: each plane $2sz-s^2$ touches it along a circle.

**Zeros.** The bound $b^2+c^2$ of Statement 3 with $c=1$ is $n^2+1$ for the equation $\bar\zeta=r(\zeta)$ with $r$ rational of degree $n$. Khavinson and Neumann, math/0401188, attribute it to Witt for gravitational lenses, and improve it to $5n-5$ (Theorem 1). For $n=2$ and $n=3$ the two agree, and give five and ten. The equation solved for $g_{10}$ is of the type of a lens with three equal masses at the corners of a triangle. For larger $n$ their bound is smaller. It is B3 above, and it is the reason why $\nu(k)$ is $(k-1)^2$ and not $(k-1)^2+1$ for $k\ge5$.

**Counting.** Ghomi, arXiv:1501.07626, Lemma 2.2 and Notes 2.5 and 2.6, has the tree and Umehara's equality for the circle, as recorded in [rb-shape]{.node}. The Euler integral is taken from Curry, Ghrist and Robinson, arXiv:1202.0275. Statement 7 is close to work of Sedykh that we know only from abstracts. "On the topology of singularities of Maxwell sets", Mosc. Math. J. 3 (2003), 1097–1112, treats the global minima of a generic family of smooth functions, and the planes under $f$ are the global minima of the family $\mathbf n\mapsto f(\mathbf n)-\mathbf b\cdot\mathbf n$. The abstract says that the Euler number of each odd-dimensional set of singularities of a given type is a universal linear combination of those of the even-dimensional sets of higher codimension, and it announces generalisations to many dimensions of Bose's formula. The relation $a_3=a_1+2v_4$ has this form and is probably a case of it. We could not obtain the text, so we have not checked this, nor whether the generalised Bose formula contains $\chi(\mathcal T_2)=1+2a_1+v_4$. We claim neither as new. Bose's formula itself (1932, as quoted by Akopyan and others, arXiv:0906.3823, Section 2) says that the circles of curvature inside a generic oval outnumber the inscribed circles touching it three times by two. It has the form of the case of triangles on the circle. What Statement 7 adds to the abstracts is that @eq-hull-count needs no genericity.

We have not found Statements 5 and 6(b) for roofs, nor Statement 7 in the language of roofs. The methods are standard, counting equations, differentiating a minimum, and integrating the Euler number, and we claim no more than their use here.

## Is this the natural form?

Statement 1 is. It says that a roof is a partition of the ball by the planes under one graph, and it contains the partner of each pure state (@eq-hull-slope). The list of contact sets is not a natural object, since Statement 2 shows that there is no list without a hypothesis. What is natural is the answer to "for almost every cost", and it is short: one cheapest preparation for every state. Statement 7 is the natural form of the count. On the circle it gives back the count of the tree. The space $\mathcal T$ always has Euler number one, and the pure states above it have the Euler number of the circle, $0$, or of the sphere, $2$. For $k\ge5$ we do not know the sharp bound in Statement 3. A proof that uses positivity more directly than B1 and B2 would be better. The second reader notes that step $\langle1\rangle2$ of the passage marked † can do without Sard's theorem: once $d-c^2/(4A)>0$ is known, the rank six follows by hand from a shift along $\mathbf u$ and a turn of $\mathbf u$.

## Proposed dictionary entries

- *Plane under $f$*, *contact set* $C(\ell)$: as in [H1]{.usehyp}.
- *Last plane* $\ell_{\mathbf p}$ at a pure state and *last slope* $u(\mathbf p)$: @eq-hull-slope. $\mathcal T$: the set of last planes.
- *Nondegenerate contact*: the gap has a positive second derivative along the sphere in every direction.
- *Euler number* $\chi$ of a set cut into deformed open cubes: number of even-dimensional pieces minus number of odd-dimensional ones.

## References fetched

Into `refs/`, each with PDF, text and abstract: `curry-2012-euler-calculus-1202.0275`, `khavinson-2004-rational-harmonic-math-0401188`, `osterloh-2008-tangles-superpositions-0710.5909`, `lohmayer-2006-three-tangle-quant-ph-0606071`, `osterloh-2016-zero-polytope-1609.08537`, `osterloh-2025-ghz-w-exact-roof-2501.07084`, `ghomi-2015-boundary-torsion`, `fulton-2008-algebraic-curves`, and two that were searched but are not cited, `regula-2016-polynomial-measures-1512.03326` and `regula-2016-geometric-approach-1606.06184`.
