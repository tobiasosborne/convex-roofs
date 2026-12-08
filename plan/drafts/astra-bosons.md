# The Bose field at fixed one-particle density

Wave 1 plan by astra-bosons. The three starred statements are my choices for independent review. Evidence tags apply to each statement and its argument. [PROVED] means an argument written here, conditional on any explicitly identified literature inputs. All proposed nodes await review.

## The story in one page

[PROVED] (§§1–5) Prepare a qubit by flipping a coin between the north and south poles of the Bloch sphere. Another coin chooses east or west. One particle looks maximally mixed in either experiment. Put two bosons in the chosen orbital before measuring them. Two measurements along the polar axis always agree in the first experiment and agree half the time in the second. A roof asks for the least mean cost compatible with what the one-particle experiment observed. The extra particles let an observable read features of the preparation that one particle misses.

[PROVED] (§§2–5) Each finite sector reads precisely the polynomials of bounded degree in the entries of the pure-state projector. A polynomial cost has a unique operator at each sufficiently large occupation. Its mean on a mixture of condensates is exactly the ensemble cost. Allowing every bosonic state makes the optimisation easier. Two bosons can occupy opposite poles with exactly one at each pole. Their symmetric joint state is pure, and it has no description as a random choice of a single common orbital.

[PROVED] (§§6–9) There is a way back from that larger problem. Estimate an orbital by measuring all but one boson. Decompose the conditional state of the last particle into pure rays. Its average is exactly the prescribed density, even when an eigenvalue is arbitrarily small. The measured direction and the retained orbital have mean squared distance $(r-1)/(N+r-1)$. This gives a limiting energy at the original density for every continuous cost, and an error of order $1/N$ for each fixed polynomial. For a quadratic cost the constant can be sharpened by identifying the part of its two-body operator that no one-body field can change.

[PROVED] (§§10–15) For a bipartite orbital, measuring which permutation sector Alice's particles occupy gives a natural energy in bits. Its mean per particle tends to her reduced entropy in a condensate and its minimum at prescribed one-body density tends to formation. Entanglement cost adds a second index. One orbital is then a whole coding block. Sending its length to infinity with a fixed number of bosons gives zero per use even for Bell pairs. For any pure input we can calculate the per-use rate when occupation grows exponentially with block length. For mixed inputs an explicit exponential occupation suffices to recover the operational cost (§15).

## Chain of statements

**Hypotheses.** H1 uses the dictionary's $V=\operatorname{supp}\rho$, $r=\dim V<\infty$, unit rays and trace-one marginals. H2 assumes $f$ real and continuous. H3, where stated, assumes $f(z)=\langle z;k|K_k|z;k\rangle$, $K_k=K_k^\dagger$. H4, used from §10, assumes $V\subseteq A\otimes B$ with finite local dimensions. Bounds below using $r$ also hold in a fixed larger one-particle space if its dimension is used throughout. The rank-one case has just one allowed ray.

**1. The information in the first particle. [PROVED] Depends on H1–2.** An ensemble fixes exactly the pairings with $y_W(P)=\operatorname{tr}(WP)$ through its first moment. Positivity still couples its other moments. For example, two orthogonal equatorial qubit rays and the two polar rays, with equal weights in each pair, have the same first moment and different second moments, as the polar measurement above shows. Conversely, testing all Hermitian matrix entries recovers the entire first moment. If the ambient space is bigger than $V$, testing its complementary projector shows that every feasible ray lies in $V$ almost surely. For a bosonic state, the expected number of particles outside $V$ is zero by the same test. The nonnegative number operator then forces its support into $\operatorname{Sym}^N V$.

[PROVED] The convex hull of $(P,f(P))$ is compact. In real dimension $s$, any finite convex combination reduces to $s+1$ points by varying affinely dependent weights until one vanishes. The resulting bounded-size parametrisation by points and weights proves compactness, and integrals belong to the hull by approximation. Its lowest point above $\rho$ gives the roof. Adding the upward vertical ray gives its epigraph. At $\rho$ in the relative interior on $V$ a supporting hyperplane at the lower boundary has a nonzero vertical coefficient, since a nonconstant horizontal normal cannot support an interior mean. Normalise that coefficient to obtain
$$
 R_f(\rho)=\max_W\{\operatorname{tr}(W\rho)+e(W)\}.
$$
An ensemble minimises exactly when it is supported on the contacts of an optimal $W$. This follows by integrating $f-y_W-e(W)\ge0$. At most $r^2$ rays are needed by the preceding weight reduction on this supporting plane. In fact, a continuous cost has the same integral for **every** ensemble of this particular $\rho$ if and only if $f=y_W$ on its support for some $W$. Every such ensemble would minimise. Each ray $P$ can occur with positive weight by writing $\rho=sP+(\rho-sP)$ for $0<s<\lambda_{\min}$. The contact criterion forces equality with a single affine function everywhere. The reverse implication is integration.

**2. Which functions Fock space sees. [PROVED] Depends on H1.** On $\operatorname{Sym}^N V$, write $s_N(K)(z)=\langle z;N|K|z;N\rangle$. In the occupation basis indexed by tuples $\alpha$ with $|\alpha|=N$, the coordinates of $|z;N\rangle$ are $\sqrt{N!/\alpha!}\,z^\alpha$, where $\alpha!=\prod_i\alpha_i!$. Thus $s_N$ is a linear bijection from complex matrices onto restrictions of polynomials homogeneous of degree $N$ in each of $z,\bar z$. A polynomial vanishing on the unit sphere vanishes everywhere by homogeneity. Its coefficients then vanish since $z,\bar z$ are an invertible linear change of real coordinates after complexification. Real symbols correspond to Hermitian matrices. Multiplication by $\|z\|^2$ on the polynomial side embeds successive spaces of symbols. The norm on matrices corresponding to $L^2(\nu)$ is $\int |s_N(K)|^2\,d\nu$ under the square root.

