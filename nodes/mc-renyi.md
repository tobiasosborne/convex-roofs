---
id: "mc-renyi"
title: "The laboratory: Rényi costs on the antisymmetric subspace"
status: "accepted"
status_note: "Accepted in round 2 on 2026-12-11 (reviews/mc-renyi.md), with the listed wording applied; response to round 1 in reviews/mc-renyi-response.md"
depends: "Brief waves/wave-06.md (notation). [sh-reference]{.node} (the identical-copies picture, for contrast). [mc-fluct]{.node}, Statement 5 (the same stiffness, and the instability at infinite order). Vollbrecht–Werner §IV.A, eqs. (38)–(41), and eqs. (69)–(71); Grudka–Horodecki–Pankowski eqs. (5)–(12), Prop. 1, Lemma 1; Werner–Holevo eqs. (6)–(13); Christandl–Schuch–Winter Lemmas 7–9, 17–18, Corollaries 3, 10, 11, §V; Matsumoto–Yura Lemmas 1–3; Zhu–Chen–Hayashi eqs. (66)–(70), Prop. 21; Gour–Kemp Theorem 1 (all read locally in refs/)."
source: "nodes/mc-renyi.md"
---

Two people want to share many copies of the antisymmetric state of two $d$-level systems, the state that is "one fermion pair in $d$ modes". Each copy costs at least one bit when it is made on its own. Replace the von Neumann entropy by the Rényi entropy of order $p$ and ask whether two copies, made together, cost less than two bits. They do when $p$ is large enough. The cheap way to make two copies does not put a singlet on each rung of the two-leg ladder. It puts a maximally entangled pair *along* each leg (Alice's two sites with each other, Bob's two sites with each other) and antisymmetrises each rung. At every finite order the rung-singlet vector stays a strict local minimum modulo its orbit (proved, Statement 9), so no soft mode announces binding. Only at $p=\infty$ does it go soft (proved by an explicit family, Statement 9). The leg-pair vector becomes cheaper than two bits at an order $p_T(d)$, which lies above $2$ and falls as $d$ grows (Table 1, $d=3,\dots,8$). That binding sets in exactly there, and by a jump to that distant vector, is numerical (Statement 10).

What is proved and what is numerical is marked at every statement. In short:

- **Proved:** Statements 1–7 and 9, and parts (i)–(iv) of Statement 8. This includes the exact two-copy value at $p=\infty$ (already known; Statement 6) and the qutrit two-copy value $m_2=2$ for every $p\le4$ (Statement 8).
- **Certified in exact arithmetic:** the 18 optima of the corrected purity relaxation, each bounded from above and attained by a feasible point of the relaxation.
- **Numerical:** that the two-copy minimum is $\min\{2,S_p(\Psi_T)\}$ elsewhere (Tables 3 and 7); the trial vector's stability crossing (Statement 10); and the three-copy comparison.
- **External claims, not verified here:** two December 2026 manuscripts, flagged where they bear. Nothing here rests on them.

## The cost, its roof and many copies {#sec-cost}

**Rényi entropy.** For a probability vector $q$ and an order $p\in(0,\infty)$, $p\ne1$,
$$
H_p(q)=\frac{1}{1-p}\log_2\sum_i q_i^p ,
$$
with $H_1$ the Shannon entropy (the limit $p\to1$) and $H_\infty(q)=-\log_2\max_i q_i$ (the limit $p\to\infty$). For a density matrix $\sigma$, $S_p(\sigma)=H_p(\text{eigenvalues of }\sigma)$; this is the *Rényi entropy of order $p$*. Smallest example: one qubit with eigenvalues $(q,1-q)$. Then:

- $S_2=-\log_2(q^2+(1-q)^2)$ is minus the logarithm of the *purity* $\operatorname{Tr}\sigma^2$;
- $S_\infty=-\log_2\max(q,1-q)$;
- every $S_p$ is 0 at $q\in\{0,1\}$ and 1 at $q=1/2$.

Large $p$ looks only at the largest eigenvalue. Small $p$ counts nearly every nonzero eigenvalue equally.

::: {.definition title="The Rényi cost, its roof, and the many-copy quantities"}
In the notation of the brief:

- For a pure state $\psi$ of $A\otimes B$, the cost is $f_p(\psi)=S_p(\operatorname{Tr}_BP_\psi)$.
- Its roof is $R_p(\rho)=\min\{\int f_p\,d\mu:\ \int P_\psi\,d\mu=\rho\}$; $R_1=E_F$. A law $\mu$ of pure states with mean $\rho$ is a *preparation* of $\rho$, and its pure states are its *atoms*.
- On $n$ copies, $F^{(p)}_n(\rho)=R_p(\rho^{\otimes n})$. The cost of a ladder vector $\Psi$ is $f_p(\Psi)=S_p(A^n)_\Psi$.
- The binding per site is $b^{(p)}_n(\rho)=R_p(\rho)-F^{(p)}_n(\rho)/n$, and $b^{(p)}=\sup_nb^{(p)}_n$.
- For a ladder vector, $S_{p,j}(\Psi)=S_p(A_j)_\Psi$ and $T_p(\Psi)=\sum_jS_{p,j}(\Psi)-S_p(A^n)_\Psi$.
:::

::: {.statement title="1. Larger order, smaller entropy"}
For a fixed probability vector $q$, the map $p\mapsto H_p(q)$ is non-increasing and continuous on $(0,\infty]$, and strictly decreasing unless the nonzero entries of $q$ are equal. Consequently, for any nonempty set $\mathcal M$ of pure states, $p\mapsto\inf_{\mathcal M}f_p$ is non-increasing. When $\mathcal M$ is compact, the infimum is a minimum.
:::

