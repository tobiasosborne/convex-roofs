---
id: fx-alpha
title: A sample node with a $\roof_f$ in its title
status: accepted
depends: "[fx-beta]{.node}, [fx-absent]{.node} and the entry [roof]{.dict ref=\"roof\"}"
macros:
  '\src': '\mathrm{src}'
---

A preparation of $\rho$ is cheapest when the following square says so.

::: {.hyp #H1}
$\rho$ is a density matrix of finite rank $r\ge1$ and $V=\supp\rho$.
:::

::: {.hyp #H2}
$f$ is continuous on the rays of $V$; $\src(f)$ is defined.
:::

::: {.statement title="Graph, witnesses and optimal laws of $f$"}
Under [H1--H2]{.usehyp},
$$
\roof_f(\rho)=\max_W\{\Tr(W\rho)+e(W)\}
$$ {#eq-witness}
and the maximum is attained. See @eq-witness and @eq-two.
:::

::: proof
::: {.step #s1}
The set is compact.

::: pf
By [H1]{.usehyp} and
$$
\begin{align}
a &= b \label{eq-two}\\
c &= d \nonumber\\
e &= f
\end{align}
$$
it is closed.
:::

::: {.step #s1-1}
A child step, citing @s1.
:::

::: {.step .qed}
::: pf
Immediate from @s1-1.
:::
:::
:::

::: {.step #s2}
The second claim, with @eq-missing unresolved.
:::

::: {.step .qed}
::: pf
By @s1 and @s2.
:::
:::
:::

::: remark
A remark with $x^2$.
:::

::: check
The numbers agree.
:::