[CITED] In dictionary notation the images are $\bigoplus_{\ell=0}^N\mathcal H_\ell$, and their Hilbert-space completion in that norm is $L^2(\nu)=\widehat{\bigoplus}_{\ell\ge0}\mathcal H_\ell$. Each harmonic space adds polynomials with all contractions removed, the projective counterpart of spherical harmonics on a qubit. The matrix integral defining $T_N/D_N$ is the adjoint of $s_N$ in the trace and integral inner products. Thus $s_N T_N$ has the same image as $s_N$, and its positive multipliers are precisely those for $\ell\le N$. The smoothing converges uniformly on continuous functions. Aschieri–Ruba–Solovej, local thesis ch. 4, Prop. 5, (2.16), Prop. 11, (4.4), Cor. 12.

[PROVED] The occupation wave functions themselves can be represented by holomorphic polynomials on $\mathbb C^r$. Map $|\alpha\rangle$ to $w^\alpha/\sqrt{\alpha!}$ and complete with Gaussian weight $\pi^{-r}e^{-\|w\|^2}$. Phase integration and the radial factorial integral make these monomials orthonormal. Creation multiplies by $w_i$ and annihilation differentiates in $w_i$. A central phase has weight $N$ on the $N$-particle vectors and acts trivially on projective functions. This rules out a unitary identification respecting $U(r)$ between these two full spaces. Roofs pair the operator symbols with possibly atomic measures. An $L^2$ equivalence class alone even leaves its value at a single ray unspecified when $r>1$.

**3. The normal-ordered operator. [PROVED] Depends on §2, H3, $1\le k\le N$.** Let $a_i$ lower the occupation of mode $i$ with coefficient $\sqrt{n_i}$ and $a_i^\dagger$ be its adjoint. With $a^\beta=\prod_i a_i^{\beta_i}$ and $(N)_k=N!/(N-k)!$, the dictionary's intensive Hamiltonian is
$$
 H_N=\frac{1}{(N)_k}\sum_{|\alpha|=|\beta|=k}
 \frac{k!\,(K_k)_{\alpha\beta}}{\sqrt{\alpha!\beta!}}\,
 (a^\dagger)^\alpha a^\beta,\qquad
 \frac{\mathrm d\Gamma(W)}{N}=\frac1N\sum_{ij}W_{ij}a_i^\dagger a_j .
$$
Indeed $a^\beta|z;N\rangle=\sqrt{(N)_k}\,z^\beta|z;N-k\rangle$. Both sides of the first formula therefore have the same symbol as the average of $K_k$ over the $k$-subsets, and §2 gives equality. In particular $\operatorname{tr}(H_N\Gamma)=\operatorname{tr}(K_k\Gamma^{(k)})$. The constraints are $\operatorname{tr}(\Gamma a_i^\dagger a_j)/N=\rho_{ji}$. The extensive energy is $NH_N$.

**4. Which bosonic states come from a law. [PROVED] Depends on §§1–2 and the cited finite estimate below.** At level $k$, a bosonic state is a convex combination of $P^{\otimes k}$ precisely when it is fully separable across particles. Another equivalent condition is the existence of symmetric extensions to arbitrarily high occupations. Here separable means a mixture of pure product vectors in the labelled tensor product. A positive mixture supported on the symmetric subspace has each product vector there. Swapping two factors then forces the two rays to agree, by taking a partial trace. Compactness of the hull handles integrals, and every condensate mixture extends by taking more copies of its sampled ray.

[CITED] For the converse use Lewin–Nam–Rougerie, Thm. 2.1, (2.4)–(2.7). The probability $p_\Gamma\nu$ of a level-$N$ state gives a condensate mixture whose $k$-particle marginal is within $4kr/N$ of $\Gamma^{(k)}$ in full trace norm. [PROVED] The finite moment hull is closed, hence an arbitrarily extendible $k$-particle state belongs to it. For an entire compatible sequence, choose a weakly convergent subsequence of those probabilities on compact projective space. Testing continuous matrix entries gives every marginal of the sequence from the same limit. Equality of every marginal fixes integrals of all symbols and thus every continuous function by §2. This gives a unique law for the sequence. For an example of two laws with identical data at one level, take $r>1$ and invariant measure perturbed by $\pm cY$, where $Y$ is a nonzero real harmonic of degree $N+1$ and $0<c<1/\|Y\|_\infty$. The two positive densities have the same level-$N$ lift by orthogonality.

**5. Finite-sector constrained search and equality test. [PROVED] Depends on §§1–4, H3.** At each $N\ge k$, restricting to the condensate mixtures with first marginal $\rho$ gives exactly $R_f(\rho)$, by the two integral identities. Allowing all bosonic states gives $L_N^{\rm pol}\le R_f$ and $L_N^{\rm pol}\le L_{N+1}^{\rm pol}$ by partial trace. For any Hermitian sector energy $H$ one also has
$$
 \min_{\Gamma^{(1)}=\rho}\operatorname{tr}(H\Gamma)
 =\max_W\{\operatorname{tr}(W\rho)+\lambda_{\rm low}(H-\mathrm d\Gamma(W)/N)\},
$$
where $\lambda_{\rm low}$ means lowest eigenvalue. Apply §1's supporting-plane argument to the compact convex image $(\Gamma^{(1)},\operatorname{tr}(H\Gamma))$ of all sector states. Its first projection is the full density-matrix set by condensate mixtures. Minimising an unconstrained Hermitian expectation gives its lowest eigenvalue. For $H_N$ the finite unrestricted answer equals the roof **if and only if** there is a roof-optimal $W$ with $H_N-\mathrm d\Gamma(W)/N\succeq e(W)I$. For necessity use the finite-sector optimal field in the display and $\lambda_{\rm low}\le e(W)$ by condensate trials. Sufficiency follows by taking expectations. Thus the finite gap measures exactly the possible energy gain from correlations between bosons at this density. A state outside the moment hull need not lower a specified energy.

