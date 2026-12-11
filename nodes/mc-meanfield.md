---
id: "mc-meanfield"
title: "What a few sites can tell us about formation"
status: "draft"
depends: "[mc-ladder]{.node}, [sh-reference]{.node}, [bo-lastparticle]{.node}, [bo-formation]{.node}, [bo-limits]{.node}, [rf-duality]{.node}, [fd-fock]{.node}, [in-ecost]{.node}, [in-msw]{.node}."
source: "nodes/mc-meanfield.md"
---

Eight rungs can carry a pure state in which Alice sees three independent fair bits on *any* three sites. Reading all eight gives her only four bits of entropy. A second pure state gives exactly the same density matrix on every three whole rungs and gives Alice eight bits. Statement 2 constructs both with real amplitudes. Repeating the construction at larger sizes hides half a bit per rung from any fixed number of sites.

A pair energy averaged over a complete graph cannot tell these states apart. The formation cost can. A different example, from a quantum channel and its complex conjugate, makes the complete-graph product preparation strictly too expensive. The parameter taken large in this conclusion counts *sites*. The number of bosons used to read the entropy of a fixed block has a different limit.

**Status and provenance.** Draft deductions for review. The exchangeable-state bound, the channel violations and the additive classes below are literature inputs. The finite estimates, entropy comparison and flag calculation are given with their proofs. The finite checks at the end use a separate data file. No numerical solution of a nonadditive formation roof is used.

## The complete graph

