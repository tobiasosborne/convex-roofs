---
id: "bk-rstates"
title: "As many pure states as the rank"
status: "draft"
depends: "The dictionary, Preparations. [bk-twocosts]{.node} for comparison only. Input for Statement 4: Blagojević and Ziegler, arXiv:1202.5504v3, Theorem 1.2."
source: "nodes/bk-rstates.md"
---

**Draft of 2026-12-22. No reviewer has read it.** The proofs are written out in full, except that Statement 4 uses a printed theorem as an input, and that standard facts on degrees, cells and general position are used by name.

Let $\rho$ be a state of rank $r$, and let two continuous functions on pure states be given. This node asks for a mixture of *exactly $r$* pure states on which both functions are constant. Much is known. For $r$ prime the answer is yes by N. Kumar and M. M. Wolf, arXiv:2607.23066 (2026), Theorem 1, which rests on a computation of S. Basu and B. Kundu, arXiv:2207.13302. Hence fewer than $2r$ states are enough for every rank. For one continuous function $r$ states are enough for every $r$, by H. Yamabe and Z. Yujobo (1950). What we did not find in print is this:

- One mean value and one continuous function: $r$ states are enough for every $r$ (Statement 3a). Equal weights and one continuous function: every number $N\ge r$ of states is possible (Statement 3b). Kumar and Wolf have 3b for $N$ prime and say that they do not know whether this restriction is needed. It is not.
- Two continuous functions: $r$ states are enough when $r$ is a power of a prime, such as $4,8,9$ (Statement 4). For every rank the least prime power that is at least $r$ is enough (Statement 5).

**Open:** two arbitrary continuous functions with exactly $r$ states when $r$ is not a prime power. The first case is $r=6$, where seven states are enough.

## Bases instead of preparations

$P(\mathbb C^N)$ is the set of pure states of $\mathbb C^N$. By a *basis* $e=(e_1,\dots,e_N)$ we mean an orthonormal basis of $\mathbb C^N$ in which each $e_i$ matters only up to a phase. The bases form a compact manifold $\mathrm{Fl}_N$ (a flag manifold in the literature). A permutation of the labels acts on it.

::: {.statement title="1. Bases and preparations"}

Let $\rho$ be a state on $\mathbb C^n$ and $V:\mathbb C^N\to\mathbb C^n$ a linear map with $\rho=VV^*$. For every basis $e$ of $\mathbb C^N$ the pure states of the nonzero vectors $Ve_i$, with weights $|Ve_i|^2$, are a preparation of $\rho$. If $N$ is the rank of $\rho$, every preparation with $N$ members arises in this way.

:::

::: proof

