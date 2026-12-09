---
title: "A native document: the format on one page"
subtitle: "Test fixture of the typesetting pipeline, written in the house Markdown"
pagetitle: "Native format fixture"
date: "2026-12-09"
macros:
  "\\Rf": "R_{#1}"
---

This document is written natively in the house Markdown (`print/FORMAT.md`); no `.tex` file is
behind it. It exercises every element the rebit documents need. Its mathematics is a test
pattern, not a result: nothing here is claimed beyond what is proved on the page.

## Sections and statements {#sec-states}

A state of a rebit is $\rho = (I + zZ + xX)/2$ with Bloch number $m = z + ix$ and $|m| \le 1$. Its
pure states are $P(\theta) = (I + \cos\theta\,Z + \sin\theta\,X)/2$, so $m = e^{i\theta}$ lies on the
circle. A probability measure $\mu$ on the circle has coefficients
$$
c_\ell = \int e^{i\ell\theta}\,d\mu(\theta),
$$ {#eq-coeff}
and its mean is $\rho$ exactly when $c_1 = m$. The conjugate is written $\overline{c_\ell} = c_{-\ell}$.

::: {.hyp #H1}
$f$ is a continuous real function on the circle.
:::

::: {.statement #st-mean title="The mean of a measure"}
Under [H1]{.usehyp}, for every probability measure $\mu$ on the circle, the state
$\int P(\theta)\,d\mu(\theta)$ has Bloch number $c_1$, the first coefficient @eq-coeff.
:::

::: proof
::: {.step #s1}
The map $\theta \mapsto P(\theta)$ is affine in $(\cos\theta, \sin\theta)$.

::: pf
By the definition of $P(\theta)$.
:::
:::

::: {.step #s2}
Integrating, $\int P\,d\mu = (I + \operatorname{Re}c_1\,Z + \operatorname{Im}c_1\,X)/2$.

::: pf
Linearity of the integral, with $\int\cos\theta\,d\mu = \operatorname{Re}c_1$ and
$\int\sin\theta\,d\mu = \operatorname{Im}c_1$.

::: {.step #s2-1}
The two integrals exist.

::: pf
$\mu$ is a probability measure and the integrands are bounded by $1$.
:::
:::

::: {.step .qed}
::: pf
Step [-@s2-1] and linearity.
:::
:::
:::
:::

::: {.step .qed}
::: pf
By steps [-@s1] and [-@s2], the Bloch number is $\operatorname{Re}c_1 + i\operatorname{Im}c_1 = c_1$.
:::
:::
:::

::: remark
The roof of a cost $f$ is $\Rf{f}(m) = \min\{\int f\,d\mu : c_1 = m\}$; see @sec-pictures.
:::

## Displays, a table and pictures {#sec-pictures}

A display that runs a little wider than the measure goes into the outer margin:
$$
\mathbb{T}_3(c) = \begin{pmatrix} c_0 & c_{-1} & c_{-2} & c_{-3} \\ c_1 & c_0 & c_{-1} & c_{-2} \\ c_2 & c_1 & c_0 & c_{-1} \\ c_3 & c_2 & c_1 & c_0 \end{pmatrix} \succeq 0 \quad\text{and}\quad \sum_{\ell=-3}^{3} \hat f_\ell\, c_\ell \;=\; \int f\,d\mu \quad\text{for every } \mu \text{ with these } c_\ell .
$$ {#eq-wide}
Display @eq-wide has number [-@eq-wide]; a multi-line display numbers each line:
$$
\begin{align}
\hat f_\ell &= \frac{1}{2\pi}\int_0^{2\pi} f(\theta)\,e^{-i\ell\theta}\,d\theta, \label{eq-fhat}\\
\|f\|_\infty &= \max_\theta |f(\theta)|. \label{eq-sup}
\end{align}
$$

| cost $f$ | degree | $\|f\|_\infty$ | note |
|---|---|---|---|
| $\cos^2\theta$ | 2 | 1 | a cell with a pipe: `a|b` and a\|b |
| $\cos 3\theta$ | 3 | 1 | Fig. [-@fig-cost] |
| $h_2((1+\cos\theta)/2)$ | — | $\log 2$ | not a polynomial |

The cost $\cos 3\theta$ is drawn in @fig-cost, and a chord of the disc in @fig-chord.

![The cost $f(\theta) = \cos 3\theta$ over one turn of the circle. The line is the formula itself,
sampled at 721 points; the hairline is $f = 0$.](figures/cost.svg){#fig-cost}

![The disc of rebit states: a state $m$ (dot) on the chord between two pure states (vermilion),
at angles $0.4$ and $2.7$; $m$ divides the chord in the ratio $0.45 : 0.55$.](figures/chord.svg){#fig-chord}

::: check
**Check.** The fixture builds with no warning (`bin/roofs-pdf native-fixture`), its single file
passes `print/check/single.mjs`, and every formula of this source reaches the HTML
(`print/check/fidelity.py --doc native-fixture`).
:::
