---
id: "bk-onepure"
title: "One pure state decides whether copies are cheaper"
status: "draft"
depends: "Dictionary entries on states, ensembles, roofs and formation. [rf-duality]{.node}, Statements 1 and 3. [in-ecost]{.node}. For Statement 5 only: [bo-schur]{.node}, Statement 1; [bo-formation]{.node}; [bo-rate]{.node}, first statement. For Statement 6 only: [rb-formation]{.node}, Statement 1. For the remarks only: [mc-meanfield]{.node}, Statement 4, and [mc-ladder]{.node}, Statement 3a."
source: "nodes/bk-onepure.md"
---

Alice and Bob want many copies of a mixed state $\rho$ of one pair. If they mix pure states one pair at a time, the least mean entanglement per pair is the entanglement of formation $E_F(\rho)$. They can also mix pure states of blocks of $n$ pairs that are entangled across the pairs. The least mean entanglement per pair is then $E_F(\rho^{\otimes n})/n$, and for some states this is lower. Its limit is the entanglement cost $E_C(\rho)$, the number of Bell pairs per copy needed to make many copies.

To decide whether blocks help one seems to need all mixtures that reproduce $\rho^{\otimes n}$, for all $n$. This node shows that single vectors suffice. Blocks help if and only if there is one pure state of some number $n$ of pairs whose reduced one-pair states average to $\rho$ and whose entanglement is below $nE_F(\rho)$. Such a vector need not have anything else in common with $\rho^{\otimes n}$.

The criterion is a corollary of results that five groups posted in December 2026, together with the block construction of Statement 2. Those results are stronger: correlated pairs of density $\rho$ never cost less than $n\,E_C(\rho)$. The proof below does not use them, nor [bk-density]{.node}. It is elementary, it has no limit theorem in it, and it gives a statement at each finite $n$ and an explicit number of pairs. The section "What was already known" says who proved what.

## Words used

*Pair.* One pair is a bipartite system $A\otimes B$ of finite dimension, with $d=\min(\dim A,\dim B)$. For $n$ pairs Alice holds all halves $A_1,\dots,A_n$ and Bob holds $B_1,\dots,B_n$. The entanglement $E(\chi)$ of a unit vector $\chi$ of $n$ pairs is the entropy, in bits, of Alice's $n$ halves together. It is additive on products, $E(\psi\otimes\varphi)=E(\psi)+E(\varphi)$, and it is at most $n\log_2d$.

*Density.* A state $\omega$ of $n$ pairs has $n$ reduced one-pair states $\omega_1,\dots,\omega_n$. Its density is their average $\overline\omega=\frac1n\sum_k\omega_k$. This is a one-pair state. For a vector $\chi$ write $\overline\chi$ for the density of $|\chi\rangle\langle\chi|$. Example: the two-pair vector $|00\rangle|11\rangle$ has density $\frac12(|00\rangle\langle00|+|11\rangle\langle11|)$, a mixed state, although the vector is pure and has no entanglement.

*Support.* The support $V$ of $\rho$ is the span of its eigenvectors with nonzero eigenvalue. Its dimension is the rank $r$. If $p\,\omega\le\rho$ for a state $\omega$ and a number $p>0$, then $\omega$ lives on $V$, because $\langle v|\omega|v\rangle\le\langle v|\rho|v\rangle/p=0$ for $v\perp V$.

*Formation.* $E_F(\omega)$ is the least mean entanglement $\sum_ip_iE(\chi_i)$ over preparations $\omega=\sum_ip_i|\chi_i\rangle\langle\chi_i|$. A preparation with finitely many members attains it, at most $k^2+1$ of them if $\omega$ has rank $k$ ([rf-duality]{.node}, Statement 1(c)).

*Supporting form.* A Hermitian matrix $H$ on $V$ with $\langle\psi|H|\psi\rangle\le E(\psi)$ for every unit vector $\psi\in V$, and with $\operatorname{Tr}H\rho=E_F(\rho)$. It is a linear lower bound on formation that is exact at $\rho$. One exists because $\rho$ has full rank on $V$ ([rf-duality]{.node}, Statement 3). Example: if $\rho$ is pure, $V$ has dimension one and $H$ is the number $E(\rho)$.

## Hypotheses