::: {.hyp #H1}

There are $n\ge k\ge1$ distinguished sites with space $\mathbb C^d$. The same Hermitian matrix $h$ is placed on each $k$-element subset, with equal weight. Its slots are interchangeable, or equivalently we average over all *ordered* injections when placing it. Write $H_n/n=\binom nk^{-1}\sum_{|J|=k}h_J$ with the slot-symmetrised $h$. The optional constraint fixes the mean of the one-site density matrices to $\gamma$. Requiring every site to have that marginal gives the same minimum.

:::

::: {.statement title="1. Product powers, and mixtures at a prescribed mean"}

Put $f(\sigma)=\operatorname{Tr}(h\sigma^{\otimes k})$, with $\sigma$ any one-site density matrix, including mixed ones. The unrestricted least energy density $e_n$ satisfies
$$
0\le \min_\sigma f(\sigma)-e_n
 \le \|h\|_\infty\min\{2,4d^2k/n\}.
$$
With the constraint in [H1]{.usehyp}, replace $\min f$ by the lower convex envelope
$$
f_{\rm cvx}(\gamma)=\min_{\int\sigma\,d\nu=\gamma}\int f(\sigma)\,d\nu .
$$
For $1\le k<n$ the error is at most $\|h\|_\infty$ times
$$
\min\left\{2,\;2k(k-1)\frac{d^2-1}{n+d^2-1}
                   +\frac{4d^2k(k-1)}{n-1}\right\}.
$$
For $k=n$ the trivial factor $2$ suffices, and for $k=1$ the constrained error is zero. There is no dependence on the least eigenvalue of $\gamma$. The proposal that a single constrained power always suffices is false.

:::

::: proof

::: {.step #s1}

Average an optimal state over all site permutations.

::: pf

The energy and the mean marginal are invariant. After averaging, each marginal is the mean and the energy is $\operatorname{Tr}(h\Gamma^{(k)})$ on the first $k$ sites. Conversely, every power has energy $f(\sigma)$, and its mixtures realise the required upper bounds. The stated minima exist by compactness of the density matrices and of the convex hull of the graph of $f$.

:::
:::

::: {.step #s2}

Approximate the $k$-site density matrix.

::: pf

The finite de Finetti theorem says that after discarding sufficiently many sites of a permutation-invariant state, the remaining sites look like a mixture of independent identical preparations. The mixture may retain a common random label. Christandl–König–Mitchison–Renner, Thm. II.7, gives error $2d^2k/n$ in their **half** trace norm. Doubling gives the displayed full-norm constant. Here $\|h\|_\infty$ is the largest absolute eigenvalue, and the full trace norm is the sum of singular values. The change in the reading of $h$ is at most $\|h\|_\infty$ times this norm, and every such mixture has reading at least $\min f$. The distance between two density matrices is at most $2$. [Thm. II.7 and the convention before Thm. II.2](../refs/christandl-2006-one-and-a-half-finetti-quant-ph-0602130/paper.pdf)

:::
:::

::: {.step #s3}

Keep the one-site mean exact.

::: pf

Purify $\Gamma$ by writing $\sqrt\Gamma$ as a vector with matrix entries in the site basis and its conjugate. Its norm squared is $\operatorname{Tr}\Gamma=1$. A permutation acts on both indices by conjugation and fixes this vector. Regrouping each site with its auxiliary site gives a symmetric vector on $n$ copies of a $d^2$-dimensional space. [bo-lastparticle]{.node}, Statement 1, applied there, gives a law of rays with exactly the purified one-site marginal as mean, and the second displayed error for the $k$-site marginal. Trace the auxiliary system out of each ray to obtain a law of $\sigma$. Partial trace preserves the stated mean and contracts the full trace norm (test against $h\otimes I$). Testing against $h$ as in the previous step gives the constrained bound. This uses the purification in Lemma II.5 of the same reference.

:::
:::

::: {.step .qed}

A shared bit survives a marginal constraint.

::: pf

For a qubit let $Z$ have eigenvalues $+1,-1$. With $h=-Z\otimes Z$, $\gamma=I/2$, the fair mixture of the all-zero and all-one strings has energy $-1$, the least eigenvalue. The only power with that marginal gives $-(\operatorname{Tr}Z\gamma)^2=0$. A single power is exact in the constrained limit precisely at points where $f(\gamma)=f_{\rm cvx}(\gamma)$. Slot symmetry also matters. If an ordered interaction $Z\otimes I-I\otimes Z$ is placed only in increasing index order, every power gives zero. Giving the first half of an even chain spin $-1$ and the second half $+1$ gives $-n/(n-1)$.

:::
:::
:::

**Closest result.** Raggio–Werner, Theorems II.3 and II.4, give the thermodynamic pressure as a one-site variational problem and describe the limiting equilibrium states for a larger class of permutation-invariant Hamiltonians, including an auxiliary system. With trivial auxiliary system and tracial reference, sending inverse temperature to infinity gives the unrestricted ground-energy principle here (the entropy correction per site is bounded by $\log d$ divided by inverse temperature, in consistent units). Statement 1 gives its fixed-$k$ finite-size version and imposes an exact mean. Lewin–Nam–Rougerie, Thm. 2.1, Eq. (2.7), is the related bosonic approximation. The abstract of Fannes–Spohn–Verbeure’s *Equilibrium states for mean field models* describes limiting Gibbs and equilibrium states and applies the result to the Dicke maser model. Its full text could not be retrieved. [Raggio–Werner, pp. 984–985](../refs/raggio-1989-general-mean-field/paper.pdf) · [Lewin–Nam–Rougerie](../refs/lewin-2013-definetti-bosonic-1310.2200/paper.pdf)

## The energy that the ladder minimises

::: {.hyp #H2}

The rung $A_jB_j$ has finite-dimensional spaces, $V=\operatorname{supp}\rho$, and the law $\mu$ of the pure block ray $\Psi$ has mean $\rho^{\otimes n}$. Entropy is in bits. Write $S_j=S(A_j)_\Psi$ and $T=\sum_j S_j-S(A^n)_\Psi$.

:::

By [mc-ladder]{.node}, the energy per site is the minimum over $\mu$ of $\int(\sum_j S_j-T)\,d\mu/n$. The free minimum is $E_F(\rho)$ per site, also the minimum for product preparations with arbitrary correlations in the labels. The entire block mean is fixed. A linear observable of that mean, of any body order, has the *same* expectation for every feasible preparation. The energy is linear in the **law**, and nonlinear in each conditional density matrix.

The boson construction gives a linear operator for each finite replica number. At fixed $n$, put $N$ replicas of the **whole block** in $\operatorname{Sym}^N(V^{\otimes n})$. Hold its one-replica state at $\rho^{\otimes n}$. The Schur yield observable reads the type $\lambda$ of Alice’s $N$ copies of $A^n$ under permutations. It assigns $N^{-1}\log_2 f^\lambda$, where $f^\lambda$ is the dimension of one irreducible copy of that type. Such a copy has no smaller nonzero subspace preserved by all permutations. For $N=2$ both swap signs have dimension one. Its least reading tends to $F_n(\rho)$ by [bo-formation]{.node}, Statement 1. The group $S_N$ exchanges whole replicas, and the commuting $S_n$ permutes the sites simultaneously in every replica, on both legs. A site permutation may be averaged on the *preparation law* while retaining the outcome. Neither operation turns the block yield into a fixed-order interaction across sites. The order of limits for this observable is in [bo-limits]{.node}, Statement 2.

::: {.statement title="2. Identical small marginals, an extensive entropy difference"}

For every odd $m\ge3$ set $n=2^m$ and $D=2^{(m+1)/2}$. There are two real pure states on the house ladder whose reductions on **every set of fewer than $D$ whole rungs** agree, and are products of the mixed logical state $I/2$. Alice's reductions there are independent fair bits, with trace error zero. Her total correlations on the two states are respectively $n/2$ and $0$. Consequently even an arbitrary function of all those marginal matrices incurs worst-case error at least $1/4$ in approximating $T/n$.

:::

::: proof

::: {.step #p2-s1}

Make a family of binary strings with hidden parity checks.

::: pf

Index the sites by the $m$-bit words. The following evaluation codes are the binary Reed–Muller codes. Let $C$ be the set of truth tables of binary multilinear polynomials of degree at most $t=(m-1)/2$. Arithmetic is modulo two. For instance, for $m=3$ these are constants plus linear functions on the eight points. Distinct multilinear monomials are independent as functions (evaluate on indicator vectors in order of increasing subset size). Pairing each subset of variables with its complement gives $\sum_{j=0}^t\binom mj=n/2$ monomials. The binary inner product of two codewords counts their common ones modulo two. It vanishes modulo two because their polynomial product has degree at most $2t<m$ and the sum of each such monomial over the cube is even. By dimension, $C=C^\perp$, where $C^\perp$ consists of all parity checks on $C$.

:::
:::

::: {.step #p2-s2}

Every nonzero word has at least $D$ nonzero entries.

::: pf

A nonzero multilinear polynomial of degree at most $t$ on $m$ bits has at least $2^{m-t}$ ones. Constants give the base case. Split its values on the last bit as $a,a+b$, with $\deg b\le t-1$. If $b\ne0$, their weights sum to at least the weight of $b$, at least $2^{m-t}$ by induction. If $b=0$, double the weight of $a$ (when $t=m$ the lower bound one is immediate). A monomial of degree $t$ attains the bound. This proves it for both $C$ and its parity checks.

:::
:::

::: {.step #p2-s3}

Put the same word on Alice and Bob.

::: pf

Write a logical $|x\rangle$ for $|x\rangle_A|x\rangle_B$. Take the uniform superposition over $C$. Its reduction on $J$, $|J|<D$, is diagonal because two words agreeing outside $J$ have difference of weight less than $D$. Projection onto $J$ is surjective, since a missing binary linear direction would supply a nonzero parity check supported inside $J$. Every projection fibre has the same size, proving the claimed uniform diagonal. Alice's full leg is uniform on $2^{n/2}$ words, giving $T=n-n/2$.

:::
:::

::: {.step .qed}

Flatten all the amplitudes without changing any of those marginals.

::: pf

Write a basis of $C$ as the rows of a binary matrix and choose $n/2$ independent columns as information positions. After reordering, the words are $(u,uG)$ for all binary $u$ of length $n/2$. On each of the other logical rungs apply the real Hadamard matrix $(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix})/\sqrt2$. The amplitude of $(u,v)$ becomes $2^{-n/2}(-1)^{(uG)\cdot v}$. Alice now has uniform probabilities on all words, so $T=0$. Each small rung marginal was the identity on the logical space and is fixed by these rung unitaries. Comparing the two readings gives the worst-case error by the triangle inequality. Even if each site contains $L$ replicas of its rung, the reduced condensate on $J$ is the $L$th tensor power of the same marginal in both examples, for every $L$. These are legitimate conditional rays, for example in preparations of the logical $(I/2)^{\otimes n}$: extend either to an orthonormal basis and mix it uniformly.

:::
:::
:::

## A truncation that can be minimised

::: {.statement title="3. Fixed-size entropy readings have the one-site limiting cost"}

Under [H2]{.usehyp} replace $T/n$ by the average of $T_J/k$ over uniform $k$-subsets $J$, where $T_J=\sum_{j\in J}S_j-S(A_J)$. For $k=2$ this is half the average pair mutual information, the excess of the two single-site entropies over their joint entropy. The truncated cost per site is
$$
e_{n,k}^{S}=\min_\mu\,\mathbb E_{\mu,J}\,S(A_J)/k .
$$
Its product-preparation minimum is $E_F(\rho)$, and for fixed $k$ its unrestricted minimum tends to the same value as $n\to\infty$. At $k=n$ it equals $F_n/n$. Fixed-$k$ entropies are local functions, but **not** observables of a single specimen as required by Statement 1. For example, a fair mixture of the classical pair $00$ and $11$ has one bit of mutual information, whereas each component has zero.

:::

::: proof

::: {.step #p3-s1}

Read a small number of randomly chosen sites to reveal a common label.

::: pf

Here are finite constants for the nonlinear claim. Set $d_A=\dim A$, $M=2d_A^2$, $C=d_A^{5/2}$ and
$$
u=\min\left\{1,\;\frac{C^k}{2}
 \sqrt{\frac{2\ln 2\,\binom{k}{2}\log_2 M}{n-k+1}}\right\},
\qquad
g_D(u)=u\log_2 D+(1+u)h_2\bigl(u/(1+u)\bigr).
$$
For a **fixed** conditional ray, consider the hypothetical classical outcomes $X_j$ of a measurement of Alice at every site. Use the same measurement everywhere. Take a Hermitian Hilbert–Schmidt orthonormal basis $B_a$ of the $d_A^2$ matrices (for instance the diagonal units and normalised real and imaginary off-diagonal pairs). Choose $a$ uniformly and record a sign with effects $(I\pm B_a)/2$. The full outcome $(a,\pm)$ has $M$ values. The difference of the sign probabilities multiplied by $d_A^2$ gives $\operatorname{Tr}B_a\tau$. Hence the law determines the density matrix $\tau$. The reconstruction matrix for each outcome is $\pm d_A^2 B_a$, of trace norm at most $C$. Tensoring this formula on $k$ sites bounds the full trace norm difference of two states by $C^k$ times the ordinary $\ell^1$ distance of their measured laws.

:::
:::

::: {.step #p3-s2}

After conditioning, a random $k$-tuple is close to its conditional product.

::: pf

Randomly order the sites. Reveal a prefix of length $\ell$ chosen uniformly from $0,\ldots,n-k$, then take the next $k$ as $J$. Include the site indices in the conditioning and physically measure only the prefix. Let $a_l$ be the mean conditional Shannon entropy of the next outcome after $l$ preceding outcomes, averaging over these distinct indices. The $a_l$ decrease between $\log_2 M$ and zero, by conditioning and uniform sampling. By the chain rule, the mean relative entropy, in bits, of the conditional law on $J$ from the product of its conditional marginals at fixed indices is
$$
\mathbb E_\ell\sum_{b=0}^{k-1}(a_\ell-a_{\ell+b})
 \ \le\ \binom{k}{2}\log_2 M/(n-k+1).
$$
For each $b$ the sum telescopes with at most $b$ initial terms. Classical Pinsker's inequality bounds the square of the $\ell^1$ distance by $2\ln2$ times the relative entropy in bits. Reconstruction and the concavity of the square root now bound the mean **half** trace distance between the conditional Alice state on $J$ and the product of its conditional single-site states by $u$. This proof uses the conditioning idea of Brandão–Harrow, Theorem 2 and Eq. (74), and keeps the site indices because an individual preparation ray need not be symmetric. For a qubit the sign tests can be taken in the Pauli basis with identity. [Brandão–Harrow, §4](../refs/brandao-2012-local-definetti-1210.6367/paper.pdf)

:::
:::

::: {.step #p3-s3}

Convert the distance into a cost bound while keeping the rung constraint.

::: pf

For two $D$-dimensional states at half trace distance $v$, their entropy difference is at most $g_D(v)$. To see this, add the negative or positive part of their difference to the corresponding state to make the same positive operator of trace $1+v$. Divide by that trace and use the entropy-of-mixture bounds (between the mean component entropy and that mean plus the Shannon entropy of the label). This gives $v\log_2 D+(1+v)h_2(v/(1+v))$. The function is increasing and concave, including at zero. Apply this bound conditionally with $D=d_A^k$ and average. Entropy is concave, so measuring the prefix and forgetting its outcome can only increase the mean entropy on $A_J$. For each unmeasured rung $j$, the conditional $S(A_j)$ is at least the formation of its *conditional rung state*, by refining that state into rays and using entropy concavity. Averaging the conditional rung over outcomes and preparation rays gives $\rho$ for each fixed choice of distinct sites. Convexity of formation therefore gives at least $E_F(\rho)$ for each such term. Combining the inequalities gives $e_{n,k}^{S}\ge E_F(\rho)-g_{d_A^k}(u)/k$.

:::
:::

::: {.step .qed}

A product preparation attains the upper bound.

::: pf

On a product ray the entropy on $J$ is the sum of its local entropies. Each position occurs with probability $k/n$, so the product minimum in [mc-ladder]{.node} gives $E_F(\rho)$ for every $n,k$. The lower error tends to zero at fixed $d_A,k$. Also $e_{n,k}^{S}\ge F_k/k$: the marginal preparation on a fixed $J$ has mean $\rho^{\otimes k}$, and refining each mixed rung-block state into rays can only lower its mean Alice entropy.

:::
:::
:::

**Which truncations obey Statement 1?** Any linear pair or $k$-site observable averaged over all subsets does, with the value in Statement 1. A polynomial cost in the matrix entries of a $k$-site density matrix can be made such a reading on a fixed number $L$ of replicas per site: each monomial of degree $l\le L$ is a linear reading on $l$ tensor copies, padded by identities. Polynomial approximation of $-x\log_2 x$ on $[0,1]$ followed by tracing gives uniform approximations to each fixed-dimensional marginal entropy. In the enlarged space Statement 1 applies to the ordinary unconstrained Hamiltonian or its one-site constrained version. The replicated preparations have additional constraints, so their truncated roof value follows from Statement 3, not from dropping those constraints.

There are two distinct senses of correlation order. Statement 2 precludes uniform fixed-order recovery of the full density. Statement 3 shows that this specified sequence of uniformly sampled fixed-order truncations loses any limiting binding. Yet once $F_2<2E_F$ one may repeat independent *pairs* forever and retain the same positive saving per site. Even randomising the pairing with its label retained leaves this saving. Thus positive binding does not require entanglement in blocks of diverging size. A uniformly sampled pair lands in the same prescribed block with probability $1/(n-1)$ for even $n$.

## A strict saving on identical sites

::: {.statement title="4. A local flag converts any unlike-pair violation"}

There exist finite bipartite states $\alpha,\beta$ with $\Delta=E_F(\alpha)+E_F(\beta)-E_F(\alpha\otimes\beta)>0$. After padding their local spaces and putting their fair flag on Alice, the single state $\omega$ satisfies
$$
b(\omega)\ \ge\ b_2(\omega)\ \ge\ \Delta/4>0.
$$
Here $\Delta$ is a **formation** deficit in bits. The exact two-site flag identity also includes the two same-flag deficits.

:::

::: proof

::: {.step #p4-s1}

Obtain an unlike-pair violation from a channel theorem.

::: pf

A channel is a linear map on states realised by an isometry to an output and an environment, followed by forgetting the environment. Its least output entropy is the minimum over pure inputs. Hastings, Thm. 1, Eqs. (6)–(12), gives channels $\Phi,\bar\Phi$ whose joint minimum is strictly below the sum of the separate minima. Shor, Thm. 1, (i) $\Leftrightarrow$ (iii), identifies the *universal* equality for channel minimum entropy with the *universal* equality for product-state formation. Hence some $\alpha,\beta$ violate the latter. Independent pure ensembles give the upper inequality for any product, so the violation has exactly the sign stated. [Hastings](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf) · [Shor](../refs/shor-2003-additivity-quant-ph-0305035/paper.pdf)

:::
:::

::: {.step #p4-s2}

A local flag costs the weighted mean.

::: pf

Embed each party in spaces of the larger of the two respective dimensions. An isometry preserves Schmidt probabilities and maps ensembles both ways on the occupied space. For any orthogonal classical labels on Alice and any probabilities $p_i$ set $\zeta=\sum_i p_i|i\rangle\langle i|\otimes\zeta_i$. Flagged optimal ensembles give $E_F(\zeta)\le\sum_i p_iE_F(\zeta_i)$. Conversely take any pure ensemble of $\zeta$ and measure the flag on each atom. Conditional nonzero branches are pure, and in flag $i$ average to $\zeta_i$. Before the measurement Bob's state is the mixture of his branch states. Its entropy is at least their mean by concavity. Average over rays and use the definition of each branch roof, giving the reverse inequality.

:::
:::

::: {.step #p4-s3}

Two independent flags give four sectors.

::: pf

Take $p_0=p_1=1/2$, $\zeta_0=\alpha,\zeta_1=\beta$ and call the state $\omega$. Use the previous step once for $\omega$ and once for the ordered pair of flags on $\omega^{\otimes2}$. The unlike sectors have the same roof because simultaneous swaps on Alice and Bob are local unitaries. Writing $\delta(\xi)=2E_F(\xi)-E_F(\xi^{\otimes2})\ge0$, subtraction gives
$$
2E_F(\omega)-E_F(\omega^{\otimes2})
   =\tfrac14\delta(\alpha)+\tfrac12\Delta+\tfrac14\delta(\beta).
$$

:::
:::

::: {.step .qed}

Repeat blocks of two.

::: pf

Divide by two to obtain $b_2$. The cost formula $E_C=\inf_n F_n/n$ gives $b\ge b_2$. This supplies the details of the flag argument in [sh-reference]{.node}, “Derivation from the cited existence result”. It bounds the true energy density strictly below the product-preparation minimum of [mc-ladder]{.node}.

:::
:::
:::

**Which state, and which dimensions?** Write $W:\mathbb C^s\to A\otimes B$ for the channel isometry with Alice its output. For a Bell input on two copies of the input space, the two rung marginals of the dilated pure state are the normalised range projections $WW^\dagger/s$ and $\bar W\bar W^\dagger/s$ for a conjugate pair. Each one-site roof is at least the corresponding minimum output entropy, since every pure vector in a decomposition is in the image. When the Bell output entropy is below the sum of the two minima, the pure state therefore violates strong superadditivity, the inequality that its cost be at least the sum of its two marginal roofs. Pomeransky's theorem in §IV, Eqs. (33)–(34), shows that equality on the **product of those particular marginals** would imply strong superadditivity on this pure state. Thus the range projections themselves can be used in Statement 4. When the violating Bell test uses identical channels, one can take the same isometry twice and obtain identical marginals directly. In quant-ph/0206148, Matsumoto–Shimono–Winter identify in Thm. 1, Eq. (7) and its proof the roof on the isometry image with the minimum average channel entropy at a fixed average input. [Pomeransky](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf) · [Matsumoto–Shimono–Winter](../refs/matsumoto-2002-additivity-holevo-eof-quant-ph-0206148/paper.pdf)

**Published estimates and later preprints (cited, not computed here).** Logs in this paragraph taken from natural-log channel estimates are converted into bits by division by $\ln 2$. The dimensions refer to one channel. In the cited sources $S_{\min}$ means the least output entropy of that channel.

- Hastings takes a mixture of $D$ randomly chosen unitaries in dimension $s$, with $s$ sufficiently large after $D$. Eqs. (10)–(11) give a Bell-input deficit at least $(\ln D/D-2\delta S_{\max})/\ln2$, where $\delta S_{\max}=c_1/D+\operatorname{poly}(D)O(\sqrt{\ln s/s})$ in nats. The environment can have dimension $D$ and the flagged rung dimensions can be taken as $2s$ by $D$. There is positive probability of a violation. Fukuda–King–Moser, Prop. 3, use the sufficient one-use threshold in Eq. (2.15). They bound the least number of terms meeting it by $d_{\min}<3.9\cdot10^4$ and the least matrix size meeting it by $n_{\min}<7.8\cdot10^{32}$, optimising each separately. Their supremal channel deficit exceeds $9.5\cdot10^{-6}/\ln2$ bits. [Hastings, Thm. 1](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf) · [Fukuda–King–Moser, Prop. 3](../refs/fukuda-2009-hastings-0905.3697/paper.pdf)
- Brandão–Horodecki, Thm. I, Eqs. (10)–(12), take output size $q$ and an input/environment size tending to infinity at fixed $q$. Their lower bound is $(\ln q-2c)/(q\ln2)$ bits with probability tending to one, and one may use $c=1333$. Aubrun–Szarek–Werner, Thm. 1 and Prop. 3, use a random isometry from dimension $c q^2$ into $q$ by $Cq^2$ for suitable universal constants. The comparison below Eq. (7) gives a saving at least of order $(\ln q)/q$ at large $q$. [Brandão–Horodecki](../refs/brandao-2009-elementary-hastings-0907.3210/paper.pdf) · [Aubrun–Szarek–Werner](../refs/aubrun-2010-hastings-1003.4925/paper.pdf)
- Belinschi–Collins–Nechita, Thms. 1.2 and 6.3, reach output size $183$ in their asymptotic random-isometry/Bell test. A different parameter regime approaches one bit. Leung–Lovitz–Nechita–Wu, Prop. VI.1 and Appendix C (preprint), obtain output size $182$ in a different random ensemble, with a limiting Bell comparison exceeding $477/(10^6\ln2)$ bits. Neither threshold is a universal lower bound. [Belinschi–Collins–Nechita](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf) · [Leung et al.](../refs/leung-2026-output-2607.15210/paper.pdf)
- **A deterministic example is now available.** Shou–Gorshkov, Thm. 1.1 and Props. 4.2–4.3 (September 2026 preprint), specify a deterministic channel with input dimension $d_0=3\cdot2^{5268390106224805281791998}$, output dimension $q=2^{32}$ and two **identical** uses. Its Bell witness saves more than $g_0=3/(2^{34}\ln2)$ bits against twice its minimum. Their stronger Thm. 1.3, Eq. (1.7), obtains arbitrarily large **channel** gaps with larger dimensions. Their matrices are defined by formula, far too large to assemble here. Shor’s equivalence gives existence of a formation deficit. Statement 5 gives a quantitative conversion. [Shou–Gorshkov, Eqs. (1.3)–(1.7), (4.15)–(4.19)](../refs/shou-2026-constructive-2609.23946/paper.pdf)

::: {.hyp #H3}

Let $\Lambda$ map $d$ input dimensions to $q$ output dimensions and suppose every output has eigenvalues at least $\eta/q$, with $0<\eta<1$. Put $L=\log_2(q/\eta)$ and $P=|\Omega_d\rangle\langle\Omega_d|$, the projector onto $d^{-1/2}\sum_i|ii\rangle$. Suppose $2S_{\min}(\Lambda)-S(\Lambda^{\otimes2}(P))\ge g>0$.

:::

::: {.statement title="5. An explicit identical-state formation bound from a Bell witness"}

Under [H3]{.usehyp}, for any isometry $W$ implementing $\Lambda$, the state $\omega=W(I/d)W^\dagger$ obeys
$$
2 E_F(\omega)-E_F(\omega^{\otimes2})\ \ge\ \frac{g^2}{2Ld^2},
\qquad b(\omega)\ge b_2(\omega)\ge\frac{g^2}{4Ld^2}.
$$
For the preceding explicit channel $\Phi$, take $\Lambda(X)=(1-\eta)\Phi(X)+\eta\operatorname{Tr}(X)I/q$, $\eta=2^{-128}$, $d=d_0$, $g=g_0/2$, $L=160$. Alice has dimension $q$ and Bob may be taken to have dimension $dq$. This is an analytic lower bound for a specified state. The optimal roof and the smallest size giving binding are undetermined.

:::

::: proof

::: {.step #p5-s1}

Bound the cost of any nearby pure input using an optimal ensemble.

::: pf

Write $F=E_F(\omega)$ and take a finite optimal ensemble of unit input vectors $v_i$ with weights $p_i$ and mean $I/d$. Write $\tau_i=\Lambda(P_{v_i})$. On input space let $W_0$ be a Hermitian matrix supporting the roof at $I/d$. Its expectation is below the cost on every pure vector and $\operatorname{Tr}W_0/d=F$. It exists because the mean is interior and the roof finite ([rf-duality]{.node}, supporting-plane statement). Every optimal atom is a contact. Define $Q_i=\Lambda^*(-\log_2\tau_i)$, where the adjoint moves an output observable back to the input without changing its expectation. For every $v$, nonnegativity of relative entropy (the inequality $\operatorname{Tr}\sigma(\log\sigma-\log\tau)\ge0$ for states, with $\tau>0$) gives $S(\Lambda(P_v))\le\langle v|Q_i|v\rangle$, with equality at $v_i$. Thus $Q_i-W_0$ is positive and kills $v_i$. Also $0\le Q_i\le L I$. The same cross-entropy bound at a product output uses $Q_{ij}=Q_i\otimes I+I\otimes Q_j$, since the logarithm of a tensor product is a sum. In particular $0\le Q_{ij}\le 2LI$.

:::
:::

::: {.step #p5-s2}

Insert a Bell ray into a feasible two-site preparation.

::: pf

Set $R=I/d^2$, $K=I-aP$, $0\le a\le1$. Use the unnormalised rays $K(v_i\otimes v_j)$ with their original weights $p_ip_j$ (squared norm becomes part of the weight). They have mean $KRK=R-(2a-a^2)P/d^2$. Fill the missing weight with the Bell ray. Both the filter and the rays here act on input space, and $W^{\otimes2}$ carries this ensemble to one of $\omega^{\otimes2}$.

:::
:::

::: {.step #p5-s3}

Estimate the resulting average entropy.

::: pf

Write $u_{ij}=v_i\otimes v_j$ and $H=W_0\otimes I+I\otimes W_0$. The filtered contribution is at most the weighted sum of $\langle u_{ij}|KQ_{ij}K|u_{ij}\rangle$, by the first step applied to normalised filtered vectors and then multiplied by their weights. The constant term is $2F$. For the linear term $Q_{ij}u_{ij}=Hu_{ij}$, hence its average is $-2a\,\operatorname{Re}\operatorname{Tr}(RHP)=-4aF/d^2$, using the Bell ray's maximally mixed marginals. The quadratic term is at most $2La^2\operatorname{Tr}(RP)=2La^2/d^2$. Denote the added ray's entropy by $s_*$. Its contribution is $(2a-a^2)s_*/d^2$. Since $2F-s_*\ge 2S_{\min}(\Lambda)-s_*\ge g$, the saving is at least $(2ag-2La^2)/d^2$. Taking $a=g/(2L)\le1$ gives the bound.

:::
:::

::: {.step .qed}

The small extra noise makes the constants finite.

::: pf

Mixing a state with $I/q$ can only increase its entropy. At two sites expand the two independent noise choices into four branches. Their label entropy is $2h_2(\eta)$ and the total probability of any noise is at most $2\eta$, with output entropy at most $2\log_2 q$. Thus the Bell reading increases by at most $2h_2(\eta)+4\eta\log_2 q\le 388\eta<g_0/2$, using $h_2(\eta)\le\eta\log_2(e/\eta)$. The one-site eigenvalue floor and the specified $g,L$ follow. To construct $W$ without choosing unknown optimal states, form the positive matrix with blocks $\Lambda(|i\rangle\langle j|)$ (the channel's Choi matrix). Reshape columns of its positive square root into $q$ by $d$ matrices $K_l$ so that $\Lambda(X)=\sum_l K_l X K_l^\dagger$. Then $Wv=\sum_l K_l v\otimes |l\rangle$ is an isometry by trace preservation. It uses at most $dq$ labels. Only the proof of its cost bound uses an optimal ensemble. The conversion of a Bell deficit into this lower bound is a draft deduction here, following the supporting-plane idea of Shor §6 and Pomeransky §IV.

:::
:::
:::

## When there is no binding

::: {.statement title="6. The one-site supporting plane tests additivity at a given state"}

Work on $V=\operatorname{supp}\rho$. Let $H$ satisfy $\langle v|H|v\rangle\le s(v)$ for all unit $v\in V$ and $\operatorname{Tr}H\rho=E_F(\rho)$. Such a supporting plane exists by [rf-duality]{.node}, Statement 3. For each fixed $n$, $F_n=nE_F(\rho)$ if and only if every unit $\Psi\in V^{\otimes n}$ with rung marginals $\tau_j$ satisfies
$$
T(\Psi)\le\sum_j\bigl[S_j(\Psi)-\operatorname{Tr}(H\tau_j)\bigr].
$$
In particular, the stronger support condition obtained by replacing $\operatorname{Tr}(H\tau_j)$ by $E_F(\tau_j)$ suffices for all states on that support. This test involves block rays of every size to conclude $b=0$. It is not a classification by one-site dimension.

:::

::: proof

::: {.step #p6-s1}

Integrate the proposed inequality.

::: pf

Subtract $T$ from the sum of the $S_j$. The resulting statement is $s(\Psi)\ge\langle\Psi|\sum_j H_j|\Psi\rangle$. Integration over any preparation with mean $\rho^{\otimes n}$ gives $F_n\ge nE_F(\rho)$. The reverse bound is the product preparation. A one-site supporting plane lies below the entire roof by averaging its pure bound.

:::
:::

::: {.step #p6-s2}

At a contact, the entropy fixes the action of its supporting matrix.

::: pf

For a normalised ray $v$ with coefficient matrix $X$, put $\tau=XX^\dagger$. Define $B(v)=(-\log_2\tau)\otimes I$ on its occupied Alice space, setting the logarithm to zero on the kernel here. At a contact of a supporting matrix $H$, one has $Hv=\Pi_V B(v)v$. Indeed the normalised variation in a direction $u\perp v$ has entropy derivative $2\operatorname{Re}\langle u|B(v)v\rangle$. For positive eigenvalues this follows by differentiating $-\operatorname{Tr}\tau\log_2\tau$. The constant term drops by trace preservation. At a zero singular value of $X$ the perturbed singular value is $O(|t|)$ by the operator-norm perturbation bound, so its entropy contribution is $O(t^2|\log |t||)=o(|t|)$. Equivalently one can smoothly extend $-x\log_2 x$ below half the smallest positive eigenvalue, taking value and derivative zero at the origin, and use the usual trace derivative on that extension. The derivative of the contact difference vanishes along $u$ and $iu$, and its value along $v$ vanishes as well. This gives the vector equality. This is Pomeransky's contact equation (26)–(31) on the support. [Pomeransky, §III](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf)

:::
:::

::: {.step .qed}

Additivity makes the sum of the one-site planes a global lower bound.

::: pf

Take an optimal one-site ensemble with positive weights. Its rays span $V$, since its mean has range $V$. If $F_n=nE_F$, their independently weighted products form an optimal block ensemble. A block supporting matrix $H^{(n)}$ exists on $V^{\otimes n}$ and has contact at each product of those rays. On such a product $v_1\otimes\cdots\otimes v_n$, the logarithm of its Alice state on the occupied space is the sum of the local logarithms. By the contact equation, $H^{(n)}$ acts there exactly as $\sum_j H_j$. Projection onto $V^{\otimes n}$ gives the local compressions. The products span, so the two matrices agree everywhere. A block supporting plane is feasible on every block ray, giving necessity. This is the fixed-state, $n$-site version of the supporting-plane argument in Shor, §6, and Pomeransky, §IV.

:::
:::
:::

::: {.statement title="7. Three ways to pay for the correlations"}

The stronger condition of Statement 6 holds for supports with an entanglement-breaking partial trace, and for products of the antisymmetric supports $\bigwedge^{d-1}\mathbb C^d$ with the one-particle versus remaining-particles cut ($d\ge3$). There is also a state-specific test using additive minimum output entropy. The three mechanisms give $b=0$ for the states specified below.

:::

::: proof

::: {.step #p7-s1}

A measurement on one support destroys its entanglement with any reference.

::: pf

Here “entanglement-breaking” means the channel can be performed by a measurement followed by preparing a state depending on the result. Measuring a bit and writing its value is the smallest example. Refine the positive measurement effects into rank-one pieces. Apply the restricted partial trace on the first rung of a pure state of that rung and an arbitrary remaining bipartite block $ab$. The residual state on $ab$, conditioned on a fine result $l$, is pure, say $\nu_l$, and Alice's state on $Aa$ is $\sum_l p_l\eta_l^A\otimes(\nu_l)_a$. Concavity of conditional entropy $S(a|A)=S(Aa)-S(A)$ gives
$$
S(Aa)\ \ge\ S(A)+\sum_l p_l S((\nu_l)_a)
           \ \ge\ E_F(\tau_1)+E_F(\tau_{\rm rest}).
$$
The first inequality is strong subadditivity applied after adjoining the classical record, and the second uses the roof definition. Apply this inequality to a pure decomposition to extend it to mixed block states by convexity. Iteration then gives $s(\Psi)\ge\sum_j E_F(\tau_j)$, equivalently the stronger $T$ bound. The entropy inequality is Eq. (3) of [Ruskai’s review](../refs/ruskai-2002-entropy-quant-ph-0205064/paper.pdf). The same review gives the cross-entropy bound used in Statement 5 as Thm. 3, Eq. (16). This is Vidal–Dür–Cirac's unnumbered theorem, Eqs. (12), (16), (20)–(21). Shor's channel analogues are Thms. 1–2. [Vidal–Dür–Cirac](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf) · [Shor on entanglement-breaking channels](../refs/shor-2002-breaking-quant-ph-0201149/paper.pdf)

:::
:::

::: {.step #p7-s2}

A purity bound pays for every antisymmetric block.

::: pf

Here vectors change sign on swapping any two of $d-1$ letters, with dimension $d$ per letter. Alice holds the first letter. For $d=3$ a basis vector is $(|12\rangle-|21\rangle)/\sqrt2$. In the basis labelled by the one omitted letter the reduced channel is $X\mapsto(\operatorname{Tr}X\,I-X^{\mathsf T})/(d-1)$. Its pure outputs have $d-1$ equal nonzero eigenvalues, giving the constant one-site roof $\log_2(d-1)$ for every marginal. Matsumoto–Yura, Lemmas 2–3, bound the squared Hilbert–Schmidt norm (sum of squared eigenvalues, or purity) of every Alice block output by $\prod_j(d_j-1)^{-1}$. Jensen's inequality for $-\log_2$ with probabilities the eigenvalues gives $S(\xi)\ge-\log_2\operatorname{Tr}\xi^2$. Thus $s(\Psi)\ge\sum_j\log_2(d_j-1)$, just the stronger $T$ bound. This is their Prop. 2 and Thm. 1. Yura's earlier Lemma 2 and Thm. 1 give $n$ bits for $d=3$. For $d>3$ this statement concerns $d-1$ antisymmetric particles, a different support from two antisymmetric particles. [Matsumoto–Yura](../refs/matsumoto-2003-antisymmetric-cost-quant-ph-0306009/paper.pdf) · [Yura](../refs/yura-2003-antisymmetric-quant-ph-0302163/paper.pdf)

:::
:::

::: {.step #p7-s3}

The minimum output entropy can itself be a supporting plane.

::: pf

If a channel $\Phi$ has additive minimum output entropy on its powers, and the target $\rho$ on its isometry image is a mixture of one-use minimisers, then $E_F(\rho)=S_{\min}(\Phi)$ and every pure block costs at least $nS_{\min}(\Phi)$. Take $H=S_{\min}(\Phi)I$ in Statement 6. For a unital qubit channel (one preserving $I/2$) King, Thm. 1, Eq. (6), supplies the minimum-output inequality even with an arbitrary partner channel. The least entropy on the Bloch sphere is attained at antipodal ends of a longest output radius because a unital channel acts linearly on Bloch vectors and entropy decreases with their length. Every mixture of these input ends lifted to the isometry space has $b=0$. A qubit dephasing channel has the two basis poles as minimisers. Matsumoto–Shimono–Winter give this family in Example 5, Eq. (14). Their Thm. 3 also applies at capacity-optimal averages when Holevo capacities add. The Holevo quantity is the output entropy of the average less the mean output entropy, maximised over preparations. At a fixed average the subtracted optimum is the formation roof. King's channel theorem by itself gives no minimum-output certificate for averages outside the convex hull of minimisers. [King, Thm. 1](../refs/king-2002-unital-quant-ph-0103156/paper.pdf) · [Matsumoto–Shimono–Winter, Eq. (8) and Example 5](../refs/matsumoto-2002-additivity-holevo-eof-quant-ph-0206148/paper.pdf)

:::
:::

::: {.step .qed}

Pure and separable targets give the endpoints.

::: pf

For a pure target its powers have only that ray and the Alice entropies add. A separable target has a mixture of zero-cost product vectors across $A:B$. Their independent products give zero cost at every size and entropy is nonnegative. Statements 6–7 express these facts and the cited classes as inequalities between the on-site penalty and the correlation saving.

:::
:::
:::

**A broader two-qubit result (cited preprint).** Dong–Song–Ye–Adesso–Wang, Thm. 1, Eq. (3), applies the stronger inequality in Statement 6 to *any* distinguished pair of qubits against an arbitrary finite auxiliary bipartite block. For a pure global ray their supplemental Lemma 2, Eq. (S23), chooses local measurements of the two qubits such that the decrease of Alice’s entropy on average is at least the formation of that pair. The leftover pure rays average to the remaining block marginal, so their mean cost bounds its formation from above. Averaging this inequality over a decomposition gives Eq. (S24). Iterating gives the stronger $T$ bound and $b=0$ on every two-qubit support. This November 2026 preprint is a literature input, with no independent verification here of its matrix norm estimate. The circle also follows directly from the first step of Statement 7. [Dong et al., Thm. 1 and supplementary Lemma 2](../refs/dong-2026-two-qubit-cost-2611.40180/paper.pdf)

## Vector against matrix

::: {.statement title="8. The invariant vector is exactly the trace direction"}

On $\mathbb C^s\otimes\overline{\mathbb C^s}$ identify $e_i\otimes\bar e_j$ with the matrix unit $|i\rangle\langle j|$. Then $\Omega_s$ is $I/\sqrt s$, conjugation by $U$ is $U\otimes\bar U$, and contracting the two indices takes the trace. In the first ket–bra sector of [fd-fock]{.node}, the pair annihilator sends $\Omega_s$ to $\sqrt{s}$ times the vacuum. This vector lies in the orthogonal complement of the traceless, pair-free sector.

:::

::: proof

::: {.step #p8-s1}

Check the three identities on one matrix unit.

::: pf

Changing bases takes $|i\rangle\langle j|$ to $U|i\rangle\langle j|U^\dagger$, and tracing gives $\delta_{ij}$. Summing the $s$ diagonal units and dividing by $\sqrt s$ gives the identities. For $s=2$ the invariant vector is $(|00\rangle+|11\rangle)/\sqrt2$, and the traceless matrices are spanned by the three Pauli matrices. This is [fd-fock]{.node}, “One particle trace in Fock notation”.

:::
:::

::: {.step .qed}

Identify its role in the entropy comparison.

::: pf

In Hastings' ensemble, equal unitary choices in the two channels fix the same Bell input, so their weights combine on the same output vector. With choice probabilities $p_i$ that part has weight $\sum_i p_i^2\ge1/D$. The remaining $D(D-1)$ pure branches bound the entropy above by the Shannon entropy of the branch labels after merging equal choices. Hastings' sharper evaluation is Eq. (10), with the separate probabilistic single-use lower bound in Eq. (11). The invariance also holds for a single unitary, whose one- and two-use minima are both zero. The entropy at this single input already certifies a violation whenever it lies below the sum of the one-use minima. [Hastings, Eqs. (9)–(12), supplemental Lemma 1](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf)

:::
:::
:::

The ket and bra in the function representation label matrix indices. The two inputs of the channel test are independently addressable physical systems. Their shared representation gives the contraction identity above. An identification of the dynamics or of the two large-parameter limits would require additional hypotheses. Yaffe's 1982 abstract itself includes classical limits for vector **and** matrix models. The full article could not be retrieved here, and no theorem from it is used. For a concrete matrix model, expand a Hermitian $s$ by $s$ matrix $X$ in a trace-orthonormal Hermitian basis, with coordinates $x_a$ and conjugate momenta $p_a$ forming a matrix $P_{\rm mom}$ in the same basis. The invariant free oscillator $\operatorname{Tr}(P_{\rm mom}^2+X^2)/2=\sum_{a=1}^{s^2}(p_a^2+x_a^2)/2$ has a Gaussian ground state that is a product over these coordinates for every $s$. Factorisation requires specifying the degrees of freedom and the Hamiltonian. In the project, $N\to\infty$ at fixed $n$ recovers the block roof. Strict failure of product preparations occurs with $n$ counting sites, and already at $n=2$. [bo-formation]{.node} and [bo-limits]{.node} address the separate boson limit.

## On the circle

The logical ray $\cos(\theta/2)|00\rangle+\sin(\theta/2)|11\rangle$ costs $h_2((1+\cos\theta)/2)$. For $\rho=(I+zZ+xX)/2$ on the logical plane, [rb-formation]{.node}, Statements 1 and 4, give $E_F(\rho)=F(|x|)$ with $F(y)=h_2((1+\sqrt{1-y^2})/2)$. Statement 1 applies with $d=2$ on the logical qubit, even at the centre where its ferromagnetic constraint counterexample is real. For $h=+Z\otimes Z$, an even balanced classical string gives energy $-1/(n-1)$, while the power minimum is $0$. The finite calculation below gives the odd case as well.

Statement 2 uses this very plane on every rung. At the centre the code ray can spend $n/2$ bits of correlation and still costs $n/2$ bits, while a basis ensemble costs zero. On the whole disc tracing Bob measures the logical bit and returns its value on Alice. Statement 7 therefore gives $S(A_J)\ge E_F((P_\Psi)_J)\ge\sum_{j\in J}E_F(\tau_j)$ for the reduced state on any set of rungs of an atom (the mixed-state extension in its first step). Integrating gives $e_{n,k}^{S}=F(|x|)$ for **every** $n,k$. The optimal real chord products attain it even if complex preparations are allowed. Thus $F_n=nF(|x|)$, $b_n=b=0$, and the strict inequalities in Statements 4–5 require other supports. In Statement 6 at an interior logical target one may use the tangent to $F(|x|)$ in the $x$ direction because the complex one-site roof on this plane is $F(\sqrt{x^2+y^2})$ by [qb-formation]{.node}. The tangent underestimates that roof. At $x=0$ the zero plane suffices. Statement 8 in dimension two identifies the scalar identity direction and the three traceless Pauli directions also used to draw this circle.

## Finite checks

The [calculation](../src/mc-meanfield/check.py) writes [the data and parameters](../runs/mc-meanfield/checks.json). All operations use integers or rational fractions. There is no random seed or floating-point tolerance.

- **Pair interaction.** Summing $Z_iZ_j$ over edges gives $\bigl((\sum_i Z_i)^2-nI\bigr)/2$. The least density is $-1/(n-1)$ for even $n$ and $-1/n$ for odd $n$, while on a power the density is a square with minimum zero. The data cover eight sizes from three to 256 sites. For 256 sites the saving is $1/255$ and the unrestricted bound in Statement 1 is $1/8$. The [independent checks](../test/mc-meanfield/test_checks.py) compare the rational results with the closed formula and also enumerate the spin strings and sum their edges through eight sites.
- **Hidden entropy.** The script exhausts the two codes on eight and 32 positions and tests self-duality and fairness of each coordinate. On 32 positions it finds 65,536 words, minimum weight eight and $T=16$ bits. An independent check constructs the eight-position code directly from affine functions, applies the four local Hadamards using integer signs and evaluates every entry of every one-, two- and three-rung density matrix of both states. It also checks the two full Alice entropies. The generator rejects other code parameters, and the pair routine rejects nonintegers and sizes below two.
- A separate rational-matrix check of Statement 5 tests the Bell insertion weight and the linear term for a non-scalar supporting matrix. It also recomputes the input-dimension exponent from Shou–Gorshkov Eq. (4.19) and checks the noise budget by an integer inequality. The script header gives the reproduction command. The general size and formation bounds are analytic.

## Is this the natural form?

For an ordinary complete-graph energy, the object a few sites recover is a law of one-site states. Its mean can be fixed exactly. For formation the object a preparation pays for is the entropy *conditioned on its pure-state label*. Recovering the state after erasing that label already loses the optimisation. Statement 3 retains the label and still finds a difference between fixed subsets and the full block. For testing exactness at a particular state, Statement 6 asks whether the sum of the one-site supporting matrices stays below the cost of every block ray.

## Unresolved / failed

The single-power claim with a fixed marginal fails even for commuting pair energies. Literal mutual information is nonlinear. Locality of its arguments alone does not put it under the observable theorem. Exactness for every fixed truncation in the infinite-size limit does not force the same answer when $k=n$. The complete graph here means permutation symmetry and uniform choice of sites. No pair Hamiltonian generating the full entropy has been found, and Statement 2 rules out uniform approximation by bounded-order marginals.

The quantitative lower bound in Statement 5 uses deliberately small added noise and a very large input dimension. It leaves the optimal formation gap and the smallest violating rung dimensions undecided. The citations and new deductions have not undergone project review. The doubled index in the Bell ray supplies a representation identity. There is no derived matrix-model dynamics.

## Proposed dictionary entries

- For the complete-graph density, $(H_n/n)$ averages one fixed observable over distinct sites. With fixed one-site marginal its comparison class is a law of powers with that mean.
- $e_{n,k}^{S}$ is the least mean Alice entropy on a uniformly sampled $k$-subset of a prepared block, divided by $k$. The choice of sites is independent of the preparation law.
- Keep the symbols for a channel's minimum-output deficit and for the formation deficit $\Delta$ distinct. The channel parameters are independent of both the number $n$ of rungs and the number $N$ of bosonic replicas.

## References fetched

Each full-source directory below contains exactly the three reference files used here, named [paper.pdf]{.tt}, [paper.txt]{.tt}, and [abstract.txt]{.tt}. For Raggio–Werner the PDF combines the 24 original public ETH page scans and the text is ETH's separate page OCR. The arXiv PDFs were converted with pdftotext.

- [Raggio–Werner, general mean-field systems](../refs/raggio-1989-general-mean-field/paper.pdf) (ETH, DOI 10.5169/seals-116175).
- [Pomeransky, fixed marginal pair and strong superadditivity](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf).
- [Fukuda–King–Moser, Hastings' counterexamples](../refs/fukuda-2009-hastings-0905.3697/paper.pdf).
- [Brandão–Horodecki, channel entropy estimates](../refs/brandao-2009-elementary-hastings-0907.3210/paper.pdf).
- [Aubrun–Szarek–Werner, random subspaces](../refs/aubrun-2010-hastings-1003.4925/paper.pdf).
- [Belinschi–Collins–Nechita, almost one bit](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf).
- [Leung–Lovitz–Nechita–Wu, output dimension](../refs/leung-2026-output-2607.15210/paper.pdf).
- [Shou–Gorshkov, explicit channel](../refs/shou-2026-constructive-2609.23946/paper.pdf).
- [Shor, entanglement-breaking channels](../refs/shor-2002-breaking-quant-ph-0201149/paper.pdf).
- [King, unital qubit channels](../refs/king-2002-unital-quant-ph-0103156/paper.pdf).
- [Yura, three-level antisymmetric states](../refs/yura-2003-antisymmetric-quant-ph-0302163/paper.pdf).
- [Dong–Song–Ye–Adesso–Wang, arbitrary two-qubit states](../refs/dong-2026-two-qubit-cost-2611.40180/paper.pdf).

Only the [Fannes–Spohn–Verbeure abstract](../refs/fannes-1980-mean-field/abstract.txt) and the [Yaffe abstract](../refs/yaffe-1982-classical-limits/abstract.txt) were available from the publication records. The existing Diaconis–Freedman directory records an unavailable full text. The quantum finite-size theorem above uses the locally available Christandl et al. source. The other pre-existing sources, including Matsumoto–Shimono–Winter and Matsumoto–Yura, are linked at the statements using them.
