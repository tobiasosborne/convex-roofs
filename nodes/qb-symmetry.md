---
id: "qb-symmetry"
title: "The ball’s own symmetry"
status: "draft"
depends: "[qb-setup]{.node}, Statements 1, 3 and 4. [rb-symplectic]{.node}, Statements 1–4 and 6. [rf-duality]{.node}, Statement 1. [rb-beyond]{.node}, Statement 1. Loustau, Hyperbolic Geometry, Theorems 8.28, 8.34 and 8.36, Proposition 8.31 and Corollary 9.46. Verstraete, Dehaene and De Moor, Eq. (2) and Theorem 2. Uhlmann (1999), Eqs. (10), (11) and (14)."
source: "nodes/qb-symmetry.md"
---

Take the Bloch ball and pull its centre towards the north pole, carrying everything along. Points of the sphere stay on the sphere, and straight chords stay straight. The southern hemisphere spreads out and the northern one shrinks. Any two points of the sphere can be dragged to the two poles in this way. If each pure state has a price and we know the cheapest mixtures, the dragged picture gives the cheapest mixtures for a new price. Only the weights change. For concurrence the new price is the old one times a constant. That is what a local filter does to a pair of qubits.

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

Let $F$ keep $d$. Put $\mathbf s=F(0)$ and let $S=\sqrt{\rho(\mathbf s)}$, for which $K_S(0)=\mathbf s$ (Statement 3(c)). Then $K_{S^{-1}}\circ F$ fixes the centre and is an orthogonal $O$ by step $\langle1\rangle3$. If $\det O=1$, $O$ is a rotation. Rotations come from unitaries: $e^{-i\varphi Z/2}$ turns the sphere through $\varphi$ about the $z$ axis, $e^{-i\theta Y/2}$ through $\theta$ about the $y$ axis, and every rotation is a product of these three (Euler angles). So $F=K_SK_W=K_{SW}$ for a unitary $W$. If $\det O=-1$, then $O$ followed by $n_y\to-n_y$ is a rotation. The reflection $\rho\mapsto\bar\rho$ reverses orientation, so by step $\langle1\rangle2$ it is not a push. The pushes form the group $\mathrm{PGL}(2,\mathbb C)=\mathrm{PSL}(2,\mathbb C)$. On the four coordinates $(s,\mathbf v)$ they act as the proper orthochronous Lorentz group (Verstraete, Dehaene and De Moor, Theorem 2; Loustau, Theorem 8.36 and Corollary 9.46).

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
with $t_A(\mathbf r)=\cosh s+r_z\sinh s$. In the chart it is $\zeta\mapsto e^{-s+i\varphi}\zeta$. The pushes that exchange the two poles are those of the antidiagonal matrices.

(c) For $|\mathbf r|<1$ the push by $\sqrt{\rho(\mathbf r)}$ (the positive square root) sends the centre to $\mathbf r$. It fixes the two ends of the diameter through $\mathbf r$ and slides along it (a *boost*).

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

$\sqrt\rho$ has the eigenvectors of $\rho$, which are the ends $\pm\mathbf r/|\mathbf r|$ of the diameter, so both are fixed. With $t=\operatorname{Tr}(\rho\,I/2)=1/2$, $K_{\sqrt\rho}(I/2)=(\rho/2)/(1/2)=\rho$. In the eigenbasis of $\rho$, the push is the diagonal case of (b) with $\varphi=0$ and $\tanh s=|\mathbf r|$.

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
The optimal laws for $A\cdot f$ at $\mathbf r$ are obtained from those for $f$ at $K_A(\mathbf r)$ in two moves. Each atom $Q$ goes to $K_{A^{-1}}(Q)$, and its mass is multiplied by $t_{A^{-1}}(Q)/t_{A^{-1}}(K_A(\mathbf r))$. The planes under the cost move with them: the plane $\operatorname{Tr}(H\,\cdot)$ under $f$ becomes the plane $\operatorname{Tr}(A^\dagger HA\,\cdot)$ under $A\cdot f$, with the contact points carried by $K_{A^{-1}}$.

:::

::: proof

