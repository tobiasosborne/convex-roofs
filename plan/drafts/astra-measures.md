# Ensembles with a fixed average

Wave 1 argument plan, `astra-measures`. A [PROVED] tag means an argument is written here or in the linked scratch notes. The project still requires independent node review. A tag covers the statement, its argument and its displays.

## The story in one page

[PROVED] (1–3) Imagine receiving one qubit from a source. Measuring any single-qubit observable reveals its mean from $\rho$. At $\rho=I/2$ the source might choose the two poles of the Bloch sphere with equal probability, or choose uniformly on the equator. Both have mean Bloch vector zero. A label recording the preparation distinguishes them. There is a particularly simple way to describe every possible source, even one whose labels have a continuous distribution. Record the positive matrix contributed by an event of labels. Those matrices add up to $\rho$. Conjugate them by $\rho^{-1/2}$ on its support and they add up to the identity. That is exactly the rule for the effects of a measurement.

[PROVED] (4–7) Put a cost on preparing a ray. Minimising its average is a linear programme in the probabilities. The dual question is which observable has an expectation below the cost on every ray. Equality at the chosen rays and the right average matrix settle both problems at once. The full range of costs achievable at a given mean measures how much the preparation label matters. Maximised over input states, this range equals twice the smallest uniform error in approximating the cost by a single observable.

[PROVED] (8–12) One can sample all finite decompositions of a specified length by randomising the measurement. The weights alone have a known geometric law. A two-copy experiment on the same randomly chosen ray already detects information absent from $\rho$. For example, two measurements of the same Pauli component on identical preparations distinguish the equator source from the pole source. Higher-copy tests recover successively more of the law. This gives a bosonic interpretation for any cost approximated by such tests.

[PROVED] (13–17, using the [CITED] inputs there) Two mechanisms give exact formulas. For a variance, one matrix diagonalisation makes a nonnegative squared error vanish on an entire ensemble. For two-qubit entanglement, one scalar per ray determines its entropy, and the freedom in the ensemble permits this scalar to be equalised at its smallest possible mean. For several variances a common optimal ensemble exists precisely when the relevant transformed matrices commute. When they fail to commute, the size of their commutator gives an explicit lower bound on the penalty.

## The chain

Assumptions throughout: **H1** finite-dimensional complex state space and the support conventions of the dictionary; **H2** $f$ real and continuous whenever a cost appears. Further hypotheses are local to the numbered statement.

### 1. ★ The warm-up, an event-by-event identity [PROVED] · H1

On an outcome space $(\Omega,\mathcal B)$, a labelled pure decomposition consists of a probability $q$ and a measurable prepared ray $P(x)$, up to $q$-null sets, with $\int P(x)\,dq(x)=\rho$. A measurement on $V$ assigns a positive matrix $M(B)$ to each event, countably additively entry by entry, with $M(\Omega)=I_V$ (a positive operator-valued measure, or POVM). It has rank-one density if, with $s(B)=\operatorname{tr}M(B)$, its matrix density $dM/ds$ has rank one almost everywhere. Event effects can have any rank.

**Statement.** On each fixed outcome space these two descriptions are in bijection, with
$$
 \sqrt\rho\,M(B)\sqrt\rho=\int_B P(x)\,dq(x)\qquad(B\in\mathcal B).
$$
For an *unlabelled* Borel law $\mu\in\mathcal M(\rho)$, take the outcome space to be the pure rays of $V$ and the label to be the prepared ray itself. Then the bijection is with measurements on this space whose conditional prepared ray equals their label almost surely:
$$
 M_\mu(B)=\rho^{-1/2}\Big(\int_B P\,d\mu(P)\Big)\rho^{-1/2},\qquad
 \mu(B)=\operatorname{tr}(\rho M_\mu(B)).
$$
Arbitrarily labelled measurements give the same unlabelled law precisely when their pushforwards under the prepared-ray maps give the same probabilities. This specifies exactly what an arbitrary continuous “decomposition” means.

⟨1⟩1. The support reduction loses zero probability. With $Q$ the projection onto $\ker\rho$, $\int\operatorname{tr}(QP)\,dq=0$. Its integrand is nonnegative, so the ray lies in $V$ almost surely. All inverses below act on $V$.

⟨1⟩2. Conjugate the matrix integral over $B$ by $\rho^{-1/2}$. Its total is $I_V$, and its density relative to $q$ is a nonzero positive rank-one matrix. Taking the trace gives a strictly positive scalar density relative to $q$, so passage to the trace measure preserves rank one.

⟨1⟩3. Conversely take $s=\operatorname{tr}M$. A set of zero $s$-mass has zero positive effect, so all entries of $M$ have scalar densities relative to $s$ (Radon–Nikodym derivatives). Their matrix $E(x)$ is positive almost everywhere: test a countable dense set of vectors. It has trace one by the definition of $s$. Thus the rank assumption says $E(x)$ is a projector. Set $t(x)=\operatorname{tr}(\rho E(x))\ge\lambda_{\min}$,
$$
 dq=t\,ds,\qquad P(x)=\sqrt\rho\,E(x)\sqrt\rho/t(x).
$$
The second expression is a measurable rank-one projector, $q(\Omega)=\operatorname{tr}\rho=1$, and the displayed event identity follows by integration.

⟨1⟩4. Taking the trace of the event identity recovers $q$. Taking its matrix density relative to $q$ recovers $P$ almost everywhere. In the other direction conjugation recovers $M$ on every event. For unlabelled outcomes, drawing $x$ and recording $P(x)$ gives exactly the pushforward law. Splitting an atom into two labels with that same ray illustrates the need for the convention. QED.

### 2. Where the unitary goes [PROVED] · 1

