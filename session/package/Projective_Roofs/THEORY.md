# Convex roofs on complex projective space

## The optimization problem

Let $\rho$ be a density matrix of rank $r$. Every ray in a positive-weight decomposition of $\rho$ belongs to its support, by taking the trace against the complementary projection. Work on this support with its physical inner product. Write $X=\mathbb {CP}^{r-1}$, $P=|\psi\rangle\langle\psi|$ for a unit vector, and $\nu$ for invariant probability measure. The metric below is $d(P,Q)=\tfrac12\|P-Q\|_1=\sqrt{1-\operatorname{tr}PQ}$. For a real continuous $f$ define
$$
R_f(\rho)=\min_{\mu\geq0,\ \int P\,d\mu=\rho}\int f\,d\mu .
$$
The trace imposes normalization. Compactness of probability measures and continuity give attainment. The convex function $R_f$ admits a supporting affine functional at $\rho$ since $\rho$ lies in the relative interior of its support face. Its constant can be absorbed into the identity. Consequently
$$
R_f(\rho)=\max_{W=W^\dagger}\left\{\operatorname{tr}\rho W+\min_{P\in X}\big(f(P)-\operatorname{tr}WP\big)\right\}.
$$
Indeed, the right side is a lower bound for each $W$. A supporting functional of the roof gives equality since the roof agrees with $f$ on extreme points. Every minimizing measure is supported on the contact set of every optimal supporting witness. Conversely, every measure of mean $\rho$ supported there attains the roof. Carathéodory applied to this contact set in trace-one Hermitians gives an optimizer with at most $r^2$ atoms. Uniqueness of the optimizing measure is an additional condition. Throughout, adding $\operatorname{tr}AP$ to the cost adds exactly $\operatorname{tr}A\rho$ to its roof.

## Which harmonic coefficients matter?

Let $\mathcal H_\ell$ denote traceless bihomogeneous projective harmonics of bidegree $(\ell,\ell)$ restricted to the unit sphere. Polynomial functions of bidegree $(m,m)$ restrict to $\bigoplus_{\ell=0}^m\mathcal H_\ell$. This follows by successively subtracting traces, equivalently by the decomposition of a bihomogeneous polynomial into harmonic components times powers of $\|z\|^2$. The real dimension of the real-valued sector at level $\ell$ is $D_\ell^2-D_{\ell-1}^2$, where $D_\ell=\binom{r+\ell-1}{\ell}$ and $D_{-1}=0$. Polynomials are uniformly dense by Stone–Weierstrass. Plain partial harmonic sums of a general continuous function need not give a certified uniform approximation.

Normalization and barycentre prescribe precisely $\mathcal H_0$ and $\mathcal H_1$ moments. Choose traceless Hermitians $T_a$, $a=1,\ldots,r^2-1$. Then these moments are the integrals of $y_a(P)=\operatorname{tr}T_aP$, fixed to $\operatorname{tr}T_a\rho$. All higher moments are variables constrained by positivity of the measure. Even for a band-limited cost an optimal measure can have arbitrarily high harmonics. A truncation must enforce positivity in some way.

## A hierarchy of positive densities with an explicit error certificate

