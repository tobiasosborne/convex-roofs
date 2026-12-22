---
id: "bk-twocosts"
title: "Two costs at once"
status: "draft"
depends: "The dictionary, Preparations. No node. Outside linear algebra and calculus the proofs use Brouwer's fixed point theorem and nothing else."
source: "nodes/bk-twocosts.md"
---

Let $f$ and $g$ be two continuous functions on the pure states of a finite-dimensional system. Every mixed state is a mixture of pure states on which $f$ is constant and $g$ is constant. For complex states this is a corollary of a printed theorem: N. Kumar and M. M. Wolf, arXiv:2607.23066 (preprint, July 2026), Theorem 1. Their proof uses the topology of the space of orthonormal bases, and it gives fewer states than the proof below ([bk-rstates]{.node}). This node has a short proof from Brouwer's fixed point theorem. It also gives four functions for quaternionic states and one for real states (Statement 1). A second proof gives a general form for compact sets (Statements 4 and 5). Statement 2 shows that the numbers one, two, four cannot be raised, at any mixed state. Statement 3 is the case of expectation values, where the rank is enough states; it is known for complex states.

If $f$ is a continuous entanglement measure of complex pure states and $g$ is an energy $\langle H\rangle$, the constant value of $g$ is $\operatorname{tr}\rho H$. So every state is a mixture of pure states of equal energy and equal entanglement.

**State of this node (22 December 2026).** Reviewed once (`reviews/bk-twocosts.md`): no statement was found false, and four major points of presentation, credit and code were raised. They are repaired here. Nobody has read the repaired passages, so the node is a draft.

## Setting

