---
id: "al-smoothed"
title: "How many cuts before the contacts can be refined?"
status: "draft"
depends: "[al-simplex]{.node}, [qb-formation]{.node}, [rf-continuity]{.node}, [rb-toeplitz]{.node}, [rf-flat]{.node}"
source: "nodes/al-smoothed.md"
---

Exchange only has to resolve the neighbourhood of each contact once. The useful stopping scale for exchange can be far coarser than the requested final accuracy. It can also be extremely small even when there are just two qubits. The results below distinguish a uniform-in-accuracy statement for one draw, a high-probability statement over draws, and a restarted algorithm returning bounds on the **original** input.

For a regular instance, Statements 2–3 give a finite cut budget followed by quadratically convergent, certified refinement. For polynomial costs, Statements 4–6 and 12–13 turn this into probability and expected-work bounds, including an internal perturbation whose output certifies the original input. For formation, Statement 7 gives a power tail on every rank-two two-qubit orbit, and Statement 8 bounds the probability of low positive formation under additive state noise in any finite dimension. Statement 10 counts actual pivots in a random qubit model.

## What is counted

::: {.hyp #H1}

Work on a known support of rank $r\ge2$ and an interior mean $\rho$, with smallest eigenvalue $\lambda$. Set $D=r^2$ and $n=2r-2$ on complex rays, or $D=3,n=1$ on the rebit. Write $P=zz^\dagger$, $y_W=\operatorname{tr}WP$, $g_W=f-y_W$. Use the gauge $\min g_{W_*}=0$. Subtract $\min f$ and divide by $\operatorname{osc}f$ for the condition and tolerances below. A constant is solved directly. A supplied range and derivative bounds on a comparable fixed scale work with rescaled constants. Use Hilbert–Schmidt coordinates for Hermitians and Euclidean product norms for the finite systems. A price or jet evaluation is one oracle operation. For implementable certificates assume enclosable values, jets and valid upper bounds on their indicated moduli. Bit lengths, the cost of entropy and the cost of obtaining those moduli must be charged separately.

:::

Use charts $u\mapsto(z+u)(z+u)^\dagger/(1+\|u\|^2)$, $u\perp z$, in real orthonormal coordinates. At the centre the projector distance $\sqrt{1-\operatorname{tr}PQ}$ has unit infinitesimal scale. For $\|u\|\le1/4$ this distance to the centre is $\|u\|/\sqrt{1+\|u\|^2}$. The chordal Hilbert–Schmidt distance is $\sqrt2$ times the projector distance. Write $F(p,u,W)$ for the value equations $g_i=0$, the unweighted chart gradient equations $dg_i=0$ and the mean equation $\sum p_iP_i=\rho$. Its dimension for $m$ contacts is $q_m=D+m(n+1)$.

::: {.hyp #H2}

The following promise defines a condition number rather than requiring the solver to know the contacts. Call $K\ge100(D+1)$ admissible with $b=1/K$ if an optimal law has distinct contacts $P_i^*$, $m\le D$, exhausting the zeros, with weights, $\lambda$, and the smallest singular value of the projector column matrix all at least $1/K$. Distinct contacts are separated by $12b$ in projector distance. The field has Hilbert–Schmidt norm at most $K$. Outside the open $b$-caps its slack is at least $b^4$. On chart balls of radius $4b$ centred within $b/10$ of the true contacts its chart Hessian is at least $I/K$. In these charts the first two projector derivatives, the first two cost derivatives, the Hessian Lipschitz bounds for the slack, the norm and Lipschitz bound of $J=dF$, and $\|J_*^{-1}\|$ are bounded by $K$, the system bounds on a product-norm $b$-neighbourhood of the root. Allow the same projector and cost derivative bounds on the contact charts and a global Lipschitz bound $K$ on $f$. All larger $K$ are admissible once one is: the newly exposed annulus has quadratic floor $\operatorname{dist}^2/(2K_{\rm old})\ge K_{\rm new}^{-4}$, and the local test domains shrink. Take $\kappa$ to be the infimum of admissible $K$, or infinity. Calculations may use a dyadic admissible upper bound. In particular the sensitivity $1/\lambda$ of the isometry field in [al-simplex]{.node}, Statement 12, enters before one counts any cuts.

:::

::: {.statement title="1. Finite and moving contacts"}

For a Lipschitz cost with locally Lipschitz second derivatives near the zeros, finite $\kappa$ is equivalent to isolated nondegenerate exhaustive contacts with a positive basic law and nonsingular contact system under H1. The property is open under locally $C^{2,1}$ and globally uniform cost perturbations with bounded moduli and small perturbations of the interior mean. A symmetry quotient gives a separate version for families of contacts.
:::

::: proof

::: {.step #p1-s1}

Check the quantitative promise.

::: pf

A positive definite contact Hessian gives $g_*(Q)\ge c\,\operatorname{dist}(Q,P_i^*)^2/2$ on a sufficiently small chart cap, by integrating twice. Compactness gives a positive minimum away from fixed caps. Thus for all sufficiently large $K$, the complement of the shrinking $1/K$-caps has minimum at least $K^{-4}$. Smooth chart changes have bounded derivatives on these caps. A basic law has independent columns by [al-simplex]{.node}, Statement 1. Its value and first derivatives determine the field uniquely since the contact vectors span the support. All other inequalities are finite bounds on finitely many local quantities. Conversely H2 gives the stated qualitative conditions.
:::
:::

::: {.step #p1-s2}

Continue a root and its global inequality.

::: pf

The implicit function theorem at $J_*$ continues the positions, weights and field for all sufficiently small perturbations of the equations in $C^1$. The contacts retain positive curvature, weights and separation. On smaller convex coordinate balls, stationarity and the zero values imply nonnegativity with equality only at the continued contacts. On their complement the old positive minimum survives uniform changes of the field and the cost. The mean is still prepared exactly. Integration proves optimality and the value-and-gradient argument gives field uniqueness. Uniformly bounded Lipschitz moduli give a locally bounded admissible $K$.
:::
:::

::: {.step .qed}

State what is needed across a contact manifold.

::: pf

Suppose a known compact symmetry group preserves the cost, the target and the measure used to average an orbit. Average the field over this group. Its expectation at the target is preserved and its slack stays nonnegative. Replace an orbit by its averaged projector. Assume the working quotient near its isolated optimal orbits has smooth coordinates, a positive Hessian in those coordinates, the analogue of H2 for the reduced square system, and an exact procedure that realises each averaged column by a finite original law (or allow the orbit integral as primal output). The reduced optimum equals the original, since averaging any original preparation preserves cost and target and the orbit columns lift back. The next two statements apply in the quotient with its covering numbers and matrix dimensions. Positive normal curvature alone does not remove a sliding weight or make a representative of a whole family certify all its tangential directions. For example $f(n)=n_z^2$ has a circle of zero contacts at mean zero on the qubit. A field perturbation $a n_x$ lowers the slack elsewhere on that circle by $|a|$ even if a tested representative has $n_x=0$.
:::
:::
:::


::: {.statement title="2. A coarse gap recruits a Newton start"}

Let $K$ satisfy H2. Set $t=10^{-5}K^{-8}$ and $\xi_0=t^2/(100K^4)$. An optimal basic solution of a finite master with a certified gap at most $\xi_0$ contains one positive ray within $t$ of every contact. Enumerating its subsets includes a tuple from which least squares supplies a Newton start. The stronger assertion that every positive ray lies near the contacts is false.
:::

::: proof

::: {.step #p2-s1}

Bound outlier mass and detect missing contacts.

::: pf

Within a $b$-cap the preceding Taylor inequality gives $g_*\ge\operatorname{dist}^2/(2K)$, while outside it $g_*\ge b^4$. The expectation of $g_*$ under the current law is its excess over the roof, at most $\xi_0$. Mass outside the $t$-caps is therefore at most $2K\xi_0/t^2=1/(50K^3)$. Let $q_i$ be the mass in each cap and $A_*=[P_i^*]$. Replacing those rays by their centres and dropping the rest changes the mean in Hilbert–Schmidt norm by at most $2t+1/(50K^3)$. Hence $\|q-p^*\|\le K(2t+1/(50K^3))<1/(2K)$. Each cap contains a positive representative. Conversely mix an optimal law with a small fraction of any other law at the same mean. At mean zero on the rebit with $f=\sin^2\theta$, mixing the optimal diameter with the orthogonal diameter leaves two distant rays with arbitrarily small positive weights. Even a basic law can do this: replace the positive horizontal endpoint by a slightly downward-tilted ray, retain the negative horizontal endpoint and add the north pole. The three barycentric weights are positive, the last tends to zero, and the cost tends to zero.
:::
:::

::: {.step #p2-s2}

Recover weights and the field from a tuple without trusting the finite multiplier.

::: pf

In charts centred on the correct representatives $Q_i$, start at coordinate zero and solve least squares for $[Q_i]p=\rho$. The column error has norm at most $2\sqrt m\,t$. Thus the left inverse has norm at most $2K$, and $\|p-p^*\|\le4Kt$ since the true weights sum to one. For the field fit the value and gradient jets of $y_W$ to those of $f$. At chart centre $z$ these evaluation rows are $\langle z,Wz\rangle$ and the real and imaginary horizontal components of $2Wz$. Their squared norm is at least $\|Wz\|^2$. Since $\sum p_i^* Q_i\succeq(\lambda-2t)I$, the stacked map has smallest singular value at least $\sqrt{\lambda-2t}$. The true field's value and gradient residual at each centre have norm at most $4Kt$ (the centre-to-root distance in coordinates is at most $2t$, and the Jacobian bound applies). Least squares therefore gives field error at most $8K^2\sqrt m\,t$. The joint initial error is at most $16K^2\sqrt m\,t$.
:::
:::

::: {.step .qed}

Bound exchange independently of the final tolerance.

::: pf

Use [al-simplex]{.node}, Statement 4, with fixed threshold $\xi_0$ and upper cost error at most $\xi_0/16$. The seed there bounds finite field spread by $B=4\sqrt D(1+\xi_0/16)/\lambda$. Set $h=\xi_0/[8(K+B)]$. Each added column is separated from all earlier columns by at least $h$. Disjoint $h/2$-caps give at most $A=(2/h)^n$ additions, or $\pi/h$ on the circle. A coarse master closed with verified endpoints at this scale gives the law needed in step 1. Plain exchange need not hit the exact contacts in any finite number of pivots. The bound counts added columns, not internal simplex basis changes.
:::
:::
:::


::: {.statement title="3. One reusable certificate and a double logarithm of steps"}

In the real-arithmetic oracle model of H1–H2 there is an algorithm of cost $T_0(r,K)+O(\operatorname{poly}(q_D)\log\log(e^e/\varepsilon))$ for every $0<\varepsilon<1$ on the same instance. Each upper endpoint has a preparation of the original mean. The far-region proof, including its mesh spacing, is independent of $\varepsilon$.
:::

::: proof

::: {.step #p3-s1}

Validate one candidate and retain its margin.

::: pf

Use Statement 2. Try all nonempty subsets of the positive columns, at most $2^D$. In charts centred on each trial tuple, take balls $|u|\le 2b$ for the near test. Check a lower bound $I/(2K)$ on the Hessian of its initial slack there, and a lower bound $b^4/2$ outside their interiors. Check invertibility and a bound $2K$ on the initial inverse Jacobian. With $\beta=\|J_0^{-1}F_0\|$, require $4\beta<b^4/16$, $8K^2\beta<1/2$, and a Lipschitz bound $2K$ on $J$ in the $2\beta$-ball. Require initial weights above $1/(2K)$. Allow a certified modulus oracle to reject a candidate whose neighbourhood contains nonsmooth points. For the true tuple the initial error $E_0$ in Statement 2 obeys $\beta\le E_0+2K^2E_0^2$ by the integrated Jacobian bound. The complementary region lies outside the true $b$-caps. The errors in field and Hessian there or on the near balls respectively are at most $E_0$ and $K E_0$. The stated tests pass with strict slack.
:::
:::

::: {.step #p3-s2}

Make the coarse work explicit.

::: pf

For the complement, take a ray $u_0$-net, $u_0=1/(10^3K^6)$, and discard mesh caps wholly inside the near balls. Centres of the remaining caps of the good tuple are outside the true $b$-caps, by the triangle inequality and the buffers $2b$ and $t$. Subtract the Lipschitz error on each cap. A bound $4K$ suffices for the initial slack since $|y_W(P)-y_W(Q)|\le2\|W\|_{\rm op}\operatorname{dist}(P,Q)$. Cover each near ball by a chart mesh with spacings $u_0/\sqrt n$ and subtract the Hessian Lipschitz error on each cell intersecting it. Use the slightly enlarged chart domain from H2. Known local derivative enclosures for $f$ and explicit projector derivatives give these tests and the local system Lipschitz check. If bounds are supplied separately rather than sharply for $J$, increase $K$ to cover the bounds actually used. This is a promise on available jet bounds, essential for arbitrary function oracles.

For explicit accounting let $N(s)=r(1+\lceil16\sqrt{n+1}/s\rceil)^n$, a chart-mesh upper bound from [al-simplex]{.node}, Statement 5 (on the circle a uniform angular net is enough). Put $a_0=2r(D-1)+\lceil A\rceil$, including the seed. One coarse real-operation bound, up to a universal constant, is
$$
 T_0=(a_0+1)\left[\binom{a_0}{D}(a_0+1)D^3+N(h/4)\right]
       +2^D(q_D+1)^3(D+1)N(u_0).
$$
The explicit $T_0$ is in units of scalar arithmetic for dense LP work and oracle calls for each price, chart or jet check. A basis enumeration solves each spanning finite LP by solving both square systems and testing all inequalities and weights (a primal and dual optimal basis exists). A uniform coarse price net either finds a centre below $-\xi_0/2$ or gives a floor above $-\xi_0$, allowing the stated enclosure budget. Charge separately the price/jet oracle cost, including verification of derivative bounds, and the support representation. The count assumes a constant-cost scalar arithmetic model for chart coordinates, with polynomial matrix factors on price evaluations if these are expanded. In particular a matrix-valued or entropy oracle carries its own dimension and precision costs. Numerical precedent is sobering: Review A of [al-simplex]{.node} reports a first entropy price that exceeded 500 seconds on two qubits already at tolerance $1/4$. That observation measures the reference cover, not this bound or a speedup.
:::
:::

::: {.step #p3-s3}

Confine all subsequent steps and compute an interval.

::: pf

Write $\delta_j$ for the Newton step norm. Within $2\beta$ the inverse is bounded by $4K$ by the inverse perturbation inequality. Taylor's integral remainder gives $\delta_{j+1}\le4K^2\delta_j^2$. Starting with $\delta_0=\beta$ these steps sum to less than $2\beta$; induction justifies both bounds. They converge to a zero, with error at iterate $j$ at most $2\delta_j$. The field moves by at most $2\beta$, hence the stored far lower bound survives with at least $b^4/4$. On the near balls the Hessian is still at least $I/(4K)$, by the projector derivative bound. For current positions $u_i$ compute
$$
 \ell=\min\{b^4/4,\ \min_i[g_W(u_i)-2K\|\nabla g_W(u_i)\|^2]\}.
$$
Completing the square in the Taylor inequality on each convex ball proves $\ell\le\min g_W$. The lower value is $\operatorname{tr}W\rho+\ell$. The limit positions in these same balls have zero slack and zero gradient, and positive weights preparing $\rho$, so the limit attains the roof. This argument also validates a passing tuple without knowing the optimal contacts.
:::
:::

::: {.step .qed}

Repair the mean, then stop on the actual width.

::: pf

Normalise the positive trial weights to sum to one, obtaining mean $M$. Set $\Delta=\|\rho-M\|_{\rm op}$ and $\alpha=\Delta/(\lambda+\Delta)$. Retain the fraction $1-\alpha$ of the trial law and decompose $\rho-(1-\alpha)M=\alpha\rho+(1-\alpha)(\rho-M)\succeq0$ spectrally; its trace is $\alpha$. For $\Delta=0$ no repair is needed. Near the limit $\Delta$, the weight change, the position change and the field error are each $O(\operatorname{poly}(K,q_D)\delta_j)$ by the preceding step, normalisation and the derivative bounds. The extra cost is at most $\alpha\le\Delta/\lambda$. The near floor differs below zero by at most the value residual plus $2K$ times the squared gradient residual, and the field expectation differs from its limit by at most $2\delta_j$. Thus the verified width is $O(\operatorname{poly}(K,q_D)\delta_j)$; the displayed recurrence gives the claimed step count, absorbing the $K$-dependent start into $T_0$. For a two-qudit input of local dimension $d$ the dense local solve costs $O(q_m^3+m C_{\rm jet}(r,d)+r^3+rC_f(r,d))$ per refinement, if a full fixed-order jet costs $C_{\rm jet}$ and a value costs $C_f$. The last two terms are the spectral repair and the costs of its at most $r$ new rays. Global coarse mesh evaluations also carry $C_f$, and local Hessian enclosures carry their own cost. For formation $C_f=O(d^2r+d^3)$ with a supplied support embedding, by [al-simplex]{.node}, Statement 14. Exact dyadic guesses for $K$ can be tried successively with the bounded tests; a failed guess returns to exchange. At a successful guess the result is validated by the inequalities above. Alternatively use the deterministic global algorithm in parallel with finite budgets. Charging increasing precision destroys a constant cost per Newton step: even writing $\log_2(1/\varepsilon)$ accurate binary digits can cost that many bit operations. The ordinary uniform price cover at tolerance $\varepsilon$ uses $N(\Theta(\varepsilon/(K+B)))$ evaluations afresh.
:::
:::
:::


## Perturbing polynomial costs

::: {.hyp #H3}

Fix the support, the interior mean and the complete space of real degree-at-most-$k$ polynomials in the entries of $P$, restricted to the ray variety. Use independent coefficient coordinates, including constants, in a fixed basis. Draw independent standard real Gaussian coordinates $G$, with perturbed coefficient $a+\sigma G$, $\|a\|\le1$, $0<\sigma\le1$. Norms and constants below can depend on that basis and on the fixed mean. For the generic theorem assume $k\ge5$. Local examples below need much smaller degree. For a state-only perturbation, use a smooth full-dimensional input distribution on the trace-one positive slice; Gaussian draws are conditioned to be physical.

:::

::: {.statement title="4. An algebraic exceptional set for a complete family of costs"}

Under H3 the costs without finite condition lie in a proper real algebraic cone. Its degree admits an effective, generally enormous bound. This conclusion can fail for a restricted noise family or for state noise with a prescribed cost.
:::

::: proof

::: {.step #p4-s1}

Count an incidence with freely specified jets.

::: pf

The extreme law is important for the degree. Its $m$ projector columns are linearly independent. There are linear polynomials $L_i$ in the projector entries with $L_i(P_j)=\delta_{ij}$. To prescribe all second jets independently there, multiply by $L_i^3$. It vanishes through order two at the other centres and is nonzero at $i$. Linear functions of the projector give arbitrary first tangent coordinates there (the differential of the embedding is injective). Their products give all quadratic jets; divide the desired jet by $L_i^3$ as a truncated Taylor series. The resulting polynomial has degree at most five.

For an additional distinct point $Q$ the columns need no longer be independent. There is still a polynomial $B$ of degree at most two vanishing at every $P_i$ and nonzero at $Q$. If $Q$ is outside their span use a separating linear functional. Otherwise write $Q=\sum b_iP_i$. At least two coefficients are nonzero since the traces equal one and $Q$ is distinct. Take $B=L_iL_j$ for such a pair. After interpolating the active jets, correct the value and first jet at $Q$ by $B^2$ times a linear polynomial. This correction preserves the active values and gradients, the only active equations in the extra-contact incidence. Thus degree five suffices for every rank.

Let $p$ now denote the number of coefficient coordinates. For $m\le D$, use $m$ positions on the ray space, $m$ positive weights, and $D$ field coordinates as additional unknowns. Impose $F=0$, distinct positions and independent projector columns. At a root the mean derivative with respect to weights and positions is onto: a field perpendicular to that derivative annihilates each positive row vector by value and first derivatives, and these vectors span since $\rho>0$. First jets of $f$ then independently fill the other rows. The regular level set has dimension $p$. Prescribing a singular Hessian at one marked contact drops its dimension by at least one since the second jets vary freely within the level set and singular symmetric matrices have codimension one or more. Adding a further distinct stationary zero introduces $n$ unknowns and $n+1$ independent conditions by the same joint-jet argument. Its incidence therefore has dimension at most $p-1$.
:::
:::

::: {.step #p4-s2}

Cover every failure and give a degree bound.

::: pf

Every optimum has an extreme positive independent law with $m\le D$ by [al-simplex]{.node}, Statement 1. Its field has nonnegative Hessians. If they are nonsingular and no further stationary zero exists, its contacts exhaust the zeros and the bordered Newton matrix is invertible by that node's Statement 3. Global polynomial derivative moduli are finite. Thus every exceptional coefficient occurs in one of the two lower-dimensional incidences. Images of their smooth strata have empty interior (equivalently apply the lower-dimensional area bound in countably many coordinate patches). For the singular-Hessian incidence one can stratify by the exact nullity; the constant-rank symmetric matrix strata have local charts by inverting a principal minor and taking a Schur complement.

For clarity, the following elimination prescription bounds the **hypersurface degree**, distinct from the number of isolated optima. In each standard complex projective chart set one homogeneous component equal to one. Projectors are rational with denominator $1+\|u\|^2$. Clear positive denominators in the incidence above; use a Gram determinant for column independence, squared distances for distinctness and the determinant of the chart Hessian for degeneracy. Eliminate all incidence variables in one existential block. If $s,d_0,v$ are respectively the number of sign tests, the largest degree and number of eliminated real variables in this explicit list, Basu, Theorem 2.27, bounds the product of the number and maximal degree of output factors by
$$
 (s+1)^{2(v+1)(p+2)}(d_0+1)^{O((v+1)(p+1))}.
$$
Multiply the three output-list length bounds and the degree bound in that theorem. Here $v\le D+(D+1)(n+1)$, $s=O((D+1)^2+(D+1)(n+1))$, and a safe $d_0=100(k+1)(D+1)^3(n+1)^2$: the common denominator for the mean multiplies $m$ quadratic factors, a second derivative adds at most two denominator powers per chart, and the Gram and Hessian determinants multiply these degree bounds by at most $2D$ and $n$. Sum the bound over $m$, the $m$ possible marked Hessians and the at most $r^{m+1}$ charts. The circle can use two rational charts. Drop identically zero factors. At any projected point where no output factor vanishes, all signs are locally constant, contradicting empty interior. The product thus vanishes on the exceptional set and is a nonzero polynomial. The two incidence projections are cones under positive rescaling of the cost and field; therefore every homogeneous component of the product vanishes there (evaluate along a positive ray). Take a nonzero component. Include constant costs in the exceptional set, or handle them directly. This proves an effective degree bound without applying the degree of an unrelated generic KKT system.
:::
:::

::: {.step .qed}

Control distance to the exceptional cone.

::: pf

Enlarge the cone to the zero set $Z$ of the resulting homogeneous polynomial. On the unit sphere all quantities defining H2 are semialgebraic: extrema, oscillation normalisation, derivatives of the rational chart maps, singular-value inequalities, finite choices of contacts and universal bounds over balls are first-order real inequalities. Charts centred at variable contacts can use orthonormal frames as additional variables. In the polynomial model take actual moduli or ordinary polynomial interval bounds on compact charts. Where $Z$ is absent, Statement 1 gives a locally bounded condition, hence a bounded one on compact subsets. Put $d_Z$ equal to the projective sine distance to $Z$ on the sphere and $h(u)=\inf_{d_Z(x)\ge u}\min(1,1/\kappa(x))$. For small positive $u$ this number is positive and its graph is semialgebraic by quantifier elimination. It satisfies $h(u)\ge c u^q$ for some effective $q$ and $c>0$: a finite quantifier-free description of its graph has empty interior, so a nonzero product $A(u,h)$ of its sign polynomials vanishes on it. Remove all factors $h$. Then $A(u,0)$ is a nonzero univariate polynomial and $|A(u,0)|\ge c_0u^q$ near zero, with $q$ at most its degree (increase to one if necessary). The coefficients of $[A(u,h)-A(u,0)]/h$ are bounded on the unit square. This proves the claimed inequality and $\kappa\le C d_Z^{-q}$. Quantifier elimination on the displayed definition yields a computable exponent; it gives no attractive value of $q$. The scale-invariant condition generally differs from inverse distance itself.
:::
:::
:::


::: {.statement title="5. A Gaussian tail, and what state noise can do"}

For H3 there are finite constants $C,q$ uniform over $\|a\|\le1$ such that
$$
 \Pr\{\kappa(a+\sigma G)\ge t\}\le\min(1,C/(\sigma t^{1/q})),\qquad
 \mathbb E\log^+\kappa\le q[1+\log^+(C/\sigma)].
$$
For almost every fixed cost in H3 there is a state-only analogue on the positive trace-one slice; for an arbitrary fixed cost there need not be one.
:::

::: proof

::: {.step #p5-s1}

Transfer a spherical-cap theorem to a shifted Gaussian.

::: pf

Bürgisser–Cucker–Lotz, Theorem 1.1, bounds the uniform probability of $d_Z\le u$ in a spherical cap of angular radius $\theta\le\pi/2$ by $\min(1,C_{p,\deg Z}u/\sin\theta)$. Indeed their polynomial in $u/\sin\theta$ has no constant term; when that ratio exceeds one use the trivial bound. A cap larger than a hemisphere costs at most twice the full-sphere probability. Conditional on $R=\|a+\sigma G\|$, the direction density relative to uniform is proportional to $\exp(R\|a\|\cos\phi/\sigma^2)$, where $\phi$ is angle to $a$. By integrating its superlevel indicators it is a probability mixture of uniform centred caps. For a component of radius $\theta\le\pi/2$, $\csc\theta\le\csc\phi$ throughout that cap. Averaging the cap bounds consequently costs at most $C u(2+\mathbb E\csc\phi)$. Resolve the Gaussian into its parallel and independent perpendicular components. The latter has length $\sigma\chi_{p-1}$, so $\mathbb E\csc\phi\le1+(\|a\|/\sigma+\mathbb E|G_1|)\mathbb E(1/\chi_{p-1})$. This is finite for $p\ge3$ by the radial Gaussian density. At $a=0$ use the uniform direction directly. Statement 4 and integrating $\Pr(\log\kappa>v)$ now give both inequalities.
:::
:::

::: {.step .qed}

Separate perturbations of the mean.

::: pf

Run the incidence argument also allowing $\rho$ to vary. For each interior $\rho$ the bad coefficient fiber has measure zero, so Fubini gives a null bad-state fiber for almost every fixed cost. Quantifier elimination at that fixed cost gives a proper polynomial zero set in trace-one coordinates exactly as in Statement 4; adjoin $\det\rho=0$. On compact physical sets away from this set the same power-distance argument applies. For an additive Gaussian in trace-one coordinates centred at a physical state, condition on remaining physical (divide bounds by this event's probability). Here is a direct, weaker-exponent tube estimate avoiding a spherical assumption on the affine slice. Physical coordinates are bounded. For a nonzero polynomial $H$ of total degree $e$ choose a unit direction where its leading homogeneous part is nonzero. On the unit-width neighbourhood of the physical set the derivative is bounded, so distance at most $u$ implies $|H|\le L u$. Conditional on perpendicular coordinates the remaining Gaussian is scalar, variance $\sigma^2$. Its degree-$e$ polynomial has fixed nonzero leading coefficient $c$. If its modulus is at most $Lu$, the real argument is within $(Lu/|c|)^{1/e}$ of one of its complex roots. The union of the resulting real intervals has probability at most $2e(Lu/|c|)^{1/e}/(\sqrt{2\pi}\sigma)$. Combining with the condition exponent gives the stated type of tail. An affine cost on an interior state has all rays as contacts for every state draw. Perturbing only its affine coefficients has the same obstruction. Special lower-degree models can nevertheless have better bounds, as below.
:::
:::
:::


::: {.statement title="6. Uniform accuracy after one draw; restarting on the original instance"}

Suppose $\Pr(\kappa>t)\le C/(\sigma t^{1/q})$. With probability at least $1-\delta$, one draw is solved simultaneously to every positive tolerance with the coarse budget of Statement 3 at $K\asymp\max(100(D+1),(C/(\sigma\delta))^q)$ and its double-logarithmic refinement. For H3 a bounded random polynomial perturbation and a capped restart give a finite expected work bound for every original coefficient in the specified unit ball. A general equality with a worst-case running time at tolerance $\sigma$ is false.
:::

::: proof

::: {.step #p6-s1}

Compare the scales actually used.

::: pf

The single event $\kappa\le K$ is independent of the requested tolerance. Use a constant factor of headroom to choose an admissible dyadic bound. In Statement 2 the master tolerance is exactly $\xi_0=10^{-12}K^{-20}$, and the archive mesh has the additional factor $(K+B)^{-1}$. The one-time local validation uses spacing $10^{-3}K^{-6}$. Thus the coarse master accuracy is of order $(\sigma\delta)^{20q}$ at fixed dimension and constants. It is the *cost bound of the specified coarse algorithm and validation* that transfers. The statement does not identify this budget with an optimal worst-case complexity. A finite mean of $\log\kappa$ alone says nothing about a finite mean of $T_0(\kappa)$.
:::
:::

::: {.step #p6-s2}

Transport endpoints and run a capped experiment.

::: pf

For any two costs with $\|f-\tilde f\|_\infty\le a$, every law changes cost by at most $a$. A feasible lower field for $\tilde f$ minus $aI$ is feasible for $f$. An interval $[\tilde L,\tilde U]$ transports to $[\tilde L-a,\tilde U+a]$, or evaluate its upper preparation directly under $f$. To request final width $\varepsilon$, take $a=\varepsilon/4$ and inner width at most $\varepsilon/2$. Merely widening both ends by $\varepsilon/2$ consumes the entire width before solving.

Let $B_f=\sup_P\|(\phi_j(P))_j\|$ for the coefficient basis. Draw $G$ conditional on $\|G\|\le2\sqrt p$, probability at least $3/4$ by Markov. Set $\sigma=\min(1,\varepsilon/(8B_f\sqrt p))$. This enforces the deterministic sup-norm budget. Conditional failure probability is at most $4C/(3\sigma K^{1/q})$. Take a dyadic safe bound at least $(8C/(3\sigma))^q$ with the dimensional floor and headroom above. Each independent trial runs with its fixed Statement 3 budget, returns only a checked original interval, or restarts. Its success probability is at least $1/2$. The geometric series gives expected work at most twice that capped budget, plus rejection sampling. Use an upper range bound for the unnormalised perturbation when translating inner accuracy ($\operatorname{osc}\tilde f\le2 B_f(1+2\sigma\sqrt p)$). One may obtain the actual oscillation by polynomial quantifier elimination at fixed dimension as part of setup, or work on a comparable scale. Constants for the distribution and jet model are part of this theoretical bound. Without knowing the budget, double the *work cap* in stages, with several independent trials per stage. Once beyond the successful cap, three trials fail with probability at most $1/8$, and $\sum_j2^j/8^j$ converges. This works even if the global tail constants have never been estimated in practice.
:::
:::

::: {.step .qed}

Identify the valid lower-side reduction.

::: pf

A uniform perturbed solver with a known bounded perturbation and inner width $u$ gives a randomised worst-case solver at width $u+2a$ with the same success probability and the cost of generating and evaluating the perturbation. Thus a lower bound for that randomised worst-case model transfers in the reverse direction, at the enlarged tolerance. Stability alone proves no such computational lower bound. If only a noisy cost is observed, two constant costs differing by $2a$ may produce the same observation, so $2a$ is sharp for interval transport in that information model. An algorithm that knows its original constant cost evaluates its roof exactly in one call. For state perturbations, [rf-continuity]{.node}, Statements 1–2, instead supplies a square-root modulus in trace norm; for a specified unitary one can transport each atom back and pay the pure-cost modulus once on each side. For two targets on the same support with both least eigenvalues at least $\lambda_0>0$, there is a stronger linear transport. With $\Delta=\|\rho-\rho'\|_{\rm op}$ the mean repair in Statement 3 converts any law of either state into one of the other at extra cost at most $\operatorname{osc}(f)\Delta/(\lambda_0+\Delta)$. Exchange the states to bound the absolute roof difference by this quantity. A feasible lower field on their common support can moreover be evaluated directly at the original mean. The two coarse exponents furnished here are $20q$ above and one for bounded cost transport below. Equal exponents or a universal lower bound on pivots do not follow.
:::
:::
:::


## Formation and the separable set

::: {.statement title="7. The rank-two cut has a regular open set of full orbit measure"}

For two complex qubits of fixed rank two and fixed positive eigenvalues, an absolutely continuously random global unitary has finite $\kappa$ almost surely for formation, using local entropy jets and a global Lipschitz bound as in [al-simplex]{.node}, Statement 2. This includes $U=\exp(i\sigma H)$ for a nondegenerate Gaussian on Hermitian $4\times4$ matrices and $\sigma>0$. There is an explicit transverse small-ball bound for noise within a fixed good support. A claim covering every rank and every unitary orbit would be false for the finite-contact condition.
:::

::: proof

::: {.step #p7-s1}

Read the Hessian and margin from the product chord.

::: pf

Use [qb-formation]{.node}, Statements 1–2. In Bloch coordinates let $v$ be the direction of the chord joining its two distinct product roots, $d>0$ its half-length, $k>0$ the scale there, $x$ the two coordinates transverse to $v$ and $x_0$ the projection of the product chord. The cost on the sphere and the roof in the ball have the form $H(x)=F(|A(x-x_0)|)$, where the singular values of $A$ are $k,kd$ and $F(s)=h_2((1-\sqrt{1-s^2})/2)$. Put $t=\sqrt{1-s^2}$. Direct differentiation gives $F'(s)/s=\operatorname{atanh}(t)/(t\ln2)$ and $F''(s)=(\operatorname{atanh}(t)-t)/(t^3\ln2)\ge1/(3\ln2)$ by the positive series. Limits cover $s=1$, and the strong-convexity inequality extends through zero by continuity of the first derivative. Hence
$$
 H(x)-H(\bar x)-\nabla H(\bar x)\cdot(x-\bar x)
 \ \ge\ k^2 d^2|x-\bar x|^2/(6\ln2).
$$
The field is the lifted tangent. At an interior target its two ends have longitudinal heights $\pm a$, $a=\sqrt{1-|\bar x|^2}>0$, and positive weights. At each end transverse projection of a unit tangent has length at least $a$. Thus contact curvature in the sphere metric is at least $k^2d^2a^2/(3\ln2)$. For any sphere point choose the end with the same longitudinal sign. The longitudinal difference is at most $2|x-\bar x|/a$ by rationalising the two square roots. The slack outside a Euclidean sphere radius $s_0$ about both ends is therefore at least $k^2d^2s_0^2/[6\ln2(1+4/a^2)]$. If $C=|A(\bar x-x_0)|>0$, both contacts have full Schmidt rank, analytic entropy, independent columns and an invertible bordered system. Other product rays may have unbounded entropy Hessians but the far proof needs only values. At $C=0$ the contact entropy behaves like $-t'^2\log t'^2$ along a simple transverse crossing. Its first derivative exists; a Lipschitz Hessian fails. Coincident roots give the latitude described in [qb-formation]{.node}. Such families require the quotient conditions of Statement 1 or a separate exact construction.
:::
:::

::: {.step #p7-s2}

Locate the orbit exception and quantify a small rotation.

::: pf

In a fixed orthonormal two-column eigenframe $V$, write $S=V^\mathsf T J V$ with the two-qubit spin flip $J$, and $T=D_\rho S D_\rho$ with $D_\rho=\operatorname{diag}\sqrt{\lambda_i}$. Repeated product roots require $\det S=0$. Zero mixed concurrence requires the two singular values of $T$ to coincide by Wootters' Eqs. (9)–(10), equivalently $(\operatorname{tr}T^\dagger T)^2-4|\det T|^2=0$. Both are real polynomial tests on the unitary frame. The first is nonidentically zero on the span of $|00\rangle,|11\rangle$. For the second, a Bell vector and an orthogonal product vector $|01\rangle$ give weighted singular values $(\lambda_1,0)$. A nontrivial real analytic function on a connected analytic manifold has null zero set: in a coordinate box slice in a direction with a nonzero Taylor coefficient, use isolated univariate zeros and induction on the exceptional slices, and take a countable cover. Connectedness and analytic continuation exclude an identically zero box. The unitary exponential is onto and analytic, so the same null-set argument applies directly to the Gaussian input in Lie algebra coordinates for any initial frame. Rank and spectrum stay fixed; $\|\exp(i\sigma H)-I\|_{\rm op}\le\sigma\|H\|_{\rm op}$ on each draw.

Here is a quantitative local tail. In a bounded Cayley chart $X\mapsto U_0(I+iX)(I-iX)^{-1}$ covering a fixed small rotation ball, put $Z$ equal to the union of the two algebraic zero sets just described. On a smaller compact chart the regularity constants satisfy $\kappa\le C\,\operatorname{dist}(X,Z)^{-q'}$ (adjoin the boundary of the larger chart if needed). To see this without an algebraic assumption on entropy, use as auxiliary scale the minimum of $1,k,d,a,\lambda,C$ and the smaller contact weight. All are positive semialgebraic functions of the rational chart on the complement, including the unordered root separation. The compact power bound of Statement 4 applies. For this scale $v$, the global purity geometry above bounds slack and curvature below by powers of $v$. In contact balls of radius a sufficiently small power of $v$, the small Schmidt probability is at least a constant times $C^2$ since pure concurrence is Lipschitz in the ray and $p_{\rm small}=C^2/[2(1+\sqrt{1-C^2})]$. Up to third order the entropy derivatives are bounded by powers of $1/v$: on positive matrices use $\log B=\int_0^\infty[(1+t)^{-1}I-(B+tI)^{-1}]dt$ and differentiate resolvents. The bordered inverse also has a power bound. In the weight-scaled form of [al-simplex]{.node}, Statement 3, mean columns are semialgebraic and span, angular Hessians have upper and lower power bounds, and weights have a lower power bound. Uniformly over all such Hessians the bordered matrix is invertible by independence; minimising its singular value over these semialgebraic bounds and using the univariate argument of Statement 4 gives a power lower bound. Rescaling the cost is harmless: the pure concurrence attains zero and at least the concurrence $C$ of either contact, so $\operatorname{osc}f\ge F(C)\ge C^2/(6\ln2)$. These bounds yield H2 with $K$ a power of $1/v$, including its $K^{-4}$ far margin.

Cover the compact unitary group by finitely many smaller translated Cayley charts, each with a buffer in its larger chart. Haar probability has a smooth bounded density there. Polynomial slicing as in Statement 5 gives exceptional tube volume $O(u^\alpha)$ in each (in bounded Lebesgue slices omit the Gaussian density factor). Thus for a Haar rotation the probability $p_t$ of $\kappa>t$ is at most $C t^{-\beta}$ for some $\beta>0$, by the preceding power bound. Chart boundaries used for the argument are also polynomial zero sets. On the event $\|\sigma H\|_F<c_0$ for fixed sufficiently small $c_0$, the exponential has a bounded inverse Jacobian in a local chart. This already gives $O(\sigma^{-16}t^{-\beta})$ on that event.

One can also control the **entire** Gaussian rotation. For $0<\sigma\le1$ any centred nondegenerate Gaussian on the sixteen real Hermitian coordinates is dominated, up to a covariance-dependent constant, by a scalar-covariance Gaussian of scale $c\sigma$ after multiplying by $\sigma$. For the latter, write its eigenvalues as $\ell_j$ and eigenvectors as a unitary frame modulo phases and permutations. Its angular frame law is invariant and independent of $\ell$. Its eigenvalue density is proportional to
$$
 \sigma^{-16}e^{-\sum\ell_j^2/(2c^2\sigma^2)}\prod_{i<j}|\ell_i-\ell_j|^2 .
$$
Indeed differentiating $V\operatorname{diag}(\ell)V^\dagger$ in two real off-diagonal frame directions multiplies area by $|\ell_i-\ell_j|^2$ per pair, with the diagonal directions supplying $d\ell$. Repeated eigenvalues are null by the discriminant. For invariant volume on the unitary group the same differentiation with diagonal entries $e^{i\theta_j}$ gives angle density proportional to $\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2$ and the same invariant frame law, since diagonal phase directions have unit length. Normalise both densities; one may randomly order eigenvalues to use the whole torus. Wrapping the Gaussian eigenvalues modulo $2\pi$ gives torus density at most $C\sigma^{-16}$: sum the polynomial times the Gaussian envelope at $\sigma=1$ over lattice translates of a bounded angle cube. The sum converges uniformly.

Remove configurations where two unit eigenvalues are within chordal distance $\eta$. Their flat torus volume is $O(\eta)$ by integrating one angle and summing the six pairs. Off that set the Haar angle density is at least $c'\eta^{12}$. For any measurable event of Haar probability $p$, its full Gaussian-rotation probability is consequently at most $C\sigma^{-16}(\eta+\eta^{-12}p)$, also after a fixed translation of the event. Take $\eta=p^{1/13}$, and then $p=p_t$. This gives the unconditional bound $\Pr(\kappa>t)\le\min(1,C'\sigma^{-16}t^{-\beta/13})$. In particular $\mathbb E\log^+\kappa=O_\rho(1+\log(1/\sigma))$ for the actual exponential cut. Constants include the covariance and the fixed spectrum. This coarser exponent pays for all wraps of the exponential.
:::
:::

::: {.step .qed}

Perturb the target inside its support.

::: pf

For uniform noise in a three-dimensional Bloch ball of radius $\sigma$ contained in the interior, the probability of distance at most $s$ from the product chord line is at most $3s^2/(2\sigma^2)$: intersect a cylinder of cross-section $\pi s^2$ with slices of total longitudinal length at most $2\sigma$. For isotropic Gaussian noise the transverse density gives $s^2/(2\sigma^2)$ before conditioning on physicality. On a compact interior subset with fixed distinct roots, $k,d,a,\lambda$ and the weights have positive lower bounds and $C\ge kd\,\operatorname{dist}(\bar{\mathbf r},\text{line})$. The previous power argument gives a power tail for $\kappa$ there, divided by the conditioning probability if applicable. The value can be much better conditioned than the Newton certificate. In the two-qubit formula $C=s_1(T)-s_2(T)$, each ordered singular value changes by at most $\|\Delta T\|_{\rm op}$ by the minimax characterisation. Also $F'(C)\le1/\ln2$ since $\operatorname{atanh}(t)\le t/\sqrt{1-t^2}$ (differentiate at zero). Thus the formula value changes by at most $2\|\Delta T\|_{\rm op}/\ln2$ even at a root collision. This exact value shortcut and the chord preparation are already available on these states. Their measured tails diagnose the exchange certificate, not intrinsic hardness of two-qubit formation. On a fixed double-root support state noise leaves the double root in place. At full rank the maximally mixed orbit is a point, and every product ray is a contact of its zero field. Pure entropy has no finite normal Hessian at those rays. Generic regularity in a smooth manifold sense on arbitrary high-dimensional formation orbits remains open; definability involving logarithms alone supplies neither these constants nor a power condition theorem.
:::
:::
:::


::: {.statement title="8. What an additive tolerance says about separability"}

Define $\Delta=\inf_{\eta\ {\rm separable}}\|\rho-\eta\|_1$ using the **full** trace norm. Then $E_F(\rho)\ge\Delta^2/(2\ln2)$ bits. A preparation costing at most $\varepsilon$ immediately certifies $[0,\varepsilon]$. These facts locate low positive values; they do not imply that all hard certificates occur in a thin shell.
:::

::: proof

::: {.step #p8-s1}

Compare a preparation to a separable state.

::: pf

For each pure atom, dephase its projector in its Schmidt product basis to obtain a separable $\eta_i$. The base-two relative entropy from the pure atom to $\eta_i$ equals its entropy of entanglement by direct substitution. Ruskai, Theorems 6–7, gives joint convexity and monotonicity under partial trace, hence under measuring a projection (record the outcome by an isometry and discard the input). For $\eta=\sum p_i\eta_i$, the prepared cost is at least $D_2(\rho\|\eta)$. Measure the positive spectral subspace of $\rho-\eta$. The two outcome probabilities differ by $\|\rho-\eta\|_1/2$. For fixed reference probability $q$, the binary relative entropy in natural logs as a function of $p$ has zero value and slope at $q$ and second derivative $1/[p(1-p)]\ge4$. Thus $D_2(\rho\|\eta)\ge\|\rho-\eta\|_1^2/(2\ln2)$, with endpoints by limits. Infimise over preparations.
:::
:::

::: {.step .qed}

Bound the shell under additive state noise.

::: pf

For a full-dimensional additive Gaussian on the trace-one Hermitians there is a uniform bound without a symmetry assumption. Take orthonormal traceless coordinates of dimension $L=(d_A d_B)^2-1$ and let $K$ be the compact convex separable set. A physical state with $0<E_F\le\varepsilon$ lies outside $K$ (a zero-cost law is a product law, and the minimum is attained) but within Hilbert–Schmidt distance $t=\sqrt{2\ln2\,\varepsilon}$, by step 1 and $\|\cdot\|_2\le\|\cdot\|_1$. Its coordinates belong to $(K+[-t,t]^L)\setminus K$. Build the enlarged body by successively adding one axis segment $[-t,t]e_j$. Every section parallel to $e_j$ of the preceding convex body is an interval, a singleton or empty. Thickening adds at most $2t$ in length to each section. Conditional on the other coordinates, the coordinate Gaussian has density bounded by $1/(\sigma\sqrt{2\pi})$ for independent variance-$\sigma^2$ noise. Summing the increments proves
$$
 \Pr(0<E_F\le\varepsilon\mid\text{physical})
 \le \min\!\left(1,\frac{2L\sqrt{2\ln2\,\varepsilon}}
              {\sigma\sqrt{2\pi}\,\Pr(\text{physical})}\right).
$$
The mean of the Gaussian is arbitrary. One may replace $L$ by the affine dimension of a model when the distance to its own separable subset satisfies step 1 there. Intersecting a support subspace after taking a distance does not automatically have this property. The estimate can be weak in large dimension or near positivity loss.

On the isotropic line $\Delta=2(F-1/d)_+$. The overlap measurement separates a point above $1/d$ from any separable state by at least this much, since a product overlap is at most $1/d$. The boundary isotropic state attains the distance by its two orthogonal blocks and is separable by [al-simplex]{.node}, Statement 16. For scalar parameter noise of density at most $B/\sigma$ on $[0,1]$, the event $0<E_F\le\varepsilon$ has probability at most $(B/\sigma)\sqrt{\varepsilon\ln2/2}$. Known product preparations close the zero side at once. A verifiable separating field gives a positive lower bound on the other side, but its existence alone neither supplies an approximately optimal field nor an upper preparation. Beyond the specified noise models a uniform shell estimate is impossible: a unitary orbit of a separable maximally mixed state is a point, and a noise law may lie entirely along a level surface. Hardness conditional on $E_F\gg\varepsilon$ or on $E_F\asymp\varepsilon$ remains a separate algorithmic question.
:::
:::
:::


::: {.statement title="9. When a margin controls rank"}

A margin and a dimension-independent Lipschitz bound alone still allow exponentially many value queries for global pricing. Even for a bounded two-body purity observable with a positive margin, the universal boson test can need $N>\sqrt r$. Other algebraic certificates can be short for the very same cost.
:::

::: proof

::: {.step #p9-s1}

Hide one well.

::: pf

Fix a projector-distance radius $h<1/8$ and a smooth radial bump supported on an $h$-cap with peak one. For instance use a fixed smooth function of $(1-\operatorname{tr}PP_0)/h^2$. The disjoint-cap packing has size at least $(2h)^{-n}$: a maximal $2h$-separated set covers by $2h$-caps, of mass $(2h)^n$. On the rebit use the explicit circle cap fraction instead. A constant positive slack and its modifications by twice that constant times one bump agree at every query outside the changed cap. With a uniformly hidden cap, at most $j$ out of the packing can be detected by $j$ queries along the constant-data transcript, including for random coins after averaging. Distinguishing the two signs with bounded error needs order the packing size. Peak, margin on the constant instance, and Lipschitz bound are fixed. This is a pricing-oracle lower bound, not a lower bound against algorithms given a symbolic polynomial.
:::
:::

::: {.step .qed}

Test an explicit symmetric-power hierarchy.

::: pf

Take $V=\mathbb C^s\otimes\mathbb C^s$, $r=s^2$. The two-copy observable $G=\mathrm{Swap}_A+I/4$ has norm at most $5/4$ and pure symbol $\operatorname{tr}\rho_A^2+1/4>1/4$. For each $2\le N\le s$ choose a normalised antisymmetric $N$-particle vector on each local factor. Their tensor product is symmetric under simultaneous permutations, and every pair swap on the first factor acts as $-I$. The averaged pair lift of $G$ therefore has expectation $-3/4$ in this boson state. A bound on $N$ depending only on the slack margin and norm is false for this hierarchy. At $N>s$ the matrix dimension already exceeds any fixed power of $r$ along this sequence. In contrast, the cost itself is a sum of squares of the entries of the one-party marginal plus $1/4$, a directly checkable polynomial-size certificate. For an explicitly supplied sum-of-squares decomposition of degree fixed in advance, coefficient matching and Gram positivity likewise give polynomial work in the number of degree-bounded monomials. A uniform polynomial or quasi-polynomial certificate for all entropy minorants or all positive fixed-degree symbols, allowing other hierarchies, remains open here.
:::
:::
:::


::: {.statement title="10. A literal random-column pivot count"}

On the rebit draw $M$ independent uniform rays and set $f(n)=n_x^2$. Move the mean along $(x,0)$ for $-1/2<x<1/2$, solving the finite preparation LP by continuing its optimal basis. The expected number of basis changes on the feasible part of this segment is $\Theta(M)$. On the complex qubit with Haar rays, the same cost and the diameter $(x,0,0)$ also give $\Theta(M)$ expected basis changes. These are right-hand-side pivots, equivalently changes of optimal dual vertex along a specified objective line. They disprove the proposed sublinear bound for general roof shadows of this kind.
:::

::: proof

::: {.step #p10-s1}

Force a breakpoint in a short interval.

::: pf

For every feasible point the finite value $V(x)\ge x^2$ by Jensen. Take a block $[a,a+h]$ in $[-1/2,1/2]$ with midpoint $u$. If $V$ is affine across the block, then $V(u)\ge u^2+h^2/4$. It suffices to find a preparation at $u$ with all its $x_i$ within $h/4$ of $u$, since its cost is $u^2+\operatorname{Var}(x_i)\le u^2+h^2/16$. On each side of $u$ take the $x$-windows $(u-h/4,u-h/8)$ and $(u+h/8,u+h/4)$. On the circle require one point of each sign of $n_y$ in each window. On the sphere require in each window one point in each of three azimuth sectors of half-angle $\pi/12$ about $0,2\pi/3,4\pi/3$. In either case their transverse vectors surround zero: no open or closed half-plane contains the three sectors' chosen directions, as every cyclic angular gap is strictly less than $\pi$. Convex averaging gives a point on the axis within each window. Mixing the two points prepares its midpoint $u$ exactly.
:::
:::

::: {.step #p10-s2}

Count actual crossings.

::: pf

Each prescribed cell has probability at least $c h$ with an absolute $c>0$: on the sphere $x$ is uniform on $[-1,1]$ and azimuth is uniform independently; on the circle its arcsine density is at least $1/\pi$ before conditioning on sign. Two additional fixed sets of such cells in $(-0.9,-0.6)$ and $(0.6,0.9)$ guarantee feasibility of the whole segment. A union bound gives failure probability at most $6e^{-cMh}+6e^{-c'M}$ after reducing constants. Take $h=C/M$ with a sufficiently large absolute $C$. Each full block then contributes a breakpoint with probability at least $1/2$ for all large $M$. The strict midpoint inequality places it in the interior, so the counts add. An affine master value for a fixed basis must change basis at a breakpoint. Almost surely the lower facets are simplices: a fixed affine hyperplane cuts the lifted circle or sphere in a null set unless it contains it all, which the functions $1,n_i,n_x^2$ being linearly independent excludes. Successive points give affine independence by conditioning. On the rebit a triangulation of the convex $M$-gon has $M-2$ triangles, and a line visits each convex triangle at most once. Thus the rebit upper bound matches. On the sphere each generic crossing of a common triangular face is one parametric simplex pivot; accidental passage through lower-dimensional faces has probability zero by the continuous angular and longitudinal laws (a line meets an edge only when its two transverse vectors are collinear). Nothing here bounds a prescribed cold start and pivot rule for one fixed target. The ambient-rotational halfspace ensemble in the Borgwardt shadow bound has different hypotheses. Even for Haar rays, the added coordinate $n_x^2$ fixes a preferred axis.
:::
:::

::: {.step .qed}

Localise all optimal qubit bases meeting a short block.

::: pf

Divide the target diameter into $O(M)$ blocks of width at most $1/M$ about midpoints $a$. Set $s=k/M$ for $2\le k\le\lfloor M/8\rfloor$. Call this scale occupied if the six azimuth sectors in step 1 have a point each in the two windows $[a-2s,a-s]$ and $[a+s,a+2s]$ (three per window). Its failure probability is at most $6e^{-c k}$. In each window, for each transverse vector $v$, some selected point has $v\cdot n_\perp\ge c_0|v|$ with $c_0=1/10$: the transverse length is at least $\sqrt{1-(3/4)^2}$ and some azimuth is within $75$ degrees of $v$. Both transverse triangles surround zero, so the block is feasible.

Fix a target $x$ in the block and an optimal affine field there. Subtract the tangent plane $x^2+2x(n_x-x)$ and write the difference as $e+B(n_x-x)+v\cdot n_\perp$, where $e=V(x)-x^2\ge0$. Use the occupied window on the uphill side for $B$, and in it the selected point with the preceding transverse inequality. Feasibility at that ray gives
$$
 e+|B|s/2+c_0|v|\le9s^2 .
$$
At any *active* ray equality of field and price now forces $(n_x-x)^2\le9s^2+18s|n_x-x|+90s^2$. Thus all its basic columns have $|n_x-a|\le26s$. If $N_k$ counts rays in this last window, at most $N_k^4$ different bases can meet the block on this event. Each optimal simplex has a convex domain of right-hand sides, so is visited at most once.

Take the first occupied $k$. For $k>2$ the probability of first success there is at most $6e^{-c(k-1)}$ whether or not the window events are independent. $N_k$ is binomial with mean at most $26k$ since the Haar longitudinal coordinate is uniform. Its eighth moment is $O((1+k)^8)$ by expanding in factorial powers. Cauchy–Schwarz bounds the expected contribution of first success at $k$ by $O((1+k)^4e^{-c(k-1)/2})$; the initial scale has an absolute moment bound. With no success even at the last scale the contribution is at most $M^4$ times its exponentially small probability. Hence each block has bounded expected basis count and the entire segment has $O(M)$ expected pivots. Together with step 2 this gives the matching qubit result.
:::
:::
:::




::: {.statement title="11. A solvable low-degree perturbation"}

On the Bloch circle or sphere take $f(n)=c+l\cdot n+n^\mathsf TQ n$. If the lowest eigenvalue has separation $\Delta>0$ from the next and the mean $m$ is interior, its two contacts and field follow from one symmetric eigensolve. On the real circle write the trace-free part as $\left(\begin{smallmatrix}a&b\\b&-a\end{smallmatrix}\right)$. Independent coordinate noise of variance $\sigma^2$ gives $\Pr(\Delta\le u)\le u^2/(8\sigma^2)$ at every centre. At the repeated-eigenvalue centre the exact probability is $1-e^{-u^2/(8\sigma^2)}$.
:::

::: proof

::: {.step #p11-s1}

Lower the quadratic to its tangent.

::: pf

Put $S=Q-\lambda_1 I$ and let $v$ be a unit lowest eigenvector. The slack of the affine tangent on the unit sphere is $(n-m)^\mathsf TS(n-m)$, with the constant $\lambda_1$ accounted for by $|n|^2=1$. The endpoints have the same transverse coordinates as $m$ and longitudinal coordinates $\pm a_0$, $a_0=\sqrt{1-|m_\perp|^2}$. Their weights are $(1\pm m\cdot v/a_0)/2$. The transverse squared distance times $\Delta$ is a slack floor; tangent curvature at contact is at least $2\Delta a_0^2$. The margin outside radius $s_0$ is at least $\Delta s_0^2/(1+4/a_0^2)$ by the square-root argument of Statement 7. These and the two independent columns give H2 after normalisation. At a repeated lowest eigenvalue the eigensolver still attains the value using any lowest direction, despite the infinite isolated-contact condition.
:::
:::

::: {.step .qed}

Compute the small-ball law.

::: pf

Here $\Delta=2\sqrt{a^2+b^2}$. Integrate the maximum two-dimensional Gaussian density over a disc of radius $u/2$. At the central draw polar integration gives the exact formula. This is a tail for a dimensional gap. If the quadratic is the entire cost on the circle, normalising by its oscillation cancels this radial scale. A fixed nonzero linear term keeps the overall cost scale nonzero near $\Delta=0$, so a small gap then really does impair normalised contact curvature. This illustrates both an actual condition tail mechanism and a case where an analytic solver avoids its cost.
:::
:::
:::


## Average work and five-degree internal noise

::: {.statement title="12. Expected work to a fixed tolerance"}

In the H3 polynomial model at fixed rank, coefficient basis and interior state, let $W_\varepsilon$ be the deterministic threshold-exchange work bound at normalised tolerance $\varepsilon$. Set $A=21n(D+2)$ and $\alpha=1/(Aq)$ with $q\ge1$ from Statement 5. There is a solver for the perturbed input with expected work
$$
 O\!\left(\log\log(e^e/\varepsilon)+
       \min\{W_\varepsilon,(1+C/\sigma) W_\varepsilon^{1-\alpha}\}\right)
$$
in the real-oracle model. Constants can be very large. An unknown input has no part in choosing the successful threshold.
:::

::: proof

::: {.step #p12-s1}

Race a coarse-to-local solver against a deterministic certificate.

::: pf

On a fixed finite polynomial space, modulo constants, oscillation is a norm. Its unit sphere is compact, so the global derivative bounds of the normalised costs are bounded uniformly. The fixed $\lambda$ bounds all seed multipliers. Using the explicit unconditional cover and LP enumeration at tolerance $\varepsilon$ gives $W_\varepsilon=O_{r,k,\rho}((1+1/\varepsilon)^{n(D+2)})$. Statements 2–3 give $T_0=O_{r,k}((1+K)^A)$ since $h^{-1}=O_r(K^{21})$, the archive size is $O(K^{21n})$, and $N(u_0)=O_r(K^{6n})$. Candidate tests that use generic quantifier elimination for a variable-size formula would require extra work; here the dimensions and degree are fixed, and jet bounds on compact polynomial charts can instead be evaluated from the coefficients. Guesses $K=2^j$ through a valid guess cost a geometric sum of these budgets. Stop each failed check at its budget; the only branch doing arbitrarily fine local refinement has already established the validation inequalities. Interleave this solver with the unconditional one, alternating units of work. Its running time is bounded by a constant times $\log\log(e^e/\varepsilon)+\min(W_\varepsilon,C_0(1+\kappa)^A)$.
:::
:::

::: {.step .qed}

Integrate the truncated tail.

::: pf

For $x$ above a fixed dimensional constant, Statement 5 bounds $\Pr(C_0(1+\kappa)^A>x)$ by $\min(1,C'/(\sigma x^\alpha))$. Integrating from zero to $W_\varepsilon$ and using $0<\alpha<1$ gives the assertion. This saves an exponent over this particular worst-case bound when the requested accuracy becomes sufficiently fine at fixed $\sigma$. It does not assert an untruncated expected setup cost or an advantage over an exact symbolic algorithm.
:::
:::
:::


::: {.statement title="13. A uniform internal randomisation for every bounded-degree polynomial input"}

Fix $r$, a full-rank target, a maximum original degree $k_0$, and an original coefficient norm bound one. Independently perturb just the coefficients of degree at most **five**. A finite, bounded distribution of such perturbations gives an original-input interval of width $\varepsilon$ with expected
$$
 O_{r,k_0,\rho}\bigl((1+1/\varepsilon)^{Aq_0}
       +\log\log(e^e/\varepsilon)\bigr)
$$
oracle work, for some effective finite $q_0$. One may take the smaller work bound by racing unconditional exchange. There is also almost-sure regularity with continuous fifth-degree noise on any fixed $C^3$ base cost. No comparable regularity theorem for an arbitrary continuous base follows from adding smooth noise.
:::

::: proof

::: {.step #p13-s1}

Construct the noise table before seeing the input.

::: pf

Write $f_b$ for an original cost and $g_z$ for the complete degree-five perturbation family with $p_5$ independent coordinates. For every $b$ and every $\sigma>0$ the two incidence arguments of Statement 4 apply to $f_b+\sigma g_z$, because only the jets of the perturbation were needed. The projection in $z$ is contained in the zero set of a nonzero polynomial of degree at most $E$, uniformly in those fixed parameters: use the elimination degree bound there with $k=\max(k_0,5)$ and $p=p_5$, discarding identically zero factors **after specialising** $b,\sigma$. No homogeneity in $z$ is required. In each coordinate use $L>4E$ equally spaced points in $[-1,1]$ and pick them independently. A nonzero polynomial of degree $E$ vanishes on at most the fraction $E/L$ of the product grid. For the induction, take its leading coefficient of degree at most $E-j$ in the other variables, where $j$ is its degree in the last variable. Outside the leading coefficient's zero set at most $j$ last-coordinate choices vanish. At least three quarters of grid choices are therefore regular for every base and scale.
:::
:::

::: {.step #p13-s2}

Make the good quantile uniform, including near bad bases.

::: pf

At fixed $\sigma>0$ each base has at least three quarters finite conditions. Pick those good grid points. By Statement 1 they still have bounded conditions for all sufficiently close bases and scales. A finite subcover of the compact original coefficient ball gives a finite uniform upper bound for the median condition, locally in $\sigma$. The supremum over bases of the median of this finite table is semialgebraic in $\sigma$ by the explicit real formulas in Statement 4, including cost normalisation. Taking $1/(1+\text{supremum})$ and using the univariate polynomial argument of that statement shows the median is at most $C_0\sigma^{-q_0}$ for $0<\sigma\le1$. All grid and elimination sizes are finite and depend only on the stated parameters; this construction sacrifices any practical size to obtain uniformity without estimating tube constants for individual affine slices.
:::
:::

::: {.step .qed}

Transfer to the input, and locate the smoothness requirement.

::: pf

Take $\sigma=\min(1,\varepsilon/(4B_5\sqrt{p_5}))$ with $B_5$ the sup norm of the degree-five basis vector. Statement 6 transports each successful interval at inner width $\varepsilon/2$ and geometric restart bounds the cost by twice the median cap, up to doubling overhead. The perturbed oscillation is uniformly bounded above. Vanishing oscillation can be handled directly by testing polynomial coefficients. For a fixed $C^3$ base, the incidence maps for first jets are smooth enough for the level theorem; the marked-Hessian map is $C^1$, with freely variable symmetric Hessian. The dimension argument alone thus gives a null bad set for continuous-density noise. A finite success quantile and restart exist for that base and scale if its modulus and jet bounds are available; the semialgebraic power proof no longer applies. For a counterexample on the circle, take the distance in Bloch chord length to the two horizontal poles, at mean zero. Fit an affine function of the horizontal coordinate to the values of a small Lipschitz perturbation at the two poles. The residual perturbation is zero at each pole and has Lipschitz constant at most twice that of the perturbation (the fitted slope is at most that constant). Thus the original distance dominates the residual if that constant is below $1/2$. Exactly the same poles remain contacts with a corner for any such smooth perturbation. Internal noise cannot enforce H2 for this continuous input.
:::
:::
:::


## On the circle

The mean is a point in the disc. Use the Bloch angle, projector column $(1,\cos\theta,\sin\theta)$ and at most three positive columns. For Statements 1–3 the unknowns are the angles, weights and three plane coefficients. Distinct simple quadratic wells have one positive second derivative each. A contour outside their arcs costs $O(h^{-1})$ values, with the packing count $\lfloor\pi/(2\arcsin(h/2))\rfloor$. For a trigonometric cost a Fejér–Riesz square for the final slack provides an exact alternative to this contour ([rb-toeplitz]{.node}, Statements 1, 3–4). Statements 4–6, 12–13 use $D=3,n=1$ and the real trigonometric coefficient family through harmonic five. The explicit two-coordinate perturbation in Statement 11 already has a quadratic small-ball exponent for the simple quadratic chord of [rb-closed]{.node}, Statement 1. In Statement 7 the real subcircle can cut a contact chord in a different plane; for the real canonical two-qubit subspace the appropriate cost and chords are those of [rb-formation]{.node}, Statement 1. A fixed real root line intersected by planar disc noise has a strip probability of order $s/\sigma$, since the area of its intersection with a radius-$\sigma$ disc is at most $4s\sigma$. Statement 8 still applies to allowed separable laws with the Schmidt dephasing in a real Schmidt basis. Statement 9's black-box obstruction costs order $1/h$ on the rim; the antisymmetric tensor example needs increasing rank. In Statement 10 a random inscribed polygon with the smooth price $n_x^2$ has linearly many expected optimal-basis changes along its horizontal diameter.

## On the sphere

The mean is a point in the ball, the column is $(1,n_x,n_y,n_z)$, $D=4,n=2$, and each contact has two angular coordinates. Statements 1–3 replace arc exclusions by cap exclusions at spacing fixed by the margin ($O(h^{-2})$). Axial symmetry can leave a latitude of contacts or reduce it to one orbit. For Statements 4–6, 12–13 degree-five functions of the three Bloch coordinates are sufficient for the complete jet argument. These rows come from one sphere rather than a rotationally invariant distribution in the space of lifted columns. Statement 10 gives a matching linear expected basis count even here. Statement 11 reduces a quadratic to a lowest-eigenvalue chord ([rb-beyond]{.node}, Statement 1). The sphere is also exactly a rank-two quantum support: Statement 7 gives the rank-two formation interpretation, the two distinct product marks and the codimension-two cylinder, as in [qb-formation]{.node}, Statements 1–2. The separable part of such a support is the product chord segment if the two marks are distinct, because all product vectors in the support must be one of its roots. The distance in Statement 8 is to the full separable set and may also use states outside this support. For fixed two modes the boson dimension is $N+1$; Statement 9 makes a rank-growing obstruction only when the number of modes grows.

## What was measured

[The study](../src/al-smoothed/study.py) draws a rebit quadratic at a repeated eigenvalue with the fixed linear term $2n_x$, a global Gaussian cut of the support spanned by $|00\rangle,|11\rangle$ at spectrum $(0.65,0.35)$, and a uniform perturbation of the Bloch mean inside that same support. Both formation draws start on the product chord. The original state and its rotated version have identical spectrum in the cut model. Only the within-support draw changes the spectrum. The seed, sample sizes, thresholds, exceedance counts, quantiles and base revision are in [the numerical record](../runs/al-smoothed/tails.json).

The plotted statistic is a sufficient geometric condition for these families. On the rebit use $\Lambda=\max(1/\lambda,1/w,(4+\Delta)/\Delta)$, with the comparison scale $4+\Delta$ for the oscillation. The linear term guarantees oscillation at least four and the quadratic part gives oscillation at least $\Delta-4$, so the comparison scale is within a factor three of the true oscillation. On formation use $\Lambda=\max(1,1/\lambda,1/w,1/k,1/d,1/a,1/C)$ in the notation of Statement 7. There $\kappa\le C_0\Lambda^{q_0}$ by its jet and bordered-system estimates. The same proof is simpler on the rebit using Statement 11 and polynomial jets. Thus these are measurable sufficient conditions; their numerical quantiles do not estimate the large unknown exponent or the infimum in H2. The record separately gives the inverse of the smallest among the weight, curvature, Newton singular value, eigenvalue and explicit margin divided by squared radius, also including $C$ for entropy. It uses Hilbert–Schmidt coordinates $(1,n)/\sqrt2$ and unit Bloch-angle tangents, with entropy measured in bits. Fixed coordinate changes alter constants.

![Empirical upper tails of the geometric condition on the three input models. Each point gives the fraction of draws at or above the indicated threshold. Zero counts are omitted on the logarithmic axis.](../runs/al-smoothed/tails.svg){#fig-smoothed-tails}

The raw rebit check counts $\Delta\le\sigma$, of exact probability $1-e^{-1/8}$. For a ball centred on the product line, the cylinder probability of transverse radius $s\le\sigma$ is exactly $1-(1-s^2/\sigma^2)^{3/2}$ by integrating $2\sqrt{\sigma^2-r^2}\,2\pi r\,dr$. The study uses $s=\sigma/3$ and compares to the upper bound $1/6$ in Statement 7. Frequencies are observations and carry binomial sampling variation. Near the upper tails the number of exceedances matters more than a fitted line. The unconditional cut bound has unknown constants; the observed slope does not verify its exponent.

Each row uses 768 draws per model at seed 392043. The entries in the three condition columns give the median and 99th percentile of the geometric statistic.

| Noise scale | Rebit | Rotated cut | Perturbed mean | Rebit gap hits | Cylinder hits |
|---:|---:|---:|---:|---:|---:|
| 0.02 | 86.8 / 677.5 | 101.5 / 718.8 | 81.2 / 546.7 | 103 | 122 |
| 0.08 | 22.8 / 147.6 | 24.2 / 288.9 | 19.9 / 129.9 | 94 | 103 |
| 0.2 | 9.5 / 71.7 | 9.5 / 68.1 | 8.0 / 62.7 | 92 | 119 |

The second experiment continues the finite master along the feasible part of its diameter. These are counts of optimal-basis transitions, including only breakpoints strictly inside the target segment.

| Haar columns | Mean rebit pivots | Mean qubit pivots | Draws per space |
|---:|---:|---:|---:|
| 32 | 10.04 | 16.54 | 24 |
| 64 | 21.00 | 34.38 | 24 |
| 128 | 43.67 | 64.96 | 24 |
| 256 | 84.33 | 126.75 | 24 |

For the local run the one-time far check evaluated 15,030 mesh centres. The 3 Newton updates reduced the numerical interval width from 0.00624 to 1.1e-16. The smallest carried far floor was 0.005229. The exact roof is 0.09.

[The rational perturbation check](../src/al-smoothed/transport.py) uses a complete real degree-five basis on the circle. It draws bounded coefficients, solves the perturbed finite-master problem, subtracts a rigorous sup-norm allowance from the lower endpoint, and recomputes the original cost of the same preparation. The independent Bernstein checker re-prices on the original circle and verifies its exact mean. Both original and perturbed certificates for each seed appear in [the transported intervals](../runs/al-smoothed/transport.json); the original reference value is the exact quadratic chord value. This small grid tests interval transport and makes no numerical claim about the enormous grid-size bound in Statement 13.

[The local demonstration](../src/al-smoothed/local.py) uses one angular mesh, a near-ball Hessian estimate, a field-drift allowance and a two-by-two spectral mean repair. It logs every interval, residual and carried margin for a rebit with known exact roof. Its arithmetic is floating point. [The independent checks](../test/al-smoothed/test_conditions.py) compare its Jacobian to finite differences and its endpoints to the exact roof, differentiate physical Schmidt entropy for the curvature check, recover concurrence separately by the spin flip, compare lifted facets with independent finite LP solves, verify the Hermitian part of the unwhitened multiplier and test exact degree-five jet interpolation at a dependent fourth projector. Reproduce the [local run](../runs/al-smoothed/newton.json) and the study with the commands in their headers. The [plot script](../src/al-smoothed/figure.py) reads only the saved tail table. Run the tests from the repository root with the following command.

~~~sh
bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-smoothed
~~~

## Prior work

The gap, bordered system, packing bound and deterministic global pricing are [al-simplex]{.node}, Statements 1, 3–5. Flinth, de Gournay and Weiss, Theorem 3.11, give local exchange-rate results under nondegeneracy for their total-variation problem. Jongen, Twilt and Weber, Theorems 2.3–2.4 and the reduction principle after Definition 2.5, address stability of semi-infinite feasible sets; their genericity varies constraint functions in an ambient function space. Here the exact barycentre, finite degree-five jet family and the continued global pricing proof need separate arguments. The quantitative recruiting, cap reuse and smoothed bounds above are those arguments.

The spherical tube input is Bürgisser, Cucker and Lotz, Theorem 1.1. The transfer to an offset Gaussian uses the cap mixture in Statement 5. The elimination input is Basu, Theorem 2.27. Nie and Ranestad, Proposition 2.1 and Theorem 2.2, count critical solutions of generic polynomial optimisation systems. The Hermitian field appears at many linked constraints here, and a degree for a generic KKT solution is not the degree of the exceptional-input hypersurface. Bonnet, Dadush, Grupel, Huiberts and Livshyts, §1 before Theorem 1, describe Borgwardt's bound for rotationally symmetric random halfspace normals; their Theorem 1 concerns the resulting polytope diameter. Statement 10 deals instead with the specified right-hand-side path of the finite roof master. The local copies and the passages read are indexed in [the algorithm bibliography](../refs/NEW-algorithm.md).

## Open questions

For scalar pure costs, degrees two through four may admit general-rank genericity with weaker interpolation hypotheses. The efficient exponent and constants for polynomial smoothing, and a practical estimate of the one-time far cost for generic entropy, remain open. On the unrestricted two-qudit formation problem at local dimensions 20–100 there is no typical running-time theorem here. A precise next question is whether, on full-rank non-absolutely-separable unitary orbits, a stratified condition covering nonsmooth product contacts and families of optimal laws has a power tail under small global rotations. The rank-two proof relies on two product roots and fails as soon as their chord ceases to describe the preparation. A bound for the pivot rule of a specified solver at one fixed target is a different question from the solved diameter-path example. For a fixed degree and exact algebraic coefficients, even the unsmoothed roof admits real quantifier elimination: existentially quantify at most $D$ projectors and their weights for a feasible upper law, and universally quantify a test ray for a feasible lower field. Equality of endpoints characterises the value by [al-simplex]{.node}, Statement 1. Exact elimination may be far more expensive than the numerical master; it rules out inferring a universal algorithmic lower bound from contact degeneracy alone.

## Proposed dictionary entries

None. The condition, noise scales and pivot path are specified locally.

## Is this the natural form?

For a certificate the costly object is the minimum over all rays. A positive margin lets one verify most of that minimum once. Exchange needs enough information to select representatives, whereas Newton needs accurate positions and a stable mean. The two demands set different scales. Keeping them separate gives a uniform result for every later tolerance on the same draw. For entropy the natural random input must also be specified: changing the mean on one support and rotating the physical cut give different exceptional sets, different exponents and different transport costs.