For $m\geq1$ let $D_m=\dim\operatorname{Sym}^m\mathbb C^r$. A state $\Gamma$ on this symmetric space defines the following probability density and cost operator:
$$
p_\Gamma(P)=D_m\operatorname{tr}(\Gamma P^{\otimes m}),\qquad
T_m(f)=D_m\int_X f(P)P^{\otimes m}\,d\nu(P).
$$
The cost of this density is exactly $\operatorname{tr}\Gamma T_m(f)$. Write $\Gamma^{(1)}$ for its trace-one one-particle marginal. The identities needed are
$$
D_m\int_X P^{\otimes m}d\nu=\Pi_{\mathrm{sym}}^{(m)},\qquad
\int_X P\,p_\Gamma(P)d\nu(P)=\frac{m\Gamma^{(1)}+I}{m+r}.
$$
For the first identity use unitary invariance, irreducibility on the symmetric power and the trace. To see the second, first take $\Gamma=Q^{\otimes m}$. In coordinates with $Q=|1\rangle\langle1|$, $x=\operatorname{tr}(PQ)$ has Haar law $\mathrm{Beta}(1,r-1)$ for $r>1$. After reweighting by $D_m x^m$ its law is $\mathrm{Beta}(m+1,r-1)$ and its mean is $(m+1)/(m+r)$. Invariance in $Q^\perp$ determines the entire barycentre. The operators $Q^{\otimes m}$ span the Hermitians on the symmetric power because the coefficients of a bihomogeneous polynomial with identically zero diagonal symbol all vanish. Linearity proves the identity. At $r=1$ the roof is just a point evaluation.

Define the Berezin transform $B_mf(Q)=\langle Q^{\otimes m},T_m(f)\rangle_{\mathrm{HS}}$. The coherent kernel $D_m(\operatorname{tr}PQ)^m$ is positive and normalized. It acts diagonally on $\mathcal H_\ell$, with multiplier
$$
b_{m,\ell}=\frac{m!(m+r-1)!}{(m-\ell)!(m+r-1+\ell)!}\quad(0\leq\ell\leq m),
\qquad b_{m,\ell}=0\quad(\ell>m).
$$
This is the projective Berezin-transform formula, e.g. Tommaso Aschieri, *Sharp Quantization with Symmetry*, equation (2.58), linked below. For fixed $\ell$, $\log b_{m,\ell}=-\ell(\ell+r-1)/m+O(m^{-2})$. Thus increasing $m$ removes angular smoothing on a scale $m^{-1/2}$ in fixed dimension. The kernel law above gives $\mathbb E[d^2]=(r-1)/(m+r)$.

Let $\delta_m$ bound $\|B_m f-f\|_\infty$. Any one of the following bounds suffices.

* A trace-distance Lipschitz constant $L$ gives $\delta_m=L\sqrt{(r-1)/(m+r)}$ by Cauchy–Schwarz.
* A modulus of continuity $\omega$ and $0<h<1$ give $\delta_m\leq\omega(h)+\mathrm{osc}(f)(r-1)/((m+r)h^2)$ by splitting the integral and applying Markov's inequality. For example $h=m^{-1/4}$ for $m>1$ yields convergence.
* For a finite harmonic expansion, $\delta_m\leq\sum_{\ell\geq1}(1-b_{m,\ell})\|f_\ell\|_\infty$, which is $O(1/m)$ at a fixed cutoff. Removing a known affine component from $f$ before performing the hierarchy can tighten this bound. A certified uniform approximation error $e$ for an input cost increases each endpoint's uncertainty by at most $e$, since $|R_f-R_g|\leq\|f-g\|_\infty$.

**Theorem.** Let $\lambda=\lambda_{\min}(\rho)>0$ on its support, set $\eta_m=(\lambda^{-1}-r)/m$, and take $m\ge1$ with $\eta_m\le1$. Put
$$
\gamma_m=\frac{(m+r)\rho-I}{m},\qquad
U_m=\min_{\Gamma\succeq0,\ \Gamma^{(1)}=\gamma_m}\operatorname{tr}\Gamma T_m(f).
$$
The trace constraint is automatic. Then
$$
U_m-\delta_m-\eta_m\,\mathrm{osc}(f)\ \leq\ R_f(\rho)\ \leq\ U_m .
$$

**Proof.**

