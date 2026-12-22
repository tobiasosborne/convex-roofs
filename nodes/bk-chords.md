---
id: "bk-chords"
title: "Chords, and three bosons"
status: "draft"
depends: "The dictionary. [bk-urns]{.node}, Statement 1 (Statement 6 here), Statement 3 (context) and Statement 6(a) (one row of a table). [qb-setup]{.node} (conventions)."
source: "nodes/bk-chords.md"
---

*Status on 22 December 2026: draft. The proofs are written, and no referee has read this version. An earlier proof of Statement 1 was checked by the lead. The node needs one review. Work stopped before it was asked for. Attack Statement 5 first, then Statement 3(b). Lean (`nodes/ln-urns.md`, a draft whose statements no fresh reviewer has read) has Statements 1, 2(b) and 4. It does not have Statements 3, 5 and 6.*

On a qubit the preparation that [bk-urns]{.node} finds by an abstract argument can be drawn by hand. Put a random line through the state and go to one of its two ends. The variances of the bosons are then those of the preparation, all enlarged by the same factor. The factor is slightly more than one, and this margin decides which other convex costs the bosons respect: those whose second derivative varies by no more than the factor $1+2/N$. For two bosons there is a larger class. For three and more it is lost.

## Setting

::: {.hyp #H1}

$G$ is a state of $N\ge1$ bosons on a qubit, that is, on the symmetric space of $(\mathbb C^2)^{\otimes N}$, with one-particle density matrix $\rho=(1+r\cdot\sigma)/2$ and Bloch vector $r$, $|r|<1$. $\bar A=(A_1+\dots+A_N)/N$ is the average of a Hermitian $2\times2$ matrix $A$ over the particles, $\bar\sigma=(\bar X,\bar Y,\bar Z)$, and $\operatorname{Var}_G(\bar A)=\langle\bar A^2\rangle_G-\langle\bar A\rangle_G^2$.

:::

A *preparation* of $\rho$ is a random unit vector $\Psi$ with $\mathbb E|\Psi\rangle\langle\Psi|=\rho$, on a qubit a random point $v$ of the unit sphere with mean $r$. $\operatorname{Var}\langle A\rangle_\Psi$ is the variance of the random number $\langle A\rangle_\Psi=\langle\Psi|A|\Psi\rangle$. For $A=a+b\cdot\sigma$ it is $\operatorname{Var}(b\cdot v)$. If $|r|=1$ then $G$ is a condensate and there is nothing to say.

## Random chords

::: {.statement title="1. The chord preparation"}

Under [H1]{.usehyp} there is one preparation $\Psi$ of $\rho$, with at most six values, such that for all Hermitian $A$ at once
$$\operatorname{Var}_G(\bar A)=\Bigl(1+\frac{2}{N(1-|r|^2)}\Bigr)\operatorname{Var}\langle A\rangle_\Psi .$$ {#eq-chord}

:::

::: {.proof title="Proof of Statement 1"}

::: {.step #s1}

Let $C_{ab}=\frac12\langle\bar\sigma_a\bar\sigma_b+\bar\sigma_b\bar\sigma_a\rangle_G-r_ar_b$. Then $C\ge0$, $\operatorname{Var}_G(\bar A)=b\cdot Cb$ for $A=a+b\cdot\sigma$, and $\operatorname{tr}C=1-|r|^2+2/N$.

::: pf

The second claim is the definition, and it gives the first. For the trace, $X\otimes X+Y\otimes Y+Z\otimes Z=2\,\mathrm{SWAP}-1$ is $1$ on symmetric vectors. So $\bar X^2+\bar Y^2+\bar Z^2=\frac1{N^2}\bigl(3N+N(N-1)\bigr)=1+\frac2N$.

:::
:::

::: {.step #s2}

For a unit vector $w$ the line $r+\mathbb Rw$ meets the sphere at $r+t_1w$ and $r-t_2w$ with $t_1,t_2>0$ and $t_1t_2=1-|r|^2$. The random point that is $r+t_1w$ with probability $\frac{t_2}{t_1+t_2}$ and $r-t_2w$ with probability $\frac{t_1}{t_1+t_2}$ has mean $r$ and covariance matrix $(1-|r|^2)\,ww^{\mathsf T}$.

::: pf

$|r+tw|^2=1$ reads $t^2+2t\,r\cdot w-(1-|r|^2)=0$. The product of the roots is $-(1-|r|^2)$. The mean is $r$, and the variance along $w$ is $\frac{t_1^2t_2+t_2^2t_1}{t_1+t_2}=t_1t_2$.

:::
:::

::: {.step .qed}

::: pf

Draw $w$ among the eigenvectors of $C$ with probability eigenvalue over trace, so that $\mathbb Eww^{\mathsf T}=C/\operatorname{tr}C$, and then a point of the chord as in step ⟨1⟩2. The mean is $r$ for every $w$, so the covariances add up to $(1-|r|^2)\,C/\operatorname{tr}C$. By step ⟨1⟩1 this is $C$ divided by $1+\frac2{N(1-|r|^2)}$.

:::
:::
:::

*The idea.* All chords through a point have the same product of segments. So a random chord can be given any shape of covariance, and its size is always $1-|r|^2$.

## What follows at once

::: {.statement title="2. Covariances, quadratic costs, pairs"}

Let $|r|<1$.

(a) The covariance matrices of the preparations of $\rho$ are exactly the matrices $P\ge0$ with $\operatorname{tr}P=1-|r|^2$. A symmetric matrix $M$ has $M\ge\mathbb Evv^{\mathsf T}$ for some preparation if and only if $M\ge rr^{\mathsf T}$ and $\operatorname{tr}M\ge1$.

(b) For the cost $f(v)=v\cdot Kv+k\cdot v$ on the sphere, $K$ symmetric, $R_f(r)=f(r)+(1-|r|^2)\,\lambda_{\rm low}(K)$. One chord along an eigenvector of the lowest eigenvalue of $K$ is optimal.

(c) A state of two bosons on a qubit is a mixture of condensates if and only if $\langle A\otimes A\rangle\ge\langle A\otimes1\rangle^2$ for all Hermitian $A$.

(d) Let $N\ge2$. The two-particle density matrix of $G$ is entangled if and only if $\operatorname{Var}_G(\bar A)<\frac1N\operatorname{Var}_\rho(A)$ for some $A$, where $\operatorname{Var}_\rho(A)=\operatorname{tr}\rho A^2-(\operatorname{tr}\rho A)^2$.

(e) Let $G$ be real, that is, a state with real entries in the basis of eigenvectors of $Z$. There is a preparation of $\rho$ by real unit vectors with $\mathbb E\langle A\rangle_\Psi^2\le\langle\bar A^2\rangle_G$ for all real symmetric $A$ if and only if $\langle\bar Y^2\rangle_G\le2/N$.

:::

::: {.proof title="Proof of Statement 2"}

::: {.step #p2-s1}

(a) holds.

::: pf

A covariance matrix is positive, and $\mathbb E|v|^2=1$ gives the trace. Conversely use random chords as in Statement 1 with $P$ in place of $C$. For the second claim, $M\ge\mathbb Evv^{\mathsf T}\ge rr^{\mathsf T}$ and $\operatorname{tr}\mathbb Evv^{\mathsf T}=1$ give one direction. For the other let $C=M-rr^{\mathsf T}\ge0$. Its trace is at least $1-|r|^2>0$, and the preparation with covariance $\frac{1-|r|^2}{\operatorname{tr}C}C\le C$ serves.

:::
:::

::: {.step #p2-s2}

(b) holds.

::: pf

$\mathbb Ef(v)=f(r)+\operatorname{tr}KP$ with $P$ the covariance matrix. The least value of $\operatorname{tr}KP$ over the matrices of (a) is $(1-|r|^2)\lambda_{\rm low}(K)$, attained at $P=(1-|r|^2)ww^{\mathsf T}$, which is one chord.

:::
:::

::: {.step #p2-s3}

(c) holds.

::: pf

If the state is $\mathbb E|\Psi\Psi\rangle\langle\Psi\Psi|$, the inequality is $\mathbb E\langle A\rangle_\Psi^2\ge(\mathbb E\langle A\rangle_\Psi)^2$. Conversely let $M_{ab}=\langle\sigma_a\otimes\sigma_b\rangle$ and $r_a=\langle\sigma_a\otimes1\rangle$. The inequality says $M\ge rr^{\mathsf T}$, and $\operatorname{tr}M=1$. By (a) there is a preparation with covariance $M-rr^{\mathsf T}$, or $|r|=1$ and the state is a condensate. Then $\mathbb E|\Psi\Psi\rangle\langle\Psi\Psi|$ has the same $r$ and $M$, and these fix a symmetric operator on the two particles.

:::
:::

::: {.step #p2-s4}

(d) holds.

::: pf

Counting equal and unequal pairs, $\operatorname{Var}_G(\bar A)=\frac1N\operatorname{Var}_\rho(A)+(1-\frac1N)\bigl(\langle A\otimes A\rangle_G-(\operatorname{tr}\rho A)^2\bigr)$. The two-particle density matrix is a state of two bosons. If it is a mixture of products, it is a mixture of condensates, since every product vector in the range of a symmetric state is a condensate. Use (c).

:::
:::

::: {.step .qed}

(e) holds.

::: pf

Real unit vectors are the points of the unit circle in the $xz$ plane. The proofs of Statement 1 and of (a) hold word for word in the disc. So the preparation exists if and only if the $2\times2$ matrix $M$ of $\frac12\langle\bar\sigma_a\bar\sigma_b+\bar\sigma_b\bar\sigma_a\rangle_G$, $a,b\in\{x,z\}$, has $M\ge rr^{\mathsf T}$, which is true, and $\operatorname{tr}M\ge1$. And $\operatorname{tr}M=1+\frac2N-\langle\bar Y^2\rangle_G$.

:::
:::
:::

In (d) a variance below that of $N$ independent draws is what the literature calls spin squeezing. It can bring one variance to zero. The sum of the three, $1-|r|^2+\frac2N$, never moves.

## Which other costs

By @eq-chord the bosons have a margin of a factor $1+\frac2N$ at least. It pays for a cost that is not quite a square.

::: {.statement title="3. The window of a cost"}

Let $0<m\le M$.

(a) Let $\varphi$ be twice differentiable on an interval that contains the spectrum of $A$, with $m\le\varphi''\le M$ there. If $\dfrac Mm\le1+\dfrac2{N(1-|r|^2)}$, then $\mathbb E\,\varphi(\langle A\rangle_\Psi)\le\langle\varphi(\bar A)\rangle_G$ for the chord preparation $\Psi$ of Statement 1. In particular $M/m\le1+\frac2N$ suffices for every $G$, and one preparation serves all such $A$ and $\varphi$.

(b) Let $N$ be even and $\dfrac Mm>1+\dfrac2N$. There are a twice continuously differentiable function $\varphi$ on the line with $m\le\varphi''\le M$, four observables $A_1,\dots,A_4$ and a state $G$ with
$$\sum_{k=1}^4\langle\varphi(\bar A_k)\rangle_G<R_f(\rho),\qquad f(u)=\sum_{k=1}^4\varphi(\langle A_k\rangle_u).$$

:::

So for the class of all $\varphi$ with $m\le\varphi''\le M$ and even $N$ the answer is exact. Bosons respect the roof if and only if $N\le\dfrac{2}{M/m-1}$. A cost that is a square up to a relative change $\varepsilon$ of the second derivative survives up to $N=2/\varepsilon$, and in the class not longer.

::: {.proof title="Proof of Statement 3"}

::: {.step #p3-s1}

(a) holds.

::: pf

Let $a=\operatorname{tr}\rho A$ and $\ell(x)=\varphi(a)+\varphi'(a)(x-a)$. Then $\ell(x)+\frac m2(x-a)^2\le\varphi(x)\le\ell(x)+\frac M2(x-a)^2$ on the interval. The spectrum of $\bar A$ lies in the interval, and $\bar A$ and $\langle A\rangle_\Psi$ have mean $a$. So $\langle\varphi(\bar A)\rangle_G\ge\varphi(a)+\frac m2\operatorname{Var}_G(\bar A)$ and $\mathbb E\varphi(\langle A\rangle_\Psi)\le\varphi(a)+\frac M2\operatorname{Var}\langle A\rangle_\Psi$. Use @eq-chord.

:::
:::

::: {.step #p3-s2}

*The data for (b).* Let $j=N/2$, $\beta=j(j+1)$ and $0<\delta<\frac12$. Let $\varphi$ be even with $\varphi(0)=0$, $\varphi''=M$ on $[-\delta,\delta]$, $\varphi''=m$ outside $[-2\delta,2\delta]$, and $\varphi''$ continuous with values in $[m,M]$. Let $G$ be the state with $J_x=0$, where $n\cdot J=j\,n\cdot\bar\sigma$ is the total spin along $n$. For small $s>0$ let $A_k=j\,n_k\cdot\sigma$ with $n_k=(\cos s,\sin s\cos\alpha_k,\sin s\sin\alpha_k)$ and $\alpha_k=0,\frac\pi2,\pi,\frac{3\pi}2$.

::: pf

Definitions. $G$ has density $1/2$.

:::
:::

::: {.step #p3-s3}

$\sum_k\langle\varphi(\bar A_k)\rangle_G=2\beta\varphi(1)s^2+O(s^4)$, and $\varphi(1)\le\frac m2+2\delta(M-m)$.

::: pf

$\bar A_k=n_k\cdot J$. To first order in $s$ a turn by $s$ about an axis perpendicular to $x$ takes the eigenvector $J_x=0$ to itself plus $\frac{s\sqrt\beta}2$ times each of the eigenvectors $J_x=\pm1$, up to phases. So $n_k\cdot J$ has each of the values $\pm1$ with probability $\frac{s^2\beta}4+O(s^4)$ and values beyond with probability $O(s^4)$. Now $\varphi(0)=0$ and $\varphi$ is even. Finally $\varphi(1)=\int_0^1(1-t)\varphi''(t)dt$.

:::
:::

::: {.step #p3-s4}

For small $s$, $f\ge Mj^2\sin^2s$ on all unit vectors.

::: pf

For small $s$, $f(0,0,1)=Mj^2\sin^2s$. Let $f(v)\le f(0,0,1)$. Since $\varphi(x)\ge\frac m2x^2$, all $n_k\cdot v$ are $O(s)$, hence $|j\,n_k\cdot v|\le\delta$ for small $s$, and $f(v)=\frac M2j^2\sum_k(n_k\cdot v)^2$. With $v=(X,Y,Z)$ this sum is $4X^2\cos^2s+2(Y^2+Z^2)\sin^2s\ge2\sin^2s$ if $\sin^2s\le\frac23$.

:::
:::

::: {.step .qed}

(b) holds.

::: pf

$M>(1+\frac2N)m$ is $j^2M>\beta m$. Choose $\delta$ so small that $j^2M>\beta\,(m+4\delta(M-m))\ge2\beta\varphi(1)$, and then $s$ small. By steps ⟨1⟩3 and ⟨1⟩4 the bosons are below the least value of $f$, hence below its roof.

:::
:::
:::

*The idea of (b).* Unit vectors on the great circle $x=0$ stay where $\varphi''=M$. The spin of the bosons is a whole number. It is $0$, or it jumps by one over the place where $\varphi''$ is large, and pays for $\varphi''=m$.

For a single function the exact number can be smaller than the class allows. [bk-urns]{.node}, Statement 6(a), gives an upper bound for even $N$:

| Cost | Respects the roof | Fails |
|---|---|---|
| $x^2$ | every $N$ | never |
| $e^x$, $(x)_+^3$ | $N\le2$ (Statement 4) | every $N\ge3$ (Statement 5) |
| $x^4$ | $N\le2$ (Statement 4) | every even $N\ge8$ ([bk-urns]{.node}, 6(a)) |
| all $\varphi$ with $m\le\varphi''\le M$ | $N\le2/(M/m-1)$ | every even $N$ above |

For $x^4$ and $3\le N\le7$ the question is open. A numerical search found no failure there, but it was narrow, and its random part also missed the failures at $N=9$ and $10$ that states near a sharp axis show (`runs/bk-urns/quartic-note.md`).

## Two bosons

::: {.statement title="4. Two bosons on a qubit"}

Let $N=2$. There is one preparation $\Psi$ of $\rho$ with $\mathbb E\varphi(\langle A\rangle_\Psi)\le\langle\varphi(\bar A)\rangle_G$ for all Hermitian $A$ and all functions $\varphi$ on the line for which $\varphi$ and $\varphi''$ are convex, for example $x^4$, $e^x$ and $(x)_+^3$.

:::

::: {.proof title="Proof of Statement 4"}

::: {.step #p4-s1}

It is enough to take $G=|\Gamma\rangle\langle\Gamma|$ with $\Gamma=\sqrt{l_1}\,e_1\otimes e_1+\sqrt{l_2}\,e_2\otimes e_2$, $l_1\ge l_2\ge0$, $l_1+l_2=1$, in an orthonormal basis $e_1,e_2$, and $A=n\cdot\sigma$ with a unit vector $n=(x,y,z)$, where the Pauli matrices refer to this basis.

::: pf

If $G$ is a mixture, mix the preparations. A pure state of two bosons is a symmetric matrix, and every symmetric matrix is $U\operatorname{diag}(\sqrt{l_1},\sqrt{l_2})U^{\mathsf T}$ with $U$ unitary (Takagi). If $A=a+b\,n\cdot\sigma$, replace $\varphi$ by $\varphi(a+b\,\cdot)$, which is in the same class.

:::
:::

::: {.step #p4-s2}

*The preparation* is $\Psi=\sqrt{l_1}\,e_1\pm\sqrt{l_2}\,e_2$ with a fair sign. With $R=l_1-l_2$, $S=2\sqrt{l_1l_2}$, $a=Rz$ and $c=S|x|$, the number $\langle A\rangle_\Psi$ is $a+c$ or $a-c$ with probability $\frac12$ each, and $|a|+c\le1$.

::: pf

The two Bloch vectors are $(\pm S,0,R)$, and $R^2+S^2=1$.

:::
:::

::: {.step #p4-s3}

*The bosons.* $\bar A$ has the values $1,0,-1$ with probabilities $P_+,P_0,P_-$, where $P_+-P_-=a$ and $P_+\ge\max(a,0)+\frac{c^2}2$.

::: pf

In $\Gamma$ the means of $X\otimes X,Y\otimes Y,Z\otimes Z$ are $S,-S,1$, and those of the mixed products vanish. So $P_++P_-=\langle\bar A^2\rangle=\frac12(1+z^2+S(x^2-y^2))$. With $y^2=1-x^2-z^2$ and $R=\sqrt{1-S^2}$,
$$4P_+=2(P_++P_-)+2a=\bigl(\sqrt{1-S}+\sqrt{1+S}\,z\bigr)^2+2Sx^2 .$$
The first term is at least $4Rz=4a$, and at least $0$. And $S\ge S^2$.

:::
:::

::: {.step #p4-s4}

It is enough to prove, for $a,c\ge0$ with $a+c\le1$,
$$\tfrac12[\varphi(a+c)+\varphi(a-c)]\le(1-a)\varphi(0)+a\varphi(1)+\tfrac{c^2}2[\varphi(1)+\varphi(-1)-2\varphi(0)].$$ {#eq-three}

::: pf

If $a<0$, replace $n$ by $-n$ and $\varphi(x)$ by $\varphi(-x)$. The mean of $\varphi$ over the bosons is $\varphi(0)+a(\varphi(0)-\varphi(-1))+P_+[\varphi(1)+\varphi(-1)-2\varphi(0)]$. It grows with $P_+$, since the bracket is not negative. At $P_+=a+\frac{c^2}2$ it is the right side.

:::
:::

::: {.step #p4-s5}

For fixed $c$ it is enough to prove @eq-three at $a=0$ and at $a=1-c$.

::: pf

The left side is convex in $a$ and the right side is affine.

:::
:::

::: {.step #p4-s6}

@eq-three holds at $a=0$.

::: pf

Let $g(t)=\frac12[\varphi(t)+\varphi(-t)]$. Then $g''$ is even and convex, so it does not decrease for $t>0$, and neither does $g'(t)/t=\int_0^1g''(\tau t)d\tau$. So $g$ is a convex function of $t^2$, and $g(c)\le(1-c^2)g(0)+c^2g(1)$. This is @eq-three at $a=0$.

:::
:::

::: {.step #p4-s7}

@eq-three holds at $a=1-c$.

::: pf

Both sides agree when $\varphi$ is affine. So subtract a supporting line at $0$ and assume $\varphi(0)=0$, $\varphi\ge0$. With $t=1-2c\in[-1,1]$ the claim is $\varphi(t)\le\frac14[(1+t)^2\varphi(1)+(1-t)^2\varphi(-1)]$. By convexity $\varphi(t)\le|t|\,\varphi(\pm1)$ with the sign of $t$, and $4|t|\le(1+|t|)^2$.

:::
:::

::: {.step .qed}

::: pf

Steps ⟨1⟩1 to ⟨1⟩7.

:::
:::
:::

## Three and more

The class of Statement 4 does not survive a third boson. The reason can be seen in a picture. Choose two axes close to $+x$ and $-x$, both tilted a little towards $+y$. The bosons can be in a state in which the spin along each of the two axes is surely not positive. A unit vector with this property lies in a thin lune, a slice of the sphere like that of an orange, which runs from the pole $+z$ over $-y$ to the pole $-z$. The mean of $y$ is almost zero, so the unit vectors must crowd at the two poles. There $z^2$ is nearly one. For the bosons $\bar Z^2$ has a mean close to $\frac12+\frac1N$.

::: {.statement title="5. Three and more bosons"}

Let $N\ge3$. There is a pure state $G$ of $N$ bosons on a qubit for which no preparation $\Psi$ of its density satisfies $\mathbb E\varphi(\langle A\rangle_\Psi)\le\langle\varphi(\bar A)\rangle_G$ for all Hermitian $A$, when

(a) $\varphi=(x)_+^3$, or

(b) $\varphi=e^x$.

In both cases there are finitely many $A_k$ with $\sum_k\langle\varphi(\bar A_k)\rangle_G<R_f(\rho)$, $f(u)=\sum_k\varphi(\langle A_k\rangle_u)$.

:::

Here $(x)_+=\max(x,0)$. The third power has no part in it: $(x)_+^p$ fails for every $p>1$, by the same proof.

::: {.proof title="Proof of Statement 5"}

::: {.step #p5-s1}

*The state.* Let $j=N/2$, and let $m_0=0$ for even $N$, $m_0=\frac12$ for odd $N$, and $c_0=m_0/j$. For $0<s<\frac\pi2$ let $n_1=(\cos s,\sin s,0)$ and $n_2=(-\cos s,\sin s,0)$. There is a pure state $G_s$ in which $n_1\cdot J\le m_0$ surely and $n_2\cdot J\le-m_0$ surely.

::: pf

The eigenvectors of $n_1\cdot J$ with values $-j,\dots,m_0$ span a space of dimension $j+m_0+1$. Those of $n_2\cdot J$ with values $-j,\dots,-m_0$ span one of dimension $j-m_0+1$. The sum is $2j+2$, one more than the dimension of the whole space. So the two have a common vector.

:::
:::

::: {.step #p5-s2}

As $s\to0$, $G_s$ tends to the state $J_x=m_0$. So the Bloch vector $r_s$ of its density tends to $(c_0,0,0)$, and $\langle\bar Z^2\rangle_{G_s}\to\frac12(1+\frac2N-c_0^2)$.

::: pf

A limit point of $G_s$ has $J_x\le m_0$ and $-J_x\le-m_0$ surely, because the projections onto $\{n\cdot J>m\}$ depend continuously on $n$. In the state $J_x=m_0$ the means of $\bar Y^2$ and $\bar Z^2$ are equal, and $\bar X^2+\bar Y^2+\bar Z^2=1+\frac2N$.

:::
:::

::: {.step #p5-s3}

*The lune.* Let $\Psi$ be a preparation of the density of $G_s$, with Bloch vector $v=(X,Y,Z)$, such that $n_1\cdot v\le c_0$ and $n_2\cdot v\le-c_0$ surely. Then $\mathbb EZ^2\ge1-c_0^2-\varepsilon_s$ with $\varepsilon_s\to0$ as $s\to0$.

::: pf

The two conditions are $|X\cos s-c_0|\le-Y\sin s$. So $Y\le0$, and $\mathbb E|Y|=-\mathbb EY$ is the modulus of the $y$ component of $r_s$, which tends to $0$. Now $Z^2=1-X^2-Y^2$ with $Y^2\le|Y|$ and $X^2\le(c_0+|Y|\sin s)^2/\cos^2s\le(c_0^2+3|Y|)/\cos^2s$.

:::
:::

::: {.step #p5-s4}

For small $s$ no preparation has both the property of step ⟨1⟩3 and $\mathbb EZ^2\le\langle\bar Z^2\rangle_{G_s}$.

::: pf

By steps ⟨1⟩2 and ⟨1⟩3 it is enough that $1-c_0^2>\frac12(1+\frac2N-c_0^2)$, that is $1-c_0^2>\frac2N$. For even $N$ this is $N>2$. For odd $N$, $c_0=\frac1N$ and it is $N^2-2N-1>0$, true for $N\ge3$.

:::
:::

::: {.step #p5-s5}

Fix such an $s$ and $G=G_s$. If a preparation satisfies the inequality for $\varphi$ and all $A$, with $\varphi$ as in (a) or (b), then it has the two properties of step ⟨1⟩4.

::: pf

(a) Take $A=n_1\cdot\sigma-c_0$. The bosons pay $\langle(n_1\cdot\bar\sigma-c_0)_+^3\rangle=0$, because $n_1\cdot\bar\sigma=n_1\cdot J/j\le c_0$ surely. So $n_1\cdot v\le c_0$ surely. In the same way $A=n_2\cdot\sigma+c_0$ gives $n_2\cdot v\le-c_0$. Take $A=1+\epsilon Z$ with $0<\epsilon<1$. The means of $Z$ agree, so $3\mathbb EZ^2+\epsilon\mathbb EZ^3\le3\langle\bar Z^2\rangle+\epsilon\langle\bar Z^3\rangle$. Let $\epsilon\to0$.
(b) Take $A=\kappa(n_1\cdot\sigma-c_0)$ with $\kappa\to\infty$. The bosons pay at most $1$. If $n_1\cdot v>c_0$ had positive probability, the left side would tend to infinity. The same with $n_2$. Then take $A=\epsilon Z$ and $A=-\epsilon Z$, add, subtract $2$ on both sides, divide by $\epsilon^2$ and let $\epsilon\to0$.

:::
:::

::: {.step .qed}

*Finitely many $A_k$.*

::: pf

The laws $\mu$ on the sphere with mean $r$ form a compact convex set, and $L_A(\mu)=\int\varphi(\langle A\rangle)d\mu-\langle\varphi(\bar A)\rangle_G$ is affine and continuous in $\mu$. By steps ⟨1⟩4 and ⟨1⟩5 no $\mu$ has $L_A(\mu)\le0$ for all $A$. By compactness there are $A_1,\dots,A_K$ for which no $\mu$ has all $L_{A_k}(\mu)\le0$. The points $(L_{A_1}(\mu),\dots,L_{A_K}(\mu))$ form a compact convex set that misses the closed negative orthant, so there are weights $w_k\ge0$ with $\sum_kw_kL_{A_k}(\mu)>0$ for all $\mu$. By compactness the weights can be taken rational, and then whole. Repeat $A_k$ $w_k$ times.

:::
:::
:::

*An example with numbers* is $N=4$ and $s=0.03$. See "Checked how".

## Three levels and more

For $d\ge3$ the pure states no longer fill the sphere around the centre of the state space, and there is no chord through a state of rank three. [bk-urns]{.node}, Statement 3, still gives one preparation with $\mathbb E\langle A\rangle_\Psi^2\le\langle\bar A^2\rangle_G$ for all $A$. What survives of the construction, and what does not?

::: {.statement title="6. Dimension three and more"}

Let $G$ be a state of $N$ bosons with one-particle space $\mathbb C^d$, $d\ge2$, and density $\rho$.

(a) *The constant.* Let $T_1,\dots,T_{d^2}$ be an orthonormal basis of the Hermitian $d\times d$ matrices for the inner product $\operatorname{tr}XY$. For every $G$ and every preparation $\Psi$ of $\rho$
$$\sum_a\mathbb E\langle T_a\rangle_\Psi^2=1,\qquad\sum_a\langle\bar T_a^2\rangle_G=1+\frac{d-1}N,\qquad\sum_a\operatorname{Var}\langle T_a\rangle_\Psi=1-\operatorname{tr}\rho^2 .$$

(b) *Two explicit cases.* Let $G$ have the sharp occupation numbers $n_i=Np_i$ in a basis $e_i$. Then $\Psi=\sum_i\sqrt{p_i}\,e^{i\theta_i}e_i$ with independent uniform phases has
$$\langle\bar A^2\rangle_G-\mathbb E\langle A\rangle_\Psi^2=\frac1N\sum_{i<j}(p_i+p_j)|A_{ij}|^2 .$$
Let $N=2$ and $G$ be the vector $\sum_i\sqrt{l_i}\,e_i\otimes e_i$. Then $\Psi=\sum_i\pm\sqrt{l_i}\,e_i$ with independent fair signs has $\mathbb E\langle A\rangle_\Psi^2\le\langle\bar A^2\rangle_G$ for all $A$.

(c) *No common factor.* If $d\ge3$ and the $p_i$ in (b) are positive and not all equal, no preparation of $\rho$ has $\operatorname{Var}_G(\bar A)=\gamma\operatorname{Var}\langle A\rangle_\Psi$ for all $A$ with one number $\gamma$.

(d) *No linear recipe.* There is no map $G\mapsto\mu_G$ from the states of $N$ bosons to the laws on unit vectors (up to phase) that respects mixtures, $\mu_{tG+(1-t)G'}=t\mu_G+(1-t)\mu_{G'}$, and gives a preparation of the density of $G$ for every $G$. This holds for $d=2$ too.

:::

So the constant $|r|^2+\operatorname{tr}P=1$ of the qubit becomes $\operatorname{tr}\rho^2+\sum_a\operatorname{Var}\langle T_a\rangle_\Psi=1$, and the excess of the bosons over it is $\frac{d-1}N$ for every state. The common factor does not survive. By (d) any recipe has to depend on $G$ in a nonlinear way, as the chords do, and measuring $G$ with a fixed apparatus is not one. A recipe that works in every dimension is the iteration of [bk-urns]{.node}, Statement 1(b): find a lowest eigenvector and the condensate nearest to it, again and again.

::: {.proof title="Proof of Statement 6"}

::: {.step #p6-s1}

(a) holds.

::: pf

$\sum_aT_a\otimes T_a=\mathrm{SWAP}$, which has mean $1$ in $\Psi\otimes\Psi$ and in $G$ for two different particles, and $\operatorname{tr}\rho^2$ in $\rho\otimes\rho$. And $\sum_aT_a^2=d$. So $\sum_a\langle\bar T_a^2\rangle_G=\frac dN+\frac{N-1}N$.

:::
:::

::: {.step #p6-s2}

(b) holds.

::: pf

For occupation numbers $n_i$, $\langle\bar A^2\rangle_G=\bigl(\sum_ip_iA_{ii}\bigr)^2+\frac1{N^2}\sum_{i\ne j}|A_{ij}|^2n_j(n_i+1)$. The second sum is $\sum_{i<j}|A_{ij}|^2\bigl(2p_ip_j+\frac{p_i+p_j}N\bigr)$. For the preparation, terms with different pairs of phases are uncorrelated, and $\mathbb E\langle A\rangle_\Psi^2=\bigl(\sum_ip_iA_{ii}\bigr)^2+\sum_{i<j}2p_ip_j|A_{ij}|^2$.
For $N=2$ write $A_{ij}=R_{ij}+iI_{ij}$ and $q_{ij}=\sqrt{l_il_j}\le\frac12$. Then $\langle A\otimes A\rangle_G=\sum_il_iA_{ii}^2+2\sum_{i<j}q_{ij}(R_{ij}^2-I_{ij}^2)$ and $\mathbb E\langle A\rangle_\Psi^2=(\sum_il_iA_{ii})^2+4\sum_{i<j}q_{ij}^2R_{ij}^2$. With $\langle\bar A^2\rangle=\frac12\operatorname{tr}\rho A^2+\frac12\langle A\otimes A\rangle$ the difference $\langle\bar A^2\rangle_G-\mathbb E\langle A\rangle_\Psi^2$ is
$$\Bigl[\sum_il_iA_{ii}^2-\bigl(\sum_il_iA_{ii}\bigr)^2\Bigr]+\sum_{i<j}\Bigl[\tfrac12(\sqrt{l_i}-\sqrt{l_j})^2I_{ij}^2+\bigl(\tfrac12(\sqrt{l_i}+\sqrt{l_j})^2-4q_{ij}^2\bigr)R_{ij}^2\Bigr].$$
All terms are nonnegative, since $\frac12(\sqrt{l_i}+\sqrt{l_j})^2\ge2q_{ij}\ge4q_{ij}^2$.

:::
:::

::: {.step #p6-s3}

(c) holds.

::: pf

For diagonal $A$, $\operatorname{Var}_G(\bar A)=0$. So $\gamma\operatorname{Var}\langle A\rangle_\Psi=0$, and $\gamma\ne0$ by (a) and $\operatorname{Var}_G\ne0$. Hence $|\Psi_i|^2=p_i$ surely. For $i\ne j$ let $A$ be $|e_i\rangle\langle e_j|+|e_j\rangle\langle e_i|$ and $A'$ be $i|e_i\rangle\langle e_j|-i|e_j\rangle\langle e_i|$. Since $\operatorname{tr}\rho A=\operatorname{tr}\rho A'=0$, $\operatorname{Var}\langle A\rangle_\Psi+\operatorname{Var}\langle A'\rangle_\Psi=4p_ip_j$, while for $G$ the sum is $4p_ip_j+\frac2N(p_i+p_j)$. So $\gamma=1+\frac1{2N}\bigl(\frac1{p_i}+\frac1{p_j}\bigr)$ for every pair, which for $d\ge3$ forces all $p_i$ to be equal.

:::
:::

::: {.step .qed}

(d) holds.

::: pf

If $G=|u^N\rangle\langle u^N|$, then $\rho=|u\rangle\langle u|$ is pure, and its only preparation is $u$ itself. The operators on the symmetric space form a space of finite dimension, and there are infinitely many condensates. So there are different unit vectors $u_1,\dots,u_K$ (up to phase) and numbers $c_i$, not all zero, with $\sum_ic_i|u_i^N\rangle\langle u_i^N|=0$. The trace gives $\sum_ic_i=0$. Bring the negative terms to the other side and divide by the common sum. This is one state written as two mixtures of condensates with no condensate in common. A map that respects mixtures would give it two different laws.

:::
:::
:::

## What it says on the circle

Real amplitudes: the points $r=(x_0,z_0)$ of the disc.

- *Statement 1* holds in the disc with $\langle\bar X^2+\bar Z^2\rangle=1+\frac2N-\langle\bar Y^2\rangle$ in place of $1+\frac2N$. So the factor in @eq-chord becomes $1+\frac{2/N-\langle\bar Y^2\rangle_G}{1-|r|^2}$, for real $A$ and real preparations. It can be below one. By Statement 2(e) real bosons have a real preparation for all squares if and only if $\langle\bar Y^2\rangle_G\le\frac2N$. For $N=2$ this is always true. The state $(|y_+\rangle^{\otimes N}+|y_-\rangle^{\otimes N})/\sqrt2$ has $\langle\bar Y^2\rangle=1$ and fails from $N=3$ on.
- *Statement 2(b)* for a cost of degree two, in angles $f(\theta)=\alpha\cos2\theta+(\text{first harmonics})$ after a turn: the roof is $f$ extended to the disc as $\alpha(z^2-x^2)$ plus the affine part, minus $|\alpha|(1-|r|^2)$. The optimal chord is parallel to the $x$ axis if $\alpha>0$, to the $z$ axis if $\alpha<0$.
- *Statement 4.* If $\Gamma$ is real with $\sqrt{l_1},\sqrt{l_2}$ of equal sign, the two points $(\pm S,R)$ are the ends of the chord through $\rho$ perpendicular to the axis of $\rho$, and the preparation is real. For opposite signs, such as $(|00\rangle-|11\rangle)/\sqrt2$, it is not, and the statement says nothing about real preparations.
- *Statements 3(b) and 5* say nothing on the circle. Both need a whole great circle of unit vectors between the two groups of tilted axes, and the disc has only the two points $\pm z$.

## What was already known

- *Statement 2(a).* L. Fialkow and J. Nie, arXiv:0908.3230, Theorem 4.7(a), applied to the quadric $|v|^2=1$, gives the possible covariance matrices on spheres of every dimension. For the roof on a qubit see G. Tóth and J. Pitrik, arXiv:2605.03022, Theorem S1. The proof by chords is ours.
- *Statement 2(b)* is T. J. Osborne, quant-ph/0203087, Theorem 1, with the chord along the lowest eigenvector (there for mixtures of rank two in any dimension).
- *Statement 2(c)* is in A. R. Usha Devi, M. S. Uma, R. Prabhu and A. K. Rajagopal, quant-ph/0601035, and in G. Tóth and O. Gühne, arXiv:0812.4453 and 0908.3679, Observation 1, by the partial transpose.
- We did not find in print the common factor in Statement 1 or Statements 3 to 6. For Statement 1 the ingredients are known: the total spin and the possible covariance matrices.

## Checked how

All numbers here are floating point, from `runs/bk-urns/`, and support the proofs without replacing them. The code is `src/bk-urns/chords.py` and `costs.py`, the tests `test/bk-urns/` (11 tests, all passed on 22 December 2026). The author of the proofs wrote both, and there is no second implementation.

*Statement 1.* 360 random states, $N=1,2,3,4,7,10$: greatest deviation from @eq-chord 4e-15.

*Statement 2(b).* 10 random costs, roof by a linear programme on 4000 points of the sphere. The programme can only be too high. It was above the formula by 0.0015 to 0.0068.

*Statement 3(b).* The family of the proof at $\delta=0.01$, $s=10^{-4}$. The last two columns are the least cost of a unit vector minus the energy of the bosons, divided by $s^2$. Positive means that the bosons are below the roof.

| $N$ | $1+2/N$ | $M/m$ | Found | Predicted by the proof |
|---|---|---|---|---|
| 2 | 2.00 | 1.8 | -0.2476 | -0.2476 |
| 2 | 2.00 | 2.2 | 0.1286 | 0.1286 |
| 4 | 1.50 | 1.4 | -0.4714 | -0.4714 |
| 4 | 1.50 | 1.6 | 0.2928 | 0.2928 |
| 10 | 1.20 | 1.15 | -1.3839 | -1.3839 |
| 10 | 1.20 | 1.25 | 1.0268 | 1.0268 |

*Statement 4.* @eq-three was tried on 1,000,000 random cases and the statement on 300 random states, without a violation.

*Statement 5* at $s=0.03$. If the lower bound on $\mathbb EZ^2$ from the lune is above $\langle\bar Z^2\rangle_G$, there is no preparation.

| $N$ | $\langle\bar Z^2\rangle_G$ | $\mathbb EZ^2$ at least | Preparation |
|---|---|---|---|
| 2 | 0.9991 | 0.9400 | not excluded |
| 3 | 0.7766 | 0.8174 | none |
| 4 | 0.7480 | 0.9102 | none |
| 5 | 0.6774 | 0.8571 | none |
| 6 | 0.6631 | 0.8806 | none |
| 7 | 0.6283 | 0.8464 | none |
| 8 | 0.6194 | 0.8512 | none |
| 20 | 0.5245 | 0.6851 | none |

*Statement 6.* The sum in (a) at $d=3$, $N=4$ is 1.5, as it should be. The formulas in (b) hold to 1e-15. Parts (c) and (d) were not checked by computer.

## Is this the natural form?

Statement 1 seems to us the natural form on a qubit: an equality, one line of geometry, and the one place where the bosons enter is the total spin. Statement 3 is its use, and it is exact in both directions for even $N$.

For odd $N$ the two sides of Statement 3 do not meet. The proof of (b), started from $J_x=\frac12$, needs $M/m>1+\frac{2N}{N^2-1}$, and (a) allows $1+\frac2N$. For $d\ge3$ the natural statement would be that there is always one preparation with $\operatorname{Var}_G(\bar A)\ge(1+\frac2N)\operatorname{Var}\langle A\rangle_\Psi$ for all $A$. Statement 3(a) with $M/m\le1+\frac2N$ would then hold in every dimension. This is open. The note `runs/bk-urns/margin-note.md` has short proofs, not reviewed, for mixtures of states with sharp occupation numbers in one basis, for mixtures of condensates, and for pure states of two bosons. It reduces the general case to a statement without $N$, which has not been tested. Nine numerical searches for a counterexample, at $d=3$ and once at $d=4$, found none. The least margins were near $1+\frac2N$, close to densities with eigenvalues $\frac12,\frac12,0$.
