---
id: "bk-urns"
title: "Two urns"
status: "draft"
depends: "The dictionary (symmetric power, condensate, convex roof, level minima). [bo-gap]{.node} (the example)."
source: "nodes/bk-urns.md"
---

*Status on 22 December 2026: draft. The proofs are written, and no referee has read them. This node is vital and needs two independent reviews. Work stopped before the first was asked for. Attack Statement 1, step ⟨1⟩1, and Statement 6(a), steps ⟨1⟩2 and ⟨1⟩3, first. Lean (`nodes/ln-urns.md`, a draft whose statements no fresh reviewer has read) has Statement 4 with the gap and the lower bound of Statement 3 with one preparation for all $A$, by the older proof through duality. It does not have Statement 1, the upper bound of Statement 3, or Statements 5 and 6.*

Draw two particles from an urn that holds $N$ bosons and measure the same observable $A$ on both. The mean of the product is close to the mean of $\langle A\rangle^2$ over some preparation of the one-particle density matrix. This node says how close, with one preparation that serves every observable at once and with no dimension in the error. Drawing without replacement, the bosons can get below every preparation. Drawing with replacement they cannot. Among all convex costs only the square has this property for every number of bosons.

## Setting

::: {.hyp #H1}

$G$ is a state of $N\ge1$ bosons with one-particle space $\mathbb C^d$, that is, a density matrix on the symmetric space $\mathrm{Sym}^N\mathbb C^d$. Its one-particle density matrix is $\rho$. For a Hermitian $d\times d$ matrix $A$, $A_i$ is $A$ on particle $i$ and $\bar A=(A_1+\dots+A_N)/N$. For a unit vector $u$, $u^N$ is the condensate $u^{\otimes N}$, $\langle A\rangle_u=\langle u|A|u\rangle$ and $\operatorname{Var}_u(A)=\langle A^2\rangle_u-\langle A\rangle_u^2$. For $N\ge2$, $\langle A\otimes A\rangle_G=\operatorname{tr}(A_1A_2G)$.

:::

A *preparation* of $\rho$ is a random unit vector $\Psi$ with finitely many values and $\mathbb E|\Psi\rangle\langle\Psi|=\rho$. Then $\langle A\rangle_\Psi$ is a random number of mean $\operatorname{tr}\rho A$.

::: {.definition title="Nearest pair"}

A *nearest pair* is a unit vector $u\in\mathbb C^d$ and a vector $\Phi\in\mathrm{Sym}^N\mathbb C^d$ with
$$\langle\Phi|u^N\rangle=1\quad\text{and}\quad|\langle\Phi|v^N\rangle|\le1\ \text{ for all unit }v .$$

:::

So $u^N$ is a condensate nearest to $\Phi$, and $\Phi$ is scaled to have overlap one with it. Every nonzero $\Psi_0$ in the symmetric space gives a nearest pair: take $u$ where $|\langle v^N|\Psi_0\rangle|$ is greatest and divide $\Psi_0$ by $\langle u^N|\Psi_0\rangle$. The overlap is not zero, because $v\mapsto\langle\Psi_0|v^N\rangle$ is a polynomial whose coefficients are, up to positive factors, the conjugate coordinates of $\Psi_0$. For $X$ an operator write $\operatorname{Re}X=(X+X^\dagger)/2$.

## Every state is an average over nearest pairs

::: {.statement title="1. Nearest pairs"}

Under [H1]{.usehyp}:

(a) There are finitely many nearest pairs $(u_i,\Phi_i)$ and weights $p_i>0$, $\sum_ip_i=1$, with
$$G=\sum_ip_i\operatorname{Re}|u_i^N\rangle\langle\Phi_i| .$$

(b) They can be found one after the other. Let $T_0$ be any state, and for $k\ge0$ let $\Psi_k$ be an eigenvector of $T_k-G$ for its lowest eigenvalue, $(u_{k+1},\Phi_{k+1})$ a nearest pair made from $\Psi_k$, and $T_{k+1}=\frac1{k+1}\sum_{i\le k+1}\operatorname{Re}|u_i^N\rangle\langle\Phi_i|$. Then $\|T_k-G\|_2\le(\sqrt{D_N}+1)/\sqrt k$ for $k\ge1$, with $D_N=\binom{N+d-1}{N}$.

:::

*Example.* Two bosons on a qubit, $G=|\Psi\rangle\langle\Psi|$ with $\Psi=(|00\rangle+|11\rangle)/\sqrt2$. The condensates nearest to $\Psi$ are those of real unit vectors. With $\Phi=\sqrt2\,\Psi$ one has $G=\frac12|00\rangle\langle\Phi|+\frac12|11\rangle\langle\Phi|$.

::: {.proof title="Proof of Statement 1"}

::: {.step #s1}

The set $\mathcal T$ of all averages $\sum_ip_i\operatorname{Re}|u_i^N\rangle\langle\Phi_i|$ over nearest pairs is a compact convex set of Hermitian operators on $\mathrm{Sym}^N\mathbb C^d$.

::: pf

Let $D_N$ be the dimension of the symmetric space and $\nu$ the uniform law of a unit vector. Since $D_N\int|v^N\rangle\langle v^N|\,d\nu=1$ on the symmetric space, $\|\Phi\|^2=D_N\int|\langle\Phi|v^N\rangle|^2d\nu\le D_N$. So the nearest pairs form a closed bounded set, the operators $\operatorname{Re}|u^N\rangle\langle\Phi|$ form a compact set, and the convex hull of a compact set in finite dimension is compact and consists of finite averages.

:::
:::

::: {.step #s2}

For every Hermitian $X$ on the symmetric space there is a nearest pair with $\operatorname{tr}X\operatorname{Re}|u^N\rangle\langle\Phi|=\lambda_{\rm low}(X)\le\operatorname{tr}XG$.

::: pf

Let $X\Psi_0=\lambda_{\rm low}(X)\Psi_0$ and let $(u,\Phi)$ be the nearest pair made from $\Psi_0$. Then $\operatorname{tr}X\operatorname{Re}|u^N\rangle\langle\Phi|=\operatorname{Re}\langle\Phi|X|u^N\rangle=\lambda_{\rm low}(X)\langle\Phi|u^N\rangle=\lambda_{\rm low}(X)$.

:::
:::

::: {.step #s3}

(a) holds.

::: pf

If $G\notin\mathcal T$, a plane separates $G$ from $\mathcal T$: there is a Hermitian $X$ with $\operatorname{tr}XG<\operatorname{tr}XT$ for all $T\in\mathcal T$. This contradicts step ⟨1⟩2.

:::
:::

::: {.step .qed}

(b) holds.

::: pf

Put $B=\sqrt{D_N}+1$. By step ⟨1⟩1 and $\|G\|_2\le1$ every term $T'=\operatorname{Re}|u^N\rangle\langle\Phi|$ has $\|T'-G\|_2\le B$. This is the claim for $k=1$. Let $X_k=T_k-G$. Then $X_{k+1}=\frac k{k+1}X_k+\frac1{k+1}(T'-G)$ with $\operatorname{tr}X_k(T'-G)\le0$ by step ⟨1⟩2. So $\|X_{k+1}\|_2^2\le\frac{k^2}{(k+1)^2}\|X_k\|_2^2+\frac{B^2}{(k+1)^2}$, and $\|X_k\|_2^2\le B^2/k$ gives $\|X_{k+1}\|_2^2\le\frac{(k+1)B^2}{(k+1)^2}$.

:::
:::
:::

## What a nearest pair sees

::: {.statement title="2. Weak values"}

Let $(u,\Phi)$ be a nearest pair and $A,B$ Hermitian. Then $\langle\Phi|\bar B|u^N\rangle=\langle B\rangle_u$, and for $N\ge2$
$$\bigl|\langle\Phi|A_1A_2|u^N\rangle-\langle A\rangle_u^2\bigr|\le\frac{\operatorname{Var}_u(A)}{N-1}.$$

:::

A one-particle observable sees only the condensate. A pair of equal observables sees it up to one variance over $N-1$.

::: {.proof title="Proof of Statement 2"}

::: {.step #p2-s1}

Let $w$ be a unit vector orthogonal to $u$, $\gamma_1=\langle\Phi|w\otimes u^{N-1}\rangle$ and, for $N\ge2$, $\gamma_2=\langle\Phi|w\otimes w\otimes u^{N-2}\rangle$. Then $\gamma_1=0$ and $|\gamma_2|\le1/(N-1)$.

::: pf

For complex $t$ put $v_t=(u+tw)/\sqrt{1+|t|^2}$. As $\Phi$ is symmetric,
$$\langle\Phi|v_t^N\rangle=(1+|t|^2)^{-N/2}\Bigl(1+Nt\gamma_1+\tbinom N2t^2\gamma_2+O(|t|^3)\Bigr),$$
and the modulus is at most $1$. To first order $\operatorname{Re}t\gamma_1\le0$ for every $t$, so $\gamma_1=0$. To second order $\binom N2\operatorname{Re}(t^2\gamma_2)\le\frac N2|t|^2$ for every $t$. Choose the phase of $t$ so that $t^2\gamma_2\ge0$.

:::
:::

::: {.step .qed}

The two claims hold.

::: pf

Write $Bu=\langle B\rangle_uu+\beta w$ with $w\perp u$ a unit vector. Then $\langle\Phi|B_1|u^N\rangle=\langle B\rangle_u+\beta\gamma_1=\langle B\rangle_u$, and every particle gives the same. Write $Au=\langle A\rangle_uu+\alpha w$ with $|\alpha|^2=\operatorname{Var}_u(A)$. Then $\langle\Phi|A_1A_2|u^N\rangle=\langle A\rangle_u^2+2\langle A\rangle_u\alpha\gamma_1+\alpha^2\gamma_2$. Use step ⟨1⟩1.

:::
:::
:::

## One preparation for all observables

::: {.statement title="3. Two urns"}

Under [H1]{.usehyp} there is one preparation $\Psi$ of $\rho$ such that for all Hermitian $A$ at once
$$\mathbb E\langle A\rangle_\Psi^2\;\le\;\langle\bar A^2\rangle_G\;\le\;\mathbb E\langle A\rangle_\Psi^2+\frac2N\,\mathbb E\operatorname{Var}_\Psi(A).$$ {#eq-with}
For $N\ge2$ this is the same as
$$\Bigl|\langle A\otimes A\rangle_G-\mathbb E\langle A\rangle_\Psi^2\Bigr|\;\le\;\frac{\mathbb E\operatorname{Var}_\Psi(A)}{N-1},$$ {#eq-without}
and it implies $\bigl|\langle A\otimes B\rangle_G-\mathbb E\langle A\rangle_\Psi\langle B\rangle_\Psi\bigr|\le\sqrt{\mathbb E\operatorname{Var}_\Psi(A)\;\mathbb E\operatorname{Var}_\Psi(B)}\,/(N-1)$ for all Hermitian $A,B$. No constant can be lowered, for any even $N\ge4$.

:::

Here $\mathbb E\operatorname{Var}_\Psi(A)$ is the mean over the preparation of the variance *inside* each pure state, at most $\|A\|_{\rm op}^2$. The dimension $d$ does not occur.

::: {.proof title="Proof of Statement 3"}

::: {.step #p3-s1}

Let $G=\sum_ip_i\operatorname{Re}|u_i^N\rangle\langle\Phi_i|$ as in Statement 1, and let $\Psi=u_i$ with probability $p_i$. Then $\Psi$ is a preparation of $\rho$.

::: pf

For Hermitian $B$, $\operatorname{tr}\rho B=\operatorname{tr}G\bar B=\sum_ip_i\operatorname{Re}\langle\Phi_i|\bar B|u_i^N\rangle=\sum_ip_i\langle B\rangle_{u_i}$ by Statement 2.

:::
:::

::: {.step #p3-s2}

@eq-without holds for $N\ge2$.

::: pf

The left side is at most $\sum_ip_i\,|\operatorname{Re}\langle\Phi_i|A_1A_2|u_i^N\rangle-\langle A\rangle_{u_i}^2|$. Use Statement 2.

:::
:::

::: {.step #p3-s3}

@eq-with holds, and for $N\ge2$ it is equivalent to @eq-without.

::: pf

Of the $N^2$ pairs in $\bar A^2$, $N$ are equal. So $\langle\bar A^2\rangle_G=\frac1N\operatorname{tr}\rho A^2+(1-\frac1N)\langle A\otimes A\rangle_G$, and $\operatorname{tr}\rho A^2=\mathbb E\langle A^2\rangle_\Psi=\mathbb E\langle A\rangle_\Psi^2+\mathbb E\operatorname{Var}_\Psi(A)$. Hence
$$\langle\bar A^2\rangle_G-\mathbb E\langle A\rangle_\Psi^2=\tfrac1N\mathbb E\operatorname{Var}_\Psi(A)+\tfrac{N-1}N\bigl(\langle A\otimes A\rangle_G-\mathbb E\langle A\rangle_\Psi^2\bigr).$$
For $N=1$ the last term is absent and @eq-with is clear.

:::
:::

::: {.step #p3-s4}

The claim for two observables holds.

::: pf

On the symmetric space $\langle A\otimes B\rangle_G=\frac14\langle(A+B)^{\otimes2}\rangle_G-\frac14\langle(A-B)^{\otimes2}\rangle_G$, and the same identity holds for $\langle A\rangle_\Psi\langle B\rangle_\Psi$. By @eq-without the difference is at most $\frac1{4(N-1)}\mathbb E[\operatorname{Var}_\Psi(A+B)+\operatorname{Var}_\Psi(A-B)]=\frac1{2(N-1)}\mathbb E[\operatorname{Var}_\Psi(A)+\operatorname{Var}_\Psi(B)]$. Replace $A,B$ by $tA,B/t$ and take the best $t>0$ (the limit $t\to0$ or $t\to\infty$ if one of the two mean variances is zero).

:::
:::

::: {.step .qed}

The constants cannot be lowered.

::: pf

Let $d=2$, $N\ge4$ even and $G$ the state with $\bar X=0$: along the $x$ axis, $N/2$ spins up and $N/2$ down. Then $\rho=1/2$ and $\langle\bar X^2\rangle=0$. The total spin is $N/2$, so $\langle\bar X^2+\bar Y^2+\bar Z^2\rangle=1+2/N$ and $\langle\bar Y^2\rangle=\langle\bar Z^2\rangle=\frac12+\frac1N$. Let $\Psi$ satisfy @eq-with, with Bloch vector $(x,y,z)$. The lower bound for $X$ gives $\mathbb Ex^2=0$ with equality, so $\mathbb Ey^2+\mathbb Ez^2=1$. The upper bound for $Y$ reads $\frac12+\frac1N\le\mathbb Ey^2+\frac2N(1-\mathbb Ey^2)$, that is $\mathbb Ey^2\ge\frac12$, and the same holds for $z$. So both are $\frac12$, with equality in both upper bounds. A smaller constant in place of $\frac2N$ would contradict this, and so would, in @eq-without, a smaller constant on either side.

:::
:::
:::

*The idea.* Turning the condensate cannot bring it nearer to $\Phi$. A real turn and an imaginary turn give the two ends of the window.

## The roof between two urns

Let the cost be a sum of squares, $f(u)=\sum_k\langle A_k\rangle_u^2$, with finitely many Hermitian $A_k$. Every cost of degree two in $|u\rangle\langle u|$ is one, up to a constant: it is $\operatorname{tr}K\,P\otimes P$ with $P=|u\rangle\langle u|$, which is diagonal in a suitable orthonormal basis $T_1,T_2,\dots$ of the Hermitian matrices, $\sum_a\kappa_a\langle T_a\rangle_u^2$. Add $c\sum_a\langle T_a\rangle_u^2=c\operatorname{tr}P^2=c$ with $c\ge-\min_a\kappa_a$. Let $R_f$ be the convex roof and
$$L_N(\rho)=\min_G\sum_k\langle A_k\otimes A_k\rangle_G$$
over states $G$ of $N\ge2$ bosons of density $\rho$. This is the energy without replacement (the dictionary's $L_N^{\rm pol}$).

::: {.statement title="4. The roof between two urns"}

For every state $G$ of $N\ge2$ bosons of density $\rho$,
$$L_N(\rho)\;\le\;R_f(\rho)\;\le\;\sum_k\langle\bar A_k^2\rangle_G ,\qquad
0\;\le\;R_f(\rho)-L_N(\rho)\;\le\;\frac{\operatorname{tr}(\rho\sum_kA_k^2)-R_f(\rho)}{N-1}.$$
The numerator is the greatest value of $\sum_k\mathbb E\operatorname{Var}_\Psi(A_k)$ over preparations of $\rho$.

:::

::: {.proof title="Proof of Statement 4"}

::: {.step #p4-s1}

$L_N\le R_f$.

::: pf

If $\Psi$ is a preparation of $\rho$, then $\mathbb E|\Psi^N\rangle\langle\Psi^N|$ has density $\rho$ and energy $\mathbb Ef(\Psi)$.

:::
:::

::: {.step #p4-s2}

$R_f\le\sum_k\langle\bar A_k^2\rangle_G$.

::: pf

Sum the lower bound of @eq-with over $k$. The left side is $\mathbb Ef(\Psi)\ge R_f(\rho)$.

:::
:::

::: {.step .qed}

The bound on the gap holds.

::: pf

Let $s=\operatorname{tr}\rho\sum_kA_k^2$. For every preparation $\sum_k\mathbb E\operatorname{Var}_\Psi(A_k)=s-\mathbb Ef(\Psi)$, and this is greatest at an optimal preparation. Let $G$ attain $L_N$, and take $\Psi$ from Statement 3. By @eq-without $L_N\ge\mathbb Ef(\Psi)-\frac{s-\mathbb Ef(\Psi)}{N-1}=\frac{N\,\mathbb Ef(\Psi)-s}{N-1}\ge\frac{NR_f(\rho)-s}{N-1}$.

:::
:::
:::

*Sharp.* For the state of the last proof and $f=\langle X\rangle^2$: with replacement the energy is $0$, which is the roof. Without, it is $-1/(N-1)$ ([bo-gap]{.node}), and the bound on the gap is an equality.

## Other costs

The same preparation serves other functions of $\bar A$, with an error. Let $\Delta$ be the difference between the greatest and the least eigenvalue of $A$. Let $\varphi$ be a real function on the interval $[\lambda_{\min}(A),\lambda_{\max}(A)]$ of the form $\varphi(x)=\int e^{itx}dm(t)$, with a complex measure $m$ on the line, and write $\|\varphi\|_k=\int|t|^kd|m|(t)$. (For $\varphi=\cos$, $\|\varphi\|_k=1$ for every $k$.)

::: {.statement title="5. Smooth functions of an average"}

Let $\Psi$ be the preparation of Statement 3, made from Statement 1. For all $A$ and $\varphi$ as above at once, with $\|\varphi\|_0,\dots,\|\varphi\|_3$ finite:

(a) $\displaystyle\bigl|\langle\varphi(\bar A)\rangle_G-\mathbb E\varphi(\langle A\rangle_\Psi)\bigr|\le\frac e4\,\frac{\Delta^2}N\,\|\varphi\|_2$.

(b) If $\varphi$ is convex on the interval, $\displaystyle\langle\varphi(\bar A)\rangle_G\ge\mathbb E\varphi(\langle A\rangle_\Psi)-\frac{2e+1}8\,\Bigl(\frac{\Delta^2}N\Bigr)^{3/2}\|\varphi\|_3$.

:::

So for a sum of convex costs $\varphi_k(\langle A_k\rangle)$ with fixed $A_k$, bosons drawn with replacement are never more than order $N^{-3/2}$ below the roof. They can be order $1/N$ above it. The next statement shows that the error cannot be dropped. We do not know whether the power $3/2$ is the best.

::: {.proof title="Proof of Statement 5"}

Fix a nearest pair $(u,\Phi)$, put $a=\langle A\rangle_u$ and $g(z)=\langle\Phi|e^{iz(\bar A-a)}|u^N\rangle$ for complex $z=t+iy$.

::: {.step #p5-s1}

$|g(z)|\le\exp(y^2\Delta^2/4N)$, $g(0)=1$, $g'(0)=0$ and $\operatorname{Re}g''(0)\le0$.

::: pf

$e^{iz(\bar A-a)}u^N=w^N$ with $w=e^{iz(A-a)/N}u$, and $|\langle\Phi|w^N\rangle|\le\|w\|^N$. Now $\|w\|^2=\langle e^{-2y(A-a)/N}\rangle_u$ is the mean of $e^{s(\xi-a)}$ with $s=-2y/N$, where $\xi$ is a random number of mean $a$ in an interval of length $\Delta$. It is at most $e^{s^2\Delta^2/8}$ (Hoeffding's lemma: the second derivative of $\log\mathbb Ee^{s\xi}$ in $s$ is the variance of a law on that interval, so it is at most $\Delta^2/4$). The values at $0$ are from Statement 2, with $g''(0)=-\langle\Phi|(\bar A-a)^2|u^N\rangle$. Its real part is not positive by Statement 2 applied to $A-a$ and the count of equal pairs in step ⟨1⟩3 of the proof of Statement 3.

:::
:::

::: {.step #p5-s2}

For real $t$: $|g(t)-1|\le\frac e4\frac{\Delta^2}Nt^2$ and $|g(t)-1-\frac12g''(0)t^2|\le\frac{2e+1}8\bigl(\frac{\Delta^2}N\bigr)^{3/2}|t|^3$.

::: pf

If $\Delta=0$ then $g=1$. Else let $\varrho=2\sqrt N/\Delta$. On a circle of radius $\varrho$ about a real point $|g|\le e$, so $|g''|\le2e/\varrho^2$ on the real line (Cauchy's estimate). The first bound follows by integrating twice. Let $R(z)=g(z)-1-\frac12g''(0)z^2$. Then $R(z)/z^3$ is entire, and on $|z|=\varrho$ it is at most $(e+1+e)/\varrho^3$, hence also for $|z|\le\varrho$. For real $|t|=\tau\varrho$, $\tau\ge1$, $|g(t)|\le1$ gives $|R(t)|\le2+e\tau^2\le(2e+1)\tau^3$.

:::
:::

::: {.step .qed}

(a) and (b) hold.

::: pf

The spectrum of $\bar A$ lies in the interval, so $\langle\Phi|\varphi(\bar A)|u^N\rangle-\varphi(a)=\int e^{ita}(g(t)-1)\,dm(t)$. Its modulus is at most $\frac e4\frac{\Delta^2}N\|\varphi\|_2$. It also equals $-\frac12g''(0)\varphi''(a)$ plus a term of modulus at most $\frac{2e+1}8(\Delta^2/N)^{3/2}\|\varphi\|_3$, because $\varphi''(a)=-\int t^2e^{ita}dm(t)$. If $\varphi''(a)\ge0$, the real part of the first term is not negative. Average the real parts over the pairs of Statement 1.

:::
:::
:::

## Only squares

Say that a convex function $\varphi$ on the line *respects the roof at $N$* if for every finite family of Hermitian $2\times2$ matrices $A_k$ and every state $G$ of $N$ bosons on a qubit, of density $\rho$,
$$\sum_k\langle\varphi(\bar A_k)\rangle_G\ \ge\ R_f(\rho),\qquad f(u)=\sum_k\varphi(\langle A_k\rangle_u).$$ {#eq-respect}
By Statement 4 every $\varphi(x)=\alpha x^2+\beta x+\gamma$ with $\alpha\ge0$ does so at every $N$, and in every dimension.

::: {.statement title="6. Only squares, and how soon the others fail"}

(a) Let $N$ be even and $\varphi$ convex and twice continuously differentiable. For $h>0$ and $\varphi''(a)>0$ put
$$p=\varphi(a+h)-\varphi(a)-h\varphi'(a),\qquad q=\varphi(a-h)-\varphi(a)+h\varphi'(a),\qquad
K(a,h)=\frac{4pq}{(p+q)\,h^2\varphi''(a)},\qquad K'(a,h)=\frac{p+q}{h^2\varphi''(a)}.$$
If $K(a,h)+K'(a',h')<\dfrac{2N}{N+2}$ for some $a,h,a',h'$, then $\varphi$ does not respect the roof at $N$.

(b) If a convex function respects the roof at infinitely many even $N$, it is a polynomial of degree at most two.

:::

As $h'\to0$, $K'(a',h')\to1$. So the condition in (a) is met as soon as $K(a,h)<\frac{N-2}{N+2}$ somewhere.

*Two examples.* For $\varphi=x^4$ put $y=6a^2/h^2$. Then $K=\frac{(1+y)^2-8y/3}{y(1+y)}$, with least value $\frac43(\sqrt6-2)=0.5993\ldots$ at $y=(3+2\sqrt6)/5$. So $x^4$ fails at every even $N\ge8$, since $\frac{N-2}{N+2}=0.6$ at $N=8$. For $\varphi=e^x$, $K(a,h)\le4q/(h^2e^a)\le4/h$, which tends to $0$. So $e^x$ fails at every even $N\ge4$.

::: {.proof title="Proof of Statement 6(a)"}

Let $N=2j$. For a unit vector $n$ of $\mathbb R^3$ let $n\cdot J=j\,n\cdot\bar\sigma$ be the spin of the $N$ bosons along $n$, with eigenvalues $-j,\dots,j$, where $\bar\sigma$ are the averaged Pauli matrices. If $A=a+hj\,n\cdot\sigma$, then $\bar A=a+h\,n\cdot J$, and $\langle A\rangle_u=a+hj\,n\cdot v$ for the Bloch vector $v$ of $u$.

::: {.step #p6-s1}

*The family.* Put $\psi(x)=\varphi(a+hx)-\varphi(a)-hx\varphi'(a)$ and $d=h^2\varphi''(a)$, and $\tilde\psi,d'$ in the same way from $a',h'$. Then $\psi\ge0$, $\psi(0)=\psi'(0)=0$, $\psi''(0)=d$, $\psi(1)=p>0$, $\psi(-1)=q>0$, and $\tilde\psi(1)+\tilde\psi(-1)=K'd'$. Let $\mu$ be a positive integer, $\lambda=\sqrt{\mu d/d'}$, and for small $s>0$
$$n_\pm=(\cos s,\pm\sin s,0),\qquad e_\pm=(\cos\lambda s,0,\pm\sin\lambda s),$$
$$F_s(v)=\mu\,\psi(j\,n_+\cdot v)+\mu\,\psi(-j\,n_-\cdot v)+\tilde\psi(j\,e_+\cdot v)+\tilde\psi(j\,e_-\cdot v),$$
and let $\hat F_s$ be the operator with $n\cdot J$ in place of $j\,n\cdot v$. If $\langle\hat F_s\rangle_G<\min_{|v|=1}F_s(v)$ for some $G$ and $s$, then @eq-respect fails.

::: pf

$p,q>0$ because $\varphi''\ge0$ is continuous and positive at $a$. The family consists of $\mu$ copies of $a+hj\,n_+\cdot\sigma$, $\mu$ copies of $a-hj\,n_-\cdot\sigma$, and $a'+h'j\,e_\pm\cdot\sigma$. The cost of the family is $F_s(v)$ plus an affine function $\ell(v)$, and its operator is $\hat F_s+\ell(\bar\sigma)$. Every preparation of $\rho$ has $\mathbb E\ell=\ell(r)=\langle\ell(\bar\sigma)\rangle_G$, $r$ the Bloch vector of $\rho$. So the roof is at least $\min F_s+\ell(r)$, and the left side of @eq-respect is $\langle\hat F_s\rangle_G+\ell(r)$.

:::
:::

::: {.step #p6-s2}

*Unit vectors.* $\min_vF_s(v)\ge\mu d\,j^2s^2-o(s^2)$ as $s\to0$.

::: pf

$F_s$ has a minimiser $v_s=(X,Y,Z)$, and $F_s(v_s)\le F_s(0,0,1)=2\tilde\psi$-terms at $\pm j\sin\lambda s$, which is $O(s^2)$. The function $\psi(x)/x^2$ is continuous and positive on $[-j,j]$, with value $d/2$ at $0$: a convex $\psi\ge0$ with $\psi''(0)>0$ vanishes only at $0$. So $\psi(x)\ge cx^2$ there with $c>0$, and $n_+\cdot v_s$ and $n_-\cdot v_s$ are $O(s)$. Their sum is $2X\cos s$, so $X=O(s)$, and all four arguments are $O(s)$. By Taylor's formula at $0$
$$F_s(v_s)=j^2\Bigl[\tfrac{\mu d}2\bigl((X+sY)^2+(X-sY)^2\bigr)+\tfrac{d'}2\bigl((X+\lambda sZ)^2+(X-\lambda sZ)^2\bigr)\Bigr]+o(s^2)\ \ge\ j^2s^2\bigl[\mu dY^2+d'\lambda^2Z^2\bigr]+o(s^2).$$
Now $d'\lambda^2=\mu d$ and $Y^2+Z^2=1-O(s^2)$.

:::
:::

::: {.step #p6-s3}

*Bosons.* Let $\beta=j(j+1)$ and $\kappa=(q-p)/(p+q)$. There is a state $G_s$ with
$$\langle\hat F_s\rangle_{G_s}=\mu d\,s^2\,\frac\beta2\Bigl[K(a,h)+\bigl(1+\tfrac{\kappa^2}{\lambda^2}\bigr)K'(a',h')\Bigr]+O(s^3).$$

::: {.step #p6-s3-1}

*The state.* Let $|m\rangle$, $m=-j,\dots,j$, be the eigenvectors of $J_x$, with phases such that $(J_y\pm iJ_z)|0\rangle=\sqrt\beta\,|\pm1\rangle$. Let $G_s$ be the projector onto the normalised vector $\Psi_s\propto|0\rangle+\frac{s\sqrt\beta}2\kappa\,(|1\rangle+|-1\rangle)$.

::: pf

$J_y\pm iJ_z$ raise and lower $J_x$ by one, because $[J_x,J_y\pm iJ_z]=\pm(J_y\pm iJ_z)$. The norm of $(J_y\pm iJ_z)|0\rangle$ is $\sqrt{j(j+1)}$.

:::
:::

::: {.step #p6-s3-2}

$\langle\psi(n_+\cdot J)\rangle+\langle\psi(-n_-\cdot J)\rangle=s^2\frac\beta2\bigl[(\kappa+1)^2p+(\kappa-1)^2q\bigr]+O(s^3)=s^2\frac\beta2\frac{4pq}{p+q}+O(s^3)$.

::: pf

$n_\pm\cdot J=e^{\mp isJ_z}J_xe^{\pm isJ_z}$, and $e^{\pm isJ_z}|0\rangle=|0\rangle\pm\frac{s\sqrt\beta}2(|1\rangle-|-1\rangle)+O(s^2)$. So the spin along $n_+$ has the value $1$ with probability $s^2\frac\beta4(\kappa+1)^2+O(s^3)$, the value $-1$ with probability $s^2\frac\beta4(\kappa-1)^2+O(s^3)$, and every value beyond $\pm1$ with probability $O(s^4)$. Along $n_-$ the two probabilities are exchanged, and $\psi(-n_-\cdot J)$ costs $q$ at the value $1$ and $p$ at the value $-1$. Recall $\psi(0)=0$. With the chosen $\kappa$, $\kappa+1=2q/(p+q)$ and $\kappa-1=-2p/(p+q)$.

:::
:::

::: {.step #p6-s3-3}

$\langle\tilde\psi(e_+\cdot J)\rangle+\langle\tilde\psi(e_-\cdot J)\rangle=s^2\frac\beta2(\kappa^2+\lambda^2)K'd'+O(s^3)$.

::: pf

$e_\pm\cdot J=e^{\pm i\lambda sJ_y}J_xe^{\mp i\lambda sJ_y}$ and $J_y|0\rangle=\frac{\sqrt\beta}2(|1\rangle+|-1\rangle)$. So the amplitudes of $e^{\mp i\lambda sJ_y}\Psi_s$ at $|1\rangle$ and at $|-1\rangle$ are both $\frac{s\sqrt\beta}2(\kappa\mp i\lambda)+O(s^2)$, and each of the values $\pm1$ has probability $s^2\frac\beta4(\kappa^2+\lambda^2)+O(s^3)$.

:::
:::

::: {.step .qed}

::: pf

Add $\mu$ times ⟨2⟩2 and ⟨2⟩3. Use $\frac{4pq}{p+q}=K(a,h)\,d$ and $\lambda^2d'=\mu d$.

:::
:::
:::

::: {.step .qed}

::: pf

If $K+K'<\frac{2N}{N+2}=\frac{2j^2}\beta$, choose $\mu$, and with it $\lambda$, so large that $\frac\beta2[K+(1+\kappa^2/\lambda^2)K']<j^2$. Then for small $s$ the energy of $G_s$ in step ⟨1⟩3 is below the bound of step ⟨1⟩2. Use step ⟨1⟩1.

:::
:::
:::

*The idea.* Along the great circle $x=0$ all unit vectors cost the same, to second order in the tilt $s$. The cost there is the curvature of $\varphi$ at one point. The bosons do not feel this curvature. Their spin is a whole number, and they pay for a full step up or down. A step up is judged by one member of the family and a step down by its mirror image, and the state can lean towards both.

::: {.proof title="Proof of Statement 6(b)"}

::: {.step #p7-s1}

If $\varphi$ respects the roof at $N$, so does every average $\varphi_\delta(x)=\int\varphi(x-t)\eta_\delta(t)dt$ with a smooth probability density $\eta_\delta$ that vanishes outside $[-\delta,\delta]$.

::: pf

Apply @eq-respect to the family of all $A_k-t_i$, with $t_i$ on a fine grid and repeated in proportion to $\eta_\delta(t_i)$. Divide by the number of repetitions and refine the grid. Both sides converge, because a roof changes by at most the greatest change of the cost.

:::
:::

::: {.step #p7-s2}

Let $\varphi$ be smooth and convex and respect the roof at infinitely many even $N$. Where $\varphi''>0$, $3\varphi''\varphi''''\ge4(\varphi''')^2$.

::: pf

Let $\varphi''(a)>0$. By (a), $K(a,h)+K'(a,h')\ge\frac{2N}{N+2}$ for infinitely many $N$, so $K(a,h)+K'(a,h')\ge2$. Let $h'\to0$: $K(a,h)\ge1$ for every $h>0$. Write $b,c,e$ for the second, third and fourth derivatives at $a$. Then $p+q=h^2(b+\frac{eh^2}{12})+o(h^4)$ and $p-q=\frac{ch^3}3+o(h^4)$. Since $4pq=(p+q)^2-(p-q)^2$, $K\ge1$ reads $p+q-\frac{(p-q)^2}{p+q}\ge h^2b$, that is $\frac{e}{12}-\frac{c^2}{9b}\ge0$.

:::
:::

::: {.step #p7-s3}

Under the same assumptions $\varphi$ is a polynomial of degree at most two.

::: pf

If $\varphi''$ vanishes everywhere, $\varphi$ is affine. Else let $I$ be a largest open interval on which $w=\varphi''>0$, and $g=w^{-1/3}$ on $I$. Then $g''=\frac19w^{-7/3}(4w'^2-3ww'')\le0$ by step ⟨1⟩2, so $g$ is concave. If $I$ had a finite end, $w$ would tend to $0$ there and $g$ to infinity. But a concave function lies below each of its tangents. So $I$ is the whole line, and a positive concave function on the whole line is constant.

:::
:::

::: {.step .qed}

::: pf

By steps ⟨1⟩1 and ⟨1⟩3 every $\varphi_\delta$ is a polynomial of degree at most two. As $\delta\to0$, $\varphi_\delta\to\varphi$ at every point, and a limit of such polynomials at every point is one.

:::
:::
:::

## What it says on the circle

Real amplitudes: states are points $(x_0,z_0)$ of the disc, pure states are points of the circle.

- *Statement 1* for $N=2$ is the example given there: the balanced pair is a sum over two perpendicular real states. In general the vectors $u_i$ are complex, also when $G$ is real.
- *Statements 3 and 4 with one square.* For $f=x^2$, the square of $\langle X\rangle$, the roof on the disc is $x_0^2$: prepare $\rho$ from the two ends of the chord $x=x_0$. So
$$x_0^2-\frac{1-x_0^2}{N-1}\le L_N\le x_0^2\le\langle\bar X^2\rangle_G .$$
On the diameter $z_0=0$ the least value of $\langle\bar X^2\rangle_G$ is explicit: it is the height at $x_0$ of the polygon through the points $(t,t^2)$ with $t=-1,-1+\frac2N,\dots,1$. These $t$ are the eigenvalues of $\bar X$, and a mixture of two neighbouring eigenvectors attains it. The polygon is above the parabola by at most $1/N^2$.
- *Two squares are too many for real preparations.* On the circle $x^2+z^2=1$, so the real roof of $x^2+z^2$ is $1$. The real state $(|y_+\rangle^{\otimes N}+|y_-\rangle^{\otimes N})/\sqrt2$, $N\ge3$, has density $1/2$ and $\langle\bar X^2+\bar Z^2\rangle=2/N$. Here $y_\pm$ are the two eigenvectors of $Y$. Statement 3 holds for this state with the complex preparation $y_\pm$. Real bosons see the roof over complex amplitudes.
- *Statement 6* says nothing on the circle. Its proof needs the full circle $x=0$ of unit vectors, and on the rebit only the two points $\pm z$ remain.

## What was already known

- *Statement 2* is, up to notation, F. G. Jeronimo, P. Wu and J. Xu, arXiv:2608.02590, Lemma 3.3, Eqs. (3.8) and (3.9). They use it for one ground state and get the rate $1/(N-1)$ for the greatest possible difference without a constraint on the density (Proposition 3.5).
- A dimension-free theorem for pairs of bosons is their Theorem 6.1: the pair state is within $O(N^{-1/2})$ in Hilbert and Schmidt norm of a mixture of condensates, and that power is the best. @eq-without controls less, only products $A\otimes B$, and has the rate $1/(N-1)$, the density exactly, and the variance of the preparation as the constant.
- For commuting squares and a one-particle operator that preserves positive functions, the second inequality of Statement 4 is the classical bound of the mean-field theory: M. Lewin, arXiv:1510.04407, Lemmas 3.2 and 3.3, Eq. (3.3). With one or two squares the roof is $\sum_k(\operatorname{tr}\rho A_k)^2$ (G. Tóth and J. Pitrik, arXiv:2605.03022, Eq. (S26c)) and the inequality is that of Cauchy and Schwarz. New content starts with three squares.
- An upper bound on $\langle\bar A^2\rangle_G$ by the Fisher information, for all permutation-invariant states, follows from the proof of Theorem 2 of Tóth and Pitrik. It is not a consequence of Statement 3.
- The sizes $1/N$ of drawing with and without replacement are classical; see [bo-gap]{.node}.
- We did not find in print Statement 1, the form of Statement 3 with one preparation for all observables, the bound on the gap with the variance of $\rho$, or Statements 5 and 6. The search is described in `explore/prior-art/wave-08.md`, Section 4, and in two further web searches on 22 December 2026 (dimension-free de Finetti theorems; spectral and nuclear norm of symmetric tensors). Statement 6 has no standard name, so a search says little.

## Checked how

All numbers here are floating point, from `runs/bk-urns/`, and support the proofs without replacing them. The code is `src/bk-urns/`, the tests `test/bk-urns/` (11 tests, all passed on 22 December 2026). The author of the proofs wrote both, and there is no second implementation.

*Statements 1 to 3* (`nearest.py`). For a random pure state $G$ the weights $p_i$ were fitted over nearest pairs found by numerical search. The residual is the distance from $G$ to the average found. The position of $\langle\bar A^2\rangle_G$ in the window of @eq-with is $0$ at the lower end and $1$ at the upper end. The table gives its range over 300 random observables. The last column is the greatest ratio of the error of the iteration in Statement 1(b) to its bound.

| $d$ | $N$ | Seed | Pairs | Residual | Position in the window | Iteration / bound |
|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 5 | 5.1e-14 | 0.147 to 0.853 | 0.28 |
| 2 | 3 | 1 | 16 | 2.7e-14 | 0.117 to 0.869 | 0.21 |
| 2 | 4 | 1 | 25 | 5.8e-14 | 0.259 to 0.723 | 0.25 |
| 2 | 5 | 1 | 36 | 3.7e-14 | 0.315 to 0.736 | 0.23 |
| 3 | 2 | 1 | 28 | 3.4e-06 | 0.078 to 0.905 | 0.19 |
| 3 | 2 | 2 | 27 | 1.4e-05 | 0.118 to 0.873 | 0.20 |
| 3 | 3 | 1 | 57 | 3.0e-03 | 0.248 to 0.738 | 0.20 |

The run with $d=3$, $N=3$ stopped at its time limit and did not converge. The errors in Statement 5 were inside their bounds in all runs.

*Statement 6(a)* (`costs.py`, 40 digits). The family and the state of the proof were built as matrices at one small $s$, and the least cost of a unit vector was found by minimisation on the sphere. The table gives the roof bound minus the energy of the bosons, divided by $\mu ds^2$. A positive number is a failure of @eq-respect.

| Cost | $N$ | Found | Predicted by the proof |
|---|---|---|---|
| $x^4$ | 6 | -0.5961 | -0.5960 |
| $x^4$ | 8 | 0.0068 | 0.0068 |
| $x^4$ | 10 | 1.0098 | 1.0099 |
| $x^4$ | 20 | 12.0352 | 12.0365 |
| $e^x$ | 2 | -0.3057 | -0.3057 |
| $e^x$ | 4 | 0.2963 | 0.2963 |
| $e^x$ | 6 | 1.1657 | 1.1655 |

The value for $x^4$ at $N=8$ is positive but small, since $0.5993$ is close to $0.6$. Only this family was tried, so a negative number does not show that the cost respects the roof.

## Is this the natural form?

We think that Statement 1 is. It has no observable, no cost and no constraint in it, and everything about pairs follows by reading off one matrix element. The earlier version of this node (`explore/book/BOOK.md`, Section 3) went through the dual of the roof, a ground state of the dual problem and a second separation argument to exchange "for each cost a preparation" with "one preparation for all costs". One separation does all of it.

Two things are not settled. The preparation in Statement 3 is not explicit; Statement 1(b) computes it, and [bk-chords]{.node} gives one by hand for a qubit. And the lower bound in @eq-with is an equality for some observables, while on a qubit another preparation leaves a margin of a factor $1+\frac2N$ in the variance for all of them. Whether that is so in every dimension is discussed in [bk-chords]{.node}.