1. For $\eta_m>0$ the difference $\gamma_m-(1-\eta_m)\rho=(\rho/\lambda-I)/m$ is positive with trace $\eta_m$. Write $\gamma_m=(1-\eta_m)\rho+\eta_m\sigma$. When $\eta_m=0$, $\rho=I/r$ and $\gamma_m=\rho$. Every state admits a symmetric extension via an ensemble of tensor powers. The level is feasible.
2. Every feasible $\Gamma$ gives a probability density of barycentre $\rho$ by the one-body identity. Its cost is at least $R_f(\rho)$. This proves the upper endpoint.
3. Lift an optimal ensemble for $\gamma_m$ by $Q\mapsto Q^{\otimes m}$. Its SDP cost is the ensemble average of $B_m f$, at most $R_f(\gamma_m)+\delta_m$. Convexity and the representation in step 1 give $R_f(\gamma_m)\leq R_f(\rho)+\eta_m\,\mathrm{osc}(f)$. Combining the bounds proves the theorem.

For computed level bounds $l_m\le U_m\le u_m$ the returned interval is $[l_m-\delta_m-\eta_m\,\mathrm{osc}(f),u_m]$. The level dual maximises $\operatorname{tr}W\gamma_m$ with $T_m(f)-(\Gamma\mapsto\Gamma^{(1)})^*(W)\succeq0$. The adjoint in the normalized occupation basis is the restriction of $\sum_i W_i/m$ to the symmetric subspace. An upper certificate is a feasible $\Gamma$. For strict $\eta_m<1$, $\gamma_m$ is positive definite, and admits a strictly positive extension by mixing a sufficiently small maximally mixed symmetric state with a coherent extension of the remaining positive marginal. Finite-dimensional SDP strong duality applies. For rational polynomial costs the matrices can be supplied exactly in unnormalised coordinates, as in husimi.py. For oracle costs, coefficient or quadrature errors in $T_m(f)$ must be enclosed in operator norm. A uniform cost error gives an operator error of at most the same size, by positivity and $T_m(1)=I$. The grid method below also works directly with point evaluations.

For fixed $r$, the matrix size $D_m$ is polynomial in $m$ of degree $r-1$. At $r=3$ it is $(m+1)(m+2)/2$. Near the boundary, $\eta_m$ can require large $m$ even after exact support reduction. A generic time bound in a chosen arithmetic model requires a representation of $f$, a certified coefficient routine, and the precision and conditioning of the finite solve.

**An exact example of narrowing peaks.** For a qubit take $\rho=I/2$ and $f(P)=\mathrm{Var}_P Z=4x(1-x)$, $x=|\psi_0|^2$. $T_m(f)$ is diagonal in the occupation basis. At occupation $k$, the weighting of $x$ is $\mathrm{Beta}(k+1,m-k+1)$, giving the eigenvalue $4(k+1)(m-k+1)/((m+2)(m+3))$. The minimum is attained at either endpoint, whose equal mixture has the required marginal. Its density and value are
$$
p_m(x)=\frac{m+1}{2}\big[x^m+(1-x)^m\big],\qquad U_m=\frac{4(m+1)}{(m+2)(m+3)} .
$$
On the Bloch sphere $f=\frac23(1-P_2(2x-1))$ with $P_2(t)=(3t^2-1)/2$. Therefore $\delta_m=\frac23(1-b_{m,2})=U_m$. The certified roof interval is $[0,U_m]$. The density converges weakly to half the point mass at each pole. husimi.py verifies exact primal and dual certificates.

## Entropic annealing and the dual potential

A complementary construction gives the law of the peaks before taking zero temperature. At $\tau>0$ add $\tau D(\mu\|\nu)$ to the cost and denote its minimum at fixed barycentre by $R_\tau$. The dual is
$$
\max_W\ \operatorname{tr}\rho W-\tau\log\int_X
   \exp[(\operatorname{tr}WP-f(P))/\tau]\,d\nu(P).
