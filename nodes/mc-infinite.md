---
id: "mc-infinite"
title: "Preparing an infinite ladder"
status: "draft"
status_note: "Not yet reviewed"
depends: "[fd-ensembles]{.node}, [rf-duality]{.node}, [rf-continuity]{.node}, [sh-reference]{.node}, [in-ecost]{.node}, [rb-formation]{.node}, [qb-formation]{.node}"
---

At the centre of the rebit disc a source can toss a coin on every rung and prepare $|00\rangle$ or $|11\rangle$. Alice knows her entire string once she sees the coins. The same density matrices, on every finite interval, arise if the source tosses coins for $(|00\rangle+|11\rangle)/\sqrt2$ and $(|00\rangle-|11\rangle)/\sqrt2$ instead. Now Alice's entropy is one bit per rung even after she sees the coins. The infinite product state specifies all the experiments on finite intervals. A preparation specifies which of these two stories, or which other story, generated the data.

For a general rung the least mean upper density of Alice's entropy is exactly $E_C(\rho)$. One preparation attains it and has an ordinary limit almost surely. If the **law** must be unchanged by a one-site shift, its infimum is still $E_C$. A general stationary minimiser is an open point here. The proofs below are drafts. The finite cost theorem, spin-factor classification, subadditive ergodic theorem and measurement correspondence are literature inputs.

## States and preparations on the ladder