::: {.hyp #H1}

$\rho$ is a density matrix on $A\otimes B$ with support $V$ of dimension $r$, and $P$ is the projector on $V$. $H^{(k)}$ is the matrix $H$ acting on pair $k$ and as the identity on the other pairs.

:::

::: {.hyp #H2}

(Additivity at $n$.) $n\ge1$ is an integer with $E_F(\rho^{\otimes n})=n\,E_F(\rho)$.

:::

::: {.hyp #H3}

(A preparation of density $\rho$.) $m\ge1$ is an integer. $\chi_1,\dots,\chi_K$ are unit vectors of $m$ pairs and $p_1,\dots,p_K>0$ are probabilities with $\sum_ip_i\overline{\chi_i}=\rho$. The mean entanglement is $c=\sum_ip_iE(\chi_i)$. Example: an optimal preparation of $\rho^{\otimes m}$ with finitely many members. Then $c=E_F(\rho^{\otimes m})$ and one can take $K\le r^{2m}+1$.

:::

## Two facts about the entropy and one about matrices

Write a vector $\chi$ of $A^{\otimes n}\otimes B^{\otimes n}$ as its coefficient matrix $Z$, with Alice's index first. Put $F(0)=0$ and, for $Z\ne0$,
$$
F(Z)=|Z|^2\,E\!\left(Z/|Z|\right)=-\operatorname{Tr}W\log_2W+t\log_2t,\qquad W=ZZ^\dagger,\quad t=\operatorname{Tr}W=|Z|^2 .
$$ {#eq-F}
This is the entanglement, extended to vectors of any length so that it scales like a quadratic form. The gradient $\nabla F(Z)$ is taken for the real inner product $\operatorname{Re}\operatorname{Tr}X^\dagger Y=\operatorname{Re}\langle X,Y\rangle$.

::: {.statement #st-gradient title="0. Tools"}

(a) $F$ is continuously differentiable on the whole space, at $0$ and at vectors of low Schmidt rank included. With $L=\log_2(W/t)$ taken on the range of $W$,
$$
\nabla F(Z)=-2LZ\quad(Z\ne0),\qquad \nabla F(0)=0 .
$$
(b) For all vectors $\psi,\varphi$ of two groups of pairs, $\nabla F(\psi\otimes\varphi)=\nabla F(\psi)\otimes\varphi+\psi\otimes\nabla F(\varphi)$.

(c) Let $G\ge0$ have integer trace $s\ge1$ and rank at most $s$. Then $G=\sum_{k=1}^s|g_k\rangle\langle g_k|$ with unit vectors $g_k$ in the range of $G$.

:::

::: proof

::: {.step #s1}

Part (a) for the function $f(Z)=-\operatorname{Tr}W\ln W$: it is continuously differentiable, with gradient $-2(\ln W+1)Z$, where $\ln W$ is taken on the range of $W$.

::: pf

For $\epsilon>0$ put $h_\epsilon(x)=-x\ln(x+\epsilon)$, a smooth function for $x>-\epsilon$, and $f_\epsilon(Z)=\operatorname{Tr}h_\epsilon(ZZ^\dagger)$. For a smooth $h$ one has $d\operatorname{Tr}h(W)=\operatorname{Tr}h'(W)\,dW$. (For powers this is the cyclic property of the trace. For $h$ smooth on an interval approximate $h$ and $h'$ uniformly by a polynomial and its derivative.) With $dW=dZ\,Z^\dagger+Z\,dZ^\dagger$ this gives $\nabla f_\epsilon(Z)=2h_\epsilon'(W)Z$, a continuous function. Here $h_\epsilon'(x)=-\ln(x+\epsilon)-x/(x+\epsilon)$.

Now let $\epsilon\to0$. In a singular value decomposition of $Z$ the matrices $2h'_\epsilon(W)Z$ and $-2(\ln W+1)Z$ are both diagonal. At a singular value $u>0$ their entries differ by at most
$$
2u\ln\!\left(1+\epsilon/u^2\right)+\frac{2u\epsilon}{u^2+\epsilon}\le 2\sqrt\epsilon+\sqrt\epsilon ,
$$
because $\ln(1+y^2)\le y$ for $y\ge0$ and $2u\sqrt\epsilon\le u^2+\epsilon$. At $u=0$ both are zero. So the gradients converge uniformly on the whole space, and their limit is continuous. Also $0\le f-f_\epsilon\le\epsilon\,\dim A^{\otimes n}$, because $0\le x\ln(1+\epsilon/x)\le\epsilon$. Uniform limits of functions with uniformly convergent continuous gradients are continuously differentiable, and the limit of the gradients is the gradient.

:::
:::

::: {.step #s2}

Part (a).

::: pf

By @eq-F, $F\ln2=f(Z)+t\ln t$. The function $-t\ln t$ is $f$ for the matrix with one row whose entries are those of $Z$, since then $W$ is the number $t$. So step $\langle1\rangle1$ applies to it as well, and its gradient is $-2(\ln t+1)Z$, which is $0$ at $Z=0$. Subtract:
$$
\ln2\;\nabla F(Z)=-2(\ln W+1)Z+2(\ln t+1)Z=-2(\ln W-\ln t)Z .
$$
The two terms that come from differentiating the logarithm cancel. In bits each of them is $2Z/\ln2$. They cancel because $F$ contains the term $t\log_2t$, that is, because the entropy is extended with degree two. At a unit vector the function $-\operatorname{Tr}W\log_2W$ alone has the extra term $-2Z/\ln 2$ in its gradient, and the rule (b) would fail for it.

:::
:::

::: {.step #s3}

Part (b).

::: pf

If one factor is zero both sides are zero. Otherwise let $Z_1,Z_2$ be the coefficient matrices, with $W_i,t_i,L_i$. The product has matrix $Z_1\otimes Z_2$, so $W=W_1\otimes W_2$ and $t=t_1t_2$. On the range of $W$, which is the product of the two ranges, $\log_2(W/t)=L_1\otimes1+1\otimes L_2$, as one sees in a product eigenbasis. By part (a), $\nabla F(Z_1\otimes Z_2)=-2L_1Z_1\otimes Z_2-2Z_1\otimes L_2Z_2$.

:::
:::

::: {.step #s4}

Part (c).

::: pf

Write $G=\sum_{j=1}^{q}\mu_j|e_j\rangle\langle e_j|$ with $q\le s$ orthonormal eigenvectors, $\mu_j>0$ and $\sum_j\mu_j=s$. Put $g_k=s^{-1/2}\sum_{j}\sqrt{\mu_j}\,e^{2\pi ijk/s}e_j$ for $k=1,\dots,s$. Then $|g_k|^2=\frac1s\sum_j\mu_j=1$. In $\sum_k|g_k\rangle\langle g_k|$ the coefficient of $|e_j\rangle\langle e_l|$ is $\sqrt{\mu_j\mu_l}\,\frac1s\sum_ke^{2\pi i(j-l)k/s}$, which is $\mu_j$ for $j=l$ and $0$ for $j\ne l$, because $|j-l|<s$. (This is the weak form that is needed of the theorem of Schur and Horn on the possible diagonals of a Hermitian matrix.)

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle2$, $\langle1\rangle3$ and $\langle1\rangle4$.

:::
:::
:::

## If copies are not cheaper, no pure state is

::: {.statement #st-first title="1. The first half, at a fixed number of pairs"}

Assume [H1]{.usehyp} and [H2]{.usehyp} for one $n$. Let $H$ be a supporting form for $\rho$.

(a) For every unit vector $\chi\in V^{\otimes n}$, $\ E(\chi)\ge\langle\chi|H^{(1)}+\dots+H^{(n)}|\chi\rangle$. The matrix $H^{(1)}+\dots+H^{(n)}$ is the only supporting form for $\rho^{\otimes n}$.

(b) Every pure state $\chi$ of $n$ pairs with density $\rho$ has $E(\chi)\ge n\,E_F(\rho)$. Every mixed state $\omega$ of $n$ pairs with density $\rho$ has $E_F(\omega)\ge n\,E_F(\rho)$.

Additivity is used only at this $n$. So one pure state of $n$ pairs with density $\rho$ and $E(\chi)<nE_F(\rho)$ already shows $E_F(\rho^{\otimes n})<nE_F(\rho)$, with the same $n$.

:::

::: proof

::: {.step #p2-s1}

There are a supporting form $M$ for $\rho^{\otimes n}$ on $V^{\otimes n}$, and an optimal preparation $\rho=\sum_iq_i|\psi_i\rangle\langle\psi_i|$ with finitely many members and all $q_i>0$. The vectors $\psi_i$ span $V$, and $\langle\psi_i|H|\psi_i\rangle=E(\psi_i)$.

::: pf

The support of $\rho^{\otimes n}$ is $V^{\otimes n}$, and $\rho^{\otimes n}$ has full rank there. The entanglement is a continuous function on the rays of $V^{\otimes n}$, by Statement 0(a). So [rf-duality]{.node}, Statement 3, gives $M$, and Statement 1(c) there gives the preparation. A vector $v\in V$ orthogonal to all $\psi_i$ has $\rho v=0$, hence $v=0$. Finally $\sum_iq_i\big(E(\psi_i)-\langle\psi_i|H|\psi_i\rangle\big)=E_F(\rho)-\operatorname{Tr}H\rho=0$ and no term is negative.

:::
:::

::: {.step #p2-s2}

For every choice $I=(i_1,\dots,i_n)$ the product $\Psi_I=\psi_{i_1}\otimes\dots\otimes\psi_{i_n}$ satisfies $\langle\Psi_I|M|\Psi_I\rangle=E(\Psi_I)$.

::: pf

The $\Psi_I$ with weights $q_{i_1}\cdots q_{i_n}>0$ prepare $\rho^{\otimes n}$. Their mean entanglement is $nE_F(\rho)$, since $E$ is additive on products. By [H2]{.usehyp} this is $E_F(\rho^{\otimes n})=\operatorname{Tr}M\rho^{\otimes n}$. So the mean of the nonnegative numbers $E(\Psi_I)-\langle\Psi_I|M|\Psi_I\rangle$ is zero, and each of them is zero.

:::
:::

::: {.step #p2-s3}

$2H\psi_i=P\,\nabla F(\psi_i)$ and $2M\Psi_I=P^{\otimes n}\,\nabla F(\Psi_I)$.

::: pf

The function $\chi\mapsto F(\chi)-\langle\chi|M|\chi\rangle$ on the real vector space $V^{\otimes n}$ is nonnegative, since both terms have degree two and $M$ is a supporting form. By step $\langle1\rangle2$ it is zero at $\Psi_I$, its least value. It is differentiable by Statement 0(a), so its derivative vanishes in every direction $v\in V^{\otimes n}$: $\operatorname{Re}\langle v,\nabla F(\Psi_I)-2M\Psi_I\rangle=0$. The same holds for $iv$, so the bracket is orthogonal to $V^{\otimes n}$. Since $M\Psi_I\in V^{\otimes n}$, this is the second equation. The first is the same argument for one pair with $H$ and step $\langle1\rangle1$.

Only the derivative along $V^{\otimes n}$ vanishes, because $F\ge\langle M\rangle$ is known only there. The projectors cannot be left out. For $\rho$ pure with vector $\psi=\sqrt{0.8}\,|00\rangle+\sqrt{0.2}\,|11\rangle$ the space $V$ is one-dimensional and $H\psi=E(\psi)\psi$, but $\nabla F(\psi)$ has the coefficients $-2\sqrt{0.8}\log_20.8$ and $-2\sqrt{0.2}\log_20.2$ and is not a multiple of $\psi$.

:::
:::

::: {.step #p2-s4}

$M=H^{(1)}+\dots+H^{(n)}$ on $V^{\otimes n}$.

::: pf

Apply Statement 0(b) $n-1$ times: $\nabla F(\Psi_I)$ is the sum over $k$ of the product $\Psi_I$ with its $k$th factor $\psi_{i_k}$ replaced by $\nabla F(\psi_{i_k})$. Apply $P^{\otimes n}$. It leaves the factors $\psi_{i_j}\in V$ unchanged and turns the $k$th factor into $P\nabla F(\psi_{i_k})=2H\psi_{i_k}$, by step $\langle1\rangle3$. So $2M\Psi_I=2\sum_kH^{(k)}\Psi_I$. The $\psi_i$ span $V$ by step $\langle1\rangle1$, so the $\Psi_I$ span $V^{\otimes n}$, and two linear maps that agree on a spanning set are equal.

:::
:::

::: {.step #p2-s5}

Part (a).

::: pf

$M$ is a supporting form for $\rho^{\otimes n}$, so $E(\chi)\ge\langle\chi|M|\chi\rangle$ on unit vectors of $V^{\otimes n}$. Insert step $\langle1\rangle4$. The form $M$ was an arbitrary one, so it is the only one.

:::
:::

::: {.step #p2-s6}

If $\omega$ has density $\rho$ and $w\,|\chi\rangle\langle\chi|\le\omega$ for a unit vector $\chi$ and $w>0$, then $\chi\in V^{\otimes n}$.

::: pf

This step uses only [H1]{.usehyp}. The reduced states satisfy $w\chi_k\le\omega_k\le\sum_j\omega_j=n\rho$. So $\chi_k$ lives on $V$, and $|(1-P^{(k)})\chi|^2=\operatorname{Tr}(1-P)\chi_k=0$, that is, $P^{(k)}\chi=\chi$ for each $k$. The product of the commuting projectors $P^{(k)}$ is $P^{\otimes n}$, hence $P^{\otimes n}\chi=\chi$.

:::
:::

::: {.step .qed}

::: pf

For part (b) take an optimal preparation $\omega=\sum_jw_j|\chi_j\rangle\langle\chi_j|$ with $w_j>0$. For a pure state it has one member. By step $\langle1\rangle6$ all $\chi_j$ lie in $V^{\otimes n}$. By part (a),
$$
E_F(\omega)=\sum_jw_jE(\chi_j)\ \ge\ \sum_jw_j\sum_k\langle\chi_j|H^{(k)}|\chi_j\rangle=\sum_k\operatorname{Tr}H\omega_k=n\operatorname{Tr}H\rho=n\,E_F(\rho).
$$

:::
:::
:::

In words: where formation is additive, its supporting form for $n$ pairs is a sum of one-pair forms, and a sum of one-pair observables sees only the density.

## If copies are cheaper, some pure state is

::: {.statement #st-second title="2. From a preparation to one pure state"}

Assume [H1]{.usehyp} and [H3]{.usehyp}. Let $N\ge1$ and $R\ge r$ be integers, and
$$
t=m\Big(N-\sum_i\lfloor p_iN\rfloor\Big),\qquad 0\le t\le m(K-1).
$$
(a) There is a pure state $X$ of $n=mN+R$ pairs with density exactly $\rho$ and
$$
E(X)\ \le\ N\,c+(t+R)\log_2d .
$$ {#eq-block}
It is a product: $\lfloor p_iN\rfloor$ blocks of $m$ pairs in the state $\chi_i$, for each $i$, and $t+R$ single pairs in pure states of $V$.

(b) Suppose the preparation saves, $\delta=m\,E_F(\rho)-c>0$. Then $E(X)<n\,E_F(\rho)$ as soon as
$$
N>\frac{\big(m(K-1)+R\big)\log_2d}{\delta}.
$$ {#eq-N}
The smallest choice is $R=r$, with $mN+r$ pairs. By taking $r\le R<r+m$ one gets such a state for every sufficiently large number $n$ of pairs. For fixed $R$, or for $r\le R<r+m$, the saving per pair $E_F(\rho)-E(X)/n$ is at least $\delta/m-o(1)$ as $N\to\infty$.

:::

For an optimal preparation of $\rho^{\otimes m}$ the saving is $\delta=mE_F(\rho)-E_F(\rho^{\otimes m})$ and $K-1\le r^{2m}$, so $N>(m\,r^{2m}+r)\log_2d/\delta$ and $R=r$ suffice.

::: proof

::: {.step #p3-s1}

$t$ is an integer multiple of $m$ with $0\le t\le m(K-1)$.

::: pf

$t/m=\sum_i(p_iN-\lfloor p_iN\rfloor)$ is an integer. It is a sum of $K$ numbers in $[0,1)$, so it is at least $0$ and less than $K$.

:::
:::

::: {.step #p3-s2}

The one-pair states of all the blocks together add up to $mN\rho-D$, where $D=m\sum_i(p_iN-\lfloor p_iN\rfloor)\,\overline{\chi_i}$. Here $D\ge0$, $\operatorname{Tr}D=t$, and $D$ lives on $V$.

::: pf

A block in the state $\chi_i$ contributes $m\overline{\chi_i}$, and $\sum_ip_i\overline{\chi_i}=\rho$ by [H3]{.usehyp}. The coefficients of $D$ are nonnegative and each density has trace one. Since $p_i\overline{\chi_i}\le\rho$ and $p_i>0$, every $\overline{\chi_i}$ lives on $V$.

:::
:::

::: {.step #p3-s3}

$D+R\rho=\sum_{k=1}^{t+R}|g_k\rangle\langle g_k|$ with unit vectors $g_k\in V$.

::: pf

The matrix is positive and has trace $t+R$, an integer at least one. Its range lies in $V$, so its rank is at most $r\le R\le t+R$. Apply Statement 0(c). Adding $R\rho$ is what makes this possible. The matrix $D$ alone can have trace $1$ and rank $2$, and then it is not one projector.

:::
:::

::: {.step #p3-s4}

Part (a).

::: pf

Let $X$ be the product of the blocks and of the $t+R$ single pairs $g_k$. The number of pairs is $m\sum_i\lfloor p_iN\rfloor+t+R=mN+R$. By steps $\langle1\rangle2$ and $\langle1\rangle3$ the one-pair states add up to $mN\rho-D+D+R\rho=(mN+R)\rho$, so the density is $\rho$. Entanglement adds on products. The blocks contribute $\sum_i\lfloor p_iN\rfloor E(\chi_i)\le Nc$, and each single pair at most $\log_2d$.

:::
:::

::: {.step .qed}

::: pf

For part (b) insert $c=mE_F(\rho)-\delta$ in @eq-block:
$$
n\,E_F(\rho)-E(X)\ \ge\ N\delta+R\,E_F(\rho)-(t+R)\log_2d\ \ge\ N\delta-\big(m(K-1)+R\big)\log_2d .
$$
This is positive under @eq-N. Divided by $n=mN+R$ it tends to $\delta/m$. For given $n\ge r+m$ put $N=\lfloor(n-r)/m\rfloor$ and $R=n-mN$. Then $r\le R\le r+m-1$, and @eq-N holds once $N>(mK+r-1)\log_2d/\delta$, which is true for all large $n$. The bound on $K$ is in [H3]{.usehyp}.

:::
:::
:::

In words: repeat the members of the preparation in the right proportions, and repair the rounding error in the density with a bounded number of extra pairs.

## The theorem

Define
$$
E_*(\rho)=\inf\Big\{\tfrac1nE(\chi):\ n\ge1,\ \chi\text{ a unit vector of $n$ pairs with density }\rho\Big\}.
$$ {#eq-star}
Such vectors exist, by Statement 2 with $m=1$ and the spectral preparation of $\rho$. The entanglement cost is $E_C(\rho)=\lim_n\frac1nE_F(\rho^{\otimes n})$ (Hayden, Horodecki and Terhal, Theorem 1, Eq. (7); [in-ecost]{.node}).

::: {.statement #st-theorem title="3. One pure state decides"}

Assume [H1]{.usehyp}.

(a) $E_C(\rho)=\inf_n\frac1nE_F(\rho^{\otimes n})$. For every $m$ and every state $\omega$ of $m$ pairs with density $\rho$, $E_*(\rho)\le\frac1mE_F(\omega)$. In particular $E_*(\rho)\le E_C(\rho)\le E_F(\rho)$.

(b) The following are equivalent.

1. $E_C(\rho)<E_F(\rho)$.
2. $E_F(\rho^{\otimes m})<m\,E_F(\rho)$ for some $m$.
3. For some $n$, some state $\omega$ of $n$ pairs with density $\rho$ has $E_F(\omega)<n\,E_F(\rho)$.
4. For some $n$, some pure state $\chi$ of $n$ pairs with density $\rho$ has $E(\chi)<n\,E_F(\rho)$.
5. $E_*(\rho)<E_F(\rho)$.

If they hold, there are such pure states for every sufficiently large $n$.

:::

::: proof

::: {.step #p4-s1}

The formula for $E_C$ in part (a), and $E_C\le E_F$.

::: pf

Put $e_n=E_F(\rho^{\otimes n})$. Products of preparations give $e_{jk+s}\le j\,e_k+s\log_2d$ for $0\le s<k$. Divide by $jk+s$ and let $j\to\infty$: the upper limit of $e_n/n$ is at most $e_k/k$ for every $k$. So the limit exists and equals the infimum. The case $k=1$ is $E_C\le E_F$.

:::
:::

::: {.step #p4-s2}

$E_*(\rho)\le\frac1mE_F(\omega)$, and $E_*\le E_C$.

::: pf

An optimal finite preparation of $\omega$ satisfies [H3]{.usehyp} with $c=E_F(\omega)$, because the density is linear in the state. By @eq-block with $R=r$, $E_*(\rho)\le[Nc+(m(K-1)+r)\log_2d]/(mN+r)$ for every $N$. Let $N\to\infty$. For $\omega=\rho^{\otimes m}$ take the infimum over $m$ and use step $\langle1\rangle1$.

:::
:::

::: {.step #p4-s3}

1 and 2 are equivalent. 2 implies 3. 4 and 5 are equivalent.

::: pf

The first is step $\langle1\rangle1$. For the second take $\omega=\rho^{\otimes m}$. The third is the definition @eq-star of an infimum.

:::
:::

::: {.step #p4-s4}

3 implies 4, for every sufficiently large number of pairs.

::: pf

Statement 2(b) for an optimal finite preparation of $\omega$, with $m$ the number of pairs of $\omega$ and $\delta=mE_F(\rho)-E_F(\omega)$.

:::
:::

::: {.step #p4-s5}

4 implies 2, with $m=n$.

::: pf

$E_F(\rho^{\otimes n})\le nE_F(\rho)$ always holds, by products of preparations. If equality held, Statement 1(b) would give $E(\chi)\ge nE_F(\rho)$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ to $\langle1\rangle5$.

:::
:::
:::

**What the theorem does not say.** It does not compare the sizes of the two savings. Whether $E_*(\rho)<E_C(\rho)$ can happen is not decided by the proof given here. The preprints named after Statement 4 exclude it. The number of pairs is not bounded. Statement 1 keeps $n$, and Statement 2 goes from $m$ to $mN+r$ with an explicit $N$, but nothing here says how large the first $m$ with a saving must be.

**Simple cases.** One pair never decides: a pure state of one pair has density $\rho$ only if $\rho$ is that pure state. If $\rho$ is pure, only $\rho^{\otimes n}$ has density $\rho$ (Statement 1, step $\langle1\rangle6$), and both sides of the theorem are false. If $\rho$ is separable, $E_F(\rho)=0$ and both sides are false. The same holds for $d=1$.

**Which part has content.** If "pure" is dropped, 2 implies 3 is immediate, since $\rho^{\otimes m}$ is itself a state of density $\rho$. The content of the second half is the passage from a mixture to one vector.

::: {.statement #st-equality title="4. What equality of the two costs would mean"}

Under [H1]{.usehyp}, $E_*(\rho)=E_C(\rho)$ if and only if $E_C(\omega)\ge n\,E_C(\rho)$ for every $n$ and every state $\omega$ of $n$ pairs with density $\rho$. Here $E_C(\omega)$ is the cost of $\omega$ as one bipartite state.

:::

::: proof

::: {.step #p5-s1}

If the inequality holds for all $\omega$, then $E_*=E_C$.

::: pf

Apply it to a pure $\omega=|\chi\rangle\langle\chi|$. Every member of a preparation of $\omega^{\otimes k}$ is $\chi^{\otimes k}$ up to a phase, so $E_C(\omega)=E(\chi)$ and $E(\chi)\ge nE_C(\rho)$. Hence $E_*\ge E_C$. The other inequality is Statement 3(a).

:::
:::

::: {.step #p5-s2}

If $E_*=E_C$, the inequality holds for all $\omega$.

::: pf

$\omega^{\otimes k}$ is a state of $nk$ pairs with density $\rho$. By Statement 3(a), $E_F(\omega^{\otimes k})\ge nk\,E_*(\rho)=nk\,E_C(\rho)$. Divide by $k$ and let $k\to\infty$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$ and $\langle1\rangle2$.

:::
:::
:::

The inequality on the right is Corollary 4, Eq. (22), of Wyderka, Brinster, Kampermann, Bruß and Kondra (arXiv:2612.27106), and Corollary 3.5, Eq. (144), of Mazzola, Renner and Sutter (arXiv:2612.25104). With them $E_*(\rho)=E_C(\rho)$ for every $\rho$. These are preprints of 15 and 16 December 2026, not refereed. Nothing in this node depends on them.

## The theorem is not empty

Hastings (Theorem 1, Eq. (8)) proves that there are channels whose least output entropy is not additive. Shor (Theorem 1, (i) and (iii)) proves that then there are two states $\rho_1,\rho_2$ with
$$
\Delta=E_F(\rho_1)+E_F(\rho_2)-E_F(\rho_1\otimes\rho_2)>0 .
$$
These are two different states. One state comes from a construction of Fukuda and Wolf (Proposition 4, Eqs. (25)–(27)). Let Alice and Bob both hold a label $j\in\{1,2\}$, each value with probability $\frac12$, and the state $\rho_j$. Write $\rho=\frac12(\rho_1\oplus\rho_2)$. Then
$$
E_F(\rho)=\tfrac12\big(E_F(\rho_1)+E_F(\rho_2)\big),\qquad
E_F(\rho\otimes\rho)=\tfrac14\sum_{i,j}E_F(\rho_i\otimes\rho_j)\le2E_F(\rho)-\tfrac12\Delta .
$$
The two equalities say that the formation of a mixture with a common label is the mean of the formations. Mixing preparations gives "at most". For "at least" let Alice read the label. A pure state $\sum_j\sqrt{\mu_j}\,\psi_j$ with $\psi_j$ in block $j$ has entanglement $H(\mu)+\sum_j\mu_jE(\psi_j)\ge\sum_j\mu_jE(\psi_j)$, and the blocks of a preparation of $\rho$ prepare the $\rho_j$. The inequality uses $E_F(\rho_i\otimes\rho_i)\le2E_F(\rho_i)$ for the two equal terms. So $E_C(\rho)\le E_F(\rho)-\Delta/4$. This is also [mc-meanfield]{.node}, Statement 4.

Another route is Brandão, Horodecki, Plenio and Virmani, Eq. (13): $E_C(\rho)=\frac12E_C(\rho_1\otimes\rho_2)$, which is at most $\frac12E_F(\rho_1\otimes\rho_2)=E_F(\rho)-\frac12\Delta$.

By Statement 2 with $m=2$ and $\delta\ge\Delta/2$ there is then one pure state of $2N+r$ pairs with density exactly $\rho$ and a saving. We have not computed one. Hastings' theorem is an existence statement for large dimensions, and we have not evaluated them.

*Where not to look.* Zhen and Wang (arXiv:2612.35180, Theorem 1 and Corollary 4) state that $E_C(\rho)=E_F(\rho)$ if $\rho$ has rank at most two, or if every vector of $V$ has Schmidt rank at most two. Adesso and Fang (arXiv:2612.26557, Theorem 1) state it for every state of a qubit and a system of any finite dimension. Both are preprints. We read the statements and did not check the proofs. If they are right, a cheaper pure state needs $r\ge3$ and a vector of Schmidt rank at least three in $V$.

## Symmetric states

::: {.statement #st-symmetric title="5. Symmetric vectors save at most $\kappa_n$ bits"}

Assume [H1]{.usehyp}. Put $a=\dim A$, let $b_0$ be the rank of $\operatorname{Tr}_A\rho$, $q=ab_0$, and
$$
\kappa_n=(q-1)\Big(\log_2n+\frac1{\ln2}\Big)+\frac{(a-1)(a+2)}2\log_2(n+a).
$$
(a) Let $\chi$ be a pure state of $n$ pairs with density $\rho$ that does not change when the pairs are permuted. Then $E(\chi)\ge n\,E_F(\rho)-\kappa_n$.

(b) If $E_C(\rho)<E_F(\rho)$, there are a fixed $\epsilon>0$ and pure states of density $\rho$ with $E(\chi)\le n(E_F(\rho)-\epsilon)$ for arbitrarily large $n$. None of them is symmetric once $n\epsilon>\kappa_n$.

(c) In every preparation of $\rho^{\otimes n}$ the symmetric members have total weight at most $\binom{n+r-1}{r-1}\lambda_{\max}^n$, where $\lambda_{\max}$ is the largest eigenvalue of $\rho$. For a mixed $\rho$ this tends to zero exponentially.

:::

::: proof

::: {.step #p6-s1}

In (a), $E(\chi)\ge n\,L_n^S(\rho)$.

::: pf

Permute the pairs: $\chi$ is unchanged, so Alice's state $\alpha$ of her $n$ halves commutes with the permutations of the halves. Alice's space splits into blocks $U_\lambda\otimes[\lambda]$, with the permutations acting only on $[\lambda]$, of dimension $f^\lambda$ (dictionary, *Schur sectors*). By [bo-schur]{.node}, Statement 1, step $\langle1\rangle1$, $\alpha=\bigoplus_\lambda p_\lambda\,\tau_\lambda\otimes I/f^\lambda$ with states $\tau_\lambda$. Its entropy is $H(p)+\sum_\lambda p_\lambda\big(S(\tau_\lambda)+\log_2f^\lambda\big)\ge\sum_\lambda p_\lambda\log_2f^\lambda$. All one-pair states of $\chi$ are equal, hence equal to $\rho$, and $\chi\in V^{\otimes n}$ by Statement 1, step $\langle1\rangle6$. So $|\chi\rangle\langle\chi|$ is one of the states over which $nL_n^S(\rho)$ is the least value of $\sum_\lambda p_\lambda\log_2f^\lambda$ (dictionary, *Schur level minimum*).

:::
:::

::: {.step #p6-s2}

Part (a).

::: pf

[bo-rate]{.node}, first statement, gives
$$
E_F(\rho)-L_n^S(\rho)\le\log_2\!\Big(1+\frac{q-1}n\Big)+\frac{q-1}{n+q-1}\log_2n+\frac{(a-1)(a+2)}{2n}\log_2(n+a).
$$
Multiply by $n$ and use $\log_2(1+y)\le y/\ln2$. ([bo-formation]{.node} gives the weaker form $E(\chi)\ge nE_F(\rho)-o(n)$ by another proof. That form is also contained in Proposition 3.2 of Mazzola, Renner and Sutter, arXiv:2612.25104, for all permutation-invariant states whose one-pair states are $\rho$.)

:::
:::

::: {.step #p6-s3}

Part (b).

::: pf

Take $\chi$ of $n_0$ pairs from Statement 3(b), item 4, and $\epsilon=E_F(\rho)-E(\chi)/n_0$. The powers $\chi^{\otimes k}$ have density $\rho$ and entanglement $kn_0(E_F(\rho)-\epsilon)$. Compare with (a). The number $\kappa_n$ is $O(\log n)$ at fixed dimensions.

:::
:::

::: {.step #p6-s4}

Part (c).

::: pf

Let $P_{\rm sym}$ be the projector on the symmetric vectors of $V^{\otimes n}$. If $\rho^{\otimes n}=\sum_jw_j|\chi_j\rangle\langle\chi_j|$, the symmetric members have weight at most $\sum_jw_j\langle\chi_j|P_{\rm sym}|\chi_j\rangle=\operatorname{Tr}P_{\rm sym}\rho^{\otimes n}$. On the symmetric space, of dimension $\binom{n+r-1}{r-1}$, the eigenvalues of $\rho^{\otimes n}$ are products of $n$ eigenvalues of $\rho$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle2$ to $\langle1\rangle4$.

:::
:::
:::

**What this does not say.** It does not say that preparing copies from symmetric states costs $E_F(\rho)$ per copy. By (c) there are no such preparations of $\rho^{\otimes n}$ for a mixed $\rho$ and large $n$. So the bound for symmetric states says nothing directly about $E_C(\rho)$. It speaks about $E_C$ only through the theorem. The statement also does not cover vectors that change sign under exchanges of two pairs. They exist in $V^{\otimes n}$ only for $n\le r$.

## On the circle

The house example is $V=\operatorname{span}\{|00\rangle,|11\rangle\}$, with $\rho=\frac12(I+zZ+xX)$ in this basis. The real pure states are the points of the circle $x^2+z^2=1$, the mixed ones fill the disc. Here $E_F(\rho)=F(|x|)$ with $F(s)=h_2\big(\frac12(1+\sqrt{1-s^2})\big)$ ([rb-formation]{.node}, Statement 1). The first half can be proved by hand, with no hypothesis of additivity.

::: {.statement #st-circle title="6. No pure state is cheaper on the circle"}

Let $\chi=\sum_wa_w\,|w\rangle_A|w\rangle_B$ be a unit vector of $n$ pairs on $V^{\otimes n}$, with real or complex amplitudes $a_w$ on the words $w\in\{0,1\}^n$. Let $c_k$ be the entry $\langle00|\cdot|11\rangle$ of the state of pair $k$, and $s=2\,\big|\frac1n\sum_kc_k\big|$. Then
$$
E(\chi)=H\big(|a_w|^2\big)\ \ge\ \sum_{k=1}^nF(2|c_k|)\ \ge\ n\,F(s).
$$ {#eq-words}
For a density in the disc $s=|x|$ and the right side is $nE_F(\rho)$. Hence $E_*(\rho)=E_C(\rho)=E_F(\rho)=F(|x|)$.

:::

::: proof

::: {.step #p7-s1}

$E(\chi)=H(|a_w|^2)$ is the entropy of a random word $w$.

::: pf

The coefficient matrix of $\chi$ is diagonal with entries $a_w$.

:::
:::

::: {.step #p7-s2}

The $k$th letter has conditional entropy, given the letters before it, at least $F(2|c_k|)$.

::: pf

Let $u$ be the word of the first $k-1$ letters, with probability $p(u)>0$ (words of probability zero are left out), and let $p(0|u),p(1|u)$ be the probabilities of the next letter. Write $v$ for the remaining letters. By the Cauchy–Schwarz inequality in $v$,
$$
|c_k|=\Big|\sum_u\sum_va_{u0v}\overline{a_{u1v}}\Big|\le\sum_up(u)\sqrt{p(0|u)\,p(1|u)} .
$$
Now $h_2(p)=F\big(2\sqrt{p(1-p)}\big)$, and $F$ is increasing and convex ([rb-formation]{.node}, Statement 1, last step). So $\sum_up(u)\,h_2(p(0|u))\ge F\big(\sum_up(u)\,2\sqrt{p(0|u)p(1|u)}\big)\ge F(2|c_k|)$.

:::
:::

::: {.step .qed}

::: pf

The entropy of the word is the sum of the conditional entropies of its letters. This is the first inequality of @eq-words. The second is convexity and monotonicity of $F$ with $\frac1n\sum_k2|c_k|\ge s$. The density of $\chi$ has the entry $\frac1n\sum_kc_k=x/2$ when it lies in the disc. So no pure state is cheaper, $E_*(\rho)\ge F(|x|)=E_F(\rho)$, and Statement 3(a) gives the equalities.

:::
:::
:::

*The supporting form.* For $0<x<1$ it is $H=\big(F(x)-xF'(x)\big)I+F'(x)X$. Statement 1(a) says that every vector of $V^{\otimes n}$ with mean $\bar x$ of the $n$ values $\operatorname{Tr}X\chi_k$ has $E(\chi)\ge n\big[F(x)+F'(x)(\bar x-x)\big]$. This is the tangent at $x$ to the bound $nF(|\bar x|)$.

*Pure states that attain it.* Let $\psi_\pm$ be the two ends $(\pm\sqrt{1-x^2},x)$ of the horizontal chord through $(z,x)$. Both have entanglement $F(|x|)$. If $\rho$ is the mixture of $\psi_+$ and $\psi_-$ with rational weights $j/n$ and $1-j/n$, then $\psi_+^{\otimes j}\otimes\psi_-^{\otimes(n-j)}$ is one pure state with density exactly $\rho$ and entanglement exactly $nF(|x|)$. For irrational weights Statement 2 with $m=1$, $K=2$, $R=r=2$ gives $N+2$ pairs. The two rounding errors are both zero or add up to one, so $t\le1$, at most three pairs repair the density, and $E(X)\le N\,F(|x|)+3$.

*Real vectors.* Statement 0(c) uses complex phases. On the circle one can keep all vectors real. Write $G=\sum_{k=1}^s|g_k\rangle\langle g_k|$ with $g_k=\sqrt{\mu_k}\,e_k$ and zeros for the missing ones. The squared lengths have mean one. If they are not all one, take a vector longer than one and a vector shorter than one and rotate them into each other, $g\cos\varphi+g'\sin\varphi$ and $-g\sin\varphi+g'\cos\varphi$. The sum of the two projectors does not change, and at some angle the first has length one. After at most $s-1$ such steps all have length one.

*An example with correlations.* The vector of two pairs with amplitude $1/\sqrt3$ on each of the words $00$, $01$, $10$ has $c_1=c_2=1/3$, so $s=2/3$. Its entanglement is $\log_23=1.584963$ bits and the bound $2F(2/3)$ is $1.100096$ (numerical, `runs/bk-onepure/checks.json`).

*Symmetric members.* For $\rho$ at distance $\ell<1$ from the centre the symmetric members of a preparation of $\rho^{\otimes n}$ have weight at most $(n+1)\big(\frac{1+\ell}2\big)^n$. At the centre the weight is at most $(n+1)/2^n$.

**The qubit.** On the same span with complex amplitudes the states fill the ball and @eq-words holds with $s=\sqrt{x^2+y^2}$. For an arbitrary state of two qubits additivity, and so the absence of a cheaper pure state, is claimed as a theorem in two preprints whose proofs we have not checked, Dong et al. (arXiv:2611.40180, Theorem 1 and the text after it) and Adesso and Fang (arXiv:2612.26557, Theorem 1).

## Is this the natural form?

The equivalence in Statement 3(b) is the short form: on the left there are mixtures that reproduce all of $\rho^{\otimes n}$ for $n\to\infty$, on the right one vector and its average one-pair state. The finite forms, Statements 1 and 2, say more, and they are the ones to use. The more natural statement is $E_*=E_C$: the entanglement cost of $\rho$ is the infimum of $E(\chi)/n$ over pure states $\chi$ of density $\rho$. The infimum need not be attained. For $\rho=p|00\rangle\langle00|+(1-p)|11\rangle\langle11|$ with $p$ irrational it is zero, but a vector on the span without entanglement is a single word, and its density has rational entries. It answers "how much" where the theorem answers "whether", and the theorem is a corollary. It follows from the December preprints and Statement 2, and it is the subject of [bk-density]{.node}. What it does not give is Statement 1 at a fixed $n$, because additivity at one $n$ is not known to imply $E_C(\rho)=E_F(\rho)$.

In the two halves of the proof the logarithm enters only through Statement 0. Additivity of $E$ on products is not enough for Statement 0(b), since that gives the derivative of $F$ at a product only along products. Statement 2 uses only that the cost is additive on products and bounded. Another proof of Statement 1(a) is in [mc-ladder]{.node}, Statement 3a, by comparison with the sum of the one-site entropies. That statement says that additivity at $n$ holds exactly when $E(\chi)\ge\sum_k\langle H^{(k)}\rangle_\chi$ on all of $V^{\otimes n}$. A vector that violates this has some density on $V$, in general not $\rho$. The theorem says that the density can be taken to be $\rho$, at the price of more pairs.

## What was already known

All sources below were read in the local copies, at the places named. For the December preprints this means the statements. The proofs of the first and third were read by the readers of `explore/prior-art/wave-08.md`, not by the author of this node.

**The theorem is a corollary of known results.** Let $\chi$ be a pure state of $n$ pairs with density $\rho$.

- **Wyderka, Brinster, Kampermann, Bruß and Kondra** (arXiv:2612.27106), Corollary 4, Eq. (22): $E_C(\tau)\ge n\,E_C(\overline\tau)$ for every state $\tau$ of $n$ pairs. For pure $\chi$ one has $E_C(\chi)=E(\chi)$, so $E(\chi)\ge nE_C(\rho)$. If $E(\chi)<nE_F(\rho)$, then $E_C(\rho)<E_F(\rho)$. The converse is the block construction of Statement 2.
- **Mazzola, Renner and Sutter** (arXiv:2612.25104), Theorem 3.1, Eq. (121): $E_C(\rho)$ is the limit, and by their Definition 1.1 also the infimum, of $\frac1n\min S(A^n)$ over all states of $n$ pairs, mixed ones included, whose one-pair states all equal $\rho$. Corollary 3.5, Eq. (144), is the inequality for the average one-pair state. This is a criterion of the same kind as ours: $E_C<E_F$ exactly when some such state has $S(A^n)<nE_F(\rho)$.
- **Schmitt** (arXiv:2612.24962), Theorem 1.1, Eq. (1): $E_C(\omega)\ge E_C(\rho_1\otimes\rho_2)$ for every state $\omega$ of two pairs with these reduced states. His Lemma 1.2 is Pomeransky's argument for $E_C$. **Lami, Li, Regula, Wang and Zhu** (arXiv:2612.29274), Theorem 1, Eq. (1), is the same inequality. **Parentin and Ganardi** (arXiv:2612.27193), Theorem 2, Eq. (22), say that correlated catalysts do not lower the cost.

All five are dated 15 to 17 December 2026 and are not refereed. What is left to this node is the finite form of each half. Statement 1 holds at one $n$ and needs additivity only there, and it is Pomeransky's theorem in a different form (next item). Statement 2 gives one pure state with exactly the density $\rho$ and an explicit number of pairs. The proofs are elementary and independent of the preprints.

**The older results.**

- **Pomeransky** (quant-ph/0305056), theorem of Section IV: for a state $\sigma$ of two pairs with reduced states $\rho_1,\rho_2$, additivity $E_F(\rho_1\otimes\rho_2)=E_F(\rho_1)+E_F(\rho_2)$, his Eq. (33), implies $E_F(\sigma)\ge E_F(\rho_1)+E_F(\rho_2)$, Eq. (34). His proof uses the same steps as ours: optimal products (39), the projection on the supports (42)–(43), the stationarity condition (31), and the form $H_1\otimes1+1\otimes H_2$ (46). Statement 1 is his theorem, for $n$ pairs in place of two and with the average of the reduced states in place of each of them. Statement 1 is not a result of ours.
- **Shor** (quant-ph/0305035), Section 6, proves the implication for all states at once. He starts from one pure state and its two reduced states and uses the sum of two linear functions, Eqs. (17)–(19).
- **Polloreno** (arXiv:2611.33129), Lemma 12, Eq. (23), is the analogous implication for two systems and another additive cost, that of compressing pure signals with a classical label. His Appendix G has the projected derivative rule at singular matrices. We read the statement and not the proof.
- **Holevo and Shirokov** (quant-ph/0306196), Theorem 1: for two fixed channels, additivity of the capacity under every constraint on the average input is equivalent to superadditivity of the roof of the output entropy, (iv), Eq. (10), at all states of the joint input. The supports are fixed there, and all densities are quantified over.
- **Shirokov** (quant-ph/0308168), Theorem 2, is the closest in form among the older results. For two fixed channels and two fixed input states, additivity of the capacity constrained to these two states holds if and only if the least mean output entropy, over all ensembles whose average has these two reduced states, is the sum of the two separate minima. His Corollary 6 applies this to partial traces, that is, to formation. The comparison is with ensembles, not with one pure state, and there is one copy of each system, not $n$. With ensembles the converse direction is immediate, as noted after Statement 3.
- **Audenaert and Braunstein** (quant-ph/0303045), Lemma 1 and Theorem 1, and **Matsumoto, Shimono and Winter** (quant-ph/0206148), Theorem 4 and the text after it, treat the inequalities for all states at once. The latter note that superadditivity for pure states suffices.
- **Vidal, Dür and Cirac** (quant-ph/0112131), Example 1, their theorem (12) and Eq. (16), prove superadditivity on supports that include the span of $|00\rangle,|11\rangle$. The consequence $E_C=E_F$ of Statement 6 is theirs.
- **Fukuda and Wolf** (arXiv:0704.1092), Proposition 4, and **Brandão, Horodecki, Plenio and Virmani** (quant-ph/0702136), Proposition 1 and Eq. (13), are used above for one state with a saving.
- In this repository, [mc-ladder]{.node}, Statement 3a, is Statement 1(a) with its converse.

The cited works give bounds at fixed one-pair states and formulas for the asymptotic cost. In the sources we checked we did not find the construction of Statement 2, which turns a finite preparation into one pure state with exactly the same average one-pair state, an explicit number of pairs and a bounded extra entanglement. This rests on about a dozen searches by the referee of the notes (`reviews/book-copies.md`), on the survey `explore/prior-art/wave-08.md`, and on the papers above. It is not a complete survey.

## Checked how

The proof was written from `explore/book/copies.md`, Section 1, and its referee's report `reviews/book-copies.md`, with the corrections of that report. Review round 1 (`reviews/bk-onepure.md`, GPT-6.2 Sol) found no blocker and three major issues: the rounding of the block counts and the input checks in the code, wording that took an infimum for a minimum, and a claim on prior art that was too broad. They are repaired here. No reviewer has seen the repairs.

The script `src/bk-onepure/onepure.py` writes `runs/bk-onepure/checks.json` (seed 20261222). Command: `bin/light -- .venv/bin/python -B src/bk-onepure/onepure.py`. All numbers are numerical, in double precision. The `commit` in the file is the commit the working copy was based on.

| Check | Cases | Result |
|---|---|---|
| Product rule, Statement 0(b) | 2000 random products of vectors of any length, 1665 with a factor of deficient Schmidt rank | largest error in an entry $2.8\cdot10^{-13}$ |
| Gradient, Statement 0(a), against central differences of step $10^{-5}$ in full-rank directions | the same 2000 | largest error $3.5\cdot10^{-9}$ |
| Statement 2: density of $X$ | 600 random preparations, $m=1,2$, $r\le3$, up to 398 pairs, 300 of them preparations of $\rho^{\otimes m}$ | largest error in an entry $3.9\cdot10^{-16}$ |
| Statement 2: number of pairs is $mN+R$, and $t\le m(K-1)$ | the same 600 | no exception |
| Statement 2: extra vectors are unit vectors in $V$ | the same 600 | errors at most $2.5\cdot10^{-15}$ and $1.2\cdot10^{-15}$ |
| Statement 2: right side minus left side of @eq-block | the same 600 | least value $0.018$ |
| Statement 6: $E(\chi)-\sum_kF(2\lvert c_k\rvert)$ | 5000 pure states for each $n=2,\dots,5$, half of them near products of chord ends | least value $-3.6\cdot10^{-15}$ |
| Statement 6: $\sum_kF(2\lvert c_k\rvert)-nF(s)$ | the same 20000 | least value $-2.7\cdot10^{-15}$ |

The tests in `test/bk-onepure/` (`bin/light -- .venv/bin/pytest test/bk-onepure`, about one second) compare with exact values (Bell pair, product states, chord ends, the example of Statement 1, step $\langle1\rangle3$). For up to six pairs of qubits they build the whole vector $X$ and trace it directly, with code that shares nothing with the script. They also check that the code refuses a matrix of wrong trace, of too large rank or not positive, weights that are not positive, do not add to one or do not match the members, a density whose rank double precision does not settle, vectors that are not unit vectors, and $R<r$.

**Not checked numerically.** No example with $E_C<E_F$ was computed, so no cheaper pure state has been seen. Statement 1 was not tested here beyond the circle, where nothing is saved.

## Proposed dictionary entries

- *Density of a state of $n$ pairs.* The average $\overline\omega=\frac1n\sum_k\omega_k$ of its $n$ one-pair reduced states. For a bosonic state it is $\Gamma^{(1)}$.
- *$E_*(\rho)$.* The infimum of $E(\chi)/n$ over $n\ge1$ and pure states $\chi$ of $n$ pairs with density $\rho$.

## References fetched

- `refs/fukuda-2007-direct-sum-0704.1092/`: M. Fukuda and M. M. Wolf, "Simplifying additivity problems using direct sum constructions", arXiv:0704.1092v2.
