---
id: "rb-real"
title: "Rebit roof against qubit roof"
status: "accepted"
status_note: "Revised after round 1. Awaiting round 2."
depends: "[rb-setup]{.node}, Statement 1. [rf-duality]{.node}, Statements 1 and 3. [rf-ratio]{.node}, Statements 1–2. [rf-flat]{.node}, Statements 1–2. [rb-formation]{.node}, Statement 1 (entropy chord weights). Dictionary entries on the rebit and on witnesses."
source: "nodes/rb-real.md"
---

Two opposite points of the real circle prepare its centre. So do the two poles of the qubit sphere above and below that centre. Suppose every point on the circle costs one and the two poles are free. A real preparation must pay one. A qubit preparation can toss a fair coin and pay nothing.

![The two poles have midpoint zero. Away from the centre, the dots on the coloured chord lie a distance $h=\sqrt{1-|m|^2}$ above and below the real disc. Equal weights at those dots prepare their common projection $m$ (ring).](runs/rebit/rb-real/reflected-pair.svg){#fig-rb-real-pair}

::: {.hyp #H1}

Let $g(u,y)$ be a continuous real cost on the pure qubit sphere, where $u=z+ix$ and $|u|^2+y^2=1$. Its restriction to the real circle is $f(w)=g(w,0)$. Write $R_f^{\mathbb R}(m)$ for the rebit roof and $R_g(\rho)$ for the qubit roof at $\rho=(I+zZ+xX)/2$, $m=z+ix$. A qubit ensemble of this state must have $\int u=m$ and $\int y=0$.

:::

::: {.statement title="1. When a circle witness extends to the sphere"}

Under [H1]{.usehyp}, $R_g(\rho)\le R_f^{\mathbb R}(m)$. Equality means that some optimal qubit ensemble uses only real rays. On the rim equality always holds.

At an interior point equality holds exactly when there are a real affine function $L(u)=a+\operatorname{Re}(\bar b u)$ and a real slope $t$ such that
$$
L(m)=R_f^{\mathbb R}(m),\qquad L(u)+t y\le g(u,y)\quad\text{on the whole sphere}.
$$
On the circle this is an optimal witness, a plane under the cost that reaches the roof at $m$. If $g(u,y)=g(u,-y)$, one can take $t=0$.

:::

::: proof

::: {.step #s1}

Every real preparation is feasible on the sphere and has the same cost there.

::: pf

The first moment gives the right mean and each real ray has $y=0$. The minimum is attained on the circle by [rb-setup]{.node}, Statement 1, and on the sphere by [rf-duality]{.node}, Statement 1(a,c). Hence equality is equivalent to the claimed real optimum. At a real pure state the only qubit ensemble is its point mass by [rf-duality]{.node}, Statement 1(b), and that ray is real.

:::
:::

::: {.step #s2}

An extending witness gives a lower bound, and equality at a mixed state supplies such a witness.

::: pf

Averaging $L(u)+t y$ in any qubit ensemble of $\rho$ gives $L(m)$. For the converse, $|m|<1$ makes $\rho$ full rank on $\mathbb C^2$. By [rf-duality]{.node}, Statement 3, some Hermitian witness on that space is below $g$ on every ray and reaches $R_g(\rho)$. Its Pauli expansion reads $aI+(\operatorname{Re}b)Z+(\operatorname{Im}b)X+tY$. Its expectation is the displayed affine function. Under equality its restriction reaches the real roof.

:::
:::

::: {.step .qed}

::: pf

The two bounds give the equivalence. For a reflection-invariant cost, average the witness inequalities at $(u,y)$ and $(u,-y)$. The normal slopes cancel and the value at $m$ stays fixed.

:::
:::
:::

The normal slope matters. For $g(u,y)=y$ both roofs are zero throughout the real disc, since every feasible ensemble has mean $y=0$. At the centre the only optimal circle plane for $f=0$ is $L=0$ (average its values at opposite rim points). It extends with $t=1$. At the rim a whole-sphere witness can fail to exist even when the roofs agree. For $g=-|y|$ at $(u,y)=(1,0)$, a touching affine plane averaged at $(\sqrt{1-h^2},\pm h)$ would have to fall by at least $h$ while its argument in the disc moves only $1-\sqrt{1-h^2}=O(h^2)$.

::: {.statement title="2. A test on the whole disc for reflection-invariant costs"}

Assume [H1]{.usehyp} and $g(u,y)=g(u,-y)$. Equality holds at **every** real state exactly when
$$
g(u,y)\ge R_f^{\mathbb R}(u)\qquad (|u|^2+y^2=1).
$$
Thus one can test each sphere point against the real roof at its projection.

:::

::: proof

::: {.step #p2-s1}

Each reflected pair prepares its projection.

::: pf

Use weights $1/2,1/2$ at $(u,\pm y)$ as in @fig-rb-real-pair. By symmetry their mean cost is $g(u,y)$. If the roofs agree at $u$, this cost is at least their common minimum.

:::
:::

::: {.step .qed}

::: pf

Conversely choose a finite optimal qubit ensemble by [rf-duality]{.node}, Statement 1(c). The real roof is convex. Mixing two attaining circle laws from [rb-setup]{.node}, Statement 1, mixes their means and costs with the same weights, giving an upper bound on the minimum at the mixed mean. If the test holds, the mean sphere cost is at least the mean of the real roof at the projections, which by convexity is at least $R_f^{\mathbb R}(m)$. Statement 1 gives the reverse inequality.

:::
:::
:::

## Which costs give equality?

::: {.hyp #H2}

The sphere cost is a reflection-invariant quadratic. With $v=(z,x)^T$ write $g=\ell(v)+v^TQv+d y^2$, where $\ell$ is affine, $Q$ is real symmetric and $d$ is real. Its planar matrix $Q$ has least eigenvalue $\lambda_{\rm low}(Q)$.

:::

::: {.statement title="3. Which quadratic extensions give equality?"}

Under [H1]{.usehyp} and [H2]{.usehyp} the real roof is
$$
H(v)=\ell(v)+v^TQv+\lambda_{\rm low}(Q)(1-|v|^2).
$$
The amount saved by permitting complex rays is
$$
R_f^{\mathbb R}(m)-R_g(\rho)=\max\{0,\lambda_{\rm low}(Q)-d\}(1-|m|^2).
$$
Hence $d\ge\lambda_{\rm low}(Q)$ gives equality throughout the disc, and $d<\lambda_{\rm low}(Q)$ gives a strict saving at every interior point.

:::

::: proof

::: {.step #p3-s1}

$H(v)$ bounds the cost of every real preparation and a chord attains it.

::: {.step #p3-s1-1}

Every real ensemble with mean $v$ costs at least $H(v)$.

::: pf

Let $U=(\cos\theta,\sin\theta)^T$ be the random rim point of the ensemble. On the rim $f(\exp(i\theta))=H(U)$, and $H$ is convex on the disc because $Q-\lambda_{\rm low}(Q)I\succeq0$. By Jensen's inequality the mean cost is $\mathbb{E}[H(U)]\ge H(\mathbb{E}[U])=H(v)$. Taking the minimum gives $R_f^{\mathbb R}(m)\ge H(v)$.

:::
:::

::: {.step #p3-s1-2}

At an interior $v$, the chord parallel to an eigenvector for the least eigenvalue of $Q$ attains $H(v)$.

::: pf

The chord direction lies in the kernel of $Q-\lambda_{\rm low}(Q)I$, so $H$ is affine along the chord. Mix its endpoints with the weights that give $v$. Their mean cost is $H(v)$. At a rim point its point mass has this cost.

:::
:::

::: {.step .qed}

::: pf

The bound and the attaining preparation give $R_f^{\mathbb R}(m)=H(v)$.

:::
:::
:::

::: {.step #p3-s2}

The sphere optimum either stays on the real chord or uses the reflected pair.

::: pf

On the sphere $g-H=(d-\lambda_{\rm low}(Q))y^2$, so Statement 2 gives equality when $d\ge\lambda_{\rm low}(Q)$. For $d<\lambda_{\rm low}(Q)$ the sphere cost is the function $K(v)=\ell(v)+v^TQv+d(1-|v|^2)$ of the projection. It is convex on the disc since $Q-dI\succeq0$. The equal mixture of the two sphere points with projection $v$ attains the convex lower bound $K(v)$.

:::
:::

::: {.step .qed}

::: pf

Subtract the height in step $\langle1\rangle2$ from $H(v)$ in step $\langle1\rangle1$, using $|v|^2=|m|^2$.

:::
:::
:::

Every quadratic on the circle therefore has extensions giving equality. For $g=z^2$, $d=\lambda_{\rm low}(Q)=0$ and the common roof is $z^2$ ([rf-duality]{.node}, opening example).

**Variance and related costs.** For $g=y_B-y_A^2/y_C$ the subscript denotes the expectation $y_W(P)=\operatorname{Tr}(WP)$. Every preparing ray lies in $V=\operatorname{supp}\rho$ almost surely by [rf-duality]{.node}, Statement 1(b). Read $A,B,C$ on $V$ in a real eigenbasis of $\rho$, and assume they are real symmetric with $C$ positive definite there. Then [rf-ratio]{.node}, Statement 1, constructs an optimal ensemble from an orthonormal eigenbasis of the unique Hermitian solution of a matrix equation on $V$. Its coefficients are real in this basis, so conjugation fixes the solution by uniqueness. A real eigenbasis and the real $\sqrt\rho$ therefore give real preparing rays. For the variance of a real observable $A$ on the whole qubit, let $\Pi$ project onto $V$. The three coefficients on $V$ are $\Pi A\Pi$, $\Pi A^2\Pi$ and $I_V$, with the observable squared before compression in the second coefficient. The common roof is $F_Q(\rho,A)/4$ by [rf-ratio]{.node}, Statement 2.

**Entropy of a $Z$ measurement.** Here $g=h_2((1+z)/2)$, where $h_2$ is the binary entropy in bits. In the logical span of $|00\rangle,|11\rangle$ this is the entanglement entropy of a ray with concurrence $c=\sqrt{x^2+y^2}$. The entropy is $F(c)$ with $F(s)=h_2((1-\sqrt{1-s^2})/2)$ convex and increasing, by step $\langle1\rangle1$ of the proof of [rf-flat]{.node}, Statement 2. For every qubit preparation of $m$,
$$
\int c\,d\mu\ge\int |x|\,d\mu\ge\left|\int x\,d\mu\right|=|\operatorname{Im}m|.
$$
The ends of the real chord at the fixed signed coordinate $x=\operatorname{Im}m$ prepare $m$ and each has concurrence $|\operatorname{Im}m|$. Thus their mixture attains the lower bound with constant concurrence. By the flat-ensemble rule in [rf-flat]{.node}, Statement 1, the chord also attains the common entropy roof $F(|\operatorname{Im}m|)$. Its weights are given in [rb-formation]{.node}, Statement 1.

## What the qubit adds

The opening example has the smooth, reflection-invariant cost $g(u,y)=1-y^2=|u|^2$. Its circle restriction is one. On the sphere the convexity of $|u|^2$ bounds the mean cost below by $|m|^2$, and the equal mixture at $(m,\pm\sqrt{1-|m|^2})$ attains it. Thus the real and qubit roofs are $1$ and $|m|^2$ on the entire real disc. The constant extension $g=1$ gives equality everywhere for the very same circle data. To compare roofs for a physical cost one must specify what a pure state with complex amplitudes costs.

**Closest prior result.** Caves, Fuchs and Rungta, *Found. Phys. Lett.* **14**, 199–212 (2001), arXiv:quant-ph/0009063, Eq. (1.7), state that the real entanglement of formation of a real two-rebit state is at least the complex one, and their class (3.6), $\rho=\frac14(I\otimes I+\alpha\,\sigma_y\otimes\sigma_y)$, is "complex separable, but real entangled". That is the phenomenon of Statement 1, a real roof strictly above the complex one, for formation on two full rebits rather than on one rebit. The opening example here, $g=1-y^2$ on one rebit, is a different example of the same inequality, and Statements 1 and 2 say when equality holds (local copy `refs/caves-2000-two-rebits-quant-ph-0009063`). Vollbrecht and Werner, equations (38)–(39), compute a roof on symmetry-invariant states by minimising over pure states with a prescribed symmetry average and then taking the convex hull. For reflection the two pure points above a given projection have the same cost. Statement 2 asks exactly when the circle ensembles already realise that minimum after convexification. [Entanglement measures under symmetry](https://arxiv.org/abs/quant-ph/0010095)

::: check

**Numerical check.** Linear programmes chose weights on circle and sphere samples at the centre, on the rim and at interior states. Each of the 140 cases compares both roofs with their analytic values. With candidate contact rays included, the largest absolute error was $7.417\times10^{-12}$ (tolerance $2\times10^{-8}$). On the unaugmented grids for the square, variance, ratio and entropy costs, the largest excess was $3.636\times10^{-5}$. The script is `test/rebit/rb-real/check.py`. Parameters and results are in `runs/rebit/rb-real/check.json`.

:::

## Is this the natural form?

For one state the simplest certificate is a plane through the proposed roof value. Its free slope records the single missing mean constraint. For all real states of a reflection-invariant problem the reflected pair makes the answer visible directly above each point of the disc.

## Review r1: responses

1. Statement 3, step $\langle1\rangle1$, now bounds every real ensemble below by $H(v)$ using Jensen's inequality, then gives the chord that attains the bound.
2. Statement 1 cites [rb-setup]{.node}, Statement 1, for circle attainment. Statement 2 uses its attaining laws to justify convexity. The node is listed in the dependencies.
3. The quadratic calculation uses the dictionary's $\lambda_{\rm low}(Q)$ throughout.
4. The ratio argument uses a real basis on the support, with $C$ positive definite there. It identifies $y_W$ as an expectation and writes the variance coefficients with $A^2$ compressed after squaring.
5. The entropy example gives both inequalities for mean concurrence and cites the proof step for $F$ separately from the statement for a flat optimal ensemble.
6. The opening figure shows the two poles and an off-centre reflected pair with their projections, using states from the numerical check.
7. The check counts cases. Each contributes a real roof and a qubit roof.
