---
id: "mc-infinite"
title: "Preparing an infinite ladder"
status: "accepted"
status_note: "Accepted in round 2 on 2026-12-11, with three listed wording changes applied"
depends: "[fd-ensembles]{.node}, [rf-duality]{.node}, [rf-continuity]{.node}, [sh-reference]{.node}, [in-ecost]{.node}, [in-halvorson]{.node}, [rb-formation]{.node}, [qb-formation]{.node}"
---

At the centre of the rebit disc a source can toss a coin on every rung and prepare $|00\rangle$ or $|11\rangle$. Alice knows her entire string once she sees the coins. The same density matrices, on every finite interval, arise if the source tosses coins for $(|00\rangle+|11\rangle)/\sqrt2$ and $(|00\rangle-|11\rangle)/\sqrt2$ instead. Now Alice's entropy is one bit per rung even after she sees the coins. The infinite product state specifies all the experiments on finite intervals. A preparation specifies which of these two stories, or which other story, generated the data.

Hayden–Horodecki–Terhal identify the cost of making independent rungs with $\lim_m E_F(\rho^{\otimes m})/m$ (Theorem 1, Eq. (7)). Here the same number is the least mean upper density of Alice's entropy over all decompositions of **one infinite product state**. A single law on pure states attains it with an ordinary limit almost surely. Conversely, in every decomposition almost every draw has upper density at least this number, because conditioning on an event changes the mean state only negligibly far from the origin. Stationarity gives a further distinction. Pure stationary laws have infimum $E_C$ on the two-sided chain and minimum $E_F$ on the half-chain. This reformulates the known cost, gives an attaining preparation and adds the almost-sure lower bound for every draw. It supplies neither a new numerical value nor a new criterion for binding.

## States and preparations on the ladder