$$
For a fixed $W$ the normalized exponential $p_W$ uniquely minimizes the Lagrangian, by the nonnegativity of $D(\mu\|p_W\nu)$. The dual gradient in a direction $A$ is $\operatorname{tr}A(\rho-\int Pp_W\,d\nu)$ and the Hessian is minus the covariance of the linear observables divided by $\tau$. At finite $W$ the density is strictly positive, so this Hessian is strictly negative on traceless Hermitians. A maximizer exists there. In detail, the unit sphere of traceless directions $A$ is compact and $\lambda_{\max}(A)-\operatorname{tr}A\rho$ has a positive minimum on it. A fixed small cap about a maximum ray gives a uniform lower bound on the log-integral along $tA$ of the form $t(\operatorname{tr}A\rho+c)/\tau-O(1)$ for a uniform $c>0$. Thus the objective tends to minus infinity at infinity. Setting its gradient to zero gives the unique feasible Gibbs minimizer $p_\tau$ and proves dual equality.

There is an exact simplification in the harmonic basis:
$$
\Pi_\ell\log p_\tau=-\Pi_\ell f/\tau\qquad(\ell\ge2).
$$
Only $r^2-1$ nonconstant log-density coefficients need to be fitted. The normalizer sets the constant. The density itself may need many harmonics and computing its low moments can still be expensive.

**A quantitative zero-temperature bound.** Let $q=r\lambda_{\min}(\rho)$, $0<h^2<q$, $\eta=h^2(1-q)/(q(1-h^2))$. Then
$$
0\le R_\tau-R_f(\rho)\le
\omega_f(h)+\eta\,\mathrm{osc}(f)+2(r-1)\tau\log(1/h).
$$
To prove it, a Haar cap of radius $h$ has volume $h^{2(r-1)}$ by the beta distribution above. Its mean at centre $P$ is $(1-h^2)P+h^2I/r$, by conditional mean infidelity $(r-1)h^2/r$ and invariance. Put $\rho^-=(\rho-h^2 I/r)/(1-h^2)$. It is a state with $\rho^-\succeq(1-\eta)\rho$, so $R_f(\rho^-)\le R_f(\rho)+\eta\,\mathrm{osc}(f)$. Smear each atom of an optimizer for $\rho^-$ uniformly on its cap. The resulting density has mean $\rho$, its expected cost changes by at most $\omega_f(h)$, and its maximum is at most the reciprocal cap volume. The last bound controls its relative entropy. Relative entropy is nonnegative, giving the other endpoint. Choosing $h\to0$ with $\tau\log(1/h)\to0$ proves convergence. Since $\int f p_\tau\,d\nu\le R_\tau$, compactness and continuity then imply every weak cluster point is an optimal measure. The same compactness argument applies to optimizers of the positive-density SDP hierarchy. A unique atomic optimizer implies convergence to that weighted sum of deltas. For affine $f$ and $\rho=I/r$, entropy selects the uniform density for every temperature.

**Four peaks on $\mathbb{CP}^2$.** At $\rho=I/3$ take $f([z])=\sum_{i<j}|z_i^2-z_j^2|^2$ on the unit sphere. Coordinate sign flips and permutations leave this cost invariant. They force the mean of $\exp(-f/\tau)/Z_\tau$ to be $I/3$ at every temperature: sign flips kill the off-diagonals and permutations equalize the diagonals. Thus $W_\tau=0$ in the traceless gauge. The zero rays are exactly $(1,s,t)/\sqrt3$ with $s,t=\pm1$; the four equal weights give mean $I/3$. Conversely the marginal forces the means of $s,t,st$ to vanish, so these four weights are unique. As $\tau\downarrow0$, the Gibbs law converges to the four delta masses with weight $1/4$ each. The same symmetry kills the entire first-harmonic component of $f$. Consequently its nonconstant cost lives in $\mathcal H_2$ alone, even though its limiting optimal measure is atomic. The four-ray numerical fixture uses two of the three pair terms and has the same zero rays.

