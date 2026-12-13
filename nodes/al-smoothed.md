---
id: "al-smoothed"
title: "How many cuts before the contacts can be refined?"
status: "accepted"
depends: "[al-simplex]{.node}, [qb-formation]{.node}, [rf-continuity]{.node}, [rb-toeplitz]{.node}, [rf-flat]{.node}"
source: "nodes/al-smoothed.md"
---

Exchange only has to resolve the neighbourhood of each contact once. The useful stopping scale for exchange can be far coarser than the requested final accuracy. It can also be extremely small even when there are just two qubits. The results below distinguish a uniform-in-accuracy statement for one draw, a high-probability statement over draws, and a restarted algorithm returning bounds on the **original** input.

The reduced-matrix entropy certificates and the full-rank $d=20$ benchmark are in [al-lower]{.node}. For a regular instance, Statements 2–3 give a finite cut budget followed by quadratically convergent, certified refinement. For polynomial costs, Statements 4–6 and 12–13 turn this into probability and expected-work bounds, including an internal perturbation whose output certifies the original input. For formation, Statement 7 gives a power tail on every rank-two two-qubit orbit, and Statement 8 bounds the probability of low positive formation under additive state noise in any finite dimension. Statement 10 counts actual pivots in a random qubit model.

## What is counted

::: {.hyp #H1}

Work on a known support of rank $r\ge2$ and an interior mean $\rho$, with smallest eigenvalue $\lambda$. Set $D=r^2$ and $n=2r-2$ on complex rays, or $D=3,n=1$ on the rebit. Write $P=zz^\dagger$, $y_W=\operatorname{tr}WP$, $g_W=f-y_W$. Use the gauge $\min g_{W_*}=0$. Subtract $\min f$ and divide by $\operatorname{osc}f$ for the condition and tolerances below. A constant is solved directly. A supplied range and derivative bounds on a comparable fixed scale work with rescaled constants. Use Hilbert–Schmidt coordinates for Hermitians and Euclidean product norms for the finite systems. A price or jet evaluation is one oracle operation. For implementable certificates assume enclosable values, jets and valid upper bounds on their indicated moduli. Bit lengths, the cost of entropy and the cost of obtaining those moduli must be charged separately.

:::

Use charts $u\mapsto(z+u)(z+u)^\dagger/(1+\|u\|^2)$, $u\perp z$, in real orthonormal coordinates. At the centre the projector distance $\sqrt{1-\operatorname{tr}PQ}$ has unit infinitesimal scale. For $\|u\|\le1/4$ this distance to the centre is $\|u\|/\sqrt{1+\|u\|^2}$. The chordal Hilbert–Schmidt distance is $\sqrt2$ times the projector distance. Write $F(p,u,W)$ for the value equations $g_i=0$, the unweighted chart gradient equations $dg_i=0$ and the mean equation $\sum p_iP_i=\rho$. Its dimension for $m$ contacts is $q_m=D+m(n+1)$.

::: {.hyp #H2}

The following promise defines a condition number rather than requiring the solver to know the contacts. Call $K\ge100(D+1)$ admissible with $b=1/K$ if an optimal law has distinct contacts $P_i^*$, $m\le D$, exhausting the zeros, with weights, $\lambda$, and the smallest singular value of the projector column matrix all at least $1/K$.

Distinct contacts are separated by $12b$ in projector distance. The field has Hilbert–Schmidt norm at most $K$. Outside the open $b$-caps its slack is at least $b^4$. On chart balls of radius $4b$ centred within $b/10$ of the true contacts its chart Hessian is at least $I/K$.

In these charts the first two projector derivatives, the first two cost derivatives, the Hessian Lipschitz bounds for the slack, the norm and Lipschitz bound of $J=dF$, and $\|J_*^{-1}\|$ are bounded by $K$, the system bounds on a product-norm $b$-neighbourhood of the root. Allow the same projector and cost derivative bounds on the contact charts and a global Lipschitz bound $K$ on $f$.

All larger $K$ are admissible once one is: the newly exposed annulus has quadratic floor $\operatorname{dist}^2/(2K_{\rm old})\ge K_{\rm new}^{-4}$, and the local test domains shrink. Take $\kappa$ to be the infimum of admissible $K$, or infinity. Calculations may use a dyadic admissible upper bound. In particular the sensitivity $1/\lambda$ of the isometry field in [al-simplex]{.node}, Statement 12, enters before one counts any cuts.

:::

::: {.statement title="1. Finite and moving contacts"}

For a Lipschitz cost with locally Lipschitz second derivatives near the zeros, finite $\kappa$ is equivalent to isolated nondegenerate exhaustive contacts with a positive basic law and nonsingular contact system under H1. The property is open under locally $C^{2,1}$ and globally uniform cost perturbations with bounded moduli and small perturbations of the interior mean. A symmetry quotient suffices in the special case below. Statements 14–15 give a transverse condition, a gauge-fixed Newton theorem and the two-qubit family itself.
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


::: {.statement title="2. The master's own price localises all active rays"}

Use the projector sine distance. Choose $0<\mu\le1\le L$ with $\mu\,\mathrm{dist}(Q,S)^2\le g_*(Q)\le L\,\mathrm{dist}(Q,P_i)^2$ for every ray $Q$ and every true contact $P_i\in S$. These constants exist by Taylor expansion and compactness in H2. Write $a=\sigma_{\min}[P_i]$, $w=\min p_i$, and $\lambda=\lambda_{\min}\rho$. Let $b$ be a chart radius valid for curvature checks, $d_0=\min(\mathrm{sep}/5,b/4,1/8)$, and $R$ a Newton radius in charts centred at the chosen representatives, also at most $b/8,w/4$ and $1/(8\|J_*^{-1}\|\operatorname{Lip}J)$. Bounds uniform under these small chart displacements are used. Set
$$\begin{gathered}V=(L+1)/\lambda+(16/w+2/a^2)/\mu,\quad s=\mu d_0/4,\\
\xi_*=\min\{\mu d_0^2/2,\lambda s^2/(L+s),\mu w^2a^2/8,\lambda/(L+1),R^2/V\}.\end{gathered}$$
If the finite master has exact optimal multiplier $W$, upper priced column costs $b_j\ge f(Q_j)$, and a *global* proof $g_W\ge-\xi$ with $\xi<\xi_*$, **all** its positive rays cluster. One weighted representative per cluster, cluster masses, and $W-\xi I$ are in the Newton basin. A gap supplied by a different field gives only mass concentration. Worst case without a curvature or margin has no such stopping threshold.
:::

::: proof

::: {.step #p2-s1}

Use the support mean to control the field, including its off-diagonal entries.

::: pf

Put $H=W-\xi I-W_*$. The pricing inequality and upper quadratic growth imply $H\preceq L(I-P_i)$ for every contact. Write $B_i=L(I-P_i)-H\succeq0$, $P_i=z_i z_i^\dagger$. Complementarity gives $\operatorname{tr}W\rho=U_{\rm master}\ge R_f$ and $\sum p_i z_i^\dagger B_i z_i=R_f-U_{\rm master}+\xi\le\xi$. Since $Hz_i=-B_i z_i$,
$$\lambda\|H\|_F^2\le\sum_i p_i\|Hz_i\|^2\le(L+\|H\|_F)\xi.$$
Let $v$ be the positive root of $\lambda v^2=(L+v)\xi$. At every active column $g_W=f-b_j\le0$. For its nearest contact with distance $x$, $y_H(P_i)\le0$ and $y_H(Q)-y_H(P_i)\le2vx$ by trace norm. Hence $\mu x^2\le\xi+2vx$. At our threshold $v<s$; the right side is strictly smaller than $\mu x^2$ for $x\ge d_0$. An unrelated lower field cannot replace this use of complementarity: mixing an arbitrarily small amount of another preparation into an optimal law keeps its far rays positive.
:::
:::

::: {.step #p2-s2}

Cluster without guessing subsets.

::: pf

Join rays at distance below half the true separation. Intracluster distances are at most $2d_0$ and intercluster distances at least $\mathrm{sep}-2d_0$. With unknown separation try the distinct partitions of single-linkage clustering; at most $D$ occur on a positive basic law. The empirical second moment of distances to the true contacts is at most $\xi/\mu$: the law's true upper cost is at most $U_{\rm master}$ and $U_{\rm master}-R_f\le\xi$. Move every ray to its nearest contact. The mean shifts by at most $\sqrt{2\xi/\mu}$ in Hilbert–Schmidt norm. Thus the cluster masses satisfy $\|q-p\|\le\sqrt{2\xi/\mu}/a$, all at least $w/2$. Within each cluster choose its weighted medoid for **squared** distances (a sample closest to its weighted projector mean). Its squared distance to the true contact is at most twice the cluster mean of squared distances to that contact: the squared distance to the barycentre of the closest sample is bounded by the variance and use Cauchy–Schwarz. Therefore the sum of squared representative distances is at most $4\xi/(\mu w)$. Chart coordinates to the roots have norm at most twice the projector distance. Since $\xi<\lambda/(L+1)$ gives $v<1$, the squared joint error of field, weights and chart coordinates is bounded by $V\xi<R^2$.
:::
:::

::: {.step .qed}

Account for additions before refinement.

::: pf

Use the threshold exchange of [al-simplex]{.node}, Statement 4, with fixed threshold $\xi_*/2$, upper enclosure error $\xi_*/32$, field spread $B=4\sqrt D(1+\xi_*/32)/\lambda$ (the traceless dimension there is $D-1$), and $h=\xi_*/[16(\operatorname{Lip} f+B)]$. A new column is at least $h$ from every archived one. Disjoint caps give $A\le(2/h)^n$ additions (or $\pi/h$ on the circle) independent of the final tolerance. A separate price of $W$ must actually certify the coarse gap used above.
:::
:::
:::

::: {.statement title="3. Reuse the far certificate after Newton has settled"}

For regular finite contacts the real-arithmetic work is $T_0+\operatorname{poly}(q_D)\,O(\log\log(e^e/\varepsilon))$. Exact mean preparation and a verified lower field are returned. The following explicit bound distinguishes the expensive first price from all subsequent refinements. A uniform worst-case chart cover instead needs $N(\Theta(\varepsilon/(\operatorname{Lip}f+B)))$ price evaluations per global price.
:::

::: proof

::: {.step #p3-s1}

Polish before paying for the far test.

::: pf

For the true cluster tuple the Newton error obeys $E_{j+1}\le\|J_*^{-1}\|\operatorname{Lip}(J)E_j^2$: integrate the Jacobian on the segment to the root and bound the iterate's inverse by $2\|J_*^{-1}\|$. Stay inside the promised charts. Try all candidate partitions with fair bounded attempts; certify an inverse bound $M$, a Jacobian Lipschitz bound $H$, and a step length $\beta=\|J^{-1}F\|$ with $4MH\beta<1/2$ on the $2\beta$ ball. Taylor's integral bound and inverse perturbation then put every future iterate within $2\beta$ of this one and give $\delta_{j+1}\le MH\delta_j^2$ for step lengths. Positive weights can now be checked directly. Delay the far test until $2\beta$ is smaller than the available margin and curvature buffers. Quadratic convergence on the correct tuple reaches these *fixed* buffers. The starting radius consequently need not be multiplied by the far margin.
:::
:::

::: {.step #p3-s2}

Check the domain once.

::: pf

Use balls of chart radius $2b$ centred on the correct representatives (decrease $b$ initially to stay within the valid curvature patches). Outside these balls the distance from true contacts exceeds $b/2$; a mesh of radius $b/8$ still leaves a buffer. Put $\gamma=\mu b^2/16$ and let $c$ be the true near Hessian lower bound on enlarged near patches. For a late enough iterate, the near Hessian exceeds $3c/4$ and the remaining far centres have slack at least $2\gamma$. Check these directly, with a far mesh of radius $u=\min(b/8,\gamma/(4L_g),c/(8L_2))$ where $L_g$ bounds the slack Lipschitz constant and $L_2$ its near Hessian Lipschitz constant. A chart grid of spacing $u/\sqrt n$ suffices up to absolute chart factors. The rational projector chart has bounded third derivatives on $\|u\|\le1/4$ by differentiating its displayed formula; include this multiple of the field norm in $L_2$. Verify future field motion $2\beta$ times the respective projector value or second-derivative bounds fits inside half the verified margin and Hessian. Thus on all subsequent iterates the far slack is positive and the Hessian on near balls is at least $c/4$. The same explicit checks reject wrong partitions or certify them in their own right.
:::
:::

::: {.step .qed}

Close both endpoints and count the work.

::: pf

At iterate $j$ the least of the surviving far floor and $g_W(u_i)-2\|\nabla g_W(u_i)\|^2/c$ is a global price floor by integrating the near Hessian along each segment. For the upper law normalise weights, call its mean $M_0$, take $\Delta\ge\|\rho-M_0\|_{\rm op}$ and $\alpha=\Delta/(\lambda+\Delta)$. The positive remainder $\rho-(1-\alpha)M_0$ of trace $\alpha$ has a finite rank-one law by pivoted $LDL^\dagger$ (a zero diagonal of a positive matrix forces its row zero). A Frobenius upper bound for $\Delta$ and a lower bound for $\lambda$ suffice. This repair costs at most $\alpha$ on the normalised scale. Value and gradient residuals, mean correction, and thus the width are $O(\operatorname{poly}(K,q_D)\delta_j)$. One full local iteration uses $O(q_m^3+m C_{\rm jet}+r^3+rC_f)$ operations with supplied support. For formation $C_f=O(d^2r+d^3)$; verified entropy jets cost extra.

For explicit accounting set $K$ to an upper bound on $1/\mu,L,1/\lambda,1/w,1/a,1/d_0,1/R,1/c,L_g,L_2,\operatorname{Lip}f,1/b,\|J_*^{-1}\|,\operatorname{Lip}J$, the chart bounds above, and $2$. This geometric index and H2 are finite on the same instances; the algebraic envelope arguments below may bound either by changing the power $q$. Write each term before replacing it by $K$: $\lambda s^2/(L+s)\ge1/(32K^6)$, $V\le20K^3$ and the other terms are at least $1/(32K^6)$. Thus $\xi_*\ge1/(32K^6)$; $h^{-1}=O_r(K^7)$ and $u^{-1}=O_r(K^4)$. If one counts inverse Jacobian and its Lipschitz constant separately instead of supplying $R^{-1}$, the quadratic-basin term costs at most one extra power here ($R^{-1}=O(K^2)$). Put $N(s)=r(1+\lceil16\sqrt{n+1}/s\rceil)^n$ and $a_0=2r(D-1)+\lceil A\rceil$. A one-time bound, up to fixed dimension factors, is
$$ (a_0+1)[\tbinom{a_0}{D}(a_0+1)D^3+N(h/4)]
   +D(q_D+1)^3[N(u/C_n)+O(\log(2+K))]. $$
Here $C_n$ covers coordinate grid distortion. The last term covers polishing to the fixed margins with bounded attempts per partition; stop a failed trial after the budget guaranteed by the stated regularity constants. Dyadic guesses and fallback uniform exchange suffice if the bounds are unknown. This is a proof using LP basis enumeration and derivative enclosures. It counts arithmetic operations with unit-cost real scalar operations and separately priced oracles. The old entropy cover already exceeded 500 seconds on two qubits at tolerance $1/4$ in Review A of al-simplex; that experiment measures an actual global pricing call. Bit complexity still includes writing the answer's digits.
:::
:::
:::


## Perturbing polynomial costs

**Terms used in the probability estimates.** An algebraic cone is the zero set of homogeneous polynomials; proper means it omits some directions. A semialgebraic set is given by finite combinations of polynomial equalities and inequalities. Quantifier elimination rewrites a projection or a universal condition on such a set in the same form. For instance the Bloch sphere has $n\cdot n=1$. At a regular level the constraint derivative has full rank; a stratum is a smooth piece on which such ranks are fixed. The power bound for a positive one-variable semialgebraic function near a zero is the elementary Łojasiewicz growth estimate used below. Projective sine distance between nonzero vectors is $\sqrt{1-|\langle a,b\rangle|^2/(\|a\|^2\|b\|^2)}$. Haar probability is invariant volume on a compact group; the Cayley coordinates identify nearby unitaries with Hermitian generators. Weyl's eigenvalue density is the eigenvalue/frame change of variables derived in Statement 7. A real analytic function equals its convergent Taylor series locally; on a connected analytic manifold a nonidentically-zero analytic function has null zero set, by slicing at the first nonvanishing derivative. A sum of squares is an identity $p=\sum|q_i|^2$, equivalently a positive semidefinite coefficient Gram matrix in a chosen monomial basis. The lower convex hull consists of faces visible from below; simplicial faces project to a triangulation. Following successive optimal dual vertices along a line of objectives is the shadow-vertex or parametric simplex method; a pivot crosses a common facet. The Rayleigh law is the length of two independent equal-variance centred real Gaussians.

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

Bürgisser–Cucker–Lotz, Theorem 1.2, bounds the uniform probability of $d_Z\le u$ in a spherical cap of angular radius $\theta\le\pi/2$ by $\min(1,C_{p,\deg Z}u/\sin\theta)$. Indeed their polynomial in $u/\sin\theta$ has no constant term; when that ratio exceeds one use the trivial bound. A cap larger than a hemisphere costs at most twice the full-sphere probability. Conditional on $R=\|a+\sigma G\|$, the direction density relative to uniform is proportional to $\exp(R\|a\|\cos\phi/\sigma^2)$, where $\phi$ is angle to $a$. By integrating its superlevel indicators it is a probability mixture of uniform centred caps. For a component of radius $\theta\le\pi/2$, $\csc\theta\le\csc\phi$ throughout that cap. Averaging the cap bounds consequently costs at most $C u(2+\mathbb E\csc\phi)$. Resolve the Gaussian into its parallel and independent perpendicular components. The latter has length $\sigma\chi_{p-1}$, so $\mathbb E\csc\phi\le1+(\|a\|/\sigma+\mathbb E|G_1|)\mathbb E(1/\chi_{p-1})$. This is finite for $p\ge3$ by the radial Gaussian density. At $a=0$ use the uniform direction directly. Statement 4 and integrating $\Pr(\log\kappa>v)$ now give both inequalities.
:::
:::

::: {.step .qed}

Separate perturbations of the mean.

::: pf

Run the incidence argument also allowing $\rho$ to vary. For each interior $\rho$ the bad coefficient fiber has measure zero, so Fubini gives a null bad-state fiber for almost every fixed cost. Quantifier elimination at that fixed cost gives a proper polynomial zero set in trace-one coordinates exactly as in Statement 4; adjoin $\det\rho=0$. On compact physical sets away from this set the same power-distance argument applies. For an additive Gaussian in trace-one coordinates centred at a physical state, condition on remaining physical (divide bounds by this event's probability). Here is a direct, weaker-exponent tube estimate avoiding a spherical assumption on the affine slice. Physical coordinates are bounded. For a nonzero polynomial $H$ of total degree $e$ choose a unit direction where its leading homogeneous part is nonzero. On the unit-width neighbourhood of the physical set the derivative is bounded, so distance at most $u$ implies $|H|\le L u$. Conditional on perpendicular coordinates the remaining Gaussian is scalar, variance $\sigma^2$. Its degree-$e$ polynomial has fixed nonzero leading coefficient $c$. If its modulus is at most $Lu$, the real argument is within $(Lu/|c|)^{1/e}$ of one of its complex roots. The union of the resulting real intervals has probability at most $2e(Lu/|c|)^{1/e}/(\sqrt{2\pi}\sigma)$. Combining with the condition exponent gives $C/(\sigma t^{1/(eq)})$ before dividing by the physical probability. An affine cost on an interior state has all rays as contacts for every state draw. Perturbing only its affine coefficients has the same obstruction. Special lower-degree models can nevertheless have better bounds, as below.
:::
:::
:::


::: {.statement title="6. Uniform accuracy after one draw; restarting on the original instance"}

Suppose $\Pr(\kappa>t)\le C/(\sigma t^{1/q})$. With probability at least $1-\delta$, one draw is solved simultaneously to every positive tolerance with the coarse budget of Statement 3 at $K\asymp\max(100(D+1),(C/(\sigma\delta))^q)$ and its double-logarithmic refinement. For H3 a bounded random polynomial perturbation and a capped restart give a finite expected work bound for every original coefficient in the specified unit ball. Equality with worst-case work at tolerance $\sigma$ is not established.
:::

::: proof

::: {.step #p6-s1}

Compare the scales actually used.

::: pf

The event $\kappa\le K$ is independent of the requested tolerance. Use the geometric index of Statement 3, bounded by a power of inverse distance to the same exceptional set: for polynomial costs the growth ratios in Statement 2 are semialgebraic extrema on compact sets, and a fixed-dimensional system norm, Hessian bound and separated roots admit the same elimination as Statement 4. Enlarge $q$ if necessary. The sufficient coarse tolerance is $1/(64K^6)$ and the separation mesh scales as $K^{-7}$ at fixed rank. The sixth power controls the switch gap. For comparing work with a uniform net we consistently charge the extra factor $\operatorname{Lip} f+B=O(K)$, giving the conservative mesh scale $(\sigma\delta/C)^{7q}$ up to fixed constants. When that factor is fixed independently of $K$, the mesh also scales with the sixth power. It gives no matching lower bound or typical pivot count.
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

A uniform perturbed solver with a known bounded perturbation and inner width $u$ gives a randomised worst-case solver at width $u+2a$ with the same success probability and the cost of generating and evaluating the perturbation. Thus a lower bound for that randomised worst-case model transfers in the reverse direction, at the enlarged tolerance. Stability alone proves no such computational lower bound. If only a noisy cost is observed, two constant costs differing by $2a$ may produce the same observation, so $2a$ is sharp for interval transport in that information model. An algorithm that knows its original constant cost evaluates its roof exactly in one call. For state perturbations, [rf-continuity]{.node}, Statements 1–2, instead supplies a square-root modulus in trace norm; for a specified unitary one can transport each atom back and pay the pure-cost modulus once on each side. For two targets on the same support with both least eigenvalues at least $\lambda_0>0$, there is a stronger linear transport. With $\Delta=\|\rho-\rho'\|_{\rm op}$ the mean repair in Statement 3 converts any law of either state into one of the other at extra cost at most $\operatorname{osc}(f)\Delta/(\lambda_0+\Delta)$. Exchange the states to bound the absolute roof difference by this quantity. A feasible lower field on their common support can moreover be evaluated directly at the original mean. The conservative mesh exponent is $7q$ above, and bounded cost transport below has exponent one. Equal exponents or a universal lower bound on pivots do not follow.
:::
:::
:::


## Formation and the separable set

::: {.statement title="7. The rank-two cut has a regular open set of full orbit measure"}

For two complex qubits of fixed rank two and fixed positive eigenvalues, an absolutely continuously random global unitary has finite $\kappa$ almost surely for formation, using local entropy jets and a global Lipschitz bound as in [al-simplex]{.node}, Statement 2. This includes $U=\exp(i\sigma H)$ for a nondegenerate Gaussian on Hermitian $4\times4$ matrices and $\sigma>0$. There is an explicit transverse small-ball bound for noise within a fixed good support. At ranks three and four the finite-contact condition fails on entire open entangled strata; Statement 15 treats the contact families.
:::

::: proof

::: {.step #p7-s1}

Read the Hessian and margin from the product chord.

::: pf

Use [qb-formation]{.node}, Statements 1–2. In Bloch coordinates let $v$ be the direction of the chord joining its two distinct product roots, $d>0$ its half-length, $k_{\rm ch}>0$ the chord scale there, $x$ the two coordinates transverse to $v$ and $x_0$ the projection of the product chord. The cost on the sphere and the roof in the ball have the form $H(x)=F(|A(x-x_0)|)$, where the singular values of $A$ are $k_{\rm ch},k_{\rm ch}d$ and $F(s)=h_2((1-\sqrt{1-s^2})/2)$. Put $t=\sqrt{1-s^2}$. Direct differentiation gives $F'(s)/s=\operatorname{atanh}(t)/(t\ln2)$ and $F''(s)=(\operatorname{atanh}(t)-t)/(t^3\ln2)\ge1/(3\ln2)$ by the positive series. Limits cover $s=1$, and the strong-convexity inequality extends through zero by continuity of the first derivative. Hence
$$
 H(x)-H(\bar x)-\nabla H(\bar x)\cdot(x-\bar x)
 \ \ge\ k_{\rm ch}^2 d^2|x-\bar x|^2/(6\ln2).
$$
The field is the lifted tangent. At an interior target its two ends have longitudinal heights $\pm a$, $a=\sqrt{1-|\bar x|^2}>0$, and positive weights. At each end transverse projection of a unit tangent has length at least $a$. Thus contact curvature in the sphere metric is at least $k_{\rm ch}^2d^2a^2/(3\ln2)$. For any sphere point choose the end with the same longitudinal sign. The longitudinal difference is at most $2|x-\bar x|/a$ by rationalising the two square roots. The slack outside a Euclidean sphere radius $s_0$ about both ends is therefore at least $k_{\rm ch}^2d^2s_0^2/[6\ln2(1+4/a^2)]$. If $C=|A(\bar x-x_0)|>0$, both contacts have full Schmidt rank, analytic entropy, independent columns and an invertible bordered system. Other product rays may have unbounded entropy Hessians but the far proof needs only values. At $C=0$ the contact entropy behaves like $-t'^2\log t'^2$ along a simple transverse crossing. Its first derivative exists; a Lipschitz Hessian fails. Coincident roots give the latitude described in [qb-formation]{.node}. Such families require the quotient conditions of Statement 1 or a separate exact construction.
:::
:::

::: {.step #p7-s2}

Locate the orbit exception and quantify a small rotation.

::: pf

In a fixed orthonormal two-column eigenframe $V$, write $S=V^\mathsf T J V$ with the two-qubit spin flip $J$, and $T=D_\rho S D_\rho$ with $D_\rho=\operatorname{diag}\sqrt{\lambda_i}$. Repeated product roots require $\det S=0$. Zero mixed concurrence requires the two singular values of $T$ to coincide by Wootters' Eqs. (9)–(10), equivalently $(\operatorname{tr}T^\dagger T)^2-4|\det T|^2=0$. Both are real polynomial tests on the unitary frame. The first is nonidentically zero on the span of $|00\rangle,|11\rangle$. For the second, a Bell vector and an orthogonal product vector $|01\rangle$ give weighted singular values $(\lambda_1,0)$. A nontrivial real analytic function on a connected analytic manifold has null zero set: in a coordinate box slice in a direction with a nonzero Taylor coefficient, use isolated univariate zeros and induction on the exceptional slices, and take a countable cover. Connectedness and analytic continuation exclude an identically zero box. The unitary exponential is onto and analytic, so the same null-set argument applies directly to the Gaussian input in Lie algebra coordinates for any initial frame. Rank and spectrum stay fixed; $\|\exp(i\sigma H)-I\|_{\rm op}\le\sigma\|H\|_{\rm op}$ on each draw.

Here is a quantitative local tail. In a bounded Cayley chart $X\mapsto U_0(I+iX)(I-iX)^{-1}$ covering a fixed small rotation ball, put $Z$ equal to the union of the two algebraic zero sets just described. On a smaller compact chart the regularity constants satisfy $\kappa\le C_{\rm tail}\,\operatorname{dist}(X,Z)^{-q'}$ (adjoin the boundary of the larger chart if needed). To see this without an algebraic assumption on entropy, use as auxiliary scale the minimum of $1,k_{\rm ch},d,a,\lambda,C$ and the smaller contact weight. All are positive semialgebraic functions of the rational chart on the complement, including the unordered root separation. The compact power bound of Statement 4 applies. For this scale $\eta_0$, the global purity geometry above bounds slack and curvature below by powers of $\eta_0$. In contact balls of radius a sufficiently small power of $\eta_0$, the small Schmidt probability is at least a constant times $C^2$ since pure concurrence is Lipschitz in the ray and $p_{\rm small}=C^2/[2(1+\sqrt{1-C^2})]$. Up to third order the entropy derivatives are bounded by powers of $1/\eta_0$: on positive matrices use $\log B=\int_0^\infty[(1+t)^{-1}I-(B+tI)^{-1}]dt$ and differentiate resolvents. The bordered inverse also has a power bound. In the weight-scaled form of [al-simplex]{.node}, Statement 3, mean columns are semialgebraic and span, angular Hessians have upper and lower power bounds, and weights have a lower power bound. Uniformly over all such Hessians the bordered matrix is invertible by independence; minimising its singular value over these semialgebraic bounds and using the univariate argument of Statement 4 gives a power lower bound. Rescaling the cost is harmless: the pure concurrence attains zero and at least the concurrence $C$ of either contact, so $\operatorname{osc}f\ge F(C)\ge C^2/(6\ln2)$. These bounds yield H2 with $K$ a power of $1/\eta_0$, including its $K^{-4}$ far margin.

Cover the compact unitary group by finitely many smaller translated Cayley charts, each with a buffer in its larger chart. Haar probability has a smooth bounded density there. Polynomial slicing as in Statement 5 gives exceptional tube volume $O(u^\alpha)$ in each (in bounded Lebesgue slices omit the Gaussian density factor). Thus for a Haar rotation the probability $p_t$ of $\kappa>t$ is at most $C_{\rm tail} t^{-\beta}$ for some $\beta>0$, by the preceding power bound. Chart boundaries used for the argument are also polynomial zero sets. On the event $\|\sigma H\|_F<c_0$ for fixed sufficiently small $c_0$, the exponential has a bounded inverse Jacobian in a local chart. This already gives $O(\sigma^{-16}t^{-\beta})$ on that event.

One can also control the **entire** Gaussian rotation. For $0<\sigma\le1$ any centred nondegenerate Gaussian on the sixteen real Hermitian coordinates is dominated, up to a covariance-dependent constant, by a scalar-covariance Gaussian of scale $c\sigma$ after multiplying by $\sigma$. For the latter, write its eigenvalues as $\ell_j$ and eigenvectors as a unitary frame modulo phases and permutations. Its angular frame law is invariant and independent of $\ell$. Its eigenvalue density is proportional to
$$
 \sigma^{-16}e^{-\sum\ell_j^2/(2c^2\sigma^2)}\prod_{i<j}|\ell_i-\ell_j|^2 .
$$
Indeed differentiating $V\operatorname{diag}(\ell)V^\dagger$ in two real off-diagonal frame directions multiplies area by $|\ell_i-\ell_j|^2$ per pair, with the diagonal directions supplying $d\ell$. Repeated eigenvalues are null by the discriminant. For invariant volume on the unitary group the same differentiation with diagonal entries $e^{i\theta_j}$ gives angle density proportional to $\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2$ and the same invariant frame law, since diagonal phase directions have unit length. Normalise both densities; one may randomly order eigenvalues to use the whole torus. Wrapping the Gaussian eigenvalues modulo $2\pi$ gives torus density at most $C\sigma^{-4}$: the degree-twelve squared Vandermonde times half the Gaussian is at most $C\sigma^{12}$ by rescaling $\ell=\sigma u$. Sum the remaining Gaussian at $\sigma\le1$ over lattice translates of a bounded angle cube. The sum converges uniformly.

Remove configurations where two unit eigenvalues are within chordal distance $\eta$. Their flat torus volume is $O(\eta)$ by integrating one angle and summing the six pairs. Off that set the Haar angle density is at least $c'\eta^{12}$. For any measurable event of Haar probability $p$, its full Gaussian-rotation probability is consequently at most $C\sigma^{-4}(\eta+\eta^{-12}p)$, also after a fixed translation of the event. Take $\eta=p^{1/13}$, and then $p=p_t$. This gives the unconditional bound $\Pr(\kappa>t)\le\min(1,C'\sigma^{-4}t^{-\beta/13})$. In particular $\mathbb E\log^+\kappa=O_\rho(1+\log(1/\sigma))$ for the actual exponential cut. Constants include the covariance and the fixed spectrum. This coarser exponent pays for all wraps of the exponential.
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

For each pure atom, dephase its projector in its Schmidt product basis to obtain a separable $\eta_i$. The base-two relative entropy from the pure atom to $\eta_i$ equals its entropy of entanglement by direct substitution. Write $D_2(X\Vert Y)=\operatorname{tr}X(\log_2 X-\log_2Y)$ on compatible supports, with value $+\infty$ otherwise. Joint convexity means that mixing both arguments with the same weights cannot exceed the average divergence. Ruskai, Theorems 6–7, gives joint convexity and monotonicity under partial trace, hence under measuring a projection (record the outcome by an isometry and discard the input). The positive-definite inequalities extend here by mixing the inputs with $\delta I/N$, applying joint convexity and taking $\delta\downarrow0$ using lower semicontinuity and the support-compatible finite divergences. For $\eta=\sum p_i\eta_i$, the prepared cost is at least $D_2(\rho\|\eta)$. Measure the positive spectral subspace of $\rho-\eta$. The two outcome probabilities differ by $\|\rho-\eta\|_1/2$. For fixed reference probability $q$, the binary relative entropy in natural logs as a function of $p$ has zero value and slope at $q$ and second derivative $1/[p(1-p)]\ge4$. Thus $D_2(\rho\|\eta)\ge\|\rho-\eta\|_1^2/(2\ln2)$, with endpoints by limits. Infimise over preparations.
:::
:::

::: {.step .qed}

Bound the inner and outer shells under additive state noise.

::: pf

For a full-dimensional additive Gaussian on the trace-one Hermitians there is a uniform bound without a symmetry assumption. Take orthonormal traceless coordinates of dimension $L=(d_A d_B)^2-1$ and let $K$ be the compact convex separable set. A physical state with $0<E_F\le\varepsilon$ lies outside $K$ (a zero-cost law is a product law, and the minimum is attained) but within Hilbert–Schmidt distance $t=\sqrt{2\ln2\,\varepsilon}$, by step 1 and $\|\cdot\|_2\le\|\cdot\|_1$. Its coordinates belong to $(K+[-t,t]^L)\setminus K$. Build the enlarged body by successively adding one axis segment $[-t,t]e_j$. Every section parallel to $e_j$ of the preceding convex body is an interval, a singleton or empty. Thickening adds at most $2t$ in length to each section. Conditional on the other coordinates, the coordinate Gaussian has density bounded by $1/(\sigma\sqrt{2\pi})$ for independent variance-$\sigma^2$ noise. Summing the increments proves
$$
 \Pr(0<E_F\le\varepsilon\mid\text{physical})
 \le \min\!\left(1,\frac{2L\sqrt{2\ln2\,\varepsilon}}
              {\sigma\sqrt{2\pi}\,\Pr(\text{physical})}\right).
$$
The mean of the Gaussian is arbitrary. One may replace $L$ by the affine dimension of a model when the distance to its own separable subset satisfies step 1 there. Intersecting a support subspace after taking a distance does not automatically have this property. The estimate can be weak in large dimension or near positivity loss.

On the isotropic line $\Delta=2(F-1/d)_+$. The overlap measurement separates a point above $1/d$ from any separable state by at least this much, since a product overlap is at most $1/d$. The boundary isotropic state attains the distance by its two orthogonal blocks and is separable by [al-simplex]{.node}, Statement 16. For scalar parameter noise of density at most $B/\sigma$ on $[0,1]$, the event $0<E_F\le\varepsilon$ has probability at most $(B/\sigma)\sqrt{\varepsilon\ln2/2}$. A verifiable separating field gives a positive lower bound on the other side, but its existence alone neither supplies an approximately optimal field nor an upper preparation. Beyond the specified noise models a uniform shell estimate is impossible: a unitary orbit of a separable maximally mixed state is a point, and a noise law may lie entirely along a level surface. Hardness conditional on $E_F\gg\varepsilon$ or on $E_F\asymp\varepsilon$ remains a separate algorithmic question.

For the inner shell, erode successively by the same axis segments (erosion retains points whose translates by the segment stay in the set). On each parallel line the surviving interval loses at most $2t$ at one step, so the Gaussian probability loss is at most $2t/(\sigma\sqrt{2\pi})$ per step. Erosion by the resulting cube is contained in erosion by the Euclidean $t$-ball. The inner $t$-shell therefore has the same upper bound $2Lt/(\sigma\sqrt{2\pi})$ before physical conditioning, with the two shells costing at most twice that. This is a geometric probability estimate. A supplied product law proves the zero side immediately; finding one is a different computational task. Gharibian, Theorem 1 (weak membership for separability at inverse-polynomial precision), excludes a general polynomial worst-case conclusion unless P=NP: a solver to width smaller than the squared promised exterior distance divided by $2\ln2$ distinguishes the separated cases. The theorem does not localise all difficult inputs exactly at the boundary, or prove that either side of the shell has large average running time.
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

On the rebit draw $M$ independent uniform rays and set $f(n)=n_x^2$. Move the mean along $(x,0)$ for $-1/2<x<1/2$, solving the finite preparation LP by continuing its optimal basis. The expected number of basis changes on the feasible part of this segment is $\Theta(M)$. On the complex qubit with Haar rays, the same cost and the diameter $(x,0,0)$ also give $\Theta(M)$ expected basis changes. For a simple lowest quadratic eigenvalue the moving-contact exponent on the qubit is instead $1/2$, proved immediately after this statement. These are right-hand-side pivots, equivalently changes of optimal dual vertex along a specified objective line. They disprove the proposed exponent $1/(D-1)$ for these shadows. On the sphere this example has a contact circle and infinite finite-contact condition. This count excludes a cold start and exchange pricing.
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




::: {.statement title="10b. Moving isolated contacts"}

For any real qubit quadratic with a *simple* least eigenvalue, and a compact nonconstant line segment of interior Bloch means, let $v$ be the least eigenvector. The expected number of finite-master right-hand-side basis changes under $M$ independent Haar rays is $\Theta(\sqrt M)$ if the orthogonal projection of the segment onto $v^\perp$ has positive length, and $O(1)$ if it is constant. Constants may depend on the quadratic and on the segment's distance from the state-space boundary. An affine part of the cost has no effect. This is a count of the visited bases; it gives no cold-start exchange bound.
:::

::: proof

::: {.step #p10b-s1}

Remove the affine part.

::: pf

Write the transverse projection as $u\in\mathbb R^2$. After an affine shift the cost is $u^TSu$, $S>0$, because the Bloch sphere has unit radius. The two continuous contacts lie above and below $u$ at heights $\pm\sqrt{1-|u|^2}$. Positive distance from the state-space boundary gives uniform positive gaps from the target heights to each cap. In transverse coordinates the two surface sheets have bounded positive densities on a fixed neighbourhood of the projected segment.
:::
:::

::: {.step #p10b-s2}

Enclose the target by occupied patches.

::: pf

Partition a moving segment into blocks of projected length $\le M^{-1/2}$. At a block centre $u_0$ and scale $s=k/\sqrt M$, $k\ge2$, take three disjoint transverse discs of radius $s/10$ with centres spaced at angles $2\pi/3$ on the circle of radius $2s$ about $u_0$, on *each* sheet. For $s$ below a fixed $s_0$ a choice in each disc spans a triangle enclosing a disc of radius $s/2$ about the entire projected block (increase the initial $k$ by a fixed constant if needed). The two triangles are graphs of affine heights over this disc, uniformly above and below the whole target by a constant. Their convex hull contains the intervening cylinder. Each of the six patches has probability at least $cs^2$; nonoccupation has probability at most $6e^{-ck^2}$.
:::
:::

::: {.step #p10b-s3}

Count candidate bases.

::: pf

For any finite optimal multiplier at a point in the block, subtract the continuous optimal tangent there. The resulting affine function of transverse position and height has central value $e\ge0$. At the six points its value is bounded by the quadratic slack, at most $Cs^2$. On the enclosed cylinder it therefore has upper bound $Cs^2$. Testing opposite transverse displacements of length $cs$ and opposite height displacements of fixed length gives $e\le Cs^2$, transverse slope $O(s)$ and height slope $O(s^2)$. At every active column with transverse distance $x$ from the target, $\lambda_{\min}(S)x^2\le C(s^2+sx)$, so $x\le C's$. The number of candidate bases in the whole block is bounded by $N_k^4$ where $N_k$ counts samples in both such discs of radius $C''s$; its binomial mean is $O(k^2)$ and eighth moment $O((1+k)^{16})$. Sum the expected contribution at the first occupied integer $k$ using Cauchy–Schwarz and the preceding failure probability at $k-1$. There is an absolute summable series in $k$; failure through $s_0$ costs at most $M^4e^{-c'M}$. This proves $O(1)$ per block. For a fixed projection the same cylinder covers the whole compact target-height interval, so one block suffices.
:::
:::

::: {.step .qed}

Force an interior breakpoint.

::: pf

For a matching lower bound use blocks of projected length $H=C/\sqrt M$. Around the midpoint take the same six patches with scale $\eta H$, with fixed $\eta$ so small that every selected point has quadratic slack less than $\lambda_{\min}(S)H^2/8$ at the midpoint. Their hull contains the midpoint. Independently of these events, global segment feasibility has probability $1-O(e^{-cM})$ by using two fixed endpoint neighbourhoods with enclosing cylinders (a union bound suffices). Occupation at a midpoint has probability bounded below away from zero by choosing $C$ large. If the finite value were affine across the block, it would exceed the continuous midpoint tangent there by at least $\lambda_{\min}(S)H^2/4$, by evaluating the continuous quadratic at the endpoints. Hence a pivot occurs inside every successful block. Linearity of expectation gives $\Omega(\sqrt M)$. Generic facets are simplicial and a line hits their ridges with probability zero as in Statement 10. In higher ray dimension $n$ an $M^{1/n}$ law per unit contact-path length under comparable moving-contact geometry remains a conjecture; path motion within a fixed face alone cannot imply it.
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

Statements 12–13 are accounting corollaries. For fixed noise the gain in the exponent of an inverse-tolerance bound is only $1/(7q)$, where the elimination exponent $q$ is unknown and may be large. At internal noise of order the requested tolerance the displayed bound supplies no improvement over the deterministic fallback. These are quantitative limits on this proof of speed, not evidence for a fast typical solver.

::: {.statement title="12. Expected work to a fixed tolerance"}

In the H3 polynomial model at fixed rank, coefficient basis and interior state, let $W_\varepsilon$ be the deterministic threshold-exchange work bound at normalised tolerance $\varepsilon$. Set $A=7n(D+2)$ and $\alpha=1/(Aq)$ with the enlarged geometric-index exponent $q\ge1$ of Statement 6. There is a solver for the perturbed input with expected work
$$
 O\!\left(\operatorname{poly}(q_D)\log\log(e^e/\varepsilon)+
       \min\{W_\varepsilon,(1+C/\sigma) W_\varepsilon^{1-\alpha}\}\right)
$$
in the real-oracle model. Constants can be very large. An unknown input has no part in choosing the successful threshold.
:::

::: proof

::: {.step #p12-s1}

Race a coarse-to-local solver against a deterministic certificate.

::: pf

On a fixed finite polynomial space, modulo constants, oscillation is a norm. Its unit sphere is compact, so the global derivative bounds of the normalised costs are bounded uniformly. The fixed $\lambda$ bounds all seed multipliers. Using the explicit unconditional cover and LP enumeration at tolerance $\varepsilon$ gives $W_\varepsilon=O_{r,k,\rho}((1+1/\varepsilon)^{n(D+2)})$. Statements 2–3 give $T_0=O_{r,k}((1+K)^A)$ since $h^{-1}=O_r(K^7)$, the archive size is $O(K^{7n})$, and $N(u/C_n)=O_r(K^{4n})$. Candidate tests that use generic quantifier elimination for a variable-size formula would require extra work; here the dimensions and degree are fixed, and jet bounds on compact polynomial charts can instead be evaluated from the coefficients. Guesses $K=2^j$ through a valid guess cost a geometric sum of these budgets. Stop each failed check at its budget; the only branch doing arbitrarily fine local refinement has already established the validation inequalities. Interleave this solver with the unconditional one, alternating units of work. Its running time is bounded by a constant times $\log\log(e^e/\varepsilon)+\min(W_\varepsilon,C_0(1+\kappa)^A)$.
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
oracle work, for some effective finite $q_0$. The displayed polynomial cost is of order $W_\varepsilon^{7q_0}$ on the work scale of Statement 12. Racing unconditional exchange therefore yields its deterministic bound $W_\varepsilon$ and gives no better guaranteed exponent. There is also almost-sure regularity with continuous fifth-degree noise on any fixed $C^3$ base cost. No comparable regularity theorem for an arbitrary continuous base follows from adding smooth noise.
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


## Families of contacts

::: {.statement title="14. A tube, a frame and a local refinement theorem"}

Let $M$ be the entire zero set of an optimal field, a compact embedded $C^3$ manifold (or disjoint such components), with a normal tubular radius $b>0$. Embedded means that locally $M$ is a smooth coordinate plane in the ambient ray space. A tubular radius is a distance within which each point has a unique base point on $M$ and a normal displacement from it. The notation $C^{2,1}$ means that the second derivatives are Lipschitz. Assume $C^{2,1}$ slack near $M$, normal Hessian at least $c>0$, and far margin $\gamma>0$ outside a smaller tube. Let $\rho$ be full rank on its support and relatively interior to $\operatorname{conv}P(M)$. A family index charges the reciprocals of $b,c,\gamma,\lambda$, the radius of a relative ball about $\rho$ in the contact face, the least weight and least nonzero frame and sliced Jacobian singular values below, together with the local derivative and chart bounds. For an executable tolerance-independent near certificate include a certified description of the family and its contact identities, or an oracle for its tangential price. The following conclusions explain exactly where that extra information enters.
:::

::: proof

::: {.step #p14-s1}

Condition and field.

::: pf

Integrating in normal coordinates gives quadratic growth in the tube; compactness away from the tube gives a global lower growth coefficient $\mu>0$. A local Taylor upper bound and compactness give $g_*(Q)\le L\,\mathrm{dist}(Q,P)^2$ for every $P\in M$. Choose finitely many points of $M$ whose projectors span the affine hull. Reserve small positive mass on each: after renormalising the remainder its mean is in the relative ball, so it admits a finite law in the face. The resulting finite law with all weights positive has a finite frame condition (least *nonzero* singular value). Every other optimal field agrees in value and derivative at these rays. Their span is the support of $\rho$; the difference field annihilates each ray, and hence is zero. Statement 2's bound on $\|H\|_F$ and $\mu x^2\le\xi+2vx$ now prove that **all** positive master rays enter the tube at order $\sqrt{\xi}$. The finite weight-vector bound does not carry over. A perfectly optimal law need not visit every part of $M$.
:::
:::

::: {.step #p14-s2}

One preparation suffices.

::: pf

Fix the spanning positive law just constructed. Let $B$ be the derivative of the mean in all weights and angular variables, and let $H$ here denote the primal Hessian of its constrained Lagrangian. Including unrestricted trace in the weights, $B$ is onto the support Hermitians: a vector in its left nullspace is a field with zero first jets on the spanning rays. $H$ is semidefinite and has kernel exactly the weights and the individual tangent directions to $M$. The mean derivative restricted to that kernel maps onto the linear **span** of the contact projectors: weights already span it, and differentiating curves in the face stays in it. The mean map for positions restricted to $M$ and free weights is thus a submersion onto that span locally, meaning its derivative maps onto the entire span. Its level set is a smooth manifold with tangent $\ker B\cap\ker H$. The stationarity Jacobian, after nonsingular rescaling of its rows by positive weights, is the saddle matrix with blocks $H,B^\dagger;B,0$. Its kernel consists precisely of $(v,0)$ for $v\in\ker B\cap\ker H$ (take the inner product with $v$ and use surjectivity). Select independent equations and complementary coordinates. The implicit function theorem gives a smooth zero manifold of the selected equations. It already contains the full true solution manifold of the same dimension constructed above, hence agrees with it locally. Fix the unused coordinates near the regular frame: Newton on this square slice is quadratic by the same integrated Jacobian bound as Statement 3. Equivalently a transversal affine slice intersects each nearby solution fibre locally. This gives one upper law; mean repair remains available. A badly chosen nonspanning contact tuple may fail this test.
:::
:::

::: {.step .qed}

Certificate.

::: pf

In a smaller normal fibre with Hessian $\ge c/2$, the price at any point is at least $g_W(P)-\|\nabla_\perp g_W(P)\|^2/c$ at its footpoint $P\in M$. Check the complement once with the buffered margin and retain it while the field moves by less than half that margin. On a certified known contact manifold, recover $W_*$ from first jets on the finite spanning frame; the identities on all of $M$ determine its tangential price exactly. For instance $g_W(P)\ge-\|W-W_*\|_{\rm op}$ and the normal gradient is bounded by the projector derivative times that norm there. There is also the direct global floor $-\|W-W_*\|_{\rm op}$ from feasibility of $W_*$. With certified identities and this frame the sliced Newton costs a fixed setup plus $O(\log\log(1/\epsilon))$ refinements. If only a tangential minimum oracle is available, add its cost at the requested precision. The geometric assumptions alone give no algorithm for discovering an unknown contact manifold or representing its identities. This is the remaining worst-case tangential pricing problem.
:::
:::

:::

::: {.statement title="15. Full-rank entangled two qubits"}

Let $J=\sigma_y\otimes\sigma_y$ and write $BB^\dagger=\rho$ with the spin-flip pairing $B^TJB=D=\operatorname{diag}(s_1,-s_2,\ldots,-s_r)$. Such a factor is obtained by a Takagi congruence (unitary diagonalisation of a complex symmetric bilinear form) and multiplying the last $r-1$ columns by $i$. Use the Wootters ordering, $C=\operatorname{tr}D>0$, $G=B^\dagger B$. Suppose $s_r>0$, automatically true at full rank. Set $F(x)=h_2((1+\sqrt{1-x^2})/2)$ and define $H$ on the support by $B^\dagger H B=D$. The optimal field is
$$ W_*=F(C)I+F'(C)(H-CI). $$
Its contact manifold is a real ellipsoid of dimension $r-2$ in projective coordinates, with a positive normal curvature and computable far margin. This covers **all** entangled full-rank two-qubit states, and the relatively open entangled rank-three stratum with nondegenerate pairing. The finite-contact condition fails throughout these strata at ranks three and four.
:::

::: proof

::: {.step #p15-s1}

Identify all contacts.

::: pf

Normalize $t^\dagger t=1$, take $t=x+iy$ with $t_1$ real, and set $n=t^\dagger Gt$. For the ray of $Bt$, concurrence is $u=|t^TDt|/n$, with $h=t^\dagger Dt/n$. The inequality $u-h\ge2s_r\|y\|^2/n$ follows by taking the real part before the absolute value. Convexity yields $F(u)-F(C)-F'(C)(h-C)\ge a(u-C)^2+b_1(u-h)$ with $a=1/(6\ln2)$ and $b_1=F'(C)>0$: explicitly $F''(u)=(\operatorname{atanh}v-v)/(v^3\ln2)\ge1/(3\ln2)$, $v=\sqrt{1-u^2}$. The field's expectation at $\rho$ is $F(C)$ by $\operatorname{tr}G=1$ and $\operatorname{tr}D=C$. Equality on a ray requires $y=0$ and $t^TAt=0$, $A=D-C\operatorname{Re}G$. Conversely these equations give equality because $t^TDt=Cn>0$. The trace-zero form $A$ is strictly negative on $t_1=0$ and has exactly one positive eigenvalue. In the affine chart $t_1=1$ its null quadric is a compact smooth ellipsoid. There is no contact on the excluded hyperplane.
:::
:::

::: {.step #p15-s2}

The mean is relatively interior.

::: pf

Every real positive matrix $X$ with $\operatorname{tr}AX=0$ is a sum of real outer products on the null cone of $A$: rotate a unit direction of $X^{1/2}AX^{1/2}$ to have zero diagonal value by interpolating between opposite eigenvalues, then induct on the trace-zero orthogonal complement. Multiplying the resulting orthonormal basis by $X^{1/2}$ gives the law. Consequently the normalized contact face is exactly $BXB^\dagger$ with $X$ real positive, $\operatorname{tr}AX=0$, $\operatorname{tr}GX=1$. The point $X=I$ is interior relative to these linear constraints; any real perturbation in their kernel of Frobenius norm below one preserves positivity. In physical coordinates this gives relative inradius at least $\lambda_{\min}(G)$ since $B^{-1}$ on the range has norm $1/\sqrt{\lambda_{\min}G}$. It also constructs a finite optimal preparation without minimising an entropy. This proves attainment independently once the pure concurrence formula is given.
:::
:::

::: {.step .qed}

Compute a global growth coefficient.

::: pf

Write $\ell=\lambda_{\min}G$, $v=\lambda_{\max}G$, $T=1+\|D\|/\ell$, $Y=\sqrt{v/(2s_r b_1)}$ and $Z=v(1/\sqrt a+\sqrt{T/b_1})+3\|D-CG\|Y$, using operator norms. For slack $g$ on a ray, $\|y\|\le Y\sqrt g$ and $|x^TAx|\le Z\sqrt g$: replace $x$ by $t$ in the quadratic form, paying $3\|D-CG\|\|y\|$, and use $|h-C|\le|u-C|+u-h$, $0\le u-h\le T$. If $\|y\|\ge1/2$ then $g\ge1/(4Y^2)$. Otherwise $\|x\|\ge1/2$. In an orthogonal eigenbasis of $A$ let $p=\sqrt{\lambda_+(A)}|x_+|$ and $q=\|(-A_-)^{1/2}x_-\|$. Then $p+q\ge\sqrt{\lambda_{\rm abs}(A)}/2$, where $\lambda_{\rm abs}$ is the least absolute eigenvalue. Adjusting the positive coordinate to equal $q$ in these units reaches the real null cone at Euclidean cost at most $2|x^TAx|/\sqrt{\lambda_+(A)\lambda_{\rm abs}(A)}$. Projective distance after applying $B$ is at most $\sqrt{v/\ell}$ times the distance to that vector before applying $B$, when the adjusted vector is nonzero. When $x_-=0$, the adjustment has length $\|x\|$ and the adjusted vector is zero. Since $\|x\|+\|y\|\ge\|t\|=1$ and $\sqrt{v/\ell}\ge1$, the very same right side bounds the projective sine distance by one, with constant one. Hence $g\ge\mu\,\mathrm{dist}(P,M)^2$ with the directly computable
$$\mu=\min\{1/(4Y^2),\,(\ell/v)[Y+2Z/\sqrt{\lambda_+(A)\lambda_{\rm abs}(A)}]^{-2}\}.$$ The independent round-two measurements found sampled slack-to-squared-distance ratios from 0.036 to 0.31 against formula values from $9\,10^{-8}$ to $3\,10^{-6}$. The formula is conservative by several orders of magnitude on these draws. [Independent measurements](../reviews/al-smoothed-D.md)
This gives far margin $\mu h^2$ outside every radius-$h$ tube and normal Hessian at least $2\mu$ in unit-speed projective normal coordinates. Smoothness near the compact ellipsoid follows from $0<C<1$. A tubular radius and bounds on chart derivatives can be computed by enclosing the rational ellipsoid parametrisations on finitely many buffered charts and checking normal projection uniqueness (or by real polynomial elimination on the embedded projectors). The reciprocal frame and sliced singular values depend on the chosen finite law, which the face construction permits one to improve; a single universal scalar for every frame would be inappropriate. The explicit $\mu$, inradius, pairing and condition of $B$ are input-dependent conditioning information before selecting a frame.
:::
:::

:::

There is **no** open dense such smooth stratum in all full-rank two-qubit states: the interior of the separable set is open and nonempty. For instance the products of the six Pauli eigenstates on each side span the trace-one affine space and their positive uniform mixture is $I/4$, giving it an interior neighbourhood. At a product contact entropy grows as $-x^2\log x^2$ in an entangling transverse amplitude and has no finite normal second derivative. Formula evaluation handles this stratum by a different certificate. For two qutrits the tube lemma still applies, but a description of the optimal face, an identity pricing its tangent directions and quantitative normal curvature on a generic full-rank input are open.


## On the circle

The mean is a point in the disc. Use the Bloch angle, projector column $(1,\cos\theta,\sin\theta)$ and at most three positive columns. For Statements 1–3 the unknowns are the angles, weights and three plane coefficients. Distinct simple quadratic wells have one positive second derivative each. A contour outside their arcs costs $O(h^{-1})$ values, with the packing count $\lfloor\pi/(2\arcsin(h/2))\rfloor$. For a trigonometric cost a Fejér–Riesz square for the final slack provides an exact alternative to this contour ([rb-toeplitz]{.node}, Statements 1, 3–4). Statements 4–6, 12–13 use $D=3,n=1$ and the real trigonometric coefficient family through harmonic five. The explicit two-coordinate perturbation in Statement 11 already has a quadratic small-ball exponent for the simple quadratic chord of [rb-closed]{.node}, Statement 1. In Statement 7 the real subcircle can cut a contact chord in a different plane; for the real canonical two-qubit subspace the appropriate cost and chords are those of [rb-formation]{.node}, Statement 1. A fixed real root line intersected by planar disc noise has a strip probability of order $s/\sigma$, since the area of its intersection with a radius-$\sigma$ disc is at most $4s\sigma$. Statement 8 still applies to allowed separable laws with the Schmidt dephasing in a real Schmidt basis. Statement 9's black-box obstruction costs order $1/h$ on the rim; the antisymmetric tensor example needs increasing rank. In Statement 10 a random inscribed polygon with the smooth price $n_x^2$ has linearly many expected optimal-basis changes along its horizontal diameter.

## On the sphere

The mean is a point in the ball, the column is $(1,n_x,n_y,n_z)$, $D=4,n=2$, and each contact has two angular coordinates. Statements 1–3 replace arc exclusions by cap exclusions at spacing fixed by the margin ($O(h^{-2})$). Axial symmetry can leave a latitude of contacts or reduce it to one orbit. For Statements 4–6, 12–13 degree-five functions of the three Bloch coordinates are sufficient for the complete jet argument. These rows come from one sphere rather than a rotationally invariant distribution in the space of lifted columns. Statement 10 gives a linear expected basis count for the degenerate quadratic $n_x^2$. For a generic quadratic with a moving contact, Statement 10b gives order $\sqrt M$. Statement 11 reduces a quadratic to a lowest-eigenvalue chord ([rb-beyond]{.node}, Statement 1). The sphere is also exactly a rank-two quantum support: Statement 7 gives the rank-two formation interpretation, the two distinct product marks and the codimension-two cylinder, as in [qb-formation]{.node}, Statements 1–2. The separable part of such a support is the product chord segment if the two marks are distinct, because all product vectors in the support must be one of its roots. The distance in Statement 8 is to the full separable set and may also use states outside this support. For fixed two modes the boson dimension is $N+1$; Statement 9 makes a rank-growing obstruction only when the number of modes grows.

## How large is the setup in three cases?

On the rebit take $f=\sin^2\theta$, mean $(0.2,0.1)$ and the contact with positive cosine. If its open projector cap of radius $t$ is forbidden, the least possible excess cost satisfies
$$\lim_{t\downarrow0}\xi_{\rm miss}(t)/t^2=4p_+(1-0.1^2)=2.37799497\ldots,\qquad
p_+=(1+0.2/\sqrt{0.99})/2.$$
Indeed replace that contact by the two points at angular displacements $\pm2\arcsin t$, keeping the other contact. Solving the two mean coordinates and mass gives positive weights tending to $p_+/2,p_+/2,1-p_+$: the first-order transverse tangent and the chord are independent and the remaining centroid error is $O(t^2)$. The exact slack is $(\sin\theta-0.1)^2$, yielding the upper asymptotic. Conversely any sequence of laws with $O(t^2)$ excess converges weakly to the unique zero-variance law. In a fixed small angular neighbourhood of the positive contact its mass tends to $p_+$ and the mean-value theorem bounds the slack there below by $(\sqrt{0.99}-o(1))^2(2\arcsin t)^2$, taking the neighbourhood radius to zero last. This is a missing-contact threshold; by itself it cannot supply a Newton radius or bound every active ray.

The following numbers compare the *published uniform operation expressions*, in log base ten, at $\varepsilon=10^{-6}$ of the normalized cost. The first is a **lower bound on the size of that upper-bound expression itself**, obtained by optimistically relaxing unknown constants; it is not a complexity lower bound. We use $4b\le1/4$, $R\le1/128$, $d_0\le1/64$, $\mu,a\le1$, $L\ge1$, the actual minimum weight and eigenvalue, and supplied Lipschitz bounds $2,6,8$. The second is the unconditional LP-basis-plus-price enumeration with the same seed convention. In this conservative comparison none of the generic setup estimates improves the worst-case enumeration at an accuracy a person would use.

| Input | Optimistic generic setup, at least | Unconditional enumeration | Unconditional first price net |
|---|---:|---:|---:|
| Quadratic rebit above | $10^{44.09}$ | $10^{43.17}$ | $2.88\,10^{10}$ |
| Rank-two two-qubit maximally correlated | $10^{108.72}$ | $10^{106.83}$ | $3.33\,10^{21}$ |
| Rank-three two-qutrit maximally correlated | $10^{418.45}$ | $10^{403.58}$ | $6.76\,10^{44}$ |

The specialized gains are real. In the first row the analytic chord uses two atoms and a single square for the global proof. In a separate warm-start run on this cost, 15,030 far mesh evaluations were reused across four Newton iterates instead of re-covering at the final $10^{-12}$ width. In the second row use the equal law on permutations of $(\sqrt{0.9},\sqrt{0.1})$ in the maximally correlated basis. Wootters gives $C=0.6$ and the cost of either atom is $h_2(0.1)$. In the third use all three permutations of $(3,1,1)/\sqrt{11}$ in that basis. Each has fidelity $25/33$ with the standard maximally entangled vector and Schmidt weights $(9,1,1)/11$. The isotropic twirl lower bound at $25/33<8/9$ equals the preparation cost by substitution (al-simplex, Statement 16). Thus each of those two formation checks uses **one scalar lower formula, one distinct entropy evaluation and two or three explicitly known atoms**. Those operation counts use the special proof and do not measure an exchange speedup on unknown qutrits. [Reproducible counts](../runs/al-smoothed/counts-round2.json) · [Local Newton run](../runs/al-smoothed/newton.json)

The qutrit row also has isolated nondegenerate contacts on its rank-three support. In nats, discard a scalar and write the slack as $H(p)-\alpha|\sum z_i|^2$, $\alpha=3\ln9/10$, $p_i=|z_i|^2$. The value of $\alpha$ follows from the value-gradient equations at $(3,1,1)/\sqrt{11}$, or by differentiating the isotropic curve. A minimizer aligns all phases and has strictly positive coordinates: adding a missing positive amplitude gains a linear field term against an $O(-t^2\ln t)$ entropy change. At a positive constrained stationary point the scalar $(-2\ln x-c)x$ is constant for all amplitudes $x$. It is strictly concave, with at most two roots at a positive level; two copies of its larger root would have a negative second variation along their difference. At the planted contact the constrained real half-Hessian is $\operatorname{diag}(5\alpha/3-2,5\alpha-2,5\alpha-2)-\alpha\mathbf1\mathbf1^T$. On the two mutually decoupled tangent directions $(0,1,-1)$ and $(-2,3,3)$ the forms are $2(5\alpha-2)>0$ and $(242/3)\alpha-44>0$. The imaginary half-Hessian adds $2I$ to this matrix and has only the phase kernel by weighted Cauchy–Schwarz. Along the one-large-coordinate branch fidelity has nonzero derivative at this contact, so the scalar curve is strictly curved there; its supporting tangent can touch the convex formula only at $F=25/33$. Thus every minimizer has these same ordered amplitudes (the uniform point has $F=1$). The three permutation projectors are independent, their weights positive, so al-simplex Statement 3 gives the nonsingular contact system. This supplies a regular formation fixture without using a putative generic qutrit formula.

An end-to-end rebit run starts from the four axis rays, verifies each finite master with rational arithmetic and isolates the roots of the rational angular price by Sturm intervals. It takes 4, 8, 14, 19 and 24 added rays to price the master's own field to $10^{-2},10^{-4},10^{-6},10^{-8},10^{-10}$. A posteriori Newton validation succeeds after **21 additions** at own gap $1.72\,10^{-9}$. The exact inverse bound is below 8.462 and the first-step bound below $3.80\,10^{-5}$. In the local real ray coordinate $u$ the Bloch point rotates by $2\arctan u$; derivatives of order $k=1,2,3$ have norm at most $2k!$ from $(1+iu)/(1-iu)=-1+2/(1-iu)$. Thus for the seven equations a Jacobian Lipschitz bound of 300 suffices on the tested ball: the largest second partial of a gradient equation is at most $72+2\cdot12=96$ in its position variable, the two position-field entries at most four, and mean and value second partials at most 24. Summing the squares of all those entries gives a norm below 300. The code checks $8M(300)\beta<1$ in rational arithmetic and positive weights throughout the ball. Two Newton updates with 80-bit dyadic proposals and an exact positive mean repair reduce the verified width to $2.63\,10^{-20}$. The width compares the repaired cost with the known value $1/100$; the analytic square $(\sin\theta-0.1)^2$ supplies the lower side. Exact Sturm pricing replaces a price net, and this run does not exercise the far-region certificate. The switch is the a-posteriori Newton test. The uniform switch threshold with the recorded constants is $4.4\,10^{-11}$; the gap after the last of the 24 additions is still $5.4\,10^{-11}$. The one-time enumeration bound is about $10^{67}$ with rigorous constants and about $10^{47}$ if sampled sharper constants are substituted. Only the former is proved. [Verified exchange record](../runs/al-smoothed/rebit-exchange.json)

For the generic qubit quadratic, 24 independent draws at each size give 10.875 basis changes at $M=64$ and 41.625 at $M=1024$ along the moving-contact segment. On the fixed-contact path the corresponding averages are 1.917 and 1.542. These observations check the two regimes in Statement 10. [Sphere pivot counts and standard errors](../runs/al-smoothed/pivot-sphere.json)

Six numerical checks of Statement 15, three each at ranks three and four, reconstruct the means and make the predicted contact slack zero to roundoff. The spanning frames have linear dimensions five and nine. Sampled minimum normal Hessians range from 0.825 to 2.438; the rigorous-formula coefficient $\mu$ evaluated numerically ranges from $1.14\,10^{-9}$ to $7.02\,10^{-5}$. Small lower estimates for transverse curvature need not match the observed conditioning. The output includes least weights, nonzero frame and sliced Jacobian singular values, and tangent Hessian residuals. [Family checks](../runs/al-smoothed/wootters-families.json)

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

## Comparison with worst-case work

| Statement | Meaning for worst-case work |
|---|---|
| 1 | At a singular contact the finite Newton condition can be infinite. |
| 2 | The packing cost stops at a geometry-dependent accuracy; uniform exchange must continue to its requested tolerance. |
| 3 | Only refinement is double logarithmic; the explicit generic setup is already prohibitive on the three examples above. |
| 4 | Removing a null algebraic exceptional set leaves the worst-case input untouched. Properness follows from the dimension count. A concrete good cost at every rank is $-\sum_jP_{jj}^2$ in a mean eigenbasis: the slack $1-\sum_j|z_j|^4$ has exactly the basis rays as zeros with Hessian $4I$, independent projectors and positive weights. |
| 5 | The logarithm of the condition has controlled average under full coefficient noise; a fixed worst case or noise confined to affine costs need not improve. |
| 6 | Uniform tolerance after one favourable draw does not establish a matching worst-case transfer equality. |
| 7 | The two-qubit rank-two formula avoids generic exchange even on highly conditioned examples; finite-contact regularity fails on open higher-rank strata. |
| 8 | Small shell probability controls volume, not the complexity of finding a preparation on either side. |
| 9 | A margin alone permits exponentially many oracle calls and increasing boson rank. |
| 10 | Moving-contact right-hand-side pivots scale differently from fixed-contact pivots; neither law bounds worst-case cold starts. |
| 11 | A fixed-size eigensolve handles these quadratics even when an isolated-contact condition diverges. |
| 12 | Truncation yields a small power saving at fixed noise for sufficiently fine accuracy, without a finite untruncated expected setup theorem. |
| 13 | Internal randomization gives a uniform original-input guarantee but no lower exponent than fallback at noise of order tolerance. |
| 14–15 | Explicit two-qubit contact geometry makes tangential certification finite; general unknown contact families leave a lower-dimensional global price. |

## What to measure as the margin

For a specified certified field fix a radius in projector distance and exclude **all** its contact balls (or a tube about the full manifold). The margin is the infimum of the slack on the closed complement. Record the cheapest non-contact local minimum, its residual and distance from the contact set, and the lowest boundary price on the excluded balls. A small value at a second contact measures degeneracy of the law, not the far margin. A multistart minimum is an upper estimate of this infimum; a validated cover or analytic bound supplies the lower estimate consumed by Statement 3. Record $\lambda_{\min}\rho$ separately for the sensitivity of the extracted field.

## Prior work

Hauenstein and Sottile, §1, Theorem 2, describe a certified Newton basin for square polynomial systems in Smale's $\alpha$-theory. Here the local Newton estimate uses an inverse and Lipschitz Jacobian bound. The spatial far certificate makes that local information applicable to an original global roof.

The gap, bordered system, packing bound and deterministic global pricing are [al-simplex]{.node}, Statements 1, 3–5. Flinth, de Gournay and Weiss, Theorem 3.11, give local exchange-rate results under nondegeneracy for their total-variation problem. Jongen, Twilt and Weber, Theorems 2.3–2.4 and the reduction principle after Definition 2.5, address stability of semi-infinite feasible sets; their genericity varies constraint functions in an ambient function space. Here the exact barycentre, finite degree-five jet family and the continued global pricing proof need separate arguments. The quantitative recruiting, cap reuse and smoothed bounds above are those arguments.

The spherical tube input is Bürgisser, Cucker and Lotz, Theorem 1.2. The transfer to an offset Gaussian uses the cap mixture in Statement 5. The elimination input is Basu, Theorem 2.27. Nie and Ranestad, Proposition 2.1 and Theorem 2.2, count critical solutions of generic polynomial optimisation systems. The Hermitian field appears at many linked constraints here, and a degree for a generic KKT solution is not the degree of the exceptional-input hypersurface. Bonnet, Dadush, Grupel, Huiberts and Livshyts, §1 before Theorem 1, describe Borgwardt's bound for rotationally symmetric random halfspace normals; their Theorem 1 concerns the resulting polytope diameter. Statement 10 deals instead with the specified right-hand-side path of the finite roof master. The local copies and the passages read are indexed in [the algorithm bibliography](../refs/NEW-algorithm.md).

## Open questions

For scalar pure costs, degrees two through four may admit general-rank genericity with weaker interpolation hypotheses. The efficient exponent and constants for polynomial smoothing, and a practical estimate of the one-time far cost for generic entropy, remain open. On the unrestricted two-qudit formation problem at local dimensions 20–100 there is no typical running-time theorem here. A precise next question is whether, on full-rank non-absolutely-separable unitary orbits, a stratified condition covering nonsmooth product contacts and families of optimal laws has a power tail under small global rotations. The rank-two proof relies on two product roots and fails as soon as their chord ceases to describe the preparation. A bound for the pivot rule of a specified solver at one fixed target is a different question from the solved diameter-path example. For a fixed degree and exact algebraic coefficients, even the unsmoothed roof admits real quantifier elimination: existentially quantify at most $D$ projectors and their weights for a feasible upper law, and universally quantify a test ray for a feasible lower field. Equality of endpoints characterises the value by [al-simplex]{.node}, Statement 1. Exact elimination may be far more expensive than the numerical master; it rules out inferring a universal algorithmic lower bound from contact degeneracy alone.

## Proposed dictionary entries

None. The condition, noise scales and pivot path are specified locally.

## Is this the natural form?

For a certificate the costly object is the minimum over all rays. A positive margin lets one verify most of that minimum once. Exchange needs enough information to select representatives, whereas Newton needs accurate positions and a stable mean. The two demands set different scales. Keeping them separate gives a uniform result for every later tolerance on the same draw. For entropy the natural random input must also be specified: changing the mean on one support and rotating the physical cut give different exceptional sets, different exponents and different transport costs.
