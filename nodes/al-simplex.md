---
id: "al-simplex"
title: "Pricing a pure state"
status: "accepted"
depends: "[rf-duality]{.node}, [rf-continuity]{.node}, [bo-lift]{.node}, [rf-flat]{.node}, [rb-toeplitz]{.node}, [rb-analysis]{.node}, [rb-beyond]{.node}, [qb-formation]{.node}"
source: "nodes/al-simplex.md"
---

Build the threshold exchange below for small supports. For formation on two large qudits, build its second part first: optimise an isometry to obtain a preparation, extract its field, and spend the remaining work on a global lower bound. Both use the same stopping test. The cheaper implementation can look for **any** sufficiently underpriced ray. Finding the very cheapest ray at every pivot serves no purpose when another ray already pays for the pivot. No assumption about a typical input enters the certificate.

## The algorithm

A preparation gives an upper bound. An observable whose expectation never exceeds the pure cost gives a lower bound. The finite master prices the rays already seen. Pricing searches for a missing ray that violates its inequalities, or supplies a proof that a small constant shift makes every inequality hold.

::: {.hyp #H1}

Work on the support $V$ of the input, with $r=\dim V$, $\lambda=\lambda_{\min}(\rho|_V)>0$. The rays are complex unless the instance is explicitly real. Write $\operatorname{dist}(P,Q)=\sqrt{1-\operatorname{tr}(PQ)}$. The continuous cost is bounded in $[a,b]$. Computational claims require arbitrarily tight cost enclosures and an effective upper modulus $\omega(h)\downarrow0$, or one of the explicit global oracles below. The dimension counts and invariant cap powers below are for complex rays. On the rebit restrict fields to real symmetric matrices: replace $r^2$ by $3$, $2(r-1)$ by $1$ in the chart and Newton counts, and use the explicit circle cap fraction below. An unqualified black box for a continuous function cannot certify a minimum from finitely many evaluations: a negative continuous bump can avoid all the queried points.

:::

1. Input $\rho,f,\varepsilon>0$. At rank one return its one ray and the cost enclosure (refine to the tolerance). Otherwise compress all observables to $V$. Start with an archive whose convex hull contains a neighbourhood of $\rho$ in the trace-one affine space. One explicit seed uses the spectral rays of $\rho\pm(\lambda/2)E_j$ for every vector of an orthonormal Hilbert–Schmidt basis of traceless Hermitians. Keep all seed and subsequent inequalities. Zero-weight columns can leave the displayed preparation.
2. On each archived ray $P_i$ retain a fixed rational upper cost $b_i$ with $0\le b_i-f(P_i)\le\eta$, $\eta\le\varepsilon/16$ (use $\eta=0$ in exact real arithmetic). Solve the finite LP $\min\sum p_i b_i$ subject to $p_i\ge0,\ \sum p_iP_i=\rho$. Return a basic feasible optimum (an optimal weight vector whose positive projector columns are linearly independent) and a Hermitian finite multiplier $W$ with $y_W(P_i)\le b_i$ and $\operatorname{tr}W\rho=U=\sum p_i b_i$. Check these identities. The output upper preparation costs at most $U$.
3. Optionally propose extra rays by local pricing, cooling, or solving the contact equations. Add a proposal immediately if its verified upper reduced cost is below $-\varepsilon/2$. Attempts at this step have a finite work budget. An independently verified better preparation or global field can improve the running bounds at any time. A slide contributes new columns to the archive.
4. Otherwise run global threshold pricing. Cover the ray charts by boxes. From the centre's cost enclosure and a modulus for $g_W$, bound each whole box from below. Discard boxes bounded below by $-\varepsilon$. Add a centre with upper reduced cost below $-\varepsilon/2$ and restart at step 2. Bisect unresolved boxes in all coordinates fairly. An exact polynomial sign test or the boson test below may discharge a box or the entire domain. Keeping every box bound gives $\ell\le e(W)$. The classical variant instead requests a true $\delta$-optimal ray, with verified reduced cost $v$ and $v-\delta\le e(W)$.
5. On covering the domain, return $[L,U]=[\operatorname{tr}W\rho+\ell,U]$, the preparation, $W$, and the pricing proof. Equivalently return $W+\ell I$ as a globally feasible field. Stop as soon as the best verified endpoints satisfy $U-L\le\varepsilon$. For strict inequality run with a smaller internal tolerance. To compute a convergent sequence, halve the tolerance, refine upper costs, and retain the archive. A resource-limited run returns its best verified interval, attained width, and any separately labelled search estimate.

::: {.hyp #H2}

For polynomial pricing assume $f(z)=\langle z^{\otimes k},Fz^{\otimes k}\rangle$ with known Hermitian $F$. For formation assume an explicitly given tensor product and a support embedding, with entropy in bits. H1 alone suffices when only the modulus is used.

:::

::: {.hyp #H3}

Local Newton conclusions concern distinct positive rows, a twice differentiable cost in their charts and the stated Jacobian test. Quadratic convergence additionally requires locally Lipschitz second derivatives there. No differentiability is assumed of a hard pricing minimiser in the global exchange proof.

:::

::: {.hyp #H4}

Weak convergence of laws means convergence of their integrals against every continuous scalar test function. Relative entropy $D(\mu\Vert\nu)=\int\ln(d\mu/d\nu)\,d\mu$ is infinite without absolute continuity; reverse relative entropy exchanges the arguments. The Legendre transform of a convex $A$ is $A^*(x)=\sup_s(\langle s,x\rangle-A(s))$. The Husimi law weighs coherent rays by their overlap with the boson density; its mean generally differs from that density's partial trace, which is the one-body marginal.

Path integrals use normalised invariant measure on the actual ray space. A fixed-level short-step count assumes strict feasibility, an initial point satisfying the stated decrement and exact barrier derivatives. Dimension-dependent practical estimates in Part two assume the support eigendecomposition is supplied.

:::

## The finite master and the contact equations

::: {.statement title="1. The finite dual, the gap and a basis"}

Under [H1]{.usehyp} the nonconvex $m$-atom problem with weights on the probability simplex has dual $\sup_W[\operatorname{tr}W\rho+e(W)]$ for every $m\ge1$. The dual is attained and exact for $m\ge r^2$, or earlier if an optimal law fits. For any feasible law and any field, subtracting this dual value from the law's cost gives a nonnegative gap. For an exact finite master this gap equals $-e(W)$ at its optimum.
:::

::: proof

::: {.step #p1-s1}

First pay the multiplier for the target mean.

::: pf

The remaining infimum is $\inf_{p,\psi}\sum p_i g_W(P_i)=e(W)$: concentrate the probability on one minimiser. If the weights are unrestricted nonnegative numbers, minimisation instead imposes $e(W)\ge0$ and gives the equivalent shifted-field dual. The trace constraint in the primal supplies the normalisation. [rf-duality]{.node}, Statements 2, 3 and 5, give attainment on $V$, equality with the roof and the support bound. Positive-mass atoms of an optimum must minimise $g_W$ because their mean excess over its minimum is zero.
:::
:::

::: {.step #p1-s2}

A basic preparation uses independent projectors.

::: pf

A real dependence among positive columns allows opposite small weight perturbations preserving the mean and trace. Conversely independence forces identical weights in any two feasible laws averaging to this one, as both must live on its support. In a spanning finite dictionary this independent support can be completed to a square basis with zero basic weights. The uniqueness argument is also [rf-duality]{.node}, Statement 4. The value interpolations alone determine the multiplier only for a spanning basis. For differentiable costs the values and first derivatives at known optimal atoms determine the normalised field: their difference $D$ has $\langle z,Dz\rangle=0$ and $\langle u,Dz\rangle=0$ for every $u\perp z$ (vary both $u$ and $iu$). Thus $Dz=0$ on rays spanning $V$.
:::
:::

::: {.step .qed}

Integrate the pointwise inequality.

::: pf

Every prepared mean costs at least $\operatorname{tr}W\rho+e(W)$. Equality of finite primal and dual objectives supplies the gap formula. For upper-enclosed costs the same formula bounds the gap from the reported upper endpoint. The active support, its tangent directions and the curvature in Statement 3 are the local data needed in a degenerate basis.
:::
:::
:::


::: {.statement title="2. What an atom satisfies"}

For an optimal field $W$ and an optimal preparation, at positive mass the first derivative of $g_W$ vanishes when it exists. Its Hessian is positive semidefinite when it exists. For symmetric $k$-body $F$ let $H_z$ be its contraction by $k-1$ copies of the unit vector $z$ (compress $F$ to the symmetric space first). The equation on $V$ is
$$
(kH_z-W)z=[(k-1)f(z)+e(W)]z .
$$
For formation in bits it is $\Pi_V(K_A\otimes I)z=(W+e(W)I)z$, where $K_A=-\log_2\sigma_A$ on its support and may be set to zero on its kernel **in this vector product**. Formation as a function of the ray is $C^1$ and Lipschitz even at Schmidt-rank loss. It need not have a finite Hessian there.
:::

::: proof

::: {.step #p2-s1}

Differentiate on a horizontal tangent $u\perp z$.

::: pf

Each ket and bra slot of a condensate gives the same term. Hence the derivative is $2\operatorname{Re}\langle u,(kH_z-W)z\rangle$. Its longitudinal component is $kf-y_W$. The value equation gives the displayed factor. For example $F$ representing $f=\langle Z\rangle^2$, $k=2$, and a contact with $\langle Z\rangle=t\ne0$, $|t|<1$, has normalised $W=2tZ-t^2I$ from $(\langle Z\rangle-t)^2\ge0$. The unscaled contraction $tZ$ does not satisfy the proposed equation.
:::
:::

::: {.step #p2-s2}

Differentiate entropy in amplitude coordinates.

::: pf

Reshape $z$ as a matrix $A$. Its singular values $s_j$ give $S=\sum_j\phi(s_j)$ with $\phi(t)=-t^2\log_2 t^2$, $\phi(0)=\phi'(0)=0$. For a rectangular perturbation $B$, the derivative is $\operatorname{Re}\operatorname{tr}[(U\operatorname{diag}\phi'(s_j)V^\dagger)^\dagger B]$ in a thin singular value decomposition. To see it, apply the even extension of $\phi$ to the Hermitian block matrix with off-diagonal blocks $A,A^\dagger$ and divide the trace by two. For polynomials, cyclicity gives $d\operatorname{tr}p(M)=\operatorname{tr}p'(M)dM$. Uniformly approximate the continuous derivative on a bounded interval by polynomials and integrate them, obtaining the same identity and a continuous derivative for $\phi$. Zero singular values contribute zero. For normalised amplitudes the extra radial term $-2A/\ln2$ has zero tangent pairing. The remaining pairing is $2\operatorname{Re}\langle u,(K_A\otimes I)z\rangle$ and its radial expectation is $f$. This proves the equation even at a product ray.
:::
:::

::: {.step .qed}

The same computation gives a usable modulus.

::: pf

On the amplitude unit ball, $|\phi'(t)|\le 2/\ln2<3$ (the other interior extremum has magnitude $4e^{-3/2}/\ln2$). The gradient has Frobenius norm at most $3\sqrt{s}$, $s=\min(d_A,d_B)$. Align phases to get $\|z-w\|\le\sqrt2\,\operatorname{dist}(P,Q)$. Thus $\omega(h)=3\sqrt{2s}\,h$ works. The entropy of unrestricted density matrices has different boundary regularity. Along $\cos t|00\rangle+\sin t|11\rangle$ the cost $h_2(\sin^2t)$ has an unbounded second difference divided by $t^2$. The positive-Hessian and Newton tests require their stated regularity.
:::
:::
:::


::: {.statement title="3. The square Newton system and its exact invertibility test"}

Under [H3]{.usehyp} use the scalar gauge $e=0$ in the contact **equations**: impose $g_W(z_i)=0$, $dg_W(z_i)=0$, $\sum p_iP_i=\rho$. A root still needs global pricing. With $n=2(r-1)$ ray coordinates per atom there are $r^2+m(n+1)$ unknowns and equations. At a root with $p_i>0$, set
$$
 B(u,v)=\sum_i[p_i\,dP_i(u_i)+v_iP_i],\qquad H=\operatorname{diag}(p_i D^2g_W(z_i),0_{\rm weights}).
$$
The charts remove each ray’s phase. At a positive root the atoms span the support, so $B$ is onto. The derivative is invertible exactly when $B$ is onto and the symmetric form $H$ restricted to $\ker B$ is nonsingular. At a minimum this means $\ker H\cap\ker B=0$. Positive definite contact Hessians and independent projectors suffice. In smooth local charts Newton has quadratic convergence if the Jacobian is locally Lipschitz; continuous Jacobian suffices for superlinear local convergence.
:::

::: proof

::: {.step #p3-s1}

Differentiate the constrained Lagrangian.

::: pf

Rescale the gradient rows by the positive $p_i$. Terms involving $dp_i$ in those rows vanish by stationarity. Ordering position and weight derivatives together gives the bordered matrix with blocks $(H,-B^*;B,0)$. A null vector satisfies $Bx=0$, $Hx=B^*w$. Since $\operatorname{im}B^*=(\ker B)^\perp$, this is precisely degeneracy of the restricted form, or a free multiplier if $B$ is not onto. Here $B$ is onto automatically: a field perpendicular to its range vanishes to first order at the atoms, hence annihilates their spanning vectors by Statement 1.
:::
:::

::: {.step #p3-s2}

Check curvature only in directions preserving the mean to first order.

::: pf

For semidefinite $H$, $x^\mathsf THx=0$ is equivalent to $Hx=0$. With positive positional Hessians a remaining kernel vector can only perturb the weights, and independence then kills it.
:::
:::

::: {.step .qed}

Newton is local.

::: pf

If $J_*$ is invertible, nearby $\|J^{-1}\|\le2\|J_*^{-1}\|$. Integrate the derivative on the segment from a nearby iterate to the root. The next distance is at most $\|J_*^{-1}\|\operatorname{Lip}(J)$ times the squared distance, or $o(\text{distance})$ under continuity. Choose the starting ball small enough for invariance, positive weights and valid charts. A floating-point Newton root by itself supplies neither mean feasibility nor a global inequality.
:::
:::
:::


## Global convergence

::: {.statement title="4. A packing bound for exchange"}

Let $B_0$ bound the spectral spread of every finite multiplier and let $\Omega(h)=\omega(h)+B_0 h$. Write $D=r^2-1$. The explicit seed above gives $B_0=4\sqrt D(b-a+\eta)/\lambda$ for $r>1$. On the rebit the disjoint-cap count is $\lfloor\pi/(2\arcsin(h/2))\rfloor\le\pi/h$ by the circle cap fraction. On complex rays threshold exchange makes at most $(2/h)^{2(r-1)}$ additions whenever $\Omega(h)\le\varepsilon/2-\eta$. Exact-master classical exchange with certified $\delta$-accurate pricing terminates for every $\varepsilon>\delta$ with this same bound using $\Omega(h)\le\varepsilon-\delta$ and $\eta=0$. For Lipschitz costs this gives a best-gap rate of order $k^{-1/[2(r-1)]}$ above the oracle floor after $k$ additions. The rebit exponent is one. Worst-case pricing work is additional.
:::

::: proof

::: {.step #p4-s1}

The archive bounds all optimal multipliers.

::: pf

Its seed contains the Hilbert–Schmidt ball of radius $\lambda/(2\sqrt D)$ about $\rho$: the convex hull of the signed coordinate directions contains that ball by Cauchy–Schwarz. On the hull the field expectation is at most $b+\eta$, at $\rho$ it is $U\ge a$. Evaluate in the direction of the traceless part of the field and multiply its norm bound by two to bound the spread. This also fixes the scalar part through $U$. More economical stabilisation uses a grid of radius $h_0$, $h_0^2<\lambda$. A seed point near a top eigenray of $W$ has expectation at least $\lambda_{\max}(W)-h_0^2\operatorname{spread}(W)$, whereas $\operatorname{tr}W\rho\le\lambda_{\max}(W)-\lambda\operatorname{spread}(W)$. Thus $B_0=(b-a+\eta)/(\lambda-h_0^2)$ suffices whenever that master is feasible. A globally feasible normalised optimal field obeys the limiting bound $(b-a)/\lambda$ by the same argument with all rays.
:::
:::

::: {.step #p4-s2}

A rejected field inserts a separated point.

::: pf

Old rays have $g_W\ge-\eta$. Every new threshold cut has $g_W<-\varepsilon/2$. The symbol changes by at most $\operatorname{spread}(W)\operatorname{dist}(P,Q)$: subtract the midpoint scalar and use $\|P-Q\|_1=2\operatorname{dist}(P,Q)$. For classical pricing stop if $v-\delta\ge-\varepsilon$; otherwise $v<-(\varepsilon-\delta)$. The corresponding radii in the statement separate every new ray from all earlier ones, regardless of ties or degenerate pivots.
:::
:::

::: {.step #p4-s3}

Count disjoint caps.

::: pf

The squared overlap with a fixed ray of a uniform complex unit vector has tail $\Pr(|z_1|^2\ge1-h^2)=h^{2(r-1)}$. Indeed normalised independent complex Gaussians have this law: condition on the sum of the other $r-1$ independent unit exponentials and integrate the exponential tail of the first. Since $d$ is half a trace norm, radius-$h/2$ caps around the inserted rays are disjoint up to boundaries. On the rebit the cap fraction is $2\arcsin(h/2)/\pi$ at radius $h/2$. Invert the count for the stated rate. Bisection pricing terminates because any small enough box with lower estimate below $-\varepsilon$ has centre upper price below $-\varepsilon/2$ (refine evaluation errors as needed).
:::
:::

::: {.step .qed}

Limits and stalls require their qualifications.

::: pf

With tolerances tending to zero every weak cluster law is optimal: the mean and integral of the continuous cost pass to the limit. In the exact, indefinitely continued classical algorithm the same packing argument for every tolerance excludes infinitely many large violations; shrinking pricing errors gives the same conclusion. With fixed $\delta>0$ the optimal-limit assertion is false. At the rebit centre take $f=-\delta x^2$, the two $z$ poles, and $W=0$. Returning a pole is $\delta$-accurate forever although the $x$ diameter is cheaper. This example also explains a deletion cycle with exact pricing: add $+x$ alone, which must get zero weight; delete all unused columns, reset the valid finite multiplier to zero and repeat. For a spanning interior seed, put zero cost at the two $z$ poles, cost $2$ at both $x$ poles, and cost $-1$ at a pair of other antipodal rays, one with $x>1/2$, interpolating continuously with global minimum $-1$. Choose $W=0$. Every preparation using the new ray with weight $p$ must either use an old negative-$x$ ray, here the $-x$ pole with weight at least $p x$, or have $p=0$. Its cost is at least $p(2x-1)$, so the pivot leaves the finite objective unchanged although the true roof is $-1$. Repeated deletion and the same tie rule cycle even with the protected seed. Keeping cuts prevents a repeated violating column. No strict decrease of $U$ is needed.
:::
:::
:::


::: {.statement title="5. Three ways to price a ray"}

In complex dimension $r$, a chart cube of side $2/M$ has radius at most $\sqrt{2(r-1)}/M$ from its centre in projector distance. Under [H2]{.usehyp}, for a polynomial of degree $k$, $N\ge k$, there is also a boson lower price $\ell_N$ with
$$
0\le e(W)-\ell_N\le (4kr/N)\inf_c\|G-cI\|_{\rm op},\qquad G=F-\left.\frac1k\sum_{j=1}^k W_j\right|_{\rm sym}.
$$
Finally a verified Hessian lower bound on a whole coordinate ball can remove that ball from the global search.
:::

::: proof

::: {.step #p5-s1}

Cover by elementary charts.

::: pf

Make a largest amplitude one by complex rescaling. Every other real and imaginary component lies in $[-1,1]$. Projection on the line of a box centre $v$ gives $\operatorname{dist}(P_u,P_v)\le\|u-v\|/\|u\|$, and $\|u\|\ge1$. With an orthogonal unnormalised basis multiply the radius by $\sqrt{\max\|v_j\|^2/\min\|v_j\|^2}$. The minimum sampled lower price minus $\Omega(h)$ is valid. There are at most $r M^{2(r-1)}$ centres. At any centre its true cost minus the symbol gives an upper price. For a polynomial $\omega(h)=2k\inf_c\|F-cI\|h$ follows by telescoping tensor products in trace norm. For formation use Statement 2.
:::
:::

::: {.step #p5-s2}

Lift and round a ground state.

::: pf

Compress $G\otimes I^{\otimes(N-k)}$ to the symmetric $N$-particle subspace. Its minimum eigenvalue is $\ell_N$. Condensate trials give the upper inequality $\ell_N\le e(W)$. For a ground density matrix $\Gamma$, the probability law $D_N\langle z^{\otimes N},\Gamma z^{\otimes N}\rangle\,d\nu$, $D_N=\binom{N+r-1}{r-1}$, approximates its $k$-particle marginal by a mixture of condensates within $4kr/N$ in trace norm (Lewin–Nam–Rougerie, Theorem 2.1, Eq. (2.7)). Taking expectations of $G-cI$ bounds the mean Hartree price of this law by the displayed upper endpoint. The minimum cannot exceed its mean. A lower enclosure of $\ell_N$ requires a positive-semidefinite test or certified eigensolver; a Ritz trial gives an upper eigenvalue estimate. This proof uses finite de Finetti, not the commutator limit in [bo-hbar]{.node}. Complex bosons price complex rays; the same convergence conclusion for a real-only cost does not follow by complexification.
:::
:::

::: {.step .qed}

Remove only neighbourhoods with a verified floor.

::: pf

In an ordinary ray chart suppose $D^2g_W\succeq\mu I$ throughout a convex ball of radius $s$, $\mu>0$, with centre value $\ge v$ and gradient norm $\le b_1$. Twice integrating along radii gives $g_W\ge v-b_1 t+\mu t^2/2$ for $0\le t\le s$. Its minimum is at $t=\min(s,b_1/\mu)$. A centre Hessian lower bound $\mu_0$ and a Hessian Lipschitz bound $K$ yield $\mu=\mu_0-Ks$ if positive. No observed point Hessian by itself certifies a neighbourhood of a specified size. Cover the complement or bound it by another global oracle.
:::
:::
:::


::: {.statement title="6. A typical uniqueness statement and a limit on identification"}

Fix an interior $\rho$. Add $\sum_j a_j \xi_j\phi_j$ to any continuous $f$, where $(\phi_j)$ is a countable family separating probability laws, the nonzero deterministic $a_j$ make the series uniformly absolutely convergent for $|\xi_j|\le1$, and the independent $\xi_j$ have densities supported in $[-1,1]$. Almost surely the optimal law is unique and has at most $r^2$ atoms. The perturbation can be arbitrarily small, also in $C^s$ using smooth tests and summable $C^s$ norms. Finite exact identification by plain exchange fails even with a unique, strictly complementary, nondegenerate optimum.
:::

::: proof

::: {.step #p6-s1}

Condition on all coefficients except one.

::: pf

The value as a function of that coefficient is an infimum of affine functions. Its left and right slopes exist and agree outside a countable set (one-sided derivatives are monotone). At a differentiability point every optimal law gives the same slope $a_j\int\phi_j\,d\mu$ by testing it at both neighbouring coefficients. Independence, a density and a countable intersection give simultaneous agreement for all tests. For instance real polynomials in the projector entries are uniformly dense by Stone–Weierstrass. Thus the law is unique, hence extreme, and Statement 1 supplies the count.
:::
:::

::: {.step #p6-s2}

An algebraic exchange need never hit either true contact.

::: pf

On the rebit use $f=x^2$ and mean $(z,x)=(0,t)$ with $t=1/\pi$. The unique optimal chord has $x=t$, $z=\pm\sqrt{1-t^2}$, by zero variance. The unique normalised plane is $2tx-t^2$. Both contact curvatures are $2(1-t^2)>0$, both weights are positive, and there is strict slack elsewhere. Start from the four axis points. Every vertex of the finite dual is obtained by solving linear equations in archived coordinates and costs, independent of the objective's right-hand-side parameter $t$. Choose a vertex optimum at each step. If the coordinates are algebraic, so is that vertex. The minimum of the nonconstant trigonometric polynomial $x^2-y_W$ occurs at a root of its derivative; rational half-angle substitution gives an algebraic equation and the chart pole is algebraic too. Thus every exact priced point is algebraic. Neither true contact is ever inserted. Here strict complementarity means that all contacts have positive weights and every other ray has positive slack, uniformly off any neighbourhood of the contacts. The complex qubit has the same obstruction with $f=x^2+y^2$ and mean $(t,0,0)$. Its adjusted slack is $(x-t)^2+y^2$, with positive curvature at both zeros since $z\ne0$. At an algebraic plane, for a fixed height $z$ choose the horizontal direction along $(b_x,b_y)$. If its length $b_h$ is nonzero, minimising becomes minimising $1-z^2-b_z z-b_h\sqrt{1-z^2}$ on $[-1,1]$. Interior critical heights satisfy a nonzero polynomial by squaring the first-derivative equation, and endpoints are algebraic. At $b_h=0$ a pole minimises. An algebraic seed enclosing the mean therefore has exactly the same nonidentification proof.
:::
:::

::: {.step #p6-s3}

There are stable supports even with the full $r^2$ contacts.

::: pf

Choose $r^2$ independent pure projectors (coordinate rays and real and imaginary pair sums suffice), positive weights, and the smooth cost $\prod_i(1-\operatorname{tr}PP_i)$. Its zeros are precisely the selected points with positive definite Hessians. Their hull contains an open set of means with unique positive weights. At each such point Statement 3 and the implicit function theorem preserve the contact solution under small $C^2$ changes of cost and mean. Uniform positive slack off disjoint contact balls and uniform strict convexity inside preserve global minimality and exclude other contacts. This argument also applies with fewer independent positive contacts and an invertible contact system. Thus “usually fewer” requires a distribution or topology.
:::
:::

::: {.step .qed}

Conditional local speed has a precise meaning.

::: pf

With a unique finite optimal law, near-optimal laws converge weakly to it by compactness, so every small disjoint contact ball eventually carries mass near its true weight. If the field is unique, bounded finite fields with vanishing pricing violations converge in the finite-master gauge by compactness and duality. Clustering positions and summing weights then provides starting points arbitrarily close to the ordered root as the balls shrink, if the number of clusters is supplied or candidate clusterings are tried. Under Statement 3 this is eventual entry into a quadratic Newton neighbourhood. A distribution-free expected number of pivots, positive Hessians from this random perturbation alone, and fast typical global certification are open.
:::
:::
:::


## Cooling and the choice of barrier

::: {.statement title="7. The fitted Gibbs path and its certified bias"}

Under [H4]{.usehyp} use natural logarithms for the temperature functional, with costs still measured in bits. For $\tau>0$, the objective $\Phi_\tau(W)=\operatorname{tr}W\rho-\tau\ln\int\exp(-g_W/\tau)d\nu$ has a unique maximiser on traceless fields. Its density $p$ has mean $\rho$. Writing $n=2(r-1)$, $s_W=\operatorname{spread}(W)$, the hard dual and the Gibbs preparation bound the roof with gap at most
$$
\omega(h)+s_Wh+n\tau\ln(1/h),\qquad 0<h\le1.
$$
All weak limits are optimal. For continuous costs a unique zero-temperature limit can fail.
:::

::: proof

::: {.step #p7-s1}

Differentiate the partition integral on compact rays.

::: pf

The gradient is $\rho-\int Pp$, and the Hessian is $-\operatorname{Cov}_{p}(y_X,y_Y)/\tau$. The variance is zero exactly for scalars, by full support and the spectral theorem. To see coercivity integrate over the radius-$h$ cap of a top eigenray of $W$. There $y_W\ge\lambda_{\max}(W)-h^2s_W$ and $f\le b$. Hence $\Phi_\tau\le b-(\lambda-h^2)s_W+n\tau\ln(1/h)$. At $W=0$ the value is at least $a$. Taking $h^2=\lambda/2$ bounds the spread by $2[b-a+(n\tau/2)\ln(2/\lambda)]/\lambda$. Strict concavity on the traceless slice now gives attainment and the fitted mean.
:::
:::

::: {.step #p7-s2}

Bound a cap around a true pricing minimiser.

::: pf

On this cap $g_W\le e(W)+\omega(h)+s_Wh$. Its mass is $h^n$. Thus the soft minimum exceeds the true minimum by at most the claimed bound, and is always at least the true minimum. The relative entropy identity gives $\int g_W p=-\tau\ln Z-\tau\int p\ln p\le-\tau\ln Z$. Subtract $e(W)$ to obtain the hard primal-dual gap; the same bound applies to the regularised optimal value minus the roof. Take $h\downarrow0$ with $\tau\ln(1/h)\to0$ and use the field bound. Weak compactness then gives optimal cluster laws. Unique optimality implies convergence. One rigorous continuation is to halve temperatures and refit each concave problem, e.g. gradient ascent with step $\tau$ on traceless fields: the gradient is $1/\tau$-Lipschitz in Hilbert–Schmidt norm since $\|P\|_2=1$. The smoothness inequality gains at least $\tau\|\nabla\Phi\|^2/2$ per step. Bounded superlevels and strict concavity give convergence at each fixed temperature. For approximate mean matching apply the insertion rule of Part two, step 2, before using that ensemble as an upper bound.
:::
:::

::: {.step .qed}

A continuous cost can select alternating families of wells.

::: pf

On the qubit sphere at $\rho=I/2$ take $f=f(u)$, $u=|z|$, which is uniform on $[0,1]$. Antipodal symmetry fits the zero field for every temperature. Give $f$ wells of depth zero at $0,1$. Choose sequences $a_j,b_j>0$, with each next width less than one quarter of both preceding widths, and $a_j/b_j\to\infty$ on even indices, to zero on odd indices. At distances $a_j,2a_j$ from zero prescribe heights $H_{j+1},H_j$, and at distances $b_j,2b_j$ from one prescribe the same heights. Interpolate linearly with the endpoint values zero, and set the central portion to $H_1$. Start with $2(a_1+b_1)<1$, $H_1=1$. Choose $\tau_j$ so $\exp(-H_j/\tau_j)\le2^{-j}\min(a_j,b_j)$ and $\tau_j<H_j$, then set $H_{j+1}=2^{-j}\tau_j$. Outside the two wider intervals the unnormalised mass is at most that exponential. Inside the wider interval of the smaller well its mass is at most twice its width, whereas the larger core contributes at least its width times $\exp(-2^{-j})$. Thus subsequences concentrate alternately on the equator and the poles. This explicit example rules out universal selection even though every cluster law is optimal.
:::
:::
:::


For a smooth convex function $B$ with positive Hessian on an open convex domain, self-concordance means $|D^3B[h,h,h]|\le2(D^2B[h,h])^{3/2}$ at every point and in every direction. A barrier tends to $+\infty$ at every finite boundary point. Its parameter $\vartheta$ bounds $(DB[h])^2/D^2B[h,h]$ for nonzero $h$. On $x>0$, $-\ln x$ satisfies both inequalities with equality and parameter one. The Newton decrement of $G=B+t\langle c,x\rangle$ is $\sqrt{\nabla G^\mathsf T(\nabla^2G)^{-1}\nabla G}$. For cooling, the third derivative test asks whether the absolute skewness of every linear statistic under every Gibbs tilt is at most two.

::: {.statement title="8. A universal barrier exists; Gibbs cooling can violate self-concordance"}

Use the single field $H=W+eI$ for the inequalities $s=f-y_H>0$, where $e$ here is a free scalar, not the minimum $e(W)$. A self-concordant barrier of parameter at most $r^2$ exists on this strict domain. The cost-graph relative entropy used by cooling need not be a barrier or self-concordant. Even at a fixed full-rank mean the ambient skewness can diverge along one fitted path.
:::

::: proof

::: {.step #p8-s1}

Apply the proper-domain theorem with its hypotheses.

::: pf

The set is open, convex and full dimensional: $(a-1)I$ has slack at least one. It contains no line since $y_D$ identically zero forces $D=0$. Lee–Yue, Definition 3 and Theorem 2, give the logarithm of the volume of the polar about the evaluation point and the dimension parameter. Bubeck–Eldan, Theorem 1, use the transform of **Lebesgue** measure on a convex body; one can use the compact graph hull in its affine span. Knowing a roof formula is unnecessary: separation can build membership oracles, and volume algorithms are a possible reduction. Neither theorem makes polar volumes or uniform sampling free. The easy ray law does not give uniform volume on the hull.
:::
:::

::: {.step #p8-s2}

Identify the actual primal regulariser.

::: pf

Let $I(M,c)=\inf\{D(\mu\|\nu):\mathbb E(P,f)=(M,c)\}$. Its conjugate is $\ln\mathbb E_\nu\exp(\langle T,P\rangle+af)$ by the nonnegativity of relative entropy to the tilted density, with equality at that density. Minimising $c+\tau I(\rho,c)$ gives precisely Statement 7's fitted Gibbs law (the relative entropy difference to that law proves optimality). The functional is closed by weak compactness and lower semicontinuity of relative entropy (equivalently its supremum over continuous exponential tests). If a supporting face has positive ray measure, conditioning on that face costs only minus the logarithm of its mass. For example $f=\max(0,z)$ has a lower face $c=0$ containing the means of the southern hemisphere. Thus boundary blowup fails.
:::
:::

::: {.step .qed}

Test the third derivative.

::: pf

For the log partition in a linear direction, the second and third derivatives are the variance and third central moment. The Hessian and third derivative formulas for its Legendre transform follow by differentiating the inverse gradient map; the absolute standardised ratio is unchanged. Along the rebit law proportional to $\exp(-\sin^2\theta/\tau+s\cos\theta)$, the two nondegenerate wells at $0,\pi$ have masses tending to $p,1-p$ with odds $e^{2s}$: outside fixed neighbourhoods the mass is exponentially small, and a shift by $\pi$ equates the untilted well integrals. In direction $\cos\theta$ the limiting absolute skewness is $|1-2p|/\sqrt{p(1-p)}$, arbitrarily large for finite choices of $s$. The complex qubit has the same counterexample with $f=1-z^2$ and tilt $sz$: symmetry $z\mapsto-z$ matches the untilted cap integrals and the complement has exponentially small relative mass. This failure also occurs along a path fitted to a fixed noncentral mean: fix the mean $2p-1$ along the tilt axis. For each $\tau$ its unique tilt is bracketed by $s-\delta,s+\delta$ for all sufficiently small $\tau$, since the scalar mean is strictly increasing in tilt and converges there to $\tanh(s\pm\delta)$. Let $\delta\downarrow0$. In particular a pair of unequal weights alone need not violate the bound $2$. Across means the ratios are unbounded, so no fixed multiple of this regulariser is self-concordant on the whole hull. Along each fixed interior mean the displayed direction has a finite limiting skewness. Indeed all linear statistics in this particular rebit example have uniformly bounded skewness along that path. Rescale the coordinates to $(\cos\theta,\sin\theta/\sqrt\tau,\sin^2\theta/\tau)$. At low temperature their moments through order three converge to those of $(S,Y,Y^2)$, where $S$ takes both signs with the fitted probabilities and $Y$ is an independent centred Gaussian of variance $1/2$. This follows by rescaling about each well and dominating the polynomial moments with a Gaussian using $\sin^2\theta\asymp\theta^2$ locally. The limiting covariance is positive definite, so the standardised third moment is uniformly bounded in all directions by compactness of the unit sphere. In particular the cost direction at equal weights has limiting skewness $\sqrt8$. Away from zero temperature compactness and positive covariance suffice, including $\tau=\infty$ by convergence to the finite mean-matching linear tilt. Review B reports numerical growth on its own fixed three-well path.

A different three-well rebit gives an analytic single-path counterexample. Take $y=\sin\theta$, $f=y^2(1-y)$ and fix the mean at the origin. Reflection about the vertical axis forces the horizontal tilt to vanish. The unique vertical tilt $b$ fits $\mathbb E y=0$ under $\exp[-f/\tau+by]$ with arcsine base density $1/(\pi\sqrt{1-y^2})$. Uniformly for $|b|\le2|\ln\tau|$, the mass integral from a fixed small neighbourhood of $y=0$ is asymptotic to $\sqrt{\tau/\pi}$. Its conditional mean is $\tau(b/2+3/4+o(1))$. To see the latter, put $y=\sqrt\tau\,u$. Expand $\exp[\sqrt\tau(u^3+bu)]$ to first order against $e^{-u^2}$. The denominator's odd first-order term integrates to zero, and the numerator uses Gaussian moments $1/2,3/4$. On $|u|\le|\ln\tau|$ the integrated second-order remainder is $O(\tau(1+|b|)^2)$ before the outer factor $\sqrt\tau$; the arcsine factor changes by $O(\tau u^2)$. The rest of the small neighbourhood is bounded by Gaussian tails using $1-y$ bounded below. Its conditional variance and absolute third raw moment are $O(\tau)$ and $O(\tau^{3/2})$. At $y=1$ the substitution $1-y=\tau v$ gives a mass asymptotic to a positive constant times $e^b\sqrt\tau$, with conditional first three moments tending to one. The dominance there is $v^{-1/2}e^{-c v}$ uniformly for these tilts; the remaining arcs have exponentially small mass. For any fixed $0<\delta<1$, compare $b=(1+\delta)\ln\tau$ and $(1-\delta)\ln\tau$. The mean is negative in the first case and positive in the second, so the fitted $b/\ln\tau\to1$ by monotonicity. At the fitted tilt, balance of the two conditional means gives north-well probability $p_\tau=\tau(|b_\tau|/2-3/4)(1+o(1))\sim\tau|\ln\tau|/2$ (write $b_\tau=b$ for the fitted tilt). Consequently $\mathbb E y^2\sim p_\tau$ and $\mathbb E y^3\sim p_\tau$. The mean is zero, so the skewness grows like $p_\tau^{-1/2}$ at **one fixed full-rank mean**. This rules out even a fixed mean-dependent multiplier for the whole regulariser along this example. The violating linear statistic tests the ambient graph-hull regulariser at a point of the fitted path. A separate estimate for its one-dimensional fixed-mean slice or for a different path algorithm is still possible. A $\tau\ln(1/\tau)$ regularised-value penalty has its own cap-volume origin (e.g. $\sin^2\theta$ has partition integral of order $\sqrt{\tau}$ by quadratic comparison). It does not imply the same order for the unregularised cost, which in that example is $O(\tau)$ by the same Gaussian comparison.
:::
:::
:::


::: {.statement title="9. Integral log slack gives a different law"}

Maximise $\operatorname{tr}H\rho+\tau\int\ln(f-y_H)d\nu$ on strict slack. At any interior stationary point $p=\tau/(f-y_H)$ is a probability density of mean $\rho$ and its cost minus the feasible field expectation is exactly $\tau$. Shifting the field optimally improves that gap to $\tau-e(H)$. The integral can be finite on the boundary. An interior path is not automatic.
:::

::: proof

::: {.step #p9-s1}

Derive the pointwise conjugate.

::: pf

For $s>0$ the minimum over $p>0$ of $ps-\tau\ln p$ is $\tau[1-\ln\tau+\ln s]$, attained at $p=\tau/s$. Integrating gives weak duality to minimising $\int fp-\tau\int\ln p$ under the mean constraint; equality holds at a fitted interior solution. If singular mass is allowed the reverse relative entropy $D(\nu\|\mu)$ uses the density of the absolutely continuous part; any singular optimal mass must occupy zero slack. Differentiating the strict objective gives the mean equation, including mass from its scalar component. Integrating $ps=\tau$ gives the first gap, and adding $e(H)I$ gives the second.
:::
:::

::: {.step #p9-s2}

Check the edge directly.

::: pf

On the circle $1-\cos\theta$ has a quadratic zero and $\int_0^a|\ln\theta|d\theta<\infty$. Consequently the integral fails the defining boundary condition for a barrier. On complex rays of rank $r\ge3$ use $f=(1-\operatorname{tr}PP_*)$ as a local model for integrability of $1/s$: the cap law in Statement 4 gives $\int(1-\operatorname{tr}PP_*)^{-1}d\nu=(r-1)/(r-2)$. In particular a boundary singularity need not have divergent gradient. An explicit missing interior path at the fitted mean uses $r\ge3$, $\rho=I/r$ and $f=1-\max_i\operatorname{tr}(PP_i)$, with $P_i$ the coordinate axes. The symmetries of phases and permutations force any interior maximiser to be scalar by strict concavity. Writing its slack $f+c>0$ requires $c>0$, and normalisation requires $1=\tau\int1/(f+c)$. But $\int1/f\le\sum_i\int1/(1-\operatorname{tr}PP_i)<\infty$. Small $\tau$ makes this impossible.
:::
:::

::: {.step .qed}

On the polynomial circle the strict stationary point exists at an interior mean.

::: pf

The finite-dimensional space of affine circle symbols has bounded near-optimal fields: in the feasible closure $\operatorname{tr}H\rho\le b-\lambda\operatorname{spread}H$ and $\lambda_{\max}(H)\le b$; more generally $\operatorname{tr}H\rho\le b-\lambda\|bI-H\|_{\rm op}$. The logarithmic term grows at most logarithmically in this norm. On a bounded sequence reverse Fatou gives upper semicontinuity with extended log; strict fields exist. A boundary nonnegative trigonometric polynomial slack has an even-order zero unless identically zero. Moving $H$ inward by $-tI$ gives right log derivative $\int 1/s=\infty$ by monotone convergence, outweighing the finite linear loss; identically zero has value $-\infty$. Hence the maximum is strict. [rb-toeplitz]{.node}, Statement 1, factors the slack as $|q_\tau|^2$, giving the claimed reciprocal-square density. Along $\tau\downarrow0$ its gap forces optimal limit laws and fields (use feasibility, the gap and the same field bound). Wherever a limit slack is bounded below, the density tends uniformly to zero. At an atom of a nonzero limiting polynomial slack, a root of a spectral factor approaches the circle (choose the factors consistently; coefficients bounded by their $L^2$ norm, then use continuity of roots). A zero need not carry mass. For affine $f$, all preparations are optimal and slack can tend identically to zero without any approaching roots.
:::
:::
:::


::: {.statement title="10. Finite log determinants give short steps at a fixed level"}

Let $D_N=\dim\operatorname{Sym}^N V$ and use the scalar gauge $H$ of Statement 8. For polynomial $f$ form the **inner** pencil $A_N(H)$ of Statement 5 for $f-y_H$. For any continuous $f$ form the **outer** pencil
$$
T_N(f-y_H)=D_N\int(f-y_H)(P)P^{\otimes N}d\nu(P).
$$
On either strict matrix domain $-\ln\det$ is a self-concordant barrier of parameter $D_N$. The same statement with parameter equal to the archive size holds for the diagonal matrix of finite LP slacks. Newton steps below apply to a fixed level or archive. Changing the level changes the barrier.
:::

::: proof

::: {.step #p10-s1}

Check the barrier directly.

::: pf

Along a line with slack matrix $A>0$ put $X=A^{-1/2}(dA)A^{-1/2}$. The first three derivatives are $-\operatorname{tr}X,\operatorname{tr}X^2,-2\operatorname{tr}X^3$. Their inequalities follow from Cauchy–Schwarz and $\sum|\lambda_i|^3\le(\sum\lambda_i^2)^{3/2}$. Approaching a finite boundary sends a positive eigenvalue to zero. The Hessian is positive definite on an injective affine parameter slice. For the inner pencil evaluate on condensates; for the outer one the linear map on one-body symbols is injective by the next step. A spanning archive is injective as well. Scalars already belong to $H$; keeping an additional free $e$ creates a redundant direction.
:::
:::

::: {.step #p10-s2}

Evaluate the outer symbol and its resolution.

::: pf

The mean of $P^{\otimes N}$ is $I/D_N$ on the symmetric subspace. For example in the occupation basis phases kill off-diagonals and the uniform simplex law of $|z_i|^2$ gives each diagonal $N!(r-1)!/(N+r-1)!$. Thus $\langle z^N,T_Nu\,z^N\rangle=B_Nu(z)$ is a probability average weighted by $|\langle w,z\rangle|^{2N}$. The overlap law in Statement 4 tilted by its $N$th power has mean squared distance $(r-1)/(N+r)$. Unitary symmetry around $z$ then gives $B_N y_H=y_{\tilde H}$ with $\tilde H=(NH+\operatorname{tr}(H)I)/(N+r)$. For any $0<h\le1$,
$$
\|B_N f-f\|_\infty\le\eta_N=\omega(h)+(b-a)(r-1)/[(N+r)h^2].
$$
This is Markov's inequality outside the cap. A Lipschitz constant $K$ improves the bound to $K\sqrt{(r-1)/(N+r)}$ by Cauchy–Schwarz. Positivity of the outer pencil therefore certifies the feasible field $\tilde H-\eta_N I$. Nonnegative scalar slack always gives a semidefinite outer pencil; positive scalar slack gives strict positivity. The inner positive pencil implies positive scalar slack by condensate testing.
:::
:::

::: {.step #p10-s3}

Compare levels with the roof.

::: pf

Let $v_N$ be the maximum field expectation in the appropriate closed matrix domain and $H_*$ a hard optimal normalised field. In the inner case
$$
v_N\le R_f(\rho)\le v_N+\Delta_N,\qquad
\Delta_N=(4kr/N)\left(\inf_c\|F-cI\|+(b-a)/(2\lambda)\right).
$$
Indeed shift $H_*$ down by $\Delta_N I$ using Statement 5 and the spread bound for $H_*$. In the outer case $v_N\ge R_f$ and $\tilde H-\eta_N I$ provides a hard lower bound. For fixed polynomial symbol the two pencils differ in operator norm by at most $(4kr/N)\inf_c\|G-cI\|$: test their difference on arbitrary density matrices, exactly the Husimi versus marginal pairing of Statement 5. There is no uniform $1/N$ statement for merely continuous symbols. For instance at the pole, $f=\operatorname{dist}(P,P_*)$ has $B_N f(P_*)$ of order $N^{-1/2}$: the beta integral for $d^2$ above gives $\Gamma(r-1+1/2)\Gamma(N+r)/[\Gamma(r-1)\Gamma(N+r+1/2)]$.
:::
:::

::: {.step #p10-s4}

Compute the finite-level central gap and choose the level.

::: pf

At an exact centre for maximising $\operatorname{tr}H\rho+\tau\ln\det A$ the matrix $Z=\tau A^{-1}$ has objective adjoint constraint $\operatorname{tr}Z(-dA[H'])=\operatorname{tr}\rho H'$ for every $H'$. Taking $H'=I$ gives $\operatorname{tr}Z=1$. The upper minus lower finite-programme objectives equal $\operatorname{tr}ZA=D_N\tau$. For the inner path this gives the scalar roof bracket $[\operatorname{tr}H\rho,\operatorname{tr}H\rho+D_N\tau+\Delta_N]$; retain a separate feasible ensemble for a finite primal output. For the outer path $p=D_N\operatorname{tr}(ZP^{\otimes N})$ is an actual density of mean $\rho$, with cost $U=\operatorname{tr}H\rho+D_N\tau$. Compare it to $L=\operatorname{tr}\tilde H\rho-\eta_N$. If $\lambda>r/(N+r)$, then
$$
 U-L\le D_N\tau+\eta_N+\frac{r}{N+r}\frac{b-a+D_N\tau}{\lambda-r/(N+r)} .
$$
Indeed $y_{\tilde H}\le B_N f\le b$, so $\lambda_{\max}(H)\le b+r\,\operatorname{spread}(H)/(N+r)$. Meanwhile $\operatorname{tr}H\rho\ge v_N-D_N\tau\ge a-D_N\tau$ and $\operatorname{tr}H\rho\le\lambda_{\max}(H)-\lambda\operatorname{spread}(H)$. These give the bound. The outer centre requires $\lambda>1/(N+r)$ because its required marginal $M$ below must be positive definite. At equality the singular $M$ still has a feasible mixture of condensates, so weak duality bounds the objective but no strict centre exists. Below equality, $X=I-(N+r)P_{\min}$ has positive expectation and $T_N(y_X)=-d\Gamma(P_{\min})\preceq0$, where $d\Gamma$ sums the one-body observable over slots. Moving along $X$ makes the outer objective unbounded. Existence of the centres used here follows from a strict feasible dual and primal: take a low scalar field. A strictly positive symmetric density with prescribed full-rank first marginal $M$ is a small positive multiple of $I/D_N$ plus a mixture of spectral condensates preparing the residual. Use $M=\rho$ for the inner problem, $M=((N+r)\rho-I)/N$ for the outer, by the one-body formula above (its operator form follows from equality of coherent symbols by polynomial coefficients). The positive primal density bounds the trace of the positive slack on dual objective superlevels. More explicitly, the linear objective is a constant minus $\operatorname{tr}(Z_0 A)$ for a fixed strictly feasible $Z_0$; this dominates logarithmic growth at infinity. At finite boundaries the determinant vanishes. Hence a strict maximiser exists. On an archive the same argument uses a strictly positive feasible weight vector, obtained by reserving small positive weights on every column using the interior seed. Its exact centre gives both a finite feasible law and a $|\mathrm{archive}|\tau$ finite gap.
:::
:::

::: {.step .qed}

Use a short-step rule with a specified start and a separate discretisation budget.

::: pf

For $B=-\ln\det A$ and $t=1/\tau$ take Newton steps for $B-t\operatorname{tr}H\rho$. Start at a point of Newton decrement at most $1/4$ at $t_0$; an initial centring solve is additional work. Take one full Newton step at the old $t$, then multiply $t$ by $1+1/(8\sqrt{D_N})$. The invariant and iteration bound are the short-step theorem of de Klerk–Vallentin, Algorithm 1 and Theorem 3.1 (apply to the affine slack slice with its induced metric). In this neighbourhood a conservative finite objective error is $5D_N/(4t)$: for a direction to a feasible point the eigenvalues of $X$ above are at least $-1$, and $t\operatorname{tr}(\rho\,dH)\le-\operatorname{tr}X+\|X\|_2/4\le5D_N/4$ ($\|\cdot\|_2$ here is Frobenius). Thus $\lceil\ln_+(5D_N/(4t_0 u))/\ln(1+1/(8\sqrt{D_N}))\rceil$ steps suffice for finite objective accuracy $u$, where $\ln_+ x=\max(0,\ln x)$. For inner levels first choose $N$ with $\Delta_N\le\varepsilon/2$, then $u\le\varepsilon/2$. For outer levels increase $N$ until $\lambda>r/(N+r)$ and the two approximation terms in the preceding display sum to at most $\varepsilon/2$ with $D_N\tau$ replaced by $\varepsilon/2$; target the remaining finite gap. At inexact outer centres the fitted Gibbs-like density need not have the exact mean: use a verified finite primal feasible point or the finite optimum upper bound $\operatorname{tr}H\rho+u$, and retain or repair a separate preparation. For numerical integration, interval-enclose matrix entries, certify a spectral margin for positivity, and include integration error in objective comparisons. The step count presumes exact or validated barrier evaluations; it counts no quadrature work. For fixed $r\ge2$ an alternative simultaneous schedule is $N\asymp\tau^{-1/r}$ for the inner polynomial hierarchy, balancing $N^{-1}$ and $D_N\tau$. For an outer Lipschitz cost use $N\asymp\tau^{-1/(r-1/2)}$, balancing $N^{-1/2}$ and $D_N\tau$. For a general effective modulus it suffices to have $N\to\infty$ and $\tau N^{r-1}\to0$; take $h=N^{-1/4}$, for instance. At small rank the two level tests can end pricing early. At large rank use the diagonal finite-master barrier only if its Newton system is affordable or can be solved matrix-free. For cooling, a uniform short-step bound does not follow from self-concordance.
:::
:::
:::


::: {.statement title="11. The determinant limit needs the right normalisation"}

For $g\ge0$ continuous on complex rays, $D_N^{-1}\ln\det T_N(g)\to\int\ln g\,d\nu$ in the extended real sense, using the normalised operator of Statement 10. For an unscaled integral subtract $\ln D_N$ on the left. On the real circle there is a separate frame normalisation.
:::

::: proof

::: {.step #p11-s1}

Sandwich the trace by scalar Jensen inequalities.

::: pf

In an eigenbasis of $T_N(g)$, each eigenvalue is a probability average of $g$. Apply concavity of log and sum; the resolution of identity gives $\int\ln g\le D_N^{-1}\operatorname{tr}\ln T_N(g)$. Conversely apply log concavity to each coherent state's eigenvalue distribution and integrate to get the upper bound $\int\ln B_Ng$. For strictly positive $g$ uniform convergence in Statement 10 proves the result. For $g\ge0$ the lower bound follows by adding a constant and decreasing to zero at each fixed $N$. The limit superior is bounded by the strictly positive result for $g+\delta$, followed by $\delta\downarrow0$. This includes the value $-\infty$. The unscaled failure is already visible at $g=1$.
:::
:::

::: {.step .qed}

Whiten the real coherent-state frame.

::: pf

In the $J_y$ basis each orbit coefficient is $a_j e^{ij\theta}$ up to a common phase and a fixed basis convention, with $a_j^2=2^{-N}\binom Nj$, $0\le j\le N$ (expand the spinor binomially; [rb-bosons]{.node}, Statement 1). The unscaled integral is $\operatorname{diag}(a)\,\mathbb T_N(\hat g)\,\operatorname{diag}(a)$ up to index convention. Congruence by its $g=1$ frame inverse square root yields the ordinary Fourier Toeplitz matrix. Constant symbol then gives the identity; before congruence it does not. The same Jensen argument uses the circle frame $(1,e^{i\theta},\ldots,e^{iN\theta})/\sqrt{N+1}$. Its averaging kernel is $|\sum_{j=0}^N e^{ij\theta}|^2/(N+1)$, normalised for uniform circle measure. Its mass outside $|\theta|<s$ is bounded by $4/[(N+1)|1-e^{is}|^2]$ for $0<s<\pi$ by the geometric sum. Thus the same determinant limit holds for the whitened matrix. A limit of barriers finite at some boundary points need not itself be a barrier.
:::
:::
:::


## Part two. Formation without a dense master

At large rank build this version. Store the eigenvectors of $\rho$ and a list of subnormalised atoms. A fit gives a proposed field with dual value $U_{\rm cost}+e(W)$. For a full-column-rank matrix $Y$, its thin polar factor is $Y(Y^\dagger Y)^{-1/2}$. Projection of a gradient onto the isometry tangent space gives the gradient there in the induced Euclidean metric. A retraction returns a tangent displacement to the isometries and agrees with that displacement to first order. Alternate the small eigenproblem below with updates of one reduced state to look for cheaper atoms. Compare the current preparation to a **global** bound before deciding whether it is accurate. The following fallback proves convergence even if every local proposal fails; it is intended as a complexity boundary.

1. Input support eigenbasis $V_0=(v_1,\ldots,v_r)$, $D=\operatorname{diag}\sqrt{\lambda_j}$ and $T=V_0D$. Start with $U=I_r$ or another column isometry; allow more rows up to $r^2$. Read row $i$ as the column $u_i=(U_{ik})_k$, form $a_i=Tu_i$, $p_i=\|a_i\|^2$. Use its exact or outward-bounded cost as the primal endpoint. If starting with an approximate full-column-rank isometry, polar-normalise it, or use an exact residual repair. Recompute the cost for that preparation. A small observed mean residual alone is insufficient.
2. Alternate a finite number of descents on $U$ (project the Euclidean gradient $G$ to $G-U\,\mathrm{Herm}(U^\dagger G)$, take a decreasing step, retract by the thin polar factor), field extraction below, and searches from several initial reduced states. To insert a candidate direction $z$ without destroying the mean, reserve weight $t<1/\langle z,\rho^{-1}z\rangle$ and decompose $\rho-tP_z$. For example multiply every old subnormalised atom by $(\rho-tP_z)^{1/2}\rho^{-1/2}$ and append $\sqrt t z$. Try step sizes and keep the best verified preparation. Skip insertion if the row budget is full; alternate independent starts. Retain the best lower and upper endpoints across trials.
3. Try global bounds immediately. Use nonnegativity, symmetry, a known neighbouring state with continuity error, subspace purity at small rank, or certified support pricing. For arbitrary $W$, $e(W)\ge-\lambda_{\max}(W)$ since $S\ge0$. More generally a global feasible $H$ gives $e(W)\ge\lambda_{\min}(H-W)$. With every local price store its ray and label the result **search upper bound on the minimum**. Return separate fields for the verified lower value, feasible preparation upper, optional heuristic dual estimate, and attained tolerance. A heuristic dual estimate can exceed the roof.
4. For an unlimited-work guarantee, interleave the following successive finite sweeps with the proposals. In dimension $r$ use $m=r^2$ rows, padding by zeros. At level $j$ stream a mesh of complex matrices in $[-1,1]^{2mr}$, refining its cell side to zero; for each full-column-rank matrix take its polar factor and update the best preparation. Independently stream a refining mesh of traceless fields containing one optimal field (e.g. entries bounded by $(b-a)/\lambda$ after trace removal, with traceless projection of the mesh). For each field compute a lower price using a ray chart mesh of side tending to zero. Never retain all mesh points. Stop on the verified gap. Certified elementary-function and linear-algebra enclosures can be tightened at each level; use an exact-rank test on mesh matrices. At a resource cutoff report the actual width. For small $r$, threshold exchange usually gives a much smaller finite search.

::: {.statement title="12. The isometry multiplier in physical coordinates"}

Every preparation with $m\ge r$ labelled rows, including zero weights, has the above isometry form. Put $K_i=-\log_2\sigma_{A,i}$ on the Schmidt support of atom $i$ and use the extension of Statement 2 in products. Write $h_i=T^\dagger(K_i\otimes I)a_i$ (zero for a zero row). At stationarity $h_i=M u_i$ for a unique Hermitian $M$. The physical field in the support basis is $W=D^{-1}MD^{-1}$. A matrix multiplier pairs a Hermitian matrix of coefficients with the constraint by the real trace inner product in the Lagrangian. In the row convention of this node the multiplier of $U^\dagger U=I$ is $M^\mathsf T$. Preparations attaining the unrestricted roof yield a globally feasible normalised field; stationarity alone yields a candidate.
:::

::: proof

::: {.step #p12-s1}

Whiten the mean.

::: pf

Stack the $a_i$ as columns of $A$. Then $AA^\dagger=\rho$ iff $D^{-1}V_0^\dagger A$ has orthonormal rows and $A$ lies in $V$ (automatic from the mean). Its transpose is $U$ and $U^\dagger U=I$. Conversely this factorisation exactly prepares $\rho$. Only column phases, labels and zero rows are redundant for an ensemble of distinct positive atoms.
:::
:::

::: {.step #p12-s2}

Differentiate the homogeneous cost.

::: pf

For a row with reduced unnormalised matrix $B_i=\operatorname{tr}_B a_i a_i^\dagger$, its cost is $-\operatorname{tr} B_i\log_2 B_i+p_i\log_2p_i$. The radial derivatives cancel, giving $2\operatorname{Re}\langle da_i,(K_i\otimes I)a_i\rangle$, including rank loss by Statement 2. At zero the cost is $O(\|a_i\|^2)$ and its derivative is zero. The constraint derivative $d(U^\dagger U)$ is onto Hermitians (take $dU=UH/2$). Lagrange multipliers exist. Using $\sum_i u_iu_i^\dagger=I$ gives the asserted row equations and $M=\sum_i h_i u_i^\dagger$. Away from stationarity its Hermitian part minimises $\sum_i\|h_i-Mu_i\|^2$ over Hermitians, by expanding the squares. One must undo the two factors $D$ and the row convention. For any isometry set $M=\mathrm{Herm}\sum_i h_i u_i^\dagger$. Then $\operatorname{tr}(W\rho)=\operatorname{tr}M=\sum_i\langle a_i,(K_i\otimes I)a_i\rangle=U_{\rm cost}$. The shifted dual value is exactly $U_{\rm cost}+e(W)$, so global pricing accounts for the whole gap. In physical coordinates put $S=\sum_i p_i\Pi_V(K_i\otimes I)P_i$. The raw row multiplier equals $D(V_0^\dagger S V_0)D^{-1}$; undoing the whitening gives $W=\mathrm{Herm}(S\rho^{-1})$ on $V$. At stationarity this shortens to $W=S\rho^{-1}$. For the same eigenbasis and state, $\|W-W_*\|_{\rm op}\le\|M-M_*\|_{\rm op}/\lambda$. On the full-rank $2\times4$ perturbation, the reviewer's numerical run [fullrank.py](../scratch/review-al-simplex-A/fullrank.py) reports $\lambda\simeq1.7\,10^{-6}$, primal cost $0.99865$ bits and a searched price near $-1.1$, giving a dual *estimate* near $-0.1$ bit. A search supplies an upper bound on the minimum and cannot certify that estimate as a lower endpoint. At an optimum the hard field exists by Statement 1 and satisfies all row equations by Statement 2, hence agrees by uniqueness of $M$. Conversely the row equations are exactly the value and angular contact equations for the positive rows in gauge zero. Global nonnegativity is the missing inequality. At the equal mixture of the two Bell rays $(|00\rangle\pm|11\rangle)/\sqrt2$ each $K_i=I$; the stationary candidate $W=I$ on their span prices the preparation at one bit. The same state is a mixture of two product rays and costs zero.
:::
:::

::: {.step .qed}

Check preservation under insertion.

::: pf

Conjugating $\rho-tP_z$ by $\rho^{-1/2}$ gives $I-t|\rho^{-1/2}z\rangle\langle\rho^{-1/2}z|$, positive for the stated $t$. The linear adjustment in step 2 gives the residual as its exact mean. The local operations can therefore be used entirely as preparation and field proposals.
:::
:::
:::


::: {.statement title="13. Pricing as an alternating one-party problem"}

For a one-party state $\sigma$ let $K(\sigma)=-\log_2\sigma$ as a quadratic form, infinite outside its support. Then
$$
 e(W)=\min_\sigma\lambda_{\min}\!\left(\left.\Pi_V(K(\sigma)\otimes I)\Pi_V-W\right|_V\right),
 \qquad R_f(\rho)=\max_W\{\operatorname{tr}W\rho+\min_\sigma\lambda_{\min}(\cdots)\}.
$$
At a singular $\sigma$ take the Rayleigh minimum on $V\cap(\operatorname{supp}\sigma\otimes B)$, $+\infty$ when empty. Restricting to strictly positive $\sigma$ gives an infimum.
:::

::: proof

::: {.step #p13-s1}

Minimise a cross entropy in either order.

::: pf

Write $D_2(s\|\sigma)=\operatorname{tr}s(\log_2s-\log_2\sigma)$ on included support, and $+\infty$ otherwise. For any reduced state $s$, $-\operatorname{tr}s\log_2\sigma=S(s)+D_2(s\|\sigma)\ge S(s)$ with equality at $\sigma=s$. One elementary proof diagonalises $s$, applies scalar concavity of log in that basis, then uses the classical log-sum inequality; singular support follows by a positive regularisation. Minimise the joint expression over $(z,\sigma)$. Taking $\sigma=s(z)$ gives the hard pricing problem. For fixed $\sigma$, minimising over $z$ gives the indicated Rayleigh quotient. A hard minimiser exists by compactness, so the joint minimum is attained with the extended convention. Adding $\delta I$ and renormalising recovers the infimum on the open cone. Statement 1 supplies the outer maximisation and fixes the support.
:::
:::

::: {.step .qed}

Alternation decreases a trial price.

::: pf

At $z_j$ take $\sigma=s(z_j)$ and choose a lowest eigenvector $z_{j+1}$ of the compressed form. Its cross entropy minus field cannot exceed the previous true trial price. Replacing $\sigma$ by $s(z_{j+1})$ decreases it again. The scalar prices converge since $e(W)$ bounds them below. A singular update can trap the iteration in one Schmidt support. Even on the Bell example of Statement 12 a maximally entangled seed with $\sigma=I/2$ and $W=I$ can return the same Bell ray at every tie, while a product ray has smaller price. Neither monotonicity nor a certified eigenvalue for **one** $\sigma$ gives a global lower price. If one floors $\sigma$, the equality at an update is lost; explicitly test true-price descent.
:::
:::
:::


::: {.statement title="14. Cost at scale and the guarantee of the fallback"}

For two $d$-level parties supplied in support coordinates, the following are arithmetic-operation estimates (dense conventional matrix products). Precision, eigengaps and global search are separate costs. No fourth-power-in-$r$ array or symmetric power is required by Part two.
:::

::: proof

::: {.step #p14-s1}

Count the dimensions in one local sweep.

::: pf

Storing $V_0$ costs $O(d^2r)$, the isometry $O(mr)$, and the field $O(r^2)$. Forming a physical amplitude and projecting its entropy gradient cost $O(d^2r)$ per atom in each direction. One $d$ by $d$ singular value decomposition and applying its Schmidt factors cost $O(d^3)$ per atom. Field accumulation and polar retraction cost $O(mr^2+r^3)$ per sweep, hence $O(r^4)$ at the fallback row count $m=r^2$. Streaming rows uses $O(d^2r+mr+r^2+d^2)$ storage. A matrix-free pricing multiplication applies $V_0$, the one-party matrix to a $d$ by $d$ amplitude, projects back and applies $W$, in $O(d^2r+d^3+r^2)$ work. Multiply by the number of eigensolver products; full diagonalisation of an explicitly assembled compression takes $r$ such products plus $O(r^3)$. A local price has no uniform bound on the number of starts to find the global minimum. Diagonalising a dense input on the entire pair is an additional $O(d^6)$ operation, or one can accept a low-rank factor directly.
:::
:::

::: {.step #p14-s2}

Identify the steps to omit at this scale.

::: pf

An archive of $A$ rays costs $O(Ar)$ in factorised storage; multiplying its moment matrix or its transpose costs $O(Ar^2)$ by sums of rank-one projectors. A dense basis inverse or dense field Newton Hessian costs $O(r^4)$ space. Do not construct either at large rank. A small-rank boson matrix has dimension $D_N$, potentially prohibitive even to store; the threshold-cover baseline costs up to $r M^{2(r-1)}$ price evaluations for side $2/M$, with $M$ set by Statement 5 and the requested error. Adaptive exclusion may reduce that cost. It does not improve the proved worst-case exponent.
:::
:::

::: {.step #p14-s3}

The streamed fallback closes any fixed positive gap.

::: pf

A mesh matrix within Frobenius distance $h<1$ of a column isometry has full column rank. Its polar factor is a nearest column isometry by singular value decomposition, and lies within $2h$ of the target. Thus these trials are dense, including a padded optimal law by Statement 1. Quantitatively the homogeneous entropy gradient of one amplitude has norm at most $4\sqrt d\,\|a_i\|$ since $s|\log_2 s^2|\le2/(e\ln2)$ for $s\in[0,1]$. Along the segment between isometries the sum of squared amplitude norms is at most one by convexity. Cauchy–Schwarz bounds the change in total cost by $4\sqrt d\,\|\Delta U\|_F$. A field error of operator norm $q$ changes the hard dual objective by at most $2q$. A ray-net radius $h'$ costs at most $(3\sqrt{2d}+\operatorname{spread}W)h'$ in the lower price. The spread remains bounded on the chosen finite field box. These errors tend to zero; the returned best bounds therefore meet in finitely many finite sweeps for every positive tolerance. For mesh side $s_0$, the counts per level are bounded by $(1+\lceil2/s_0\rceil)^{2mr}$ primal mesh points and $(1+\lceil2(b-a)/(\lambda s_0)\rceil)^{O(r^2)}$ field mesh points times the pricing cost. Symmetric coordinates can be meshed separately, then trace removed. The method is a termination guarantee, not a practical proposal for rank hundreds.
:::
:::

::: {.step .qed}

Which sizes can be certified is a property of the instance.

::: pf

A twirl averages a state over the indicated symmetry group with invariant probability measure. The scalar symmetry formulas give reference values and lower bounds up to $(d,r)=(100,10000)$ without a dense state. The ladder supplies no general finite isotropic or Werner preparation at $d=20,50,100$. A certified algorithmic upper endpoint requires a preparation with checked mean and cost. The scalar input theorem gives the value in a different certificate format. At low rank a ray chart has dimension $2r-2$ even at $d=100$; entropy evaluations still cost $O(d^3+d^2r)$. At high rank, twirling by local unitaries gives a rigorous lower bound evaluated on the twirled state: averaging locally rotated copies of any preparation preserves its mean cost, hence $R(\mathcal T\rho)\le R(\rho)$. A global minorant or tight upper preparation can close the gap on a neighbourhood. Alternatively [rf-continuity]{.node}, Statements 1–2, and Statement 2 above give $|R(\rho)-R(\sigma)|\le(\log_2 d+3\sqrt{2d})\|\rho-\sigma\|_1^{1/2}$ even across ranks. Use an independently verified distance and an actual preparation if one is required. No empirical generic rank threshold follows from this analysis. The measured nonsymmetric reference cases reach $(3,9)$ and $(2\times4,8)$ with the special enclosures below; no evidence here supports a tight generic certificate at rank hundreds. Reporting a universal largest tractable pair or calling a failed search a certificate would conceal the expensive step.
:::
:::
:::


## Short certificates and exact comparison cases

::: {.statement title="15. Entropy minorants that avoid a ray covering"}

Let $\Phi_s=s^{-1/2}\sum_{i=1}^{s}|ii\rangle$ in the given rectangular pair, with $s=\min(d_A,d_B)$, and $F_\Phi=\operatorname{tr}P_\Phi\rho$. The following lower fields have direct global proofs. For a test ray $F_\Phi$ below denotes its own overlap. They also work as pricing oracles if their field difference with the current multiplier is bounded as in Part two.
:::

::: proof

::: {.step #p15-s1}

High fidelity and two Schmidt coefficients.

::: pf

On the smaller party write $q=\operatorname{tr}\sigma^2$ for the pure ray's marginal purity. Jensen in the eigenvalue law gives $S(\sigma)\ge-\log_2 q$. Also $\ln(sq)\le sq-1=s\|\sigma-I/s\|_2^2$. A traceless Hermitian matrix has squared Frobenius norm at most half its squared trace norm by separating positive and negative eigenvalues. Trace-norm contraction under partial trace and the pure-state distance now give $S\ge\log_2 s-4s(1-F_\Phi)$ pointwise (use $\ln2\ge1/2$). For two Schmidt coefficients the sum of singular values bounds the magnitude of the diagonal amplitude sum: use the singular value decomposition and the operator-norm-one rectangular matching matrix. Thus $2F_\Phi-1\le C=2\sqrt{p(1-p)}$ on rays. The function $F(C)=h_2((1-\sqrt{1-C^2})/2)$ is increasing convex by [rb-closed]{.node}, Statement 3, step 1. Each supporting tangent at $0<c<1$ gives the affine lower field $F(c)+F'(c)(2F_\Phi-1-c)$. For interval arithmetic, with $l\le F'(c)\le u$, $l\ge0$, first use $F(C)\ge F(c)-uc+lC$ and then insert $C\ge2F_\Phi-1$. The reference chooses a rational Schmidt ratio near the measured overlap to evaluate this tangent. This inequality does not use a formula for the mixed state's roof.
:::
:::

::: {.step #p15-s2}

Certify a whole small support at once.

::: pf

On two copies let $S_A$ swap the two smaller-party indices (either party has the same purity on pure inputs). On $z^{\otimes2}$ its expectation is $\operatorname{tr}\sigma_A^2$ by expanding both indices. If its compression to $\operatorname{Sym}^2 V$ is bounded above by $qI$, Jensen as above gives the constant field $-\log_2(q) I$. A rational nonorthogonal basis with synthesis matrix $T$ verifies the condition by the exact Gram inequality $qT^\dagger T-T^\dagger S_A T\succeq0$. The reference uses this only for $r\le3$.
:::
:::

::: {.step #p15-s3}

Use a conditional-entropy tangent at the input.

::: pf

For a reference state $\gamma$ positive on $V$ and supported there, let $\gamma_B=\operatorname{tr}_A\gamma$. Monotonicity of relative entropy under partial trace (Ruskai, Theorem 6, Eq. (32)) gives $D(P\|\gamma)\ge D(P_B\|\gamma_B)$ for every ray in $V$. Extension from the strict case follows by adding small maximally mixed noise to both arguments, taking the limit; support inclusions ensure finite limits. Expanding yields a feasible field $H=\log_2\gamma-\Pi_V(I\otimes\log_2\gamma_B)\Pi_V$ on $V$, with logarithms taken on their supports. Its expectation at $\gamma=\rho$ is $S(\rho_B)-S(\rho)$. Exchanging the parties gives the other field. These tests require only the input spectrum, one marginal and certified entropy evaluations. They can succeed for mixed states with approximately distinguishable local flags.
:::
:::

::: {.step .qed}

All these witnesses use an independent primal comparison.

::: pf

Costs at the displayed finite preparation give $U$. An analytic lower field gives $L$, regardless of whether its seed family is a symmetry of the input. The six cases with no supplied closed form below include noncommuting perturbations, low-rank and full-rank inputs, and a conditional-entropy example on each pair of subsystems. They measure tractable enclosures on these instances; they are not a timing distribution for general mixed states.
:::
:::
:::


::: {.statement title="16. Formula targets and planted equality cases"}

The large inputs in the ladder are specified by their parameters, so all ranks through $d^2$ fit in a small text file. Its decimal values are numerical evaluations; its expressions and defining families are exact.
:::

::: proof

::: {.step #p16-s1}

Two symmetric comparators.

::: pf

The isotropic state is $F P_{\Phi_d}+(1-F)(I-P_{\Phi_d})/(d^2-1)$. For $d>2$, its formation is zero for $F\le1/d$. From $1/d$ to $t=4(d-1)/d^2$ it is $h_2(\gamma)+(1-\gamma)\log_2(d-1)$ with $\gamma=(\sqrt F+\sqrt{(d-1)(1-F)})^2/d$. From $t$ to $1$ it is $\log_2d+[d\log_2(d-1)/(d-2)](F-1)$. This is an input theorem: Terhal–Vollbrecht, Theorem 1, reduce to the one-variable convex hull and settle the $d=3$ base of Lemma 2 by comparing the three functions in Fig. 1. Wang–Mu–Vedral–Fan, Appendix D, Eqs. (D1)–(D5), (D20)–(D21), settle its general-dimensional tangent. The Werner state of swap mean $w$ has total weights $(1\pm w)/2$ on the two normalised symmetric/antisymmetric projectors. For $w\ge0$ it is separable, otherwise its formation is $h_2((1-\sqrt{1-w^2})/2)$ (Vollbrecht–Werner, Eq. (56)). The ranks in the data follow from projector multiplicities. At an interior parameter a subgradient (a slope $s$ with $F(y)\ge F(x)+s(y-x)$ for every $y$) of either convex scalar formula gives an affine lower field in the fidelity or swap observable: twirl each test ray and use the unchanged price of that preparation.
:::
:::

::: {.step #p16-s2}

Plant optimal atoms with different entropies.

::: pf

Take disjoint local blocks of sizes $s_i$ in each party, and one maximally entangled vector $v_i$ on each matched pair of blocks. Choose a diagonal mixture of weights $p_i$. A superposition $\sum c_iv_i$ has a reduced state which is the direct sum of $|c_i|^2 I_{s_i}/s_i$. Its entropy is $H((|c_i|^2)_i)+\sum_i |c_i|^2\log_2s_i$. The second term is the field on the support diagonal with entries $\log_2s_i$. Every planted atom attains it and averaging proves equality for the mixture (indeed the positive-weight optimal preparation is unique as a law). Conjugating by specified local unitaries preserves the proof. Separate low-rank tests embed a two-qubit support by local isometries; the mean forbids components outside that support and the Schmidt spectra are unchanged. A second rank-two construction tensors the logical pair with $\Phi_{d/2}$ and regroups the parties. Every support vector carries that fixed entangled factor, so every pure and mixed roof cost increases by $\log_2(d/2)$. This exercises full local Schmidt rank at small support rank. The two-qubit comparison cases use Wootters, Eqs. (7), (9)–(10); the tests independently evaluate the spin-flip singular values.
:::
:::

::: {.step .qed}

How to use the ladder.

::: pf

Use the exact formula as an external target; a measured small gap requires a preparation and lower certificate from the tested code. For a solver claiming a generic large-rank result, also run with symmetry dispatch disabled, report the achieved upper and verified lower separately, and identify any symmetry-based lower bound used in scoring. The full-rank formula cases do not time the cost of blind optimisation.
:::
:::
:::


## On the circle

In the Bloch angle the column is $(1,\cos\theta,\sin\theta)$, so an extreme feasible law has at most three points. A finite multiplier is the plane $a+b_z\cos\theta+b_x\sin\theta$. Its true price is the lowest height of the gap on the rim. Under [rb-toeplitz]{.node}, Statements 1, 3 and 4, a nonnegative trigonometric slack is one squared modulus, and the zeros of that factor give all possible contacts. At a smooth isolated quadratic contact the real slack has a double zero. Weight and gradient information in Statement 3 recover a two-contact chord, while a noncollinear triangle already fixes the plane by its three values. A square of contacts can leave a choice of laws. [rb-closed]{.node}, Statements 1–3, give the quadratic chords, the flat polygons of the third and fourth harmonics, and the entropy chord. In the numerical references the real coordinates are ordered $(z,x)$.

The rebit cap of radius $h$ has fraction $2\arcsin h/\pi$ of the rim. Substituting this mass for $h^n$ gives Statement 7 on the circle. [rb-analysis]{.node}, Statements 2–5, are the circle cooling results (the filename named “rb-cooling” in the brief is absent). Statement 4 there selects weights by well widths under its finite quadratic well and relative-interior hypotheses. Reciprocal polynomial slack gives a different density and a cost exactly $\tau$ above the unshifted feasible field at a fitted Burg centre. Ordinary Fourier Toeplitz positivity can replace all fine angular pricing for a trigonometric cost. The complex two-mode boson ground price alone would allow additional rays off the real circle.

## On the sphere

The column is $(1,n_x,n_y,n_z)$ and the cap fraction is $h^2$. A quadratic $c+b\cdot n+n^\mathsf TQ n$ has roof $c+b\cdot\mathbf r+\mathbf r^\mathsf TQ\mathbf r+\lambda_{\min}(Q)(1-|\mathbf r|^2)$: every covariance has trace $1-|\mathbf r|^2$ and a chord along a lowest eigenvector attains the bound ([rb-beyond]{.node}, Statement 1). The benchmark includes both a simple and a repeated lowest eigenvalue. For two-qubit formation on a rank-two support, [qb-formation]{.node}, Statements 1–3, identify the two product rays and the optimal chord parallel to their separation. When the marks coincide a latitude of contacts is possible, and a local positive-curvature hypothesis may fail. [qb-moments]{.node}, Statements 2–4, give low-degree moment alternatives and a quartic obstruction. They do not justify terminating arbitrary polynomial pricing at a fixed level. The flat directions of these roofs also agree with [an-equation]{.node}, Statement 1. The square systems here differentiate the **pure** cost and the barycentre; they need no mixed-state Hessian.

## What was built and how it was checked

The entry point is [reference.py](../src/al-simplex/reference.py). Supply a JSON instance and a positive rational tolerance, or call its function `roof(instance, tolerance)`. For a Bloch polynomial give `kind="bloch"`, a disc or ball `mean` in two or three real coordinates, and `terms` as coefficient/exponent-vector pairs. For formation give `kind="formation"`, `dims=[a,b]` and `preparation` as positive rational weight / nonzero row-major amplitude pairs. Real scalars or `[real,imag]` rational pairs specify exact amplitudes; the cost normalises each ray. This preparation defines the input density matrix exactly, including its rank. The solver rejects invalid probabilities, rays, powers and dimensions. For a pure input either interface restricts the certificate to its one-dimensional support. There is no input distribution, noise floor, requested precision or default resource cutoff hidden in a stopping test.

[exchange.py](../src/al-simplex/exchange.py) implements the finite master. HiGHS proposes a basis; a rational primal and dual must satisfy every equality and inequality. Exhaustive enumeration is a finite fallback. [bloch.py](../src/al-simplex/bloch.py) prices polynomial slack in rational hemisphere charts: clearing the positive chart denominator yields a polynomial on a box. On a rescaled unit box the Bernstein coefficients are its coordinates in products of $\binom nj t^j(1-t)^{n-j}$. Their minimum and maximum bound it because the Bernstein basis is nonnegative and sums to one. Midpoint subdivision uses the identity for convex interpolation of adjacent coefficients. For completeness, on boxes of diameter tending to zero the coefficients converge uniformly to the centre value: substitute the affine box map into the power expansion; each nonconstant coefficient has a factor of the side length, and the fixed-degree conversion to Bernstein coefficients is a bounded linear map. Hence a strict test terminates, or the centre supplies a cut. The initial axis cross-polytope or finer sphere mesh encloses the input strictly. For the latter, stereographic projection has differential norm $2/(1+\|t\|^2)$ by direct differentiation. A mesh step $1/M$ therefore covers each direction in chord distance $\sqrt{d_0-1}/M$ on $S^{d_0-1}$. Each supporting direction reaches $1-(d_0-1)/(2M^2)$, proving the seed criterion.

[formation.py](../src/al-simplex/formation.py) implements Statements 2, 5 and 15 with rational eigenvalue isolation and log bounds. Its seed contains all original amplitudes and their pair sums/differences with phases $1,i$. Small positive weights can be reserved on each added ray: the unnormalised sum of the two opposite projectors is $2(uu^\dagger+vv^\dagger)$ and can be subtracted from original positive weights. These rays span the Hermitians on the support by polarisation since the original amplitudes span it. Thus the finite hull contains a neighbourhood. A support chart uses the Gram norm when its orthogonal basis has unequal lengths. Purity and fidelity bounds can stop before the first LP. The conditional field is encoded by its reference density and marginal; for the other analytic methods the witness pair denotes $\alpha I+\beta P_\Phi$ on the support. The exchange witness is the coefficient vector of the indicated moment coordinates: the diagonal followed by real and imaginary upper-triangle entries, divided by the Gram squared norm, or $(1,\mathbf n)$ on the sphere. The pricing proof and $L-\operatorname{tr}W\rho$ specify its feasible shift.

[verify.py](../src/al-simplex/verify.py) imports no solver code. It reconstructs the input and output means, checks the upper cost, and establishes the global inequality independently of the proposed LP basis. On the Bloch charts the substitution $t=(l+hs)/(1+s)$ maps $s\ge0$ onto $[l,h)$; nonnegative coefficients of the denominator-cleared polynomial suffice on the closed interval. Their signs equal those of the Bernstein coefficients by the binomial theorem; the checker rebuilds them on each box. On entropy inputs it uses a separate rational log series, characteristic-root isolation, and a distinct construction of the compressed swap for purity. Multiplicity and zero eigenvalues are retained. If the independent arithmetic initially straddles a decision boundary, the entry point reserves strict slack within the requested tolerance and refines the enclosures. Contradicted inequalities fail immediately. The code only emits `status="certified"` after this verifier succeeds. The large-scale optimisation and the matrix barriers are algorithms and proofs in this node; the executable is the small reference.

[The reference records](../runs/al-simplex/reference.json) contain the exact rational brackets, witness, ensemble, number of added columns, method and solver-plus-verifier wall time. [The large ladder](../runs/al-simplex/large.json) contains implicit inputs and exact expressions for both symmetric families, the embedded and full-local-rank logical qubits, and the planted block mixtures. [The generator](../runs/al-simplex/generate.py) records its command and base revision. Times are numerical measurements on the shared machine. Exact formula inputs include six two-qubit formation cases across the three ranks, a real entropy chord, a complex formation search starting from its spectral preparation, and a rebit Toeplitz square specified by its three contacts. [The tests](../test/al-simplex/test_reference.py) replay the certificates, rerun the public entry, compare to the closed forms, compute the spin flip separately, perturb certificate fields and weights, and exercise domain refusals. Run `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-simplex` from the repository root.

Every recorded formation lower endpoint used nonnegativity or one of the analytic minorants of Statement 15. The general entropy chart cover is implemented and independently replay-tested. It has closed no recorded formation instance. With shortcuts disabled, the reviewer's numerical run [chart.py](../scratch/review-al-simplex-A/chart.py) reports that the first pricing call did not finish in 500 seconds on the equal mixture of the normalised rays $(2,0,0,1)$ and $(1,0,0,2)$ at tolerance $1/4$ bit. The hard cases below have independently verified endpoints, rounded outwards for display. Seconds are numerical wall times from the recorded run.

| Instance | Certified interval, bits | Tolerance, bits | Seconds | Lower certificate |
|---|---:|---:|---:|---|
| qutrit-perturbed-antisymmetric-r3 | [0.9943, 1.0029] | 1/12 | 0.062 | purity |
| 2x4-perturbed-flags-r2 | [0.9971, 1.0000] | 1/12 | 0.019 | purity |
| 2x4-full-rank-perturbation | [0.9977, 0.9994] | 1/50 | 0.067 | Bell tangent |
| 3x3-full-rank-perturbation | [1.5737, 1.5843] | 1/50 | 0.118 | fidelity |
| 2x4-leaky-local-flags | [0.5227, 0.5314] | 1/12 | 0.054 | conditional entropy |
| 3x3-leaky-local-flags | [0.3454, 0.3587] | 1/12 | 0.058 | conditional entropy |

The 6 seeded quadratic instances, sampled by the generator at tolerance 1/12, took 4–46 added columns (median 17.5) and 0.05–1.56 seconds including verification. The formation run starting from the spectral Bell preparation added 23 columns before an analytic field closed the gap at 1/100 bit. These small-instance timings have no large-rank performance implication.


## Prior work

The closest general roof algorithm here is Carrijo, Cardoso and Avelar, §III.A–B, problem $D_\rho$, Lemma 1 and central cutting-plane steps 0–2. They establish the semi-infinite dual, bound a normalised field on the support and use separation. Desrosiers and Lübbecke, Eqs. (1.16)–(1.17), already give the finite restricted-master/reduced-cost dictionary. Audenaert, Verstraete and De Moor, Eqs. (7)–(8) and Lemma 2, already minimise formation on a rectangular isometry and derive a unitary gradient; Röthlisberger, Lehmann and Loss (arXiv:0905.3106), Eq. (8), and Zhu, Zhang, An and Zeng (arXiv:2406.19683, abstract) minimise over the Stiefel manifold. The field itself is older than the cutting-plane method: the roof as a supremum of $\operatorname{tr}(X\rho)$ over $X$ below the cost on every pure state is Audenaert and Braunstein (quant-ph/0303045), Eq. (3) and Proposition 1, and Eisert, Brandão and Audenaert (quant-ph/0607167), Eq. (23), and Gühne, Reimpell and Werner (quant-ph/0607163), Eqs. (5) and (8), use it for lower bounds on formation. What this node adds to these sources is a connection between the unitary gradient and the physical field, the threshold stopping and packing argument on rays, and independently replayable primal-dual certificates; the search for prior work was partial (`explore/prior-art/algorithm.md`).

Brierley, Navascués and Vértesi, Eqs. (2)–(3), use a linear optimisation oracle and a segment projection in Gilbert's algorithm. Pandya, Sakarya and Wieśniak, §II, steps 1–5, use product trials for distance to the separable set. In these problems the residual determines a search direction; a prepared roof has an exact mean and the field prices **cost**. Denoyelle, Duval, Peyré and Soubies, Algorithm 2 and Theorem 3, slide locations and masses and obtain finite recovery for their nondegenerate BLASSO solution. Flinth, de Gournay and Weiss, Theorems 3.1, 3.11 and 5.1, prove exchange and local-rate statements for total-variation inverse problems under their assumptions. Those finite-recovery conclusions do not transfer to exact-location identification in plain roof exchange, as Statement 6 shows. The earlier repository circle code already slides trial chords and uses dual exchange; [co-grid]{.node} already offers grid certificates and primal repair.

The matrix-rate input is Lewin–Nam–Rougerie, Theorem 2.1, Eq. (2.7). The normalised coherent operator agrees with [bo-toeplitz]{.node}; fixing the mean of its **output density** changes the first marginal required of its input matrix. The universal and entropic barrier results and the fixed-level short-step theorem are the locally read inputs identified in Statements 8 and 10. The proof of the scalar determinant limit here is by two applications of Jensen. Wootters, Eqs. (9)–(10), Vollbrecht–Werner, Eq. (56), Terhal–Vollbrecht, Theorem 1, and Wang et al., Appendix D, supply the mixed-state comparison values. No novelty is claimed for any of these inputs.

## Proposed dictionary entries

None. The isometry-frame multiplier and both matrix domains are local to this algorithm.

## References fetched

[The local source index](../refs/NEW-algorithm.md) lists the ten fetched papers, primary source addresses, and the passages used. The existing copies of Carrijo–Cardoso–Avelar, Audenaert–Verstraete–De Moor, Lewin–Nam–Rougerie, Ruskai, Vollbrecht–Werner and Wootters were read in the repository.

## Unresolved

No evidence in this node establishes fast typical certification at large rank or a smoothed expected pivot bound. The large-qudit cases are formula targets; the streamed large-rank fallback was not timed. The random perturbation theorem supplies uniqueness for its stated distribution. Its proof gives no condition number or likelihood of entering the Newton basin after a specified number of cuts. Self-concordance of the ray-entropy regulariser in general, finite exact identification by plain exchange, and unconditional convergence to a single cooling law have counterexamples above. A fast large-scale implementation, blind performance on the qudit ladder, and a cross-provider proof review remain separate work.

## Is this the natural form?

For preparation the equality constraint is easiest to respect on an isometry. For certification it is easiest to use the inequality on one ray. The field is the same matrix in the two coordinates. The algorithm can therefore use a different numerical method on each side and stop on an inequality that can be checked without trusting either search.
