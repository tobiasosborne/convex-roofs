---
id: "bk-steep"
title: "How fast formation can change"
status: "draft"
depends: "The dictionary (convex roof, root fidelity). [rf-continuity]{.node}, first statement (continuity of a roof, used only to pass to singular states in Statement 5). Winter, arXiv:1507.07775, Proposition 5 (used only in Statement 6). The computations (A), (B), (C) of `src/bk-steep/SPEC.md`."
source: "nodes/bk-steep.md"
---

**What is missing.** The first review (`reviews/bk-steep.md`, GPT-6.2 Sol, 22 December 2026) found no blocker and asks for corrections. Done since: the false sentence before the lemma on filters, the unproved sentence before Statement 6, the credits under "Prior work", and what is trusted in the first program. *Not done:* the derivative of the entropy where the rank changes ([step 2 of Statement 1](#p1-s2)) is used and not justified; the spaces in Statements 5 and 6, also $C$ and the auxiliary pair, are finite-dimensional, and the statements do not say so; the error of the logarithm and exponential in the first program is assumed; the minor points of the review are open. No second review has been made.

Two states at root fidelity $\cos A$ have purifications at angle $A$. Prepare both states by the same measurement on the purifying system. The two preparations are then lists of vectors at angle $A$, and one can walk from one list to the other along a great circle. On the way the mean entanglement $e$ has a speed limit: it changes at most as fast as twice the spread of $\ln(1/p)$ over the Schmidt probabilities $p$, and that spread is bounded once $e$ is known. For qubits this limit is reached by pure states on the rebit circle, at every distance.

::: {.hyp #H1}

$A$ and $B$ have dimensions $m\le n$, $2\le m<\infty$, $n<\infty$. Entropies in the proofs are in nats; a bound in nats becomes one in bits on division by $\ln2$. $S(\psi)$ is the entropy of Alice's part of the unit vector $\psi$. $E_F(\rho)=\min\sum_k\|\chi_k\|^2S(\chi_k)$ over finite lists of vectors with $\sum_k\chi_k\chi_k^\dagger=\rho$, where $S(\chi)$ means $S(\chi/\|\chi\|)$. The root fidelity is $F(\rho,\sigma)=\operatorname{tr}|\sqrt\rho\sqrt\sigma|=\cos A$, $0\le A\le\pi/2$.

:::

A *list* is a finite list $\chi=(\chi_k)$ of vectors with $\sum_k\|\chi_k\|^2=1$. It is a unit vector in a larger space. Write $e(\chi)=\sum_k\|\chi_k\|^2S(\chi_k)$. Draw $k$ with probability $\|\chi_k\|^2$, then a Schmidt index $i$ with the Schmidt probability $p_{k,i}$ of $\chi_k/\|\chi_k\|$, and put $X=\ln(1/p_{k,i})$. Then $e(\chi)=\mathbb E X$. Let
$$
 v_m(e)=\max\operatorname{Var}X
$$
over all random choices of a probability vector $p\in\mathbb R^m$ followed by an index $i$ drawn from $p$, with $\mathbb EX=e$. So $v_m$ is a function on $[0,\ln m]$.

## The speed limit

::: {.statement title="1. The speed limit"}

Under [H1]{.usehyp} put $T_m(e)=\int_0^e\frac{dx}{2\sqrt{v_m(x)}}$. This is finite and strictly increasing on $[0,\ln m]$. For all states $\rho,\sigma$
$$
 |T_m(E_F(\rho))-T_m(E_F(\sigma))|\le\arccos F(\rho,\sigma).
$$

:::

::: proof

::: {.step #s1}

$v_m$ is continuous on $[0,\ln m]$ and $v_m(e)\ge e(\ln m-e)$. So $T_m$ is finite and strictly increasing.

::: pf

$W(e)=\max\mathbb EX^2$ at $\mathbb EX=e$ is attained, because $(\sum_ip_i\ln\frac1{p_i},\sum_ip_i\ln^2\frac1{p_i})$ is continuous in $p$ and the convex hull of its compact range is compact. For the same reason $W$ is upper semicontinuous. It is concave, and a concave function on a closed interval is lower semicontinuous. So $W$ and $v_m=W-e^2$ are continuous. Mixing the vector $(1,0,\dots)$ and the uniform vector gives a variable with the values $0$ and $\ln m$, mean $e$ and variance $e(\ln m-e)$. The integral of $1/(2\sqrt{x(\ln m-x)})$ over $[0,\ln m]$ is $\pi/2$.

:::
:::

::: {.step #s2}

If $\chi(\theta)$ moves with unit speed on the unit sphere of lists, $e(\theta)=e(\chi(\theta))$ is continuously differentiable and $|e'|\le2\sqrt{v_m(e)}$.

::: pf

Let $s_i$ be the Schmidt coefficients of a vector $\chi_k$ and $\Phi(\chi_k)=\|\chi_k\|^2S(\chi_k)=-\sum_is_i^2\ln(s_i^2/\|\chi_k\|^2)$. This is $\operatorname{tr}f$ of Alice's matrix $\chi_k\chi_k^\dagger$ plus a function of the norm, and $s\mapsto s^2\ln s^2$ is continuously differentiable, also at $0$. So $\Phi$ is continuously differentiable, and its gradient has the same Schmidt vectors and the coefficients $2s_i\ln(\|\chi_k\|^2/s_i^2)$. The gradient of $e$ at a unit list therefore has squared length $4\,\mathbb EX^2$, and its component along $\chi$ is $2\,\mathbb EX=2e$. The velocity is orthogonal to $\chi$. Hence $|e'|^2\le4\,\mathbb EX^2-4e^2=4\operatorname{Var}X\le4v_m(e)$.

:::
:::

::: {.step #s3}

There are lists $\psi$, $\varphi$ with $\sum_k\psi_k\psi_k^\dagger=\rho$, $e(\psi)=E_F(\rho)$, $\sum_k\varphi_k\varphi_k^\dagger=\sigma$ and $\sum_k\langle\psi_k,\varphi_k\rangle=\cos A$.

::: pf

Choose square matrices with $KK^\dagger=\rho$, $LL^\dagger=\sigma$, $\operatorname{tr}K^\dagger L=F(\rho,\sigma)$: $K=\sqrt\rho$, $L=\sqrt\sigma U$ with $U$ from the polar decomposition of $\sqrt\rho\sqrt\sigma$. An optimal preparation of $\rho$ has the form $\psi_k=Kv_k$ with $\sum_kv_kv_k^\dagger=1$ (the unitary freedom of preparations, after adding zero vectors). Put $\varphi_k=Lv_k$. Then $\sum_k\langle\psi_k,\varphi_k\rangle=\operatorname{tr}K^\dagger L$.

:::
:::

::: {.step .qed}

::: pf

If $A=0$ the states are equal. Let $A>0$ and, by symmetry, $E_F(\rho)<E_F(\sigma)$. Let $\chi(\theta)$, $0\le\theta\le A$, be the great circle from $\psi$ to $\varphi$. By [step 3](#s3) $e(0)=E_F(\rho)$ and $e(A)\ge E_F(\sigma)$. Let $\theta_2$ be the first point with $e(\theta_2)=E_F(\sigma)$ and $\theta_1$ the last point before it with $e(\theta_1)=E_F(\rho)$. Between them $e$ lies strictly between $0$ and $\ln m$, where $v_m>0$, and by [step 2](#s2) $|(T_m\circ e)'|\le1$. So $T_m(E_F(\sigma))-T_m(E_F(\rho))\le\theta_2-\theta_1\le A$.

:::
:::
:::

## Where pure states reach the limit

Let $E_m(\theta)$ be the entropy of $(\cos^2\theta,\frac{\sin^2\theta}{m-1},\dots,\frac{\sin^2\theta}{m-1})$ for $0\le\theta\le\arccos\frac1{\sqrt m}$. It increases from $0$ to $\ln m$. It is the entanglement of
$$
 \psi_\theta=\cos\theta\,|00\rangle+\frac{\sin\theta}{\sqrt{m-1}}\sum_{i=1}^{m-1}|ii\rangle ,
$$
and these vectors lie on one great circle, from a product state to a maximally entangled one.

For $q=\cos^2\theta$, $u=1-q$ write $S(q)=E_m(\theta)$ and $V(q,c)=q(\ln\frac1q-c)^2+u(\ln\frac{m-1}u-c)^2$. Put $c_0=\frac12\ln(4(m-1))-1$. For $c\ge c_0$ let $q_+(c)\ge\frac12$ be the larger root of $qu=(m-1)e^{-2c-2}$.

::: {.statement title="2. Exact at every distance for a qubit, and at small distance for m up to 46"}

Assume [H1]{.usehyp}.

(i) For $m\ge3$ there is exactly one $c_*>c_0$ with $V(q_+(c_*),c_*)=(\ln m-c_*)^2$. Put $\cos^2\theta_*=q_*=q_+(c_*)$. For $m=2$ put $c_*=c_0$, $q_*=\frac12$, $\theta_*=\pi/4$. Then $T_m(E_m(\theta))=\theta$ for $0\le\theta\le\theta_*$.

(ii) So if $E_F(\rho)=E_m(\theta)$ and $E_F(\sigma)=E_m(\theta')$ with $\theta,\theta'\le\theta_*$, then $|\theta-\theta'|\le\arccos F(\rho,\sigma)$. Equality holds for $\psi_\theta,\psi_{\theta'}$.

(iii) *Qubit with anything* ($m=2$, every $n\ge2$). With $E_F=h(\sin^2\theta)$, $0\le\theta\le\pi/4$, always $|\theta(\rho)-\theta(\sigma)|\le\arccos F(\rho,\sigma)$. The greatest change of $E_F$ between states at root fidelity at least $\cos A$ is exactly $\max_\theta[E_2(\theta+A)-E_2(\theta)]$ for $A\le\pi/4$, and $\ln2$ for $A\ge\pi/4$.

(iv) If $S(q_*)>c_*$, which by computation (B) holds for $3\le m\le46$, there is $A_m>0$ such that for $A\le A_m$ the greatest change is exactly $\max_\theta[E_m(\theta+A)-E_m(\theta)]$.

:::

::: proof

::: {.step #p2-s1}

For $c>c_0$ the maximum of $\sum_ip_i(\ln\frac1{p_i}-c)^2$ over probability vectors $p\in\mathbb R^m$ is the larger of $(\ln m-c)^2$, at the uniform vector, and $V(q_+(c),c)$. For $c\le c_0$ it is $(\ln m-c)^2$.

::: pf

Write $l_i=\ln\frac1{p_i}$. At a maximiser all $p_i>0$, since the derivative $(l-c)^2-2(l-c)$ of $x(\ln\frac1x-c)^2$ is $+\infty$ at $x=0$. All $p_i$ give this derivative the same value, so $l_i-c\in\{1-s,1+s\}$ for one $s\ge0$. The second derivative is $2(1-(l-c))/x$. If two entries had $l-c=1-s<1$, moving mass from one to the other would increase the sum. So $p$ is uniform, or one entry $q$ is larger than the other $m-1$, which are equal to $u/(m-1)$. For such $p$ the sum is $V(q,c)$, with
$$
 \partial_qV=(l_1-l_2)(l_1+l_2-2c-2),\qquad l_1=\ln\tfrac1q<l_2=\ln\tfrac{m-1}u .
$$
Hence for $q>\frac1m$ the function $V$ increases where $qu>(m-1)e^{-2c-2}$ and decreases elsewhere. For $c\le c_0$ it only decreases. For $c>c_0$ its maximum over $[\frac1m,1]$ is at $q=\frac1m$ or at $q_+(c)$.

:::
:::

::: {.step #p2-s2}

(i), existence and uniqueness of $c_*$. For $m\ge2$ and $c>c_*$ the unique maximiser in [step 1](#p2-s1) is $q_+(c)$.

::: pf

Since $q_+(c)$ is a stationary point of $V(\cdot,c)$, $\frac{d}{dc}V(q_+(c),c)=-2(S(q_+(c))-c)$. So $V(q_+(c),c)-(\ln m-c)^2$ has the derivative $2(\ln m-S(q_+(c)))>0$. For $m\ge3$ it is negative at $c_0$, where $V(\cdot,c_0)$ is strictly decreasing from $q=\frac1m$ to $q_+=\frac12$, and positive at $c=\ln m$. For $m=2$ it is $0$ at $c_0$, where $q_+=\frac12$ is the uniform vector.

:::
:::

::: {.step #p2-s3}

For $\theta\le\theta_*$, $v_m(E_m(\theta))$ is the variance of $\ln\frac1p$ in the one vector $p=(q,\frac u{m-1},\dots)$, $q=\cos^2\theta$, and $E_m'(\theta)=2\sqrt{v_m(E_m(\theta))}$.

::: pf

Let $0<\theta<\theta_*$. As $c$ runs from $c_*$ to $\infty$, $q_+(c)$ runs continuously from $q_*$ to $1$, so $q=q_+(c)$ for some $c>c_*$. By [step 2](#p2-s2) every random $p$ has $\mathbb E(X-c)^2\le V(q,c)$. If $\mathbb EX=S(q)$, this says $\operatorname{Var}X\le$ the variance at $q$. For the derivative: at $\psi_\theta$ the tangential gradient of $e$ has the coefficients $2s_i(l_i-e)$. It takes one value on the $m-1$ equal coefficients and is orthogonal to $\psi_\theta$. So it is parallel to the velocity of the circle, and $E_m'$ is its length. The end points follow by continuity.

:::
:::

::: {.step #p2-s4}

(i), (ii) and (iii).

::: pf

By [step 3](#p2-s3) $\frac d{d\theta}T_m(E_m(\theta))=1$ on $(0,\theta_*)$, and $T_m(0)=0$. This is (i), and (ii) is Statement 1. Pure states $\psi_\theta,\psi_{\theta'}$ have root fidelity $\cos(\theta-\theta')$. For $m=2$, $\theta_*=\pi/4$ is the whole range, since $E_2(\pi/4)=\ln2$ is the largest formation. With (ii) this gives the exact greatest change.

:::
:::

::: {.step .qed}

::: pf

(iv). By [step 2](#p2-s2) $S(q_+(c))-c$ is strictly decreasing. It is positive at $c_*$ and negative at $c=\ln m$. Let $c_\pi>c_*$ be its zero and $q_\pi=q_+(c_\pi)=\cos^2\theta_\pi$, $\theta_\pi<\theta_*$. By [step 1](#p2-s1) every random $p$ has $\operatorname{Var}X\le\mathbb E(X-c_\pi)^2\le V(q_\pi,c_\pi)$, which is the variance at $q_\pi$. Equality forces $p=(q_\pi,\dots)$ and $\mathbb EX=c_\pi$, by the uniqueness in [step 2](#p2-s2). So $v_m$ has its only maximum at $e=E_m(\theta_\pi)<E_m(\theta_*)$. Let $U$ be the inverse function of $T_m$. By Statement 1 the greatest change is at most $\max_t[U(t+A)-U(t)]$, and $U'=2\sqrt{v_m(U)}$ has its only maximum at $\theta_\pi$. So for small $A$ the maximising interval $[t,t+A]$ is close to $\theta_\pi$ and lies below $\theta_*$, where $U=E_m$. The pure states $\psi_t,\psi_{t+A}$ attain it.

:::
:::
:::

**On the circle.** Take $m=2$. The states of the rebit on $\operatorname{span}\{|00\rangle,|11\rangle\}$ with Bloch vector $(x,z)$ have $E_F=h(\sin^2\theta)$ with $\sin2\theta=|x|$ ([rb-formation]{.node}, Statement 1). The pure states are the circle, at polar angle $2\theta$ from the pole $|00\rangle$. Statement 2 says: to move the formation from its value on the chord $|x|=\sin2\theta$ to its value on the chord $|x|=\sin2\theta'$ one must turn the purification by at least $|\theta-\theta'|$. Two pure states on the circle do it with exactly that. The formation is steepest at $|x|=0.5524$, with slope $1.9123$ bits per unit of angle.

## The best constant

::: {.statement title="3. One bit more than the logarithm"}

Under [H1]{.usehyp} let $\Lambda_m=2\max_e\sqrt{v_m(e)}$. Then
$$
 |E_F(\rho)-E_F(\sigma)|\le\Lambda_m\,\sin A,\qquad \ln m<\Lambda_m\le\ln m+\ln2 .
$$
In bits the constant $\log_2m+1$ is enough. The upper bound $\ln m+\ln2$ uses computation (A). Explicitly:

- for $m\le46$, $\Lambda_m=2\sqrt{V(q_+(c),c)}$ at the $c$ with $S(q_+(c))=c$; this is $2\max_q\sqrt{q(1-q)}\,\ln\frac{(m-1)q}{1-q}$, the greatest slope along pure states;
- for $m\ge47$, $\Lambda_m=2(\ln m-c_*)$.

The case distinction is $S(q_*)\ge c_*$ against $S(q_*)<c_*$, and computation (B) decides it. As $m\to\infty$, $\Lambda_m-\ln m\to2-2q+\ln q=0.1792\ldots$, where $\frac12<q<1$ and $\ln(1-q)=-2q$. That is $0.2586$ bits.

:::

::: proof

::: {.step #p3-s1}

For every real $c$, $|E_F(\rho)-E_F(\sigma)|\le2\sqrt{M_c}\,\sin A$, with $M_c=\max_p\sum_ip_i(\ln\frac1{p_i}-c)^2$.

::: pf

On the great circle of Statement 1 put $g=e-c$. As in its [step 2](#s2), $g'^2+4g^2\le4\,\mathbb E(X-c)^2\le4M_c$. So for every $L>2\sqrt{M_c}$ the angle $\arcsin(2g/L)\in(-\frac\pi2,\frac\pi2)$ changes at speed at most $2$, and over the arc by at most $2A\le\pi$. Two sines whose angles in $[-\frac\pi2,\frac\pi2]$ differ by at most $2A$ differ by at most $2\sin A$. So $g(A)-g(0)\le L\sin A$. Let $L$ decrease to $2\sqrt{M_c}$ and exchange $\rho$ and $\sigma$.

:::
:::

::: {.step #p3-s2}

There is a $c$ with $2\sqrt{M_c}=\Lambda_m$, and $\Lambda_m$ has the explicit form stated.

::: pf

Always $\operatorname{Var}X\le\mathbb E(X-c)^2\le M_c$. If $S(q_*)\ge c_*$, take the zero $c\ge c_*$ of $S(q_+(c))-c$, as in the last step of Statement 2. Then $M_c=V(q_+(c),c)$ is the variance at $q_+(c)$. If $S(q_*)<c_*$, take $c=c_*$. The uniform vector and $q_*$ both give $M_{c_*}=(\ln m-c_*)^2$. Since $S(q_*)<c_*<\ln m$, a mixture of the two has $\mathbb EX=c_*$, and its variance is $M_{c_*}$.

:::
:::

::: {.step #p3-s3}

$\Lambda_m>\ln m$.

::: pf

The half-and-half mixture of $(1,0,\dots)$ and the uniform vector has mean $c=\frac12\ln m$ and variance $\frac14\ln^2m$. If this were the greatest variance, moving a little weight to any vector $p$ could not increase it to first order, so $\sum p_i(\ln\frac1{p_i}-c)^2\le\frac14\ln^2m$ for all $p$, with equality at $(1,0,\dots)$. But $(1,0,\dots)$ is not a maximiser of this sum, because the derivative at an entry $0$ is $+\infty$.

:::
:::

::: {.step #p3-s4}

$\Lambda_m\le\ln2m$ for $m\ge75$.

::: pf

Put $M=\ln2m$ and $c=\frac M2-\ln2$, so $\ln m-c=\frac M2$. By [step 1 of Statement 2](#p2-s1) it is enough that $V(q,c)\le\frac{M^2}4$ for $\frac1m<q<1$. With $s=\ln(mq)>0$ and $w=\ln\frac{1-1/m}{1-q}>0$ this reads
$$
 q\,s\,(M-s)\ge u\,w\,(M+w).
$$
*Case $q\le0.06$.* Put $\delta=\frac{mq-1}{m-1}$, so $e^{-w}=1-\delta$. From $(1-\delta)w\le\delta$ and $(1-\delta)w^2\le\delta^2$ the right side is at most $\frac{mq-1}m(M+\delta)$. Since $\frac{s}{1-e^{-s}}\ge1+\frac s2$, the left side is at least $\frac{mq-1}m(1+\frac s2)(M-s)$. So it is enough that $\frac s2(M-2-s)\ge\delta$. Here $M-s=\ln\frac2q>3.5$, and $\delta\le\frac{se^s}{m-1}=\frac{m}{m-1}qs<0.061\,s$.
*Case $q\ge0.06$.* Put $a=\ln\frac2q=M-s$ and $b=\ln\frac1u\ge w$. It is enough that $q(M-a)a\ge ub(M+b)$, that is $M(qa-ub)\ge qa^2+ub^2$. Since $M\ge\ln150$, this is the second half of computation (A).

:::
:::

::: {.step .qed}

::: pf

*The limit.* From $q_*u_*=(m-1)e^{-2c_*-2}$ one has $2(\ln m-c_*)-\ln m=2+\ln(q_*u_*)+\ln\frac m{m-1}$. Written out with $c=\frac12\ln\frac{m-1}{qu}-1$, the tie condition is $\ln m\,(-\ln u-2q+\ln\frac{m-1}m)+O(1)=0$, the $O(1)$ uniform for $q$ in compact parts of $(\frac12,1)$ (closed form in `src/bk-steep/exact/README.md`, (4)). The function $-\ln u-2q$ is negative at $q=\frac12$, increases on $(\frac12,1)$ and has one zero there. So $q_*$ tends to this zero, and $2+\ln(qu)=2+\ln q-2q$.

[Steps 1 and 2](#p3-s1) give the first inequality, [step 3](#p3-s3) the lower bound. For $2\le m\le74$ the first half of (A) gives a $c$ with $M_c\le\frac14\ln^22m$, by [step 1 of Statement 2](#p2-s1).

:::
:::
:::

::: {.statement title="4. The constant is best possible in every dimension"}

Under [H1]{.usehyp} no constant below $\Lambda_m$ satisfies $|E_F(\rho)-E_F(\sigma)|\le\Lambda\sin A$ for all states of the $m\times n$ system. This holds for every $n\ge m$. For $m\ge47$ it uses computation (C).

:::

::: proof

::: {.step #p4-s1}

Let $\chi$ be a list that is an optimal preparation of its state $\rho$, and let $X$ have variance $v$ in it. Then no constant below $2\sqrt v$ is enough.

::: pf

Start at $\chi$ on the great circle in the direction opposite to the tangential gradient of $e$, whose length is $2\sqrt v$. The list $\chi(\theta)$ prepares a state $\rho_\theta$ with $E_F(\rho_\theta)\le e(\theta)=E_F(\rho)-2\sqrt v\,\theta+o(\theta)$. The inner product of the two lists is $\cos\theta$, so $F(\rho,\rho_\theta)\ge\cos\theta$ and $\sin A\le\sin\theta$. Let $\theta\to0$.

:::
:::

::: {.step #p4-s2}

If $S(q_*)\ge c_*$, the claim holds.

::: pf

The list with the one vector $\psi_\theta$, $\cos^2\theta=q_+(c)$, $S(q_+(c))=c$, is the only preparation of a pure state, and its variance is $\frac14\Lambda_m^2$ by [step 2 of Statement 3](#p3-s2).

:::
:::

::: {.step #p4-s3}

If $S(q_*)<c_*$ and $m\ge47$, there are orthonormal $\psi_1,\psi_2$ in $\mathbb C^m\otimes\mathbb C^m$, $\psi_1$ maximally entangled and $\psi_2$ with Schmidt probabilities $(q_*,\frac{u_*}{m-1},\dots)$, such that $S(a\psi_1+b\psi_2)\ge|a|^2\ln m+|b|^2S(q_*)$ for all $|a|^2+|b|^2=1$.

::: pf

Write vectors as $m\times m$ matrices. Let $\psi_1=1/\sqrt m$ and, with $\kappa^2=\frac{u_*}{m-1}$,
$$
 \psi_2=\begin{pmatrix}0&\sqrt{q_*}\\\kappa&0\end{pmatrix}\oplus\kappa\operatorname{diag}(\omega_1,\dots,\omega_K),\qquad K=m-2,
$$
$\omega_j$ the $K$-th roots of unity. The trace of $\psi_2$ is $0$, so $\psi_1\perp\psi_2$. Put $t=|b|^2$, $\alpha^2=\frac{1-t}m$, $\beta^2=\frac{tu_*}{m-1}$, $g^2=tq_*$. Up to a common phase the $2\times2$ block of $a\psi_1+b\psi_2$ is $\begin{pmatrix}\alpha&ge^{i\phi}\\\beta e^{i\phi}&\alpha\end{pmatrix}$. The squares $x\ge y$ of its singular values have the sum $2\alpha^2+g^2+\beta^2$ and the product $|\alpha^2-g\beta e^{2i\phi}|^2\ge(g\beta-\alpha^2)^2$. At fixed sum, $-x\ln x-y\ln y$ increases with the product.
The other singular values are $|\alpha+\beta e^{i\phi}\omega_j|$. Let $\mu\ge\nu$ be $\alpha^2,\beta^2$ in order and $\delta=\sqrt{\nu/\mu}\le1$. For a phase $\vartheta$, from $\ln|1+\delta e^{i\vartheta}|^2=2\sum_{k\ge1}\frac{(-1)^{k+1}}k\delta^k\cos k\vartheta$ one finds
$$
 |1+\delta e^{i\vartheta}|^2\ln|1+\delta e^{i\vartheta}|^2=2\delta^2+\sum_{k\ge1}c_k\cos k\vartheta,\qquad |c_k|\le\frac{2\delta^k}{k(k-1)}\quad(k\ge2).
$$
Averaged over the $K$ phases only the multiples $k=jK$ remain, and $\sum_j\frac{1}{jK(jK-1)}\le\frac{\pi^2}{6K(K-1)}$. So $\sum_j|\alpha+\beta e^{i\phi}\omega_j|^2\ln|\alpha+\beta e^{i\phi}\omega_j|^2\le K[(\alpha^2+\beta^2)\ln\mu+2\nu+r]$ with $r=\frac{\pi^2}3\frac{\mu\delta^K}{K(K-1)}$. Together, $S(a\psi_1+b\psi_2)-|a|^2\ln m-|b|^2S(q_*)\ge D(t)$ with the function $D$ of `SPEC.md`, and $D\ge0$ by (C).

:::
:::

::: {.step .qed}

::: pf

The remaining case is $S(q_*)<c_*$. By (B) then $m\ge47$. Take $w$ with $w\ln m+(1-w)S(q_*)=c_*$ and the list $(\sqrt w\,\psi_1,\sqrt{1-w}\,\psi_2)$. Every preparation of its state $\rho$ consists of vectors $a_k\psi_1+b_k\psi_2$ with $\sum|a_k|^2=w$. By [step 3](#p4-s3), used homogeneously, it costs at least $w\ln m+(1-w)S(q_*)$. So the list is optimal, and its variance is $\frac14\Lambda_m^2$ by [step 2 of Statement 3](#p3-s2). Apply [step 1](#p4-s1).

:::
:::
:::

Certified values, in bits, cut after the last digit (`runs/bk-steep/intervals.json`):

| $m$ | 2 | 3 | 4 | 8 | 16 | 46 | 47 | 100 | 1000 |
|---|---|---|---|---|---|---|---|---|---|
| $\Lambda_m$ | 1.9122 | 2.5184 | 2.9190 | 3.8458 | 4.7575 | 6.1563 | 6.1851 | 7.2070 | 10.4168 |
| $\Lambda_m-\log_2m$ | 0.9122 | 0.9334 | 0.9190 | 0.8458 | 0.7575 | 0.6328 | 0.6305 | 0.5631 | 0.4510 |

## The entanglement cost

The entanglement cost is $E_C(\rho)=\lim_n\frac1nE_F(\rho^{\otimes n})$. The bounds above, used for $n$ copies, get worse with $n$: the angle between $\rho^{\otimes n}$ and $\sigma^{\otimes n}$ grows like $\sqrt nA$. Winter exchanges one copy at a time and compares conditional entropies, which see only the dimension of one copy. For this he needs a joint state of two copies of the pair whose one half is $\rho$ and whose other half is $\sigma$. His joint state is close to a purification only in the square root of the distance, and this cannot be avoided: for $\sigma=\frac12 I$ and $\rho=\operatorname{diag}(\frac12+s,\frac12-s)$ the angle is $s+O(s^3)$, but every joint state is at an angle at least $\arcsin\sqrt s$ from $|\sqrt\sigma\rangle$. The next lemma gives instead a vector $T$ whose two halves are at most $\rho$ and $\sigma$ and which is close to $\sqrt\sigma$ to first order in the angle. The two missing parts are filled in separately in the proof of Statement 5.

For an operator $T$ on $AB$ let $\|T\|_2^2=\operatorname{tr}T^\dagger T$.

::: {.statement title="Lemma. A coupling by filters"}

Let $\rho,\sigma$ be invertible states with $F(\rho,\sigma)=\cos A$. There is an operator $T$ with
$$
 TT^\dagger\le\rho,\qquad T^\dagger T\le\sigma,\qquad \|T-\sqrt\sigma\|_2\le(2+\sqrt2)\cdot2\sin\tfrac A2 .
$$

:::

::: proof

::: {.step #p5-s1}

Let $G=\sigma^{-1/2}(\sigma^{1/2}\rho\sigma^{1/2})^{1/2}\sigma^{-1/2}$. Then $G>0$, $G\sigma G=\rho$, $\operatorname{tr}G\sigma=\operatorname{tr}G^{-1}\rho=\cos A$.

::: pf

Direct computation; $G^{-1}\rho=\sigma G$.

:::
:::

::: {.step #p5-s2}

Let $X=\min(G,1)$ and $Z=\min(G^{-1},1)$ in the functional calculus of $G$. Then $X\sigma X=Z\rho Z=:\tau$. With $D^2=2-2\cos A$, $\|(1-X)\sqrt\sigma\|_2\le D$ and $\|\sqrt\rho(1-Z)\|_2\le D$.

::: pf

$ZG=X$, so $Z\rho Z=ZG\sigma GZ=X\sigma X$. Since $0\le1-X\le|1-G|$ and these commute, $\operatorname{tr}\sigma(1-X)^2\le\operatorname{tr}\sigma(1-G)^2=1-2\cos A+\operatorname{tr}G\sigma G=D^2$. In the same way $\operatorname{tr}\rho(1-Z)^2\le\operatorname{tr}\rho(1-G^{-1})^2=D^2$, because $G^{-1}\rho G^{-1}=\sigma$.

:::
:::

::: {.step #p5-s3}

For operators $M,N$, $\|\,|M|-|N|\,\|_2\le\sqrt2\,\|M-N\|_2$, where $|M|=\sqrt{M^\dagger M}$.

::: pf

For Hermitian $H,K$ with eigenvectors $h_i,k_j$ and eigenvalues $\eta_i,\kappa_j$, $\langle h_i,(|H|-|K|)k_j\rangle=(|\eta_i|-|\kappa_j|)\langle h_i,k_j\rangle$, which is at most $|\langle h_i,(H-K)k_j\rangle|$ in modulus. So $\||H|-|K|\|_2\le\|H-K\|_2$. Apply this to $\begin{pmatrix}0&M^\dagger\\M&0\end{pmatrix}$ and the same with $N$. The absolute value of the first is $|M|\oplus|M^\dagger|$. (Araki and Yamagami have this inequality; recalled.)

:::
:::

::: {.step .qed}

::: pf

Put $T=\sqrt\rho\,Z\tau^{-1/2}X\sqrt\sigma$. Then $TT^\dagger=\sqrt\rho Z\tau^{-1/2}\tau\tau^{-1/2}Z\sqrt\rho=\sqrt\rho Z^2\sqrt\rho\le\rho$ and $T^\dagger T=\sqrt\sigma X^2\sqrt\sigma\le\sigma$. Further
$$
 \|T-\sqrt\sigma\|_2\le\|(\sqrt\rho Z\tau^{-1/2}-1)X\sqrt\sigma\|_2+\|(X-1)\sqrt\sigma\|_2 .
$$
The first term equals $\|\sqrt\rho Z-\sqrt\tau\|_2$, because $(X\sqrt\sigma)(X\sqrt\sigma)^\dagger=\tau$. It is at most $\|\sqrt\rho(Z-1)\|_2+\|\sqrt\rho-\sqrt\tau\|_2$. Here $\sqrt\tau=|\sqrt\rho Z|$ and $\sqrt\rho=|\sqrt\rho|$, so the last term is at most $\sqrt2\,\|\sqrt\rho(Z-1)\|_2$ by [step 3](#p5-s3). In total $(2+\sqrt2)D$, and $D=2\sin\frac A2$.

:::
:::
:::

::: {.statement title="Lemma. The spread of a conditional entropy"}

Let $\Psi$ be a unit vector on $A\otimes C\otimes D$, all finite-dimensional, $d=\dim A$, with reduced matrices $\omega_C,\omega_D$. Measure $\Psi$ in eigenbases of $\omega_C$ and $\omega_D$, with outcomes the eigenvalues $\gamma$ and $\delta$, and put $Y=\ln\gamma-\ln\delta$. Then $\mathbb EY=S(AC)-S(C)$ and
$$
 \mathbb Ee^{Y}\le d,\qquad \mathbb Ee^{-Y}\le d,\qquad \mathbb EY^2\le\operatorname{arccosh}^2d .
$$
The function $\Phi(\Psi)=\|\Psi\|^2(S(AC)-S(C))$ is continuously differentiable, and its gradient at the unit vector $\Psi$ is $2(\ln\omega_C-\ln\omega_D)\Psi$.

:::

::: proof

::: {.step #p6-s1}

$\mathbb EY=S(AC)-S(C)$, and the gradient is as stated.

::: pf

$S(AC)=S(D)$. The rest is [step 2 of Statement 1](#s2) for the two cuts $D|AC$ and $C|AD$: the gradient of $\|\Psi\|^2S(D)$ is $-2(\ln\omega_D)\Psi$, that of $\|\Psi\|^2S(C)$ is $-2(\ln\omega_C)\Psi$.

:::
:::

::: {.step #p6-s2}

$\mathbb Ee^Y\le d$ and $\mathbb Ee^{-Y}\le d$.

::: pf

$\mathbb Ee^Y=\langle\Psi,\omega_C\otimes\omega_D^{-1}\Psi\rangle$, the inverse on the support. In the Schmidt decomposition of $\Psi$ between $AC$ and $D$, $\omega_D^{-1/2}\Psi=\sum_j f_j\otimes g_j$ with $f_j$ an orthonormal basis of the support of $\omega_{AC}$. So $\mathbb Ee^Y=\sum_j\langle f_j,(1_A\otimes\omega_C)f_j\rangle\le\operatorname{tr}(1_A\otimes\omega_C)=d$. Exchange $C$ and $D$.

:::
:::

::: {.step .qed}

::: pf

So $\mathbb E\cosh Y\le d$. The function $x\mapsto\operatorname{arccosh}^2x$ on $[1,\infty)$ is increasing, and it is concave, since at $x=\cosh y$ its derivative is $2y/\sinh y$, which decreases in $y$. By Jensen $\mathbb EY^2=\mathbb E\operatorname{arccosh}^2(\cosh Y)\le\operatorname{arccosh}^2d$.

:::
:::
:::

::: {.statement title="5. The cost has no steep places"}

Let $\rho,\sigma$ be states of a pair with smaller local dimension $d\ge2$, and $F(\rho,\sigma)=\cos A$. Put $C_d=2(2+\sqrt2)(\ln d+\operatorname{arccosh}d)$. Then for every $n\ge1$
$$
 \tfrac1n\,|E_F(\rho^{\otimes n})-E_F(\sigma^{\otimes n})|\le C_d\cdot2\sin\tfrac A2,\qquad\text{so}\qquad |E_C(\rho)-E_C(\sigma)|\le C_d\cdot2\sin\tfrac A2 .
$$
In bits the constant is at most $2(2+\sqrt2)(2\log_2d+1)$.

:::

::: proof

::: {.step #p7-s1}

It is enough to show $E_F(\rho\otimes\Omega)-E_F(\sigma\otimes\Omega)\le C_d\cdot2\sin\frac A2$ for invertible $\rho,\sigma$ and every state $\Omega$ of a further pair $A'B'$, with $\dim A=d$.

::: pf

$E_F(\rho^{\otimes n})-E_F(\sigma^{\otimes n})$ is the sum over $t=1,\dots,n$ of $E_F(\rho\otimes\Omega_t)-E_F(\sigma\otimes\Omega_t)$, with $\Omega_t=\rho^{\otimes(t-1)}\otimes\sigma^{\otimes(n-t)}$ (Winter). At fixed $n$ both sides are continuous in $\rho,\sigma$ ([rf-continuity]{.node}), and invertible states are dense. If $\dim B<\dim A$, exchange the names of Alice and Bob; a pure state has the same entropy on both sides. Exchange $\rho$ and $\sigma$ for the absolute value.

:::
:::

::: {.step #p7-s2}

Write $|T\rangle=\sum_jTe_j\otimes e_j\in AB\otimes R$ for an operator $T$ on $AB$. Let $\upsilon\in A'B'R'$ be a purification of $\Omega$. There are finitely many $m_x\in RR'$ with $\sum_xm_xm_x^\dagger=1$ such that the vectors $\chi_x(\sqrt\sigma)$ are an optimal preparation of $\sigma\otimes\Omega$, where $\chi_x(T)=\langle m_x|\,(|T\rangle\otimes\upsilon)\in ABA'B'$.

::: pf

$|\sqrt\sigma\rangle\otimes\upsilon$ purifies $\sigma\otimes\Omega$. Every preparation arises from a measurement on the purifying system (as in [step 3 of Statement 1](#s3)).

:::
:::

::: {.step #p7-s3}

For a positive matrix $\omega$ put $H(\omega)=\operatorname{tr}\omega\,S(\omega/\operatorname{tr}\omega)$. Then $H(\omega_1+\omega_2)\ge H(\omega_1)+H(\omega_2)$. Let $\omega_x(T)$ be the $A'$ part of $\chi_x(T)\chi_x(T)^\dagger$, and $\Phi(T)=\sum_x\big[H(AA'\text{ part of }\chi_x(T)\chi_x(T)^\dagger)-H(\omega_x(T))\big]$. Then $E_F(\sigma\otimes\Omega)=\sum_xH(\omega_x(\sqrt\sigma))+\Phi(\sqrt\sigma)$.

::: pf

The first claim is concavity of the entropy. The second is the definition.

:::
:::

::: {.step #p7-s4}

With $T$ from the lemma on filters and $\eta=1-\|T\|_2^2$: $E_F(\rho\otimes\Omega)\le\sum_xH(\omega_x(\sqrt\sigma))+\Phi(T)+\eta\ln d$.

::: pf

If $\eta=0$ then $TT^\dagger=\rho$, $T^\dagger T=\sigma$, and the list $\chi_x(T)$ prepares $\rho\otimes\Omega$ with $\omega_x(T)=\omega_x(\sqrt\sigma)$, because $\omega_x(T)$ depends only on the reduced matrix $(T^\dagger T)^{\mathsf T}$ of $|T\rangle$ on $R$, and linearly. Let $\eta>0$. Write $\rho-TT^\dagger=\eta\sum_j\xi_j\xi_j^\dagger$ with $\sum_j\|\xi_j\|^2=1$ and $(\sigma-T^\dagger T)^{\mathsf T}=\sum_kr_kr_k^\dagger$, $\sum_k\|r_k\|^2=\eta$. Take the list of all $\chi_x(T)$ and all $\xi_j\otimes\langle m_x|(r_k\otimes\upsilon)$. The first part has the sum of projectors $TT^\dagger\otimes\Omega$, the second $\frac1\eta(\rho-TT^\dagger)\otimes\eta\,\Omega$. So the list prepares $\rho\otimes\Omega$. Let $\omega'_{x,k}$ be the $A'$ part of $\langle m_x|(r_k\otimes\upsilon)$. The list costs $\sum_xH(\omega_x(T))+\Phi(T)$ for the first part, and at most $\eta\ln d+\sum_{x,k}H(\omega'_{x,k})$ for the second. By linearity in the reduced matrix on $R$, $\omega_x(T)+\sum_k\omega'_{x,k}=\omega_x(\sqrt\sigma)$. Use $H(\omega_1+\omega_2)\ge H(\omega_1)+H(\omega_2)$ of [step 3](#p7-s3).

:::
:::

::: {.step .qed}

::: pf

Put $\Gamma(T)=\Phi(T)-\|T\|_2^2\ln d$. By [steps 3 and 4](#p7-s3), $E_F(\rho\otimes\Omega)-E_F(\sigma\otimes\Omega)\le\Phi(T)-\Phi(\sqrt\sigma)+\eta\ln d=\Gamma(T)-\Gamma(\sqrt\sigma)$. The map $T\mapsto(\chi_x(T))_x$ is linear and keeps the norm. By the lemma on the spread, with $C=A'$ and $D=BB'$ for each $x$, the gradient of $\Gamma$ at $T$ has length at most $2\|T\|_2\,(\mathbb E(Y-\ln d)^2)^{1/2}\le2\|T\|_2(\operatorname{arccosh}d+\ln d)$. The segment from $\sqrt\sigma$ to $T$ lies in the unit ball. So the difference is at most $2(\operatorname{arccosh}d+\ln d)\,\|T-\sqrt\sigma\|_2$. For the last sentence of the statement, $\operatorname{arccosh}d\le\ln2d$.

:::
:::
:::

In the trace norm Winter's own coupling gives a bound of order $\sqrt\varepsilon$. We do not know whether the power $\frac12$ is needed for $E_C$.

::: {.statement title="6. The cost in the trace norm, without remainder"}

Let $\varepsilon=\frac12\|\rho-\sigma\|_1$ and $\delta=\sqrt{\varepsilon(2-\varepsilon)}$. For every $n$, $\frac1n|E_F(\rho^{\otimes n})-E_F(\sigma^{\otimes n})|\le2\operatorname{arccosh}(d)\,\delta$, and so for $E_C$. In bits the constant is at most $2\log_2d+2$.

More generally, for states $\omega,\omega'$ on $A\otimes C$ with $C$ quantum, $|S(A|C)_\omega-S(A|C)_{\omega'}|\le2\operatorname{arccosh}(\dim A)\sqrt{1-F(\omega,\omega')^2}$, where $S(A|C)=S(AC)-S(C)$.

:::

::: proof

::: {.step #p8-s1}

The second claim.

::: pf

Take purifications on $ACD$ at angle $\arccos F(\omega,\omega')$ and the great circle between them. For $g=\Phi$ the lemma on the spread gives $g'^2+4g^2\le4\,\mathbb EY^2\le4\operatorname{arccosh}^2d$. Conclude as in [step 1 of Statement 3](#p3-s1).

:::
:::

::: {.step .qed}

::: pf

As in [step 1 of Statement 5](#p7-s1) compare $\rho\otimes\Omega$ with $\sigma\otimes\Omega$. Winter's Proposition 5 gives a state $\Theta$ on $AB\otimes R$ with $\Theta_{AB}=\rho$, $\Theta_R$ equal to the $R$ part of $|\sqrt\sigma\rangle$, and $F(\Theta,|\sqrt\sigma\rangle\langle\sqrt\sigma|)\ge1-\varepsilon$. Apply the measurement $(m_x)$ of [step 2 of Statement 5](#p7-s2) to $\Theta\otimes\upsilon\upsilon^\dagger$ and keep $x$. The states obtained on $AA'BB'$ average to $\rho\otimes\Omega$, so $E_F(\rho\otimes\Omega)\le S(AA'|X)$ by concavity of the entropy. The $A'X$ part is the same as for $\sigma$, because it depends only on $\Theta_R$. So the difference is at most $S(A|A'X)_\Theta-S(A|A'X)_\sigma$. The measurement does not lower the root fidelity. Apply the second claim with $C=A'X$.

:::
:::
:::

**On the circle.** Statements 5 and 6 say nothing better there: on $\operatorname{span}\{|00\rangle,|11\rangle\}$ the cost equals the formation ([rb-formation]{.node}), so Statement 2 is the exact answer for both.

**How large the constant for the cost must be.** At least $\Lambda_m$ if $n\ge2m$. For $m\le46$ take the pure state of Statement 4. For $m\ge47$ put $\psi_1,\psi_2$ of Statement 4 on orthogonal supports of $B$. Then Bob can read which one he has, every superposition of words costs at least the average by concavity of Alice's entropy, and $E_F(\rho^{\otimes N})=N\,E_F(\rho)$. Step 1 of Statement 4 applies, with $E_C\le E_F$ at the second state. So the best constant for $E_C$ in the angle lies between $\ln m$ and $C_m\approx13.7\ln m$ for large $m$, and we do not know it.

## Is this the natural form?

Statement 1 is. The sine bound with $\log_2m+1$ is its shadow: it replaces the function $v_m$ by its largest value. For a qubit the statement needs no constant at all. For $m\ge3$ the bound of Statement 1 is not attained for formations close to $\ln m$, because there $v_m$ belongs to a mixture and the mixture does not stay a maximiser along the path. For the cost, Statement 5 has the right power of the angle and a constant that is too large by a factor. In the lemma on filters the factor $2+\sqrt2$ is not sharp: in 6000 random pairs the ratio $\|T-\sqrt\sigma\|_2/(2\sin\frac A2)$ stayed below $1.06$. A one-line choice of $T$ would improve the statement.

## Prior work

- *Mechanism of Statement 1, step 3.* Nielsen (quant-ph/9908086) and Winter (arXiv:1507.07775, Corollary 4, proof read).
- *Wilde*, arXiv:1909.01755, Corollary 2, Eqs. (26), (27), read: $|E_F(\rho)-E_F(\sigma)|\le\delta\log_2(m-1)+h(\delta)$ for $\frac12\|\rho-\sigma\|_1\le\varepsilon$, $\delta=\sqrt{\varepsilon(2-\varepsilon)}\le1-\frac1m$. One may take $\delta=\sin A$ (Shirokov, below). Against $(\log_2m+1)\sin A$ it is better at large distance; ours is smaller up to $\sin A=0.50,0.73,0.77$ for $m=2,10,1000$ (floating point). For $m=2$ Statement 2 is exact, so it is at least as good at every distance.
- *Liu, Kanitschar, Arqand, Tan*, arXiv:2210.04874, Theorem 1, read: a bound proportional to the angle for $S(A|C)$ with $C$ classical, also proved on a great circle, with $2\ln\dim A$ for $\dim A\ge5$. They write that the extension to quantum $C$ is not direct and that numerical evidence is in favour.
- *Tan and Tan*, arXiv:2610.25299, Corollary 1, Eq. (62), and Corollary 2, Eq. (69), read: for quantum $C$ the variance belonging to $S(A|C)$ is at most $\operatorname{arccosh}^2(\dim A)$, and $|S(A|C)_\omega-S(A|C)_{\omega'}|\le2\operatorname{arccosh}(\dim A)\arccos F(\omega,\omega')$. This is the second claim of Statement 6 with the angle in place of its sine. With Winter's proof it gives the first claim in the same weaker form. New here is at most the sine, and the bound on the second moment that is not centred.
- *Shirokov*, arXiv:2201.11477, the remark after Proposition 28, read: Wilde's inequality holds with $\delta=\sin A$ (his $F$ is the square of ours).
- *Two qubits.* Streltsov, Kampermann, Bruß, arXiv:1006.3077, Eq. (41), read: the greatest squared root fidelity of $\rho$ with a separable state is $\frac12(1+\sqrt{1-C^2})$, which is $\cos^2\theta(\rho)$ by Wootters' formula. So $\theta(\rho)$ is the angle from $\rho$ to the separable states, and the triangle inequality for angles gives Statement 2(iii) for $m=n=2$. Statement 2(iii) is more only for $n>2$.
- *Reeb and Wolf*, arXiv:1304.0036, Theorem 8, read: the greatest variance of $\ln\frac1p$ in one vector, at $(q,\frac u{m-1},\dots)$, with the same equation for $q$. Here it is needed at fixed entropy and for mixtures.
- *Cost.* Winter's Corollary 4 and Berta, Lami, Tomamichel, arXiv:2408.15226, Eq. (55), read: $|E_C(\rho)-E_C(\sigma)|\le\delta\log(d^2-1)+h(\delta)$ with $\delta=\sqrt{\varepsilon(2-\varepsilon)}$. Statement 6 is smaller for $\delta\le0.4$ and every $d$: the two constants differ by at most $2.22$ bits, largest at $d=2$, and $h(0.4)/0.4>2.42$. In terms of the angle these bounds are of order $\sqrt A$ up to a logarithm, since $\varepsilon$ can be as large as $\sin A$. Statement 5 is of order $A$. The proof of Theorem 11 of arXiv:2612.29274 (after its Eq. (85), read) uses Winter's bound for one copy at a time, with all other factors absorbed in a state $\zeta$, and gets the same modulus for the cost of $\rho\otimes\sigma$, uniformly in $\sigma$. This is the same exchange of one copy at a time as in Statement 5; its modulus is Winter's, not one linear in $A$.

We did not find in print Statement 1, Statement 2 beyond two qubits, or Statements 4 and 5. The search was short (`explore/book/prior-work-B.md` and two further searches).

## Checked how

- (A), (B), (C) are checked by two programs that share no code: `src/bk-steep/exact/` (integers only, with proved error bounds for the logarithm and exponential) and `src/bk-steep/intervals/` (interval arithmetic, mpmath). The second assumes that mpmath's logarithm and exponential are right to $2^{-82}$, and its $\pi$ and one exponential in `iv_tie.py` are taken from mpmath without added slack. This is not proved, so by the rule of `CLAUDE.md` it is a strong check of the first and not a certificate of its own. Tests: `test/bk-steep/`, 66 in all. Results: `runs/bk-steep/intervals.json`, `exact.json`; `test_agree.py` checks that all common enclosures meet.
- (C) covers every $m\ge47$: one by one up to $1000$ (first program) and $400$ (second), and above that by a uniform argument in each program. The two uniform arguments are different, are partly by hand, and are written in the two README files. They also hold from $m=201$ and $m=67$ on, so the ranges overlap.
- (B): $S(q_*)-c_*=0.00425\ldots$ at $m=46$ and $-0.00352\ldots$ at $m=47$.
- `scratch/bk-steep/coupling.py`, floating point: the lemma on filters for 6000 random pairs in dimensions 2 to 6; $\mathbb Ee^{\pm Y}\le d$, the bound on $\mathbb EY^2$ and the gradient formula on random vectors.
- `scratch/bk-steep/speed.py`, floating point: for two qubits with Wootters' formula, ranks 1 to 4, the largest value of $|\theta(\rho)-\theta(\sigma)|/A$ found by local search is $1.0000$.
- `scratch/bk-steep/condent.py`, floating point: local search for the second claim of Statement 6. Largest slopes $2.04$ for $\dim A=2$ (bound $2.634$) and $2.66$ for $\dim A=3$ (bound $3.526$).
- `scratch/bk-steep/modulus.py`, floating point: the greatest change of $E_F$ for large $n$ as a linear programme over pairs of vectors, for $m=2,3,10,100$. It agrees with $\max_\theta[E_m(\theta+A)-E_m(\theta)]$ within the grid error of about $10^{-2}$.

## Unresolved

- The exact greatest change for $m\ge3$ at intermediate distance.
- The best constant for the cost.
