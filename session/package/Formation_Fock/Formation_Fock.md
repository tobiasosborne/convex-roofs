# Entanglement of formation as a bosonic ground-state energy

Let $A$ and $B$ be finite-dimensional Hilbert spaces, $s=\min(\dim A,\dim B)$, and $\rho$ a state on $A\otimes B$. Entropies and logarithms are in bits. The convex roof is
$$
 E_F(\rho)=\min_{\mu:\int P\,d\mu=\rho}\int S(P_A)\,d\mu(P),\qquad P_A=\operatorname{tr}_B P ,
$$
where $P$ runs over rank-one projectors. All reduced density matrices below have trace one.

## One boson carries a whole bipartite state

Use modes $a^\dagger_{ij}$ for a single particle with internal indices $i$ on Alice's side and $j$ on Bob's. A normalized amplitude matrix $Z$ gives the condensate
$$
 |Z;N\rangle=\frac{1}{\sqrt{N!}}\left(\sum_{ij} Z_{ij}a^\dagger_{ij}\right)^N|0\rangle .
$$
Its one-boson density matrix is $P_Z=|Z\rangle\langle Z|$. Its reduced one-boson state on Alice's internal index is $ZZ^\dagger$, giving pure-state cost $S(ZZ^\dagger)$. An ensemble becomes the state $\int P_Z^{\otimes N}d\mu(Z)$ with the prescribed one-boson density $\rho$. The copies share a draw from the ensemble. The one-boson marginal is the only prescribed copy marginal.

Regrouping indices embeds $\operatorname{Sym}^N(A\otimes B)$ in $A^{\otimes N}\otimes B^{\otimes N}$. Each side admits its Schur–Weyl decomposition, with unitary-group space $U_\lambda$ and permutation-group space $V_\lambda$. Bosonic symmetry keeps pairs of matching Young diagrams. The simultaneous-permutation invariant subspace of $V_\lambda\otimes V_\mu$ is zero for $\lambda\ne\mu$ and is spanned by a maximally entangled vector for $\lambda=\mu$. This follows from Schur's lemma and the self-duality of the symmetric-group irreducibles. Consequently the bosonic sector is isomorphic to
$$
 \bigoplus_{\lambda\vdash N,\ \ell(\lambda)\le s} U_\lambda^A\otimes U_\lambda^B.
