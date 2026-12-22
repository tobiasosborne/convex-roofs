---
id: "qb-cooling"
title: "Cooling the sphere"
status: "draft"
status_note: "(written 2026-12-22; reviewed twice the same day by another instance of the author's model, which accepts it; not yet read by another provider)"
depends: "[qb-setup]{.node}, Statement 1. [rf-duality]{.node}, Statement 3 with 3(a). [al-flow]{.node}, Lemma (i) and Statements 1(a), (c), (d) and 2(b), (e). [an-fieldfit]{.node}, Statements 1(ii), (iii) and 2. [al-entropic]{.node}, Statements 3(a) with its proof and 3(e)(i), for Statement 2. [rb-analysis]{.node}, step ⟨1⟩1 of Statement 1 and Statements 2 and 3, for Statement 7. Dictionary sections “The qubit” and “Entropic regularisation”."
source: "nodes/qb-cooling.md"
---

Put a price on every point of a sphere and ask for the cheapest law with a given centre of mass. Often there are many. A nonnegative price that vanishes exactly at the six corners of an octahedron, and grows quadratically away from each, lets the centre be prepared for nothing by any mixture of the three antipodal pairs. Now charge a small amount $\tau$ for concentration. There is then exactly one cheapest law, a set of small bright spots on the corners, and as $\tau\to0$ the spots shrink but keep their weights. Which weights? On the circle [rb-analysis]{.node} found that a corner counts by the width of its well. On the sphere the same rule holds with areas for widths, and it has a new case. The cheapest points can form a whole circle, and then what is left at zero temperature on the sphere is the *warm* law of the rebit on that circle.

One object answers both questions, the rate and the selection. It is the measure that the law $e^{-(\text{gap})/\tau}$ leaves on the contact set when its total mass is rescaled to stay finite. We call it the footprint. Cooling selects the law of least relative entropy to the footprint.

