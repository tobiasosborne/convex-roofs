---
id: "qb-symmetry"
title: "The ball’s own symmetry"
status: "accepted"
depends: "[qb-setup]{.node}, Statements 1, 3 and 4. [rb-symplectic]{.node}, Statements 1–4 and 6. [rf-duality]{.node}, Statement 1. [rb-beyond]{.node}, Statement 1. [rb-real]{.node}, Statement 1. Loustau, Hyperbolic Geometry, Theorems 8.28, 8.34 and 8.36, Proposition 8.31 and Corollary 9.46. Verstraete, Dehaene and De Moor, Eq. (2) and Theorem 2. Uhlmann (1999), Eqs. (10), (11), (14), and Example 4, Eqs. (45), (51)–(52)."
source: "nodes/qb-symmetry.md"
---

Take the Bloch ball and pull its centre towards the north pole, carrying everything along. Points of the sphere stay on the sphere, and straight chords stay straight. The southern hemisphere spreads out and the northern one shrinks. Any two points of the sphere can be dragged to the two poles in this way. If each pure state has a price and we know the cheapest mixtures, the dragged picture gives the cheapest mixtures for a new price. Only the weights change. That is what a local filter does to a pair of qubits, and for concurrence the new price is then the old one times a constant. For a push that does not come from a local filter this can fail.

