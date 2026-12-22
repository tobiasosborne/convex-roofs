# Which reference measurements suffice for entanglement cost?

Research node *sh-reference* · wave 2, question (j) · accepted (r2 ACCEPT; see `dag.md`)

## Statement

**[Cited, read locally]** For $n$ copies of a purification $\Psi$ of $\rho$ on $A\otimes B\otimes R$, the finite-block Koashi–Winter identity is

$$
 E_F(\rho^{\otimes n})+J(A^n\mid R^n)_{\rho_{AR}^{\otimes n}}=n S(\rho_A).
 \tag{1}
$$

Here $\rho_{AR}=\operatorname{Tr}_B P_\Psi$, and entropy is measured in bits. The first term is the least mean entropy left on Alice's $n$ systems by a rank-one measurement on the references. The second is the greatest reduction in her entropy when she learns the outcome. Dividing by $n$ and taking the limit gives $E_C(\rho)=S(\rho_A)-C_{\rm cr}^{R\to A}(\rho_{AR})$, where the subtracted rate is the shared randomness per copy in excess of the classical bits sent from the reference to Alice. This describes cost using copies of one fixed source, with no auxiliary boson number. [Koashi–Winter, Thm. 1, Eqs. (2)–(5)](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf) · [Hayden–Horodecki–Terhal, Thm. 1, Eqs. (7)–(8)](../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf)

**[Answer to question (j)]** As a literal Bose system for cost, the answer is **no**. For *any* vector $\Psi$, permuting the copies fixes $\Psi^{\otimes n}$, so it belongs to $\operatorname{Sym}^n(A\otimes B\otimes R)$. This property alone gives no access to the labelled factors $R_1,\ldots,R_n$ used in (1). Separate families of Fock modes for $R$ and $AB$ would come from a direct sum of one-particle spaces, $R\oplus(A\otimes B)$. In the actual one-particle space, $R$ is an internal tensor factor of each triple. The measurement acts on the labelled references, and the entropy refers to the cut $A^n:B^n$.

**[Symmetry obstruction]** Suppose each reference effect must be unchanged under every exchange of whole particles. For an effect acting only on the references this requires $U_\pi F_x U_\pi^\dagger=F_x$ for every permutation $\pi$ of the $n$ reference slots. A nonzero rank-one effect then has a symmetric or antisymmetric range. On a reference of rank at least two these ranges miss part of the support for every $n\ge3$. At $n=2$ such a measurement is exactly a reading of the swap sign followed by a refinement. Suppose each copy gives Alice and Bob the same fair classical bit. For two copies, reading the swap sign raises the minimum from zero to $1/2$ bit **for the block**. Allowing exchanges to permute the *outcomes* preserves the unrestricted minimum. The case $n\ge3$ is proved in "Derivation of the obstruction" below; the swap-sign value is [Companion, Statement 2](sh-reference.tex).

### What the measurement prepares

**[fd-ensembles, Statements 1–2]** Write $n=n_{\rm uses}$, $A^n=A^{\otimes n}$, and likewise for $B,R,V$. Fix the purification $\Psi=\sum_a\sqrt{s_a}\,e_a\otimes u_a$, with $e_a$ eigenvectors of $\rho$ spanning $V$ and $u_a$ their reference partners. Work on the span of the $u_a$ on each reference. Write $\rho_n=\rho^{\otimes n}$. For a labelled rank-one reference measurement $F$ and any event $D$, the unnormalised state of the pairs is

$$
 \sqrt{\rho_n}\, F(D)^{\mathsf T}\sqrt{\rho_n}
    =\int_D P(x)\,dq(x).
$$

The transpose uses the paired product bases. Taking the trace gives the event probability. Conversely the ensemble on the right fixes $F(D)$ by conjugation with $\rho_n^{-1/2}$ and transposition. Rank one means that the individual effects, or the densities for a continuous label, are positive multiples of ray projectors. These measurements correspond precisely to the labelled pure ensembles, up to null outcomes, on the minimal reference. For a larger reference only the compression to its occupied subspace is fixed. The pairs $(P,S(\operatorname{Tr}_{B^n}P))$ form a compact set as $P$ ranges over the rays of $V^n$. Its convex hull is compact in finite dimension by Carathéodory’s theorem, so the least mean at fixed $\rho_n$ is attained by a finite ensemble. [fd-ensembles, Statements 1 and 2, event identity and finite-list formula](fd-ensembles.tex) · [Companion, Statement 1, step ⟨1⟩1](sh-reference.tex)