::: {.hyp #H1}

Points of the sphere are unit vectors $\mathbf n$, states are points of the ball, and a law $\mu$ on the sphere prepares its mean ([qb-setup]{.node}, Statement 1). $\nu$ is the uniform law, $d\nu=\text{area}/4\pi$. The cost $f$ is real and continuous on the sphere, and $\mathbf r$ is a mean with $|\mathbf r|<1$. For $\tau>0$,
$$
R_{f,\tau}(\mathbf r)=\min_{\int\mathbf n\,d\mu=\mathbf r}\Big(\int f\,d\mu+\tau D(\mu\Vert\nu)\Big),\qquad D(\mu\Vert\nu)=\int\log\frac{d\mu}{d\nu}\,d\mu,
$$
with $D=+\infty$ when $\mu$ has no density. The roof $R_f(\mathbf r)$ is the least value of $\int f\,d\mu$ alone. Logarithms are natural, and $L=\log(1/\tau)$.

:::

## The warm problem

::: {.statement title="1. One slope, and the hot end"}

Under [H1]{.usehyp}:

(a) There is exactly one $\mathbf b_\tau\in\mathbb R^3$ for which the density
$$
p_\tau(\mathbf n)=\frac{e^{(\mathbf b_\tau\cdot\mathbf n-f(\mathbf n))/\tau}}{Z_\tau},\qquad Z_\tau=\int e^{(\mathbf b_\tau\cdot\mathbf n-f)/\tau}\,d\nu ,
$$
has mean $\mathbf r$. The law $p_\tau\nu$ is the only minimiser, and
$$
R_{f,\tau}(\mathbf r)=\mathbf b_\tau\cdot\mathbf r-\tau\log Z_\tau,\qquad \nabla_{\mathbf r}R_{f,\tau}=\mathbf b_\tau,\qquad D^2_{\mathbf r}R_{f,\tau}=\tau\operatorname{Cov}_{p_\tau}(\mathbf n)^{-1}.
$$

(b) (Constant or affine cost.) For $f=c+\mathbf d\cdot\mathbf n$ and $\rho=|\mathbf r|>0$, let $k>0$ be the solution of $\coth k-1/k=\rho$. Then
$$
p_\tau(\mathbf n)=\frac{k}{\sinh k}\,e^{k\,\mathbf n\cdot\mathbf r/\rho},\qquad R_{f,\tau}(\mathbf r)=c+\mathbf d\cdot\mathbf r+\tau\,\mathsf h_2(\rho),\qquad \mathsf h_2(\rho)=k\rho-\log\frac{\sinh k}{k}.
$$
At $\mathbf r=0$ the law is $\nu$ and $\mathsf h_2(0)=0$. The law is the same at every temperature.

(c) (Costs of the height.) Let $f(\mathbf n)=\phi(n_z)$ and $\mathbf r=(0,0,s)$. Then $\mathbf b_\tau=(0,0,b)$ and the problem is the same problem for one uniform variable $z\in[-1,1]$:
$$
Z_\tau=\tfrac12\int_{-1}^1e^{(bz-\phi(z))/\tau}\,dz,\qquad p_\tau\propto e^{(bz-\phi(z))/\tau},\qquad R_{f,\tau}=bs-\tau\log Z_\tau ,
$$
with $b$ fixed by the one equation $\int n_z\,p_\tau d\nu=s$. For $\phi(z)=z^2$ the height has a Gaussian law cut off at $\pm1$, and at the centre
$$
R_{z^2,\tau}(0)=-\tau\log\Big(\tfrac{\sqrt{\pi\tau}}2\operatorname{erf}(1/\sqrt\tau)\Big),\qquad \operatorname{erf}(x)=\tfrac2{\sqrt\pi}\int_0^xe^{-t^2}dt .
$$

:::

::: proof

::: {.step #s1}

Part (a), the law and its price.

::: pf

This is [al-flow]{.node}, Statement 1(a), or [an-fieldfit]{.node}, Statement 1(ii), at rank two. A traceless Hermitian $2\times2$ matrix is $K=\mathbf k\cdot\boldsymbol\sigma$, and $\operatorname{Tr}(KP(\mathbf n))=\mathbf k\cdot\mathbf n$. The field of that statement at $\beta=1/\tau$ is $K(\beta)=\beta\,\mathbf b_\tau\cdot\boldsymbol\sigma$.

:::
:::

::: {.step #s2}

Part (a), the derivatives in $\mathbf r$, and one fact for (c).

::: pf

The derivatives are [an-fieldfit]{.node}, Statement 2, at rank two. A step $\boldsymbol\delta$ of the mean is the matrix $\frac12\boldsymbol\delta\cdot\boldsymbol\sigma$, and in the inner product $\operatorname{Tr}(XY)$ the covariance of that node is half of $\operatorname{Cov}(\mathbf n)$, so its second derivative is $\tau\,\boldsymbol\delta\cdot\operatorname{Cov}(\mathbf n)^{-1}\boldsymbol\delta$. For (c): the mean of the density with slope $\mathbf b$ has derivative $\operatorname{Cov}(\mathbf n)/\tau$ in $\mathbf b$ (differentiate under the integral). This is positive definite, because the density is positive and no nonzero linear function is constant on the sphere.

:::
:::

::: {.step #s3}

Part (b).

::: pf

Under $\nu$ the height $t=\mathbf n\cdot\mathbf r/\rho$ is uniform on $[-1,1]$ (Archimedes; [al-flow]{.node}, Lemma (i): the cap $t\ge\cos\theta$ has measure $\sin^2(\theta/2)=(1-\cos\theta)/2$). So $\int e^{kt}d\nu=\sinh k/k$. The mean of $e^{kt}k/\sinh k$ points along $\mathbf r$ by rotation about that axis, and its length is $\frac{d}{dk}\log(\sinh k/k)=\coth k-1/k$. This increases strictly, since its derivative is the variance of $t$, from $0$ at $k=0$ to $1$ as $k\to\infty$. So $k$ exists and is unique. For the cost $f$ take $\mathbf b_\tau=\mathbf d+\tau k\,\mathbf r/\rho$ in (a). The constant $c$ and the slope $\mathbf d$ cancel in the density. For $f=0$ this is the paragraph “One qubit” of [an-fieldfit]{.node}.

:::
:::

::: {.step .qed}

::: pf

For (c), the law with slope $(0,0,b)$ is unchanged by rotations about the $z$-axis, so its mean is on that axis. The height of the mean increases strictly with $b$ (step $\langle1\rangle2$: its derivative is a variance over $\tau$) and tends to $\pm1$ as $b\to\pm\infty$, so exactly one $b$ gives $s$. By uniqueness in (a) this is $\mathbf b_\tau$. The height is uniform under $\nu$. For $\phi=z^2$ and $s=0$, $b=0$ by $z\mapsto-z$, and $\frac12\int_{-1}^1e^{-z^2/\tau}dz=\frac{\sqrt{\pi\tau}}2\operatorname{erf}(1/\sqrt\tau)$.

:::
:::
:::

**What the reweighting path says on the sphere.** With $\beta=1/\tau$, [al-flow]{.node}, Statement 1(c), (d), becomes $\partial_\beta p=-p\,(f-\Pi f)$, where $\Pi f=c+\mathbf d\cdot\mathbf n$ is the best fit of $f$ by an affine function of the Bloch vector in mean square under the current law. The mean cost falls at the rate $\int(f-\Pi f)^2p\,d\nu$. Its Statement 2(b) is a test one can compute: the excess mean cost is at most $\int f\,p_\tau d\nu-[\mathbf b_\tau\cdot\mathbf r+\min_{\mathbf n}(f-\mathbf b_\tau\cdot\mathbf n)]$. The slope stays bounded: [an-fieldfit]{.node}, Statement 1(iii), with $\lambda_{\min}=(1-|\mathbf r|)/2$ and spread $2|\mathbf b_\tau|$, gives
$$
|\mathbf b_\tau|\le\frac2{1-|\mathbf r|}\Big[\operatorname{osc}f+\tau\log\frac4{1-|\mathbf r|}\Big].
$$
Statement 2(e) of [al-flow]{.node} says that every weak limit of $p_\tau\nu$ as $\tau\to0$ is a cheapest law. (Weak convergence means that the average of every continuous function converges.)

## A bound for every cost

::: {.statement title="2. The price of blurring"}

Assume [H1]{.usehyp}. Let $m^{\rm ang}_f(h)$ be the largest change of $f$ between two points at angle at most $h$. For $0<h\le1$ with $s=\cos^2(h/2)\ge|\mathbf r|$,
$$
0\le\int f\,p_\tau d\nu-R_f(\mathbf r)\le R_{f,\tau}(\mathbf r)-R_f(\mathbf r)\le m_f^{\rm ang}(h)+\operatorname{osc}f\,\frac{|\mathbf r|(1-s)}{s(1-|\mathbf r|)}+2\tau\log\frac1{\sin(h/2)} .
$$
If $f$ is twice continuously differentiable, with second derivative at most $M$ in size along every great circle at unit speed, $m_f^{\rm ang}(h)$ may be replaced by $Mh^2/4$, and for $\tau\le1$ with $\cos^2(\sqrt\tau/2)\ge|\mathbf r|$
$$
R_{f,\tau}(\mathbf r)-R_f(\mathbf r)\le\tau\log\frac1\tau+\tau\Big(\frac32+\frac M4+\frac{|\mathbf r|\operatorname{osc}f}{3(1-|\mathbf r|)}\Big).
$$
For a Lipschitz cost, $h=\tau$ gives $2\tau\log(1/\tau)+O(\tau)$. Both coefficients, $1$ and $2$, are the best possible in general.

:::

**What is old here.** The first display is [al-entropic]{.node}, Statement 3(a), at rank two. The Lipschitz rate and the example that shows its coefficient $2$ to be sharp are its Statement 3(d) and (e)(i). The rate $\tau\log(1/\tau)$ for smooth costs, with other constants, and the matching lower bound at isolated nondegenerate contacts are its Statement 4(c), (d). What is added is the second display, with explicit constants.

::: proof

::: {.step #p2-s1}

The first display.

::: pf

It is [al-entropic]{.node}, Statement 3(a), in angles. The distance of that node is $\sin(\text{angle}/2)$, so its cap radius is $\sin(h/2)$ and $1-\sin^2(h/2)=s$. Also $r\lambda_{\min}=1-|\mathbf r|$, so its condition on the radius is $s\ge|\mathbf r|$ and its $\kappa$ is the fraction beside $\operatorname{osc}f$. The idea is to move the mean from $\mathbf r$ out to $\mathbf r/s$ by mixing in a little of another law, and then to replace every point by the uniform law on its cap of angle $h$, which multiplies the mean by $s$. The density of the result is at most $1/\sin^2(h/2)$.

:::
:::

::: {.step #p2-s2}

For two derivatives the modulus may be replaced by $Mh^2/4$.

::: pf

In that proof (step $\langle1\rangle3$, sub-step $\langle2\rangle3$) the modulus only bounds the change of cost when a point $\mathbf q$ is replaced by the uniform law on its cap. Pair opposite directions in the cap: if $f(t)$ is the cost along a great circle through $\mathbf q$, then $f(t)+f(-t)-2f(0)\le Mt^2$. So the change is at most $\frac M2\,\mathbb E\,t^2$, where $t$ has density proportional to $\sin t$ on $[0,h]$. That density is $t$ times the decreasing function $\sin t/t$, so $\mathbb E\,t^2$ is at most its value $h^2/2$ for the density proportional to $t$.

:::
:::

::: {.step #p2-s3}

The explicit constant.

::: pf

Put $h=\sqrt\tau\le1$. Then $1-s=\sin^2(h/2)\le\tau/4$ and $s\ge\cos^2(1/2)>0.77$, so $(1-s)/s<\tau/3$. Since $x/\sin x$ increases, $2\log\frac1{\sin(h/2)}\le\log\frac1\tau+\log4+2\log\frac{1/2}{\sin(1/2)}<\log\frac1\tau+\frac32$.

:::
:::

::: {.step .qed}

The coefficients cannot be lowered.

::: pf

For twice differentiable costs this is Statement 4, whose proof uses only the first display. For Lipschitz costs it is [al-entropic]{.node}, Statement 3(e)(i): the distance to the nearer pole at $\mathbf r=0$.

:::
:::
:::

## The footprint

A plane that supports the roof at $\mathbf r$ turns the cost into a nonnegative gap, and the cheapest laws live where the gap vanishes. The rest of the node is about how much room there is near those zeros.

::: {.hyp #H2}

$y(\mathbf v)=a_0+\mathbf b_0\cdot\mathbf v$ is an affine function with $y\le f$ on the sphere and $y(\mathbf r)=R_f(\mathbf r)$. It exists by [rf-duality]{.node}, Statement 3. The *gap* is $g=f-y\ge0$, and $\mathcal C=\{g=0\}$ is the contact set. By Statement 3(a) there, a law of mean $\mathbf r$ is cheapest exactly when it is carried by $\mathcal C$.

:::

::: {.hyp #H3}

(Footprint.) For some $\alpha\ge0$ the measures $\kappa_\tau=\tau^{-\alpha}e^{-g/\tau}\nu$ converge weakly, as $\tau\to0$, to a finite measure $\kappa\ne0$. We call $\kappa$ the *footprint* of the contact set and $\alpha$ its exponent. It is carried by $\mathcal C$, since $e^{-g/\tau}$ is exponentially small away from $\mathcal C$.

:::

::: {.hyp #H4}

$\mathbf r$ lies in the relative interior of the convex hull of the support of $\kappa$. (The support is the set of points all of whose neighbourhoods have positive $\kappa$-measure. Relative interior means the interior inside the smallest plane, line or space that contains the hull.) Write $E$ for the space of directions of that plane, line or space.

:::

::: {.hyp #H5}

(Only if $E\ne\mathbb R^3$, that is, if the support of $\kappa$ lies in a plane.) For $|\mathbf d|<1$ let $\varphi_{\mathbf d}(\mathbf n)=(\mathbf n+\mathbf d)/|\mathbf n+\mathbf d|$, a small push of the sphere towards $\mathbf d$. Across $E$ the mean is nearly right, and small pushes are cheap:

(i) for every $\mathbf e\perp E$ and every $B$,
$$
\sup_{\boldsymbol\beta\in E,\,|\boldsymbol\beta|\le B}\Big|\int\mathbf e\cdot(\mathbf n-\mathbf r)\,e^{\boldsymbol\beta\cdot\mathbf n}\,d\kappa_\tau\Big|=o(\sqrt\tau);
$$

(ii) if $\mathbf d_\tau\perp E$, $\mathbf d_\tau=o(\sqrt\tau)$ and $\boldsymbol\beta_\tau\in E$ stays bounded, then
$$
\limsup_{\tau\to0}\frac1\tau\int(g\circ\varphi_{\mathbf d_\tau}-g)\,e^{\boldsymbol\beta_\tau\cdot\mathbf n}\,d\kappa_\tau\le0 .
$$
Condition (ii) holds for every twice continuously differentiable $f$ (Statement 3, step $\langle2\rangle3$).

:::

The smallest examples of a footprint: one nondegenerate zero has $\alpha=1$ and a point mass; a circle on which the gap rises quadratically has $\alpha=\frac12$ and a density on the circle; a region of positive area on which $g=0$ has $\alpha=0$ and $\kappa=\nu$ restricted to it. Statements 4 and 5 prove [H5]{.usehyp} in the first two cases. In the third $E=\mathbb R^3$ and it is not needed.

For a finite measure $\kappa$ and a probability law $\mu$ with a density relative to it, write $D(\mu\Vert\kappa)=\int\log\frac{d\mu}{d\kappa}\,d\mu$, and $+\infty$ if there is no density. It is at least $-\log\kappa(S^2)$, by Jensen's inequality, and may be negative.

::: {.statement title="3. Cooling selects the law closest to the footprint"}

(a) Under [H1]{.usehyp}, [H2]{.usehyp}, for every $\alpha$ and every law $\mu$ of mean $\mathbf r$,
$$
\frac1\tau\Big(\int f\,d\mu+\tau D(\mu\Vert\nu)-R_f(\mathbf r)\Big)=\alpha L+D(\mu\Vert\kappa_\tau).
$$
So $p_\tau\nu$ is the law of mean $\mathbf r$ closest to $\kappa_\tau$, and for every $\boldsymbol\beta\in\mathbb R^3$
$$
\frac{R_{f,\tau}(\mathbf r)-R_f(\mathbf r)}\tau\ \ge\ \alpha L-\log\int e^{\boldsymbol\beta\cdot(\mathbf n-\mathbf r)}\,d\kappa_\tau .
$$

(b) Under [H1]{.usehyp}–[H4]{.usehyp} there is exactly one law of mean $\mathbf r$ of the form $\mu^*=e^{\boldsymbol\beta^*\cdot\mathbf n}\kappa/\text{const}$ with $\boldsymbol\beta^*\in E$. Among all laws of mean $\mathbf r$ it is the only one that minimises $D(\cdot\Vert\kappa)$. Its value is
$$
D^*=D(\mu^*\Vert\kappa)=-\log\int e^{\boldsymbol\beta^*\cdot(\mathbf n-\mathbf r)}d\kappa=\max_{\boldsymbol\beta}\Big(-\log\int e^{\boldsymbol\beta\cdot(\mathbf n-\mathbf r)}d\kappa\Big).
$$

(c) Under [H1]{.usehyp}–[H5]{.usehyp}, as $\tau\to0$,
$$
R_{f,\tau}(\mathbf r)=R_f(\mathbf r)+\alpha\,\tau\log\frac1\tau+\tau D^*+o(\tau),\qquad p_\tau\nu\to\mu^*\ \text{weakly}.
$$
If $E=\mathbb R^3$, also $\mathbf b_\tau=\mathbf b_0+\tau\boldsymbol\beta^*+o(\tau)$.

(d) Whenever the expansion in (c) holds, the excess splits as
$$
\int f\,p_\tau d\nu-R_f(\mathbf r)=\alpha\,\tau+o(\tau),\qquad D(p_\tau\nu\Vert\nu)=\alpha L+D^*-\alpha+o(1).
$$

(e) Suppose $\tilde f\ge f$ is another continuous cost with $R_{\tilde f}(\mathbf r)=R_f(\mathbf r)$ that satisfies [H1]{.usehyp}–[H5]{.usehyp} with the same $y$, the same $\alpha$ and the same $\kappa$, and that $f$ satisfies [H1]{.usehyp}–[H4]{.usehyp} with this $y$, $\alpha$ and $\kappa$. Then (c), apart from its last sentence, holds for $f$.

:::

Part (d) is an equipartition: in the examples below $\alpha$ is half the number of directions in which the gap rises, and each such direction costs $\tau/2$ on average, whatever the curvatures and the mean.

::: proof

::: {.step #p3-s1}

Part (a).

::: pf

If $\mu$ has no density both sides are $+\infty$. Otherwise $\log\frac{d\mu}{d\kappa_\tau}=\log\frac{d\mu}{d\nu}+\frac g\tau-\alpha L$, because $\log\tau^{-\alpha}=\alpha L$. Integrate against $\mu$ and use $\int g\,d\mu=\int f\,d\mu-y(\mathbf r)=\int f\,d\mu-R_f(\mathbf r)$. For the lower bound put $q=e^{\boldsymbol\beta\cdot(\mathbf n-\mathbf r)}\kappa_\tau$. Since $\int\boldsymbol\beta\cdot(\mathbf n-\mathbf r)\,d\mu=0$, $D(\mu\Vert\kappa_\tau)=D(\mu\Vert q)\ge-\log q(S^2)$.

:::
:::

::: {.step #p3-s2}

Part (b).

::: pf

$E\ne\{0\}$, since a footprint at one point would force $|\mathbf r|=1$. Put $\Lambda(\boldsymbol\beta)=\log\int e^{\boldsymbol\beta\cdot(\mathbf n-\mathbf r)}d\kappa$ for $\boldsymbol\beta\in E$. There is $\delta>0$ with $\kappa\{\mathbf u\cdot(\mathbf n-\mathbf r)\ge\delta\}\ge\delta$ for every unit $\mathbf u\in E$. If not, some unit vectors $\mathbf u_k\to\mathbf u$ have $\kappa\{\mathbf u_k\cdot(\mathbf n-\mathbf r)\ge1/k\}<1/k$, so $\kappa\{\mathbf u\cdot(\mathbf n-\mathbf r)>\eta\}=0$ for each $\eta>0$, and the support lies in the half-space $\mathbf u\cdot(\mathbf n-\mathbf r)\le0$. By [H4]{.usehyp} it then lies in $\mathbf u\cdot(\mathbf n-\mathbf r)=0$, which contradicts $\mathbf u\in E$. Hence $\Lambda(\boldsymbol\beta)\ge\delta|\boldsymbol\beta|+\log\delta$ and $\Lambda$ has a minimum on $E$. Its second derivative in direction $\mathbf u$ is the variance of $\mathbf u\cdot\mathbf n$ under $e^{\boldsymbol\beta\cdot\mathbf n}\kappa/\text{const}$, positive for $\mathbf u\in E$, $\mathbf u\neq0$, because the support spans the directions of $E$. So there is one critical point $\boldsymbol\beta^*$. There the mean minus $\mathbf r$ is orthogonal to $E$. It also lies in $E$, so it is zero.

For any $\mu$ of mean $\mathbf r$ with a density relative to $\kappa$, $D(\mu\Vert\kappa)=D(\mu\Vert\mu^*)+\int\log\frac{d\mu^*}{d\kappa}d\mu=D(\mu\Vert\mu^*)-\Lambda(\boldsymbol\beta^*)$, and $D(\mu\Vert\mu^*)\ge0$ with equality only at $\mu^*$. The argument of step $\langle1\rangle1$, with $\kappa$ for $\kappa_\tau$, gives $D^*\ge-\log\int e^{\boldsymbol\beta\cdot(\mathbf n-\mathbf r)}d\kappa$ for all $\boldsymbol\beta\in\mathbb R^3$, with equality at $\boldsymbol\beta^*$.

:::
:::

::: {.step #p3-s3}

It suffices to find laws $\mu_\tau$ of mean $\mathbf r$ with $\limsup D(\mu_\tau\Vert\kappa_\tau)\le D^*$.

::: pf

By (a), $D(p_\tau\nu\Vert\kappa_\tau)\le D(\mu_\tau\Vert\kappa_\tau)$, and the lower bound of (a) at $\boldsymbol\beta^*$ tends to $D^*$ by [H3]{.usehyp}. So $D(p_\tau\nu\Vert\kappa_\tau)\to D^*$, which is the expansion.

For the law, put $q_\tau=e^{\boldsymbol\beta^*\cdot(\mathbf n-\mathbf r)+D^*}\kappa_\tau$. By [H3]{.usehyp} its total mass tends to $1$ and it converges weakly to $\mu^*$. As in step $\langle1\rangle1$, $D(p_\tau\nu\Vert q_\tau)=D(p_\tau\nu\Vert\kappa_\tau)-D^*\to0$. Let $\hat q_\tau$ be $q_\tau$ divided by its mass. Then $D(p_\tau\nu\Vert\hat q_\tau)\to0$. For two probability densities $p,q$, Jensen's inequality gives $D(p\Vert q)\ge-2\log\int\sqrt{pq}\,d\nu\ge2-2\int\sqrt{pq}\,d\nu=\int(\sqrt p-\sqrt q)^2d\nu$, and $\int|p-q|\,d\nu\le2\big(\int(\sqrt p-\sqrt q)^2d\nu\big)^{1/2}$ by the Cauchy–Schwarz inequality. So $p_\tau\nu$ and $\hat q_\tau$ have the same weak limit $\mu^*$.

:::
:::

::: {.step #p3-s4}

The trial laws: tilt inside $E$, push across $E$.

::: pf

The map $\varphi_{\mathbf d}$ of [H5]{.usehyp} is a smooth bijection of the sphere with smooth inverse, because each ray from the origin meets the shifted sphere, which contains the origin, exactly once. For $\boldsymbol\beta\in E$ let $q_{\tau,\boldsymbol\beta}$ be the probability law proportional to $e^{\boldsymbol\beta\cdot\mathbf n}\kappa_\tau$, and for $\mathbf d\perp E$ let $\mu_{\tau,\boldsymbol\beta,\mathbf d}$ be the law of $\varphi_{\mathbf d}(\mathbf n)$ when $\mathbf n$ has law $q_{\tau,\boldsymbol\beta}$. If $E=\mathbb R^3$ there is no $\mathbf d$.

:::

::: {.step #p3-s4-1}

For small $\tau$ there are $\boldsymbol\beta_\tau\to\boldsymbol\beta^*$ and $\mathbf d_\tau=o(\sqrt\tau)$ for which $\mu_{\tau,\boldsymbol\beta_\tau,\mathbf d_\tau}$ has mean exactly $\mathbf r$.

::: pf

Let $G_\tau(\boldsymbol\beta,\mathbf d)\in\mathbb R^3$ be the mean minus $\mathbf r$, and $G_0$ the same with $\kappa$ for $\kappa_\tau$. The integrands and their first derivatives in $(\boldsymbol\beta,\mathbf d)$ are continuous in $(\mathbf n,\boldsymbol\beta,\mathbf d)$, and weak convergence is uniform over a family of functions that depends continuously on a parameter in a compact set. So $G_\tau\to G_0$ uniformly near $(\boldsymbol\beta^*,0)$, with first derivatives.

$G_0(\boldsymbol\beta^*,0)=0$ by (b). Its derivative there is $T(\mathbf u,\mathbf e)=C\mathbf u+M\mathbf e$ for $\mathbf u\in E$, $\mathbf e\perp E$, with $C=\operatorname{Cov}_{\mu^*}(\mathbf n)$, whose range is in $E$, and $M\mathbf e=\mathbf e-\int(\mathbf n\cdot\mathbf e)\mathbf n\,d\mu^*$, because $\frac{d}{dt}\varphi_{t\mathbf e}(\mathbf n)|_{t=0}=\mathbf e-(\mathbf n\cdot\mathbf e)\mathbf n$. $T$ is invertible. On the support of $\kappa$ we have $\mathbf n\cdot\mathbf e=\mathbf r\cdot\mathbf e$, because $\mathbf n-\mathbf r\in E$ there by [H4]{.usehyp}. Hence
$$
\mathbf e\cdot M\mathbf e=|\mathbf e|^2-(\mathbf r\cdot\mathbf e)^2\ge(1-|\mathbf r|^2)\,|\mathbf e|^2 .
$$
If $C\mathbf u+M\mathbf e=0$, the product with $\mathbf e$ gives $\mathbf e=0$. Then $C\mathbf u=0$, and $\mathbf u=0$ because $C$ is positive definite on $E$.

Choose a closed ball $\mathcal B$ about $(\boldsymbol\beta^*,0)$, of radius $a$, on which, for all small $\tau$, the derivative of $G_\tau$ differs from $T$ by at most $1/(2\Vert T^{-1}\Vert)$. Then $x\mapsto x-T^{-1}G_\tau(x)$ shrinks distances on $\mathcal B$ by a factor $\frac12$ or less. It moves the centre by $|T^{-1}G_\tau(\boldsymbol\beta^*,0)|$, which tends to $0$ and so is at most $a/2$ for small $\tau$. Hence it maps $\mathcal B$ into itself. Iterate it from any point of $\mathcal B$: each step is at most half the one before, so the iterates converge, and the limit is a fixed point $x_\tau\in\mathcal B$, a zero of $G_\tau$. There is only one, and $|x-x_\tau|\le2\Vert T^{-1}\Vert\,|G_\tau(x)|$ for all $x\in\mathcal B$. In particular $x_\tau\to(\boldsymbol\beta^*,0)$. The same argument for the $E$-component of $G_\tau(\boldsymbol\beta,0)$, whose derivative tends to $C$ on $E$, gives $\hat{\boldsymbol\beta}_\tau\to\boldsymbol\beta^*$ for which $G_\tau(\hat{\boldsymbol\beta}_\tau,0)$ is orthogonal to $E$. By [H5]{.usehyp}(i) that vector is $o(\sqrt\tau)$. Take $x=(\hat{\boldsymbol\beta}_\tau,0)$ and write $x_\tau=(\boldsymbol\beta_\tau,\mathbf d_\tau)$. Then $|\mathbf d_\tau|\le|x-x_\tau|=o(\sqrt\tau)$.

:::
:::

::: {.step #p3-s4-2}

$\int g\,dq_{\tau,\boldsymbol\beta}=O(\tau)$, uniformly for bounded $\boldsymbol\beta$.

::: pf

$e^{\boldsymbol\beta\cdot\mathbf n}$ is bounded above and below, so take $\boldsymbol\beta=0$. With $\beta=1/\tau$, the function $\zeta(\beta)=\log\int e^{-\beta g}d\nu$ is convex, $-\zeta'(\beta)$ is the mean of $g$, and $\zeta(\beta)=-\alpha\log\beta+\log\kappa(S^2)+o(1)$ by [H3]{.usehyp}. Convexity gives $-\zeta'(\beta)\frac\beta2\le\zeta(\beta/2)-\zeta(\beta)=\alpha\log2+o(1)$.

:::
:::

::: {.step #p3-s4-3}

For a twice continuously differentiable $f$ the push costs nothing in the limit: [H5]{.usehyp}(ii) holds.

::: pf

The gap $g$ is twice continuously differentiable too. Let $M_g>0$ bound its second derivative along unit-speed great circles. Along one of them $0\le g(t)\le g(0)+g'(0)t+\frac12M_gt^2$ for all $t$, hence $|g'(0)|\le\sqrt{2M_g\,g(0)}$. The angle between $\mathbf n$ and $\varphi_{\mathbf d}(\mathbf n)$ is at most $2|\mathbf d|$, since its sine is at most $|\mathbf d|$ (law of sines in the triangle with corners $0$, $\mathbf n$, $\mathbf n+\mathbf d$) and it is acute ($\mathbf n\cdot(\mathbf n+\mathbf d)\ge1-|\mathbf d|>0$). So
$$
g(\varphi_{\mathbf d}(\mathbf n))-g(\mathbf n)\le2|\mathbf d|\sqrt{2M_g\,g(\mathbf n)}+2M_g|\mathbf d|^2 .
$$
Integrate over $q_{\tau,\boldsymbol\beta_\tau}$, whose normalising constant stays between positive bounds, and use $\int\sqrt g\,dq\le(\int g\,dq)^{1/2}$ and step $\langle2\rangle2$. The result, divided by $\tau$, is at most a constant times $|\mathbf d_\tau|/\sqrt\tau+|\mathbf d_\tau|^2/\tau$, which tends to $0$.

:::
:::

::: {.step .qed}

$\limsup D(\mu_\tau\Vert\kappa_\tau)\le D^*$ for $\mu_\tau=\mu_{\tau,\boldsymbol\beta_\tau,\mathbf d_\tau}$.

::: pf

Write $q=q_{\tau,\boldsymbol\beta_\tau}$ and $\varphi=\varphi_{\mathbf d_\tau}$, and let $J$ be the factor by which $\varphi$ changes area, so $|\log J|\le\text{const}\cdot|\mathbf d_\tau|$. The density of $\mu_\tau$ relative to $\nu$ at $\varphi(\mathbf n)$ is that of $q$ at $\mathbf n$ divided by $J(\mathbf n)$. Therefore
$$
D(\mu_\tau\Vert\kappa_\tau)=\int\boldsymbol\beta_\tau\cdot\mathbf n\,dq-\log\int e^{\boldsymbol\beta_\tau\cdot\mathbf n}d\kappa_\tau-\int\log J\,dq+\frac1\tau\int(g\circ\varphi-g)\,dq .
$$
The first two terms tend to $\boldsymbol\beta^*\cdot\mathbf r-\log\int e^{\boldsymbol\beta^*\cdot\mathbf n}d\kappa=D^*$, the third to $0$, and the last has $\limsup\le0$ by [H5]{.usehyp}(ii).

:::
:::
:::

::: {.step #p3-s5}

The slope, for $E=\mathbb R^3$.

::: pf

Then $\mu_\tau=q_{\tau,\boldsymbol\beta_\tau}$ has mean $\mathbf r$ and density proportional to $e^{\boldsymbol\beta_\tau\cdot\mathbf n-g/\tau}$, that is, to $e^{((\mathbf b_0+\tau\boldsymbol\beta_\tau)\cdot\mathbf n-f)/\tau}$. By uniqueness in Statement 1(a), $\mathbf b_\tau=\mathbf b_0+\tau\boldsymbol\beta_\tau$, and $\boldsymbol\beta_\tau\to\boldsymbol\beta^*$.

:::
:::

::: {.step #p3-s6}

Part (d).

::: pf

With $\beta=1/\tau$ put $\psi(\beta)=\beta\,(R_{f,1/\beta}(\mathbf r)-R_f(\mathbf r))$. This is the least value of $\beta\int(f-R_f(\mathbf r))\,d\mu+D(\mu\Vert\nu)$ over the laws of mean $\mathbf r$. Let $e(\beta)=\int f\,p_{1/\beta}d\nu-R_f(\mathbf r)$. The law $p_{1/\beta}\nu$ is the best one at $\beta$ and a trial law at $\lambda\beta$, so for every $\lambda>0$
$$
\psi(\lambda\beta)\le\psi(\beta)+(\lambda-1)\,\beta\,e(\beta).
$$
By the expansion in (c), $\psi(\lambda\beta)-\psi(\beta)\to\alpha\log\lambda$ as $\beta\to\infty$. So $\liminf\beta e(\beta)\ge\alpha\frac{\log\lambda}{\lambda-1}$ from each $\lambda>1$, and $\limsup\beta e(\beta)\le\alpha\frac{\log\lambda}{\lambda-1}$ from each $\lambda<1$. Let $\lambda\to1$: $\beta e(\beta)\to\alpha$. The entropy is $\psi(\beta)-\beta e(\beta)$.

:::
:::

::: {.step .qed}

Part (e).

::: pf

$R_{f,\tau}\le R_{\tilde f,\tau}$ because $f\le\tilde f$. So the excess of $f$ over $R_f(\mathbf r)$ is at most that of $\tilde f$, which is $\alpha\tau L+\tau D^*+o(\tau)$ by (c). By (a) applied to $f$, $\limsup D(p_\tau\nu\Vert\kappa_\tau)\le D^*$, where $\kappa_\tau$ belongs to $f$. Step $\langle1\rangle3$ used only this bound, [H3]{.usehyp} and [H4]{.usehyp}.

:::
:::
:::

## Isolated contacts

::: {.hyp #H6}

The contact set of a supporting plane at $\mathbf r$ consists of finitely many points $\mathbf q_1,\dots,\mathbf q_N$. Near $\mathbf q_j$ write $\mathbf n=\cos|v|\,\mathbf q_j+\frac{\sin|v|}{|v|}v$ with $v$ in the tangent plane, so that $|v|$ is the angle to $\mathbf q_j$. At each contact there is a positive definite $2\times2$ matrix $G_j$ with
$$
g(\mathbf n)=\tfrac12\,v\cdot G_jv+o(|v|^2)\qquad(v\to0).
$$
This holds if $f$ is twice differentiable at $\mathbf q_j$ and the matrix $G_j$ of second derivatives of the gap along unit-speed great circles through $\mathbf q_j$ is positive definite (Taylor's formula; the gap and its first derivative vanish at $\mathbf q_j$). The second derivatives need not be continuous, and away from the contacts $f$ is only continuous. Put
$$
A_j=\frac1{2\sqrt{\det G_j}} .
$$

:::

::: {.statement title="4. Isolated nondegenerate contacts, at every interior mean"}

Under [H1]{.usehyp}, [H2]{.usehyp} and [H6]{.usehyp}, let $\mathcal W$ be the set of weights $w_j\ge0$ with $\sum_jw_j=1$ and $\sum_jw_j\mathbf q_j=\mathbf r$, and let $w^*$ be the one that minimises
$$
H_A(w)=\sum_jw_j\log\frac{w_j}{A_j}\qquad(0\log0=0).
$$
It is unique. As $\tau\to0$, $p_\tau\nu\to\sum_jw^*_j\delta_{\mathbf q_j}$ weakly and
$$
R_{f,\tau}(\mathbf r)=R_f(\mathbf r)+\tau\log\frac1\tau+\tau H_A(w^*)+o(\tau),\qquad \int f\,p_\tau d\nu=R_f(\mathbf r)+\tau+o(\tau).
$$
$w^*_j>0$ exactly for the contacts that some cheapest law charges, and on those $w_j^*=A_je^{\boldsymbol\beta\cdot\mathbf q_j}/\text{const}$ for some $\boldsymbol\beta$. If every contact is charged by some cheapest law and the remainder in [H6]{.usehyp} is $O(|v|^3)$, as it is when $f$ is three times continuously differentiable near the contacts, the error $o(\tau)$ in the price is $O(\tau^{3/2})$.

:::

::: proof

::: {.step #p4-s1}

The footprint is $\sum_jA_j\delta_{\mathbf q_j}$, with $\alpha=1$.

::: pf

In the coordinates of [H6]{.usehyp} the area element is $\frac{\sin|v|}{|v|}dv$. On a small disc $|v|\le\delta$, $g\ge c|v|^2$ with $c>0$, because $G_j$ is positive definite. Outside the discs the continuous function $g$ has a positive minimum. Substitute $v=\sqrt\tau\,w$. For continuous $\psi$,
$$
\frac1\tau\int_{|v|\le\delta}\psi\,e^{-g/\tau}d\nu=\frac1{4\pi}\int_{|w|\le\delta/\sqrt\tau}\psi\,e^{-g/\tau}\frac{\sin|v|}{|v|}\,dw\ \longrightarrow\ \frac{\psi(\mathbf q_j)}{4\pi}\int_{\mathbb R^2}e^{-\frac12w\cdot G_jw}dw=\psi(\mathbf q_j)A_j,
$$
by dominated convergence with the bound $\text{const}\cdot e^{-c|w|^2}$.

:::
:::

::: {.step #p4-s2}

[H5]{.usehyp} holds if $E\ne\mathbb R^3$ and $\mathbf r$ is in the hull of the contacts.

::: pf

Condition (i). Let $\mathbf e\perp E$. Then $\mathbf e\cdot(\mathbf q_j-\mathbf r)=0$ for all $j$, so near $\mathbf q_j$, $\mathbf e\cdot(\mathbf n-\mathbf r)=\sqrt\tau\,\mathbf e\cdot w+O(\tau|w|^2)$. In the substitution of step $\langle1\rangle1$ the integral in [H5]{.usehyp} becomes $\sqrt\tau$ times a quantity that tends to $\frac{1}{4\pi}\sum_je^{\boldsymbol\beta\cdot\mathbf q_j}\int\mathbf e\cdot w\,e^{-\frac12w\cdot G_jw}dw=0$, uniformly for bounded $\boldsymbol\beta$, by the same bound times $1+|w|^2$.

Condition (ii). Write $d=|\mathbf d_\tau|=o(\sqrt\tau)$. Take a contact, let $v$ be the coordinate of $\mathbf n$ with $|v|\le\delta$, and $v'$ that of $\varphi_{\mathbf d_\tau}(\mathbf n)$. The map $\varphi_{\mathbf d}$ is smooth in $(\mathbf n,\mathbf d)$ and is the identity at $\mathbf d=0$, so $|v'-v|\le Cd$. Let $\omega(t)$ be the supremum of $|g-\frac12v\cdot G_jv|/|v|^2$ over $0<|v|\le t$. It does not decrease with $t$, it tends to $0$ as $t\to0$ by [H6]{.usehyp}, and it is bounded for small $t$. Then
$$
|g(\varphi_{\mathbf d_\tau}(\mathbf n))-g(\mathbf n)|\le C'\big(|v|\,d+d^2\big)+2\,\omega(|v|+Cd)\,(|v|+Cd)^2 .
$$
Integrate against $e^{\boldsymbol\beta_\tau\cdot\mathbf n}\kappa_\tau$ over the disc and put $v=\sqrt\tau\,w$. The first part gives $O(\sqrt\tau\,d+d^2)=o(\tau)$. The second gives at most $\tau$ times a constant times $\int\omega(\sqrt\tau|w|+Cd)\,(|w|+1)^2e^{-c|w|^2}dw$ for small $\tau$, which is $o(\tau)$ by dominated convergence. Outside the discs $\kappa_\tau$ has exponentially small mass and $g$ is bounded.

:::
:::

::: {.step #p4-s3}

$\mathcal W$ is not empty, $w^*$ is unique, and $w^*_j>0$ exactly when some $w\in\mathcal W$ has $w_j>0$.

::: pf

A cheapest law exists and is carried by the contacts ([H2]{.usehyp}), so $\mathcal W\ne\emptyset$. $\mathcal W$ is convex and compact and $H_A$ is continuous and strictly convex on it. If $w\in\mathcal W$ has $w_j>0=w^*_j$, move from $w^*$ towards $w$ by $\epsilon$: the terms that start at zero contribute at most $\epsilon w_j\log\epsilon+O(\epsilon)$ and the others $O(\epsilon)$, so $H_A$ decreases for small $\epsilon$, a contradiction.

:::
:::

::: {.step #p4-s4}

The theorem when all $w_j^*>0$.

::: pf

Then $\mathbf r$ is a mixture of all the contacts with positive weights, hence in the relative interior of their hull: this is [H4]{.usehyp}. Steps $\langle1\rangle1$ and $\langle1\rangle2$ give [H3]{.usehyp} and, if $E\ne\mathbb R^3$, [H5]{.usehyp}. So Statement 3(b), (c), (d) applies. A law with a density relative to $\sum A_j\delta_{\mathbf q_j}$ is a weight vector, and $D(w\Vert\kappa)=H_A(w)$.

:::
:::

::: {.step #p4-s5}

The theorem when some $w_j^*=0$.

::: pf

Let $J$ be the set of $j$ with $w^*_j>0$. Choose a continuous $\chi\ge0$ that vanishes near $\mathbf q_j$ for $j\in J$ and is positive at the other contacts, and put $\tilde f=f+\chi$. Then $y\le f\le\tilde f$, the weights $w^*$ give a law of $\tilde f$-cost $R_f(\mathbf r)$, so $R_{\tilde f}(\mathbf r)=R_f(\mathbf r)=y(\mathbf r)$, and the contacts of $\tilde f$ are the $\mathbf q_j$ with $j\in J$, with the same expansions. So $\tilde f$ satisfies [H6]{.usehyp}. By step $\langle1\rangle3$ every $w\in\mathcal W$ lives on $J$, so $w^*$ also belongs to $\tilde f$. By step $\langle1\rangle4$ and $R_{f,\tau}\le R_{\tilde f,\tau}$, $\limsup D(p_\tau\nu\Vert\kappa_\tau)\le H_A(w^*)$, with $\kappa_\tau$ the measure of $f$.

For the other direction divide the sphere into the sets $S_j$ of points nearest to $\mathbf q_j$, and let $w_j(\tau)=p_\tau\nu(S_j)$. By Jensen's inequality on each $S_j$, $D(p_\tau\nu\Vert\kappa_\tau)\ge\sum_jw_j(\tau)\log\frac{w_j(\tau)}{\kappa_\tau(S_j)}$, and $\kappa_\tau(S_j)\to A_j$ by step $\langle1\rangle1$. Along any sequence $\tau_n\to0$ choose a subsequence on which $w(\tau_n)\to w$. The mass outside each neighbourhood of the contacts tends to $0$, because the mean cost tends to $R_f(\mathbf r)$ (Statement 2) and $g$ is bounded below there. So $p_{\tau_n}\nu\to\sum_jw_j\delta_{\mathbf q_j}$, $w\in\mathcal W$, and $\liminf D(p_{\tau_n}\nu\Vert\kappa_{\tau_n})\ge H_A(w)\ge H_A(w^*)$. With the upper bound, $H_A(w)=H_A(w^*)$ and $w=w^*$. As the sequence was arbitrary, the price and the law converge as claimed, and Statement 3(d) gives the mean cost.

:::
:::

::: {.step .qed}

The error term.

::: pf

Now $g=\frac12v\cdot G_jv+O(|v|^3)$, so $\omega(t)=O(t)$ in step $\langle1\rangle2$, and in step $\langle1\rangle1$ the integrand changes by $O(\sqrt\tau\,(1+|w|^3)e^{-c|w|^2})$ for smooth $\psi$, and $\int\psi\,d\kappa_\tau=\int\psi\,d\kappa+O(\sqrt\tau)$, uniformly for $\psi$ in a bounded set of continuously differentiable functions. In step $\langle1\rangle2$ divide the integral in [H5]{.usehyp}(i) by $\sqrt\tau$. The leading Gaussian integral is odd and vanishes, and the error is $O(\sqrt\tau)$. So the integral in [H5]{.usehyp}(i) is $O(\tau)$.

Follow this through the proof of Statement 3. The lower bound at $\boldsymbol\beta^*$ is $D^*+O(\sqrt\tau)$. In step $\langle2\rangle1$, $|\hat{\boldsymbol\beta}_\tau-\boldsymbol\beta^*|$ and $|\boldsymbol\beta_\tau-\boldsymbol\beta^*|$ are $O(\sqrt\tau)$ and $\mathbf d_\tau=O(\tau)$. In the last display of step $\langle1\rangle4$ there the first two terms are $D^*+O(\sqrt\tau)$, the third is $O(\tau)$, and the last is $O(\sqrt\tau)$ by the two bounds in step $\langle1\rangle2$ here, with $d=O(\tau)$ and $\omega(t)=O(t)$. So $D(p_\tau\nu\Vert\kappa_\tau)=D^*+O(\sqrt\tau)$. Multiply by $\tau$.

:::
:::
:::

## A circle of contacts

::: {.hyp #H7}

$f$ is twice continuously differentiable. The contact set of a supporting plane at $\mathbf r$ is $\Gamma\cup F$, where $\Gamma$ is a finite union of disjoint closed curves without self-crossings, each twice continuously differentiable when run at unit speed, and $F$ is a finite set of points off $\Gamma$, possibly empty, at which the gap is nondegenerate as in [H6]{.usehyp}. At each $\mathbf q\in\Gamma$ the second derivative $\gamma(\mathbf q)$ of the gap along the great circle that crosses $\Gamma$ at a right angle is positive. The mean $\mathbf r$ is in the relative interior of the convex hull of $\Gamma$.

:::

::: {.statement title="5. Contact curves, and the rebit that is left on a circle"}

(a) Under [H1]{.usehyp}, [H2]{.usehyp} and [H7]{.usehyp} the footprint has exponent $\alpha=\frac12$ and is carried by $\Gamma$, with density
$$
d\kappa=\frac{d\ell}{\sqrt{8\pi\,\gamma}},\qquad \ell=\text{arc length}.
$$
As $\tau\to0$ the fitted law converges weakly to the law on $\Gamma$ with density proportional to $\gamma^{-1/2}e^{\boldsymbol\beta\cdot\mathbf n}$ of mean $\mathbf r$, and
$$
R_{f,\tau}(\mathbf r)=R_f(\mathbf r)+\tfrac12\tau\log\frac1\tau+\tau D^*+o(\tau),\qquad \int f\,p_\tau d\nu=R_f(\mathbf r)+\tfrac\tau2+o(\tau).
$$
The isolated contacts in $F$ get no weight.

(b) (The rebit.) Let $f=n_z^2$ and $\mathbf r=(x,0,z_0)$ with $|\mathbf r|<1$. The roof is $z_0^2$ and the contact set is the circle at height $z_0$, of radius $\rho_0=\sqrt{1-z_0^2}$. The cheapest laws are all laws on that circle with mean $\mathbf r$. Let $I_j(k)=\frac1{2\pi}\int_0^{2\pi}e^{k\cos\theta}\cos j\theta\,d\theta$, let $k\ge0$ solve $I_1(k)/I_0(k)=|x|/\rho_0$, and put $\mathsf h_1(\rho)=k\rho-\log I_0(k)$ at $\rho=|x|/\rho_0$. Then
$$
R_{n_z^2,\tau}(\mathbf r)=z_0^2+\tfrac12\tau\log\frac1\tau+\tau\Big[\log\frac2{\sqrt\pi}+\mathsf h_1\big(|x|/\rho_0\big)\Big]+o(\tau),
$$
and the limit law has the density $e^{\pm k\cos\theta}/I_0(k)$ in the angle around the circle, with the sign of $x$. This is the warm law of the rebit at zero cost ([rb-analysis]{.node}, Statement 2) for the mean $|x|/\rho_0$, and $\mathsf h_1$ is its price at temperature one.

:::

::: proof

::: {.step #p5-s1}

The footprint.

::: pf

Run a component of $\Gamma$ at unit speed as $\mathbf c(\ell)$, with unit tangent $\mathbf t$ and $\mathbf m=\mathbf c\times\mathbf t$. Then $\mathbf m'=-\varkappa\,\mathbf t$ for a continuous function $\varkappa$, since $\mathbf m'\cdot\mathbf m=0$ and $\mathbf m'\cdot\mathbf c=-\mathbf m\cdot\mathbf t=0$. Near $\Gamma$ use $\mathbf n=\cos t\,\mathbf c(\ell)+\sin t\,\mathbf m(\ell)$. The derivatives are $\partial_t\mathbf n$, of length one, and $\partial_\ell\mathbf n=(\cos t-\varkappa\sin t)\,\mathbf t$, orthogonal to it. So for $|t|\le\delta$ and small $\delta$ these are coordinates on a strip around $\Gamma$, with area element $(\cos t-\varkappa\sin t)\,d\ell\,dt$. They are one-to-one. If not, there are $t_k,t_k'\to0$ and two different pairs $(\ell_k,t_k)$, $(\ell_k',t_k')$ with the same image. Along a subsequence $\ell_k\to\ell$ and $\ell_k'\to\ell'$, and $\mathbf c(\ell)=\mathbf c(\ell')$. The curves are disjoint and do not cross themselves, so $\ell=\ell'$ on the same curve. But the map is continuously differentiable with an invertible derivative at $(\ell,0)$, so it is one-to-one near that point, a contradiction.

The gap and its first derivative vanish on $\Gamma$, so $g=\frac12\gamma t^2+o(t^2)$ uniformly in $\ell$, because the second derivative is uniformly continuous. Also $g\ge ct^2$ with $c>0$ on the strip. With $t=\sqrt\tau\,u$, for continuous $\psi$,
$$
\frac1{\sqrt\tau}\int_{|t|\le\delta}\psi\,e^{-g/\tau}d\nu\ \longrightarrow\ \frac1{4\pi}\int_\Gamma\psi\int_{\mathbb R}e^{-\frac12\gamma u^2}du\,d\ell=\int_\Gamma\frac{\psi\,d\ell}{\sqrt{8\pi\gamma}} .
$$
Near a point of $F$ the mass of $e^{-g/\tau}\nu$ is $O(\tau)$ by Statement 4, step $\langle1\rangle1$, so its share is $O(\sqrt\tau)\to0$. Elsewhere it is exponentially small. This is [H3]{.usehyp}, and [H4]{.usehyp} is part of [H7]{.usehyp}.

:::
:::

::: {.step #p5-s2}

Part (a) when $F$ is empty or $E=\mathbb R^3$.

::: pf

If $E=\mathbb R^3$, Statement 3 applies. If $E\ne\mathbb R^3$, then $\Gamma$ lies in a plane, so it is one circle. For $\mathbf e\perp E$, $\mathbf e\cdot(\mathbf c(\ell)-\mathbf r)=0$, so $\mathbf e\cdot(\mathbf n-\mathbf r)=t\,\mathbf e\cdot\mathbf m(\ell)+O(t^2)$. After $t=\sqrt\tau\,u$ the integral in [H5]{.usehyp}(i) is $\sqrt\tau$ times a quantity that tends to $\frac1{4\pi}\int_\Gamma\mathbf e\cdot\mathbf m\,e^{\boldsymbol\beta\cdot\mathbf c}\int u\,e^{-\frac12\gamma u^2}du\,d\ell=0$, uniformly for bounded $\boldsymbol\beta$. Condition (ii) holds because $f$ is twice continuously differentiable. Statement 3(b)–(d) applies.

:::
:::

::: {.step #p5-s3}

Part (a) when $F\ne\emptyset$ and $E\ne\mathbb R^3$.

::: pf

Take a twice continuously differentiable $\chi\ge0$ that vanishes near $\Gamma$ and is positive on $F$, and $\tilde f=f+\chi$. The mean $\mathbf r$ has a preparation on $\Gamma$, so $R_{\tilde f}(\mathbf r)=y(\mathbf r)$, the contact set of $\tilde f$ is $\Gamma$, and $\tilde f$ satisfies all hypotheses by step $\langle1\rangle2$, with the same $\alpha$ and $\kappa$. Apply Statement 3(e), then (d).

:::
:::

::: {.step .qed}

Part (b).

::: pf

$g=(n_z-z_0)^2\ge0$ is the gap of the affine function $2z_0v_z-z_0^2$, whose value at $\mathbf r$ is $z_0^2$. It vanishes on the circle, and $\mathbf r$ is in the open disc because $x^2<1-z_0^2$. Crossing the circle at unit speed changes the height at the rate $\rho_0$, so $\gamma=2\rho_0^2$, a constant. The footprint has total mass $2\pi\rho_0/\sqrt{16\pi\rho_0^2}=\sqrt\pi/2$ and is uniform in $\theta$. In (a) $E$ is the horizontal plane. The limit density is $e^{\pm k\cos\theta}/I_0(k)$, whose mean is $\rho_0I_1(k)/I_0(k)$ along the axis of $x$, and $D^*=\log\frac2{\sqrt\pi}+k\frac{|x|}{\rho_0}-\log I_0(k)$.

:::
:::
:::

So the two dimensions of the sphere separate. In the direction across the circle the price confines the law, and that direction pays $\frac12\log(1/\tau)$ and the constant $\log(2/\sqrt\pi)$. Along the circle nothing is charged except entropy, because the cost depends only on the height. In the limit $\tau\to0$ the law of the azimuth, measured from the direction of the horizontal mean, is the zero-cost law of the circle at the mean $|x|/\rho_0$. This holds in the limit only. At $z_0=0$ and high temperature the law is the one of Statement 1(b), and for small $x$ the mean of $\cos\theta$ under it is $\frac{3\pi}8x+O(x^3)$, not $x$.

## Which law survives: six tied corners

::: {.statement title="6. The octahedron"}

Let $a,b,c>0$ and
$$
f(\mathbf n)=a\,n_y^2n_z^2+b\,n_z^2n_x^2+c\,n_x^2n_y^2 .
$$
Its zeros are the six points $\pm\mathbf e_x,\pm\mathbf e_y,\pm\mathbf e_z$, and $R_f=0$ exactly on the octahedron $|r_x|+|r_y|+|r_z|\le1$. At a point of the open octahedron the cheapest laws are the weights on the corners with $w_{+i}-w_{-i}=r_i$ and sum one, a two-parameter family. Cooling selects
$$
w^*_{\pm i}=\tfrac12\Big(\sqrt{r_i^2+4A_i^2t^2}\pm r_i\Big),\qquad (A_x,A_y,A_z)=\frac{(\sqrt a,\sqrt b,\sqrt c)}{4\sqrt{abc}},
$$
where $t>0$ is the one solution of $\sum_i\sqrt{r_i^2+4A_i^2t^2}=1$. At the centre the three antipodal pairs get total weights in the ratio $\sqrt a:\sqrt b:\sqrt c$, and
$$
R_{f,\tau}(0)=\tau\log\frac1\tau+\tau\log\frac{2\sqrt{abc}}{\sqrt a+\sqrt b+\sqrt c}+O(\tau^{3/2}).
$$

:::

::: proof

::: {.step #p6-s1}

Contacts and roof.

::: pf

$f=0$ needs two of the three coordinates to vanish. Laws on the six points have the octahedron as their set of means. So $R_f=0$ there, and $R_f>0$ elsewhere, because a cheapest law exists and charges a point with $f>0$. At a point of the open octahedron $y=0$ is a supporting function and $g=f$.

:::
:::

::: {.step #p6-s2}

The matrices.

::: pf

At $\pm\mathbf e_x$ the tangent coordinates are $n_y,n_z$ to first order, and $f=b\,n_z^2+c\,n_y^2$ to second order. So $G=\operatorname{diag}(2c,2b)$ and $A_x=1/(2\sqrt{4bc})=1/(4\sqrt{bc})$. The others follow by exchanging letters.

:::
:::

::: {.step .qed}

::: pf

In the open octahedron all six weights can be positive, so by Statement 4 all $w^*_{\pm i}>0$ and $w^*_{\pm i}=tA_ie^{\pm\beta_i}$ for some $\boldsymbol\beta$ and $t>0$. Hence $w^*_{+i}w^*_{-i}=t^2A_i^2$. With $w^*_{+i}-w^*_{-i}=r_i$ this gives the formula. The sum of the six weights is $\sum_i\sqrt{r_i^2+4A_i^2t^2}$, which increases strictly in $t$ from $\sum|r_i|<1$ to infinity. At $\mathbf r=0$, $w^*_{\pm i}=tA_i$ with $t=1/(2\sum_iA_i)$ and $H_A(w^*)=\log t$. Since $f$ is a polynomial, Statement 4 gives the error $O(\tau^{3/2})$.

:::
:::
:::

**In numbers.** Take $a,b,c=1,4,9$. Then $A_x,A_y,A_z=\frac1{24},\frac1{12},\frac18$. At the centre every mixture of the three fair antipodal pairs costs nothing. Cooling gives the pairs the weights $\frac16,\frac13,\frac12$, so the six corners carry
$$
\tfrac1{12},\ \tfrac1{12},\quad\tfrac16,\ \tfrac16,\quad\tfrac14,\ \tfrac14,\qquad R_{f,\tau}(0)=\tau\log\frac1\tau+\tau\log2+O(\tau^{3/2}).
$$
The pair on the $z$-axis wins because its wells are the shallowest, with $\det G_z=4ab=16$ against $4ac=36$ and $4bc=144$. At $\mathbf r=(\frac15,\frac1{10},-\frac3{10})$ the equation for $t$ is solved by $t^2=\frac{189}{80}$, and the weights on $+x,-x,+y,-y,+z,-z$ are
$$
\tfrac7{32},\ \tfrac3{160},\quad\tfrac3{16},\ \tfrac7{80},\quad\tfrac3{32},\ \tfrac{63}{160}.
$$
On a face, say $\mathbf r=(0.2,0.3,0.5)$, the law is forced: weights $0.2,0.3,0.5$ on three corners. Statement 4 still gives the price.

## What is not covered

- **A mean on the edge of the hull of a contact curve.** [H4]{.usehyp} fails and the rate can change. For $f=(n_z^2-\frac14)^2$ at $\mathbf r=(\frac{\sqrt3}2,0,0)$ the contacts are two circles on which the gap rises in one direction, but the only cheapest law sits on two points, and the law must narrow along the circles as well. [al-entropic]{.node} derives $\frac34\tau\log(1/\tau)$ after its Statement 4. The check below sees the slope $0.7502$ (numerical). A count of rising directions alone would give $\frac12$, which is false here. For isolated nondegenerate contacts this cannot happen: Statement 4 allows a mean with $|\mathbf r|<1$ on the boundary of the hull of the contacts.
- **Contact sets of different dimension that must share the weight.** For $f=n_z^2(1-n_z)$ the contacts are the equator and the north pole. In the open equatorial disc Statement 5 applies: the pole gets nothing and the rate is $\frac12$. At $(0,0,s)$ with $0<s<1$ every cheapest law puts weight exactly $s$ on the pole, and [H4]{.usehyp} fails. The check sees the slope $0.7000$ at $s=0.4$ and weight $0.4000$ on the pole (numerical), as in the similar example of [al-entropic]{.node} after Statement 4, whose coefficient is $\frac12+\frac s2$. On the circle [rb-analysis]{.node}, Statement 4, settles wells of different orders by two successive choices. On the sphere the analogue is open.
- **Degenerate contacts.** If a footprint exists, Statement 3(a), (b) hold as they stand, and (c) holds if the footprint does not lie in a plane. If it does, [H5]{.usehyp} has to be checked, and its condition (i) can fail. Take $f=(n_z-h+n_y^2)^2+n_y^4$ with $0<h<1$, at $\mathbf r=(0,0,h)$. The contacts are the two points $(\pm\sqrt{1-h^2},0,h)$. Scale $n_z-h=\sqrt\tau\,u$ and $n_y=\tau^{1/4}v$: the exponent is $\alpha=\frac34$, the footprint has equal weights, and $D^*=-\log\kappa(S^2)$. But in the scaled well, whose density is proportional to $e^{-(u+v^2)^2-v^4}$, the mean of $u$ is $-\mathbb E v^2<0$. Use (a) with $\boldsymbol\beta=\lambda\mathbf e_z/\sqrt\tau$: the lower bound tends to $D^*-\log\mathbb E\,e^{\lambda u}$, which exceeds $D^*$ for small $\lambda>0$. So the expansion of Statement 3(c) is false there: the excess is larger by at least a fixed multiple of $\tau$. For $h=0.4$ the best $\lambda$ gives $D^*-\min_\lambda\log\mathbb E\,e^{\lambda u}=0.67517$, against $D^*=0.58346$. The solver finds $0.67512$ at $\tau=10^{-7}$ (numerical). That this lower bound is attained in the limit is not proved.
- **Contact curves that cross.** Then [H7]{.usehyp} fails, and [H3]{.usehyp} can fail even for a polynomial. For $f=n_x^2n_y^2$ at the centre the contacts are two great circles that cross at the poles, and $\mathbf b_\tau=0$ by symmetry. At height $t$ put $a=(1-t^2)^2/(4\tau)$. The average of $e^{-f/\tau}$ over the azimuth is $e^{-a/2}I_0(a/2)$, with $I_0$ as in Statement 5(b). For large $a$ it is $(1+O(1/a))/\sqrt{\pi a}$, where $1/\sqrt{\pi a}=2\sqrt\tau/(\sqrt\pi(1-t^2))$. Integrating over the heights gives $\int e^{-f/\tau}d\nu=\sqrt\tau\,(\frac L{2\sqrt\pi}+O(1))$, where the logarithm comes from $\sqrt\tau\ll1-|t|\ll1$. So no power of $\tau$ gives a finite nonzero limit. At a fixed distance from the poles the mass is only $O(\sqrt\tau)$, so the law tends to one half on each pole, and the excess is $\frac12\tau L-\tau\log L+O(\tau)$. The check below finds the slope of the mass over $\sqrt\tau$ in $L$ to be $0.28209$, and $1/(2\sqrt\pi)=0.28209$ (numerical). A general theorem for crossings is open.
- **No footprint for a continuous cost.** The remark “Why continuity alone leaves the selection undecided” of [rb-analysis]{.node} builds a continuous cost on the circle for which the law does not converge. We expect the same on the sphere, with cap areas for arc lengths, and have not written it out.
- The curvature of the roof across a chord ([rb-analysis]{.node}, Statement 6) and any rank above two.

## On the circle

The rebit is the great circle $\mathbf n=(\sin\theta,0,\cos\theta)$ with the uniform law $d\theta/2\pi$ as reference, and the comparison goes statement by statement with [rb-analysis]{.node}. Points of its plane are written in the order $(z,x)$, so a mean is $m=(z,x)$, the Bloch number $z+ix$. The rebit roof $R_f^{\mathbb R}(m)$ allows only laws on the circle. It is at least the roof $R_f(\mathbf r)$ over the sphere at $\mathbf r=(x,0,z)$, and may be larger. $R^{\mathbb R}_{f,\tau}$ is the warm price on the circle.

| | circle ([rb-analysis]{.node}) | sphere |
|---|---|---|
| hot law and price at mean length $\rho$ | $e^{k\cos\theta}/I_0(k)$, $\mathsf h_1(\rho)=k\rho-\log I_0(k)$, $I_1/I_0=\rho$ (Statement 2) | $e^{kt}\,k/\sinh k$, $\mathsf h_2(\rho)=k\rho-\log(\sinh k/k)$, $\coth k-1/k=\rho$ |
| blurring by angle $h$ | mean times $\sin h/h$, entropy $\log(\pi/h)$ (Statement 3) | mean times $\cos^2(h/2)$, entropy $2\log(1/\sin(h/2))$ |
| bound, Lipschitz cost | $\tau\log(1/\tau)$ | $2\tau\log(1/\tau)$ |
| bound, twice differentiable cost | $\frac12\tau\log(1/\tau)$ | $\tau\log(1/\tau)$ |
| isolated quadratic contacts | $\alpha=\frac12$, $A_j=(2\pi g''_j)^{-1/2}$ (Statement 4; here Statement 7) | $\alpha=1$, $A_j=\frac12(\det G_j)^{-1/2}$ |
| larger contact sets | contact set of positive length, $\alpha=0$, $\kappa=\nu$ restricted to it | contact curves as in Statement 5, $\alpha=\frac12$, density $(8\pi\gamma)^{-1/2}$ |
| mean cost above the roof, where the expansion of the price holds with this $\alpha$ (Statement 3(c), (d)) | $\alpha\tau+o(\tau)$ | $\alpha\tau+o(\tau)$ |

The condition in the last row matters. The contact set of largest footprint need not be able to prepare $m$. If the zeros of the gap are an arc around $\theta=0$ and the two quadratic zeros $\theta=\pm\frac\pi2$, the footprint is the arc with $\alpha=0$, but at $m=0$ only the two points prepare the mean, and the mean cost is $\frac12\tau+o(\tau)$. There [H4]{.usehyp} fails.

For a nonaffine trigonometric polynomial the circle has finitely many contacts, so its rate at quadratic contacts is always $\frac12$. A polynomial on the sphere can have a contact circle. The coefficient is $1$ under the hypotheses of Statement 4 and $\frac12$ under those of Statement 5.

::: {.statement title="7. The circle, at every interior mean"}

Let $f$ be a continuous cost on the circle, $\nu=d\theta/2\pi$ and $|m|<1$. Suppose the contact set of a supporting plane at $m$ consists of finitely many points $u_j=u(\theta_j)$, where $u(\theta)=(\cos\theta,\sin\theta)$ in the order $(z,x)$, and that $g(\theta)=\frac12\gamma_j(\theta-\theta_j)^2+o((\theta-\theta_j)^2)$ near each, with $\gamma_j>0$. (For a cost twice differentiable at $\theta_j$, $\gamma_j=g''(\theta_j)$.) Put $A_j=(2\pi\gamma_j)^{-1/2}$, and let $w^*$ minimise $\sum_jw_j\log(w_j/A_j)$ over the weights $w_j\ge0$ with $\sum_jw_j=1$ and $\sum_jw_ju_j=m$. Then the fitted law converges weakly to $\sum_jw_j^*\delta_{\theta_j}$ and
$$
R^{\mathbb R}_{f,\tau}(m)=R^{\mathbb R}_f(m)+\tfrac12\tau\log\frac1\tau+\tau\sum_jw^*_j\log\frac{w^*_j}{A_j}+o(\tau).
$$

:::

::: proof

::: {.step #p7-s1}

Statement 3 holds on the circle, with the plane for space.

::: pf

The fitted law, its uniqueness and its price are [rb-analysis]{.node}, Statement 2. The supporting plane, and the rule that the cheapest laws are those carried by the contacts, are in its Statement 1, step $\langle1\rangle1$. With these in place of Statement 1(a) and [H2]{.usehyp}, parts (a), (b), (e) and steps $\langle1\rangle1$–$\langle1\rangle3$ are unchanged.  $E$ is now a line or the plane. In step $\langle1\rangle4$ the map $\varphi_{\mathbf d}$ takes the circle to itself when $\mathbf d$ is in the plane. The derivative $T$ and the proof that it is invertible are unchanged, with the bound $(1-|m|^2)\,|\mathbf e|^2$. $J$ is the factor by which $\varphi_{\mathbf d}$ changes arc length, and again $|\log J|\le\text{const}\cdot|\mathbf d|$.

:::
:::

::: {.step #p7-s2}

The footprint is $\sum_jA_j\delta_{\theta_j}$ with $\alpha=\frac12$, and [H5]{.usehyp} holds if $E$ is a line and $m$ is in the hull of the contacts.

::: pf

Put $\theta=\theta_j+\sqrt\tau\,w$. Near a contact $g\ge c(\theta-\theta_j)^2$ with $c>0$, and elsewhere $g$ is bounded below, so by dominated convergence
$$
\tau^{-1/2}\int\psi\,e^{-g/\tau}d\nu\ \longrightarrow\ \sum_j\frac{\psi(\theta_j)}{2\pi}\int_{\mathbb R}e^{-\frac12\gamma_jw^2}dw=\sum_jA_j\psi(\theta_j).
$$
For $\mathbf e\perp E$, $\mathbf e\cdot(u(\theta)-m)=\sqrt\tau\,w\,\mathbf e\cdot u'(\theta_j)+O(\tau w^2)$. The leading term is odd in $w$, so the integral in [H5]{.usehyp}(i) is $o(\sqrt\tau)$. Condition (ii) is proved as in Statement 4, step $\langle1\rangle2$, with $\theta-\theta_j$ for $v$ and $\gamma_j$ for $G_j$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle3$–$\langle1\rangle5$ of the proof of Statement 4 now apply, with arcs for the sets $S_j$. The one further input, that the mean cost tends to the roof, is [rb-analysis]{.node}, Statement 3.

:::
:::
:::

**What is new in it.** For $m$ inside a contact polygon Statement 7 is [rb-analysis]{.node}, Statement 4, for quadratic wells. On a chord and on an open side of a polygon that node gives the convergence of the law and not the price; the expansion of the price there is new here, and has the status of this node. The check below tests one chord and one open side.

[rb-analysis]{.node}, Statement 4, on the other hand allows wells of any order and of different orders, which Statement 7 does not. In its language our [H3]{.usehyp}, [H4]{.usehyp} say that the wells of the largest order can prepare $m$ by themselves, and then its first choice puts all the weight on them. The square for $\cos4\theta$ is the octahedron's counterpart: four corners, a one-parameter family of cheapest laws at the centre, equal wells, and the product formula for the weights. The octahedron's three pairs are coupled by the one number $t$ and the weights are not a product.

## Prior work

*Gibbs measures at low temperature.* Without a constraint on the mean, that $e^{-g/\tau}\nu$ concentrates on the zeros of $g$ with weights $(\det G_j)^{-1/2}$, or with a density on a manifold of minimisers, is Laplace's method. The usual reference is Hwang, *Ann. Probab.* **8**, 1177–1182 (1980). We could not obtain the text (two attempts at the publisher's site). We know it through Ievlev (arXiv:2608.02626), introduction, and through De Bortoli and Desolneux (arXiv:2110.12922), who say in their introduction that Hwang obtains the limit "under the assumption that the minimizers of $U$ can be partitioned into a collection of manifolds". Their own Theorem 1 gives quantitative bounds. Their Section 3.1 has the one constraint $\int\|F\|^2d\pi=\varepsilon$ on the mean *cost* and finds $\theta_\varepsilon\sim p/(2\varepsilon)$ for the inverse temperature (Proposition 6), which is the equipartition of our Statement 3(d) without a mean to hold fixed. The footprints in Statements 4 and 5 are this classical part. The constraint on $\mathbf r$ is what we add.

*Small-temperature limits of entropic optimal transport.* There the constraint is a pair of marginals. Carlier, Pegon and Tamanini (arXiv:2206.03347), Corollary 2.4, Eqs. (2.12)–(2.13), show that if some optimal plan has finite entropy the regularised plans converge to the optimal plan of least entropy and the value is $v_0+\varepsilon\min\operatorname{Ent}+o(\varepsilon)$. Statement 3 with $\alpha=0$ is the analogue. Their Theorem 1.1 gives $\frac d2\varepsilon\log(1/\varepsilon)+O(\varepsilon)$ for marginals with bounded densities and compact supports, and a twice continuously differentiable cost whose matrix of mixed second derivatives $\partial_x\partial_yc$ is everywhere invertible ("infinitesimally twisted"). When all optimal plans have infinite entropy the selection is harder. For the distance cost in dimension $d>1$ Nutz and Zhong (arXiv:2604.21578), Theorems 1.9 and 1.10, prove an expansion $\frac{d-1}2\varepsilon\log(1/\varepsilon)+\varepsilon S+o(\varepsilon)$ and convergence to one optimal plan, for marginals with Lipschitz densities and compact disjoint supports (their Assumption 1.1). On almost every transport ray the limit minimises the entropy relative to the product of the two marginals on the ray, weighted by $|x-y|^{(d-1)/2}$, among the couplings that move mass only in the direction in which the distance potential decreases (their Definition 1.2; without that condition the minimiser can be another one, their Section 6.2). Aryan and Ghosal (arXiv:2502.16370), Theorem 1.1, characterise the limit ray by ray in a similar way, for separated compact supports and smooth densities bounded away from zero and infinity. The weighted product plays the role of the footprint. Gwozdz (arXiv:2607.16881), Theorem 1.2, gives a Lipschitz cost for which the regularised plans do not converge, the transport counterpart of the oscillating wells of [rb-analysis]{.node}.

*A fixed mean in transport.* In martingale transport the law of the second variable given the first, $x$, must have mean $x$, which is our constraint for each $x$. De March (arXiv:1812.11104), Theorem 5.5, compares the mean cost of the entropic plan with one particular dual bound, built from the entropic potential by a concave envelope. Under strong regularity assumptions, with the contacts affinely independent, the difference at temperature $\varepsilon$ is $\frac d2\varepsilon+o(\varepsilon)$. This is the term $\tau$ in $\int f\,p_\tau d\nu$ of Statement 4, where $d=2$. There the mean fixes the weights, so nothing is selected. His Eq. (5.7), a formal estimate, has the logarithms of weights, of Hessian determinants and of the densities of the reference measure at the contacts. The same weights and determinants enter $H_A$, in another combination, and the third is constant for our $\nu$. Carlier, Malamut and Sylvestre (arXiv:2511.16211), Propositions 5.1 and 5.3, fix both marginals and add general moment constraints on the law of the second variable given the first. Under their hypotheses (H1)–(H5), which include that the constraint can be met with room to spare, limits of convergent subsequences are minimisers. With Hölder continuity in addition, the regularised value exceeds the optimum by at most $C\varepsilon\log(1/\varepsilon)$. There is no selection rule.

*Finite linear programmes.* Weed (arXiv:1806.01879), Theorem 1, takes the minimiser of the entropically penalised programme and shows that its unpenalised linear cost exceeds the optimum by an amount exponentially small in $1/\tau$, once $\tau$ is small enough. The rate is set by the gap between the optimal value and the values of the vertices that are not optimal. The theorem is not about the penalised value. The quantity to compare is our mean cost, which exceeds the roof by $\alpha\tau+o(\tau)$ (Statement 3(d)), so for $\alpha>0$ it is not exponentially close. The penalised value then exceeds the roof by $\alpha\tau\log(1/\tau)$ to leading order.

*In this repository.* [al-entropic]{.node} derives the rate $(r-1)\tau\log(1/\tau)+O(\tau)$ at rank $r$ for isolated nondegenerate contacts (its Statement 4(c), (d)), and it states as an open conjecture, at every rank, that the limit law minimises $\sum w_j\log(w_j/a_j)$, where $a_j$ is the inverse square root of the determinant of the Hessian at the contact, for a continuous cost whose gap is twice differentiable near finitely many nondegenerate contacts. The Hessian there is taken in the dictionary's coordinate, in which the angle is $2\arctan|w|$, so it is $4G_j$, $a_j=A_j/2$, and the minimiser is the same. Statement 4 contains the whole conjecture at rank two, for every mean of full rank, and adds the constant of order $\tau$. The example with creases, Statement 5(b) there, is included. The proof has the status of this node, a draft. At rank above two the conjecture is open. We have not found the selection rule for a fixed mean in print, in two short searches (the second on 2026-12-22, five queries). We make no claim of priority.

::: check

**Numerical check.** `test/qubit/cooling/test_cooling.py` compares the solver of `src/qubit/cooling/cooling.py` first with closed forms. For affine costs at six random means the slope agrees with Statement 1(b) to $10^{-9}$ and the price to $10^{-10}$. The price of $n_z^2$ at the centre agrees with the error function to $10^{-12}$, and costs of the height agree with one-dimensional quadrature to $10^{-10}$. For means on the axis the slope is also found independently in one dimension. Off the axis only $Z_\tau$ is integrated independently, at the slope that the solver returns. The derivatives of Statement 1(a) are compared with finite differences, and the bound of Statement 2 is tested at eight means and three temperatures for two costs with known roofs. The exact weights of the octahedron at two means are reproduced to $10^{-12}$. Creased costs at two means and the circle on an open side are tested against Statements 4 and 7.

The script `src/qubit/cooling/study.py` writes `runs/qubit/cooling/study.json`: the rescaled excess $(R_{f,\tau}-R_f)/\tau-\alpha\log(1/\tau)$ at $\tau=10^{-3},\dots,10^{-7}$ against $D^*$. The table shows the difference.

| example | $\alpha$ | $D^*$ | difference at $\tau=10^{-3}$ | at $10^{-5}$ | at $10^{-7}$ |
|---|---|---|---|---|---|
| octahedron, centre | $1$ | $0.693147$ | $-1.0\times10^{-3}$ | $-1.0\times10^{-5}$ | $-1.0\times10^{-7}$ |
| octahedron, $(\frac15,\frac1{10},-\frac3{10})$ | $1$ | $0.928903$ | $-9.7\times10^{-4}$ | $-9.6\times10^{-6}$ | $-9.6\times10^{-8}$ |
| octahedron, on an edge, $(\frac12,\frac12,0)$ | $1$ | $2.138333$ | $-1.8\times10^{-3}$ | $-3.7\times10^{-5}$ | $-6.7\times10^{-7}$ |
| octahedron, on a face, $(0.2,0.3,0.5)$ | $1$ | $1.391151$ | $-4.1\times10^{-3}$ | $-8.9\times10^{-5}$ | $-1.6\times10^{-6}$ |
| square in the plane $n_z=0.4$ | $1$ | $0.014862$ | $-2.1\times10^{-3}$ | $-2.1\times10^{-5}$ | $-2.1\times10^{-7}$ |
| chord at height $0.4$ | $1$ | $0.873610$ | $-5.8\times10^{-4}$ | $-5.8\times10^{-6}$ | $-5.8\times10^{-8}$ |
| creased, centre, $k=(8,8,16,16)$ | $1$ | $0.980829$ | $<10^{-9}$ | $<10^{-9}$ | $<10^{-9}$ |
| creased, $(0.2,-0.1,0)$, $k=(8,32,4,16)$ | $1$ | $0.979512$ | $-1.1\times10^{-4}$ | $-1.1\times10^{-6}$ | $-1.1\times10^{-8}$ |
| $n_z^2$ at $(\frac12,0,\frac12)$ | $\frac12$ | $0.488720$ | $3.1\times10^{-4}$ | $3.1\times10^{-6}$ | $3.1\times10^{-8}$ |
| equator with uneven walls | $\frac12$ | $0.154266$ | $5.6\times10^{-4}$ | $5.7\times10^{-6}$ | $5.7\times10^{-8}$ |
| equator and pole, mean in the disc | $\frac12$ | $0.212915$ | $-1.7\times10^{-3}$ | $-4.4\times10^{-5}$ | $-9.0\times10^{-7}$ |
| circle, open side of a triangle | $\frac12$ | $0.660155$ | $-3.2\times10^{-3}$ | $-7.0\times10^{-5}$ | $-1.3\times10^{-6}$ |

The largest error of a weight, or of a second moment of the law on a contact circle, falls with $\tau$ as well (in the creased example at the centre it is at rounding level throughout). The mean cost above the roof, divided by $\tau$, is within $2\times10^{-6}$ of $\alpha$ at $\tau=10^{-7}$. The differences are of order $\tau$ in the examples where all contacts are charged, better than the $O(\sqrt\tau)$ proved. "Square in a plane" and "chord" have wells with odd third-order terms and test the push across $E$.

"Creased" is the cost $\min_jk_j\operatorname{dist}(\mathbf n,\mathbf q_j)^2$ of [al-entropic]{.node}, Statement 5(b), over the points $+x,-x,+y,-y$, where $\operatorname{dist}^2=(1-\mathbf n\cdot\mathbf q)/2$. So $G_j=\frac{k_j}2I$ and $A_j=1/k_j$. At the centre the pair $\pm x$ gets the weight $\frac23$, the value $k_y/(k_x+k_y)$ proved there. The $k_j$ are eight times the strengths used in that node and in its check, which only rescales $\tau$. In the last row three unequal wells lie on the circle and the mean is on the side that joins two of them. The third gets the weight $1.4\times10^{-7}$ at $\tau=10^{-7}$. On the circle with the chord of two unequal wells the difference is $-3.2\times10^{-6}$ at $\tau=10^{-5}$.

*Domain of validity.* There are three solvers. All refuse means with $|\mathbf r|\ge1-10^{-6}$, temperatures that are not positive and costs that are not finite at every quadrature point. What a rule has to resolve is the fitted law, which the slope can move away from the zeros of the gap.

- `warm` uses one product rule on the whole sphere. It evaluates $Z_\tau$ at the fitted slope again on a rotated grid and refuses if the price changes by more than $10^{-9}+10^{-7}\tau$.
- `warm_patches` sums over small patches around given contacts and drops the rest of the sphere. The caller must know that the fitted law has negligible mass there; every zero of the gap must be in the list. As a check the rest of the sphere is sampled on a grid of spacing about $0.008$ at the fitted slope, and the solver refuses if it finds more than $10^{-7}$ of the mass there. The solver requires disjoint patches and refuses contacts whose bounding caps can overlap, that is, contacts at an angle of at most $18\sqrt{2\tau}$ at the default patch size. It also refuses a gap or a fitted law that is not negligible on the edge of a patch.
- `warm_band` uses a product rule on the whole sphere, refined around given heights, with at least 16 azimuths, and drops no point. It fits again on a finer rule with shifted azimuths and refuses if the price over $\tau$, the mean of $g/\tau$ or a second moment changes by more than $10^{-6}$. A mean that pulls the law to another height needs that height in the list.

These are tests of resolution at sampled points. A feature of the cost narrower than the spacing of the points can escape all of them. The tests check the refusals.

The table uses costs built around known contacts. `src/qubit/cooling/attack.py` takes 24 random polynomials of degree 4 at random means, finds the supporting plane and the contacts numerically, and compares. In 18 cases the contact set was resolved: ten with two contacts, seven with three, one with four. In the first 17 the contacts lie on a line or in a plane, so the push across $E$ is needed. The rescaled excess differs from $H_A(w^*)$ by at most $3.7\times10^{-4}$ at $\tau=10^{-4}$ and $3.6\times10^{-5}$ at $10^{-5}$. In the other 6 the search did not find the contact set, and they test nothing. The same script checks a contact curve that is not planar and a mean inside the hull of two contact circles, where the differences are $-7.9\times10^{-5}$ at $\tau=10^{-3}$ and $-2.8\times10^{-5}$ at $10^{-5}$. The output is in `runs/qubit/cooling/attack-*.json`.

All numbers are floating point; nothing is certified.

:::

## Is this the natural form?

Statement 3 is the natural form. Subtracting the supporting plane turns the priced problem into the projection of one measure, $e^{-g/\tau}\nu$, onto the laws of mean $\mathbf r$. Rescaling that measure gives the rate, its limit gives the selection, and the two examples differ only in what the limit is. In this form nothing refers to the sphere except the dimension count, and the same statement should hold for pure states of any rank, with $\alpha=r-1$ at isolated nondegenerate contacts. We have not checked the push across $E$ there and do not claim it. What is not yet natural is [H5]{.usehyp}. It asks for the mean across the plane of contacts to order $\sqrt\tau$ and for small pushes to be cheap, and the example with $\alpha=\frac34$ shows that something of the kind is needed. A better theorem would replace the footprint by the scaled well itself, a law on the contact set together with its normal directions, and minimise relative entropy there. That would also be the way into the cases listed under "What is not covered".

## Proposed dictionary entries

**Gap** $g=f-y$ of a supporting plane and **contact set** $\{g=0\}$ on the sphere (the dictionary's $g_H$ and $\mathcal C(H)$ for $H=a_0I+\mathbf b_0\cdot\boldsymbol\sigma$). **Footprint**: the weak limit $\kappa$ of $\tau^{-\alpha}e^{-g/\tau}\nu$, with exponent $\alpha$; one qubit, $f=n_z^2$ at the centre: $\alpha=\frac12$ and $\frac{\sqrt\pi}2$ times the uniform law on the equator. **Relative entropy to a finite measure** $D(\mu\Vert\kappa)=\int\log\frac{d\mu}{d\kappa}d\mu$, which may be negative. **Hot prices** $\mathsf h_1$ (circle) and $\mathsf h_2$ (sphere). The letter $\kappa$ clashes with the local $\kappa(h)$ of [al-entropic]{.node} and the curvature $\kappa$ of [rb-analysis]{.node}, Statement 6; it is local here.

## References fetched

Into `refs/`: `weed-2018-entropic-penalty-lp-1806.01879`, `aryan-2025-entropic-selection-monge-2502.16370`, `nutz-2026-entropic-regularization-monge-2604.21578`, `gwozdz-2026-entropic-ot-need-not-select-2607.16881`, `debortoli-2021-quantitative-laplace-2110.12922`. Read: the introductions and the statements cited above, not the proofs. Already there and read: `carlier-2022-entropic-ot-rate-2206.03347`. Not obtained: Hwang 1980 (the publisher's page refuses automated downloads).