For smooth $f$, the corresponding constrained overdamped diffusion can be written on projective space. With a fixed Riemannian metric and the negative-semidefinite convention for $\Delta$, its PDE at fixed temperature is
$$
\partial_t p=\tau\Delta p+\mathrm{div}\left[p\nabla(f-\sum_a w_a y_a)\right].
$$
Set $G_{ab}=\int p\,\nabla y_a\cdot\nabla y_b\,d\nu$ and $(Gw)_a=\int p\,\nabla y_a\cdot\nabla f\,d\nu-\tau\int p\,\Delta y_a\,d\nu$. Integration by parts gives $\partial_t\int p y_a=0$, hence an initially feasible density stays feasible. At positive $p$ the matrix is positive definite for independent traceless $T_a$. Writing $\Phi=f+\tau\log p-\sum_a w_a y_a$, another integration by parts gives a free-energy derivative $-\int p|\nabla\Phi|^2d\nu$. The Gibbs density is stationary. These identities characterize a continuum flow. A mixing-time bound and a time-dependent cooling schedule do not follow from the identities. The numerical benchmark below uses only a discrete Gibbs warm start.

## A deterministic algorithm for a continuous input oracle

A finite sample of a function with no supplied regularity cannot exclude a narrow unsampled minimum. For effective certificates assume exact input $\rho$ (rational Hermitian in the reference implementation), a known finite bound on $|f|$, a computable modulus $\omega_f(h)\to0$, and certified pointwise evaluation to arbitrary precision.

In an orthonormal support basis, take nested projective $h$-nets. Include permanent seed rays whose projectors surround $\rho$ in the relative interior of their hull. Solve the finite ensemble LP exactly using upper pointwise costs. An optimal finite dual $W$ is a proposed witness. If all grid values of $f-\operatorname{tr}WP$ are at least $b_{\mathrm{grid}}$, then their global minimum is at least
$$
b_{\mathrm{grid}}-\omega_f(h)-h[\lambda_{\max}(W)-\lambda_{\min}(W)] .
$$
The trace-distance inequality used here follows by subtracting a scalar from $W$ and applying trace/operator norm duality. Thus the finite ensemble supplies the upper bound and the shifted witness gives a lower bound. Stop when the interval is narrow enough. A structure-aware global minimization oracle can replace the grid.

Why the width vanishes: the seeds contain a neighborhood of $\rho$ in its trace-one plane. Seed inequalities and the uniform bounds on the restricted optimal objective bound the entire trace-free slope of every optimal grid witness, uniformly in the level. Indeed, evaluate the witness on $\rho\pm aH$ inside that neighborhood for every trace-free Hermitian unit direction $H$. Its expectation there is at most the uniform upper cost bound, while its expectation at $\rho$ is bounded below. This bounds both signs of $\operatorname{tr}WH$. On the grid, dual feasibility and shrinking width of the pointwise intervals give $b_{\mathrm{grid}}\ge -\epsilon_{\mathrm{eval}}$. Hence the grid correction tends to zero, proving finite termination for every positive tolerance. Keeping the best lower and upper endpoints across levels gives nested intervals.

The implementation avoids square roots from orthonormalizing a rational support. It writes $\rho=VDV^\dagger$ by exact rank-revealing elimination. $V$ is injective, $G=V^\dagger V$, and the physical cost becomes the logical cost $h(Q)=\operatorname{tr}(GQ) f(P_{Vz})$, $Q=P_z$. Weights $t_i$ obey $\sum t_i Q_i=D$ and become physical weights $t_i\operatorname{tr}(GQ_i)$. Equivalently apply the preceding proof at normalized logical marginal $D/\operatorname{tr}D$. The projective map has Lipschitz constant at most $\kappa(V)$ by minimizing the distance of $Vz$ from the line of $Vw$. Therefore a valid logical modulus is $M\,\mathrm{osc}(G)s+\|G\|\omega_f(\min(1,\kappa(V)s))$ for $|f|\le M$. The code uses rational upper estimates for these constants.

