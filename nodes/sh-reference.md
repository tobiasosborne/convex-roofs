# Which reference measurements suffice for entanglement cost?

Research node *sh-reference* · wave 2, question (j) · draft

## Statement

**[Proved here]** Prepare $n$ copies of a purification, measure their references together, keep the full outcome, and take the entropy of Alice's share of the resulting pure state. The lowest mean is $E_F(\rho^{\otimes n})$. Permuting the copies can be absorbed into a relabelling of an optimal measurement. Reading the reference permutation sector in advance can change the answer. For two copies of a pair of fair, perfectly correlated classical bits it raises the minimum from zero to half a bit. [Companion proof, Statements 1 and 2](sh-reference.tex)

**[Cited, read locally]** The limit per copy is the entanglement cost. It also equals Alice's entropy minus the shared randomness per copy extractable from Alice and the reference, after deducting the bits communicated from the reference to Alice. The finite-block and asymptotic identities are Koashi–Winter's. [Hayden–Horodecki–Terhal, Thm. 1, Eqs. (7)–(8)](../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf) · [Koashi–Winter, Thm. 1, Eqs. (2)–(3)](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf) · [Devetak–Winter, Eqs. (4), (23)–(24) and the block limit following (24)](../refs/devetak-2004-common-randomness-quant-ph-0304196/paper.pdf)

### What the measurement prepares

**[Cited, read locally]** Write $n=n_{\rm uses}$, $A^n=A^{\otimes n}$, and likewise for $B,R,V$. Fix the purification $\Psi=\sum_a\sqrt{s_a}\,e_a\otimes u_a$, with $e_a$ eigenvectors of $\rho$ spanning $V$ and $u_a$ their reference partners. Work on the span of the $u_a$ on each reference. Write $\rho_n=\rho^{\otimes n}$. For a labelled rank-one reference measurement $F$ and any event $D$, the unnormalised state of the pairs is

$$
 \sqrt{\rho_n}\, F(D)^{\mathsf T}\sqrt{\rho_n}
    =\int_D P(x)\,dq(x).
$$

The transpose uses the paired product bases. Taking the trace gives the event probability. Conversely the ensemble on the right fixes $F(D)$ by conjugation with $\rho_n^{-1/2}$ and transposition. Rank one means that the individual effects, or the densities for a continuous label, are positive multiples of ray projectors. These measurements correspond precisely to the labelled pure ensembles, up to null outcomes, on the minimal reference. For a larger reference only the compression to its occupied subspace is fixed. Finite ensembles suffice for the minimum by compactness of the convex hull of the graph of the pure-state entropy. [fd-ensembles, Statements 1 and 2, event identity and finite-list formula](fd-ensembles.tex) · [rf-duality, Statement 1](rf-duality.tex)

**[Proved here]** For finite outcomes let $p_x=q(\{x\})$, let $P_x$ be the conditional ray when $p_x>0$, and put $\sigma_x=\operatorname{Tr}_{B^n}P_x$. The event identity gives

$$
 a_n:=E_F(\rho_n)=\min_{F\ {\rm rank\ one\ on}\ R^n}\sum_x p_x S(\sigma_x).
 \tag{1}
$$

For example, take $(|000\rangle+|111\rangle)/\sqrt2$ on $ABR$. Reading the reference in the letter basis leaves $|00\rangle$ or $|11\rangle$ with zero entropy on $A$. Reading in the sum-and-difference basis leaves $(|00\rangle\pm|11\rangle)/\sqrt2$, each with one bit. In both cases forgetting the record gives the same mixed state of $AB$.

### What the classical correlation measures

**[Cited, read locally]** Set $\rho_{AR}=\operatorname{Tr}_B P_\Psi$. For a state $\omega$ on $AR$, denote by $J(A\mid R)_\omega$ the largest reduction in Alice's entropy when she learns the outcome of a measurement on $R$,

$$
 J(A\mid R)_\omega
  =\max_F\left[S(\omega_A)-\sum_x p_x S(\omega_{A|x})\right].
$$

The entropy difference is also called the Holevo information of this ensemble of Alice's states. The definition retains Alice's quantum system. Concavity of entropy shows that splitting any effect into its rank-one summands can only increase the reduction, so a rank-one maximum suffices. For a pure $ABR$ the conditional states on $A^n$ are exactly those in (1). Thus