::: proof
::: {.step #s1-1}
$\varphi(p)=\log_2\sum_{q_i>0}q_i^p$ is convex in $p$, with $\varphi(1)=0$, and affine only if the nonzero $q_i$ are equal.

::: pf
It is the logarithm of a sum of exponentials $e^{p\ln q_i}$ of linear functions of $p$. Such a function is convex: by Hölder's inequality, $\sum_i a_i^{\theta}b_i^{1-\theta}\le(\sum a_i)^{\theta}(\sum b_i)^{1-\theta}$, with equality only for proportional vectors.
:::
:::

::: {.step .qed}
::: pf
For $p\ne1$, $H_p(q)=-(\varphi(p)-\varphi(1))/(p-1)$ is minus the slope of the chord of $\varphi$ from $1$ to $p$. Chord slopes of a convex function from a fixed point do not decrease as the other end moves right; they strictly increase when $\varphi$ is not affine. At $p=1$ the value is $H_1=-\varphi'(1)$, which lies between the left and right chord slopes.

Continuity on $(0,\infty)$ is clear. $H_p\to H_\infty$ because $\varphi(p)=p\log_2\max q+\log_2(\#\text{maximal entries}+o(1))$.

The infimum over $\mathcal M$ of non-increasing functions is non-increasing. On a compact set the continuous $f_p$ attains its infimum.
:::
:::
:::

::: {.statement title="2. What survives for p ≠ 1"}
Let $\rho$ be any state of $A\otimes B$ and $p\in(0,\infty]$.

(a) *Additivity on products.* $f_p(\psi\otimes\phi)=f_p(\psi)+f_p(\phi)$ for pure states of two rungs.

(b) *The mean-field value is $nR_p(\rho)$.* Call a preparation *product* when every atom is a product over sites; the labels may be correlated. The least mean cost over product preparations of $\rho^{\otimes n}$ is $nR_p(\rho)$. Hence $F_n^{(p)}\le nR_p$ and $b^{(p)}_n\ge0$, and mean field is exact at $n$ copies iff $b_n^{(p)}=0$.

(c) *The roof never exceeds the marginal entropy.* For every state $\tau$ of $A\otimes B$, $R_p(\tau)\le S_p(\operatorname{Tr}_B\tau)$.

(d) *The free part is exactly $nR_p(\rho)$, for every order and every target.* Every preparation $\mu$ of $\rho^{\otimes n}$ has $\int\sum_jS_{p,j}\,d\mu\ge nR_p(\rho)$, and independent optimal preparations of the copies attain equality.

(e) *Identity (I) holds verbatim, but $T_p$ can be negative.* By definition $F^{(p)}_n(\rho)=\min_\mu\int[\sum_jS_{p,j}-T_p]\,d\mu$. For every $p\ne1$ there is a vector of two binary rungs with $T_p<0$. The rungs lie in $\operatorname{span}\{00,11\}$, the house space.

(f) *On the house example.* Put $\Psi=(|01\rangle_{A_1A_2}|01\rangle_{B_1B_2}+|10\rangle|10\rangle+|11\rangle|11\rangle)/\sqrt3$. Then $T_p=2H_p(\tfrac13,\tfrac23)-\log_23$. This is negative exactly for $p>3$, and $T_\infty=\log_2\tfrac34$.
:::

So by (d) the brief's free-part bound holds for every Rényi order. Binding needs $T_p$ to gain more than the extra on-site cost. Because of (e), $T_p$ is no longer a total correlation in the sense of the brief. The argument for (c) and (d) is due to the round-1 reviewer of this node, checked here line by line.

::: proof
::: {.step #s2-1}
(a) The reduced state of a product is the tensor product of the reduced states, and its eigenvalues are the products of eigenvalues. So $\sum_{ij}(a_ib_j)^p=(\sum a_i^p)(\sum b_j^p)$, and for $p=\infty$ the largest product is the product of the largest. Take logarithms.
:::

::: {.step #s2-2}
(b) A product preparation costs at least $nR_p(\rho)$, and independent optimal preparations of each copy attain it.

::: pf
Let the atoms be $\Psi_x=\psi_{x,1}\otimes\cdots\otimes\psi_{x,n}$ with law $\mu$. By (a) the mean cost is $\sum_j\int f_p(\psi_{x,j})\,d\mu(x)$. The reduced state of $\Psi_x$ on rung $j$ is $P_{\psi_{x,j}}$, and the mean of these over $x$ is the rung-$j$ reduced state of $\rho^{\otimes n}$, which is $\rho$. So the law of $\psi_{x,j}$ is a preparation of $\rho$, and its mean cost is at least $R_p(\rho)$.

A preparation with the least mean exists in finite dimension ([sh-reference]{.node}, "What the measurement prepares"). Independent copies of it attain $nR_p(\rho)$.
:::
:::

::: {.step #s2-3}
For any Hermitian $H$ there is a pure decomposition $\tau=\sum_jq_j|\phi_j\rangle\langle\phi_j|$ in which every atom has the same expectation $\langle\phi_j|H|\phi_j\rangle=h:=\operatorname{Tr}\tau H$.

::: pf
Work on the support of $\tau$, of dimension $r$, where $\sqrt\tau$ is invertible.

1. The matrix $M=\sqrt\tau(H-h)\sqrt\tau$ is Hermitian with trace $\operatorname{Tr}\tau H-h=0$. Let $u_1,\dots,u_r$ be its eigenvectors, with eigenvalues $m_k$, $\sum_km_k=0$.
2. Put $f_j=r^{-1/2}\sum_ke^{2\pi ijk/r}u_k$, the discrete Fourier basis of that eigenbasis. Then $\langle f_j|M|f_j\rangle=\frac1r\sum_km_k=0$ for every $j$.
3. The vectors $\sqrt\tau f_j$ satisfy $\sum_j\sqrt\tau|f_j\rangle\langle f_j|\sqrt\tau=\tau$. Put $q_j=\|\sqrt\tau f_j\|^2>0$ and $\phi_j=\sqrt\tau f_j/\sqrt{q_j}$.
4. Then $\langle\phi_j|(H-h)|\phi_j\rangle=\langle f_j|M|f_j\rangle/q_j=0$.
:::
:::

::: {.step #s2-4}
(c) for $1<p<\infty$ and $p=\infty$.

::: pf
Let $\sigma=\operatorname{Tr}_B\tau$.

*Finite $p>1$.* Apply ⟨1⟩3 with $H=\sigma^{p-1}\otimes1_B$. Each atom's marginal $\beta_j=\operatorname{Tr}_BP_{\phi_j}$ satisfies $\operatorname{Tr}\beta_j\sigma^{p-1}=\operatorname{Tr}\sigma^p$. Hölder's inequality for matrices, $\operatorname{Tr}XY\le\|X\|_p\|Y\|_{p/(p-1)}$ with $\|X\|_p=(\operatorname{Tr}|X|^p)^{1/p}$, gives
$$
\operatorname{Tr}\sigma^p\le\|\beta_j\|_p\,(\operatorname{Tr}\sigma^p)^{(p-1)/p},
$$
so $\|\beta_j\|_p\ge\|\sigma\|_p$, that is, $S_p(\beta_j)\le S_p(\sigma)$.

*$p=\infty$.* Use $H=|v\rangle\langle v|\otimes1_B$ with $v$ a top eigenvector of $\sigma$. Then $\lambda_{\max}(\beta_j)\ge\langle v|\beta_j|v\rangle=\lambda_{\max}(\sigma)$.

In both cases every atom costs at most $S_p(\sigma)$, so the mean does too.
:::
:::

::: {.step #s2-5}
(c) for $0<p\le1$: $S_p$ is concave on density matrices, and $S_p(\sigma)\ge\sum_jq_jS_p(\beta_j)\ge R_p(\tau)$ for any pure decomposition of $\tau$.

::: pf
Let $g(x)=x^p$, which is concave on $[0,1]$. In any orthonormal basis the diagonal $(\langle e_i|\sigma|e_i\rangle)_i$ equals $B\lambda$, where $\lambda$ is the vector of eigenvalues and $B_{ij}=|\langle e_i|u_j\rangle|^2$ is doubly stochastic. By Jensen on each row and the unit column sums, $\sum_ig((B\lambda)_i)\ge\sum_jg(\lambda_j)$, with equality in the eigenbasis.

So $\operatorname{Tr}g(\sigma)=\min_{\text{bases}}\sum_ig(\langle e_i|\sigma|e_i\rangle)$ is a minimum of concave functions, hence concave. The map $\log_2$ (increasing, concave) and the factor $1/(1-p)>0$ keep concavity. For $p=1$ use $g(x)=-x\log x$ the same way.
:::
:::

::: {.step #s2-6}
(d) Every preparation has free part at least $nR_p(\rho)$.

::: pf
Take an atom $\Psi$ and let $\tau$ be its rung-$j$ reduced state. By (c), $S_{p,j}(\Psi)=S_p(\operatorname{Tr}_B\tau)\ge R_p(\tau)$.

The rung-$j$ reduced states of the atoms average to $\rho$. $R_p$ is convex: concatenating preparations gives a preparation of the mixture. So the mean over atoms of $R_p(\tau_{x,j})$ is at least $R_p(\rho)$. Sum over $j$. Equality is attained as in ⟨1⟩2, where each $S_{p,j}=f_p(\psi_{x,j})$.
:::
:::

::: {.step #s2-7}
(e) A negative $T_p$ on two binary rungs, for every $p\ne1$.

::: pf
Take $\Psi=\sum_{ab}\sqrt{P_{ab}}\,|ab\rangle_{A_1A_2}|ab\rangle_{B_1B_2}$, with each rung in $\operatorname{span}\{00,11\}$. Alice's reduced states are diagonal, so
$$
T_p=H_p(\text{row sums of }P)+H_p(\text{column sums})-H_p(P).
$$
Start from $P=(q,1-q)\otimes(q,1-q)$ with $\frac12<q<1$, where $T_p=0$ by (a). Perturb by $\delta(1,-1,-1,1)$. This changes neither marginal, and
$$
\frac{d}{d\delta}\sum P^p\Big|_0=p\,(q^{p-1}-(1-q)^{p-1})^2\ne0\qquad(p\ne1\text{ finite}).
$$
Choosing the sign of $\delta$ raises $H_p(P)$ at first order, so $T_p<0$ for small $|\delta|$. At $p=\infty$, lowering the unique largest entry $q^2$ raises $H_\infty(P)$. Table 8 evaluates the family at $q=0.7$ on a grid of $p$.
:::
:::

::: {.step .qed}
::: pf
(f) Alice's reduced state is diagonal with entries $(0,\tfrac13,\tfrac13,\tfrac13)$, so $S_p(A_1A_2)=\log_23$. Her single sites have eigenvalues $(\tfrac13,\tfrac23)$. At $p=3$:
$$
H_3(\tfrac13,\tfrac23)=-\tfrac12\log_2\tfrac{1+8}{27}=\tfrac12\log_23,
$$
so $T_3=0$. By Statement 1, $H_p(\tfrac13,\tfrac23)$ is strictly decreasing in $p$, so $T_p<0$ exactly for $p>3$. Table 8 has the values.
:::
:::
:::

## The symmetry lemma {#sec-symmetry}

Two words used below:

- *Uniform group averaging* (Haar averaging) of a state $\omega$ over a compact group $G$ is $\int_Gg\,\omega\,g^\dagger\,dg$ with the unique invariant probability measure on $G$, the uniform one. For a finite group it is the plain average.
- The *orbit* of a vector is the set of vectors reached from it by the allowed unitaries.

::: {.hyp #H1}
$G$ is a compact group of unitaries $g_A\otimes g_B$ on $A\otimes B$ that maps the subspace $V$ onto itself and acts **irreducibly** on it: the only operators on $V$ commuting with every $g|_V$ are multiples of the identity.
:::

::: {.statement title="3. Invariant flat state, roof equals minimum"}
Under [H1]{.usehyp}:

(i) The only $G$-invariant state supported in $V$ is $\rho_V=P_V/\dim V$.

(ii) Let $f$ be a continuous cost on the pure states of $V$ with $f(g\psi)=f(\psi)$. Then $R_f(\rho_V)=\min_{\psi\in V}f(\psi)$. The uniform average over the orbit of any minimiser is an optimal preparation.

(iii) If $G_j$ acts irreducibly on $V_j$ for $j=1,\dots,n$, the product group $G_1\times\cdots\times G_n$ acts irreducibly on $V_1\otimes\cdots\otimes V_n$.
:::

::: proof
::: {.step #s3-1}
(i) An invariant state $\omega$ on $V$ commutes with every $g|_V$, so it is $c\,P_V$, and the trace fixes $c$.
:::

::: {.step #s3-2}
(ii) Lower bound: every preparation of $\rho_V$ lives on pure states of $V$, because the mean weight outside the support is zero ([sh-reference]{.node}, "What the measurement prepares"). So its mean cost is at least $\min_Vf$.
:::

::: {.step #s3-3}
(ii) Attainment: let $\psi_0$ minimise $f$, and let $\mu$ be the law of $g\psi_0$ for $g$ distributed uniformly on $G$. Its mean $\int gP_{\psi_0}g^\dagger dg$ is invariant, so it equals $\rho_V$ by ⟨1⟩1. Its mean cost is $f(\psi_0)$ by invariance.
:::

::: {.step .qed}
::: pf
(iii) Let $X$ on $V_1\otimes V_2$ commute with every $g_1\otimes1$. Write $X=\sum_{kl}Y_{kl}\otimes|k\rangle\langle l|$ in a basis of $V_2$. Then each $Y_{kl}$ commutes with every $g_1$, so $Y_{kl}=z_{kl}1$ and $X=1\otimes Z$. Commuting with $1\otimes g_2$ makes $Z$ a multiple of $1$. Induct on $n$.
:::
:::
:::

**Closest prior statement.** Vollbrecht–Werner, §IV.A, eqs. (38)–(41), prove the general reduction: for $G$-invariant $x$, $\operatorname{co}f(x)=\operatorname{co}\varepsilon(x)$ with $\varepsilon(x)=\inf\{f(s):Ps=x\}$, for any invariant $f$. Statement 3 is the special case in which the averaged image of the pure states of $V$ is the single point $\rho_V$, so the outer convex hull is trivial. Christandl–Schuch–Winter state the equality for the antisymmetric state and the von Neumann entropy (proof of Lemma 7, bracketed remark).

**On the house example.** Take $V=\operatorname{span}\{00,11\}$ and let $G$ be generated by two kinds of local unitaries that map $V$ onto itself:

- the phases $\operatorname{diag}(1,e^{i\phi})\otimes1$, acting on $V$ as $\operatorname{diag}(1,e^{i\phi})$;
- the flip $X\otimes X$, which exchanges $|00\rangle$ and $|11\rangle$.

An operator on $V$ commuting with the phases is diagonal, and commuting with the flip makes its two diagonal entries equal. So $G$ acts irreducibly, and the only invariant state is the flat one, $\frac12(|00\rangle\langle00|+|11\rangle\langle11|)$. Statement 3 gives its roof as $\min_Vf_p=0$, attained at $|00\rangle$. Indeed the flat state is separable: it is the uniform average of $|00\rangle\langle00|$ over the orbit.

::: {.statement title="4. The laboratory"}
Let $d\ge3$, $V=\Lambda^2(\mathbb C^d)\subset\mathbb C^d\otimes\mathbb C^d$ (the antisymmetric vectors, $k=\dim V=d(d-1)/2$), $\alpha_d=P_V/k$, and $G=\{U\otimes U\}$.

(a) $G$ acts irreducibly on $V$. Hence $U(d)^n$, acting by $U_j\otimes U_j$ on rung $j$, acts irreducibly on $V^{\otimes n}$, and $\alpha_d^{\otimes n}$ is its flat state.

(b) $F^{(p)}_n(\alpha_d)=m_n(p,d):=\min_{\Psi\in V^{\otimes n}}S_p(A^n)_\Psi$, and, by Statement 5, $b^{(p)}_n(\alpha_d)=1-m_n(p,d)/n$.

(c) Every state $\tau$ supported in $V$ has $\lambda_{\max}(\operatorname{Tr}_B\tau)\le\tfrac12$, hence $S_p(\operatorname{Tr}_B\tau)\ge1$ for all $p$. This is the laboratory's direct case of Statement 2(d).

(d) Write $\mathcal N_d(\omega)=\operatorname{Tr}_B(E\omega E^\dagger)$ for the channel "embed $\mathbb C^k$ as $V$, discard Bob". The least output Rényi entropy of $\mathcal N_d^{\otimes n}$, over all inputs, mixed ones included, is $m_n(p,d)$. Its non-additivity is exactly $b^{(p)}_n(\alpha_d)>0$.
:::

::: proof
::: {.step #s4-1}
$\Lambda^2(\mathbb C^d)$ is irreducible under $U\otimes U$.

::: pf
Let $X$ commute with all $\Lambda^2U$. The diagonal unitaries $\operatorname{diag}(e^{i\theta_a})$ multiply $e_{ab}=(|ab\rangle-|ba\rangle)/\sqrt2$ by $e^{i(\theta_a+\theta_b)}$. Distinct pairs $\{a,b\}$ give distinct characters, so $X$ is diagonal in the basis $e_{ab}$. Permutation matrices map $e_{ab}$ to $\pm e_{\pi(a)\pi(b)}$ and act transitively on pairs, so the diagonal entries are equal. A numerical check of the commutant of $V\otimes V$ is in the tests.
:::
:::

::: {.step #s4-2}
(b) Statement 3 with $f_p$. The cost is invariant because $\operatorname{Tr}_B$ of $(g_A\otimes g_B)P_\psi(g_A\otimes g_B)^\dagger$ is $g_A(\operatorname{Tr}_BP_\psi)g_A^\dagger$.
:::

::: {.step #s4-3}
(c) $\lambda_{\max}$ is convex, being a maximum of $\langle v|\cdot|v\rangle$. Every pure state of $V$ has $\lambda_{\max}\le\frac12$ (Statement 5; also Grudka et al., Prop. 1). Then $S_p\ge S_\infty\ge1$ by Statement 1.
:::

::: {.step .qed}
::: pf
(d) The outputs of $\mathcal N_d^{\otimes n}$ on pure inputs are exactly Alice's reduced states of the unit vectors of $V^{\otimes n}$.

A mixed input $\omega=\sum_iq_i\omega_i$ (pure $\omega_i$) cannot do better:

- for $1<p\le\infty$, the Schatten norm $\|\cdot\|_p$ is convex, so $\|\mathcal N(\omega)\|_p\le\max_i\|\mathcal N(\omega_i)\|_p$;
- for $p\le1$, $S_p$ is concave (⟨1⟩5 of Statement 2's proof), so $S_p(\mathcal N(\omega))\ge\min_iS_p(\mathcal N(\omega_i))$.

So the least output entropy on $n$ uses is $m_n(p,d)$. Its additivity, $m_n=n\,m_1$, is $b_n^{(p)}=0$ by (b) and Statement 5. For $d=3$, $\mathcal N_3$ is the Werner–Holevo channel (Grudka et al., §I; Werner–Holevo eq. (6)).
:::
:::
:::

## One copy {#sec-one}

::: {.statement title="5. Every antisymmetric vector is a sum of singlets"}
For a unit vector $\psi\in\Lambda^2(\mathbb C^d)$ the eigenvalues of $\operatorname{Tr}_BP_\psi$ come in equal pairs $(\tfrac{t_1}2,\tfrac{t_1}2,\tfrac{t_2}2,\tfrac{t_2}2,\dots)$, $\sum_jt_j=1$, $j\le\lfloor d/2\rfloor$. Hence $f_p(\psi)=1+H_p(t)$, and
$$
1\le f_p(\psi)\le1+\log_2\lfloor d/2\rfloor ,
$$
and every value in between is taken. The lower end is attained exactly on the vectors $u\wedge v$ (one singlet, rank two), and the upper end on the vectors with $\lfloor d/2\rfloor$ equal singlets. For $d=3$ every vector of $V$ is a $u\wedge v$, and $f_p\equiv1$ for every $p$. So $R_p(\alpha_d)=1$ for all $p$ and $d$ (Statement 3).
:::

::: proof
::: {.step #s5-1}
Write $\psi=\sum_{ab}Z_{ab}|ab\rangle$ with $Z^{\mathsf T}=-Z$, so $\operatorname{Tr}_BP_\psi=ZZ^\dagger$. Let $ZZ^\dagger v=\lambda v$, $\lambda>0$, and $Jv=Z\bar v/\sqrt\lambda$. Then $Jv$ is again in the $\lambda$-eigenspace and $\|Jv\|=\|v\|$.

::: pf
From $Z^{\mathsf T}=-Z$ we get $Z^\dagger=-\bar Z$, so $\overline{ZZ^\dagger}=\bar ZZ^{\mathsf T}=-\bar ZZ=Z^\dagger Z$. Conjugating $ZZ^\dagger v=\lambda v$ gives $Z^\dagger Z\bar v=\lambda\bar v$, hence $ZZ^\dagger(Z\bar v)=Z(Z^\dagger Z\bar v)=\lambda Z\bar v$. Also $\|Z\bar v\|^2=\langle\bar v|Z^\dagger Z|\bar v\rangle=\lambda\|v\|^2$, so $J$ is antiunitary on the $\lambda$-eigenspace.
:::
:::

::: {.step #s5-2}
$Jv\perp v$ and $J^2=-1$.

::: pf
$\langle v|Z\bar v\rangle=\sum_{ab}\bar v_aZ_{ab}\bar v_b=0$ because $Z$ is antisymmetric. And, using $\bar Z=-Z^\dagger$,
$$
J^2v=Z\overline{Z\bar v}/\lambda=Z\bar Zv/\lambda=-ZZ^\dagger v/\lambda=-v.
$$
:::
:::

::: {.step .qed}
::: pf
Pick $v$ in the eigenspace. Then $\{v,Jv\}$ is orthonormal and spans a $J$-invariant plane. Its orthogonal complement in the eigenspace is $J$-invariant, because $J$ preserves moduli of inner products. By induction the eigenspace has even dimension. Collect the pairs.

$H_p(t)\ge0$, with equality iff one $t_j=1$. That is rank two, i.e. $\psi=u\wedge v$ up to normalisation. $H_p(t)\le\log_2(\#t)$, with equality iff $t$ is flat. For $d=3$ the rank is at most three, hence two.

Every value is taken: the block-diagonal vectors $\sum_j\sqrt{t_j}\,e_{2j-1,2j}$ realise any $t$, and $t\mapsto H_p(t)$ is continuous on the connected simplex.
:::
:::
:::

**Prior work.** Grudka et al., Prop. 1, prove $a_{\max}^2\le\frac12$, i.e. the lower end. The pairing is the normal form of complex antisymmetric matrices; we proved it rather than cite it.

## Two copies {#sec-two}

Write $W=V\otimes V$, $\lambda^*=(d-1)/(2d)$, and $m_2(p)=m_2(p,d)$.

::: {.statement title="6. The two-copy minimum at p = ∞ (known; short proof)"}
Every unit vector of $W$ has largest Schmidt probability (across $A_1A_2:B_1B_2$) at most $\lambda^*$, with equality for the trial vector of Statement 7. Hence
$$
m_2(\infty,d)=\log_2\frac{2d}{d-1},\qquad b^{(\infty)}_2(\alpha_d)=\tfrac12\big(1-\log_2\tfrac{d}{d-1}\big).
$$
:::

::: proof
::: {.step #s6-1}
$\max_{\Psi\in W}\lambda_{\max}=\max_{\alpha,\beta}\langle\alpha\otimes\beta|P_W|\alpha\otimes\beta\rangle$ over unit $\alpha\in A_1A_2$, $\beta\in B_1B_2$.

::: pf
$\lambda_{\max}$ is the largest $|\langle\alpha\otimes\beta|\Psi\rangle|^2$, the square of the largest singular value of Alice's coefficient matrix. By Cauchy–Schwarz, $\max_{\Psi\in W}|\langle\phi|\Psi\rangle|^2=\langle\phi|P_W|\phi\rangle$ (Grudka et al., eq. (9)).
:::
:::

::: {.step #s6-2}
With $X,Y$ the $d\times d$ coefficient matrices of $\alpha,\beta$ (rows: site 1, columns: site 2),
$$
\langle\alpha\beta|P_W|\alpha\beta\rangle=\tfrac14\big(1-\operatorname{Tr}XX^\dagger YY^\dagger-\operatorname{Tr}X^\dagger XY^\dagger Y+|\operatorname{Tr}X^\dagger Y|^2\big).
$$

::: pf
$P_W=\frac14(1-F_1)(1-F_2)$, with $F_j$ the swap of $A_j$ and $B_j$. The three swap terms are evaluated by index contraction:

- $F_1$ gives $\sum(XX^\dagger)_{b_1a_1}(YY^\dagger)_{a_1b_1}$;
- $F_2$ gives the same with $X^\dagger X$ and $Y^\dagger Y$;
- $F_1F_2$ swaps the whole legs, giving $|\langle\alpha|\beta\rangle|^2$.
:::
:::

::: {.step #s6-3}
$\operatorname{Tr}XX^\dagger YY^\dagger=\|X^\dagger Y\|_F^2\ge|\operatorname{Tr}X^\dagger Y|^2/d$, and likewise $\operatorname{Tr}X^\dagger XY^\dagger Y=\|XY^\dagger\|_F^2\ge|\operatorname{Tr}XY^\dagger|^2/d=|\operatorname{Tr}X^\dagger Y|^2/d$.

::: pf
Cauchy–Schwarz for the Frobenius product with the identity: $|\operatorname{Tr}Z|\le\sqrt d\,\|Z\|_F$.
:::
:::

::: {.step .qed}
::: pf
Put $c=|\operatorname{Tr}X^\dagger Y|^2\le1$. The value is at most $\frac14(1+c(1-\frac2d))\le\frac14(2-\frac2d)=\lambda^*$.

Equality needs $c=1$ and equality in ⟨1⟩3, i.e. $\beta=\alpha$ up to phase and $X$ proportional to a unitary: $\alpha$ maximally entangled between $A_1$ and $A_2$. For $\alpha=\beta=\Phi=\sum_a|aa\rangle/\sqrt d$ the maximising $\Psi$ is $P_W(\Phi\otimes\Phi)$ normalised, which is the trial vector (Statement 7(i)). Its cost at $p=\infty$ is $-\log_2\lambda^*$, by Statement 7(ii).
:::
:::
:::

**Prior work.** This value is established:

- Vollbrecht–Werner, eqs. (69)–(71) and the minimisation after them, compute the two-copy relative entropy of entanglement of the antisymmetric state as $\log_2\frac{2d}{d-1}$.
- Christandl–Schuch–Winter, proof of Corollary 3 (§V), show that this relative entropy (with respect to separable states) of $\alpha_d^{\otimes n}$ equals $-\log_2$ of the largest overlap of $P_V^{\otimes n}$ with a product state, i.e. $m_n(\infty,d)$.
- Zhu–Chen–Hayashi, eq. (66) with particle number $N=2$, give that largest overlap as $d^{-2}\binom d2=\frac{d-1}{2d}$. Their Prop. 21 and eq. (70) state the resulting value and credit Vollbrecht–Werner.
- Grudka et al. (Lemma 1, eq. (7)) and Werner–Holevo (eq. (13), $d=3$) give the trial side.

The proof above is a short self-contained route to the same value.

::: {.statement title="7. The trial vector"}
Let $\Psi_T=k^{-1/2}\sum_ie_i\otimes\bar e_i$ for an orthonormal basis $(e_i)$ of $V$ (Grudka et al., eq. (5) with $P_{A'B'}=\bar P_{AB}=P_V$). Then:

(i) $\Psi_T\propto(1-F_{A_1B_1})\,|\Phi\rangle_{A_1A_2}|\Phi\rangle_{B_1B_2}$: a maximally entangled pair *along* each leg, antisymmetrised on each rung. Its coefficients are $\Psi_T[a_1b_1a_2b_2]=(\delta_{a_1a_2}\delta_{b_1b_2}-\delta_{a_1b_2}\delta_{b_1a_2})/(2\sqrt k)$.

(ii) Alice's leg has eigenvalues $\lambda^*=\frac{d-1}{2d}$ once and $\frac1{2d(d-1)}$ with multiplicity $d^2-1$, so
$$
S_p(\Psi_T)=\frac1{1-p}\log_2\Big[\Big(\frac{d-1}{2d}\Big)^p+(d^2-1)\big(2d(d-1)\big)^{-p}\Big].
$$
At $d=3$ this is the Werner–Holevo value, eq. (11). $S_2(\Psi_T)>2$ for every $d\ge3$. The map $p\mapsto S_p(\Psi_T)$ is strictly decreasing, from above 2 at $p=2$ to $\log_2\frac{2d}{d-1}<2$ at $p=\infty$. So it crosses 2 at a unique order $p_T(d)>2$.

(iii) Each single site is maximally mixed, $S_{p,j}(\Psi_T)=\log_2d$, so $T_p(\Psi_T)=2\log_2d-S_p(\Psi_T)$.

(iv) $\Psi_T$ is invariant under $U\otimes U\otimes\bar U\otimes\bar U$ (rung 1 by $U$, rung 2 by $\bar U$). Up to phase it is the only vector of $W$ with this invariance. Hence it is a critical point of $f_p$ on the unit sphere of $W$, for every $p$. Its orbit under independent $U_1\otimes U_1$, $U_2\otimes U_2$ on the two rungs has dimension $d^2-1$ in the tangent space.
:::

::: proof
::: {.step #s7-1}
(i) $\sum_ie_i\otimes\bar e_i$ has coefficient matrix $P_V[(a_1b_1),(a_2b_2)]$, since $P_V=\sum_i|e_i\rangle\langle e_i|$ and $P_V$ is real. With $P_V=\frac12(1-F)$ this is the displayed formula. Applying $1-F_{A_1B_1}$ to $\delta_{a_1a_2}\delta_{b_1b_2}$ gives the same tensor.
:::

::: {.step #s7-2}
(ii) As a map from $B_1B_2$ to $A_1A_2$, the coefficient matrix is $(d|\Phi\rangle\langle\Phi|-F)/(2\sqrt k)$, where $F$ is the swap and $F\Phi=\Phi$.

::: pf
Squaring gives $MM^\dagger=((d^2-2d)|\Phi\rangle\langle\Phi|+1)/(4k)$. Its eigenvalue on $\Phi$ is $(d-1)^2/(4k)=\lambda^*$, and elsewhere $1/(4k)$.

For $p=2$, $\operatorname{Tr}\sigma^2<\frac14$ reduces to $-2d^2+4d<0$. Strict decrease is Statement 1, since the spectrum is not flat. Continuity gives the unique crossing.
:::
:::

::: {.step #s7-3}
(iii) The reduced state on $A_1$ is invariant under all $U$ by (iv), hence equal to $1/d$.
:::

::: {.step .qed}
::: pf
(iv) *Invariance:* $\sum_i(\Lambda^2U)e_i\otimes\overline{(\Lambda^2U)e_i}=\sum_ie_i\otimes\bar e_i$ because $\Lambda^2U$ is unitary.

*Uniqueness:* an invariant vector of $V\otimes\bar V$ is an operator on $V$ commuting with all $\Lambda^2U$, hence a multiple of $1$ by Statement 4(a).

*Criticality:* the gradient of the invariant function $f_p$ at an invariant point is an invariant vector. In the tangent space, orthogonal to $\Psi_T$ and $i\Psi_T$, the only invariant vector is $0$.

*Orbit dimension:* in the real wedge basis the coefficient matrix on the orbit is $\Lambda^2(U_1 U_2^{\mathsf T})/\sqrt{k}$. The unitary $g=U_1 U_2^{\mathsf T}$ runs over $U(d)$. If $\Lambda^2g$ is scalar, all pairwise products of the eigenvalues of $g$ coincide. For $d\ge3$, comparing pairs with a common third index forces all eigenvalues of $g$ to coincide. Thus the stabiliser of the ray in this parametrisation is the scalar $U(1)$, and the orbit of rays has real dimension $d^2-1$.
:::
:::
:::

::: {.statement title="8. A threshold in p, and what is proved about it"}
(i) *Threshold.* $p\mapsto m_2(p,d)$ is non-increasing and continuous, so $p\mapsto b_2^{(p)}(\alpha_d)$ is non-decreasing. Let $p^*(d)$ be the infimum of the orders with $b^{(p)}_2>0$. Then:

- $b^{(p)}_2=0$ for $p\le p^*$, and $b^{(p)}_2>0$ for $p>p^*$;
- $p^*(d)\le p_T(d)<p_G(d)$;
- at $p_T$ the two candidates, product and trial, tie at 2.

Here $p_G$ is the sufficient threshold of Grudka et al.

(ii) *Purity bounds, certified.* For every unit $\Psi\in W$, $\operatorname{Tr}\sigma_{A_1A_2}^2\le\zeta_2(d)$. Here $\zeta_n(d)$ is the exact optimum of the corrected Christandl–Schuch–Winter linear programme on $n$ copies (Table 1, `ppt_lp.json`). Together with Statement 6,
$$
m_2(p)\ge\begin{cases}-\log_2\zeta_2(d), & p\le2,\\[2pt] \max\Big\{\log_2\frac{2d}{d-1},\ \frac{(p-2)\log_2\frac1{\lambda^*}-\log_2\zeta_2(d)}{p-1}\Big\}, & p>2 .\end{cases}
$$
(iii) *Qutrits, every number of copies, $p\le2$.* $\zeta_n(3)=2^{-n}$, so $m_n(p,3)=n$ and $b^{(p)}_n(\alpha_3)=0$ for all $n$ and all $p\le2$. This is Matsumoto–Yura, Lemma 3 (the output purity of $n$ uses of the Werner–Holevo channel is at most $2^{-n}$), and Christandl–Schuch–Winter, Corollary 10 (the entropy conclusion).

(iv) *Qutrits, two copies, $p\le4$.* Every unit $\Psi\in V\otimes V$ at $d=3$ has $\operatorname{Tr}\sigma^4\le4^{-3}$. Hence $m_2(p,3)=2$ for every $p\le4$. For $p>4$,
$$
m_2(p,3)\ge\frac{(p-4)\log_2 3+6}{p-1}.
$$
(v) *$d\ge4$.* $\zeta_2(d)>\frac14$ for every $d\ge4$, so the corrected programme cannot decide $p^*(d)$ below 2.

- **External claim, not verified here:** X. Wang's December 2026 manuscript "The antisymmetric Werner state costs one ebit in every dimension", Theorem 1. It is unrefereed. It states that the maximum reduced purity on unit vectors of $\bigotimes_iV_{d_i}$ is $2^{-n}$ for all dimension lists. That would give $m_n(p,d)=n$ for every $p\le2$, every $d$ and every $n$.
- **Numerically**, for $d=3,\dots,8$ the least cost found at every grid point is $\min\{2,S_p(\Psi_T)\}$, up to rounding (Table 3). So, numerically, $p^*(d)=p_T(d)$.
:::

The programme of (ii) needs four notions, each standard.

- *Replica.* Purity is a two-copy quantity. With a second copy $\Psi'$ of the vector, a *replica*, $\operatorname{Tr}\sigma^2=\langle\Psi\otimes\Psi'|F_{A^nA'^n}|\Psi\otimes\Psi'\rangle$, where $F_{A^nA'^n}$ swaps Alice's leg with its replica.
- *Twirling.* Uniformly averaging $\Psi\otimes\Psi'$ over $U^{\otimes4}$ on each rung's four systems $A_jB_jA'_jB'_j$, independently for each rung, keeps the purity. The result is a mixture $\sum_yp_y\bigotimes_j\rho_{y_j}$ of products of three normalised projectors per rung. These are labelled by the three pieces $\mathbf{1111},\mathbf{22},\mathbf{211}$ of $\Lambda^2\otimes\Lambda^2$: totally antisymmetric; two rows of two; one row of two over two single boxes. The purity is $\sum_yp_y\prod_jt_{y_j}$, where $t=(-1,\frac12,0)$ is the mean swap $\operatorname{Tr}\rho_yF_{AA'}$ in each piece. Only strings with an even number of $\mathbf{211}$'s occur (CSW, Lemmas 7–9).
- *Replica cut and partial transpose.* The *replica cut* separates $\Psi$'s systems from $\Psi'$'s. Across it the twirled state is a mixture of products, i.e. *separable*. Transposing the matrix indices of the replica only is the *partial transpose* $\Gamma$. It maps every separable state to a positive semidefinite matrix (Peres).
- *The constraints.* Projecting $\rho_y^\Gamma$ on three blocks $\Psi$, $Q$, $P$ gives a $3\times3$ table $T$. Positivity of the partial transpose gives the linear inequalities $(T^{\otimes n}p)_z\ge0$. Maximising the purity under them, with $p\ge0$ and $\sum p_y=1$, is the programme.

::: proof
::: {.step #s8-1}
(i) Monotonicity is Statement 1 applied to $\mathcal M$ = the unit vectors of $W$. Continuity holds because $(p,\Psi)\mapsto H_p$ is jointly continuous on $(0,\infty]\times$ a compact set.

::: pf
So $\{p: m_2(p)<2\}$ is an open up-set $(p^*,\infty]$. If $p^*>0$, continuity gives $m_2(p^*)=2$.

$p^*\le p_T$ because $S_p(\Psi_T)<2$ for $p>p_T$, by Statement 7(ii).

$p_T<p_G$: Grudka et al. prove binding when $\frac{p}{p-1}\log_2\frac{2d}{d-1}<2$, i.e. for $p>p_G=2/(2-\log_2\frac{2d}{d-1})$ (their eq. (12)). Since $\operatorname{Tr}\sigma^p>\lambda_{\max}^p$ for the full-rank trial spectrum, $S_p(\Psi_T)<\frac{p}{p-1}S_\infty(\Psi_T)$. At $p=p_G$ the right side equals 2, so $S_{p_G}(\Psi_T)<2$ and $p_T<p_G$.
:::
:::

::: {.step #s8-2}
(ii) The table $T$ for every $d\ge3$: the corrected rows.

::: pf
Let $D=P_V\otimes P_V$ on one rung's two replicas, with factors ordered $A,B,A',B'$, and let $\Phi$ be the normalised maximally entangled vector. Put $Kx=D(x_{AA'}\otimes\Phi_{BB'})$ for $x\in\mathbb C^d\otimes\mathbb C^d$.

1. Expanding $D=\frac14(1-F_{AB})(1-F_{A'B'})$ and contracting with $\Phi_{BB'}$:
$$
K^\dagger K=\tfrac{d-2}{4d}\,1+\tfrac14|\Phi\rangle\langle\Phi| .
$$
2. So $K$ is a scaled isometry on the vectors orthogonal to $\Phi$ (the traceless matrices). The blocks are the line $\Psi=K|\Phi\rangle\langle\Phi|K^\dagger/\|K\Phi\|^2$, with $\|K\Phi\|^2=\frac{d-1}{2d}$; the adjoint-sector projector $Q=\frac{4d}{d-2}\,K(1-|\Phi\rangle\langle\Phi|)K^\dagger$, of rank $d^2-1$; and the rest $P=D-\Psi-Q$.
3. Each $\rho_y$ lives in the range of $D$, and so does $\rho_y^\Gamma$, since $P_V^{\mathsf T}=P_V$. So $\operatorname{Tr}\rho_y^\Gamma Q=\frac{4d}{d-2}\operatorname{Tr}\rho_y X^\Gamma$, with $X=(1-|\Phi\rangle\langle\Phi|)_{AA'}\otimes|\Phi\rangle\langle\Phi|_{BB'}$.
4. The partial transpose takes $|\Phi\rangle\langle\Phi|$ to $F/d$. So $X^\Gamma=(1-F_{AA'}/d)\otimes F_{BB'}/d$.
5. On $\Lambda^2\otimes\Lambda^2$ the mean of $F_{BB'}$ equals the mean of $F_{AA'}$, namely $t_y$. This holds because $F_{AB}F_{A'B'}$ acts as $+1$ there and conjugates one swap into the other. Write $s_y=\operatorname{Tr}\rho_yF_{AA'}F_{BB'}=(1,1,-1)_y$ for the double swap.

Hence:

- $Q$ row: $\frac4{d-2}\big(t_y-\frac{s_y}d\big)=\big(-\frac{4(d+1)}{d(d-2)},\frac2d,\frac4{d(d-2)}\big)$;
- $\Psi$ row: $\frac{2d}{d-1}\cdot\frac{s_y}{d^2}=\frac{2}{d(d-1)}(1,1,-1)$;
- $P$ row: $1-\Psi-Q$.

At $d=3$ the column $\mathbf{1111}$ and the block $P$ are absent. The derivation is due to the round-1 reviewer. We checked it numerically (tests, $d=3,4,5$). Independently, we rebuilt the table from integer permutation operators in exact arithmetic for $d=3,\dots,6$ (`check_certificate.py`), and by joint diagonalisation for $d\le8$.

The printed Christandl–Schuch–Winter eq. (15) and Lemma 17 carry half of this $Q$ row: their projector, with prefactor $\frac{2d}{d-2}$, is half a projector. Lemma 18 also prints a sign differently from eq. (15). We call our programme the *corrected* programme. Correcting only the $Q$ row of the printed programme while keeping its $P$ row would be wrong.
:::
:::

::: {.step #s8-3}
(ii) Certificates from both sides, and one worked by hand.

::: pf
For each $d=3,\dots,8$ and $n=1,2,3$, `ppt_lp.json` stores two certificates. Together they make $\zeta_n(d)$ the exact optimum:

- a rational dual vector, which proves the upper bound;
- a rational primal point, which is feasible and attains it.

The stand-alone checker `check_certificate.py` verifies both in exact arithmetic. It imports nothing from the solver.

*Worked case, $d=3$, $n=2$.* The piece $\mathbf{1111}$ is $\Lambda^4(\mathbb C^3)=0$, and the number of $\mathbf{211}$'s must be even. So only the strings $\mathbf{22}\,\mathbf{22}$ and $\mathbf{211}\,\mathbf{211}$ are allowed. Their purity coefficients are $(\frac12)^2=\frac14$ and $0\cdot0=0$, and their probabilities sum to one. So the purity is $\frac14p_{\mathbf{22}\,\mathbf{22}}\le\frac14$, with no positivity constraint needed. All four stored dual multipliers are zero. The product $e_{01}\otimes e_{01}$ attains $\frac14$.

*Worked case, $d=4$, $n=2$.* The masses $\frac1{51}$ on $\mathbf{1111}\,\mathbf{1111}$ and $\frac{50}{51}$ on $\mathbf{22}\,\mathbf{22}$ are feasible and give $\frac1{51}+\frac{50}{51}\cdot\frac14=\frac9{34}$, the certified optimum.
:::
:::

::: {.step #s8-4}
(ii) From purity to $S_p$.

::: pf
For $p\le2$, $S_p\ge S_2=-\log_2\operatorname{Tr}\sigma^2$ (Statement 1).

For $p>2$, $\operatorname{Tr}\sigma^p\le\lambda_{\max}^{p-2}\operatorname{Tr}\sigma^2\le(\lambda^*)^{p-2}\zeta_2$; take $\frac{1}{1-p}\log_2$. Also $S_p\ge S_\infty$.
:::
:::

::: {.step #s8-5}
(iii) On one rung, the swap of Alice's two replicas, compressed to $\Lambda^2\otimes\Lambda^2$, is $\frac12\Pi_{\mathbf{22}}-\Pi_{\mathbf{1111}}$ (CSW, Lemma 7).

::: pf
At $d=3$ the $\mathbf{1111}$ term vanishes. So the purity is $\langle\Psi\Psi'|\bigotimes_j\tfrac12\Pi^{(j)}_{\mathbf{22}}|\Psi\Psi'\rangle\le2^{-n}$ for every $n$. The product of $n$ minimisers attains it. In the corrected programme every allowed string has objective zero except the all-$\mathbf{22}$ string, with objective $2^{-n}$. Thus $\zeta_n(3)=2^{-n}$ as well. Matsumoto–Yura's Lemma 3 proves the same purity bound by induction on $n$. Christandl–Schuch–Winter's Corollary 10 draws the entropy conclusion. With Statement 1, $m_n(p,3)\ge n$ for $p\le2$.
:::
:::

::: {.step #s8-6}
(iv) Reduction at $d=3$ to three numbers.

::: pf
In the oriented basis $\varepsilon_0=e_{12}$, $\varepsilon_1=e_{20}$, $\varepsilon_2=e_{01}$ of $V=\Lambda^2(\mathbb C^3)$, the map $\Lambda^2U$ is $(\det U)\,\bar U$: the cofactor matrix of a unitary. As $U$ runs over $U(3)$ this runs over all of $U(3)$; take $U=e^{i\varphi}\bar W$ with $e^{2i\varphi}$ matched to the phase of $W$.

So the local unitaries act on the $3\times3$ coefficient matrix of a vector of $V\otimes V$ by arbitrary unitaries on both sides. By the singular value decomposition, every unit vector is equivalent to $\Psi=a\,\varepsilon_0^{\otimes2}+b\,\varepsilon_1^{\otimes2}+c\,\varepsilon_2^{\otimes2}$ with $a,b,c\ge0$ and $a^2+b^2+c^2=1$. Write $x,y,z=a^2,b^2,c^2$, $u=xy+yz+zx$ and $v=xyz$.
:::
:::

::: {.step #s8-7}
(iv) $4^4\operatorname{Tr}\sigma^4=4-8u+4u^2+40v$.

::: pf
Consider twice the leg amplitude of $\Psi$, a $9\times9$ matrix from Bob's leg to Alice's.

*The diagonal part.* On Alice's diagonal pairs $00,11,22$ and Bob's $00,11,22$, it is the symmetric zero-diagonal matrix $D_0$ with off-diagonal entries $a,b,c$. Its characteristic polynomial is $z^3-z-2abc$. Newton's identities for its power sums $\pi_k$, with elementary symmetric functions $(0,-1,2abc)$, give $\pi_2=\pi_4=2$, $\pi_3=6abc$, $\pi_5=10abc$, $\pi_6=2+12v$, and
$$
\pi_8=\pi_6+2abc\,\pi_5=2+32v .
$$

*The rest.* Each off-diagonal Alice pair has a single nonzero entry. For example, row $(0,1)$ has only $-c$, in column $(1,0)$. So the remaining singular values are $a,a,b,b,c,c$.

*Total.* Hence $4^4\operatorname{Tr}\sigma^4=\pi_8+2(x^4+y^4+z^4)$. With $x+y+z=1$, Newton's identities give $x^4+y^4+z^4=1-4u+2u^2+4v$, and the sum is the display. `qutrit_moment.py` checks the identity in exact symbolic arithmetic.
:::
:::

::: {.step .qed}
::: pf
(iv) We need $40v\le8u-4u^2$.

- If $xyz>0$, then $1/x+1/y+1/z\ge9$, i.e. $u\ge9v$; by continuity this holds on the boundary too.
- Also $u\le\frac13$.

So $40v\le\frac{40}9u<8u-4u^2$ whenever $u>0$, since that needs only $u<\frac89$. So $\operatorname{Tr}\sigma^4\le4/4^4=4^{-3}$, strictly unless $u=0$, the product of two minimisers. Hence $S_4\ge2$, and $S_p\ge S_4\ge2$ for $p\le4$.

For $p>4$: $\operatorname{Tr}\sigma^p\le\lambda_{\max}^{p-4}\operatorname{Tr}\sigma^4\le(\tfrac13)^{p-4}4^{-3}$, with $\lambda^*=\frac13$ at $d=3$; take $\frac{1}{1-p}\log_2$.

(v) The pure string $\mathbf{22}\,\mathbf{22}$ is feasible with purity $\frac14$, and every constraint is strictly positive there: every entry of the $\mathbf{22}$ column is positive for $d\ge4$, namely $\frac2{d(d-1)}$, $\frac2d$ and $1-\frac2{d(d-1)}-\frac2d$. Moving a small mass to $\mathbf{1111}\,\mathbf{1111}$ keeps feasibility and raises the purity, whose coefficient there is $(-1)^2=1>\frac14$. So $\zeta_2(d)>\frac14$. The numerical part is in Tables 2, 3 and 7.
:::
:::
:::

**Prior work and the difference.**

- Grudka et al. prove non-additivity for this family above $p_G(d)$ (their eq. (12); Table 1), and remark that "it seems that we have additivity for $p\le2$".
- Werner–Holevo find $p_0=4.7823$ numerically at $d=3$ and observe that the maximiser jumps from a product to $\Psi_T$.
- New here, as far as the sources read locally go:
  - the qutrit two-copy value $m_2(p,3)=2$ for $2<p\le4$, by the fourth moment;
  - the corrected table, with its derivation for every $d$, and certificates from both sides at $n=2,3$;
  - the proof that $\zeta_2(d)>\frac14$ for every $d\ge4$, so this programme cannot settle $p\le2$ there;
  - the evidence that $p^*=p_T$ for $d\le8$.

## Local stability: does binding announce itself? {#sec-stability}

This section answers the question posed by [mc-fluct]{.node}: is the product of two one-copy minimisers a local minimum of the two-copy cost, and where does it stop being one? Does binding set in where stability is lost, or by a jump?

Let $\Psi_0=e_{01}\otimes e_{01}$, so $\sigma_0=\frac14P_S$ with $S=\operatorname{span}\{0,1\}^{\otimes2}$ on Alice's leg. Let $P_K=1-P_S$, let $P^B_K$ be the same on Bob's leg, and let $M_X$ be Alice's coefficient matrix of a tangent vector $X$ ($X\perp\Psi_0,i\Psi_0$). The *orbit* of $\Psi_0$ is the set of products $(u\wedge v)\otimes(u'\wedge v')$ of one-copy minimisers, reached by local unitaries.

::: {.statement title="9. The product point: strict at every finite order, soft at infinite order"}
(i) *Second variation, $1<p<\infty$.* For every unit tangent $X$, along $\Psi(\varepsilon)=(\Psi_0+\varepsilon X)/\sqrt{1+\varepsilon^2}$,
$$
S_p(\Psi(\varepsilon))=2+\varepsilon^2\,\frac{p\,\|P_KM_XP_K^B\|_F^2}{(p-1)\ln2}+o(\varepsilon^2).
$$
(ii) *Its spectrum.* Split $\mathbb C^d=L\oplus R$ with $L=\operatorname{span}\{0,1\}$. The quadratic form $X\mapsto2\|P_KM_XP^B_K\|_F^2$ on the real tangent space has these eigenvalues:

- $0$: the $8(d-2)$ directions tangent to the orbit;
- $1$: on $(L\wedge R)\otimes(L\wedge R)$;
- $2$: on every block containing $\Lambda^2(R)$, which is present only for $d\ge4$.

So at $d=3$ the eigenvalues are only $0$ and $1$. The least second derivative off the orbit is
$$
\kappa(p)=\frac{p}{(p-1)\ln 2}\qquad(1<p<\infty),
$$
for every $d\ge3$, the same as [mc-fluct]{.node}, Statement 5. It decreases from $+\infty$ as $p\to1^+$ towards $1/\ln2$ as $p\to\infty$.

(iii) *Strict local minimum at every finite order.* For every finite $p\in(0,\infty)$ there is $r>0$ such that every unit $\Psi\in W$ within distance $r$ of the orbit, but not on it, has $S_p(\Psi)>2$.

(iv) *Not a local minimum at $p=\infty$.* For $t>0$ the vector
$$
\psi(t)=\frac{e_{01}^{\otimes2}+t\,e_{02}^{\otimes2}+t\,e_{12}^{\otimes2}}{\sqrt{1+2t^2}}
$$
has $S_\infty(\psi(t))<2$, and $\psi(t)\to\Psi_0$ as $t\to0$. Table 9 gives the values, the same in every $d\ge3$.
:::

::: proof
::: {.step #s9-1}
The in-support block vanishes at first order: $P_S\Delta_1P_S=0$, where $\Delta_1=M_XM_0^\dagger+M_0M_X^\dagger$.

::: pf
$P_SM_XP^B_S$ is the part of $X$ with all four indices in $L$. That is its component in $\Lambda^2(L)\otimes\Lambda^2(L)=\mathbb C\Psi_0$, which is zero for a tangent vector. Since $M_0=P_SM_0P^B_S$, $P_S\Delta_1P_S=P_SM_XP_S^BM_0^\dagger+\text{h.c.}=0$.
:::
:::

::: {.step #s9-2}
Eigenvalues to second order.

::: pf
We have $\sigma(\varepsilon)=\sigma_0+\varepsilon\Delta_1+\varepsilon^2(M_XM_X^\dagger-\sigma_0)+O(\varepsilon^3)$, and $(\Delta_1)_{KK}=0$.

*The four top eigenvalues.* The eigenvalues near $\frac14$ move by $\varepsilon^2\delta_s$, where the $\delta_s$ are the eigenvalues of
$$
(M_XM_X^\dagger-\sigma_0)_{SS}+4(\Delta_1)_{SK}(\Delta_1)_{KS}.
$$
This is second-order perturbation of the degenerate level $\frac14$, coupled through $(\Delta_1)_{SK}$ to the level $0$. The first-order term vanishes by ⟨1⟩1.

*The new eigenvalues* are $\varepsilon^2\mu_k+O(\varepsilon^3)$, with $\mu_k$ the eigenvalues of $P_KM_XP^B_KM_X^\dagger P_K$ (a Schur complement).

*Their sum.* Since $(\Delta_1)_{SK}=M_0M_X^\dagger P_K$ and $M_0^\dagger M_0=\frac14P^B_S$,
$$
\sum_s\delta_s=-\|P_KM_X\|^2+\|P_KM_XP^B_S\|^2=-\|P_KM_XP^B_K\|^2 .
$$
The individual $\delta_s$ can be positive.
:::
:::

::: {.step #s9-3}
(i) For $1<p<\infty$, $\operatorname{Tr}\sigma^p=4^{1-p}\big(1-p\,\varepsilon^2\|P_KM_XP^B_K\|^2\big)+O(\varepsilon^3)+O(\varepsilon^{2p})$. Then $S_p=\frac{1}{1-p}\log_2\operatorname{Tr}\sigma^p$ gives the display.
:::

::: {.step #s9-4}
(ii) The spectrum, block by block.

::: pf
Split each rung's $\Lambda^2(\mathbb C^d)=\Lambda^2(L)\oplus(L\wedge R)\oplus\Lambda^2(R)$. A basis vector of a block of $W$ is a sum of four tensor entries of equal modulus. $P_KM_XP^B_K$ keeps the entries in which neither Alice's pair $(a_1,a_2)$ nor Bob's pair $(b_1,b_2)$ lies in $L\times L$.

- In $\Lambda^2(L)\otimes(L\wedge R)$ and its mirror, every entry has one side in $L\times L$, which gives 0. These are the $2\cdot2\cdot2(d-2)$ real directions $u\wedge v\to u\wedge(v+\varepsilon r)$, $r\in R$: the rotations of the two occupied planes, i.e. the orbit.
- In $(L\wedge R)\otimes(L\wedge R)$, exactly two of the four entries survive, giving $2\cdot\frac12=1$.
- If either rung is in $\Lambda^2(R)$, all entries survive, giving 2.

Distinct blocks have disjoint index patterns, so the form is diagonal in blocks. On the least nonzero value, $\|P_KM_XP^B_K\|^2=\frac12$. So the $\varepsilon^2$ coefficient in (i) is $\frac{p}{2(p-1)\ln2}$, and the second derivative, twice that, is $\kappa(p)$.
:::
:::

::: {.step #s9-5}
(iii) Strictness for all finite $p$ at once, by an integer moment.

::: pf
Fix a finite $p$ and an integer $k\ge\max(2,p)$. Then $S_p\ge S_k$ (Statement 1), so it suffices to show $S_k>2$ near the orbit, off it.

1. The orbit is compact. A unit vector $\Psi$ close to it has a nearest orbit point $\Psi_0'$, and the displacement is normal to the orbit. By the local unitary invariance we may take $\Psi_0'=\Psi_0$. Then $\Psi=(\Psi_0+\varepsilon X)/\sqrt{1+\varepsilon^2}$ with $X$ a unit tangent vector normal to the orbit.
2. $(1+\varepsilon^2)^k\operatorname{Tr}\sigma^k$ is a polynomial in $\varepsilon$ of degree at most $2k$, with coefficients continuous in $X$. For fixed $d,k$, division by $(1+\varepsilon^2)^k$ gives a uniformly bounded third derivative for $|\varepsilon|\le1$ and unit $X$.
3. Its $\varepsilon^2$ coefficient is $-k\,4^{1-k}\|P_KM_XP^B_K\|^2\le-k\,4^{1-k}\cdot\frac12$ by ⟨1⟩3–⟨1⟩4. Here $k\ge2$, so the new eigenvalues contribute only $O(\varepsilon^{2k})=O(\varepsilon^4)$.
4. Hence $\operatorname{Tr}\sigma^k\le4^{1-k}(1-\frac k2\varepsilon^2+C\varepsilon^3)<4^{1-k}$ for $0<\varepsilon<\min\{1,k/(2C)\}$ with $C>0$ chosen uniformly over the unit normals, i.e. $S_k>2$.

This covers $p\le1$ as well, with $k=2$, and needs no finite Hessian there. Along each fixed unit normal, at least one new Schmidt probability is of order $\varepsilon^2$ by ⟨1⟩2 and ⟨1⟩4. The resulting entropy increase is of order $|\varepsilon|^{2p}$ for $0<p<1$ and $\varepsilon^2\log(1/\varepsilon^2)$ for $p=1$.
:::
:::

::: {.step .qed}
::: pf
(iv) On the leg pairs $00,11,22$ of Alice and of Bob, the unnormalised amplitude of $\psi(t)$ is $\frac12$ times the symmetric zero-diagonal matrix with off-diagonal entries $1,t,t$. Each $e_{ij}^{\otimes2}$ puts $\frac12$ at $(ii,jj)$ and at $(jj,ii)$.

That matrix has characteristic polynomial $z^3-(1+2t^2)z-2t^2$. At $z=\sqrt{1+2t^2}$ the polynomial equals $-2t^2<0$, so its largest root exceeds $\sqrt{1+2t^2}$. The largest Schmidt probability of the normalised $\psi(t)$ therefore exceeds $\frac{1+2t^2}{4(1+2t^2)}=\frac14$, and $S_\infty<2$.

In the language of ⟨1⟩2: for $1<p<\infty$ the quadratic term depends on the *sum* of the four shifts $\delta_s$, which is negative along this family. The order $\infty$ sees their *largest*, which here is positive.
:::
:::
:::

::: {.statement title="10. The other branch, and how binding arrives (numerical)"}
(i) *The trial vector's local-stability crossing.* $\Psi_T$ is a critical point for every $p$ (Statement 7(iv)). Remove its orbit directions ($d^2-1$ of them) from the tangent space. On what remains, the least Hessian eigenvalue is negative at $p=1$ and positive for $p>p_s(d)$, with $p_s(d)<p_T(d)$ (Table 1; `trial_branch.json`).

- Method: numerical, by central differences of the analytic gradient, step $10^{-5}$, and Brent’s bracketed root finder with absolute tolerance $10^{-7}$. The orbit is projected out *before* the least eigenvalue is taken.
- The computed $p_s(3)$ and $p_s(4)$ agree with $3$ and $2$ within the tolerance, and at each crossing a whole block of modes vanishes together. We have no explanation for the integers.

(ii) *Answers to the three questions*, per $d=3,\dots,8$:

(a) The product point is a strict local minimum modulo its orbit at every finite $p$. This is proved (Statement 9(iii)). Its least normal second derivative is $\kappa(p)$ for $1<p<\infty$ (field `hess_min_normal` in `twocopy_d<d>.json`). It stops being a local minimum only at $p=\infty$ (Statement 9(iv)).

(b) The infimum of the orders at which the global two-copy minimum falls below 2 is $p^*(d)$. Numerically, $p^*(d)=p_T(d)$; the inequality $p^*\le p_T$ is proved.

(c) Binding arrives by a **jump** (numerical). Statement 9(iii) proves that cheaper vectors cannot approach the product continuously at a finite onset. Beyond that:

- On the window $(p_s,p_T)$ both vectors are local minima, and the product is lower. At $p_T$ they tie, and above it the trial is lower.
- The overlap of the best vector found with the nearest product vector drops from $1$ to $1/k$ (Table 3). This is the field `overlap_best_nearest_product`, the largest $|\langle\phi_1\otimes\phi_2|\Psi\rangle|^2$ over unit $\phi_j\in V$.
- For $\Psi_T$ this overlap is exact: $|\langle\phi_1\otimes\phi_2|\Psi_T\rangle|^2=|\langle\phi_1|\bar\phi_2\rangle|^2/k\le1/k$, with equality at $\phi_2=\bar\phi_1$, in particular at products of minimisers $\phi_1=u\wedge v$.
- That the winner just above $p_T$ is $\Psi_T$, and not some other vector, is numerical. No intermediate minimiser was found on the refined grid (step $0.025$ within $\pm0.3$ of $p_T$; Table 3). The round-1 reviewer's independent search (1,440 starts at $d=3,4$, including $p_T\pm0.002$) found none either.
- At $d=3$, the scan of the Schmidt simplex (exhaustive over vectors by ⟨1⟩6 of Statement 8, on a grid) shows the same switch from the corner (the product) to the centre (the trial vector) (Table 7).
:::

**Nearer context.** Gour–Kemp, Theorem 1, prove local additivity of the minimum output Rényi entropy for $p>1$. Their hypothesis: local minima $x_A$, $x_B$, at least one of them *non-degenerate*. Here both one-copy minimisers $u\wedge v$ have orbit zero modes, so their theorem does not apply directly. Statement 9 is the direct computation in this degenerate case.

**The sentence for the user, as strong as what is shown.** In this laboratory a local, fluctuation computation around mean field cannot detect binding at any finite order. At every finite order the mean-field point is a strict local minimum modulo its orbit, with stiffness $p/((p-1)\ln2)$ for $1<p<\infty$ at every $d$; this is proved. It goes soft only at $p=\infty$, also proved, which agrees with [mc-fluct]{.node}, Statement 5. Binding arrives as a first-order transition to a distant vector, the leg-pair vector, which is numerical. Werner and Holevo saw the jump at $d=3$; Statement 9 proves its local half for every $d$.

## Three copies {#sec-three}

**Proved.** Let $\Psi_2$ be a true two-copy minimiser and $\phi$ a one-copy minimiser. Then $\Psi_2\otimes\phi$ costs $m_2+1$, so $m_3\le m_2+1$, i.e. $b_3\ge\frac23b_2$. Pairs of pairs give $m_{2k}\le km_2$, so $b_{2k}\ge b_2$ and $b^{(p)}\ge b^{(p)}_2$. The explicit witness for $m_3$ is $\min\{3,S_p(\Psi_T)+1\}$: the product of three minimisers, or $\Psi_T$ on two sites and a minimiser on the third. Table 5 gives the rigorous intervals. Their lower ends, from $\zeta_3$, are weak except at $d=3$, $p\le2$, where $m_3=3$ exactly.

**Numerical.** At $d=3,4,5$, on fourteen orders, the best of many starts equals the witness $\min\{3,S_p(\Psi_T)+1\}$. Table 5 counts which starts reach it:

- four structured starts;
- 24 perturbed pair-plus-single starts (12 at $d=5$);
- 48 Gaussian starts (24 at $d=5$).

On this grid the best three-copy cost found agrees, to numerical precision, with $m_2^{\rm cand}+1$, where $m_2^{\rm cand}=\min\{2,S_p(\Psi_T)\}$. If both $m_2=m_2^{\rm cand}$ and $m_3=m_2^{\rm cand}+1$, then $b_3=\frac23b_2$, hence $b_3<b_2$ wherever $b_2>0$. The search supplies evidence for the equalities. The unconditional comparison is $b_3\ge\frac23b_2$.

The round-1 reviewer found that, at $d=4$, $p=3.5$, all five of our earlier Gaussian starts missed the value $2.977107999584$, while 4 of 24 fresh Gaussian starts and all perturbed pair starts reached it. Our rerun's counts are in Table 5.

Grudka et al. (§III) report the same pairing at $p=\infty$, "for even number of copies … a product of bipartite maximally entangled states".

- **External claim, not verified here:** X. Wang's December 2026 manuscript "Exact tensor powers of the qutrit determinant and the Werner–Holevo output operator norm", Theorem 1. It is unrefereed. It states $\nu_\infty(\Phi^{\otimes(2m+1)})=3^{-m}/2$ for the qutrit Werner–Holevo channel. At three copies that is $m_3(\infty,3)=\log_26=m_2(\infty,3)+1$, so $b_3=\frac23b_2$ at $p=\infty$, $d=3$.

Whether $b^{(p)}>b^{(p)}_2$ for any $(p,d)$ is open.

## What the binding vector looks like {#sec-shape}

Take $d=4$, $p=6$. The vector stored in `best_vectors` of `twocopy_d4.json` is $\Psi_T$, up to the orbit: its overlap with products is $1/k$ and its Schmidt spectrum is as in Statement 7(ii). It comes from a fresh minimisation started at $\Psi_T$.

In words: **Alice's two sites share a maximally entangled pair, Bob's two sites share one, and each rung is made antisymmetric**, $\Psi_T\propto(1-F_{A_1B_1})|\Phi\rangle_{A_1A_2}|\Phi\rangle_{B_1B_2}$. The first term carries no entanglement across the legs at all. The crossed term $|\Phi\rangle_{A_1B_2}|\Phi\rangle_{B_1A_2}$, forced by antisymmetry, carries it.

The on-site cost rises: each $A_j$ is maximally mixed, $S_{p,j}=\log_2d>1$, so the free part exceeds the mean-field $2$ by $2(\log_2d-1)$. But the leg correlation $T_p=2\log_2d-S_p(\Psi_T)$ gains more (Table 6).

Its symmetry is $U\otimes U$ on one rung against $\bar U\otimes\bar U$ on the other. The two rungs form a single $U(d)$-invariant unit, a bond *between rungs*, where mean field puts a singlet *within* each rung. Statement 3 turns it into a preparation of $\alpha_d^{\otimes2}$: apply independent uniformly random $U_1\otimes U_1\otimes U_2\otimes U_2$.

For the explainer: "copies are sites", and the cheap preparation correlates the sites with each other along each leg, which the cost does not charge. (Alice's two sites are in an isotropic state with overlap $(d-1)/(2d)$ with the maximally entangled vector: entangled for $d\ge4$, separable at $d=3$, where the overlap is exactly $1/d$.)

## Tables {#sec-tables}

Generated by `src/mc-renyi/make_tables.py` from the data files; reproduced verbatim from `runs/mc-renyi/tables.md`.

### Table 1. Thresholds and exact values per d (two copies)

| d | k = dim V | ζ$_2$ (exact optimum of the corrected programme) | −log$_2$ ζ$_2$ | m$_2$(∞) = log$_2$(2d/(d−1)) | b$_2$ at p = ∞ | p_s (trial's local-stability crossing; numerical) | p_T (trial cost = 2) | first grid p with a binding witness | p_G (Grudka et al. sufficient) |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 3 | 1/4 | 2.0000 | 1.5850 | 0.2075 | 3.0000 | 4.782311 | 4.8073 | 4.8188 |
| 4 | 6 | 9/34 | 1.9175 | 1.4150 | 0.2925 | 2.0000 | 3.397945 | 3.4229 | 3.4190 |
| 5 | 10 | 2/7 | 1.8074 | 1.3219 | 0.3390 | 1.7147 | 2.934649 | 2.9596 | 2.9495 |
| 6 | 15 | 65/212 | 1.7056 | 1.2630 | 0.3685 | 1.5886 | 2.702437 | 2.7274 | 2.7138 |
| 7 | 21 | 27/83 | 1.6202 | 1.2224 | 0.3888 | 1.5211 | 2.562872 | 2.5629 | 2.5720 |
| 8 | 28 | 14/41 | 1.5502 | 1.1926 | 0.4037 | 1.4807 | 2.469705 | 2.4947 | 2.4772 |

Sources: `ppt_lp.json` (ζ$_2$, exact rationals, dual and primal certificates checked by `check_certificate.py`), `twocopy_d<d>.json` (p_T, the grid), `trial_branch.json` (p_s, numerical). m$_2$(∞) and b$_2$(∞) are the closed forms of Statement 6.

### Table 2. The binding b$_2$ = 1 − m$_2$/2 as a rigorous interval (bits per site)

| d | p = 0.5 | p = 1.0 | p = 2.0 | p = 3.0 | p = 4.0 | p = 5.0 | p = 6.0 | p = inf |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | [0.0108, 0.0519] | [0.0493, 0.0831] | ≈0.2075 (exact formula) |
| 4 | [0.0000, 0.0413] | [0.0000, 0.0413] | [0.0000, 0.0413] | [0.0000, 0.1669] | [0.0571, 0.2088] | [0.1156, 0.2297] | [0.1509, 0.2423] | ≈0.2925 (exact formula) |
| 5 | [0.0000, 0.0964] | [0.0000, 0.0964] | [0.0000, 0.0964] | [0.0106, 0.2177] | [0.1188, 0.2582] | [0.1737, 0.2784] | [0.2068, 0.2905] | ≈0.3390 (exact formula) |
| 6 | [0.0000, 0.1473] | [0.0000, 0.1473] | [0.0000, 0.1473] | [0.0535, 0.2579] | [0.1579, 0.2948] | [0.2106, 0.3132] | [0.2421, 0.3243] | ≈0.3685 (exact formula) |
| 7 | [0.0000, 0.1900] | [0.0000, 0.1900] | [0.0000, 0.1900] | [0.0835, 0.2894] | [0.1850, 0.3226] | [0.2360, 0.3391] | [0.2665, 0.3491] | ≈0.3888 (exact formula) |
| 8 | [0.0000, 0.2250] | [0.0000, 0.2250] | [0.0000, 0.2250] | [0.1057, 0.3143] | [0.2049, 0.3441] | [0.2545, 0.3590] | [0.2844, 0.3680] | ≈0.4037 (exact formula) |

Lower end: 1 − (closed-form cost of an explicit vector)/2, the product or the trial vector. Upper end: 1 − (proved lower bound on m$_2$)/2. Ends are rounded outward (lower down, upper up). “Exact” rows: m$_2$ is known exactly (p = ∞, Statement 6; d = 3, p ≤ 4, Statement 8); there the value is rounded to nearest. No search result enters this table. Source: `twocopy_d<d>.json`, fields `b2_lo`, `b2_hi`, `exact`.

### Table 3. The search against the two candidates (two copies, all grid points)

| d | grid points | starts per point | max \| best found − witness \| | most negative (best found − witness) | max \| product-start value − 2 \| | overlaps of the best vector with the nearest product | 1/k |
|---|---|---|---|---|---|---|---|
| 3 | 50 | 17 | 2.2e-14 | -2.2e-14 | 0.0e+00 | 0.3333, 1.0 | 0.3333 |
| 4 | 50 | 17 | 5.8e-14 | -5.8e-14 | 0.0e+00 | 0.1667, 1.0 | 0.1667 |
| 5 | 50 | 17 | 4.8e-14 | -4.8e-14 | 0.0e+00 | 0.1, 1.0 | 0.1000 |
| 6 | 50 | 17 | 9.1e-14 | -9.1e-14 | 0.0e+00 | 0.0667, 1.0 | 0.0667 |
| 7 | 50 | 12 | 1.1e-13 | -1.1e-13 | 0.0e+00 | 0.0476, 1.0 | 0.0476 |
| 8 | 50 | 12 | 8.6e-14 | -8.6e-14 | 0.0e+00 | 0.0357, 1.0 | 0.0357 |

Witness: min(2, S_p(Ψ_T)) from the closed forms. Source: `twocopy_d<d>.json`, field `search_minus_upper` (numerical). The most negative residual is of the size of rounding in the eigenvalues: the search found no vector cheaper than both candidates beyond rounding.

### Table 4. Stability of the product point (Statement 9): exact formula against numbers

| d | finite p > 1 checked | max relative error, least normal Hessian eigenvalue vs p/((p−1) ln 2) | max \|finite difference − formula\| (p ≥ 2) | least cost increase over 8 random kicks of size 10⁻², transverse to the orbit |
|---|---|---|---|---|
| 3 | 45 | 6.6e-16 | 4.3e-06 | 8.65e-05 |
| 4 | 45 | 6.6e-16 | 4.3e-06 | 1.07e-04 |
| 5 | 45 | 6.6e-16 | 4.3e-06 | 1.32e-04 |
| 6 | 45 | 6.6e-16 | 4.3e-06 | 1.42e-04 |
| 7 | 45 | 6.6e-16 | 4.3e-06 | 1.49e-04 |
| 8 | 45 | 6.6e-16 | 4.3e-06 | 1.55e-04 |

Source: `twocopy_d<d>.json`, fields `hess_min_normal`, `hess_min_normal_closed`, `hess_fd_along_min`, `min_increase_random_1e-2` (numerical; the exact statement is Statement 9). The finite-difference column uses step 10⁻³ along the least eigenvector, so its error is of order the step squared.

### Table 5. Three copies

| d | p | m$_3$: proved lower end | m$_3$: witness min(3, S_p(Ψ_T) + 1) | best found (numerical) | b$_3$ interval | b$_2$ of the candidate, 1 − min(2, S_p(Ψ_T))/2 | random starts reaching the best | perturbed pair-plus-single starts reaching the best |
|---|---|---|---|---|---|---|---|---|
| 3 | 2.0 | 3.0000 | 3.000000 | 3.000000 | 0 (exact) | 0.0000 | 48/48 | 24/24 |
| 3 | 3.5 | 2.1000 | 3.000000 | 3.000000 | [0.0000, 0.3000] | 0.0000 | 48/48 | 0/24 |
| 3 | 4.0 | 2.0000 | 3.000000 | 3.000000 | [0.0000, 0.3334] | 0.0000 | 48/48 | 0/24 |
| 3 | 5.0 | 1.8750 | 2.978396 | 2.978396 | [0.0072, 0.3750] | 0.0108 | 25/48 | 24/24 |
| 3 | 6.0 | 1.8000 | 2.901392 | 2.901392 | [0.0328, 0.4000] | 0.0493 | 31/48 | 24/24 |
| 3 | inf | 1.5000 | 2.584963 | 2.584963 | [0.1383, 0.5000] | 0.2075 | 48/48 | 24/24 |
| 4 | 2.0 | 2.7951 | 3.000000 | 3.000000 | [0.0000, 0.0683] | 0.0000 | 48/48 | 24/24 |
| 4 | 3.5 | 1.9566 | 2.977108 | 2.977108 | [0.0076, 0.3478] | 0.0114 | 6/48 | 24/24 |
| 4 | 4.0 | 1.8634 | 2.885618 | 2.885618 | [0.0381, 0.3789] | 0.0572 | 19/48 | 24/24 |
| 4 | 5.0 | 1.7469 | 2.768705 | 2.768705 | [0.0770, 0.4177] | 0.1156 | 45/48 | 24/24 |
| 4 | 6.0 | 1.6771 | 2.698037 | 2.698037 | [0.1006, 0.4410] | 0.1510 | 48/48 | 24/24 |
| 4 | inf | 1.3975 | 2.415037 | 2.415037 | [0.1949, 0.5342] | 0.2925 | 48/48 | 24/24 |
| 5 | 2.0 | 2.5448 | 3.000000 | 3.000000 | [0.0000, 0.1518] | 0.0000 | 24/24 | 0/12 |
| 5 | 3.5 | 1.7813 | 2.849855 | 2.849855 | [0.0500, 0.4063] | 0.0751 | 19/24 | 12/12 |
| 5 | 4.0 | 1.6965 | 2.762395 | 2.762395 | [0.0792, 0.4345] | 0.1188 | 23/24 | 12/12 |
| 5 | 5.0 | 1.5905 | 2.652402 | 2.652402 | [0.1158, 0.4699] | 0.1738 | 24/24 | 12/12 |
| 5 | 6.0 | 1.5269 | 2.586313 | 2.586313 | [0.1378, 0.4911] | 0.2068 | 24/24 | 12/12 |
| 5 | inf | 1.2724 | 2.321928 | 2.321928 | [0.2260, 0.5759] | 0.3390 | 24/24 | 12/12 |

Source: `threecopy_d<d>.json`. Lower end: −log$_2$ ζ$_3$ (p ≤ 2) or p/(2(p−1)) · (−log$_2$ ζ$_3$) (proved, weak). Witness and best found are rounded to nearest. “Reaching the best”: final value within 10⁻⁹ of the best found. Largest |best found − witness| over all rows and orders: 5.2e-13 (field `search_minus_upper`).

### Table 6. The binding vector: on-site and leg entropies (trial vector)

| d | p | S_p(A$_1$) = S_p(A$_2$) | S_p(A$_1$A$_2$) | T_p = S_p(A$_1$)+S_p(A$_2$)−S_p(A$_1$A$_2$) | free part − 2 (extra on-site cost) |
|---|---|---|---|---|---|
| 3 | 6.0 | 1.5850 | 1.9014 | 1.2685 | 1.1699 |
| 3 | ∞ | 1.5850 | 1.5850 | 1.5850 | 1.1699 |
| 4 | 6.0 | 2.0000 | 1.6980 | 2.3020 | 2.0000 |
| 4 | ∞ | 2.0000 | 1.4150 | 2.5850 | 2.0000 |
| 6 | 6.0 | 2.5850 | 1.5156 | 3.6543 | 3.1699 |
| 6 | ∞ | 2.5850 | 1.2630 | 3.9069 | 3.1699 |

Computed by this script from the closed-form vector (`core.trial_vector`).

### Table 7. d = 3, exhaustive check on the Schmidt simplex (grid step 1/240)

| p | least cost on the grid | where (weights s$_1$², s$_2$², s$_3$²) | product | centre (trial) |
|---|---|---|---|---|
| 0.5 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 3.058894 |
| 1.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.918296 |
| 2.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.584963 |
| 3.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.292481 |
| 4.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.098485 |
| 4.5 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.031418 |
| 4.75 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.003392 |
| 4.7823 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.000001 |
| 4.8 | 1.998164 | 0.333, 0.333, 0.333 | 2.0000 | 1.998164 |
| 5.0 | 1.978396 | 0.333, 0.333, 0.333 | 2.0000 | 1.978396 |
| 6.0 | 1.901392 | 0.333, 0.333, 0.333 | 2.0000 | 1.901392 |
| inf | 1.584963 | 0.333, 0.333, 0.333 | 2.0000 | 1.584963 |

### Table 8. Negative Rényi total correlation (ladder states with diagonal reduced states)

| example | p | S_p(A$_1$A$_2$) | S_p(A$_1$) | S_p(A$_2$) | T_p |
|---|---|---|---|---|---|
| cross | 2.0 | 2.1699 | 1.0000 | 1.0000 | -0.1699 |
| peak | 0.5 | 0.7074 | 0.3237 | 0.3237 | -0.0600 |
| house, P = (0, 1/3, 1/3, 1/3) | 0.5 | 1.5850 | – | – | 0.3313 |
| house, P = (0, 1/3, 1/3, 1/3) | 1.0 | 1.5850 | – | – | 0.2516 |
| house, P = (0, 1/3, 1/3, 1/3) | 1.5 | 1.5850 | – | – | 0.1778 |
| house, P = (0, 1/3, 1/3, 1/3) | 2.0 | 1.5850 | – | – | 0.1110 |
| house, P = (0, 1/3, 1/3, 1/3) | 3.0 | 1.5850 | – | – | 0.0000 |
| house, P = (0, 1/3, 1/3, 1/3) | 4.0 | 1.5850 | – | – | -0.0834 |
| house, P = (0, 1/3, 1/3, 1/3) | 6.0 | 1.5850 | – | – | -0.1900 |
| house, P = (0, 1/3, 1/3, 1/3) | 10.0 | 1.5850 | – | – | -0.2854 |
| house, P = (0, 1/3, 1/3, 1/3) | inf | 1.5850 | – | – | -0.4150 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 9.0e-04 | 0.1 | – | – | – | -1.02e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 7.5e-04 | 0.25 | – | – | – | -1.74e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 5.0e-04 | 0.5 | – | – | – | -1.47e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 2.5e-04 | 0.75 | – | – | – | -5.16e-05 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 1.0e-04 | 0.9 | – | – | – | -9.48e-06 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 1.0e-05 | 0.99 | – | – | – | -1.01e-07 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-05 | 1.01 | – | – | – | -1.03e-07 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-04 | 1.1 | – | – | – | -1.08e-05 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -5.0e-04 | 1.5 | – | – | – | -3.17e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 2.0 | – | – | – | -1.36e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 3.0 | – | – | – | -2.52e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 6.0 | – | – | – | -3.39e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 20.0 | – | – | – | -3.10e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | inf | – | – | – | -2.95e-03 |

The house example's T_p vanishes at p = 3.000000 (exactly 3, Statement 2). Source: `tsign.json`.

### Table 9. At p = ∞ the product point is not a local minimum

| d | t | S_∞ of (e$_{01}$⊗e$_{01}$ + t e$_{02}$⊗e$_{02}$ + t e$_{12}$⊗e$_{12}$)/√(1+2t²) |
|---|---|---|
| 3 | 0.1 | 1.97251946111252 |
| 3 | 0.03 | 1.99741478172873 |
| 3 | 0.01 | 1.99971160518827 |
| 3 | 0.001 | 1.99999711462435 |
| 4 | 0.1 | 1.97251946111252 |
| 4 | 0.03 | 1.99741478172873 |
| 4 | 0.01 | 1.99971160518827 |
| 4 | 0.001 | 1.99999711462434 |
| 8 | 0.1 | 1.97251946111252 |
| 8 | 0.03 | 1.99741478172873 |
| 8 | 0.01 | 1.99971160518827 |
| 8 | 0.001 | 1.99999711462435 |

Source: `twocopy_d<d>.json`, field `pinf_instability` (closed-form vectors, floating-point evaluation).

## Data for the explainer {#sec-data}

All files are in `runs/mc-renyi/`; their fields are described in `runs/mc-renyi/README.md`.

| file | contents |
|---|---|
| `twocopy_d<d>.json` ($d=3,\dots,8$) | the $p$-grid with floating-point evaluations of proved lower and upper bounds (`exact` marks rows known exactly); the search value in its own field; the trial value, the two branches, the overlaps, the Hessian fields; the $p=\infty$ instability family; the best vectors at $p=2,4,6,\infty$ (flat lists, reshaped row-major to $k\times k$) |
| `trial_branch.json` | $p_s$ |
| `threecopy_d3/4/5.json` | the three-copy runs |
| `ppt_lp.json` | the dual and primal certificates |
| `d3_simplex.json` | the $d=3$ scan |
| `tsign.json` | the examples with $T_p<0$ |
| `tables.md` | the tables above, generated by `src/mc-renyi/make_tables.py` |

**Built** (`src/mc-renyi/`):

- `core.py`: the objects, closed forms, the numerically stable Rényi entropy (expm1/log1p near $p=1$, max-normalised power sums at large $p$), the equal-expectation decomposition, refusals.
- `search.py`: L-BFGS on $V^{\otimes n}$ with the analytic gradient, stable in $p$.
- `bounds.py`: the $p=\infty$ value, the qutrit fourth moment, the corrected programme, its rational dual and primal.
- `check_certificate.py`: the independent exact checker of duals, primals and the table.
- `hessian.py`: the exact second variation at $\Psi_0$, orbit tangents, the projected Hessian at $\Psi_T$.
- `qutrit_moment.py`: the symbolic fourth-moment identity.
- `run_*.py`: one per data file. `make_tables.py`: the tables.

**Tests.** `test/mc-renyi/test_mc_renyi.py`, run under `bin/light`, covers:

- the closed forms: the one-copy value, pairing and range, the trial spectrum and Werner–Holevo eq. (11), additivity on products, the $p=\infty$ bound;
- irreducibility;
- refusals and dimension checks at the entry points;
- the analytic products at $p=1\pm2^{-52}$ and $p$ up to $10^6$, and the gradient near $p=1$;
- the equal-expectation decomposition;
- the $K^\dagger K$ identity and the corrected rows;
- the dual and primal certificates and the worked $d=3$ case;
- the fourth moment;
- the quadratic-form spectrum ($\{0,1\}$ at $d=3$, $\{0,1,2\}$ at $d=4$), the $p=\infty$ family, the orbit dimensions;
- which site is single in the three-copy start;
- the delivered JSON: every interval is consistent, and the qutrit two-copy rows through $p=4$, including $p=0.75$, have binding exactly zero. The exact two-copy rows at $p=\infty$ have positive binding.

**Domain.** Integer $d\ge2$ ($d\ge3$ for the bounds and the Hessian), $n\ge1$ with $d^{2n}\le2^{22}$, $p\in(0,\infty]$. The numerical search discards Schmidt probabilities at or below $10^{-13}$ of the largest. Reported search costs and residuals use this convention. For $p<1$ even a small discarded probability can affect the entropy appreciably. Finite-order tests include $1\pm2^{-52}$ and extend to $10^6$; near the floating-point maximum a finite-order evaluation can overflow. The packed real input of `objective` must be a nonzero vector of length $2k^n$, supplied by the caller.

## Is this the natural form?

The laboratory's whole two-copy story is a contest between two explicit vectors, the rung-singlet product and the leg-pair vector $\Psi_T$. The natural statement would be the conjecture $m_2(p,d)=\min\{2,S_p(\Psi_T)\}$ for all $p$ and $d$. What is proved of it:

- $p=\infty$ (Statement 6);
- $d=3$, $p\le4$ (Statement 8(iv));
- $d=3$, $p\le2$, at every number of copies (Statement 8(iii)).

The two-candidate identity remains unproved here at $d=3$ for all finite $p>4$, and at $d\ge4$ for all finite $p$. The trial proves strict binding for $p>p_T$ even where its global optimality is open. The qutrit fourth moment suggests the natural tool: a moment $\operatorname{Tr}\sigma^k$ with $k$ an integer is a polynomial, and on a two-parameter family it can be computed exactly. The obstacle at $d\ge4$ is the reduction to few parameters, which at $d=3$ came from $\Lambda^2U$ filling $U(3)$.

The stability result has the natural form already. It is a block-diagonal count, independent of $d$, and it says the mean-field point is protected by the antisymmetry of each rung: no first-order change inside the occupied $2\times2$ block is possible. The $p=\infty$ exception is equally natural: there only the largest shift counts, and antisymmetry does not control it. In the language of the brief, the laboratory exhibits mean field failing by a first-order transition between "intra-rung" and "inter-rung" bonding, never by a soft mode at finite order.

## Unresolved / failed

- **Open:**
  - $m_2(p,d)=2$ for $p\le p_T(d)$ when $d\ge4$; even $p=2$ is open here, since the corrected programme gives $-\log_2\zeta_2<2$ for every $d\ge4$;
  - for $d=3$, $4<p<p_T(3)$.
  An unrefereed external claim (Wang) would settle $p\le2$. Everything else rests on numerical evidence (Tables 3, 7).
- **Numerical only:**
  - $p^*=p_T$ for $d\le8$, and the identity of the winning vector just above $p_T$;
  - the crossing $p_s(d)$, and the apparent $p_s(3)=3$, $p_s(4)=2$;
  - the three-copy comparison at $d=3,4,5$.
- **Corrected in round 2** (see `reviews/mc-renyi-response.md`):
  - the product's stability was claimed at $p=\infty$, where it fails;
  - an exported binding interval was moved by a floating search value; the exported endpoints now evaluate proved formulas independently of the search;
  - the house group was described as reducible;
  - the two-copy value at $p=\infty$ was claimed as new; it is known;
  - the free part for $p>1$ was left open; it is now proved;
  - the trial Hessian dropped physical zero modes;
  - two of the three-copy starts were the same vector.
- **Not done:**
  - $n\ge4$;
  - certified finite-$p$ lower bounds at $d\ge4$ beyond monotonicity and Hölder;
  - a referee's check of the two Wang manuscripts.
- **The brief's leads.**
  - "$p=\infty$: a largest singular value problem, exactly" is true only after a reduction. For a fixed vector, $\lambda_{\max}$ is a singular value; its maximum over $W$ is a biquadratic maximisation over product pairs $(\alpha,\beta)$, solved by Cauchy–Schwarz in Statement 6.
  - "For $p=2$, a largest-eigenvalue problem on two copies" is false as stated. The largest eigenvalue of the purity operator on $\operatorname{Sym}^2(W)$ is $1$ for $d\ge4$, from the $\mathbf{1111}\otimes\mathbf{1111}$ sector with eigenvalue $(-1)(-1)$, so the bound is trivial. One needs the separability (or positive partial transpose) constraint, as in Statement 8(ii).
  - "$T\ge0$" holds only at $p=1$ (Statement 2(e)).

## Proposed dictionary entries

- $H_p$, $S_p$: the Rényi entropy of order $p\in(0,\infty]$, in bits. $f_p(\psi)=S_p(\operatorname{Tr}_BP_\psi)$, and $R_p$ is its roof.
- $F_n^{(p)}$, $b_n^{(p)}$, $T_p$: the brief's $F_n$, $b_n$, $T$ with $S_p$ in place of $S$.
- $\alpha_d$: the antisymmetric (Werner) state $P_{\Lambda^2}/k$, $k=d(d-1)/2$.
- $m_n(p,d)$: the least $S_p(A^n)$ on $(\Lambda^2\mathbb C^d)^{\otimes n}$.
- $\Psi_T$: the leg-pair (trial) vector.
- $p_T(d)$: the trial threshold, where $S_p(\Psi_T)=2$.
- $p_s(d)$: the trial's local-stability crossing.
- $p^*(d)$: the binding threshold, the infimum of the strictly binding orders.
- The *corrected programme*: Christandl–Schuch–Winter's linear programme with the $Q$ row of Statement 8.

## References fetched

- `refs/grudka-2009-renyi-counterexamples-0911.2515/`: A. Grudka, M. Horodecki, Ł. Pankowski, "Constructive counterexamples to additivity of minimum output Rényi entropy of quantum channels for all p > 2", J. Phys. A 43, 425304 (2010), arXiv:0911.2515v2. Used: eqs. (5)–(12), Prop. 1, Lemma 1, §III.
- `refs/werner-2002-counterexample-quant-ph-0203003/`: R. F. Werner, A. S. Holevo, "Counterexample to an additivity conjecture for output purity of quantum channels", arXiv:quant-ph/0203003v1. Used: eqs. (6)–(13), the remark on the jump.
- `refs/matsumoto-2003-antisymmetric-quant-ph-0306009/`: K. Matsumoto, F. Yura, "Entanglement cost of antisymmetric states and additivity of capacity of some quantum channels", J. Phys. A 37, L167 (2004), arXiv:quant-ph/0306009v2. The task names it "Yura"; the first author is Matsumoto. Used: Lemmas 1–3; Lemma 3 is the all-copy qutrit purity bound.
- `refs/christandl-2009-antisymmetric-0910.4151/`: M. Christandl, N. Schuch, A. Winter, "Entanglement of the antisymmetric state", CMP 311, 397 (2012), arXiv:0910.4151v5. Used: Lemmas 7–9; eq. (15) and Lemmas 17–18, where the printed $Q$ row is half the correct one; Corollaries 3, 10, 11; §V; Theorem 2.
- `refs/zhu-2010-antisymmetric-1002.2511/` (new folder; the copy came from the round-1 review): H. Zhu, L. Chen, M. Hayashi, "Additivity and non-additivity of multipartite entanglement measures", arXiv:1002.2511v5. Used: eqs. (64)–(67), (70), Prop. 21.
- `refs/vollbrecht-2001-symmetry-quant-ph-0010095/`: already local. Used: §IV.A, eqs. (38)–(41); eqs. (69)–(71).
- `refs/gour-2016-local-additivity-renyi-1601.00982/`: already local. G. Gour, T. Kemp, "The minimum Rényi entropy output of a quantum channel is locally additive". Used: Theorem 1 and its non-degeneracy hypothesis.
- `refs/wang-2026-antisymmetric-cost-manuscript/` and `refs/wang-2026-qutrit-determinant-manuscript/` (new folders; copies retained by the round-1 reviewer from a tagged GitHub release): X. Wang, December 2026, unrefereed. Read: the abstracts and the statements and hypotheses of Theorem 1 of each. Cited as external claims only; their proofs are not checked here.
- `refs/hayden-2008-pnorm-counterexamples-0807.4753/` and `refs/cubitt-2007-counterexamples-0712.3628/`: read for context (existence of counterexamples for $p>1$ and for $p$ near 0); not used in a proof.
- Not read: Alicki–Fannes (multiplicativity of the Werner–Holevo channel for $1\le p\le2$), cited by Grudka et al.
