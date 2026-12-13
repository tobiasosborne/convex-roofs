---
id: "mc-ladder"
title: "The cost of preparing a ladder"
status: "accepted"
depends: "[fd-ensembles]{.node}, [rf-duality]{.node}, [sh-reference]{.node}, [in-ecost]{.node}, [rb-formation]{.node}, [qb-formation]{.node}."
---

One copy is one rung, with Alice at one end and Bob at the other. To price a pure ladder, read the entropy of Alice's whole leg. Reading each of her sites separately counts some information more than once. The sum of the separate entropies minus the whole-leg entropy is called the *total correlation* $T$.

On the simplest ladder Alice and Bob hold the same fair bit on each rung. Reading the two ordered bits prepares the two rungs for free. Reading first whether an exchange has sign $+$ or $-$ costs half a bit for the block. The price depends on what the preparation reveals, even when forgetting its record leaves exactly the same state.

**Status and prior work.** Accepted in round 2 on 2026-12-11. Reading the rungs as sites splits the price into an on-site entropy and Alice’s total correlation. Their competition gives the binding energy and exposes the equality cases. Strong superadditivity of formation and its supporting-plane formulation are older results or conjectures under their respective hypotheses. That preparing many copies together can beat preparing them one at a time, which is binding here, is the remark of Hayden, Horodecki and Terhal (quant-ph/0008134), §I: "it might be more economical to produce the state $\rho^{\otimes n}$ all at once than it is to produce its $n$ constituents one by one". Audenaert and Braunstein, Eq. (7) and Lemma 1, give the inequality and its dual. Pomeransky, Eqs. (33)–(34), (46), relates both to additivity at product states. Vidal, Dür and Cirac, Eqs. (16), (19), give the support condition and the averaging proof used on the house disc. Synak-Radtke and Horodecki, Eqs. (71)–(73), give the one-rung refinement. Koashi and Winter, Theorem 1, and [sh-reference]{.node}, Statements 1–2, give the measurement interpretation, permutation averaging and swap-sign calculation. [Round-2 review](../reviews/mc-ladder.md)

## Reading the two legs

