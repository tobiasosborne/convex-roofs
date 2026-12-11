---
id: "mc-ladder"
title: "The cost of preparing a ladder"
status: "draft"
depends: "[fd-ensembles]{.node}, [rf-duality]{.node}, [sh-reference]{.node}, [in-ecost]{.node}, [rb-formation]{.node}, [qb-formation]{.node}."
---

One copy is one rung, with Alice at one end and Bob at the other. To price a pure ladder, read the entropy of Alice's whole leg. Reading each of her sites separately counts some information more than once. The excess is exactly the total correlation between her sites.

On the simplest ladder Alice and Bob hold the same fair bit on each rung. Reading the two ordered bits prepares the two rungs for free. Reading first whether an exchange has sign $+$ or $-$ costs half a bit for the block. The price depends on what the preparation reveals, even when forgetting its record leaves exactly the same state.

**Status and prior work.** Draft arguments below await cross-provider review. Entropy subadditivity supplies the first identity. Synak-Radtke and Horodecki, Eqs. (71)–(73), already give the one-rung refinement argument for its free part. Koashi and Winter, Theorem 1, and [sh-reference]{.node}, Statements 1–2, give the reference measurement, permutation averaging and swap-sign results. The contributions here are the equality conditions for the free part of an entire ladder, the bounds on total correlation for a saving, and the worked comparisons. The sources for additivity and continuity are identified at their use.

## Reading the two legs