$$
Write $\Pi_\lambda$ for its summand projectors and $f^\lambda=\dim V_\lambda$. The latter is given by the hook-length formula $N!/\prod_{u\in\lambda}h(u)$. The collective operators $\sum_j a^\dagger_{ij}a_{i'j}$ generate Alice's unitary action, so the $\Pi_\lambda$ are joint representation-sector projectors of collective one-body generators.

## An entropy observable

Define the extensive operator $C_N$ and the per-boson observable $M_N$ by
$$
 C_N=\sum_\lambda\log_2 f^\lambda\,\Pi_\lambda,\qquad M_N=C_N/N .
$$
The Matsumoto–Hayashi universal concentration procedure measures the common diagram on an unknown pure condensate. Conditional on $\lambda$, its permutation registers contain an exact maximally entangled state of Schmidt rank $f^\lambda$. Thus the condensate expectation of $M_N$ is the expected log-Schmidt-rank yield per input pair [1]. Write $h_N(P)=\langle Z;N|M_N|Z;N\rangle$.

Take Alice to be the smaller side by relabeling if necessary. For any bosonic $\Gamma_N$, the state $\omega=\operatorname{tr}_{B^N}\Gamma_N$ commutes with permutations. It has blocks $p_\lambda \tau_\lambda\otimes I_{V_\lambda}/f^\lambda$, where $\tau_\lambda$ is a density matrix on $U_\lambda^A$. Taking its entropy gives
$$
 S(\omega)=\operatorname{tr}(C_N\Gamma_N)+H(p)+\sum_\lambda p_\lambda S(\tau_\lambda).
$$
The last two terms are the entropy of $\bigoplus_\lambda p_\lambda\tau_\lambda$ and are at most $\log_2\sum_\lambda\dim U_\lambda^A$. It follows, on a condensate, that
$$
 0\le S(P_A)-h_N(P)\le\delta_N,\qquad
 \delta_N=\frac1N\log_2\!\sum_{\lambda\vdash N,\ \ell(\lambda)\le s}\dim U_\lambda^{(s)}.
$$
The bound is uniform over pure states, including product states. For fixed $s$, Weyl's dimension formula bounds each dimension by $(N+s)^{s(s-1)/2}$ and there are at most $(N+1)^{s-1}$ diagrams. Hence $\delta_N=O_s(\log(N+1)/N)$. Also $0\le M_N\le(\log_2s)I$.

## A single converging sequence of semidefinite programs

Define
$$
 L_N(\rho)=\min_{\Gamma_N\succeq0,\ \Gamma_N^{(1)}=\rho}
               \operatorname{tr}(M_N\Gamma_N),\qquad
 \Gamma_N\text{ on }\operatorname{Sym}^N(A\otimes B).
$$
The one-body constraint imposes normalization. An optimal pure-state ensemble of $\rho$ lifts to a feasible mixture of condensates, so $L_N\le E_F(\rho)$. A feasible ensemble for the original roof gives an upper bound at any stage. The level dual maximizes $\operatorname{tr}W\rho$ subject to $M_N-d\Gamma(W)/N\succeq0$, where $d\Gamma(W)$ is the sum of the one-body operator $W$ over the bosons. On the support of $\rho$ the primal is strictly feasible: mix a small fraction of the maximally mixed symmetric state with a condensate extension of the remaining positive marginal.

**Theorem.** For finite $A,B$,
$$
 L_{2N}(\rho)\ge L_N(\rho),\qquad
 \lim_{N\to\infty}L_N(\rho)=E_F(\rho).
$$
In particular $E_F$ is also the limiting minimum of $S(\operatorname{tr}_{B^N}\Gamma_N)/N$ over the same states, by the uniform entropy identity above.

**Proof.** On $A^{\otimes N}$, view $C_N$ as the central observable giving $\log_2 f^\lambda$ on the $\lambda$-sector. Split $N=k+l$ copies. A block label $(\mu,\nu)$ can occur inside $\lambda$ only if $V_\mu\otimes V_\nu$ occurs in the restriction of $V_\lambda$ to $S_k\times S_l$. Hence $f^\mu f^\nu\le f^\lambda$. The full-group central projectors commute with the block projectors. On summing the scalar inequality on joint eigenspaces, one obtains the operator inequality $C_{k+l}\succeq C_k^{[1,k]}+C_l^{[k+1,k+l]}$. Take its expectation in a bosonic state. Both reduced blocks are bosonic and have the same one-particle marginal. Thus $(k+l)L_{k+l}\ge kL_k+lL_l$, proving the dyadic claim.

Fix $k$ and take $N\to\infty$ along a subsequence realizing the lower limit. Choose level optimizers and extract a further diagonal subsequence of all finite marginals. Finite dimensionality gives compactness and the limits form a consistent bosonic hierarchy. Bosonic de Finetti gives a probability measure $\mu$ on pure rays with $\int P\,d\mu=\rho$ and limiting $k$-body state $\int P^{\otimes k}d\mu$ [2]. Splitting into $\lfloor N/k\rfloor$ blocks and a residual block, whose cost is nonnegative, shows that $\liminf_N L_N\ge\int h_k(P)d\mu\ge E_F(\rho)-\delta_k$. Sending $k\to\infty$ proves the assertion. This factorization of the proof matters because the order of $M_N$ itself grows with $N$.

### A finite-size error bound

Let $r=\operatorname{rank}\rho$, let $m>0$ denote its least eigenvalue on its support and take any $1\le k\le N$. Put
$$
 a_{N,k}=\frac{\binom Nk}{\binom{N+r+k-1}{k}},\qquad
 \eta_N=\frac{1-rm}{1+Nm}.
$$
Then
$$
 0\le E_F(\rho)-L_N(\rho)\le
 \delta_k+\left[1-a_{N,k}+\eta_N+\frac{N\bmod k}{N}\right]\log_2 s .
$$
Any certified lower and upper estimates on the level optimum can be used with this analytical level error. The bound can be loose.

To prove it, a feasible $\Gamma_N$ is supported on the symmetric power of $\operatorname{supp}\rho$, by positivity and the one-body support constraint. Use the Husimi probability measure $\mu_N$ on this support with density $\binom{N+r-1}{N}\langle Z;N|\Gamma_N|Z;N\rangle$ relative to normalized Haar measure. Its barycentre is $\rho'=(N\rho+I_r)/(N+r)$. The explicit bosonic de Finetti formula [2, Theorem 2.2] gives
$$
 \int P^{\otimes k}d\mu_N=a_{N,k}\Gamma_N^{(k)}+(1-a_{N,k})\sigma_k
$$
for a state $\sigma_k$ whenever the remainder is nonzero. The smaller-side Schur observable in this formula is compressed from the ambient physical bipartite space. With $b=\log_2s$, it follows that
$$
 E_F(\rho')\le\int S(P_A)d\mu_N
 \le \operatorname{tr}(M_k\Gamma_N^{(k)})+(1-a_{N,k})b+\delta_k.
$$
Because $\rho\succeq(1-\eta_N)\rho'$, convexity and $0\le E_F\le b$ imply $E_F(\rho)\le E_F(\rho')+\eta_N b$. The block inequality gives $\operatorname{tr}(M_N\Gamma_N)\ge [k\lfloor N/k\rfloor/N]\operatorname{tr}(M_k\Gamma_N^{(k)})$. Applying this to a level optimizer gives the claimed finite-size bound. For fixed dimensions and fixed target, taking $k=\max(1,\lfloor N^{1/3}\rfloor)$ gives $O_{s,r,\rho}(N^{-1/3}\log(N+1))$.

## Two qubits and the pair annihilator

With four modes form $D=a_{00}a_{11}-a_{01}a_{10}$. For a condensate and $N\ge2$,
$$
 D|Z;N\rangle=\sqrt{N(N-1)}\det Z\,|Z;N-2\rangle .
$$
Thus the condensate symbol of $4D^\dagger D/[N(N-1)]$ is the squared pure concurrence $4|\det Z|^2$. The full product-ray variety is its zero locus. For two qubits Wootters proves the existence of an optimal equal-concurrence decomposition [3]. Convexity of the square then implies $\inf_\mu\int C(P)^2d\mu=C(\rho)^2$. Equivalently, if $t(\rho)$ is the limiting minimum intensive pair energy with the factor four and the one-body marginal fixed, then
$$
 E_F(\rho)=h_2\!\left(\frac{1+\sqrt{1-t(\rho)}}{2}\right).
$$
Convergence of the pair-energy relaxation follows by the same fixed-two-body de Finetti argument. This simplification uses the two-qubit equal-concurrence property.

For general local dimensions the analogous operators are the minors $D_{I,J}=\det(a_{ij})_{i\in I,j\in J}$ for index sets of size $k$. Their condensate expectations give
$$
 \frac{\langle Z;N|\sum_{I,J}D_{I,J}^\dagger D_{I,J}|Z;N\rangle}{N(N-1)\cdots(N-k+1)}
 =\sum_{I,J}|\det Z_{I,J}|^2=e_k(ZZ^\dagger).
$$
Here $e_k$ is the elementary symmetric polynomial of the Schmidt probabilities; the last equality is Cauchy–Binet. The full sequence through $k=s$ determines the Schmidt spectrum of a single condensate. Across an ensemble the entropy must be evaluated on each spectrum before averaging. The Schur observable implements the required order through a linear expectation on the bosonic lift.

There is also a direct connection between $D$ and the Schur Hamiltonian. For $N$ two-qubit bosons, $\lambda=(N-j,j)$ and the two local spins both have $J=N/2-j$. Then
$$
 f^{(N-j,j)}=\binom Nj-\binom N{j-1},\qquad
 D^\dagger D=j(N-j+1)\quad\text{on that sector}.
$$
Indeed $D^\dagger$ is a local spin singlet and $[D,D^\dagger]=\hat N+2$. The vector $(D^\dagger)^j(a^\dagger_{00})^{N-2j}|0\rangle$ has total spin $J$ on both sides. Commuting $D$ to the right gives the displayed eigenvalue, and local-unitary invariance extends it to the full summand. In this case $M_N$ is an explicit spectral function of a single quartic pair operator.

## A computed mixed-state example

Take $\rho=0.8\,|\Phi^+\rangle\langle\Phi^+|+0.2\,|\Phi^-\rangle\langle\Phi^-|$. In the support basis $|00\rangle,|11\rangle$ it has diagonal entries $1/2$ and real coherence $3/10$. Every pure component is $u|00\rangle+v|11\rangle$. Its concurrence is $2|uv|$, so the triangle inequality gives average concurrence at least $0.6$. Equal weights on the two states with amplitudes $(\sqrt{0.9},\sqrt{0.1})$ and $(\sqrt{0.1},\sqrt{0.9})$ attain this bound with equal concurrence. Wootters' entropy formula therefore gives $E_F=h_2(0.1)=0.468995593589\ldots$ ebits.

The level space now has dimension $N+1$. Its occupation state with $n$ copies of $|11\rangle$ is the maximally correlated superposition of bit strings of weight $n$. After tracing Bob it is uniform on Alice's weight-$n$ space. Each spin $J=N/2-j$ with $0\le j\le\min(n,N-n)$ contributes $f_j=\binom Nj-\binom N{j-1}$ vectors to that space. Different occupations have disjoint support on Bob. Thus the compressed Schur operator is diagonal with entries
$$
 c_n=\frac{\sum_{j=0}^{\min(n,N-n)}f_j\log_2 f_j}{N\binom Nn}.
$$
The target has logical Pauli-$X$ expectation $3/5$. Its lifted operator $X_N$ has adjacent-occupation entries $\sqrt{(n+1)(N-n)}/N$. Complex conjugation and interchange of the two modes preserve the cost and target; averaging these symmetries reduces the dual field to $bX$ plus a scalar. Hence $L_N$ is the supremum of $(3/5)b+\lambda_{\min}(\operatorname{diag}(c_n)-bX_N)$. Evaluating at any $b$ already gives a lower bound.

The included Python script uses SciPy for a numerical proposal. It bounds every $\log_2 f_j$ from below by truncating the integer mantissa and computing the bit length of an integer power. It then verifies positivity of the shifted tridiagonal matrix by downward-rounded integer $LDL^\dagger$ pivots, squaring each off-diagonal entry exactly. The printed endpoints are therefore certified lower bounds even if the numerical optimizer is imperfect. The explicit two-state ensemble gives the analytical upper endpoint. Run with Python 3, NumPy and SciPy, for example:

*python schur_formation.py 32 128 512 2048 8192*

At orders 32, 512, 8192 and 65536, the verified lower endpoints were 0.36011822, 0.45806263, 0.46806747 and 0.46885668 ebits, respectively. The last interval has width less than 0.000139 ebits.

The reduction to a tridiagonal matrix uses the support and symmetry of this particular state. For ambient dimension $d=\dim A\dim B$, the general level has dimension $\binom{N+d-1}{N}$ before support reduction.

## The orbital search and the one-body witness

In the annealing algorithm take $f(Z)=S(ZZ^\dagger)$. An optimal zero-temperature witness $W$ minorizes this symbol, with equality at the occupied orbitals. The entropy identity $S(\sigma)=\inf_{\tau>0,\ \operatorname{tr}\tau=1}-\operatorname{tr}(\sigma\log_2\tau)$ yields the equivalent feasibility test
$$
 W\preceq(-\log_2\tau)\otimes I_B\quad\text{for every full-rank state }\tau\text{ on }A
$$
for witnesses on the full bipartite space. For witnesses restricted to the physical support, compress both sides there. Equivalence follows by evaluating both sides on each ray and taking the infimum over $\tau$. The entropy identity itself follows from positivity of relative entropy and approximation for singular $\sigma$. At a contact with full-rank $ZZ^\dagger$, the positive operator $(-\log_2 ZZ^\dagger)\otimes I_B-W$ annihilates the occupied orbital (with compression if required). This gives a self-consistent one-body equation to accompany the global Schur lower certificate.

## Sources

1. K. Matsumoto and M. Hayashi, *Universal distortion-free entanglement concentration*. https://arxiv.org/abs/quant-ph/0509140
2. M. Lewin, P. T. Nam and N. Rougerie, *Remarks on the quantum de Finetti theorem for bosonic systems*. https://arxiv.org/abs/1310.2200
3. W. K. Wootters, *Entanglement of Formation of an Arbitrary State of Two Qubits*. https://doi.org/10.1103/PhysRevLett.80.2245
4. G. Tóth, T. Moroder and O. Gühne, *Evaluating Convex Roof Entanglement Measures*. https://doi.org/10.1103/PhysRevLett.114.160501
5. K. M. R. Audenaert and S. L. Braunstein, *On Strong Superadditivity of the Entanglement of Formation*. https://arxiv.org/abs/quant-ph/0303045

The Schur observable uses the yield in [1]. The fixed-marginal bounds above follow from block restriction and [2]. Reference [4] gives the symmetric-copy approach for pure-state polynomial costs, and [5] treats the entropy convex conjugate.