$$
 a_n+J(A^n\mid R^n)_{\rho_{AR}^{\otimes n}}=n S(\rho_A).
 \tag{2}
$$

For the three-qubit example Alice has one bit before the measurement, so the two reference bases give reductions of one and zero bits, respectively. [Koashi–Winter, Thm. 1, Eqs. (2), (4)–(5)](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf)

**[Proved here]** Independent optimal measurements on blocks of $k$ and $l$ references leave product conditional states between the blocks. Their entropies add, so $a_{k+l}\le a_k+a_l$. Writing $n=qk+j$, $0\le j<k$, gives $a_n/n\le q a_k/n+j\log_2(d_A)/n$. Taking first $n\to\infty$ at fixed $k$, then the infimum over $k$, gives $\lim_n a_n/n=\inf_k a_k/k$. Equation (2) gives the complementary supremum for $J/n$.

**[Cited, read locally]** Imagine repeated independent preparations of $\rho_{AR}$. The holder of $R$ may send classical bits to Alice. They want strings that agree with probability tending to one. If they obtain $c$ bits of shared randomness per copy while sending $b$ bits per copy, count $c-b$. Simply transmitting freshly tossed coins would earn zero. The supremum over communication budgets and asymptotically achievable rates is the one-way distillable common randomness $C_{\rm cr}^{R\to A}$. One can count the entropy rate of agreeing strings with an exponentially bounded alphabet, as in the original definition. With this direction and net rate,

$$
 C_{\rm cr}^{R\to A}(\rho_{AR})
    =\lim_n \frac1n J(A^n\mid R^n)_{\rho_{AR}^{\otimes n}},\qquad
 E_C(\rho)=\lim_n\frac{a_n}{n}=S(\rho_A)-C_{\rm cr}^{R\to A}(\rho_{AR}).
 \tag{3}
$$

Distilling Bell pairs from copies of $\rho_{AB}$ acts on $A,B$ and has its own one-way optimisation over local operations. The 2003 file with arXiv id 0306078 treats that experiment and secret key. [Devetak–Winter on common randomness, Eqs. (2)–(4), (23)–(24), and the block limit following (24)](../refs/devetak-2004-common-randomness-quant-ph-0304196/paper.pdf) · [Koashi–Winter, Thm. 1, Eq. (3)](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf) · [Hayden–Horodecki–Terhal, Thm. 1, Eq. (7)](../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf) · [Devetak–Winter on key and entanglement, Thms. 1 and 13](../refs/devetak-2003-distillation-quant-ph-0306078/paper.pdf)

### What exchange symmetry buys

**[Proved here]** The vector $\Psi^{\otimes n}$ is a condensate because every one of its $n$ particles occupies the same orbital $\Psi$. Swapping *whole triples* fixes it, so it lies in $\operatorname{Sym}^n(A\otimes B\otimes R)$. The experiment (1) uses the labelled tensor factors $R_1,\ldots,R_n$, followed by the bipartition $A^n:B^n$. Here $A,B,R$ are internal tensor factors of each particle. The reference marginal has rank $r^n$ when $r=\operatorname{rank}\rho$. For $r,n\ge2$ its support includes, for instance, a vector antisymmetric in its first two slots. Separate permutations of the reference slots can change the joint input.

**[Proved here]** For any measurement $\{F_x\}$ use effects $U_\pi F_x U_\pi^\dagger/n!$ labelled $(\pi,x)$, where $U_\pi$ permutes the reference slots. Every permutation relabels this new measurement. At $(\pi,x)$ the source ray is obtained from the old ray at $x$ by a permutation on Alice and one on Bob. Its cost is unchanged. Averaging the effects and forgetting $\pi$ would merge these conditional states. In the optimal covariant experiment at most $\binom{n+r^2-1}{r^2-1}$ starting rays and their orbits suffice. This number is polynomial in $n$ for fixed $r$. Each starting ray still lives in dimension $r^n$, and a finite rank-one measurement resolving the reference identity needs at least $r^n$ individual effects. Thus this counts kinds of outcomes, with the input supplied as a repeated one-particle preparation. [Companion proof, Statement 1](sh-reference.tex) · [Vollbrecht–Werner, Eqs. (38)–(41), the invariant-roof construction](../refs/vollbrecht-2001-symmetry-quant-ph-0010095/paper.pdf)

