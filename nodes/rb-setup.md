---
id: "rb-setup"
title: "States in a disc, pure states on a circle"
status: "accepted"
status_note: "Round 1 accepted by Muse. Review responses below."
depends: "[fd-ensembles]{.node}, Statement 1. [rf-duality]{.node}, Statement 1. [rb-toeplitz]{.node}, Statement 2. Dictionary entries on the rebit, measurements and purification."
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

For continuous $f$ the circle graph $(\cos\theta,\sin\theta,f(\theta))$ is compact. Its convex hull is compact and consists exactly of the averages of graph points over circle laws, by the finite-dimensional argument in steps $\langle1\rangle2$–$\langle1\rangle3$ of the proof of [rf-duality]{.node}, Statement 1. The two rim points in step $\langle1\rangle2$ above give a real ensemble at every $m$. The vertical slice of the hull over $m$ is therefore nonempty and compact, so its lowest height is attained and is the least mean cost.

:::
:::
:::

## A measurement for each preparation

At $I/2$ two opposite rim points balance with equal weights. They are orthogonal rays, so an ordinary two-outcome measurement on one half of a Bell pair prepares them on the other half. Three equally spaced points also balance. Each now has weight $1/3$, and the three measurement effects are $2P(\theta_i)/3$. Both examples follow from the same rule.