::: {.hyp #H0}

$\mathbb K$ is $\mathbb R$, $\mathbb C$ or the quaternions $\mathbb H$, and $d=1,2,4$ is the number of real parameters in one entry. Vectors of $\mathbb K^n$ are columns, and scalars act from the right. A *state* is a Hermitian matrix $\rho\ge0$ over $\mathbb K$ with trace 1. A *pure state* is $\psi\psi^*$ with $\psi^*\psi=1$. The pure states of $\mathbb K^n$ form a compact set $P(\mathbb K^n)$ in the real vector space of Hermitian matrices. For a Hermitian matrix $A$ over $\mathbb K$ the mean value $\langle A\rangle_\psi=\psi^*A\psi$ is real, and $\langle A\rangle_\rho=\operatorname{Re}\operatorname{tr}A\rho$.

:::

Two facts from linear algebra hold for all three. A Hermitian matrix has an orthonormal basis of eigenvectors with real eigenvalues. Every real linear function of a Hermitian matrix $\rho$ is $\operatorname{Re}\operatorname{tr}A\rho$ for one Hermitian matrix $A$. For matrices over $\mathbb H$ the trace itself need not be cyclic, but its real part is: $\operatorname{Re}\operatorname{tr}BC=\operatorname{Re}\operatorname{tr}CB$, because $\operatorname{Re}(ab)=\operatorname{Re}(ba)$ for two quaternions. A reader may take $\mathbb K=\mathbb C$, $d=2$ throughout.

A *preparation* of $\rho$ is a finite family of pure states $\psi_i$ with weights $p_i>0$, $\sum_ip_i=1$ and $\sum_ip_i\,\psi_i\psi_i^*=\rho$. All its members lie in the support of $\rho$. The convex hull of a set, written $\operatorname{conv}$, is the set of all averages of finitely many of its points. Three theorems are used by name. *Carathéodory*: in an affine space of dimension $k$ every point of a convex hull is an average of at most $k+1$ points of the set. *Brouwer*: every continuous map of a closed ball, or of a simplex, to itself has a fixed point. *Borsuk and Ulam*, for examples only: an odd continuous map from the sphere $S^k$ to $\mathbb R^k$ has a zero.

## The theorem

::: {.statement title="1. One, two or four functions constant at once"}

Assume [H0]{.usehyp}. Let $\rho$ be a state of rank $r$ over $\mathbb K$, and let $f_1,\dots,f_d$ be continuous real functions on the pure states of the support of $\rho$. Then $\rho$ has a preparation on which every $f_i$ is constant, with at most $r+d\,r(r-1)/2$ members.

:::

::: proof

The idea: if every value $c$ could be cut off from $\rho$ by a plane, that is by a Hermitian matrix $H_c$, take the lowest eigenvector of $H_c$. It is on the wrong side of the plane. A family of Hermitian matrices with $d$ parameters has in general no crossing of its two lowest levels, so this eigenvector depends continuously on $c$. Brouwer's theorem then gives a state that is on both sides.

If $r=1$ then $\rho$ is pure and is its own preparation. Let $r\ge2$ and identify the support of $\rho$ with $\mathbb K^r$. The Hermitian $r\times r$ matrices form a real vector space $\mathcal H$ of dimension $N(r)=r+d\,r(r-1)/2$. Put $F=(f_1,\dots,f_d)$ and let $D\subset\mathbb R^d$ be a closed ball that contains all values of $F$.

::: {.step #s1}

Suppose, for this step and the next three, that no value $c$ of $F$ has $\rho$ in the convex hull of $\{F=c\}$. Then there are Hermitian matrices $H_c$, $c\in D$, such that $c\mapsto H_c$ is Lipschitz, $\langle H_c\rangle_\rho=0$ for every $c$, and $\langle H_c\rangle_\psi>0$ whenever $F(\psi)=c$.

::: pf

Fix $c\in D$. The set $\{F=c\}$ is compact, so its convex hull is compact, and the hull does not contain $\rho$. A hyperplane separates them: there is a Hermitian matrix $G^c$ with $\langle G^c\rangle_\rho=0$ and $\langle G^c\rangle_\psi>0$ on $\{F=c\}$. (Every affine function of a state is a mean value, since a constant $a$ is $\langle a1\rangle$.) If $\{F=c\}$ is empty take $G^c=0$. The set $F(\{\psi:\langle G^c\rangle_\psi\le0\})$ is compact and does not contain $c$. Let $U_c$ be its complement in $D$. This is an open neighbourhood of $c$, and $\langle G^c\rangle_\psi>0$ whenever $F(\psi)\in U_c$. Finitely many of these sets, $U_{c_1},\dots,U_{c_m}$, cover $D$. Let $d_i(c)$ be the distance from $c$ to $D\setminus U_{c_i}$ (put $d_i=1$ if this set is empty), $\lambda_i=d_i/\sum_jd_j$ and $H_c=\sum_i\lambda_i(c)G^{c_i}$. The functions $\lambda_i\ge0$ are Lipschitz with sum 1, and $\lambda_i(c)>0$ only for $c\in U_{c_i}$. So $\langle H_c\rangle_\rho=0$, and if $F(\psi)=c$, then $\langle H_c\rangle_\psi$ is an average of positive numbers.

:::
:::

::: {.step #s2}

There is $\delta>0$ with $\langle H_{F(\psi)}\rangle_\psi\ge\delta$ for all pure states $\psi$.

::: pf

This is a continuous function of $\psi$ on a compact set, and it is positive by @s1.

:::
:::

::: {.step #s3}

For almost every $X\in\mathcal H$ the smallest eigenvalue of $H_c+X$ is simple for every $c\in D$, that is, its eigenspace has dimension one over $\mathbb K$.

::: pf

Let $T\in\mathcal H$ have a smallest eigenvalue $\lambda$ that is not simple. Choose a two-dimensional subspace $L$ of its eigenspace. After a permutation of the rows, $L$ consists of the vectors $\begin{pmatrix}w\\Zw\end{pmatrix}$, $w\in\mathbb K^2$, for one matrix $Z\in\mathbb K^{(r-2)\times2}$. The orthogonal complement of $L$ is spanned by the columns of $B_Z=\begin{pmatrix}-Z^*\\1\end{pmatrix}$. The matrix $T-\lambda$ vanishes on $L$, so
$$
T=\lambda+B_Z\,Y\,B_Z^*\qquad\text{with a Hermitian }(r-2)\times(r-2)\text{ matrix }Y.
$$
(For $r=2$ this reads $T=\lambda$.) If the smallest eigenvalue of $H_c+X$ is not simple, then $X=T-H_c$ for such a $T$. So $X$ is a function of $(Z,\lambda,Y,c)$ and of the choice of two rows. The number of real parameters is
$$
2d(r-2)+1+N(r-2)+d=N(r)-1 .
$$
On every bounded set of parameters the function is Lipschitz. Such an image has volume zero in $\mathcal H$, whose dimension is $N(r)$: a bounded set of parameters is covered by at most $C\epsilon^{-(N(r)-1)}$ cubes of side $\epsilon$, their images lie in balls of radius $C\epsilon$, and the total volume is at most a constant times $\epsilon$. Countably many bounded sets cover all parameters, and there are finitely many choices of two rows.

:::
:::

::: {.step #s4}

Choose $X$ as in @s3 with operator norm $\|X\|<\delta/2$, and let $\psi_c$ be the pure state of the smallest eigenvalue of $H_c+X$. Then $c\mapsto\psi_c$ is continuous on $D$, and $\langle H_c\rangle_{\psi_c}<\delta$ for every $c$.

::: pf

The state $\psi_c$ is the only pure state at which the mean value of $H_c+X$ is smallest. If $c_n\to c$, every limit point of $\psi_{c_n}$ has this property for $H_c+X$, so it is $\psi_c$. By compactness $\psi_{c_n}\to\psi_c$. The smallest eigenvalue is at most the mean value at $\rho$, which is $\langle H_c+X\rangle_\rho=\langle X\rangle_\rho\le\|X\|$. So $\langle H_c\rangle_{\psi_c}\le\|X\|-\langle X\rangle_{\psi_c}\le2\|X\|<\delta$.

:::
:::

::: {.step #s5}

There is $c$ such that $\rho$ is in the convex hull of $\{F=c\}$.

::: pf

Suppose not. The map $c\mapsto F(\psi_c)$ is a continuous map from the ball $D$ to itself. By Brouwer's theorem it has a fixed point $c$. For $\psi=\psi_c$ we have $F(\psi)=c$, so $\langle H_c\rangle_\psi\ge\delta$ by @s2, and $\langle H_c\rangle_\psi<\delta$ by @s4. This is a contradiction.

:::
:::

::: {.step .qed}

The Hermitian matrices of trace 1 on the support form an affine space of dimension $N(r)-1$. By Carathéodory's theorem a point in the hull of a set in this space is an average of at most $N(r)$ points of the set.

:::
:::

*Why one, two, four.* The two lowest levels of a Hermitian matrix cross only if $d+1$ real numbers vanish: in a two-level block the difference of the diagonal entries and the $d$ components of the off-diagonal entry. A given family with $d$ parameters may have a crossing, but an arbitrarily small constant shift $X$ removes all of them. For $d+1$ parameters no shift may help. (For $\mathbb R$ and $\mathbb C$ this is the rule of von Neumann and Wigner on level crossings.)

*The constant value.* If $f$ is constant on a preparation, the constant is the mean of $f$ over it. So it lies between the least and the greatest mean of $f$ over all preparations of $\rho$, the convex roof and the concave roof of $f$ at $\rho$. Within this interval the theorem does not say where. For an expectation value it is $\langle A\rangle_\rho$.

*The number of states.* The bound $r+d\,r(r-1)/2$ is only what Carathéodory's theorem gives. For $\mathbb K=\mathbb C$ fewer than $2r$ states are enough, and $r$ if $r$ is a prime power: [bk-rstates]{.node}.

::: {.statement title="2. One function more is too many, at every mixed state"}

Assume [H0]{.usehyp}. Let $\rho$ be a state of rank $r\ge2$. There are $d+1$ Hermitian matrices $A_0,\dots,A_d$ such that no preparation of $\rho$ has all of $\langle A_0\rangle,\dots,\langle A_d\rangle$ constant.

:::

::: proof

::: {.step #p4-s1}

On $\mathbb K^2$ let $\sigma_0=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ and $\sigma_a=\begin{pmatrix}0&u_a\\\bar u_a&0\end{pmatrix}$, $a=1,\dots,d$, where $u_a$ runs through the units $1$; $1,i$; $1,i,j,k$. For every $\varphi\in\mathbb K^2$, $\sum_{a=0}^d(\varphi^*\sigma_a\varphi)^2=(\varphi^*\varphi)^2$.

::: pf

Let $\varphi=(x,y)$. Then $\varphi^*\sigma_0\varphi=|x|^2-|y|^2$ and $\varphi^*\sigma_a\varphi=2\operatorname{Re}(\bar xu_ay)=2\operatorname{Re}(u_ay\bar x)$. As $u_a$ runs through the units, these are, up to sign, twice the real components of $y\bar x$. Their squares add up to $4|x|^2|y|^2$, and $(|x|^2-|y|^2)^2+4|x|^2|y|^2=(|x|^2+|y|^2)^2$.

:::
:::

::: {.step #p4-s2}

The definition. Choose an orthonormal basis of the support of $\rho$ and let $P$ be the map from $\mathbb K^r$ to $\mathbb K^2$ that keeps the first two components. Work on the support, where $\rho$ is invertible, and put $A_a=\rho^{-1/2}P^*\sigma_aP\rho^{-1/2}$. Extend $A_a$ by zero to the rest of $\mathbb K^n$. Then $\langle A_a\rangle_\rho=\operatorname{Re}\operatorname{tr}P^*\sigma_aP=\operatorname{Re}\operatorname{tr}\sigma_a=0$ for every $a$.

:::

::: {.step .qed}

Suppose a preparation $(p_i,\psi_i)$ of $\rho$ has all $\langle A_a\rangle$ constant. The constants are $\langle A_a\rangle_\rho=0$. Put $\varphi_i=P\rho^{-1/2}\psi_i$. Then $\varphi_i^*\sigma_a\varphi_i=\langle A_a\rangle_{\psi_i}=0$ for all $a$, so $\varphi_i=0$ by @p4-s1. But $\sum_ip_i\varphi_i\varphi_i^*=P\rho^{-1/2}\rho\rho^{-1/2}P^*=PP^*=1$. This is a contradiction.

:::
:::

## Mean values: the rank is enough

::: {.statement title="3. Mean values"}

Assume [H0]{.usehyp}. Let $\rho$ be a state of rank $r$ and $A_1,\dots,A_k$ Hermitian matrices with $k\le d$. Then $\rho$ has a preparation with $r$ members, each with $\langle A_i\rangle_\psi=\langle A_i\rangle_\rho$ for $i=1,\dots,k$. The first member may be any pure state in the support of $\rho$ with these mean values.

:::

::: proof

Call a state *balanced* if its mean values of $A_1,\dots,A_k$ are those of $\rho$.

::: {.step #p5-s1}

There is a balanced pure state in the support of $\rho$.

::: pf

The balanced states on the support form a compact convex set that contains $\rho$. Let $\sigma$ be a point of it with the greatest value of $\operatorname{Re}\operatorname{tr}\sigma^2$, and $s$ its rank. This $\sigma$ is not the mean of two other balanced states (it is an *extreme point*). The Hermitian matrices on the support of $\sigma$ form a real vector space of dimension $s+d\,s(s-1)/2$. The conditions $\operatorname{Re}\operatorname{tr}\Delta=0$ and $\operatorname{Re}\operatorname{tr}A_i\Delta=0$ are $k+1\le d+1$ linear equations for such a matrix $\Delta$. If $s\ge2$, the dimension is at least $2+d$, so there is a solution $\Delta\ne0$. For small $t>0$ both $\sigma+t\Delta$ and $\sigma-t\Delta$ are balanced states, and $\sigma$ is their mean. So $\sigma$ is not extreme. Hence $s=1$.

:::
:::

::: {.step #p5-s2}

If $\sigma=\psi\psi^*$ is a balanced pure state in the support of $\rho$ and $r\ge2$, then there is $p\in(0,1)$ such that $\rho-p\sigma$ is positive and has rank $r-1$, and $(\rho-p\sigma)/(1-p)$ is a balanced state.

::: pf

On the support, $\rho-p\sigma=\rho^{1/2}(1-p\,\chi\chi^*)\rho^{1/2}$ with $\chi=\rho^{-1/2}\psi$. Take $p=1/(\chi^*\chi)$. Then $1-p\chi\chi^*$ is a projection of rank $r-1$. The trace of $\rho-p\sigma$ is $1-p$, and it is positive because the matrix is positive and not zero. The mean values are balanced by linearity.

:::
:::

::: {.step .qed}

Apply @p5-s1 and @p5-s2 $r-1$ times. The rest is a balanced state of rank 1. Each member lies in the support of $\rho$, and the first may be any balanced pure state there.

:::
:::

The rank is also needed: fewer than $r$ pure states give a state of rank less than $r$.

## The general form

The theorem has a second proof. It is longer, but it needs neither matrices nor eigenvectors, and it shows which property of the set of pure states is used.

Let $E$ be a finite-dimensional real vector space. An *affine function* on $E$ is a linear function plus a constant. For a set $S\subset E$ and an integer $k\ge1$ say that $S$ *has no holes of dimension below $k$* if for $j=0,\dots,k-1$ every continuous map from the sphere $S^j$ to $S$ extends to a continuous map from the ball $B^{j+1}$ to $S$. For $k=1$ this says that $S$ is path connected. For $k=2$ it says in addition that every loop in $S$ can be filled by a disc. (The literature says that $S$ is $(k-1)$-connected.)

::: {.hyp #H1}

$X\subset E$ is compact and not empty, $k\ge1$, and for every affine function $h$ on $E$ the set $\{x\in X: h(x)\le0\}$ is empty or has no holes of dimension below $k$.

:::

::: {.statement title="4. Some fibre has the point in its hull"}

Assume [H1]{.usehyp}. Let $F:X\to\mathbb R^k$ be continuous and let $\rho\in\operatorname{conv}X$. Then there is a value $c\in\mathbb R^k$ with $\rho\in\operatorname{conv}\{x\in X:F(x)=c\}$.

:::

::: proof

The idea: if every value could be cut off from $\rho$ by a hyperplane, one could choose a point on the wrong side of each hyperplane, continuously, because half-space sections have no small holes. Brouwer's theorem then gives a point that is on both sides.

::: {.step #p2-s1}

Let $D\subset\mathbb R^k$ be a simplex that contains $F(X)$. Suppose the statement fails for $\rho$. Then there are affine functions $h_c$ on $E$, for $c\in D$, such that $(c,x)\mapsto h_c(x)$ is continuous on $D\times X$, $h_c(\rho)=0$ for every $c$, and $h_c(x)>0$ whenever $F(x)=c$.

::: pf

Fix $c\in D$. The set $\{F=c\}$ is compact, so its convex hull is compact, and by assumption the hull does not contain $\rho$. A hyperplane separates them: there is an affine $g^c$ with $g^c(\rho)=0$ and $g^c>0$ on $\{F=c\}$. If $\{F=c\}$ is empty take $g^c=0$. The set $F(\{x\in X:g^c(x)\le0\})$ is compact and does not contain $c$. Let $U_c$ be its complement in $D$. This is an open neighbourhood of $c$, and $g^c>0$ on $\{F=c'\}$ for every $c'\in U_c$. Finitely many of these sets, $U_{c_1},\dots,U_{c_m}$, cover $D$. As in the first proof, the distances to $D\setminus U_{c_i}$, divided by their sum, are continuous functions $\lambda_i\ge0$ on $D$ with $\sum_i\lambda_i=1$ and $\lambda_i=0$ outside $U_{c_i}$. Put $h_c=\sum_i\lambda_i(c)\,g^{c_i}$. It is affine and vanishes at $\rho$, and it is continuous in $(c,x)$. If $F(x)=c$, then every $i$ with $\lambda_i(c)>0$ has $c\in U_{c_i}$ and hence $g^{c_i}(x)>0$. So $h_c(x)>0$.

:::
:::

::: {.step #p2-s2}

There is $\delta>0$ with $h_{F(x)}(x)\ge\delta$ for all $x\in X$.

::: pf

The function $x\mapsto h_{F(x)}(x)$ is continuous on the compact set $X$, and it is positive by @p2-s1.

:::
:::

::: {.step #p2-s3}

Let $\varepsilon=\delta/(2k+1)$. The simplex $D$ can be cut into finitely many simplices, meeting along common faces, such that $|h_c(x)-h_{c'}(x)|\le\varepsilon$ for all $x\in X$ whenever $c$ and $c'$ lie in one of them.

::: pf

The function $(c,x)\mapsto h_c(x)$ is uniformly continuous on the compact set $D\times X$. To cut a simplex of dimension $k$ take the centres (the means of the vertices) of all its faces. The centres of faces $\sigma_0\subset\sigma_1\subset\dots$ are the vertices of one small simplex. The diameter shrinks by the factor $k/(k+1)$ at least. Repeat.

:::
:::

::: {.step #p2-s4}

There is a continuous map $s:D\to X$ with $h_c(s(c))\le2k\varepsilon<\delta$ for every $c\in D$.

::: pf

Build $s$ on the vertices of the subdivision, then on the edges, and so on, keeping $h_c(s(c))\le2j\varepsilon$ for every $c$ in a simplex of dimension $j$.

*Vertices.* Let $v$ be a vertex. The point $\rho$ is an average of points of $X$, and the average of $h_v$ over them is $h_v(\rho)=0$. So one of them has $h_v\le0$. Call it $s(v)$.

*From $j$ to $j+1$, where $j+1\le k$.* Let $\tau$ be a simplex of dimension $j+1$ and $v$ one of its vertices. The map $s$ is already defined and continuous on the boundary of $\tau$. Projection from an interior point identifies $\tau$ with the ball $B^{j+1}$ and its boundary with $S^j$. A boundary point $c$ lies in a face of dimension at most $j$, so $h_c(s(c))\le2j\varepsilon$. Both $c$ and $v$ lie in $\tau$, so $h_v(s(c))\le(2j+1)\varepsilon$ by @p2-s3. Hence $s$ maps the boundary of $\tau$ into the set $\{x\in X:h_v(x)\le(2j+1)\varepsilon\}$. This set is not empty, and $j\le k-1$, so by [H1]{.usehyp} the map extends to $\tau$ with values in the same set. For $c\in\tau$ this gives $h_c(s(c))\le h_v(s(c))+\varepsilon\le(2j+2)\varepsilon$.

The extensions over different simplices of the same dimension agree on common faces, so the result is continuous. At $j=k$ the map $s$ is defined on $D$.

:::
:::

::: {.step .qed}

The map $c\mapsto F(s(c))$ is a continuous map from the simplex $D$ to itself. By Brouwer's theorem it has a fixed point $c$. Put $x=s(c)$. Then $F(x)=c$, so $h_c(x)\ge\delta$ by @p2-s2, and $h_c(x)<\delta$ by @p2-s4. This is a contradiction.

:::
:::

The hypothesis cannot be dropped. Let $X=\{-1,1\}\subset\mathbb R$, $k=1$, $F(x)=x$ and $\rho=0$. The whole of $X$ is a half-space section, for a constant $h$, and it is not path connected. The fibres are the two points, and neither hull contains $0$.

*Example.* Let $X$ be the unit sphere $S^k$ in $\mathbb R^{k+1}$, $k\ge1$. Its proper half-space sections are single points and caps, which are balls, and the sphere itself has no holes of dimension below $k$. So for every continuous $F:S^k\to\mathbb R^k$ every point of the ball is an average of points of the sphere with equal $F$.

## Half-spaces of pure states have no small holes

::: {.statement title="5. Half-space sections of pure states"}

Assume [H0]{.usehyp}. Let $A$ be a Hermitian matrix over $\mathbb K$ and $S=\{\psi\in P(\mathbb K^n):\langle A\rangle_\psi\le0\}$. Then $S$ is empty or has no holes of dimension below $d$. In other words, $X=P(\mathbb K^n)$ satisfies [H1]{.usehyp} with $k=d$.

:::

::: proof

::: {.step #p3-s1}

Let $W$ be the span of the eigenvectors of $A$ with eigenvalue at most $0$, and let $S$ be not empty. Then $W\ne0$, $P(W)\subset S$, and there is a continuous family of maps $\theta_t:S\to S$, $0\le t\le1$, with $\theta_0$ the identity and $\theta_1(S)\subset P(W)$.

::: pf

Write a unit vector as $\psi=u+v$ with $u\in W$ and $v$ orthogonal to $W$. Then $\langle A\rangle_\psi=u^*Au+v^*Av$ with $u^*Au\le0$, and $v^*Av>0$ unless $v=0$. If $\psi\in S$, then $u\ne0$, since otherwise $v=\psi\neq0$ and $\langle A\rangle_\psi>0$. So $W\ne0$. Let $\theta_t(\psi)$ be the pure state of the vector $u+v(1-t)$, divided by its norm. Before the division its mean is $u^*Au+(1-t)^2v^*Av\le u^*Au+v^*Av\le0$, so $\theta_t(\psi)\in S$. A scalar factor on the right of $\psi$ multiplies $u$ and $v$ alike, so $\theta_t$ is well defined on pure states.

:::
:::

::: {.step #p3-s2}

Let $m=\dim W$ and $0\le j<d$. Every continuous map $\varphi:S^j\to P(W)$ extends to a continuous map $B^{j+1}\to P(W)$.

::: pf

If $m=1$, then $P(W)$ is a point. Let $m\ge2$ and identify $W$ with $\mathbb K^m$.

::: {.step #p3-s2-1}

The map $\varphi$ can be deformed within $P(W)$ to a map $\varphi'$ that is Lipschitz as a map to Hermitian matrices.

::: pf

Cover $S^j$ by finitely many small balls with centres $x_i$, and let $\lambda_i$ be weights made of distances as in step @s1. Then $\Phi(x)=\sum_i\lambda_i(x)\varphi(x_i)$ is a Hermitian matrix, Lipschitz in $x$, and $\|\Phi(x)-\varphi(x)\|<1/4$ if the balls are small enough. A Hermitian matrix $T$ at distance less than $1/4$ from a pure state has one eigenvalue above $3/4$, and the others are below $1/4$. Let $\pi(T)$ be the pure state of the largest eigenvalue. For two such matrices
$$
\|\pi(T)-\pi(T')\|\le2\|T-T'\| .
$$
Indeed, let $\psi$ be a unit vector with $T\psi=\psi\lambda$, $\lambda>3/4$, and $R=1-\pi(T')$. Then $(\lambda-T')R\psi=R(\lambda-T')\psi=R(T-T')\psi$, and $\lambda-T'>1/2$ on the range of $R$. So $|R\psi|\le2\|T-T'\|$, and $|R\psi|$ is the norm of the difference of the two pure states. The matrices $(1-t)\varphi(x)+t\Phi(x)$ are all at distance less than $1/4$ from $\varphi(x)$. So $\pi((1-t)\varphi(x)+t\Phi(x))$ deforms $\varphi$ to $\varphi'=\pi\circ\Phi$, which is Lipschitz.

:::
:::

::: {.step #p3-s2-2}

There is a unit vector $\eta\in\mathbb K^m$ that is not orthogonal to any of the pure states $\varphi'(x)$, $x\in S^j$.

::: pf

Let $\eta$ be uniformly distributed on the unit sphere of $\mathbb K^m$. There is a constant $C_1$ with $\Pr(|\chi^*\eta|\le a)\le C_1a^d$ for all $a>0$ and every fixed unit vector $\chi$. To see this take $\chi$ to be the first basis vector and $\eta=(g,h)/|(g,h)|$ with independent standard Gaussian $g\in\mathbb R^d$ and $h\in\mathbb R^{d(m-1)}$. For $a\le\frac12$ the event implies $|g|\le2a|h|$. Its probability for given $h$ is at most a constant times $(2a|h|)^d$, and $|h|^d$ has a finite mean. For $a>\frac12$ enlarge $C_1$.

Let $L$ be a Lipschitz constant of $\varphi'$, in operator norm. Cover $S^j$ by at most $C_2N^j$ balls of radius $1/N$ with centres $y$ (for $j=0$ by its two points), and let $\varphi'(y)=\chi_y\chi_y^*$. If $\eta$ is orthogonal to $\varphi'(x)$ for some $x$ in the ball around $y$, then $\varphi'(x)\eta=0$, so $|\chi_y^*\eta|=|\varphi'(y)\eta|=|(\varphi'(y)-\varphi'(x))\eta|\le L/N$. The probability that this happens for at least one of the balls is at most $C_2N^j\,C_1(L/N)^d$. It tends to $0$ as $N\to\infty$, since $j<d$. So almost every $\eta$ will do.

:::
:::

::: {.step #p3-s2-3}

With $\eta$ as in @p3-s2-2, the map $\varphi'$ can be deformed within $P(W)$ to the constant map with value $\eta\eta^*$.

::: pf

Every $\varphi'(x)$ is the pure state of exactly one vector $\eta+w(x)$ with $w(x)$ orthogonal to $\eta$, namely of $\varphi'(x)\eta\,(\eta^*\varphi'(x)\eta)^{-1}$. So $w$ is continuous. Take the pure states of $\eta+w(x)(1-t)$, $0\le t\le1$, divided by the norm.

:::
:::

::: {.step .qed}

By @p3-s2-1 and @p3-s2-3 the map $\varphi$ can be deformed to a constant. Use the deformation parameter as the distance from the boundary of the ball: this is an extension of $\varphi$ to $B^{j+1}$.

:::

:::
:::

::: {.step .qed}

Let $j<d$ and let $\varphi:S^j\to S$ be continuous. By @p3-s1 the maps $\theta_t\circ\varphi$ deform it within $S$ to a map into $P(W)$. By @p3-s2 that map extends to a ball. Put the deformation into a shell around the ball. The result is an extension of $\varphi$ to a ball with values in $S$. Finally, every affine function on the Hermitian matrices equals $\psi\psi^*\mapsto\langle A\rangle_\psi$ on pure states for some $A$, because a constant $a$ is $\langle a\,1\rangle_\psi$.

:::
:::

Statements 4 and 5 with $k=d$ and $E$ the Hermitian matrices on the support of $\rho$ give a second proof of Statement 1.

## What it says on the circle

Let $\mathbb K=\mathbb R$ and $n=2$. The pure states of a rebit are the points of a circle, the states are the points of the disc, and $d=1$: one function.

*The theorem.* Let $f$ be a continuous function on the circle and $\rho$ a point inside. Some chord through $\rho$ has the same value of $f$ at both ends. *Proof.* Turn a chord about $\rho$ by half a turn. The difference of the values at its two ends changes its sign, so it vanishes on the way. This is Statement 1 for two levels, and two states are enough.

*An example, with all values.* Let $f=\cos2\theta$ and $\rho=(a,b)$. The set $\{f=c\}$ consists of the four corners $(\pm\sqrt{(1+c)/2},\pm\sqrt{(1-c)/2})$ of a rectangle. The rectangle contains $(a,b)$ exactly when
$$
 2a^2-1\;\le\;c\;\le\;1-2b^2 .
$$
So the constant value of $f$ is not determined by $\rho$. (Two states are enough for some values only. For others, such as $c=0$ at $(a,b)=(\frac13,\frac14)$, the point is on no side and no diagonal of the rectangle, and three are needed.) It takes every value of an interval of length $2(1-a^2-b^2)$, from the vertical chord through $\rho$ to the horizontal one. The ends of the interval are the convex roof $2x^2-1$ and the concave roof $1-2y^2$ of $f$ at $\rho$.

*One function more.* The two functions $\cos\theta$ and $\sin\theta$ are constant together only on a single point. So no point inside the disc has a preparation with both constant. This is Statement 2 for $\rho=\frac12I$; for other $\rho$ of rank 2 too, since the two functions determine the point.

*The qubit.* Here $\mathbb K=\mathbb C$, $d=2$. The chords through a point $\rho$ inside the Bloch ball are labelled by a direction $\mathbf u\in S^2$ up to sign. Let $e(\mathbf u)$ be the end of the chord in direction $\mathbf u$. For $F=(f,g)$ the map $\mathbf u\mapsto F(e(\mathbf u))-F(e(-\mathbf u))$ is odd, so it has a zero by the theorem of Borsuk and Ulam. Two pure states are enough. The same argument with $S^4$ is the quaternionic case of two levels. For three levels and more no such family of chords is available.

## Which proof covers which case

| Case | first proof (lowest eigenvalue) | second proof (no small holes) | Lean |
|---|---|---|---|
| complex, two functions | Statement 1 | Statements 4 and 5 | yes, `ConvexRoofs.exists_mixture_two_costs`, with at most $r^2$ members ([ln-core]{.node}, Statement 8) |
| real, one function | Statement 1 | Statements 4 and 5 | no |
| quaternionic, four functions | Statement 1 | Statements 4 and 5 | no |
| compact sets other than pure states | no | Statement 4 | no |

The first proof was found while Statement 1 was put into Lean for complex states ([ln-core]{.node}, "The proof of Statement 8"). There the matrix $H_c$ comes from the duality theorem for roofs. Here it comes from a separating plane, which needs less.

## Is this the natural form?

Yes for Statement 1. The number of functions is the number of parameters that can be varied without a crossing of the two lowest levels, and Statement 2 says that this is the right number at every mixed state. The first proof is the more natural one for states: it uses a lowest eigenvector where the second needs a step by step construction. Statement 4 is the natural form if one asks for the property of the set that matters. The two agree in the number: the smallest hole in a half-space of pure states of dimension at least two is the sphere $S^d$ of pure states of a two-level block. Statement 1 says nothing about the number of states beyond Carathéodory's bound. A better count needs another proof, see [bk-rstates]{.node}. Statement 3 is elementary and independent of the rest. We tried to deduce Statement 1 from Statement 3 by approximation and did not succeed.

## Prior work

- **Two continuous functions, complex states.** N. Kumar, M. M. Wolf, "The Ruskai-Audenaert conjecture & equipartitions of positive operators", arXiv:2607.23066v1, Theorem 1: if $P\ge0$ has rank at most $rn$ with $n$ prime, then $P$ is a sum of $n$ positive operators of rank at most $r$ with equal values of $k$ continuous functions, for $k\le2$ if $r=1$. For a state whose rank $r$ is a prime this gives $r$ pure states. For other ranks regard the state as a limit of states whose rank is the next prime. So Statement 1 for $\mathbb K=\mathbb C$ is a corollary, with fewer states.
- **One continuous function.** H. Yamabe, Z. Yujobo, Osaka Math. J. 2 (1950) 19–22: a continuous real function on the sphere of $\mathbb R^n$ takes one value on some orthonormal basis. Applied to $t\mapsto f(\rho^{1/2}t)$ this gives Statement 1 with $r$ states for one function, over $\mathbb R$, and over $\mathbb C$ and $\mathbb H$ too.
- **Mean values.** T. Damm, H. Faßbender, arXiv:1910.08813, Proposition 13(b): two Hermitian complex matrices of trace zero have zero diagonal in a common orthonormal basis. Applied to $\rho^{1/2}(A_i-\langle A_i\rangle_\rho)\rho^{1/2}$ this is Statement 3 for $\mathbb K=\mathbb C$. The reviewer adds: J. F. Sturm and S. Zhang (2001), Corollary 4, for one real matrix (local copy); Y. Huang and S. Zhang, "Complex matrix decomposition and quadratic programming", Theorem 2.1, for two complex ones; and He, Jiang and Zhu, arXiv:2109.05405, Theorem 1, for four quaternionic ones. All three have the count $r$. We have not read the last two. So Statement 3 is known in all three cases, and what the node has is one proof for the three, with the first member free. The decomposition into pure states with two given mean values, without the count, is in Z. Léka, D. Petz (2013), proof of Theorem 3.1, and in S. Weis, M. E. Shirokov, arXiv:2003.14302, Corollary 11; their Remark 1 has the failure of three mean values at the centre of the Bloch ball.
- **Not read.** M. C. Crabb, J. Jaworowski, "Theorems of Kakutani and Dyson revisited", J. Fixed Point Theory Appl. 5 (2009) 227–236. Its abstract announces a complex analogue of Dyson's theorem.
- **Level crossings.** That the degenerate Hermitian matrices have codimension three, and the real symmetric ones codimension two, is due to J. von Neumann and E. Wigner (1929), not read by us; the reviewer names V. I. Arnold, with codimension five for quaternions, also not read by us. The count is proved in Statement 1, step 3.
- **Selection.** The reviewer points out that step 4 of the second proof (a continuous choice on the wrong side of each plane) also follows from a selection theorem of V. Gutev (2018), Theorem 3.1. Not read by us.
- We did not find in print: Statement 4, the case of four functions over the quaternions, Statement 2 for every mixed state, and either proof by Brouwer's theorem. The searches are listed in `explore/prior-art/wave-08.md`, Section 1.

## Checked how

- Statements 1, 2, 4, 5: by proof. For complex states Statement 1 is also proved in Lean, see the table. The second proof is written anew after `explore/book/BOOK.md`, "Two costs at once", which two readers have checked for complex states.
- Statement 3 as an algorithm (numerical): `src/bk-twocosts/balanced.py` carries out the proof on 15 random states for each of $\mathbb R,\mathbb C,\mathbb H$ (seeds $100+d$), with $n=3,4,5$ and random ranks, $k=d$. It refuses states whose least positive eigenvalue is below $10^{-6}$. It returns exactly $r$ pure states each time, with sum equal to $\rho$ to $10^{-9}$ and mean values equal to $10^{-7}$.
- Statement 2 (numerical): for the matrices $A_a$ at random $\rho$ of rank 2, 3, 4 over the three number systems, all $\langle A_a\rangle_\rho$ vanish to $10^{-9}$, and the identity of its first step holds at random pure states.
- The interval of values on the circle (numerical): 200 random proposals $(a,b,c)$ (seed 7), of which 157 have $(a,b)$ in the disc, against a linear program.
- Command: `bin/light -- .venv/bin/pytest test/bk-twocosts` (10 tests).
