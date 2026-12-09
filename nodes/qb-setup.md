---
id: "qb-setup"
title: "States in a ball, pure states on a sphere"
status: "draft"
depends: "[rb-setup]{.node}, Statements 1–2. [fd-ensembles]{.node}, Statement 1. [rf-duality]{.node}, Statement 1. [rb-real]{.node}, Statements 1–3. Dictionary sections “The qubit” and “Entanglement”."
source: "nodes/qb-setup.md"
---

Put weights on a sphere. Their centre of mass is a point of the ball, and that point is the state they prepare. Many arrangements share the same centre of mass, and if each point of the sphere has a price, they cost different amounts. The rebit was the flat disc through the middle of this ball. One more fact puts the sphere to use far beyond a single qubit. A state with exactly two nonzero eigenvalues, of any system however large, can only be prepared from the pure states of a sphere.

::: {.hyp #H1}

Use the dictionary's qubit: $\rho=\tfrac12(I+\mathbf r\cdot\boldsymbol\sigma)$ with $\boldsymbol\sigma=(X,Y,Z)$, and $P(\mathbf n)=\tfrac12(I+\mathbf n\cdot\boldsymbol\sigma)$ for $|\mathbf n|=1$. A preparation is a probability law $\mu$ on the unit sphere, and its mean is $\int\mathbf n\,d\mu$. A cost is a continuous real function $f$ on the sphere. Its roof $R_f(\mathbf r)$ is the least value of $\int f\,d\mu$ among laws with mean $\mathbf r$.

:::

## The ball and its preparations

::: {.statement title="1. The mean fixes the state"}

Under [H1]{.usehyp} the states fill the closed ball $|\mathbf r|\le1$. The eigenvalues of $\rho$ are $(1\pm|\mathbf r|)/2$, so the pure states are the points of the sphere. A law $\mu$ prepares $\rho$, meaning $\int P(\mathbf n)\,d\mu=\rho$, exactly when its mean is $\mathbf r$. Every point of the ball has a preparation, and at a point of the sphere the only one is the point mass there. For every continuous cost the roof is attained, by a law on at most five points.

:::

::: proof

::: {.step #s1}

The length of $\mathbf r$ gives the spectrum.

::: pf

The trace is one. Since $(\mathbf r\cdot\boldsymbol\sigma)^2=|\mathbf r|^2I$, the determinant is $(1-|\mathbf r|^2)/4$. The two eigenvalues therefore have sum one and product $(1-|\mathbf r|^2)/4$, so they are $(1\pm|\mathbf r|)/2$. Positivity is $|\mathbf r|\le1$, and rank one is $|\mathbf r|=1$.

:::
:::

::: {.step #s2}

Averaging projectors averages Bloch vectors, and every point of the ball is a mean.

::: pf

$P(\mathbf n)$ is affine in $\mathbf n$, so $\int P\,d\mu=\tfrac12(I+(\int\mathbf n\,d\mu)\cdot\boldsymbol\sigma)$. For $\mathbf r\ne0$ put $\mathbf u=\mathbf r/|\mathbf r|$; for $\mathbf r=0$ take any unit $\mathbf u$. Weights $(1+|\mathbf r|)/2$ at $\mathbf u$ and $(1-|\mathbf r|)/2$ at $-\mathbf u$ have mean $\mathbf r$. These are the two eigenvectors of $\rho$ with their eigenvalues.

:::
:::

::: {.step #s3}

A pure state has one preparation.

::: pf

For any law of mean $\mathbf r$, $\int|\mathbf n-\mathbf r|^2\,d\mu=1-2|\mathbf r|^2+|\mathbf r|^2=1-|\mathbf r|^2$. At $|\mathbf r|=1$ it vanishes, so $\mathbf n=\mathbf r$ almost surely.

:::
:::

::: {.step .qed}

::: pf

Attainment and the five points are [rf-duality]{.node}, Statement 1(a) and (c), for $V=\mathbb C^2$, where $r^2+1=5$.

:::
:::
:::

## A measurement for each preparation

At the centre, the north and south poles with equal weights prepare $I/2$, and so do the four corners of a regular tetrahedron, or the uniform law on the whole sphere. Each is what one half of a Bell pair becomes when the other half is measured.

::: {.statement title="2. The effect for an event"}

Let $|\mathbf r|<1$. Purify $\rho$ in an orthonormal eigenbasis as in [fd-ensembles]{.node}, Statement 1, with the partner a copy of $\mathbb C^2$, and transpose in that basis. Labelled preparations of $\rho$ and rank-one measurements on the partner then determine each other, event by event, through
$$
\sqrt\rho\,M(B)\sqrt\rho=\int_B P\,d\mu .
$$
For an atom of weight $p_i$ at $\mathbf n_i$ the effect is $M_i=p_i\rho^{-1/2}P(\mathbf n_i)\rho^{-1/2}$. At the centre $M_i=2p_iP(\mathbf n_i)$. These effects add to $I$ exactly when $\sum_ip_i\mathbf n_i=0$. **The preparations of $I/2$ are the laws with mean zero.**

:::

::: proof

::: {.step .qed}

::: pf

The first part is [fd-ensembles]{.node}, Statement 1, for a state of full rank on $V=\mathbb C^2$. At $\mathbf r=0$, $\rho^{-1/2}=\sqrt2\,I$, so $M(B)=2\int_BP\,d\mu$. Its total is $\int(I+\mathbf n\cdot\boldsymbol\sigma)\,d\mu=I+(\int\mathbf n\,d\mu)\cdot\boldsymbol\sigma$, which is $I$ exactly when the mean is zero.

:::
:::
:::

For the uniform law the effects are $M(B)=2\int_BP\,d\nu$, of total $I$. Off the centre, take $\rho=\operatorname{diag}(t,1-t)$ with $0<t<1$. Measuring the partner along the uniform equator then prepares the latitude $\sqrt t\,|0\rangle+e^{i\varphi}\sqrt{1-t}\,|1\rangle$, with the angle $\varphi$ still uniform ([fd-ensembles]{.node}, example after Statement 3).

## Every rank-two state is a qubit

::: {.hyp #H2}

Let $\mathcal H$ be the finite-dimensional Hilbert space of any system. Let $\rho$ be a state on $\mathcal H$ of rank two, $V=\operatorname{supp}\rho$, and $U:\mathbb C^2\to V$ an isometry onto $V$ (a choice of orthonormal basis of $V$, the *logical basis*). For a state $\omega$ supported in $V$, its *logical Bloch vector* $\mathbf r_U(\omega)$ is the Bloch vector of $U^\dagger\omega U$. For a continuous cost $E$ on the rays of $\mathcal H$, its *restriction* is $f_U(\mathbf n)=E\big(UP(\mathbf n)U^\dagger\big)$.

:::

::: {.statement title="3. One sphere for each support"}

Under [H1]{.usehyp} and [H2]{.usehyp}:

(a) The states supported in $V$ are the matrices $U\tfrac12(I+\mathbf r\cdot\boldsymbol\sigma)U^\dagger$ with $|\mathbf r|\le1$. The sphere consists of the rays of $V$, and the open ball consists of the states whose support is exactly $V$.

(b) Every preparation of $\rho$ uses only rays of $V$. The preparations of $\rho$ are therefore exactly the laws on the sphere with mean $\mathbf r_U(\rho)$, and
$$
R_E(\rho)=R_{f_U}\big(\mathbf r_U(\rho)\big),
$$
with the optimal preparations corresponding.

(c) Another logical basis $UW$, with $W$ a $2\times2$ unitary, turns the whole picture by one rotation $O_W$ of the sphere: $\mathbf r_{UW}=O_W\mathbf r_U$ and $f_{UW}(O_W\mathbf n)=f_U(\mathbf n)$.

:::

::: proof

::: {.step #p3-s1}

A positive matrix supported in $V$ is the image of a positive $2\times2$ matrix.

::: pf

If $\omega\ge0$ and $\omega=UU^\dagger\omega UU^\dagger$, put $\sigma=U^\dagger\omega U$. Then $\sigma\ge0$, $\operatorname{Tr}\sigma=\operatorname{Tr}\omega$, $\omega=U\sigma U^\dagger$, and the two have the same rank. Statement 1 applies to $\sigma$.

:::
:::

::: {.step #p3-s2}

Each prepared ray lies in $V$, and the mean is carried along.

::: pf

The squared distance of a prepared ray from $V$ has mean $\operatorname{Tr}((I-UU^\dagger)\rho)=0$ ([fd-ensembles]{.node}, step $\langle1\rangle2$ of Statement 1; [rf-duality]{.node}, Statement 1(b)). So almost every prepared ray is $UP(\mathbf n)U^\dagger$ for one $\mathbf n$, and $\int UP(\mathbf n)U^\dagger\,d\mu=U\big(\int P\,d\mu\big)U^\dagger$. Conversely every law on the sphere with mean $\mathbf r_U(\rho)$ prepares $\rho$. The costs agree term by term, so the two minima and their minimisers agree.

:::
:::

::: {.step .qed}

::: pf

The map $\sigma\mapsto W^\dagger\sigma W$ is linear, keeps trace and determinant, and sends traceless Hermitian matrices to traceless Hermitian matrices. On Bloch vectors it is therefore linear and keeps lengths, so it is orthogonal. Its determinant is $+1$, because every unitary is joined to $I$ by a path of unitaries and the determinant cannot jump. The new coordinates of the same ray are $W^\dagger$ times the old ones, which gives both formulas.

:::
:::
:::

**What carries over, and what depends on the embedding.** By (b), whatever the `qb-*` nodes prove about a cost on the sphere applies to $f_U$. This covers the roof, its optimal laws, its supporting planes, the moment matrices of [qb-moments]{.node}, and the pushes of [qb-symmetry]{.node}. The rank-two states of every system are covered in this way, one ball per support. Three things are not visible in the ball alone. First, the cost $f_U$ is the restriction of a physical cost, and it changes with how $V$ sits inside $\mathcal H$ (entanglement entropy on two different supports gives two different functions on the sphere). Second, *which* points of the sphere are product states depends on the embedding (Statement 4). Third, local operations are not maps of one ball. A local filter $A\otimes B$ carries $V$ to another plane $(A\otimes B)V$, and it acts from one sphere to the other as a push ([qb-symmetry]{.node}, Statement 6). A local unitary is the case in which the push is a rotation. Protocols whose intermediate states leave $V$ are not drawn in one ball at all.

## Which points of the sphere are products

::: {.hyp #H3}

Let $\mathcal H=\mathcal A\otimes\mathcal B$ with $\dim\mathcal A,\dim\mathcal B\ge2$, and let $V\subset\mathcal H$ have dimension two. A unit vector is a *product* when its coefficient matrix $Z$ has rank one. Its *weight outside the largest Schmidt term* is $1-\lambda_{\max}(ZZ^\dagger)$, which vanishes exactly on products. The concurrence of a two-qubit ray is $c=2|\det Z|$ (dictionary, “Concurrence”).

:::

::: {.statement title="4. Product points and separable states"}

Under [H3]{.usehyp}:

(a) The sphere of $V$ contains no product point, exactly one, exactly two, or consists of product points only. For two qubits there is always at least one: span$\{|00\rangle,|11\rangle\}$ has two, span$\{|00\rangle,(|01\rangle+|10\rangle)/\sqrt2\}$ one, and span$\{|00\rangle,|01\rangle\}$ only products. For $\mathbb C^2\otimes\mathbb C^3$ the plane spanned by $(|00\rangle+|11\rangle)/\sqrt2$ and $(|01\rangle+|12\rangle)/\sqrt2$ has none. On it, every unit vector has weight at least $1/4$ outside its largest Schmidt term.

(b) The separable states supported in $V$ are the mixtures of its product points. In the ball they form the empty set, a point, a chord, or the whole ball.

(c) For two qubits, in a logical basis $U$, the concurrence of the ray of $U\alpha$ ($\alpha\in\mathbb C^2$ a unit vector) is $|q_V(\alpha)|$, with the quadratic form
$$
q_V(\alpha)=(U\alpha)^{\mathsf T}(Y\otimes Y)(U\alpha).
$$
Its zeros are the product points of $V$, counted with multiplicity.

:::

::: proof

::: {.step #p4-s1}

Along a plane the $2\times2$ minors are quadratic.

::: pf

Write the vectors of $V$ as $sZ_1+tZ_2$ for a basis $Z_1,Z_2$. Rank one means that all $2\times2$ minors vanish, and each minor is a homogeneous quadratic polynomial in $(s,t)$. If every minor is identically zero, every ray is a product. Otherwise a nonzero minor factors into two linear forms over $\mathbb C$, so it vanishes on at most two rays, and the product rays are among those.

:::
:::

::: {.step #p4-s2}

The examples.

::: pf

For two qubits there is one minor, $\det(sZ_1+tZ_2)$, and a homogeneous quadratic always has a zero over $\mathbb C$. In the three examples it is $st$, $-t^2/2$ and $0$. In the $2\times3$ example
$$
sZ_1+tZ_2=\frac1{\sqrt2}\begin{pmatrix}s&t&0\\0&s&t\end{pmatrix},
$$
whose minors are $s^2$, $st$ and $t^2$, with no common zero except $s=t=0$. For a unit vector, $ZZ^\dagger=\tfrac12\begin{pmatrix}1&t\bar s\\ s\bar t&1\end{pmatrix}$ has eigenvalues $(1\pm|st|)/2$. Since $|st|\le1/2$, the weight outside the largest term is at least $1/4$, with equality at $|s|=|t|$.

:::
:::

::: {.step #p4-s3}

Separable states use product points of $V$.

::: pf

A separable state supported in $V$ is a mixture of product rays. That mixture is a preparation, so its rays lie in $V$ by Statement 3(b). Conversely a mixture of product points of $V$ is separable by definition. The convex hull of no point, one point, two points, or the whole sphere gives the four cases.

:::
:::

::: {.step .qed}

::: pf

With $Y\otimes Y$ written out, $\psi^{\mathsf T}(Y\otimes Y)\psi=-2(\psi_{00}\psi_{11}-\psi_{01}\psi_{10})=-2\det Z$. So $|q_V(\alpha)|=2|\det Z|=c$. As $q_V$ is the determinant of step $\langle1\rangle1$ in other coordinates, its zeros are the product points, with the multiplicity of the roots of a binary quadratic.

:::
:::
:::

The four cases of (b) are the four ways the separable states can meet a rank-two face of the two-qubit state space. In the canonical case span$\{|00\rangle,|11\rangle\}$ the product points are the poles, and $c=\sqrt{n_x^2+n_y^2}$ is the distance from the axis through them. [qb-formation]{.node} starts from this picture.

## On the circle

The rebit is the great circle $n_y=0$, with $\mathbf r=(x,0,z)$ and Bloch number $m=z+ix$. Statement 1 becomes [rb-setup]{.node}, Statement 1: the disc, the circle, and $c_1=m$. Two things change. A real state can now also be prepared from rays off the circle, since only $\int n_y\,d\mu=0$ is required. And the point mass at a rim point is still the only preparation there. Statement 2 becomes [rb-setup]{.node}, Statement 2, where the effects are real and the transposition in the purification basis does nothing.

Statement 3 on the circle concerns a real rank-two state of a real system. Its support has a real logical basis, and the real rays of $V$ form the circle. The roof over real preparations is then the rebit roof $R^{\mathbb R}_{f_U}(m)$. In general it is larger than the roof of Statement 3(b), which allows all rays of $V$. [rb-real]{.node} says when they agree. Statement 1 there: exactly when a supporting line of the circle problem extends to a plane under the cost on the whole sphere, possibly tilted in $n_y$. Statement 2: for costs symmetric under $n_y\to-n_y$, exactly when $g(u,y)\ge R^{\mathbb R}_f(u)$ everywhere on the sphere. Statement 3: for quadratics the gap is $\max\{0,\lambda_{\rm low}(Q)-d\}(1-|m|^2)$.

Statement 4 on the circle: the product points of span$\{|00\rangle,|11\rangle\}$ are the poles $z=\pm1$, which lie on the circle. For the real plane spanned by $(|00\rangle+|11\rangle)/\sqrt2$ and $(|01\rangle-|10\rangle)/\sqrt2$, $q_V(\alpha)=-(\alpha_0^2+\alpha_1^2)$ vanishes only at $\alpha_0/\alpha_1=\pm i$. These are the poles $n_y=\pm1$, off the circle. So the circle of a two-qubit support can contain no product point, while its sphere always contains one. At the centre this costs one bit over real preparations and nothing over all preparations ([qb-formation]{.node}, “On the circle”).

## Prior work

Statement 2 is [fd-ensembles]{.node}, Statement 1, for a qubit. Its prior results are recorded there (Halvorson, Theorem 1, Eq. (6); Nielsen, Theorem 2; Wootters 2018, Eqs. (7)–(10)). The reduction in Statement 3 is used by Osborne in the proof of Theorem 1 (the paragraph after Eq. (18); local copy `refs/osborne-2005-rank-two-quant-ph-0203087`). There, a rank-two state of two qudits is drawn at the centre of mass of points on the Bloch sphere of its two eigenvectors. Statement 4 is elementary. We have not looked for its first appearance and claim nothing new for it. The part that is ours is the bookkeeping: what one ball per support carries for every cost, and the list of what it does not carry.

::: check

**Numerical check.** The script `runs/qubit/qb-setup/check.py` (seed 50921) writes `runs/qubit/qb-setup/check.json`. Statement 1 was tested on 50 random states. Statement 2 was tested on 40 random finite preparations from the unitary rule of [fd-ensembles]{.node}, 10 of them at the centre. The direct measurement on the purification reproduced every weighted ray, with largest entrywise error $2.0\times10^{-15}$. Statement 3 was tested on 30 random planes $V\subset\mathbb C^3\otimes\mathbb C^3$ with random preparations of a random rank-two state. Every prepared vector lay within $1.6\times10^{-15}$ of $V$. The logical means matched to $1.4\times10^{-15}$, and a change of logical basis acted as one rotation to $1.4\times10^{-15}$. Statement 4: on 100 random two-qubit planes the two roots of $q_V$ are products to machine precision. The $2\times3$ example has least weight $0.2499999999999999$ outside the largest Schmidt term (grid of 4000 points, then a local search). Ten random planes each of $\mathbb C^2\otimes\mathbb C^3$ and $\mathbb C^3\otimes\mathbb C^3$ had no product ray, with least weights at least $0.0187$ and $0.0471$. These are floating-point results.

:::

## Is this the natural form?

The natural object is the face. The states supported in a plane $V$ form a face of the state space, and for $\dim V=2$ that face is a ball. Statement 3 says that a convex roof never leaves the face of its state. Everything else is coordinates. The logical basis is a choice, and Statement 3(c) says the choice costs only a rotation. The one thing that needs the embedding is the list of product points. Naming them as the zeros of $q_V$ makes the two-qubit case concrete.

## Proposed dictionary entries

**Logical basis, logical Bloch vector.** For a two-dimensional support $V$, an isometry $U:\mathbb C^2\to V$, and $\mathbf r_U(\omega)$ for the Bloch vector of $U^\dagger\omega U$. **Restriction** $f_U(\mathbf n)=E(UP(\mathbf n)U^\dagger)$ of a cost $E$. **Product points** of $V$: the points of its sphere whose rays are products. For two qubits, **$q_V(\alpha)=(U\alpha)^{\mathsf T}(Y\otimes Y)(U\alpha)$**, with $c=|q_V|$ on unit vectors.