::: {.hyp #H1}

Let $\rho$ be a density matrix on finite-dimensional $A\otimes B$. Its support $V$ has dimension $r\ge1$. There are $n\ge1$ labelled sites. Put $d_A=\dim A$, $d_B=\dim B$, $d=\min(d_A,d_B)$. Entropies are in bits and logarithms are base two. The preparations are ordinary complex quantum preparations, also for targets with real coefficients. Write $P_\Psi=|\Psi\rangle\langle\Psi|$.

:::

::: {.statement title="1. The ladder identity"}

A pure ladder is a ray in $V^{\otimes n}$. Its cost is $s(\Psi)=S(A^n)_\Psi$, the entropy of the reduced state on $A_1\cdots A_n$. Write $\tau_j=\operatorname{Tr}_{\ne j}P_\Psi$ for its state on rung $A_j B_j$, $S_j=S(A_j)_\Psi$, and $T=\sum_j S_j-S(A^n)_\Psi$. A preparation is a law $\mu$ of these rays with mean $\rho^{\otimes n}$. Under [H1]{.usehyp},
$$
 F_n(\rho)=E_F(\rho^{\otimes n})=\min_\mu\int\left(\sum_j S_j-T\right)d\mu .
$$ {#eq-ladder}

Here $T\ge0$, with equality exactly when Alice's whole reduced state is the product of its one-site marginals. Bob's leg gives the same cost. His total correlation differs from Alice's by $\sum_j[S(B_j)-S(A_j)]$, which can be nonzero. A pure rung has $S(A_j)=S(B_j)$, so only mixed rungs can contribute to the difference. Their contributions can cancel.

:::

::: proof

::: {.step #identity-support}
The optimisation has precisely the required domain and attains a minimum.

::: pf
Every preparation has zero mean weight outside $V^{\otimes n}$, hence zero weight there almost surely. By [rf-duality]{.node}, Statements 1–3, the continuous entropy cost on the compact set of rays has a finite optimal preparation.
:::
:::

::: {.step #identity-total}
The excess in the separate readings is nonnegative.

::: pf
For $\gamma=\operatorname{Tr}_{B^n}P_\Psi$ and $\pi=\bigotimes_j\gamma_j$, expand $D(\gamma\Vert\pi)=\operatorname{Tr}\gamma(\log_2\gamma-\log_2\pi)$ on their supports. Each local logarithm averages against its own marginal, so $D(\gamma\Vert\pi)=T$. Relative entropy is nonnegative and vanishes exactly for equal states. To see the sign, diagonalise $\gamma,\pi$ with eigenvalues $u_i,v_k$ and basis overlaps $c_{ik}=|\langle i|k\rangle|^2$. The trace is the classical relative entropy of the two probability tables $u_i c_{ik}$ and $v_k c_{ik}$. The scalar logarithm inequality gives its sign and equality requires $u_i=v_k$ whenever $c_{ik}>0$, hence identical matrices. Zero eigenvalues use the usual limiting convention. Here the support inclusion follows because a zero-probability outcome on any one site has zero joint probability.
:::
:::

::: {.step .qed}
::: pf
The nonzero eigenvalues on the two legs agree, being the squared singular values of the matrix of coefficients of $\Psi$ across the cut. Inserting the definition of $T$ in the roof gives @eq-ladder. This is a rewriting. The next statement evaluates one of its terms under the full preparation constraint.
:::
:::
:::

## The minimum of the on-site term

::: {.statement title="2. What every free-part minimiser looks like"}

Under [H1]{.usehyp}, $\min_\mu\int\sum_j S_j\,d\mu=nE_F(\rho)$. On $V=\operatorname{supp}\rho$ the one-copy supporting matrix $W$ is unique under the normalisation $\operatorname{Tr}(W\rho)=E_F(\rho)$. It satisfies $\operatorname{Tr}(WP_\phi)\le s(\phi)$ on every ray of $V$. Uniqueness follows from [rf-duality]{.node}, Statement 4, since the one-rung entropy is differentiable on rays as shown in Statement 3a.

A feasible $\mu$ attains the free minimum exactly when, almost surely at each $j$, both conditions hold:

1. All unit vectors in $\operatorname{supp}\tau_j$ have the same reduced state on $A_j$.
2. $E_F(\tau_j)=\operatorname{Tr}(W\tau_j)$.

For each such atom and each rung, Bob can identify a fixed pure pair and a register held only by him, through an isometry on his occupied space. The pair and the identification may depend on the atom and the rung. The full atom is the product of those pure pairs times a joint pure state of Bob’s registers. Thus $T=0$, and all entanglement between rungs lies in these registers.

:::

::: proof

::: {.step #free-witness}
There are two nonnegative gaps on each rung.

::: pf
Concavity of entropy bounds the average pure cost of *every* decomposition of $\tau_j$ by $S((\tau_j)_A)$. Minimising gives the first inequality in $S_j\ge E_F(\tau_j)\ge\operatorname{Tr}(W\tau_j)$. The second follows by averaging the ray bound for $W$ and minimising. A $W$ exists on $V$ by [rf-duality]{.node}, Statement 3, since $\rho$ is positive definite there. Each rung averages to $\rho$, so the sum of the affine lower bounds averages to $nE_F(\rho)$. Taking independent copies of an optimal single-copy law attains it. The advisor's argument using convexity in place of $W$ gives the same value.
:::
:::

::: {.step #free-support}
Equality in the first inequality is exactly condition 1.

::: pf
If $S(\tau_A)=E_F(\tau)$, every decomposition of $\tau$ has that same mean cost. The entropy concavity gap of any finite decomposition is the average of $D((P_\phi)_A\Vert\tau_A)$, by expanding the traces. Thus every participating vector has Alice state $\tau_A$. To include any prescribed support ray in a decomposition, subtract its projector times the smallest positive eigenvalue of $\tau$, then decompose the positive remainder. Conversely, if the support gives a constant Alice state, every decomposition has mean $S(\tau_A)$. The second gap is zero exactly in condition 2. A finite sum of nonnegative functions has mean zero exactly when all vanish almost surely. This proves necessity and sufficiency.
:::
:::

::: {.step #free-decouple}
Recover Bob’s register.

::: pf
Take an orthonormal basis $e_a$ of $\operatorname{supp}\tau_j$ and write $\sigma=(\tau_j)_A$. Applying condition 1 to $(e_a\pm e_b)/\sqrt2$ and $(e_a\pm i e_b)/\sqrt2$ and subtracting gives $\operatorname{Tr}_{B_j}|e_a\rangle\langle e_b|=\delta_{ab}\sigma$. In a positive eigenbasis $\sigma=\sum_l\lambda_l|l\rangle\langle l|$, expand $e_a=\sum_l\sqrt{\lambda_l}|l\rangle_A|v_{la}\rangle_B$. The partial-trace identity says $\langle v_{mb}|v_{la}\rangle=\delta_{ml}\delta_{ab}$. Consequently the map $|l\rangle|a\rangle\mapsto |v_{la}\rangle$ is an isometry into Bob’s space. Under this identification $e_a$ is precisely $(\sum_l\sqrt{\lambda_l}|l,l\rangle)\otimes|a\rangle$.

The full atom belongs to the product of its rung supports because the local support projectors commute and each fixes it. Undo Bob’s isometries on that product. Each pure pair factors off, leaving a single pure vector on the registers with basis labels $a$. Tracing Bob leaves a product on Alice’s leg. If some rungs are entangled, some such register has dimension at least two. Every ray of that rung support touches $W$, since it can participate in a decomposition of $\tau_j$ and both gaps vanish.
:::
:::

::: {.step .qed}
::: pf
For a counterexample to compulsory product rungs, take $\rho=|0\rangle\langle0|_A\otimes I_B/2$ and $n=2$. Keep Alice's two zeros and prepare Bob's two qubits in a uniformly random Bell basis vector (one of the four orthogonal maximally entangled two-qubit vectors). The mean is $\rho^{\otimes2}$ and the on-site sum on Alice's leg is zero. Every atom entangles the rungs. Bob's on-site sum and total correlation are both two bits, Alice's are both zero. Tensoring each rung with a fixed entangled pure pair gives the same example at positive one-copy price, since a pure marginal factors from its extension.
:::
:::
:::

## Binding and mean field

::: {.statement title="3. What a saving requires"}

A *product preparation* has rays $\bigotimes_j\phi_j$ almost surely. Its site labels may be correlated provided the full mean is $\rho^{\otimes n}$. Its least cost is $nE_F(\rho)$, reached exactly when every marginal ray law is one-copy optimal.

Set $b_n=E_F(\rho)-F_n(\rho)/n$. Under [H1]{.usehyp}, let $g_\mu=nE_F(\rho)-\int s\,d\mu$ be the saving of a preparation. For the one-rung supporting matrix $W$ of Statement 2 the identity is
$$
 K(\Psi)=\sum_j[S_j-\operatorname{Tr}(W\tau_j)]\ge0,\qquad
 g_\mu=\int(T-K)\,d\mu,\qquad n b_n=\max_\mu g_\mu .
$$ {#eq-binding}
Pointwise $K=0$ exactly under conditions 1 and 2 at every rung. Its average is the on-site penalty $\int\sum_j S_j\,d\mu-nE_F(\rho)$.

If a preparation saves $g=nE_F(\rho)-\int s\,d\mu>0$, then $\int T\,d\mu>g$. In particular an optimal preparation satisfies $\int T\,d\mu\ge n b_n$, strictly if $b_n>0$. Positive saving requires positive correlation on a set of positive probability. It need not occur at every atom. Extensive correlation is possible even in an optimal preparation with zero binding.

:::

::: proof

::: {.step #mean-product}
Product rays pay the sum of their individual entropies.

::: pf
Trace over Bob in a tensor product and use entropy additivity. The marginal ray law at each site prepares $\rho$, and so costs at least $E_F(\rho)$. Sum and use the independent optimal law for attainment. All the individual mean gaps are nonnegative, giving the equality criterion. An arbitrary product preparation can cost more: the fair shared bit can be prepared from the two Bell signs at one bit per rung although its minimum is zero.
:::
:::

::: {.step #mean-saving}
The correlation must cover the average on-site excess.

::: pf
Each rung averages to $\rho$, giving $\int\operatorname{Tr}(W\tau_j)d\mu=E_F(\rho)$. Subtract @eq-ladder from the product price and use the two nonnegative gaps of Statement 2 to obtain @eq-binding, including the equality condition for $K$. A strict saving gives positive mass where $T>K$. In fact the mean excess must then be strictly positive by Statement 2, since zero excess forces $T=0$ almost surely. For $n\log_2 d_A>0$, $T\le n\log_2 d_A$ gives $\mu(T>0)\ge\int T\,d\mu/(n\log_2 d_A)$.
:::
:::

::: {.step .qed}
::: pf
Take any strictly cheaper finite law (existence for two identical copies is given in Statement 5) and mix it with an optimal product law, giving each half the probability. This still saves half the original gain and gives positive mass to product rays with $T=0$. Even an optimum can contain such atoms. Locally flag the two-copy saving state of Statement 5 against a pure product state, with both probabilities positive. Optimise separately for each flag word as in that statement. The word with two saving states yields a strict saving, and the word with two pure product states forces $T=0$. Conversely, exchange Alice and Bob in the Bell-basis example of Statement 2. Alice's leg is then pure with two maximally mixed sites in every atom. Both the unrestricted and product minima are zero, yet $\int T\,d\mu=2$. Using independent Bell bases on disjoint pairs of an even number of sites gives $\int T\,d\mu=n$ bits at optimum.
:::
:::
:::

::: {.statement #st-zero-binding-plane number="3a" title="When a single plane certifies zero binding"}

For fixed $\rho,n$ under [H1]{.usehyp}, put $\mathcal W=\sum_j W^{(j)}$ on $V^{\otimes n}$, with $W^{(j)}$ acting as $W$ on rung $j$ and as identity elsewhere. Then $b_n(\rho)=0$ **if and only if** $\langle\Psi|\mathcal W|\Psi\rangle\le s(\Psi)$ on every ray of $V^{\otimes n}$, equivalently $T(\Psi)\le K(\Psi)$ there. On the house disc this holds for all $n$ by Statement 9.

The necessity direction is Pomeransky’s product-witness argument at a fixed state (§IV, Eqs. (39)–(46)). The contribution here is a proof via uniqueness of the supporting plane of the free cost. [Pomeransky](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf)

:::

::: proof

::: {.step #plane-suffices}
A pointwise lower plane bounds all preparations.

::: pf
Integrate @eq-binding and use the product law for attainment. In the converse direction assume $b_n=0$. By [rf-duality]{.node}, Statement 3, some block supporting matrix $H$ satisfies $\langle H\rangle_\Psi\le s(\Psi)$ and $\operatorname{Tr}(H\rho^{\otimes n})=nE_F(\rho)$. Both $H$ and $\mathcal W$ are now supporting planes for the *free* cost $\sum_j S_j$ at this same state. Indeed $s\le\sum_j S_j$ by Statement 1, $\langle\mathcal W\rangle\le\sum_j S_j$ by Statement 2, and both attain its roof.
:::
:::

::: {.step .qed}
::: pf
The free cost is differentiable on the rays, including points where a marginal loses rank. For each cut $A_j$ against the rest, reshape the vector as a matrix $M$. Its entropy is the sum of $-u^2\log_2 u^2$ over its singular values $u$. Along a smooth curve of vectors the singular values initially zero are $O(|t|)$ by the singular-value perturbation bound, so their entropy contribution is $o(|t|)$. For the positive spectrum, one may replace $-x\log_2 x$ by a smooth function agreeing near the positive eigenvalues and vanishing near zero. The trace of this smooth function of $MM^\dagger$ is differentiable (in an eigenbasis its first variation is $\sum_i f'(\lambda_i)(d(MM^\dagger))_{ii}$). Sum over sites.

At a full-support target a differentiable ray cost has a unique normalised supporting plane by [rf-duality]{.node}, Statement 4. Briefly, both planes touch every atom of a finite free-optimal ensemble. At each contact their difference has zero value and zero directional derivatives, so its matrix annihilates that vector. These vectors span the support of their average. Thus $H=\mathcal W$ throughout $V^{\otimes n}$ and $\mathcal W$ bounds $s$ on all its rays.
:::
:::
:::

**Relation to strong superadditivity.** For a pure ladder the inequality $s(\Psi)\ge\sum_j E_F(\tau_j)$ is exactly $T(\Psi)\le\sum_j[S_j-E_F(\tau_j)]$. For two blocks this is Audenaert–Braunstein, Eq. (7), on pure states. Convexity extends the pure inequality to mixed states. Their Lemma 1, Eqs. (8)–(9), translates its universal form into a bound for the sum $W_1\otimes I+I\otimes W_2$ (the Kronecker sum). Pomeransky’s theorem, Eqs. (33)–(34), gives strong superadditivity for joint states when formation is additive for the product of their two specific marginals. Eq. (46) identifies the supporting matrix on the product support. In particular universal additivity and universal strong superadditivity are equivalent. [Audenaert–Braunstein](../refs/audenaert-2003-strong-superadditivity-quant-ph-0303045/paper.pdf) · [Pomeransky](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf)

For fixed $\rho$, Statement 3a tests its particular plane $W$. Since $\operatorname{Tr}(W\tau_j)\le E_F(\tau_j)$, the strong inequality on every ray of the support suffices. A strictly saving law must violate the strong inequality on a set of positive mass. Its mean violation $\int[\sum_j E_F(\tau_j)-s]d\mu$ exceeds the nonnegative gap $\sum_j\int E_F(\tau_j)d\mu-nE_F(\rho)$. Vidal–Dür–Cirac, Eq. (16), proves the strong inequality on their supports, and Eq. (19) averages it. The same steps appear for two qubits in Dong et al., Eqs. (S23)–(S24), conditional on that preprint. The sites, the on-site entropy and its equality cases, and the reading of the excess correlation as binding specify what the ladder formulation adds.

::: {.statement title="4. Block lengths and local changes"}

Under [H1]{.usehyp}, put $b=E_F(\rho)-E_C(\rho)$. Then
$$
 0\le b_n\le b=\lim_{k\to\infty}b_k=\sup_{k\ge1}b_k\le E_F(\rho)\le\log_2 d .
$$
The *total* saving $n b_n$ is superadditive, meaning that the savings for two separate blocks add to at most the saving for their union. It is also nondecreasing. In particular $b_{km}\ge b_m$ and $b_n\ge \lfloor n/m\rfloor\,m b_m/n$ for $n\ge m$. The mean-field price is exact at every length iff $b=0$. Local unitaries and adding an independent product ancilla $\eta_{A'}\otimes\zeta_{B'}$ preserve $F_n$, $E_F$, $E_C$ and both bindings.

:::

::: proof

::: {.step #length-block}
Independent block preparations give $F_{m+n}\le F_m+F_n$.

::: pf
Their product has the specified mean, and pure costs add across the block cut as in Statement 3. Subtract from $(m+n)E_F$ to get $(m+n)b_{m+n}\ge m b_m+n b_n$. Since $b_n\ge0$ and $b_1=0$, the unnormalised savings increase with the length. Taking $n=qm+t$, $0\le t<m$, gives the floor bound (use zero total saving for the empty block). Taking the lower limit in this bound at fixed $m$ and then its supremum gives the claimed limit. Hayden, Horodecki and Terhal, Theorem 1, Eq. (7), identify $\inf_n F_n/n$ with the operational Bell-pair cost $E_C$ ([in-ecost]{.node}). Nonnegative entropy and the Schmidt rank bound give the remaining inequalities.
:::
:::

::: {.step .qed}
::: pf
Local unitary conjugations and their inverses take feasible laws to feasible laws and preserve every Schmidt spectrum.

A local ancilla can be adjoined by sampling its pure spectral decomposition independently on each side. Conversely, discarding local systems cannot increase formation. For a pure input measure each discarded system in an orthonormal basis and keep the labels. At Alice's measurement the conditional Bob states average to his original state, so their mean entropy cannot increase. At Bob's measurement use Alice's entropy in each branch. The retained pure branches prepare the partial trace when labels are forgotten. Average an optimal input law to get the mixed-state assertion. This argument also applies to blocks. Take the limit for $E_C$ and subtract for $b_n,b$.

The per-site bounds assert monotonicity on multiples. For a check on what follows from subadditivity alone, the abstract subadditive sequence $a_n=\lceil n/2\rceil$ has $a_2/2<a_3/3$, so the normalised savings can decrease in such sequences. Whether $b_{n+1}<b_n$ can occur for the powers of an actual state remains open here.
:::
:::
:::

## What a local flag records

::: {.hyp #H2}

With probability $p$ prepare $\alpha$, otherwise $\beta$, on common local spaces (pad by zeros if needed). Alice keeps an orthogonal flag $|0\rangle$ or $|1\rangle$. Denote the resulting block-diagonal state by $\omega_p$. Let $G(k,l)=E_F(\alpha^{\otimes k}\otimes\beta^{\otimes l})$, with empty tensor factors omitted and $G(0,0)=0$.

:::

::: {.statement title="5. Identical copies with a strict saving"}

Under [H1]{.usehyp}–[H2]{.usehyp}, $E_F(\omega_p)=pE_F(\alpha)+(1-p)E_F(\beta)$ and
$$
 F_n(\omega_p)=\sum_{k=0}^n {n\choose k}p^k(1-p)^{n-k}\,G(k,n-k).
$$ {#eq-flags}
Consequently $b(\omega_p)\ge p\,b(\alpha)+(1-p)b(\beta)$. At rational $p=u/q$, $E_C(\omega_p)=E_C(\alpha^{\otimes u}\otimes\beta^{\otimes(q-u)})/q$.

Writing $\Delta=E_F(\alpha)+E_F(\beta)-E_F(\alpha\otimes\beta)$, the exact two-copy saving per rung is
$$
 b_2(\omega_p)=p^2 b_2(\alpha)+(1-p)^2 b_2(\beta)+p(1-p)\Delta .
$$
There exist finite-dimensional $\alpha,\beta$ with $\Delta>0$. Hence $b(\omega_{1/2})\ge b_2(\omega_{1/2})\ge\Delta/4>0$.

:::

::: proof

::: {.step #flag-word}
Optimise separately after reading the word of flags.

::: pf
Flagging optimal ensembles gives the upper bound. In any pure ensemble of the flagged target, Alice can instead measure the word of flags. By entropy concavity on Bob (the argument in Statement 4), the mean cost after reading it is at most the initial one. For each word, the conditional rays form an ensemble of the product prescribed by that word. Permuting sites on both legs brings its formation to $G(k,n-k)$, where $k$ counts the zero flags. Its probability is $p^k(1-p)^{n-k}$. This proves @eq-flags and its one- and two-copy consequences. The flags remove cross terms in the *target*. They do not prevent saving inside a word with different letters.
:::
:::

::: {.step #flag-limit}
Count typical letters to obtain the rate.

::: pf
Write $K$ for a binomial count of $n$ draws with success probability $p$. Since $G(k,n-k)\le F_k(\alpha)+F_{n-k}(\beta)$, division by $n$ in @eq-flags gives $E_C(\omega_p)\le pE_C(\alpha)+(1-p)E_C(\beta)$. Explicitly for $0<p<1$, $K/n\to p$ in probability by $\operatorname{Var}(K/n)=p(1-p)/n$. Both counts grow in probability and $F_k/k$ is bounded by $\log_2 d$, so the means of the normalised terms converge to the indicated rates. Endpoints are identities. Subtract the rate inequality from the one-copy identity.

For $n=mq$ and $p=u/q$, compare each word with one having exactly $mu$ zero flags. Discarding all excess letters down to the shared subword lowers formation by Statement 4, while adding $|K-mu|$ letters costs at most $|K-mu|\log_2 d$ on either side. Thus the absolute deviation from $G(mu,m(q-u))$ is at most this bound. Its mean is at most $\sqrt{np(1-p)}\log_2 d$. Divide by $n$ and use Statement 4 on the $q$-letter block.
:::
:::

::: {.step .qed}
::: pf
The existence input is Hastings, Theorem 1, Eq. (8) (channels with a strict minimum-output-entropy inequality), through Shor, Theorem 1(i),(iii) (equivalence with universal formation additivity). The passage to a state with two identical inputs is the flagged derivation of [sh-reference]{.node}, “Derivation from the cited existence result”. Here the two-copy formula retains all three possible compositions. It supplies the premise of the counterexample in Statement 3.
:::
:::
:::

## Where binding vanishes

::: {.statement title="6. Continuity and known zero sets"}

Under [H1]{.usehyp}, in fixed local dimensions $E_F$, $E_C$, $b$ and each $b_n$ are continuous, including where the support rank changes. Put $\epsilon=\frac12\|\rho-\sigma\|_1$, $\delta=\sqrt{\epsilon(2-\epsilon)}$ and $g(t)=(1+t)h_2(t/(1+t))$. An explicit bound is
$$
 |b(\rho)-b(\sigma)|\le 3\delta\log_2 d+2g(\delta).
$$
The positive-binding set is relatively open. Every state with $b>0$ has a neighbourhood of states with $b>0$. It is nonempty in the dimensions furnished by Statement 5 and their local isometric enlargements. The zero set is relatively closed.

**Direct argument or refereed source.** Pure and separable states have $b=0$. Gurvits–Barnum give a full-dimensional separable ball. The entanglement-breaking supports of Vidal–Dür–Cirac, including the house disc, and the antisymmetric family of Matsumoto–Yura below also have zero binding.

**Conditional on unrefereed preprints.** Fang, Theorem 7, gives $b=0$ on all two-qubit Bell-diagonal states, using Dong–Gao–Ou–Yao–Zhou, Theorem 3.14. Dong–Song–Ye–Adesso–Wang, Theorem 1, gives $b=0$ on the whole $2\times2$ space. Thus a full-dimensional open set consisting of entangled states with $b=0$ exists in $2\times2$ if the latter preprint is correct. In other dimensions with both local factors nontrivial, the existence of such a full-dimensional entangled open set remains open in the literature reviewed here. Interior within a fixed lower-dimensional support is a different question.

:::

::: proof

::: {.step #continuity-sources}
Use the continuity estimate for the regularised quantity itself.

::: pf
Nielsen, Eqs. (6)–(7) and (18)–(19), bounds pure entropy of entanglement in trace distance and mixed $E_F$ in his Bures distance $D=2\sqrt{1-f}$, where $f=\|\sqrt{\rho}\sqrt{\sigma}\|_1$ is the fidelity (his Eq. (10)). In Eq. (18), for his distance $D\le1/e$, the mixed bound is $(5\log_2 d_A+4\log_2 d_B)D-2D\log_2 D$. Synak-Radtke and Horodecki, Proposition 4 and Eq. (66), show that a pure convex roof inherits asymptotic continuity when the input cost has it and grows at most as a constant times log dimension. Asymptotic continuity controls changes even as the dimension grows. After division by $1+\log_2(\dim A\,\dim B)$ the change tends uniformly to zero with the trace distance. Eqs. (71)–(73) apply this to $E_F$. Both results concern the single-copy roof. Winter, Corollary 4, separately bounds $|E_F(\rho)-E_F(\sigma)|$ by $\delta\log_2 d+g(\delta)$ and $|E_C(\rho)-E_C(\sigma)|$ by $2\delta\log_2 d+g(\delta)$. The second estimate controls the many-copy limit directly. Add them for $b$. For fixed $n$, telescoping the tensor powers gives trace distance at most $\min(1,n\epsilon)$, so the first estimate with dimensions $d^n$ gives continuity of $F_n$ and hence $b_n$. No estimate uses a lower bound on the positive eigenvalues.
:::
:::

::: {.step #zero-cases}
Identify states for which every block is additive.

::: pf
A pure target has its unique ray preparation and its entropy adds. A separable target (a mixture of product vectors across $A:B$) and its powers have price zero. For $D_0=d_A d_B>1$, Gurvits and Barnum, Corollary 3, give separability throughout $\|\rho-I/D_0\|_2\le 1/\sqrt{D_0(D_0-1)}$, where $\|M\|_2^2=\operatorname{Tr} M^\dagger M$. The strict inequality gives the open ball. If either local dimension is one the whole space has zero binding.

Vidal, Dür and Cirac, theorem, Eqs. (11)–(12), give additivity with *every* finite-dimensional companion when tracing out Bob on $V$ breaks entanglement with any extra system, meaning that each resulting state on Alice and the extra system is a mixture of product states between them. For the span of $|ii\rangle$ the partial trace reads the letter $i$, leaving exactly such a mixture. This includes the house disc (their Example 1). Matsumoto and Yura, Theorem 1 and Corollary 2, give $F_n=n\log_2(d'-1)$ for states in the totally antisymmetric subspace of $d'-1$ systems of dimension $d'\ge3$, divided as one system against the rest. In this subspace swapping any two systems negates the vector. At $d'=3$ this gives one bit per copy for any state on the span of $(|ij\rangle-|ji\rangle)/\sqrt2$.

For the conditional claims, Fang’s Eq. (33) bounds every block using the exact tensor-power constant from Dong–Gao–Ou–Yao–Zhou. Theorem 7, Eq. (40), matches its lower bound for Bell-diagonal states. The other preprint gives $E_F(A_1A':B_1B')\ge E_F(A_1:B_1)+E_F(A':B')$ for a distinguished qubit pair and finite-dimensional remainder, Eq. (3). For a product input the opposite inequality follows from independent ensembles. The provenance and verification status of both inputs are recorded under “References fetched”.
:::
:::

::: {.step .qed}
::: pf
Continuity makes the strict inequality $b>0$ persist on a neighbourhood in the state space. Local isometric embedding preserves both costs, by identifying the occupied subspace in every ensemble. In particular a flagged witness of Statement 5 can be mixed with a sufficiently small amount of the full-rank maximally mixed state and retains positive binding. The general boundary of the zero set in higher dimensions is not determined by the cited families.
:::
:::
:::

## Symmetry of the law

::: {.statement title="7. All sites can be made alike on average"}

Under [H1]{.usehyp} take any feasible $\mu$. There is a permutation-invariant preparation with its same mean cost, mean free part and distribution of $T$, and with every site's mean $S_j$ equal to $\frac1n\int\sum_i S_i\,d\mu$. This holds in particular at an optimum. Individual pure ladders need not be invariant.

:::

::: proof

::: {.step #sym-average}
Choose a uniformly random permutation independently of the ray.

::: pf
Permute the rungs of that ray and keep the permutation with its original label. Each new component law still has mean $\rho^{\otimes n}$. The uniform mixture is unchanged by every permutation (left multiplication permutes the labels). Each permutation acts by one unitary on Alice's leg and another on Bob's. It preserves $s$, the sum of the $S_i$, and $T$ pointwise while permuting the site readings. Averaging proves the formula. This is [sh-reference]{.node}, companion Statement 1.
:::
:::

::: {.step .qed}
::: pf
In the fair-bit example the optimal ordered products $01$ and $10$ are exchanged. More generally, if $r>1$ and $n>1$, every ray fixed by a transposition as a vector up to phase lies in one of its sign subspaces. Requiring **symmetric vectors** would restrict the mean's support to the $+$ space while $\rho^{\otimes n}$ has full rank on $V^{\otimes n}$. Even allowing both signs can change the price, as the two-bit calculation below shows.
:::
:::
:::

## Measuring the third leg

::: {.statement title="8. The least entropy a reference measurement leaves"}

Under [H1]{.usehyp} purify each rung by adding a reference $R$. On $n$ such triples $F_n$ is the least mean entanglement between $A^n$ and $B^n$ left by a joint rank-one measurement on $R^n$. If $J(A^n\mid R^n)$ is the greatest decrease of Alice's entropy when she learns the outcome of a measurement on $R^n$ (Koashi–Winter’s $I^{\leftarrow}$, with the measurement on the reference), then
$$
 F_n+J(A^n\mid R^n)=n S(\rho_A),\qquad E_C=S(\rho_A)-\lim_{n\to\infty}J(A^n\mid R^n)/n.
$$
The *largest* mean for these same joint rank-one measurements is the entanglement of assistance of $\rho^{\otimes n}$.

:::

::: proof

::: {.step #three-ensemble}
The measurement and the ensemble determine each other.

::: pf
In paired eigenbases write a one-rung purification as $\sum_a\sqrt{\lambda_a}|e_a\rangle_{AB}|a\rangle_R$ and $\rho_n=\rho^{\otimes n}$. A measurement is a list of positive effects summing to the identity on the occupied reference space. Effect $M_x$ leaves the unnormalised matrix $\sqrt{\rho_n}M_x^{\mathsf T}\sqrt{\rho_n}=p_x P_x$ for a rank-one outcome. Its trace gives $p_x$. Conversely insert each desired $p_xP_x$ between the two inverse square roots on the support and transpose. The resulting effects sum to identity. [fd-ensembles]{.node}, Statements 1–2, give the formula for continuous labels too. Statement 1 allows a finite optimum.
:::
:::

::: {.step .qed}
::: pf
Alice starts with $nS(\rho_A)$ bits of entropy. The mean left by a rank-one measurement is exactly the mean of $s$ for the prepared ensemble. Refining a higher-rank effect decreases the mean conditional entropy by concavity, so allowing all measurements gives the same maximal decrease. Now minimise the residual mean and divide by $n$ for the limit of Statement 4. This is Koashi–Winter, Theorem 1, Eqs. (2)–(5). DiVincenzo et al., Eqs. (1)–(4), instead maximise the mean on the same set of pure ensembles. Verstraete, Popp and Cirac, p. 2, the displayed definition of $E_{ij}$ and the theorem following it, maximise entanglement *between two selected spins* using local measurements on each remaining spin of a pure spin system. Their examples use concurrence as the two-spin measure. Joint helper measurements would give assistance for the chosen measure. The ladder retains two entire legs, allows a single joint reference measurement, and minimises the entropy left on them.
:::
:::
:::

## On the circle

::: {.hyp #H3}

Write $|0_L\rangle=|00\rangle$, $|1_L\rangle=|11\rangle$ and let $\rho=(I+zZ+xX)/2$ on the logical span, $x^2+z^2\le1$. The numerical dial uses the diameter $\rho_s=(I+sX)/2$, $0\le s\le1$. Put $h_2(t)=H(t,1-t)$ and $F(s)=h_2((1+\sqrt{1-s^2})/2)$.

:::

::: {.statement title="9. The on-site excess pays for every correlation on the house disc"}

Under [H3]{.usehyp}, every pure ladder is $\sum_w c_w |w\rangle_A|w\rangle_B$, with binary words $w$ of length $n$. Let $W_1,\ldots,W_n$ have joint probabilities $|c_w|^2$. Both legs have cost $H(W_1,\ldots,W_n)$, on-site entropies $H(W_j)$ and total correlation $\sum_j H(W_j)-H(W_1,\ldots,W_n)$. Every length has $F_n=n F(|x|)$ and $b_n=b=0$. A preparation minimises the free part exactly when it is a product preparation with each site's ray law optimal.

:::

::: proof

::: {.step #house-letters}
The logical letters are Schmidt labels for the two legs.

::: pf
Tracing out either leg deletes all off-diagonal words. Tracing further to one site gives its letter distribution.

A rung state of rank two would have the entire logical span as its support, including $|0_L\rangle,|1_L\rangle$ with different Alice states. Statement 2 therefore forces each rung of a free minimiser to be pure. A pure marginal splits off as a tensor factor, by the singular-value decomposition across that rung. Apply this at every site and use Statement 3 for the converse and the marginal optimality. The independent chord law is permutation invariant. Tensor-product atoms with different site labels ordinarily form a whole orbit.
:::
:::

::: {.step #house-add}
The one-rung optimal chord saturates the many-copy bound.

::: pf
By [rb-formation]{.node}, Statements 1 and 4, and [qb-formation]{.node}, Statement 2 on this span, the one-copy minimum is $F(|x|)$, attained at the two real rim points $(x,\pm\sqrt{1-x^2})$ with weights giving the prescribed $z$ (one point if the chord collapses). Tracing out Bob reads the logical letter. Vidal–Dür–Cirac, Eqs. (7)–(12), therefore give additivity with any companion as in Statement 6. This gives $F_n$ at every length, so @eq-binding says $\int T\,d\mu\le\int\sum_j S_j\,d\mu-nF(|x|)$ for every preparation. A mixture flagged between two house states costs exactly the weighted single-copy value per site by Statement 5, since every flag word is additive.
:::
:::

::: {.step .qed}
::: pf
The measurement of Statement 8 preparing the chord on each rung leaves $nF(|x|)$ bits. Hence $J/n=h_2((1+z)/2)-F(|x|)$. At the other extremum one can realise the desired state by rays with the same $z$ and opposite signs of their transverse amplitude. The rim points $(\pm\sqrt{1-z^2},z)$ have convex hull containing $(x,z)$. Their mean entropy equals $S(\rho_A)$, the concavity upper bound. Independent copies attain $n h_2((1+z)/2)$ for assistance. On the fair bit a purification is $(|000\rangle+|111\rangle)/\sqrt2$. Reading $0,1$ on $R$ leaves zero bits and reading $(|0\rangle\pm|1\rangle)/\sqrt2$ leaves one. On the disc $F(|x|)$ is continuous and both bindings vanish even at the pure boundary. Local unitaries rotate the basis and preserve these prices, and local product ancillas can be discarded as in Statement 4.
:::
:::
:::

### Two rungs with a dial

Write $a=\sqrt{(1+\sqrt{1-s^2})/2}$ and $c=s/(2a)$. The two logical chord vectors $u=(a,c)$ and $v=(c,a)$ have inner product $s$ and equal probabilities. Their two-copy preparation has subnormalised columns $u\otimes u/2$, $U=u\otimes v/2$, $V'=v\otimes u/2$, and $v\otimes v/2$. For $0\le t\le\pi/4$ replace only the middle columns by
$$
 U_t=\cos t\,U+\sin t\,V',\qquad V_t=-\sin t\,U+\cos t\,V'.
$$
The squared norms are the new outcome probabilities. Rotation preserves the sum of column projectors, hence the mean remains exactly $\rho_s^{\otimes2}$. For $s<1$ and $t>0$ the two mixed columns have Schmidt rank two across the rungs. In the independent basis $u,v$ their $2\times2$ coefficient matrices have two nonzero entries on opposite corners. They exhibit entanglement *between* rungs while their leg entropy still pays the bound of Statement 9. At $s=1$ the support has one ray.

**Computed, numerical.** The following means are in bits per two-rung block. The probabilities of each logical word determine every column of the table by Statement 9. [Run data](../runs/mc-ladder/examples.json)

![On the two-rung dial the blue circles show the extra on-site entropy, and the red squares show the correlation recovered. The vertical distance between them is the extra cost over the product preparation. Lines join the sampled angles.](../runs/mc-ladder/dial.svg){#fig-ladder-dial}

At $s=0.6$ the product baseline is 0.937991 bits.

| $t/\pi$ | Mean $\sum_j S_j$ | Mean $T$ | On-site excess | Mean cost |
|---:|---:|---:|---:|---:|
| 0.0000 | 0.937991 | 0.000000 | 0.000000 | 0.937991 |
| 0.0625 | 1.009838 | 0.010499 | 0.071847 | 0.999339 |
| 0.1250 | 1.198789 | 0.071002 | 0.260798 | 1.127787 |
| 0.1875 | 1.390804 | 0.166670 | 0.452813 | 1.224134 |
| 0.2500 | 1.468996 | 0.216520 | 0.531004 | 1.252476 |

At three copies the eight independent chord products give 1.406987 bits for the block. The exact values are $2h_2(1/10)$ and $3h_2(1/10)$ at two and three copies. Throughout the continuous dial the on-site excess is at least the correlation by Statement 9. The displayed positive differences at the sampled nonzero angles are numerical.

### The fair bit and the sign of a swap

::: {.statement title="10. A half-bit price for recording the sign first"}

At $s=0,n=2$, the least mean leg entropy is zero. Measuring the swap sign of the two references first and retaining that result, followed by any rank-one refinement, has exact minimum $1/2$ bit per block. The dial endpoints realise both measurements in this example.

:::

::: proof

::: {.step #swap-lower}
A sign eigenvector gives equal probabilities to the ordered words $01$ and $10$.

::: pf
The reference is maximally mixed and the purification of Statement 8 maps its normalised measurement vector to its conjugate in the logical word basis. Swapping the two rungs fixes or negates this vector, so the two coefficients have equal modulus. Write the Shannon entropy of its words as the entropy of the unordered pair plus the mean entropy of the order conditional on that pair. The latter is exactly the probability of unequal letters, since their two orders are equally likely. The average target gives total probability $1/2$ to unequal letters, yielding the bound. This is the binary case of [sh-reference]{.node}, companion Statement 2.
:::
:::

::: {.step .qed}
::: pf
Reading $00,11,(01+10)/\sqrt2,(01-10)/\sqrt2$ reveals the sign and fixes the unordered pair. Thus it attains the bound. In the equal-letter branches $S_1+S_2=T=s(\Psi)=0$. In each opposite-letter branch $S_1+S_2=2$, $T=1$ and $s(\Psi)=1$. The numerical means from the run are $1$, $1/2$ and $1/2$ respectively (to rounding). Reading ordered letters has all three means zero and is already permutation invariant as a law. These are precisely $t=\pi/4$ and $t=0$ on the fair-bit dial. The sign-first price is a restriction on preparations. The source itself has $b_2=0$.
:::
:::
:::

### A check on four Bell states

::: {.hyp #H4}

For this computation only, take the rank-four two-qubit state with probabilities $(90,5,3,2)/100$ on the four maximally entangled vectors having coefficient matrices $P_i/\sqrt2$, where $(P_0,P_1,P_2,P_3)=(I,X,Y,Z)$ are the Pauli matrices. A coefficient matrix $M$ denotes the vector $\sum_{ab}M_{ab}|a\rangle_A|b\rangle_B$. The two-copy support has dimension sixteen.

:::

::: {.statement title="11. Bell-diagonal benchmark and conditional lower bound"}

Under [H4]{.usehyp} put $p_i$ for the probabilities. Choose any sixteen phases with $\theta_{00}=0$ and take a ray with coefficient matrix
$$
 M(\theta)=\tfrac12\sum_{ij}\sqrt{p_i p_j}\,e^{i\theta_{ij}}P_i\otimes P_j .
$$
Each such ray gives a feasible preparation of $\rho^{\otimes2}$ with mean cost $S(MM^\dagger)$. The zero phases attain the mean-field price $2h_2(1/5)$. The upper bound and the one-copy price follow directly below. **Conditional on unrefereed preprints**, the matching two-copy lower bound and $b_2=0$ follow from Fang, Theorem 7 (using Dong–Gao–Ou–Yao–Zhou, arXiv:2606.17729v3, Theorem 3.14), or as a consequence of Dong–Song–Ye–Adesso–Wang, Theorem 1. Neither lower-bound proof has been independently verified in this node.

:::

::: proof

::: {.step #bell-orbit}
Make the off-diagonal entries cancel by local unitaries.

::: pf
Choose independently uniform Pauli matrices $P_a,P_b$ on the two rungs. On Alice apply $Q=P_a\otimes P_b$ and on Bob $\overline Q$, so the coefficient matrix becomes $Q M Q^\dagger$. Conjugation of each Pauli changes only its sign. For two distinct Pauli letters their signs agree for two conjugations and disagree for two (read $I,X,Y,Z$), so the average product of signs is zero. The two independent sign averages thus delete every off-diagonal Bell-word entry. The remaining probabilities are $p_i p_j$. This preparation is exact for every choice of phases, with equal weights $1/16$, and each member costs $S(MM^\dagger)$.
:::
:::

::: {.step .qed}
::: pf
At zero phases the coefficient matrix factors into two copies of $(\sqrt{p_0}I+\sum_{i>0}\sqrt{p_i}P_i)/\sqrt2$. The traceless Pauli sum squares to $(1-p_0)I$. For the stated probabilities the one-copy squared singular values are $4/5,1/5$. For the one-copy lower bound, write a general unit vector as $\sum_i z_i P_i/\sqrt2$ in matrix form. Twice its determinant in absolute value is $|z_0^2-\sum_{i>0}z_i^2|\ge 2|z_0|^2-1$. Its entropy is the increasing convex function $F$ of twice the absolute determinant ([rb-formation]{.node}, proof of Statement 1). Averaging the determinant bound in any preparation and applying Jensen yields $E_F\ge F(2p_0-1)=h_2(1/5)$, attained by the one-rung Pauli orbit at zero phases. This proves the mean-field benchmark without either preprint.

For the conditional two-copy assertion, Fang, Theorem 7, Eq. (40), gives $E_C=E_F=F(2p_0-1)$ for these Bell weights. By Statement 4, every $F_n/n$ lies between those equal endpoints. This supplies a lower bound matching the feasible upper bound even for ensembles whose members have unequal Bell-word amplitudes.
:::
:::
:::

**Computed, numerical.** The search varied all fifteen relative phases together, with an analytic entropy gradient and L-BFGS-B. It started once at the product and 12 times at independent uniform random phases (seed 12062026). Its best feasible cost was 1.4438561898 bits per block, against a mean-field value of 1.4438561898. Every random start reached the same value to the comparison tolerance of $10^{-10}$ bit. Each trial prepares one orbit of vectors with fixed Bell-word amplitudes. The conditional lower bound, if valid, applies to every preparation. We also ran a general-frame check on this example using the same program as for the qutrits below. [Starts, stopping tolerances, final phases and costs](../runs/mc-ladder/examples.json)

### Searching on two qutrits

::: {.hyp #H5}

Each end of the rung now has three levels. Write $\Phi$ for the projector onto $(|00\rangle+|11\rangle+|22\rangle)/\sqrt3$. Take the full-rank state $\rho=f\Phi+(1-f)(I-\Phi)/8$ with $f=8/9$. It has one preferred maximally entangled vector and equal weights on the eight orthogonal directions (an *isotropic state*). All two-copy preparations on the resulting rank-81 support are allowed.

:::

::: {.statement title="12. A certified one-copy price and a two-copy search with an open lower gap"}

Under [H5]{.usehyp}, the exact mean-field price for two copies is $2(\log_2 3-1/3)$ bits. The certificate consists of a supporting plane proved below for every pure qutrit pair and a nine-vector preparation reaching it. Without an additivity assumption the rigorous block bounds here are
$$
 2[\log_2 3-S(\rho)]\le F_2(\rho)\le 2(\log_2 3-1/3).
$$
**Numerical.** A search varying all complex amplitudes and weights of the preparation found no value below the upper endpoint. Whether $b_2=0$ at this state is unresolved. **Conditional on an unrefereed preprint**, Fang’s Theorem 8 and Proposition 12 give a stronger lower endpoint, evaluated below. They still leave a gap.

:::

::: proof

::: {.step #qutrit-price}
Reduce the supporting plane to an inequality on three probabilities.

::: pf
For a pure pair with coefficient matrix $M$, let $x_i=\sqrt{\mu_i}$ be its singular values and $S=\sum_i x_i$. Its entropy is $H(\mu)=-\sum_i\mu_i\log_2\mu_i$. Its overlap with $\Phi$ is $|\operatorname{Tr}M|^2/3\le S^2/3$ by the singular-value decomposition, with equality for $M=\operatorname{diag}(x_i)$. Thus $3\Phi+(\log_2 3-3)I$ bounds the pure cost on all rays exactly when
$$
H(\mu)\ge \left(\sum_i\sqrt{\mu_i}\right)^2+\log_2 3-3
$$
for every probability triple. This is the supporting line of Terhal and Vollbrecht, Eq. (24) at $d=3$. Their argument uses the shapes of the curves in Figs. 1–2 (see footnote 8). The next step proves the line directly. [Terhal–Vollbrecht](../refs/terhal-2000-isotropic-quant-ph-0005062/paper.pdf)
:::
:::

::: {.step #qutrit-simplex}
Find the minimum, including the boundary.

::: pf
Put $L=\ln 2$. Minimise $D=-\sum_i x_i^2\ln x_i^2-LS^2$ on the compact set $x_i\ge0$, $\sum_i x_i^2=1$, with $0\ln 0=0$. At a boundary point, give one zero coordinate the value $u>0$ and multiply the old coordinates by $\sqrt{1-u^2}$. The entropy changes by $O(u^2|\ln u|)$ and the right derivative of $D$ at zero is $-2LS<0$. Every minimum is interior. The multiplier equation there gives $2x_i\ln x_i+c x_i=-LS$ for a common real $c$. The left side is strictly convex in $x_i>0$, so at most two values occur.

After permuting coordinates every candidate therefore has the form $(t,1,1)/\sqrt{t^2+2}$, $t>0$. Along this curve,
$$
\begin{gathered}
D(t)=\ln(t^2+2)-\frac{t^2\ln t^2+L(t+2)^2}{t^2+2},\\
D'(t)=\frac{4t}{(t^2+2)^2}g(t),\qquad
g(t)=L(t+1-2/t)-2\ln t .
\end{gathered}
$$
The three values $1,\sqrt2,2$ are zeros of $g$. Since $t^2g'(t)=Lt^2-2t+2L$ is quadratic, Rolle’s theorem gives exactly these three zeros, each simple (a multiple zero would supply a third zero of $g'$). The sign of $g$ starts negative as $t\downarrow0$ and alternates. The two minima are $t=1,2$, and both give $D=\ln3-3L$. Dividing by $L$ proves the inequality, with equality exactly at $(1/3,1/3,1/3)$ and the permutations of $(2/3,1/6,1/6)$. Averaging the plane at $f=8/9$ gives the lower price $\log_2 3-1/3$.
:::
:::

::: {.step #qutrit-ensemble}
Attain the plane with nine vectors.

::: pf
For the upper certificate let $\omega=e^{2\pi i/3}$. Take the nine qutrit vectors $v$ given by cyclic shifts of $(0,1,-\omega^k)/\sqrt2$ for $k=0,1,2$, and write $\Pi_v=|v\rangle\langle v|$. Use the unit coefficient matrices $M_v=(I+\Pi_v)/\sqrt6$, each with probability $1/9$. Their squared singular values are $2/3,1/6,1/6$, giving exactly the supporting price. To verify the target, $\sum_v\Pi_v=3I$ by summing the three phases, and $|\langle v|w\rangle|^2=1/4$ for distinct labels. Accordingly the Gram matrix of the nine weighted vectors $M_v/3$ has diagonal $1/9$ and off-diagonal $7/72$. Its eigenvalues are $8/9$ on the constant vector and $1/72$ on the orthogonal complement. The sum of the $M_v$ is proportional to $I$, so the distinguished physical eigenvector is the maximally entangled vector defining $\Phi$. This identifies the ensemble average exactly. The checker below also constructs the entire density matrix directly in exact arithmetic.
:::
:::

::: {.step #qutrit-lower}
Locate the unanswered two-copy question.

::: pf
Concavity of conditional entropy says the entropy difference $S(AB)-S(B)$ on an ensemble mean is at least its average on the ensemble members (strong subadditivity with the classical label, as used in Winter, proof of Lemma 2). On pure members that difference is minus the entanglement. Apply this to any preparation of $\rho^{\otimes2}$, using $\rho_B=I/3$. Independent copies of the previous preparation give the upper bound. The support is all of $A\otimes B$, so tracing out Bob can transmit an arbitrary qutrit on Alice intact, including one entangled with an external system. It fails the Vidal–Dür–Cirac hypothesis on either leg. It is also outside the antisymmetric support, and both local ranks are three. The qubit statements do not apply. For this overlap Fang’s higher-dimensional interval, Eqs. (65)–(67), (72), has distinct endpoints. We found no theorem deciding the two-copy equality here.
:::
:::

::: {.step .qed}
::: pf
Every preparation with a specified number $k$ of outcomes is accessible. In Alice-leg/Bob-leg order form the square matrix $L$ whose rows are the flattened product amplitudes $M_v\otimes M_w/9$. The target of such rows is $L^{\mathsf T}\bar L$. For a complex $k\times81$ matrix $Q$ with $Q^\dagger Q=I$, use the rows of $QL$ as subnormalised pure vectors. Their squared norms are the weights. Conversely, for any rows $C$ giving that target, $Q=CL^{-1}$ satisfies $Q^\dagger Q=I$. Zero rows are permitted. This is the finite measurement/ensemble correspondence of Statement 8 in a different basis. No phase, modulus, orbit or marginal of an individual member is fixed.

At $k=81^2$ this covers at least one global optimum however many atoms an arbitrary law uses. Take a finite optimum from [rf-duality]{.node}, Statements 1 and 3. Its projectors touch the same block supporting plane. If they are linearly dependent, adjust their weights along a dependence until one reaches zero. The mean is fixed and the cost, being given by that plane on the contacts, is fixed too. At most $81^2$ linearly independent Hermitian matrices remain. This is a parameter-count argument. Finding the global minimum in those parameters is a separate problem.
:::
:::
:::

**How the search moves.** Start from the exact product preparation, a complex Gaussian isometry, or a perturbation of a product isometry. For the latter, split repeated product rows equally if necessary, add a complex Gaussian matrix scaled to $0.35$ times unit column norm in root mean square, and orthonormalise the columns. For a row reshaped as $M$, write $p=\operatorname{Tr}(MM^\dagger)$ and let $s_l$ be its singular values. Its contribution is $-\sum_l s_l^2\log_2(s_l^2/p)$. The program differentiates the whole sum, projects the derivative onto directions preserving orthonormality to first order, takes a conjugate-gradient step with a decrease test, and orthonormalises by QR. This varies the probabilities as well as the rays. The row costs, seeds, step budgets, stopping reasons and target residuals are in the [run record](../runs/mc-ladder/frames.json).

**Certified one-copy price.** The exact checker verifies the boundary derivative, the single-variable calculation for the lower plane, and the spectral and barycentre identities for the upper ensemble. The numerical enclosure for the logarithm uses only integer powers. With $m=1000000$ and $k=1584962$, the inequalities $2^k<3^m<2^{k+1}$ give the certified one-copy interval $[1877443/1500000,3754889/3000000]$. Doubling it gives the mean-field interval $[1877443/750000,3754889/1500000]$. The analytic single-copy value is 1.2516291674 bits to rounding.

**Numerical two-copy results, bits per block.** Each row includes an exact product start. The product preparation is a critical point by [mc-fluct]{.node}, Statement 1, so gradient descent leaves it in place and only the non-product starts test for a saving. The random and perturbed columns give the lowest final cost from each kind of non-product start. The partial searches at the largest size used a shorter step budget.

| Atoms | Seeds per non-product start type | Step budget | Best random | Best perturbed | Product |
|---:|:---|---:|---:|---:|---:|
| 81 | 13, 37, 71, 103 | 240 | 2.5129673484 | 2.5032586079 | 2.5032583348 |
| 108 | 13, 37, 71, 103 | 200 | 2.5105570966 | 2.5032586108 | 2.5032583348 |
| 6561 | 13 | 24 | 2.5714377093 | 2.5074735971 | 2.5032583348 |

The best upper bound found was the product price, 2.5032583348. With all product starts excluded the best was 2.5032586079. Across 21 runs the largest entrywise error in the ensemble mean was 3.2e-16. The gradient stopping threshold was $10^{-8}$ and the comparison tolerance $10^{-9}$ bit. All qutrit runs from random and perturbed starts reached their step budgets. These searches give feasible prices. Finding no improvement proves nothing about the global minimum.

The unconditional lower endpoint from conditional entropy is 1.4967416652 bits to rounding. Conditional on Fang’s Theorem 8 and Proposition 12, the lower endpoint improves to 2.4779088035. To reproduce this number put $c=2f-1=7/9$ in Eq. (67), middle branch. Its Eq. (66) becomes $2r^3+15r^2-8=0$ for the positive root. The upper endpoint exceeds even this conditional lower bound.

As a control on the search method, the same general-frame optimizer on the Bell example of Statement 11 used 18 starts with 16 and 32 atoms. Its best random start reached 1.4438561898 bits, matching the independently known mean-field price of 1.4438561898 to the comparison tolerance. [Run data](../runs/mc-ladder/frames.json)

## What was computed and checked

[The script](../src/mc-ladder/ladder.py) writes [one JSON record](../runs/mc-ladder/examples.json) containing the command, repository revision, sizes, seed, stopping tolerances and results. The dial and swap computations use exact ensemble identities evaluated in floating point. The Bell search uses squared singular values for the entropy and differentiates it with respect to the phases. Entropy is in bits per block throughout. No floating-point number in the run is an arithmetic certificate.

[The tests](../test/mc-ladder/test_ladder.py) compare the dial against explicit physical reduced matrices, including the three-copy product preparation, both pure and classical endpoints, strict rung entanglement in the interior, and the known additive minimum. For the phase search they form and average all sixteen physical orbit projectors, independently diagonalise Alice's state, difference every phase numerically to check the gradient, reproduce the saved costs and compare with the exact analytic benchmark. The [general-frame tests](../test/mc-ladder/test_frames.py) independently trace the physical matrices, check complex derivatives by finite differences, and replay the best non-product-start runs on both sources. A [separate exact checker](../test/mc-ladder/test_certificate.py) imports no solver code. It forms the one-copy qutrit ensemble in the field generated by $i\sqrt3$, checks its barycentre and pure spectra, and verifies the rational enclosure by integer powers. For the lower plane it checks the proof’s derivatives, zeros and two minimum values symbolically. The [general-frame search](../src/mc-ladder/frames.py) writes the [second run record](../runs/mc-ladder/frames.json). The [plot script](../src/mc-ladder/plot_dial.py) draws @fig-ladder-dial from the saved dial rows. Run these commands from the repository root.

~~~sh
bin/light -- .venv/bin/python -B src/mc-ladder/ladder.py
bin/light -- .venv/bin/python -B src/mc-ladder/frames.py
bin/light -- .venv/bin/python -B src/mc-ladder/plot_dial.py
bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-ladder
~~~

## Is this the natural form?

The same one-rung plane explains all lengths. Its sum over rungs is the Kronecker-sum plane of Audenaert and Braunstein. Statement 3a identifies exactly when it remains below the pure-leg entropy for a given target. When it fails, Statement 3 measures what one can save at the prescribed mean. On the house disc the letters give the entire calculation. Measuring the purifying leg gives its operational interpretation.

## Unresolved / failed

The free-part lead holds. The assertion that every atom of a preparation beating mean field has $T>0$ fails by the mixed preparation of Statement 3. The unrestricted product-preparation **minimum** is $nE_F$, and an individual product preparation can cost more. Free minimisers need not have product rungs. The general shape of the zero-binding set and a bound on the block length needed to see a given saving remain undetermined here. The two-qutrit search in Statement 12 leaves $b_2$ open. Whether the normalised sequence $b_n$ ever decreases at successive lengths for an actual state is also open here. The strictly positive example uses the existence result behind Statement 5 and has no numerical gap estimate in this node.

## Proposed dictionary entries

- A rung is the labelled pair $A_j B_j$. A product preparation has pure atoms factoring over all rungs. A permutation-invariant preparation is a law unchanged by permuting the rungs.
- $S_j(\Psi)$ is the entropy at Alice's site $j$. $T(\Psi)=\sum_j S_j(\Psi)-S(A^n)_\Psi$ is her total correlation. Both leg decompositions give the same total cost.
- $F_n(\rho)=E_F(\rho^{\otimes n})$ is a block cost. $b_n=E_F-F_n/n$ and $b=E_F-E_C$ are binding energies per site, in bits. The auxiliary boson number $N$ of [bo-limits]{.node}, Statement 2, is a separate parameter.

## References fetched

Each new local folder contains the paper, layout-preserving text and abstract. The first two distinguish the measurement tasks. The 2026 preprints below are conditional inputs.

- DiVincenzo, Fuchs, Mabuchi, Smolin, Thapliyal and Uhlmann, *Entanglement of Assistance*, Eqs. (1)–(4). [Local copy](../refs/divincenzo-1998-assistance-quant-ph-9803033/paper.pdf) · [arXiv](https://arxiv.org/abs/quant-ph/9803033)
- Verstraete, Popp and Cirac, *Entanglement versus Correlations in Spin Systems*, p. 2, unnumbered definition of $E_{ij}$ and theorem. [Local copy](../refs/verstraete-2003-localizable-quant-ph-0307009/paper.pdf) · [arXiv](https://arxiv.org/abs/quant-ph/0307009)
- Fang, *Entanglement cost of quantum depolarization*, v1, Theorem 7, Eq. (40). Remark 4 specifies its reliance on the exact constant in Dong–Gao–Ou–Yao–Zhou, Theorem 3.14. [Local copy](../refs/fang-2026-depolarization-2610.00187/paper.pdf) · [arXiv](https://arxiv.org/abs/2610.00187)
- Dong, Song, Ye, Adesso and Wang, *Entanglement Cost of an Arbitrary State of Two Qubits*, v1, Theorem 1, Eqs. (3), (S23)–(S24). The acknowledgements state that OpenAI Codex (GPT-6 Astra), the model family of this node’s author, helped the authors develop and check Theorem 1. The proof was therefore refereed separately by a model of the other provider (Claude Opus 5.5, 2026-12-11). The referee followed it step by step and found no gap. Two published inputs were checked only numerically: Hanner’s inequality for Schatten norms and the Ruskai–Szarek–Werner normal form of qubit channels. The result stays a cited preprint, checked by us, and is not a result proved in this collection. [Referee report](../explore/two-qubit-cost/referee.md) [Local copy](../refs/dong-2026-two-qubit-cost-2611.40180/paper.pdf) · [arXiv](https://arxiv.org/abs/2611.40180)

- Dong, Gao, Ou, Yao and Zhou, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, arXiv:2606.17729v3, Definition 2.11 and Theorem 3.14, fetched and read in round 2. It concerns a qubit noise evolution with a full-rank stationary state. The evolution relaxes to that state, is reversible in its weighted inner product, preserves diagonal matrices and scales off-diagonal matrix units by nonnegative numbers in its eigenbasis. The theorem says its optimal logarithmic-Sobolev constant (the rate in the entropy-versus-dissipation bound) is unchanged by taking any number of independent copies. Fang uses this exact equality for a specially chosen evolution to obtain Eq. (30). [Local copy](../refs/dong-2026-qubit-tensorization-2606.17729/paper.pdf) · [arXiv](https://arxiv.org/abs/2606.17729v3)

Prior local sources used above include [Nielsen, Eqs. (6)–(7), (18)–(19)](../refs/nielsen-1999-continuity-entanglement-quant-ph-9908086/paper.pdf), [Synak-Radtke and Horodecki, Proposition 4](../refs/synak-2005-asymptotic-continuity-quant-ph-0507126/paper.pdf), [Winter, Corollary 4](../refs/winter-2015-tight-continuity-1507.07775/paper.pdf), [Vidal–Dür–Cirac, Eqs. (11)–(12)](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf), [Matsumoto–Yura, Corollary 2](../refs/matsumoto-2003-antisymmetric-cost-quant-ph-0306009/paper.pdf), [Gurvits–Barnum, Corollary 3](../refs/gurvits-2002-separable-balls-quant-ph-0204159/paper.pdf), [Hayden–Horodecki–Terhal, Theorem 1](../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf), [Koashi–Winter, Theorem 1](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf), [Hastings, Theorem 1](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf) and [Shor, Theorem 1](../refs/shor-2003-additivity-quant-ph-0305035/paper.pdf).

## Changes after review round 1

- **M1, status of the 2026 inputs.** Statements 6 and 11 identify the precise preprint-dependent conclusions. Fang’s tensor-power input was fetched and read. The house calculation and the one-copy Bell benchmark use independent arguments. Statement 12 gives the qutrit search a separate one-copy certificate.
- **M2, prior work and the converse.** Statement 3a distinguishes the literature’s pointwise strong superadditivity from the fixed-target, fixed-plane test. Audenaert–Braunstein, Pomeransky and Vidal–Dür–Cirac are cited at the equations used. On the occupied support, uniqueness of the free-cost plane gives a new route to necessity in Pomeransky’s fixed-state argument (§IV, Eqs. (39)–(46)).
- **M3, searching beyond the Bell benchmark.** Statement 12 replaces the phase-only example as the search for binding. All complex parameters of two-qutrit preparations vary, including a run at the full finite cardinality bound. The Bell example is retained as a check of both search methods. The product upper bound is attained exactly. A matching two-qutrit lower bound is open.
- **Minors 1–9.** The dial has a figure before the table and a non-strict analytic inequality. Statement 2 gives the pure-pair and Bob-register structure for each atom. Statement 3 states the exact saving identity with a nonnegative integrand for the penalty. The leg choice, successive-length question, two continuity terms and measured reference are explicit. The flag and house proofs have shorter paragraphs. Both preprints’ provenance is recorded above.