::: {.hyp #H1}

Use the dictionary's qubit and [qb-setup]{.node}, [H1]{.usehyp}. Let $A$ be an invertible complex $2\times2$ matrix. For a state $\rho$ put
$$
t_A(\rho)=\operatorname{Tr}(A^\dagger A\rho),\qquad K_A(\rho)=\frac{A\rho A^\dagger}{t_A(\rho)} .
$$
We write $t_A(\mathbf r)$ and $K_A(\mathbf r)$ for the same maps on Bloch vectors. $t_A$ is affine in $\mathbf r$, and on the closed ball it lies between the two eigenvalues of $A^\dagger A$, so it is positive. On a pure state $K_A$ is $\psi\mapsto A\psi/\|A\psi\|$. We call $K_A$ the *push* by $A$. In the chart $\zeta=\psi_1/\psi_0=(n_x+in_y)/(1+n_z)$ of the sphere, $\zeta=0$ is the north pole $|0\rangle$ and $\zeta=\infty$ the south pole $|1\rangle$.

:::

## How to push the ball

::: {.statement title="1. A push moves the ball as a whole"}

Under [H1]{.usehyp}, $K_A$ maps the closed ball onto itself, the sphere onto the sphere and the open ball onto the open ball. It maps every chord onto the chord joining the images of its ends. The point at weight $p$ along a chord from $\rho_0$ to $\rho_1$ goes to the point at weight
$$
p'=\frac{p\,t_A(\rho_1)}{(1-p)\,t_A(\rho_0)+p\,t_A(\rho_1)}
$$
along the image chord. Pushes compose as $K_BK_A=K_{BA}$, the inverse of $K_A$ is $K_{A^{-1}}$, and two matrices give the same push exactly when one is a multiple of the other. For $A=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$, on the sphere the push is
$$
\zeta\mapsto\frac{c+d\zeta}{a+b\zeta},
$$
a fractional linear (Möbius) map of the Riemann sphere.

:::

::: proof

::: {.step #s1}

Normalising after a linear change keeps segments.

::: pf

Congruence $\rho\mapsto A\rho A^\dagger$ keeps positivity and rank, so the ball and the sphere are kept. The mixture $(1-p)\rho_0+p\rho_1$ goes to $(1-p)A\rho_0A^\dagger+pA\rho_1A^\dagger$. Dividing by its trace gives the mixture of $K_A(\rho_0)$ and $K_A(\rho_1)$ with second weight $p'$, and $p'$ runs from $0$ to $1$ with $p$. Two successive normalisations equal one, which gives the composition law, and $K_{A^{-1}}$ undoes $K_A$.

:::
:::

::: {.step #s2}

Only multiples of the identity fix every ray.

::: pf

If $K_A=K_B$, then $C=B^{-1}A$ maps $|0\rangle$, $|1\rangle$ and $|0\rangle+|1\rangle$ to multiples of themselves, $C|0\rangle=\lambda_0|0\rangle$, $C|1\rangle=\lambda_1|1\rangle$. The third ray forces $\lambda_0=\lambda_1$. Conversely a nonzero multiple cancels in $K_A$.

:::
:::

::: {.step .qed}

::: pf

$A\psi=(a\psi_0+b\psi_1,\ c\psi_0+d\psi_1)$, and dividing the second entry by the first gives the displayed map of $\zeta$. With $\psi=(\cos\tfrac\vartheta2,e^{i\varphi}\sin\tfrac\vartheta2)$, $\zeta=e^{i\varphi}\tan\tfrac\vartheta2=(n_x+in_y)/(1+n_z)$, which is stereographic projection from the south pole.

:::
:::
:::

::: {.statement title="2. The open ball is hyperbolic space, and the pushes are its motions"}

Under [H1]{.usehyp}, for interior points the quantity
$$
\cosh d(\mathbf r,\mathbf s)=\frac{1-\mathbf r\cdot\mathbf s}{\sqrt{1-|\mathbf r|^2}\sqrt{1-|\mathbf s|^2}}
$$
is unchanged by every push. With this distance the open ball is hyperbolic three-space in the straight-line picture of Beltrami and Klein, where the hyperbolic lines are the chords. Every push keeps orientation. Every map of the open ball onto itself that keeps $d$ and orientation is a push. Every other $d$-preserving map is a push followed by the reflection $n_y\to-n_y$, which on amplitudes is complex conjugation and is not a push.

:::

::: proof

::: {.step #p2-s1}

The determinant gives the distance.

::: pf

Write a Hermitian $2\times2$ matrix as $\tilde\rho=\tfrac12(sI+\mathbf v\cdot\boldsymbol\sigma)$. Then $4\det\tilde\rho=s^2-|\mathbf v|^2$. The linear map $\tilde\rho\mapsto A\tilde\rho A^\dagger/|\det A|$ keeps Hermitian matrices and the determinant. So it keeps the quadratic form $s^2-|\mathbf v|^2$, and hence its bilinear form, obtained by expanding the form of a sum. It keeps the sheet $\{s^2-|\mathbf v|^2=1,\ s>0\}$, since positive matrices go to positive matrices. Lift an interior $\mathbf r$ to $(1,\mathbf r)/\sqrt{1-|\mathbf r|^2}$ on that sheet. The bilinear form of two lifts is exactly the displayed $\cosh d$. The image of the lift of $\mathbf r$ is a point of the sheet, and dividing it by its first coordinate gives $K_A(\mathbf r)$. So it is the lift of $K_A(\mathbf r)$, and $d$ is kept. This division is the projection of the sheet onto the Klein ball. It is an isometry, its distance is the displayed one, and its geodesics are the chords ([Loustau, *Hyperbolic Geometry*, Theorem 8.28, Proposition 8.31, Eq. (8.6), and Theorem 8.34](https://brice.loustau.eu/ressources/book.pdf#page=162), in any dimension).

:::
:::

::: {.step #p2-s2}

Pushes keep orientation.

::: pf

$K_A$ is smooth with a smooth inverse on the open ball, so its Jacobian determinant never vanishes. The determinant depends continuously on $A$. Any two invertible matrices $A,B$ are joined by a path of invertible matrices. Indeed, along the complex line $A+z(B-A)$ the determinant is a polynomial in $z$ that is nonzero at $z=0$ and $z=1$, and a path from $0$ to $1$ in the $z$-plane can avoid its finitely many zeros. At $A=I$ the Jacobian determinant is $1$, so it is positive for every $A$.

:::
:::

::: {.step #p2-s3}

A motion fixing the centre is a rotation or a rotation followed by a reflection.

::: pf

Let $G$ keep $d$ and fix $0$. Since $\cosh d(0,\mathbf r)=1/\sqrt{1-|\mathbf r|^2}$, $G$ keeps $|\mathbf r|$, and then the distance formula shows that $G$ keeps every dot product $\mathbf r\cdot\mathbf s$. The images $\mathbf g_i=2G(\mathbf e_i/2)$ of the three half unit vectors, doubled, are orthonormal. The coordinates of $G(\mathbf r)$ along them are $\mathbf r\cdot\mathbf e_i$. So $G$ is one orthogonal matrix $O$ on the whole open ball.

:::
:::

::: {.step .qed}

::: pf

Let $F$ keep $d$. Put $\mathbf s=F(0)$ and let $S=\sqrt{\rho(\mathbf s)}$, for which $K_S(0)=\mathbf s$ (Statement 3(c)). Then $K_{S^{-1}}\circ F$ fixes the centre and is an orthogonal $O$ by step $\langle1\rangle3$. If $\det O=1$, $O$ is a rotation. Rotations come from unitaries: $e^{-i\varphi Z/2}$ turns the sphere through $\varphi$ about the $z$ axis, and $e^{-i\theta Y/2}$ through $\theta$ about the $y$ axis. A turn about $y$ and then one about $z$ take the north pole to its image under $O$. What is left of $O$ fixes the north pole, so it is a turn about the $z$ axis. So $F=K_SK_W=K_{SW}$ for a unitary $W$. If $\det O=-1$, then $O$ followed by $n_y\to-n_y$ is a rotation. Write $\tau$ for this reflection, $\rho\mapsto\bar\rho$. Then $O=\tau K_W$ for a unitary $W$. Since $\overline{A\rho A^\dagger}=\bar A\bar\rho\bar A^\dagger$, $K_S\tau=\tau K_{\bar S}$, so $F=\tau K_{\bar SW}$, a push followed by the reflection. The reflection $\rho\mapsto\bar\rho$ reverses orientation, so by step $\langle1\rangle2$ it is not a push. The pushes form the group $\mathrm{PGL}(2,\mathbb C)=\mathrm{PSL}(2,\mathbb C)$. On the four coordinates $(s,\mathbf v)$ they act as the proper orthochronous Lorentz group (Verstraete, Dehaene and De Moor, Theorem 2; Loustau, Theorem 8.36 and Corollary 9.46).

:::
:::
:::

## Moving two points to the poles

::: {.statement title="3. Two points to the poles; the pushes that keep them"}

Under [H1]{.usehyp}:

(a) Let $\mathbf a_1\ne\mathbf a_2$ be points of the sphere with unit vectors $\psi_1,\psi_2$. The matrix
$$
A=\big(\psi_1\ \ \psi_2\big)^{-1}
$$
(columns $\psi_1,\psi_2$) pushes $\mathbf a_1$ to the north pole and $\mathbf a_2$ to the south pole. More generally, any three distinct points of the sphere go to any three distinct points by exactly one push.

(b) The pushes that fix both poles are those of the diagonal matrices. Up to a multiple, $A=\operatorname{diag}(e^{s/2},e^{-s/2+i\varphi})$ with real $s,\varphi$. It turns the ball through $\varphi$ about the $z$ axis and slides it along that axis:
$$
n_z'=\frac{n_z+\tanh s}{1+n_z\tanh s},\qquad n_x'+in_y'=\frac{e^{i\varphi}(n_x+in_y)}{\cosh s+n_z\sinh s},
$$
with $t_A(\mathbf r)=\cosh s+r_z\sinh s$ for this representative (multiplying $A$ by $\lambda$ multiplies $t_A$ by $|\lambda|^2$). In the chart it is $\zeta\mapsto e^{-s+i\varphi}\zeta$. The pushes that exchange the two poles are those of the antidiagonal matrices.

(c) For $|\mathbf r|<1$ the push by $\sqrt{\rho(\mathbf r)}$ (the positive square root) sends the centre to $\mathbf r$. For $\mathbf r\ne0$ it fixes the two ends of the diameter through $\mathbf r$ and slides along it (a *boost*). For $\mathbf r=0$ it is the identity, which fixes every diameter.

:::

::: proof

::: {.step #p3-s1}

Distinct rays have independent vectors.

::: pf

Distinct points of the sphere are distinct rays, so $\psi_1,\psi_2$ are linearly independent and $(\psi_1\ \psi_2)$ is invertible. Its inverse sends $\psi_1$ to $|0\rangle$ and $\psi_2$ to $|1\rangle$. For three distinct rays write $\psi_3=\alpha\psi_1+\beta\psi_2$. Both coefficients are nonzero, since $\psi_3$ is neither ray. Then $(\alpha\psi_1\ \ \beta\psi_2)^{-1}$ sends the three rays to $|0\rangle,|1\rangle,|0\rangle+|1\rangle$. Composing one such map with the inverse of another moves any triple to any triple. Uniqueness is step $\langle1\rangle2$ of Statement 1.

:::
:::

::: {.step #p3-s2}

Fixing both poles means diagonal; exchanging them means antidiagonal.

::: pf

$K_A$ fixes $|0\rangle$ and $|1\rangle$ exactly when both are eigenvectors of $A$. It exchanges them exactly when $A|0\rangle\propto|1\rangle$ and $A|1\rangle\propto|0\rangle$. For the diagonal $A$, write $\rho=\tfrac12\left(\begin{smallmatrix}1+z&x-iy\\x+iy&1-z\end{smallmatrix}\right)$. Then $A\rho A^\dagger$ has diagonal entries $e^{s}(1+z)/2$, $e^{-s}(1-z)/2$ and lower entry $e^{i\varphi}(x+iy)/2$. Its trace is $\cosh s+z\sinh s$, and dividing gives the formulas.

:::
:::

::: {.step .qed}

::: pf

At $\mathbf r=0$, $\sqrt\rho=I/\sqrt2$ and the push is the identity. Otherwise $\sqrt\rho$ has the eigenvectors of $\rho$, which are the ends $\pm\mathbf r/|\mathbf r|$ of the diameter, so both are fixed. With $t=\operatorname{Tr}(\rho\,I/2)=1/2$, $K_{\sqrt\rho}(I/2)=(\rho/2)/(1/2)=\rho$. In the eigenbasis of $\rho$, the push is the diagonal case of (b) with $\varphi=0$ and $\tanh s=|\mathbf r|$.

:::
:::
:::

## The roof moves with the ball

::: {.hyp #H2}

Let $f$ be a continuous cost on the sphere. Extend it to nonzero vectors with **degree two in the amplitudes**:
$$
g(\psi)=\|\psi\|^2f(P_\psi),\qquad g(\lambda\psi)=|\lambda|^2g(\psi)\quad(\lambda\in\mathbb C,\ \lambda\ne0).
$$
Equivalently, $g$ has degree one in the unnormalised projector $|\psi\rangle\langle\psi|$. Every continuous $f$ has exactly one such extension, and every such $g$ comes from $f=g$ on unit vectors. Define the transformed cost by
$$
(A\cdot f)(P)=t_A(P)\,f(K_A(P)),\qquad\text{that is}\quad (A\cdot f)(P_\psi)=g(A\psi)\ \text{ for unit }\psi .
$$
For a positive matrix $\omega\ne0$ put $G_g(\omega)=\min\{\sum_kg(\phi_k):\sum_k|\phi_k\rangle\langle\phi_k|=\omega\}$, over finite lists of unnormalised vectors.

:::

::: {.statement title="4. Covariance of the roof and of every optimal law"}

Under [H1]{.usehyp} and [H2]{.usehyp}, $G_g(\omega)=\operatorname{Tr}\omega\cdot R_f(\omega/\operatorname{Tr}\omega)$, and for every positive $\omega\ne0$
$$
\boxed{G_{g\circ A}(\omega)=G_g(A\omega A^\dagger).}
$$
In normalised form, at every point of the closed ball,
$$
R_{A\cdot f}(\mathbf r)=t_A(\mathbf r)\,R_f\big(K_A(\mathbf r)\big).
$$
Every law moves with the ball, atoms or not. A law $\mu$ of mean $\mathbf r$ has a *weighted image* $A_*\mu$, defined by
$$
\int h\,d(A_*\mu)=\frac1{t_A(\mathbf r)}\int t_A(P)\,h\big(K_A(P)\big)\,d\mu(P)\qquad\text{for every continuous }h,
$$
that is, $(A_*\mu)(B)=\frac1{t_A(\mathbf r)}\int_{K_A^{-1}(B)}t_A\,d\mu$ for every event $B$. It is a law of mean $K_A(\mathbf r)$. Every law of mean $K_A(\mathbf r)$ is the weighted image of exactly one law of mean $\mathbf r$, namely of its own weighted image under $A^{-1}$. Costs go with it: $\int f\,d(A_*\mu)=\int(A\cdot f)\,d\mu\,/\,t_A(\mathbf r)$. So **$\mu$ is optimal for $A\cdot f$ at $\mathbf r$ exactly when $A_*\mu$ is optimal for $f$ at $K_A(\mathbf r)$.** An atom of mass $p$ at $P$ becomes an atom of mass $p\,t_A(P)/t_A(\mathbf r)$ at $K_A(P)$. The planes under the cost move too: the plane $\operatorname{Tr}(H\,\cdot)$ under $f$ becomes the plane $\operatorname{Tr}(A^\dagger HA\,\cdot)$ under $A\cdot f$, with the contact points carried by $K_{A^{-1}}$.

:::

::: proof

::: {.step #p4-s1}

Unnormalised lists are laws with their masses attached.

::: pf

A list $\phi_k$ with $\sum_k|\phi_k\rangle\langle\phi_k|=\omega$ is the same as a law with masses $p_k=\|\phi_k\|^2/\operatorname{Tr}\omega$ on the rays $P_{\phi_k}$, with mean $\omega/\operatorname{Tr}\omega$. Its price is $\sum_kg(\phi_k)=\operatorname{Tr}\omega\sum_kp_kf(P_{\phi_k})$. Finite laws reach the roof and attain it, on at most four rays ([qb-setup]{.node}, Statement 1; [rf-duality]{.node}, Statements 1(c) and 5(b)). This gives the first identity, with the minimum attained.

:::
:::

::: {.step #p4-s2}

$A$ carries lists to lists.

::: pf

If $\sum_k|\phi_k\rangle\langle\phi_k|=\omega$, then $\sum_k|A\phi_k\rangle\langle A\phi_k|=A\omega A^\dagger$, at price $\sum_kg(A\phi_k)$. The same holds with $A^{-1}$ in the other direction. So the two minima are equal, and the minimising lists correspond, $\phi_k\leftrightarrow A\phi_k$.

:::
:::

::: {.step #p4-s3}

The weighted image is a law of the right mean, its inverse is the weighted image under $A^{-1}$, and it divides every cost by $t_A(\mathbf r)$.

::: pf

$t_A$ is positive and affine, so $A_*\mu$ is a positive measure, and $h=1$ gives mass $\int t_A\,d\mu/t_A(\mathbf r)=1$. As matrices $t_A(P)K_A(P)=APA^\dagger$, which is linear in $P$. Taking for $h$ the three Bloch coordinates therefore gives $\int t_A(P)K_A(P)\,d\mu=A\rho A^\dagger=t_A(\mathbf r)K_A(\mathbf r)$, so the mean is $K_A(\mathbf r)$. Taking $h=f$ gives $\int t_A(P)f(K_A(P))\,d\mu=\int(A\cdot f)\,d\mu$. For the inverse, $t_{A^{-1}}(K_A(P))=\operatorname{Tr}(PA^\dagger(A^{-1})^\dagger A^{-1}A)/t_A(P)=1/t_A(P)$, for states $P$ and also for $P=\rho$. So the weighted image under $A^{-1}$ of $A_*\mu$ integrates $h$ to $t_A(\mathbf r)\cdot\frac1{t_A(\mathbf r)}\int t_A(P)\,t_{A^{-1}}(K_A(P))\,h(P)\,d\mu=\int h\,d\mu$, and it is $\mu$. The same holds with $A$ and $A^{-1}$ exchanged. So $A_*$ is a one-to-one correspondence between the laws of mean $\mathbf r$ and those of mean $K_A(\mathbf r)$, and it divides costs by the constant $t_A(\mathbf r)$.

:::
:::

::: {.step .qed}

::: pf

Step $\langle1\rangle3$ gives the normalised identity and the correspondence of optimal laws at once. The boxed identity follows from it and step $\langle1\rangle1$ at $\omega=\rho$, since on the left $g\circ A$ is the extension of $A\cdot f$, and on the right $\operatorname{Tr}(A\rho A^\dagger)=t_A(\rho)$. It also follows from step $\langle1\rangle2$ directly. For an atom, $h\mapsto t_A(P)h(K_A(P))p/t_A(\mathbf r)$ is the stated mass at $K_A(P)$. For the planes, if $\operatorname{Tr}(HP)\le f(P)$ on the sphere, then $\langle\psi|A^\dagger HA|\psi\rangle\le g(A\psi)$ for every $\psi$, with equality exactly where the old plane touched at $K_A(P_\psi)$.

:::
:::
:::

This is the rebit paper's Proposition 19 with complex $A$ and $A^\dagger$ in place of $A^{\mathsf T}$, and the law transport is that of [rb-symplectic]{.node}, Statement 4. The boxed form needs no weights: the minimising lists simply move by $A$. Multiplying $A$ by $\lambda$ multiplies the cost and the roof by $|\lambda|^2$ but gives the same push. The weights matter for laws without atoms. The uniform law on the sphere is optimal at the centre for the constant price $1$. Under $A=\operatorname{diag}(2,1)$ its weighted image has mean $K_A(0)$, at height $n_z=3/5$. Moving its points without the weights gives a law of mean height $5/3-(8/9)\ln4\approx0.434$, which is not even a preparation of $K_A(0)$.

::: {.statement title="5. Costs that a push only rescales"}

Under [H1]{.usehyp} and [H2]{.usehyp}, suppose that for some constant $\kappa>0$
$$
g(A\psi)=\kappa\,g(\psi)\qquad\text{for every }\psi .
$$
Then $A\cdot f=\kappa f$, and at every point of the closed ball
$$
\boxed{R_f\big(K_A(\mathbf r)\big)=\frac{\kappa\,R_f(\mathbf r)}{t_A(\mathbf r)}.}
$$
The weighted image $A_*$ of Statement 4 carries the optimal laws at $\mathbf r$ onto the optimal laws at $K_A(\mathbf r)$. A point $P$ of cost $f(P)$ goes to the point $K_A(P)$ of cost $\kappa f(P)/t_A(P)$. So let $\mu$ be a law on which $f=c_0$ almost surely. Then $f$ is again constant almost surely for $A_*\mu$ exactly when $c_0=0$ or $t_A$ is constant $\mu$-almost surely.

:::

::: proof

::: {.step .qed}

::: pf

For unit $\psi$, $(A\cdot f)(P_\psi)=g(A\psi)=\kappa f(P_\psi)$. Statement 4 gives $\kappa R_f(\mathbf r)=t_A(\mathbf r)R_f(K_A(\mathbf r))$ and the correspondence of optimal laws, since a law is optimal for $\kappa f$ exactly when it is optimal for $f$. The new cost is $f(K_A(P))=(A\cdot f)(P)/t_A(P)=\kappa f(P)/t_A(P)$. The weight $t_A/t_A(\mathbf r)$ is positive and bounded, so an event has mass zero for $A_*\mu$ exactly when its preimage under $K_A$ has mass zero for $\mu$. Hence $f$ is constant $A_*\mu$-almost surely exactly when $\kappa c_0/t_A(P)$ is constant $\mu$-almost surely, that is, when $c_0=0$ or $t_A$ is constant $\mu$-almost surely.

:::
:::
:::

**Concurrence has the right degree.** For two qubits put $g(\psi)=|\psi^{\mathsf T}(Y\otimes Y)\psi|$. Then $g(\lambda\psi)=|\lambda|^2g(\psi)$, and $g=c$ on unit vectors ([qb-setup]{.node}, Statement 4(c)). For $2\times2$ matrices $A^{\mathsf T}YA=(\det A)\,Y$, so $(A\otimes B)^{\mathsf T}(Y\otimes Y)(A\otimes B)=\det A\det B\,(Y\otimes Y)$. Hence $g((A\otimes B)\psi)=|\det A\det B|\,g(\psi)$, the hypothesis of Statement 5 with $\kappa=|\det A\det B|$ (Verstraete, Dehaene and De Moor, the line before Eq. (2)). The entanglement entropy is different. Its extension of degree two, $\|\psi\|^2S(\psi)$, is in general not rescaled by a constant under a local filter. For $\operatorname{diag}(2,1)\otimes I$ with $S$ in bits the factor is $\tfrac52h_2(\tfrac45)\approx1.80$ at $(|00\rangle+|11\rangle)/\sqrt2$ and $\tfrac85/h_2(\tfrac15)\approx2.22$ at $(|00\rangle+2|11\rangle)/\sqrt5$, where $h_2$ is the binary entropy. For two qubits its roof is a fixed function of the concurrence roof (Wootters, Eq. (9) of `refs/wootters-1998-formation-quant-ph-9709029`; [qb-formation]{.node}). By the last sentence of Statement 5, an optimal chord whose two ends have positive weight and the same concurrence $c_0$ stays an equal-cost chord after the push exactly when $c_0=0$ or $t_A$ takes the same value at its two ends. The case $c_0=0$ is not empty. On span$\{|00\rangle,|11\rangle\}$ the chord between the poles has concurrence zero at both ends. The filter $\operatorname{diag}(2,1)\otimes I$ fixes both poles, with trace factors $4$ and $1$, and the chord still attains formation. Testing atoms alone is not enough for a law without atoms. The uniform law on the circle $n_x=1/2$ is optimal for the price $n_x$, as every law is for an affine price. For $A=\operatorname{diag}(2,1)$, $g(A\psi)=2g(\psi)$, but $t_A=(5+3n_z)/2$ varies along the circle, and so does the new cost along its image.

## Local filters on a rank-two support

::: {.hyp #H3}

Two qubits, $\mathcal H=\mathbb C^2\otimes\mathbb C^2$. Let $V$ be a plane with logical basis $U$ and form $q_V$, as in [qb-setup]{.node}, [H2]{.usehyp} and Statement 4(c). Let $K=A\otimes B$ with $A,B$ invertible, let $V'=KV$, and let $U'$ be a logical basis of $V'$. The *logical matrix* of the filter is $L=U'^\dagger KU$, an invertible $2\times2$ matrix. For a state $\rho$ supported in $V$, $K_*\rho=K\rho K^\dagger/\operatorname{Tr}(K^\dagger K\rho)$.

:::

::: {.statement title="6. A local filter is a push between two spheres"}

Under [H3]{.usehyp}:

(a) For every state $\rho$ supported in $V$, $\mathbf r_{U'}(K_*\rho)=K_L(\mathbf r_U(\rho))$ and $\operatorname{Tr}(K^\dagger K\rho)=t_L(\mathbf r_U(\rho))$. Moreover $q_{V'}(L\alpha)=\det A\det B\;q_V(\alpha)$. If $q_V\not\equiv0$, the push carries the product points of $V$ onto those of $V'$, with multiplicity. If $q_V\equiv0$, then $q_{V'}\equiv0$, and the whole sphere of $V$, all of it product points, goes onto the whole sphere of $V'$.

(b) The concurrence roof obeys
$$
C(K_*\rho)=\frac{|\det A\det B|}{\operatorname{Tr}(K^\dagger K\rho)}\,C(\rho).
$$

(c) Here let $V$ and $V'$ be any two planes with exactly two product points each, with logical bases $U,U'$, and let $L$ be any invertible $2\times2$ matrix. It multiplies concurrence by a constant, $|q_{V'}(L\alpha)|=\kappa|q_V(\alpha)|$, exactly when its push carries the two product points of $V$ onto the two of $V'$. Every such $L$ is the logical matrix of a local filter $A\otimes B$ that maps $V$ onto $V'$.

Here $A$ and $B$ are any invertible matrices. Dividing both by a large number changes neither the push nor $K_*\rho$ nor the right side of (b), and makes $K^\dagger K\le I$, so the same push is the successful branch of a physical operation. A prescribed unnormalised logical matrix, such as $2I$, need not itself come from such a branch.

:::

::: proof

::: {.step #p6-s1}

The filter in logical coordinates.

::: pf

$K$ maps $V$ onto $V'$, so $KU=U'U'^\dagger KU=U'L$. For $\rho=U\sigma U^\dagger$ this gives $K\rho K^\dagger=U'L\sigma L^\dagger U'^\dagger$, of trace $\operatorname{Tr}(L^\dagger L\sigma)=t_L(\sigma)$. Then $q_{V'}(L\alpha)=(KU\alpha)^{\mathsf T}(Y\otimes Y)(KU\alpha)=\det A\det B\,q_V(\alpha)$ by the identity above. A nonzero multiple has the same roots with the same multiplicities.

:::
:::

::: {.step #p6-s2}

The roof law.

::: pf

Let $f$ and $f'$ be the concurrence on the spheres of $V$ and $V'$ in their logical bases. Their degree-two extensions are $|q_V|$ and $|q_{V'}|$. By step $\langle1\rangle1$, $(L\cdot f')=|\det A\det B|\,f$. Statement 4 between the two logical balls gives $|\det A\det B|\,R_f(\mathbf r)=t_L(\mathbf r)R_{f'}(K_L(\mathbf r))$, and [qb-setup]{.node}, Statement 3(b), identifies these roofs with $C(\rho)$ and $C(K_*\rho)$.

:::
:::

::: {.step .qed}

::: pf

If $|q_{V'}\circ L|=\kappa|q_V|$ with $\kappa>0$, the zeros correspond, so the push carries product points to product points. Conversely, a nonzero binary quadratic form with two distinct roots is a constant times the product of two linear forms vanishing there. If $L$ carries the roots of $q_V$ to those of $q_{V'}$, then $q_{V'}\circ L$ has the roots of $q_V$, so $q_{V'}\circ L=\lambda q_V$ with $\lambda\ne0$.

For the realisation, write the product vectors of $V$ as $a_i\otimes b_i$ and those of $V'$ as $a_i'\otimes b_i'$ ($i=1,2$). If $a_1\propto a_2$, then $V=a_1\otimes\operatorname{span}\{b_1,b_2\}$ would consist of products only, so $a_1,a_2$ are independent, and likewise $b_1,b_2$, $a_1',a_2'$ and $b_1',b_2'$. The map $M=U'LU^\dagger$ from $V$ to $V'$ sends $a_i\otimes b_i$ to $\mu_i\,a'_{\pi(i)}\otimes b'_{\pi(i)}$, with $\pi$ the identity or the exchange. Choose $A$ with $Aa_i=\mu_ia'_{\pi(i)}$ and $B$ with $Bb_i=b'_{\pi(i)}$, which is possible because each pair is a basis. Then $A\otimes B$ agrees with $M$ on a basis of $V$, so its logical matrix is $L$.

:::
:::
:::

Part (b) is Verstraete, Dehaene and De Moor, Eq. (2), for states of rank at most two. Here it is the roof law of Statement 5, carried between the two supports.

## The canonical support

::: {.statement title="7. Concurrence on span{|00⟩, |11⟩} and its pushes"}

Take $V=\operatorname{span}\{|00\rangle,|11\rangle\}$ with $U=(|00\rangle\ |11\rangle)$. Then $c=\sqrt{n_x^2+n_y^2}$ on the sphere, and
$$
R_c(\mathbf r)=\sqrt{r_x^2+r_y^2},
$$
attained by the chord through $\mathbf r$ parallel to the $z$ axis. For every invertible $L$,
$$
R_{L\cdot c}(\mathbf r)=2\,\big|\operatorname{Tr}\big(L^\dagger|0\rangle\langle1|L\,\rho\big)\big| .
$$
$L\cdot c$ is a constant multiple of $c$ exactly when $L$ is diagonal or antidiagonal, and then the constant is $|\det L|$. These pushes are the turns about the $z$ axis, the slides along it, and their compositions with the half-turn about the $x$ axis, which exchanges the poles. Each of them comes from a local filter that maps $V$ onto itself.

For any plane $V$ of two qubits with two product points, let $K=A\otimes B$ be a filter that sends them to $|00\rangle$ and $|11\rangle$, so that $KV$ is the canonical plane. Then
$$
C(\rho)=\frac{\operatorname{Tr}(K^\dagger K\rho)}{|\det A\det B|}\,\sqrt{r_x'^2+r_y'^2},
$$
where $\mathbf r'$ is the logical vector of $K_*\rho$.

:::

::: proof

::: {.step #p7-s1}

The canonical roof.

::: pf

For $\psi=\alpha|00\rangle+\beta|11\rangle$, $c=2|\alpha\beta|$, and $n_x+in_y=2\bar\alpha\beta$. So $c=\sqrt{n_x^2+n_y^2}$, the distance from the $z$ axis. This function is convex on the ball and equals $c$ on the sphere, so Jensen's inequality bounds every preparation below by $\sqrt{r_x^2+r_y^2}$. The chord through $\mathbf r$ parallel to the $z$ axis has both ends at that distance from the axis, so it attains the bound. At a point of the sphere the vertical chord usually has a second end, but the only law there is the point mass, and it attains the bound.

:::
:::

::: {.step #p7-s2}

The transformed roof and the rescaling pushes.

::: pf

Since $r_x+ir_y=2\rho_{10}$, $R_c(\mathbf r)=2|\langle1|\rho|0\rangle|$. Statement 4 gives $t_L(\rho)\cdot2|\langle1|K_L(\rho)|0\rangle|=2|\langle1|L\rho L^\dagger|0\rangle|$, which is the displayed trace. The product points are the poles, so by Statement 6(c) the rescaling $L$ are those that fix or exchange the poles. By Statement 3(b) these are the diagonal and antidiagonal matrices. For them $c(L\alpha)$, unnormalised, is $|\det L|\,c(\alpha)$. $\operatorname{diag}(a_1,a_2)\otimes\operatorname{diag}(b_1,b_2)$ has logical matrix $\operatorname{diag}(a_1b_1,a_2b_2)$, and $X\otimes X$ exchanges $|00\rangle$ and $|11\rangle$, so every diagonal and antidiagonal $L$ is a local filter on $V$.

:::
:::

::: {.step .qed}

::: pf

The filter exists by Statement 6(c), with $V'$ the canonical plane. Statement 6(b) gives $C(K_*\rho)=|\det A\det B|\,C(\rho)/\operatorname{Tr}(K^\dagger K\rho)$, and step $\langle1\rangle1$ evaluates $C(K_*\rho)$.

:::
:::
:::

The canonical roof is Uhlmann's explicit two-dimensional formula, Eq. (10), $C_\Theta=\sqrt{x_1^2+x_2^2}$, for the conjugation that reflects the third axis. For a plane spanned by any two product vectors, Uhlmann's Example 4, Eqs. (45) and (51)–(52), computes the concurrence directly, in a basis built from the two product vectors. The filter of the second half of Statement 7 is a different route to the same function. On span$\{|00\rangle,|11\rangle\}$ that conjugation is complex conjugation followed by logical $X$. A logical Hadamard is a push that does not rescale concurrence. It sends the north pole $|00\rangle$, of concurrence zero, to the equator point $(|00\rangle+|11\rangle)/\sqrt2$, of concurrence one.

## On the circle

The rebit is the disc $n_y=0$, a flat slice of the ball and a hyperbolic plane inside hyperbolic space.

- [rb-symplectic]{.node}, Statement 2, is Statement 2 restricted to the slice. **A push maps the rebit disc onto itself exactly when $A$ is a complex multiple of a real matrix.** If $A$ is real, it sends real rays to real rays. Conversely, if real rays go to real rays, write $A|0\rangle=\lambda_0u_0$, $A|1\rangle=\lambda_1u_1$ and $A(|0\rangle+|1\rangle)=\lambda_2u_2$ with real unit $u_i$. Then $u_2$ has real coordinates $(c_0,c_1)$ in the real basis $u_0,u_1$, so $\lambda_0=\lambda_2c_0$, $\lambda_1=\lambda_2c_1$, and $A=\lambda_2\,(c_0u_0\ \ c_1u_1)$. The rebit's group $\mathrm{PGL}(2,\mathbb R)$ is therefore the part of $\mathrm{PSL}(2,\mathbb C)$ that keeps the disc. For real $A$, $A^{\mathsf T}YA=(\det A)Y$, so $n_y$ of the image has the sign of $\det A\cdot n_y$. A real matrix with negative determinant therefore reverses the orientation of the disc and swaps the two sides $n_y>0$ and $n_y<0$ of the ball. It need not be a reflection of order two, nor a rotation about the centre. $A=\operatorname{diag}(2,-1)$ moves the centre to $n_z=3/5$, and $K_A^2=K_{\operatorname{diag}(4,1)}$.
- [rb-symplectic]{.node}, Statement 3 (the boost seen from the rim, $w\mapsto(w+a)/(1+\bar aw)$), is Statement 3(c) for real $\mathbf r$, read in the rim coordinate $w=e^{i\theta}$ rather than in the chart $\zeta$. On the circle $\zeta=\tan(\theta/2)$ is real.
- [rb-symplectic]{.node}, Statement 4, is Statement 4 for real $A$, where $A^\dagger=A^{\mathsf T}$, restricted to real laws: the weighted image of a law on the circle is again a law on the circle. On the sphere a real matrix and a real mean still allow preparations off the circle, and the circle roof can then be above the sphere roof ([rb-real]{.node}, Statement 1). The two statements are about different sets of laws.
- Statements 5 and 6 on the circle. The same trace reweighting applies to real laws. A real filter $A\otimes B$, between two real planes with real logical bases, has a real logical matrix, so it is a push between the two rebit discs. Its real rescalers of concurrence on span$\{|00\rangle,|11\rangle\}$, the real diagonal and antidiagonal matrices, are [rb-symplectic]{.node}, Statement 6.
- [rb-symplectic]{.node}, Statement 6, is Statement 7 at $y=0$. On real rays $c=|x|$, the rebit roof is $|x|$, and $2|\operatorname{Tr}(A^{\mathsf T}|0\rangle\langle1|A\rho)|=|y_{A^{\mathsf T}XA}(\rho)|$ for real symmetric $\rho$. The rescaling matrices are the real diagonal and antidiagonal ones. The sphere adds the turns about the $z$ axis, which move the rebit disc and keep $c$.
- [rb-symplectic]{.node}, Statement 1, says the circle has no area form. The sphere has one, but pushes do not keep it. A slide along the $z$ axis moves the equator, which bounds half the area, to the latitude $n_z=\tanh s$. Rotations keep it. What the area gives is for [qb-symplectic]{.node}.
- [rb-symplectic]{.node}, Statements 5, 7 and 8 (ratio roofs, boosted polygons, rational costs), are not lifted here.

## Prior work

Verstraete, Dehaene and De Moor (local copy `refs/verstraete-2001-local-filtering-quant-ph-0011111`) prove the concurrence law, Eq. (2) (their Theorem 1), from $(A\otimes B)^{\mathsf T}(\sigma_y\otimes\sigma_y)(A\otimes B)=\det A\det B\,\sigma_y\otimes\sigma_y$. In Theorem 2 they show that a local filter acts on the real $4\times4$ matrix of a two-qubit state by proper orthochronous Lorentz transformations, with $A/\sqrt{\det A}$ as the spinor. Statement 2 is the one-qubit, one-sided version of that picture. Uhlmann (local copy `refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060`) writes the roof over unnormalised decompositions, Eq. (11), notes its homogeneity, Eq. (14), and gives the two-dimensional formula, Eq. (10). The boxed form of Statement 4 is his setting combined with a filter. The hyperbolic facts are textbook (Loustau, as cited in Statement 2). What is added here is the following. Statement 4 holds for every continuous cost on the ball, together with its optimal laws and planes (as in [rb-symplectic]{.node}, Statement 4, on the disc). The hypothesis of Statement 5 is stated exactly. Statement 6(c) describes which pushes rescale concurrence and realises each one as a local filter. All of this is drawn in one ball. We have not found Statement 6(c) in the papers read. It is elementary, and we do not claim it as new.

::: check

**Numerical check.** The script `runs/qubit/qb-symmetry/check.py` (seed 77141) writes `runs/qubit/qb-symmetry/check.json`. The code is `src/qubit/symmetry/ball.py`, and its quick tests are `test/qubit/symmetry/test_ball.py`. The tests include the refusals: a singular or non-finite matrix, a point outside the ball or not finite, the distance at or within $10^{-8}$ of the sphere in $1-|\mathbf r|^2$, and a plane whose form $q_V$ cannot be decided. They also check that $10^{-200}I$ and $10^{200}I$ push like $I$, and that the chart stays finite near the south pole. For 60 random complex $A$, Statements 1–2 hold to $5.1\times10^{-15}$ (chords, composition, inverse, multiples), to $1.1\times10^{-14}$ (the Möbius chart) and to a relative $2.8\times10^{-14}$ (the distance). The least Jacobian determinant seen was positive, $5.0\times10^{-5}$. Statement 3 holds to $1.1\times10^{-13}$ on 40 cases. Multiples of real matrices keep the disc to $4.4\times10^{-16}$, while 40 generic complex $A$ lift the image circle at least $0.29$ off it.

Statement 4 was tested on 24 random quadratic costs $f$, 3 of them at pure states, with $R_f$ from [rb-beyond]{.node}, Statement 1. The pulled-back law has mean $\mathbf r$ to $2.7\times10^{-15}$ and price $t_A(\mathbf r)R_f(K_A(\mathbf r))$ to $4.3\times10^{-14}$. A linear programme over 3000 Fibonacci points plus those atoms found no cheaper law: its value minus the formula lies in $[-4.1\times10^{-13},\,2.4\times10^{-13}]$. Without the atoms the grid value exceeds the formula by between $2.5\times10^{-4}$ and $1.1\times10^{-2}$, never less. Two laws without atoms were moved by the weighted image. For the uniform law on the sphere and $A=\operatorname{diag}(2,1)$, the weighted image has mean height $0.6000000000000001$ and mass $1.0$, against $K_A(0)$ at height $0.6$. The points moved without weights average to height $0.43440501233787565$, and $5/3-(8/9)\ln4=0.4344050123378751$. The uniform law on a circle $n_z=c$ is optimal for the price $n_z^2$ ([rb-beyond]{.node}, Statement 1). For 10 random $A$ and $c$, with 2000 points on the circle, its weighted image has mass, mean and price for $A^{-1}\cdot n_z^2$ correct to $1.3\times10^{-15}$. A linear programme over the 3000 grid points plus 200 image points finds nothing cheaper, to $1.7\times10^{-12}$. The image without weights misses the mean by at least $0.0068$.

Statements 6–7 were tested on 40 random planes and filters, with concurrence from Wootters' formula (Eq. (10) of `refs/wootters-1998-formation-quant-ph-9709029`), which shares no code with the push. Eq. (2) and part (a) hold to $9.1\times10^{-9}$. The square roots of nearly zero eigenvalues limit this accuracy. The rescaling of $q_V$ holds to $1.3\times10^{-14}$. The computed images of the two roots were product rays within numerical precision; the exact statement is Statement 6(a). The canonical roof matches to $1.1\times10^{-15}$, and the general formula through the poles to $1.0\times10^{-8}$. For 10 random logical $L$ the transformed canonical roof matches a linear programme with its atoms to $9.5\times10^{-14}$. Without the atoms the grid lies above it by at most $1.8\times10^{-4}$. On 500 points the ratio $(L\cdot c)/c$ is constant and equal to $|\det L|$ for a diagonal and an antidiagonal $L$, and ranges from $0.044$ to $15.8$ for the Hadamard.

The code tells a small nonzero form from an all-product plane. It counts $q_V$ as nonzero only where an entry exceeds a bound on its rounding error, and then finds the two roots without a cutoff. For span$\{|00\rangle,(|01\rangle+\epsilon|10\rangle)/\sqrt{1+\epsilon^2}\}$ with $\epsilon=10^{-3},10^{-8},10^{-13}$, the form is $2\epsilon/(1+\epsilon^2)$ times $\beta^2$, and both roots found are the single product ray $|00\rangle$. For $\epsilon=10^{-13}$ the largest entry is $2\times10^{-13}$ against an error bound $7.1\times10^{-28}$. span$\{|00\rangle,|01\rangle\}$ is reported as all products, every term of $q_V$ being exactly zero. The same plane after a random local unitary has entries up to $5.6\times10^{-17}$ against a bound of $3.4\times10^{-15}$, and is refused as undecided. These are floating-point results.

:::

## Not claimed

Whether every push fixing the single product point of a plane with a double root comes from a local filter is not settled here. It does for span$\{|00\rangle,(|01\rangle+|10\rangle)/\sqrt2\}$, where upper triangular $A,B$ with $a_{11}b_{22}=a_{22}b_{11}$ give every upper triangular logical matrix. Nothing here concerns supports of dimension three or more, or systems larger than two qubits, except through [qb-setup]{.node}, Statement 3.

## Is this the natural form?

The boxed identity of Statement 4 is the whole node. Write a preparation as a list of unnormalised vectors that add up to the state, and write the cost with degree two in the amplitudes. A matrix then acts on the list one vector at a time, and the roof is carried along with nothing to correct. The trace factor $t_A$, the moving weights and the push itself only appear when one insists on normalised states in a fixed ball. The circle node reached the same conclusion: keep the mass attached to the ray. A more invariant statement would treat the positive cone with its Lorentz motions as the basic object and the ball as one slice of it. We keep the ball, because that is where the pictures are drawn.

## Proposed dictionary entries

**Push** $K_A(\rho)=A\rho A^\dagger/t_A(\rho)$ and **trace factor** $t_A(\rho)=\operatorname{Tr}(A^\dagger A\rho)$ for an invertible complex $2\times2$ matrix (extending the real $K_A,t_A$ of [rb-symplectic]{.node}). **Transformed cost** $(A\cdot f)(P)=t_A(P)f(K_A(P))$. **Degree-two extension** $g(\psi)=\|\psi\|^2f(P_\psi)$. **Chart** $\zeta=\psi_1/\psi_0=(n_x+in_y)/(1+n_z)$. **Hyperbolic distance** $\cosh d$ as in Statement 2. **Logical matrix** $L=U'^\dagger(A\otimes B)U$ of a local filter between two supports.