The grid fixes a largest coordinate of a ray to 1 and covers the real and imaginary parts of the other coordinates by regular grids on $[-1,1]$. At level $j$ the nearest grid vector differs in Euclidean norm by at most $\sqrt{2r-2}/2^j$. Projective trace distance between the ray of $z$ and the ray of the grid vector is at most this error divided by $\|z\|\ge1$, by projecting $z$ onto the second line. Thus the number of grid points can grow as $O(r(1+2^j)^{2r-2})$. For seeds, write $D=\sum_i t_i v_i v_i^\dagger$ with $t_i>0$ and independent $v_i$. Take $v_i$ and $v_i+s v_j$ for $s\in\{1,-1,i,-i\}$. Their projectors span the Hermitians. Giving all pair terms small positive unnormalized weights changes only the diagonal coefficients in the $v_i$ frame after summation; the single terms still have positive weights. This proves relative interior. HiGHS proposes an optimal LP basis, which is checked rationally. Enumeration of rational bases is the finite fallback.

## Faster polynomial pricing and certificates used in the pilot

For $f=P\mapsto (z^{[k]})^\dagger K z^{[k]}$ on a unit ray, $z^{[k]}$ lists unnormalised degree-$k$ monomials. The proposal stage solves LPs over rays, with multistart local minimization of $f-\operatorname{tr}WP$ to find new columns. An early finite-support Gibbs solve can propose $W$. Rounded ensemble weights are repaired by exact PSD residual decomposition. Thus the returned physical ensemble is feasible even when local search stalls. The repair can produce more than $r^2$ atoms.

The lower endpoint comes from a homogeneous polynomial Gram certificate. At a fixed $W$, lift the residual polynomial $g$ of degree $(k,k)$ to $g(z)\|z\|^{2(m-k)}$. In the monomial basis let $A_m$ be its Gram matrix and $B_m^{\mathrm{norm}}=\operatorname{diag}\binom m\alpha$ the Gram matrix of $\|z\|^{2m}$. Then $A_m-b B_m^{\mathrm{norm}}\succeq0$ proves $g\ge b$ on the unit sphere. In exact arithmetic the largest such $b$ increases to $\min g$: multiplication by $\|z\|^2$ preserves Hermitian sums of squares; for any strict $b<\min g$, the Hermitian positivity theorem of Quillen, with a proof by Catlin–D'Angelo, supplies a finite stabilizing power. On a nonorthogonal support the residual is the polynomial numerator of the logical residual divided by $(z^\dagger Gz)^{k-1}$. A rigorous interval for the positive denominator gives a conservative logical bound. This denominator step can leave slack; the independent deterministic grid algorithm still converges.

Each packaged lower-bound proof contains a dyadic matrix factor. After diagonal scaling the norm Gram has least diagonal at least one. The verifier computes the difference between the shifted Gram and the factor times its adjoint in integer arithmetic. An upper bound on its operator norm from maximum absolute row sums, subtracted from the proposed eigenvalue, gives the certified lower bound. The fast search runs to a specified budget; success is judged by the actual width. Its floating precision and budget do not imply convergence to arbitrary accuracy. The reference grid has the termination guarantee.

## Related work

* Carrijo, Cardoso and Avelar develop the linear semi-infinite dual, strong duality and a central cutting-plane algorithm for convex-roof measures. https://doi.org/10.1103/PhysRevA.104.022413
* Tóth, Moroder and Gühne formulate polynomial convex roofs using symmetric copies with a separability constraint and semidefinite relaxations. https://doi.org/10.1103/PhysRevLett.114.160501
* Lewin, Nam and Rougerie derive explicit reduced-density formulas for coherent-state measures of bosonic symmetric states. https://arxiv.org/abs/1310.2200
* Tommaso Aschieri, *Sharp Quantization with Symmetry*, equation (2.58). https://aschie4589.github.io/files/2025-thesis/thesis.pdf
* Catlin and D'Angelo, *A stabilization theorem for Hermitian forms and applications to holomorphic mappings*. https://intlpress.com/site/pub/files/_fulltext/journals/mrl/1996/0003/0002/MRL-1996-0003-0002-a002.pdf
