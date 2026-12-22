---
id: "bk-density"
title: "The entanglement cost sees only the density"
status: "draft"
depends: "[bk-onepure]{.node}, Statement 2 (for the upper bound in Statement 4 only) and Statement 6 (for the circle only). [rb-formation]{.node}, Statements 1 and 4 (for the circle only). [rf-duality]{.node}, Statement 1(c) (finite optimal preparations)."
source: "nodes/bk-density.md"
---

Alice and Bob want many copies of a mixed state $\rho$. Suppose the customer checks only one pair at a time, or only the average over the pairs. Then they may deliver any state of $n$ pairs whose average one-pair state is $\rho$, with any correlations between the pairs. In the limit of many copies this freedom saves nothing.

**Status and credit.** The inequality is in print, in five preprints of 15 to 17 December 2026, none of them refereed: L. Schmitt (arXiv:2612.24962, Theorem 1.1), G. Mazzola, R. Renner and D. Sutter (arXiv:2612.25104, Theorems 2.2 and 3.1, Corollary 3.5), N. Wyderka, R. Brinster, H. Kampermann, D. Bruß and T. V. Kondra (arXiv:2612.27106, Theorem 1 and Corollary 4), M. Parentin and R. Ganardi (arXiv:2612.27193, Corollary S3.17), and L. Lami, Y. Li, B. Regula, X. Wang and C. Zhu (arXiv:2612.29274, Theorem 1). Statements 2 and 3 below and their proof are Schmitt's. The argument goes back to Pomeransky (quant-ph/0305056, Section IV), who proves the implication of Statement 3a for $E_F$ in place of $E_C$. The step to $E_C$ and the regrouping are Schmitt's Lemma 1.2 and Theorem 1.1. The cyclic regrouping of $n$ pairs is also in Corollary S3.17 of Parentin and Ganardi and in Corollary 4 of Wyderka and others. We write it for $n$ pairs, with the constant explicit, and we checked every step. Statement 4, with *one pure* state on one side and the greatest function on the other, is a short corollary that we did not find in print. Statement 5 lists the properties of a cost that the same proof needs.

## The setting