**[Companion, Statement 1]** For finite outcomes let $p_x=q(\{x\})$, let $P_x$ be the conditional ray when $p_x>0$, and put $\sigma_x=\operatorname{Tr}_{B^n}P_x$. The event identity gives

$$
 a_n:=E_F(\rho_n)=\min_{F\ {\rm rank\ one\ on}\ R^n}\sum_x p_x S(\sigma_x).
 \tag{2}
$$

For example, take $(|000\rangle+|111\rangle)/\sqrt2$ on $ABR$. Reading the reference in the letter basis leaves $|00\rangle$ or $|11\rangle$ with zero entropy on $A$. Reading in the sum-and-difference basis leaves $(|00\rangle\pm|11\rangle)/\sqrt2$, each with one bit. In both cases forgetting the record gives the same mixed state of $AB$.

### What the classical correlation measures

**[Cited, read locally]** For a state $\omega$ on $AR$, denote by $J(A\mid R)_\omega$ the largest reduction in Alice's entropy when she learns the outcome of a measurement on $R$,

$$
 J(A\mid R)_\omega
  =\max_F\left[S(\omega_A)-\sum_x p_x S(\omega_{A|x})\right].
$$

The entropy difference is the Holevo information of this ensemble of Alice's states. Splitting each effect into rank-one summands can only decrease the mean conditional entropy, by concavity. Every such refinement on $R^n$ prepares a pure ensemble of $\rho_n$, and every pure ensemble occurs by the event identity. The minimum mean in (2) is therefore the quantity subtracted from $S(\rho_A^{\otimes n})=nS(\rho_A)$ in the definition of $J$, giving (1). In the three-qubit example Alice starts with one bit of entropy. The letter basis removes one bit and the sum-and-difference basis removes zero. [Koashi–Winter, Thm. 1, Eqs. (2), (4)–(5)](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf)

**[Companion, rate remark]** Independent optimal measurements on blocks of $k$ and $l$ references leave product conditional states between the blocks. Their entropies add, so $a_{k+l}\le a_k+a_l$. Writing $n=qk+j$, $0\le j<k$, gives $a_n/n\le q a_k/n+j\log_2(d_A)/n$. Taking first $n\to\infty$ at fixed $k$, then the infimum over $k$, gives $\lim_n a_n/n=\inf_k a_k/k$. Equation (1) gives the complementary supremum for $J/n$.

**[Cited, read locally]** Devetak–Winter call their sender Alice and their receiver Bob. Here the sender holds $R$ and the receiver holds $A$. The sender measures and sends a classical message. The receiver uses it and the retained quantum system to produce a string agreeing with the sender's with probability tending to one. At communication rate $b$ bits per copy, $C(b)$ is the supremum of achievable entropy rates of the string, whose alphabet grows at most exponentially in the number of copies. Their Eq. (4) deducts the communication, $D(b)=C(b)-b$. We read $D(\infty)$ as $\sup_{b\ge0}D(b)$, denoted here by $C_{\rm cr}^{R\to A}$. Their Eq. (24) gives the single-copy maximum, and the unnumbered text following Eq. (24) gives $D(\infty)=\lim_{L\to\infty}D^{(L)}(\infty)$, with the block optimum already divided by $L$. In our notation this yields

$$
 C_{\rm cr}^{R\to A}(\rho_{AR})
    =\lim_n \frac1n J(A^n\mid R^n)_{\rho_{AR}^{\otimes n}},\qquad
 E_C(\rho)=\lim_n\frac{a_n}{n}=S(\rho_A)-C_{\rm cr}^{R\to A}(\rho_{AR}).
 \tag{3}
$$

