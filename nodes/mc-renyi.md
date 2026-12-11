---
id: "mc-renyi"
title: "The laboratory: Rényi costs on the antisymmetric subspace"
status: "draft"
depends: "Brief waves/wave-06.md (notation). [sh-reference]{.node} (the identical-copies picture, for contrast). Vollbrecht–Werner §IV.A, eqs. (38)–(41); Grudka–Horodecki–Pankowski eqs. (5)–(12), Prop. 1, Lemma 1; Werner–Holevo eqs. (6)–(13); Christandl–Schuch–Winter Lemmas 7–9, Corollaries 10–11; Matsumoto–Yura Lemmas 1–3 (all read locally in refs/)."
source: "nodes/mc-renyi.md"
---

Two people want to share many copies of the antisymmetric state of two $d$-level systems, the state that is "one fermion pair in $d$ modes". Each copy costs at least one bit when it is made on its own. Replace the von Neumann entropy by the Rényi entropy of order $p$ and ask whether two copies, made together, cost less than two bits. They do, exactly when $p$ is large enough. The cheap way to make two copies is not to put a singlet on each rung of the two-leg ladder. It puts a maximally entangled pair *along* each leg (Alice's two sites with each other, Bob's two sites with each other) and antisymmetrises each rung. The switch from the first picture to the second is abrupt. For every $d$ the rung-singlet vector stays a strict local minimum at every order $p>1$: no soft mode announces the change. The leg-pair vector takes over at a threshold $p_T(d)$, which lies above $2$ and falls as $d$ grows (Table 1, $d=3,\dots,8$).

What is proved and what is numerical is marked at every statement. In short: Statements 1–7 and 9 are proved here, with Statement 9's local-minimum conclusion a sketch for $1<p<2$. The purity bounds behind Statement 8 are certified in exact arithmetic. The claim that the two-copy minimum is $\min\{2,S_p(\Psi_T)\}$ for every $p$ and $d$ is numerical (Tables 3 and 7). So are the trial spinodal (Statement 10) and the three-copy results.

## The cost, its roof and many copies {#sec-cost}

**Rényi entropy.** For a probability vector $q$ and an order $p\in(0,\infty)$, $p\ne1$,
$$
H_p(q)=\frac{1}{1-p}\log_2\sum_i q_i^p ,
$$
with $H_1$ the Shannon entropy (the limit $p\to1$) and $H_\infty(q)=-\log_2\max_i q_i$ (the limit $p\to\infty$). For a density matrix $\sigma$, $S_p(\sigma)=H_p(\text{eigenvalues of }\sigma)$; this is the *Rényi entropy of order $p$*. Smallest example: one qubit with eigenvalues $(q,1-q)$. Then $S_2=-\log_2(q^2+(1-q)^2)$ is minus the logarithm of the purity, $S_\infty=-\log_2\max(q,1-q)$, and every $S_p$ is 0 at $q\in\{0,1\}$ and 1 at $q=1/2$. Large $p$ looks only at the largest eigenvalue. Small $p$ counts nearly every nonzero eigenvalue equally.

::: {.definition title="The Rényi cost, its roof, and the many-copy quantities"}
In the notation of the brief, for a pure state $\psi$ of $A\otimes B$ put $f_p(\psi)=S_p(\operatorname{Tr}_BP_\psi)$. Its roof is $R_p(\rho)=\min\{\int f_p\,d\mu:\ \int P_\psi\,d\mu=\rho\}$; $R_1=E_F$. On $n$ copies, $F^{(p)}_n(\rho)=R_p(\rho^{\otimes n})$, where the cost of a ladder vector $\Psi$ is $f_p(\Psi)=S_p(A^n)_\Psi$. The binding per site is $b^{(p)}_n(\rho)=R_p(\rho)-F^{(p)}_n(\rho)/n$, and $b^{(p)}=\sup_nb^{(p)}_n$. For a ladder vector put $S_{p,j}(\Psi)=S_p(A_j)_\Psi$ and $T_p(\Psi)=\sum_jS_{p,j}(\Psi)-S_p(A^n)_\Psi$.
:::

::: {.statement title="1. Larger order, smaller entropy"}
For a fixed probability vector $q$, the map $p\mapsto H_p(q)$ is non-increasing and continuous on $(0,\infty]$. Consequently, for any set $\mathcal M$ of pure states, $p\mapsto\min_{\mathcal M}f_p$ is non-increasing.
:::