::: {.hyp #H2}

Work on $V=\operatorname{supp}\rho$, the span of the positive-eigenvalue directions. Inverse powers act only there. The partner is a copy of $V$ with the same real orthonormal eigenbasis $\rho e_a=s_a e_a$. Use the purification $\sum_a\sqrt{s_a}\,e_a\otimes e_a$. The labels have probability law $q$, and each label has an assigned prepared ray $P$. A real rank-one measurement assigns positive real symmetric effects $M(B)$ to events, with total $I_V$. Its density relative to the trace measure $s(B)=\operatorname{Tr}M(B)$ is the matrix of ratios of the effect's entries to the trace mass on small events. It has rank one $s$-almost everywhere. For discrete labels this says that each nonzero effect has rank one and all effects sum to $I_V$.

:::

::: {.statement title="2. The effect for an event"}

Under [H2]{.usehyp}, for fixed labels the real ensembles of $\rho$ and real rank-one measurements on its purifying partner determine each other, up to changes on null sets. For every event $B$ the effect $M(B)$ and the unnormalised state it prepares obey
$$
\boxed{\sqrt\rho\, M(B)\sqrt\rho=\int_B P\,dq}.
$$
For an atom of weight $p_i>0$ the effect is $M_i=p_i\rho^{-1/2}P_i\rho^{-1/2}$. Conversely $p_i=\operatorname{Tr}(\rho M_i)$ and $P_i=\sqrt\rho M_i\sqrt\rho/p_i$.

:::

::: proof

::: {.step #p2-s1}

The event state specifies a measurement on the support.

::: pf

All the prepared rays belong to $V$ almost surely. Indeed, their squared projection onto $\ker\rho$ has mean zero. In the real basis of [H2]{.usehyp}, $\rho^{-1/2}P\rho^{-1/2}$ is real symmetric, positive and rank one. Integrating it over each event gives countably additive real effects of total $I_V$. Dividing this matrix by its positive trace gives the rank-one density relative to the trace measure. The event identity fixes the effects uniquely.

:::
:::

::: {.step #p2-s2}

Measuring those effects gives the stated ensemble.

::: pf

For the purification of [H2]{.usehyp}, measuring $M(B)$ on the partner gives the event state $\sqrt\rho M(B)^T\sqrt\rho$ by [fd-ensembles]{.node}, Statement 1. The change to the chosen real eigenbasis is orthogonal and preserves symmetry, so $M(B)^T=M(B)$ there.

Write $dM=Q\,ds$. Since the effect entries are real and the two transposed entries give the same mass on every event, their densities can be chosen real and symmetric. Thus $Q$ is a real rank-one projector $s$-almost everywhere, with trace one by the definition of $s$. The event state's trace gives $dq=\operatorname{Tr}(\rho Q)\,ds$. On $V$, $\rho\ge\lambda_{\min}I_V$, so $\operatorname{Tr}(\rho Q)\ge\lambda_{\min}>0$ and $q$ and $s$ have the same null sets. Dividing $\sqrt\rho Q\sqrt\rho$ by this trace gives a real positive matrix of rank one and trace one, the prepared ray $P$.

:::
:::

::: {.step .qed}

::: pf

The two constructions invert each other on each event. Reporting only the prepared ray combines labels that prepare the same ray. For a law whose label already is the ray, its corresponding measurement prepares the ray named by each label almost surely ([fd-ensembles]{.node}, Statement 1).

:::
:::
:::

At the centre the formula becomes $M_i=2p_iP(\theta_i)$. Thus $\sum_i M_i=I$ says precisely $\sum_ip_i=1$ and $\sum_ip_i e^{i\theta_i}=0$. A continuous example is the uniform circle law, with $M(B)=2\int_B P(\theta)\,d\theta/(2\pi)$. Away from the centre take $\rho=\operatorname{diag}(t,1-t)$, $0<t<1$. Measuring the partner in the basis $(|0\rangle\pm|1\rangle)/\sqrt2$ gives the two vectors $\sqrt t\,|0\rangle\pm\sqrt{1-t}\,|1\rangle$ with equal weights. Their midpoint is at $z=2t-1$.

**Closest prior result.** Halvorson's Theorem 1, equation (6), gives remote preparation for arbitrary outcome events (local copy at `refs/halvorson-2003-remote-preparation-ensembles-quant-ph-0310001/paper.pdf`). After his Eq. (2) he considers "all measures with barycenter $\rho$, and not just those with finite support". Shirokov, "On properties of the space of quantum states and their application to the construction of entanglement monotones", *Izv. Math.* **74**, 849–882 (2010), arXiv:0804.1515, Eq. (10), defines the roof as the infimum over probability measures supported by pure states with barycentre $\rho$, which is the roof of Statement 1 on the circle (local copy `refs/shirokov-2008-space-of-quantum-states-0804.1515`). Statement 2 is the real two-dimensional case of the explicit inverse in [fd-ensembles]{.node}, Statement 1. [Remote preparation of arbitrary ensembles](https://arxiv.org/abs/quant-ph/0310001)

::: check

**Numerical check.** Direct measurements on the purification reproduce the labelled event states for random mixtures, a split pure ray and an integrated semicircle. The inverse check starts from measurements, including a nearly pure input. The largest entrywise residual was $1.513\times10^{-13}$ (tolerance $2\times10^{-10}$). The script is `test/rebit/rb-setup/check.py`. Parameters and results are in `runs/rebit/rb-setup/check.json`.

:::

## What the qubit adds

A complex qubit has a third coordinate $y=\operatorname{Tr}(Y\rho)$. Its pure states form a sphere. A real mean requires $\int y=0$, so a conjugate pair of rays off the real circle can also prepare it. The event identity still applies, with the transpose in the purification basis.

## Is this the natural form?

For the cost problem the marked circle already contains all that is needed. Retaining the labels answers a different experimental question. It specifies which measurement prepares a given ray on each outcome, even when two outcomes prepare the same ray.

## Review r1: responses

1. Statement 1 now identifies the compact hull of the circle graph and the real ensemble in each vertical slice. Its lowest point gives attainment.
2. Statement 2 now checks reality in both directions. The effect density is real symmetric, transposition fixes each effect in the purification basis, and the positive lower bound on the outcome density gives the same null sets for both measures.
3. The dependencies now include [rb-toeplitz]{.node}, Statement 2. Hypothesis [H2]{.usehyp} specifies the partner and its real eigenbasis, and Statement 2 invokes it and boxes the event identity.
4. Hypothesis [H2]{.usehyp} explains the measurement density entry by entry in terms of trace mass.
5. Atom weights are $p_i$ throughout, leaving $w$ for a rim point.
6. The citation to Halvorson's Theorem 1, equation (6), now identifies the local copy.