::: {.hyp #H1}

Each site $j\in\mathbb Z$ carries $D=A\otimes B$ of finite dimension $d=d_A d_B$. The rung state $\rho$ has support $V\subset D$, rank $r$ and positive eigenvalues $s_1,\ldots,s_r$. We keep both physical legs even when $V$ is smaller than $D$. Entropies are in bits. Write $I_m=[1,m]$, $L=\log_2 d_A$ and $F_m(\rho)=E_F(\rho^{\otimes m})$. The bilateral lattice permits an invertible shift. Our intervals grow to the right from a specified origin.

:::

::: {.statement title="1. Finite experiments specify the state, and pure block preparations exist"}

On a finite set $I$ the observables are the self-adjoint matrices on $D^{\otimes I}$. Their complex span is the full matrix algebra. To regard it as a matrix on more sites, tensor with identities. Complete the union in operator norm (the largest singular value). This is the infinite ladder algebra $\mathcal A$, called the *quasi-local algebra*. A state is a positive linear rule for expectations with value one on the identity. Equivalently it is one density matrix $\eta_I$ for every finite $I$, consistent under partial trace. The product state $\omega$ has $\omega_I=\rho^{\otimes I}$. A pure state is one which cannot be split as a nontrivial mixture of two distinct states.

A preparation is a Borel probability $\mu$ on the state space $K$, with $\int\eta_I\,d\mu=\omega_I$ for every finite $I$, and with probability one on the pure states. Convergence in $K$ means convergence of every finite density matrix. For any partition into finite blocks, independent pure ensembles for the product marginals on those blocks give such a preparation.

:::

::: proof

::: {.step #states-coordinates}

A consistent family defines expectations first on the union.

::: pf

The bound $|\operatorname{Tr}(\eta_I X)|\le\|X\|$ extends the rule uniquely to its completion. Positivity passes to limits of $X^*X$. Conversely the restrictions of a state give consistent matrices by the defining identity of the partial trace. All preparation windows lie on $V^{\otimes I}$ almost surely, since the nonnegative weight outside this support has mean zero and the finite sets are countable.

:::
:::

::: {.step #states-borel}

The state space is compact and metrizable.

::: pf

Indeed it is the closed subset cut out by consistency in the countable product of compact sets of density matrices. For instance, take the metric $\sum_{k\ge1}2^{-k-1}\|\eta_{[-k,k]}-\xi_{[-k,k]}\|_1$. For each positive integer $k$ the midpoints of pairs of states at distance at least $1/k$ form a compact set. Their union is exactly the nonpure states, since any interior point of a nontrivial segment is the midpoint of a shorter one. Thus purity is a Borel event. Full measure on that event is meaningful even when limits of pure states are mixed.

:::
:::

::: {.step .qed}

::: pf

For each choice of block rays take their product on complete blocks and restrict to the requested sites. This is a measurable family by the finite-coordinate description. Independence gives the required product barycentre. Purity follows because any splitting must agree on every finite union of complete blocks, where the restriction has rank one, and these unions determine the state. Single-site spectral preparations already give existence. On the disc either ensemble in the opening paragraph is an example.

:::
:::
:::

## Which entropy to minimise

For a conditional state $\eta$ write $a_m(\eta)=S(\eta_{A_{I_m}})$, $e_m(\eta)=E_F(\eta_{I_m})$ across $A_{I_m}:B_{I_m}$, and $\bar s_A(\eta)=\limsup_m a_m(\eta)/m$. Finite-window entropy and formation are continuous by finite-dimensional entropy continuity and [rf-continuity]{.node}, Statement 1. Their countable upper limits are measurable. Alice's window can be entangled with sites outside it, even when the whole ladder state is pure.

::: {.statement title="2. The minimum over infinite preparations"}

Under [H1]{.usehyp},
$$
 E_C(\rho)=\min_{\mu\ {\rm preparing}\ \omega}\int\bar s_A(\eta)\,d\mu(\eta)
          =\min_{\mu\ {\rm preparing}\ \omega}\int\limsup_{m\to\infty}\frac{e_m(\eta)}m\,d\mu(\eta).
$$
The same minimum holds if the competition for the first formula is restricted to preparations with an ordinary entropy-density limit almost surely. One preparation has **both** ordinary limits equal to $E_C(\rho)$ almost surely. In each integral one draw specifies the conditional states at every length $m$.

:::

::: proof

::: {.step #density-window}

Even for mixed conditional states the fixed mean on every window gives
$$
 F_m(\rho)\ \le\ \int e_m\,d\mu\ \le\ \int a_m\,d\mu\ \le\ mL .
$$

::: pf

The first inequality follows by averaging in the closed convex set of pairs $(\sigma,t)$ with $t\ge E_F(\sigma)$, using [rf-duality]{.node}, Statement 1. For the second, any pure ensemble of a window has mean Alice entropy at most the entropy of its average by concavity. Both costs are nonnegative. For either $u_m=e_m/m$ or $a_m/m$, apply Fatou's inequality to $L-u_m$ to get $\int\limsup u_m\ge\limsup\int u_m$. Now use [in-ecost]{.node}, Hayden–Horodecki–Terhal, Theorem 1, Eqs. (7)–(8). This also gives $\liminf_m\int u_m\,d\mu\ge E_C$. For an ordinary almost sure limit bounded convergence suffices.

:::
:::

::: {.step #density-fixed}

A fixed optimal block of length $k$ gives rate $F_k/k$.

::: pf

Take independent draws from an optimal finite ensemble on every aligned block, which exists by [rf-duality]{.node}, Statement 1. Complete blocks have independent entropies of mean $F_k$ bounded by $kL$. Their average converges to $F_k$ by the law of large numbers. In a window there are at most two partial blocks, with total Alice entropy at most $2(k-1)L$. The conditional density matrix in each draw is a tensor product, so its entropies add. This gives the upper bound after taking the infimum in $k$. Indeed subadditivity $F_{k+l}\le F_k+F_l$ follows by product preparations, so $\inf_k F_k/k=\lim_k F_k/k=E_C$.

:::
:::

::: {.step #density-growing}

To attain the limit, use a block of length $1$, then $2$, then $3$, and so on to the right of zero, with independent optimal draws.

::: pf

Complete the other half of the chain independently, for instance by single rungs. Statement 1 gives purity and the exact barycentre. At $t_k=k(k+1)/2$ completed sites, write $Y_k=\sum_{i=1}^k X_i$ for the entropy, with $\mathbb E X_i=F_i$, $0\le X_i\le iL$. The average $\mathbb E Y_k/t_k$ tends to $E_C$ since it is a weighted average of $F_i/i$ with weights $i/t_k$. Independence gives
$$
 \frac{\operatorname{Var}Y_k}{t_k^2}
 \le L^2\frac{\sum_{i=1}^k i^2}{t_k^2}\le\frac{2L^2}{k}.
$$
At $k=j^2$ the probabilities of deviations exceeding any fixed $\epsilon>0$ sum to at most $(2L^2/\epsilon^2)\sum_j j^{-2}$. The probability of any deviation after $J$ is at most the tail of this sum. Taking rational $\epsilon>0$ gives almost sure convergence along the squares. Since $Y_k$ is nondecreasing and $t_{(j+1)^2}/t_{j^2}\to1$, squeezing between successive squares gives $Y_k/t_k\to E_C$ along all $k$.

:::
:::

::: {.step .qed}

::: pf

If $t_k\le m<t_{k+1}$, the window is a pure tensor factor on its completed blocks times a partial-block state. Every pure decomposition of such a product has the same pure factor by its support. Thus both $a_m$ and $e_m$ lie between $Y_k$ and $Y_k+(k+1)L$. Division by $m$ gives both asserted limits. The only dimension constant in this argument is $L$. There is no lower-eigenvalue or boson-number dependence.

:::
:::
:::

**Windows exhausting the whole ladder.** The two minima in Statement 2 also equal $E_C$ for the centred windows $[1-m,m]$, with denominator $2m$. The lower bound uses the product marginal on those $2m$ rungs. For attainment put independent growing blocks of lengths $1,2,\ldots$ outward on *each* side of the origin. On each half the proof above gives the same almost sure limit. Alice's entropies add exactly across the halves. For formation the completed blocks on both sides are pure factors and at most two unfinished blocks contribute the error. Thus this version measures both directions of the lattice.

**How large is the boundary contribution?** For any finite joint state $\sigma$, one has $0\le S(\sigma_A)-E_F(\sigma)\le S(\sigma_{AB})$. For an optimal pure ensemble attach its classical label $X$. Strong subadditivity gives $S(AB)-S(A)\ge S(ABX)-S(AX)=-E_F(\sigma)$, since the entropy of a labelled mixture is the label entropy plus the mean conditional entropy. Ruskai, Eqs. (1)–(3), gives the entropy inequalities used here. On a $k$-block product the entropy of the whole window is at most $2(k-1)\log_2 d$. On the rebit's one-site chord products it is zero.

**A boundary can cost a full bit per site.** Pair the Alice qubit at $j\ge1$ with the one at $1-j$, drawing a uniformly random vector in the four-element Bell basis independently for each pair. Fix every Bob qubit at $|0\rangle$. Each draw is pure by Statement 1 applied to these finite sets. The mean is the product of $(I_A/2)\otimes P_{0,B}$ since each Bell pair averages to $I/4$. The two legs factor at every draw. Nevertheless $a_m=m$ and $e_m=0$ at every $m$.

## A law carried into itself by translation

::: {.statement title="3. Stationary infimum and almost sure density"}

Let $\theta$ shift a state's finite coordinates one rung, so $a_m(\theta^j\eta)$ measures sites $j+1,\ldots,j+m$. A stationary law is one unchanged by $\theta$. It is ergodic if every shift-invariant event has probability zero or one. For every stationary preparation $a_m/m$ converges almost surely to a shift-invariant $s_A$, with
$$
 \int s_A\,d\mu=\inf_{m\ge1}\frac1m\int a_m\,d\mu.
$$
The limit satisfies $s_A\ge E_C$ almost surely and is constant for an ergodic law. The infimum of $\int s_A$ is $E_C$ even among stationary ergodic preparations. If $F_k/k=E_C$ for some finite $k$, there is such a minimiser. In particular it exists whenever $b=0$.

:::

::: proof

::: {.step #stationary-ergodic}

Subadditivity of entropy gives $a_{m+n}(\eta)\le a_m(\eta)+a_n(\theta^m\eta)$, with $0\le a_m\le mL$.

::: pf

Kingman's subadditive ergodic theorem (Steele's stated theorem, Eq. (1.1), pp. 93–94) applies on $(K,\mu,\theta)$ and gives the almost sure invariant limit. Bounded convergence gives its mean. Stationarity makes the integrals subadditive. Division with remainder into blocks of any fixed length gives the infimum formula. For an ergodic law the events $\{s_A<t\}$ have probability zero or one for every rational $t$, forcing a constant.

:::
:::

::: {.step #stationary-event}

Conditioning on a shift-invariant event of positive probability $q$ still gives a preparation of $\omega$.

::: pf

Indeed the conditional barycentre $\tau$ is invariant and $q\tau\le\omega$. For a self-adjoint local $O$, take the average $B_k$ of $k$ disjoint translates of $O-\omega(O)I$. Independence in $\omega$ gives $\omega(B_k^2)\le\|O\|^2/k$. Invariance and Cauchy–Schwarz give $|\tau(O)-\omega(O)|^2\le\tau(B_k^2)\le\|O\|^2/(kq)$. Thus $\tau=\omega$. Apply Statement 2 to the conditional law on the invariant event $\{s_A<E_C\}$ if it has positive probability. Its mean density would be strictly below $E_C$, a contradiction.

:::
:::

::: {.step #stationary-block}

Use the fixed $k$-block construction of Statement 2 on $\mathbb Z$ and randomise the offset uniformly over the $k$ residues.

::: pf

A shift cycles the residues and reindexes the independent, identically distributed block labels. An event invariant under one shift is invariant under the $k$-shift on each residue. To see ergodicity of the independent block shift, approximate an invariant event by a finite-coordinate event in probability. Translate the approximation to disjoint coordinates and use independence, then let the approximation error vanish to obtain $p=p^2$. The one-shift invariance makes these zero-or-one probabilities identical on all residues. Passing to the law of the resulting state preserves ergodicity. The window estimate in Statement 2 applies at every offset. Its almost sure rate is $F_k/k$.

:::
:::

::: {.step .qed}

::: pf

Statement 2 bounds every such mean below by $E_C$. The preceding step attains the infimum up to $F_k/k-E_C$, and attains it exactly whenever that gap vanishes. For the rebit centre, mixing the two entire stationary preparations of the introduction with a fair coin gives limiting densities $0$ and $1$, each with probability $1/2$. Stationarity alone therefore does not imply a constant density.

:::
:::
:::

**Why a stationary minimum needs another argument.** In the Alice-only Bell example, partition into consecutive blocks of $2k$ and pair each site of the first half with the corresponding site of the second. Use independent uniform Bell labels and a uniform offset. Every draw has $a_m/m\to0$ because at most $k$ pairs cross each end of the window and hence $a_m\le 2k$. Yet for any fixed interval of length at most $k$, every conditional marginal is exactly the mixed product marginal there. As $k\to\infty$ the laws converge in finite experiments to $\delta_\omega$, whose single mixed state has Alice entropy density one. This explicit loss of purity and jump in cost defeat a compactness proof of stationary attainment. This particular source also has a stationary minimiser, using independent pure one-site draws.

::: {.statement title="4. The half-chain gives a different stationary answer"}

On sites $\mathbb N$, interpret a shift of a state as discarding its first rung and relabelling the rest. Statement 2 still holds. But a stationary preparation concentrated on pure half-chain states consists almost surely of products of single-rung rays. Its least mean entropy density is $E_F(\rho)$, attained by an independent optimal one-rung ensemble. Consequently the stationary $E_C$ assertion on this geometry is false whenever $b(\rho)>0$.

:::

::: proof

::: {.step #half-purity}

Stationarity and countability give a single event of probability one on which the original state and all successive tails are pure.

::: pf

If a tail is pure, each effect $0\le C\le I$ on the preceding rung defines a positive functional on the tail, $Y\mapsto\eta(C\otimes Y)$, bounded above by the tail state. Every positive functional dominated by a pure state is a scalar multiple of that state, since the functional and its positive remainder would otherwise split it. Its scalar here is $\eta(C\otimes I)$. Since effects span the matrices, the rung and tail factor. The rung is pure as well, since splitting it would split their pure product. Apply this reasoning after each shift.

:::
:::

::: {.step .qed}

::: pf

For these products $a_m$ is the sum of the $m$ one-rung pure costs. Their stationary one-rung law prepares $\rho$, giving mean density at least $E_F(\rho)$ by bounded convergence and Statement 3's ergodic-theorem argument. Independent optimal draws attain equality. Statement 2's growing blocks start at site one and still work without stationarity. On the disc $b=0$ and both geometries give the same answer. The strictly binding example in Statement 7 separates them. A restriction of a pure bilateral block state to a half-chain can be mixed when the boundary cuts a block.

:::
:::
:::

## The third leg and the representation

::: {.statement title="5. The product representation, its centre and its type"}

Attach a reference $R=\mathbb C^r$ on each rung and use the vector $\Omega_0=\sum_i\sqrt{s_i}\,e_i\otimes|i\rangle$ on $D\otimes R$. Take all vectors changed from $\Omega_0$ on only finitely many sites, take their linear span and complete it in the product inner product. This is a Hilbert space $\mathcal H_\omega$ with reference vector $\Omega$. Rung matrices act on the $D$ factors, written $\pi(X)$. The identity $\omega(X)=\langle\Omega,\pi(X)\Omega\rangle$ holds and $\pi(\mathcal A)\Omega$ is dense. This makes $\Omega$ a *cyclic vector* and gives the Gelfand–Naimark–Segal representation of $\omega$.

Write $M$ for the weak operator closure of the rung matrices, meaning closure under convergence of every vector matrix element. Such a closed algebra is called a von Neumann algebra. Its *commutant* $M'$ consists of all bounded operators on $\mathcal H_\omega$ commuting with every element of $M$. It is exactly the weak closure of the reference matrices. Here the centre $M\cap M'$ is $\mathbb C I$, making $M$ a *factor*. Both $M$ and $M'$ are weakly generated by increasing finite matrix algebras (hyperfinite).

Here is the type of $M$ on the physical rungs and on a second ladder built with local space $V$ alone. The algebras have the same ensemble data on the supported face. Physical leg observables and their entropies are always evaluated using $V\hookrightarrow A\otimes B$.

| Rung state | Physical $D$ ladder | Support $V$ ladder |
|---|---|---|
| $d=1$ | scalars | scalars |
| $r=1$, $d>1$ | $\mathrm I_\infty$ | scalars |
| $r=d>1$, all weights equal | $\mathrm {II}_1$ | $\mathrm {II}_1$ |
| $1<r<d$, all positive weights equal | $\mathrm {II}_\infty$ | $\mathrm {II}_1$ |
| Unequal positive weights with log-ratios generating $h\mathbb Z$, $h>0$ | $\mathrm {III}_{\exp(-h)}$ | same |
| Unequal positive weights with log-ratios generating a dense subgroup of $\mathbb R$ | $\mathrm {III}_1$ | same |

The logs in this table are natural. Generating a group means taking integer sums and differences. A subgroup of the real line with arbitrarily small positive elements is dense by rounding to multiples. Otherwise, when it is nontrivial, its positive elements have a least one and form its positive multiples.

:::

::: proof

::: {.step #representation-cyclic}

Action on each $D$ gives the specified means by the partial trace of $\Omega_0$.

::: pf

Applying $|v\rangle\langle e_i|$ gives $\sqrt{s_i}\,v\otimes|i\rangle$, which spans all of $D\otimes R$ as $v,i$ vary. Tensoring shows cyclicity. Equivalently, the vectors called $X\Omega$ have inner products $\omega(X^*Y)$ against $Y\Omega$. This identifies the construction with the abstract cyclic completion, including when $\rho$ has zeros.

:::
:::

::: {.step #representation-commutant}

Reference matrices commute with physical ones.

::: pf

Conversely compress $T\in M'$ to the finite tensor product on $I$ by taking the matrix element in the reference vector $\Omega$ on the whole exterior (both $D$ and $R$ there). The resulting $T_I$ commutes with every $D$-matrix on $I$, so is $I_{D^I}\otimes C_I$, by testing against matrix units. The operators $T_I$ extended by identities have norm at most $\|T\|$ and reproduce the matrix elements of $T$ on any two finite-change vectors once $I$ contains their changes. Density gives weak convergence. This is the present case of Araki–Woods, Lemma 6.10. A central operator commutes with both sets of local matrices, hence its finite compressions are scalars, all equal to its expectation at $\Omega$. The same convergence makes it scalar. Also an operator in every exterior physical algebra commutes with every local physical matrix and belongs to $M$, so this infinite tail is trivial. On one qubit purified by a second, the two commuting matrix algebras are just $M_2\otimes I$ and $I\otimes M_2$.

:::
:::

::: {.step #representation-classes}

A nonzero projection is *minimal* if it contains no smaller nonzero projection in the algebra.

::: pf

It is *infinite* if an operator in the algebra is an isometry from its range onto a proper subprojection (in symbols $u^*u=p$, $uu^*<p$). A finite projection fails this test. Type I factors are full operator algebras up to multiplicity. In the full operator algebra the minimal projections have rank one. Type II has finite nonzero projections and no minimal ones. In $\mathrm{II}_1$ the identity is finite and the algebra admits a faithful normalised trace, a positive expectation that satisfies $\tau(XY)=\tau(YX)$ and is strictly positive on nonzero projections. The hyperfinite $\mathrm{II}_\infty$ factor here is the tensor product of its $\mathrm{II}_1$ counterpart with all operators on a countably infinite-dimensional Hilbert space. In type III every nonzero projection is infinite. On these repeated finite rungs the subscript of III records the limiting ratios of weights of configurations differing on finite sets arbitrarily far away. Positive word ratios form $\{\exp(-nh):n\in\mathbb Z\}$ in the discrete case and have all positive reals as their closure in the dense case. This gives a way to read the subscript here without classifying general factors.

:::
:::

::: {.step .qed}

::: pf

For $r=1$ the reference algebra is scalar and thus all physical operators are obtained (alternatively use finite compressions). The space has infinite dimension when $d>1$. For $r>1$ apply Araki–Woods, Lemma 9.2, to the *constant* eigenvalue list of length $d$, zeros included. For unequal positive weights this lemma makes the asymptotic ratio set the closure in $[0,\infty)$ of their multiplicative group. The positive generators are ratios of individual weights. Products and inverses occur as ratios of word weights, and the same words fit in infinitely many disjoint blocks. The classification is their Theorems 9.1 and 7.6, with Definition 3.10 and Definition 7.7 for the model factors. Connes, Theorem 3.6.1 and Corollary 3.6.3, identifies these tail ratios in $(0,1)$ with the ratios defining the modern type III subscript. For a faithful trace the ratio set is $\{1\}$, giving $\mathrm{II}_1$ (Theorem 9.1 and the remark following). For a trace on a proper support of rank greater than one it is $\{0,1\}$. Here **constancy** satisfies the square-root summability condition (9.2) with sum zero, so Lemma 9.3 gives $R_0\otimes R_1$, i.e. $\mathrm I_\infty\otimes\mathrm {II}_1$. The ratio set $\{0,1\}$ alone does not identify this factor in general. Removing the zero entries gives the support column. On a logical qubit with weights $(1,t)/(1+t)$, $0<t<1$, the group is generated by $\ln t$ and the type is $\mathrm{III}_t$. At $t=1$ it is tracial and at $t=0$ the product is pure. A three-level example for the dense case has weights $(1,2,3)/6$, since $2^a=3^b$ for integers $a,b$ forces $a=b=0$. The house example below includes both the logical and the four-dimensional physical rungs.

:::
:::
:::

::: {.statement title="6. The measurement of the reference for each preparation"}

Use a standard Borel label space $X$, for example an interval, the space $K$, or a countable product of finite alphabets, with events generated by its open sets in a compatible metric. Labelled decompositions $(q,x\mapsto\eta_x)$ of $\omega$ into possibly mixed states correspond one-to-one, up to $q$-null changes, to positive operator valued measurements $Q$ in $M'$ on the same labels. For each Borel event $C$ and every physical observable $O$ the rule is
$$
 \int_C \eta_x(O)\,dq(x)=\langle\Omega,\pi(O)Q(C)\Omega\rangle .
$$
Here $0\le Q(C)\le I$, $Q(X)=I$, and disjoint events add countably in every matrix element. The pure preparations correspond precisely to the measurements whose conditional states are extreme almost everywhere. If labels are states themselves, the reported state must equal the conditional state almost everywhere. Infinite factors need no trace density of rank one for this test.

:::

::: proof

::: {.step #measurement-effects}

For an event write $\ell(O)=\int_C\eta_x(O)\,dq(x)$, so $0\le\ell\le\omega$ in the order of positive functionals.

::: pf

On the dense vectors $\pi(U)\Omega,\pi(W)\Omega$, form $\ell(U^*W)$. Cauchy–Schwarz bounds its modulus by $\|\pi(U)\Omega\|\,\|\pi(W)\Omega\|$. Thus the form is well-defined and has a unique representing positive contraction $Q(C)$ by the Hilbert-space representation theorem for bounded forms, the infinite-dimensional version of representing a form by a matrix. Moving a physical matrix between the two arguments gives commutation with $\pi(O)$. Uniqueness gives normalisation and weak countable additivity from the event integrals (partial sums are bounded positive operators). This is Halvorson, Lemma 1 and Theorem 1, Eq. (6). His Theorem 3, Eq. (27), also implements the event statistics by a measurement operation local to a hyperfinite commutant. The unique object in our correspondence is the family of effects.

:::
:::

::: {.step #measurement-labels}

Conversely $q(C)=\langle\Omega,Q(C)\Omega\rangle$.

::: pf

For each positive local matrix $O$ the event integral on the right lies between $0$ and $\|O\|q(C)$. Taking its density with respect to the scalar measure $q$ recovers $\eta_x(O)$ almost surely. More explicitly take derivatives of the finitely many matrix entries on each interval, testing positivity on vectors with rational real and imaginary parts. Positivity of the resulting matrices, trace one and all partial-trace identities then hold off a single null set by countability. Statement 1 gives a measurable state there, unique by these same entries. Testing purity uses the Borel set in Statement 1. In finite volume the equation on eigenbasis matrix units reads $\int_C \eta_x\,dq=\sqrt\rho\,Q_R(C)^{\mathsf T}\sqrt\rho$, with the physical reference effect $Q_R$ transposed in the purification basis. For rays this is [fd-ensembles]{.node}, Statement 1.

:::
:::

::: {.step #measurement-sharp}

When do the effects really describe a sharp classical record? Call two positive event functionals *orthogonal* if the only positive functional below both is zero.

::: pf

The order correspondence of the first step preserves this test in both directions. An event and its complement are orthogonal exactly when $E=Q(C)$ is a projection. Indeed $E(I-E)$ lies below both $E$ and $I-E$, and disjoint projections have no common positive part. If this holds for every $C$, disjoint effects have orthogonal ranges and $Q(C)Q(C')=Q(C\cap C')$. Their weakly closed algebra is abelian (all its elements commute). Mere commutation allows unsharp effects, for instance $I/2,I/2$ for a coin independent of the source. For a pure conditional law with noncommuting effects, prepare $I/2$ using the three equally weighted qubit rays at angles $0,2\pi/3,4\pi/3$ on a great circle. Their transposed reference effects are $2P/3$ and fail to commute. On the ladder at the disc centre this can be done on one rung, with sharp basis measurements elsewhere.

:::
:::

::: {.step .qed}

::: pf

Conversely an abelian weakly closed unital subalgebra of $M'$ has a joint spectral measurement, the infinite-dimensional version of reading joint eigenspaces of commuting matrices. On the separable $\mathcal H_\omega$ one can take countably many generating projections, and read their zero-one answers as one standard Borel label. The conditional-state map recovers that label algebra modulo null events. Indeed if a bounded label function $f$ has conditional mean zero given the reported state, then its spectral integral $Q(f)$ satisfies $\langle\pi(O)^*\Omega,Q(f)\Omega\rangle=\int f(x)\eta_x(O)\,dq(x)=0$ for every $O$. Cyclicity and commutation force $Q(f)=0$, hence $f=0$ almost surely. Apply this to indicators minus their conditional means. Thus sharp measurements, with only the conditional state reported, correspond to orthogonal decompositions and their abelian record algebras. Within this sharp correspondence the record algebra is maximal abelian in $M'$ exactly when the states obtained are pure almost surely (Tomita, Theorem 7, Corollary 1, p. 93, applied to the separable physical algebra and the cyclic spectral representation). For the two-pole preparation the single-rung diagonal algebra is already maximal abelian in the reference matrices.

:::
:::
:::

A typical infinite word of eigenlabels illustrates why one must use event probabilities. For $r>1$ the probability of its first $m$ letters is at most $(\max_i s_i)^m$. The single word has probability zero. The law and all conditional states are specified by the event identity even then. Under a stationary law the state-labelled measurement is also covariant. The shift is implemented by reindexing the product tensors in $\mathcal H_\omega$, fixes $\Omega$, and sends an event effect to the corresponding shifted event effect by uniqueness (with the same convention for relabelling both).

## What the factor knows about binding

::: {.statement title="7. The leg inclusion detects a saving invisible to the factor"}

There exist two full-rank states on the same physical rung with identical eigenvalues, including multiplicities, with $b>0$ for one and $b=0$ for the other. Even their full product representations **with the distinguished product state** are isomorphic after forgetting the leg cut.

With the sites and Alice's subalgebra specified, let $J_m$ be the greatest reduction in Alice's $I_m$ entropy on learning a reference measurement outcome. Then $b>0$ exactly when some $J_m>mJ_1$, and $b=\sup_m(J_m/m-J_1)$. A sufficient one-rung test for $b=0$ is that tracing out either leg on $V$ is *entanglement-breaking*. This means that even with an auxiliary system attached, every joint output is a mixture of product states between that auxiliary system and the retained leg.

:::

::: proof

::: {.step #factor-pair}

Use the strict pair $\alpha,\beta$ of [sh-reference]{.node}, “Derivation from the cited existence result”, with saving $\Delta=E_F(\alpha)+E_F(\beta)-E_F(\alpha\otimes\beta)>0$ (Hastings, Theorem 1, Eq.

::: pf

(8), and Shor, Theorem 1(i),(iii)). Use that node's fair, locally flagged mixture $\zeta$ as a single rung. Its one-rung formation is the average, while unlike flags in two draws save $\Delta$ with probability $1/2$. Thus $E_C(\zeta)\le E_F(\zeta)-\Delta/4$. For a full-rank example set $\zeta_t=(1-t)\zeta+tI/d$. The finite gap $2E_F(\zeta)-E_F(\zeta^{\otimes2})\ge\Delta/2$ persists with value at least $\Delta/4$ for all sufficiently small $t>0$, by continuity of the one- and two-rung roofs ([rf-continuity]{.node}, Statement 1). Hence $b(\zeta_t)\ge\Delta/8$. For its partner put exactly the eigenvalues of $\zeta_t$ on a product basis of the same $A\otimes B$, giving $\sigma$. Preparing the corresponding basis vectors costs zero on every number of copies, so $b(\sigma)=0$. This construction gives both states full support on the same rung. The numerical spectrum is unspecified. A single-rung unitary conjugating $\zeta_t$ to $\sigma$ acts on each finite window, intertwines every product expectation and induces an isometry between the dense cyclic spaces in Statement 5 and hence a unitary between the completions.

:::
:::

::: {.step #factor-leg}

For every measurement, Statement 2's window bound gives mean residual entropy at least $F_m$.

::: pf

An optimal pure window ensemble extends to the whole ladder by independent exterior single-rung ensembles, giving equality. Statement 6 realizes that law by a reference measurement. In fact the finite reference measurement alone gives the same reduction, since it is allowed to leave the exterior unconditioned. Therefore $J_m=mS(\rho_A)-F_m$, the finite Koashi–Winter formula (Theorem 1, Eqs. (2)–(5), as used in [sh-reference]{.node}). The criterion and the supremum follow by subtraction. This uses the finite Alice algebras and their translates as part of the data. In Benatti–Narnhofer–Uhlmann's language $J_m$ is the entropy of the subalgebra relative to the window state, Definition 2.1 and Eqs. (2)–(5).

:::
:::

::: {.step .qed}

::: pf

Under the stated entanglement-breaking hypothesis, the theorem of Vidal–Dür–Cirac, Eq. (12), gives $E_F(\rho\otimes\sigma')=E_F(\rho)+E_F(\sigma')$ for every finite bipartite companion $\sigma'$, exchanging Alice and Bob when needed. Induction gives $F_m=mE_F(\rho)$. Thus strict binding requires both support partial traces to preserve some entanglement with an auxiliary system. On the house span either trace just reads the logical bit and outputs that basis vector, so this test applies.

:::
:::
:::

## A stationary source with memory

::: {.statement title="8. A mean density and a fixed operational rate can differ"}

For a stationary source $\nu$ on the bilateral ladder one can take the infimum of $\int s_A\,d\mu$ over its stationary pure preparations whenever such laws exist. This mean is bounded below by $\limsup_m E_F(\nu_{I_m})/m$ by the window inequality and Kingman's theorem. In general it differs from the rate of singlets needed to prepare the windows with vanishing error by local operations and classical communication. Matsumoto, Theorem 2, expresses the operational rate for **any** sequence of window states as the infimum, over sequences of their pure ensembles, of the upper limit in probability of $-m^{-1}\log_2 p_{j|i}$. Here an ensemble label $i$ has probability $q_i$, the Schmidt weights of its ray are $p_{j|i}$, and the pair $(i,j)$ is drawn with probability $q_i p_{j|i}$. The upper limit in probability is the infimum of thresholds above which the tail probability tends to zero. The finite ensembles in this theorem need not arise from one law on the chain.

:::

::: proof

::: {.step #memory-means}

The lower bound uses the proof of Statement 2 with $\omega_{I_m}$ replaced by $\nu_{I_m}$ and bounded convergence.

::: pf

For a strict example on the house span, choose once and for all between the all-$|00\rangle$ chain with probability $1-p$ and the all-Bell chain with probability $p$, $0<p<1$. This stationary law of two pure states has mean density $p$. For its window state Alice has entropy at least $pm$ by concavity, and the full window has entropy at most $h_2(p)$ (a mixture of two rays has the nonzero spectrum of their weighted two-by-two Gram matrix, whose diagonal entropy is $h_2(p)$). The boundary inequality after Statement 2 gives $pm-h_2(p)\le E_F(\nu_{I_m})\le pm$. Thus the minimum mean density is $p$.

:::
:::

::: {.step .qed}

::: pf

The operational rate is one. Starting with $m$ ebits, toss the common coin and either keep the Bell pairs or prepare the product branch. Conversely any pure output branch obtained from entanglement of Schmidt rank $K$ by local operations has Schmidt rank at most $K$, since each branch multiplies the coefficient matrix on its two sides. After discarding local systems the output is still a mixture of such rays, by resolving local basis outcomes. Each has squared overlap with the maximally entangled vector of rank $2^m$ at most $K/2^m$ by Cauchy–Schwarz on its at most $K$ singular values. The test projecting onto the all-Bell window has target probability $p+(1-p)2^{-m}$. At any fixed rate $R<1$, $K\le 2^{mR}$ makes the corresponding output probability tend to zero. Hence the error stays bounded away from zero. The block-product upper bound of Statement 2 relies on independence and cannot be inferred from stationarity of the source.

:::
:::
:::

## On the circle

The logical basis is $|00\rangle,|11\rangle$. Write $\rho=(I+zZ+xX)/2$ on it, $u=\sqrt{x^2+z^2}\le1$ and $w=\sqrt{1-x^2}$. The chain's finite means are $\rho^{\otimes I}$. For $w>0$ put the rays with Bloch numbers $+w+ix$ and $-w+ix$ on each rung independently, with probabilities $(1+z/w)/2$ and $(1-z/w)/2$. For $w=0$ take the single ray. At each draw Alice's probabilities are $(1+w)/2,(1-w)/2$ in either order. Thus every window of every such draw is pure on the full rungs and has Alice entropy $mF(|x|)$, where $F(|x|)=h_2((1+w)/2)$. Statements 1 and 4 of [rb-formation]{.node} and Statement 2 of [qb-formation]{.node} identify the optimal chord. Vidal–Dür–Cirac, Example 1 and Eq. (12), gives $F_m=mF(|x|)$ even allowing complex preparations. Both minima in Statement 2 and the stationary minima in Statements 3–4 are attained here, and $b=0$, $J_m=m[h_2((1+z)/2)-F(|x|)]$.

The eigenvalues are $(1+u)/2,(1-u)/2$. For $0<u<1$ the physical and logical factors have type $\mathrm{III}_{(1-u)/(1+u)}$. The reference has one qubit per site. The chord preparation uses the two effects $(q_\pm\rho^{-1/2}P_\pm\rho^{-1/2})^{\mathsf T}$ on that qubit in the eigenbasis, with $q_\pm$ the chord weights and $P_\pm$ the chord rays. They sum to the identity, and in the open disc they are two rank-one complementary projections. Their independent readout is Statement 6 on cylinder events and hence on all events. At the centre the support factor is $\mathrm{II}_1$, the four-dimensional physical rung gives $\mathrm{II}_\infty$, and the fair record of computational basis rays costs zero. On the rim the only preparation is the pure product state, so the reference has dimension one. The physical factor is $\mathrm I_\infty$, and the rank-one support ladder is scalar. If one retains the entire logical qubit algebra at the rim, its factor too is $\mathrm I_\infty$.

## How it was checked

Statement 2 bounds arbitrary preparations window by window and constructs a single law attaining the bound. The circle, the reflected Bell pairs, the half-chain tail and the two-branch source give exact checks of the hypotheses on purity, independence and stationarity. The test file checks the event identity with complex effects and a kernel, enumerates reflected Bell preparations with exact matrices, and counts the cut pairs at every offset in small stationary tilings. These are finite checks of the examples. [Test source](../test/mc-infinite/test_window.py) · [Run record](../runs/mc-infinite/checks.txt)

## Is this the natural form?

Specify the finite experiments, draw one conditional infinite state, and ask how much entropy is left on Alice's sites. Its upper density has a minimum with an ordinary limit at an optimiser. Finite-window formation has the same minimum and directly measures entanglement between the two pieces actually present in the window. The distinction matters for individual draws. The third leg describes exactly what can be learned about each finite experiment.

## Unresolved / failed

- On the bilateral chain stationary ergodic preparations attain every optimal finite-block rate. General stationary attainment when every $F_k/k>E_C$ is unresolved here. Losing purity in a local limit is an explicit obstruction to the compactness argument.
- For unrestricted preparations the finite-window bound does not justify replacing the upper limit **inside** the expectation by a lower limit. Fatou's inequality goes in the wrong direction for that claim. For an example without an ordinary limit, at the rebit centre alternate the two opening preparations on successive deterministic intervals of lengths $2^{2^j}$, drawing independently on each site. At the interval endpoints the proportions of Bell rungs tend alternately to zero and one, although the mean ladder state is exactly $\omega$. The unrestricted lower-limit variational problem is unresolved here.
- The claims that the boundary always has zero density, that stationarity always makes the density constant, and that shifting a globally pure half-chain preparation can retain general block entanglement all fail. The counterexamples and exact replacement statements are given above. The stationary source with memory rules out identifying its mean density with a general fixed-rate dilution cost.
- The single-factor type and even its product state omit the specification of Alice's leg. The finite-window information criterion tests binding for the inclusion with its site structure. A general one-rung structural characterisation of binding is open here.

## Proposed dictionary entries

- $\mathcal A$ is the norm closure of the finite rung matrices, $\omega$ their product state, $M$ its weakly closed physical representation and $M'$ its commuting reference algebra. Distinguish the physical rung $D=A\otimes B$ from the support rung $V$.
- $\bar s_A(\eta)$ is the upper density of Alice's window entropy starting at the chosen origin. A stationary preparation on $\mathbb Z$ is a shift-invariant **law** on pure states with specified mean. On $\mathbb N$ the state shift discards the first rung.

## References fetched

Each new folder contains the source PDF, its text extraction and an abstract note. The Bratteli–Robinson second-edition volume listings at Springer offered subscription access for the requested chapters, and the ANU author page linked no book copies. The event proof, the local factor source, and the entropy argument above cover the required inputs. [Volume 1](https://link.springer.com/book/10.1007/978-3-662-02520-8) · [Volume 2](https://link.springer.com/book/10.1007/978-3-662-03444-6) · [Robinson's ANU page](https://maths-people.anu.edu.au/~derek/)

- Araki and Woods, *A classification of factors* (1968). Lemmas 2.14, 6.10 and 9.2–9.3, Definition 3.10, Theorems 7.6 and 9.1. The repeated-weight lemma is specific enough to distinguish a kernel in a flat state. [Local copy](../refs/araki-1968-classification-factors/paper.pdf) · [Publisher](https://doi.org/10.2977/prims/1195195263)
- Connes, *Une classification des facteurs de type III* (1973). Theorem 3.6.1 and Corollary 3.6.3 connect the Araki–Woods ratios to the modern type subscripts. [Local copy](../refs/connes-1973-classification-type-iii/paper.pdf) · [Journal archive](https://doi.org/10.24033/asens.1247)
- Tomita, *Spectral theory of operator algebras I* (1959). Theorem 7 and its Corollary 1, pp. 90–93, for the spectral decomposition into pure states. The scanned theorem was read in the PDF. [Local copy](../refs/tomita-1959-spectral-theory/paper.pdf) · [University repository](https://doi.org/10.18926/mjou/33396)
- Steele, *Kingman's subadditive ergodic theorem* (1989). The theorem on pp. 93–94, Eq. (1.1), allows a nonergodic invariant measure. [Local copy](../refs/steele-1989-subadditive-ergodic/paper.pdf) · [Journal archive](https://www.numdam.org/item/AIHPB_1989__25_1_93_0/)
- Benatti, Narnhofer and Uhlmann, *Broken symmetries in the entanglement of formation* (2002 preprint). Definition 2.1, Eqs. (2)–(5) and Proposition 2.1 treat entropy restricted to a subalgebra and the finite-dimensional roof. The extra step here is to optimise a density over a *single pure-state law* on the infinite product chain. [Local copy](../refs/benatti-2002-broken-symmetries-quant-ph-0209081/paper.pdf) · [arXiv](https://arxiv.org/abs/quant-ph/0209081)

Previously local inputs were Halvorson, Lemma 1 and Theorems 1 and 3, Eqs. (6), (27). Rate inputs include Hayden–Horodecki–Terhal, Theorem 1, Eqs. (7)–(8), and Koashi–Winter, Theorem 1, Eqs. (2)–(5). The circle and memory sections use Vidal–Dür–Cirac, Example 1 and Eq. (12), Ruskai, Eqs. (1)–(3), and Matsumoto, Theorem 2 (general source sequences). The strict finite pair and its identical-copy version are taken from the accepted [sh-reference]{.node}. The density result is a variational reading of regularised formation, with an explicit attaining law. The finite cost inputs allow the ensemble to be chosen anew at every window size.
