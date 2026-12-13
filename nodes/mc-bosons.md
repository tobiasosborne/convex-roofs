---
id: "mc-bosons"
title: "Two Bose spaces on the same ladder"
status: "accepted"
depends: "[bo-schur]{.node}, [bo-formation]{.node}, [bo-lastparticle]{.node} including its accepted sharpening, [bo-limits]{.node}, [fd-fock]{.node}, [rb-formation]{.node}, and the notation of [mc-ladder]{.node}."
source: "nodes/mc-bosons.md"
---

Put two Bell pairs side by side. Make three identical rows of this ladder. Alice can measure the permutation type of each column of qubits, or the permutation type of three whole rows. The column readings add to $1/3$ bit per row in expectation. The joint reading gives $5/24$. Even a product of condensates loses something when Alice uses just one permutation measurement. These exact values are in `runs/mc-bosons/exact.json`.

There are two choices here. Which permutations leave the **state** fixed? Which permutations does the **measurement** use? At fixed volume the first choice determines whether the limiting minimum is formation of the whole ladder or the sum of the one-site formations. At growing volume the second choice determines whether the reader needs exponentially many particles.

::: {.hyp #H1}

$A,B$ are finite complex Hilbert spaces, $\rho$ is a density matrix of support $V\subseteq A\otimes B$, $r=\dim V\ge1$, and $n,N\ge1$ are integers. Each of the $n$ labelled sites is one pair $AB$. Each of the $N$ rows contains one pair from every site. A level fixes the reduced state of one whole row to be $\rho^{\otimes n}$. Entropies and yields use base two. Write $q=\min(\operatorname{rank}\rho_A,\operatorname{rank}\rho_B)$.

:::

## Two ways of making the rows identical

::: {.statement title="1. The inclusion and its condensates"}

Under [H1]{.usehyp} put $D_N(d)=\binom{N+d-1}{N}$. After reordering tensor factors, the two spaces and their dimensions are
$$
\mathcal K_{N,n}=(\operatorname{Sym}^N V)^{\otimes n}
\ \subseteq\ \mathcal H_{N,n}=\operatorname{Sym}^N(V^{\otimes n}),
\qquad
\dim\mathcal K_{N,n}=D_N(r)^n,\quad \dim\mathcal H_{N,n}=D_N(r^n).
$$
The column space $\mathcal K_{N,n}$ is the sector with exactly $N$ bosons at each site of the Fock space over $\bigoplus_j V$. The spaces coincide precisely if $N=1$, $n=1$, or $r=1$. For $N\ge2$, a row condensate $\Psi^{\otimes N}$ lies in $\mathcal K_{N,n}$ precisely if $\Psi$ is a product over sites. At $N=1$ every row vector lies there.

:::

::: proof

::: {.step #s1}

Count the occupations in each space.

::: pf

The smaller space is fixed by independent permutations in the columns. Their diagonal subgroup, the permutations that act in the same way in every column, permutes whole rows. This gives the inclusion. A whole row has $r^n$ modes. In the smaller space there are $nr$ modes, labelled $(j,\alpha)$ for site $j$ and basis vector $e_\alpha$ of $V$. Acting on the vacuum with $\prod_{j,\alpha}(a^\dagger_{j,\alpha})^{m_{j,\alpha}}/\sqrt{m_{j,\alpha}!}$ gives an orthonormal basis with $\sum_\alpha m_{j,\alpha}=N$ at each $j$. Here $a^\dagger$ adds a particle and multiplies the normalised occupation vector by $\sqrt{m+1}$. These are the specified local occupation sectors of the bosonic Fock space over $\bigoplus_j V$. Counting nonnegative occupations of total $N$ in $d$ modes by inserting $d-1$ separators gives $D_N(d)$.

:::
:::

::: {.step #s2}

A swap of two particles at site $j$ tests whether the row factors there.

::: pf

For $N\ge2$ its expectation in $\Psi^{\otimes N}$ is $\operatorname{Tr}\tau_j^2$, where $\tau_j$ is the row's reduced state at that site. Indeed $\operatorname{Tr}((X\otimes Y)\,\mathrm{SWAP})=\operatorname{Tr}(XY)$ by summing matrix entries. A fixed vector gives expectation one. The eigenvalues of $\tau_j$ then have sum and sum of squares both one, so only one is nonzero. Expansion in its eigenbasis factors site $j$ from the rest. Repeating at every site gives a product. Conversely a product row puts identical vectors in each column.

:::
:::

::: {.step .qed}

If $r,n\ge2$, use $\Psi=(e_0\otimes e_0+e_1\otimes e_1)/\sqrt2$ on the first two sites and append fixed rays. Its first marginal has purity $1/2$. This gives strict inclusion for $N\ge2$ and a counterexample to the unqualified product-condensate claim at $N=1$. The three equality cases follow directly from the spaces.

:::
:::

## One permutation measurement or several

The permutation type of $N$ labelled systems is a block on which permutations mix $f^\lambda$ coordinates irreducibly, meaning that no proper nonzero subspace of those coordinates is invariant. The label $\lambda$ is a list of decreasing row lengths totalling $N$ (ties allowed). In $X^{\otimes N}=\bigoplus_\lambda U^X_\lambda\otimes[\lambda]$, the space $U^X_\lambda$ counts copies of the action on $[\lambda]$. For $N=2$ these actions are the plus and minus signs of the swap, both one-dimensional. Write $M_N^{(X)}$ for the labelled operator that pays $(\log_2 f^\lambda)/N$ on the type projector $\Pi_\lambda^X$, extended by identities as needed. Its matrix elements on a selected Bose space give the dictionary's compression. Define $\delta_N(d)=N^{-1}\log_2\sum_\lambda\dim U_\lambda^{\mathbb C^d}$.

**Closest prior results, read locally.** Keyl–Werner, Eqs. (2)–(4), (7)–(10), measure the diagram to estimate a spectrum. Christandl–Mitchison, Eqs. (21), (22), (37) and Proposition 1, already give the finite dimension inequality below and use it to obtain entropy subadditivity. Christandl–Doran–Kousidis–Walter, §7.1, Eq. (7.2) and Remark 7.1, identify the same multiplicities by restricting the group action. The steps here read the dimensions as the finite yield of [bo-schur]{.node} and compare the two constrained minima. No priority claim is made for the representation inequality. Two older statements are close to the Bose reading without its words. Audenaert and Braunstein (quant-ph/0303045), Lemma 1, Eq. (9), state strong superadditivity as subadditivity of the conjugate function under the Kronecker sum $X_1\boxtimes I+I\boxtimes X_2$, a sum of operators that each act on one of two systems. Christandl, Schuch and Winter (arXiv:0910.4151), Lemma 8, Eqs. (12)–(13), relax the many-copy purity to a sum over Young labels of products of states proportional to projectors, separable across the doubled cut; the end of the proof of that lemma notes that such a state is a mixture $\int\mu(\alpha)|\alpha\rangle\langle\alpha|\otimes|\alpha\rangle\langle\alpha|\,d\alpha$ and that every separable state on the symmetric square takes this form.

::: {.statement title="2. The interaction has an exact sign"}

For any labelled Alice sites of dimensions $d_j$, without a symmetry or row constraint, define
$$
I_{N,n}=\sum_{j=1}^n M_N^{(A_j)}-M_N^{(A^n)}.
$$
Then $I_{N,n}\succeq0$ exactly. For a pure row $\Psi$ let $T(\Psi)=\sum_j S(A_j)_\Psi-S(A^n)_\Psi$, as in [mc-ladder]{.node}. On its condensate,
$$
-\sum_j\delta_N(d_j)\ \le\
\langle I_{N,n}\rangle_{\Psi^{\otimes N}}-T(\Psi)
\ \le\ \delta_N\!\left(\textstyle\prod_j d_j\right).
$$
The reading is already per row. Moreover on the smaller space of [H1]{.usehyp}, every state satisfies $0\le\langle I_{N,n}\rangle\le\delta_N(q^n)$, even with no constraint on its one-row state.

:::

::: proof

::: {.step #p2-s1}

Inside fixed local types, take the dimension of each possible joint type.

::: pf

Local type projectors commute with all simultaneous permutations and with their type projectors (the latter are linear combinations of simultaneous permutations). On the local block the simultaneous action is the tensor product of the $[\lambda_j]$, with copy coordinates as spectators. Orthogonally decompose that product into irreducible actions $[\nu]$ by repeatedly taking an invariant subspace and its invariant orthogonal complement. The number of occurrences $g^\nu_{\lambda_1,\ldots,\lambda_n}$ is its multiplicity (for two sites, a Kronecker coefficient). Thus $\prod_j f^{\lambda_j}=\sum_\nu g^\nu_{\lambda_1,\ldots,\lambda_n} f^\nu$. Each occurring $f^\nu$ is at most that product. Taking logarithms gives positivity on every joint block and hence after every compression. For three particles, the two-dimensional type $(2,1)$ tensored with itself splits into a plus sign, a minus sign and another $(2,1)$, of dimensions $1+1+2$. This is the first nonzero interaction.

:::
:::

::: {.step #p2-s2}

On a row condensate each reading differs from its own entropy by a known deficit.

::: pf

Tracing out all but the selected Alice systems gives the $N$-fold power of their row marginal. On any such power $\sigma^{\otimes N}$ the block of weight $p_\lambda$ has normalised state $\omega_\lambda\otimes I_{[\lambda]}/f^\lambda$. Subtracting $N\langle M_N\rangle$ from its total entropy leaves $H(p)+\sum p_\lambda S(\omega_\lambda)$, between zero and $N\delta_N(d)$ by the dimension of the direct sum of the copy spaces ([bo-schur]{.node}, Statement 1). Subtract the deficits with their signs to obtain the displayed bounds.

:::
:::

::: {.step .qed}

On $\mathcal K_{N,n}$ Alice's entire density matrix $\sigma$ commutes with **independent** column permutations. Indeed a permutation of Alice's slots can be undone by the corresponding permutation of Bob's slots before tracing Bob. In local types the normalised permutation factors therefore have state $\bigotimes_j I_{[\lambda_j]}/f^{\lambda_j}$, separate from the joint copy coordinates. This follows by the commuting-matrix argument of [bo-schur]{.node}, Statement 1, once per site. The entropy identity of the preceding step, applied to this block structure, gives $S(\sigma)\ge N\sum_j\langle M_N^{(A_j)}\rangle$. Applied to the diagonal permutation action on the same $\sigma$, it gives $S(\sigma)\le N\langle M_N^{(A^n)}\rangle+N\delta_N(d_A^n)$. This calculation needs only commutation, even when $\sigma$ is not a tensor power. For [H1]{.usehyp}, restrict each leg to its marginal support. Either party gives the same local and joint yields, because the two parties' types agree on each symmetric column and on symmetric whole rows ([bo-limits]{.node}, Statement 1(c,d)). Read the smaller side to obtain $q^n$.

Whole-row symmetry alone permits $v_A\otimes v_B\in\mathcal H_{3,2}$ for qubit legs and $V=A\otimes B$, where $v$ is a unit vector in the trivial summand of $[(2,1)]\otimes[(2,1)]$ from step $\langle1\rangle1$ on each leg, giving $S(\sigma)=0$ while $N\sum_j\langle M_N^{(A_j)}\rangle=2\log_2 2=2$.

:::
:::

There is also an exact reading of the loss on a fixed list of local types. Write $D=\prod_j f^{\lambda_j}$ and $g_\nu=g^\nu_{\lambda_1,\ldots,\lambda_n}$. In the column space those $D$ permutation coordinates are uniform. The conditional joint-type probabilities are $p_\nu=g_\nu f^\nu/D$. The conditional mean of $NI_{N,n}$ is therefore $H(p)+\sum_{p_\nu>0}p_\nu\log_2 g_\nu$, by substituting $f^\nu=Dp_\nu/g_\nu$. The two terms count the uncertainty of the joint type and the multiplicity within that type.

## The two minima on the smaller space

::: {.statement title="3. The joint reading tends to the sum of the one-site formations"}

Under [H1]{.usehyp}, let $J_{N,n}$ and $\Sigma_{N,n}$ be the minima on $\mathcal K_{N,n}$ at the prescribed one-row state of the joint reading and of the sum of the site readings, respectively. These minima satisfy
$$
\Sigma_{N,n}=n L_N^S(\rho),\qquad
\max\{L_N^S(\rho^{\otimes n}),\ \Sigma_{N,n}-\delta_N(q^n)\}
\le J_{N,n}\le \Sigma_{N,n}\le nE_F(\rho).
$$
For $1\le k<N$ put $m=N\bmod k$, $c=1+1/\sqrt2$, and
$$
B_{N,k}=\delta_k(q)+\left(\min\{1,c(r-1)k/N\}+m/N\right)\log_2 q .
$$
Then $0\le nE_F-\Sigma_{N,n}\le n B_{N,k}$ and $0\le nE_F-J_{N,n}\le n B_{N,k}+\delta_N(q^n)$. In particular, for $N\ge2$ write $k=\lfloor\sqrt N\rfloor$. The two error bounds take the explicit form
$$
\begin{aligned}
R_N(r,q)&=(q^2-1)\frac{\log_2(k+1)}{k}
       +\frac{\big[(1+1/\sqrt2)(r-1)+1\big]\log_2 q}{\sqrt N},\\
0\le nE_F(\rho)-\Sigma_{N,n}&\le n R_N(r,q),\\
0\le nE_F(\rho)-J_{N,n}&\le n R_N(r,q)+(q^{2n}-1)\frac{\log_2(N+1)}{N}.
\end{aligned}
$$
At fixed $n$, both limits are $nE_F(\rho)$. On the larger space the joint limit is $F_n(\rho)=E_F(\rho^{\otimes n})$. Thus the limiting difference between the two joint readings, per site, is exactly $b_n(\rho)=E_F(\rho)-F_n(\rho)/n$ of [mc-ladder]{.node}.

:::

::: proof

::: {.step #p3-s1}

Every column is feasible for its one-site minimum. A product attains their sum.

::: pf

Trace away the other columns. The state is supported on $\operatorname{Sym}^N V$ and any one of its particles has density $\rho$. Conversely the product of $n$ one-site minimisers has the required *whole-row* density. Minimisers exist by finite-dimensional compactness and feasibility of lifts of spectral ensembles. Thus $\Sigma_{N,n}=nL_N^S(\rho)$. Apply Statement 2 to every feasible state and Statement 1 to the inclusion of feasible sets to bound $J_{N,n}$ on both sides.

:::
:::

::: {.step .qed}

Split $N$ particles into groups of $k$ and $m$ leftovers as in [bo-formation]{.node}, Statement 1, @bo-formation:eq-bof-block, proof step $\langle1\rangle4$. With $e_k$ the full trace-norm error from rounding one site, that step bounds the loss by $(m/N)E_F+(1-m/N)(\delta_k(q)+(e_k/2)\log_2 q)$. Here [bo-limits]{.node}, Statement 1(c,d), permits restriction to the marginal supports and reading the side of smaller rank $q$. The accepted sharpening of [bo-lastparticle]{.node}, Statement 4, gives $e_k\le\min\{2,(2+\sqrt2)(r-1)k/N\}$. Since $E_F\le\log_2 q$, substitution gives $B_{N,k}$.

For $k=\lfloor\sqrt N\rfloor$, $m/N\le k/N\le1/\sqrt N$. By [bo-schur]{.node}, Statement 1, $s\delta_s(d)\le\log_2\binom{s+d^2-1}{s}$. The uniform-rate corollary of [bo-formation]{.node}, proof step $\langle1\rangle1$, bounds this logarithm by $(d^2-1)\log_2(s+1)$ by counting occupations. Apply it first with $(s,d)=(k,q)$ to obtain $R_N(r,q)$, then with $(N,q^n)$ to bound the joint reader's extra loss. The bounds vanish at fixed volume. Applying [bo-formation]{.node} to the whole row gives the larger-space limit.

:::
:::

**One site.** At $n=1$ both readers equal $L_N^S(\rho)$. At fixed $r,q$ the reviewer and author derive the rate $E_F(\rho)-L_N^S(\rho)=O(\log N/\sqrt N)$, faster than the accepted $O((\log N/N)^{1/3})$ in [bo-formation]{.node}, @bo-formation:eq-bof-rate, by using the sharpened one-site rounding estimate in the same block proof. Both bounds are uniform in the nonzero eigenvalues of $\rho$.

## Which ensembles emerge

Chiribella, Theorem 3, Eq. (13), estimates one symmetric system in the presence of arbitrary untouched systems. Its measured ray has a shifted one-particle mean. [bo-lastparticle]{.node}, “Keep the last particle”, @bo-lastparticle:eq-bolp-mean, restores the exact mean for one system by keeping a particle. For several columns, the product row constraint permits the local correction below.

::: {.statement title="4. Rounding to product condensates at the exact row mean"}

Under [H1]{.usehyp}, every feasible $\Gamma$ on $\mathcal K_{N,n}$ admits one law of product rays $P=\bigotimes_j P_{w_j}$, with $\mathbb E P=\rho^{\otimes n}$ exactly, such that simultaneously for $1\le k\le N$
$$
\left\|\Gamma^{(k\ {\rm rows})}-\mathbb E P^{\otimes k}\right\|_1
\le\min\!\left\{2,\frac{2nrk}{N}+2\sqrt{\frac{2nkr}{N+r}}\right\}.
$$
At $k=1$ the left side vanishes. The estimate concerns a fixed number of rows. A literal last-particle measurement in each column can leave the retained row entangled, even at the prescribed product mean.

:::

::: proof

::: {.step #p4-s1}

Measure each full column in the condensate measurement and call its outcome $z_j$.

::: pf

The measurement elements $D_N(r)P_z^{\otimes N}\,d\nu(z)$ integrate to the identity for uniform unit rays $z$ ([fd-fock]{.node}, “Lemma on finite symbols”, @fd-fock:eq-fdf-moment). Preparing $k$ copies of the measured ray differs from tracing down to $k$ particles by at most $2rk/N$ in full trace norm even with spectators entangled with the column (Chiribella, Theorem 3, Eq. (13)). Replace the trace by the measurement one column at a time. Channels preserve trace and contract trace distance, so the resulting mixture $\mathbb E\bigotimes_j P_{z_j}^{\otimes k}$ differs from the true marginal by at most $2nrk/N$.

:::
:::

::: {.step #p4-s2}

Correct the noisy row mean by a local transformation of the outcomes.

::: pf

For $k=1$ the raw local output on an input with one-particle marginal $X$ is $tX+(1-t)I\operatorname{Tr}X/r$, $t=N/(N+r)$ (Chiribella, Eq. (6) at $k=1$, or the condensate integral at $N+1$). The channel factors through the partial trace, including with spectators, by linearity on matrix entries. Independent permutations within the columns move any choice of one particle per column into a common row with marginal $\rho^{\otimes n}$, whereas whole-row permutations keep particles from different rows in different rows. Thus the raw joint mean is $\widetilde\rho^{\otimes n}$ with $\widetilde\rho=t\rho+(1-t)I/r$. Put $G=(t\rho\widetilde\rho^{-1})^{1/2}$ on $V$. It is a positive contraction since the two matrices commute and $t\rho\le\widetilde\rho$. Given $z$, with probability $\|Gz\|^2$ report the ray of $Gz$. Otherwise draw a ray from a spectral ensemble of $\rho$. This acts on averages as $X\mapsto GXG+\operatorname{Tr}[(I-G^2)X]\rho$. It sends $\widetilde\rho$ to $\rho$. Independent use conditional on the tuple sends the raw product mean to the required exact product mean. The transformation involves no inversion of a small eigenvalue of $\rho$ in the bound.

:::
:::

::: {.step #p4-s3}

Bound the change on $k$ rows with the same draw.

::: pf

The success branch contributes $\langle z,Gz\rangle^2$ to the conditional mean of $|\langle w,z\rangle|^2$. Therefore its unconditional mean deficit is at most $2\mathbb E(1-\langle z,G^2z\rangle)=2(1-t)$, using $1-a^2\le2(1-a)$ for $0\le a\le1$ and $0\le G^2\le G\le I$. Across sites and rows the squared overlap is $\prod_j |\langle w_j,z_j\rangle|^{2k}$. One minus this product is at most $k\sum_j(1-|\langle w_j,z_j\rangle|^2)$. The full trace distance of two pure projectors is twice the square root of one minus their squared overlap. Concavity of the square root and the first step give the estimate.

:::
:::

::: {.step .qed}

For the failure of the literal recipe take two modes per site, $n=2,N\ge2$, and the pure column state $\frac12\sum_{a,b=0}^1(-1)^{ab}|a\rangle^{\otimes N}|b\rangle^{\otimes N}$. Tracing $N-1$ rows kills all cross terms and leaves $(I/2)^{\otimes2}$. Contract the other particles in each column against $|+\rangle^{\otimes(N-1)}$, $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The remaining coefficient matrix is proportional to $\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$, of rank two. The determinant stays nonzero on an open set of outcomes with positive probability. The measurement-and-correction argument above gives a product law despite this obstruction.

:::
:::

## Classical field and volume

::: {.statement title="5. The classical configuration is a list of rays"}

At fixed $n$ the product condensates in $\mathcal K_{N,n}$ are labelled by $(\mathbb{CP}^{r-1})^n$, where a point of $\mathbb{CP}^{r-1}$ is a unit vector modulo phase. Their fixed-row observables have as expectations the polynomials in the entries of the $n$ rank-one projectors, with per-site degree at most the row count used. Polynomials over all finite degrees approximate every continuous function of this list uniformly. Under the product-mean constraint the least classical mean of the joint entropy is $n E_F(\rho)$, also on the complete graph.

:::

::: proof

::: {.step #p5-s1}

Take tensor products of the one-site condensate expectation maps.

::: pf

For a fixed $k$-row observable, evaluate it on $\bigotimes_j P_{z_j}^{\otimes k}$, extending by identities to $N\ge k$ before compression. The finite symbols lemma of [fd-fock]{.node} identifies all single-site polynomials of degree at most $k$, and products of matrix units span the joint operators. Products and sums of the symbols therefore give exactly the asserted polynomials. For a continuous function, average it against the product over sites of $D_k(r)|\langle z_j,w_j\rangle|^{2k}d\nu(w_j)$. This gives a polynomial in the $P_{z_j}$. Each kernel has mass one, and its mean of $1-|\langle z_j,w_j\rangle|^2$ is $1-D_k(r)/D_{k+1}(r)=(r-1)/(k+r)$ by the same condensate integral. The probability that any such squared distance exceeds $\eta>0$ is at most $n(r-1)/((k+r)\eta)$. Uniform continuity on the compact tuple space gives uniform approximation as $k$ increases. For arbitrary states, the first step of Statement 4 approximates every fixed-row marginal by one joint law on these tuples. Compactness of the tuple space gives subsequential laws, and lifting any law by mixing product condensates realises all its moments. Under the prescribed constraint, Statement 4 makes the law's row mean exact even at finite $N$.

:::
:::

::: {.step #p5-s2}

The particle number sets the classical scale.

::: pf

For a one-particle observable $X$ write $\overline X_j=N^{-1}\sum_{i=1}^N X_{ij}$. Operators on distinct slots commute, so $[\overline X_j,\overline Y_l]=\delta_{jl}\overline{[X,Y]}_j/N$. On the product condensate the mean is $\langle z_j,X z_j\rangle$ and the variance for Hermitian $X$ is $\operatorname{Var}_{z_j}(X)/N$, by factorisation between particles. These identities give $\hbar_{\rm eff}=1/N$ for the normalised site observables. For $r=2$ a site is a Bloch sphere with spin $N/2$ (the $Z/2$ sums have weights $-N/2,\ldots,N/2$). This is the large-spin limit, or the lattice $\mathbb{CP}^{r-1}$ model, at the level of its configurations. No dynamical Hamiltonian is assumed.

:::
:::

::: {.step .qed}

On a product row, $S(A^n)=\sum_j s(z_j)$ and $T=0$. Each marginal law prepares $\rho$, so its mean cost is at least $E_F(\rho)$. Independent draws from one optimal law attain equality and give the whole product mean. Site labels can be permuted freely. Geometry plays no role because the cost on these configurations is a sum with no edge term. The larger space also admits entangled row vectors, to which the binding question of [mc-ladder]{.node} and [mc-meanfield]{.node} applies. Both spaces retain site labels. The loss of access to individual reference systems in the different experiment of [sh-reference]{.node} does not occur in this construction.

:::
:::

::: {.statement title="6. Volume against the inverse particle number"}

Divide every reading by $n$ to get bits per site. For the full joint reader, taking $N\to\infty$ then $n\to\infty$ gives $E_C(\rho)$. For the column-space joint reader it gives $E_F(\rho)$. In the reverse order both give zero. For the sum reader on the columns both orders give $E_F(\rho)$. In particular the order matters for each joint reader precisely when its first limit is positive.

:::

::: proof

::: {.step #p6-s1}

The full-space statements are [bo-limits]{.node}, Statements 1–5.

::: pf

Statement 1 caps either joint reading per row, on every state, at $c_N=(\log_2 N!)/(2N)\le\frac12\log_2 N$, since every type has $(f^\lambda)^2\le N!$. Statement 2 identifies the classical-first limit with $\lim_n F_n/n=E_C$, and the volume-first limit with zero. Statement 3 gives the pure-input crossover: if $\log_2N(n)/n\to\gamma\in[0,\infty]$, the limit per site is $\min\{s(\psi),\gamma/2\}$. A pure target has one feasible condensate, a product over sites, so both spaces give that same crossover. Statement 4 bounds the least successful full-space exponent (the infimum of $\liminf\log_2 N/n$ over sequences recovering $E_C$) between $2E_C$ and $\log_2r+2\log_2 q$. Every sequence at or above the sufficient exponent succeeds, including equality. For pure inputs the least exponent is $2s(\psi)$, for zero cost every sequence works. Statement 5 gives the sharper circle bounds below.

:::
:::

::: {.step .qed}

In the columns Statement 3 gives the fixed-volume limit, while $c_N/n\to0$ at fixed $N$. Recovering $E_F>0$ with this joint reader therefore requires $\liminf\log_2 N/n\ge2E_F$. The sufficient exponent here is $2\log_2 q$: by [bo-limits]{.node}, Statement 1(b),
$$
\frac{\delta_N(q^n)}n\le\frac1{2n}\log_2\!\left(2e\left(1+q^{2n}/N\right)\right).
$$
This tends to zero at or above that exponent, even if $N/q^{2n}$ tends to zero subexponentially. For $q>1$ also $L_N^S(\rho)\to E_F$, so squeeze by Statement 3. If $E_F=0$ all three column bounds vanish at every $N$. The site rank $r$ has disappeared from the sufficient exponent, but the joint reader still imposes its exponential lower bound even for a Bell state with $r=1$. For the sum reader, $\Sigma_{N,n}/n=L_N^S(\rho)$ at all volumes. Any $N(n)\to\infty$ suffices for it.

:::
:::

## On the circle

::: {.hyp #H2}

The physical modes of the logical plane $W$ are $|00\rangle,|11\rangle$. Take $\rho=(I+zZ+xX)/2$ on $W$ with $x^2+z^2\le1$. Its support $V$ is all of $W$ in the interior and a line on the rim. A real rim vector has amplitudes $\cos(\theta/2),\sin(\theta/2)$. Write $F(u)=h_2((1+\sqrt{1-u^2})/2)$ with $h_2$ binary entropy.

:::

In the interior Statement 1 gives $(N+1)^n$ column dimensions versus $\binom{N+2^n-1}{N}$ whole-row dimensions. Restricting each condensate to real amplitudes gives $n$ circle coordinates. Statement 4 allows complex rays even at a real target. For example, the equal mixture of the two condensates of the logical $Y$ eigenvectors has real density, row mean $I/2$, and $Y\otimes Y$ expectation one on two particles in a column. Every mixture of real condensates gives zero for that test. Statement 4 applies with $r=2$, giving error at most $4nk/N+4\sqrt{nk/(N+2)}$ and the exact joint mean. Its explicit counterexample uses these two logical modes. Statement 5 costs $nF(|x|)$: independently take the two ends of the chord $x=\mathrm{const}$ with mean $z$ ([rb-formation]{.node}, Statements 1, 4). For the full space, [bo-limits]{.node}, Statements 2 and 5, give $E_C=\inf_m F_m/m=F(|x|)$, while independent one-site preparations give $F_n\le nE_F$. Thus $nF(|x|)=nE_C\le F_n\le nE_F=nF(|x|)$. A phase in the off-diagonal entry rotates the disc within the ball and replaces $|x|$ by $\sqrt{x^2+y^2}$ ([qb-formation]{.node}, Statement 2, canonical support).

In Statement 2 an arbitrary row $\sum_a u_a |a\rangle_A|a\rangle_B$ induces the classical word law $|u_a|^2$. Its $T$ is the sum of its bit entropies minus its word entropy. Two perfectly correlated fair bits give $T=1$, and the joint Schur reading on that condensate equals either single-bit reading since the nonzero Alice spectra are identical. In Statement 6, [bo-limits]{.node}, Statement 5, squeezes both joint levels per site between $F(|x|)-\delta_N(2^n)/n$ and $F(|x|)$. The necessary exponent is at least $2F(|x|)$ and $2$ suffices for both. At a pure point with population $t=\cos^2(\theta/2)$, the crossover is $\min\{h_2(t),\gamma/2\}$. A diagonal state costs zero at every level: lift its mixture of the two product basis rays independently at the sites.

::: {.statement title="7. Exact two-site readings on the real disc"}

For $n=2$ both joint levels on the rim are read on the unique feasible row condensate. Set $p_l=t^l+(1-t)^l$. For $N=1,2$ every reading is zero. At $N=3,4$ the single-site readings as functions of $p_2,p_3$ are
$$
Y_3=\tfrac29(1-p_3),\qquad
Y_4=\tfrac1{24}(1+3p_2^2-4p_3)+\tfrac3{16}(1-p_2^2)\log_2 3 .
$$
The sum takes $2Y_N$. The joint reading substitutes $p_l^2$ for $p_l$. At the coherent interior point $x=1/2,z=0,N=3$ the three levels are strictly ordered:
$$
L_3^S(\rho^{\otimes2}) < J_{3,2} < \Sigma_{3,2}=(3-\sqrt5)/12 .
$$
The exact algebraic specification of the first two values follows. All readings here are **per row of two sites**.

:::

::: proof

::: {.step #p7-s1}

For a pure row evaluate the permutation traces.

::: pf

A permutation with cycle lengths $l_i$ has expectation $\prod_i p_{l_i}$ on $\sigma^{\otimes N}$, by summing in the eigenbasis of $\sigma$. A type projector has coefficient $f^\lambda\chi_\lambda(\pi)/N!$ on the slot permutation $\pi$, where $\chi_\lambda$ is the trace of the permutation on $[\lambda]$. This follows by the permutation-matrix orthogonality identity in [bo-limits]{.node}, Statement 1, step 1 (applied also between inequivalent types). At three particles only the two-dimensional type pays. At four, the two types of dimension three give total probability $3(1-p_2^2)/4$ and the type of dimension two gives $(1+3p_2^2-4p_3)/6$. The exact character sums are reproduced by the code below. Divide by $N$ and use the square of each power sum for the two-site spectrum.

:::
:::

::: {.step #p7-s2}

At the mixed point it suffices to maximise the probability of four constant words.

::: pf

In the logical $Z$ basis a word lists the two site bits in each of the three rows. Bob holds a copy of the word, so only diagonal entries of Alice's observable contribute on the logical support. A three-cycle fixes the word exactly when its three row letters coincide. By the type-projector formula in the preceding step, the joint yield is $2(I-E)/9$, where $E$ projects onto the four constant row words. All four belong to both Bose spaces.

:::
:::

::: {.step #p7-s3}

Certify the maximum of $\langle E\rangle$ in each space.

::: pf

We construct a feasible unit vector $\phi$ with $\langle E\rangle_\phi=\eta^2$. The upper bound comes from a diagonal operator $D$ in the logical $X$ basis. Its mean depends only on the two prescribed row statistics $U,V'$ defined below. The certificate is
$$
 D=a+bU+cV',\qquad E\preceq D,\qquad
 \langle D\rangle_\Gamma=\eta^2=\langle E\rangle_\phi
 \quad\text{for every feasible }\Gamma .
$$
It follows that the least yield is $2(1-\eta^2)/9$. The three checks below identify the statistics, construct $\phi$, and verify the operator inequality.

:::

::: {.step #p7-s3-1}

Read the two row statistics and the projector $E$ in the $X$ basis.

::: pf

Average the input over the bit flip $X$ applied to all three particles at either site independently, and over exchange of sites. Each operation preserves $E$ and the target. A column flip multiplies an $X$ word by $(-1)^u$ if the column has $u$ minus signs. Averaging removes matrix entries between words of different column parities. It also makes the two-bit row marginal diagonal in $X$.

For a word let $u,v$ be the two column counts of minus signs and $h$ the number of rows with two minus signs. The mean number of minuses per row is read by $U=(u+v)/3$. The fraction of double-minus rows is read by $V'=h/3$ on the whole-row space. In symmetric columns the two sets of minus positions are averaged independently. Each of the $u$ positions in the first set belongs to the second with probability $v/3$. Thus the mean overlap is $uv/3$, and the compression of $h/3$ reads $V'=uv/9$. The target has a minus with probability $1/4$ at either site, independently, so it fixes $\langle U\rangle=1/2$ and $\langle V'\rangle=1/16$. For a diagonal, site-exchange invariant marginal these two means and the trace specify all four probabilities.

Each constant $Z$ word has $X$ amplitudes of modulus $1/8$. In the sum of the four projectors, opposite parities cancel. Within each of the four parity blocks the surviving entries are all $1/16$. Thus on each block $E$ projects onto the uniform unit vector of its 16 words. Each of these uniform vectors belongs to both Bose spaces.

:::
:::

::: {.step #p7-s3-2}

Construct the vector in the block with both column counts even.

::: pf

Group its 16 words by their values $(U,V')$. The uniform vector puts probability $w_i$ in group $i$. Give $\phi$ probability $p_i$ in that group, with equal positive amplitudes on its words. This construction respects the particle permutations of the selected space and the exchange of sites. It stays in one parity block, so its row marginal is diagonal. Its overlap with the uniform vector is $\eta=\sum_i\sqrt{w_i p_i}$.

::: {.compact-table}

| space | pairs $(U,V')$ in order | weights $w$ | feasible group probabilities $p$ |
|---|---|---|---|
| columns | $(0,0),(2/3,0),(4/3,4/9)$ | $(1,6,9)/16$ | $(25,30,9)/64$ |
| whole rows | $(0,0),(2/3,0),(4/3,1/3),(4/3,2/3)$ | $(1,6,6,3)/16$ | $(1/4+y,\,3/4-2y,\,2y-3/16,\,3/16-y)$ |

:::

Count the words with $u,v\in\{0,2\}$ to get $w$. Solving $\sum_i p_i=1$, $\sum_i p_i U_i=1/2$, and $\sum_i p_i V'_i=1/16$ gives the last column. In the column space these equations determine $p$. In the whole-row space choose $y$ to maximise $\eta$. It is the unique zero of $2\,d\eta/dy=\sum_i p'_i(y)\sqrt{w_i/p_i(y)}$ on $(3/32,3/16)$. This derivative expression is strictly decreasing from positive infinity to negative infinity. Use the resulting $p$ in each space. The projector found in the first check now gives $\langle E\rangle_\phi=\eta^2$.

:::
:::

::: {.step #p7-s3-3}

Extend the bound from this vector to every parity block.

::: pf

In group $i$ set $D_i=\eta\sqrt{w_i/p_i}$. These values agree with an affine function $a+bU_i+cV'_i$. For the column space the three points in the table are noncollinear. For the whole-row space the four values must satisfy one linear relation, $D_0-2D_1+2D_2-D_3=0$, which is precisely the equation for $y$. Use this affine function to define $D$ on every word. Its mean on $\phi$ is $\sum_i p_iD_i=\eta^2$. Every feasible state has the same mean because $\langle U\rangle,\langle V'\rangle$ are fixed.

The coefficients $a,b,c$ are positive. In the table $a=D_0>0$, $b$ has the sign of $D_1-D_0$, and $c$ has the sign of $D_2-2D_1+D_0$. Substitution gives positive signs in both cases. For the algebraic root, the rational enclosure in `runs/mc-bosons/exact.json` and the outward square-root bounds in its generator verify both signs.

On a parity block with uniform unit vector $v$, conjugating by $D^{-1/2}$ shows that $|v\rangle\langle v|\preceq D$ exactly when the block average of $1/D$ is at most one. On the even-even block the average is $\sum_i w_i/D_i=1$. To compare the others, hold the second column fixed. As a function of the three minus indicators $b_l\in\{0,1\}$ in the first column, both formulas for $D$ have the form $d+\sum_l s_l b_l$, with $d>0$ and $s_l\ge0$. For $t\ge0$ the sum of $e^{-tD}$ on even words minus its sum on odd words is $e^{-td}\prod_l(1-e^{-ts_l})\ge0$. Integrating over $t$ gives the same ordering for $1/D$. The two parities have equal size, so changing the first parity to even can only increase the average. Changing the second parity to even gives the same comparison. The even-even average therefore bounds all four, which gives $E\preceq D$.

:::
:::
:::

::: {.step .qed}

The certificate yields the stated exact minimum in each space, with $\eta$ from its row of the table. The disjoint rational intervals from the exact run give the strict ordering. Doubling the one-site formula for $\rho_s$ in [bo-formation]{.node} at $s=1/2$ gives the summed level $(3-\sqrt5)/12$.

:::
:::

**The matrices for every point of the disc.** At $n=2$ the data file also gives the exact diagonal joint observable in both occupation bases for every $N\le4$. To use it at any $(x,z)$, minimise the mean of this diagonal over positive trace-one matrices with row mean $\rho^{\otimes2}$. Here is how to recover all entries of the constraint. Let $a,b$ be two-bit row letters. In the full space the observable $|a\rangle\langle b|$ on one row compresses to $a^\dagger_a a_b/N$ on the four row modes (average over equivalent rows). In the two columns it compresses to the product over $j=1,2$ of $a^\dagger_{j,a_j}a_{j,b_j}/N$ (average over row slots independently in each column). Set its mean to $\langle b|\rho^{\otimes2}|a\rangle$. These occupation shifts have the square-root matrix entries of Statement 1. Working on the ambient plane remains valid on the rim: zero mean on its orthogonal complement forces every row into the stated support.

For the diagonal itself, fix a word of row letters. The $Z$-basis record on Bob's side removes off-diagonal entries of the labelled Alice observable when compressed to the logical support. Only permutations fixing that word contribute to the projector trace in the first step of Statement 7. For a full-space occupation this diagonal is constant on its word orbit. For column occupations $u,v$ (numbers of ones), the two sets of occupied slots meet in $h$ places with probability $\binom uh\binom{N-u}{v-h}/\binom Nv$. Thus the column entry is the average of the full entries for occupations $(N-u-v+h,v-h,u-h,h)$. This specifies both programmes on the whole disc; the table and the mixed point above are evaluated minima.

## The antisymmetric source

::: {.statement title="8. The antisymmetric source can hide the entire yield at small levels"}

Let $A=B=\mathbb C^d$ for $d\ge2$, and let $\rho=\alpha_d$ be the normalised identity on $V=\bigwedge^2\mathbb C^d$, the vectors that change sign on exchanging $A,B$. At one site,
$$
L_N^S(\alpha_d)=0\quad (N\le d/2),\qquad E_F(\alpha_d)=1.
$$
Independent columns attain zero for all three levels of Statement 3 at every $n$ in the same range. Any upper bound on $E_F-L_N^S$ valid for these sources must allow a gap of at least one bit whenever $d\ge2N$. A rate tending to zero must therefore depend on dimension, as $B_{N,k}$ does through $r$ and $q$.

Christandl–Schuch–Winter use the same alternating extension in Lemma 6 to bound a different entanglement measure. Here its sign under permutations determines the Schur yield. Their Theorem 2 and §IV, Eq. (11), give $E_C(\rho)\ge\log_2(4/3)$ and discuss the special case $d=3$.

:::

::: proof

::: {.step #p8-s1}

Make an allowed column with a definite sign on Alice's particles.

::: pf

Use the normalised projector on the fully antisymmetric subspace of the $2N$ individual $d$-level factors in that column. It exists when $2N\le d$. Exchanging the members of each physical pair gives a minus sign, so every pair belongs to $V$. Exchanging two whole pairs makes two swaps, so the column is bosonic. Its one-pair state is $\rho$: mix the normalised alternating tensors on all $2N$-element subsets of a mode basis. Tracing all but two slots in one such tensor gives an equal mixture of the antisymmetric basis pairs in that subset (the complementary words are orthogonal). Each basis pair occurs equally often.

:::
:::

::: {.step .qed}

A permutation of just Alice's $N$ factors acts by its sign, a one-dimensional type. Independent copies of this column give the prescribed row mean. Simultaneous permutations on Alice's sites act by the $n$th power of the sign, also one-dimensional. The readings are zero and positivity makes them minimal. Meanwhile the squared norm of the antisymmetric projection of a product $u\otimes v$ is $(1-|\langle u,v\rangle|^2)/2\le1/2$. Every pure vector in $V$ therefore has largest squared Schmidt coefficient at most $1/2$, hence entropy at least one bit. Mixing the basis pairs $(|ij\rangle-|ji\rangle)/\sqrt2$ gives the source at exactly one bit. On the house disc a diagonal source also gives zero finite readings, but its formation is zero. The Bell rim point already gives positive readings at $N=3$.

:::
:::

## Exact checks and their scope

All values below come from `runs/mc-bosons/exact.json`. The joint columns have the same value as the whole space on the pure rim. Dimensions use the ambient logical plane $W$; using the actual support of a pure state makes both dimensions one.

| $N$ at $n=2$ | whole / column dimensions for $W$ | Bell joint yield | Bell sum yield |
|---|---|---|---|
| 1 | $4/4$ | $0$ | $0$ |
| 2 | $10/9$ | $0$ | $0$ |
| 3 | $20/16$ | $5/24$ | $1/3$ |
| 4 | $35/25$ | $5/128+(45/256)\log_2 3$ | $1/16+(9/32)\log_2 3$ |

At the interior point of Statement 7 the full level lies in $[1171421/20000000,2928553/50000000]$, the column joint level in $[738771/12500000,5910169/100000000]$. These are rational enclosures of the algebraic values. The run also contains both spaces and all readings for the pure rim population $1/5$ and the entire diagonal diameter. For $\alpha_8$ the run counts the one-pair weight $1/28$ and checks the one-dimensional permutation types on one column and on two independent columns. The witness directly attains the zero lower bound for every $N\le4$, the full range $2N\le d$ of the construction. The run performs no minimisation. For each of these $N$ it records every nonzero two-qubit local/joint type block, its multiplicity and the dimension ratio whose logarithm divided by $N$ is the eigenvalue of $I_{N,2}$.

The generator is `src/mc-bosons/check.py`. The independent checker `test/mc-bosons/test_exact.py` compares the recorded results with fixed-word traces of projectors, counts spaces by permutation orbits, checks both occupation-basis matrices on all labelled words, checks the alternating witness, and verifies the mixed example with rational arithmetic on the labelled words. Deterministic exact comparisons use no random seed or numerical tolerance. The small-group code covers $1\le N\le4$. The formulas in Statements 1–6 have no such cutoff.

## Is this the natural form?

Two commuting ways of reading permutation types settle the fixed-volume limit. Independent column symmetries put a uniformly mixed factor behind every local reading. Reading the whole row can conceal at most the entropy in its remaining type and copy labels. This also explains why the column proof needs only a one-site formation estimate.

## Unresolved / failed

The unqualified product-condensate assertion fails at $N=1$ (Statement 1). The literal last-particle recipe can return an entangled row at the exact product mean (Statement 4). The product law and both fixed-volume limits survive. The least joint-reader exponent for a general mixed source of positive cost is open in [bo-limits]{.node}; here the column-space target $E_F$ has the bounds $[2E_F,2\log_2 q]$, with no general equality claimed. For the antisymmetric source no levels were computed for $N>d/2$, where the alternating construction ceases to exist.

## Proposed dictionary entries

$\mathcal K_{N,n}$ and $\mathcal H_{N,n}$ are the column-symmetric and whole-row-symmetric spaces. $J_{N,n}$ and $\Sigma_{N,n}$ are the joint-yield and summed-yield minima on the first space. $I_{N,n}$ is the difference of the summed and joint yield operators in bits per row.

## References fetched

None. The cited primary papers were read from the existing local copies under `refs/`: Christandl–Mitchison (arXiv:quant-ph/0409016), Christandl–Doran–Kousidis–Walter (1204.0741), Keyl–Werner (quant-ph/0102027), Chiribella (1010.1875), and Christandl–Schuch–Winter (0910.4151).

## Changes after review round 1

- **m1.** Statement 8 starts with the one-site zero level and its one-bit formation gap. It gives the dimension obstruction, the lift by independent columns, the exact range of the $d=8$ check and what lies beyond it.
- **m2.** $\Sigma_{N,n}$ denotes the summed minimum. In Statement 7 the overlap is $\eta$, leaving $H(p)$ for Shannon entropy.
- **m3.** Statement 3 displays both finite-$N$ rates for $k=\lfloor\sqrt N\rfloor$. The one-site remark records the reviewer's and author's comparison with the accepted uniform-rate corollary.
- **m4.** The proof identifies the block estimate, the support-rank reduction and the source of each counting inequality. Statement 4 cites the equations for the retained particle's exact mean and the condensate resolution of the identity.
- **m5.** The circle calculation derives $F_n=nF(|x|)$ from the accepted cost identity and independent preparations.
- **m6.** Statement 7 gives the certificate first and checks the row statistics, the attaining vector and the operator bound in three steps. It derives $uv/9$ by counting overlap in three slots.
- **m7.** Statement 4 identifies the independent column permutations that make every one-particle-per-column marginal a row marginal.
- **m8.** Statement 2 gives the two-site, three-particle counterexample to the lower entropy inequality under whole-row symmetry alone.
- **m9.** Statement 1 identifies the Fock sector, Statement 3 refers directly to its minima, and Statement 4 identifies the left side as the quantity vanishing at $k=1$.