::: proof
::: {.step #s1-1}
$\varphi(p)=\log_2\sum_{q_i>0}q_i^p$ is convex in $p$ with $\varphi(1)=0$.

::: pf
It is the logarithm of a sum of exponentials $e^{p\ln q_i}$ of linear functions of $p$. Such a function is convex: by Hölder's inequality, $\sum_i a_i^{\theta}b_i^{1-\theta}\le(\sum a_i)^{\theta}(\sum b_i)^{1-\theta}$.
:::
:::

::: {.step .qed}
::: pf
For $p\ne1$, $H_p(q)=-(\varphi(p)-\varphi(1))/(p-1)$ is minus the slope of the chord of $\varphi$ from $1$ to $p$. Chord slopes of a convex function from a fixed point do not decrease as the other end moves right. At $p=1$ the value is the derivative, between the left and right chord slopes. Continuity on $(0,\infty)$ is clear, and $H_p\to H_\infty$ because $\varphi(p)=p\log_2\max q+\log_2(\#\text{maximal entries}+o(1))$. The minimum over $\mathcal M$ of non-increasing functions is non-increasing.
:::
:::
:::

::: {.statement title="2. What survives for p ≠ 1"}
Let $\rho$ be any state of $A\otimes B$ and $p\in(0,\infty]$.

(a) $f_p(\psi\otimes\phi)=f_p(\psi)+f_p(\phi)$ for pure states of two rungs.

(b) *The mean-field value is $nR_p(\rho)$.* The least mean cost over product preparations of $\rho^{\otimes n}$ (every atom a product over sites, labels correlated or not) equals $nR_p(\rho)$. Hence $F_n^{(p)}\le nR_p$, $b^{(p)}_n\ge0$, and mean field is exact at $n$ copies iff $b_n^{(p)}=0$.

(c) *Identity (I)* holds verbatim with $S_{p,j}$ and $T_p$, because it is a definition: $F^{(p)}_n(\rho)=\min_\mu\int[\sum_jS_{p,j}-T_p]\,d\mu$. **But $T_p\ge0$ fails for $p\ne1$:** at $p=\tfrac12$, at $p=2$ and for every $p>3$ there are ladder vectors with $T_p<0$ (item (e), Table 8). The reason is that $S_p$ is not subadditive. So $T_p$ is not a total correlation in the sense of the brief, and the brief's reading "binding is a gain in $T$ beyond the free part" needs the free part to be known separately.

(d) *The free part.* For $p\le1$, every preparation $\mu$ of $\rho^{\otimes n}$ has $\int\sum_jS_{p,j}\,d\mu\ge nR_p(\rho)$, so the brief's argument goes through. For $p>1$ the step "$S_p(A_j)\ge R_p(\tau)$" used the concavity of the entropy, which fails for $S_p$. Whether the free-part minimum can fall below $nR_p(\rho)$ for some $\rho$ and $p>1$ is **open here**. We have neither a proof nor a counterexample. In the laboratory it holds for all $p$ (Statement 4(c)).

(e) *On the house example*, two rungs of $\operatorname{span}\{00,11\}$: put $\Psi=(|01\rangle_{A_1A_2}|01\rangle_{B_1B_2}+|10\rangle|10\rangle+|11\rangle|11\rangle)/\sqrt3$. Each rung is in $\operatorname{span}\{00,11\}$, Alice's reduced state is diagonal with entries $(0,\tfrac13,\tfrac13,\tfrac13)$, so $S_p(A_1A_2)=\log_23$ for every $p$. Her single sites have eigenvalues $(\tfrac13,\tfrac23)$. Hence $T_p=2H_p(\tfrac13,\tfrac23)-\log_23$. This is negative exactly for $p>3$: at $p=3$, $H_3(\tfrac13,\tfrac23)=-\tfrac12\log_2\tfrac{1+8}{27}=\tfrac12\log_23$, so $T_3=0$, and $H_p$ of a non-flat vector is strictly decreasing in $p$. At $p=\infty$, $T_\infty=\log_2\tfrac34$.
:::

::: proof
::: {.step #s2-1}
(a) The reduced state of a product is the tensor product of the reduced states, its eigenvalues are the products of eigenvalues, and $\sum_{ij}(a_ib_j)^p=(\sum a_i^p)(\sum b_j^p)$; for $p=\infty$ the largest product is the product of the largest. Take logarithms.
:::

::: {.step #s2-2}
(b) A product preparation costs at least $nR_p(\rho)$.

::: pf
Let the atoms be $\Psi_x=\psi_{x,1}\otimes\cdots\otimes\psi_{x,n}$ with law $\mu$. By (a) the mean cost is $\sum_j\int f_p(\psi_{x,j})\,d\mu(x)$. The reduced state of $\Psi_x$ on rung $j$ is $P_{\psi_{x,j}}$, and the mean of the rung-$j$ reduced states is the rung-$j$ reduced state of $\rho^{\otimes n}$, which is $\rho$. So the law of $\psi_{x,j}$ is a preparation of $\rho$, and its mean cost is at least $R_p(\rho)$.
:::
:::

::: {.step #s2-3}
(b) The value $nR_p(\rho)$ is attained, by independent optimal preparations of each copy (a preparation with the least mean exists in finite dimension: [sh-reference]{.node}, "What the measurement prepares").
:::

::: {.step #s2-4}
(d) For $0<p\le1$, $S_p$ is concave on density matrices.

::: pf
Let $g(x)=x^p$, concave on $[0,1]$. The diagonal $(\langle e_i|\sigma|e_i\rangle)_i$ in any orthonormal basis is $B\lambda$ with $\lambda$ the eigenvalues and $B_{ij}=|\langle e_i|u_j\rangle|^2$ doubly stochastic. By Jensen on each row and the unit column sums, $\sum_ig((B\lambda)_i)\ge\sum_jg(\lambda_j)$, with equality in the eigenbasis. So $\operatorname{Tr}g(\sigma)=\min_{\text{bases}}\sum_ig(\langle e_i|\sigma|e_i\rangle)$ is a minimum of concave functions, hence concave. Then $\log_2$ (increasing, concave) and the factor $1/(1-p)>0$ keep concavity. For $p=1$ use $g(x)=-x\log x$ the same way.
:::
:::

::: {.step #s2-5}
(d) The free part is at least $nR_p(\rho)$ for $p\le1$.

::: pf
For an atom $\Psi$ with rung-$j$ reduced state $\tau$, decompose $\tau=\sum_kq_kP_{\phi_k}$ (eigenvectors). By ⟨1⟩4, $S_p(A_j)_\Psi=S_p(\sum_kq_k\operatorname{Tr}_BP_{\phi_k})\ge\sum_kq_kf_p(\phi_k)\ge R_p(\tau)$. The rung-$j$ reduced states of the atoms average to $\rho$, and $R_p$ is convex (concatenate preparations), so the mean over atoms of $R_p(\tau_{x,j})$ is at least $R_p(\rho)$. Sum over $j$.
:::
:::

::: {.step .qed}
::: pf
(c) is the definition of $T_p$. (e) is arithmetic with the stated eigenvalues; strict decrease of $H_p$ for a non-flat vector holds because the chord slopes in Statement 1 strictly increase when $\varphi$ is not affine. Table 8 evaluates $T_p$ for the house vector on a grid of $p$, and for two vectors $\sum_{ab}\sqrt{P_{ab}}\,|ab\rangle_{A_1A_2}|ab\rangle_{B_1B_2}$ with $3\times3$ tables $P$ ("cross" at $p=2$, "peak" at $p=\tfrac12$; the tables are in `tsign.json`). For such vectors $T_p=H_p(\text{row sums})+H_p(\text{column sums})-H_p(P)$, and both are negative.
:::
:::
:::

## The symmetry lemma {#sec-symmetry}

::: {.hyp #H1}
$G$ is a compact group of unitaries $g_A\otimes g_B$ on $A\otimes B$ that maps the subspace $V$ onto itself and acts **irreducibly** on it: the only operators on $V$ commuting with every $g|_V$ are multiples of the identity.
:::

::: {.statement title="3. Invariant flat state, roof equals minimum"}
Under [H1]{.usehyp}: (i) the only $G$-invariant state supported in $V$ is $\rho_V=P_V/\dim V$. (ii) For every continuous cost $f$ on the pure states of $V$ with $f(g\psi)=f(\psi)$, $R_f(\rho_V)=\min_{\psi\in V}f(\psi)$, and the Haar orbit of any minimiser is an optimal preparation. (iii) If $G_j$ acts irreducibly on $V_j$ for $j=1,\dots,n$, the product group $G_1\times\cdots\times G_n$ acts irreducibly on $V_1\otimes\cdots\otimes V_n$.
:::

::: proof
::: {.step #s3-1}
(i) An invariant state $\omega$ on $V$ commutes with every $g|_V$, so it is $c\,P_V$, and the trace fixes $c$.
:::

::: {.step #s3-2}
(ii) Lower bound: every preparation of $\rho_V$ lives on pure states of $V$ ([sh-reference]{.node}, "What the measurement prepares": the mean weight outside the support is zero), so its mean cost is at least $\min_Vf$.
:::

::: {.step #s3-3}
(ii) Attainment: let $\psi_0$ minimise $f$ and let $\mu$ be the law of $g\psi_0$ for $g$ Haar-distributed. Its mean $\int gP_{\psi_0}g^\dagger dg$ is invariant, so it equals $\rho_V$ by ⟨1⟩1, and its mean cost is $f(\psi_0)$ by invariance.
:::

::: {.step .qed}
::: pf
(iii) Let $X$ on $V_1\otimes V_2$ commute with every $g_1\otimes1$. Write $X=\sum_{kl}Y_{kl}\otimes|k\rangle\langle l|$ in a basis of $V_2$; then each $Y_{kl}$ commutes with every $g_1$, so $Y_{kl}=z_{kl}1$ and $X=1\otimes Z$. Commuting with $1\otimes g_2$ makes $Z$ a multiple of $1$. Induct on $n$.
:::
:::
:::

**Closest prior statement.** Vollbrecht–Werner, §IV.A, eqs. (38)–(41), prove the general reduction: for $G$-invariant $x$, $\operatorname{co}f(x)=\operatorname{co}\varepsilon(x)$ with $\varepsilon(x)=\inf\{f(s):Ps=x\}$, for any invariant $f$. Statement 3 is the special case in which the twirled image of the pure states of $V$ is the single point $\rho_V$, so that the outer convex hull is trivial. Christandl–Schuch–Winter state the equality for the antisymmetric state and the von Neumann entropy (proof of Lemma 7, bracketed remark).

**On the house example.** For $V=\operatorname{span}\{00,11\}$ the local unitaries preserving $V$ act on it reducibly: the phases $\operatorname{diag}(1,e^{i\phi})\otimes1$ act as $\operatorname{diag}(1,e^{i\phi})$, with two invariant lines. Hypothesis [H1]{.usehyp} fails, and the invariant states form a segment, the diagonal states $\cos^2\!\theta\,|00\rangle\langle00|+\sin^2\!\theta\,|11\rangle\langle11|$. These are separable, so their roof is $0=\min_Vf_p$ (attained at $|00\rangle$). The conclusion of (ii) holds there for a trivial reason.

::: {.statement title="4. The laboratory"}
Let $d\ge3$, $V=\Lambda^2(\mathbb C^d)\subset\mathbb C^d\otimes\mathbb C^d$ (the antisymmetric vectors, $k=\dim V=d(d-1)/2$), $\alpha_d=P_V/k$, and $G=\{U\otimes U\}$.

(a) $G$ acts irreducibly on $V$; hence $U(d)^n$, acting by $U_j\otimes U_j$ on rung $j$, acts irreducibly on $V^{\otimes n}$, and $\alpha_d^{\otimes n}$ is its flat state.

(b) $F^{(p)}_n(\alpha_d)=m_n(p,d):=\min_{\Psi\in V^{\otimes n}}S_p(A^n)_\Psi$, and, by Statement 5, $b^{(p)}_n(\alpha_d)=1-m_n(p,d)/n$.

(c) Every state $\tau$ supported in $V$ has $\lambda_{\max}(\operatorname{Tr}_B\tau)\le\tfrac12$, hence $S_p(\operatorname{Tr}_B\tau)\ge1$ for all $p$. So in the laboratory the free part of every preparation of $\alpha_d^{\otimes n}$ is at least $n=nR_p(\alpha_d)$, for every $p$. Binding is a gain in $T_p$ beyond the extra on-site cost, exactly as in the brief.

(d) Write $\mathcal N_d(\omega)=\operatorname{Tr}_B(E\omega E^\dagger)$ for the channel "embed $\mathbb C^k$ as $V$, discard Bob". Non-additivity of its least output Rényi entropy on $n$ uses is exactly $b^{(p)}_n(\alpha_d)>0$.
:::

::: proof
::: {.step #s4-1}
$\Lambda^2(\mathbb C^d)$ is irreducible under $U\otimes U$.

::: pf
Let $X$ commute with all $\Lambda^2U$. The diagonal unitaries $\operatorname{diag}(e^{i\theta_a})$ multiply $e_{ab}=(|ab\rangle-|ba\rangle)/\sqrt2$ by $e^{i(\theta_a+\theta_b)}$, and distinct pairs $\{a,b\}$ give distinct characters, so $X$ is diagonal in the basis $e_{ab}$. Permutation matrices map $e_{ab}$ to $\pm e_{\pi(a)\pi(b)}$ and act transitively on pairs, so the diagonal entries are equal. A numerical check of the commutant of $V\otimes V$ is in the tests.
:::
:::

::: {.step #s4-2}
(b) Statement 3 with $f_p$, which is invariant because $\operatorname{Tr}_B$ of $(g_A\otimes g_B)P_\psi(g_A\otimes g_B)^\dagger$ is $g_A(\operatorname{Tr}_BP_\psi)g_A^\dagger$.
:::

::: {.step #s4-3}
(c) $\lambda_{\max}$ is convex (a maximum of $\langle v|\cdot|v\rangle$), and every pure state of $V$ has $\lambda_{\max}\le\frac12$ (Statement 5; also Grudka et al., Prop. 1). The rung reduced states of a vector of $V^{\otimes n}$ are supported in $V$. Then $S_p\ge S_\infty\ge1$ by Statement 1.
:::

::: {.step .qed}
::: pf
(d) The outputs of $\mathcal N_d^{\otimes n}$ on pure inputs are exactly Alice's reduced states of the unit vectors of $V^{\otimes n}$, so the least output entropy on $n$ uses is $m_n(p,d)$. Its additivity, $m_n=n\,m_1$, is $b_n^{(p)}=0$ by (b) and Statement 5. For $d=3$, $\mathcal N_3$ is the Werner–Holevo channel (Grudka et al., §I; Werner–Holevo eq. (6)).
:::
:::
:::

## One copy {#sec-one}

::: {.statement title="5. Every antisymmetric vector is a sum of singlets"}
For a unit vector $\psi\in\Lambda^2(\mathbb C^d)$ the eigenvalues of $\operatorname{Tr}_BP_\psi$ come in equal pairs $(\tfrac{t_1}2,\tfrac{t_1}2,\tfrac{t_2}2,\tfrac{t_2}2,\dots)$, $\sum_jt_j=1$, $j\le\lfloor d/2\rfloor$. Hence $f_p(\psi)=1+H_p(t)$, and
$$
1\le f_p(\psi)\le1+\log_2\lfloor d/2\rfloor ,
$$
with the lower end attained exactly on the vectors $u\wedge v$ (one singlet, rank two) and the upper end on the vectors with $\lfloor d/2\rfloor$ equal singlets. For $d=3$ every vector of $V$ is a $u\wedge v$, and $f_p\equiv1$ for every $p$. So $R_p(\alpha_d)=1$ for all $p$ and $d$ (Statement 3).
:::

::: proof
::: {.step #s5-1}
Write $\psi=\sum_{ab}Z_{ab}|ab\rangle$ with $Z^{\mathsf T}=-Z$, so $\operatorname{Tr}_BP_\psi=ZZ^\dagger$. Let $ZZ^\dagger v=\lambda v$, $\lambda>0$, and $Jv=Z\bar v/\sqrt\lambda$.

::: pf
From $Z^{\mathsf T}=-Z$ we get $Z^\dagger=-\bar Z$, so $\overline{ZZ^\dagger}=\bar ZZ^{\mathsf T}=-\bar ZZ=Z^\dagger Z$. Conjugating $ZZ^\dagger v=\lambda v$ gives $Z^\dagger Z\bar v=\lambda\bar v$, hence $ZZ^\dagger(Z\bar v)=Z(Z^\dagger Z\bar v)=\lambda Z\bar v$. Also $\|Z\bar v\|^2=\langle\bar v|Z^\dagger Z|\bar v\rangle=\lambda\|v\|^2$, so $J$ is antiunitary on the $\lambda$-eigenspace.
:::
:::

::: {.step #s5-2}
$Jv\perp v$ and $J^2=-1$.

::: pf
$\langle v|Z\bar v\rangle=\sum_{ab}\bar v_aZ_{ab}\bar v_b=0$ because $Z$ is antisymmetric. $J^2v=Z\overline{Z\bar v}/\lambda=Z\bar Zv/\lambda=-ZZ^\dagger v/\lambda=-v$, using $\bar Z=-Z^\dagger$.
:::
:::

::: {.step .qed}
::: pf
Pick $v$ in the eigenspace; $\{v,Jv\}$ is orthonormal and spans a $J$-invariant plane; its orthogonal complement in the eigenspace is $J$-invariant ($J$ preserves moduli of inner products). By induction the eigenspace has even dimension. Collect the pairs. $H_p(t)\ge0$ with equality iff one $t_j=1$, which is rank two, i.e. $\psi=u\wedge v$ up to normalisation; $H_p(t)\le\log_2(\#t)$ with equality iff flat. For $d=3$ the rank is at most three, hence two.
:::
:::
:::

**Prior work.** Grudka et al., Prop. 1, prove $a_{\max}^2\le\frac12$, i.e. the lower end. The pairing is the normal form of complex antisymmetric matrices; we proved it rather than cite it.

## Two copies {#sec-two}

Write $W=V\otimes V$, $\lambda^*=(d-1)/(2d)$, and $m_2(p)=m_2(p,d)$.

::: {.statement title="6. The two-copy minimum at p = ∞, exactly"}
Every unit vector of $W$ has largest Schmidt probability (across $A_1A_2:B_1B_2$) at most $\lambda^*$, with equality for the trial vector of Statement 7. Hence
$$
m_2(\infty,d)=\log_2\frac{2d}{d-1},\qquad b^{(\infty)}_2(\alpha_d)=\tfrac12\big(1-\log_2\tfrac{d}{d-1}\big).
$$
:::

::: proof
::: {.step #s6-1}
$\max_{\Psi\in W}\lambda_{\max}=\max_{\alpha,\beta}\langle\alpha\otimes\beta|P_W|\alpha\otimes\beta\rangle$ over unit $\alpha\in A_1A_2$, $\beta\in B_1B_2$.

::: pf
$\lambda_{\max}$ is the largest $|\langle\alpha\otimes\beta|\Psi\rangle|^2$ (the largest singular value of Alice's coefficient matrix), and $\max_{\Psi\in W}|\langle\phi|\Psi\rangle|^2=\langle\phi|P_W|\phi\rangle$ (Grudka et al., eq. (9); Cauchy–Schwarz).
:::
:::

::: {.step #s6-2}
With $X,Y$ the $d\times d$ coefficient matrices of $\alpha,\beta$ (rows: site 1, columns: site 2),
$$
\langle\alpha\beta|P_W|\alpha\beta\rangle=\tfrac14\big(1-\operatorname{Tr}XX^\dagger YY^\dagger-\operatorname{Tr}X^\dagger XY^\dagger Y+|\operatorname{Tr}X^\dagger Y|^2\big).
$$

::: pf
$P_W=\frac14(1-F_1)(1-F_2)$ with $F_j$ the swap of $A_j$ and $B_j$. The three swap terms are evaluated by index contraction: $F_1$ gives $\sum(XX^\dagger)_{b_1a_1}(YY^\dagger)_{a_1b_1}$, $F_2$ the same with $X^\dagger X,Y^\dagger Y$, and $F_1F_2$ swaps the whole legs, giving $|\langle\alpha|\beta\rangle|^2$.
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
With $c=|\operatorname{Tr}X^\dagger Y|^2\le1$: the value is at most $\frac14(1+c(1-\frac2d))\le\frac14(2-\frac2d)=\lambda^*$. Equality needs $c=1$ and equality in ⟨1⟩3, i.e. $\beta=\alpha$ up to phase and $X$ proportional to a unitary: $\alpha$ maximally entangled between $A_1$ and $A_2$. For $\alpha=\beta=\Phi=\sum_a|aa\rangle/\sqrt d$ the maximising $\Psi$ is $P_W(\Phi\otimes\Phi)$ normalised, which is the trial vector (Statement 7(i)). Its cost at $p=\infty$ is $-\log_2\lambda^*$, by Statement 7(ii).
:::
:::
:::

**Prior work.** Grudka et al., Lemma 1 and eq. (7), give the inequality in the other direction ($\lambda_{\max}\ge\lambda^*$ for the trial vector), i.e. an upper bound on $m_2(\infty)$. Werner–Holevo, eq. (13), compute the trial value at $d=3$, $p=\infty$ ($\Delta=\log_2\frac43$). The matching lower bound for every $d$, and so the exact $m_2(\infty,d)$, is new as far as the sources read locally go.

::: {.statement title="7. The trial vector"}
Let $\Psi_T=k^{-1/2}\sum_ie_i\otimes\bar e_i$ for an orthonormal basis $(e_i)$ of $V$ (Grudka et al., eq. (5) with $P_{A'B'}=\bar P_{AB}=P_V$). Then:

(i) $\Psi_T\propto(1-F_{A_1B_1})\,|\Phi\rangle_{A_1A_2}|\Phi\rangle_{B_1B_2}$: a maximally entangled pair *along* each leg, antisymmetrised on each rung. Its coefficients are $\Psi_T[a_1b_1a_2b_2]=(\delta_{a_1a_2}\delta_{b_1b_2}-\delta_{a_1b_2}\delta_{b_1a_2})/(2\sqrt k)$.

(ii) Alice's leg has eigenvalues $\lambda^*=\frac{d-1}{2d}$ once and $\frac1{2d(d-1)}$ with multiplicity $d^2-1$, so
$$
S_p(\Psi_T)=\frac1{1-p}\log_2\Big[\Big(\frac{d-1}{2d}\Big)^p+(d^2-1)\big(2d(d-1)\big)^{-p}\Big].
$$
At $d=3$ this is the Werner–Holevo value, eq. (11). $S_2(\Psi_T)>2$ for every $d\ge3$.

(iii) Each single site is maximally mixed, $S_{p,j}(\Psi_T)=\log_2d$, so $T_p(\Psi_T)=2\log_2d-S_p(\Psi_T)$.

(iv) $\Psi_T$ is invariant under $U\otimes U\otimes\bar U\otimes\bar U$ (rung 1 by $U$, rung 2 by $\bar U$), and is, up to phase, the only vector of $W$ with this invariance. Hence it is a critical point of $f_p$ on the unit sphere of $W$, for every $p$.
:::

::: proof
::: {.step #s7-1}
(i) $\sum_ie_i\otimes\bar e_i$ has coefficient matrix $P_V[(a_1b_1),(a_2b_2)]$, since $P_V=\sum_i|e_i\rangle\langle e_i|$ and $P_V$ is real. With $P_V=\frac12(1-F)$ this is the displayed formula. Applying $1-F_{A_1B_1}$ to $\delta_{a_1a_2}\delta_{b_1b_2}$ gives the same tensor.
:::

::: {.step #s7-2}
(ii) As a map from $B_1B_2$ to $A_1A_2$ the coefficient matrix is $(d|\Phi\rangle\langle\Phi|-F)/(2\sqrt k)$, where $F$ is the swap and $F\Phi=\Phi$. Squaring gives $MM^\dagger=((d^2-2d)|\Phi\rangle\langle\Phi|+1)/(4k)$, with eigenvalue $(d-1)^2/(4k)=\lambda^*$ on $\Phi$ and $1/(4k)$ elsewhere. For $p=2$, $\operatorname{Tr}\sigma^2<\frac14$ reduces to $-2d^2+4d<0$.
:::

::: {.step #s7-3}
(iii) The reduced state on $A_1$ is invariant under all $U$ by (iv), hence $1/d$.
:::

::: {.step .qed}
::: pf
(iv) Invariance: $\sum_i(\Lambda^2U)e_i\otimes\overline{(\Lambda^2U)e_i}=\sum_ie_i\otimes\bar e_i$ because $\Lambda^2U$ is unitary. Uniqueness: an invariant vector of $V\otimes\bar V$ is an operator on $V$ commuting with all $\Lambda^2U$, a multiple of $1$ by Statement 4(a). Criticality: the gradient of the invariant function $f_p$ at an invariant point is an invariant vector; in the tangent space (orthogonal to $\Psi_T$ and $i\Psi_T$) the only invariant vector is $0$.
:::
:::
:::

::: {.statement title="8. A threshold in p, and what is proved about it"}
(i) $p\mapsto m_2(p,d)$ is non-increasing and continuous, so $p\mapsto b_2^{(p)}(\alpha_d)$ is non-decreasing. There is a threshold $p^*(d)\in[0,\infty)$ with $b^{(p)}_2=0$ for $p\le p^*$ and $b^{(p)}_2>0$ for $p>p^*$. Further $p^*(d)\le p_T(d)$, the root of $S_p(\Psi_T)=2$, and $2<p_T(d)$.

(ii) **Proved lower bounds.** For every unit $\Psi\in W$: $\lambda_{\max}\le\lambda^*$ (Statement 6), and $\operatorname{Tr}\sigma_{A_1A_2}^2\le\zeta_2(d)$, a rational number (Table 1) given by the Christandl–Schuch–Winter linear programme. Hence
$$
m_2(p)\ge\begin{cases}-\log_2\zeta_2(d), & p\le2,\\[2pt] \max\Big\{\log_2\frac{2d}{d-1},\ \frac{(p-2)\log_2\frac1{\lambda^*}-\log_2\zeta_2(d)}{p-1}\Big\}, & p>2 .\end{cases}
$$
(iii) **$d=3$.** $\zeta_n(3)=2^{-n}$ for every $n$, so $b^{(p)}_n(\alpha_3)=0$ for all $n$ and all $p\le2$. This is a proof that mean field is exact there.

(iv) **$d\ge4$.** $\zeta_2(d)>\frac14$ (Table 1), so the purity bound leaves $p^*(d)$ undecided below $2$. **Numerically**, for $d=3,\dots,8$ the least cost found on every grid point is $\min\{2,S_p(\Psi_T)\}$ to $10^{-12}$ (Table 3), and the first grid point with binding is the first one above $p_T(d)$. So, numerically, $p^*(d)=p_T(d)$.
:::

::: proof
::: {.step #s8-1}
(i) Statement 1 applied to $\mathcal M$ = unit vectors of $W$; continuity because $(p,\Psi)\mapsto H_p$ is jointly continuous on $(0,\infty]\times$ a compact set. The set $\{p: m_2(p)<2\}$ is then an open up-set. $p^*\le p_T$ because $S_p(\Psi_T)<2$ for $p>p_T$. $p_T>2$ by Statement 7(ii) and Statement 1.
:::

::: {.step #s8-2}
(ii) The purity bound.

::: pf
Christandl–Schuch–Winter, Lemmas 7–9: twirling $\Psi\otimes\Psi$ over $U^{\otimes4}$ on each rung (two replicas) leaves a probability vector $p_y$ on strings of the three pieces $\mathbf{1111},\mathbf{22},\mathbf{211}$ of $\Lambda^2\otimes\Lambda^2$ (Young diagrams of four boxes: totally antisymmetric, two rows of two, one row of two over two single boxes). The purity is $\sum_yp_y\prod_jt_{y_j}$ with $t=(-1,\frac12,0)$; an even number of $\mathbf{211}$'s occurs; and the twirled state is separable across the replica cut, hence has a positive partial transpose. That gives linear inequalities $(T^{\otimes n}p)_z\ge0$. We **recomputed** the coefficient table $T$ (rows: the three blocks of the partially transposed space; columns: the three pieces) in two independent ways. First, numerically by joint diagonalisation, for $d=3,\dots,8$. Second, exactly from permutation operators in integer arithmetic, for $d=3,4,5$. Both give: row $\Psi$ $=\frac{2}{d(d-1)}(1,1,-1)$; row $Q$ $=\big(-\frac{4(d+1)}{d(d-2)},\frac2d,\frac4{d(d-2)}\big)$; row $P$ $=1-\Psi-Q$. In the text extraction of CSW eq. (15) the $\tilde Q$ row reads half of ours, and the projector $Q$ as transcribed has trace $(d^2-1)/2$, not $d^2-1$. We did not resolve whether this is an artefact of the extraction. Only our recomputed table is used, and Yura's $d=3$ value is reproduced with it. The programme's value is $\zeta_n(d)$. It is certified by a rational dual vector, checked in exact arithmetic by `check_certificate.py`, which shares no code with the solver.
:::
:::

::: {.step #s8-3}
(ii) For $p\le2$: $S_p\ge S_2=-\log_2\operatorname{Tr}\sigma^2$ (Statement 1). For $p>2$: $\operatorname{Tr}\sigma^p\le\lambda_{\max}^{p-2}\operatorname{Tr}\sigma^2\le(\lambda^*)^{p-2}\zeta_2$; take $\frac{1}{1-p}\log_2$. And $S_p\ge S_\infty$.
:::

::: {.step .qed}
::: pf
(iii) The certificate for $\zeta_n(3)=2^{-n}$ is in `ppt_lp.json` for $n\le3$. For every $n$: on one rung, the swap of Alice's two replicas, compressed to $\Lambda^2\otimes\Lambda^2$, is $\frac12\Pi_{\mathbf{22}}-\Pi_{\mathbf{1111}}$ (CSW, Lemma 7), and at $d=3$ the piece $\mathbf{1111}$ is $\Lambda^4(\mathbb C^3)=0$. So the purity is $\langle\Psi\Psi|\bigotimes_j\tfrac12\Pi^{(j)}_{\mathbf{22}}|\Psi\Psi\rangle\le2^{-n}$. This is Christandl–Schuch–Winter's Corollary 10, which they credit to Yura; Matsumoto–Yura, Lemmas 1–3, prove it for $p=1$. With Statement 1, $m_n(p,3)\ge n$ for $p\le2$. (iv) is the content of Tables 1–3 and 7.
:::
:::
:::

**Prior work and the difference.** Grudka et al. prove non-additivity for this family whenever $\frac{p}{p-1}\log_2\frac{2d}{d-1}<2$, a sufficient condition with threshold $p_G(d)$ (their eq. (12); Table 1). They remark that "it seems that we have additivity for $p\le2$". Werner–Holevo find $p_0=4.7823$ numerically at $d=3$ and observe that the maximiser jumps from a product to $\Psi_T$. Their threshold is never better than $p_T$: since $\operatorname{Tr}\sigma^p>\lambda_{\max}^p$ when $\sigma$ has rank above one, $S_p(\Psi_T)<\frac{p}{p-1}S_\infty(\Psi_T)$, so $p\ge p_G$ forces $S_p(\Psi_T)<2$, and $p_T<p_G$ (Table 1). New here: the exact $m_2(\infty,d)$; the trial threshold $p_T(d)$ as the root of the closed form of Statement 7(ii); the proved purity bounds at finite $d$ and $n=2,3$; and the evidence that $p^*=p_T$ for $d\le8$.

## Local stability: does binding announce itself? {#sec-stability}

This section answers the advisor's addition, the question posed by `mc-fluct`, Statement 3. Is the product of two one-copy minimisers a local minimum of the two-copy cost, and where does it stop being one? Does binding set in where stability is lost, or by a jump? Let $\Psi_0=e_{01}\otimes e_{01}$, so $\sigma_0=\frac14P_S$ with $S=\operatorname{span}\{0,1\}^{\otimes2}$ on Alice's leg. Let $P_K=1-P_S$, let $P^B_K$ be the same on Bob's leg, and let $M_X$ be Alice's coefficient matrix of a tangent vector $X$ ($X\perp\Psi_0,i\Psi_0$).

::: {.statement title="9. The product point is a strict local minimum for every p > 1, with stiffness p/((p−1) ln 2)"}
For $p>1$ and every unit tangent $X$, along $\Psi(\varepsilon)=(\Psi_0+\varepsilon X)/\sqrt{1+\varepsilon^2}$,
$$
S_p(\Psi(\varepsilon))=2+\varepsilon^2\,\frac{p\,\|P_KM_XP_K^B\|_F^2}{(p-1)\ln2}+o(\varepsilon^2).
$$
The quadratic form $X\mapsto2\|P_KM_XP^B_K\|_F^2$ on the real tangent space has eigenvalues exactly $0$, $1$ and $2$. The zero modes, $8(d-2)$ of them, are the tangent space of the orbit of products of minimisers $(u\wedge v)\otimes(u'\wedge v')$. The value 1 is taken on $(L\wedge R)\otimes(L\wedge R)$, and the value 2 on every block containing $\Lambda^2(R)$, where $\mathbb C^d=L\oplus R$ with $L=\operatorname{span}\{0,1\}$. So the least Hessian eigenvalue off the orbit is
$$
\kappa(p)=\frac{p}{(p-1)\ln 2}\quad\text{bits per unit }\varepsilon^2/2,
$$
for every $d\ge3$. It decreases from $+\infty$ at $p\to1^+$ to $1/\ln2$ at $p\to\infty$ and never vanishes. For $p\le1$ every direction off the orbit raises the cost faster than any quadratic (order $\varepsilon^{2p}$, or $\varepsilon^2\log\frac1{\varepsilon^2}$ at $p=1$). **Proved:** the expansion and the spectrum. **Sketch:** that this makes $\Psi_0$ a strict local minimum modulo its orbit. The remainder is not checked to be uniform in $X$ for $1<p<2$ or $p\le1$. The conclusion is confirmed numerically: random kicks of size $10^{-2}$ always raise the cost (Table 4).
:::

::: proof
::: {.step #s9-1}
The in-support block vanishes at first order: $P_S\Delta_1P_S=0$, where $\Delta_1=M_XM_0^\dagger+M_0M_X^\dagger$.

::: pf
$P_SM_XP^B_S$ is the part of $X$ with all four indices in $L$, i.e. its component in $\Lambda^2(L)\otimes\Lambda^2(L)=\mathbb C\Psi_0$, which is zero for a tangent vector. Since $M_0=P_SM_0P^B_S$, $P_S\Delta_1P_S=P_SM_XP_S^BM_0^\dagger+\text{h.c.}=0$.
:::
:::

::: {.step #s9-2}
Eigenvalues to second order.

::: pf
$\sigma(\varepsilon)=\sigma_0+\varepsilon\Delta_1+\varepsilon^2(M_XM_X^\dagger-\sigma_0)+O(\varepsilon^3)$, and $(\Delta_1)_{KK}=0$. The four eigenvalues near $\frac14$ move by $\varepsilon^2\delta_s$, where the $\delta_s$ are the eigenvalues of $(M_XM_X^\dagger-\sigma_0)_{SS}+4(\Delta_1)_{SK}(\Delta_1)_{KS}$. This is second-order perturbation of the degenerate level $\frac14$, coupled through $(\Delta_1)_{SK}$ to the level $0$; the first-order term vanishes by ⟨1⟩1. The new eigenvalues are $\varepsilon^2\mu_k+O(\varepsilon^3)$, with $\mu_k$ the eigenvalues of $P_KM_XP^B_KM_X^\dagger P_K$ (the Schur complement). Since $(\Delta_1)_{SK}=M_0M_X^\dagger P_K$ and $M_0^\dagger M_0=\frac14P^B_S$, $\sum_s\delta_s=-\|P_KM_X\|^2+\|P_KM_XP^B_S\|^2=-\|P_KM_XP^B_K\|^2$.
:::
:::

::: {.step #s9-3}
For $p>1$: $\operatorname{Tr}\sigma^p=4^{1-p}\big(1-p\,\varepsilon^2\|P_KM_XP^B_K\|^2\big)+O(\varepsilon^3)+O(\varepsilon^{2p})$, and $S_p=\frac{1}{1-p}\log_2\operatorname{Tr}\sigma^p$ gives the display.
:::

::: {.step #s9-4}
The spectrum, block by block.

::: pf
Split each rung's $\Lambda^2(\mathbb C^d)=\Lambda^2(L)\oplus(L\wedge R)\oplus\Lambda^2(R)$. A basis vector of a block of $W$ is a sum of four tensor entries of equal modulus. $P_KM_XP^B_K$ keeps the entries in which neither Alice's pair $(a_1,a_2)$ nor Bob's $(b_1,b_2)$ lies in $L\times L$. In $\Lambda^2(L)\otimes(L\wedge R)$ (and its mirror) every entry has one side in $L\times L$, which gives 0. These are the $2\cdot2\cdot2(d-2)$ real directions $u\wedge v\to u\wedge(v+\varepsilon r)$, $r\in R$. In $(L\wedge R)\otimes(L\wedge R)$ exactly two of four entries survive, giving $2\cdot\frac12=1$. If either rung is in $\Lambda^2(R)$, all entries survive, giving 2. Distinct blocks have disjoint index patterns, so the form is diagonal in blocks.
:::
:::

::: {.step .qed}
::: pf
Combine ⟨1⟩3 and ⟨1⟩4. For $p\le1$ the kernel eigenvalues $\varepsilon^2\mu_k$ contribute $\varepsilon^{2p}\sum\mu_k^p$ (or $-\varepsilon^2\sum\mu_k\log_2(\varepsilon^2\mu_k)$) to $\operatorname{Tr}\sigma^p$ (resp. the entropy). This raises $S_p$ more than any $O(\varepsilon^2)$ term whenever some $\mu_k\ne0$, i.e. off the zero modes. The finite-difference and random-kick checks are in Table 4.
:::
:::
:::

::: {.statement title="10. The other branch, and the answer: binding arrives by a jump (numerical)"}
(i) $\Psi_T$ is a critical point for every $p$ (Statement 7(iv)). Its Hessian has $d^2-1$ zero modes (its orbit). Off them, the least eigenvalue is negative at $p=1$ and positive for $p>p_s(d)$, a spinodal with $p_s(d)<p_T(d)$ (Table 1; numerical: finite differences of the analytic gradient, step $10^{-5}$; bisection to $10^{-6}$). The computed $p_s(3)$ and $p_s(4)$ agree with $3$ and $2$ to within $10^{-6}$ (`trial_branch.json`). We have no explanation.

(ii) Answers to the three questions, per $d=3,\dots,8$:
(a) the product point is a local minimum at every $p$ of the grid, with least normal Hessian eigenvalue $\kappa(p)$ (field `hess_min_normal` in `twocopy_d<d>.json`); there is no $p$ where it stops being one.
(b) the least $p$ where the global two-copy minimum falls below 2 is, numerically, $p_T(d)$.
(c) binding sets in by a **jump**. On the window $(p_s,p_T)$ both vectors are local minima and the product is lower. At $p_T$ they exchange order. The best vector's overlap with the nearest product vector drops from $1$ to exactly $1/k$, (field `overlap_best_nearest_product`: the largest $|\langle\phi_1\otimes\phi_2|\Psi\rangle|^2$ over unit $\phi_j\in V$). For $\Psi_T$ this is exact: $|\langle\phi_1\otimes\phi_2|\Psi_T\rangle|^2=|\langle\phi_1|\bar\phi_2\rangle|^2/k\le1/k$, with equality at $\phi_2=\bar\phi_1$, in particular at products of minimisers $\phi_1=u\wedge v$. No intermediate minimiser was found on the refined grid (step $0.025$ within $\pm0.3$ of $p_T$; Table 3). At $d=3$ the exhaustive scan of the Schmidt simplex shows the same corner-to-centre switch (Table 7).
:::

**The sentence for the user, as strong as what is shown.** In this laboratory a local, fluctuation computation around mean field cannot detect binding. The mean-field point never goes soft: its stiffness is $p/((p-1)\ln2)$ at every $d$, which is proved. Binding arrives as a first-order transition to a distant vector, which is numerical. Werner and Holevo saw the jump at $d=3$; Statement 9 proves its local half for every $d$.

## Three copies {#sec-three}

Two constructions bound $m_3$ from above: the product of three minimisers (cost $3$), and $\Psi_T$ on two sites times a minimiser on the third (cost $m_2+1$, so $b_3\ge\frac23b_2$, proved). At $d=3,4$, on a grid of fourteen values of $p$, the best of the starts (four structured; eight random at $d=3$, five at $d=4$) is $\min\{3,m_2+1\}$ (Table 5). The random starts alone reach the same value at every grid point except $d=4$, $p=3.5$, where they stop at $3$ and the structured start gives less. So, numerically, **binding per site does not grow from two to three copies**: $b_3=\frac23b_2<b_2$ wherever $b_2>0$. Grudka et al. (§III) report the same at $p=\infty$, "for even number of copies … a product of bipartite maximally entangled states". Since pairs of pairs give $m_{2k}\le km_2$, $b_{2k}\ge b_2$ and $b^{(p)}\ge b^{(p)}_2$. Whether $b^{(p)}>b^{(p)}_2$ for any $(p,d)$ is open. The proved lower bounds at $n=3$ (from $\zeta_3$) are weak and do not settle $p\le2$ for $d\ge4$.

## What the binding vector looks like {#sec-shape}

Take $d=4$, $p=6$. The best vector found is $\Psi_T$, up to the orbit (overlap $1/k$ with products, Schmidt spectrum as in Statement 7(ii); `best_vectors` in `twocopy_d4.json`). In words: **Alice's two sites share a maximally entangled pair, Bob's two sites share one, and each rung is made antisymmetric**, $\Psi_T\propto(1-F_{A_1B_1})|\Phi\rangle_{A_1A_2}|\Phi\rangle_{B_1B_2}$. The first term carries no entanglement across the legs at all; the crossed term $|\Phi\rangle_{A_1B_2}|\Phi\rangle_{B_1A_2}$, forced by antisymmetry, carries it. The on-site cost rises: each $A_j$ is maximally mixed, $S_{p,j}=\log_2d>1$, so the free part exceeds the mean-field $2$ by $2(\log_2d-1)$. But the leg correlation $T_p=2\log_2d-S_p(\Psi_T)$ gains more (Table 6). Its symmetry is $U\otimes U$ on one rung against $\bar U\otimes\bar U$ on the other: the two rungs form a single $U(d)$-invariant unit, a bond *between rungs*, where mean field puts a singlet *within* each rung. Statement 3 turns it into a preparation of $\alpha_d^{\otimes2}$: apply independent Haar-random $U_1\otimes U_1\otimes U_2\otimes U_2$. For the explainer: "copies are sites", and the cheap preparation entangles the sites with each other along each leg, which the cost does not charge.

## Tables {#sec-tables}

These tables are generated by `src/mc-renyi/make_tables.py` from the data files (copied from `runs/mc-renyi/tables.md`).

### Table 1. Thresholds and exact values per d (two copies)

| d | k = dim V | ζ₂ (proved purity bound) | −log₂ ζ₂ | m₂(∞) = log₂(2d/(d−1)) | b₂ at p = ∞ | p_s (trial becomes a local min) | p_T (trial cost = 2) | first grid p with binding found | p_G (Grudka et al. sufficient) |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 3 | 1/4 | 2.0000 | 1.5850 | 0.2075 | 3.0000 | 4.782311 | 4.8073 | 4.8188 |
| 4 | 6 | 9/34 | 1.9175 | 1.4150 | 0.2925 | 2.0000 | 3.397945 | 3.4229 | 3.4190 |
| 5 | 10 | 2/7 | 1.8074 | 1.3219 | 0.3390 | 1.7147 | 2.934649 | 2.9596 | 2.9495 |
| 6 | 15 | 65/212 | 1.7056 | 1.2630 | 0.3685 | 1.5886 | 2.702437 | 2.7274 | 2.7138 |
| 7 | 21 | 27/83 | 1.6202 | 1.2224 | 0.3888 | 1.5211 | 2.562872 | 2.5629 | 2.5720 |
| 8 | 28 | 14/41 | 1.5502 | 1.1926 | 0.4037 | 1.4807 | 2.469705 | 2.4947 | 2.4772 |

Sources: `ppt_lp.json` (ζ₂, exact rationals, certificates checked by `check_certificate.py`), `twocopy_d<d>.json` (p_T, the grid), `trial_branch.json` (p_s, numerical). m₂(∞) and b₂(∞) are the closed forms of Statement 6.

### Table 2. The binding b₂ = 1 − m₂/2 as an interval [lower, upper] (bits per site)

| d | p = 0.5 | p = 1.0 | p = 2.0 | p = 3.0 | p = 4.0 | p = 5.0 | p = 6.0 | p = inf |
|---|---|---|---|---|---|---|---|---|
| 3 | [0.0000, 0.0000] | [0.0000, 0.0000] | [0.0000, 0.0000] | [0.0000, 0.1038] | [0.0000, 0.1383] | [0.0108, 0.1556] | [0.0493, 0.1660] | [0.2075, 0.2075] |
| 4 | [0.0000, 0.0412] | [0.0000, 0.0412] | [0.0000, 0.0412] | [0.0000, 0.1669] | [0.0572, 0.2087] | [0.1156, 0.2297] | [0.1510, 0.2422] | [0.2925, 0.2925] |
| 5 | [0.0000, 0.0963] | [0.0000, 0.0963] | [0.0000, 0.0963] | [0.0107, 0.2177] | [0.1188, 0.2581] | [0.1738, 0.2784] | [0.2068, 0.2905] | [0.3390, 0.3390] |
| 6 | [0.0000, 0.1472] | [0.0000, 0.1472] | [0.0000, 0.1472] | [0.0535, 0.2579] | [0.1580, 0.2947] | [0.2106, 0.3132] | [0.2422, 0.3242] | [0.3685, 0.3685] |
| 7 | [0.0000, 0.1899] | [0.0000, 0.1899] | [0.0000, 0.1899] | [0.0836, 0.2894] | [0.1851, 0.3225] | [0.2360, 0.3391] | [0.2666, 0.3490] | [0.3888, 0.3888] |
| 8 | [0.0000, 0.2249] | [0.0000, 0.2249] | [0.0000, 0.2249] | [0.1057, 0.3143] | [0.2049, 0.3441] | [0.2546, 0.3590] | [0.2844, 0.3679] | [0.4037, 0.4037] |

Lower end: 1 − (cost of an explicit vector)/2, the product or the trial vector (closed forms; no search found anything lower). Upper end: 1 − (proved lower bound on m₂)/2. Source: `twocopy_d<d>.json`, fields `b2_lo`, `b2_hi`.

### Table 3. The search against the two candidates (two copies, all grid points)

| d | grid points | starts per point | max over grid of (best found − min(2, trial)) | max over grid of (product-start value − 2) | overlaps of the best vector with the nearest product | 1/k |
|---|---|---|---|---|---|---|
| 3 | 50 | 17 | -2.2e-16 | 4.4e-16 | 0.3333, 1.0 | 0.3333 |
| 4 | 50 | 17 | -2.2e-16 | 4.4e-16 | 0.1667, 1.0 | 0.1667 |
| 5 | 50 | 17 | -2.2e-16 | 4.4e-16 | 0.1, 1.0 | 0.1000 |
| 6 | 50 | 17 | -2.2e-16 | 4.4e-16 | 0.0667, 1.0 | 0.0667 |
| 7 | 50 | 12 | 0.0e+00 | 4.4e-16 | 0.0476, 1.0 | 0.0476 |
| 8 | 50 | 12 | 2.2e-16 | 4.4e-16 | 0.0357, 1.0 | 0.0357 |

Source: `twocopy_d<d>.json`. A negative first deviation would mean a vector cheaper than both candidates; none was found.

### Table 4. Stability of the product point (Statement 9): exact formula against numbers

| d | p values checked | max relative error, least normal Hessian eigenvalue vs p/((p−1) ln 2) | max |finite difference − formula| (p ≥ 2) | least cost increase over 8 random normal kicks of size 10⁻² |
|---|---|---|---|---|
| 3 | 45 | 6.6e-16 | 4.3e-06 | 8.21e-06 |
| 4 | 45 | 6.6e-16 | 4.3e-06 | 7.50e-05 |
| 5 | 45 | 6.6e-16 | 4.3e-06 | 1.11e-04 |
| 6 | 45 | 6.6e-16 | 4.3e-06 | 1.29e-04 |
| 7 | 45 | 6.6e-16 | 4.3e-06 | 1.43e-04 |
| 8 | 45 | 6.6e-16 | 4.3e-06 | 1.50e-04 |

### Table 5. Three copies against two (per-site binding)

| d | p | m₃ found | pair ⊗ single = m₂ + 1 | b₃ = 1 − m₃/3 | b₂ = 1 − m₂/2 | best random start |
|---|---|---|---|---|---|---|
| 3 | 2.0 | 3.0000 | 3.0000 | 0.0000 | 0.0000 | 3.0000 |
| 3 | 4.0 | 3.0000 | 3.0000 | 0.0000 | 0.0000 | 3.0000 |
| 3 | 5.0 | 2.9784 | 2.9784 | 0.0072 | 0.0108 | 2.9784 |
| 3 | 6.0 | 2.9014 | 2.9014 | 0.0329 | 0.0493 | 2.9014 |
| 3 | inf | 2.5850 | 2.5850 | 0.1383 | 0.2075 | 2.5850 |
| 4 | 2.0 | 3.0000 | 3.0000 | 0.0000 | 0.0000 | 3.0000 |
| 4 | 4.0 | 2.8856 | 2.8856 | 0.0381 | 0.0572 | 2.8856 |
| 4 | 5.0 | 2.7687 | 2.7687 | 0.0771 | 0.1156 | 2.7687 |
| 4 | 6.0 | 2.6980 | 2.6980 | 0.1007 | 0.1510 | 2.6980 |
| 4 | inf | 2.4150 | 2.4150 | 0.1950 | 0.2925 | 2.4150 |

Source: `threecopy_d<d>.json` (numerical).

### Table 6. The binding vector: on-site and leg entropies (trial vector)

| d | p | S_p(A₁) = S_p(A₂) | S_p(A₁A₂) | T_p = S_p(A₁)+S_p(A₂)−S_p(A₁A₂) | free part − 2 (extra on-site cost) |
|---|---|---|---|---|---|
| 3 | 6.0 | 1.5850 | 1.9014 | 1.2685 | 1.1699 |
| 3 | ∞ | 1.5850 | 1.5850 | 1.5850 | 1.1699 |
| 4 | 6.0 | 2.0000 | 1.6980 | 2.3020 | 2.0000 |
| 4 | ∞ | 2.0000 | 1.4150 | 2.5850 | 2.0000 |
| 6 | 6.0 | 2.5850 | 1.5156 | 3.6543 | 3.1699 |
| 6 | ∞ | 2.5850 | 1.2630 | 3.9069 | 3.1699 |

Computed by this script from the closed-form vector (`core.trial_vector`).

### Table 7. d = 3, exhaustive check on the Schmidt simplex (grid step 1/240)

| p | least cost on the grid | where (weights s₁², s₂², s₃²) | product | centre (trial) |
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

| example | p | S_p(A₁A₂) | S_p(A₁) | S_p(A₂) | T_p |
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

The house example's T_p vanishes at p = 3.000000 (root of a closed form). Source: `tsign.json`.

## Data for the explainer {#sec-data}

All files are in `runs/mc-renyi/`; their fields are described in `runs/mc-renyi/README.md`. `twocopy_d<d>.json` ($d=3,\dots,8$) holds the $p$-grid with lower and upper ends, the trial value, the two branches, the overlaps, the Hessian fields and the best vectors at $p=2,4,6,\infty$ (coefficients in the basis $e_i\otimes e_j$). `trial_branch.json` holds $p_s$, `threecopy_d3.json` and `threecopy_d4.json` the three-copy runs, `ppt_lp.json` the certificates, `d3_simplex.json` the exhaustive $d=3$ scan, `tsign.json` the examples with $T_p<0$, and `tables.md` the tables above, generated by `src/mc-renyi/make_tables.py`.

**Built.** `src/mc-renyi/core.py` (the objects, closed forms, refusals), `search.py` (L-BFGS on $V^{\otimes n}$ with the analytic gradient), `bounds.py` (the $p=\infty$ value, the PPT programme and its rational dual), `check_certificate.py` (independent exact checker, incl. the table from integer permutation operators), `hessian.py` (the exact second variation at $\Psi_0$; finite-difference Hessian at $\Psi_T$), `run_*.py` (one per data file), `make_tables.py`. Tests: `test/mc-renyi/test_mc_renyi.py`, 42 tests in about ten seconds under `bin/light`. They cover the $d=3$ one-copy value, the pairing and range, the trial closed form and Werner–Holevo eq. (11), additivity on products, the $p=\infty$ bound on random vectors, irreducibility, refusals of $d<2$, non-integer $d$, $n<1$, oversize, $p\le0$ or non-numeric, the exact table, the certificates (and a false one rejected), the Hessian structure and its finite-difference check, and a small search reproducing $F_2=2$ at $d=3,p=1$ (Yura).

**Domain.** Integer $d\ge2$ ($d\ge3$ for bounds and Hessian), $n\ge1$ with $d^{2n}\le2^{22}$, $p\in(0,\infty]$. Eigenvalues below $10^{-13}$ of the largest are treated as zero.

## Is this the natural form?

The laboratory's whole two-copy story is a contest between two explicit vectors, the rung-singlet product and the leg-pair vector $\Psi_T$. The natural statement would be the conjecture $m_2(p,d)=\min\{2,S_p(\Psi_T)\}$ for all $p,d$. It is proved at $p=\infty$ (Statement 6), and at $p\le2$ for $d=3$ (Statement 8(iii)). It is open in between, and at $d\ge4$ for $p\le2$. The proof at $p=\infty$ is a two-line Cauchy–Schwarz on the product overlap. A proof for finite $p$ probably needs the same twirl that gives Christandl–Schuch–Winter's programme, applied to $p$ replicas and tightened beyond the positive partial transpose (their programme is not tight at $d\ge4$, $n=2$). The stability result has the natural form already. It is a block-diagonal count, independent of $d$, and it says the mean-field point is protected by the antisymmetry of each rung: no first-order change inside the occupied $2\times2$ block is possible. In the language of the brief, the laboratory exhibits mean field failing by a first-order transition between "intra-rung" and "inter-rung" bonding, never by a soft mode.

## Unresolved / failed

- **Open:** $m_2(p,d)=2$ for $p\le p_T(d)$ when $d\ge4$; even $p=2$ is open (the PPT bound gives $-\log_2\zeta_2<2$). For $d=3$, $2<p<p_T(3)$ is open. All of this is numerical evidence only (Tables 3, 7).
- **Open:** the brief's free-part bound for general $\rho$ at $p>1$ (Statement 2(d)).
- **Not settled:** the factor 2 between our recomputed $\tilde Q$ row and the text extraction of CSW eq. (15). Our table is verified exactly at $d=3,4,5$, and numerically to $10^{-15}$ for $d\le8$.
- **Sketch only:** uniformity of the remainder in Statement 9 for $1<p<2$ and $p\le1$; the local-minimum conclusion there rests on the expansion plus Table 4.
- **Numerical only:** $p^*=p_T$ for $d\le8$; the spinodal $p_s(d)$ and the apparent $p_s(3)=3$, $p_s(4)=2$; three copies at $d=3,4$ (twelve starts at $d=3$, nine at $d=4$; at $d=4$, $p=3.5$ the random starts miss the best value, so the three-copy search is thin).
- **Not done:** three copies at $d\ge5$; $n\ge4$; certified ($p\ne2,\infty$) lower bounds beyond monotonicity and Hölder.
- The lead "$p=\infty$: a largest singular value problem, exactly" is true only after a reduction. For a fixed vector, $\lambda_{\max}$ is a singular value. Its maximum over $W$ is a biquadratic maximisation over product pairs $(\alpha,\beta)$, not one singular value problem. Statement 6 solves it here by Cauchy–Schwarz. The lead "for $p=2$, a largest-eigenvalue problem on two copies" is false as stated. The largest eigenvalue of the purity operator on $\operatorname{Sym}^2(W)$ is $1$ for $d\ge4$, because the $\mathbf{1111}\otimes\mathbf{1111}$ sector has eigenvalue $(-1)(-1)$. The bound is trivial. One needs the separability (or PPT) constraint of Christandl–Schuch–Winter, which is what Statement 8(ii) uses.

## Proposed dictionary entries

- $H_p$, $S_p$: Rényi entropy of order $p\in(0,\infty]$ in bits; $f_p(\psi)=S_p(\operatorname{Tr}_BP_\psi)$, $R_p$ its roof.
- $F_n^{(p)}$, $b_n^{(p)}$, $T_p$: the brief's $F_n$, $b_n$, $T$ with $S_p$ for $S$.
- $\alpha_d$: the antisymmetric (Werner) state $P_{\Lambda^2}/k$, $k=d(d-1)/2$; $m_n(p,d)$: the least $S_p(A^n)$ on $(\Lambda^2\mathbb C^d)^{\otimes n}$.
- $\Psi_T$: the leg-pair (trial) vector; $p_T(d)$, $p_s(d)$, $p^*(d)$: the trial threshold, the trial spinodal and the binding threshold.

## References fetched

- `refs/grudka-2009-renyi-counterexamples-0911.2515/`: A. Grudka, M. Horodecki, Ł. Pankowski, "Constructive counterexamples to additivity of minimum output Rényi entropy of quantum channels for all p > 2", J. Phys. A 43, 425304 (2010), arXiv:0911.2515v2. Used: eqs. (5)–(12), Prop. 1, Lemma 1, §III.
- `refs/werner-2002-counterexample-quant-ph-0203003/`: R. F. Werner, A. S. Holevo, "Counterexample to an additivity conjecture for output purity of quantum channels", arXiv:quant-ph/0203003v1. Used: eqs. (6)–(13), the remark on the jump.
- `refs/matsumoto-2003-antisymmetric-cost-quant-ph-0306009/`: K. Matsumoto, F. Yura, "Entanglement cost of antisymmetric states and additivity of capacity of some quantum channels", J. Phys. A 37, L167 (2004), arXiv:quant-ph/0306009v2. (The task names it "Yura"; the first author is Matsumoto.) Used: Lemmas 1–3, the $d=3$ case.
- `refs/christandl-2009-antisymmetric-0910.4151/`: M. Christandl, N. Schuch, A. Winter, "Entanglement of the antisymmetric state", CMP 311, 397 (2012), arXiv:0910.4151v5. Used: Lemmas 7–9, Corollaries 10–11, Theorem 2.
- `refs/hayden-2008-renyi-counterexamples-0807.4753/`: P. Hayden, A. Winter, "Counterexamples to the maximal p-norm multiplicativity conjecture for all p > 1", CMP 284, 263 (2008), arXiv:0807.4753v1. Read for context: existence by random choice for all $p>1$; not used in a proof.
- `refs/cubitt-2007-counterexamples-0712.3628/`: T. Cubitt, A. Harrow, D. Leung, A. Montanaro, A. Winter, "Counterexamples to additivity of minimum output p-Rényi entropy for p close to 0", CMP 284, 281 (2008), arXiv:0712.3628v3. Read for context: Theorem 1, existence for small $p$; not used in a proof.
- Already local and used: `refs/vollbrecht-2001-symmetry-quant-ph-0010095/` (§IV.A, eqs. (38)–(41)). `refs/terhal-2000-isotropic-quant-ph-0005062/` was not needed.
- Not read: Gour–Friedland (local additivity), named in the `mc-fluct` brief; Alicki–Fannes (multiplicativity of the Werner–Holevo channel for $1\le p\le2$), cited by Grudka et al. Neither is used here.
