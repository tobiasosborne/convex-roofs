---
id: "bk-coins"
title: "Coins, equal prices and paying a fraction"
status: "draft"
depends: "[rb-formation]{.node}, Statement 1. [rf-duality]{.node}, Statements 1–3 (optimal preparations exist). [rf-continuity]{.node}, first statement (a roof is continuous). [bk-steep]{.node}, Statement 3 (draft; only the upper bound in Statement 6). [bk-density]{.node}, Statements 1(b) and 3(c) (draft; only case (ii) of Statements 7 and 8). Winter, arXiv:1507.07775, Lemma 1 and Corollary 4. For comparison: [bo-rate]{.node}, [mc-ladder]{.node}."
source: "nodes/bk-coins.md"
---

**What is missing.** Written in one sitting on 22 December 2026 and handed in on short notice. No referee has read it, and the author has not reread the finished text as a whole.
*Full proofs are written for* Statements 1 to 5, the lemma, the lower bound of Statement 6, inequality @eq-cut, and Statements 7 and 8 for pure states and for states on a Schmidt span. *Proved only given a draft node:* the upper bound of Statement 6 (given [bk-steep]{.node}, Statement 3), and Statements 7 and 8 for all other mixed states (given [bk-density]{.node}). *Only sketched:* the remark that the leading term in Statement 6 also follows from Winter's proof, and the short argument for pure states after Statement 7. *Not looked at:* the $\frac{d-1}2\log N$ term for $d$ letters, the constant term in Statement 2, and whether Statement 8 follows from the theorem of Parentin and Ganardi. *Least tested:* Statement 5(b) and Statement 7 have no numerical check of their constants.

This node has three parts. *Coins:* on the span of $|00\rangle$ and $|11\rangle$ the entanglement of formation is the entropy of a sequence of coin flips, and bosons make all sequences with the same count equally likely. *Equal prices:* $\rho^{\otimes n}$ is a mixture of pure states that all have the same entanglement, and this common price exceeds the average price by at most about one bit, or by $O(\log n)$. *A fraction:* if one may pay only the fraction $x$ of the cost, on average or for every member, the best fidelity with $\rho^{\otimes n}$ tends to $x$.

What is conditional. Statements 1 to 5 use no draft node. The upper bound in Statement 6 uses [bk-steep]{.node}. Statements 7 and 8 use no draft node for pure states and for states on a Schmidt span, which includes the circle. For other mixed states they use [bk-density]{.node}, whose inequality is in print in preprints of December 2026.

## Words and notation