::: {.hyp #H1}

Let $\rho$ be a density matrix on finite-dimensional $A\otimes B$. Its support $V$ has dimension $r\ge1$. There are $n\ge1$ labelled sites. Put $d_A=\dim A$, $d_B=\dim B$, $d=\min(d_A,d_B)$. Entropies are in bits and logarithms are base two. The preparations are ordinary complex quantum preparations, also for targets with real coefficients. Write $P_\Psi=|\Psi\rangle\langle\Psi|$.

:::

::: {.statement title="1. The ladder identity"}

A pure ladder is a ray in $V^{\otimes n}$. Its cost is $s(\Psi)=S(A^n)_\Psi$, the entropy of the reduced state on $A_1\cdots A_n$. Write $\tau_j=\operatorname{Tr}_{\ne j}P_\Psi$ for its state on rung $A_j B_j$, $S_j=S(A_j)_\Psi$, and $T=\sum_j S_j-S(A^n)_\Psi$. A preparation is a law $\mu$ of these rays with mean $\rho^{\otimes n}$. Under [H1]{.usehyp},
$$
 F_n(\rho)=E_F(\rho^{\otimes n})=\min_\mu\int\left(\sum_j S_j-T\right)d\mu .
$$ {#eq-ladder}

Here $T\ge0$, with equality exactly when Alice's whole reduced state is the product of its one-site marginals. Bob's leg gives the same cost. His total correlation differs from Alice's by $\sum_j[S(B_j)-S(A_j)]$, which can be nonzero.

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

Under [H1]{.usehyp}, $\min_\mu\int\sum_j S_j\,d\mu=nE_F(\rho)$. Fix any supporting matrix $W$ on $V$ for the one-copy roof at $\rho$. This means $\operatorname{Tr}(W\rho)=E_F(\rho)$ and $\operatorname{Tr}(WP_\phi)\le s(\phi)$ on every ray of $V$.

A feasible $\mu$ attains the free minimum exactly when, almost surely at each $j$, both conditions hold:

1. All unit vectors in $\operatorname{supp}\tau_j$ have the same reduced state on $A_j$.
2. $E_F(\tau_j)=\operatorname{Tr}(W\tau_j)$.

Such a preparation has $T=0$ almost surely. Its rungs may still be entangled with each other.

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
Condition 1 makes Alice at this site independent of all remaining rungs.

::: pf
For an orthonormal basis $e_a$ of $\operatorname{supp}\tau_j$, the condition and linearity give $\operatorname{Tr}_{B_j}|e_a\rangle\langle e_b|=\delta_{ab}(\tau_j)_A$. For $a\ne b$, apply the condition to $(e_a\pm e_b)/\sqrt2$ and $(e_a\pm i e_b)/\sqrt2$ and subtract. Expand $\Psi=\sum_a e_a\otimes v_a$ using vectors $v_a$ on the other rungs. Tracing $B_j$ now leaves $(\tau_j)_A\otimes\sum_a |v_a\rangle\langle v_a|$. Trace the other Bob sites. Factoring off Alice sites successively gives a product on $A^n$, so $T=0$ by Statement 1.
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

Set $b_n=E_F(\rho)-F_n(\rho)/n$. Under [H1]{.usehyp}, $n b_n$ is the maximum over preparations of
$$
 \int T\,d\mu-\left(\int\sum_j S_j\,d\mu-nE_F(\rho)\right).
$$ {#eq-binding}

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
Subtract @eq-ladder from the product minimum to obtain @eq-binding. Statement 2 gives the nonnegativity of the parenthesis. More precisely $k_j=S_j-\operatorname{Tr}(W\tau_j)\ge0$ pointwise and $g=\int(T-\sum_j k_j)d\mu$. The original on-site excess is an average and may have negative integrand if written $\sum_j S_j-nE_F(\rho)$. A strict saving gives positive mass where $T>\sum_j k_j$. In fact the mean excess must then be strictly positive by Statement 2, since zero excess forces $T=0$ almost surely. For $n\log_2 d_A>0$, $T\le n\log_2 d_A$ gives $\mu(T>0)\ge\int T\,d\mu/(n\log_2 d_A)$.
:::
:::

::: {.step .qed}
::: pf
Take any strictly cheaper finite law (existence for two identical copies is given in Statement 5) and mix it with an optimal product law, giving each half the probability. This still saves half the original gain and gives positive mass to product rays with $T=0$. Even an optimum can contain such atoms. Locally flag the two-copy saving state of Statement 5 against a pure product state, with both probabilities positive. Optimise separately for each flag word as in that statement. The word with two saving states yields a strict saving, and the word with two pure product states forces $T=0$. Conversely, exchange Alice and Bob in the Bell-basis example of Statement 2. Alice's leg is then pure with two maximally mixed sites in every atom. Both the unrestricted and product minima are zero, yet $\int T\,d\mu=2$. Using independent Bell bases on disjoint pairs of an even number of sites gives $\int T\,d\mu=n$ bits at optimum.
:::
:::
:::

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
Local unitary conjugations and their inverses take feasible laws to feasible laws and preserve every Schmidt spectrum. A local ancilla can be adjoined by sampling its pure spectral decomposition independently on each side. Conversely, discarding local systems cannot increase formation. For a pure input measure each discarded system in an orthonormal basis and keep the labels. At Alice's measurement the conditional Bob states average to his original state, so their mean entropy cannot increase. At Bob's measurement use Alice's entropy in each branch. The retained pure branches prepare the partial trace when labels are forgotten. Average an optimal input law to get the mixed-state assertion. This argument also applies to blocks. Take the limit for $E_C$ and subtract for $b_n,b$. The per-site bounds assert monotonicity on multiples. For a check on what follows from subadditivity alone, the abstract subadditive sequence $a_n=\lceil n/2\rceil$ has $a_2/2<a_3/3$, so the normalised savings can decrease in such sequences.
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
Write $K$ for a binomial count of $n$ draws with success probability $p$. Since $G(k,n-k)\le F_k(\alpha)+F_{n-k}(\beta)$, division by $n$ in @eq-flags gives $E_C(\omega_p)\le pE_C(\alpha)+(1-p)E_C(\beta)$. Explicitly for $0<p<1$, $K/n\to p$ in probability by $\operatorname{Var}(K/n)=p(1-p)/n$. Both counts grow in probability and $F_k/k$ is bounded by $\log_2 d$, so the means of the normalised terms converge to the indicated rates. Endpoints are identities. Subtract the rate inequality from the one-copy identity. For $n=mq$ and $p=u/q$, compare each word with one having exactly $mu$ zero flags. Discarding all excess letters down to the shared subword lowers formation by Statement 4, while adding $|K-mu|$ letters costs at most $|K-mu|\log_2 d$ on either side. Thus the absolute deviation from $G(mu,m(q-u))$ is at most this bound. Its mean is at most $\sqrt{np(1-p)}\log_2 d$. Divide by $n$ and use Statement 4 on the $q$-letter block.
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
The positive-binding set is relatively open. Every state with $b>0$ has a neighbourhood of states with $b>0$. It is nonempty in the dimensions furnished by Statement 5 and their local isometric enlargements. The zero set is relatively closed and contains a full-dimensional open ball of separable states. It also contains entangled states, including all the families below.

:::

::: proof

::: {.step #continuity-sources}
Use the continuity estimate for the regularised quantity itself.

::: pf
Nielsen, Eqs. (6)–(7) and (18)–(19), bounds pure entropy of entanglement in trace distance and mixed $E_F$ in his Bures distance. In Eq. (18), for his distance $D\le1/e$, the mixed bound is $(5\log_2 d_A+4\log_2 d_B)D-2D\log_2 D$. Synak-Radtke and Horodecki, Proposition 4 and Eq. (66), show that a pure convex roof inherits asymptotic continuity when the input cost has it and grows at most as a constant times log dimension. Eqs. (71)–(73) apply this to $E_F$. Both results concern the single-copy roof. Winter, Corollary 4, separately bounds $|E_F(\rho)-E_F(\sigma)|$ by $\delta\log_2 d+g(\delta)$ and $|E_C(\rho)-E_C(\sigma)|$ by $2\delta\log_2 d+g(\delta)$. The second estimate controls the many-copy limit directly. Add them for $b$. For fixed $n$, telescoping the tensor powers gives trace distance at most $\min(1,n\epsilon)$, so the first estimate with dimensions $d^n$ gives continuity of $F_n$ and hence $b_n$. No estimate uses a lower bound on the positive eigenvalues.
:::
:::

::: {.step #zero-cases}
Identify states for which every block is additive.

::: pf
A pure target has its unique ray preparation and its entropy adds. A separable target (a mixture of product vectors across $A:B$) and its powers have price zero. For $D_0=d_A d_B>1$, Gurvits and Barnum, Corollary 3, give separability throughout $\|\rho-I/D_0\|_2\le 1/\sqrt{D_0(D_0-1)}$, where $\|M\|_2^2=\operatorname{Tr} M^\dagger M$. The strict inequality gives the open ball. If either local dimension is one the whole space has zero binding.

Vidal, Dür and Cirac, theorem, Eqs. (11)–(12), give additivity with *every* finite-dimensional companion when tracing out Bob on $V$ breaks entanglement with any extra system, meaning that each resulting state on Alice and the extra system is a mixture of product states between them. For the span of $|ii\rangle$ the partial trace reads the letter $i$, leaving exactly such a mixture. This includes the house disc (their Example 1). Matsumoto and Yura, Theorem 1 and Corollary 2, give $F_n=n\log_2(d'-1)$ for states in the totally antisymmetric subspace of $d'-1$ systems of dimension $d'\ge3$, divided as one system against the rest. In this subspace swapping any two systems negates the vector. At $d'=3$ this gives one bit per copy for any state on the span of $(|ij\rangle-|ji\rangle)/\sqrt2$.

Two recent preprints give further zero sets. Fang, Theorem 7, Eq. (40), gives $E_C=E_F$ on all two-qubit mixtures of the four Bell basis vectors. Dong, Song, Ye, Adesso and Wang, Theorem 1, Eq. (3), give the stronger inequality $E_F(A_1A':B_1B')\ge E_F(A_1:B_1)+E_F(A':B')$ when $A_1,B_1$ are qubits, with arbitrary finite-dimensional $A',B'$. Applied to a product it gives additivity by the reverse product-ensemble bound. Hence in $2\times2$ the entire state space, including open sets of entangled states, has $b=0$ according to this preprint. These are cited results. The Bell-diagonal benchmark below already follows from Fang's narrower theorem.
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

Under [H1]{.usehyp} purify each rung by adding a reference $R$. On $n$ such triples $F_n$ is the least mean entanglement between $A^n$ and $B^n$ left by a joint rank-one measurement on $R^n$. If $J(A^n\mid R^n)$ is the greatest decrease of Alice's entropy when she learns the outcome, then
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
Tracing out either leg deletes all off-diagonal words. Tracing further to one site gives its letter distribution. A rung state of rank two would have the entire logical span as its support, including $|0_L\rangle,|1_L\rangle$ with different Alice states. Statement 2 therefore forces each rung of a free minimiser to be pure. A pure marginal splits off as a tensor factor, by the singular-value decomposition across that rung. Apply this at every site and use Statement 3 for the converse and the marginal optimality. The independent chord law is permutation invariant. Tensor-product atoms with different site labels ordinarily form a whole orbit.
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

At $s=0.6$ the product baseline is 0.937991 bits.

| $t/\pi$ | Mean $\sum_j S_j$ | Mean $T$ | On-site excess | Mean cost |
|---:|---:|---:|---:|---:|
| 0.0000 | 0.937991 | 0.000000 | 0.000000 | 0.937991 |
| 0.0625 | 1.009838 | 0.010499 | 0.071847 | 0.999339 |
| 0.1250 | 1.198789 | 0.071002 | 0.260798 | 1.127787 |
| 0.1875 | 1.390804 | 0.166670 | 0.452813 | 1.224134 |
| 0.2500 | 1.468996 | 0.216520 | 0.531004 | 1.252476 |

At three copies the eight independent chord products give 1.406987 bits for the block. The exact values are $2h_2(1/10)$ and $3h_2(1/10)$ at two and three copies. The on-site excess exceeds the correlation at every nonzero dial setting in the table. The inequality for the entire continuous dial follows from Statement 9.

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

### A search on four Bell states

::: {.hyp #H4}

For this computation only, take the rank-four two-qubit state with probabilities $(90,5,3,2)/100$ on the four maximally entangled vectors having coefficient matrices $P_i/\sqrt2$, where $(P_0,P_1,P_2,P_3)=(I,X,Y,Z)$ are the Pauli matrices. A coefficient matrix $M$ denotes the vector $\sum_{ab}M_{ab}|a\rangle_A|b\rangle_B$. The two-copy support has dimension sixteen.

:::

::: {.statement title="11. Feasible two-copy search and its independent lower bound"}

Under [H4]{.usehyp} put $p_i$ for the probabilities. Choose any sixteen phases with $\theta_{00}=0$ and take a ray with coefficient matrix
$$
 M(\theta)=\tfrac12\sum_{ij}\sqrt{p_i p_j}\,e^{i\theta_{ij}}P_i\otimes P_j .
$$
Each such ray gives a feasible preparation of $\rho^{\otimes2}$ with mean cost $S(MM^\dagger)$. The zero phases attain the mean-field price $2h_2(1/5)$. This is also a lower bound for *all* two-copy preparations by Fang, Theorem 7. Hence $b_2=0$ here.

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
At zero phases the coefficient matrix factors into two copies of $(\sqrt{p_0}I+\sum_{i>0}\sqrt{p_i}P_i)/\sqrt2$. The traceless Pauli sum squares to $(1-p_0)I$. For the stated probabilities the one-copy squared singular values are $4/5,1/5$. Independently, Fang, Theorem 7, Eq. (40), gives $E_C=E_F=F(2p_0-1)$ for these Bell weights. By Statement 4, every $F_n/n$ lies between those equal endpoints. This supplies a lower bound matching the feasible upper bound even for ensembles whose members have unequal Bell-word amplitudes.
:::
:::
:::

**Computed, numerical.** The search varied all fifteen relative phases together, with an analytic entropy gradient and L-BFGS-B. It started once at the product and 12 times at independent uniform random phases (seed 12062026). Its best feasible cost was 1.4438561898 bits per block, against a mean-field value of 1.4438561898. Every random start reached the same value to the comparison tolerance of $10^{-10}$ bit. Each trial prepares one orbit of vectors with fixed Bell-word amplitudes. The proof of the lower bound is independent of that restriction. [Starts, stopping tolerances, final phases and costs](../runs/mc-ladder/examples.json)

## What was computed and checked

[The script](../src/mc-ladder/ladder.py) writes [one JSON record](../runs/mc-ladder/examples.json) containing the command, repository revision, sizes, seed, stopping tolerances and results. The dial and swap computations use exact ensemble identities evaluated in floating point. The Bell search uses squared singular values for the entropy and differentiates it with respect to the phases. Entropy is in bits per block throughout. No floating-point number in the run is an arithmetic certificate.

[The tests](../test/mc-ladder/test_ladder.py) compare the dial against explicit physical reduced matrices, including the three-copy product preparation, both pure and classical endpoints, strict rung entanglement in the interior, and the known additive minimum. For the search they form and average all sixteen physical orbit projectors, independently diagonalise Alice's state, difference every phase numerically to check the gradient, reproduce the saved costs and compare with the exact analytic benchmark. They also exercise the stated input domain and invalid inputs. Run both commands from the repository root.

~~~sh
bin/light -- .venv/bin/python -B src/mc-ladder/ladder.py
bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-ladder
~~~

## Is this the natural form?

For one copy the supporting plane prices every preparation. On the ladder the *same* plane prices every rung. This gives a pointwise nonnegative excess $S_j-\operatorname{Tr}(W\tau_j)$ and says exactly what the mean correlation must pay before preparation becomes cheaper. On the house disc the letters already give the whole calculation. The purification gives the operational reading whenever a third party chooses the preparation by making a measurement.

## Unresolved / failed

The free-part lead holds. The assertion that every atom of a preparation beating mean field has $T>0$ fails by the mixed preparation of Statement 3. The unrestricted product-preparation **minimum** is $nE_F$, and an individual product preparation can cost more. Free minimisers need not have product rungs. The general shape of the zero-binding set and a bound on the block length needed to see a given saving remain undetermined here. The numerical search checks one rank-four state with a known answer. The strictly positive example uses the existence result behind Statement 5 and has no numerical gap estimate in this node.

## Proposed dictionary entries

- A rung is the labelled pair $A_j B_j$. A product preparation has pure atoms factoring over all rungs. A permutation-invariant preparation is a law unchanged by permuting the rungs.
- $S_j(\Psi)$ is the entropy at Alice's site $j$. $T(\Psi)=\sum_j S_j(\Psi)-S(A^n)_\Psi$ is her total correlation. Both leg decompositions give the same total cost.
- $F_n(\rho)=E_F(\rho^{\otimes n})$ is a block cost. $b_n=E_F-F_n/n$ and $b=E_F-E_C$ are binding energies per site, in bits. The auxiliary boson number $N$ of [bo-limits]{.node}, Statement 2, is a separate parameter.

## References fetched

Each new local folder contains the paper, layout-preserving text and abstract. The first two distinguish the three measurement tasks. The last two give current additivity inputs for the larger numerical example and the topology statement.

- DiVincenzo, Fuchs, Mabuchi, Smolin, Thapliyal and Uhlmann, *Entanglement of Assistance*, Eqs. (1)–(4). [Local copy](../refs/divincenzo-1998-assistance-quant-ph-9803033/paper.pdf) · [arXiv](https://arxiv.org/abs/quant-ph/9803033)
- Verstraete, Popp and Cirac, *Entanglement versus Correlations in Spin Systems*, p. 2, unnumbered definition of $E_{ij}$ and theorem. [Local copy](../refs/verstraete-2003-localizable-quant-ph-0307009/paper.pdf) · [arXiv](https://arxiv.org/abs/quant-ph/0307009)
- Fang, *Entanglement cost of quantum depolarization*, v1, Theorem 7, Eq. (40). [Local copy](../refs/fang-2026-depolarization-2610.00187/paper.pdf) · [arXiv](https://arxiv.org/abs/2610.00187)
- Dong, Song, Ye, Adesso and Wang, *Entanglement Cost of an Arbitrary State of Two Qubits*, v1, Theorem 1, Eqs. (3), (S23)–(S24). [Local copy](../refs/dong-2026-two-qubit-cost-2611.40180/paper.pdf) · [arXiv](https://arxiv.org/abs/2611.40180)

Prior local sources used above include [Nielsen, Eqs. (6)–(7), (18)–(19)](../refs/nielsen-1999-continuity-entanglement-quant-ph-9908086/paper.pdf), [Synak-Radtke and Horodecki, Proposition 4](../refs/synak-2005-asymptotic-continuity-quant-ph-0507126/paper.pdf), [Winter, Corollary 4](../refs/winter-2015-tight-continuity-1507.07775/paper.pdf), [Vidal–Dür–Cirac, Eqs. (11)–(12)](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf), [Matsumoto–Yura, Corollary 2](../refs/matsumoto-2003-antisymmetric-cost-quant-ph-0306009/paper.pdf), [Gurvits–Barnum, Corollary 3](../refs/gurvits-2002-separable-balls-quant-ph-0204159/paper.pdf), [Hayden–Horodecki–Terhal, Theorem 1](../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf), [Koashi–Winter, Theorem 1](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf), [Hastings, Theorem 1](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf) and [Shor, Theorem 1](../refs/shor-2003-additivity-quant-ph-0305035/paper.pdf).