::: {.hyp #H1}

Each site $j\in\mathbb Z$ carries $D=A\otimes B$ of finite dimension $d=d_A d_B$. The rung state $\rho$ has support $V\subset D$, rank $r$ and positive eigenvalues $s_1,\ldots,s_r$. We keep both physical legs even when $V$ is smaller than $D$. Entropies are in bits. Write $I_m=[1,m]$, $L=\log_2 d_A$ and $F_m(\rho)=E_F(\rho^{\otimes m})$. Write $b_m=E_F(\rho)-F_m/m$ and $b=E_F(\rho)-E_C(\rho)$. The bilateral lattice permits an invertible shift. Our intervals grow to the right from a specified origin.

:::

::: {.statement title="1. Finite experiments specify the state, and pure block preparations exist"}

*Standard, proved here for completeness.* The product construction is the one in Araki–Woods, Definitions 2.4–2.6, and the barycentre is Halvorson’s Eq. (2).

On a finite set $I$ the observables are the self-adjoint matrices on $D^{\otimes I}$. Their complex span is the full matrix algebra. To regard it as a matrix on more sites, tensor with identities. Complete the union in operator norm (the largest singular value). This is the infinite ladder algebra $\mathcal A$, called the *quasi-local algebra*. A state is a positive linear rule for expectations with value one on the identity. Equivalently it is one density matrix $\eta_I$ for every finite $I$, consistent under partial trace. The product state $\omega$ has $\omega_I=\rho^{\otimes I}$. A pure state is one which cannot be split as a nontrivial mixture of two distinct states.

A *decomposition* of $\omega$ is a Borel probability $\mu$ on the state space $K$ with $\int\eta_I\,d\mu=\omega_I$ for every finite $I$. Call it a *preparation* when its draw is pure with probability one. Purity concerns the entire draw. Even a single Bell pair has a mixed one-site restriction. A pure draw gives an outcome that cannot be refined into distinct conditional states with the same mean. Convergence in $K$ means convergence of every finite density matrix. For any partition into finite blocks, independent pure ensembles for the product marginals on those blocks give such a preparation.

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

Indeed it is the closed subset cut out by consistency in the countable product of compact sets of density matrices. For instance, take the metric $\sum_{k\ge1}2^{-k-1}\|\eta_{[-k,k]}-\xi_{[-k,k]}\|_1$. For each positive integer $k$ the midpoints of pairs of states at distance at least $1/k$ form a compact set. Their union is exactly the nonpure states, since any interior point of a nontrivial segment is the midpoint of a shorter one. Thus purity is a Borel event. In particular the pure states are a countable intersection of open sets. We ask for full measure on this set even when it fails to be closed.

Here is the refinement test (Choquet maximality in this metrizable setting). To refine an outcome $\eta$, draw a further random state of mean $\eta$. At a pure outcome every such draw is constant almost surely. Otherwise a threshold on one of the countably many real matrix coordinates splits its mean into two distinct states. Conversely, if mixed outcomes have positive probability, one of the compact midpoint sets above has positive probability. For each midpoint there choose a pair of endpoints at the stated separation, then toss a fair coin. To choose endpoints measurably, cover the compact space of pairs by a finite closed cover of diameter at most $1$, subdivide each piece by finite closed covers of diameter at most $1/2,1/4,\ldots$, and at every level keep the first piece containing an eligible pair for this midpoint. Eligibility in any closed piece is a compact condition projected from the compact space of pairs, hence a Borel test. The nested pieces select a unique pair. Leave other outcomes alone. This is a genuine refinement, as when a qubit at $I/2$ is split into its two poles.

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

::: {.statement title="2. The least mean entropy density over all decompositions"}

*Proved here (draft), using Hayden–Horodecki–Terhal, Theorem 1, Eq. (7).* Under [H1]{.usehyp},
$$
 E_C(\rho)=\min_{\mu:\,\int\eta\,d\mu=\omega}\int\bar s_A(\eta)\,d\mu(\eta).
$$
A preparation by pure states attains this minimum, with $a_m/m\to E_C(\rho)$ and $e_m/m\to E_C(\rho)$ almost surely. More generally a decomposition minimises exactly when $\bar s_A=E_C(\rho)$ almost surely. For every minimiser, $a_m/m$ also tends to this constant in mean absolute error.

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
 \le L^2\frac{\sum_{i=1}^k i^2}{t_k^2}=\frac{2(2k+1)L^2}{3k(k+1)}\le\frac{4L^2}{3k}.
$$
At $k=j^2$ the probabilities of deviations exceeding any fixed $\epsilon>0$ sum to at most $(4L^2/(3\epsilon^2))\sum_j j^{-2}$. The probability of any deviation after $J$ is at most the tail of this sum. Taking rational $\epsilon>0$ gives almost sure convergence along the squares. Since $Y_k$ is nondecreasing and $t_{(j+1)^2}/t_{j^2}\to1$, squeezing between successive squares gives $Y_k/t_k\to E_C$ along all $k$.

:::
:::

::: {.step #density-completion}

The unfinished block changes the entropy by a vanishing amount per site.

::: pf

If $t_k\le m<t_{k+1}$, the window is a pure tensor factor on its completed blocks times a partial-block state. Every pure decomposition of such a product has the same pure factor by its support. Thus both $a_m$ and $e_m$ lie between $Y_k$ and $Y_k+(k+1)L$. Division by $m$ gives both asserted limits. The error from the unfinished block, divided by $m$, is bounded by $(k+1)L/m$. This proves the minimum formula and its pure attainment. The remaining steps characterise every minimiser.

:::
:::

::: {.step #density-event}

On any event of positive probability its conditional mean approaches the product state uniformly on intervals far from the origin.

::: pf

Condition on any event $C$ of probability $q>0$ and call the mean there $\tau$. In the product Hilbert space of Statement 5 its expectations are those of a unit vector $\xi=Q(C)^{1/2}\Omega/\sqrt q$, by the event identity proved independently in Statement 6. For any $0<\epsilon<1$ approximate $\xi$ within $\epsilon$ by a unit vector changed from $\Omega$ only on $[-k,k]$. This is possible by the definition of the space. On every interval $J$ outside these sites the approximating vector has exactly the product marginal. Consequently the trace distance $\tfrac12\|\tau_J-\omega_J\|_1$ is at most $\epsilon$, uniformly in the length of $J$. Indeed restricting the measurements can only decrease the trace distance, which for unit vectors is $\sqrt{1-|\langle v,\xi\rangle|^2}\le\|v-\xi\|$.

:::
:::

::: {.step .qed}

::: pf

For $J=[k+1,m]$, dropping Alice's first $k$ sites changes her entropy by at most $kL$ (purify her state and apply subadditivity on either side). The mean of Alice's entropy on $J$, conditioned on $C$, is at least $E_F(\tau_J)$ by the window inequality. Winter's Corollary 4 with $\delta=\sqrt{\epsilon(2-\epsilon)}$ bounds the latter below by $F_{m-k}-\delta(m-k)L-(1+\delta)h_2(\delta/(1+\delta))$, where $h_2$ is binary entropy in bits. Divide by $m$, let $m\to\infty$ at fixed $k$, and then $\epsilon\downarrow0$. This gives $\liminf_m\mathbb E[a_m/m\mid C]\ge E_C$. Reverse Fatou now gives $\mathbb E[\bar s_A\mid C]\ge E_C$. The event $\{\bar s_A<E_C\}$ therefore has zero probability. Equality of the mean occurs exactly when $\bar s_A=E_C$ almost surely. For such a law the positive part of $a_m/m-E_C$ tends to zero almost surely and in mean by boundedness. The negative part has no greater mean since $\mathbb E[a_m/m]\ge F_m/m\ge E_C$. This proves the claimed convergence in mean absolute error. [Winter, Corollary 4](../refs/winter-2015-tight-continuity-1507.07775/paper.pdf)

:::
:::
:::

**Window formation.** Its least mean upper density is also $E_C$. Over arbitrary decompositions this follows from Jensen's inequality and the finite cost theorem, since the point mass at $\omega$ has $e_m=F_m$ at every length. Its Alice entropy density is $S(\rho_A)$. The growing-block preparation shows that both costs can equal $E_C$ even with every whole-chain draw pure.

**Windows exhausting the whole ladder.** The least mean upper densities of Alice entropy and of window formation also equal $E_C$ for the centred windows $[1-m,m]$, with denominator $2m$. The lower bound uses the product marginal on those $2m$ rungs. For attainment put independent growing blocks of lengths $1,2,\ldots$ outward on *each* side of the origin. On each half the proof above gives the same almost sure limit. Alice's entropies add exactly across the halves. For formation the completed blocks on both sides are pure factors and at most two unfinished blocks contribute the error. Thus this version measures both directions of the lattice.

**How large is the boundary contribution?** For any finite joint state $\sigma$, one has $0\le S(\sigma_A)-E_F(\sigma)\le S(\sigma_{AB})$. For an optimal pure ensemble attach its classical label $X$. Strong subadditivity gives $S(AB)-S(A)\ge S(ABX)-S(AX)=-E_F(\sigma)$, since the entropy of a labelled mixture is the label entropy plus the mean conditional entropy. Ruskai, Eqs. (1)–(3), gives the entropy inequalities used here. On a $k$-block product the entropy of the whole window is at most $2(k-1)\log_2 d$. On the rebit's one-site chord products it is zero.

**A boundary can cost a full bit per site.** Pair the Alice qubit at $j\ge1$ with the one at $1-j$, drawing a uniformly random vector in the four-element Bell basis independently for each pair. Fix every Bob qubit at $|0\rangle$. Each draw is pure by Statement 1 applied to these finite sets. The mean is the product of $(I_A/2)\otimes P_{0,B}$ since each Bell pair averages to $I/4$. The two legs factor at every draw. On $[1,m]$ all $m$ pairs are cut, giving $a_m=m$ and $e_m=0$. On $[1-m,m]$ the very same draw has both ends of every intersected pair inside, giving zero for both entropies.

A different pairing gives positive upper density on centred windows. Count radii $1,2,\ldots$ outward on each side, assigning radius $j$ to site $j\ge1$ and radius $1-j$ to site $j\le0$. On each side separately, in each shell $s,\ldots,3s-1$ with $s=3^k$, $k\ge0$, pair $s+i$ with $2s+i$ for $0\le i<s$. Draw the same independent Bell labels as before. In a centred window ending at radius $m$ strictly earlier shells are complete. For $s\le m<3s$ the number of cuts per side is $\min(m-s+1,3s-1-m)$. The cut fraction peaks at $m=2s-1$, where it is $s/(2s-1)$, and vanishes at $m=3s-1$. Thus the upper Alice entropy density is $1/2$, the lower density is zero and every window formation is zero.

## A law carried into itself by translation

::: {.statement title="3. Stationary infimum and almost sure density"}

*Proved here (draft).* Kingman's theorem gives existence of the entropy density. Independent blocks with a random offset give the stationary infimum.

Let $\theta$ shift a state's finite coordinates one rung, so $a_m(\theta^j\eta)$ measures sites $j+1,\ldots,j+m$. A stationary law is one unchanged by $\theta$. It is ergodic if every shift-invariant event has probability zero or one. For every stationary decomposition of $\omega$, $a_m/m$ converges almost surely to a shift-invariant $s_A$, with
$$
 \int s_A\,d\mu=\inf_{m\ge1}\frac1m\int a_m\,d\mu.
$$
The limit satisfies $s_A\ge E_C$ almost surely and is constant for an ergodic law. The infimum of $\int s_A$ is $E_C$ even among stationary ergodic preparations. If $F_k/k=E_C$ for some finite $k$, there is such a minimiser. In particular it exists whenever $b=0$.

:::

::: proof

::: {.step #stationary-ergodic}

Subadditivity of entropy gives $a_{m+n}(\eta)\le a_m(\eta)+a_n(\theta^m\eta)$, with $0\le a_m\le mL$.

::: pf

Kingman's subadditive ergodic theorem (Steele's stated theorem, Eq. (1.1), pp. 93–94) applies on $(K,\mu,\theta)$ and gives the almost sure invariant limit. Bounded convergence gives its mean. Stationarity makes the integrals subadditive. Fekete's lemma (the limiting slope of a subadditive sequence is its least slope) gives the infimum formula. For an ergodic law the events $\{s_A<t\}$ have probability zero or one for every rational $t$, forcing a constant.

:::
:::

::: {.step #stationary-event}

There is a shorter stationary proof of the almost sure lower bound. On a shift-invariant event of positive probability $q$, the conditional barycentre is still $\omega$.

::: pf

This is the standard extremality of the product state among invariant states (Mosonyi, Theorem 5.1.2, Eq. (5.9), and Example 5.1.3). Here the conditional barycentre $\tau$ is invariant and $q\tau\le\omega$. For a self-adjoint local $O$, take the average $B_k$ of $k$ disjoint translates of $O-\omega(O)I$. Independence in $\omega$ gives $\omega(B_k^2)\le\|O\|^2/k$. Invariance and Cauchy–Schwarz give $|\tau(O)-\omega(O)|^2\le\tau(B_k^2)\le\|O\|^2/(kq)$. Thus $\tau=\omega$. Apply Statement 2 to the conditional law on the invariant event $\{s_A<E_C\}$ if it has positive probability. Its mean density would be strictly below $E_C$, a contradiction.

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

**Why a stationary minimum needs another argument.** In the Alice-only Bell example, partition into consecutive blocks of $2k$ and pair each site of the first half with the corresponding site of the second. Use independent uniform Bell labels and a uniform offset. Every draw has $a_m/m\to0$ because at most $k$ pairs cross each end of the window and hence $a_m\le 2k$. Yet for any fixed interval of length at most $k$, every conditional marginal is exactly the mixed product marginal there. As $k\to\infty$ the laws converge in finite experiments to $\delta_\omega$, whose single mixed state has Alice entropy density one. This convergence holds for the mean of every continuous function of finitely many window matrices and gives weak convergence of laws. These functions uniformly approximate each continuous function on $K$, since replacing the exterior of $[-n,n]$ by an independent fixed product changes the state-space metric by at most $2^{-n}$. This explicit loss of purity and jump in cost defeat a compactness proof of stationary attainment. This particular source also has a stationary minimiser, using independent pure one-site draws.

::: {.statement title="4. The half-chain gives a different stationary answer"}

*Proved here (draft).* On sites $\mathbb N$ the shift discards the first rung. It can turn a pure state into a mixed one, as when it cuts a Bell pair. For a stationary law on pure states, however, the restricted state has the original law and must again be pure. This forces the first rung to factor from the tail, and forces the same splitting at every subsequent rung.

Thus every stationary pure preparation is almost surely a product of single-rung rays. Its least mean density is $E_F(\rho)$, attained by an independent optimal one-rung ensemble. If mixed outcomes are allowed, even stationary ergodic decompositions have infimum $E_C(\rho)$. Without stationarity the pure growing-block law of Statement 2 again attains $E_C$. Purity therefore changes the stationary half-chain answer exactly when $b>0$.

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

For these products $a_m$ is the sum of the $m$ one-rung pure costs. Their stationary one-rung law prepares $\rho$, giving mean density at least $E_F(\rho)$ by bounded convergence and Statement 3's ergodic-theorem argument. Independent optimal draws attain equality. Statement 2's growing blocks start at site one and still work without stationarity. On the disc $b=0$ and both geometries give the same answer. The strictly binding example in Statement 7 separates them. For the mixed-outcome infimum restrict the bilateral random-offset laws of Statement 3 to $\mathbb N$. Restriction commutes with the shift and preserves the mean and every $[1,m]$ marginal. The inverse image of an invariant event is invariant, so ergodicity also passes to the restriction. Their rates $F_k/k$ approach $E_C$, and the window bound gives the opposite inequality. A cut through a pure bilateral block explains how a mixed half-chain outcome can arise.

:::
:::
:::

## The product factor sees only the rung spectrum

::: {.statement title="5. The product representation, its centre and its type"}

*Standard, with elementary cases proved here for completeness.* The commutant calculation is Araki–Woods, Lemma 6.10. For unequal weights we cite the Araki–Woods classification of infinite tensor products of matrix algebras and Connes's identification of the type subscripts.

Attach a reference $R=\mathbb C^r$ on each rung and use the vector $\Omega_0=\sum_i\sqrt{s_i}\,e_i\otimes|i\rangle$ on $D\otimes R$. Take all vectors changed from $\Omega_0$ on only finitely many sites, take their linear span and complete it in the product inner product. This is a Hilbert space $\mathcal H_\omega$ with reference vector $\Omega$. Rung matrices act on the $D$ factors, written $\pi(X)$. The identity $\omega(X)=\langle\Omega,\pi(X)\Omega\rangle$ holds and $\pi(\mathcal A)\Omega$ is dense. This makes $\Omega$ a *cyclic vector* and gives the Gelfand–Naimark–Segal representation of $\omega$.

Write $M$ for the weak operator closure of the rung matrices, meaning closure under convergence of every vector matrix element. Such a closed algebra is called a von Neumann algebra. Its *commutant* $M'$ consists of all bounded operators on $\mathcal H_\omega$ commuting with every element of $M$. It is exactly the weak closure of the reference matrices. Here the centre $M\cap M'$ is $\mathbb C I$, making $M$ a *factor*. Both $M$ and $M'$ are weakly generated by increasing finite matrix algebras (hyperfinite).

Here is the type of $M$ on the physical rungs and on a second ladder built with local space $V$ alone. Preparations on the two ladders give the same laws under the inclusion $V\hookrightarrow D$ because, by Statement 1, almost every draw has every window supported on $V^{\otimes I}$. Compression to that subspace and extension by zero are inverse operations on the window matrices. Any splitting of a supported state must itself be supported, so purity agrees. Physical leg observables and their entropies are always evaluated using $V\hookrightarrow A\otimes B$.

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

For example, the projection onto one coordinate in $M_2$ is minimal. A projection $p$ is *infinite* if an operator $u$ in the algebra moves its range isometrically onto a strictly smaller subspace of that range and vanishes on the orthogonal complement. In symbols, $u^*u=p$ and $uu^*<p$. Such a $u$ is a partial isometry. The shift $e_j\mapsto e_{j+1}$ on $\ell^2(\mathbb N)$ does this to the identity, omitting $e_1$ from the image. A projection for which no such move exists is *finite*.

A type I factor is the algebra of all bounded operators on a Hilbert space, possibly acting identically on extra copies. The scalar algebra and $M_2$ are the first finite examples, and all operators on $\ell^2(\mathbb N)$ give type $\mathrm I_\infty$. A type II factor has finite nonzero projections but no minimal ones. In type $\mathrm{II}_1$ the identity is finite. Equivalently it has a faithful normal trace of mass one. Such a trace is a positive expectation satisfying $\tau(XY)=\tau(YX)$. Faithfulness gives positive weight to every nonzero projection, and normality says the weights of increasing projections converge to the weight of their limit. Repeated fair qubits give the example below. In type $\mathrm{II}_\infty$ the identity is infinite. The simplest example here is a fair two-dimensional support in a three-dimensional rung. In type III every nonzero projection is infinite. A biased qubit and a three-level rung below distinguish the two subscripts needed here.

:::
:::

::: {.step #representation-finite-types}

The scalar, pure, flat and flat-with-kernel rows follow directly from the product representation.

::: pf

**One-dimensional support.** If $d=1$ all local matrices are scalars. If $r=1<d$, the reference matrices are scalars. Compress any bounded operator to finite intervals exactly as in the preceding commutant argument. These compressions now act on physical sites alone, and their identity extensions converge weakly to the operator. Thus $M$ is the full operator algebra. One changed rung at each of infinitely many different locations gives infinitely many orthogonal vectors by choosing its change perpendicular to the original. Thus the physical type is $\mathrm I_\infty$. The repeated-weight argument (the ratio test of the last step below) must treat this case separately because there is only one positive word on any block, so two disjoint positive words cannot realise the ratio $1$. Araki–Woods, Lemma 2.14 and Definition 3.10, give $r_\infty(R_0)=\{0\}$ and type $\mathrm I_\infty$ for the pure qubit ladder ($d=2$). For every $d>1$ the factor is the algebra of all bounded operators on an infinite-dimensional separable space, hence isomorphic to that one.

**Flat full support.** The product vector expectation agrees with the normalised matrix trace on every local algebra. Separate weak continuity of multiplication and of the vector expectation gives the trace identity on $M$. The local reference matrices applied to $\Omega$ span a dense subspace when the Schmidt support is full. A physical projection annihilating $\Omega$ therefore annihilates the whole space, proving faithfulness. The factor contains full matrix algebras of arbitrarily large dimension, ruling out finite type I. Infinite type I has infinitely many equivalent rank-one projections, all of the same strictly positive weight under a faithful trace of mass one, an impossibility. The faithful trace makes the identity finite since a proper subprojection has strictly smaller weight. This gives $\mathrm{II}_1$ (also Araki–Woods, Theorem 9.1, remark for $x=1$).

**Flat proper support, $1<r<d$.** Let $E$ project onto the intersection of the ranges of the decreasing projections $P_V^{\otimes[-n,n]}$, extended by identities. Their strong limit $E$ lies in $M$ and fixes $\Omega$. Applying $E$ to finite-change vectors gives exactly the finite changes with physical sites in $V$, so its range is the support ladder's Hilbert space. Compression $X\mapsto EXE$ sends local matrices onto all local support matrices. Weak closure thus identifies the corner $EME$ on $E\mathcal H_\omega$ with the preceding $\mathrm{II}_1$ factor. A faithful normalised trace on $M$ would restrict to the normalised matrix trace on each window, giving $0<\tau(E)\le(r/d)^{2n+1}$ for every $n$. Hence $M$ cannot be finite. Its nonzero finite corner rules out III, and corners of full operator algebras are again full operator algebras, ruling out I. This proves $\mathrm{II}_\infty$ and recovers Araki–Woods, Lemma 9.3, where the square-root sum in (9.2) is zero for this constant list. Removing the kernel leaves the preceding $\mathrm{II}_1$ row.

:::
:::

::: {.step .qed}

::: pf

**Unequal weights.** The asymptotic ratio set $r_\infty$ is a test on classical words of eigenlabels (Araki–Woods, Definition 3.2). A number $x\ge0$ passes if there are disjoint finite blocks, each with a set of positive-weight words matched one-to-one to a disjoint set of target words. The largest error $|p_{\rm target}/p_{\rm source}-x|$ in a block must tend to zero, and the source sets' total probabilities, summed over the blocks, must diverge. For qubit weights $(1,t)/(1+t)$ with $0<t<1$, a flip gives $t$, the reverse flip gives $1/t$, and repeated flips give every nonzero integer power. The equal-weight exchange $01\leftrightarrow10$ gives $1$. Any fixed match can be repeated on infinitely many fresh blocks.

For general unequal positive weights every positive word ratio is a product of single-letter ratios. Conversely every product of those ratios is obtained by concatenation, using an equal-weight exchange if needed to keep the words distinct. Repeating each fixed match as above and using closedness of the ratio set (Araki–Woods, Theorem 3.9 or Lemma 9.2 for constant lists) gives exactly the closure of this multiplicative group in $[0,\infty)$. Zero is a limit of powers of a ratio less than one, with or without a kernel. Thus a discrete log group $h\mathbb Z$ gives $\{0\}\cup\{\exp(-nh):n\in\mathbb Z\}$. In the dense case the set is $[0,\infty)$. The smallest dense example has weights $(1,2,3)/6$, since $\ln 2/\ln 3$ is irrational by unique factorisation.

The passage from word ratios to the factor type is the cited classification. To see what Connes's common ratio set $S(M)$ measures, start with a positive invertible density $H$ on one matrix algebra. The map $X\mapsto HXH^{-1}$ has eigenvalues $s_i/s_j$ on the matrix units in its eigenbasis. The sole eigenvalue common to all such spectra is $1$, as the maximally mixed density shows. Connes's Definition 3.1.1 extends this common-spectrum construction to factors. For the unequal-weight ladders its values in $(0,1)$ agree with $r_\infty$ by Theorem 3.6.1. Its positive part is a multiplicative group (Corollary 3.2.3(a)) and $S(M)$ is closed. Hence in the discrete case $S(M)$ consists of the same powers and zero, giving $\mathrm{III}_{\exp(-h)}$. The qubit gives $\mathrm{III}_t$. In the dense case every number in $(0,1)$ belongs, and reciprocals and closure give $S(M)=[0,\infty)$, hence $\mathrm{III}_1$. These are the definitions at the opening of Connes's Chapter IV. Araki–Woods, Theorems 7.6 and 9.1, and Connes, Corollary 3.6.3, identify the corresponding product models. Both columns give the same type in these two cases.

:::
:::
:::

::: {.statement title="6. The measurement of the reference for each preparation"}

*Standard, proved here for completeness except for the final purity equivalence.* The event correspondence is Halvorson, Lemma 1 and Theorem 1. Tomita's Corollary 1 supplies the equivalence for a sharp record.

Use a standard Borel label space $X$, for example an interval, the space $K$, or a countable product of finite alphabets, with events generated by its open sets in a compatible metric. Labelled decompositions $(q,x\mapsto\eta_x)$ of $\omega$ into possibly mixed states correspond one-to-one, up to $q$-null changes, to positive operator valued measurements $Q$ in $M'$ on the same labels. For each Borel event $C$ and every physical observable $O$ the rule is
$$
 \int_C \eta_x(O)\,dq(x)=\langle\Omega,\pi(O)Q(C)\Omega\rangle .
$$
Here $0\le Q(C)\le I$, $Q(X)=I$, and disjoint events add countably in every matrix element. The pure preparations correspond precisely to the measurements whose conditional states are extreme almost everywhere. If labels are states themselves, the reported state must equal the conditional state almost everywhere. For a sharp measurement the event effects are projections. Their algebra is *maximal abelian in* $M'$ if its operators commute with each other and every element of $M'$ commuting with them already belongs to that algebra. The diagonal matrices in $M_2$ are the smallest nontrivial example. For a state-labelled sharp record this condition is equivalent to almost sure purity.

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

Conversely an abelian weakly closed unital subalgebra of $M'$ has a joint spectral measurement, the infinite-dimensional version of reading joint eigenspaces of commuting matrices. On the separable $\mathcal H_\omega$ one can take countably many generating projections, and read their zero-one answers as one standard Borel label. The conditional-state map recovers that label algebra modulo null events. Indeed if a bounded label function $f$ has conditional mean zero given the reported state, then its spectral integral $Q(f)$ satisfies $\langle\pi(O)^*\Omega,Q(f)\Omega\rangle=\int f(x)\eta_x(O)\,dq(x)=0$ for every $O$. Cyclicity and commutation force $Q(f)=0$, hence $f=0$ almost surely. Apply this to indicators minus their conditional means. Thus sharp measurements, with only the conditional state reported, correspond to orthogonal decompositions and their abelian record algebras. For the two-pole preparation the single-rung record is the diagonal algebra in $M_2$.

To apply the cited purity result, distinguish the two Hilbert spaces in Tomita's statement. His *distribution* means a regular probability measure (p. 78, “Terms and notations 4”). Regular means that the probability of a Borel set can be approximated from inside by compact sets and from outside by open sets. Every Borel probability on our compact metric $K$ has this property, including the trine above. For each draw $\eta$, form its cyclic Hilbert space as in Statement 5 from the inner products $\eta(U^*W)$, with vector $\Omega_\eta$. In the space of square-integrable vector fields over the draws, a physical matrix acts on each component, and Tomita's record algebra $M_{(\mu)}$ multiplies the field by bounded measurable functions of the draw. Tomita identifies these functions in the corollary to Proposition 1.3, p. 84. For two poles these are diagonal scalars on the two summands. Tomita, Corollary 1 on p. 93, says this algebra is maximal abelian in the commutant **on that space** exactly when the draws are almost surely pure. The physical ladder is separable as required, by counting rational local matrices.

For a sharp state-labelled law this is the commutant $M'$ of the mean state. Indeed $J:\pi(O)\Omega\mapsto(\eta\mapsto\pi_\eta(O)\Omega_\eta)$ preserves inner products by the mean identity. Compressing the multiplication $P_C$ by an event indicator gives $J^*P_CJ=Q(C)$. When $Q(C)$ is a projection, the squared norm of $(I-JJ^*)P_CJv$ is $\langle v,(Q(C)-Q(C)^2)v\rangle=0$. Hence the range of $J$ contains all fields $\mathbf1_C\pi_\eta(O)\Omega_\eta$. To check density, take a field perpendicular to all of them. Its scalar inner product with each of a countable dense list of local matrix vectors vanishes almost everywhere. These vectors span a dense subspace of each component, so the field is zero. Thus $J$ is onto, and transports $M_{(\mu)}$ to the sharp record in $M'$. This is Tomita's *pre-spectral* condition, Definition 1.7, p. 85. The trine is a distribution with pure outcomes, although its compressions $2P/3$ are unsharp.

For $r>1$ the reference algebra itself is $\mathrm{II}_1$ or type III, so it has no minimal projections. Indeed the projection onto the space with physical sites in $V$ commutes with the reference algebra and fixes $\Omega$. Restricting a factor to the range of a nonzero projection in its commutant gives an isomorphism (Araki–Woods, Eq. (2.10)). On that space the two $r$-dimensional factors can be swapped, so the support column of Statement 5 applies. Thus the finite criterion using rank-one outcome effects in [fd-ensembles]{.node} has no such projections here. Use the conditional states or, for a sharp record, maximal abelianness.

:::
:::
:::

A typical infinite word of eigenlabels illustrates why one must use event probabilities. For $r>1$ the probability of its first $m$ letters is at most $(\max_i s_i)^m$. The single word has probability zero. The law and all conditional states are specified by the event identity even then. Under a stationary law the state-labelled measurement is also covariant. The shift is implemented by reindexing the product tensors in $\mathcal H_\omega$, fixes $\Omega$, and sends an event effect to the corresponding shifted event effect by uniqueness (with the same convention for relabelling both).

## What the factor knows about binding

::: {.statement title="7. The factor forgets binding and Alice’s windows recover the finite formation costs"}

*Proved here (draft) from the cited strict-pair existence theorem. The formula for $J_m$ is standard (Koashi–Winter, Theorem 1).* Every spectrum occurs for a separable state diagonal in a product basis, whose binding is zero. Since a state with positive binding exists, the spectrum alone cannot decide binding.

There exist two full-rank states on the same physical rung with identical eigenvalues, including multiplicities, with $b>0$ for one and $b=0$ for the other. Even their full product representations **with the distinguished product state** are isomorphic after forgetting the leg cut.

With the sites and Alice's subalgebra specified, let $J_m$ be the greatest reduction in Alice's $I_m$ entropy on learning a reference measurement outcome. Koashi–Winter gives $J_m=mS(\rho_A)-F_m$. Thus the identity $b_m=J_m/m-J_1$ rewrites the finite saving, and $b>0$ exactly when one of these same $b_m$ is positive. A sufficient one-rung test for $b=0$ is that tracing out either leg on $V$ is *entanglement-breaking*. This means that even with an auxiliary system attached, every joint output is a mixture of product states between that auxiliary system and the retained leg.

:::

::: proof

::: {.step #factor-pair}

Use the strict pair $\alpha,\beta$ of [sh-reference]{.node}, “Derivation from the cited existence result”, with saving $\Delta=E_F(\alpha)+E_F(\beta)-E_F(\alpha\otimes\beta)>0$.

::: pf

The input is Hastings, Theorem 1, Eq. (8), and Shor, Theorem 1(i),(iii), as combined in [sh-reference]{.node}. Use that node's fair, locally flagged mixture $\zeta$ as a single rung. Its one-rung formation is the average, while unlike flags in two draws save $\Delta$ with probability $1/2$. Thus $E_C(\zeta)\le E_F(\zeta)-\Delta/4$. For a full-rank example set $\zeta_t=(1-t)\zeta+tI/d$. The finite gap $2E_F(\zeta)-E_F(\zeta^{\otimes2})\ge\Delta/2$ persists with value at least $\Delta/4$ for all sufficiently small $t>0$, by continuity of the one- and two-rung roofs ([rf-continuity]{.node}, Statement 1). Thus $b(\zeta_t)\ge\Delta/8$. The parallel continuity result is [mc-ladder]{.node}, Statement 6 (draft). For its partner put exactly the eigenvalues of $\zeta_t$ on a product basis of the same $A\otimes B$, giving $\sigma$. Preparing the corresponding basis vectors costs zero on every number of copies, so $b(\sigma)=0$. This construction gives both states full support on the same rung. The numerical spectrum is unspecified. A single-rung unitary conjugating $\zeta_t$ to $\sigma$ acts on each finite window, intertwines every product expectation and induces an isometry between the dense cyclic spaces in Statement 5 and hence a unitary between the completions.

:::
:::

::: {.step #factor-leg}

For every measurement, Statement 2's window bound gives mean residual entropy at least $F_m$.

::: pf

An optimal pure window ensemble extends to the whole ladder by independent exterior single-rung ensembles, giving equality. Statement 6 realizes that law by a reference measurement. In fact the finite reference measurement alone gives the same reduction, since it is allowed to leave the exterior unconditioned. Therefore $J_m=mS(\rho_A)-F_m$, the finite Koashi–Winter formula (Theorem 1, Eqs. (2)–(5), as used in [sh-reference]{.node}). This is also [mc-ladder]{.node}, Statement 8 (draft). Subtraction gives $b_m=J_m/m-J_1$ and $b=\sup_m b_m$ since $E_C=\inf_m F_m/m$. This uses the finite Alice algebras and their translates as part of the data. In Benatti–Narnhofer–Uhlmann's language $J_m$ is the entropy of the subalgebra relative to the window state, Definition 2.1 and Eqs. (2)–(5).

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

*Example proved here (draft).* The general fixed-rate formula is cited from Matsumoto, *Entanglement cost and distillable entanglement of symmetric states* (2007), arXiv:0708.3129, Theorem 2. The calculation of both rates below is independent of that theorem.

For a stationary source $\nu$ on the bilateral ladder one can take the infimum of $\int s_A\,d\mu$ over its stationary pure preparations whenever such laws exist. This mean is bounded below by $\limsup_m E_F(\nu_{I_m})/m$ by the window inequality and Kingman's theorem. In general it differs from the rate of singlets needed to prepare the windows with vanishing error by local operations and classical communication. Matsumoto, Theorem 2, expresses the operational rate for **any** sequence of window states as the infimum, over sequences of their pure ensembles, of the upper limit in probability of $-m^{-1}\log_2 p_{j|i}$. Here an ensemble label $i$ has probability $q_i$, the Schmidt weights of its ray are $p_{j|i}$, and the pair $(i,j)$ is drawn with probability $q_i p_{j|i}$. The upper limit in probability is the infimum of thresholds above which the tail probability tends to zero. The finite ensembles in this theorem need not arise from one law on the chain.

:::

::: proof

::: {.step #memory-means}

The lower bound uses the proof of Statement 2 with $\omega_{I_m}$ replaced by $\nu_{I_m}$ and bounded convergence.

::: pf

For a strict example on the house span, choose once and for all between the all-$|00\rangle$ chain with probability $1-p$ and the all-Bell chain with probability $p$, $0<p<1$. The source is nonergodic because it is a nontrivial mixture of two distinct invariant states. Its displayed law of two pure states has mean density $p$. For its window state Alice has entropy at least $pm$ by concavity, and the full window has entropy at most $h_2(p)$ (a mixture of two rays has the nonzero spectrum of their weighted two-by-two Gram matrix, whose diagonal entropy is $h_2(p)$). The boundary inequality after Statement 2 gives $pm-h_2(p)\le E_F(\nu_{I_m})\le pm$. Thus the minimum mean density is $p$.

:::
:::

::: {.step .qed}

::: pf

The operational rate is one. Starting with $m$ ebits, toss the common coin and either keep the Bell pairs or prepare the product branch. Conversely any pure output branch obtained from entanglement of Schmidt rank $K$ by local operations has Schmidt rank at most $K$, since each branch multiplies the coefficient matrix on its two sides. After discarding local systems the output is still a mixture of such rays, by resolving local basis outcomes. Each has squared overlap with the maximally entangled vector of rank $2^m$ at most $K/2^m$ by Cauchy–Schwarz on its at most $K$ singular values. The test projecting onto the all-Bell window has target probability $p+(1-p)2^{-m}$. At any fixed rate $R<1$, $K\le 2^{mR}$ makes the corresponding output probability tend to zero. Hence the error stays bounded away from zero. The block-product upper bound of Statement 2 relies on independence and cannot be inferred from stationarity of the source.

:::
:::
:::

## On the circle

The logical basis is $|00\rangle,|11\rangle$. Write $\rho=(I+zZ+xX)/2$ on it, $u=\sqrt{x^2+z^2}\le1$ and $w=\sqrt{1-x^2}$. The chain's finite means are $\rho^{\otimes I}$. For $w>0$ put the rays with Bloch numbers $+w+ix$ and $-w+ix$ on each rung independently, with probabilities $(1+z/w)/2$ and $(1-z/w)/2$. For $w=0$ take the single ray. At each draw Alice's probabilities are $(1+w)/2,(1-w)/2$ in either order. Thus every window of every such draw is pure on the full rungs and has Alice entropy $mF(|x|)$, where $F(|x|)=h_2((1+w)/2)$. Statements 1 and 4 of [rb-formation]{.node} and Statement 2 of [qb-formation]{.node} identify the optimal chord. Vidal–Dür–Cirac, Example 1 and Eq. (12), gives $F_m=mF(|x|)$ even allowing complex preparations. The minimum in Statement 2, its window-formation variant and the stationary minima in Statements 3–4 are attained here, and $b=0$, $J_m=m[h_2((1+z)/2)-F(|x|)]$.

The eigenvalues are $(1+u)/2,(1-u)/2$. For $0<u<1$ the physical and logical factors have type $\mathrm{III}_{(1-u)/(1+u)}$. The reference has one qubit per site. The chord preparation uses the two effects $(q_\pm\rho^{-1/2}P_\pm\rho^{-1/2})^{\mathsf T}$ on that qubit in the eigenbasis, with $q_\pm$ the chord weights and $P_\pm$ the chord rays. They sum to the identity, and in the open disc they are two rank-one complementary projections. Their independent readout is Statement 6 on cylinder events and hence on all events. At the centre the support factor is $\mathrm{II}_1$, the four-dimensional physical rung gives $\mathrm{II}_\infty$, and the fair record of computational basis rays costs zero. On the rim the only preparation is the pure product state, so the reference has dimension one. The physical factor is $\mathrm I_\infty$, and the rank-one support ladder is scalar. If one retains the entire logical qubit algebra at the rim, its factor too is $\mathrm I_\infty$.

## How it was checked

Statement 2 bounds arbitrary preparations window by window and constructs a single law attaining the bound. The circle, the reflected Bell pairs, the half-chain tail and the two-branch source give exact checks of the hypotheses on purity, independence and stationarity. The test file checks the event identity with complex effects and a kernel, enumerates reflected Bell preparations with exact matrices, and counts the cut pairs at every offset in small stationary tilings. The centred-shell cut formula and the variance constant are elementary counts proved in the text; review round 2 confirmed both by enumeration (`reviews/mc-infinite.md`). These are finite checks of the examples and constants. [Test source](../test/mc-infinite/test_window.py) · [Run record](../runs/mc-infinite/checks.txt)

## Changes after review round 1

- **M1, terminology and types (minors 3, 4, 6, 11).** Defined the ratio test on words, finite and infinite projections, the type classes, maximal abelianness and label multiplication. The first four table rows have direct proofs. The two type III identifications give the precise Araki–Woods and Connes inputs. The support and physical columns agree on preparations, while the reference algebra has the type of the support column.
- **M2, the variational problem (minors 7, 10, 14).** Statement 2 minimises over *all* decompositions and gives a pure attaining law with two ordinary limits. It now characterises all minimisers and proves convergence in mean for each. The point mass explains the separate window-formation formula. Statement 1 gives the refinement test, and Statement 4 identifies where purity changes the stationary half-chain infimum. The variance estimate now uses the exact sum of squares.
- **M3, strength and attribution (minors 2, 5, 9, 12, 15).** Each statement marks its proof status. The invariant-event argument cites product-state extremality, while Fekete gives the mean formula after Kingman. Statement 6 proves the effect correspondence and cites Tomita for maximal abelianness. Statement 7 presents the spectral obstruction and identifies the information formula as Koashi–Winter applied to the existing finite savings. It repairs the strict-pair citation and cross-references the two parallel draft results. Statement 8 identifies Matsumoto's general theorem and proves the example independently. The dependency list now includes [in-halvorson]{.node}.
- **Window convention and open questions (minors 1, 8, 13, 16).** The reflected pairing and the shell pairing give both centred-window answers. The stationary-limit example specifies weak convergence of laws. The closing questions distinguish absence of ordinary limits from the lower-limit problem and distinguish nonergodic operational failure from the ergodic case.
- **One correction to the suggested wording.** Tomita's “distribution” includes the pure qubit trine. Page 78 defines a regular probability, p. 85 defines the additional pre-spectral condition, and p. 93 states the purity equivalence in the space of fields. Statement 6 proves why a sharp record identifies that space with the cyclic space of the mean. [Tomita, local scan](../refs/tomita-1959-spectral-theory/paper.pdf)

## Is this the natural form?

The number is Hayden–Horodecki–Terhal's regularised formation. Its infinite-volume meaning is that a source can choose one pure state of the whole ladder and attain that number almost surely along the growing windows. Every minimiser has that same upper density almost surely. For two-sided stationary pure preparations the infimum is $E_C$. A stationary pure preparation on a half-chain must keep every tail pure, giving the one-rung value $E_F$. Neither the variational formula nor its reference-measurement version settles which finite rungs bind.

## Unresolved / failed

- On the bilateral chain stationary ergodic preparations attain every optimal finite-block rate. General stationary attainment when every $F_k/k>E_C$ is unresolved here. Losing purity in a local limit is an explicit obstruction to the compactness argument.
- For unrestricted preparations the finite-window bound does not justify replacing the upper limit **inside** the expectation by a lower limit. Fatou's inequality goes in the wrong direction for that claim. For an example without an ordinary limit, at the rebit centre alternate the two opening preparations on successive deterministic intervals of lengths $2^{2^j}$, drawing independently on each site. At the interval endpoints the proportions of Bell rungs tend alternately to zero and one, although the mean ladder state is exactly $\omega$. Here $E_C=0$, so nonnegativity already settles this example's lower-limit minimum. The example establishes only failure of an ordinary limit. With $E_C>0$, the unrestricted lower-limit variational problem is unresolved here.
- The claims that the boundary always has zero density, that stationarity always makes the density constant, and that shifting a globally pure half-chain preparation can retain general block entanglement all fail. The counterexamples and exact replacement statements are given above. The stationary source with memory rules out identifying its mean density with a general fixed-rate dilution cost.
- For an arbitrary stationary source this node does not establish existence of a stationary pure preparation. Averaging shifts can lose purity in a limit. For an ergodic source that admits such laws, equality between their least mean density and the fixed operational rate also remains unresolved here. Statement 8 settles the nonergodic counterexample.
- The single-factor type and even its product state omit the specification of Alice's leg. Restoring Alice's finite-window algebras and their translates recovers the costs $F_m$. A general one-rung structural characterisation of binding is open here.

## Proposed dictionary entries

- $\mathcal A$ is the norm closure of the finite rung matrices, $\omega$ their product state, $M$ its weakly closed physical representation and $M'$ its commuting reference algebra. Distinguish the physical rung $D=A\otimes B$ from the support rung $V$.
- $\bar s_A(\eta)$ is the upper density of Alice's window entropy starting at the chosen origin. A stationary preparation on $\mathbb Z$ is a shift-invariant **law** on pure states with specified mean. On $\mathbb N$ the state shift discards the first rung.

## References fetched

Each fetched folder contains the source PDF, its text extraction and an abstract note. The Bratteli–Robinson second-edition volume listings at Springer offered subscription access for the requested chapters, and the ANU author page linked no book copies. The event proof, the local factor source, and the entropy argument above cover the required inputs. [Volume 1](https://link.springer.com/book/10.1007/978-3-662-02520-8) · [Volume 2](https://link.springer.com/book/10.1007/978-3-662-03444-6) · [Robinson's ANU page](https://maths-people.anu.edu.au/~derek/)

- Araki and Woods, *A classification of factors* (1968). Eq. (2.10), Lemmas 2.14, 6.10 and 9.2–9.3, Definitions 3.2 and 3.10, Theorems 3.9, 7.6 and 9.1. The repeated-weight lemma is specific enough to distinguish a kernel in a flat state. [Local copy](../refs/araki-1968-classification-factors/paper.pdf) · [Publisher](https://doi.org/10.2977/prims/1195195263)
- Connes, *Une classification des facteurs de type III* (1973). Definition 3.1.1, Corollary 3.2.3(a), Theorem 3.6.1, Corollary 3.6.3 and the opening of Chapter IV connect the word ratios to the type subscripts. [Local copy](../refs/connes-1973-classification-type-iii/paper.pdf) · [Journal archive](https://doi.org/10.24033/asens.1247)
- Tomita, *Spectral theory of operator algebras I* (1959). Page 78, Terms and notations 4 (distribution), the corollary to Proposition 1.3, p. 84 (record), Definition 1.7, p. 85 (pre-spectral), and Theorem 7, Corollary 1, p. 93 (purity in the field representation). The page numbers are printed on the local scan. [Local copy](../refs/tomita-1959-spectral-theory/paper.pdf) · [University repository](https://doi.org/10.18926/mjou/33396)
- Steele, *Kingman's subadditive ergodic theorem* (1989). The theorem on pp. 93–94, Eq. (1.1), allows a nonergodic invariant measure. [Local copy](../refs/steele-1989-subadditive-ergodic/paper.pdf) · [Journal archive](https://www.numdam.org/item/AIHPB_1989__25_1_93_0/)
- Mosonyi, *Entropy, Information and Structure of Composite Quantum States* (Leuven thesis, 2005, fetched for this revision). Theorem 5.1.2, Eq. (5.9), and Example 5.1.3, p. 61, give the translation-ergodicity criterion and its product instance. The PDF has a defective text map, so this page was read visually. [Local copy](../refs/mosonyi-2005-composite-quantum-states/paper.pdf) · [University repository](https://lirias.kuleuven.be/retrieve/66059255-78d6-4d8d-8fa1-07d3ded04a09)
- Benatti, Narnhofer and Uhlmann, *Broken symmetries in the entanglement of formation* (2002 preprint). Definition 2.1, Eqs. (2)–(5) and Proposition 2.1 treat entropy restricted to a subalgebra and the finite-dimensional roof. The extra step here is to optimise a density over a *single pure-state law* on the infinite product chain. [Local copy](../refs/benatti-2002-broken-symmetries-quant-ph-0209081/paper.pdf) · [arXiv](https://arxiv.org/abs/quant-ph/0209081)

Previously local inputs were Halvorson, Lemma 1 and Theorems 1 and 3, Eqs. (6), (27). Rate inputs include Hayden–Horodecki–Terhal, Theorem 1, Eqs. (7)–(8), and Koashi–Winter, Theorem 1, Eqs. (2)–(5). Winter, Corollary 4, gives the dimension-dependent continuity estimate used on conditional tails. The circle and memory sections use Vidal–Dür–Cirac, Example 1 and Eq. (12), and Ruskai, Eqs. (1)–(3). Matsumoto (2007), arXiv:0708.3129, Theorem 2, treats general source sequences. Its previously local folder contains the PDF and extracted text without an abstract note. [Matsumoto, local copy](../refs/matsumoto-2007-symmetric-entanglement-0708.3129/paper.pdf) The strict finite pair and its identical-copy version are taken from the accepted [sh-reference]{.node}. The density result is a variational reading of regularised formation, with an explicit attaining law. The finite cost inputs allow the ensemble to be chosen anew at every window size.