Choose a measurable unit vector $z(P)$ on each ray, e.g. $Pe_j/\sqrt{P_{jj}}$ with the first index $j$ having $P_{jj}>0$. Use the convention that the scalar product is linear in its second entry. The map
$$
 (J_\mu v)(P)=\langle \rho^{-1/2}z(P),v\rangle,\qquad
 J_\mu:V\longrightarrow L^2(\mu)
$$
preserves lengths. Here $L^2(\mu)$ is the space of scalar random variables of finite mean square. $M_\mu(B)=J_\mu^*\mathbf1_B J_\mu$, with $\mathbf1_B$ multiplying functions by the event indicator. Indeed the matrix elements of the right side integrate the products of the two scalar amplitudes in (1), proving both identities. Changing the phase choice multiplies the output functions by phases.

Conversely an isometry into $L^2(\alpha)$ for a reference measure $\alpha$ gives measurable row vectors $v(x)^*$ by taking representatives of the images of one finite basis. Then $\int vv^*\,d\alpha=I$. Put $w(x)=\sqrt\rho v(x)$, $dq=\|w\|^2d\alpha$, and use the ray of $w$ off its zero set. Integration gives $\rho$, proving that isometries also parametrise labelled decompositions in this direction.

For atoms of positive mass $p_i$, evaluation times $\sqrt{p_i}$ identifies $L^2(\mu)$ with Euclidean outcome coordinates. The rows of the isometry are $\sqrt{p_i}\,z_i^*\rho^{-1/2}$. Its orthonormal columns can be completed to a square unitary; equivalently the subnormalised vectors are the columns of $\sqrt\rho\,J_\mu^*$. For two laws the map $J_{\mu'}J_\mu^*$ is the length-preserving comparison on their $r$-dimensional ranges and zero on the perpendicular complement. A unitary extension between the whole outcome spaces requires complements of equal dimension, or padding. For $r=2$, the two-pole and uniform-equator laws give outcome spaces of dimensions two and infinity. A literal unitary between those spaces is impossible. For remote preparation, measure $M(B)^T$ on the partner of $\sum_a\sqrt{s_a}|a\rangle|a\rangle$, where $s_a$ are the eigenvalues on $V$. Expanding both indices gives the conditional unnormalised matrix $\sqrt\rho M(B)\sqrt\rho$ on the first system.

### 3. The second candidate and the node decision [PROVED] · 1

Write $F_\rho(Q)=\sqrt\rho Q\sqrt\rho/\operatorname{tr}(\rho Q)$. For every $\xi\in\mathcal M(I/r)$ the corresponding law is
$$
 \mu=(F_\rho)_*\big[r\operatorname{tr}(\rho Q)\,\xi(dQ)\big].
$$
The inverse moves $P$ to $\rho^{-1/2}P\rho^{-1/2}/\operatorname{tr}(\rho^{-1}P)$ with weight $\operatorname{tr}(\rho^{-1}P)/r$ relative to $\mu$. Norms cancel on composing the maps, including the two weights. Integrating the weighted projectors proves both prescribed averages. In the effect-ray coordinates $Q$, the measurement has the particularly simple form $M(dQ)=rQ\,d\xi(Q)$. For the equiprobable eigenrays of a qubit the map fixes each ray; it is the weights alone that must change to the eigenvalues. Taking $\xi=\nu$ selects one law (the Scrooge distribution). Taking the whole fibre gives every law.

**Node recommendation.** One node, `fd-ensembles`, with 1 as the theorem, 2 as its finite/continuous amplitude interpretation and 3 as its change-of-weights corollary. The event identity explains the physics and the equivalence relation, and survives splitting, continuous outcomes and singular $\rho$. The second candidate is equally exact once weighted, but by itself it leaves the outcome Hilbert space invisible. Put the geometry of random finite ensembles (8–9) in a successor node.

### 4. A linear programme in one more real dimension [PROVED] · H1–H2

Form the convex hull $K$ of the pairs $(P,f(P))$. It consists exactly of the pairs $(\int P\,d\mu,\int f\,d\mu)$. Its vertical slice over $\rho$ is the closed interval $[R_f(\rho),-R_{-f}(\rho)]$. The lower end is the largest convex function on states bounded above by $f$ on rays.

Indeed, in an affine space of dimension $d$, any finite mixture can be reduced to $d+1$ points by varying affinely dependent weights along a dependence until a weight vanishes. Thus $K$ is compact as a continuous image of a compact product of points and weights. Integrals are limits of finite mixtures by uniform continuity and finite partitions. Conversely every point of the hull is an ensemble average. Compact convex slices give the interval and attainment. The lower endpoints are convex by mixing. Any convex minorant is below the cost of each finite representation, which proves maximality.

### 5. Contacts identify every optimiser [PROVED] · 4

On $V$, $R_f(\rho)=\max_W\{\operatorname{tr}(W\rho)+e(W)\}$. For any maximiser, a feasible measure is optimal exactly when it gives full mass to $\mathcal C(W)$. On the convex hull of these rays the roof is affine, and an optimum at $\rho$ uses at most $r^2$ rays.

For the supporting plane, add the upward vertical half-line to $K$ to get a closed convex set. Approach its lower endpoint over $\rho$ from directly below. For each exterior point, the segment to its nearest point gives a separating normal (differentiate squared distance along segments in the set). A subsequence of unit normals tends to a support normal at the endpoint. Its vertical coefficient, oriented inward, is nonnegative. It is positive because $\rho$ has a neighbourhood of trace-one states on $V$, and a horizontal nonzero functional cannot support that neighbourhood at its centre. Solve the plane equation for height; an affine function on trace-one matrices has the form $y_W$, absorbing the constant into $I$. Integration of $g_W-e(W)\ge0$ gives the dual bound and equality exactly on the contacts. The contact hull has dimension at most $r^2-1$ after projection, so the reduction in 4 gives the atom count.

### 6. Which measures are extreme? [PROVED] · 1, 5

A feasible measure resists every nontrivial splitting into two feasible measures (is *extreme*) exactly when it is supported on linearly independent projectors with positive weights. If its support has more than $r^2$ points, take $r^2+1$ disjoint open sets of positive mass. Their matrix integrals are dependent over the reals. The corresponding bounded, nonzero step function $h$ has $\int hP\,d\mu=0$. The distinct laws $(1\pm\epsilon h)\mu$ are feasible for small $\epsilon$; their average is $\mu$. For finitely many dependent atoms use the same perturbation on singletons. Conversely summands of a finite atomic law have no mass off its atoms, and linear independence forces the weights. This also characterises the extreme optimal laws by imposing the contacts of 5. An optimiser can still be continuous: for $f(P)=y_Z(P)^2$ with Pauli $Z$ at $I/2$, every zero-mean equatorial law has cost zero.

### 7. ★ How much the unspecified moments matter [PROVED] · 4–5

Let $w(\rho)=-R_{-f}(\rho)-R_f(\rho)$ and $a=\min_W\|f-y_W\|_\infty$, both on the rays of the same $V$. Then
$$
 \max_{\sigma\text{ on }V} w(\sigma)=2a,\qquad
 2\lambda_{\min}a\ \le\ w(\rho)\ \le\ 2a .
$$
Thus even at one full-support input the only costs whose means are fixed by the constraint are the expectations of single observables.

⟨1⟩1. In $K-K$ the upper endpoint above horizontal difference zero is $\max_\sigma w(\sigma)$ by 4 and compactness. Its horizontal projection contains a neighbourhood of zero among trace-zero matrices (take differences about $I/r$). Add the downward half-line. The supporting-plane proof of 5, with signs reversed, gives a matrix $W$ such that $u-v-\operatorname{tr}W(P-Q)\le\max w$ for every two graph points $(P,u),(Q,v)$. Hence $\operatorname{osc}(f-y_W)\le\max w$. Centring its range by a multiple of $I$ gives $2a\le\max w$. Conversely, integrating any residual with uniform norm $a'$ over two laws of the same mean bounds their difference by $2a'$. This also proves attainment of $a$.

⟨1⟩2. If $r>1$ and $\sigma$ attains the largest width, then $\rho-\lambda_{\min}\sigma\ge0$ because $\sigma\le I$. Add the same spectral decomposition of the normalised remainder to the two endpoint ensembles at $\sigma$, using weight $\lambda_{\min}$ for the old ensembles. Their new cost difference is $\lambda_{\min}\max w$. For $r=1$ all widths vanish. QED. Positivity still couples the unspecified moments: for example a qubit ray has three Bloch coordinates with squared sum one, so their second moments cannot all be prescribed freely.

### 8. Which lists of weights occur? [PROVED] · 2

Fix the number $m\ge r$ of *labelled* outcomes, allowing zero weights as padding. Write the eigenvalues of $\rho$ in decreasing order, padded to length $m$, as $s$. For the isometry $J:V\to\mathbb C^m$, set $Y=\sqrt\rho J^*$, $G=Y^*Y$. Then $YY^*=\rho$ and $G$ is a Hermitian matrix of spectrum $s$ with diagonal $p_i=\|Ye_i\|^2$. Conversely every such $G$ arises: write $G=J\rho J^*$ in an eigenbasis and take this $Y$.

The Gram matrix forgets a physical rotation. If $Y$ and $Y'$ have the same $G$, the map $Yv\mapsto Y'v$ is well defined and length preserving by equality of the two squared norms; it is onto $V$. Thus $Y'=UY$ with $U\rho U^*=\rho$. Also, changing the phases of the columns conjugates $G$ by a diagonal unitary. Consequently the Gram fibre modulo diagonal phases describes ordered ray ensembles modulo the unitaries preserving $\rho$. Recovering an actual ensemble requires the physical orientation as well. If $\rho=I/2$ and $m=2$, *every* orthonormal basis gives the very same $G=I/2$.

[CITED] Existence of an ensemble with a given list $p$ is equivalent to $\sum_{i=1}^k p_i^\downarrow\le\sum_{i=1}^k s_i$ for $1\le k<m$, with equal total one (majorisation). In particular all uniform lists of length $m\ge r$ occur. Fewer than $r$ positive entries cannot span $V$. Nielsen, Theorems 2–3, Eqs. (2.2)–(2.5), derives both the unitary parametrisation used and the diagonal test. [Local paper](../../refs/nielsen-1999-ensemble-probabilities-quant-ph-9909020/paper.pdf)

### 9. The volume law for these weights, and what it buys [CITED] [PROVED] · 3, 5, 8

[PROVED] Choose a uniformly random unitary of size $m$ (Haar probability, invariant under fixed unitaries on either side). Its first $r$ columns give $J$ in an eigenbasis of $\rho$. Hence $p$ is the diagonal of a uniform conjugate of $\mathrm{diag}(s)$. This is a natural random decomposition *conditional on the choice of length* $m$. Every open neighbourhood of an isometry has positive probability: its preimage in the unitary group is nonempty and open, and finitely many translates cover the compact group. The resulting weight law has support exactly the polytope in 8.

[CITED] On the orbit of $\mathrm{diag}(s)$ the independent diagonal phase rotations record precisely $G\mapsto\mathrm{diag}(G)$ as their moment map (the vector of generating observables). Fix the symplectic volume on the orbit, the volume built as the top power of its area form, and use trace-one diagonal coordinates with the torus normalisation fixed. The pushforward density at a regular value $p$ is the symplectic volume of the level set **after quotienting by the diagonal phases**. It is polynomial on each chamber of regular $p$. Here regular means that near every matrix over $p$ the diagonal can move independently in $m-1$ directions. The normalised Haar-orbit law has this density divided by the total orbit volume. The scalar orbit is a point and gives a point mass. Duistermaat–Heckman, Prop. 3.2, Eq. (3.6), Cor. 3.3; Christandl–Doran–Kousidis–Walter, §2.1, Eq. (2.3), Ex. 2.2. [Original theorem](../../refs/duistermaat-1982-reduced-phase-space/paper.pdf) · [Matrix-orbit formulation](../../refs/christandl-2014-marginal-distributions-1204.0741/paper.pdf)

[CITED] For distinct $s_i$, the unnormalised law is an alternating sum over permutations of $s$ of translates of one fixed measure: project ordinary volume from nonnegative coefficients of the directions $e_j-e_i$, $i<j$, onto their sum. Its density is a polynomial on each of finitely many cones. The underlying inputs are Heckman, Lemma 2.6 and Thm. 6.4, and Christandl et al., Eqs. (2.3), (3.1), Thm. 4.1. [Heckman](../../refs/heckman-1982-projections-of-orbits/paper.pdf) · [Fixed-point formula](../../refs/christandl-2014-marginal-distributions-1204.0741/paper.pdf)

[PROVED] Thus the unnormalised density is jointly piecewise polynomial in $(p,s)$; the argument of each cone polynomial is $p-\pi s$. Its degree on regular pieces is at most $(m-1)(m-2)/2$. For repeated eigenvalues, use distinct diagonal fixed matrices and only the tangent directions between *unequal* eigenspaces. On a fixed multiplicity pattern the finite sum of Thm. 4.1 has fixed direction lists (a diagonal phase multiplies an off-diagonal tangent entry $ij$ by its phase difference) and shifts linear in $s$, giving the same joint piecewise-polynomial conclusion for that orbit type, provided the orbit is not a point. This treats padded zeros without dividing by zero. The normalisations, dimensions and polynomials can change across orbit types. [CITED] For a simple spectrum the normalising orbit volume in the conventions of Christandl et al., Eq. (2.3), is $\prod_{i<j}\frac{s_i-s_j}{j-i}$.

[PROVED] The **probability** density need not be polynomial in the eigenvalues. For $m=r=2$, $s=(u,1-u)$, $1/2<u<1$, the first weight is $(1-u)+(2u-1)t$. Here $t$ is uniform on $[0,1]$: the two squared components of a complex Gaussian column are independent exponential variables and the ratio of the first to their sum is uniform by the change of variables to sum and ratio. The normalised density is $1/(2u-1)$ on $[1-u,u]$. At $u=1/2$ it collapses to a point. In particular a prescribed regular list has probability zero; probabilities of *windows* in $p$ come from integrating the density. A raw surface area or a cardinality of every unquotiented ensemble is a different question.

[PROVED] **An upper bound independent of $m$.** Sample a Haar isometry, then draw one of its prepared rays with its actual weight. The resulting ray law is *exactly* the Scrooge law of 3 for every $m\ge r$. Indeed write $J^*e_i=\sqrt{b_i}u_i$, with $\|u_i\|=1$ off zero. Right invariance makes the direction uniform even conditioned on $b_i$, and $\sum b_i=r$. The Born weight is $p_i=b_i\langle u_i,\rho u_i\rangle$. For every continuous $f$ this gives
$$
 R_f(\rho)\ \le\ \mathbb E\sum_i p_i f(P_i)
   = r\int \operatorname{tr}(\rho Q) f(F_\rho(Q))\,d\nu(Q).
$$
A uniformly weighted draw of the label would miss the trace factor. Every realised ensemble gives an upper bound as well. For $m\ge r^2$, the best cost in independent repeated draws converges almost surely to the roof: some padded isometry is optimal by 5, the cost is continuous even at zero rows since $f$ is bounded, and every neighbourhood has positive probability. Apply $(1-b)^k\to0$ for the mass $b$ of each $1/j$-optimal neighbourhood, then intersect over $j$. For any nonaffine $f$ the displayed mean bound is strict on its support: the Scrooge law has full support by 3, so optimality in 5 would put *every* ray in the contact set.

**Verdict on (i.1).** [PROVED] The theorem naturally computes the frequencies of weight lists and their reduced volumes. The Haar frame gives an actual sampler, and its average cost is an explicit upper bound. Weight frequencies alone cannot determine this cost or a rate of finding the optimum. For $I/2$, the pole and equatorial bases in 8 have exactly the same weights and Gram matrix and have costs one and zero for $f=y_Z^2$. Fixed-length sampling and the Scrooge marginal are useful consequences of the warm-up even if no volume integral is evaluated.

### 10. Exact finite bosonic search and a strict relaxation [PROVED] · 4

For degree $k$ cost and $N\ge k$, $R_f(\rho)$ is exactly the least expectation of $H_N$ among mixtures of condensates with one-body density $\rho$. Partial trace takes $P^{\otimes N}$ to $P$, and $\operatorname{tr}(H_N P^{\otimes N})=f(P)$ term by term. Integrating proves both directions. These mixtures are precisely fully separable states supported on $\operatorname{Sym}^N V$: in a mixture of pure products, the nonnegative weight outside the symmetric subspace has zero mean, hence each contributing product is symmetric. Swapping two factors then forces their rays to coincide (their overlap has squared modulus one). Existence of finite mixtures follows as in 4.

Allowing all bosonic states gives $L_N^{\rm pol}\le R_f$ and can give a strict gap. For a qubit at $I/2$, take $k=N=2$, $f=y_Z^2$. The equatorial ensemble gives roof zero. The symmetric vector $(|01\rangle+|10\rangle)/\sqrt2$ has the required marginal and energy $-1$ for $K_2=Z\otimes Z$, the least eigenvalue. The gain comes from two particles with opposite $Z$ results, impossible to exploit with an average of identical-ray products for this cost. [CITED] Tóth–Moroder–Gühne, Eq. (10), gives the polynomial symmetric-separable formulation. [Local paper](../../refs/toth-2015-convex-roof-evaluation-1409.3806/paper.pdf)

### 11. Which costs have a finite Hamiltonian? [PROVED] [CITED] · 10

For a fixed $k$, exact pure-ray expectations of an operator on $\operatorname{Sym}^kV$ are precisely the dictionary's polynomials of degree at most $k$. Expand the matrix in the occupation-number basis to get monomials $\bar z^\alpha z^\beta$ with $|\alpha|=|\beta|=k$; conversely choose the entries to reproduce their coefficients, using the multinomial normalisations and Hermitian symmetrisation. Lower degrees are homogenised with $\|z\|^2=1$. Even if only the *roof values* on all inputs are specified, pure one-body density forces the whole bosonic state to be that condensate: each particle has zero probability outside its ray, so the state lives in their tensor product.

For fixed polynomial degree, $L_N^{\rm pol}\uparrow R_f$. Partial trace of a feasible level $N+1$ state is feasible for level $N$ and keeps the $k$-body energy, giving monotonicity. Take a subsequence of optimisers on which all fixed-order marginals converge, by compactness of finite-dimensional state spaces and successive subsequences. The limits are a consistent family. [CITED] A consistent family of symmetric-state marginals of all orders is represented by a single probability on rays (quantum de Finetti theorem, LNR Eqs. (1.4)–(1.5); their finite-dimensional derivation follows Thm. 2.1). [Local paper](../../refs/lewin-2013-definetti-bosonic-1310.2200/paper.pdf) [PROVED] Its one-body density is $\rho$, and its $k$-body energy is the limiting optimum, hence at least the roof by 10.

[PROVED] For continuous $f$ the exact result is a limit. Write $f_k(Q)$ for the average of $f(P)$ under the probability proportional to $(\operatorname{tr}PQ)^k\nu(dP)$. The normalisation is independent of $Q$ by unitary invariance, so this is a degree-$k$ symbol. For any $0<h<1$ the mass outside distance $h$ is at most $[(1-h^2)/(1-h^2/4)]^k/\nu(B_{h/2})$, comparing the kernel there with the kernel in the smaller ball. All such balls have the same positive mass by compactness and invariance. Thus $\|f_k-f\|_\infty\to0$ by H2. Since integrating any uniform error changes a roof by at most that error, $R_f=\lim_k\lim_N L_N^{\rm pol}(f_k;\rho)$. No interchange of limits is required.

### 12. An entropy observable constructed from elementary tests [PROVED] · 10–11

Let $\sigma=ZZ^\dagger$. For $k\ge1$ put
$$
 f_k(Z)=\frac1{\ln2}\sum_{j=1}^k\frac{\operatorname{tr}[\sigma(I-\sigma)^j]}{j},\qquad
 0\le S(\sigma)-f_k(Z)\le\frac{d_A}{(k+1)\ln2}.
$$
For an eigenvalue $x>0$, expand $-\ln x=\sum_{j\ge1}(1-x)^j/j$. The tail after multiplication by $x$ is bounded by $(1-x)^{k+1}/(k+1)$ by summing a geometric series; zero eigenvalues contribute zero. Each power trace $\operatorname{tr}\sigma^l$ is the expectation in $Z^{\otimes l}$ of the cyclic permutation of the $l$ Alice factors, taking its Hermitian real part: the index contraction is $\sum_{i_1,\ldots,i_l}\sigma_{i_1i_2}\cdots\sigma_{i_li_1}$. Pad with identities, symmetrise over copies, and compress to $\operatorname{Sym}^{k+1}V$. This specifies a concrete operator, and the same uniform bound brackets $E_F(\rho)-R_{f_k}(\rho)$. Its expectation is intensive; multiplying by occupation gives a Hamiltonian with this energy per particle. This construction identifies a sequence of many-body tests for the entropy independently of the operational Schur observable in the dictionary.

There is an obstruction at finite order on the whole two-qubit system. Along $\sqrt{1-t}|00\rangle+e^{i\phi}\sqrt t|11\rangle$, phase averaging a fixed-order symbol retains only monomials $t^j(1-t)^{k-j}$. Entropy is $h_2(t)$, whose derivative diverges at zero. Thus no fixed finite-body symbol can equal this cost on all rays of that system.

### 13. One ratio, all equality cases, and Fisher information [PROVED] · 1, 5

For Hermitian $A,B$ and $C>0$ on $V$, let $f=y_B-y_A^2/y_C$. Write $D=\sqrt\rho C\sqrt\rho$, $E=\sqrt\rho A\sqrt\rho$. Solve $DX+XD=2E$; in an eigenbasis of $D$ divide $2E_{ij}$ by the positive sum of its two eigenvalues. The solution $X$ is Hermitian. Then
$$
 W=B-\rho^{-1/2}XDX\rho^{-1/2},\qquad
 R_f(\rho)=\operatorname{tr}(\rho B)-\operatorname{tr}(DX^2).
$$
For each unit $z$, with $v=\rho^{-1/2}z$, complete the square in a *real* scalar $t$:
$$
 f(P_z)-y_W(P_z)=\min_{t\in\mathbb R}\|D^{1/2}(X-tI)v\|^2 .
$$
Indeed the quadratic's three coefficients are $v^*Dv$, $-2v^*Ev$ and $v^*XDXv$. Equality means $v$ is an eigenvector of $X$. An orthonormal eigenbasis $u_i$ yields the ensemble of subnormalised vectors $\sqrt\rho u_i$; they resolve $\rho$ and meet every inequality with equality. All optimisers are exactly the feasible measures on these transformed eigenrays, including any rays in a degenerate eigenspace.

For variance set $B$ to the compression of the *ambient* $A^2$, $C=I$, and compress $A$ in the linear term. In an ambient eigenbasis of $\rho$ with eigenvalues $s_a$ (zeros included), $X_{ab}=2\sqrt{s_as_b}A_{ab}/(s_a+s_b)$ on $V$. Symmetrising the two indices in the trace difference gives $\tfrac12\sum_{a,b:s_a+s_b>0}(s_a-s_b)^2|A_{ab}|^2/(s_a+s_b)$. Solving the dictionary's equation for $L$ gives $L_{ab}=2i(s_a-s_b)A_{ab}/(s_a+s_b)$ on the same pairs and zero otherwise. The sum is $F_Q(\rho,A)/4$. This retains transitions into $\ker\rho$. [CITED] Yu, Eqs. (1), (4), (6), (8), gives this variance result and an attaining ensemble. [Local paper](../../refs/yu-2013-qfi-convex-roof-variance-1302.5311/paper.pdf)

### 14. ★ When several exact roofs can be added [PROVED] · 13

Let $f_j=y_{B_j}-y_{A_j}^2/y_{C_j}$ with each $C_j>0$, and define $D_j,X_j$ as in 13. Then $R_{\sum_jf_j}(\rho)=\sum_j R_{f_j}(\rho)$ **if and only if the $X_j$ commute pairwise**. In the commuting case one common eigenbasis gives an ensemble of $r$ rays. In the noncommuting case one can bound the strict excess without optimising a measure. For each pair $i,j$ write $b_j=\lambda_{\max}(X_j)-\lambda_{\min}(X_j)$, $d_j=\lambda_{\min}(D_j)>0$. Whenever the denominator is positive, the excess is at least
$$
 \frac{\|X_iX_j-X_jX_i\|_{\rm HS}^2}{b_i^2/d_j+b_j^2/d_i},
 \qquad \|K\|_{\rm HS}^2=\operatorname{tr}(K^*K).
$$

⟨1⟩1. By 13 all slacks are nonnegative. If their sum integrates to zero at an optimal law (4), $v=\rho^{-1/2}z$ is almost surely a simultaneous eigenvector. The identity $\int vv^*\,d\mu=I$ forces these vectors to span $V$, so each commutator vanishes. Conversely commuting Hermitian matrices have a joint orthonormal eigenbasis by diagonalising successively within their eigenspaces; apply 13.

⟨1⟩2. Write $u=v/\|v\|$ and $ds=\|v\|^2d\mu$; thus $\int uu^*ds=I$. Put $a_j=u^*X_j u$ and $h_j=\|(X_j-a_j I)u\|$. By 13 the integrated $j$th slack is at least $d_j\int h_j^2 ds$ since $a_j$ minimises the ordinary squared distance. The commutator on $u$ equals the difference of the two products of the centred matrices, hence has norm at most $b_i h_j+b_j h_i$. Weighted Cauchy–Schwarz bounds its square by $(b_i^2/d_j+b_j^2/d_i)(d_j h_j^2+d_i h_i^2)$. Integrate; the identity resolution changes the integrated squared commutator into its Hilbert–Schmidt norm squared. This holds for every law, hence for the optimum. QED.

For two qubit Pauli directions $a,b$ separated by angle $\theta$ at $I/2$, the separate roofs vanish. The sum for a unit Bloch vector $u$ is $2-u^T(aa^T+bb^T)u$. A top eigenvector and its antipode attain the pointwise minimum $1-|\cos\theta|$ since the two nontrivial eigenvalues are $1\pm|a^Tb|$ (use $a\pm b$ or take the parallel limit). The commutator bound is $\tfrac12\sin^2\theta$ because $[a\cdot\boldsymbol\sigma,b\cdot\boldsymbol\sigma]=2i(a\times b)\cdot\boldsymbol\sigma$. For perpendicular axes it gives $1/2$ against the exact gap one. As $\theta\to0$ the lower bound divided by the exact gap tends to one.

### 15. Two qubits and why the formula closes [PROVED] [CITED] · 2, 4–5

[PROVED] Suppose a scalar continuous pure cost $c$ has an optimal ensemble on which every value is $R_c(\rho)$. For every increasing convex $h$, $R_{h\circ c}(\rho)=h(R_c(\rho))$. Jensen's inequality gives the lower bound for each law, and the same ensemble attains it. With $h$ strictly increasing and strictly convex, equality forces this very property, by applying the two equality tests to an optimum. This is the role of a *flat* optimal ensemble.

[CITED] For two qubits take $c(Z)=2|\det Z|$, and $h(c)=h_2((1-\sqrt{1-c^2})/2)$, convex and increasing. With $\widetilde\rho=(Y\otimes Y)\overline\rho(Y\otimes Y)$ for Pauli $Y$, let $s_1\ge\cdots\ge s_4$ be the eigenvalues of $\sqrt{\sqrt\rho\,\widetilde\rho\sqrt\rho}$. Wootters gives $R_c(\rho)=\max(0,s_1-s_2-s_3-s_4)$ and an ensemble of at most four rays with that common concurrence. The proof uses the isometry of 2. Diagonalise the complex symmetric spin-flip overlap matrix by a unitary acting on both indices. The triangle inequality gives the lower bound, real two-row rotations equalise the normalised signed overlaps when the bound is positive, and cancelling phases produce zero overlaps when $s_1$ is below the sum of the others. See Eqs. (5)–(13), (18)–(24). [Wootters](../../refs/wootters-1998-formation-quant-ph-9709029/paper.pdf)

[PROVED] The eigenvalues of $ZZ^\dagger$ are the roots of $x^2-x+|\det Z|^2=0$, so its entropy is $h(c)$. Thus $E_F=h(R_c)$ by the preceding equality test, also for the arbitrary-measure programme by 4. On the logical qubit of the dictionary, concurrence is $\sqrt{x^2+y^2}$ in Bloch coordinates. At $\rho_s$ every ensemble has mean concurrence at least $s$ by the triangle inequality. The two equally likely vectors $(s,0,\pm\sqrt{1-s^2})$ attain that bound ray by ray and give $E_F(\rho_s)=F(s)$. In both Fisher and formation the measurement freedom constructs an ensemble saturating an explicit lower bound. Fisher achieves equality in a squared-distance inequality; two-qubit formation achieves equality in a triangle inequality and in Jensen's inequality. Flatness can actually fail for Fisher. Take $\rho=\mathrm{diag}(1/2,1/3,1/6)$ and $A=|1\rangle\langle2|+|2\rangle\langle1|$ in a basis numbered 1 to 3. The matrix $X$ of 13 has three distinct eigendirections $|1\rangle\pm|2\rangle,|3\rangle$. Their transformed rays have variances $1/25,1/25,0$: on the first two rays $\langle A^2\rangle=1$ and $\langle A\rangle^2=4(1/2)(1/3)/(5/6)^2$. All three rays must occur, by 13 and the input rank. Thus equality constructed from the measurement freedom is the common feature, while equal pure-state costs are a further property in the formation proof.

### 16. Formation, its operational cost, and the two limits [PROVED] [CITED] · 1–2, 11–12, 15

For a purification of $\rho_{AB}$, $E_F$ is the minimum conditional mean entropy on Alice after a rank-one measurement on the purifying system. This means $\min\int S(\operatorname{tr}_B P(x))\,dq(x)$; 1–2 give every feasible law and 5 gives an attaining finite measurement. Product ensembles give $E_F(\rho\otimes\sigma)\le E_F(\rho)+E_F(\sigma)$ since the eigenvalues of product reduced states multiply and their entropies add. A strict saving, if present, must use the additional freedom to prepare rays across coding copies; even classically correlated ensembles consisting solely of product rays have marginal ensembles at each input and so cannot beat the sum.

[CITED] The entanglement cost under local operations and classical communication is $E_C(\rho)=\lim_{n_{\rm uses}\to\infty} E_F(\rho^{\otimes n_{\rm uses}})/n_{\rm uses}$, Hayden–Horodecki–Terhal, Thm. 1, Eqs. (6)–(8). On the support $\mathrm{span}\{|00\rangle,|11\rangle\}$ the partial trace removes off-diagonal entries; Vidal–Dür–Cirac, Example 1, Eqs. (7)–(8), and their theorem, Eq. (12), give additivity with any second state. Thus the dictionary family has $E_C(\rho_s)=F(s)$. [Operational theorem](../../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf) · [Additive family](../../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf)

[PROVED] For each fixed coding block apply 12 to its bipartition and 11 to each resulting polynomial. Its $E_F$ is the limit as $k\to\infty$ of the large-occupation energies for those tests. Taking the coding limit *after* this calculation gives $E_C$. In the block calculation the one-particle orbital is a vector in $(A\otimes B)^{\otimes n_{\rm uses}}$; the dimension factor in the error bound of 12 becomes $d_A^{n_{\rm uses}}$. This argument supplies no uniform interchange of limits and assumes no general additivity theorem.

### 17. A deterministic accuracy bound from a covering grid [PROVED] · 4–5

For $r>1$ take a finite set of rays within dictionary distance $h$ of every ray, with $h^2<\lambda_{\min}$. Solve the finite linear programme with those atoms, *exact* mean $\rho$, and exact costs on the grid. If its value is $U$ then
$$
 U-m_f(h)-h\,\frac{\operatorname{osc}f}{\lambda_{\min}-h^2}
 \ \le\ R_f(\rho)\ \le\ U.
$$
For the details, set $b=\lambda_{\max}(W)-\lambda_{\min}(W)$. The grid maximum of $y_W$ is at least $\lambda_{\max}(W)-h^2b$ by approximating a top eigenray. Meanwhile $\operatorname{tr}(W\rho)\le\lambda_{\max}(W)-\lambda_{\min}b$ since $\rho\ge\lambda_{\min}I$. For each nonconstant $W$ the first quantity strictly exceeds the second. Separation, as in 5, puts $\rho$ in the interior of the grid hull. Its optimal affine minorant $W$ exists by 5's plane argument for the finite graph, has grid contact mean $\operatorname{tr}(W\rho)=U\ge\min f$, and obeys $\lambda_{\max}(W)-h^2b\le\max f$. Combining gives $b\le\operatorname{osc} f/(\lambda_{\min}-h^2)$. Moving from a ray to its grid neighbour changes $y_W$ by at most $hb$ (centre $W$ and apply the trace norm inequality) and $f$ by at most $m_f(h)$. Shifting $W$ down by the displayed error therefore proves the global lower bound. Successive finer grids terminate for any positive requested width. A machine certificate would additionally need exact checks of the covering radius, cost enclosures, barycentre and witness; the numerical experiment below concerns different identities.

## Bridges to the other views

[PROVED] Statement 2 turns the normalisation of probabilities into a projective measurement on a larger outcome space, via multiplication by event indicators and compression by $J_\mu$. Statements 8–9 turn the HJW outcome weights into a phase-rotation moment map with computable reduced volumes (using the [CITED] volume theorem in 9). Statements 10–12 identify linear tests of the preparation law with energies on fixed-occupation symmetric spaces. Statement 16 turns formation into minimum conditional entropy after measuring a purification and specifies the order of its operational and bosonic limits.

## Computation and checks

[NUMERICS] Seed 813271, complex double precision, Python 3.12. For $\rho=\mathrm{diag}(0.8,0.2)$ and $f=y_Z^2$, 4,096 independent Haar frames for each $m=2,4,8$ gave mean costs 0.54127, 0.53623, 0.53659, each within two estimated standard errors of 0.53663 from direct one-variable integration (absolute and relative quadrature targets $10^{-13}$). The largest barycentre residual in Frobenius norm was below $1.2\cdot10^{-15}$. A separate quadrature test with a 3/5 uniform meridian and 1/5 at each pole before filtering checks a mixed discrete–continuous law. After filtering, conjugating the unnormalised state for the open positive-$x$ semicircle gives $0.3I+(0.6/\pi)X$, by integrating the two real qubit amplitudes $\cos(\phi/2),\sin(\phi/2)$ from 0 to $\pi$. The numerical effect error was below $7\cdot10^{-17}$ in Frobenius norm. The $m=2$ first-weight empirical distribution differed from the predicted uniform CDF by 0.01081 (preassigned threshold 0.04). For the ratio test there were eight instances per rank $r=2,3,4$ per commuting/noncommuting case, two positive denominators per instance, and thirteen frames per instance. Across 624 frames the maximum planted contact or linear-solve discrepancy was below $4\cdot10^{-14}$ with tolerance $10^{-10}$. Sampled costs obeyed the commutator lower bound. These checks do not determine the noncommuting roof. [Script](../scratch/astra-measures/check.py) · [Run output](../scratch/astra-measures/check.log)

## What is already known

- [CITED] **1–3, the first node.** Halvorson's Thm. 1, Eq. (6), and Thm. 2 give arbitrary-measure remote preparation in a more general setting. Nielsen Thm. 2, Eq. (2.2), gives the discrete unitary freedom. Wootters (2018), Eqs. (7)–(10) and the paragraph after (9), gives the weighted distortion and its uniform-input example. [PROVED] The presentation here gives both inverses on the support, the precise outcome labelling and the explicit $L^2(\mu)$ isometry. Its aim is an elementary first node. [Halvorson](../../refs/halvorson-2003-arbitrary-ensembles-quant-ph-0310001/paper.pdf) · [Nielsen](../../refs/nielsen-1999-ensemble-probabilities-quant-ph-9909020/paper.pdf) · [Wootters](../../refs/wootters-2018-scrooge-distribution-1808.05179/paper.pdf)
- [CITED] **4–7, the width.** Uhlmann Prop. 3.5 and Eqs. (31)–(34) give the vertical interval, Carrijo–Cardoso–Avelar Eqs. (2)–(3) the primal and dual, and Pinelis Cor. 11 the extreme laws with independent moments. Sukhorukova–Ugon–Yost Thms. 2.2–2.3 give intersecting convex hulls of the largest positive and negative errors for best affine approximation. [PROVED] These intersection points are common means of two extremal-error ensembles. Statement 7 gives the maximal width interpretation and transfers it to *any specified* full-support input using $\lambda_{\min}$. [Uhlmann](../../refs/uhlmann-2011-roofs-convexity-1108.3218/paper.pdf) · [Carrijo et al.](../../refs/carrijo-2020-semi-infinite-programming-2007.13818/paper.pdf) · [Pinelis](../../refs/pinelis-2016-extreme-moments-1204.0249/paper.pdf) · [Approximation theorem](../../refs/sukhorukova-2017-chebyshev-approximation-1708.09743/paper.pdf)
- [CITED] **8–9, the random preparation.** Nielsen Thm. 3 and the orbital volume formulas in 9 already give the weight support and density. Goldstein et al., Lemma 1, Eq. (37), identify the mean conditional wave-function law of a random measurement basis with their Gaussian adjusted projected law. This is the random-ensemble identity in 9 on discarding phases. [PROVED] Combining it with roof contacts gives the strict upper bound for nonaffine costs. [Goldstein et al.](../../refs/goldstein-2011-universal-wave-function-1104.5482/paper.pdf)
- [CITED] **13–14, simultaneous equality.** Yu Eqs. (4), (6), (8) give the one-observable case. Tóth–Fröwis Eqs. (114), (116)–(117) explicitly allow the joint variance roof to exceed the sum of the Fisher roofs. Yang et al., Thms. 1 and 3, give equality conditions for optimal parameter measurements and the commutation obstruction for full-rank probe states. [PROVED] With possibly different denominators, 14 tests equality using the $X_j$ of each pair $(D_j,E_j)$ and gives a positive quantitative penalty. I have not established priority for that estimate. [Tóth–Fröwis](../../refs/toth-2021-uncertainty-convex-decompositions-2109.06893/paper.pdf) · [Yang et al.](../../refs/yang-2018-multiparameter-measurements-1806.07337/paper.pdf)

**Literature fetched and read for this draft.** The nine local PDF links for Halvorson, Wootters (2018), Sukhorukova–Ugon–Yost, Tóth–Fröwis, Yang et al., Nielsen, Duistermaat–Heckman, Heckman, and Goldstein et al. above each have an adjacent `paper.txt`. The two 1982 papers have no arXiv identifier. Another reader concurrently archived the identical Nielsen PDF under the alternate folder `nielsen-1999-probability-distributions-quant-ph-9909020`. The finite Schrödinger/HJW formula is cited through the locally read Nielsen and Wootters (1998) papers.

## Dictionary proposals

Add *labelled pure decomposition* $(q,P(\cdot))$ and *rank-one measurement* $M$ with the trace-density convention in 1. Reserve “ensemble measure” for the existing law on rays, where repeated preparations of one ray are merged. For the geometric successor use $m$ for labelled outcome count and $s$ for the **local** padded spectrum, avoiding $\lambda$ reserved for Young diagrams. Keep $J_\mu$, $F_\rho$, $w$ and the several ratio matrices local until another node needs them.

## Top risks and what I would do first

1. Write `fd-ensembles` from 1–3. Test the statement on the two-pole/equator pair, on a rank-deficient ambient state and on a split atom. [PROVED] These examples distinguish equality of laws, equality on a labelled space and unitary extension.
2. Keep the weight-volume calculation in its own successor. [PROVED] In the two-outcome qubit example one can inspect the quotient, the interval, its normalising denominator, and the point-mass limit. [GUESS] Weight-window sampling could help when a separate structural result predicts weights near optimum. Its efficiency depends on costs within each window.
3. Review the commutator penalty first against exact qubit calculations, then seek sharper constants using $D_j$ instead of only its smallest eigenvalue. [GUESS] A bound with a matching upper estimate for nearly commuting $X_j$ would be a useful stability theorem. A general classification of closed-form roofs and a rate for random-frame minimisation remain open here.