**6. ★ Keeping the last particle restores the mean exactly. [PROVED] Depends on §§2–4 and Chiribella's cited estimate below.** Every state $\Gamma$ on $\operatorname{Sym}^N V$ gives an explicit probability law $\mu\in\mathcal M(\Gamma^{(1)})$ that works at once for all $1\le k<N$. Write $\theta_N=(r-1)/(N+r-1)$. For $N>1$,
$$
 \left\|\Gamma^{(k)}-\Gamma_k[\mu]\right\|_1
 \le \min\left\{2,\ 2k(k-1)\theta_N+
                   \frac{4r k(k-1)}{N-1}\right\}.                 \tag{1}
$$
The right side is zero for $k=1$. The construction also gives a coupling to a measurement outcome $z$ with $\mathbb E\,\operatorname{dist}(P_w,P_z)^2=\theta_N$, where $w$ has law $\mu$.

⟨1⟩1. Sample a pure component $|\Psi\rangle$ of any spectral ensemble of $\Gamma$. On $M=N-1$ particles measure the positive operators $D_M P_z^{\otimes M}\,d\nu(z)$. They integrate to the identity on the symmetric subspace. Indeed, phases kill off-diagonal occupation entries and $\int |z^\alpha|^2 d\nu=(r-1)!\alpha!/(M+r-1)!$ for $|\alpha|=M$, by writing the Gaussian monomial integral of §2 in radial coordinates. The unnormalised remaining vector is $v_z=(I\otimes\langle z;M|)\Psi$. The conditional ray $w$ is that of $v_z$, sampled with density $D_M\|v_z\|^2$. Outcomes with $v_z=0$ carry no weight. Averaging $P_w$ gives precisely $\Gamma^{(1)}$ by the resolution. Averaging $|\langle w,z\rangle|^2$ gives $D_M\int\langle z;N|\Gamma|z;N\rangle d\nu=D_M/D_N=1-\theta_N$. Equivalently, measure the mixed input and take any pure decomposition of the conditional last-particle state. Its weighted projectors give the same conditional first moment, which is all the proof below uses. These statements include $N=1$ upon using the vacuum for $M=0$.

⟨1⟩2. Write $Q=P_z$, $P=P_w$, and expand $(Q+t(P-Q))^{\otimes k}$ at $t=0$ to first order. Its second derivative has $k(k-1)$ terms, each with trace norm at most $\|P-Q\|_1^2$ on $0\le t\le1$, because the other slots are density matrices. Taylor's integral remainder and $\|P-Q\|_1^2=4(1-\operatorname{tr}PQ)$ bound the mean remainder by $2k(k-1)\theta_N$. The averaged constant and linear terms together are $\sum_{i=1}^k J_i-(k-1)A$, where $A=\mathbb E Q^{\otimes k}$ and $J_i$ has $P$ in slot $i$ and $Q$ in the other slots, averaged in the joint law.

⟨1⟩3. [CITED] Chiribella, Thm. 3, (13), bounds the trace-norm change by $2rj/M$ when partial trace from $M$ symmetric particles to $j\le M$ is replaced by this measurement followed by preparation of $j$ copies of its outcome. The bound holds with an arbitrary untouched auxiliary system. This is the meaning of the paper's diamond norm here. [PROVED] Apply it first to $\Gamma^{(M)}$ with $j=k$ to bound $\|A-\Gamma^{(k)}\|_1$. Apply it to the measured $M$ particles with the last particle held aside and $j=k-1$ to bound $\|J_i-\Gamma^{(k)}\|_1$. Linearity gives exactly $J_i$ even after forgetting the sampled spectral label. At $j=0$ the difference is zero. The triangle inequality and ⟨1⟩2 give (1). The universal bound $2$ comes from the two traces. For growing $k$ one can instead use $\|\Gamma^{(k)}-\Gamma_k[\mu]\|_1\le 2rk/(N-1)+2\sqrt{k\theta_N}$. Compare directly with $A$, using $\|P^{\otimes k}-Q^{\otimes k}\|_1=2\sqrt{1-(\operatorname{tr}PQ)^k}\le2\sqrt{k(1-\operatorname{tr}PQ)}$ and Cauchy–Schwarz. QED.

[PROVED] Consequently §§3 and 5 give an explicit $O_{r,k}(1/N)$ upper bound for $R_f-L_N^{\rm pol}$ by multiplying (1) by $\min_{c\in\mathbb R}\|K_k-cI\|_{\rm op}$. At $N=k$ the trivial trace-norm bound $2$ suffices. No eigenvalue of $\rho$ enters. Compactness thus has a constructive counterpart at precisely the target density.

**7. ★ The two-body error only sees double excitations. [PROVED] Depends on §§1, 3, 5, the cited input below and H3 with $k=2$.** For a unit $z$, project $K_2|z;2\rangle$ into $\operatorname{Sym}^2(z^\perp)$, the part where both particles have left $z$. In an orthonormal basis of $z^\perp$ its coefficients form a complex symmetric matrix. Let $t(K_2)$ be the supremum over $z$ of the sum of its singular values (zero for $r=1$). The quantity is basis-independent since a basis change multiplies the coefficient matrix on both sides by unitaries. For $N\ge2$,
$$
 0\le R_f(\rho)-L_N^{\rm pol}(f;\rho)
 \le \frac{t(K_2)}{N-1}
 \le \frac{\sqrt{r-1}}{N-1}\inf_{W=W^\dagger}
 \big\|K_2-\mathrm d\Gamma(W)|_{\operatorname{Sym}^2 V}/2\big\|_{\rm op}.       \tag{2}