::: {.hyp #H1}

$A\otimes B$ is one pair, of finite dimension, $d=\min(\dim A,\dim B)$. $\rho$ is a state of one pair. For $n$ pairs Alice holds all $A$s and Bob all $B$s. Logarithms have base 2, $\ln$ is natural, $H$ is the entropy of a probability vector, $S$ of a density matrix, $h(p)=H(p,1-p)$. For a unit vector $\chi$ of $n$ pairs $E(\chi)$ is the entropy of Alice's reduced state. A *preparation* of $\omega$ is a finite list of unit vectors $\psi_i$, its *members*, with weights $p_i>0$ and $\sum_ip_i|\psi_i\rangle\langle\psi_i|=\omega$. $E_F(\omega)$ is the least mean $\sum_ip_iE(\psi_i)$, and $E_C(\rho)=\lim_nE_F(\rho^{\otimes n})/n=\inf_nE_F(\rho^{\otimes n})/n$.

:::

A list of vectors $\Phi_i$, not normalised, with $\sum_i|\Phi_i\rangle\langle\Phi_i|=\omega$ is the same thing: the weights are $|\Phi_i|^2$, and zero vectors are dropped. A *random* vector $\Phi$ with finitely many values and $\mathbb E|\Phi\rangle\langle\Phi|=\omega$ is also a preparation: the value $\Phi$ with probability $P$ has weight $P|\Phi|^2$.

The *fidelity* is $\operatorname{Fid}(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1^2$, the square of the root fidelity. We use Uhlmann's theorem in this form. If $\sum_i|\Phi_i\rangle\langle\Phi_i|=\sigma$, padded by zero vectors to a length at least the dimension, then
$$
 \sqrt{\operatorname{Fid}(\rho,\sigma)}=\max\Big|\sum_i\langle\Phi_i|\Psi_i\rangle\Big|\quad\text{over lists with }\sum_i|\Psi_i\rangle\langle\Psi_i|=\rho .
$$ {#eq-uhlmann}
Proof: as matrices with columns $\Phi_i$, $\Psi_i$ one has $\Phi=\sqrt\sigma\,U$ with $UU^\dagger=1$ and may take $\Psi=\sqrt\rho\,VU$, $V$ unitary, and $\max_V|\operatorname{tr}\sqrt\sigma\sqrt\rho V|=\|\sqrt\sigma\sqrt\rho\|_1$. No other $\Psi$ gives more, because $\|\Psi\Phi^\dagger\|_1$ has the form $|\operatorname{tr}\sqrt\rho\,W\sqrt\sigma|$ with $\|W\|\le1$.

Let $e_1,\dots,e_d$ and $f_1,\dots,f_d$ be orthonormal vectors of Alice and of Bob. The span $\mathcal S$ of the $d$ products $e_i\otimes f_i$ is called a *Schmidt span* here. Every pure state lies in one, by its Schmidt decomposition. The *disc* of the house example is the set of real states on the Schmidt span of $|00\rangle,|11\rangle$. To *read* a pair on $\mathcal S$ is to measure it in the basis $e_i\otimes f_i$; the result is a letter $i$. Reading $n$ pairs gives a word $w$. A unit vector in $\mathcal S^{\otimes n}$ is $\chi=\sum_wa_w|w\rangle|w\rangle$. Alice's reduced state is diagonal with entries $|a_w|^2$, so
$$
 E(\chi)=H(w).
$$ {#eq-word}

For $0\le s\le1$ put $F(s)=h\big(\tfrac12(1+\sqrt{1-s^2})\big)$. By [rb-formation]{.node}, Statement 1, $F$ is increasing and convex on $[0,1]$. With $s=1/\cosh u$ one finds $F'(s)=u/(\sinh u\,\ln2)$, so $F'(1)=1/\ln2$.

## Coins

::: {.statement title="1. Formation counts words"}

Assume [H1]{.usehyp}, and let $\mathcal S$ be a Schmidt span with $d\ge1$ letters.

(a) Let $\Omega$ be a state on $\mathcal S^{\otimes n}$ with one-pair states $\omega_1,\dots,\omega_n$ and average $\bar\omega$. Its word $w$ has $H(w)\ge\sum_kE_F(\omega_k)\ge nE_F(\bar\omega)$, and $E_F(\Omega)\ge\sum_kE_F(\omega_k)\ge nE_F(\bar\omega)$. In particular $E_C(\rho)=E_F(\rho)$ for $\rho$ on $\mathcal S$.

(b) Let $\rho$ be a state on $\mathcal S$. Let $N$ bosons live on $\mathcal S$, in a pure or mixed state with one-particle density $\rho$, and let $K_i$ be the number of letters $i$ in the word. Then
$$
 N\,E_F(\rho)-\log\tbinom{N+d-1}{d-1}\ \le\ \min\ \mathbb E\log\frac{N!}{K_1!\cdots K_d!}\ \le\ N\,E_F(\rho),
$$
where the minimum is over all such states, and $\binom{N+d-1}{d-1}\le(N+1)^{d-1}$.

(c) For $d=2$ put $s=2|\langle e_1f_1|\rho|e_2f_2\rangle|$ and $K=K_2$. Then $E_F(\rho)=F(s)$ and $N F(s)-\log(N+1)\le\min\mathbb E\log\binom NK\le N F(s)$.

:::

The number in (b) is an entanglement. The state of $N$ bosons with counts $k$ is unique: it is the equal superposition of $|w\rangle|w\rangle$ over the $N!/\prod k_i!$ words with these counts. So once the counts are known, Alice and Bob share exactly $\log(N!/\prod k_i!)$ Bell pairs' worth of entanglement, with equal Schmidt coefficients.

::: proof

::: {.step #s1}

If a state $\omega$ on $\mathcal S$ is read, the letter has entropy at least $E_F(\omega)$.

::: pf

Let $\psi_j$ with weights $p_j$ prepare $\omega$. All $\psi_j$ lie in $\mathcal S$. By @eq-word for one pair, $E(\psi_j)$ is the entropy of the letter of $\psi_j$. The letter of $\omega$ has the mean law, and the entropy is concave. So its entropy is at least $\sum_jp_jE(\psi_j)\ge E_F(\omega)$.

:::
:::

::: {.step #s2}

$H(w)\ge\sum_kE_F(\omega_k)\ge nE_F(\bar\omega)$.

::: pf

Read the pairs in order. Given a prefix $u$ of $k-1$ letters with probability $P(u)>0$, let $\omega_k^u$ be the state of pair $k$. Then $\sum_uP(u)\omega_k^u=\omega_k$. By [step 1](#s1) the entropy of letter $k$ given $u$ is at least $E_F(\omega_k^u)$. Roofs are convex, so the mean over $u$ is at least $E_F(\omega_k)$. The entropy of a word is the sum of these conditional entropies. Convexity again gives the second inequality.

:::
:::

::: {.step #s3}

(a) holds.

::: pf

Let $\chi_j$ with weights $p_j$ be an optimal preparation of $\Omega$. The $\chi_j$ lie in $\mathcal S^{\otimes n}$. By @eq-word and [step 2](#s2), $E(\chi_j)\ge\sum_kE_F((\chi_j)_k)$, where $(\chi_j)_k$ is the state of pair $k$. The mean of $(\chi_j)_k$ over $j$ is $\omega_k$. Take the mean and use convexity. For $\Omega=\rho^{\otimes n}$ this gives $E_F(\rho^{\otimes n})\ge nE_F(\rho)$. The opposite inequality holds for products of preparations.

:::
:::

::: {.step #s4}

Lower bound in (b).

::: pf

In a state of $N$ bosons all words with the same counts have the same probability, because permutations of the bosons do not change the state. So $H(w)=H(K)+\mathbb E\log(N!/\prod K_i!)$. There are $\binom{N+d-1}{d-1}=\prod_{j=1}^{d-1}\frac{N+j}j\le(N+1)^{d-1}$ possible count vectors, so $H(K)\le\log\binom{N+d-1}{d-1}$. All one-pair states are $\rho$. Apply [step 2](#s2).

:::
:::

::: {.step #s5}

Upper bound in (b). More precisely, for an optimal preparation $\psi_j,p_j$ of $\rho$ the minimum is at most $NE_F(\rho)-\sum_jp_jH(K|j)$, where $K|j$ are the counts of $N$ independent letters of $\psi_j$.

::: pf

The boson state $\sum_jp_j|\psi_j\rangle\langle\psi_j|^{\otimes N}$ has one-particle density $\rho$. Given $j$ the word consists of $N$ independent letters, each of entropy $E(\psi_j)$, and words with equal counts are equally likely. So given $j$ the mean of $\log(N!/\prod K_i!)$ is $NE(\psi_j)-H(K|j)$.

:::
:::

::: {.step .qed}

::: pf

The minimum in (b) is attained: the function is linear on a compact set of states. For (c), a unit vector $ae_1f_1+be_2f_2$ has entanglement $h(|a|^2)=F(2|ab|)$. In a preparation of $\rho$ the mean of $a\bar b$ is the off-diagonal entry, of modulus $s/2$. $F$ is increasing and convex, so every preparation costs at least $F(s)$. The two vectors with this off-diagonal entry and $|a|^2=\frac12(1\pm\sqrt{1-s^2})$ cost $F(s)$. Since $\rho_{11}\rho_{22}\ge s^2/4$, $\rho_{11}$ lies between the two values of $|a|^2$, and a mixture of the two is $\rho$.

:::
:::
:::

*On the circle.* $s=|x|$. The two vectors are the ends of the horizontal chord through $\rho$. The word is a sequence of flips of a coin with bias $\frac12(1\pm\sqrt{1-x^2})$.

*The same without quantum mechanics.* A random $K$ in $\{0,\dots,N\}$ with law $p_k$ satisfies $\mathbb E\log\binom NK\ge NF(s)-\log(N+1)$ for $s=\frac2N\sum_k\sqrt{(k+1)(N-k)\,p_kp_{k+1}}$. This is (c) for the vector $\sum_k\sqrt{p_k}|k\rangle$.

::: {.statement title="2. Half a logarithm"}

In the setting of Statement 1(c) let $B_N=\min\mathbb E\log\binom NK$ and $p=\frac12(1-\sqrt{1-s^2})$. For every $N\ge1$ and every $\rho$
$$
 H(\operatorname{Bin}(N,p))\ \le\ N F(s)-B_N\ \le\ \tfrac12\log\big(12(N+1)\big),
$$
and for $s>0$ the left side is at least $\frac12\log\frac{2Ns^2}\pi$. So for fixed $s>0$ the gap is $\frac12\log N$ up to a bounded term, and the upper bound does not depend on $s$.

:::

::: proof

::: {.step #p2-s1}

$NF(s)-B_N\ge H(\operatorname{Bin}(N,p))\ge\frac12\log\frac{2Ns^2}{\pi}$.

::: pf

The first inequality is [step 5](#s5) above: for both chord ends $K$ is binomial with parameter $p$ or $1-p$. For the second, $P(K=k)$ is a Fourier coefficient of $(1-p+pe^{i\theta})^N$, and $|1-p+pe^{i\theta}|^2=1-4p(1-p)\sin^2\frac\theta2=1-s^2\sin^2\frac\theta2\le e^{-s^2\theta^2/\pi^2}$ for $|\theta|\le\pi$. So $P(K=k)\le\frac1{2\pi}\int_{-\infty}^\infty e^{-Ns^2\theta^2/(2\pi^2)}d\theta=\sqrt{\frac\pi{2Ns^2}}$ for every $k$, and $H(K)\ge-\log\max_kP(K=k)$.

:::
:::

::: {.step #p2-s2}

Put $X=(K+\frac12)/(N+1)$. Then $\mathbb E\,h(X)\ge F\big(\frac{Ns}{N+1}\big)\ge F(s)-\frac{sF'(s)}{N+1}$.

::: pf

Let $\Gamma$ be the boson state, $p_k$ the law of $K$. Counting single changes of a letter gives $N\langle e_1f_1|\rho|e_2f_2\rangle=\sum_k\sqrt{(k+1)(N-k)}\,\Gamma_{k,k+1}$, up to complex conjugation, and $|\Gamma_{k,k+1}|\le\sqrt{p_kp_{k+1}}\le\frac12(p_k+p_{k+1})$. Hence
$$
 Ns\le\mathbb E\big[\sqrt{(K+1)(N-K)}+\sqrt{K(N-K+1)}\big].
$$
With $a=K+\frac12$, $b=N-K+\frac12$ the bracket is $\sqrt{(a+\frac12)(b-\frac12)}+\sqrt{(a-\frac12)(b+\frac12)}$. The two radicands add up to $2ab-\frac12$, so the bracket is at most $2\sqrt{ab}=(N+1)\,2\sqrt{X(1-X)}$. Since $h(X)=F(2\sqrt{X(1-X)})$ and $F$ is convex and increasing, the first inequality follows. The second is the tangent of $F$ at $s$.

:::
:::

::: {.step #p2-s3}

$\binom Nk\ge2^{(N+1)h(x)}/\sqrt{2\pi(N+1)}$ with $x=(k+\frac12)/(N+1)$, for $0\le k\le N$.

::: pf

First, $k!\le\sqrt{2\pi}\,\big(\frac{k+1/2}e\big)^{k+1/2}$. The logarithm of the ratio of the right side to the left changes from $k-1$ to $k$ by $\int_{k-1/2}^{k+1/2}\ln y\,dy-\ln k\le0$, by concavity of $\ln$. So the ratio decreases with $k$, and by Stirling's formula it tends to $1$. Use this for $k!$ and $(N-k)!$, and $(N+1)!\ge\sqrt{2\pi(N+1)}\big(\frac{N+1}e\big)^{N+1}$ for $N!=(N+1)!/(N+1)$. The powers of $e$ cancel, and what is left is the claim.

:::
:::

::: {.step .qed}

::: pf

By [steps 2](#p2-s2) and [3](#p2-s3), $B_N\ge(N+1)F(s)-sF'(s)-\frac12\log(2\pi(N+1))$. So the gap is at most $sF'(s)-F(s)+\frac12\log(2\pi(N+1))$. The function $sF'-F$ has derivative $sF''\ge0$, so it is at most its value $\frac1{\ln2}-1$ at $s=1$. Since $2^{2/\ln2-2}=e^2/4$, the bound is $\frac12\log\big(\frac{\pi e^2}2(N+1)\big)$, and $\pi e^2/2=11.6\ldots<12$.

:::
:::
:::

| $N$ | 2 | 8 | 32 | 128 | 512 | 2048 | limit $F(s)$ |
|:--|--:|--:|--:|--:|--:|--:|--:|
| $B_N/N$, $s=0.6$ | 0.0500 | 0.2462 | 0.3773 | 0.4376 | 0.4592 | 0.4660 | 0.4690 |
| gap $NF(s)-B_N$ | 0.8380 | 1.7827 | 2.9348 | 4.0164 | 5.0321 | 6.0359 | |
| $\frac12\log12(N+1)$ | 2.5850 | 3.3774 | 4.3147 | 5.2981 | 6.2939 | 7.2928 | |

Numerical, floating point, diagonal of $\rho$ left free (`runs/bk-coins/coins.txt`).

## Equal prices

::: {.statement title="3. Every state is a mixture of equally expensive pure states"}

Let $f$ be a continuous real function on the pure states of a finite-dimensional space, and $\omega$ a state. Let $c(\omega)$ be the least number $c$ such that $\omega$ has a preparation with all costs $f\le c$. Then $\omega$ has a preparation with all costs equal to $c(\omega)$.

:::

So the preparation with the least worst case can be chosen without any variation. For the mean this is false: the cheapest mean need not be attained by equal costs.

::: proof

::: {.step #p3-s1}

The least number exists.

::: pf

By Carathéodory's theorem a preparation with all costs at most $c$ can be taken with a fixed number of members. Let $c_j\downarrow c$ be possible. The members and weights lie in compact sets, and a limit of the preparations for $c_j$ is one for $c$.

:::
:::

::: {.step #p3-s2}

For Hermitian $T$ the set $Z=\{\psi:\langle\psi|T|\psi\rangle\le0\}$ of pure states is path connected or empty.

::: pf

Write $\psi=u+v$ with $v$ in the span of the eigenvectors with positive eigenvalue and $u$ in the span of the others. If $\psi\in Z$ then $u\ne0$. For $0\le t\le1$ the vector $u+tv$ has $\langle T\rangle=\langle u|T|u\rangle+t^2\langle v|T|v\rangle\le\langle\psi|T|\psi\rangle\le0$. So $\psi$ is joined inside $Z$ to a pure state of one subspace, and the pure states of a subspace are connected and lie in $Z$.

:::
:::

::: {.step #p3-s3}

Suppose $\omega$ has no preparation with all costs equal to $c=c(\omega)$. Then there is a Hermitian $T$ with $\operatorname{tr}T\omega=0$ such that $f<c$ on $Z$.

::: pf

The projectors on the pure states with $f=c$ form a compact set, and $\omega$ is not in its convex hull, which is compact. So a Hermitian $T$ separates: after subtracting a multiple of the identity, $\operatorname{tr}T\omega=0$ and $\langle T\rangle>0$ wherever $f=c$. (If there is no such pure state take $T=0$.) So $f-c$ has no zero on $Z$. By [step 2](#p3-s2) it has one sign on $Z$. In a preparation with all costs at most $c$ the mean of $\langle T\rangle$ is $\operatorname{tr}T\omega=0$, so some member lies in $Z$. There $f\le c$, so the sign is negative.

:::
:::

::: {.step #p3-s4}

$\omega$ has a preparation with all members in $Z$.

::: pf

The matrix $\sqrt\omega\,T\sqrt\omega$ is Hermitian with trace $0$. It has zero diagonal in some orthonormal basis $b_i$: the function $\langle b|\sqrt\omega T\sqrt\omega|b\rangle$ on unit vectors has mean $0$, so it vanishes at some $b_1$; continue on the orthogonal complement of $b_1$, where the trace is again $0$. The vectors $\sqrt\omega\,b_i$ prepare $\omega$, and $\langle T\rangle=0$ on each.

:::
:::

::: {.step .qed}

::: pf

If the statement failed, the finitely many members in [step 4](#p3-s4) would all cost less than $c(\omega)$, by [step 3](#p3-s3). This contradicts the choice of $c(\omega)$.

:::
:::
:::

*On the circle.* The costs of the two ends of a chord through $\rho$ change places when the chord makes a half turn, so some chord has ends of equal cost. For the entropy it is the horizontal chord, and $c(\rho)=F(|x|)=E_F(\rho)$.

From here on $f=E$, the entanglement, and $c(\omega)$ is the *flat price* of $\omega$. A flat preparation has mean cost $c(\omega)$, so $c(\omega)\ge E_F(\omega)$. Products of flat preparations are flat, so $c(\omega\otimes\omega')\le c(\omega)+c(\omega')$.

::: {.statement title="Lemma. Hiding expensive members"}

Let $\omega$ have a preparation in which the members with $E>c$ have total weight $\delta<\frac12$. Let $D$ be the smaller local dimension of $\omega$ and $T=\sqrt{\delta/(1-\delta)}$. Then $c(\omega)\le c+T\log D+h(T)$.

:::

::: proof

::: {.step #p4-s1}

There is a preparation by vectors at small angle to members with $E\le c$.

::: pf

If $\delta=0$ nothing is to be shown. Otherwise draw a member $a$ from those with $E\le c$ and, independently, a member $b$ from those with $E>c$, each with its weight divided by the total weight. Let $\varepsilon=\pm1$ be a fair sign. Put $\Phi=\sqrt{1-\delta}\,a+\varepsilon\sqrt\delta\,b$. It is not zero since $\delta<\frac12$. The terms with $\varepsilon$ have mean zero, so $\mathbb E|\Phi\rangle\langle\Phi|=(1-\delta)\,\mathbb E|a\rangle\langle a|+\delta\,\mathbb E|b\rangle\langle b|=\omega$. The distance from $\sqrt{1-\delta}\,a$ to the line through $\Phi$ is at most $\sqrt\delta$. So the angle between $a$ and $\Phi$ has sine at most $T$.

:::
:::

::: {.step .qed}

::: pf

For two pure states half the trace norm of the difference is the sine of the angle. It does not increase under the partial trace. Winter, Lemma 1 (the inequality of Fannes and Audenaert, in the form he calls universal) gives $|S(\alpha)-S(\beta)|\le T\log D+h(T)$ for states $\alpha,\beta$ in dimension $D$ with $\frac12\|\alpha-\beta\|_1\le T\le1$. Apply it to the reduced states on the side of dimension $D$.

:::
:::
:::

::: {.statement title="4. Many copies at one price"}

Assume [H1]{.usehyp} and put $c_n=c(\rho^{\otimes n})$. So $\rho^{\otimes n}$ is exactly a mixture of pure states of entanglement $c_n$.

(a) $n\,E_C(\rho)\le E_F(\rho^{\otimes n})\le c_n\le n\,E_F(\rho)+\log d\,\sqrt{n\ln n}+2\log d+1$ for all $n\ge2$.

(b) For $n=qm+r$ with integers $q\ge2$, $m\ge1$, $0\le r<m$,
$$
 c_n\le q\,E_F(\rho^{\otimes m})+m\log d\,\big(\sqrt{q\ln q}+3\big)+1 .
$$
Hence $c_n/n\to E_C(\rho)$.

(c) Let $\rho=\frac12|22\rangle\langle22|+\frac12|\beta\rangle\langle\beta|$ with $\beta=(|00\rangle+|11\rangle)/\sqrt2$. Then $E_F(\rho^{\otimes n})=\frac n2$ and $\frac n2<c_n\le\frac n2+1$ for every $n$, and $\liminf_n(c_n-\frac n2)\ge\frac1\pi$.

:::

::: proof

::: {.step #p5-s1}

(a) holds.

::: pf

The first inequality is the infimum in [H1]{.usehyp}. For the last, take the product of $n$ independent members of an optimal preparation of $\rho$. Its entanglement is a sum of $n$ independent numbers in $[0,\log d]$ with mean $nE_F(\rho)$. By Hoeffding's inequality it exceeds $nE_F(\rho)+\log d\sqrt{n\ln n}$ with probability $\delta\le n^{-2}\le\frac14$. In the lemma $D=d^n$ and $T\le1/\sqrt{n^2-1}$, so $T\log D\le\frac2{\sqrt3}\log d$, and $h(T)\le1$.

:::
:::

::: {.step #p5-s2}

(b) holds.

::: pf

Apply (a) to the state $\rho^{\otimes m}$, with $q$ copies and smaller local dimension $d^m$. The other $r$ copies have $c(\rho^{\otimes r})\le r\log d\le m\log d$. Add the two. Divide by $n$, let $n\to\infty$ at fixed $m$: $\limsup c_n/n\le E_F(\rho^{\otimes m})/m$. Then let $m\to\infty$. The lower bound is in (a).

:::
:::

::: {.step #p5-s3}

In (c), $E_F(\rho^{\otimes n})=n/2$ and $\frac n2<c_n\le\frac n2+1$.

::: pf

The support of $\rho^{\otimes n}$ is spanned by the products $\chi_w$ of factors $|22\rangle$ and $\beta$, one for each word $w$ in two letters. Let $|w|$ be the number of factors $\beta$. Alice's states for different words are orthogonal. So a unit vector $\sum_wa_w\chi_w$ has entanglement $\sum_w|a_w|^2|w|+H(|a|^2)$. In every preparation of $\rho^{\otimes n}$ the mean of $|a_w|^2$ is $2^{-n}$. So the mean cost is $\frac n2$ plus the mean of $H(|a|^2)$, and the least mean is $\frac n2$. If $c_n=\frac n2$, a flat preparation has $H=0$ for each member. Then each member is a single word with $|w|=\frac n2$, but the word with $|w|=0$ has weight $2^{-n}$. So $c_n>\frac n2$. For the upper bound pair each word $w$ with its complement $w'$ and take $(\chi_w\pm\chi_{w'})/\sqrt2$, all with the same weight.

:::
:::

::: {.step .qed}

::: pf

It remains to bound $\eta=c_n-\frac n2$ below. Let member $i$ of a flat preparation have weight $w_i$ and word law $q_i$. Put $x(w)=|w|-\frac n2$. Then $\sum_wq_i(w)x(w)=\eta-H(q_i)$, and the mean of $x$ over all members is $0$, so $\sum_iw_iH(q_i)=\eta$. Let $w_i^*$ be a most likely word of $q_i$, $s_i=1-q_i(w_i^*)$ and $\bar s=\sum_iw_is_i$. The equation for member $i$ gives $q_i(w_i^*)|x(w_i^*)|\le\sum_{w\ne w_i^*}q_i(w)|x(w)|+\eta+H(q_i)$. Take the mean, and use the inequality of Cauchy and Schwarz and $\mathbb Ex^2=\frac n4$:
$$
 \mathbb E|x|\le2\sum_iw_i\sum_{w\ne w_i^*}q_i(w)|x(w)|+2\eta\le\sqrt{\bar s\,n}+2\eta .
$$
Here $x$ is a centred fair binomial variable, so $\mathbb E|x|/\sqrt n\to1/\sqrt{2\pi}$, and $\eta\le1$. Hence $\liminf\bar s\ge\frac1{2\pi}$. Finally $H(q_i)\ge2s_i$: for $s_i\le\frac12$ because $H(q_i)\ge h(s_i)\ge2s_i$, and for $s_i>\frac12$ because $H(q_i)\ge-\log(1-s_i)\ge2s_i$. So $\eta\ge2\bar s$.

:::
:::
:::

*On the circle and the qubit's ball.* The chord ends have equal entanglement, so by Statement 1(a) $c_n=nF(|x|)$ for every $n$, with no correction. The example in (c) needs three letters.

The square root in Statement 4(a) can be improved. Cheap and expensive members are superposed in proportions that make the mean right, and not only when a member is very rare.

::: {.statement title="5. The correction is one bit, or a logarithm"}

Assume [H1]{.usehyp}.

(a) $c_n\le n\,E_F(\rho)+1+\varepsilon_n$, where $\varepsilon_n\to0$ exponentially fast. Explicitly, let $\psi_i,p_i$ be an optimal preparation of $\rho$, and $M_i$ the coefficient matrix of $\psi_i$ (rows for Alice, columns for Bob, $\dim A=d$). If all $E(\psi_i)$ are equal, $c_n\le nE_F(\rho)$. If not, put
$$
 \kappa=\sum_{ij}p_ip_j\|M_iM_j^\dagger\|_1<1,\quad m_1=\tfrac12\sum_ip_i|E(\psi_i)-E_F(\rho)|,\quad \delta=\frac{2n\log d}{m_1}\,\kappa^{n/2},\quad T=\sqrt{\frac\delta{1-\delta}} .
$$
As soon as $n\ge2$, $\kappa^{n/2}\le\frac12$ and $\delta<\frac12$, one can take $\varepsilon_n=2^{1-n}+4n(\log d+1)\kappa^{n/2}+nT\log d+h(T)$.

(b) Let $\omega$ be a state of smaller local dimension $D\ge2$, and $\Lambda=\log(eD)$. If $\sqrt{\operatorname{tr}\omega^2}\le1/(25\Lambda^4)$, then
$$
 E_F(\omega)\le c(\omega)\le E_F(\omega)+4\log\Lambda+9 .
$$
So for every mixed $\rho$ and all $n$ with $(\operatorname{tr}\rho^2)^{n/2}\le1/(25\,n^4\log^4(ed))$
$$
 E_F(\rho^{\otimes n})\le c_n\le E_F(\rho^{\otimes n})+4\log n+4\log\log(ed)+9 .
$$

:::

Part (a) is the better one when $E_F(\rho^{\otimes n})=nE_F(\rho)$. Statement 4(c) shows that the constant term cannot be dropped. Part (b) does not ask for additivity. For pure $\rho$, which (b) leaves out, $c_n=nE(\psi)$.

::: proof

::: {.step #p6-s1}

Let $\Psi_1,\dots,\Psi_M$ be unit vectors, $q_j\ge0$, $\sum_jq_j=1$, $\varepsilon_j=\pm1$, $\Phi=\sum_j\varepsilon_j\sqrt{q_j}\Psi_j\ne0$ and $t=|\Phi|^2$. Let $\alpha_j$ be Alice's reduced state of $\Psi_j$ and $\tau=\sum_jq_j\alpha_j$. For every density matrix $\tau'$ of Alice whose support contains that of $\tau$, and $L=-\log\tau'$,
$$
 t\,E(\Phi/|\Phi|)\le\operatorname{tr}\tau L+X,\qquad X=\sum_{j\ne k}\varepsilon_j\varepsilon_k\sqrt{q_jq_k}\,\langle\Psi_j|L\otimes1|\Psi_k\rangle .
$$
Moreover $S(\tau)\le\sum_jq_jE(\Psi_j)+H(q)$.

::: pf

Alice's reduced state $\hat\sigma$ of $\Phi/|\Phi|$ has its support in that of $\tau$, since $|\Phi\rangle\langle\Phi|\le M\sum_jq_j|\Psi_j\rangle\langle\Psi_j|$. The relative entropy of $\hat\sigma$ and $\tau'$ is not negative, so $S(\hat\sigma)\le\operatorname{tr}\hat\sigma L=\frac1t\langle\Phi|L\otimes1|\Phi\rangle$. Expand the square. The terms $j=k$ add up to $\operatorname{tr}\tau L$. The last claim is the usual bound for the entropy of a mixture.

:::
:::

::: {.step #p6-s2}

*Proof of (a): the pairs.* Let the costs $E(\psi_i)$ be not all equal. For a word $I=(i_1,\dots,i_n)$ let $P(I)=\prod_kp_{i_k}$, $\Psi_I=\bigotimes_k\psi_{i_k}$ and $z(I)=E(\Psi_I)-nE_F(\rho)$. Let $m=\sum_{z(I)>0}P(I)z(I)$. Choose a pair $(I,J)$ with $z(I)<0<z(J)$ with probability $P(I)P(J)(z(J)-z(I))/m$, and a single word $I$ with $z(I)=0$ with probability $P(I)$. For a pair put $q=\frac{-z(I)}{z(J)-z(I)}$ and $\Phi=\sqrt{1-q}\,\Psi_I+\varepsilon\sqrt q\,\Psi_J$ with a fair sign $\varepsilon$. For a single word put $\Phi=\Psi_I$. This is a preparation of $\rho^{\otimes n}$, and $m\ge m_1>0$.

::: pf

The mean of $z$ under $P$ is $0$, so $\sum_{z<0}P|z|=m$ too. The given probabilities therefore add up to $1$. The sign removes the cross terms. The projector on $\Psi_I$ with $z(I)<0$ gets the factor $\sum_JP(I)P(J)(z(J)-z(I))(1-q)/m=\sum_JP(I)P(J)z(J)/m=P(I)$. In the same way $\Psi_J$ gets $P(J)$. Finally $2m=\mathbb E|z|\ge\sum_ip_i|E(\psi_i)-E_F(\rho)|=2m_1$, because $E(\psi_{i_1})-E_F(\rho)$ is the conditional mean of $z$ given $i_1$.

:::
:::

::: {.step #p6-s3}

*The cost of a pair.* Put $f=\prod_k\|M_{i_k}M_{j_k}^\dagger\|_1$ and suppose $f\le\frac12$, $n\ge2$. Then both signs give cost at most $nE_F(\rho)+h(q)+2^{1-n}+4fn(\log d+1)$, and $|t-1|\le f$.

::: pf

Use [step 1](#p6-s1) with $\tau=(1-q)\alpha_I+q\alpha_J$, $D=d^n$, $\eta=2^{-n}$, $\tau'=(1-\eta)\tau+\eta1/D$. Then $0\le L\le\log(D/\eta)=n(\log d+1)$. Since $\tau'\ge(1-\eta)\tau$ and the logarithm is operator monotone, $\operatorname{tr}\tau L\le S(\tau)-\log(1-\eta)\le S(\tau)+2\eta$. The mean of $z$ in the pair is $(1-q)z(I)+qz(J)=0$, so $S(\tau)\le nE_F(\rho)+h(q)$. With the coefficient matrices $M_I=\bigotimes_kM_{i_k}$ one has $\langle\Psi_I|L\otimes1|\Psi_J\rangle=\operatorname{tr}LM_JM_I^\dagger$, of modulus at most $\|L\|f$, and $|\langle\Psi_I|\Psi_J\rangle|\le f$. As $2\sqrt{q(1-q)}\le1$, this gives $|X|\le fn(\log d+1)$ and $|t-1|\le f$. So the cost is at most $\frac1{1-f}\mathcal N$ with $\mathcal N=nE_F(\rho)+h(q)+2\eta+fn(\log d+1)$. Now $\frac1{1-f}\le1+2f$ and $\mathcal N\le\frac32n(\log d+1)$ for $n\ge2$.

:::
:::

::: {.step #p6-s4}

*End of the proof of (a).* The members from pairs with $f>\kappa^{n/2}$ have total weight at most $\delta$, and $\kappa<1$.

::: pf

By Cauchy and Schwarz $\|M_iM_j^\dagger\|_1\le1$, with equality only if $M_i=VM_j$ with $V$ unitary, and then $E(\psi_i)=E(\psi_j)$. So $\kappa<1$. For independent $I,J$ the mean of $f$ is $\kappa^n$, so $f>\kappa^{n/2}$ has probability at most $\kappa^{n/2}$. The probability of a pair in [step 2](#p6-s2) is at most $P(I)P(J)\,n\log d/m_1$, because $z(J)-z(I)$ is a difference of two numbers in $[0,n\log d]$. The weight of a member is its probability times $t\le1+f\le2$. Now use the lemma, with $c$ the bound of [step 3](#p6-s3) at $f=\kappa^{n/2}$ and $h(q)=1$.

:::
:::

::: {.step #p6-s5}

*Proof of (b): the superposition.* Let $M=\lceil25\Lambda^4\rceil$. Draw $\Psi_1,\dots,\Psi_M$ independently from an optimal preparation of $\omega$, and independent fair signs $\varepsilon_j$. Then $\Phi=M^{-1/2}\sum_j\varepsilon_j\Psi_j$ is a preparation of $\omega$. Put $Y=\frac1M\sum_jE(\Psi_j)$, and let $G$ be the matrix of the $\langle\Psi_j|\Psi_k\rangle$. With the notation of [step 1](#p6-s1), $q_j=\frac1M$, $\tau'=\tau$ and $\ell=S(\tau)$,
$$
 E(\Phi/|\Phi|)\le Y+\log M+\frac{X'}t,\qquad X'=\frac1M\sum_{j\ne k}\varepsilon_j\varepsilon_k\langle\Psi_j|(L-\ell)\otimes1|\Psi_k\rangle .
$$

::: pf

The signs remove the cross terms, and each $\Psi_j$ has mean projector $\omega$. In [step 1](#p6-s1) write $L=\ell+(L-\ell)$. Then $t\,E(\Phi/|\Phi|)\le t\ell+\operatorname{tr}\tau(L-\ell)+X'$, and $\operatorname{tr}\tau(L-\ell)=0$.

:::
:::

::: {.step #p6-s6}

Given the $\Psi_j$, the mean of $X'^2$ over the signs is at most $\frac2M\|G\|\Lambda^2$. With $P=\operatorname{tr}\omega^2$, $\mathbb E\|G\|\le1+M\sqrt P$ and $\mathbb E(t-1)^2\le2P$.

::: pf

Let $u_j=((L-\ell)\otimes1)\Psi_j$. The products $\varepsilon_j\varepsilon_k$, $j<k$, are uncorrelated, so the mean of $X'^2$ is $\frac4{M^2}\sum_{j<k}(\operatorname{Re}\langle u_j|\Psi_k\rangle)^2\le\frac2{M^2}\sum_j\sum_k|\langle\Psi_k|u_j\rangle|^2\le\frac{2\|G\|}{M^2}\sum_j|u_j|^2=\frac{2\|G\|}M\operatorname{tr}\tau(L-\ell)^2$. The last trace is the variance of $-\log\lambda$ when the eigenvalue $\lambda$ of $\tau$ has probability $\lambda$. It is at most $\sum_\lambda\lambda(\log\frac1\lambda+\log e)^2=\log^2e\sum_\lambda\lambda(1-\ln\lambda)^2$. The function $x(1-\ln x)^2$ has second derivative $\frac{2\ln x}x\le0$ on $(0,1]$. So the sum over the $D$ eigenvalues is largest when all are $\frac1D$, and the bound is $(\log D+\log e)^2=\Lambda^2$.

For $j\ne k$, $\mathbb E|G_{jk}|^2=\operatorname{tr}\omega^2=P$. So $\mathbb E\|G-1\|\le(\mathbb E\sum_{j\ne k}|G_{jk}|^2)^{1/2}\le M\sqrt P$. And $t-1=\frac2M\sum_{j<k}\varepsilon_j\varepsilon_k\operatorname{Re}G_{jk}$ has mean square at most $\frac4{M^2}\cdot\frac{M^2}2P$.

:::
:::

::: {.step #p6-s7}

The members with $|t-1|>\frac12$, or $Y>E_F(\omega)+1$, or $X'>\frac12$ have total weight $\delta\le\Lambda^{-2}$. All others cost at most $E_F(\omega)+2+\log M$.

::: pf

If none of the three holds, $X'/t\le1$, and [step 5](#p6-s5) gives the cost. The weight of a value is its probability times $t$. The weight of $|t-1|>\frac12$ is at most $\mathbb E[(1+|t-1|)1_{|t-1|>1/2}]\le6\,\mathbb E(t-1)^2\le12P$. On the rest $t\le\frac32$. $Y$ is a mean of $M$ independent numbers in $[0,\log D]$, so $Y>E_F(\omega)+1$ has probability at most $\log^2D/(4M)$. By [step 6](#p6-s6) $X'>\frac12$ has probability at most $4\cdot\frac2M(1+M\sqrt P)\Lambda^2$. Together
$$
 \delta\le12P+12\Lambda^2\sqrt P+\frac{12.4\,\Lambda^2}M .
$$
With $\sqrt P\le1/(25\Lambda^4)$ and $M\ge25\Lambda^4$ the last two terms are at most $(0.48+0.496)\Lambda^{-2}$. The first is at most $\frac{12}{625}\Lambda^{-8}\le0.001\,\Lambda^{-2}$, since $\Lambda\ge\log2e>2.44$.

:::
:::

::: {.step .qed}

::: pf

In the lemma $\delta\le\Lambda^{-2}\le0.17$, so $T\log D\le1.1\,\log D/\Lambda\le1.1$, and $h(T)\le1$. Hence $c(\omega)\le E_F(\omega)+4.1+\log M$, and $\log M\le4\log\Lambda+\log25.03\le4\log\Lambda+4.65$. For $\omega=\rho^{\otimes n}$ use $D=d^n$, $\Lambda=n\log d+\log e\le n\log(ed)$ and $\operatorname{tr}\omega^2=(\operatorname{tr}\rho^2)^n$. For a mixed $\rho$ this is exponentially small. ($d=1$ is trivial.)

:::
:::
:::

## Paying a fraction

Fix $\rho$ with $E_C(\rho)>0$. For a budget $b\ge0$ let $\Phi_n^{\max}(b)$ be the largest fidelity of $\rho^{\otimes n}$ with mixtures of pure states of entanglement at most $b$, and $\Phi_n^{\mathrm{mean}}(b)$ the largest fidelity with states $\sigma$ with $E_F(\sigma)\le b$. Clearly $\Phi_n^{\max}\le\Phi_n^{\mathrm{mean}}$.

::: {.statement title="6. Bounds for every state"}

Assume [H1]{.usehyp}, $E_C(\rho)>0$, $0<x<1$ and $b_n=n\,x\,E_C(\rho)+o(n)$. Then
$$
 x\ \le\ \liminf_n\Phi_n^{\max}(b_n)\ \le\ \limsup_n\Phi_n^{\mathrm{mean}}(b_n)\ \le\ 1-\Big(\frac{(1-x)E_C(\rho)}{\log d}\Big)^2 .
$$
At finite $n$, $\Phi_n^{\max}(b)\ge\min\big(1,\frac{b-1.6}{c_n}\big)$ for $b\ge1.6$. The last inequality in the display depends on [bk-steep]{.node}, Statement 3.

:::

::: proof

::: {.step #p7-s1}

Let $\psi=\sum_i\sqrt{p_i}\,e_i\otimes f_i$ be a Schmidt decomposition, $0\le y\le1$, $\varepsilon=\pm1$. Then $\Phi=\sqrt y\,\psi+\varepsilon\sqrt{1-y}\,e_1\otimes f_2$ is a unit vector and $E(\Phi)\le y\,E(\psi)+1.6$.

::: pf

The two terms are orthogonal. The coefficient matrix of $\Phi$ is diagonal except for one entry in the block of the indices $1,2$. So the Schmidt probabilities of $\Phi$ are $yp_i$ for $i\ge3$ and two numbers of sum $v\le1$. These two contribute at most $v\log\frac2v\le\frac2e\log e<1.062$. The others contribute $\sum_{i\ge3}yp_i(\log\frac1{p_i}+\log\frac1y)\le yE(\psi)+y\log\frac1y\le yE(\psi)+0.531$.

:::
:::

::: {.step #p7-s2}

$\Phi_n^{\max}(b)\ge\min(1,(b-1.6)/c_n)$, and the first inequality of the display holds.

::: pf

Let $\psi$ run through a flat preparation of $\rho^{\otimes n}$, and $\varepsilon$ through both signs with equal probability. By [step 1](#p7-s1) the vectors $\Phi$ have entanglement at most $yc_n+1.6$. Their mixture is $\sigma=y\rho^{\otimes n}+(1-y)\tau$ with a state $\tau$, so $\sigma\ge y\rho^{\otimes n}$. The square root is operator monotone. So $\sqrt{\operatorname{Fid}}=\operatorname{tr}\big(\sqrt{\rho^{\otimes n}}\,\sigma\sqrt{\rho^{\otimes n}}\big)^{1/2}\ge\sqrt y$. Take $y=\min(1,(b-1.6)/c_n)$. By Statement 4(b), $c_n=nE_C(\rho)+o(n)$.

:::
:::

::: {.step .qed}

::: pf

Let $E_F(\sigma_n)\le b_n$ and let $\cos A_n$ be the root fidelity of $\sigma_n$ and $\rho^{\otimes n}$. Since $E_F(\rho^{\otimes n})\ge nE_C(\rho)$, [bk-steep]{.node}, Statement 3, in dimension $m=d^n$ gives $(n\log d+1)\sin A_n\ge n(1-x)E_C(\rho)-o(n)$. The fidelity is $1-\sin^2A_n$. (The leading term also follows from the proof of Winter's Corollary 4, with his $\delta=\sin A_n$.)

:::
:::
:::

The gap between the two bounds is closed in the next two statements. The reason is that the entanglement of a vector is a mean of $\log\frac1\mu$ over its Schmidt probabilities $\mu$. With mean $n\,x\,E_C$, the part of a vector with $\mu\le2^{-nR}$ has weight at most $xE_C/R$, and the rest has Schmidt rank below $2^{nR}$. The rest is useless if vectors of rank $2^{nR}$, $R<E_C$, cannot approach $\rho^{\otimes n}$ at all.

::: {.hyp #H2}

One of two cases holds. (i) $\rho$ is a state on a Schmidt span $\mathcal S$. Then put $\mathcal W=\mathcal S$ and $e=E_F$. (ii) $\rho$ is any state, $\mathcal W=A\otimes B$ and $e=E_C$, and we take from [bk-density]{.node}, Statement 3(c), that $E_C(\Omega)\ge n\,E_C(\bar\omega)$ for every state $\Omega$ of $n$ pairs with average one-pair state $\bar\omega$.

:::

In both cases $e(\rho)=E_C(\rho)$, and on states of $\mathcal W$ the function $e$ is convex and continuous, vanishes on product states, and satisfies
$$
 E_F(\Omega)\ge n\,e(\bar\omega)\quad\text{for every state }\Omega\text{ on }\mathcal W^{\otimes n}\text{ with average one-pair state }\bar\omega .
$$ {#eq-density}
In case (i) this is Statement 1(a) and the continuity of a roof ([rf-continuity]{.node}). In case (ii) convexity is [bk-density]{.node}, Statement 1(b), continuity is Winter, Corollary 4, and @eq-density follows from [H2]{.usehyp} and $E_F\ge E_C$.

::: {.statement title="7. Below the cost, small Schmidt rank is useless"}

Assume [H1]{.usehyp}, [H2]{.usehyp} and $0\le R<E_C(\rho)$. There are $\delta\in(0,1)$ and $0\le q<p\le1$ such that for every $n$ and every mixture $\Omega$ of vectors of Schmidt rank at most $2^{nR}$
$$
 \operatorname{Fid}(\Omega,\rho^{\otimes n})\le4\,e^{-\lfloor\delta n\rfloor(p-q)^2/2} .
$$
On the disc one can take any $\delta$ with $R<(1-\delta)F(s)$, $s=|x|$, and $p=\frac{1+s}2$, $q=\frac{1+s'}2$, where $F(s')=R/(1-\delta)$.

:::

The proof is that of Schmitt, arXiv:2612.24962, Theorem 3.1. On the disc his test is the measurement of $X$: preparations that are too cheap have $|\langle X\rangle|$ too small.

::: proof

::: {.step #p8-s1}

In case (i) one may assume that $\Omega$ is a state on $\mathcal S^{\otimes n}$ and a mixture of vectors $\sum_wa_w|w\rangle|w\rangle$ with at most $2^{nR}$ words each.

::: pf

Let $\Omega=\sum_i|\Phi_i\rangle\langle\Phi_i|$ with vectors of Schmidt rank at most $r=\lfloor2^{nR}\rfloor$, padded by zeros, and $\Psi_i$ as in @eq-uhlmann for $\rho^{\otimes n}$. The $\Psi_i$ lie in $\mathcal S^{\otimes n}$. Let $u_i$ be the part of $\Psi_i$ on its $r$ words of largest weight, and $g=\sum_i|u_i|^2$. Since $\Phi_i=(Q\otimes1)\Phi_i$ for a projector $Q$ of rank $r$, $|\langle\Phi_i|\Psi_i\rangle|\le|\Phi_i|\,\|(Q\otimes1)\Psi_i\|\le|\Phi_i||u_i|$. So $\operatorname{Fid}(\Omega,\rho^{\otimes n})\le g$. If $g>0$ let $\Omega'=\frac1g\sum_i|u_i\rangle\langle u_i|$. By @eq-uhlmann $\operatorname{Fid}(\Omega',\rho^{\otimes n})\ge\frac1g(\sum_i\langle u_i|\Psi_i\rangle)^2=g$.

:::
:::

::: {.step #p8-s2}

*The test on one pair.* Choose $\delta$ and $r_1$ with $\frac R{1-\delta}\le r_1<e(\rho)$. There is a measurement of one pair on $\mathcal W$ and for each outcome $y$ a probability $t_y$ of saying "yes" such that $\rho$ gets "yes" with probability $p$, and every state $\tau$ on $\mathcal W$ with $e(\tau)\le r_1$ with probability at most $q<p$. If a pair of a vector of rank at most $r$ (in case (i): with at most $r$ words) is measured, the other pairs are left in a mixture of such vectors.

::: pf

The states with $e\le r_1$ form a nonempty compact convex set without $\rho$. So some Hermitian $T$ on $\mathcal W$ has $\operatorname{tr}T\rho>\max\operatorname{tr}T\tau$ over this set. *Case (i).* Shift and scale $T$ so that $0\le T\le1$. Measure in an orthonormal basis of eigenvectors $m_y=\sum_i\mu_ie_i\otimes f_i$ in $\mathcal S$ and let $t_y$ be the eigenvalue. For the outcome $m_y$ on one pair the vector $\sum_wa_w|w\rangle|w\rangle$ becomes a combination of the $|w'\rangle|w'\rangle$ with $w'$ obtained by deleting one letter from the words $w$. There are not more of them. *Case (ii).* Alice and Bob each measure with finitely many effects $A_a$, $B_b$ that span the Hermitian matrices. Then $T=\sum_{ab}t_{ab}A_a\otimes B_b$ with real $t_{ab}$, and a shift and a scaling bring them into $[0,1]$, since $\sum_{ab}A_a\otimes B_b=1$. Local measurements do not increase the Schmidt rank.

:::
:::

::: {.step #p8-s3}

Test $k=\lfloor\delta n\rfloor$ pairs of $\Omega$ one after the other, in a random order. Whatever the order and the outcomes so far, the next answer is "yes" with probability at most $q$.

::: pf

Before a test let $m\ge n-k+1\ge(1-\delta)n$ pairs be left, in the state $\Omega'$ given the order and the outcomes so far. By [step 2](#p8-s2) it is a mixture of vectors with $E\le nR$. So @eq-density gives $m\,e(\tau)\le E_F(\Omega')\le nR$, where $\tau$ is the average one-pair state of $\Omega'$, and $e(\tau)\le\frac R{1-\delta}\le r_1$. The next pair is a random one of the $m$, so its state is $\tau$.

:::
:::

::: {.step #p8-s4}

Accept if at least $\frac{p+q}2k$ answers are "yes". Then $\Omega$ is accepted, and $\rho^{\otimes n}$ is rejected, each with probability at most $\beta=e^{-k(p-q)^2/2}$.

::: pf

For $\rho^{\otimes n}$ the answers are independent with probability $p$. For $\Omega$ the number of "yes" is by [step 3](#p8-s3) stochastically at most binomial with parameter $q$. Both claims are Hoeffding's inequality with deviation $\frac{p-q}2$ per test.

:::
:::

::: {.step .qed}

::: pf

The fidelity does not decrease when both states are replaced by the probabilities of the answers. So $\sqrt{\operatorname{Fid}}\le\sqrt{\beta\cdot1}+\sqrt{1\cdot\beta}$. On the disc, after a local phase, $\langle e_1f_1|\rho|e_2f_2\rangle=\frac s2\ge0$. By Statement 1(c) the states with $E_F\le F(s')$ on $\mathcal S$ are those with $2|\tau_{12}|\le s'$. The test is the projection on $(e_1f_1+e_2f_2)/\sqrt2$, with probability $\frac12+\operatorname{Re}\tau_{12}$.

:::
:::
:::

For a pure state $\psi$ there is a shorter argument. The largest fidelity of $\psi^{\otimes n}$ with vectors of Schmidt rank $r$ is the sum of its $r$ largest Schmidt probabilities. By the law of large numbers these probabilities are $2^{-nE(\psi)+o(n)}$ except on a set of vanishing weight. So $2^{nR}$ of them have a sum that tends to $0$ for $R<E(\psi)$.

::: {.statement title="8. A fraction of the cost buys the same fraction of the fidelity"}

Assume [H1]{.usehyp}, [H2]{.usehyp}, $E_C(\rho)>0$ and $b_n/(nE_C(\rho))\to x\in[0,1]$. Then
$$
 \lim_n\Phi_n^{\max}(b_n)=\lim_n\Phi_n^{\mathrm{mean}}(b_n)=x .
$$
For every state $\sigma$ of $n$ pairs and every $R>0$, with $f_n(R)$ the largest fidelity of $\rho^{\otimes n}$ with mixtures of vectors of Schmidt rank at most $2^{nR}$,
$$
 \sqrt{\operatorname{Fid}(\sigma,\rho^{\otimes n})}\le\sqrt{f_n(R)}+\sqrt{\frac{E_F(\sigma)}{nR}} .
$$ {#eq-cut}

In particular the limit is $x$, with no use of a draft node, for every pure $\rho$ and for every $\rho$ on a Schmidt span. For all other $\rho$ it is $x$ given [bk-density]{.node}, Statement 3(c). The inequality @eq-cut needs only [H1]{.usehyp}.

:::

::: proof

::: {.step #p9-s1}

@eq-cut holds.

::: pf

Let $\varphi_i,w_i$ be an optimal preparation of $\sigma$, padded, and $\Psi_i$ as in @eq-uhlmann with $\sqrt{\operatorname{Fid}}=\sum_i\sqrt{w_i}\langle\varphi_i|\Psi_i\rangle$. Split the Schmidt decomposition of $\varphi_i$ as $\varphi_i=u_i+v_i$, where $u_i$ has the terms with Schmidt probability $\mu>2^{-nR}$. There are fewer than $2^{nR}$ of these. And $|v_i|^2=\sum_{\mu\le2^{-nR}}\mu\le\frac1{nR}\sum_\mu\mu\log\frac1\mu=\frac{E(\varphi_i)}{nR}$. By Cauchy and Schwarz, $|\sum_i\sqrt{w_i}\langle v_i|\Psi_i\rangle|\le(\sum_iw_i|v_i|^2)^{1/2}(\sum_i|\Psi_i|^2)^{1/2}\le(E_F(\sigma)/nR)^{1/2}$. Let $\theta=\sum_iw_i|u_i|^2\le1$. If $\theta>0$, $\Omega=\frac1\theta\sum_iw_i|u_i\rangle\langle u_i|$ is a mixture of vectors of Schmidt rank at most $2^{nR}$, and @eq-uhlmann gives $|\sum_i\sqrt{w_i}\langle u_i|\Psi_i\rangle|\le\sqrt{\theta\operatorname{Fid}(\Omega,\rho^{\otimes n})}\le\sqrt{f_n(R)}$.

:::
:::

::: {.step .qed}

::: pf

Let $0<R<E_C(\rho)$. By Statement 7, $f_n(R)\to0$. So @eq-cut gives $\limsup_n\Phi_n^{\mathrm{mean}}(b_n)\le xE_C(\rho)/R$. Let $R\to E_C(\rho)$. The lower bound for $x>0$ is Statement 6 at finite $n$, whose proof uses only Statements 3 and 4. For $x=0$ there is nothing to show. A pure $\rho$ lies on a Schmidt span.

:::
:::
:::

*How much of the hypothesis is needed.* Suppose that for some $R<E_C(\rho)$ mixtures of vectors of Schmidt rank at most $2^{nR}$ reach fidelities with $\limsup$ larger than $R/E_C(\rho)$. These vectors have entanglement at most $nR$. So Statement 8 would be false at $x=R/E_C(\rho)$. A bound $\limsup f_n(R)\le R/E_C(\rho)$ is necessary, and $f_n(R)\to0$ is sufficient.

*On the circle and in the disc.* Let $\rho$ have coordinate $x_\rho$, $s=|x_\rho|>0$. With $n\,x\,F(s)$ bits of entanglement, on average or for every member, the best fidelity with $\rho^{\otimes n}$ tends to $x$. This holds on the rim, inside the disc, and in the qubit's ball with $s=2|\rho_{12}|$. The convergence can be slow. For $s=0.8$ and $x=\frac12$ the proofs give the following brackets (numerical evaluation of the bounds, `runs/bk-coins/fraction.txt`).

| $n$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^7$ |
|:--|--:|--:|--:|--:|--:|
| lower bound, any $z$ | 0.4978 | 0.4998 | 0.5000 | 0.5000 | 0.5000 |
| upper bound on the rim | 0.6025 | 0.5303 | 0.5098 | 0.5033 | |
| upper bound in the disc | 1 | 0.9805 | 0.6820 | 0.5785 | 0.5358 |

## Is this the natural form?

*Coins.* The natural statement is 1(a): on a Schmidt span entanglement is the entropy of a word, and the chain rule does the rest. It gives the formula, additivity and the bosons at once, for any number of letters. The version with $\binom NK$ is the one to tell. In Statement 2 the shift by half a coin makes both estimates exact to the needed order. For $d$ letters one expects $\frac{d-1}2\log N$. We did not prove it.

*Equal prices.* Statement 3 is about any continuous cost, and the proof uses only that a plane cuts the pure states into two connected pieces. We think this is its form. In Statement 5 the two parts should be one. A bound $c(\omega)\le E_F(\omega)+C$ with a constant would replace both, and we do not know whether it is true.

*A fraction.* Statement 8 has the form it should have. Its natural hypothesis is the statement that only the density counts, @eq-density. The two currencies behave differently: with $nR$ Bell pairs, $R<E_C$, the fidelity tends to $0$, and with mean entanglement $nR$ it tends to $R/E_C$. A mean can be low because most of the vector is cheap. A rank cannot.

## Prior work

- *Coins.* Statement 1(c) for the reading by permutation type is [rb-formation]{.node}, Statement 3, with the same chain rule. [bo-rate]{.node}, second statement, has $\frac12\log N+O_s(1)$ for that reading, with a remainder that depends on $s$. That the counts leave a maximally entangled state is entanglement concentration: Bennett, Bernstein, Popescu, Schumacher, quant-ph/9511030, Eq. (8) and the text after it (as listed in `refs/README.md`). Additivity on the span: Vidal, Dür, Cirac ([in-ecost]{.node}).
- *Equal prices.* That some constant value of a continuous cost is possible is known in stronger form: Kumar and Wolf, arXiv:2607.23066, Theorem 1, for two functions (as quoted in [bk-twocosts]{.node}, not read here). Statement 3 adds that the constant can be the least worst cost. Flat *optimal* preparations are Uhlmann's flat roofs (arXiv:1108.3218, as quoted in `explore/book/hunt.md`, not read here). We did not find Statements 3, 4 and 5 in print. The search was short: two web searches and the papers named here.
- *Below the cost.* Lami and Regula, arXiv:2111.02438, Section "Strong converses and error-rate trade-offs" (page 52), write for the cost of their state $\omega_3$ under non-entangling operations that they "have not yet been able to prove that no improvement can be obtained by considering the corresponding strong converse rate", and state it as Conjecture S19. For local operations and classical communication the question has since been answered for all states, in preprints: Schmitt, arXiv:2612.24962, Theorem 3.1, and Parentin and Ganardi, arXiv:2612.27193, Theorem 4 and Corollary S4.3 (16 December 2026). Read here: Schmitt's proof of Theorem 3.1, and the text of the proofs of Theorem 4 and Corollary S4.3, without the lemmas they quote. Statement 7 is Schmitt's proof, with the step to $\mathcal S$ added so that the disc needs no preprint.
- *The number $x$.* Parentin and Ganardi, Theorem 5 (S4.4), state that with $nR$ Bell pairs *and a correlated catalyst* the best squared fidelity tends to $\min\{1,R/E_C\}$. Masajada and others, arXiv:2611.03148, have $E_D/R$ for distillation (abstract read). The number is the same as in Statement 8. The setting is not: here there is no catalyst, and the resource is the mean entanglement of the members. Statement 8 may follow from their theorem. We did not work this out. We did not find Statement 8 in print.

## Checked how

All floating point. Commands are in the script headers; commit and parameters in `runs/bk-coins/README.txt`.

- `scratch/bk-coins/coins.py`, output `runs/bk-coins/coins.txt`. $B_N$ from the dual, a tridiagonal eigenvalue problem, for $N$ from 1 to 2048 and $s=0.3,0.6,0.9,1$. Both bounds of Statement 2 and the lower bound $\frac12\log(2Ns^2/\pi)$ hold in all 36 cases. The binomial inequality holds for all $N<300$, least slack 0.0012 bits. The chain rule of Statement 1(a) for two letters: 20000 random vectors of 1 to 7 pairs without symmetry, least value of $H(w)-\sum_kF(s_k)$ is $-3\cdot10^{-15}$.
- `scratch/bk-coins/flat.py`, four parts, outputs `runs/bk-coins/flat-a.txt` to `flat-d.txt`. (a) Statement 3 on the circle, 60 random costs of degree 4: at the least worst cost the state lies in the hull of the level set within $1.1\cdot10^{-4}$, the grid step being $3.1\cdot10^{-4}$. (b) Step 1 of the proof of Statement 5 and the bound on the mean of $X'^2$, 300 random families, half of them far from orthogonal: no violation; the mean of $X'^2$ was at most 0.034 of the bound. (c) Statement 5(a) for two non-orthogonal two-qubit members, $n=2$ to $9$: the pairs never cost more than $n$ times the mean plus $1.01$, while the worst product exceeds the mean by 2.91 at $n=9$. (d) The example of Statement 4(c): with members that superpose at most two words the correction can be brought to 0.785 at $n=4$ and 0.715 at $n=30$. The proved limits are $1/\pi=0.318$ and $1$.
- `scratch/bk-coins/fraction.py`, output `runs/bk-coins/fraction.txt`. Step 1 of the proof of Statement 6: largest $E(\Phi)-yE(\psi)$ in 20000 random cases is 0.9999, the bound is 1.6. The brackets in the table.
- Not checked numerically: the constants of Statement 5(b), which matter only for very large dimension, and Statement 7.

## What was changed against the notes

- `explore/book/copies.md`, Section 2, is correct. The step to one level has a shorter proof (Statement 3), which needs no path of separating planes. Three cases had to be added: $\delta=0$, unequal local dimensions, and the remainder in the blocks. The correction $\sqrt{n\ln n}$ was not the truth: Statement 5.
- Section 3 there is correct. The constant 3 can be 1.6. The upper bound is not the truth when @eq-density holds: Statement 8.
- The remark there that a strong converse is only expected is out of date: see Prior work.

## Unresolved

- Statements 7 and 8 for states that are not on a Schmidt span rest on [bk-density]{.node}, a draft, and on preprints of December 2026.
- Is $c(\omega)-E_F(\omega)$ bounded by a constant for all states? Statement 5(b) also needs a small purity.
- The limit of $c_n-\frac n2$ in Statement 4(c), if it exists, lies in $[1/\pi,1]$. We do not know it.
- The rate of convergence in Statement 8, and the best constants in Statement 7.
- The constant term of the gap in Statement 2, for which `explore/book/formation.md` has a numerical guess, is not proved. The case of $d$ letters is open here.

## Proposed dictionary entries

- *Schmidt span.* The span of $e_i\otimes f_i$, $i=1,\dots,d$, for orthonormal $e_i$ of Alice and $f_i$ of Bob.
- *Flat price* $c(\omega)$. The least $c$ such that $\omega$ is a mixture of pure states of entanglement at most $c$. It is attained by a mixture of pure states of entanglement exactly $c$ ([bk-coins]{.node}, Statement 3).

## References fetched

- `refs/lami-2021-no-second-law-2111.02438/`: L. Lami, B. Regula, "No second law of entanglement manipulation after all", Nature Physics 19, 184 (2023), arXiv:2111.02438. PDF and text. Read: Section "Strong converses and error-rate trade-offs" and Conjecture S19 only.
