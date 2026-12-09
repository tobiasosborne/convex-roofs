---
id: "rb-setup"
title: "States in a disc, pure states on a circle"
status: "draft"
status_note: "Not yet reviewed."
depends: "[fd-ensembles]{.node}, Statement 1. [rf-duality]{.node}, Statement 1. Dictionary entries on the rebit, measurements and purification."
source: "nodes/rb-setup.md"
---

Put weights on the rim of a circle. Their centre of mass is the state they prepare. Moving the weights can leave the state exactly where it was. If each point on the rim has a price, which arrangement costs least?

![Three preparations of the same state (ring). The dots carry the printed weights. On the right the lengths of the strokes give a probability density. All three arrangements balance at the ring.](rebit/figures/ensembles.svg){#fig-rb-setup-ensembles}

::: {.hyp #H1}

Use the real basis $|0\rangle,|1\rangle$. A rebit state is a real symmetric positive semidefinite matrix $\rho$ of trace one. An ensemble is a probability law on real rays, with a ray represented by its orthogonal projector. Angles are taken modulo $2\pi$.

:::

::: {.statement title="1. The first moment fixes the state"}

Write $\rho=(I+zZ+xX)/2$ and $m=z+ix$. States fill $|m|\le1$. The pure states are the rim points $w=e^{i\theta}$, with projectors $P(\theta)$ onto $(\cos(\theta/2),\sin(\theta/2))^T$. A law $\mu$ prepares $\rho$ exactly when its first Fourier coefficient is $c_1=\int e^{i\theta}\,d\mu=m$. For a continuous cost $f$ the roof is the least value of $\int f\,d\mu$ among these laws.

:::

::: proof

::: {.step #s1}

The distance from the centre determines the rank.

::: pf

In [H1]{.usehyp} put $z=\rho_{00}-\rho_{11}$ and $x=2\rho_{01}$. Then
$$
\rho=\frac12\begin{pmatrix}1+z&x\\x&1-z\end{pmatrix},
\qquad \operatorname{spec}(\rho)=\left\{\frac{1+|m|}{2},\frac{1-|m|}{2}\right\}.
$$
Positivity gives the disc, and rank one gives its rim. The outer product of the stated vector gives $z=\cos\theta$, $x=\sin\theta$. After a full turn the vector changes sign and its projector returns to itself.

:::
:::

::: {.step #s2}

Averaging the two matrix entries averages the point $w$.

::: pf

The mean matrix has coordinates $\int\cos\theta\,d\mu$ and $\int\sin\theta\,d\mu$. Every point $m=s e^{i\alpha}$ with $0\le s\le1$ occurs. Put masses $(1+s)/2$ and $(1-s)/2$ at $\pm e^{i\alpha}$ respectively. At $s=1$, the identity $\int|w-m|^2\,d\mu=1-|m|^2$ forces the unique ray law $\delta_m$. In moment coordinates this disc is also the first case of [rb-toeplitz]{.node}, Statement 2.

:::
:::

::: {.step .qed}

::: pf

Step $\langle1\rangle2$ identifies exactly the feasible laws. Their mean cost has a minimum for continuous $f$ by the compact graph-hull argument of [rf-duality]{.node}, Statement 1(a,c), applied to the circle graph $(\cos\theta,\sin\theta,f(\theta))$.

:::
:::
:::

## A measurement for each preparation

At $I/2$ two opposite rim points balance with equal weights. They are orthogonal rays, so an ordinary two-outcome measurement on one half of a Bell pair prepares them on the other half. Three equally spaced points also balance. Each now has weight $1/3$, and the three measurement effects are $2P(\theta_i)/3$. Both examples follow from the same rule.

::: {.hyp #H2}

Work on $V=\operatorname{supp}\rho$, the span of the positive-eigenvalue directions. Inverse powers act only there. The labels have probability law $q$, and each label has an assigned prepared ray $P$. A real rank-one measurement assigns positive real symmetric effects to events, with total $I_V$ and rank-one density relative to its trace measure. For discrete labels this says that each nonzero effect has rank one and all effects sum to $I_V$.

:::

::: {.statement title="2. The effect for an event"}

For fixed labels the real ensembles of $\rho$ and real rank-one measurements on its purifying partner determine each other, up to changes on null sets. For every event $B$ the effect $M(B)$ and the unnormalised state it prepares obey
$$
\sqrt\rho\, M(B)\sqrt\rho=\int_B P\,dq .
$$
For an atom of weight $w_i>0$ the effect is $M_i=w_i\rho^{-1/2}P_i\rho^{-1/2}$. Conversely $w_i=\operatorname{Tr}(\rho M_i)$ and $P_i=\sqrt\rho M_i\sqrt\rho/w_i$.

:::

::: proof

::: {.step #p2-s1}

The event state specifies a measurement on the support.

::: pf

All the prepared rays belong to $V$ almost surely. Indeed, their squared projection onto $\ker\rho$ has mean zero. Conjugating the event integral by $\rho^{-1/2}$ gives positive, countably additive effects of total $I_V$ and rank-one density, since each $P$ has rank one on $V$. This also fixes the effects uniquely.

:::
:::

::: {.step #p2-s2}

Measuring those effects gives the stated ensemble.

::: pf

Use the purification $\sum_a\sqrt{s_a}\,e_a\otimes e_a$ in a real eigenbasis $\rho e_a=s_a e_a$. By [fd-ensembles]{.node}, Statement 1, measuring the transposed effect on the second system gives the event state on the left. Here $M(B)^T=M(B)$. For any such measurement the event state's trace gives $q(B)$. Writing $dM=Q\,ds$ with $s(B)=\operatorname{Tr}M(B)$ gives $dq=\operatorname{Tr}(\rho Q)\,ds$ and the real ray $P=\sqrt\rho Q\sqrt\rho/\operatorname{Tr}(\rho Q)$. The denominator is positive on $V$.

:::
:::

::: {.step .qed}

::: pf

The two constructions invert each other on each event. Reporting only the prepared ray combines labels that prepare the same ray. For a law whose label already is the ray, its corresponding measurement prepares the ray named by each label almost surely ([fd-ensembles]{.node}, Statement 1).

:::
:::
:::

At the centre the formula becomes $M_i=2w_iP(\theta_i)$. Thus $\sum_i M_i=I$ says precisely $\sum_iw_i=1$ and $\sum_iw_i e^{i\theta_i}=0$. A continuous example is the uniform circle law, with $M(B)=2\int_B P(\theta)\,d\theta/(2\pi)$. Away from the centre take $\rho=\operatorname{diag}(t,1-t)$, $0<t<1$. Measuring the partner in the basis $(|0\rangle\pm|1\rangle)/\sqrt2$ gives the two vectors $\sqrt t\,|0\rangle\pm\sqrt{1-t}\,|1\rangle$ with equal weights. Their midpoint is at $z=2t-1$.

**Closest prior result.** Halvorson's Theorem 1, equation (6), gives remote preparation for arbitrary outcome events. Statement 2 is the real two-dimensional case of the explicit inverse in [fd-ensembles]{.node}, Statement 1. [Remote preparation of arbitrary ensembles](https://arxiv.org/abs/quant-ph/0310001)

::: check

**Numerical check.** Direct measurements on the purification reproduce the labelled event states for random mixtures, a split pure ray and an integrated semicircle. The inverse check starts from measurements, including a nearly pure input. The largest entrywise residual was $1.513\times10^{-13}$ (tolerance $2\times10^{-10}$). The script is `test/rebit/rb-setup/check.py`. Parameters and results are in `runs/rebit/rb-setup/check.json`.

:::

## What the qubit adds

A complex qubit has a third coordinate $y=\operatorname{Tr}(Y\rho)$. Its pure states form a sphere. A real mean requires $\int y=0$, so a conjugate pair of rays off the real circle can also prepare it. The event identity still applies, with the transpose in the purification basis.

## Is this the natural form?

For the cost problem the marked circle already contains all that is needed. Retaining the labels answers a different experimental question. It specifies which measurement prepares a given ray on each outcome, even when two outcomes prepare the same ray.