$$
[CITED] Jeronimo–Wu–Xu (2026 preprint), Prop. 3.5, (3.16)–(3.21), Fact 3.4, gives the **unconstrained** upper spectral gap between the largest eigenvalue and the largest condensate expectation, with constant $t(K_2)/(N-1)$. In their proof a condensate of maximum overlap with a top eigenvector has zero first variation. Second variation bounds its contraction in two perpendicular directions. The input is the proposition with its projected coefficient norm, before its norm is replaced by the full operator norm.

⟨1⟩1. [PROVED] Apply that proposition to $-(K_2-\mathrm d\Gamma(W)|_2/2)$. The subtracted field sends $z^{\otimes2}$ to $(Wz\otimes z+z\otimes Wz)/2$, which has zero double excitation. The projection and $t$ are unchanged up to sign. By uniqueness of symbols the $N$-sector lift of this pair field is $\mathrm d\Gamma(W)/N$. Therefore the bottom of the adjusted sector Hamiltonian is at least $e(W)-t(K_2)/(N-1)$.

⟨1⟩2. Take a roof-optimal $W$ from §1 and apply §5 to get (2). The sum of the singular values of an $(r-1)$-square matrix is at most $\sqrt{r-1}$ times its Euclidean coefficient norm. Orthogonal projection is contractive, so the latter norm is at most the rightmost operator norm for each $W$. QED.

[PROVED] Equivalently, every attainable two-particle marginal has a condensate mixture **of the same first marginal** within $\sqrt{r-1}/(N-1)$ in full trace norm. Indeed for any Hermitian test of operator norm at most one, (2) for the test and its negative bounds the discrepancy from the corresponding fixed-mean support plane. If a point were outside the compact convex fixed-mean moment set plus the stated trace-norm ball, a separating test of operator norm one would violate that bound. The reverse implication with the coarser operator-norm constant follows by testing the approximating mixture. The sharper $t(K_2)$ bound keeps the observable's structure.

**8. An unrestricted energy strictly below its roof at every occupation. [PROVED] Depends on §§3, 5, 7.** For a qubit let $Z=\operatorname{diag}(1,-1)$, $f=y_Z^2$, $\rho=I/2$. An opposite pair on the equator gives $R_f=0$. Here $K_2=Z\otimes Z$ on the symmetric square, and
$$
 H_N=\frac{\mathrm d\Gamma(Z)^2-NI}{N(N-1)},\qquad
 L_N^{\rm pol}=
 \begin{cases}-1/(N-1),&N\text{ even},\\-1/N,&N\text{ odd}.\end{cases}
$$
Indeed an occupation vector with $j$ lower-mode particles has $\mathrm d\Gamma(Z)=N-2j$. The middle vector for even $N$, or the equal mixture of the adjacent middle vectors for odd $N$, attains the lowest eigenvalue and has first marginal $I/2$. At an equatorial $z$, $Zz\perp z$ so the double excitation has norm one. The upper bound is also one since $\|Z\otimes Z\|=1$ and $r=2$. Thus (2) is attained at every even $N$. The negative value witnesses a particle correlation absent from all preparations which pick a common orbital.

**9. A field for every continuous cost. [PROVED] Depends on §§2, 3, 5–6 and H2.** At fixed density the Toeplitz energies satisfy $L_N^T(f;\rho)\to R_f(\rho)$, uniformly in the target state on any fixed finite one-particle space. Define
$$
 b_N=\theta_N\,\operatorname{osc}f+
 \inf_{0<h\le1}\{m_f(h)+\operatorname{osc}f\,\min(1,\theta_N/h^2)\}.
$$
For $r=1$ use $b_N=\varepsilon_N=0$. Then
$$
          L_N^T(f;\rho)-\varepsilon_N\ \le\ R_f(\rho)\
                 \le\ L_N^T(f;\rho)+b_N .                       \tag{3}
$$
Here $\varepsilon_N$ is the dictionary's modulus average. For a Lipschitz cost one may use $b_N=\operatorname{Lip}(f)\sqrt{\theta_N}+\theta_N\operatorname{osc}f$.

⟨1⟩1. In §6 the law of $z$ is the Husimi law of $\Gamma^{(N-1)}$. If the joint sample is accepted with probability $\operatorname{tr}(P_wP_z)$, its unnormalised $z$-law is $(1-\theta_N)p_\Gamma\nu$, by the same contraction as ⟨1⟩1 of §6. Thus replacing the $z$-law by $p_\Gamma\nu$ changes any mean $f$ by at most $\theta_N\operatorname{osc}f$. The squared distance identity and Markov's inequality give the other term of $b_N$ for replacing $z$ by $w$. Cauchy–Schwarz gives the Lipschitz variant. Since $w$ is exactly feasible, $R_f\le\operatorname{tr}(T_N(f)\Gamma)+b_N$.

⟨1⟩2. Lift an optimal ensemble. Its Toeplitz energy is the ensemble mean of $B_N f$. At fixed $Q$ the smoothing weight is proportional to $(\operatorname{tr}PQ)^N$. Under $\nu$ the overlap is $\operatorname{Beta}(1,r-1)$, since normalising $r$ independent standard complex Gaussians divides the first exponential squared modulus by their sum. The weighted overlap is $\operatorname{Beta}(N+1,r-1)$. This gives the bound $\|B_Nf-f\|_\infty\le\varepsilon_N$. The mean squared distance in this kernel is $(r-1)/(N+r)$, giving $\varepsilon_N\to0$ by splitting at a fixed distance threshold and then shrinking it. The same split proves $b_N\to0$. QED.