**[Proved here]** A change to a basis adapted to permutations preserves every measurement if amplitudes between sectors are retained. Actually measuring a sector with projector $Q_j$ and keeping its classical label fixes a branch. Its unnormalised state is $\tau_j=\sqrt{\rho_n}Q_j^{\mathsf T}\sqrt{\rho_n}$. The best refinement costs $\sum_j p_j E_F(\tau_j/p_j)$, $p_j=\operatorname{Tr}\tau_j$, omitting zero weights. For two copies, measuring the permutation type (Schur sector) reads the sign of the swap. Each rank-one effect commuting with that swap has its range in one sign sector. [Companion proof, Statement 2](sh-reference.tex)

**[Proved here]** Take the three-qubit example above twice. Alice's string $a$ always equals Bob's. A conditional pure vector $\sum_a c_a|a\rangle_A|a\rangle_B$ costs $H((|c_a|^2)_a)$. After the swap sign is read, the two strings $01,10$ have equal conditional probabilities, since a swap can change only the sign of the vector. They have total unconditional weight $1/2$, so their relative ordering contributes at least half a bit on average. The basis $|00\rangle,|11\rangle,(|01\rangle\pm|10\rangle)/\sqrt2$ attains that cost. Reading the two ordered letters directly costs zero and is already permutation-covariant. For an alphabet with masses $t_i$, imposing $k$ disjoint pair-swap readings costs exactly $k(1-\sum_i t_i^2)$ even with a joint measurement afterwards. Reading a single global permutation type at larger $n$ imposes a different restriction. [Companion proof, Statement 2](sh-reference.tex)

**[Cited, read locally]** There exist inputs $\alpha,\beta$ with strict saving $\Delta=E_F(\alpha)+E_F(\beta)-E_F(\alpha\otimes\beta)>0$. Hastings gives a channel pair with a strict minimum-output-entropy inequality. Shor's equivalence of the universal additivity statements then gives a failure for formation. [Hastings, Thm. 1, Eq. (8)](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf) · [Shor, Thm. 1(i),(iii)](../refs/shor-2003-additivity-quant-ph-0305035/paper.pdf)

**[Proved here]** To get identical copies, pad the local spaces to common dimensions and give Alice a classical bit flagging which state occurred in the fair mixture $\omega$. Its formation is the average of the two formations. For the upper bound combine their flagged optimal ensembles. For the lower bound measure Alice's flag in any pure ensemble. Bob's conditional state before this measurement is the mixture of his two branch states, so concavity makes its entropy at least their mean. On two copies the unlike flags occur with probability $1/2$ and save $\Delta$ each, while the like flags allow independent ensembles. Hence $E_F(\omega^{\otimes2})\le2E_F(\omega)-\Delta/2$ and $E_C(\omega)\le E_F(\omega)-\Delta/4$. If all conditional rays factor across copies, their one-copy marginal ensembles are feasible and their entropies add. Their mean cost is at least $n E_F(\omega)$, attained by independent single-copy measurements. This argument permits correlations among the labels. Product reference effects give precisely such product rays under the invertible product map in the event identity. Thus strict saving requires some measurement vectors entangled across copies.

**[Proved here]** For the limiting rate, independently measure groups of $k(n)$ references, where $k(n)\to\infty$ as slowly as desired and $k(n)/n\to0$. Equation (1) on those groups and the elementary remainder bound above squeeze the achieved cost per copy to $E_C$. In particular $k(n)=\max(1,\lfloor\log_2 n\rfloor)$ needs a largest joint measurement space polynomial in $n$ for fixed $r$. The partition can itself be randomly permuted with its record retained. The bound involves the unknown difference $a_k/k-E_C$. It gives no block length for a prescribed accuracy. [Companion proof, rate remark](sh-reference.tex)

### Where the two Bose systems meet

