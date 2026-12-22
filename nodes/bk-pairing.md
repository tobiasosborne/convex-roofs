---
id: "bk-pairing"
title: "Roofs by random vectors, and the pairing of two states"
status: "draft"
depends: "Dictionary: convex roof, cost, Bures distance, rebit. [rf-duality]{.node}, the nearest point lemma (its first statement). Nothing else is used in a proof."
source: "nodes/bk-pairing.md"
---

**State of this node (22 December 2026).** Draft, not reviewed. Statements 1 to 6 have complete written proofs, and none of them is a sketch. Not proved: the slope (Statement 5) at singular $\rho$ and for costs with a kink at an optimal value, and the Hamilton-Jacobi equation (Statement 6(d)) at singular $\rho$. Statement 6(b) has no numerical check. The page has not been put through the renderer.

Put the probability of a pure state into the length of its vector. A preparation of $\rho$ is then a random vector $\Psi$ with $\mathbb E\,\Psi\Psi^\dagger=\rho$, and the convex roof is the least expected cost of such a vector. Two random vectors can be paired by their mean inner product. The largest pairing of a preparation of $\rho$ with a preparation of $\sigma$ is the root fidelity, and every preparation of $\rho$ has a partner that reaches it. This node proves these facts for matrices of any rank and draws three consequences: a formula for the largest ratio of fidelity to roof, the slope of a roof, and a flow that commutes with taking the roof.

## Setting