::: {.hyp #H1}

A *pair* is a space $A\otimes B$ of finite dimension. Alice holds all the $A$s and Bob all the $B$s. Different pairs may have different spaces. For pairs $A_k\otimes B_k$ put $d=\min(\max_k\dim A_k,\max_k\dim B_k)$. For a pure state $\chi$ of some pairs $E(\chi)$ is the entropy of Alice's reduced state. Logarithms have base two, $S(\tau)=-\operatorname{tr}\tau\log\tau$ is the entropy of a density matrix, with $0\log0=0$, and $h(x)=-x\log x-(1-x)\log(1-x)$.

For a mixed state $\omega$ of some pairs $E_F(\omega)$ is the least mean $\sum_ip_iE(\psi_i)$ over all mixtures $\omega=\sum_ip_i|\psi_i\rangle\langle\psi_i|$ of pure states, and
$$
 E_C(\omega)=\lim_{N\to\infty}\frac1N E_F(\omega^{\otimes N})=\inf_N\frac1NE_F(\omega^{\otimes N}).
$$ {#eq-bk-density-cost}

For a state $\omega$ of $n$ pairs, $\omega_k$ is the state of pair $k$ alone. If the pairs have the same spaces, the *density* of $\omega$ is $\bar\omega=\frac1n\sum_k\omega_k$.

:::

The limit in @eq-bk-density-cost exists and is the infimum, because $N\mapsto E_F(\omega^{\otimes N})$ is subadditive. By Hayden, Horodecki and Terhal (quant-ph/0008134, Theorem 1) $E_C$ is the number of Bell pairs per copy needed to prepare many copies of $\omega$ with local operations and classical messages, with an error that vanishes in the limit. We use only the formula.

::: {.statement title="1. Three facts about the cost"}

Under [H1]{.usehyp}, for states $\omega,\omega'$:

(a) $E_C(\omega^{\otimes m})=m\,E_C(\omega)$. If $\chi$ is pure, $E_C(\chi)=E(\chi)$. Permuting the pairs, or calling several pairs one pair, does not change $E_C$.

(b) $E_C$ is convex.

(c) $E_C(\omega\otimes\omega')\le E_C(\omega)+E_C(\omega')$.

:::

::: proof

::: {.step #s1}

(a) and (c) hold.

::: pf

The limit along multiples of $m$ gives the first claim. A pure state has only one preparation, itself, and $E(\chi^{\otimes N})=N\,E(\chi)$. The entanglement depends only on what Alice holds and what Bob holds. For (c) multiply preparations of $\omega^{\otimes N}$ and $\omega'^{\otimes N}$, divide by $N$ and let $N\to\infty$.

:::
:::

::: {.step #s2}

(b) holds.

::: pf

Let $\omega''=p\,\omega+(1-p)\,\omega'$, $a_k=E_F(\omega^{\otimes k})$, $b_k=E_F(\omega'^{\otimes k})$, $a_0=b_0=0$. Expand $\omega''^{\otimes N}$ into the $2^N$ products of factors $\omega$ and $\omega'$. $E_F$ is convex and subadditive, so $E_F(\omega''^{\otimes N})\le\mathbb E\,(a_K+b_{N-K})$ with $K$ binomial of mean $pN$. Let $\delta>0$. By @eq-bk-density-cost there is a number $C$ with $a_k\le k(E_C(\omega)+\delta)+C$ and $b_k\le k(E_C(\omega')+\delta)+C$ for all $k\ge0$. Hence $E_F(\omega''^{\otimes N})\le N\,[p\,E_C(\omega)+(1-p)\,E_C(\omega')+\delta]+2C$. Divide by $N$, let $N\to\infty$, then $\delta\to0$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ and $\langle1\rangle2$.

:::
:::
:::

## A step in the opposite direction costs only second order

Let $\omega$ be a state of $n$ pairs and $R$ the product of its one-pair states. The state $\sigma_t=R-t(\omega-R)$ lies on the line through $\omega$ and $R$, beyond $R$. It differs from $R$ to first order in $t$, but every single pair is in the same state in both. The next statement says that then the cost exceeds the sum of the one-pair costs only to second order, up to a logarithm.

::: {.statement title="2. The second-order bound"}

Assume [H1]{.usehyp}. Let $\omega$ be a state of $n$ pairs with one-pair states $\rho_1,\dots,\rho_n$. Put $R=\rho_1\otimes\cdots\otimes\rho_n$, $\Delta=\omega-R$ and
$$
 c=\operatorname{tr}\bigl(\Delta R^{-1}\Delta R^{-2}\bigr),\qquad \sigma_t=R-t\Delta ,
$$ {#eq-bk-density-c}
with inverses on the support of $R$, which contains the support of $\omega$. Let $t>0$ and $\varepsilon=ct^2\le\frac12$. Then $\sigma_t$ is a state, and for every $N\ge1$
$$
 E_F(\sigma_t^{\otimes N})\le\sum_{k=1}^nE_F(\rho_k^{\otimes N})+nN\bigl(h(\varepsilon)+2\varepsilon\log d\bigr).
$$ {#eq-bk-density-second}
Dividing by $N$, $E_C(\sigma_t)\le\sum_kE_C(\rho_k)+n\bigl(h(ct^2)+2ct^2\log d\bigr)$.

:::

::: proof

::: {.step #p2-s1}

There is a state $\hat\sigma$ of the $n$ pairs and of $n$ reference systems $Q_1,\dots,Q_n$ such that the pairs alone are in the state $\sigma_t$, and pair $k$ with $Q_k$ is in the state
$$
 (1-\varepsilon)\,|\varphi_k\rangle\langle\varphi_k|+\varepsilon\,\rho_k\otimes\rho_k',
$$ {#eq-bk-density-column}
where $\varphi_k$ is a purification of $\rho_k$ on pair $k$ and $Q_k$, and $\rho_k'$ is its state on $Q_k$.

::: {.step #p2-s1-1}

Notation. $V_k$ is the support of $\rho_k$, with an orthonormal eigenbasis $|i\rangle$ and eigenvalues $r_i>0$. $Q_k$ is a copy of $V_k$, and $\varphi_k=\sum_i\sqrt{r_i}\,|i\rangle|i\rangle$. Put $\varphi=\varphi_1\otimes\cdots\otimes\varphi_n$, $W=\bigotimes_k(\rho_k\otimes\rho_k')$ and $v=(\Delta R^{-1}\otimes1)\varphi$. All operators live on $\bigotimes_kV_k$ and its reference copy, where $R$ and $W$ are invertible.

::: pf

If $P_k$ projects on $V_k$ then $\operatorname{tr}\omega P_k=\operatorname{tr}\rho_kP_k=1$ for every $k$, so $\omega$ lives on $\bigotimes_kV_k$. So does $\Delta$.

:::
:::

::: {.step #p2-s1-2}

$|v\rangle\langle v|\le c\,W$, with $c$ from @eq-bk-density-c.

::: pf

By the Cauchy–Schwarz inequality $|\langle y|v\rangle|^2=|\langle W^{1/2}y|W^{-1/2}v\rangle|^2\le\langle y|W|y\rangle\,\langle v|W^{-1}|v\rangle$. Let $R'=\bigotimes_k\rho'_k$, so that $W=R\otimes R'$. In the chosen bases $(1\otimes R'^{-1})\varphi=(R^{-1}\otimes1)\varphi$. Hence $W^{-1}v=(R^{-1}\Delta R^{-1}\otimes R'^{-1})\varphi=(R^{-1}\Delta R^{-2}\otimes1)\varphi$ and $\langle v|W^{-1}|v\rangle=\operatorname{tr}\bigl(R\,R^{-1}\Delta\,R^{-1}\Delta R^{-2}\bigr)=c$.

:::
:::

::: {.step #p2-s1-3}

Put
$$
 \hat\sigma=(1-\varepsilon)|\varphi\rangle\langle\varphi|-\frac t2\bigl(|v\rangle\langle\varphi|+|\varphi\rangle\langle v|\bigr)+\varepsilon W .
$$ {#eq-bk-density-extension}
Then $\hat\sigma\ge0$.

::: pf

From $(|\varphi\rangle-t|v\rangle)(\langle\varphi|-t\langle v|)\ge0$ we get $t(|v\rangle\langle\varphi|+|\varphi\rangle\langle v|)\le|\varphi\rangle\langle\varphi|+t^2|v\rangle\langle v|$. With step $\langle2\rangle2$ the subtracted term is at most $\frac12|\varphi\rangle\langle\varphi|+\frac12ct^2W$. So $\hat\sigma\ge(\frac12-\varepsilon)|\varphi\rangle\langle\varphi|+\frac12\varepsilon W\ge0$.

:::
:::

::: {.step #p2-s1-4}

The pairs alone are in the state $\sigma_t$, and the trace is one.

::: pf

Tracing out all $Q_k$ turns $|\varphi\rangle\langle\varphi|$ into $R$, $W$ into $R$, and $|v\rangle\langle\varphi|=(\Delta R^{-1}\otimes1)|\varphi\rangle\langle\varphi|$ into $\Delta R^{-1}R=\Delta$. The sum is $(1-\varepsilon)R-t\Delta+\varepsilon R=\sigma_t$. Its trace is one since $\operatorname{tr}\Delta=0$. In particular $\sigma_t\ge0$.

:::
:::

::: {.step #p2-s1-5}

Pair $k$ with $Q_k$ is in the state @eq-bk-density-column.

::: pf

The first and the last term of @eq-bk-density-extension are products and give the two terms of @eq-bk-density-column. The middle term gives zero: tracing $|v\rangle\langle\varphi|$ over the $Q_j$ with $j\ne k$ leaves $\Delta R^{-1}\bigl(|\varphi_k\rangle\langle\varphi_k|\otimes\bigotimes_{j\ne k}\rho_j\bigr)=\Delta\,\bigl(\rho_k^{-1}|\varphi_k\rangle\langle\varphi_k|\otimes1\bigr)$, and tracing over the pairs $j\ne k$ then puts the one-pair matrix $\omega_k-\rho_k=0$ in the place of $\Delta$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle2\rangle3$ to $\langle2\rangle5$.

:::
:::
:::

::: {.step #p2-s2}

Let $\{(p^k_x,\psi^k_x)\}_x$ be an optimal preparation of $\rho_k^{\otimes N}$. There is a measurement $M^k$ on $Q_k^{\otimes N}$ that finds $x$ with probability $p^k_x$ in the state $\varphi_k^{\otimes N}$ and then leaves the $N$ pairs in the state $\psi^k_x$.

::: pf

$\varphi_k^{\otimes N}$ purifies $\rho_k^{\otimes N}$, and every preparation of a state is obtained by a measurement on its purifying system (Schrödinger; Hughston, Jozsa and Wootters). A measurement is a set of positive matrices $M_x$ with sum $1$. Here $M_x$ is the transpose of $p^k_x\,\tau^{-1/2}|\psi^k_x\rangle\langle\psi^k_x|\tau^{-1/2}$ with $\tau=\rho_k^{\otimes N}$. The pairs are left in the state $\tau^{1/2}M_x^T\tau^{1/2}=p^k_x|\psi^k_x\rangle\langle\psi^k_x|$, not normalised. A finite optimal preparation exists because the entanglement is continuous ([rf-duality]{.node}, Statement 1(c)).

:::
:::

::: {.step #p2-s3}

Take $N$ copies of $\hat\sigma$ and measure $M^1,\dots,M^n$, each on the $N$ copies of its own reference. Let $x=(x_1,\dots,x_n)$ be the outcomes, $q_x$ their probabilities and $\theta_x$ the state of the $nN$ pairs given $x$. Write $A_k^N$ for Alice's part of the $N$ copies of pair $k$. Then
$$
 E_F(\sigma_t^{\otimes N})\le\sum_xq_x\,S(A_1^N\cdots A_n^N)_{\theta_x}\le\sum_k\sum_xq_x\,S(A_k^N)_{\theta_x}.
$$ {#eq-bk-density-columns}

::: pf

By step $\langle1\rangle1$ $\sum_xq_x\theta_x=\sigma_t^{\otimes N}$. Split every $\theta_x$ into pure states. This prepares $\sigma_t^{\otimes N}$, and by concavity of the entropy the mean entropy of Alice's part does not exceed its entropy in $\theta_x$. The second inequality is subadditivity of the entropy.

:::
:::

::: {.step #p2-s4}

For each $k$ let $\theta^k_y$ be the state of the $N$ copies of pair $k$ when only $M^k$ is measured, with outcome $y$. Then $\sum_xq_x\,S(A_k^N)_{\theta_x}\le\sum_yp^k_y\,S(A_k^N)_{\theta^k_y}$, and $\theta^k_y$ is obtained from $\psi^k_y$ by replacing each of the $N$ pairs, independently with probability $\varepsilon$, by a fresh pair in the state $\rho_k$.

::: pf

Forgetting the outcomes of the other measurements mixes the states $\theta_x$ with $x_k=y$, and the entropy is concave. The $N$ copies of pair $k$ and $Q_k$ are in the $N$-th power of the state @eq-bk-density-column. This is $\varphi_k^{\otimes N}$ after the random replacement just described. The replacement does not touch $Q_k^{\otimes N}$, so it can be done after the measurement. By step $\langle1\rangle2$ the outcome $y$ then has probability $p^k_y$ and the state before the replacement is $\psi^k_y$.

:::
:::

::: {.step #p2-s5}

$S(A_k^N)_{\theta^k_y}\le E(\psi^k_y)+N\bigl(h(\varepsilon)+2\varepsilon\log\dim A_k\bigr)$.

::: pf

Do the replacements one copy after the other. One of them turns a state $\theta$ of the $N$ pairs into $(1-\varepsilon)\,\theta+\varepsilon\,\theta'$, where in $\theta'$ one pair is fresh. Let $A'$ be Alice's half of this pair and $A''$ the rest of $A_k^N$. The fresh pair is independent of the rest, so
$$
 S(A_k^N)_{\theta'}=S(A'')_\theta+S(A')_{\rho_k}\le S(A_k^N)_\theta+2\log\dim A_k ,
$$
by the inequality of Araki and Lieb, $S(A'')\le S(A''A')+S(A')$. Mixing two states with weights $1-\varepsilon$ and $\varepsilon$ adds at most $h(\varepsilon)$ to the mean of their entropies. So one replacement raises the entropy by at most $h(\varepsilon)+2\varepsilon\log\dim A_k$. There are $N$ of them, and the first state is $\psi^k_y$. (We took this order from the Lean track. A count of the replaced positions gives the same bound.)

:::
:::

::: {.step .qed}

::: pf

Insert $\langle1\rangle5$ and $\langle1\rangle4$ in @eq-bk-density-columns and use $\sum_yp^k_yE(\psi^k_y)=E_F(\rho_k^{\otimes N})$. This is @eq-bk-density-second with $\max_k\dim A_k$ in place of $d$. The entanglement of a pure state is also the entropy of Bob's part, so the same holds with $\max_k\dim B_k$. Take the smaller one. For the last claim divide by $N$ and let $N\to\infty$ at fixed $t$.

:::
:::
:::

## The theorem

::: {.statement title="3. Correlations do not lower the cost"}

Assume [H1]{.usehyp}. Let $\omega$ be a state of $n$ pairs with one-pair states $\rho_1,\dots,\rho_n$.

(a) If $E_C(\rho_1\otimes\cdots\otimes\rho_n)=\sum_kE_C(\rho_k)$, then $E_C(\omega)\ge\sum_kE_C(\rho_k)$.

(b) Always $E_C(\omega)\ge E_C(\rho_1\otimes\cdots\otimes\rho_n)$.

(c) If the pairs have the same spaces, $E_C(\omega)\ge n\,E_C(\bar\omega)$, with $\bar\omega$ the density.

:::

::: proof

::: {.step #p3-s1}

(a) holds.

::: pf

Let $s=\sum_kE_C(\rho_k)=E_C(R)$. If $\omega=R$ there is nothing to prove. Otherwise $c>0$. For small $t>0$ we have $R=\frac1{1+t}\sigma_t+\frac t{1+t}\omega$, so by convexity (Statement 1b) $(1+t)\,s\le E_C(\sigma_t)+t\,E_C(\omega)$. With Statement 2
$$
 E_C(\omega)\ge s-\frac nt\bigl(h(ct^2)+2ct^2\log d\bigr).
$$ {#eq-bk-density-limit}
As $t\to0$ the subtracted term tends to zero, because $h(y)\le y\log(e/y)$ makes it at most $n\,c\,t\,\bigl(\log\frac{e}{ct^2}+2\log d\bigr)$.

:::
:::

::: {.step #p3-s2}

(b) holds.

::: pf

Take $n$ copies of $\omega$ and call pair $k$ of copy $j$ the pair $(j,k)$. For $l=1,\dots,n$ let group $l$ consist of the pairs $(l+k,k)$, $k=1,\dots,n$, with $l+k$ read modulo $n$. Each group takes one pair from each copy, so it is in the state $R$, and each pair is in one group. The whole is a state $\Omega$ of $n$ groups. Count each group as one pair. By Statement 1a $E_C(\Omega)=n\,E_C(\omega)$, and $E_C(R^{\otimes n})=n\,E_C(R)$. The second equation is the hypothesis of (a) for the groups, so $n\,E_C(\omega)=E_C(\Omega)\ge n\,E_C(R)$.

:::
:::

::: {.step #p3-s3}

(c) holds.

::: pf

Permute the $n$ pairs of $\omega$ at random and forget the permutation. In the result $\omega'$ every pair is in the state $\bar\omega$. By Statement 1a and 1b $E_C(\omega')\le E_C(\omega)$. The hypothesis of (a) holds for $\omega'$, since $E_C(\bar\omega^{\otimes n})=n\,E_C(\bar\omega)$. So $E_C(\omega')\ge n\,E_C(\bar\omega)$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ to $\langle1\rangle3$.

:::
:::
:::

*The idea.* A convex function that drops from $R$ towards $\omega$ must rise, to first order, on the other side. But on the other side the state can be prepared pair by pair, by strategies made for the single pairs, because each pair together with its reference is changed only to second order. For equal pairs additivity is automatic. For different pairs one makes them equal by regrouping copies.

## One pure state

Let $E_*(\rho)=\inf E(\chi)/n$ over all $n$ and all pure states $\chi$ of $n$ pairs with density $\rho$. Let $G$ be a real function that is defined for the states of every pair of finite dimension. Several pairs count as one large pair, so $G$ is also defined for states of $n$ pairs. Call $G$ *extensive* if $G(\omega)\ge n\,G(\bar\omega)$ for every state $\omega$ of $n$ equal pairs.

::: {.statement title="4. The least pure state, the greatest function, the best observable"}

Assume [H1]{.usehyp} and let $\rho$ be a state of one pair.

(a) $E_*(\rho)=E_C(\rho)$, that is
$$
 E_C(\rho)=\inf\Bigl\{\tfrac1nE(\chi):\ n\ge1,\ \chi\text{ a pure state of }n\text{ pairs with density }\rho\Bigr\}.
$$ {#eq-bk-density-pure}
(b) $E_C$ is the greatest extensive function that is at most $E$ on pure states.

(c) Let $V$ be the support of $\rho$, and for a Hermitian matrix $H$ on $V$ let $H^{(k)}$ be $H$ acting on pair $k$. Then
$$
 E_C(\rho)=\max\Bigl\{\operatorname{tr}H\rho:\ \langle\chi|H^{(1)}+\dots+H^{(n)}|\chi\rangle\le E(\chi)\ \text{for all $n$ and all unit vectors }\chi\in V^{\otimes n}\Bigr\}.
$$ {#eq-bk-density-dual}

:::

::: proof

::: {.step #p4-s1}

$E_*\ge E_C$.

::: pf

If $\chi$ is pure with density $\rho$, Statement 1a and Statement 3c give $E(\chi)=E_C(\chi)\ge n\,E_C(\rho)$.

:::
:::

::: {.step #p4-s2}

$E_*\le E_C$.

::: pf

This is [bk-onepure]{.node}, Statement 2. In short: take an optimal finite preparation $(p_i,\chi_i)$ of $\rho^{\otimes m}$ and $\lfloor p_iL\rfloor$ blocks in the state $\chi_i$, for a large number $L$. The one-pair states of all these pairs add up to $mL\rho-D$, where $D\ge0$ lives on the support of $\rho$ and has an integer trace that stays bounded as $L\to\infty$. A bounded number of further pairs in pure states, with sum $D+r\rho$, $r$ the rank of $\rho$, makes the density exactly $\rho$. The product of everything is pure and has entanglement at most $L\,E_F(\rho^{\otimes m})$ plus a constant. So $E_*(\rho)\le\frac1mE_F(\rho^{\otimes m})$ for every $m$.

:::
:::

::: {.step #p4-s3}

$E_C$ is extensive and equals $E$ on pure states. If $G$ is extensive and $G\le E$ on pure states, then $G\le E_C$.

::: pf

The first sentence is Statements 3c and 1a. For the second let $\chi$ be pure with density $\rho$. Then $E(\chi)\ge G(\chi)\ge n\,G(\rho)$. Take the infimum over $\chi$ and use @eq-bk-density-pure.

:::
:::

::: {.step #p4-s4}

(c) holds.

::: pf

A vector $\chi$ of density $\sigma$ lies in $V^{\otimes n}$ if and only if $\sigma$ lives on $V$, because each one-pair state of $\chi$ is at most $n\sigma$. For such $\chi$ the mean of $H^{(1)}+\dots+H^{(n)}$ is $n\operatorname{tr}H\sigma$. So the condition on $H$ says that $\operatorname{tr}H\sigma\le E_*(\sigma)$ for all states $\sigma$ on $V$. By (a) the right side is $E_C(\sigma)$, and $\sigma=\rho$ gives "at least" in @eq-bk-density-dual. For "at most": $E_C$ is a finite convex function on the states on $V$ (Statement 1b), and $\rho$ is an interior point of this set, since it has full rank on $V$. So there is an affine function below $E_C$ that touches it at $\rho$, by the next paragraph. On states every affine function is of the form $\sigma\mapsto\operatorname{tr}H\sigma$, and this $H$ attains the maximum.

The supporting plane. Let $F$ be $E_C$ on the states on $V$, $0\le F\le M$, and let $\mathcal C$ be the closure of the convex set of points $(\sigma,u)$ with $u\ge F(\sigma)$. Let the ball of radius $a$ around $\rho$, in the space of Hermitian matrices on $V$ of trace one, consist of states. For $\sigma=\rho+sv$ with $|v|=1$ and $0<s<a$, the state $\rho$ is the mixture of $\sigma$ and $\rho-av$ with weights $\frac a{a+s}$ and $\frac s{a+s}$. Convexity gives $F(\sigma)\ge F(\rho)-sM/a$. So the points $(\rho,F(\rho)-\eta)$, $\eta>0$, are not in $\mathcal C$. Separate each of them from $\mathcal C$ by a plane, with a unit normal, and let $\eta\to0$ along a sequence for which the normals converge. The limit is a plane through $(\rho,F(\rho))$ with $\mathcal C$ on one side. Its normal has a nonnegative $u$ component, because $u$ is not bounded above in $\mathcal C$. The component is not zero, because then the plane would bound the states on one side of $\rho$, and $\rho$ is an interior point. So the plane is the graph of an affine function.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ to $\langle1\rangle4$.

:::
:::
:::

On the right of @eq-bk-density-pure there are no copies of $\rho$ and no mixture. In the definition of $E_C$ there are both. In particular $E_C(\rho)<E_F(\rho)$ if and only if some pure state of $n$ pairs with density $\rho$ has entanglement below $n\,E_F(\rho)$. The node [bk-onepure]{.node}, Statement 3, proves this by a different argument, which also holds at a fixed number of copies. The infimum in @eq-bk-density-pure is not always attained, see Statement 6. The number $n$ needed for a given accuracy is not controlled.

Part (c) is the analogue of the supporting plane of a roof. A one-pair observable whose sum lies below the entanglement for every number of pairs bounds the cost of every state on $V$. If $E_F$ is additive on the powers of $\rho$, the supporting form of $E_F$ is such an observable ([bk-onepure]{.node}, Statement 1).

## Which costs

The proof uses few properties of the entropy of Alice's part. They can be listed, and then the theorem holds for every cost that has them.

::: {.statement title="5. The same for other costs"}

Let $K$ be a finite-dimensional space. For every $n$ let $f_n\ge0$ be a function of the unit vectors of $K^{\otimes n}$, the cost of a pure state of $n$ systems. Suppose there are functions $h_n\ge0$ of the density matrices on $K^{\otimes n}$ with $h_n(|\psi\rangle\langle\psi|)=f_n(\psi)$ and with these properties. We leave out the index $n$.

(h1) $h$ is concave.

(h2) If $\omega_I,\omega_J$ are the states of two complementary sets of systems, $h(\omega)\le h(\omega_I)+h(\omega_J)$.

(h3) Let $\theta'$ arise from $\theta$ by replacing $m$ of the systems by fresh ones, independent of the rest and in any joint state. Then $h((1-\varepsilon)\theta+\varepsilon\theta')\le h(\theta)+\delta_m(\varepsilon)$. Here $\delta_m$ depends on $m$ but not on $n$ or $\theta$, and $\delta_m(\varepsilon)/\sqrt\varepsilon\to0$ as $\varepsilon\to0$.

(h4) $f(\psi\otimes\psi')=f(\psi)+f(\psi')$, permutations of the systems do not change $f$, and $f$ is bounded on one system.

A *block* of $m$ systems is $K^{\otimes m}$ with its given factors. On several blocks $h$ and $f$ are those of the underlying list of systems $K$. In Statements 3c and 4 the blocks have a common size. In Statement 4b, $G$ is a family of functions on the states of $K^{\otimes s}$, $s\ge1$, and it is extensive if $G(\omega)\ge n\,G(\bar\omega)$ for all $m,n\ge1$ and every state $\omega$ of $n$ blocks of size $m$, with $\bar\omega$ the average state of one block.

Let $R_f(\omega)$ be the infimum of the mean cost over the finite preparations of $\omega$, and $C_f(\omega)=\lim_N\frac1NR_f(\omega^{\otimes N})$. Then Statements 1, 3 and 4 hold with $f,R_f,C_f$ in the place of $E,E_F,E_C$. In particular
$$
 C_f(\rho)=\inf\Bigl\{\tfrac1nf(\chi):\ n\ge1,\ \chi\text{ a pure state of }n\text{ systems with density }\rho\Bigr\}.
$$ {#eq-bk-density-general}

:::

::: proof

::: {.step #p5-s1}

Statement 1 holds.

::: pf

Its proof uses only (h4), and that roofs are convex and, by (h4), subadditive on products.

:::
:::

::: {.step #p5-s2}

Statement 2 holds with $R_f(\sigma_t^{\otimes N})\le\sum_kR_f(\rho_k^{\otimes N})+nN\,\delta_1(\varepsilon)$. If every system is a group of $m$ systems $K$, it holds with $\delta_m$.

::: pf

Step $\langle1\rangle1$ of its proof does not mention the cost. In step $\langle1\rangle2$ take a finite preparation whose mean cost exceeds the infimum by at most a small number, which goes to zero at the end. In step $\langle1\rangle3$ the first inequality is (h1) and the second is (h2). Step $\langle1\rangle4$ is (h1). Step $\langle1\rangle5$ is (h3), used $N$ times.

:::
:::

::: {.step .qed}

::: pf

Take $N\to\infty$ at fixed $t$, then $t\to0$. In the proof of Statement 3a the subtracted term is now $\frac nt\delta_m(ct^2)$ for blocks of size $m$. It tends to zero as $t\to0$ by (h3). The regrouping in Statement 3b uses blocks of $n$ systems and only permutes the underlying systems. For the upper bound in Statement 4a fix $\eta>0$ and take a finite preparation of $\rho^{\otimes q}$ whose mean cost is at most $R_f(\rho^{\otimes q})+\eta$. The number of extra blocks stays bounded as $L\to\infty$, and each costs at most $m\sup f_1$. So the infimum is at most $\frac1q(R_f(\rho^{\otimes q})+\eta)$. Let $\eta\to0$ and take the infimum over $q$. The rest of the proofs uses only Statements 1 and 3. The argument for the supporting plane needs only a bounded convex function.

:::
:::
:::

*Sums of output entropies.* Let $\mathcal N_1,\dots,\mathcal N_J$ be channels from $K$ to matrices of sizes $d_1,\dots,d_J$, and $w_j\ge0$. Take $h(\omega)=\sum_jw_j\,S(\mathcal N_j^{\otimes n}(\omega))$. The four properties hold with $\delta_m(\varepsilon)=\sum_jw_j\bigl(h(\varepsilon)+2\varepsilon m\log d_j\bigr)$, where $h(\varepsilon)$ is the binary entropy, by the argument of Statement 2, step $\langle1\rangle5$, for each output. The channel $\operatorname{tr}_B$ gives the entanglement. Three parties with the cost $S(A)+S(B)+S(C)$ are covered. If $\mathcal N$ removes all off-diagonal matrix elements in a fixed basis, $f$ is the entropy of the squared amplitudes and $R_f$ is called the coherence of formation. For a single channel with the isometry $U$ into output and environment, $C_f(\rho)=E_C(U\rho U^\dagger)$, and Statement 5 follows from Statements 1, 3 and 4 on the range of $U$. For several channels we do not see such a reduction.

*Least entropies.* Measure every system in a basis of its own and let $h(\omega)$ be the least entropy of the outcomes over all choices of the $n$ bases. A minimum of concave functions is concave. (h2) and (h4) hold because the bases are chosen system by system, and (h3) holds with the bases that are best for $\theta$.

*Where it stops.* The logarithm of the rank of Alice's state satisfies (h1), (h2) and (h4), but not (h3). Replacing Alice's state $|0\rangle$ by $|1\rangle$ with probability $\varepsilon$ raises it by one bit for every $0<\varepsilon<1$. The cost of exact preparation charges the most expensive member of a preparation by this logarithm, per copy and in the limit of many copies. There the analogous statement fails (Ganardi, arXiv:2605.04879, Propositions 1 and 2 and Eq. (12)). An example is $\rho^*=\frac12(|\Phi\rangle\langle\Phi|+|22\rangle\langle22|)$ with $\Phi=(|00\rangle+|11\rangle)/\sqrt2$. If Alice and Bob project every pair on the levels $0,1$, a preparation of $\rho^{*\otimes n}$ becomes one of $\Phi^{\otimes n}$, and no Schmidt rank goes up. So some member has Schmidt rank at least $2^n$, and the exact cost is one bit per copy. But $\Phi\otimes|22\rangle$ is a pure state of two pairs with density $\rho^*$ and Schmidt rank two, half a bit per pair. For other costs that fail, among them the Rényi entropies of every order except one, see the unreviewed notes `explore/density-attack/attack.md`.

*Relation to print.* Mazzola, Renner and Sutter, Theorem 2.2, prove (b) for every regularised measure that is convex, monotone under local operations and classical messages, subadditive, equal to $\log D$ on a maximally entangled state of Schmidt rank $D$, and continuous in a strong local sense (their Assumptions 1 to 3). Among their examples (Example 2.1) are the relative entropy of entanglement and the classical squashed entanglement, which are not given as roofs. Their assumptions are on the measure before the limit of many copies. Conversely a sum over several channels, or an entropy sum for three parties, is in general not an entanglement measure of two parties. So neither statement contains the other. We did not find Statement 5 in print.

*Classical capacity.* This is Schmitt's Theorem 2.1, also Corollary 10 of Lami and others. For a channel $\mathcal N$ with isometry $U$ consider all ensembles of pure inputs for $n$ uses whose average state has density $\rho$. The Holevo quantity of such an ensemble is the entropy of the mean output minus the mean output entropy. Subadditivity and concavity bound the first term by $n\,S(\mathcal N(\rho))$. Statement 4 and convexity bound the second from below by $n\,E_C(U\rho U^\dagger)$. The value $S(\mathcal N(\rho))-E_C(U\rho U^\dagger)$ per use is approached by ensembles with average $\rho^{\otimes n}$. So this number is the best Holevo quantity per use, in the limit of many uses, at a prescribed average input. By the coding theorem of Holevo, Schumacher and Westmoreland the capacity is its maximum over $\rho$.

## On the circle

Let the support be the span of $|00\rangle$ and $|11\rangle$. A state $\rho$ on it is a point $(x,z)$ of the disc for real $\rho$, with $x=2\rho_{01}$. Then $E_F(\rho)=F(|x|)$ with $F(s)=h\bigl(\frac{1+\sqrt{1-s^2}}2\bigr)$, and $E_F$ is additive on this span ([rb-formation]{.node}, Statement 4, after Vidal, Dür and Cirac), so $E_C(\rho)=F(|x|)$.

A pure state of $n$ pairs is $\chi=\sum_wc_w|w\rangle|w\rangle$ over the words $w\in\{0,1\}^n$, and $E(\chi)$ is the entropy $H(|c|^2)$ of the probabilities $|c_w|^2$. For real $c_w$ the coordinate $x$ of its density is
$$
 x=\frac1n\sum_{k=1}^n\sum_wc_w\,c_{w\oplus k},
$$
where $w\oplus k$ is $w$ with letter $k$ flipped. Statement 4 on the circle is the inequality
$$
 H(|c|^2)\ \ge\ n\,F(|x|)
$$ {#eq-bk-density-circle}
for every real function $c$ on the corners of the cube with $\sum c_w^2=1$. A distribution whose square root changes little along the edges, $|x|$ near one, has nearly full entropy. On the circle this also follows from the chain rule for the entropy of a word, letter by letter, and the convexity of $F$ ([bk-onepure]{.node}, Statement 6). Statement 4 says that an inequality of this kind holds for every support, with $E_C$ in the place of $F$. The best observable of Statement 4c is $H=(F(x)-xF'(x))I+F'(x)X$ for $0<x<1$, the tangent of $F$.

::: {.statement title="6. When the infimum is attained on the circle"}

Let $\rho$ be the point $(x,z)$ inside the disc, $x^2+z^2<1$. A pure state $\chi$ of $n$ pairs with density $\rho$ has $E(\chi)=n\,E_C(\rho)$ if and only if it is a product of $n$ vectors, each of them one of the two ends $(x,\pm\sqrt{1-x^2})$ of the horizontal chord through $\rho$. So the infimum in @eq-bk-density-pure is attained if and only if $z/\sqrt{1-x^2}$ is a rational number.

:::

::: proof

::: {.step #p6-s1}

Let $\chi$ attain the bound. Then it is a product of $n$ one-pair vectors.

::: pf

All one-pair states live on the span $V$ of $|00\rangle,|11\rangle$, so $\chi=\sum_wc_w|w\rangle|w\rangle$, with complex $c_w$. Let $c_k$ be the entry $\langle00|\cdot|11\rangle$ of the state of pair $k$. By [bk-onepure]{.node}, Statement 6, $E(\chi)\ge\sum_kF(2|c_k|)\ge n\,F(|x|)$, and the first inequality is a sum of one inequality for each letter. So all of these are equalities. For the first letter, with probabilities $p_0,p_1$, it reads $F(2\sqrt{p_0p_1})=F(2|c_1|)$. $F$ is strictly increasing ([rb-formation]{.node}, Statement 1, last step), so there is equality in the Cauchy–Schwarz inequality $|c_1|=\bigl|\sum_vc_{0v}\overline{c_{1v}}\bigr|\le\sqrt{p_0p_1}$. Hence $c_{0v}$ and $c_{1v}$ are proportional as functions of $v$, or one of them is zero. In both cases $\chi=g_1\otimes\chi'$. Then $E(\chi)=F(2|c_1|)+E(\chi')$, so $\chi'$ satisfies $E(\chi')=\sum_{k\ge2}F(2|c_k|)$, and the argument can be repeated.

:::
:::

::: {.step #p6-s2}

Every factor is an end of the chord.

::: pf

$F$ is strictly convex and strictly increasing, and $\frac1n\sum_kc_k=x/2$. Equality in $\frac1n\sum_kF(2|c_k|)\ge F(\frac1n\sum_k2|c_k|)\ge F(|x|)$ forces all $|c_k|$ to be equal and $\frac1n\sum_k|c_k|=|\frac1n\sum_kc_k|$. So $c_k=x/2$ for every $k$. For $x=0$ this says that all $c_k$ vanish, and the ends are $|00\rangle$ and $|11\rangle$. A unit vector of $V$ with this entry has $x$ as its first coordinate, a vanishing imaginary part, and so $z=\pm\sqrt{1-x^2}$.

:::
:::

::: {.step .qed}

::: pf

Conversely a product of $j$ upper and $n-j$ lower ends has entanglement $n\,F(|x|)$ and density $\bigl(x,\frac{2j-n}n\sqrt{1-x^2}\bigr)$. The numbers $\frac{2j-n}n$ are the rational numbers in $[-1,1]$.

:::
:::
:::

::: {.remark title="Is this the natural form?"}

We think that @eq-bk-density-pure is. It defines the cost of a mixed state by pure states and a linear constraint, as the roof does, with a pure state of many pairs in the place of an ensemble. The formula has no copies and no error to be sent to zero. The universal property says the same without any limit. The form printed by the five groups, Statement 3b, is stronger for unequal pairs and is the one to use when the pairs have different tasks. The proof has one idea and three elementary inequalities for the entropy.

Statement 3b is not the additivity $E_C(\rho_1\otimes\rho_2)=E_C(\rho_1)+E_C(\rho_2)$. For different states that is reported to fail (J. Wang, hexagon:2612.01377, Theorem 1, a preprint whose proof we have not checked).

:::

::: {.remark title="What is not proved here, and where the statement stops"}

The vanishing error matters, see the end of the section on other costs. The theorem does not hold for every additive entanglement measure: Wyderka and others, Eq. (8), give two pairs whose logarithmic negativity is $1$, while the two one-pair values add up to $2\log\frac32$.

There is no rate. The bound @eq-bk-density-limit is used only for $t\to0$, and $c\le2\lambda^{-3}$ with $\lambda$ the smallest nonzero eigenvalue of $R$. Indeed $c=\operatorname{tr}X^\dagger X$ for $X=R^{-1/2}\Delta R^{-1}$, and $\operatorname{tr}\Delta^2\le\operatorname{tr}\omega^2+\operatorname{tr}R^2\le2$.

:::

## Checked how

By hand, every step, against Schmitt's text (his Lemma 1.2, Eqs. (6) to (29), and the proof of Theorem 1.1). A second reader, Claude Opus 5.6, went through the same proof independently for `reviews/book-density.md` and found no error. We did not check the proofs of the other four preprints. Review round 1 (`reviews/bk-density.md`, GPT-6.2 Sol) found no blocker and three major issues: the conventions for blocks in Statement 5, the supporting plane in Statement 4c, and the domain of the checking script. They are repaired here. No reviewer has seen the repairs.

Numerically by `src/bk-density/check.py`, which writes `runs/bk-density/check.json` (floating point, seed 20261222). Command: `bin/light -- .venv/bin/python src/bk-density/check.py`.

| Check | Cases | Result |
|---|---|---|
| Statement 2, step $\langle1\rangle1$: the pairs of $\hat\sigma$ alone are in the state $\sigma_t$ | 51 random $\omega$, two or three pairs | largest error in an entry $1.2\cdot10^{-15}$ |
| the state of pair $k$ with $Q_k$ is @eq-bk-density-column | the same | largest error $2.6\cdot10^{-15}$ |
| $\hat\sigma\ge0$ | the same | least eigenvalue $3.3\cdot10^{-7}$ |
| Statement 2 for $N=1$, two pairs of qubits, with the measurements made from optimal preparations | 40 random $\omega$, $\varepsilon$ from $0.5$ to $10^{-4}$ | bound minus mean entropy at least $0.0024$ |
| the same at $\varepsilon=10^{-4}$: excess over $\sum_kE_F(\rho_k)$ | 8 of them | at most $0.00092$, allowed $0.0033$ |
| the inequality @eq-bk-density-circle | 4000 random $c$ for each $n\le7$ | $H(\lvert c\rvert^2)-nF(\lvert x\rvert)\ge-4.6\cdot10^{-15}$ |
| equality at products of chord ends | $n\le7$, 15 chords, all proportions | to $3.6\cdot10^{-15}$ |

The tests `test/bk-density/` (`bin/light -- .venv/bin/pytest test/bk-density`) compare the code with exact values and with an independent partial trace. They check that it refuses input of the wrong shape, trace or sign, of deficient rank, and with a step $t$ that is too long or not positive. No example with $E_C<E_F$ was computed. The limit $N\to\infty$ was not tested.