**[Proved here]** The connecting object is the **law of the conditional block ray**. Measure $R^n$ to get a ray $P_x$ on $V^n$. With the outcome known one can prepare $N$ systems in that ray and forget the outcome. This produces precisely all common-orbital mixtures $\Gamma_N[\mu]=\int P^{\otimes N}\,d\mu(P)$ with first marginal $\rho_n$. Tracing out $N-1$ factors gives the event identity's barycentre, and each eligible law has a reference measurement. This is a new preparation from the known label. It uses $N$ auxiliary bosons whose one-particle space is the entire $n$-copy block. For a polynomial cost $f$ of degree at most $N$, evaluating the lifted Hamiltonian in this state gives $\int f\,d\mu$. The same measurement law is therefore feasible in both descriptions, with exactly the same polynomial cost. [fd-ensembles, Statement 1](fd-ensembles.tex) · [bo-lift, draft, Statement 1](bo-lift.tex)

**[Cited, read locally]** For the entropy cost the step-4 observable $M_N$ reads the logarithm of the dimension of Alice's observed permutation type per auxiliary boson. On a common orbital its mean approaches the entropy uniformly at fixed orbital dimension. The last-particle construction starts with an arbitrary $N$-boson state. Measuring $N-1$ and drawing a ray from the remaining conditional state gives the exact one-body mean and approximates fixed higher marginals. [bo-schur, draft, Statements 1–2](bo-schur.tex) · [bo-lastparticle, draft, Statement 1, fixed-marginal estimate](bo-lastparticle.tex)

**[Proved here, conditional on those draft statements]** Hold $n$ fixed. Lifting an optimal reference ensemble gives $L_N^S(\rho_n)\le a_n$. Conversely, in any admissible $\Gamma$ split $N$ into groups of $k$ and a remainder. Superadditivity of the total Schur yield and its nonnegativity give $\operatorname{Tr}(M_N\Gamma)\ge(k\lfloor N/k\rfloor/N)\operatorname{Tr}(M_k\Gamma^{(k)})$. Replace $\Gamma^{(k)}$ by the lift of the last-particle law at loss at most $\|M_k\|\,\|\Gamma^{(k)}-\Gamma_k[\mu]\|_1$. This vanishes uniformly as $N\to\infty$ at fixed $k,n$. The mean of $M_k$ on that lift is at least $a_n-\delta_k^S$ by uniform approximation and the exact barycentre. Let $k\to\infty$ to obtain $\lim_N L_N^S(\rho_n)=a_n$. Equation (3) then gives $E_C=\lim_n n^{-1}\lim_N L_N^S(\rho_n)$.

**[Proved here]** The size constraint in the second system belongs to the Schur observable. Each permutation type has dimension $f^\lambda$ with $(f^\lambda)^2\le N!$. Indeed, averaging the conjugates of a matrix in an irreducible unitary representation gives its trace times $I/f^\lambda$ (the eigenspaces of any commuting Hermitian matrix are invariant). Applied to matrix units, this makes the $(f^\lambda)^2$ matrix-entry functions mutually orthogonal among functions on the $N!$ permutations. Consequently

$$
 0\le L_N^S(\rho_n)/n\le\frac{\log_2(N!)}{2Nn}\le\frac{\log_2 N}{2n}.
$$

At fixed $N$ the limit in $n$ is zero. To converge to positive cost $e$, any such diagonal must satisfy $\liminf_n(\log_2 N(n))/n\ge2e$. In the reference experiment the input already consists of $n$ triples with a fixed one-particle space. Equations (1) and (3) directly give the source cost.

## What was built

The companion theory node contains the labelled permutation construction, orbit count, sector formula and sharp swap example. The script constructs rank-one reference measurements and checks the conditional states and the complementary correlation separately. [Theory node](sh-reference.tex) · [Numerical check](../test/sh-reference/check_sh-reference.py) · [Raw output](../scratch/sh-reference/check.txt)

## How it was checked

**[Cited, read locally]** On the logical basis $|00\rangle,|11\rangle$ use $\rho_s=(I+sX)/2$, including the classical example $s=0$. For $0\le s<1$, the spin flip interchanges the basis rays and preserves $\rho_s$. Thus the two nonzero weights in Wootters' formula are $(1+s)/2,(1-s)/2$, yielding $E_F=h_2((1-\sqrt{1-s^2})/2)$. Formation is additive on this support by Vidal–Dür–Cirac, so twice this value is an independent exact benchmark for the two-copy search. [Wootters, Eqs. (5)–(10)](../refs/wootters-1998-formation-quant-ph-9709029/paper.pdf) · [Vidal–Dür–Cirac, Eqs. (7)–(12), Example 1](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf)