::: {.hyp #H1}

*Cost.* $F$ assigns to every vector of $\mathbb C^d$, $d<\infty$, a real number or $+\infty$, with $F(0)=0$ and $F(z\psi)=|z|^2F(\psi)$ for all complex $z\ne0$. It is lower semicontinuous: $\psi_n\to\psi$ implies $F(\psi)\le\liminf F(\psi_n)$.

:::

::: {.hyp #H2}

*Continuous cost.* [H1]{.usehyp} holds, and $F$ is finite everywhere and continuous.

:::

::: {.hyp #H3}

*Positive cost.* [H1]{.usehyp} holds, $F(\psi)>0$ for all $\psi\ne0$, and $F(\psi)<\infty$ for some $\psi\ne0$.

:::

On unit vectors $F$ is a function $f$ of the ray, and $F(\psi)=\|\psi\|^2f(\psi/\|\psi\|)$. [H2]{.usehyp} says that $f$ is a cost in the sense of the dictionary. [H1]{.usehyp} also admits, for example, $f=1$ on product states and $f=+\infty$ on all others. A lower semicontinuous function with values in $(-\infty,+\infty]$ has a least value on the unit sphere. So there is a least number $\kappa\ge0$ with
$$
 F(\psi)\ge-\kappa\|\psi\|^2\quad\text{for all }\psi. 
$$ {#eq-kappa}
Hence $\mathbb E F(\Psi)$ is defined, possibly $+\infty$, for every random vector with $\mathbb E\|\Psi\|^2<\infty$. All random vectors below have this property.

The *covariance* of $\Psi$ is $\mathbb E\,\Psi\Psi^\dagger$. The mean is not subtracted. A *preparation* of a positive semidefinite matrix $\rho$, of any trace, is a random vector of covariance $\rho$. The *roof* of $F$ is
$$
 R_F(\rho)=\min\{\mathbb E F(\Psi):\ \mathbb E\,\Psi\Psi^\dagger=\rho\}.
$$ {#eq-roof}
Statement 1 shows that the minimum is attained. If every preparation costs $+\infty$, then $R_F(\rho)=+\infty$. A finite *list* $x_1,\dots,x_n$ with $\sum_kx_kx_k^\dagger=\rho$ is the same thing as a preparation with finitely many values: draw $k$ with probability $p_k>0$ and put $\Psi=x_k/\sqrt{p_k}$. Then $\mathbb E F(\Psi)=\sum_kF(x_k)$, whatever the $p_k$ are.

$K^+$ is the matrix that inverts $K$ from $(\ker K)^\perp$ to the range of $K$ and is zero on the orthogonal complement of the range (the pseudoinverse). So $KK^+$ is the projector onto the range and $K^+K$ the projector onto $(\ker K)^\perp$. The bracket $\langle\varphi|\psi\rangle$ is linear in $\psi$.

**Real amplitudes.** Everything below holds with $\mathbb R^d$, real symmetric and orthogonal matrices in place of $\mathbb C^d$, Hermitian and unitary ones. The real dimensions $d^2$ and $r^2$ of the Hermitian matrices become $d(d+1)/2$ and $r(r+1)/2$. The proofs use nothing else that changes. The rebit needs it.

## The roof

::: {.statement title="1. The definition by random vectors"}

Assume [H1]{.usehyp}. Let $\rho\ge0$ have rank $r$.

(a) The minimum in @eq-roof is attained. If $\rho\neq0$, it is attained by a $\Psi$ with at most $r^2$ values, all of length $\sqrt{\operatorname{tr}\rho}$.

(b) $R_F(s\rho)=sR_F(\rho)$ for $s>0$, $R_F(\rho+\sigma)\le R_F(\rho)+R_F(\sigma)$, and $R_F(\psi\psi^\dagger)=F(\psi)$. $R_F$ is lower semicontinuous.

(c) If $\operatorname{tr}\rho=1$, then $R_F(\rho)=\min_{\mu\in\mathcal M(\rho)}\int f\,d\mu$. Under [H2]{.usehyp} this is the convex roof of the dictionary. For $\operatorname{tr}\rho>0$, $R_F(\rho)=\operatorname{tr}\rho\;R_F(\rho/\operatorname{tr}\rho)$.

(d) If $R_F(\rho)<\infty$, then for every $c<R_F(\rho)$ there is a Hermitian $H$ with $\langle\psi|H|\psi\rangle\le F(\psi)$ for all $\psi$ and $\operatorname{tr}H\rho>c$. Under [H2]{.usehyp}, if $\rho$ has full rank $d$, there is such an $H$ with $\operatorname{tr}H\rho=R_F(\rho)$.

:::

::: proof

Let $q(\rho)$ be the infimum of $\sum_kF(x_k)$ over finite lists with $\sum_kx_kx_k^\dagger=\rho$. The proof treats lists first, and then shows that random vectors do no better.

::: {.step #s1}

$q(\rho)$ is attained, by a list of at most $r^2$ nonzero vectors. So it is a minimum.

::: pf

Take a list of $n>r^2$ nonzero vectors. Since $x_kx_k^\dagger\le\rho$, each $x_k$ lies in the support of $\rho$. The Hermitian matrices on the support have real dimension $r^2$, so there are real $c_k$, not all zero, with $\sum_kc_kx_kx_k^\dagger=0$. The trace gives $\sum_kc_k\|x_k\|^2=0$, so there are $c_k$ of both signs. Replace $x_k$ by $\sqrt{1+sc_k}\,x_k$. The sum of the $x_kx_k^\dagger$ does not change, and if the cost is finite it becomes $\sum_kF(x_k)+s\sum_kc_kF(x_k)$. Move $s$ from $0$ in a direction in which this does not increase, until the first $1+sc_k$ is zero. The list has lost a vector and is not dearer. (If the cost is infinite there is nothing to compare.) Repeat. So it is enough to consider lists of exactly $r^2$ vectors, zeros allowed. They satisfy $\sum_k\|x_k\|^2=\operatorname{tr}\rho$, so they form a compact set, and $\sum_kF(x_k)$ is lower semicontinuous on it by [H1]{.usehyp}. It attains its least value.

:::
:::

::: {.step #s2}

$q$ is positively homogeneous, $q(\rho+\sigma)\le q(\rho)+q(\sigma)$, $q(\psi\psi^\dagger)\le F(\psi)$, $q(0)=0$, and $q$ is lower semicontinuous.

::: pf

Scale a list by $\sqrt s$, join two lists, or take the list with the one vector $\psi$. For the last claim let $\rho_n\to\rho$ and pass to a subsequence along which $q(\rho_n)$ tends to its lower limit. By [step 1](#s1) $q(\rho_n)$ is attained by a list of $d^2$ vectors, zeros allowed. These lists are bounded. A subsequence converges to a list for $\rho$, whose cost is at most the limit of the costs.

:::
:::

::: {.step #s3}

Let $c<q(\rho)$ be real. There are a Hermitian $G$ and a number $h\ge0$ with $hc<\operatorname{tr}G\rho$ and $\langle\psi|G|\psi\rangle\le hF(\psi)$ whenever $F(\psi)<\infty$.

::: pf

Let $\mathcal A$ be the set of pairs $(\sigma,s)$ with $\sigma\ge0$ and $q(\sigma)\le s<\infty$. By [step 2](#s2) it is convex, closed, contains $sx$ with $x$ for $s\ge0$, and contains $(0,1)$ and $(\psi\psi^\dagger,F(\psi))$ if $F(\psi)<\infty$. It does not contain $b=(\rho,c)$. By the nearest point lemma of [rf-duality]{.node} there is $u\ne0$ with $u\cdot x\ge u\cdot b+\|u\|^2$ for all $x\in\mathcal A$, for the inner product $\operatorname{tr}\sigma\sigma'+ss'$. Taking $x=0$ gives $u\cdot b<0$. Replacing $x$ by $sx$ with large $s$ gives $u\cdot x\ge0$ on $\mathcal A$. Write $u=(-G,h)$. The point $(0,1)$ gives $h\ge0$, the points $(\psi\psi^\dagger,F(\psi))$ give the second inequality, and $u\cdot b<0$ is the first.

:::
:::

::: {.step #s4}

Every preparation $\Psi$ of $\rho$ has $\mathbb EF(\Psi)\ge q(\rho)$, and every $\mu\in\mathcal M(\rho)$ has $\int f\,d\mu\ge q(\rho)$ if $\operatorname{tr}\rho=1$.

::: pf

If $\mathbb EF(\Psi)=\infty$ there is nothing to show. Otherwise $F(\Psi)<\infty$ almost surely. Take $c<q(\rho)$ and $G,h$ from [step 3](#s3). Then $h\,\mathbb EF(\Psi)\ge\mathbb E\langle\Psi|G|\Psi\rangle=\operatorname{tr}G\rho>hc$. So $h\ne0$ and $\mathbb EF(\Psi)>c$. This holds for every $c<q(\rho)$. The same lines with $hf(P)\ge\operatorname{tr}GP$ prove the claim for $\mu$.

:::
:::

::: {.step #s5}

Parts (a), (b) and (c).

::: pf

An optimal list from [step 1](#s1) with nonzero vectors, drawn with $p_k=\|x_k\|^2/\operatorname{tr}\rho$, is a $\Psi$ with values of length $\sqrt{\operatorname{tr}\rho}$ and cost $q(\rho)$. With [step 4](#s4) this is (a), and $R_F=q$. Then [step 2](#s2) is (b), except for $R_F(\psi\psi^\dagger)\ge F(\psi)$. A preparation $\Psi$ of $\psi\psi^\dagger$ has no component orthogonal to $\psi$, almost surely, since the mean square of that component is $0$. So $\Psi=z\psi$ with $\mathbb E|z|^2=1$ (for $\psi\ne0$), and $\mathbb EF(\Psi)=F(\psi)$. For (c), the optimal list gives the law with mass $\|x_k\|^2$ on the ray of $x_k$. It has mean $\rho$ and cost $q(\rho)$, and [step 4](#s4) says that no law costs less.

:::
:::

::: {.step #s6}

Part (d).

::: pf

Let $c<R_F(\rho)<\infty$ and take $G,h$ from [step 3](#s3). An optimal $\Psi$ gives $hR_F(\rho)\ge\operatorname{tr}G\rho>hc$, so $h>0$ and $H=G/h$ serves. Now assume [H2]{.usehyp} and full rank. Take $H_n$ for $c=R_F(\rho)-1/n$, and let $M$ be the greatest value of $F$ on the unit sphere. Then $D_n=M-H_n\ge0$ and
$$
 \lambda_{\min}(\rho)\operatorname{tr}D_n\le\operatorname{tr}D_n\rho\le M\operatorname{tr}\rho-R_F(\rho)+1 .
$$
So the $H_n$ are bounded. A limit point $H$ satisfies $\langle\psi|H|\psi\rangle\le F(\psi)$ and $\operatorname{tr}H\rho\ge R_F(\rho)$. The opposite inequality is the expectation of $\langle\Psi|H|\Psi\rangle\le F(\Psi)$ for an optimal $\Psi$.

:::
:::

::: {.step .qed}

::: pf

[Steps 5](#s5) and [6](#s6).

:::
:::
:::

For $d=2$ and $F=|\psi_1|^2$ every preparation costs $\rho_{11}$, and $H=|0\rangle\langle0|$. At a singular $\rho$ an $H$ with equality need not exist ([rf-duality]{.node}, Statement 6).

## White noise and filters

Call a random vector $\Xi$ in $\mathbb C^n$ *isotropic* if $\mathbb E\,\Xi\Xi^\dagger=1$. An example is $\pm\sqrt n\,e_j$ with all $2n$ signs and basis vectors equally likely. It also has mean zero.

::: {.statement title="2. Lifting, and filters as a change of variables"}

(a) Let $K$ be any $d\times n$ matrix, also singular or not square. If $\Xi$ is isotropic, $K\Xi$ is a preparation of $KK^\dagger$. Conversely, let $\Psi$ be a preparation of $KK^\dagger$ and $\Upsilon$ an isotropic vector in $\mathbb C^n$ of mean zero, independent of $\Psi$. Then
$$
 \Xi=K^+\Psi+(1-K^+K)\Upsilon
$$ {#eq-lift}
is isotropic, and $K\Xi=\Psi$ almost surely.

(b) Let $F$ satisfy [H1]{.usehyp} on $\mathbb C^{d}$, let $K$ be any $d\times n$ matrix, and let $(F\circ K)(\psi)=F(K\psi)$. Then $F\circ K$ satisfies [H1]{.usehyp} on $\mathbb C^n$, and for every $\rho\ge0$ on $\mathbb C^n$
$$
 R_F(K\rho K^\dagger)=R_{F\circ K}(\rho).
$$
The optimal preparations of $K\rho K^\dagger$ for $F$ are, in distribution, the images $K\Psi$ of the optimal preparations $\Psi$ of $\rho$ for $F\circ K$.

:::

::: proof

::: {.step #p2-s1}

Part (a).

::: pf

$\mathbb E\,K\Xi\Xi^\dagger K^\dagger=KK^\dagger$. For the converse let $Q$ be the projector onto the orthogonal complement of the range of $K$. Then $\mathbb E\|Q\Psi\|^2=\operatorname{tr}QKK^\dagger=0$, so $\Psi$ lies in the range almost surely and $KK^+\Psi=\Psi$. Since $K(1-K^+K)=0$, $K\Xi=\Psi$. In $\mathbb E\,\Xi\Xi^\dagger$ the cross terms contain the factor $\mathbb E\Upsilon=0$, by independence. The rest is $K^+KK^\dagger(K^+)^\dagger+(1-K^+K)=K^+K(K^+K)^\dagger+(1-K^+K)=1$.

:::
:::

::: {.step #p2-s2}

The preparations of $K\rho K^\dagger$ are, in distribution, the $K\Psi$ with $\Psi$ a preparation of $\rho$.

::: pf

$K\Psi$ has covariance $K\rho K^\dagger$. Conversely, let $\Psi'$ be a preparation of $K\rho K^\dagger=(K\sqrt\rho)(K\sqrt\rho)^\dagger$. By [step 1](#p2-s1), after adjoining an independent $\Upsilon$, there is an isotropic $\Xi$ with $K\sqrt\rho\,\Xi=\Psi'$. Put $\Psi=\sqrt\rho\,\Xi$.

:::
:::

::: {.step .qed}

::: pf

$F\circ K$ is homogeneous and lower semicontinuous because $K$ is linear and continuous and $F(0)=0$. By [step 2](#p2-s2) both sides of (b) are the least value of $\mathbb EF(K\Psi)$ over the same $\Psi$.

:::
:::
:::

With $\rho=1$ and $K=\sqrt\rho$ this reads $R_F(\rho)=R_{F\circ\sqrt\rho}(1)$: every roof is a problem about isotropic vectors. On states, with $t=\operatorname{tr}K\rho K^\dagger>0$ the success probability of the filter $K$, (b) says that the roof of $f$ at the filtered state is $R_{F\circ K}(\rho)/t$. No inverse of $K$ is needed.

## Partners

For $\rho,\sigma\ge0$ of any trace the *root fidelity* is
$$
 \sqrt{\operatorname{Fid}}(\rho,\sigma)=\operatorname{tr}|\sqrt\rho\sqrt\sigma|=\operatorname{tr}\bigl(\sqrt\rho\,\sigma\sqrt\rho\bigr)^{1/2},
$$
the sum of the singular values of $\sqrt\rho\sqrt\sigma$, and $\operatorname{Fid}$ is its square. For $\rho=\psi\psi^\dagger$, $\sigma=\varphi\varphi^\dagger$ it is $|\langle\psi|\varphi\rangle|$. The Bures distance is $d_B(\rho,\sigma)=\min_U\|\sqrt\sigma U-\sqrt\rho\|_2$ over unitaries $U$, as in the dictionary, here for all positive semidefinite matrices. Since the greatest value of $\operatorname{Re}\operatorname{tr}XU$ over unitaries is $\operatorname{tr}|X|$ (singular value decomposition),
$$
 d_B(\rho,\sigma)^2=\operatorname{tr}\rho+\operatorname{tr}\sigma-2\sqrt{\operatorname{Fid}}(\rho,\sigma).
$$ {#eq-bures}

::: {.statement title="3. Every preparation has a partner"}

Let $\rho,\sigma\ge0$ on $\mathbb C^d$.

(a) Let $\Psi$ be any preparation of $\rho$, optimal for some cost or not, and let $\Upsilon$ be isotropic in $\mathbb C^d$, of mean zero and independent of $\Psi$. There are matrices $T,T'$, depending only on $\rho$ and $\sigma$, such that $\Phi=T\Psi+T'\Upsilon$ is a preparation of $\sigma$ with
$$
 \mathbb E\langle\Psi|\Phi\rangle=\sqrt{\operatorname{Fid}}(\rho,\sigma),\qquad
 \mathbb E\|\Psi-\Phi\|^2=\operatorname{tr}\rho+\operatorname{tr}\sigma-2\sqrt{\operatorname{Fid}}(\rho,\sigma)=d_B(\rho,\sigma)^2 .
$$ {#eq-partner}
If $\rho$ has full rank, then $T'=0$, and $T=\rho^{-1/2}(\sqrt\rho\,\sigma\sqrt\rho)^{1/2}\rho^{-1/2}$ is positive semidefinite. The partner is then a function of $\Psi$, on the same probability space.

(b) None does better. If $\Psi$ and $\Phi$ are preparations of $\rho$ and $\sigma$ on one probability space, then $|\mathbb E\langle\Psi|\Phi\rangle|\le\sqrt{\operatorname{Fid}}(\rho,\sigma)$ and $\mathbb E\|\Psi-\Phi\|^2\ge d_B(\rho,\sigma)^2$.

(c) The same for lists. Let $\sum_k\psi_k\psi_k^\dagger=\rho$ and append $d$ zero vectors to the list. There is a list $\varphi_k$, of the same length, with $\sum_k\varphi_k\varphi_k^\dagger=\sigma$, $\sum_k\langle\psi_k|\varphi_k\rangle=\sqrt{\operatorname{Fid}}(\rho,\sigma)$ and $\sum_k\|\psi_k-\varphi_k\|^2=d_B(\rho,\sigma)^2$. If $\rho$ has full rank, no zero vectors are needed.

:::

::: proof

::: {.step #p3-s1}

There are square matrices $K=\sqrt\rho$ and $L$ with $LL^\dagger=\sigma$ and $K^\dagger L=(\sqrt\rho\,\sigma\sqrt\rho)^{1/2}$.

::: pf

By the polar decomposition $\sqrt\rho\sqrt\sigma=|(\sqrt\rho\sqrt\sigma)^\dagger|\,W$ with $W$ unitary, and $|(\sqrt\rho\sqrt\sigma)^\dagger|=(\sqrt\rho\,\sigma\sqrt\rho)^{1/2}$. Put $L=\sqrt\sigma\,W^\dagger$.

:::
:::

::: {.step #p3-s2}

Part (a).

::: pf

Take $\Xi$ from @eq-lift for $K=\sqrt\rho$ and put $\Phi=L\Xi$, that is $T=LK^+$ and $T'=L(1-K^+K)$. Then $\Phi$ has covariance $LL^\dagger=\sigma$, and $\mathbb E\langle\Psi|\Phi\rangle=\mathbb E\langle K\Xi|L\Xi\rangle=\operatorname{tr}K^\dagger L=\sqrt{\operatorname{Fid}}$. Expand $\|\Psi-\Phi\|^2$ and use @eq-bures. If $\rho$ has full rank, $1-K^+K=0$ and $T=K^{-1}(K^\dagger L)K^{-1}$.

:::
:::

::: {.step #p3-s3}

Part (b).

::: pf

Let the $2d\times2d$ matrix $\Gamma$ be the covariance of the joint vector $(\Psi,\Phi)$, and write its square root as two $d\times2d$ blocks, $K'$ above $L'$. Then $K'K'^\dagger=\rho$, $L'L'^\dagger=\sigma$, and $\mathbb E\,\Phi\Psi^\dagger=L'K'^\dagger$. The columns of $K'$ lie in the range of $\rho$, so $K'=\sqrt\rho\,A$ with $A=(\sqrt\rho)^+K'$, and $AA^\dagger$ is a projector. In the same way $L'=\sqrt\sigma\,B$. So $\mathbb E\langle\Psi|\Phi\rangle=\operatorname{tr}L'K'^\dagger=\operatorname{tr}\bigl(\sqrt\rho\sqrt\sigma\,BA^\dagger\bigr)$, where $BA^\dagger$ has operator norm at most $1$. In the singular value decomposition of $\sqrt\rho\sqrt\sigma$ the modulus of this trace is at most the sum of the singular values. The bound on $\mathbb E\|\Psi-\Phi\|^2$ follows by expansion and @eq-bures.

:::
:::

::: {.step .qed}

::: pf

For (c) take $K,L$ from [step 1](#p3-s1), $v_k=K^+\psi_k$ for the given vectors and $v_k=(1-K^+K)e_j$, $j=1,\dots,d$, for the appended ones. Then $\sum_kv_kv_k^\dagger=K^+K+(1-K^+K)=1$, and $Kv_k=\psi_k$ for the given vectors and $0$ for the appended ones. Put $\varphi_k=Lv_k$. The sums are $LL^\dagger=\sigma$ and $\operatorname{tr}K^\dagger L$. With [steps 2](#p3-s2) and [3](#p3-s3) this is the statement.

:::
:::
:::

**The noise is needed at singular $\rho$.** For $\rho=|0\rangle\langle0|$ the constant $\Psi=|0\rangle$ is a preparation, and a function of it has rank one. A partner for $\sigma=1/2$ is $\Phi=(|0\rangle\pm|1\rangle)/\sqrt2$ with a fair coin. In the applications below one may always enlarge the probability space by an independent $\Upsilon$. This changes no expectation of the original vectors.

## The largest ratio of fidelity to roof

Under [H3]{.usehyp} define the *polar* of $F$ by
$$
 F^*(\psi)=\max_{\varphi\ne0}\frac{|\langle\varphi|\psi\rangle|^2}{F(\varphi)},\qquad\text{with }1/\infty=0,
$$ {#eq-polar}
and let $R^{\max}_{G}(\rho)=\max\{\mathbb EG(\Psi):\mathbb E\,\Psi\Psi^\dagger=\rho\}=-R_{-G}(\rho)$ be the greatest average of a continuous $G$ (the concave roof).

::: {.statement title="4. The polar of a roof is the concave roof of the polar"}

Assume [H3]{.usehyp}. Then $F^*$ is finite and continuous, and for every $\rho\ge0$
$$
 \max_{\sigma\ge0,\ \sigma\ne0}\ \frac{\operatorname{Fid}(\rho,\sigma)}{R_F(\sigma)}=R^{\max}_{F^*}(\rho).
$$ {#eq-polar-theorem}
The ratio does not change when $\sigma$ is scaled, so the maximum may be taken over states.

:::

**This is known up to normalisation.** Streltsov, Kampermann and Bruß (arXiv:1006.3077), Appendix A, Theorem 2, Eq. (A5), prove that the greatest fidelity of $\rho$ with a member of the convex set $C$ generated by a set $X$ of states is the greatest average of $\max_{x\in X}\operatorname{Fid}(\cdot,x)$ over decompositions of $\rho$. Regula (arXiv:1707.06298), Proposition 23, Eq. (93), restates it for the convex hull of any set of free pure states. Take for $X$ the matrices $\varphi\varphi^\dagger/F(\varphi)$. Then $\{\sigma:R_F(\sigma)\le1\}$ is the convex hull of $X$ and $0$, and $\max_{x\in X}\operatorname{Fid}(\psi\psi^\dagger,x)=F^*(\psi)$. Their theorem is stated for sets of states, of trace one. Their argument, purifications and the inequality of Cauchy and Schwarz, does not use the trace. The proof below is the same argument in the present language.

::: proof

::: {.step #p4-s1}

$F^*$ is well defined, finite and continuous, and $F^*(z\psi)=|z|^2F^*(\psi)$. Also $|\langle\varphi|\psi\rangle|^2\le F(\varphi)F^*(\psi)$ whenever $F(\varphi)<\infty$, and $R_F(\sigma)>0$ for $\sigma\neq0$.

::: pf

Let $c>0$ be the least value of $F$ on the unit sphere. It is attained by lower semicontinuity and positive by [H3]{.usehyp}. The quotient in @eq-polar does not change when $\varphi$ is scaled, so take $\|\varphi\|=1$. There $1/F$ is upper semicontinuous with values in $[0,1/c]$, so the quotient attains its maximum. The function $\sqrt{F^*}$ is a supremum of seminorms $|\langle\varphi|\psi\rangle|/\sqrt{F(\varphi)}\le\|\psi\|/\sqrt c$. So it is a seminorm bounded by $\|\psi\|/\sqrt c$, hence continuous. The inequality is the definition for $\varphi\ne0$ and trivial for $\varphi=0$. Finally $R_F(\sigma)\ge c\operatorname{tr}\sigma$.

:::
:::

::: {.step #p4-s2}

$\operatorname{Fid}(\rho,\sigma)\le R_F(\sigma)\,R^{\max}_{F^*}(\rho)$ if $R_F(\sigma)<\infty$. If $R_F(\sigma)=\infty$ the ratio is $0$.

::: pf

Let $\Phi$ be an optimal preparation of $\sigma$ (Statement 1) and $\Psi$ its partner for $\rho$ (Statement 3(a) with the two states exchanged). $F(\Phi)$ is finite almost surely. By [step 1](#p4-s1) and Cauchy and Schwarz
$$
 \sqrt{\operatorname{Fid}}(\rho,\sigma)=\mathbb E\langle\Phi|\Psi\rangle\le\mathbb E\sqrt{F(\Phi)F^*(\Psi)}\le\sqrt{\mathbb EF(\Phi)\ \mathbb EF^*(\Psi)}\le\sqrt{R_F(\sigma)\,R^{\max}_{F^*}(\rho)} .
$$

:::
:::

::: {.step #p4-s3}

If $S=R^{\max}_{F^*}(\rho)>0$, equality holds for some $\sigma\ne0$.

::: pf

By Statement 1(a), applied to the continuous cost $-F^*$, there is an optimal $\Psi$ with finitely many values. For a value $\psi$ with $F^*(\psi)>0$ let $\varphi$ be a maximiser in @eq-polar. Then $F(\varphi)<\infty$. Put $\hat\varphi=\varphi\,\langle\varphi|\psi\rangle/F(\varphi)$. Then $\langle\hat\varphi|\psi\rangle=F(\hat\varphi)=|\langle\varphi|\psi\rangle|^2/F(\varphi)=F^*(\psi)$. If $F^*(\psi)=0$ put $\hat\varphi=0$. Let $\Phi=\hat\varphi$ when $\Psi=\psi$, and let $\sigma$ be the covariance of $\Phi$. Then $\mathbb E\langle\Phi|\Psi\rangle=\mathbb EF(\Phi)=S$. So $\sigma\ne0$, $R_F(\sigma)\le S$, and $\sqrt{\operatorname{Fid}}(\rho,\sigma)\ge S$ by Statement 3(b). The ratio is at least $S^2/S=S$.

:::
:::

::: {.step .qed}

::: pf

If $S>0$, [steps 2](#p4-s2) and [3](#p4-s3). If $S=0$, [step 2](#p4-s2) shows that the ratio is $0$ for every $\sigma\ne0$.

:::
:::
:::

**Two costs.** *(i)* Let $F(\psi)=\|\psi\|^2$ if the ray of $\psi$ lies in a closed nonempty set $Z$, and $+\infty$ otherwise. For a state $\sigma$, $R_F(\sigma)=1$ if $\sigma$ is a mixture of members of $Z$, and $+\infty$ if not. So the greatest fidelity of $\rho$ with a mixture of members of $Z$ is the greatest average of the largest overlap with $Z$. For the product states this is Theorem 1, Eq. (17), of Streltsov, Kampermann and Bruß. *(ii)* Let $F(\psi)=\langle\psi|A|\psi\rangle$ with $A>0$. Then $F^*(\psi)=\langle\psi|A^{-1}|\psi\rangle$, and $\operatorname{Fid}(\rho,\sigma)\le\operatorname{tr}(A\sigma)\operatorname{tr}(A^{-1}\rho)$ with equality at $\sigma=A^{-1}\rho A^{-1}$.

## The slope

The gradient of $F$ at $\psi$ is the vector $\nabla F(\psi)$ with $F(\psi+v)=F(\psi)+\operatorname{Re}\langle\nabla F(\psi)|v\rangle+o(\|v\|)$, if there is one. Then $F$ is *differentiable* at $\psi$. Under [H2]{.usehyp} it is always differentiable at $0$, with gradient $0$, because $|F(\psi)|\le M\|\psi\|^2$. The *slope* of a function $R$ of positive semidefinite matrices at $\rho$ is its greatest rate of change per unit of Bures distance,
$$
 |\nabla R|(\rho)=\limsup_{\sigma\to\rho,\ \sigma\ne\rho}\frac{|R(\sigma)-R(\rho)|}{d_B(\rho,\sigma)} .
$$
If $\operatorname{tr}\rho=1$ and only $\sigma$ with $\operatorname{tr}\sigma=1$ are admitted, write $|\nabla_1R|(\rho)$, with the value $0$ for $d=1$, where there is no such $\sigma\ne\rho$. For $\rho=\psi\psi^\dagger$ and $\sigma=\varphi\varphi^\dagger$, $d_B$ is the least distance between $\psi$ and $e^{i\alpha}\varphi$.

::: {.hyp #H4}

*Smooth contact.* [H2]{.usehyp} holds, $\rho$ has full rank $d$, and some optimal preparation of $\rho$ has finitely many values, at each of which $F$ is differentiable.

:::

[H4]{.usehyp} holds for every $\rho$ of full rank if $F$ is differentiable at all $\psi$, by Statement 1(a).

::: {.statement title="5. The slope of a roof"}

Assume [H4]{.usehyp}.

(a) There is exactly one Hermitian $H$ with $\langle\psi|H|\psi\rangle\le F(\psi)$ for all $\psi$ and $\operatorname{tr}H\rho=R_F(\rho)$. $R_F$ is differentiable at $\rho$, with $R_F(\sigma)=R_F(\rho)+\operatorname{tr}H(\sigma-\rho)+o(\|\sigma-\rho\|_2)$.

(b) Let $\Psi$ be any optimal preparation of $\rho$ such that $F$ is almost surely differentiable at $\Psi$. Then $\nabla F(\Psi)=2H\Psi$ almost surely, and
$$
 |\nabla R_F|(\rho)^2=4\operatorname{tr}H^2\rho=\mathbb E\|\nabla F(\Psi)\|^2 .
$$ {#eq-slope}

(c) If $\operatorname{tr}\rho=1$, then $|\nabla_1R_F|(\rho)^2=\mathbb E\|\nabla F(\Psi)\|^2-4R_F(\rho)^2$. If moreover $\|\Psi\|=1$, let $\nabla f(\psi)$ be the component of $\nabla F(\psi)$ orthogonal to $\psi$. Then
$$
 |\nabla_1R_F|(\rho)^2=\mathbb E\|\nabla f(\Psi)\|^2+4\operatorname{Var}f(\Psi).
$$ {#eq-slope-states}

:::

::: proof

::: {.step #p5-s1}

Let $H$ be as in (a); one exists by Statement 1(d). For $\Psi$ as in (b), $F(\Psi)=\langle\Psi|H|\Psi\rangle$ and $\nabla F(\Psi)=2H\Psi$ almost surely. Hence $2H\rho=\mathbb E\,\nabla F(\Psi)\Psi^\dagger$ and $\mathbb E\|\nabla F(\Psi)\|^2=4\operatorname{tr}H^2\rho$. $H$ is unique.

::: pf

$g(\psi)=F(\psi)-\langle\psi|H|\psi\rangle$ is nonnegative and $\mathbb Eg(\Psi)=0$. So $g(\Psi)=0$ almost surely, and at such a value $g$ has a minimum. Where $g$ is differentiable its gradient $\nabla F(\psi)-2H\psi$ is zero there. Multiply by $\Psi^\dagger$, or take the squared length, and average. For uniqueness take the preparation of [H4]{.usehyp}. It does not depend on $H$, and $\rho$ is invertible, so the identity for $2H\rho$ determines $H$.

:::
:::

::: {.step #p5-s2}

$0\le R_F(\sigma)-\operatorname{tr}H\sigma=o(\|\sigma-\rho\|_2)$. This is (a).

::: pf

The first inequality is the average of $\langle\cdot|H|\cdot\rangle\le F$. For the second, let $X=\rho^{-1/2}(\sigma-\rho)\rho^{-1/2}$, small, and $T=\rho^{1/2}(1+X)^{1/2}\rho^{-1/2}$. Then $T\rho T^\dagger=\sigma$, and $\|T-1\|\le C\|\sigma-\rho\|_2$ with $C$ depending on $\rho$. Let $\Psi$ be the preparation of [H4]{.usehyp}, with values $\psi_i$ and probabilities $p_i$. $T\Psi$ is a preparation of $\sigma$, so $R_F(\sigma)\le\mathbb EF(T\Psi)=\operatorname{tr}H\sigma+\sum_ip_ig(T\psi_i)$. By [step 1](#p5-s1) $g$ and its gradient vanish at $\psi_i$, so $g(T\psi_i)=o(\|T-1\|)$. The sum is finite.

:::
:::

::: {.step #p5-s3}

Let $R$ be differentiable at $\rho$, of full rank, with derivative $\Delta\mapsto\operatorname{tr}H\Delta$. Then $|\nabla R|(\rho)=2\|H\sqrt\rho\|_2$. If $\operatorname{tr}\rho=1$, then $|\nabla_1R|(\rho)=2\|(H-\operatorname{tr}H\rho)\sqrt\rho\|_2$.

::: pf

Put $K=\sqrt\rho$ and $\delta=d_B(\rho,\sigma)$, and choose $L$ with $LL^\dagger=\sigma$ and $\|L-K\|_2=\delta$. From $\sigma-\rho=(L-K)K^\dagger+K(L-K)^\dagger+(L-K)(L-K)^\dagger$ one gets $\|\sigma-\rho\|_2=O(\delta)$ and
$$
 R(\sigma)-R(\rho)=2\operatorname{Re}\operatorname{tr}(HK)^\dagger(L-K)+o(\delta).
$$ {#eq-first-order}
So the slope is at most $2\|HK\|_2$. If $HK\ne0$ take $L=K+\varepsilon HK$ and $\sigma=LL^\dagger$. The change is $2\varepsilon\|HK\|_2^2+O(\varepsilon^2)+o(\varepsilon)$ and $\delta\le\varepsilon\|HK\|_2$, so the ratio has lower limit at least $2\|HK\|_2$ as $\varepsilon\downarrow0$. On matrices of trace one, $\operatorname{tr}(\sigma-\rho)=0$, so $H$ may be replaced by $H_0=H-\operatorname{tr}H\rho$ in @eq-first-order. This gives the upper bound. For the lower bound normalise $L=K+\varepsilon H_0K$ to $\|L\|_2=1$. Since $\operatorname{tr}K^\dagger H_0K=0$, its norm was $1+O(\varepsilon^2)$, and the estimate is as before.

:::
:::

::: {.step .qed}

::: pf

$\|H\sqrt\rho\|_2^2=\operatorname{tr}H^2\rho$ and $\|(H-\operatorname{tr}H\rho)\sqrt\rho\|_2^2=\operatorname{tr}H^2\rho-(\operatorname{tr}H\rho)^2$ for $\operatorname{tr}\rho=1$. With [steps 1](#p5-s1), [2](#p5-s2) and [3](#p5-s3) this is (b) and the first formula in (c). For the second, homogeneity gives $\langle\psi|\nabla F(\psi)\rangle=2F(\psi)$: the real part is the derivative along $\psi$, and the imaginary part is zero because $F$ does not change with the phase. So for unit vectors $\|\nabla F(\psi)\|^2=4f(\psi)^2+\|\nabla f(\psi)\|^2$. Average and use $\mathbb Ef(\Psi)=R_F(\rho)$.

:::
:::
:::

*Why the term $4R_F^2$.* For $F=\|\psi\|^2$ the roof is the trace. Its slope on all positive matrices is $2$ at a state, and $\mathbb E\|\nabla F(\Psi)\|^2=4$. On states it is constant, and $4-4=0$.

*What is not covered.* Singular $\rho$, and costs with a kink at an optimal value. For $F=2|\psi_1\psi_2|$ at $\rho=1/2$ the values $|0\rangle,|1\rangle$ are optimal, $F$ is not differentiable there, and $H$ is not unique.

## The flow

For $t>0$ put
$$
 Q_tF(\psi)=\min_{\varphi}\Bigl[F(\varphi)+\frac{\|\psi-\varphi\|^2}t\Bigr],\qquad
 Q_tR(\rho)=\min_{\sigma\ge0}\Bigl[R(\sigma)+\frac{d_B(\rho,\sigma)^2}t\Bigr].
$$ {#eq-flow}
This is the Hopf-Lax formula: pay the cost at a nearby point and a penalty for the distance.

::: {.statement title="6. The flow commutes with the roof"}

Assume [H1]{.usehyp} with $\kappa$ from @eq-kappa, and let $t>0$, $t\kappa<1$.

(a) Both minima in @eq-flow are attained, for $R=R_F$. $Q_tF$ satisfies [H2]{.usehyp}, and for every $\rho\ge0$
$$
 R_{Q_tF}(\rho)=Q_tR_F(\rho).
$$

(b) The range of $t$ is exact. If $\kappa>0$ and $t\kappa>1$, both sides of @eq-flow, read as infima, are $-\infty$ at every $\psi$ and every $\rho$. If $t\kappa=1$, then $Q_tF(\psi)=-\infty$ at every $\psi\ne0$ with $F(\psi)=-\kappa\|\psi\|^2$, so $Q_tF$ is not a cost.

(c) Let $\rho$ have full rank and write $R_t=R_{Q_tF}$. Then $R_t$ is differentiable at $\rho$. With $H=H_t(\rho)$ its derivative, in the sense of Statement 5(a), the minimiser in $Q_tR_F(\rho)$ is unique and equal to
$$
 \sigma=(1-tH)\rho(1-tH),\qquad d_B(\rho,\sigma)^2=t^2\operatorname{tr}H^2\rho .
$$ {#eq-minimiser}
If $\Phi$ is an optimal preparation of $\sigma$ for $F$ and $\Psi$ a partner for $\rho$, then $\Psi$ is optimal for $Q_tF$ and $\Phi=(1-tH)\Psi$ almost surely.

(d) At every $\rho$ of full rank and every $t>0$ with $t\kappa<1$, $R_t(\rho)$ is differentiable in $t$, and
$$
 \partial_tR_t+\operatorname{tr}\rho H_t^2=0,\qquad\text{that is}\qquad \partial_tR_t+\tfrac14|\nabla R_t|^2=0 .
$$ {#eq-hj}

:::

::: proof

::: {.step #p6-s1}

The minimum in $Q_tF(\psi)$ is attained, and $Q_tF$ satisfies [H2]{.usehyp}.

::: pf

By @eq-kappa the bracket is at least $(1/t-\kappa)\|\varphi\|^2-2\|\varphi\|\|\psi\|/t$, and at $\varphi=0$ it is $\|\psi\|^2/t$. Since $1/t>\kappa$, only $\varphi$ in a ball matter, whose radius depends on $\|\psi\|$ and stays bounded for bounded $\psi$. The bracket is lower semicontinuous in $\varphi$, so the minimum is attained and finite. Replacing $\varphi$ by $z\varphi$ gives $Q_tF(z\psi)=|z|^2Q_tF(\psi)$ for $z\neq0$, and by the bound $Q_tF(0)=0$. If $\varphi$ is a minimiser for $\psi$, then $Q_tF(\psi')-Q_tF(\psi)\le(\|\psi'-\varphi\|^2-\|\psi-\varphi\|^2)/t$. Exchange $\psi$ and $\psi'$. So $Q_tF$ is Lipschitz on bounded sets.

:::
:::

::: {.step #p6-s2}

Let $J$ be the infimum of $\mathbb E[F(\Phi)+\|\Psi-\Phi\|^2/t]$ over all pairs $(\Psi,\Phi)$ on a common probability space with $\Psi$ a preparation of $\rho$. Then $J=R_{Q_tF}(\rho)$, and $J$ is attained.

::: pf

For every pair the expectation is at least $\mathbb EQ_tF(\Psi)\ge R_{Q_tF}(\rho)$. For equality let $\Psi$ be optimal for $Q_tF$ with finitely many values (Statement 1(a)), and for each value $\psi$ let $\Phi$ be a minimiser in $Q_tF(\psi)$.

:::
:::

::: {.step #p6-s3}

Also $J=Q_tR_F(\rho)$, and the minimum over $\sigma$ is attained. This proves (a).

::: pf

If $\Phi$ has covariance $\sigma$, the expectation is at least $R_F(\sigma)+d_B(\rho,\sigma)^2/t$ by Statement 3(b). Conversely let $R_F(\sigma)<\infty$. Take an optimal $\Phi$ for $\sigma$ and its partner $\Psi$ for $\rho$, from Statement 3(a) with the two states exchanged. The expectation equals $R_F(\sigma)+d_B(\rho,\sigma)^2/t$. So $J$ is the infimum in $Q_tR_F(\rho)$. The covariance of the $\Phi$ in the attained pair of [step 2](#p6-s2) is a minimiser.

:::
:::

::: {.step #p6-s4}

Part (b).

::: pf

Let $\varphi_0$ be a unit vector with $F(\varphi_0)=-\kappa$ and $s>0$. At $\varphi=s\varphi_0$ the bracket is $s^2(1/t-\kappa)-2s\operatorname{Re}\langle\psi|\varphi_0\rangle/t+\|\psi\|^2/t$. If $t\kappa>1$ it tends to $-\infty$ as $s\to\infty$. In the same way, at $\sigma=s^2\varphi_0\varphi_0^\dagger$ the second bracket is at most $-\kappa s^2+(\sqrt{\operatorname{tr}\rho}+s)^2/t$. If $t\kappa=1$ and $\psi$ is a multiple of $\varphi_0$, choose the phase of $\varphi_0$ so that $\langle\psi|\varphi_0\rangle=\|\psi\|$. The bracket is $-2s\|\psi\|/t+\|\psi\|^2/t$.

:::
:::

::: {.step #p6-s5}

Part (c).

::: pf

By [step 1](#p6-s1) and Statement 1(d) there is a Hermitian $H$ with $\langle\psi|H|\psi\rangle\le Q_tF(\psi)$ for all $\psi$ and $\operatorname{tr}H\rho=R_t(\rho)$. Let $\sigma$ be any minimiser, $\Phi$ any optimal preparation of it and $\Psi$ a partner. By [step 3](#p6-s3)
$$
 R_t(\rho)=\mathbb E\Bigl[F(\Phi)+\frac{\|\Psi-\Phi\|^2}t\Bigr]\ge\mathbb EQ_tF(\Psi)\ge\mathbb E\langle\Psi|H|\Psi\rangle=R_t(\rho).
$$
So $\Psi$ is optimal for $Q_tF$. Moreover, almost surely the smooth function $F(\Phi)+\|\psi-\Phi\|^2/t-\langle\psi|H|\psi\rangle$ of $\psi$, which is nowhere negative, is zero at $\psi=\Psi$. Its gradient there is zero: $(\Psi-\Phi)/t=H\Psi$. So $\Phi=(1-tH)\Psi$. Then $tH\rho=\mathbb E(\Psi-\Phi)\Psi^\dagger$, which determines $H$, since $\rho$ is invertible and the pair was chosen without reference to $H$. Every minimiser is therefore $\sigma=\mathbb E\,\Phi\Phi^\dagger=(1-tH)\rho(1-tH)$ with the same $H$. And $d_B(\rho,\sigma)^2=\mathbb E\|\Psi-\Phi\|^2=t^2\operatorname{tr}H^2\rho$.

It remains to verify [H4]{.usehyp} for the cost $Q_tF$. Let $\Psi$ be optimal for $Q_tF$ with finitely many values, $\psi_0$ one of them, and $\varphi_0$ a minimiser in $Q_tF(\psi_0)$. Then
$$
 \langle\psi|H|\psi\rangle\le Q_tF(\psi)\le F(\varphi_0)+\|\psi-\varphi_0\|^2/t ,
$$
with equality on both sides at $\psi_0$. The two outer functions are smooth and their difference has a minimum at $\psi_0$, so they have the same gradient there, and $Q_tF$ between them is differentiable at $\psi_0$. Statement 5(a) gives the differentiability of $R_t$, with this $H$.

:::
:::

::: {.step #p6-s6}

Part (d).

::: pf

Fix $\rho$, put $s=1/t\in(\kappa,\infty)$, $a(s)=\min_\sigma[R_F(\sigma)+s\,d_B(\rho,\sigma)^2]=R_{1/s}(\rho)$ and $D(s)=d_B(\rho,\sigma_s)^2$ with $\sigma_s$ the unique minimiser of [step 5](#p6-s5). Using $\sigma_s$ as a trial matrix at $s'$, and conversely, gives
$$
 (s'-s)D(s')\le a(s')-a(s)\le(s'-s)D(s).
$$ {#eq-two-sided}
$D$ is continuous. Let $s_n\to s$. The $\sigma_{s_n}$ are bounded, because $R_F(\sigma)\ge-\kappa\operatorname{tr}\sigma$ and $d_B(\rho,\sigma)\ge\sqrt{\operatorname{tr}\sigma}-\sqrt{\operatorname{tr}\rho}$, while $a(s_n)\le s_n\operatorname{tr}\rho$ (take $\sigma=0$) and $s>\kappa$. Let $\sigma_*$ be a limit point. $D$ is bounded along the sequence, so $a(s_n)\to a(s)$ by @eq-two-sided. $R_F$ is lower semicontinuous (Statement 1(b)) and $d_B$ is continuous, so $R_F(\sigma_*)+s\,d_B(\rho,\sigma_*)^2\le a(s)$. Hence $\sigma_*=\sigma_s$ by uniqueness, and $D(s_n)\to D(s)$. Now @eq-two-sided gives $a'(s)=D(s)$. With $s=1/t$ and @eq-minimiser, $\partial_tR_t=-t^{-2}D=-\operatorname{tr}H_t^2\rho$. The second form is @eq-slope, for the cost $Q_tF$.

:::
:::

::: {.step .qed}

::: pf

[Steps 3](#p6-s3), [4](#p6-s4), [5](#p6-s5) and [6](#p6-s6).

:::
:::
:::

**The same from Statement 4.** With $G=\|\cdot\|^2+tF$, which satisfies [H3]{.usehyp} if $F$ is finite somewhere outside $0$, minimising first over multiples of $\varphi$ gives $Q_tF=(\|\cdot\|^2-G^*)/t$, and minimising over multiples of $\sigma$ gives $Q_tR_F(\rho)=(\operatorname{tr}\rho-\max_\sigma\operatorname{Fid}(\rho,\sigma)/R_G(\sigma))/t$. So (a) is Statement 4 for $G$.

**A quadratic cost.** For $F=\langle\psi|A|\psi\rangle$ and $1+tA>0$ both sides are $\operatorname{tr}A(1+tA)^{-1}\rho$, and $H_t=A(1+tA)^{-1}$ solves $\dot H=-H^2$.

## On the circle {#sec-circle}

Take real amplitudes and $d=2$. Read $\psi=(a,b)$ as the complex number $a+ib$. For a rebit state with Bloch number $m=z+ix$, a preparation is a random point of the plane with
$$
 \mathbb E\,\Psi^2=m,\qquad \mathbb E|\Psi|^2=1,
$$
because $\mathbb E(a^2-b^2)=z$ and $\mathbb E\,2ab=x$. The cost is $F(\psi)=|\psi|^2f(\theta)$, where $\theta=2\arg\psi$ is the Bloch angle. The worked example is
$$
 F(\psi)=2|ab|,\quad f(\theta)=|\sin\theta|,\quad\text{at } m=0.6\,i,\qquad \rho=\begin{pmatrix}0.5&0.3\\0.3&0.5\end{pmatrix}.
$$

**Statement 1.** $R_f(m)=\min\{\mathbb E|\Psi|^2f(2\arg\Psi):\mathbb E\Psi^2=m,\ \mathbb E|\Psi|^2=1\}$, attained with at most three values. *Example.* $R_f(m)=|x|$, since $2|ab|\ge\pm2ab$, and equality holds at the two points $\pm\sqrt{1-x^2}+ix$ of the circle. Here $\Psi=(3,1)/\sqrt{10}$ or $(1,3)/\sqrt{10}$ with a fair coin, the cost is $0.6$, and $H=X$.

**Statement 2.** A real matrix $K$ moves the points of the plane linearly. *Example.* For $K=\operatorname{diag}(1,k)$, $k\ge0$, $F\circ K=kF$. So $R_F(K\rho K^\dagger)=kR_F(\rho)$, and the filtered state has $x'=kx/t$ with $t=(1+z+k^2(1-z))/2$. For $k=1/2$, $t=5/8$ and $x'=0.48$. For $k=0$ the output is $|0\rangle$ and both sides are $0$.

**Statement 3.** For rebits with Bloch numbers $m,n$
$$
 \operatorname{Fid}=\tfrac12\Bigl[1+\operatorname{Re}(\bar mn)+\sqrt{(1-|m|^2)(1-|n|^2)}\Bigr].
$$
This is $\operatorname{tr}\rho\sigma+2\sqrt{\det\rho\det\sigma}$, from $(\operatorname{tr}Y)^2=\operatorname{tr}Y^2+2\det Y$ for $Y=(\sqrt\rho\,\sigma\sqrt\rho)^{1/2}$. *Example.* The partner of the optimal $\Psi$ for $\sigma=1/2$ is $|0\rangle$ when $\Psi=(3,1)/\sqrt{10}$ and $|1\rangle$ when $\Psi=(1,3)/\sqrt{10}$. The pairing is $3/\sqrt{10}$, and $\operatorname{Fid}=\frac12(1+0.8)=0.9$.

**Statement 4.** For $f>0$ on the circle,
$$
 \max_{|n|\le1}\frac{1+\operatorname{Re}(\bar mn)+\sqrt{(1-|m|^2)(1-|n|^2)}}{2R_f(n)}
$$
is the height over $m$ of the upper hull of the curve $f^*(\theta)=\max_\alpha\frac{1+\cos(\theta-\alpha)}{2f(\alpha)}$. *Example.* The cost $|\sin\theta|$ has zeros, so take $G=\|\cdot\|^2+tF$ with $t=\frac14$, that is $1+\frac14|\sin\theta|$. Both sides are $68/75$ at $m=0.6\,i$. The maximiser $\sigma$ has eigenvalues $64/125$ and $16/45$ in the eigenbasis of $X$, before normalisation.

**Statement 5.** At $|m|<1$ let the optimal angles be $\theta_j$, with $f$ differentiable there, and let $b=\nabla R_f(m)$ be the ordinary gradient in the disc. Moving $\psi$ by a unit length changes $\theta$ by $2$, so $\|\nabla f\|=2|f'(\theta)|$, and
$$
 |\nabla R_F|^2=4\,\mathbb E\bigl[f^2+f'^2\bigr],\qquad
 |\nabla_1R_F|^2=4\bigl[\,|b|^2-(b\cdot m)^2\bigr]=4\,\mathbb Ef'^2+4\operatorname{Var}f .
$$
One can see the last equality directly. The supporting plane $y=c+b\cdot(\cos\theta,\sin\theta)$ touches $f$ at $\theta_j$, so $f-c$ and $f'$ are there the components of $b$ along the radius and along the tangent, and $(f-c)^2+f'^2=|b|^2$. Average, with $\mathbb Ef-c=b\cdot m$. *Example.* $f=0.6$ and $f'=\pm0.8$ at the two points. The squared slope is $4(0.36+0.64)=4$ on all positive matrices and $4\cdot0.64=2.56$ on states. Directly, along $z=0$ put $x=\sin\alpha$. The eigenvalues $(1\pm\sin\alpha)/2$ are the squares of the cosine and sine of an angle that changes by $d\alpha/2$, so $dR/d(\alpha/2)=2\cos\alpha=1.6$, and $1.6^2=2.56$.

**Statement 6.** On the circle
$$
 Q_tf(\theta)=\frac1t\Bigl[1-\max_\alpha\frac{1+\cos(\theta-\alpha)}{2(1+tf(\alpha))}\Bigr],
$$
and its roof is $\min_n[R_F(\sigma)+d_B^2/t]$. *Example.* For $f=|\sin\theta|$, $\kappa=0$ and every $t>0$ is allowed. On the disc
$$
 R_t(m)=\begin{cases}\dfrac{1-\sqrt{1-x^2}}{2t}&\text{if }t\ge1\text{ or }|x|\le\dfrac{2t}{1+t^2},\\[2ex]\dfrac{|x|-t}{1-t^2}&\text{if }t<1\text{ and }|x|\ge\dfrac{2t}{1+t^2}.\end{cases}
$$ {#eq-round}
The kink of $|x|$ is rounded into an arc of an ellipse, with its two tangents beyond.
*Proof.* Let $\psi=(a,b)$ be a unit vector with $a\ge b\ge0$. Signs do not help $\varphi$, so take $\varphi=(u,v)$ with $u,v\ge0$ and minimise $2uv+((a-u)^2+(b-v)^2)/t$. If $t<1$ this is a convex quadratic with its stationary point at $(1+tX)^{-1}\psi=(a-tb,b-ta)/(1-t^2)$. If $b\ge ta$ that is allowed, with value $\langle\psi|X(1+tX)^{-1}|\psi\rangle=(2ab-t)/(1-t^2)$. Otherwise the minimum is on the boundary, and so it is if $t\ge1$, because the quadratic then has no strict minimum inside. On $v=0$ the least value is $b^2/t$ at $u=a$, and on $u=0$ it is $a^2/t$, not less. For unit $\psi$ on the circle $2ab=|x|$ and $b^2=(1-\sqrt{1-x^2})/2$, and $b=ta$ means $|x|=2t/(1+t^2)$. So @eq-round holds on the circle. The right side depends on $x$ alone. It is convex, since at the join both derivatives in $|x|$ are $1/(1-t^2)$. A convex function lies below the roof, and the two points $\pm\sqrt{1-x^2}+ix$ attain it. ∎

At $t=\frac14$ and $m=0.6\,i$ the second line applies, since $2t/(1+t^2)=8/17$. Then $R_t=\frac{28}{75}$, $H=\frac{16}{15}(X-\frac14)$, and $\sigma=(1-tH)\rho(1-tH)$ is the matrix with eigenvalues $\frac{64}{125},\frac{16}{45}$ found under Statement 4. One has $R_F(\sigma)=\frac{176}{1125}$ and $d_B^2=\frac{61}{1125}=t^2\operatorname{tr}H^2\rho$, and $\frac{176}{1125}+4\cdot\frac{61}{1125}=\frac{28}{75}$. The two vectors $\Psi$ move to $\frac{2\sqrt{10}}{75}(11,1)$ and $\frac{2\sqrt{10}}{75}(1,11)$.

## Is this the natural form?

- *Statements 1 to 3.* We think so. With the weight inside the vector there is one object instead of two, filters need no renormalisation, and singular matrices need no separate case. The price is the independent noise in @eq-lift. Lists avoid it by appending zero vectors.
- *Statement 4* is the inequality $|\langle\varphi|\psi\rangle|^2\le F(\varphi)F^*(\psi)$, averaged. The form with $R_F$ in the denominator is symmetric in the two states and has no convex set in it.
- *Statement 5* is most natural on all positive matrices, where nothing is subtracted. On states the natural form is @eq-slope-states: the squared slope is the mean squared slope of the cost plus four times its variance.
- *Statement 6* is one line about pairs: choose $\Phi$ given $\Psi$, or choose its covariance first. Its proof uses only Statement 3, that every preparation has a partner at the least distance. So it holds for other maps with this property. We did not state it so, because the general form explains less here.

## Prior work

- *The definition.* It is the usual roof with the weights absorbed in the vectors. We call it a formulation, not a result. For finite ensembles the lifting lemma is the unitary freedom of ensembles, see [fd-ensembles]{.node}.
- *Partners.* For $\rho$ and $\sigma$ this is Uhlmann's description of the fidelity as the best overlap of purifications, quoted as Eq. (A6) in Streltsov, Kampermann and Bruß. For real random vectors with their means, Nguyen, Shafiee, Filipović and Kuhn, arXiv:2112.09959, Theorem 1 (credited to Gelbrich) is our 3(b), and Theorem 2 is our 3(a) for $\rho$ of full rank, with the same matrix $T$ in their Eq. (3). They remark that a version holds for singular covariances if the second law is the image of the first under that matrix. The difference is that we allow complex vectors, leave the mean in, and give a partner for every preparation at every rank, with the noise that this needs.
- *Statement 4.* Streltsov, Kampermann and Bruß, arXiv:1006.3077, Theorem 1 and Appendix A, Theorem 2. Regula, arXiv:1707.06298, Proposition 23. See the paragraph after the statement. The general cost is a change of normalisation of their theorem.
- *Statement 5.* We did not find the formula in print. The searches are listed in `explore/book/prior-work-B.md`, Section 3, and `explore/prior-art/wave-08.md`, Section 5. The uniqueness of $H$ for a differentiable cost is [rf-duality]{.node}, Statement 4.
- *Statement 6.* For pure states the flow is a case of Liero, Mielke and Savaré, arXiv:1508.07941, Theorem 8.11, Eqs. (8.45) to (8.47): the Hopf-Lax formula on a cone, applied to a function $\xi(x)r^2$, gives again such a function, and it solves a Hamilton-Jacobi equation. Their $2t$ is our $t$. The commutation with the roof follows from this formula and the partners. We did not find it stated for roofs.

## Checked how

All numbers here are floating point (numerical), except those of the first script. The scripts are in `scratch/bk-costs-pairing/`, their output beside them in `*.out`.

- `bin/light -- .venv/bin/python scratch/bk-costs-pairing/example.py`. Exact, with sympy: the numbers of the worked example under Statements 1 to 6, and @eq-hj for both lines of @eq-round.
- `bin/light -- .venv/bin/python scratch/bk-costs-pairing/pairs.py`. Complex vectors, seed 1. Lifting for 120 matrices of shapes $2\times4$, $4\times2$, $3\times3$, $3\times5$, $4\times4$, singular ones included: error below $2\cdot10^{-14}$. Partners for 140 pairs, singular states included: covariance to $4\cdot10^{-14}$, pairing and distance to $3\cdot10^{-7}$. In 140 random pairs the pairing was at most $0.75$ of the root fidelity. Filters with real $2\times3$ matrices and $3\times3$ matrices of rank two: the two roofs, by linear programmes on grids, agree to $1.4\cdot10^{-4}\|K\|_2^2$, the size of the grid error.
- `bin/light -- .venv/bin/python scratch/bk-costs-pairing/slope.py`. Six random costs of degree three on $\mathbb C^3$, seed 5. The slope along the predicted direction, from recomputed roofs, agrees with @eq-slope to a relative error of $10^{-5}$ and with @eq-slope-states to $2\cdot10^{-5}$. Twelve random directions for each cost never gave more. Optimality was tested by $H\le F$.
- `bin/light -- .venv/bin/python scratch/bk-costs-pairing/flow.py`. Costs on $\mathbb C^3$ finite on seven random rays, negative values allowed, seed 7, ranks 3, 3, 2, 1. The two sides of Statement 4, and those of Statement 6(a), each by its own optimisation, agree to six decimals, with one exception. In the second case the search over ensembles for $R_{Q_tF}$ stopped at $-1.113752$ against $Q_tR_F=-1.131211$. That search only gives an upper bound. The partner ensemble costs $-1.131211$, and the form $H$ has $\operatorname{tr}H\rho=-1.131211$ and lies below $Q_tF$ on 200000 random rays. So the search had stopped at a local minimum. In ten cases of full rank @eq-hj holds to a relative error of $10^{-5}$, and the derivative of $R_t$ is $H$ to $10^{-6}$.
- By hand only: Statement 6(b).

## What is not proved here

- The slope at singular $\rho$ and for costs with kinks at the optimal values. The note `explore/book/flow.md`, consequence 4, has a claim for some of these. It was not examined.
- Lipschitz bounds. They are in `bk-steep`.
- Statement 6(d) at singular $\rho$.

## Proposed dictionary entries

- **Homogeneous cost.** $F(\psi)=\|\psi\|^2f(\psi/\|\psi\|)$, $F(0)=0$, for a cost $f$ on rays. Where a node says so, $f$ is only lower semicontinuous and may take the value $+\infty$. Qubit: $F=2|\psi_1\psi_2|$ for $f=\sqrt{n_x^2+n_y^2}$.
- **Preparation by a random vector, covariance.** A random vector $\Psi$ with $\mathbb E\,\Psi\Psi^\dagger=\rho$. This matrix is its covariance, and the mean is not subtracted. $R_F(\rho)=\min\mathbb EF(\Psi)$, for every $\rho\ge0$. On states it is the convex roof of $f$ ([bk-pairing]{.node}, Statement 1).
- **Isotropic vector.** A random vector with $\mathbb E\,\Xi\Xi^\dagger=1$.
- **Fidelity, root fidelity.** $\sqrt{\operatorname{Fid}}(\rho,\sigma)=\operatorname{tr}|\sqrt\rho\sqrt\sigma|$ for $\rho,\sigma\ge0$, and $\operatorname{Fid}$ is its square. `bk-steep` writes $F(\rho,\sigma)$ for the root fidelity. One of the two should change.
- **Bures distance** (amended). The same formula for all positive semidefinite matrices. $d_B^2=\operatorname{tr}\rho+\operatorname{tr}\sigma-2\sqrt{\operatorname{Fid}}$.
- **Partner.** For preparations $\Psi$ of $\rho$ and $\Phi$ of $\sigma$ on one probability space: $\Phi$ is a partner of $\Psi$ if $\mathbb E\langle\Psi|\Phi\rangle=\sqrt{\operatorname{Fid}}(\rho,\sigma)$.
- **Polar, concave roof.** $F^*$ of @eq-polar, and $R^{\max}_G=-R_{-G}$.
- **Slope.** $|\nabla R|$ over all positive matrices and $|\nabla_1R|$ over states, in the Bures distance.
- **Hopf-Lax flow.** $Q_t$ of @eq-flow, with penalty $\|\psi-\varphi\|^2/t$ (many authors have $2t$).

Local letters: $F$ is not the rate function $F(s)$ of the two-qubit model, $G$ is not a Hessian, $\kappa$ is defined by @eq-kappa.

## References fetched

`refs/regula-2017-convex-geometry-resource-quantification-1707.06298/` (PDF, text, citation). Proposed row for `refs/README.md`: Bartosz Regula, "Convex geometry of quantum resource quantification", arXiv:1707.06298, used in `bk-pairing`, Prop. 23, Eq. (93).
