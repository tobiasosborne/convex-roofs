---
id: "qb-formation"
title: "Entanglement of formation in a ball"
status: "accepted"
depends: "The dictionary, The qubit. [rb-beyond]{.node}, Statements 1–2. [rb-formation]{.node}, Statement 1. [rb-closed]{.node}, Statements 3–4. [rf-flat]{.node}, Statements 1–2. [rf-ratio]{.node}, Statement 1. [rb-real]{.node}, Statement 1. [rb-symplectic]{.node}, Statements 4 and 6. [rb-toeplitz]{.node}, Statement 3. [rb-bosons]{.node}, Statement 1. [qb-moments]{.node}, Statements 1–4 (context, and the numerical section on larger supports)."
source: "nodes/qb-formation.md"
---

Mark the two pure states in the support that Alice and Bob can prepare separately. Join them. Through the state you want to prepare, draw a line parallel to this product chord. Its ends are two pure states with the same entanglement. Mix them in the proportions that put their mean at your state. Their common entanglement is the least average you can pay, the *entanglement of formation* $E_F$.

![Left, a slice through the two product states (red dots). The ends of the blue chord prepare its black point. Right, look along the chords. The product chord shrinks to the red dot. Every point on the blue ellipse labels a chord with the same formation as the black point. Only the part of each ellipse inside the ball is drawn.](runs/qubit/qb-formation/chords.svg){#fig-formation-chords}

Read the price from the view on the right of @fig-formation-chords. Measure from the red dot, scaling one transverse coordinate by the factor $d$, the half-length of the product chord. The resulting distance, times one scale fixed by the support, is the concurrence. A single function $F$ turns it into bits of entanglement. For opposite marks the distance is the ordinary distance from a diameter. If the marks merge, the price depends only on depth below the tangent plane at the mark. If the whole sphere consists of product states, every preparation costs zero.

Hill and Wootters already described the elliptical cylinders. Regula and Adesso already described the parallel chords and drew both from the two roots. The purpose here is to read that same picture as a quadratic roof, a moment matrix for two bosons, and a supporting plane whose contacts give the cheapest preparation.

## What marks the sphere

::: {.hyp #H1}

Let $V$ be a complex two-dimensional subspace of two qubits. The columns of $U$ are an orthonormal basis of $V$ in the physical order $00,01,10,11$. The logical state is $\omega=(I+\mathbf r\cdot\boldsymbol\sigma)/2$, in $(x,y,z)$ order. The physical state is $U\omega U^\dagger$. For a unit logical spinor $u=(\alpha,\beta)^\mathsf T$, write $\mathbf n$ for its unit Bloch vector, $Z(u)$ for the physical coefficient matrix of $Uu$, and $c(\mathbf n)=2|\det Z(u)|$. Use $R_g$ for the least mean of a pure cost $g$ at fixed mean $\mathbf r$, and $C=R_c$. The binary entropy $h_2$ uses bits, with zero endpoint terms.

:::

::: {.statement title="1. The roots, with their scale"}

Set $S=U^\mathsf T(Y\otimes Y)U$. Under [H1]{.usehyp}, $c=|u^\mathsf T S u|$. If $S=0$ every ray in $V$ is a product. Otherwise the quadratic has two roots, as ratios $\alpha:\beta$, counted with multiplicity. Their unit Bloch vectors $\mathbf a_1,\mathbf a_2$ are exactly the product rays. With $s_1,s_2$ the singular values of $S$ and $k=(s_1+s_2)/2$,
$$
 c(\mathbf n)^2=k^2(1-\mathbf n\cdot\mathbf a_1)(1-\mathbf n\cdot\mathbf a_2).
$$
In particular there is no complex two-qubit support of dimension two without a product ray.

:::

::: proof

::: {.step #s1}

The preparations of the physical state are the laws of mean $\mathbf r$ on the support sphere, up to a set of zero mass.

::: pf

The expected squared norm of the component outside $V$ is zero, since it is the expectation of the orthogonal projection onto $V^\perp$. Thus every preparation is a law on the support sphere up to a set of zero mass. Conversely every such law with mean $\mathbf r$ is a preparation.

:::
:::

::: {.step #s2}

One has $c=|u^\mathsf T S u|$. If $S\ne0$, this quadratic factors into two linear forms, and its two roots are exactly the product rays.

::: pf

The spin flip gives $(Uu)^\mathsf T(Y\otimes Y)(Uu)=-2\det Z(u)$. A nonzero $2\times2$ matrix has rank one exactly at determinant zero. A nonzero homogeneous quadratic in two complex variables factors into two linear forms. A root may have $\beta=0$.

:::
:::

::: {.step #s3}

$S=0$ exactly when $V=a\otimes\mathbb C^2$ or $V=\mathbb C^2\otimes b$ for a fixed local vector.

::: pf

If the quadratic vanishes identically, every vector in $V$ is a product. Take any two independent product vectors in $V$. Their sum has determinant equal, up to scale, to the product of the two local determinants of their factors. One pair of local factors is therefore proportional. Conversely a common local factor makes the whole span product.

:::
:::

::: {.step .qed}

::: pf

For unit spinors $v_i$ at the roots put $\ell_i(u)=\det[v_i,u]$. Then $u^\mathsf T S u=\kappa\ell_1(u)\ell_2(u)$. Since $|\langle v_i,u\rangle|^2=\operatorname{tr}(P(\mathbf a_i)P(\mathbf n))=(1+\mathbf a_i\cdot\mathbf n)/2$, one has $|\ell_i(u)|^2=(1-\mathbf a_i\cdot\mathbf n)/2$. For the scale, the two coefficient columns of the $\ell_i$ have norm one and overlap of modulus $b=|\langle v_1,v_2\rangle|$. Symmetrising their outer product gives $S$ and hence
$\operatorname{tr}(S^\dagger S)=|\kappa|^2(1+b^2)/2$ and $|\det S|=|\kappa|^2(1-b^2)/4$. Thus $(s_1+s_2)^2=\operatorname{tr}(S^\dagger S)+2|\det S|=|\kappa|^2$. Equivalently, measure $c$ once at any unit $\mathbf n$ perpendicular to both marks to obtain $k$.

:::
:::
:::

## The price on every chord

::: {.statement title="2. The distance, the entropy and every cheapest preparation"}

Under [H1]{.usehyp} with two distinct marks, let $\mathbf m=(\mathbf a_1+\mathbf a_2)/2$ and $\mathbf h=(\mathbf a_1-\mathbf a_2)/2$. Write $b=|\mathbf m|$, $d=|\mathbf h|$, so $b^2+d^2=1$. Take the unit $\mathbf e$ along $\mathbf m$ (any unit perpendicular to $\mathbf h$ if $b=0$), and a unit $\mathbf v$ perpendicular to both $\mathbf e$ and $\mathbf h$. Put
$$
 D(\mathbf r)=\sqrt{(\mathbf e\cdot\mathbf r-b)^2+d^2(\mathbf v\cdot\mathbf r)^2},
 \qquad F(s)=h_2\!\left(\frac{1+\sqrt{1-s^2}}2\right).
$$
Then $C(\mathbf r)=kD(\mathbf r)$, $R_{c^2}(\mathbf r)=C(\mathbf r)^2$, and $E_F(\mathbf r)=F(C(\mathbf r))$. At every interior point the unique formation-minimising law is on the two ends of the chord parallel to $\mathbf h$. On the sphere it is the one given ray.

If the roots coincide at $\mathbf a$, replace $kD$ by $k(1-\mathbf a\cdot\mathbf r)$. Every preparation has this mean concurrence. The formation minimisers are precisely the laws of mean $\mathbf r$ on the latitude $\mathbf a\cdot\mathbf n=\mathbf a\cdot\mathbf r$. The same laws minimise $c^2$. For $S=0$ all three roofs vanish and every law is optimal.

:::

::: proof

::: {.step #p2-s1}

For distinct marks $R_{c^2}=k^2D^2$ on the whole ball. A law attains it exactly when its covariance lies along $\mathbf h$, as for the two ends of the chord through $\mathbf r$ parallel to $\mathbf h$.

::: pf

Statement 1 gives the sphere cost $q(\mathbf n)=k^2[(1-\mathbf m\cdot\mathbf n)^2-(\mathbf h\cdot\mathbf n)^2]$. Its quadratic matrix is $Q=k^2(\mathbf m\mathbf m^\mathsf T-\mathbf h\mathbf h^\mathsf T)$. Since $\mathbf m\perp\mathbf h$, its lowest eigenvalue for distinct marks is $-k^2d^2$, simple in direction $\mathbf h$. By [rb-beyond]{.node}, Statement 1 (the rebit paper, Proposition 20), the quadratic roof is
$$
 q(\mathbf r)-k^2 d^2(1-|\mathbf r|^2)=k^2D(\mathbf r)^2 .
$$
For the last identity take the coordinates along $\mathbf e,\mathbf v,\mathbf h/d$ and use $b^2+d^2=1$. It holds also for opposite marks. The covariance of any law is positive with trace $1-|\mathbf r|^2$. The quadratic lower bound is attained exactly when that covariance is supported in the lowest eigenspace. The chord through $\mathbf r$ puts it all there. Explicitly put $\mathbf l=\mathbf h/d$, $t=\mathbf r\cdot\mathbf l$, $\mathbf p=\mathbf r-t\mathbf l$ and $w=\sqrt{1-|\mathbf p|^2}$. The endpoints are $\mathbf p\pm w\mathbf l$ with weights $(1\pm t/w)/2$ when $w>0$. At $w=0$ the point is pure.

:::
:::

::: {.step #p2-s2}

The square root is a norm of two affine coordinates. Both are fixed on the chord.

::: pf

The triangle inequality makes $kD$ convex throughout the ball. It agrees with $c$ on the sphere and is constant on the chord of the preceding step, hence is the roof $C$. The two eigenvalues of $Z Z^\dagger$ are $(1\pm\sqrt{1-c^2})/2$, by their trace and determinant. The pure entropy is therefore $F(c)$. The function $F$ is strictly increasing and strictly convex on $[0,1]$ ([rb-closed]{.node}, Statement 3, step $\langle1\rangle1$). The constant-concurrence preparation attains both inequalities $\mathbb E F(c)\ge F(\mathbb E c)\ge F(C)$, as in [rf-flat]{.node}, Statement 1. Conversely equality forces $c=C$ almost surely. Such a law also minimises $c^2$, so the preceding equality criterion gives its two endpoints and their unique weights. Concurrence alone can have additional minimisers.

:::
:::

::: {.step .qed}

::: pf

At a double root the nonnegative square root in Statement 1 is the affine function $k(1-\mathbf a\cdot\mathbf n)$. The mean fixes it. Strict convexity of $F$ and of the square selects exactly the constant-cost preparations. The latitude bounds a disc containing $\mathbf r$, so a chord through $\mathbf r$ in that plane always supplies one. A collapsed latitude gives one point. For an identically zero cost the conclusion is immediate.

:::
:::
:::

**Two supports one can read by eye.** In $\operatorname{span}\{|00\rangle,|11\rangle\}$ the pure concurrence is $2|\alpha\beta|=\sqrt{n_x^2+n_y^2}$. The marks are the poles, $k=1$, and $E_F=F(\sqrt{r_x^2+r_y^2})$ on the whole ball. Rotating the horizontal chords of [rb-formation]{.node}, Statement 1, about the $z$ axis gives every chord here. The same antipodal marks for the basis $|00\rangle,|1+\rangle$, with $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$, have $k=1/\sqrt2$. This is why the marks alone cannot fix the price. In the basis $|00\rangle,(|01\rangle+|10\rangle)/\sqrt2$, $c=|\beta|^2=(1-n_z)/2$. Formation is $F((1-r_z)/2)$ and costs are constant on the circle at $z=r_z$.

## The lower hull, the matrix and a certificate

::: {.statement title="3. A supporting plane and a two-copy matrix for the same chord"}

Under [H1]{.usehyp} write $C(\mathbf r)=|L(\mathbf r)|$ with $L(\mathbf r)=k(\mathbf e\cdot\mathbf r-b,d\,\mathbf v\cdot\mathbf r)$ for distinct roots, or $L=k(1-\mathbf a\cdot\mathbf r)$ for a double root. The optimal chord lies on the lower hull of the graph of the pure entropy. There is an explicit affine function under that graph, touching at the chord ends. The roof of $c^2$ is also the minimum of a linear energy over the symmetric two-copy matrices $\Gamma_2$ of trace one and first moment $\mathbf r$ that are positive and positive after partial transposition. A square root followed by $F$ gives the formation cost.

:::

::: proof

::: {.step #p3-s1}

The tangent to $F$ at the distance of $\mathbf r$ gives an affine function that is nowhere above the pure entropy and equals it at every ray of the optimal laws.

::: pf

Let $s=C(\mathbf r)>0$ and $u=L(\mathbf r)/s$. For any pure $\mathbf n$ the plane
$$
 y(\mathbf n)=F(s)+F'(s)\big[u\cdot L(\mathbf n)-s\big]
$$
lies under $F(c(\mathbf n))$, by the supporting line of $F$, $F'\ge0$ and $u\cdot L\le |L|$. At $s=1$ use the left derivative. At $s=0$ take $y=0$. The expectation of the plane at the prescribed mean is $F(s)$. Every ray in the asserted preparation has $L(\mathbf n)=L(\mathbf r)$, making both inequalities equalities. Averages of graph points give the achievable mean and price pairs, so this plane supports their convex hull from below. This is the contact argument of [rf-flat]{.node}, Statement 2. At a double root the contacts include the whole latitude.

:::
:::

::: {.step .qed}

::: pf

Put $T=\mathbb E(\mathbf n\mathbf n^\mathsf T)$. With $T=T^\mathsf T$ the constraints are exactly
$$
 \begin{pmatrix}1&\mathbf r^\mathsf T\\\mathbf r&T\end{pmatrix}\succeq0,\qquad
 \operatorname{tr} T=1 .
$$
Indeed $T-\mathbf r\mathbf r^\mathsf T$ is positive with known trace. Conversely decompose it along its eigenvectors and mix the corresponding chords in proportion to the eigenvalues ([rb-beyond]{.node}, Statement 1). In the pure case the covariance vanishes. The mean of $q=c^2$ is affine in $T$, with coefficient $Q$ from Statement 2. The matrix minimum puts the covariance in its lowest eigenspace. The excess over its supporting plane on a ray is the explicit square $|L(\mathbf n)-L(\mathbf r)|^2$, by expanding the tangent plane of $|L|^2$ at $\mathbf r$. Here, as in [rf-ratio]{.node}, Statement 1, the square gives both the lower bound and every contact.

For the bosons use $\Gamma_2=\int P(\mathbf n)^{\otimes2}\,d\mu$, a mixture of states with both logical particles in the same spinor. In the two-copy basis let $v_{ij}=\overline{S_{ij}}$. Then $|\langle v,u^{\otimes2}\rangle|^2=c^2$ and $\operatorname{tr}(\Gamma_2 vv^\dagger)$ is its mean. In the degree-two coordinates the displayed matrix is, up to an invertible change of basis, the partial transpose of $\Gamma_2$ ([rb-beyond]{.node}, Statement 2). Positivity of $\Gamma_2$ alone is not enough: on five random supports the reviewer found its minimum strictly below $C^2$ (numerical, `reviews/qb-formation.md`, minor 3). The value needs only [rb-beyond]{.node}, Statements 1–2. The same matrices are printed in [qb-moments]{.node}, Statements 1–2, cited for context only. The minimising lifts include the mixture of the chord's two condensates, with the original weights. This finite energy computes the squared concurrence. Passing to the entropy uses the equal-cost law of Statement 2.

:::
:::
:::

## Moving the two product rays to the poles

Statement 2 is proved for every support without moving anything. What follows is a consequence and not a step of that proof.

::: {.statement title="4. What a local filter moves"}

Under [H1]{.usehyp} let $K=A\otimes B$ with both local matrices invertible, $t(\rho)=\operatorname{tr}K\rho K^\dagger$, $K_*(\rho)=K\rho K^\dagger/t(\rho)$, and $\delta=|\det A\det B|$. For each state supported on $V$, measure the cost in its own physical support. Then
$$
 C(K_*\rho)=\frac{\delta}{t(\rho)}C(\rho),\qquad
 E_F(K_*\rho)=F\!\left(\frac{\delta}{t(\rho)}C(\rho)\right).
$$
Two distinct roots of a nonzero quadratic can be sent to $|00\rangle,|11\rangle$ by such a filter. One can choose its inverse to carry the canonical equal-cost chords to equal-cost chords in $V$. Root multiplicity and the all-product case are preserved.

:::

::: proof

::: {.step #p4-s1}

Renormalising a ray changes its mixing weight.

::: pf

For $Z$ the physical coefficient matrix the unnormalised output has matrix $AZB^\mathsf T$. Thus $t(P)c(K_*P)=\delta c(P)$. On amplitudes $2|\det Z|$ has degree **two** under real scaling. On positive rank-one operators its extension by the trace has degree one. Move each ray of a law forward, multiplying its mass by $t(P)/t(\rho)$. Its mass becomes one and its mean is $K_*\rho$, by linearity before normalisation. The inverse filter recovers the original law, as its trace multiplier at an image ray is $1/t(P)$. The entire average concurrence therefore transforms by $\delta/t(\rho)$ and so does its infimum. Statement 2 then gives the entropy formula. A general filter can change the relative costs of the endpoints because $t(P)$ can differ there. The weighted law for concurrence alone need not minimise entropy. For example, on the canonical support $A=\operatorname{diag}(2,1)$, $B=I$, gives different $t$ at the two ends of any nonzero-concurrence chord with distinct $z$.

:::
:::

::: {.step .qed}

::: pf

Write the two distinct product vectors $p_i=a_i\otimes b_i$ with each factor of unit norm. Each local pair is independent, since a shared factor would make $S=0$. Choose a local map on each side sending the standard basis to those two local vectors. Their tensor product $K$ sends $|00\rangle,|11\rangle$ to $p_1,p_2$ isomorphically on the support. Its inverse is the requested filter. A common rescaling makes either filter a physical contraction when a success probability is wanted.

On the canonical support the diagonal entries of $K^\dagger K$ are both one, so $t(P)=1+2\operatorname{Re}(\bar\alpha\beta\langle p_1,p_2\rangle)$. It is constant along each canonical chord, where the off-diagonal entry is fixed. Its two images therefore have equal concurrence, and their transformed ensemble attains the concurrence roof by the preceding step. It also attains formation. In logical coordinates the map between the balls uses the invertible $2\times2$ matrix $U_{\rm out}^\dagger K U_{\rm in}$. It takes segments onto segments by the same weight change and its inverse. This reweighting is the only part of the ball symmetry needed here. An arbitrary logical matrix need not preserve physical concurrence up to the determinant factor. For example a logical Hadamard sends $|00\rangle$ to a Bell ray in the canonical support. Multiplication by invertible local matrices preserves the determinant zeros and their multiplicities.

:::
:::
:::

## On the circle

**Statements 1–2.** Set $\mathbf n=(\sin\theta,0,\cos\theta)$ in the root product. It gives the actual rim cost even when a complex root lies off that rim. At a real mean, if $\mathbf h$ lies in the $xz$ plane, the whole optimal chord is real and the two entropy roofs agree. In the canonical case this gives $F(|x|)$ and the two ends $\pm\sqrt{1-x^2}+ix$ in Bloch-number notation ([rb-formation]{.node}, Statement 1, and [rb-closed]{.node}, Statements 3–4). If $\mathbf h$ is out of that plane and the mean is interior, the unique formation chord leaves the plane, so the real roof is strictly higher ([rb-real]{.node}, Statement 1). For a double root the line $\mathbf a\cdot\mathbf n=\mathbf a\cdot\mathbf r$ cuts a real chord through the target, or the whole real disc has that value. Thus real endpoints suffice even there. All-product and pure targets give equality directly.

For example, take the real basis $(|00\rangle+|11\rangle)/\sqrt2,(|01\rangle-|10\rangle)/\sqrt2$. Here $c=|\alpha^2+\beta^2|$ is one on every real ray. The complex product roots are the two $y$ poles. At the centre the real cost is one bit and the complex cost is zero. This also distinguishes the absence of *real* roots from the two complex roots in Statement 1.

**Statement 3.** A sphere supporting plane restricts to an affine function of $\sin\theta,\cos\theta$. It certifies the real roof when real contacts prepare the mean. For the canonical support its tangent is the supporting line of $F(|x|)$ in [rb-formation]{.node}, Statement 1. Restricting the quadratic problem to real ensembles puts the covariance in the $xz$ plane; [rb-beyond]{.node}, Statement 1, gives the least eigenvalue of the planar restriction there. Equivalently one uses the positive circle Toeplitz matrix through degree two ([rb-toeplitz]{.node}, Statement 3). The corresponding real condensate matrices are described in [rb-bosons]{.node}, Statement 1.

**Statement 4.** For a real matrix between chosen real support bases the normalisation and weight formulas hold on the disc with transpose in place of adjoint ([rb-symplectic]{.node}, Statement 4, rebit paper Proposition 19). In the real canonical support exactly the diagonal or antidiagonal logical maps preserve weighted concurrence up to a scalar ([rb-symplectic]{.node}, Statement 6). A complex matrix can move the chosen real circle to another circle. The formation statement for the original canonical real mean is [rb-formation]{.node}, Statement 1.

## What was already known

- Hill and Wootters, *Entanglement of a Pair of Quantum Bits*, Eqs. (4)–(8), (9)–(15) and (18)–(20), give the rank-two formation theorem, the quadratic on the support ball, its convex correction and the equal-cost decomposition. The text between (17) and (18) explicitly describes the elliptical cylinders and a decomposition into two pure states on the same cylinder. That the chord is parallel to their common axis is implied there, not stated.
- Wootters, *Entanglement of Formation of an Arbitrary State of Two Qubits*, Eqs. (5)–(10), gives the spin flip, $F$ and $C=\max(0,\lambda_1-\lambda_2-\lambda_3-\lambda_4)$ for all two-qubit states. The $\lambda_i$ are the descending square roots of the eigenvalues of $\rho\widetilde\rho$. The construction around Eqs. (15)–(18) equalises the concurrence. At rank two only the first two $\lambda_i$ can be nonzero. The agreement with Statement 2 does not rest on the numerical check below. Both sides are the roof of the pure concurrence, and Hill and Wootters' Eqs. (18)–(20) give it as $|\lambda_1-\lambda_2|$ at rank two.
- Uhlmann, *Fidelity and concurrence of conjugated states*, Eqs. (32)–(33) and Example 4, Eqs. (44)–(52), compresses the spin flip to a two-dimensional support. Eqs. (51)–(52) give the scaled transverse norm for a pair of product generators. If their local overlaps have moduli $a$ and $a'$, then our $b=aa'$, $d^2=1-a^2a'^2$, and the scale in (52) is $k=\sqrt{(1-a^2)(1-a'^2)}/(1-a^2a'^2)$. The transverse axes in (51) need a correction. With (47) as printed one finds $\Theta\varphi_-=-a_-\varphi_-$ in his notation, against the sign in (49). Both (49) and (51) hold once $\varphi_-$ in (48) is replaced by $i\varphi_-$. The product rays then have $x_1=0$ and $x_3=aa'$, where (51) vanishes.
- Osborne, *Entanglement measure for rank-2 mixed states*, Theorem 1 and Eqs. (13), (16), (19)–(20), gives the rank-two roof of the squared pure concurrence (the $I$-tangle). In two qubits his extension is $f(\rho)=\operatorname{tr}(\rho\widetilde\rho)$, while ours is the root product $q$. Two quadratics equal on the unit sphere differ by a multiple of $1-|\mathbf r|^2$ (evaluate their difference at opposite unit vectors and then along eigenvectors). The correction by $(1-|\mathbf r|^2)\lambda_{\min}$ cancels that freedom. Since $2(1-\operatorname{tr}\rho^2)=1-|\mathbf r|^2$, our Statement 2 gives exactly Eq. (13). For a qubit paired with a larger system his Eq. (25) gives the pure entropy as $E(q)=F(\sqrt q)$, where $q$ is the $I$-tangle of the pure state, and his Eq. (27) gives the entropy **upper bound** $F(\sqrt{R_q})$. He remarks after (27) that it is not an equality.
- Verstraete, Dehaene and De Moor, *Local filtering operations on two qubits*, Theorem 1, Eqs. (1)–(2), gives the determinant and trace factors of Statement 4 for general two-qubit states.
- Regula and Adesso, *Geometric approach to entanglement quantification with polynomial measures*, Eqs. (12)–(18) and Figs. 2–3, gives the two root distances and the parallel equal-concurrence chords ("along a line parallel to the zero line", before Eq. (14)). Their $2Rh$ in Eq. (14) involves the radius of the circle in the plane through the observation point and the root line, as well as the ordinary distance to that line. Eq. (15) describes the transverse norm, Eq. (17) the mixed concurrence, and the discussion following Eq. (18) the one-root limit. The additions here are the explicit identification with the repository's covariance minimum, its two-boson moment matrix, and the entropy-plane contact test. The roots, the hull geometry and the formation formula all have these precedents.

## Three larger supports (numerical)

All three targets below still have a *logical* Bloch ball. The question is whether a quadratic on that sphere buys the entropy roof. In the two $2\times3$ examples the **pure** entropy still equals $F(\sqrt q)$ (Osborne, Eq. (25)): Alice has two eigenvalues, and $q=4\det\rho_A=1-|\mathbf s_A|^2$, where $\mathbf s_A$ is her Bloch vector. Her marginal is linear in the logical projector, so $\mathbf s_A$ is affine in $\mathbf n$. The proposed loss of a quadratic pure-state parameter at $2\times3$ is false. What can fail is the equal-cost step **after mixing**.

The ordered supports and targets in the calculation are as follows. In each row of the table $r_x=r_y=0$.

- **Ladder** uses $(|00\rangle+|11\rangle)/\sqrt2,(|01\rangle+|12\rangle)/\sqrt2$. Alice's diagonal is $(1/2,1/2)$ and her off-diagonal entry has modulus $|\alpha\beta|/2$. Thus $t=|\mathbf s_A|^2=(1-z^2)/4$ on a pure ray, with $z=n_z$. This sphere has no product ray. At the tabulated mean Osborne's bound (27) agrees numerically with the upper end of the certified bracket. Whether it is an equality there is not proved here.
- **Flag** uses $|00\rangle,(|01\rangle+|12\rangle)/\sqrt2$. Alice's smaller eigenvalue is $(1-z)/4$, so $t=(1+z)^2/4$. The grid selected a mixture of the two poles. Here $q=1-t$ is concave in $z$ and the poles attain its endpoint secant. At the tabulated mean $R_q=2/5$, while that very same pole mixture costs $2/5$ bits. Osborne's upper bound (27), $F(\sqrt{R_q})$, is strictly higher: $h_2((1-\sqrt{1-u})/2)>u$ for $0<u<1$, as also follows from the positive series below. The unequal pole entropies explain the difference.
- **Trine** uses the diagonal $3\times3$ coefficient matrices $\operatorname{diag}(1,-1,0)/\sqrt2,\operatorname{diag}(1,1,-2)/\sqrt6$. At the two logical poles the Schmidt probabilities are $(1/2,1/2,0)$ and $(1/6,1/6,2/3)$. Their purities coincide and their entropies differ. In this example marginal purity alone loses information even on pure rays.

| Support | Mean $r_z$ | Moment estimates in bits (copies) | Certified bracket in bits |
|---|---:|---|---|
| Ladder | 1/3 | 0.777778 (2), 0.825940 (4), 0.832025 (6) | [0.832889, 0.833163] |
| Flag | 1/5 | 0.400000 (2), 0.400000 (4), 0.400000 (6) | [0.400000, 0.400000] |
| Trine | 0 | 1.000000 (2), 1.000000 (3) | [1.000000, 1.000000] |

**What the moment column computes.** For Ladder and Flag write the binary entropy as $H(t)=F(\sqrt{1-t})=1-\sum_{j\ge1}a_jt^j$, $a_j=1/[2j(2j-1)\ln2]$. Integrate the power series for $\operatorname{atanh}$ in the derivative of the binary entropy as a function of $\sqrt t$; continuity gives the endpoint and $\sum a_j=1$. At level $2m$ replace the tail from $j=m$ by its total coefficient times $t^m$. This gives a polynomial **below** the entropy, since $t^j\le t^m$ on $[0,1]$. Minimise its linear energy over the positive symmetric $2m$-copy matrix with the prescribed first moments that stays positive after transposing its first $k$ copies, for every $1\le k\le m$, using [qb-moments]{.node}, Statements 2–4. Increasing the order here changes both the minorant and the matrix size. The entries are floating-point estimates of lower relaxations. The Ladder six-copy solver returned reduced accuracy. The certified column has its own check.

For Trine the three probabilities are $p_i=(1+\mathbf v_i\cdot\mathbf n)/3$ with $\mathbf v_i$ three planar unit vectors $120^\circ$ apart in $xz$. This follows by taking the squared modulus of each diagonal entry. Thus $s=\sum p_i^2=(2+n_x^2+n_z^2)/6\le1/2$. Jensen gives $-\sum p_i\log_2p_i\ge-\log_2 s$. The tangent at $s=1/2$ gives the quadratic minorant $1+(1-2s)/\ln2$ used at both copy numbers. The three real rays with one missing Schmidt probability have mean zero, giving a matching feasible preparation.

**What certifies the grid.** For the two axial costs any latitude law at a specified $z$ can be replaced by two opposite azimuths of equal weight, making its transverse mean zero. Thus a linear programme on a uniform grid in $z$ supplies an upper bound at these targets. The checker reconstructs weights from the *exact* grid indices and mean. For the lower bound take a slope $\ell$ proposed by the linear programme, then rounded to a rational. In each closed grid interval $I$ bound $t$ above by its maximum there, and $\ell z$ above by its larger endpoint value. Then $H(\max_I t)-\max_I(\ell z)$ bounds $H(t(z))-\ell z$ below throughout $I$. For Flag the checker also uses $H(t)\ge1-t$. On each interval the quadratic $1-t(z)-\ell z$ is concave, so its smaller endpoint gives a second valid lower bound, exact at the two pole contacts. Use the stronger interval bound in each cell. The smallest of these bounds supplies the intercept for the whole sphere. The checker encloses the square root by integer arithmetic, bounds the binary entropy at the resulting dyadic probabilities with correctly rounded decimal logarithms enlarged to their two neighbours, and rounds the final rational bounds outwards. For Trine, entropy is concave in the planar projection $(n_x,n_z)$, so its minimum over the projected disc is on the rim. The real angular grid contains the three-ray orbit above, and the global lower bound $-\log_2 s\ge1$ certifies its value. These are computations at the listed states only.

**On the circle.** The axial grid ensembles can use two opposite *real* azimuths at every latitude. Trine's three contacts are real. At these targets the bounds also bracket the real preparations, by the same restriction argument as [rb-real]{.node}, Statement 1. The planar trigonometric moment test of [rb-toeplitz]{.node}, Statement 3, applies directly to the polynomial minorants.

## Reproducing the checks

The first check compared the chord construction with Wootters' spin-flip singular values on 180 seeded random rank-two physical states. The maximum absolute discrepancies were 2.00e-15 in concurrence and 2.55e-15 bits in formation. Direct Schmidt entropies at the returned endpoints differed from the predicted price by at most 1.83e-15 bits. These are numerical checks. The polynomial and covariance identities in Statements 1–3 supply the argument on the full ball.

The physical input to `entanglement_of_formation` is a positive, trace-one $4\times4$ matrix of numerical rank at most two. The geometric interface takes an orthonormal two-column isometry and a real mean in the closed ball, and also returns the roots and an attaining ensemble. Near a repeated root or a vanishing determinant the individual roots can be ill-conditioned in floating point. Tests include the spectral formula, the chord endpoints and weights, the all-product and repeated-root limits, two antipodal examples with different scales, a local filter, Osborne's trace extension, the two-copy matrix optimum, and an independent recomputation of the three grid brackets.

From the repository root run `bin/light -- .venv/bin/python -B src/qubit/formation/study.py` to regenerate the JSON and its table. The same prefix followed by `src/qubit/formation/certificate.py` checks the saved rational bounds without importing an optimiser, and `src/qubit/formation/figure.py` redraws @fig-formation-chords. Use `bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/formation` for all the tests. The data, revision, source hashes and solver residuals are in `runs/qubit/qb-formation/formation.json`. The review (round 1, by a model of another provider than the author's) rebuilt the roof with its own code on 3000 random rank-two states; a second implementation in the repository remains open.

## References fetched

The local folder `refs/hill-1997-entanglement-quant-ph-9703041/` contains Hill and Wootters' PDF, extracted text and abstract. The companion `related-regula-adesso-2016.pdf` in that folder is the separate paper by Regula and Adesso used for the root geometry. Equation numbers above refer to the local preprints. [Hill and Wootters](https://arxiv.org/abs/quant-ph/9703041) and [Regula and Adesso](https://arxiv.org/abs/1606.06184).

## Proposed dictionary entries

Keep $C=R_c$ for mixed concurrence, and distinguish $R_{c^2}$ from $(R_c)^2$ until a constant-concurrence preparation identifies them. The product directions and the transverse distance are local to the support and need no global symbols.

## Is this the natural form?

For finding the price, the spin-flip spectrum uses the physical density matrix directly. For finding the preparation, the line between the product rays tells us where to put both endpoints before we calculate an entropy. The same line is where the covariance of the cheapest two-copy state points. At a double root that direction opens into a plane, which explains precisely the extra freedom in choosing an ensemble.