[PROVED] There is also a literal ordinary-Fock-space infimum. Take the vacuum energy zero and the $N$-particle block of a number-preserving field to be $N(T_N(f)+b_N I)$. Call the direct sum $\mathbb H_f$, and let $\mathcal N$ be the number operator. Each block has a normal-ordered expression from §3 with $k=N$ and coefficient matrix $T_N(f)+b_NI$. For normal states $\Omega$ (positive trace-one matrices) of positive finite mean particle number,
$$
 R_f(\rho)=\inf\left\{\frac{\langle\mathbb H_f\rangle_\Omega}
                             {\langle\mathcal N\rangle_\Omega}:
 \langle\mathrm d\Gamma(W)\rangle_\Omega
      =\langle\mathcal N\rangle_\Omega\,\operatorname{tr}(W\rho)
       \quad\text{for all Hermitian }W\right\}.                 \tag{4}
$$
Only the diagonal number blocks contribute. If their probabilities are $p_N$, combine the exact ensembles from ⟨1⟩1 with weights $Np_N/\langle\mathcal N\rangle$. Their mean is $\rho$ and their cost is bounded by the energy per particle. Conversely concentrate $\Omega$ in a single large sector and use (3). The energy expectation exists since the intensive blocks are uniformly bounded. The shift in (4) is a choice ensuring an upper bound sector by sector. Different vanishing upper-error bounds give the same infimum. The unshifted, fixed-degree Hamiltonian has the strict finite-sector error in §8.

**10. Why entropy needs increasing occupation. [PROVED] Depends on §§2, 9 and H4.** For $f(P)=S(\operatorname{tr}_B P)$, (3) and (4) apply by continuity of eigenvalues and of $-x\log_2 x$ at zero. No finite sector has this exact condensate symbol on all two-qubit rays. On $z=\sqrt{1-t}|00\rangle+e^{i\phi}\sqrt t|11\rangle$ it would equal $h_2(t)$ for every $\phi$. Averaging a degree-$(N,N)$ polynomial over $\phi$ retains only terms proportional to $t^j(1-t)^{N-j}$. Their sum has finite derivative at zero, whereas $h_2$ has infinite right derivative there. Special subspaces with constant entropy are immediate exceptions to the full-space obstruction.

**11. A measured energy with entropy as its limiting symbol. [CITED] Depends on H4.** Permuting Alice's $N$ slots decomposes her space into blocks $U_\lambda\otimes[\lambda]$, each carrying one kind of permutation action (its label $\lambda$ is a list of nonincreasing row lengths summing to $N$). The second factor has dimension $f^\lambda$. Two slots have the familiar symmetric and antisymmetric sectors. For a condensate the corresponding Bob label agrees, and in the two permutation factors the conditional state is maximally entangled of Schmidt rank $f^\lambda$. Thus the measured sector yields $\log_2 f^\lambda$ bits of entanglement. Matsumoto–Hayashi, (1)–(2), Lemma 1. This is the dictionary's $C_N$ before division by $N$.

[PROVED] Put $h_N(P)=\langle z;N|M_N|z;N\rangle$. Uniformly over rays,
$$
 0\le S(\sigma)-h_N(P)\le\delta_N^S,\qquad
 \delta_N^S=\frac1N\log_2\sum_\lambda\dim U_\lambda\longrightarrow0
 \quad(d_A\ \text{fixed}).