**[Numerical]** The script uses the positive square root of the source as its purification coefficient matrix. For reference dimension $d=2^n$ it varies $2d$ complex row vectors with orthonormal columns, giving a complete rank-one measurement. Four seeded starts use projected entropy gradients, a line search, and a singular-value decomposition to restore orthonormal columns. An independent calculation contracts the joint vector, traces out Bob and diagonalises Alice's conditional states. Measuring the separately constructed $AR$ marginal gives the classical mutual information of the outcome and Alice's letter, which equals the entropy reduction in this example because her conditional states are diagonal. It also averages a real basis of the two-reference Hermitian matrices over the swap and finds dimension 10, as in Statement 1 (singular-value threshold $10^{-10}$). The script checks the barycentre, Eq. (2), and the unchanged mean after appending the swap record (absolute tolerance $10^{-12}$ for the cost and information). It optimises the sector-restricted measurement within each sign subspace and compares the minima to the analytic values within $10^{-8}$ bits. Seed 20040310. Reproduce from the repository root with

~~~sh
bin/light -- .venv/bin/python test/sh-reference/check_sh-reference.py
~~~

## Results

**[Numerical]** All entries are block totals in bits. The analytic targets are also evaluated in floating point. The numerical search provides feasible upper bounds. The matching lower bounds come from the analytic arguments.

| Source parameter | Copies | Reference measurement | Search | Analytic target | Entropy reduction |
|---:|---:|---|---:|---:|---:|
| 0 | 2 | Joint | 0.0000000000 | 0 | 2.0000000000 |
| 0 | 2 | Swap sign first | 0.5000000000 | 1/2 | 1.5000000000 |
| 0.6 | 1 | Joint | 0.4689955936 | $h_2(0.1)$ | 0.5310044064 |
| 0.6 | 2 | Joint | 0.9379911872 | $2h_2(0.1)$ | 1.0620088128 |

**[Numerical]** For a random complex measurement at $s=0.6$, appending a uniformly random swap and retaining its label gave 1.7887304721 bits both before and after. The test verifies equality also on an optimised frame and on the classical source. [Raw output](../scratch/sh-reference/check.txt)

## Domain of validity

**[Proved here]** Equations (1)–(3) use a finite-dimensional source, a purification with independently repeated copies, and the bipartition $A^n:B^n$. Measurements may couple all references. Only their restrictions to the reference support determine conditional states. The orbit bound applies also at rank one, where it equals one. The example with $k$ disjoint swaps uses the classical source and persistence of every measured sign.

**[Numerical]** The script supports the two-letter logical family with $0\le s<1$ and $n=1,2$. It checks refusal of out-of-range parameters, a nonfinite parameter, unsupported copy count, and an incomplete measurement. The search uses finite frames of specified size. The matched analytic benchmarks justify the minima reported at the tested inputs.

## Unresolved / failed

**[Proved here]** For two copies, measuring the reference permutation type and then optimising fails already on a separable source. An exact evaluation of (1) for every state from single-copy measurements also fails by the flagged argument. Covariant conditional preparations can require nonsymmetric rays and coherence across reference sectors.

**[Guess / proposed wave 3]** The proposed node *sh-reference-sectors* would determine the limiting cost per copy of first reading the *global* reference permutation type for the fair two-letter classical source. At each $n$, Statement 2 supplies the exact target $\sum_\lambda p_\lambda E_F(\tau_\lambda/p_\lambda)/n$ and the unrestricted answer is zero. The finite-block example and the extensive penalty for specified disjoint swaps leave the global-type limit open here. A positive lower bound on the limit inferior or a construction with vanishing cost per copy would distinguish the two operational readings at the level of cost.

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

**[Guess / advisor's verdict]** Yes for the operational cost of an independent source. One triple per copy gives the right occupation, the actual reference measurement produces the ensemble, and the entropy left on $A$ has an independently identified information-theoretic complement. The necessary physical specification is access to the labelled references and their outcome record. An intrinsic measurement confined to symmetric reference modes would describe a different experiment. Step 4 answers the fixed-density energy question by taking the very same ensemble law and putting a fresh set of particles into its conditional orbital.
