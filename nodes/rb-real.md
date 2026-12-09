---
id: "rb-real"
title: "Rebit roof against qubit roof"
status: "draft"
status_note: "Not yet reviewed."
depends: "[rf-duality]{.node}, Statements 1 and 3. [rf-ratio]{.node}, Statements 1–2. [rf-flat]{.node}, Statements 1–2. Dictionary entries on the rebit and on witnesses."
source: "nodes/rb-real.md"
---

Two opposite points of the real circle prepare its centre. So do the two poles of the qubit sphere above and below that centre. Suppose every point on the circle costs one and the two poles are free. A real preparation must pay one. A qubit preparation can toss a fair coin and pay nothing.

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

The first moment gives the right mean and each ray has $y=0$. Both minima are attained by the compact graph-hull argument of [rf-duality]{.node}, Statement 1(a,c), on the respective pure sets. Hence equality is equivalent to the claimed real optimum. At a real pure state the only ensemble on either set is its point mass, by Statement 1(b,d) there.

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

Use weights $1/2,1/2$ at $(u,\pm y)$. By symmetry their mean cost is $g(u,y)$. If the roofs agree at $u$, this cost is at least their common minimum.

:::
:::

::: {.step .qed}

::: pf

Conversely choose a finite optimal qubit ensemble by [rf-duality]{.node}, Statement 1(c). The real roof is convex, since one can mix its attaining ensembles. If the test holds, the mean sphere cost is at least the mean of the real roof at the projections, which by convexity is at least $R_f^{\mathbb R}(m)$. Statement 1 gives the reverse inequality.

:::
:::
:::

## Which costs give equality?

::: {.hyp #H2}

The sphere cost is a reflection-invariant quadratic. With $v=(z,x)^T$ write $g=\ell(v)+v^TQv+d y^2$, where $\ell$ is affine, $Q$ is real symmetric and $d$ is real. Put $\lambda=\lambda_{\min}(Q)$.

:::

::: {.statement title="3. Which quadratic extensions give equality?"}

Under [H1]{.usehyp} and [H2]{.usehyp} the real roof is
$$
H(v)=\ell(v)+v^TQv+\lambda(1-|v|^2).
$$
The amount saved by permitting complex rays is
$$
R_f^{\mathbb R}(m)-R_g(\rho)=\max\{0,\lambda-d\}(1-|m|^2).
$$
Hence $d\ge\lambda$ gives equality throughout the disc, and $d<\lambda$ gives a strict saving at every interior point.

:::

::: proof

::: {.step #p3-s1}

A chord parallel to a $\lambda$-eigenvector attains $H$.

::: pf

The function $H$ equals the circle cost on the rim and is convex because $Q-\lambda I\succeq0$. Along the chosen chord its quadratic curvature vanishes, so the endpoint mixture at $v$ costs exactly $H(v)$. At a rim point its point mass suffices.

:::
:::

::: {.step #p3-s2}

The sphere optimum either stays on the real chord or uses the reflected pair.

::: pf

On the sphere $g-H=(d-\lambda)y^2$, so Statement 2 gives equality when $d\ge\lambda$. For $d<\lambda$ the sphere cost is the function $K(v)=\ell(v)+v^TQv+d(1-|v|^2)$ of the projection. It is convex on the disc since $Q-dI\succeq0$. The equal mixture of the two sphere points with projection $v$ attains the convex lower bound $K(v)$.

:::
:::

::: {.step .qed}

::: pf

Subtract the height in step $\langle1\rangle2$ from $H(v)$ in step $\langle1\rangle1$, using $|v|^2=|m|^2$.

:::
:::
:::

Every quadratic on the circle therefore has extensions giving equality. For $g=z^2$, $d=\lambda=0$ and the common roof is $z^2$ ([rf-duality]{.node}, opening example).

**Variance and related costs.** For the sphere cost $g=y_B-y_A^2/y_C$, write $y_A(P)=\operatorname{Tr}(AP)$ and likewise for $B,C$. If $A,B,C$ are real symmetric and $C>0$, [rf-ratio]{.node}, Statement 1, constructs an optimal ensemble from an orthonormal eigenbasis of the unique Hermitian solution of a matrix equation with real coefficients. Conjugation fixes that solution by uniqueness. A real eigenbasis and the real $\sqrt\rho$ therefore give real preparing rays. This includes the variance of a real observable ($B=A^2$, $C=I$), whose common roof is $F_Q(\rho,A)/4$ by [rf-ratio]{.node}, Statement 2.

**Entropy of a $Z$ measurement.** Here $g=h_2((1+z)/2)$ is specified on the sphere. In the logical span of $|00\rangle,|11\rangle$ this is the entropy of entanglement, with pure concurrence $c=\sqrt{x^2+y^2}$. The bound $c\ge |x|$ gives a lower bound $|\operatorname{Im}m|$ on its mean. The ends of the real chord with that fixed signed $x$ have exactly this concurrence and prepare $m$ with the chord weights. Applying the flat-ensemble rule in [rf-flat]{.node}, Statements 1–2, gives the common entropy roof $F(|\operatorname{Im}m|)$, where $F(s)=h_2((1-\sqrt{1-s^2})/2)$ and $h_2$ is the binary entropy in bits.

## What the qubit adds

The opening example has the smooth, reflection-invariant cost $g(u,y)=1-y^2=|u|^2$. Its circle restriction is one. On the sphere the convexity of $|u|^2$ bounds the mean cost below by $|m|^2$, and the equal mixture at $(m,\pm\sqrt{1-|m|^2})$ attains it. Thus the real and qubit roofs are $1$ and $|m|^2$ on the entire real disc. The constant extension $g=1$ gives equality everywhere for the very same circle data. To compare roofs for a physical cost one must specify what a pure state with complex amplitudes costs.

**Closest prior result.** Vollbrecht and Werner, equations (38)–(39), compute a roof on symmetry-invariant states by minimising over pure states with a prescribed symmetry average and then taking the convex hull. For reflection the two pure points above a given projection have the same cost. Statement 2 asks exactly when the circle ensembles already realise that minimum after convexification. [Entanglement measures under symmetry](https://arxiv.org/abs/quant-ph/0010095)

::: check

**Numerical check.** Linear programmes chose weights on circle and sphere samples at the centre, on the rim and at interior states. With candidate contact rays included, the largest absolute error against the analytic values in 140 comparisons was $7.417\times10^{-12}$ (tolerance $2\times10^{-8}$). On the unaugmented grids for the square, variance, ratio and entropy costs, the largest excess was $3.636\times10^{-5}$. The script is `test/rebit/rb-real/check.py`. Parameters and results are in `runs/rebit/rb-real/check.json`.

:::

## Is this the natural form?

For one state the simplest certificate is a plane through the proposed roof value. Its free slope records the single missing mean constraint. For all real states of a reflection-invariant problem the reflected pair makes the answer visible directly above each point of the disc.