::: {.step #s1}

$\sum_iVe_i(Ve_i)^*=V\bigl(\sum_ie_ie_i^*\bigr)V^*=VV^*=\rho$. This is the first claim.

:::

::: {.step .qed}

Let $N$ be the rank. Then $V$ is injective, with range the support of $\rho$. Let $(p_i,\psi_i)$ be a preparation with $N$ members. Each $\sqrt{p_i}\psi_i$ lies in the support, so it is $Ve_i$ for one vector $e_i$. From $V\sum_ie_ie_i^*V^*=VV^*$ we get $\sum_ie_ie_i^*=1$. $N$ vectors of $\mathbb C^N$ with this property are orthonormal.

:::
:::

## One matrix and one function, in every dimension

::: {.statement title="2. A balanced basis"}

Let $N\ge1$, let $M$ be a Hermitian $N\times N$ matrix and $G:P(\mathbb C^N)\to\mathbb R$ continuous. There is a basis $e$ with $\langle e_i|M|e_i\rangle=\frac1N\operatorname{tr}M$ for every $i$ and $G(e_1)=\dots=G(e_N)$.

:::

The proof goes over the prime factors of $N$. This method is due to A. Akopyan, S. Avvakumov and R. Karasev, arXiv:1804.03057, who use it to cut a convex set in the plane into $m$ convex parts of equal area and equal perimeter, for every $m$. The step for one prime is the following lemma. Shifts act by $(\tau e)_i=e_{i+1}$ on bases and by $(\tau x)_i=x_{i+1}$ on $\mathbb R^p$ and $\mathbb C^p$, with indices modulo $p$. $W\subset\mathbb R^p$ is the space of vectors with sum zero.

::: {.statement title="Lemma for a prime"}

Let $p$ be a prime and let $\Phi=(u,v):\mathrm{Fl}_p\times[0,1]\to W\oplus\mathbb R^p$ be continuous with $\Phi(\tau e,t)=\tau\Phi(e,t)$. Assume that all components of $v(e,0)$ are negative and all components of $v(e,1)$ are positive, for every $e$. Then $\Phi$ has a zero.

:::

::: {.proof title="Proof of the lemma"}

The idea: there is a sphere $S$ on which the shift acts and which maps into the set of bases. A map without zeros would give a map from a sphere to a sphere whose degree is $1$ modulo $p$, by symmetry, and $0$, because it passes through $\mathrm{Fl}_p$, which has cells of even dimension only. For $p=2$ and without $u$ and $t$ this is the usual proof of the theorem of Borsuk and Ulam for a map $S^2\to\mathbb R^2$.

Let $V=\{z\in\mathbb C^p:\sum_iz_i=0\}$, with the shift $\tau$. It has complex dimension $p-1$, and $\tau$ has the eigenvalues $\omega^j$, $j=1,\dots,p-1$, $\omega=e^{2\pi i/p}$. If $\tau^kz=z$ with $0<k<p$, then $\tau z=z$, since $p$ is prime, so $z$ has equal components and is $0$. So the group $\{1,\tau,\dots,\tau^{p-1}\}$ acts freely on the unit sphere $S$ of $V$. The dimension of $S$ is $2p-3$. *Equivariant* means: commuting with the shifts.

::: {.step #p2-s1}

There is a continuous map $q:S\to\mathrm{Fl}_p$ with $q(\tau z)=\tau q(z)$.

::: pf

::: {.step #p2-s1-1}

Let $\Lambda^+$ and $\Lambda^-$ be the spaces of even and odd particle number in the Fock space of fermions with one-particle space $V$. For $z\in S$ let $c(z)=a^*(z)+a(z)$. Then $c(z):\Lambda^-\to\Lambda^+$ is unitary, depends smoothly on $z$, and $c(\tau z)=\tau c(z)\tau^{-1}$, where $\tau$ acts on every particle.

::: pf

The anticommutation relations give $c(z)^2=|z|^2=1$, and $c(z)$ is Hermitian and changes the parity.

:::
:::

::: {.step #p2-s1-2}

Write $\mathbb C^p_0$ for $\mathbb C^p$ on which $\tau$ acts as the identity, and $\mathbb C^p$ for the same space with the shift. There is a unitary $T:\mathbb C^p\oplus\Lambda^+\to\mathbb C^p_0\oplus\Lambda^-$ with $T\tau=\tau T$.

::: pf

The trace of $\tau^k$ on $\Lambda^+$ minus that on $\Lambda^-$ is $\det(1-\tau^k|_V)=\prod_{j=1}^{p-1}(1-\omega^{jk})$. For $k=0$ this is $0$. For $0<k<p$ it is $\prod_{j=1}^{p-1}(1-\omega^j)=p$, the value of $1+x+\dots+x^{p-1}$ at $x=1$. The trace of $\tau^k$ on $\mathbb C^p$ is $p$ for $k=0$ and $0$ otherwise. On $\mathbb C^p_0$ it is $p$. So the traces of $\tau^k$ on the two sides agree for all $k$. The multiplicities of the eigenvalues of $\tau$ are the Fourier coefficients of these traces, so they agree too.

:::
:::

::: {.step #p2-s1-3}

$B(z)=T(1\oplus c(z)):\mathbb C^p\oplus\Lambda^-\to\mathbb C^p_0\oplus\Lambda^-$ is unitary, smooth in $z\in S$, and $B(\tau z)=\tau B(z)\tau^{-1}$. The summand $\Lambda^-$ can be removed: there is a family with the same three properties from $\mathbb C^p$ to $\mathbb C^p_0$.

::: pf

$\Lambda^-$ is a sum of one-dimensional spaces on which $\tau$ is a phase. We remove one after the other. Let $B(z):X\oplus\mathbb Cl\to Y\oplus\mathbb Cl$ be such a family, $l$ a unit vector with $\tau l=\chi l$, and $\dim Y\ge p$. Call a smooth map $s$ from $S$ to the nonzero vectors of $Y\oplus\mathbb Cl$ a *field* if $s(\tau z)=\chi^{-1}\tau s(z)$. The constant $l$ is a field, and so is $s(z)=B(z)l$.

*There is a path of fields from $s$ to $l$.* Choose maps $k_1,\dots,k_m$ with the symmetry of a field such that $k_1(z),\dots,k_m(z)$ span $Y\oplus\mathbb Cl$ at every $z$. (Take bump functions with small support times constant vectors and add up their shifted copies. This is possible as the group acts freely.) For $a\in\mathbb C^m$ put $s_t=(1-t)s+tl+t(1-t)\sum_ia_ik_i$. At $t=0$ and $t=1$ it has no zeros. The set of all $(z,t,a)$ with $0<t<1$ and $s_t(z)=0$ has real dimension $2m+(2p-2)-2(\dim Y+1)<2m$, since the $k_i(z)$ span. So for almost every $a$ there are no zeros.

*Transport.* Normalise the path, $|s_t(z)|=1$. For unit vectors $a,b$ with $\langle a,b\rangle\ne0$ the operator $K=|b\rangle\langle a|+(1-|b\rangle\langle b|)(1-|a\rangle\langle a|)$ is invertible: if $Kx=0$, then $\langle a,x\rangle=0$ and $x$ is a multiple of $b$, so $x=0$. $K$ maps $a$ to $b$ and the complement of $a$ to that of $b$, and so does the unitary $R(a,b)=K(K^*K)^{-1/2}$. It is smooth in $a,b$, unchanged if both are multiplied by the same phase, and $R(\tau a,\tau b)=\tau R(a,b)\tau^{-1}$. Cut $[0,1]$ into short intervals, on each of which $s_t$ moves by less than $1$ for all $z$. The product of the operators $R(s_{t_i}(z),s_{t_{i+1}}(z))$ is a unitary $R(z)$ with $R(z)s(z)=l$ and $R(\tau z)=\tau R(z)\tau^{-1}$. Then $R(z)B(z)$ maps $l$ to $l$, hence $X$ to $Y$. Its restriction to $X$ is the new family.

:::
:::

::: {.step .qed}

Let $B_0(z):\mathbb C^p\to\mathbb C^p_0$ be the family of @p2-s1-3, $B_0(\tau z)=B_0(z)\tau^{-1}$. Let $\varepsilon_1,\dots,\varepsilon_p$ be the standard basis of $\mathbb C^p$, for which $\tau^{-1}\varepsilon_i=\varepsilon_{i+1}$. Put $q(z)_i=B_0(z)\varepsilon_i$. Then $q(\tau z)_i=B_0(z)\varepsilon_{i+1}=q(z)_{i+1}$.

:::

:::
:::

::: {.step #p2-s2}

Suppose that $\Phi$ has no zero. Let $\bar v$ be the mean of the components of $v$, the *height*. Identify $W\oplus\mathbb R^p$ with $V\oplus\mathbb R$ by $(u,v)\mapsto(u+i(v-\bar v),\bar v)$. Let $C=\{(z,t):z\in V,|z|\le1,0\le t\le1\}$. Its boundary $\partial C$ is a sphere of dimension $2p-2$. Define $\Psi:\partial C\to(V\oplus\mathbb R)\setminus\{0\}$ by
$$
\Psi(z,t)=\Phi(q(z),t)\ \ (|z|=1),\qquad \Psi(sz,t)=s\,\Phi(q(z),t)+(1-s)(0,2t-1)\ \ (|z|=1,\ 0\le s\le1,\ t\in\{0,1\}).
$$
$\Psi$ is continuous and equivariant, and it has no zeros.

::: pf

At $t=0$ all heights are negative and at $t=1$ all are positive, so $\Psi\ne0$ there.

:::
:::

::: {.step #p2-s3}

The degree of $\Psi$ is $1$ modulo $p$. (The *degree* of a map $\partial C\to(V\oplus\mathbb R)\setminus\{0\}$ is the number of points that it sends to a given ray from $0$, counted with signs, after a small change that makes the count finite. It does not depend on the ray and does not change under deformations.)

::: pf

The map $J(z,t)=(z,2t-1)$ meets every ray once and has degree $1$. Consider $Q(x,s)=(1-s)J(x)+s\Psi(x)$ on $\partial C\times[0,1]$. At $t=0$ and at $t=1$ the heights of $J$ and $\Psi$ have the same sign, so all zeros of $Q$ have $|z|=1$, $0<t<1$, $0<s<1$. There the group acts freely. Domain and target have the same dimension $2p-1$. By a small equivariant change near the zeros, $Q$ gets finitely many zeros, all nondegenerate. The difference of the degrees of $\Psi$ and $J$ is the number of zeros counted with signs. The shift acts on $V$ by a complex linear map, so it preserves the orientations of domain and target. Hence the $p$ zeros in one orbit have the same sign, and the difference is a multiple of $p$.

:::
:::

::: {.step #p2-s4}

The degree of $\Psi$ is $0$.

::: pf

The manifold $\mathrm{Fl}_p$ is made of finitely many cells, all of even dimension. (A basis is the same as an increasing chain of subspaces. Sort the chains by the positions of the pivots in Gauss elimination. Each class is a complex vector space. These are the Schubert cells.) The sphere $S$ has dimension $2p-3$. So $q$ can be deformed to a map $q'$ into the union $K$ of the cells of dimension at most $2p-4$. During the deformation $\Phi(q_s(z),t)$ has no zero, and its heights at $t=0,1$ keep their signs. So the formula of @p2-s2 with $q_s$ in place of $q$ deforms $\Psi$ to $\Psi'$ without zeros, and the degree stays the same. The rays that $\Psi'$ meets are those through $\Phi(K\times[0,1])$ and those from $t=0$ and $t=1$. The second kind has $|\text{height}|/|\text{vector}|\ge\eta$ for some $\eta>0$. The set $K\times[0,1]$ has dimension at most $2p-3$. After a small change of $\Phi$ on it, the rays it meets form a set without interior in the sphere of rays, whose dimension is $2p-2$. So some ray is not met at all, and the degree is $0$.

:::
:::

::: {.step .qed}

@p2-s3 and @p2-s4 contradict each other.

:::
:::

::: {.proof title="Proof of Statement 2"}

::: {.step #p3-s1}

Setting. Rescale $G$ so that $-1<G<1$. Let $\mathrm{Gr}_s$ be the manifold of $s$-dimensional subspaces of $\mathbb C^N$, and $\operatorname{tr}(M|U)$ the trace of $M$ compressed to $U$. We claim for $s=1$ and then for more and more $s$:

$(E_s)$ There is a continuous $\varphi_s:\mathrm{Gr}_s\times[-1,1]\to\mathbb R$ with $\varphi_s(U,-1)<0<\varphi_s(U,1)$ for all $U$, such that $\varphi_s(U,c)=0$ implies that $U$ has an orthonormal basis $e_1,\dots,e_s$ with $\langle e_i|M|e_i\rangle=\frac1s\operatorname{tr}(M|U)$ and $G(e_i)=c$ for all $i$.

For $s=1$ take $\varphi_1(U,c)=c-G(U)$.

:::

::: {.step #p3-s2}

If $(E_m)$ holds, $p$ is prime and $pm\le N$, then $(E_{pm})$ holds.

::: pf

Let $\Gamma\subset\mathrm{Gr}_{pm}\times[-1,1]$ be the set of all $(U,c)$ such that $U$ is an orthogonal sum $U_1\oplus\dots\oplus U_p$ of $m$-dimensional spaces with equal $\operatorname{tr}(M|U_i)$ and $\varphi_m(U_i,c)=0$ for all $i$. By compactness $\Gamma$ is closed. It contains no point with $c=\pm1$.

::: {.step #p3-s2-1}

If $(U,c)\in\Gamma$, then $U$ has a basis as required in $(E_{pm})$.

::: pf

$\operatorname{tr}(M|U_i)=\frac1p\operatorname{tr}(M|U)$. Take the basis of each $U_i$ given by $(E_m)$. Its members have $\langle M\rangle=\frac1{pm}\operatorname{tr}(M|U)$ and $G=c$.

:::
:::

::: {.step #p3-s2-2}

Every path $(U_t,c_t)$, $0\le t\le1$, in $\mathrm{Gr}_{pm}\times[-1,1]$ with $c_0=-1$ and $c_1=1$ meets $\Gamma$.

::: pf

There are isometries $j_t:\mathbb C^p\otimes\mathbb C^m\to\mathbb C^N$ with range $U_t$ that depend continuously on $t$. (Cut the path into short pieces and use the unitary parts of the projections from one space to the next.) For a basis $e$ of $\mathbb C^p$ let $U_i(e,t)=j_t(e_i\otimes\mathbb C^m)$. It depends on $e_i$ up to a phase only. These spaces are an orthogonal decomposition of $U_t$. Let $u_i(e,t)=\operatorname{tr}(M|U_i(e,t))-\frac1p\operatorname{tr}(M|U_t)$ and $v_i(e,t)=\varphi_m(U_i(e,t),c_t)$. The map $\Phi=(u,v)$ satisfies the hypotheses of the lemma for the prime $p$. At a zero, $(U_t,c_t)\in\Gamma$.

:::
:::

::: {.step .qed}

By @p3-s2-2 for a path with constant $U$, $\Gamma$ is not empty. Let $O_-$ be the union of the path components of the complement of $\Gamma$ that contain a point with $c=-1$, and $O_+$ the rest of the complement. $\mathrm{Gr}_{pm}\times[-1,1]$ is a manifold with boundary, so path components of open sets are open, and $O_-$ and $O_+$ are open. By @p3-s2-2, $O_+$ contains all points with $c=1$. Let $\varphi_{pm}$ be the distance to $\Gamma$ on $O_+$, minus the distance to $\Gamma$ on $O_-$, and $0$ on $\Gamma$. This is continuous and has the required signs, and it vanishes on $\Gamma$ only. Use @p3-s2-1.

:::

:::
:::

::: {.step .qed}

Write $N$ as a product of primes and apply @p3-s2 once for each. This gives $(E_N)$. $\mathrm{Gr}_N$ is the one point $\mathbb C^N$. The function $c\mapsto\varphi_N(\mathbb C^N,c)$ is negative at $-1$ and positive at $1$, so it has a zero.

:::
:::

::: {.statement title="3. Consequences for states"}

Let $\rho$ be a state of rank $r$ and $g$ a continuous real function on the pure states of its support.

(a) For every Hermitian matrix $A$, $\rho$ is a mixture of $r$ pure states $\psi_i$ with $\langle A\rangle_{\psi_i}=\operatorname{tr}\rho A$ and $g(\psi_1)=\dots=g(\psi_r)$.

(b) For every $N\ge r$ there are $N$ pure states $\psi_i$ with $\rho=\frac1N\sum_i\psi_i\psi_i^*$ and $g(\psi_1)=\dots=g(\psi_N)$.

:::

::: proof

::: {.step #p4-s1}

(a) holds.

::: pf

Work on the support, $\mathbb C^r$, where $\rho$ is invertible. Take $V=\rho^{1/2}$, $M=\rho^{1/2}(A-\operatorname{tr}\rho A)\rho^{1/2}$ and $G(e)=g(\rho^{1/2}e/|\rho^{1/2}e|)$. The trace of $M$ is $0$. For the basis of Statement 2, $0=\langle e_i|M|e_i\rangle=|Ve_i|^2(\langle A\rangle_{\psi_i}-\operatorname{tr}\rho A)$ with $\psi_i=Ve_i/|Ve_i|$. Use Statement 1.

:::
:::

::: {.step .qed}

(b) Since $N\ge r$ there is $V:\mathbb C^N\to\mathbb C^n$ with $VV^*=\rho$. Take $M=V^*V$, of trace $1$. On the closed set of all $e\in P(\mathbb C^N)$ with $|Ve|^2\ge\frac1{2N}$ put $G(e)=g(Ve/|Ve|)$, and extend $G$ to a continuous function on $P(\mathbb C^N)$ (Tietze). For the basis of Statement 2, $|Ve_i|^2=\langle e_i|M|e_i\rangle=\frac1N$. So $G(e_i)=g(\psi_i)$ with $\psi_i=Ve_i/|Ve_i|$, and all weights are $\frac1N$. Use Statement 1.

:::
:::

## Two functions, when the rank is a prime power

::: {.statement title="4. Prime powers"}

Let $r\ge2$ be a power of a prime and $g:P(\mathbb C^r)\to\mathbb R^2$ continuous. There is a basis $e$ of $\mathbb C^r$ with $g(e_1)=\dots=g(e_r)$. Consequently every state of rank $r$ is a mixture of $r$ pure states on which two given continuous functions are constant.

:::

The input is a theorem of P. V. M. Blagojević and G. M. Ziegler, arXiv:1202.5504v3, Theorem 1.2. Let $F(\mathbb R^3,r)$ be the space of $r$ labelled distinct points of $\mathbb R^3$, and $W_r\subset\mathbb R^r$ the vectors with sum zero. The theorem for $d=3$: a continuous map from $F(\mathbb R^3,r)$ to the nonzero vectors of $W_r\oplus W_r$ that commutes with all permutations of the labels exists if and only if $r$ is not a prime power. (They write the unit sphere for the nonzero vectors.)

::: {.proof title="Proof of Statement 4"}

::: {.step #p5-s1}

There is a continuous map $f:F(\mathbb R^3,r)\to\mathrm{Fl}_r$ that commutes with all permutations of the labels.

::: pf

The question for such a map is due to M. Berry and J. Robbins and was answered by M. Atiyah. Here is a direct construction. For a unit vector $y\in S^2$ let $\ell_y$ be a linear form on $\mathbb C^2$ that vanishes on the spin state with Bloch vector $y$. It is fixed up to a factor. The products of $r-1$ linear forms lie in the space of homogeneous polynomials of degree $r-1$ in two variables, which has dimension $r$. (These are the states of $r-1$ bosons with two levels.)

*Definition.* Let $x=(x_1,\dots,x_r)$ be distinct points. For $j\ne i$ define a unit vector $t_{ij}$. If $|x_j|\ge|x_i|$, then $x_j\ne0$ and $t_{ij}=x_j/|x_j|$. If $|x_j|<|x_i|$, the ray from $x_i$ through $x_j$ meets the sphere of radius $|x_i|$ in a second point, and $t_{ij}$ is this point divided by $|x_i|$. If $|x_j|\to|x_i|$ from below, the second point tends to $x_j$. So $t_{ij}$ is continuous. Let $p_i=\prod_{j\ne i}\ell_{t_{ij}}$.

*The $p_i$ are linearly independent.* Both sides of the claim do not depend on the labels, so let $|x_1|\le\dots\le|x_r|$. Suppose $\sum_i\lambda_ip_i=0$, not all $\lambda_i$ zero, and let $m$ be the largest index with $\lambda_m\ne0$. Then $m\ge2$, so $x_m\ne0$. Put $y=x_m/|x_m|$ and let $k$ be the number of $j>m$ with $x_j/|x_j|=y$. For $i<m$ we have $t_{im}=y$, and $t_{ij}=x_j/|x_j|$ for $j>m$. So $p_i$ vanishes at $y$ to order at least $k+1$. In $p_m$ the factors with $j>m$ give order $k$. For $j<m$, $t_{mj}\ne y$: if $|x_j|=|x_m|$ because $x_j\ne x_m$, and otherwise because $t_{mj}$ is the second point of the sphere. So $p_m$ vanishes at $y$ to order exactly $k$, and it cannot be a combination of the $p_i$ with $i<m$.

*Orthonormal vectors.* Let $P$ be the invertible matrix with columns $p_i/|p_i|$. The columns of $P(P^*P)^{-1/2}$ are orthonormal. If the columns of $P$ are permuted or multiplied by phases, so are the new ones. This basis is $f(x)$.

:::
:::

::: {.step #p5-s2}

There is a basis on which $g$ is constant.

::: pf

If there is none, then $e\mapsto\bigl(g(e_i)-\frac1r\sum_jg(e_j)\bigr)_i$ is a continuous map from $\mathrm{Fl}_r$ to the nonzero vectors of $W_r\oplus W_r$ that commutes with all permutations. Composed with $f$ it contradicts the theorem of Blagojević and Ziegler.

:::
:::

::: {.step .qed}

Let $\rho$ have rank $r$, and let $F$ be the pair of functions. Apply @p5-s2 to $g(e)=F(\rho^{1/2}e/|\rho^{1/2}e|)$ on the support, and use Statement 1.

:::
:::

For a prime $r$ the lemma for a prime gives Statement 4 without the input: write $g=(g_1,g_2)$, let $c_t$ run from below the least value of $-g_2$ to above the greatest, and take $u_i=g_1(e_i)-\frac1p\sum_jg_1(e_j)$, $v_i=g_2(e_i)+c_t$.

::: {.statement title="5. Every rank"}

Let $\rho$ be a state of rank $r$ and $F$ a continuous map from the pure states of its support to $\mathbb R^2$. Let $q$ be the least prime power with $q\ge r$. Then $\rho$ has a preparation with at most $q$ members on which $F$ is constant. For $r\ge2$, $q<2r$.

:::

::: proof

::: {.step #p6-s1}

Let $r\ge2$ and let $V:\mathbb C^q\to\mathbb C^n$ satisfy $VV^*=\rho$. For $0<\varepsilon<q^{-1/2}$ there is a basis $e^\varepsilon$ of $\mathbb C^q$ and a value $c_\varepsilon$ of $F$ such that $F(Ve^\varepsilon_i/|Ve^\varepsilon_i|)=c_\varepsilon$ for all $i$ with $|Ve^\varepsilon_i|\ge\varepsilon$.

::: pf

On the closed set $\{|Ve|\ge\varepsilon\}$ of $P(\mathbb C^q)$ the function $F(Ve/|Ve|)$ is continuous. Extend it to a continuous map $P(\mathbb C^q)\to\mathbb R^2$ and apply Statement 4. As $\sum_i|Ve_i|^2=1$, at least one $i$ has $|Ve_i|\ge\varepsilon$, so the common value is a value of $F$.

:::
:::

::: {.step .qed}

Let $\varepsilon\to0$ along a sequence for which $e^\varepsilon\to e$ and $c_\varepsilon\to c$. This is possible, since the bases and the values of $F$ form compact sets. If $Ve_i\ne0$, then $|Ve^\varepsilon_i|\ge\varepsilon$ for small $\varepsilon$, so $F(Ve_i/|Ve_i|)=c$. By Statement 1 these vectors give the preparation. By Bertrand's postulate there is a prime $p$ with $r\le p<2r$. For $r=1$ the state is pure.

:::
:::

## What is open

*Two arbitrary continuous functions, exactly $r$ states, $r=6,10,12,14,15,\dots$.* Equivalently: does every continuous $g:P(\mathbb C^6)\to\mathbb R^2$ take one value on some basis? We have neither a proof nor a counterexample. For $r=6$ Statement 5 gives $7$ states, as does the theorem of Kumar and Wolf. What we can say:

- The proof of Statement 4 does not extend. By the same theorem of Blagojević and Ziegler a map from $F(\mathbb R^3,6)$ to the nonzero vectors of $W_6\oplus W_6$ that commutes with permutations exists. Whether one exists on $\mathrm{Fl}_6$ we do not know. Even if it does, it need not come from a function $g$.
- The proof of Statement 2 does not extend. It uses that one function has values on a line, where a closed set can separate below from above. Akopyan, Avvakumov and Karasev describe this difficulty for two functions in their Section 8.
- Some functions are never counterexamples: two mean values ([bk-twocosts]{.node}, Statement 3), one mean value and one function (Statement 3a), and pairs that are both unchanged under a group of unitaries which has a basis as an orbit, for instance all diagonal unitaries, which carry the Fourier vector $(1,\dots,1)/\sqrt r$ to a basis.
- For random polynomials $g$ a basis with equal values was found at once: 12 of 12 for each $r=2,\dots,7$ (numerical, `scratch/bk-costs/bases_r.py`, not kept as a test). This is weak evidence, since a generic $g$ has a set of solutions of dimension $r(r-1)-2(r-1)$, which is $20$ for $r=6$.

*Quaternions.* A basis of $\mathbb C^r$ is a basis of $\mathbb H^r$. In a basis in which $\rho$ is diagonal, $\rho^{1/2}$ maps $\mathbb C^r$ to itself. So for quaternionic states too, two functions can be made constant with $r$ states if $r$ is a prime power. For three and four functions and $r\ge3$ we know nothing about $r$ states.

## What it says on the circle

The pure states of a rebit are the points $\theta$ of a circle, and a basis of $\mathbb R^2$ is a pair of opposite points. Statement 2 with $M=0$ reads: some diameter has the same value of $G$ at both ends. This is the intermediate value theorem. The map $e\mapsto\rho^{1/2}e/|\rho^{1/2}e|$ of the circle to itself carries the diameters to the chords through $\rho$ (Statement 1 for $r=2$). So some chord through $\rho$ has equal $g$ at both ends.

For a qubit $\mathrm{Fl}_2$ is the Bloch sphere, with the exchange of $e_1$ and $e_2$ as the antipodal map. The sphere $S$ of the lemma is a circle on which $\tau z=-z$, and $q$ maps it to a great circle. The condition $\langle M\rangle=\frac12\operatorname{tr}M$ also cuts out a great circle, unless $M$ is a multiple of the identity. On it some pair of opposite points has equal $G$. That is Statement 2 for $N=2$. Statement 4 for $r=2$ is the theorem of Borsuk and Ulam.

## Two examples

Computed with `src/bk-rstates/bases.py`, output in `runs/bk-rstates/examples.json` (numerical, residuals below $10^{-10}$). A random state of two qubits with rank 4 and a random energy: four pure states with equal energy and equal entanglement. Four pure states with equal weights and equal entanglement. Four with equal entanglement and equal variance of the energy, which is the case $r=4$ of Statement 4, not covered by the case of primes. The same three for a random state of a qubit and a qutrit with rank 6. The third of these is not covered by any statement here.

## Is this the natural form?

Statement 2 is: it is about bases of $\mathbb C^N$, has no exception, and contains the theorem of Yamabe and Yujobo for complex bases ($M=0$) and the fact that a Hermitian matrix of trace zero has zero diagonal in some basis ($G$ constant). Statement 4 should hold for every $r$ or fail for a reason that can be named, and we have neither. The proof of the lemma could be shorter if one had a formula for the map $q$. For $p=2$ it is a great circle. We have none for $p\ge5$.

## Prior work

- N. Kumar, M. M. Wolf, arXiv:2607.23066v1, Theorem 1 (prime $n$, two functions for rank one parts), Corollary 4 (equal weights and one function, for $N$ prime; equal weights and one mean value for every $N$), Proposition 4 (one function on a basis, every $n$). After Corollary 4 they write: "we do not know to what extent the restriction to prime n in Cor.3 or the nonlinear case of Cor.4 is necessary". Statement 3b removes it in Corollary 4.
- S. Basu, B. Kundu, arXiv:2207.13302, Theorem 1.1: the computation behind the prime case.
- H. Yamabe, Z. Yujobo, Osaka Math. J. 2 (1950) 19–22: one continuous function on a real basis, every dimension. Their induction also separates below from above by a closed set.
- A. Akopyan, S. Avvakumov, R. Karasev, arXiv:1804.03057v14, Theorem 1.1 and Lemma 4.2: the induction over prime factors.
- P. V. M. Blagojević, G. M. Ziegler, arXiv:1202.5504v3, Theorem 1.2.
- M. Atiyah, P. Sutcliffe, arXiv:hep-th/0105179, Sections 1 and 2, describe the question of Berry and Robbins and another, conjectural map. Atiyah's paper "The geometry of classical particles" (2000), where the question is said to be answered, was not obtained. So we do not know how close the construction in the proof of Statement 4 is to his.
- **Not read.** M. C. Crabb, J. Jaworowski, "Theorems of Kakutani and Dyson revisited" (2009). It may contain part of this.
- Three web searches of 2026-12-22 and those of `explore/prior-art/wave-08.md`, Section 1, found no source for Statements 2, 3 and 4 beyond the cases named.

## Checked how

- `bin/light -- .venv/bin/pytest test/bk-rstates` (12 tests, numerical): the relations and traces of the first step of the lemma for $p=2,3,5,7$; the map of the proof of Statement 4 on 300 configurations for each $r=2,\dots,7$, among them points on one sphere, on one ray and with one point at the origin; Statement 2 for one random case each at $N=4$ and $N=6$.
- The proofs have had no second reader. Where a reviewer should look first: the removal of $\Lambda^-$ in the lemma, the degree $0$, and the separation step of Statement 2.