$$
Indeed $\sigma^{\otimes N}$ commutes with permutations, so its blocks are $p_\lambda\tau_\lambda\otimes I_{[\lambda]}/f^\lambda$. This form follows because an operator between inequivalent irreducible actions that intertwines them is zero, and one commuting with an irreducible action is scalar (its Hermitian parts' eigenspaces are invariant). Taking block entropies leaves
$NS(\sigma)-Nh_N=H(p)+\sum p_\lambda S(\tau_\lambda)$, the entropy of $\bigoplus p_\lambda\tau_\lambda$. It lies between zero and the log dimension of that direct sum. To see the growth bound without a table of dimensions, the matrices commuting with permutations form $\bigoplus_\lambda\operatorname{End}(U_\lambda)\otimes I$. They are also the tensors in $\operatorname{End}(A)^{\otimes N}$ invariant under permuting the $N$ slots. Symmetrised words in the $d_A^2$ matrix units are a basis indexed by occupancies, giving
$$
  \sum_\lambda(\dim U_\lambda)^2=\binom{N+d_A^2-1}{N}.          \tag{5}
$$
The right side is polynomial at fixed $d_A$, and $\sum\dim U_\lambda\le\sum(\dim U_\lambda)^2$. This proves the asserted limit.

**12. The Schur energy at fixed one-body density. [PROVED] Depends on §§4–6, 11.** For all $N$, $0\le L_N^S(\rho)\le E_F(\rho)$, and $L_N^S(\rho)\to E_F(\rho)$. For the upper bound use the condensate mixture of an optimal entropy ensemble and §11.

⟨1⟩1. On Alice's slots split into blocks of sizes $k,l$. The permutation labels of the blocks can be measured jointly with the full label because their projectors commute. Indeed, the full label projector is central in the algebra of all permutations. On a joint component the full permutation representation $[\lambda]$ restricted to the two subgroups contains $[\mu]\otimes[\kappa]$. Its dimension is therefore at least $f^\mu f^\kappa$. Taking logarithms proves $C_{k+l}\succeq C_k\otimes I+I\otimes C_l$ as a quadratic-form inequality, first on Alice's full labelled space and hence in expectations on the bosonic space, with Bob's identity understood.

⟨1⟩2. Split $N$ into $q=\lfloor N/k\rfloor$ blocks of fixed size $k$ and a remainder. A feasible $\Gamma$ has the same marginal on each block and the remainder cost is nonnegative. Hence $\operatorname{tr}(M_N\Gamma)\ge(qk/N)\operatorname{tr}(M_k\Gamma^{(k)})$. By (1), the latter trace can be replaced, at vanishing error as $N\to\infty$ for fixed $k$, by $\int h_k\,d\mu$ for an ensemble of the required mean. The operator norm is at most $\log_2 d_A$ since $f^\lambda\le d_A^k$ on occurring blocks. By §11 that integral is at least $E_F-\delta_k^S$. Take the lower limit in $N$, then $k\to\infty$. This argument allows the measured operator's interaction order to increase. QED.

[PROVED] A counterexample shows why the block inequality matters. At even occupation $N=2j$ in two modes, take the negative projector onto the middle occupation vector $|j,j\rangle$. Its symbol has absolute value $\binom{2j}{j}[t(1-t)]^j$ with $t=|z_1|^2$, bounded by $\binom{2j}{j}4^{-j}=\prod_{i=1}^j(1-1/(2i))\to0$, since $\sum_i 1/i$ diverges. At mean $I/2$ its minimum is $-1$ for every even $N$, attained by that middle vector. Uniform convergence of condensate symbols alone therefore does not imply convergence of unrestricted energies.

**13. Entanglement cost and collective orbitals. [CITED] Depends on H4.** Hayden–Horodecki–Terhal, Thm. 1, (6)–(8), identify the operational cost in ebits under local operations and classical communication with $\lim_{m\to\infty}E_F(\rho^{\otimes m})/m$. [PROVED] With $m=n_{\rm uses}$, §12 gives
$$
 E_C(\rho)=\lim_{m\to\infty}\frac1m\lim_{N\to\infty}L_N^S(\rho^{\otimes m}).       \tag{6}
$$
Each boson now has one-particle space $V^{\otimes m}$, with Alice's local space $A^{\otimes m}$ and Bob's $B^{\otimes m}$. Independent draws from optimal single-use ensembles achieve $m E_F(\rho)$ since entropy is additive on product rays. More generally, any ensemble consisting only of products across uses costs at least $m E_F(\rho)$ because the projected law on each use decomposes $\rho$, and the pure product entropies sum. Thus a strict improvement for a tensor power requires orbitals entangled across uses in its decomposition. The bosonic symmetry is across the $N$ **blocks**. It imposes no symmetry within one block. The ordinary mixed input $\rho^{\otimes2}$ has swap expectation $\operatorname{tr}\rho^2$, whereas $\Gamma_2[\mu]$ has swap expectation one.

**14. ★ The limits fail to commute, with an exact threshold for pure blocks. [PROVED] Depends on §§11–13.** For every bipartite $\rho$ and each fixed $N$,
$$
 \lim_{m\to\infty}L_N^S(\rho^{\otimes m})/m=0.
$$
For a pure bipartite orbital $P$ of reduced entropy $S$, and $N=N(m)$ satisfying $\log_2 N/m\to a\in[0,\infty]$, the more precise answer is
$$
 \lim_{m\to\infty} L_{N(m)}^S(P^{\otimes m})/m=\min(S,a/2).                  \tag{7}
$$
In particular a fixed positive cost and a subexponential occupation cannot yield the cost in (6). For Bell pairs, the rate in (6) is one and (7) locates the crossover at $\log_2 N\sim 2m$.

⟨1⟩1. Each irreducible permutation representation has $(f^\lambda)^2\le N!$. For an elementary proof, average $|j\rangle\langle l|$ over all $N!$ group elements in an irreducible unitary representation of dimension $u$. Its average commutes with the representation and hence equals $\delta_{jl}I/u$. Taking matrix entries says that its $u^2$ matrix-coefficient functions are mutually orthogonal nonzero vectors in $\mathbb C^{N!}$. Therefore the total bits in one label obey $\log_2 f^\lambda\le\tfrac12\log_2(N!)$. This bound is independent of the dimension of an orbital. Nonnegativity proves the reversed limit. More generally $L_N^S/m\le\log_2 N/(2m)$ using $N!\le N^N$.

⟨1⟩2. The block of $m$ pure Bell pairs $\Phi^{\otimes m}$ has pure one-body density, so its only bosonic state is the condensate by §1. Write $q=2^m$. Its entropy per orbital is $m$ and the loss per orbital is bounded by $N^{-1}\log_2\sum_\lambda\dim U_\lambda$ by §11. There are at most $2^{N-1}$ diagrams, since even ordered compositions of $N$ correspond to choices of cuts at $N-1$ positions. Cauchy–Schwarz and (5), now with $d_A=q$, bound the loss by
$$
 \frac{1}{2N}\log_2\!\left(2^{N-1}\binom{N+q^2-1}{N}\right)
 \le \tfrac12\log_2\!\left(2e(1+q^2/N)\right).
$$
The binomial inequality follows from $\ln N!\ge\int_1^N\ln x\,dx\ge N\ln N-N$. Hence
$$
 \min\{m,\tfrac12\log_2N\}-\tfrac12\log_2(4e)
 \le L_N^S(\Phi^{\otimes m})\le\min\{m,\tfrac12\log_2N\}.
$$
For the lower bound use $1+q^2/N\le2\max(1,q^2/N)$. Dividing by $m$ gives (7) for Bell pairs, with an absolute per-use error at most $\log_2(4e)/(2m)$ in this case.

⟨1⟩3. For an arbitrary pure input the only feasible state is again its condensate. On Alice the state of one orbital is $\sigma^{\otimes m}$. Fix $\epsilon>0$. Retain its eigenvectors whose eigenvalues lie between $2^{-m(S+\epsilon)}$ and $2^{-m(S-\epsilon)}$. To see that their total weight $p_m$ tends to one, sample an eigenvalue of $\sigma$ with its own weight. Its negative log has mean $S$ and finite variance, so Chebyshev's inequality applies to $m$ independent draws. The retained space has dimension at most $q_m=2^{m(S+\epsilon)}$. Its normalised state $\sigma_g$ has entropy at least $m(S-\epsilon)+\log_2 p_m$, by its maximum eigenvalue.

⟨1⟩4. Expand Alice's $N$-orbital product as a mixture over the retained/discarded choices, with $J$ retained slots. Conditional on the set, these $J$ slots have state $\sigma_g^{\otimes J}$. The full-space inequality in §12 bounds the sector yield below by their yield, since the discarded slots have nonnegative yield. Restricting permutations to tensors in the retained one-particle subspace gives exactly its own sector projectors (the invariant subspace and its orthogonal complement reduce the permutations). Apply the loss estimate of ⟨1⟩2 to $\sigma_g$ with its dimension bounded by $q_m$ and occupation $J$. Its proof used only the entropy deficit in §11. On $J\ge N/2$ the yield per retained slot is at least
$$
 m(S-\epsilon)+\log_2 p_m-\tfrac12\log_2\bigl(2e(1+2q_m^2/N)\bigr).
$$
The expectation of $(J/N)\mathbf 1_{J\ge N/2}$ tends to one since $\mathbb E[(N-J)/N]=1-p_m\to0$. Dropping the other, nonnegative contributions gives a lower limit per use of at least $S-\epsilon-\max(0,S+\epsilon-a/2)$. Send $\epsilon$ to zero. The upper bound $\min(S,a/2)$ follows from §§11 and 14⟨1⟩1. QED.

**15. A single diagonal limit sufficient for mixed inputs. [PROVED] Depends on §§6, 11–14.** For a fixed finite-dimensional bipartite state, any occupations with
$$
 \liminf_{m\to\infty}\frac{\log_2 N(m)}m\ \ge\ \log_2 r+2\log_2 d_A
$$
give $L_{N(m)}^S(\rho^{\otimes m})/m\to E_C(\rho)$. For example take $N(m)=m^2 r^m d_A^{2m}$. Either party can be chosen as Alice since the condensate distributions of their permutation labels agree by §11, and uniqueness of symbols gives the same operator on the symmetric subspace. This sufficient condition and §14's ceiling leave a gap for general mixed states.

⟨1⟩1. If $d_A=1$ all quantities vanish. Otherwise put $k=\lfloor\min(d_A^{2m},N/(m^2r^m))\rfloor$. Eventually $1\le k<N$, $\log_2 k/m\to2\log_2 d_A$, and $kr^m/N\le m^{-2}$. The growing-$k$ estimate in §6 at one-particle dimension $r^m$ then gives a trace-norm error tending to zero, uniformly in the optimizing state. This is strong enough because $\|M_k\|_{\rm op}/m\le\log_2 d_A$.

⟨1⟩2. The entropy-symbol deficit per use at level $k$ is at most $(2m)^{-1}\log_2(2e(1+d_A^{2m}/k))\to0$ by (5) and the counting bound in §14. Repeat the block inequality in §12 with this $k=k(m)$. The discarded fraction is less than $k/N\le m^{-2}$. Therefore the difference between $L_N^S(\rho^{\otimes m})/m$ and $E_F(\rho^{\otimes m})/m$ tends to zero. Now apply §13. QED.

## Bridges and algorithms

- **[PROVED] Probability and geometry, §§1–3.** A one-body field travels from projective functions to number-conserving observables by $y_W\mapsto\mathrm d\Gamma(W)/N$. Their commutator is $[\mathrm d\Gamma(A)/N,\mathrm d\Gamma(B)/N]=\mathrm d\Gamma([A,B])/N^2$, since different tensor slots commute. Its condensate expectation multiplied by $N/i$ is $y_{[A,B]/i}$. The same expression generates the infinitesimal unitary action on a ray, since differentiating the expectation of $A$ along $e^{-itB}z$ gives $y_{[A,B]/i}$. The one-body constraint and the effective $1/N$ in the classical limit thus arise from the same fields.
- **[PROVED] Polynomial positivity and optimisation, §§3, 5, 7.** For a proposed $W$ and $c$, the test $H_N-\mathrm d\Gamma(W)/N-cI\succeq0$ proves $f-y_W\ge c$. Its matrix in the occupation basis is the coefficient matrix of the homogeneous residual at level $N$, conjugated by the positive monomial normalisations of §2. Maximising $\operatorname{tr}(W\rho)+c$ under the matrix test gives exactly the unrestricted lower energy by §5. For $k=2$, (2) bounds the distance from that optimum to the roof. Subtracting any explicit affine field from $K_2$ gives a computable upper bound for $t(K_2)$. At higher fixed degree use (1). Matrix dimension is $D_N$, which must also be accounted for when $r$ grows.
- **[PROVED] Recovering an upper ensemble, §§6, 9.** The conditional law of the retained particle is a feasible preparation for any trial $\Gamma$ having exactly the specified one-body density. For a polynomial and an exact finite pure-state measurement one can avoid an angular integral by representing the invariant moment of order $N$ by a finite weighted sum of $P_z^{\otimes N}$ using §1's compact-hull argument. Its lower moments reproduce the resolution on $N-1$ slots, so the resulting finite conditional ensemble has the same exact first moment and the same squared-distance identity. Higher moments of this discretised output need their own error check. For continuous costs, (3) gives error enclosures for the *mathematical* level optimum. The dictionary reserves “certified interval” for an independently checked lower witness and an explicit exact-barycentre ensemble cost. Both require checks beyond a floating-point semidefinite solve.
- **[PROVED] Metrology.** In $\Gamma_N[\mu]$ the outcomes of a one-body observable $A$ are independent conditional on the common ray. The conditional variance formula yields $\operatorname{Var}_{\Gamma_N[\mu]}(\mathrm d\Gamma(A)/N)=\operatorname{Var}_\mu(y_A)+N^{-1}\int\operatorname{Var}_P(A)\,d\mu$. The second term before division by $N$ equals $\operatorname{tr}(K_A\Gamma_2[\mu])$ by expansion of the dictionary's square. [CITED] Yu, (1), (4), (8)–(12), identifies its minimum with $F_Q(\rho,A)/4$ via an explicit attaining ensemble. For two-qubit entropy Wootters, (7)–(10) and the construction after (15), instead obtains an ensemble of equal concurrence. [PROVED] The common variational mechanism is that a lower bound is attained by a feasible ensemble. Particle number alone cannot account for both closed formulas, as §10 excludes any finite entropy symbol on the full two-qubit space.

**[NUMERICS] Cross-checks.** The [script](../scratch/astra-bosons/check.py) and [output](../scratch/astra-bosons/check-output.txt) use Python 3.12 under the prescribed command recorded in the script. Three complex Gaussian qubit occupation vectors at $N=4,12,32$ used NumPy seed 260812, in that order. Integration used Gauss–Legendre latitude and uniform phase, at $80\times192$ and $160\times384$ points. The larger-grid trace-norm first-marginal errors were below $8\cdot10^{-15}$. Squared-distance errors against $1/(N+1)$ passed $10^{-10}$. The two-particle discrepancies were $0.17261037,0.02840848,0.00610252$, with maximum grid change $8.8\cdot10^{-8}$ against a $10^{-5}$ cutoff. For the Bell test we enumerated diagrams at $N=2,8,24$ and $m=1,4,8$, counted standard tableaux recursively and used the dimension product for multiplicities. Total multiplicities matched $(2^m)^N$ as integers. Floating yields passed the bounds in §14 to $10^{-10}$. For $N=24,m=8$ the yield was $1.47457266$ bits per boson. The Schur test is deterministic. These checks test normalisations and finite-size inequalities.

## What is already known

- **[CITED] Finite polynomial search.** Tóth–Moroder–Gühne, Observation 1 and (6)–(10), already give the symmetric fully separable search. Lewin–Nam–Rougerie, Thms. 2.1–2.2, (2.4)–(2.9), give quantitative approximation using a Husimi law whose barycentre is $(N\rho+I)/(N+r)$. Chiribella's Thm. 3, (13), permits a spectator particle. **[PROVED]** In §6 we use the *conditional state of that particle* as the ensemble output. This enforces the original moment exactly. The second-order tensor expansion converts the mean squared displacement into an order-$1/N$ bound for every fixed polynomial. [Chiribella](https://arxiv.org/abs/1010.1875)
- **[CITED] The sharp two-body estimate.** Jeronimo–Wu–Xu, Prop. 3.5, (3.16)–(3.21), already isolate the coupling to two perpendicular excitations for an unconstrained spectral estimate. **[PROVED]** §7 observes that the projected coupling is invariant under every one-body multiplier. Duality transfers the very same constant to an *exactly prescribed* density, including small support eigenvalues. The paper's Thm. 3.1 compares marginal sets without prescribing their first moment. The equator example is already in the first project survey. Its saturation of the fixed-mean bound follows in §8. [Jeronimo–Wu–Xu](https://arxiv.org/abs/2608.02590)
- **[CITED] Entropy and the order of limits.** Matsumoto–Hayashi, Lemma 1 and (3), identify the attainable pure-sector yield. Hayden–Horodecki–Terhal, Thm. 1, (7), regularise formation over coding uses. **[PROVED]** §14 compares the growing local dimension of a block with the multiplicities of $S_N$ and gives the zero reversed limit and the exponential-occupation crossover for every pure input. The Bell estimate has an absolute additive constant in bits per boson. The explicit diagonal in §15 suffices for arbitrary mixed inputs. The second project survey proposes a sharper fixed-dimension Schur error by a different argument (its §10.1, “Comparing the entropy symbol with the Schur observable”). That unreviewed estimate is not an input here. I make no priority claim for the crossover or the constrained estimates. [Matsumoto–Hayashi](https://arxiv.org/abs/quant-ph/0509140) · [Hayden–Horodecki–Terhal](https://arxiv.org/abs/quant-ph/0008134)

**Fetched literature.** Each local copy includes the PDF and extracted text. The papers are [Chiribella, arXiv:1010.1875v4](../../refs/chiribella-2010-estimation-cloning-1010.1875/paper.pdf) ([text](../../refs/chiribella-2010-estimation-cloning-1010.1875/paper.txt)), and [Jeronimo–Wu–Xu, arXiv:2608.02590v1](../../refs/jeronimo-2026-argmax-definetti-2608.02590/paper.pdf) ([text](../../refs/jeronimo-2026-argmax-definetti-2608.02590/paper.txt)).

## Top risks and what I would do first

1. **[PROVED] (§§6–8)** The sharp quadratic fixed-mean bound uses the *projected* estimate in (3.17) of the 2026 preprint. The coarser operator-norm estimate in (3.18) applied directly to a fitted field loses the cancellation. Review that transfer first against both signs of the energy, then test an independent implementation on the even and odd qubit sectors.
2. **[PROVED] (§§6, 9)** The law of the measurement direction and the law of the remaining ray can have different means. Test the latter on nearly rank-deficient three-mode states and independently verify the finite evaluation weights before treating any numerical output as an upper ensemble. **[GUESS]** The factor growing quadratically in $k$ in (1) can be improved for the exact-mean problem. The optimal dependence on $k$ remains open here.
3. **[PROVED] (§§13–14)** Fixed $N$ erases every positive per-use rate in the reversed limit. **[GUESS]** For mixed inputs the minimal sufficient exponential growth could depend on more than $E_C$. §§14–15 give a necessary ceiling and a generally different sufficient threshold. I would test these on a mixture with a local classical label that identifies one of two pure states.

### Dictionary proposals

I propose $a_i,a_i^\dagger$ for the mode operators, $\mathcal N$ for total particle number, $s_N$ for the condensate symbol and $\theta_N=(r-1)/(N+r-1)$ for the exact squared-distance mean in §6. The observable-dependent double-excitation quantity $t(K_2)$ in §7 and the nonunique upper shift $b_N$ and shifted Fock field $\mathbb H_f$ in §9 can stay local to their nodes. Keep $N$, harmonic degree $\ell$ and $m=n_{\rm uses}$ distinct, including when a block itself is an orbital.