Koashi–Winter write the direction as $C_D^\leftarrow(\rho_{AB'})$ with $B'=R$. Distilling Bell pairs from copies of $\rho_{AB}$ acts on $A,B$ and has its own one-way optimisation over local operations. [Devetak–Winter on common randomness, Eqs. (2)–(4), (23)–(24) and the unnumbered block limit](../refs/devetak-2004-common-randomness-quant-ph-0304196/paper.pdf) · [Koashi–Winter, Thm. 1, Eq. (3)](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf) · [Hayden–Horodecki–Terhal, Thm. 1, Eq. (7)](../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf) · [Devetak–Winter on key and entanglement, Thm. 13 (one-way entanglement distillation)](../refs/devetak-2003-distillation-quant-ph-0306078/paper.pdf)

### What exchange symmetry buys

**[Derivation of the obstruction]** Let $r=\operatorname{rank}\rho$ and take $R$ to be the occupied reference space, of dimension $r$. Its $n$-copy marginal has support all of $R^n$. If $F_x=|m\rangle\langle m|$ commutes with every permutation, every permutation preserves the line through $m$ and acts on it by a phase. A transposition squares to the identity, so its phase is $+1$ or $-1$. Relabelling the slots takes any transposition to any other by conjugation. On this line the phases of the relabelling and its inverse cancel, so all transpositions act by the same sign. They generate every permutation. Thus $m$ is symmetric under all swaps or antisymmetric under all swaps. Conversely either kind of vector has an invariant projector.

For $r\ge2$ choose orthogonal letters $0,1$. For $n\ge3$ the nonzero difference $|100\cdots0\rangle-|010\cdots0\rangle$ is orthogonal to the symmetric subspace because the first swap negates it. It is also orthogonal to every antisymmetric vector because each word has two equal letters, whose exchange fixes that word. Every invariant rank-one effect therefore annihilates this difference. Their sum, or integral for a continuous record, cannot be the identity. For three qubit references the symmetric and antisymmetric dimensions are $4$ and $0$ in an eight-dimensional space. At $n=1$ or $r=1$ any basis measurement suffices. At $n=2$ the two swap eigenspaces span the support, and completeness forces the effects in each to sum to its projector. This gives a complete rank-one measurement with individually invariant effects exactly when $n\le2$ or $r=1$.

**[Companion, Statement 1]** There is more freedom if an exchange can permute the outcome labels. Choose a uniformly random permutation $\pi$, use effects $U_\pi F_x U_\pi^\dagger/n!$ for the joint record $(\pi,x)$, and keep both labels. A further permutation takes each effect into another with the corresponding label. This is a *covariant* measurement. The conditional ray for $(\pi,x)$ differs from the original ray for $x$ only by permuting Alice's copies and Bob's copies in the same way. These local permutations preserve its entanglement. Averaging over $\pi$ and erasing its label would mix the conditional rays. An optimal covariant measurement needs at most $b=\binom{n+r^2-1}{r^2-1}$ starting rays and their permutations. For fixed $r$ the number of starting rays is polynomial in $n$. The measurement can have up to $b\,n!$ outcomes, and any complete finite rank-one measurement needs at least $r^n$ to span the reference. [Companion, Statement 1](sh-reference.tex) · [Vollbrecht–Werner, Eqs. (38)–(41)](../refs/vollbrecht-2001-symmetry-quant-ph-0010095/paper.pdf)

**[Companion, Statement 2]** Suppose the first measurement projects onto orthogonal subspaces of the reference with projectors $Q_j$ and records $j$. Its unnormalised branch on $A^nB^n$ is $\tau_j=\sqrt{\rho_n}Q_j^{\mathsf T}\sqrt{\rho_n}$, with probability $p_j=\operatorname{Tr}\tau_j$. Choosing the rank-one refinement within the observed subspace lets one prepare any pure ensemble of $\tau_j/p_j$. The minimum mean cost is consequently $\sum_{j:p_j>0}p_j E_F(\tau_j/p_j)$. The global permutation type groups together all copies of the same irreducible action of the permutations (a Schur sector; irreducible means that no smaller nonzero subspace is preserved by every permutation). For two references this measurement reads the sign of the swap. [Companion, Statement 2](sh-reference.tex)

**[Companion, Statement 2]** Take the three-qubit example above twice. Alice's string $a$ always equals Bob's. A conditional pure vector $\sum_a c_a|a\rangle_A|a\rangle_B$ costs $H((|c_a|^2)_a)$. After the swap sign is read, the two strings $01,10$ have equal conditional probabilities, since a swap can change only the sign of the vector. They have total unconditional weight $1/2$, so their relative ordering contributes at least half a bit on average. The basis $|00\rangle,|11\rangle,(|01\rangle\pm|10\rangle)/\sqrt2$ attains that cost. Reading the two ordered letters directly costs zero and is already permutation-covariant. For an alphabet with masses $t_i$, imposing $k$ disjoint pair-swap readings costs exactly $k(1-\sum_i t_i^2)$ even with a joint measurement afterwards. Reading a single global permutation type at larger $n$ imposes a different restriction. [Companion proof, Statement 2](sh-reference.tex)

**[Cited, read locally]** There exist inputs $\alpha,\beta$ with strict saving $\Delta=E_F(\alpha)+E_F(\beta)-E_F(\alpha\otimes\beta)>0$. Hastings gives a channel pair with a strict minimum-output-entropy inequality. Shor's equivalence of the universal additivity statements then gives a failure for formation. [Hastings, Thm. 1, Eq. (8)](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf) · [Shor, Thm. 1(i),(iii)](../refs/shor-2003-equivalence-additivity-quant-ph-0305035/paper.pdf)

**[Derivation from the cited existence result]** To get identical copies, pad the local spaces to common dimensions and give Alice a classical bit flagging which state occurred in the fair mixture $\omega$. Its formation is the average of the two formations. For the upper bound combine their flagged optimal ensembles. For the lower bound measure Alice's flag in any pure ensemble. Bob's conditional state before this measurement is the mixture of his two branch states, so concavity makes its entropy at least their mean. On two copies the unlike flags occur with probability $1/2$ and save $\Delta$ each, while the like flags allow independent ensembles. Hence $E_F(\omega^{\otimes2})\le2E_F(\omega)-\Delta/2$ and $E_C(\omega)\le E_F(\omega)-\Delta/4$. If all conditional rays factor across copies, their one-copy marginal ensembles are feasible and their entropies add. Their mean cost is at least $n E_F(\omega)$, attained by independent single-copy measurements. This argument permits correlations among the labels. Product reference effects give precisely such product rays under the invertible product map in the event identity. Thus strict saving requires some measurement vectors entangled across copies.

**[Companion, rate remark]** For the limiting rate, independently measure groups of $k(n)$ references, where $k(n)\to\infty$ as slowly as desired and $k(n)/n\to0$. Equation (2) on those groups and the elementary remainder bound above squeeze the achieved cost per copy to $E_C$. In particular $k(n)=\max(1,\lfloor\log_2 n\rfloor)$ needs a largest joint measurement space polynomial in $n$ for fixed $r$. The partition can itself be randomly permuted with its record retained. The bound involves the unknown difference $a_k/k-E_C$. It gives no block length for a prescribed accuracy. [Companion proof, rate remark](sh-reference.tex)

### How the reference measurement meets the auxiliary Bose system

Here $n$ counts independent copies of $\rho$, while $N$ counts auxiliary bosons, each with the entire block $V^{\otimes n}$ as its one-particle space.

**[fd-ensembles, Statement 1]** The connection is the law $\mu$ of the conditional block ray. Measure $R^n$, use the outcome to prepare $N$ fresh systems in the known ray $P$, and then discard the record. The result is a mixture of condensates $\Gamma_N[\mu]=\int P^{\otimes N}\,d\mu(P)$ with first marginal $\int P\,d\mu=\rho_n$. Conversely, any such mixture with first marginal $\rho_n$ has a defining law with that average, so a reference measurement can supply its preparation labels. [fd-ensembles, Statement 1](fd-ensembles.tex)

**[Sketch, conditional on the bo-lift and bo-lastparticle drafts and the bo-schur statements]** For a polynomial cost $f$ of degree at most $N$, the lifted Hamiltonian in *bo-lift*, Statement 1, has expectation $f(P)$ on $P^{\otimes N}$. Linearity gives exactly $\int f\,d\mu$ on the mixture above. For entropy the observable is $M_N$. It reads Alice's permutation type $\lambda$ among the $N$ auxiliary bosons and assigns $N^{-1}\log_2 f^\lambda$, where $f^\lambda$ is the dimension of a single irreducible subspace of that type. Such a subspace has no smaller nonzero subspace preserved by every permutation. For two particles every line in either swap eigenspace is invariant, so both types have $f^\lambda=1$. The least mean of this observable among all $N$-boson states with first marginal $\rho_n$ is the dictionary's $L_N^S(\rho_n)$. On a condensate, *bo-schur*, Statement 1, bounds that mean above by the orbital's entanglement entropy and below by the same entropy minus $\delta_N^S$, with $\delta_N^S\to0$ at fixed $n$. Applying the upper bound to an optimal reference ensemble gives $L_N^S(\rho_n)\le a_n$. [bo-lift, Statement 1](bo-lift.tex) · [bo-schur, Statement 1](bo-schur.tex)

**[Sketch, conditional on the same project nodes]** Fix $n$ and $k<N$. For an admissible $N$-boson state $\Gamma$, *bo-schur*, Statement 2, bounds the total yield below by the sum of the yields on $\lfloor N/k\rfloor$ groups of $k$ bosons. The remainder has nonnegative yield, and every group has the same marginal $\Gamma^{(k)}$. Thus

$$
 \operatorname{Tr}(M_N\Gamma)\ \ge\ \frac{k\lfloor N/k\rfloor}{N}\operatorname{Tr}(M_k\Gamma^{(k)}).
$$

Measure $N-1$ bosons and draw a pure ray from a decomposition of the last boson's conditional state. By *bo-lastparticle*, Statement 1, its law $\mu$ has average exactly $\rho_n$, and $\|\Gamma^{(k)}-\Gamma_k[\mu]\|_1$ tends to zero uniformly in $\Gamma$ at fixed $k,n$ (the one-particle dimension in that estimate is $r^n$). The change in the mean is at most $\|M_k\|$ times this error. On the mixture $\Gamma_k[\mu]$ the mean is at least $a_n-\delta_k^S$, since every ensemble with this average costs at least $a_n$. Taking $N\to\infty$ first gives $\liminf_N L_N^S(\rho_n)\ge a_n-\delta_k^S$. Sending $k\to\infty$ and using the upper bound gives $\lim_N L_N^S(\rho_n)=a_n$. This is C2 (*bo-formation*) applied to $\rho^{\otimes n}$ without its rate. Substitution in (3) gives the iterated limit $E_C=\lim_n n^{-1}\lim_N L_N^S(\rho_n)$ of C6 (*bo-limits*). The project assigns these limits to C2 and C6, with the C6 review following acceptance of C2. [bo-schur, Statements 1–2](bo-schur.tex) · [bo-lastparticle, Statement 1](bo-lastparticle.tex) · [bo-formation, Statement 1](bo-formation.tex) · [C6, plan line C](../plan/plan.tex)

**[Size bound from bo-limits (C6), sketch]** The standard dimension count for the $N!$ permutations is $\sum_{\lambda\vdash N}(f^\lambda)^2=N!$, summed over all permutation types. Each type available to Alice therefore has $1\le f^\lambda\le\sqrt{N!}$. Applying this to the possible readings of $M_N$ gives

$$
 0\le \frac{L_N^S(\rho_n)}{n}\le\frac{\log_2(N!)}{2Nn}\le\frac{\log_2 N}{2n}.
$$

At fixed $N$ the limit in $n$ is zero. For these Schur readings to converge along $N=N(n)$ to a positive cost $e$, one needs $\liminf_n(\log_2 N(n))/n\ge2e$. The reference experiment of (1)–(3) uses $n$ triples directly. The exponential particle requirement belongs to the auxiliary Schur observable.

## What was built

The companion theory node contains the labelled permutation construction, orbit count, sector formula and sharp swap example. The script constructs rank-one reference measurements and checks the conditional states and the complementary correlation separately. [Theory node](sh-reference.tex) · [Numerical check](../test/sh-reference/check_sh-reference.py) · [Raw output](../runs/sh-reference/check.txt)

## How it was checked

**[Cited, read locally]** On the logical basis $|00\rangle,|11\rangle$ use $\rho_s=(I+sX)/2$, including the classical example $s=0$. For $0\le s<1$, the spin flip interchanges the basis rays and preserves $\rho_s$. Thus the two nonzero $\lambda_i$ of Wootters' Eq. (10) are $(1+s)/2,(1-s)/2$, yielding $E_F=h_2((1-\sqrt{1-s^2})/2)$. Formation is additive on this support by Vidal–Dür–Cirac, so twice this value is an independent exact benchmark for the two-copy search. [Wootters, Eqs. (5)–(10)](../refs/wootters-1998-formation-quant-ph-9709029/paper.pdf) · [Vidal–Dür–Cirac, Eqs. (7)–(12), Example 1](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf)

**[Numerical]** The script uses the positive square root of the source as its purification coefficient matrix. For reference dimension $d=2^n$ it varies $2d$ complex row vectors with orthonormal columns, giving a complete rank-one measurement. Four seeded starts use projected entropy gradients, a line search, and a singular-value decomposition to restore orthonormal columns. An independent calculation contracts the joint vector, traces out Bob and diagonalises Alice's conditional states. Measuring the separately constructed $AR$ marginal gives the classical mutual information of the outcome and Alice's letter, which equals the entropy reduction in this example because her conditional states are diagonal. It also averages a real basis of the two-reference Hermitian matrices over the swap and finds dimension 10, as in Statement 1 (singular-value threshold $10^{-10}$). The script checks the barycentre, Eq. (1), and the unchanged mean after appending the swap record (absolute tolerance $10^{-12}$ for the cost and information). It optimises the sector-restricted measurement within each sign subspace and compares the minima to the analytic values within $10^{-8}$ bits. Seed 20040310. Reproduce from the repository root with

~~~sh
bin/light -- .venv/bin/python test/sh-reference/check_sh-reference.py
~~~

The script writes its output, with the command, parameters and commit, to `runs/sh-reference/check.txt`; every number in Results below is quoted from that file.

## Results

**[Numerical]** All entries are block totals in bits. The analytic targets are also evaluated in floating point. The numerical search provides feasible upper bounds. The matching lower bounds come from the analytic arguments.

| Source parameter | Copies | Reference measurement | Search | Analytic target | Entropy reduction |
|---:|---:|---|---:|---:|---:|
| 0 | 2 | Joint | 0.0000000000 | 0 | 2.0000000000 |
| 0 | 2 | Swap sign first | 0.5000000000 | 1/2 | 1.5000000000 |
| 0.6 | 1 | Joint | 0.4689955936 | $h_2(0.1)$ | 0.5310044064 |
| 0.6 | 2 | Joint | 0.9379911872 | $2h_2(0.1)$ | 1.0620088128 |

**[Numerical]** For a random complex measurement at $s=0.6$, appending a uniformly random swap and retaining its label gave 1.7887304721 bits both before and after. The test verifies equality also on an optimised frame and on the classical source. [Raw output](../runs/sh-reference/check.txt)

## Domain of validity

**[Hypotheses of (1)–(3)]** Equations (1)–(3) use a finite-dimensional source, a purification with independently repeated copies, and the bipartition $A^n:B^n$. Measurements may couple all references. Only their restrictions to the reference support determine conditional states. The orbit bound applies also at rank one, where it equals one. The example with $k$ disjoint swaps uses the classical source and persistence of every measured sign.

**[Numerical]** The script supports the two-letter logical family with $0\le s<1$ and $n=1,2$. It checks refusal of out-of-range parameters, a nonfinite parameter, unsupported copy count, and an incomplete measurement. The search uses finite frames of specified size. The matched analytic benchmarks justify the minima reported at the tested inputs.

## Unresolved / failed

**[Companion, Statement 2]** The fair two-letter source has unrestricted cost zero at every block length, since reading the ordered letters prepares product states across $A^n:B^n$. At two copies, reading the reference swap sign first incurs an exact penalty of $0.25$ bits per copy. [Companion, Statement 2](sh-reference.tex)

**[Numerical, round 1]** One can still read the *global* permutation type of all $n$ references first and then allow arbitrary rank-one refinements within the observed sector. At $n\ge3$ those refinements can use effects that change under permutations. On three copies of the fair source the reviewer's local search (seed 7, four starts per sector) found $0.89624063$ bits for the block. **[Proved in review round 2, not yet in a node]** This value is exact: $\tfrac12+\tfrac14\log_2 3\approx0.8962406$ bits for the block, about $0.299$ bits per copy (Dicke states for one branch, Heron's formula for the other; the five-line proof is in `reviews/sh-reference.md`, round 2). [Round-1 check, global type at three copies](../scratch/review-sh-reference/review_checks.txt) · [Review, minor issue 8](../reviews/sh-reference.md)

**[Open, proposed wave 3]** Does even this weaker restriction on a literal Bose reading leave an asymptotic penalty? The proposed node *sh-reference-sectors* would study $g_n=n^{-1}\sum_{\lambda:p_\lambda>0} p_\lambda E_F(\tau_\lambda/p_\lambda)$ for the fair source, with one recorded global type and the branches of Statement 2. A positive $\liminf_n g_n$ would separate this rate from the source cost of zero. A construction with $g_n\to0$ would recover the source rate for this example despite the finite-block penalty. Neither the small-block values nor the exact penalty for reading specified disjoint swaps determines that limit. (A tempting per-vector bound, entropy at least $j$ in the sector $(n-j,j)$, holds numerically for $n=3$–$5$ but fails at $n=6$; review round 2.)

## Proposed dictionary entries

- $J(A\mid R)$, the largest decrease in the average entropy of $A$ upon learning the outcome of a measurement on $R$.
- $C_{\rm cr}^{R\to A}$, the optimal one-way rate of shared random bits in excess of the classical bits sent, from $R$ to $A$.
- Permutation-covariant measurement, with outcome labels acted on by permutations and effects satisfying $F_{\pi x}=U_\pi F_x U_\pi^\dagger$.

## References fetched

Each folder contains the arXiv PDF, layout-preserving text, and abstract. The theorem and equation numbers above refer to these local PDFs.

- Koashi and Winter, *Monogamy of entanglement and other correlations*, quant-ph/0310037v1, Thm. 1, Eqs. (2)–(5). [Local copy](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf) · [arXiv record](https://arxiv.org/abs/quant-ph/0310037)
- Devetak and Winter, *Distilling common randomness from bipartite quantum states*, quant-ph/0304196v2, Eqs. (2)–(4), (23)–(24) and the immediately following regularisation. Theorem 1, Eq. (6), is the classical–quantum trade-off used in their block argument. [Local copy](../refs/devetak-2004-common-randomness-quant-ph-0304196/paper.pdf) · [arXiv record](https://arxiv.org/abs/quant-ph/0304196)
- Vollbrecht and Werner, *Entanglement Measures under Symmetry*, quant-ph/0010095v2, Eqs. (38)–(41). These equations supply the group-averaged convex roof underlying Statement 1. [Local copy](../refs/vollbrecht-2001-symmetry-quant-ph-0010095/paper.pdf) · [arXiv record](https://arxiv.org/abs/quant-ph/0010095)

## Is this the natural form?

**[Answer to the advisor]** Koashi–Winter gives the natural non-exponential statement of cost, $E_C(\rho)=S(\rho_A)-C_{\rm cr}^{R\to A}(\rho_{AR})$. It requires one purification per source copy and identifies the entropy that a reference record can remove. The optimisation still ranges over joint measurements. As a literal Bose system the answer is no. Calling $\Psi^{\otimes n}$ a condensate relabels the preparation. Giving up the reference-slot labels restricts the allowed effects, as the swap example and the obstruction at three copies show. This "no" concerns the finite-block experiment with permutation-invariant effects; whether reading only the global permutation type costs a positive amount per copy is the open question proposed for wave 3.

## Changes after review round 1

- Led with the finite-block Koashi–Winter identity, identified the sender and receiver in Devetak–Winter, and located their unnumbered block limit.
- Replaced the condensate verdict with the invariant rank-one effect argument. The wave-3 proposal tests the cost of recording the global type, with the exact two-copy penalty and the reviewer's three-copy upper bound as benchmarks.
- Marked the C2/C6 limit argument as conditional and the factorial bound as part of C6. For the note's dependency row, add *bo-lift*, *bo-schur* and *bo-lastparticle* for the auxiliary-system sketch. Finite attainment follows from the compact-hull argument in companion Statement 1, which removes the previous reliance on *rf-duality*.