::: {.step #p4-s1}

Unnormalised lists are laws with their masses attached.

::: pf

A list $\phi_k$ with $\sum_k|\phi_k\rangle\langle\phi_k|=\omega$ is the same as a law with masses $p_k=\|\phi_k\|^2/\operatorname{Tr}\omega$ on the rays $P_{\phi_k}$, with mean $\omega/\operatorname{Tr}\omega$. Its price is $\sum_kg(\phi_k)=\operatorname{Tr}\omega\sum_kp_kf(P_{\phi_k})$. Finite laws reach the roof and attain it, on at most five rays ([qb-setup]{.node}, Statement 1; [rf-duality]{.node}, Statement 1(a) and (c)). This gives the first identity, with the minimum attained.

:::
:::

::: {.step #p4-s2}

$A$ carries lists to lists.

::: pf

If $\sum_k|\phi_k\rangle\langle\phi_k|=\omega$, then $\sum_k|A\phi_k\rangle\langle A\phi_k|=A\omega A^\dagger$, at price $\sum_kg(A\phi_k)$. The same holds with $A^{-1}$ in the other direction. So the two minima are equal, and the minimising lists correspond, $\phi_k\leftrightarrow A\phi_k$.

:::
:::

::: {.step .qed}

::: pf

Apply step $\langle1\rangle1$ on both sides at $\omega=\rho$. On the left $g\circ A$ is the extension of $A\cdot f$, and on the right $\operatorname{Tr}(A\rho A^\dagger)=t_A(\rho)$. Reading the minimising list $A^{-1}\chi_k$ for $\rho$ as a law gives the stated masses. Indeed, $\|A^{-1}\chi\|^2=t_{A^{-1}}(Q)\|\chi\|^2$ for $\chi$ on the ray $Q$, and the masses of the law of $K_A(\rho)$ are $\|\chi_k\|^2/t_A(\rho)$. Finally, $t_{A^{-1}}(K_A(\rho))=1/t_A(\rho)$. For the planes, if $\operatorname{Tr}(HP)\le f(P)$ on the sphere, then $\langle\psi|A^\dagger HA|\psi\rangle\le g(A\psi)$ for every $\psi$, with equality exactly where the old plane touched at $K_A(P_\psi)$.

:::
:::
:::

This is the rebit paper's Proposition 19 with complex $A$ and $A^\dagger$ in place of $A^{\mathsf T}$. The boxed form needs no weights: the minimising lists simply move by $A$. Multiplying $A$ by $\lambda$ multiplies the cost and the roof by $|\lambda|^2$ but gives the same push.

::: {.statement title="5. Costs that a push only rescales"}

Under [H1]{.usehyp} and [H2]{.usehyp}, suppose that for some constant $\kappa>0$
$$
g(A\psi)=\kappa\,g(\psi)\qquad\text{for every }\psi .
$$
Then $A\cdot f=\kappa f$, and at every point of the closed ball
$$
\boxed{R_f\big(K_A(\mathbf r)\big)=\frac{\kappa\,R_f(\mathbf r)}{t_A(\mathbf r)}.}
$$
$K_A$ carries the optimal laws at $\mathbf r$ onto the optimal laws at $K_A(\mathbf r)$, with each mass multiplied by $t_A(P)/t_A(\mathbf r)$. An atom of cost $f(P)$ goes to an atom of cost $\kappa f(P)/t_A(P)$. So an optimal law whose atoms all cost the same is carried to one with the same property exactly when $t_A$ takes one value on its atoms of nonzero cost.

:::

::: proof

::: {.step .qed}

::: pf

For unit $\psi$, $(A\cdot f)(P_\psi)=g(A\psi)=\kappa f(P_\psi)$. Statement 4 gives $\kappa R_f(\mathbf r)=t_A(\mathbf r)R_f(K_A(\mathbf r))$ and the correspondence of optimal laws. The atom cost is $f(K_A(P))=(A\cdot f)(P)/t_A(P)=\kappa f(P)/t_A(P)$.

:::
:::
:::

**Concurrence has the right degree.** For two qubits put $g(\psi)=|\psi^{\mathsf T}(Y\otimes Y)\psi|$. Then $g(\lambda\psi)=|\lambda|^2g(\psi)$, and $g=c$ on unit vectors ([qb-setup]{.node}, Statement 4(c)). For $2\times2$ matrices $A^{\mathsf T}YA=(\det A)\,Y$, so $(A\otimes B)^{\mathsf T}(Y\otimes Y)(A\otimes B)=\det A\det B\,(Y\otimes Y)$. Hence $g((A\otimes B)\psi)=|\det A\det B|\,g(\psi)$, the hypothesis of Statement 5 with $\kappa=|\det A\det B|$ (Verstraete, Dehaene and De Moor, the line before Eq. (2)). The entanglement entropy is different. Its extension of degree two, $\|\psi\|^2S(\psi)$, is not rescaled by a constant under a local filter. For two qubits its roof is a fixed function of the concurrence roof (Wootters, Eq. (9) of `refs/wootters-1998-formation-quant-ph-9709029`; [qb-formation]{.node}). By the last sentence of Statement 5, the equal-cost chords that formation needs survive a push exactly when $t_A$ is constant along them.

## Local filters on a rank-two support

::: {.hyp #H3}

Two qubits, $\mathcal H=\mathbb C^2\otimes\mathbb C^2$. Let $V$ be a plane with logical basis $U$ and form $q_V$, as in [qb-setup]{.node}, [H2]{.usehyp} and Statement 4(c). Let $K=A\otimes B$ with $A,B$ invertible, let $V'=KV$, and let $U'$ be a logical basis of $V'$. The *logical matrix* of the filter is $L=U'^\dagger KU$, an invertible $2\times2$ matrix. For a state $\rho$ supported in $V$, $K_*\rho=K\rho K^\dagger/\operatorname{Tr}(K^\dagger K\rho)$.

:::

::: {.statement title="6. A local filter is a push between two spheres"}

Under [H3]{.usehyp}:

(a) For every state $\rho$ supported in $V$, $\mathbf r_{U'}(K_*\rho)=K_L(\mathbf r_U(\rho))$ and $\operatorname{Tr}(K^\dagger K\rho)=t_L(\mathbf r_U(\rho))$. Moreover $q_{V'}(L\alpha)=\det A\det B\;q_V(\alpha)$, so the push carries the product points of $V$ onto those of $V'$, with multiplicity.

(b) The concurrence roof obeys
$$
C(K_*\rho)=\frac{|\det A\det B|}{\operatorname{Tr}(K^\dagger K\rho)}\,C(\rho).
$$

(c) Suppose $V$ and $V'$ each have exactly two product points. A logical matrix $L$ (any invertible $2\times2$ matrix) multiplies concurrence by a constant, $|q_{V'}(L\alpha)|=\kappa|q_V(\alpha)|$, exactly when its push carries the two product points of $V$ onto the two of $V'$. Every such $L$ is the logical matrix of a local filter $A\otimes B$ that maps $V$ onto $V'$.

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

For $\psi=\alpha|00\rangle+\beta|11\rangle$, $c=2|\alpha\beta|$, and $n_x+in_y=2\bar\alpha\beta$. So $c=\sqrt{n_x^2+n_y^2}$, the distance from the $z$ axis. This function is convex on the ball and equals $c$ on the sphere, so Jensen's inequality bounds every preparation below by $\sqrt{r_x^2+r_y^2}$. The chord through $\mathbf r$ parallel to the $z$ axis has both ends at that distance from the axis, so it attains the bound. At a point of the sphere the chord is the point itself.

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

The canonical roof is Uhlmann's explicit two-dimensional formula, Eq. (10), $C_\Theta=\sqrt{x_1^2+x_2^2}$, for the conjugation that reflects the third axis. On span$\{|00\rangle,|11\rangle\}$ that conjugation is complex conjugation followed by logical $X$. A logical Hadamard is a push that rescales nothing. It sends the north pole $|00\rangle$, of concurrence zero, to the equator point $(|00\rangle+|11\rangle)/\sqrt2$, of concurrence one.

## On the circle

The rebit is the disc $n_y=0$, a flat slice of the ball and a hyperbolic plane inside hyperbolic space.

- [rb-symplectic]{.node}, Statement 2, is Statement 2 restricted to the slice. **A push maps the rebit disc onto itself exactly when $A$ is a complex multiple of a real matrix.** If $A$ is real, it sends real rays to real rays. Conversely, if real rays go to real rays, write $A|0\rangle=\lambda_0u_0$, $A|1\rangle=\lambda_1u_1$ and $A(|0\rangle+|1\rangle)=\lambda_2u_2$ with real unit $u_i$. Then $u_2$ has real coordinates $(c_0,c_1)$ in the real basis $u_0,u_1$, so $\lambda_0=\lambda_2c_0$, $\lambda_1=\lambda_2c_1$, and $A=\lambda_2\,(c_0u_0\ \ c_1u_1)$. The rebit's group $\mathrm{PGL}(2,\mathbb R)$ is therefore the part of $\mathrm{PSL}(2,\mathbb C)$ that keeps the disc. A real matrix with negative determinant reflects the disc, and in the ball it is a turn that swaps the two sides $n_y>0$ and $n_y<0$.
- [rb-symplectic]{.node}, Statement 3 (the boost seen from the rim, $w\mapsto(w+a)/(1+\bar aw)$), is Statement 3(c) for real $\mathbf r$, read in the rim coordinate $w=e^{i\theta}$ rather than in the chart $\zeta$. On the circle $\zeta=\tan(\theta/2)$ is real.
- [rb-symplectic]{.node}, Statement 4, is Statement 4 for real $A$, where $A^\dagger=A^{\mathsf T}$.
- [rb-symplectic]{.node}, Statement 6, is Statement 7 at $y=0$. On real rays $c=|x|$, the rebit roof is $|x|$, and $2|\operatorname{Tr}(A^{\mathsf T}|0\rangle\langle1|A\rho)|=|y_{A^{\mathsf T}XA}(\rho)|$ for real symmetric $\rho$. The rescaling matrices are the real diagonal and antidiagonal ones. The sphere adds the turns about the $z$ axis, which move the rebit disc and keep $c$.
- [rb-symplectic]{.node}, Statement 1, says the circle has no area form. The sphere has one, but pushes do not keep it. A slide along the $z$ axis moves the equator, which bounds half the area, to the latitude $n_z=\tanh s$. Rotations keep it. What the area gives is for [qb-symplectic]{.node}.
- [rb-symplectic]{.node}, Statements 5, 7 and 8 (ratio roofs, boosted polygons, rational costs), are not lifted here.

## Prior work

Verstraete, Dehaene and De Moor (local copy `refs/verstraete-2001-local-filtering-quant-ph-0011111`) prove the concurrence law, Eq. (2) (their Theorem 1), from $(A\otimes B)^{\mathsf T}(\sigma_y\otimes\sigma_y)(A\otimes B)=\det A\det B\,\sigma_y\otimes\sigma_y$. In Theorem 2 they show that a local filter acts on the real $4\times4$ matrix of a two-qubit state by proper orthochronous Lorentz transformations, with $A/\sqrt{\det A}$ as the spinor. Statement 2 is the one-qubit, one-sided version of that picture. Uhlmann (local copy `refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060`) writes the roof over unnormalised decompositions, Eq. (11), notes its homogeneity, Eq. (14), and gives the two-dimensional formula, Eq. (10). The boxed form of Statement 4 is his setting combined with a filter. The hyperbolic facts are textbook (Loustau, as cited in Statement 2). What is added here is the following. Statement 4 holds for every continuous cost on the ball, together with its optimal laws and planes (as in [rb-symplectic]{.node}, Statement 4, on the disc). The hypothesis of Statement 5 is stated exactly. Statement 6(c) describes which pushes rescale concurrence and realises each one as a local filter. All of this is drawn in one ball. We have not found Statement 6(c) in the papers read. It is elementary, and we do not claim it as new.

::: check

**Numerical check.** The script `runs/qubit/qb-symmetry/check.py` (seed 77141) writes `runs/qubit/qb-symmetry/check.json`. The code is `src/qubit/symmetry/ball.py`, and its quick tests are `test/qubit/symmetry/test_ball.py` (domain refusals included). For 60 random complex $A$, Statements 1–2 hold to $3.8\times10^{-15}$ (chords, composition, inverse, multiples), to $1.3\times10^{-13}$ (the Möbius chart) and to a relative $6.0\times10^{-14}$ (the distance). The least Jacobian determinant seen was positive, $5.0\times10^{-5}$. Statement 3 holds to $9.9\times10^{-14}$ on 40 cases. Multiples of real matrices keep the disc to $7.9\times10^{-16}$, while 40 generic complex $A$ lift the image circle at least $0.29$ off it.

Statement 4 was tested on 24 random quadratic costs $f$, 3 of them at pure states, with $R_f$ from [rb-beyond]{.node}, Statement 1. The pulled-back law has mean $\mathbf r$ to $3.8\times10^{-15}$ and price $t_A(\mathbf r)R_f(K_A(\mathbf r))$ to $5.7\times10^{-14}$. A linear programme over 3000 Fibonacci points plus those atoms found no cheaper law: its value minus the formula lies in $[-4.5\times10^{-12},\,1.9\times10^{-13}]$. Without the atoms the grid value exceeds the formula by between $2.5\times10^{-4}$ and $1.1\times10^{-2}$, never less.

Statements 6–7 were tested on 40 random planes and filters, with concurrence from Wootters' formula (Eq. (10) of `refs/wootters-1998-formation-quant-ph-9709029`), which shares no code with the push. Eq. (2) and part (a) hold to $1.7\times10^{-8}$. The square roots of nearly zero eigenvalues limit this accuracy. The rescaling of $q_V$ holds to $1.4\times10^{-14}$, and roots go to product rays exactly. The canonical roof matches to $1.7\times10^{-15}$, and the general formula through the poles to $2.0\times10^{-8}$. For 10 random logical $L$ the transformed canonical roof matches a linear programme with its atoms to $4.1\times10^{-12}$. Without the atoms the grid lies above it by at most $7.3\times10^{-5}$. On 500 points the ratio $(L\cdot c)/c$ is constant and equal to $|\det L|$ for a diagonal and an antidiagonal $L$, and ranges from $0.044$ to $15.8$ for the Hadamard. These are floating-point results.

:::

## Not claimed

Whether every push fixing the single product point of a plane with a double root comes from a local filter is not settled here. It does for span$\{|00\rangle,(|01\rangle+|10\rangle)/\sqrt2\}$, where upper triangular $A,B$ with $a_{11}b_{22}=a_{22}b_{11}$ give every upper triangular logical matrix. Nothing here concerns supports of dimension three or more, or systems larger than two qubits, except through [qb-setup]{.node}, Statement 3.

## Is this the natural form?

The boxed identity of Statement 4 is the whole node. Write a preparation as a list of unnormalised vectors that add up to the state, and write the cost with degree two in the amplitudes. A matrix then acts on the list one vector at a time, and the roof is carried along with nothing to correct. The trace factor $t_A$, the moving weights and the push itself only appear when one insists on normalised states in a fixed ball. The circle node reached the same conclusion: keep the mass attached to the ray. A more invariant statement would treat the positive cone with its Lorentz motions as the basic object and the ball as one slice of it. We keep the ball, because that is where the pictures are drawn.

## Proposed dictionary entries

**Push** $K_A(\rho)=A\rho A^\dagger/t_A(\rho)$ and **trace factor** $t_A(\rho)=\operatorname{Tr}(A^\dagger A\rho)$ for an invertible complex $2\times2$ matrix (extending the real $K_A,t_A$ of [rb-symplectic]{.node}). **Transformed cost** $(A\cdot f)(P)=t_A(P)f(K_A(P))$. **Degree-two extension** $g(\psi)=\|\psi\|^2f(P_\psi)$. **Chart** $\zeta=\psi_1/\psi_0=(n_x+in_y)/(1+n_z)$. **Hyperbolic distance** $\cosh d$ as in Statement 2. **Logical matrix** $L=U'^\dagger(A\otimes B)U$ of a local filter between two supports.
