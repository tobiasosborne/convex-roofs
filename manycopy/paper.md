---
title: "Many copies as a lattice"
subtitle: "The entanglement of formation of many copies, read as a ladder of labelled sites: mean field, where it fails, how stable it is, a laboratory, two large numbers and infinite volume"
pagetitle: "Copies as a lattice"
pagesearch: "A written account, with proofs, of the entanglement cost of many copies of a quantum state read as a two-leg ladder of labelled sites. It covers when preparing the copies one at a time (mean field) is exact, where it fails, how stable it is, a laboratory of Rényi costs, bosons as a second large number, and infinite volume, with a ledger of what is proved, cited, numerical and open. A long typeset paper in eight sections with four figures; cream paper, light and dark themes. Also: additivity of the entanglement of formation, binding energy."
version: "1.2"
date: "2026-12-11 (wave 6, revised after review round 2)"
---

::: abstract
The least mean entanglement of a pure-state preparation of $n$ copies of a bipartite state $\rho$ is
$E_F(\rho^{\otimes n})$; its rate per copy, the entanglement cost $E_C(\rho)$, is the number of Bell
pairs per copy that preparing many copies needs. Read the copies as the labelled sites of a two-leg
ladder. The price of a pure ladder state is the entropies of Alice's sites minus their *total
correlation*; the on-site part costs exactly $nE_F(\rho)$, attained by product (mean-field)
preparations, so $b=E_F-E_C$ is a binding energy per site and **mean field is exact in the volume
exactly when formation is additive on copies of $\rho$**, a test one summed one-rung plane decides. By the theorems of Hastings and Shor mean field fails strictly for some
states, already on two sites, and few-site marginals cannot see why. At each fixed number of copies
mean field has no downhill quadratic direction for formation; in the Rényi laboratory the product stays a strict local minimum modulo its orbit at every finite
order, while numerics indicate a jump to a different minimiser. Elsewhere a smooth cost goes soft. Bosons give a second large number; in infinite volume $E_C$ is a least entropy density of
one infinite state. Each statement is proved here or cited to its node; conditional, numerical and
open claims are marked.
:::

## Where this account comes from {.unnumbered #sec-origin}

The project's introduction (`overview/introduction/revision.md`) is the author's own account of why
the project exists. Of the large-$N$ tools that this account uses, it says:

> These flashbacks were most intense when I learnt about symplectic geometry (I volunteered to teach this subject as a way to force myself to learn it; the videos are [here](https://youtube.com/playlist?list=PLDfPUNusx1EoVnrQcCRishydtNBYU6A0c)) and again when I learnt about the rigorous theory of mean-field limits [9–11] and fluctuations [12, 13] from Reinhard Werner around 2010–2015.

The bracketed numbers are references of the introduction. Its nine numbered points concern one copy
of a state. This account applies the first three to $n$ copies: a preparation of $\rho^{\otimes n}$ is
a probability measure on its pure states with that mean (point (1)), and $E_F(\rho^{\otimes n})$ is
the least mean cost over them (points (2) and (3)). The bosons of points (6) to (8) return in
@sec-bosons as a second large number. The many-copy questions themselves, the cost as regularised
formation and the additivity of formation and its failure, are older than the project;
@sec-ledger says what is known and what these searches did not find.

## The picture {#sec-picture}

One copy of a bipartite state gave this project a system with no space in it: $N$ bosons in $r$
modes, with $1/N$ in the role of Planck's constant and the pure states as its classical
configurations. That is quantum mechanics of a single site, a field theory in zero space
dimensions plus time. On rereading the whole project the user wrote two remarks:

> "the many copy case feels very suspiciously to me like a quantum field theory lurking in the
> background ... the case of a bipartite state led us to a 0+1 QFT. Many copies feels pretty much
> like a second dimension"
>
> "Hastings counterexample could be interpreted as saying that large-N limit is *not* mean field
> (for certain systems)".

This account makes the first remark into a picture and tests the second. **Copies are sites, not
particles.** One copy is one *rung*, with Alice at one end and Bob at the other. $n$ copies are a
*ladder* of $n$ rungs, $j=1,\dots,n$; Alice holds one leg, Bob the other. A pure state of the
ladder has a price, the entanglement between the two legs. Read Alice's leg site by site and the
price splits into what each site pays alone and what the sites share. That split is the whole
paper.

::: {.hyp #H1}
$\rho$ is a density matrix on finite-dimensional $A\otimes B$, with support $V$ of dimension $r$
and $d=\min(\dim A,\dim B)$. Entropies are in bits, $S(\sigma)=-\sum_i\lambda_i\log_2\lambda_i$ over the
eigenvalues of $\sigma$. For a unit vector $\psi\in A\otimes B$, $s(\psi)=S(\operatorname{Tr}_B|\psi\rangle\langle\psi|)$ is
its entropy of entanglement; a *Bell pair* $(|00\rangle+|11\rangle)/\sqrt2$ has $s=1$. A
*preparation* of a state $\sigma$ is a probability measure $\mu$ on the pure states (rays) with
mean $\int|\psi\rangle\langle\psi|\,d\mu=\sigma$; the *entanglement of formation* $E_F(\sigma)$ is the
least mean of $s$ over preparations of $\sigma$, attained by a finite one ([rf-duality]{.node},
Statement 1): the *convex roof* of $s$. We write $F_n(\rho)=E_F(\rho^{\otimes n})$ and
$$
E_C(\rho)=\lim_{n\to\infty}\frac{F_n(\rho)}n=\inf_{n}\frac{F_n(\rho)}n ,
$$ {#eq-ec}
the entanglement cost of Hayden, Horodecki and Terhal (their Theorem 1, Eq. (7); [in-ecost]{.node}):
the number of Bell pairs per copy that preparing many copies needs.
:::

**Status words.** Each statement names the node that proves it, with its statement number and its
status in `dag.md`: **accepted** means accepted after review by a model of another provider. Every
node cited is accepted except [in-ecost]{.node}, a published input (`scratch/manycopy-paper/status.py`
checks this). Preprint claims and numerical observations keep their own labels. Every number computed
here is read from `runs/` by `scratch/manycopy-paper/numbers.py`; numbers from papers are marked cited.

::: {.hyp #H2}
The **house example**. $|0_L\rangle=|00\rangle$, $|1_L\rangle=|11\rangle$, and
$\rho=(I+zZ+xX)/2$ on their span, with $x^2+z^2\le1$ and $Z,X$ acting on the logical letter: the
real two-qubit states on $\operatorname{span}\{|00\rangle,|11\rangle\}$, a disc (real states; their
preparations may use complex vectors). $h_2(t)=-t\log_2t-(1-t)\log_2(1-t)$ and
$$
F(u)=h_2\Bigl(\tfrac{1+\sqrt{1-u^2}}2\Bigr),\qquad E_F(\rho)=F(|x|)
$$ {#eq-house}
([rb-formation]{.node}, Statements 1 and 4; [qb-formation]{.node}, Statement 2; both **accepted**):
the cheapest preparation mixes the two ends of the chord $x=\text{const}$ through the state. The
diameter $\rho_s=(I+sX)/2$, $0\le s\le1$, is the *dial*; its centre $s=0$ is the *fair bit*, Alice
and Bob holding the same uniformly random bit.
:::

### The price of a ladder {#sec-identity}

A pure state of $n$ copies is a unit vector $\Psi\in V^{\otimes n}$, a state of the two-leg ladder
$A^n=A_1\cdots A_n$ against $B^n=B_1\cdots B_n$. Its price is $s(\Psi)=S(A^n)_\Psi$. Write
$\tau_j$ for its state on rung $j$ (its *marginal*: the partial trace over all other rungs), $S_j(\Psi)=S(A_j)_\Psi$ for the entropy of Alice's site $j$, and
$$
T(\Psi)=\sum_{j=1}^nS_j(\Psi)-S(A^n)_\Psi
$$ {#eq-T}
for the *total correlation* among Alice's sites: what reading her sites one at a time counts more
than once.

::: {.theorem #thm-ladder number="1" title="The ladder identity"}
([mc-ladder]{.node}, Statement 1; **accepted**.) Under [H1]{.usehyp}, $T\ge0$, with equality
exactly when Alice's state on $A^n$ is the product of its one-site marginals, and
$$
F_n(\rho)=\min_\mu\int\Bigl[\sum_{j=1}^nS_j-T\Bigr]d\mu ,
$$ {#eq-I}
the minimum over preparations $\mu$ of $\rho^{\otimes n}$.
:::

*Idea of the proof.* $T$ is the relative entropy $D(\gamma\Vert\gamma_1\otimes\cdots\otimes\gamma_n)$ of
Alice's state $\gamma$ to the product of its marginals, $D(\gamma\Vert\kappa)=\operatorname{Tr}\gamma(\log_2\gamma-\log_2\kappa)$,
which is positive unless $\gamma=\kappa$; so $T\ge0$ with the stated equality case.
Every preparation of $\rho^{\otimes n}$ lives on rays of $V^{\otimes n}$, where $s=\sum_jS_j-T$; so
@eq-I is the definition of $F_n$ rewritten.

**On the house example.** Every pure ladder is $\sum_wc_w|w\rangle_A|w\rangle_B$ over binary words
$w$ of length $n$: tracing either leg removes every off-diagonal word. So the weights $|c_w|^2$ are the
Schmidt weights (squared singular values of the coefficient matrix); with letters $W_1,\dots,W_n$ drawn
with these probabilities the price is the Shannon
entropy $H(W_1,\dots,W_n)$, the site entropies are $H(W_j)$, and $T$ is the classical total
correlation of the letters ([mc-ladder]{.node}, Statement 9; **accepted**). Two perfectly
correlated fair letters have $T=1$.

### Mean field costs exactly $nE_F$ {#sec-free}

Drop the interaction: what does the on-site part $\sum_jS_j$, the *free part*, cost on its own? A *product
preparation* is one whose rays are almost surely products $\phi_1\otimes\cdots\otimes\phi_n$ over
the sites; the labels may be correlated, as long as the mean is $\rho^{\otimes n}$. It is the
mean-field ansatz of this problem, and on it $T=0$.

::: {.theorem #thm-free number="2" title="The free part, and mean field"}
([mc-ladder]{.node}, Statements 2 and 3; **accepted**.) Under [H1]{.usehyp},
$$
\min_\mu\int\sum_jS_j\,d\mu=nE_F(\rho),
$$ {#eq-free}
and the least cost of a product preparation is also $nE_F(\rho)$, attained by independent copies of
an optimal one-copy preparation. In particular $F_n(\rho)\le nE_F(\rho)$.
:::

*Idea of the proof.* On every ray $S_j\ge E_F(\tau_j)$, since a pure decomposition of $\tau_j$ has mean
Alice entropy at most $S_j$ by concavity; $\int\tau_j\,d\mu=\rho$, so Jensen's inequality for the convex
roof gives $\int S_j\,d\mu\ge E_F(\rho)$. On a product ray $T=0$ and each site's law of rays prepares
$\rho$. Independent optimal one-copy draws attain $nE_F(\rho)$ in both minima.

**The free minimisers are not all products** ([mc-ladder]{.node}, Statement 2). A preparation
minimises the free part exactly when, almost surely on every rung, all vectors of the support of
$\tau_j$ have the same state on $A_j$ **and** $E_F(\tau_j)=\operatorname{Tr}(W\tau_j)$, with $W$ the plane of
Theorem 7 (the rung pays the one-copy price). Then $T=0$ on Alice's leg, while Bob's sites may be
entangled. Example: $\rho=|0\rangle\langle0|_A\otimes I_B/2$ and $n=2$, with Bob's two qubits in a
random Bell vector.

**On the house example.** A rung state of rank two has the whole logical span as its support, which
contains $|00\rangle$ and $|11\rangle$ with different Alice states. So every rung of a free minimiser
is pure, and the free minimisers are exactly the product preparations whose site laws are optimal
chords ([mc-ladder]{.node}, Statement 9).

### The binding energy {#sec-binding}

Identity @eq-I and Theorem 2 together say: the true cost is the mean-field cost minus what
correlating Alice's sites saves beyond what it costs on the sites. Put
$$
b_n(\rho)=E_F(\rho)-\frac{F_n(\rho)}n,\qquad b(\rho)=E_F(\rho)-E_C(\rho),
$$ {#eq-b}
the **binding energy per site** at block length $n$ and in the limit.

::: {.proposition #prop-binding number="3" title="Binding, and exactness of mean field"}
([mc-ladder]{.node}, Statements 3 and 4; **accepted**.) Under [H1]{.usehyp},
$$
0\le b_n\le b=\lim_{k\to\infty}b_k=\sup_kb_k\le E_F(\rho)\le\log_2d ,
$$
and the total saving $nb_n$ is superadditive, $(m+n)b_{m+n}\ge mb_m+nb_n$, so $b_{km}\ge b_m$ and
$b_n\ge\lfloor n/m\rfloor mb_m/n$ for $n\ge m$. Local unitaries and an added independent product
ancilla change none of $F_n$, $E_F$, $E_C$, $b_n$, $b$. Hence **mean field is
exact at every block length if and only if $b(\rho)=0$, if and only if formation is additive on the
copies of $\rho$**, $E_F(\rho^{\otimes n})=nE_F(\rho)$ for all $n$. With $W$ the one-rung supporting
matrix of Theorem 7 and $K=\sum_j[S_j-\operatorname{Tr}(W\tau_j)]\ge0$, the saving
$g_\mu=nE_F(\rho)-\int s\,d\mu$ of a preparation is
$$
g_\mu=\int(T-K)\,d\mu ,
$$ {#eq-saving}
so a preparation that saves $g>0$ has $\int T\,d\mu>g$.
:::

*Idea of the proof.* Independent optimal preparations of two blocks give $F_{m+n}\le F_m+F_n$, so
$nb_n$ is superadditive; with the floor bound this gives $\lim b_n=\sup b_n=E_F-E_C$ by @eq-ec. For
@eq-saving integrate $s=\sum_jS_j-T$ and use $\int\operatorname{Tr}(W\tau_j)\,d\mu=\operatorname{Tr}(W\rho)=E_F$, and
$K\ge0$ because $S_j\ge E_F(\tau_j)\ge\operatorname{Tr}(W\tau_j)$. So $\int T\ge g$. Equality would force
$K=0$ almost surely; then the law minimises the free part, so $T=0$ almost surely by the equality
cases above, and $g=0$, a contradiction.

So $b$ is the user's question in exact form: is the large-volume limit mean field? It is, for a
given $\rho$, exactly when formation is additive on its copies: a reformulation, not a new
criterion. The advisor's lead that every atom of a
binding preparation has $T>0$ was false: mixing a binding preparation half and half with a product
one retains half the saving and gives positive mass to rays with $T=0$; only the *mean* of $T$ must
exceed the saving.
Nor does large correlation imply binding: with Alice and Bob exchanged, the Bell-basis example above
has $\int T\,d\mu=2$ bits at an optimum with $b_2=0$. By Winter's continuity bounds (Corollary 4;
[mc-ladder]{.node}, Statement 6) $b$ and each $b_n$ are continuous in fixed local dimensions, so $b>0$
on an open set.

**On the house example.** $b_n=b=0$ for every $n$ and every state of the disc, so
$F_n=nF(|x|)$ (Proposition 5 below).

### Sites, not particles {#sec-sites}

Here is the first sign that the labels of the sites matter. Measure the purifying system instead
of preparing the state: give each rung a reference $R_j$ that *purifies* it (a pure state of
$A_jB_jR_j$ with marginal $\rho$ on $A_jB_j$). A *rank-one measurement* has effects that are positive
multiples of ray projections adding up to the identity; its outcome is recorded. Every preparation
of $\rho^{\otimes n}$ is the law of the conditional states of a rank-one measurement on $R_1\cdots R_n$,
and conversely ([fd-ensembles]{.node}, Statements 1–2). So $F_n$ is the least entanglement between the
legs that a measurement of the *third* leg can leave behind; with $J(A^n\mid R^n)$ the largest
decrease of Alice's entropy on learning such an outcome,
$$
F_n(\rho)+J(A^n\mid R^n)=nS(\rho_A)
$$ {#eq-kw}
(Koashi and Winter, Theorem 1, Eqs. (2)–(5); [mc-ladder]{.node}, Statement 8, and [sh-reference]{.node};
both **accepted**). On the house disc $J/n=h_2((1+z)/2)-F(|x|)$.

What if the measurement may not tell the copies apart? On two copies of the fair bit, with
references $R_1R_2$, measure first whether the references are symmetric or antisymmetric under
their swap, keep the answer, and refine as you like.

::: {.proposition #prop-swap number="4" title="Reading the swap sign first costs half a bit"}
([mc-ladder]{.node}, Statement 10; [sh-reference]{.node}, companion Statement 2; both
**accepted**.) For two copies of the fair bit the least price is $0$; among rank-one measurements of
the references that first read the sign of their swap, the least mean price is exactly
$\tfrac12$ bit per block.
:::

*Idea of the proof.* After the sign is read the conditional pair vector has $|c_{01}|=|c_{10}|$, so
the order of two different letters is a fair coin, and different letters have probability
$\tfrac12$. Reading $00,\,11,\,(01\pm10)/\sqrt2$ attains $\tfrac12$.

The sign-first reading has mean on-site sum $1$, mean correlation $\tfrac12$ and price $\tfrac12$
(`runs/mc-ladder/examples.json`): the half bit is the price of forgetting which copy is which. For
reference rank $r\ge2$ and $n\ge3$, a complete rank-one measurement cannot have every effect
individually invariant under every permutation ([sh-reference]{.node}, "Derivation of the
obstruction"; **accepted**); a permutation can still permute its recorded labels. That wave-2 verdict
treated copies as particles. Sites keep their labels; the *law* can be made symmetric by a random
relabelling of the rungs kept with the ray, which preserves the law of $T$ and equalises the mean
$S_j$ ([mc-ladder]{.node}, Statement 7).

### Two rungs with a dial {#sec-dial}

On the house example nothing binds, and the ladder shows why. Take the dial state $\rho_s$ and
its optimal chord vectors $u=(a,c)$ and $v=(c,a)$ in the logical basis, with
$a=\sqrt{(1+\sqrt{1-s^2})/2}$ and $c=s/(2a)$; they have equal weights and inner product $s$. The
product preparation of two rungs has four columns $u\otimes u/2$, $U=u\otimes v/2$,
$V'=v\otimes u/2$, $v\otimes v/2$. Rotate only the middle two:
$$
U_t=\cos t\,U+\sin t\,V',\qquad V_t=-\sin t\,U+\cos t\,V',\qquad 0\le t\le\pi/4 .
$$
The rotation keeps the sum of the column projectors, so the mean stays exactly $\rho_s^{\otimes2}$,
and for $0<s<1$, $t>0$ the rotated columns entangle the two rungs ([mc-ladder]{.node}, "Two rungs
with a dial").

![The two-rung dial at $s=0.6$. Blue circles: the mean on-site entropy above the product value (the on-site excess). Red squares: the mean total correlation $T$ recovered. Their vertical distance is what the rotated preparation pays above mean field; it is never negative on the house disc. Lines join the five sampled angles; data `runs/mc-ladder/examples.json`.](runs/mc-ladder/dial.svg){#fig-dial width=86%}

From $t=0$ to $t=\pi/4$ the mean price rises from the product value $2h_2(1/10)=0.937991$ to
$1.252476$ bits per block while the mean $T$ rises only to $0.216520$ (`runs/mc-ladder/examples.json`,
floating point). Correlation is bought, but the sites pay more for it than it returns (@fig-dial).
That this holds for every preparation is the next statement.

::: {.proposition #prop-house number="5" title="On the house disc the sites pay for every correlation"}
([mc-ladder]{.node}, Statement 9; **accepted**.) Under [H2]{.usehyp}, $F_n=nF(|x|)$ and
$b_n=b=0$ for every $n$; every preparation has $\int T\,d\mu\le\int\sum_jS_j\,d\mu-nF(|x|)$; and a
preparation minimises the free part exactly when it is a product preparation with optimal site laws.
:::

*Proof.* Tracing out Bob on the logical span reads the logical letter and writes it on Alice, a
measurement followed by a preparation. Vidal, Dür and Cirac prove additivity of formation with
every finite companion for such supports (their theorem, Eqs. (11)–(12), and Example 1, the house
disc); so $F_n=nF(|x|)$ by @eq-house, and @eq-saving gives the inequality. The free minimisers were
found in Theorem 2. ∎

## Mean field, and when it is exact {#sec-meanfield}

Mean field is a theorem on a complete graph whenever the energy is a sum of few-site terms: the
ground-state energy per site of a permutation-symmetric Hamiltonian is approached by product
states. Here is that theorem in the form our problem needs, the hypothesis the price breaks, and the
test that decides, state by state, whether mean field is nevertheless exact.

### The theorem that does hold {#sec-cg}

::: {.hyp #H3}
$n\ge k\ge1$ sites, each $\mathbb C^d$. A Hermitian $h$ on $k$ sites, symmetric under permuting its
slots, is placed on every $k$-subset with equal weight: $H_n/n=\binom nk^{-1}\sum_{|J|=k}h_J$. For a
one-site density matrix $\sigma$ put $f(\sigma)=\operatorname{Tr}(h\,\sigma^{\otimes k})$. $e_n(\gamma)$ is the least
energy density of $H_n/n$ over states whose one-site marginals average to $\gamma$.
:::

::: {.proposition #prop-cg number="6" title="Mean field at a prescribed one-site mean"}
([mc-meanfield]{.node}, Statement 1; **accepted**.) Under [H3]{.usehyp}, with
$f_{\rm cvx}(\gamma)=\min\{\int f(\sigma)\,d\nu(\sigma):\int\sigma\,d\nu=\gamma\}$,
$$
0\le f_{\rm cvx}(\gamma)-e_n(\gamma)\le\|h\|_\infty\min\Bigl\{2,\frac{(2+\sqrt2)(d^2-1)k}n\Bigr\},
$$
uniformly in $\gamma$; the error is zero for $k=1$. The comparison class is **mixtures of powers**
$\sigma^{\otimes n}$ with mean $\gamma$, not a single power.
:::

*Idea of the proof.* Symmetrise an optimal state over the sites and purify it to a symmetric vector on
purified sites of dimension $d^2$ (Christandl, König, Mitchison and Renner, Lemma II.5). Measure all
purified sites but one and draw a ray from the last one's conditional state: the law of that ray
has exactly the right mean, and its mixture of powers is within the stated full trace norm (the sum
of singular values) of every $k$-site marginal ([bo-lastparticle]{.node}, Statements 1 and 4;
**accepted**). Tracing out the auxiliary half of each ray leaves a generally mixed one-site state
$\sigma$, keeps the mean and does not increase the norm. Pure physical powers would not do: the pair
marginal of $(I/2)^{\otimes n}$ has antisymmetric weight $\tfrac14$, every pure qubit power zero.

**A single power is not enough**, contrary to the brief's lead: for qubits, $h=-Z\otimes Z$, $\gamma=I/2$, the
fair mixture of the all-zero and all-one strings has energy $-1$, the only power $0$. On the house
example $h=+Z\otimes Z$ at $n=256$ saves $1/255$ against the bound $0.08002063$
(`runs/mc-meanfield/checks.json`). The closest prior result, Raggio and Werner's mean-field theorem at
positive temperature (Theorems II.3–II.4), gives the limit, not this finite error.

**Which hypothesis the price breaks.** In @eq-I the whole block mean is fixed, so every linear
observable of the block has the same expectation under every preparation. The price is linear in
the law $\mu$ but not in the state: it is the entropy *conditioned on the label of the preparation*,
and not even a function of the few-site marginals of the rays (@sec-window).

### The one-rung test {#sec-plane}

One plane under the one-rung price, added over the sites, either lies under the price of every block
ray, or a cheaper preparation exists. Mean field has a potential: the constraint plane for fixing the
rung state. By the duality of
roofs ([rf-duality]{.node}, Statements 3–4, **accepted**), at the full-rank state $\rho$ on its
support $V$ there is a Hermitian $W$ on $V$ with
$$
\langle\phi|W|\phi\rangle\le s(\phi)\ \text{ for every unit }\phi\in V,\qquad \operatorname{Tr}(W\rho)=E_F(\rho):
$$
a plane under the price that touches the roof at $\rho$. Since $s$ is differentiable on rays, $W$ is
unique. Sum it over the rungs: $\mathcal W=\sum_jW^{(j)}$, with $W^{(j)}$ acting as $W$ on rung $j$.

::: {.theorem #thm-plane number="7" title="A single plane decides binding at each block length"}
([mc-ladder]{.node}, Statement 3a; **accepted**; [mc-meanfield]{.node}, Statement 6, and
[mc-fluct]{.node}, Statement 1, cite it.) Under [H1]{.usehyp}, for each $n$,
$$
b_n(\rho)=0\iff \langle\Psi|\mathcal W|\Psi\rangle\le s(\Psi)\iff T(\Psi)\le K(\Psi),
$$
each inequality for every unit $\Psi\in V^{\otimes n}$.
:::

::: proof
::: {.step #p7-s1}
If the summed plane stays under the price, $b_n=0$.

::: pf
Integrate $\langle\Psi|\mathcal W|\Psi\rangle\le s(\Psi)$ against any preparation of $\rho^{\otimes n}$: the left side
averages to $n\operatorname{Tr}(W\rho)=nE_F(\rho)$. With Theorem 2, $F_n=nE_F$.
:::
:::

::: {.step #p7-s2}
If $b_n=0$, the block has a supporting plane $H$ that is also one for the free price $\sum_jS_j$.

::: pf
By [rf-duality]{.node}, Statement 3, some Hermitian $H$ on $V^{\otimes n}$ has $\langle H\rangle_\Psi\le s(\Psi)$
on all rays and $\operatorname{Tr}(H\rho^{\otimes n})=F_n=nE_F(\rho)$. As $s\le\sum_jS_j$ (Theorem 1) and
the roof of $\sum_jS_j$ at $\rho^{\otimes n}$ is $nE_F$ (Theorem 2), $H$ supports the free price.
So does $\mathcal W$: $\operatorname{Tr}(W\tau_j)\le E_F(\tau_j)\le S_j$ on every rung, and
$\operatorname{Tr}(\mathcal W\rho^{\otimes n})=nE_F(\rho)$.
:::
:::

::: {.step .qed}
::: pf
The free price is differentiable on rays (a singular value that opens from zero contributes
$o(|t|)$ to the entropy), so it has a unique supporting plane at the full-rank state
$\rho^{\otimes n}$ ([rf-duality]{.node}, Statement 4): at every atom of a finite optimal preparation
both slacks, $\sum_jS_j-\langle H\rangle$ and $\sum_jS_j-\langle\mathcal W\rangle$, vanish with zero derivative
along the sphere. So $\langle H-\mathcal W\rangle$ has zero value and zero derivative there, $H-\mathcal W$
kills those atoms, and they span $V^{\otimes n}$. Hence $H=\mathcal W$, and $\mathcal W$ lies under $s$. The last equivalence is
$s=\sum_jS_j-T$ rewritten.
:::
:::
:::

**What is old.** Necessity at a fixed state is Pomeransky's product-witness argument (§IV,
Eqs. (39)–(46)); the route through uniqueness is the node's. The pointwise inequality
$s(\Psi)\ge\sum_jE_F(\tau_j)$, *strong superadditivity* on pure states, implies the test; Audenaert and
Braunstein formulate it for two blocks in their Eq. (7), and their Lemma 1 gives an equivalent
inequality for the conjugate function. It fails in general: by Pomeransky (Eqs. (33)–(34), (46)) it
holds universally exactly when additivity does, which §3 refutes. To conclude $b=0$ the test must
pass at every $n$.

**On the house example.** At an interior logical state the tangent to $F(|x|)$ in the $x$ direction
is the plane $W$: it lies under the complex one-copy roof $F(\sqrt{x^2+y^2})$ of the logical plane
([qb-formation]{.node}), and the test passes at every $n$ by Proposition 5; at $x=0$ the zero plane
suffices ([mc-meanfield]{.node}, "On the circle").

### Where binding is known to vanish {#sec-zero}

Each case below is a reason why the sites pay for every correlation.

::: {.proposition #prop-zero number="8" title="Known states without binding"}
([mc-ladder]{.node}, Statement 6, and [mc-meanfield]{.node}, Statement 7; both **accepted**.)
$b=0$, and so $F_n=nE_F$ for all $n$, in each of these cases.

1. Pure states and separable states (mixtures of product vectors), and so the whole ball
   $\|\rho-I/D_0\|_2\le1/\sqrt{D_0(D_0-1)}$ in the Hilbert–Schmidt norm, $D_0=\dim A\dim B>1$, which
   is separable (Gurvits and Barnum, Corollary 3).
2. States whose support has an *entanglement-breaking* partial trace on one leg: tracing out Bob on
   $V$ can be done by a measurement followed by preparing a state of Alice that depends on the
   outcome. Vidal, Dür and Cirac (their theorem, Eqs. (11)–(12), (16)) prove additivity with every
   companion; the house disc is their Example 1.
3. States on the totally antisymmetric subspace of $d-1$ systems of dimension $d\ge3$, one system
   against the rest: $F_n=n\log_2(d-1)$ (Matsumoto and Yura, Theorem 1 and Corollary 2; for $d=3$,
   Yura, Theorem 1).
4. A *channel* maps states by an isometry into an output and an environment, followed by forgetting
   the environment; its least output entropy $S_{\min}$ is the minimum over pure inputs. Take mixtures
   of the input states of least output entropy of a channel whose least output entropy is additive on
   its powers, carried to the image of the isometry: the constant plane $W=S_{\min}I$ passes the test
   of Theorem 7. Matsumoto, Shimono and Winter (Example 5, Eq. (14)) and King (Theorem 1,
   Eq. (6)) give the unital qubit channels.

**Conditional on unrefereed preprints.** For two qubits, Dong, Song, Ye, Adesso and Wang
(arXiv:2611.40180, Theorem 1) claim strong superadditivity against any finite partner, hence $b=0$
for *every* two-qubit state. Our referee checked the proof except for two published inputs, tested
numerically (Hanner's inequality, the Ruskai–Szarek–Werner normal form;
`explore/two-qubit-cost/referee.md`). Fang's independent Bell-diagonal proof (arXiv:2610.00187,
Theorem 7) depends on the tensorization theorem of Dong, Gao, Ou, Yao and Zhou (arXiv:2606.17729,
Theorem 3.14), reconstructed but not checked in full.
:::

In case 2 strong subadditivity with the measurement record pays for the correlation, in case 3 a
purity bound (Matsumoto–Yura, Lemmas 2–3), in case 4 a constant plane ([mc-meanfield]{.node},
Statement 7). An open set of *entangled* states with $b=0$ beyond $2\times2$ is not known to us.

### Two examples that are not settled {#sec-qutrit}

These are the zero-binding mechanisms used here. Where none applies, a numerical search for a saving
is the honest test; on the house disc, by contrast, two copies cost exactly $2F(|x|)$.

::: {.hyp #H4}
Two qutrits: $\Phi$ projects onto $(|00\rangle+|11\rangle+|22\rangle)/\sqrt3$, and
$\rho=f\Phi+(1-f)(I-\Phi)/8$ with $f=8/9$, an *isotropic* state: full rank, one preferred
maximally entangled vector, equal weight on the eight orthogonal directions.
:::

::: {.proposition #prop-qutrit number="9" title="A certified one-copy price, and an open two-copy question"}
([mc-ladder]{.node}, Statement 12; **accepted**.) Under [H4]{.usehyp}, $E_F(\rho)=\log_2 3-\tfrac13$,
so the mean-field price of two copies is $2(\log_2 3-\tfrac13)$, and
$$
2[\log_2 3-S(\rho)]\le F_2(\rho)\le2(\log_23-\tfrac13).
$$
Whether $b_2(\rho)=0$ is **open**.
:::

*Idea of the proof.* The one-copy price is Terhal and Vollbrecht's (their Eq. (24), read off a
figure there); the node supplies an exact certificate. The plane $3\Phi+(\log_23-3)I$ lies under the
price: for Schmidt probabilities $\mu$ it reads $H(\mu)\ge(\sum_i\sqrt{\mu_i})^2+\log_23-3$, proved on
every triple with equality exactly at the uniform triple and the permutations of
$(\tfrac23,\tfrac16,\tfrac16)$. Nine pure pairs with the second spectrum and weight $\frac19$ average to
$\rho$ (checked in exact arithmetic). The lower bound for $F_2$ is concavity of the conditional entropy.

**Numerical.** A search over two-copy preparations on 81, 108 and 6561 atoms (21 runs, seeds 13,
37, 71, 103; gradient tolerance $10^{-8}$, comparison tolerance $10^{-9}$) found nothing below the
product price 2.5032583348 bits per block; the best from a non-product start was 2.5032586079
(`runs/mc-ladder/frames.json`). That proves nothing about the minimum, whose proved lower end is
1.4967416652, or 2.4779088035 *conditional on Fang's preprint* (his Theorem 8 and Proposition 12,
evaluated numerically). On the Bell-diagonal benchmark $(0.90,0.05,0.03,0.02)$ a search (seed 12062026)
found the mean-field price $2h_2(0.8)=1.4438561898$ to $10^{-10}$ (`runs/mc-ladder/examples.json`;
[mc-ladder]{.node}, Statement 11).

## Where mean field fails {#sec-failure}

### What a few sites cannot see {#sec-window}

On eight rungs of the house ladder there are two real pure states that agree on **every** set of
three whole rungs: there both are the product of the mixed logical state $I/2$, so Alice sees three
independent fair bits. On all eight rungs Alice's entropy is four bits in the first state and eight
in the second (@fig-window). An observable of few sites cannot tell them apart; the price can.

![On either eight-rung ladder the three shaded logical rungs are in the state $(I/2)^{\otimes3}$, and so is every other set of three rungs. The upper rail is Alice's. Reading her whole rail distinguishes the two states: four bits of entropy in one, eight in the other, so $T=4$ against $T=0$. Data `runs/mc-meanfield/checks.json`.](runs/mc-meanfield/eight-rung-window.svg){#fig-window width=88%}

::: {.proposition #prop-window number="10" title="Identical small marginals, an extensive difference in T"}
([mc-meanfield]{.node}, Statement 2; **accepted**.) For every odd $m\ge3$ put $n=2^m$ and
$D=2^{(m+1)/2}$. There are two real pure states on the house ladder of $n$ rungs whose reductions to
every set of fewer than $D$ whole rungs agree and are products of $I/2$, with total correlations
$n/2$ and $0$. Any function of all those marginals misses $T/n$ by at least $\tfrac14$ on one of them.
:::

*Idea of the proof.* Index the rungs by $m$-bit words and let $C$ be the Reed–Muller code, the truth
tables of binary polynomials of degree at most $(m-1)/2$: it has $2^{n/2}$ words, equals its own set
of parity checks (words whose binary inner product, the number of common ones modulo two, with every
codeword vanishes), and every nonzero word has at least $D$ ones. The uniform superposition of
$|w\rangle_A|w\rangle_B$ over $w\in C$ has uniform diagonal reductions on fewer than $D$ rungs, by the
distance of $C$ and of its parity checks, and $T=n/2$. Choose $n/2$ rungs on which the codewords
take every value (information positions) and apply the logical Hadamard
$|0_L\rangle\mapsto(|0_L\rangle+|1_L\rangle)/\sqrt2$, $|1_L\rangle\mapsto(|0_L\rangle-|1_L\rangle)/\sqrt2$ on the
**other** rungs: all amplitudes get one modulus, $T=0$, and the small marginals, all equal to the
identity, are unchanged (both codes enumerated in `runs/mc-meanfield/checks.json`).

So no theorem about bounded-order marginals captures $T$. The naive repair reads only random
$k$-site subsets $J$: its truncated cost $\min_\mu\mathbb E_{\mu,J}S(A_J)/k$ has a minimum tending to $E_F$
at fixed $k$ ([mc-meanfield]{.node}, Statement 3). Yet binding needs no large blocks: once
$F_2<2E_F$, independent pairs keep the same saving per site at every even volume (an odd remainder
dilutes it).

### Strict failure, unconditionally {#sec-hastings}

With channels as in Proposition 8, Hastings (Theorem 1, Eqs. (6)–(12)) proved that for some channel
$\Phi$ and its conjugate $\bar\Phi$ the least output entropy of the pair is strictly below the sum of
the two; Shor (Theorem 1, (i)$\Leftrightarrow$(iii)) proved that universal additivity of the least output
entropy is equivalent to that of formation on products of two states. So there are finite bipartite
states $\alpha,\beta$ with
$$
\Delta=E_F(\alpha)+E_F(\beta)-E_F(\alpha\otimes\beta)>0 .
$$
Mean field is a statement about identical copies; a local flag turns two different states into one.

::: {.hyp #H5}
$\alpha,\beta$ are bipartite states padded to common local spaces. $\omega_p$ is the state that
prepares $\alpha$ with probability $p$ and $\beta$ otherwise, Alice keeping an orthogonal flag
$|0\rangle$ or $|1\rangle$ that says which. $\delta(\xi)=2E_F(\xi)-E_F(\xi^{\otimes2})\ge0$.
:::

::: {.theorem #thm-hastings number="11" title="Strict failure of mean field on two sites"}
([mc-meanfield]{.node}, Statement 4, and [mc-ladder]{.node}, Statement 5; both **accepted**.) Under
[H5]{.usehyp}, $E_F(\omega_p)=pE_F(\alpha)+(1-p)E_F(\beta)$ and
$$
2b_2(\omega_p)=p^2\delta(\alpha)+(1-p)^2\delta(\beta)+2p(1-p)\Delta .
$$
For Hastings' and Shor's pair and $p=\tfrac12$, $b(\omega)\ge b_2(\omega)\ge\Delta/4>0$: **mean field
fails strictly, already on two sites**, and $b_n\ge2\lfloor n/2\rfloor b_2/n$ for $n\ge2$ (an unpaired
rung gives the odd bound; $b_1=0$).
:::

*Idea of the proof.* A local flag costs the weighted mean: flagged optimal preparations give
"$\le$"; conversely, in any pure preparation of $\omega_p$ let Alice measure the flag on each atom. The
branches are pure and average to $\alpha$ and $\beta$; Bob's state before the measurement is the mixture
of his branch states, so by concavity the mean price does not increase, and each branch family costs at
least its roof. $\omega_p^{\otimes2}$ is a flagged mixture of $\alpha\otimes\alpha$, $\alpha\otimes\beta$,
$\beta\otimes\alpha$, $\beta\otimes\beta$ with probabilities $p^2,p(1-p),p(1-p),(1-p)^2$, so its formation is their
weighted mean, and the unlike sectors have equal formation (swap both legs). Subtract from
$2E_F(\omega_p)$ and divide by two; with $\delta\ge0$ and $p=\tfrac12$, $b_2\ge\Delta/4$. Proposition 3
gives $b\ge b_2$ and the bound on $b_n$.

**On the house example** flags change nothing: a flagged mixture of two house states costs the
weighted one-copy value per site, and $\Delta=0$ ([mc-ladder]{.node}, Statement 9). This is the flagged
derivation of [sh-reference]{.node} (**accepted**); for $n$ draws,
$b(\omega_p)\ge pb(\alpha)+(1-p)b(\beta)$ ([mc-ladder]{.node}, Statement 5).

**How large, how small** (cited; natural logarithms converted to bits). Fukuda, King and Moser
(Proposition 3) meet Hastings' threshold with fewer than $3.9\cdot10^4$ unitaries or, separately
optimised, matrices below size $7.8\cdot10^{32}$. Savings are at least of order $(\ln q)/q$ at output size $q$ (Brandão and Horodecki, Theorem I;
Aubrun, Szarek and Werner, Theorem 1). Channel comparisons reach output size 183 (Belinschi, Collins and
Nechita, Theorems 1.2, 6.3) and 182 (Leung, Lovitz, Nechita and Wu, Proposition VI.1; preprint); these
are not lower bounds on the size of a binding state.

**A specified state, conditionally.** In September 2026 Shou and Gorshkov gave a channel by formula
whose two identical uses violate additivity at the Bell input (Theorem 1.1, Propositions 4.2–4.3; an
unrefereed preprint whose §3 estimates are not checked here). A Bell-input saving is a channel
quantity, $\Delta$ in Theorem 11 a formation deficit. The offending marginals are the normalised range
projections of the channel's isometry and of its conjugate, by Pomeransky's argument
([mc-meanfield]{.node}, after Statement 4); Proposition 12 turns the saving into binding of one state.

::: {.proposition #prop-sg number="12" title="From a Bell-input gap to binding of one state"}
([mc-meanfield]{.node}, Statement 5; **accepted**; the example **conditional on the Shou–Gorshkov
preprint**.) Let a channel $\Lambda$ from $d$ to $q$ dimensions have every output eigenvalue at least
$\eta/q$, $0<\eta<1$, put $L=\log_2(q/\eta)$ and let $P$ project onto the maximally entangled input
$d^{-1/2}\sum_i|ii\rangle$. If $2S_{\min}(\Lambda)-S(\Lambda^{\otimes2}(P))\ge g>0$, then for any
isometry $J$ realising $\Lambda$ the state $\omega=J(I/d)J^\dagger$ has
$$
b(\omega)\ge b_2(\omega)\ge\frac{g^2}{4Ld^2}.
$$
Conditional on Shou and Gorshkov's theorem, their channel with added noise $\eta=2^{-128}$
($L=160$) gives a state $\omega$ written by formula, on $\mathbb C^q\otimes\mathbb C^{dq}$ with $q=2^{32}$
and $d=3\cdot2^E$, $E=5268390106224805281791998$, with
$$
b_2(\omega)>2^{-10536780212449610563584075}\ \text{bits}.
$$
:::

*Idea of the proof.* $E_F(\omega)$ is the least mean output entropy at mean input $I/d$. Filter each
product of atoms of an optimal one-copy preparation by $I-aP$ and give the missing weight
$(2a-a^2)/d^2$ to the Bell ray, which saves at least $g$. Positivity of relative entropy bounds the
filtered atoms' entropy by a quadratic in $a$ whose coefficient the eigenvalue floor $\eta/q$ keeps
at most $2L/d^2$; $a=g/(2L)$ gives the bound. $\log_2$ of the bound is
$-1.053678\times10^{25}$ (`runs/mc-meanfield/checks.json`, 100-digit arithmetic): a lower bound in
bits, not an estimate of the actual binding. The state is specified by formula, but its array of
entries cannot be stored. On the house disc Theorem 11 and Proposition 12 are empty: $b=0$ there.

**The user's remark at its true strength.** For some states the large-*volume* limit is not mean
field: Theorem 11 is unconditional. In the number $N$ of bosons that carry one block, mean field is
exact for every state ([bo-formation]{.node}, [bo-lastparticle]{.node}; @sec-bosons). The failure
belongs to the volume, already on two sites. No field theory of the volume is claimed.

## Is mean field stable? {#sec-fluct}

The user suggested that "a whole bunch of large-N tooling, e.g. fluctuations, could have bite in
this case". The first tool is the second variation. Write
$$
G_n(\Psi)=s(\Psi)-\langle\Psi|\mathcal W|\Psi\rangle ,\qquad \Psi\in V^{\otimes n}\ \text{a unit vector},
$$ {#eq-G}
the price of a block ray minus the summed plane of Theorem 7; binding at $n$ sites is a ray with
$G_n<0$. A *contact* is a unit $\phi\in V$ where the plane touches, $\langle\phi|W|\phi\rangle=s(\phi)$;
optimal one-copy atoms are contacts. At a product of contacts $G_n$ vanishes with zero derivative in
every direction, entangled ones included: the gradient of the entropy is a sum of one-rung terms (the
logarithm of a tensor product is a sum), each matched to the plane by the contact equations
([mc-fluct]{.node}, Statement 1; **accepted**). Additivity along products alone would not give this,
and for a Rényi price it fails (@sec-soft). So mean field is a *critical point*. Is it a local
minimum; can binding start softly, by a loss of nonnegative curvature (a *soft mode*), or only by a
jump to a distant ray?

### What a small change costs {#sec-second}

Move a block ray along the great circle $\Psi(t)=\Psi\cos t+\Upsilon\sin t$, with $\Upsilon$ a unit vector
orthogonal to $\Psi$. Write $Z,Y$ for their coefficient matrices between the legs, $P,Q$ for the
projections onto the column and row spaces of $Z$, $\nu_i$ for the squared singular values of the
*leakage* $(I-P)Y(I-Q)$ and $\ell=\sum_i\nu_i$ (its squared Frobenius norm): the part of the change that
opens new Schmidt components at first order. Then ([mc-fluct]{.node}, Statement 2; **accepted**)
$$
\begin{aligned}
G_n(\Psi(t))={}&G_n(\Psi)+g_1t+\ell\,t^2\log_2\tfrac1{t^2}\\
&+\Bigl(q_0-\textstyle\sum_i\nu_i\log_2\nu_i\Bigr)t^2+o(t^2),
\end{aligned}
$$
with $g_1$ and the finite coefficient $q_0$ given by divided differences of $-u^2\log_2u^2$ at the
signed singular values (the singular values of $Z$ with both signs). A direction with $\ell>0$ costs
more than any quadratic. The brief's lead that every new Schmidt component costs such a logarithm was
false: the direction $Y=(|0\rangle\langle1|+|1\rangle\langle0|)/\sqrt2$ at $Z=|0\rangle\langle0|$ opens a weight
$t^4/4+O(t^6)$ with no quadratic logarithm (its entropy has a term of order $t^4\log(1/|t|)$). If
$\ell=0$, $q_0$ decides the sign at second order; when $q_0=0$, higher orders can decide.

A contact is *stiff* if the one-rung *slack* $s-\langle W\rangle$ (price minus plane) has strictly
positive second derivative in every direction there, and *square invertible* if its coefficient
matrix is square and invertible on the *active spaces*, the least Alice and Bob subspaces containing
every vector of $V$; the angle between rays is $\arccos|\langle x,y\rangle|$.

::: {.theorem #thm-stable number="13" title="No soft mode for formation"}
([mc-fluct]{.node}, Statements 3 and 3a; **accepted**.) Under [H1]{.usehyp}, fix $n$ and a product
$x=\phi_1\otimes\cdots\otimes\phi_n$ of contacts.

1. On each direction with zero leakage the ordinary half second derivative $q_0$ of $G_n$ at $x$ is
   $\ge0$; directions with $\ell>0$ cost more than any quadratic. Mean field has no downhill
   direction at second order.
2. If every $\phi_j$ is stiff, or every $\phi_j$ is square invertible, there is an explicit angle
   $R_n>0$ with $G_n\ge0$ on every ray within angle $R_n$ of $x$: a cheaper block ray lies a fixed
   angle away. $R_n$ depends on $n$; no bound uniform in $n$ is proved.
:::

*Idea of the proof.* At two sites write a tangent at $a\otimes b$ as $u\otimes b+a\otimes v+z$, with $z$
orthogonal to every one-rung change, and expand $z=\sum_lc_l\,u_l\otimes v_l$ between the rungs. The
mixed entries vanish because the normal derivative is zero at *every* product, and
$$
\begin{aligned}
q_{ab}(u\otimes b+a\otimes v+z)&=q_a(u)+q_b(v)+q_{ab}(z),\\
q_{ab}(z)&\ge\textstyle\sum_lc_l^2\bigl(\bar q_a(u_l)+\bar q_b(v_l)\bigr),
\end{aligned}
$$
with $\bar q(u)=\frac12(q(u)+q(\mathrm iu))$: change one rung, change both. For entropy alone the bound
is Gour and Friedland's Lemma 6 in the phase-averaged form of Ruskai and Yard (Eq. (45)); the summed
plane adds the same terms to both sides. Singular contacts are limits (Gour–Friedland §IV). For $n$
sites, split the block as $(n-1)\,|\,1$: the bound needs only that both factors are critical with
positive semidefinite forms, which the induction supplies. Square invertible contacts give
strictness because equality forces a Hermitian $z$, whose slices cost strictly more at the phase
$\mathrm i$. A third-derivative bound and Taylor's formula give $R_n$; for repeated identical square
invertible contacts this explicit bound falls exponentially in $n$ (`reviews/mc-fluct.md`, round 2),
an inner bound that says nothing about how the true neighbourhood scales.

**What is old, what the node adds.** Gour and Friedland (Theorems 5, 7) proved local additivity of the least
output entropy of channels, the case of a constant plane; Ruskai and Yard (Eq. (45), Theorem 9) gave
the phase-averaged estimate, with a field from an output reference. Added in the node, and not found in
the sources read: any supporting
input plane, strict normal curvature at flat square invertible contacts, explicit radii, and every
fixed $n$ by induction. The two-copy radii are tiny, about $5.4\times10^{-7}$ rad at a house state and
$6.3\times10^{-12}$ to $2.0\times10^{-7}$ rad at six random two-qubit supports (`runs/mc-fluct/checks.json`).

**On the house example** let the state be **mixed**, with $0<c=|x|<1$, and change the logical phase
so that $x=c$. Then the plane is $W=(F(c)-cF'(c))I+F'(c)X$, with $F$ from @eq-house, and the contacts
are the two chord ends. With $k=2F'(c)/c>2/\ln2$, the two-site half-Hessian (half the second
derivative) at each of the four products of chord ends is diagonal, complex directions included
([mc-fluct]{.node}, Statement 9): changing one rung (either) costs $k-2/\ln2$ in a real and $k$ in an
imaginary amplitude, changing both rungs $2k-2/\ln2$ and $2k$. All six curvatures are positive;
real preparations keep the real ones. Separately, $G_n\ge0$
globally at every $n$ here, by Proposition 5; the radius quoted above is a numerical evaluation of
the explicit bound. At a pure house state $V$ is a line and there are no directions to test.

**What it does not say.** It is about rays. A cheaper ray cannot simply be mixed into a feasible
law, which would change its mean; but if some ray has $G_n<0$, a cheaper *feasible law* exists
(Theorem 7), and it can be mixed with the product law in arbitrarily small proportion. No angle
uniform in $n$ is proved. Flat contacts that are not square invertible, square
rank-deficient or rectangular, are open; a support with unequal active dimensions, Hastings' random
supports in $\mathbb C^k\otimes\mathbb C^m$ with $k<m$ among them, is never square invertible. Strict positivity of the change-both
block can fail in that case: on $V=|\Phi\rangle\otimes\mathbb C^2$, a Bell pair with a free qubit on
Bob's side, every block ray has $G_n=0$, because unitaries on Bob's free qubits move a product in a
normal direction at no cost ([mc-fluct]{.node}, "Unresolved"; there every angle works).

### Smooth costs can go soft {#sec-soft}

Replace the von Neumann price by the Rényi entropy of order $p>1$ of Alice's state,
$S_p(\sigma)=\log_2\operatorname{Tr}\sigma^p/(1-p)$ (@sec-renyi is the laboratory for it). Then the
logarithm in the expansion is gone and the quadratic coefficient can change sign. The summed plane
need not even be stationary: on the house disc at $p=2$ the pure cost is $-\log_2(1-c^2/2)$ in the
concurrence $c=2|\det Z|$, the same chords are optimal, yet at an interior chord end the derivative
of the price into an entangled two-rung direction is nonzero while that of any summed plane is zero
([mc-fluct]{.node}, Statement 4, step 2). A smooth price must therefore fit its plane to the values
and first derivatives at the contacts before the quadratic test means anything.

::: {.proposition #prop-wedge number="14" title="Two antisymmetric rungs: stable at every finite order"}
([mc-fluct]{.node}, Statement 5, and [mc-renyi]{.node}, Statement 9; both **accepted**.) Let $d\ge3$, $V=\wedge^2\mathbb C^d$ (the
antisymmetric vectors of $\mathbb C^d\otimes\mathbb C^d$) and $\rho=I_V/\dim V$. A *simple wedge*, the
normalised antisymmetric pair $(|12\rangle-|21\rangle)/\sqrt2$ or its image under $U\otimes U$, costs one bit
at every order, and the two-rung product of two wedges is a contact product. For every finite $p>1$
its half-Hessian has the eigenvalues $\frac p{(p-1)\ln2}\times\{0,\tfrac12\}$ for $d=3$ and
$\frac p{(p-1)\ln2}\times\{0,\tfrac12,1\}$ for $d\ge4$; the zero modes move the occupied two-dimensional
subspace of either wedge, that is, they run along the *orbit* of the product under the local
unitaries. At every finite order the product is a strict local minimum modulo its orbit (every
nearby ray off the orbit costs more). Every ray within
$3/256$ rad of the orbit costs at least two bits for all $1\le p\le2$. At $p=\infty$ the product is
not a local minimum.
:::

*Idea of the proof.* The four occupied Schmidt weights stay $\tfrac14+O(t^2)$; all the curvature comes
from weight leaking out of them, which the antisymmetry makes diagonal in a basis of wedge pairs. The
radius comes from the polynomial slack $\tfrac14-\operatorname{Tr}\sigma^2$ with a third-derivative bound
and monotonicity of $S_p$ in $p$. At $p=\infty$ the direction
$(a_{13}\otimes a_{13}+a_{23}\otimes a_{23})/\sqrt2$, $a_{ij}$ the wedge of $|i\rangle,|j\rangle$, raises the
largest Schmidt weight above $\tfrac14$ at once. Gour and Kemp (Theorem 1) prove local additivity of
the least output Rényi entropy when one minimiser is non-degenerate; the wedges have orbit zero modes,
so this is the degenerate case, computed directly.

Yet these supports bind: the *pairing vector* proportional to $\sum_{i<j}a_{ij}\otimes a_{ij}$ drops below two
bits above the crossings $p_T(d)\approx4.782311,3.397945,2.934649,2.702437$ for $d=3,4,5,6$
(`runs/mc-fluct/checks.json` and @sec-renyi). The exclusion radius is uniform for $1\le p\le k$ at each integer $k\ge2$
($3m_k/(2k)^3$, $m_k=k4^{1-k}/2$, in place of $3/256$), so cheaper rays cannot approach the product
orbit as the order crosses a finite onset. The brief's lead of a finite stability threshold was
false; which ray wins at the onset is numerical (@sec-renyi).

::: {.proposition #prop-soft number="15" title="A support where local instability starts at a finite order"}
([mc-fluct]{.node}, Statement 4; **accepted**.) Let $u=|00\rangle$,
$v=(|11\rangle+|22\rangle+|33\rangle)/\sqrt3$, $\rho=\tfrac12(P_u+P_v)$ and $H=(\log_23)P_v$, $P_v$ the
projection onto $v$. For
$$
p_*=\frac{2\ln3}{2\ln3-1}<p\le p_0=\frac{\ln3}{\ln3-1}
$$
(numerically $1.835265$ and $11.1407$, `runs/mc-fluct/revision.json`) the slack of the price against
the summed plane, $S_p-\langle H^{(1)}+H^{(2)}\rangle$, has a negative quadratic direction at $u\otimes u$;
for $p_*\le p\le p_0$ preparations arbitrarily close to the product preparation are cheaper, so
$b_2^{(p)}(\rho)>0$. For $1<p<p_*$ the four products of contacts are strict local minima of this
slack; global binding below $p_*$ is not ruled out.
:::

*Idea of the proof.* $H$ supports the one-copy Rényi price up to $p_0$, and the summed plane fits all
values and first derivatives at the four products. The ray $uu$ has Rényi entropy zero; the slack moves. With $s=\sin^2t$, moving from $u\otimes u$ towards $v\otimes v$ by angle $t$
raises the entropy by $\frac p{(p-1)\ln2}s$ and the plane by up to $2\log_23\cdot s$ to leading order;
the difference changes sign at $p_*$, and at $p_*$ itself a term $-cs^{p_*}$ with $c>0$ already makes
it negative. Replace mass $\tfrac14$ of $uu$ and mass $s/[4(1-s)]$ of $vv$ in the product preparation by
equal weights on the two signed rays $\sqrt{1-s}\,uu\pm\sqrt s\,vv$, of total mass $1/[4(1-s)]$: the
signs cancel the cross terms and the product mean is kept exactly, and the price changes by this mass
times the slack. At $p=2$ and angle $0.05$ the saving is $1.7612\times10^{-4}$ bits per pair
(`runs/mc-fluct/checks.json`).

### Fluctuations in the three large numbers {#sec-fluctN}

Each large number has a fluctuation theory ([mc-fluct]{.node}, Statements 6–8; **accepted**; the
Gaussian and random-channel limits are literature inputs). **Bosons:** at fixed field and fixed $n$,
take the $N$-boson lift of a price polynomial in the pure projector ([bo-lift]{.node}), subtract the
field and the contact value, and multiply by $N$; between states with fixed finite numbers of bosons
outside the contact mode (*excitations*) its matrix elements converge to those of the quadratic
oscillator of the Hessian of the slack. Without the factor $N$ the limit is zero: for the one-body
cost $\langle1|P|1\rangle$ at the contact $|0\rangle$ one excitation costs $1/N$. Theorems on the whole
low spectrum (Nam and Seiringer, Theorem 4; Deleporte, Theorems A–B) need hypotheses the constrained
lift does not meet, and entropy is not a polynomial. On the house disc the classical frequencies are
$\sqrt{k(k-2/\ln2)}$ and, changing both rungs, $\sqrt{2k(2k-2/\ln2)}$. **Copies:** for each *centred*
rung observable $X$, $\operatorname{Tr}\rho X=0$, the observables $n^{-1/2}\sum_jX_j$ converge in the
product state, in ordered characteristic functions, to a Gaussian field (Goderis, Verbeure and Vets,
Theorem 3.1; Kahn and Guţă, Theorem 4.4); $X=I$ would give $\sqrt nI$. The field sees the state, not
its roof: isospectral states with different formation have the same field. For mixed states only
$0\le F_n-nE_C\le\lfloor n/k\rfloor(F_k-kE_C)+F_m-mE_C$ is known, $m$ the remainder of $n$ by $k$; on the
house disc $F_n=nE_F$. **Local dimension:** at fixed Alice output dimension $k$ and $0<t<1$, let the
environment dimension $m\to\infty$ with a uniformly random support of dimension $D_m\sim tkm$. The Bell
test, the vector pairing a basis of the support with its conjugate, saves $2S(x_*)-S(\gamma)$ against
two one-use minima, $x_*$ the limiting least-entropy spectrum and $\gamma$ the vector's (Belinschi,
Collins and Nechita, Theorems 5.2, 6.2–6.3). **Next**, as $k\to\infty$ at fixed $t$, this tends to
$h_2(t)$. A strictly positive test gives a strictly positive formation deficit (Statement 1 of the
node and the flag of Theorem 11), without identifying their magnitudes. The house disc has fixed
dimension.

## The laboratory: Rényi costs {#sec-renyi}

The known formation counterexamples use very large matrices (@sec-hastings). Proposition 12
conditionally specifies one by formula. To watch mean field fail on a small ladder, change the price.
The *Rényi entropy* of order $p\in(0,\infty]$ of a probability vector $q$ is
$H_p(q)=\log_2(\sum_iq_i^p)/(1-p)$ for finite $p\ne1$, Shannon's at $p=1$, and
$H_\infty(q)=-\log_2\max_iq_i$. Price a pure state by
the Rényi entropy $f_p(\psi)=S_p(\operatorname{Tr}_B|\psi\rangle\langle\psi|)$ of Alice's state ($S_p$ is $H_p$ of
the eigenvalues), take its roof $R_p$ (so $R_1=E_F$), and define $F^{(p)}_n$,
$b^{(p)}_n=R_p-F^{(p)}_n/n$, $b^{(p)}=\sup_nb^{(p)}_n$ and $T_p=\sum_jS_{p,j}-S_p(A^n)$ as in @sec-picture.

::: {.proposition #prop-renyi-free number="16" title="What survives at every order"}
([mc-renyi]{.node}, Statement 2; **accepted**.) For every state $\rho$ and every $p\in(0,\infty]$:

1. The least cost of a product (mean-field) preparation is $nR_p(\rho)$, so $b^{(p)}_n\ge0$.
2. The free part is exact: every preparation of $\rho^{\otimes n}$ has mean $\sum_jS_{p,j}\ge nR_p(\rho)$.
3. The ladder identity $F^{(p)}_n=\min\int[\sum_jS_{p,j}-T_p]\,d\mu$ holds, but for every $p\neq1$ some
   vector of two rungs has $T_p<0$: Rényi "total correlation" is not a correlation.
:::

*Idea of the proof of 2.* For any Hermitian $H$ the state $\tau$ of a rung has a pure decomposition
whose atoms all have $\langle H\rangle=h=\operatorname{Tr}\tau H$: take an eigenbasis of
$\sqrt\tau(H-h)\sqrt\tau$, Fourier-transform it, apply $\sqrt\tau$ and normalise each vector. Let $\sigma$
be Alice's marginal. For $1<p<\infty$ take $H=\sigma^{p-1}\otimes I$: Hölder's inequality,
$\operatorname{Tr}XY\le(\operatorname{Tr}X^p)^{1/p}(\operatorname{Tr}Y^{p/(p-1)})^{(p-1)/p}$ for positive $X,Y$, gives every atom
Rényi entropy at most $S_p(\sigma)$. For $p=\infty$ take the projection onto a top eigenvector of
$\sigma$; for $0<p\le1$ use concavity of $S_p$. So $R_p(\tau)\le S_p(\sigma)$, and convexity of $R_p$ over
the rungs finishes. The argument is the round-1 reviewer's, checked in the node.

**On the house example** item 3 is explicit: for
$\Psi=(|01\rangle_{A_1A_2}|01\rangle_{B_1B_2}+|10\rangle|10\rangle+|11\rangle|11\rangle)/\sqrt3$, with both rungs in
$\operatorname{span}\{00,11\}$, $T_p=2H_p(\tfrac13,\tfrac23)-\log_23$, negative exactly for $p>3$.

The laboratory is the antisymmetric state $\alpha_d=P_V/k$ on $V=\wedge^2\mathbb C^d$, $k=d(d-1)/2$, $d\ge3$:
"one fermion pair in $d$ modes", the state behind Werner and Holevo's counterexample to the
multiplicativity of output norms. A group of unitaries acts *irreducibly* if it leaves no nonzero proper subspace invariant; a state is *invariant* if every element fixes it; a ray's *orbit* is the set of
its images. On the house span the local phases and the flip $|00\rangle\leftrightarrow|11\rangle$ are such a
group, with the fair bit as its only invariant state.
For any cost unchanged by a group acting irreducibly on the support, the roof at the flat state
equals the least cost of a ray, attained by spreading a minimiser uniformly over its orbit
([mc-renyi]{.node}, Statement 3; the single-invariant-state reduction is Vollbrecht and Werner's, §IV.A,
Eqs. (38)–(41)).

::: {.theorem #thm-lab number="17" title="In the laboratory the roof is a minimum"}
([mc-renyi]{.node}, Statements 3–5; **accepted**.) Let $U(d)^n$ act by $U_j\otimes U_j$ on rung $j$.

1. It acts irreducibly on $V^{\otimes n}$, so $\alpha_d^{\otimes n}$ is its only invariant state there, and
   $$
   F^{(p)}_n(\alpha_d)=m_n(p,d):=\min_{\Psi\in V^{\otimes n}}S_p(A^n)_\Psi .
   $$
2. Every antisymmetric vector has Alice weights in equal pairs, so $f_p\ge1$, with equality exactly on
   the simple wedges $u\wedge v$. Hence $R_p(\alpha_d)=1$ and $b^{(p)}_n(\alpha_d)=1-m_n(p,d)/n$.
:::

*Idea of the proof.* Average over the diagonal phases and over the basis permutations separately at
each rung: an operator commuting with the phases is diagonal in the basis
$e_{ab}=(|ab\rangle-|ba\rangle)/\sqrt2$, and the permutations make the diagonal constant, so the average of
any state of $V^{\otimes n}$ is the flat one. The uniform average over the orbit of a minimiser is
therefore $\alpha_d^{\otimes n}$, and every atom costs the least price. An antisymmetric coefficient matrix
has its singular values in equal pairs.

**On the house example** the orbit of $|00\rangle$ averages to the fair bit, whose roof is zero at every
order, so there is nothing to bind ([mc-renyi]{.node}, round-2 review); whether the Rényi roof is
additive elsewhere on the house disc is not examined in the nodes.

Two copies are a contest between two vectors. *Mean field* puts a singlet in each rung,
$e_{12}\otimes e_{12}$, at two bits. The *trial vector* $\Psi_T=k^{-1/2}\sum_ie_i\otimes\bar e_i$, $(e_i)$ any
orthonormal basis of $V$, is proportional to $(1-F_{A_1B_1})|\Phi\rangle_{A_1A_2}|\Phi\rangle_{B_1B_2}$ with $F$ the
swap: a maximally entangled pair *along* each leg, antisymmetrised on each rung. Grudka, Horodecki
and Pankowski use this vector (their Eq. (5)) and prove binding for $p>p_G(d)$ (their Eq. (12)). Its
Alice weights are $\frac{d-1}{2d}$ once and $\frac1{2d(d-1)}$ with multiplicity $d^2-1$, so $S_p(\Psi_T)$ is
explicit and falls with $p$; it crosses two bits at a unique order $p_T(d)>2$ (a numerical root of
this closed-form equation) below $p_G(d)$; at $d=3$ this is Werner and Holevo's crossing, $4.7823$.

::: {.proposition #prop-lab-two number="18" title="Two copies in the laboratory"}
([mc-renyi]{.node}, Statements 6–8 and "Three copies"; **accepted**.)

1. At $p=\infty$: $m_2=\log_2\frac{2d}{d-1}$, attained by $\Psi_T$ (known: Vollbrecht and Werner,
   Eqs. (69)–(71); Zhu, Chen and Hayashi, Eq. (66), Proposition 21, Eq. (70)).
2. $b^{(p)}_2(\alpha_d)>0$ for every $p>p_T(d)$. The binding is non-decreasing in $p$; its onset
   $p^*(d)$, the infimum of the binding orders, satisfies $p^*\le p_T$.
3. For qutrits, $b^{(p)}_2(\alpha_3)=0$ for all $p\le4$ (a fourth-moment bound, proved in the node),
   and $b^{(p)}_n(\alpha_3)=0$ at every $n$ for $p\le2$ (cited: Matsumoto and Yura, Lemma 3;
   Christandl, Schuch and Winter, Corollary 10).
4. $b^{(p)}_3\ge\frac23b^{(p)}_2$ and $b^{(p)}\ge b^{(p)}_2$.
:::

*Idea of the proof.* Item 1: the largest Schmidt weight of a vector of $V\otimes V$ is at most the
largest overlap $\langle\alpha\otimes\beta|P|\alpha\otimes\beta\rangle$ with the projection $P$ onto $V\otimes V$, by
Cauchy–Schwarz. Item 2: $\Psi_T$ is an explicit vector below two bits. Item 3: on $d=3$ every
vector of $V$ is a wedge and $U\mapsto\wedge^2U$ fills $U(3)$, which reduces the fourth moment to a few
parameters. Item 4: a two-copy minimiser times a one-copy minimiser costs $m_2+1$.

Lower bounds for $d\ge4$ come from Christandl, Schuch and Winter's linear programme for the purity
$\operatorname{Tr}\sigma^2$ of Alice's two-site state (Lemmas 7–9), a relaxation with optimum $\zeta_2(d)$; a
factor of two in their Eq. (15) is corrected, and all 18 optima carry exact rational certificates
(`runs/mc-renyi/ppt_lp.json`). $-\log_2\zeta_2=2$ at $d=3$ but $1.9175$ at $d=4$, and $\zeta_2(d)>\tfrac14$
for every $d\ge4$ ([mc-renyi]{.node}, Statement 8(v)), so the relaxation cannot decide $p\le2$ for
$d\ge4$; even $b^{(2)}_2(\alpha_4)=0$ is open. For $p>2$ the certified lower bound on $m_2$ interpolates
between $-\log_2\zeta_2$ and the value at $p=\infty$, and at $d=3$, $p>4$, the fourth moment does better
(Statement 8(ii), (iv)): these give the upper ends in @fig-lab.

![The laboratory: the proved bracket $1-U(p)/2\le b_2(p)\le1-L(p)/2$ for the two-copy binding, with
$U$ the cost of the cheaper explicit vector and $L$ the certified lower bound on $m_2$. Points: the
sampled orders, where both ends are evaluated; lines and band edges only join them. Lower ends for
$d=3,4,6,8$; bands: the whole bracket for $d=3$ and $d=8$. The lower end is zero up to $p_T(d)$ and
positive after it. Data `runs/mc-renyi/twocopy_d<d>.json`; script
`manycopy/figures/lab_binding.py`.](figures/lab-binding.svg){#fig-lab}

**How binding arrives** (numerical, [mc-renyi]{.node}, Statement 10). On 50 orders for each
$d=3,\dots,8$, with 12 to 17 seeded starts per order (`runs/mc-renyi/twocopy_d<d>.json`), the least
cost found differs from $\min\{2,S_p(\Psi_T)\}$ by less than $1.14\times10^{-13}$ for the implemented
search objective, which drops Schmidt weights at or below $10^{-13}$ of the largest
(`runs/mc-renyi/tables.md`, Table 3); this certifies no entropy to that accuracy, least of all at
$p<1$. Numerically, then, $p^*=p_T$. The mean-field point stays a strict local minimum modulo its
orbit at every finite order (Proposition 14, proved); numerically the least Hessian eigenvalue of the
trial vector off its orbit changes sign near $p_s(d)<p_T(d)$, both are local minima between the two
orders, they tie at $p_T$, and above it the trial vector is cheaper. The squared overlap of the
cheapest vector found with the nearest product across the rung cut drops from $1$ to $1/k$: a
first-order transition from bonds *within* rungs to bonds *between* rungs, with no soft mode.

| $d$ | $p_T(d)$ | $p_s(d)$ | $b_2$ at $p=\infty$ |
|---:|---:|---:|---:|
| 3 | 4.782311 | 3.0000 | 0.2075 |
| 4 | 3.397945 | 2.0000 | 0.2925 |
| 5 | 2.934649 | 1.7147 | 0.3390 |
| 6 | 2.702437 | 1.5886 | 0.3685 |
| 7 | 2.562872 | 1.5211 | 0.3888 |
| 8 | 2.469705 | 1.4807 | 0.4037 |

($b_2(\infty)$ from its closed form; $p_T$ a numerical root of the closed-form equation $S_p(\Psi_T)=2$;
$p_s$ numerical; `runs/mc-renyi/twocopy_d<d>.json` and `trial_branch.json`. Why $p_s(3)=3$ and
$p_s(4)=2$ to the tolerance is unexplained.)

**The binding vector, read on the ladder.** $\Psi_T$ is entangled between the two whole rungs. Both
one-site marginals on Alice's leg are maximally mixed, raising the free part by $2(\log_2d-1)$; their
correlation $T_p=2\log_2d-S_p(\Psi_T)$ pays back more than this when $S_p(\Psi_T)<2$. Alice's two-site
state need not be entangled: invariant under $U\otimes\bar U$, it is fixed by its overlap $\frac{d-1}{2d}$
with the maximally entangled vector, at $d=3$ equal to $\frac13$, the overlap of the separable average
of $|v\rangle\langle v|\otimes|\bar v\rangle\langle\bar v|$ over unit $v$. So at $d=3$ binding comes with a separable
leg (observed in the review of this account).

**Three copies and beyond.** At $d=3,4,5$ on fourteen orders the best three-copy vector found costs
$\min\{3,S_p(\Psi_T)+1\}$ (`runs/mc-renyi/threecopy_d<d>.json`): $b_3=\frac23b_2$ is the candidate,
$b_3\ge\frac23b_2$ is proved, and whether $b^{(p)}>b^{(p)}_2$ anywhere is open. Two unrefereed December
2026 manuscripts of X. Wang, not verified here, claim the purity bound $2^{-n}$ on all antisymmetric
ladders ($b^{(p)}_n=0$ for $p\le2$, all $d$, $n$) and the three-copy value at $p=\infty$, $d=3$.

## Two large numbers {#sec-bosons}

One copy carried a large number of its own: $N$ bosons, each a copy of the pair, with $1/N$ in the
role of Planck's constant. With many copies there are two, $N$ and the volume $n$. Stack $N$ rows
of $n$ sites: a grid of $N\times n$ pairs. A *column* is the $N$ pairs of one site; a *row* has one pair
from every site. Bosons can be made identical in two ways. Exchange the pairs within each column
separately: site $j$ holds $N$ bosons in the $r$ modes of $V$, a lattice Bose gas with $nr$ modes. Or
exchange whole rows only: each boson is a chain of $n$ pairs, with $r^n$ modes. The first space lies
inside the second.

::: {.hyp #H6}
[H1]{.usehyp}, with $n,N\ge1$. $\mathcal K_{N,n}=(\operatorname{Sym}^NV)^{\otimes n}$ (each column
symmetric) and $\mathcal H_{N,n}=\operatorname{Sym}^N(V^{\otimes n})$ (whole rows symmetric). A state
on either space is *feasible* when one whole row is in the state $\rho^{\otimes n}$.
$q=\min(\operatorname{rank}\rho_A,\operatorname{rank}\rho_B)$.
:::

**The reading.** A *symmetric* vector is one fixed by every permutation of the particles; a
*condensate* $\psi^{\otimes N}$ puts all of them in one state. Permutations of Alice's $N$ copies of a
system split her space into blocks, one for each *permutation type* $\lambda$ (a list of decreasing
row lengths adding up to $N$). Each block is several copies of one irreducible action of the
permutations, of dimension $f^\lambda$, and of an action $U_\lambda$ of the unitaries of one system (for
$N=2$ the types are the symmetric and antisymmetric subspaces, $f^\lambda=1$). Measuring the type and
paying $(\log_2f^\lambda)/N$ bits per row is the *Schur yield* $M_N$ of [bo-schur]{.node}: on a condensate
it reads $s(\psi)$ up to $\delta_N(d_A)=N^{-1}\log_2\sum_\lambda\dim U_\lambda\le N^{-1}\log_2\binom{N+d_A^2-1}N$,
of order $\log N/N$. Its least mean over $N$-boson states whose one-boson state is $\sigma$ is the
*Schur level* $L_N^S(\sigma)$, which tends to $E_F(\sigma)$ ([bo-formation]{.node}, Statement 1;
**accepted**). On the grid Alice can read each column
separately and add, or read whole rows at once.

**The smallest example.** Two Bell pairs side by side ($n=2$), three identical rows ($N=3$): read
column by column, Alice's yields add up to $\tfrac13$ bit per row; read as whole rows, $\tfrac5{24}$
(exact, `runs/mc-bosons/exact.json`). Even with no entanglement between the sites, one permutation
measurement on whole rows loses something.

::: {.proposition #prop-inclusion number="19" title="Two Bose spaces, one inside the other"}
([mc-bosons]{.node}, Statement 1; **accepted**.) Under [H6]{.usehyp},
$\mathcal K_{N,n}\subseteq\mathcal H_{N,n}$, of dimensions $\binom{N+r-1}N^n$ and $\binom{N+r^n-1}N$;
they are equal exactly when $N=1$, $n=1$ or $r=1$. $\mathcal K_{N,n}$ is the sector of the Fock
space over $V\oplus\cdots\oplus V$ with exactly $N$ bosons at each site. For $N\ge2$ a row condensate
$\Psi^{\otimes N}$ lies in $\mathcal K_{N,n}$ exactly when $\Psi$ is a product over the sites.
:::

*Proof.* Whole-row permutations are the permutations that act the same way in every column, so
$\mathcal K$ is fixed by them. A swap of two particles of column $j$ has expectation
$\operatorname{Tr}\tau_j^2$ on $\Psi^{\otimes N}$, $\tau_j$ the row's state at site $j$; it is one exactly when
$\tau_j$ is pure, that is, when site $j$ factors from the rest. For $n,r\ge2$ an entangled row exists, so
its condensate shows the inclusion strict for $N\ge2$. Counting occupations gives the dimensions, and
fixing $N$ bosons at each site identifies the Fock sector. ∎

**On the house example**, in the interior of the disc, the two dimensions are $(N+1)^n$ against
$\binom{N+2^n-1}N$ (on the rim both are one): at two sites
$9$ against $10$ for $N=2$, $16$ against $20$ for $N=3$, $25$ against $35$ for $N=4$
(`runs/mc-bosons/exact.json`).

::: {.proposition #prop-interaction number="20" title="The interaction is an operator with a sign"}
([mc-bosons]{.node}, Statement 2; **accepted**; the dimension inequality behind it is Christandl and
Mitchison's Eq. (37); reading its logarithm as a loss of yield is the node's.) Let $M_N^{(A_j)}$ read the type of column $j$ on Alice's side and
$M_N^{(A^n)}$ the type of whole rows of her leg, and put
$$
I_{N,n}=\sum_{j=1}^nM_N^{(A_j)}-M_N^{(A^n)} .
$$
Then $I_{N,n}\succeq0$ exactly, and on a row condensate it reads the total correlation:
$-\sum_j\delta_N(\dim A_j)\le\langle I_{N,n}\rangle_{\Psi^{\otimes N}}-T(\Psi)\le\delta_N(\prod_j\dim A_j)$.
On $\mathcal K_{N,n}$ every state, feasible or not, has $0\le\langle I_{N,n}\rangle\le\delta_N(q^n)$.
:::

*Idea of the proof.* With column types $\lambda_j$ fixed, whole-row permutations split the product of
the column blocks into types $\nu$ with $\prod_jf^{\lambda_j}=\sum_\nu g^\nu f^\nu$, so every $f^\nu$ that
occurs is at most $\prod_jf^{\lambda_j}$ (at three particles, $(2,1)\otimes(2,1)$ is $1+1+2$). The
condensate estimates are [bo-schur]{.node}, Statement 1. So $I$ is subadditivity,
$S(A_1A_2)\le S(A_1)+S(A_2)$, as an operator inequality for the yield observables.

::: {.theorem #thm-columns number="21" title="Per site, bosons make mean field exact"}
([mc-bosons]{.node}, Statement 3; **accepted**.) Under [H6]{.usehyp} let $J_{N,n}$ and
$\Sigma_{N,n}$ be the least means over feasible states on $\mathcal K_{N,n}$ of the whole-row reading
and of the sum of the column readings. Then $\Sigma_{N,n}=nL_N^S(\rho)$,
$$
\max\{L_N^S(\rho^{\otimes n}),\ \Sigma_{N,n}-\delta_N(q^n)\}\le J_{N,n}\le\Sigma_{N,n}\le nE_F(\rho),
$$
and at fixed $n$ both tend to $nE_F(\rho)$ as $N\to\infty$: with $k=\lfloor\sqrt N\rfloor$,
$0\le nE_F-\Sigma_{N,n}\le nR_N$ and $0\le nE_F-J_{N,n}\le nR_N+(q^{2n}-1)\log_2(N+1)/N$, where
$R_N=(q^2-1)\log_2(k+1)/k+[(1+1/\sqrt2)(r-1)+1]\log_2q/\sqrt N$. On the larger space $\mathcal H_{N,n}$ the whole-row reading tends to
$F_n(\rho)$ instead. **The difference between the two limits, per site, is exactly the binding
energy $b_n(\rho)$.**
:::

*Idea of the proof.* A product of $n$ one-site minimisers is feasible on $\mathcal K$, and each
column of a feasible state is feasible for its site: so $\Sigma=nL_N^S(\rho)$. Proposition 20 and the
inclusion give the sandwich. The rate splits $N$ particles into groups of $\lfloor\sqrt N\rfloor$ and
rounds each with the sharpened last-particle estimate ([bo-lastparticle]{.node}, Statement 4),
which needs no lower bound on the eigenvalues of $\rho$. On $\mathcal H$ the whole row is one
particle with one-particle state $\rho^{\otimes n}$, and [bo-formation]{.node} applies to it.

So with independent column symmetry *no* binding survives $N\to\infty$: binding lives only in the
whole-row space, where a boson is a chain of sites. At one site the rate $O(\log N/\sqrt N)$ improves the
accepted cube-root rate of [bo-formation]{.node}.

**What emerges** ([mc-bosons]{.node}, Statements 4, 5 and 8; **accepted**). Every feasible state on
$\mathcal K_{N,n}$ has one law of product rays $\bigotimes_jP_{w_j}$ with the **exact** row mean
$\rho^{\otimes n}$ whose condensates approximate it on every $k$ retained rows at once, within full
trace norm $\min\{2,\,2nrk/N+2\sqrt{2nkr/(N+r)}\}$ (the literal last-particle recipe can leave the
retained row entangled across sites). The classical configurations are lists of $n$
rays; polynomials in their projectors approximate every continuous function of the list, and under the
mean constraint the least classical joint entropy is $nE_F(\rho)$. No rate can be uniform in the
dimension: for the laboratory state, $L_N^S(\alpha_d)=0$ while $E_F(\alpha_d)=1$ whenever $2N\le d$, and
independent columns give zero for all three levels of Theorem 21 at every $n$.

**On the house example** $E_F=E_C=F(|x|)$, so the two limits agree. At the mixed point $x=\tfrac12$,
$z=0$, with $N=3$ and two sites the three levels are strictly ordered,
$L_3^S(\rho^{\otimes2})<J_{3,2}<\Sigma_{3,2}=(3-\sqrt5)/12$, numerically $0.058571<0.059102<0.063661$
bits per row; the first two are certified by rational enclosures of algebraic numbers
(`runs/mc-bosons/exact.json`; [mc-bosons]{.node}, Statement 7).

### Volume against Planck's constant {#sec-volume}

Now let both numbers grow. Divide every reading by $n$, bits per site.

::: {.proposition #prop-limits number="22" title="The two orders of the joint reading"}
([mc-bosons]{.node}, Statement 6, and [bo-limits]{.node}, Statements 1–5; both **accepted**.)
Under [H6]{.usehyp}, for the whole-row (joint) reading on either space; the orders differ exactly
when the first limit is positive, and agree on separable states:

1. For the whole-row reading on $\mathcal H$: $N\to\infty$ first, then $n\to\infty$, gives $E_C(\rho)$;
   the other order gives $0$, because every reading is at most $c_N=(\log_2N!)/(2N)\le\frac12\log_2N$
   per row, as $f^\lambda\le\sqrt{N!}$ for every type.
2. For the whole-row reading on $\mathcal K$: the first order gives $E_F(\rho)$, the other $0$. For the
   sum of the column readings both orders give $E_F(\rho)$.
3. For a pure $\psi$ and $\log_2N(n)/n\to\gamma$, either joint reading per site tends to
   $\min\{s(\psi),\gamma/2\}$ (the column sum tends to $s(\psi)$ for every $N(n)\to\infty$).
4. The least exponent $\liminf\log_2N/n$ that recovers $E_C$ on $\mathcal H$ lies in
   $[2E_C,\ \log_2r+2\log_2q]$; on $\mathcal K$ the least exponent that recovers $E_F$ lies in
   $[2E_F,\ 2\log_2q]$; for a pure state it is $2s(\psi)$.
:::

*Idea of the proof.* Item 1 is the cap $c_N$ and @eq-ec; item 3 is concentration on the pure
condensate ([bo-limits]{.node}, Statement 3); item 4 combines the cap with an error bound in which $N$
must beat $r^nq^{2n}$.

**On the house example** ([bo-limits]{.node}, Statement 5) the least successful exponent $\gamma_*$
(the infimum of $\liminf\log_2N/n$ over sequences that recover the cost) has $2F(|x|)\le\gamma_*\le2$, so
$4^n$ bosons suffice; at a pure point of population $t$ the crossover is $\min\{h_2(t),\gamma/2\}$. For
a joint reading and positive cost the volume wins unless the number of particles grows exponentially
in it: the double-scaling parameter is $\log_2N/n$.

### What a source of boson blocks gives {#sec-rates}

A *source* draws a pure state $P$ of the pair from a law $\mu$ and emits $N$ pairs all in the state
$P$: the block $\Gamma_N[\mu]=\int P^{\otimes N}d\mu(P)$, a mixture of condensates. Let it toss a fair
coin between the product $|00\rangle$ and the Bell vector $(|00\rangle+|11\rangle)/\sqrt2$. Its pairs carry
half a bit of entanglement on average. For independent repetitions the distillation rate per pair tends to $\tfrac12$ as $N$ grows.
For one growing block the distillation supremum is $0$ and the preparation infimum is $1$. These
are the minimum and maximum drawn entropies for this coin. For a general fixed law the two
one-block thresholds are its essential extremes, and the repeated-block rates tend to its mean ([sh-rates-2]{.node}, Statements 1–2;
**accepted**).

The operational rates are the usual ones: *distillable entanglement* $E_D$ is the number of Bell
pairs per copy that local operations and classical communication extract with vanishing error,
$D_\to$ the same with messages from Alice to Bob only, and $E_C$ the number needed to prepare the
copies; $D_\to\le E_D\le E_C\le E_F$. *Hashing* is the one-way rate $S(\Gamma_B)-S(\Gamma)$ of Devetak
and Winter's protocol (their Theorem 10); in the *type measurement* both parties read their
permutation types locally, which match, and keep what is left, with no message.

::: {.proposition #prop-sources number="23" title="Repeated-block rates approach the mean drawn entropy as the block grows"}
([sh-rates-2]{.node}, Statements 1–4; **accepted**.) For independent copies of the block
$\Gamma=\Gamma_N[\mu]$, with $\bar s=\int s\,d\mu$,
$$
\bar s-\varepsilon_N\le\frac{D_\to(\Gamma)}N\le\frac{E_D(\Gamma)}N\le\frac{E_C(\Gamma)}N\le\frac{E_F(\Gamma)}N\le\bar s,
$$
with $\varepsilon_N\le\min\{r-1,\ q^2-1\}\log_2(N+1)/N$ whatever $\mu$ and the eigenvalues of $\rho$; so
all four rates per pair tend to $\bar s$ as $N\to\infty$, taken **after** the repeated-block rates. For
one growing block from a fixed law the best distillation and least preparation rates are instead the
essential infimum and supremum of $s$ under $\mu$ (its least and largest values on the support); a
rate at the endpoint need not be achievable. For a rate $Q$ let $q_N(\rho)$ be the least $Q(\Gamma)/N$
over all states $\Gamma$ of $N$ bosons with one-pair state $\rho$, and $\bar q_N(\rho)$ the least over
mixtures of condensates. Then $L_N^S\le q_N\le\bar q_N\le E_F$, and both tend to $E_F(\rho)$ as
$N\to\infty$. In the other order (one growing block, then the infimum) distillation gives the least
entanglement of a ray of $V$ (zero if $V$ contains a product vector), and cost the least largest
entanglement of a preparation, equal to $E_F$ exactly when $\rho$ has an optimal law of constant cost.
:::

At the coin source the hashing bound is $0.468525$ at $N=4$ and within $10^{-9}$ of $\tfrac12$ at
$N=32$ and $64$, much faster than the window's edge; the type measurement alone gives $0.445566$ at
$N=64$ (@fig-coin). At $N=1$ the block is one pair in the mean state, on a correlated support, and its
distillable entanglement is exactly the hashing value $0.210402$, not $\tfrac12$
([sh-rates-2]{.node}, Statement 7).

![The coin source, $\bar s=\frac12$, read with repeated blocks of $N$ pairs: two lower bounds on the distillable entanglement per pair, hashing (circles) and the type measurement (squares). Both stay under the mean entropy (line) and close the window of Proposition 23, whose lower edge $\bar s-\log_2(N+1)/N$ is dashed. Exact values at eleven $N$; data `runs/sh-rates/check_sh-rates.json`.](figures/coin-rates.svg){#fig-coin}

Now let one boson carry a whole block of $n$ uses, $V^{\otimes n}$ and $\rho^{\otimes n}$ in place of $V$
and $\rho$, as in @sec-volume. Both infima then reach $E_C(\rho)$ per use along $N(n)$ with
$\liminf\log_2N(n)/n\ge\min\{\log_2r,2\log_2q\}$ for $\bar q_N$ and $\ge\log_2r+2\log_2q$ for $q_N$
([sh-rates-2]{.node}, Statement 6(iii)): sufficient exponents for the operational rates, not for the
Schur reading of Proposition 22. For cost and formation one boson already suffices: at $N=1$ both
infima are the rate of $\rho^{\otimes n}$ itself and recover $E_C$ as $n\to\infty$. Matsumoto (2007,
Theorems 5 and 9) gives cost and distillation of any sequence of symmetric states, and Matsumoto and
Hayashi (Eqs. (5)–(6)) the tails of the yield of one condensate; the window, the order of the infima
and the two-boson interpolation are the node's.

::: {.proposition #prop-exponent number="24" title="How many bosons the infimum over sources needs"}
([sh-rates-2]{.node}, Statements 6(vi)–(ix) and 7; **accepted**.) Let $\rho$ live on a correlated
support $\operatorname{span}\{|i\rangle|i\rangle\}$, as the house disc does, and $d(\rho)=S(\rho_B)-S(\rho)$. For
distillation ($Q=D_\to$ or $E_D$), and all $n,N$,
$$
d(\rho)\le\frac{q_N(\rho^{\otimes n})}n\le\frac{\bar q_N(\rho^{\otimes n})}n\le d(\rho)+\frac{\log_2(N!)}{nN}.
$$

1. One boson gives $d(\rho)=E_D(\rho)$ per use, and every fixed or subexponential $N(n)$ gives both
   infima the limit $d(\rho)$.
2. If either infimum tends to $E_C(\rho)$, then $\liminf_n\log_2N(n)/n\ge E_C(\rho)-d(\rho)$.
3. On the house disc $N=2^n$ suffices for both infima, for all four rates.
4. **A chosen source needs no exponent.** At $s=\tfrac12$, for every $n$ a source of real rays with
   one-pair state $\rho_s^{\otimes n}$ reaches $F(\tfrac12)=E_C(\rho_s)$ per use per particle exactly, with
   two bosons. The Bell-product source draws each word of $\Phi^\pm=(|00\rangle\pm|11\rangle)/\sqrt2$ in
   the tensor-product eigenbasis with its eigenvalue as probability. Its distillation rate is
   $1-h_2(\tfrac14)/N$ for all $n,N$, below the target at $N=1$ and above it for $N\ge2$.

On the house disc, with $u=\sqrt{x^2+z^2}$,
$D_\to=E_D=h_2(\tfrac{1+z}2)-h_2(\tfrac{1+u}2)\le F(|x|)=E_C=E_F$, with equality on the axis $x=0$ and on
the rim, and strict inequality at every mixed state off the axis.
:::

*Idea of the proof.* Every feasible block distils at least $d$ per use per particle: distil each
particle position separately, and on a correlated support $d=D_\to=E_D$ (Devetak and Winter's hashing
lower bound, matched by the upper bound $S(B)-S(AB)$ there). A *random-phase source*, the condensate of
$\sum_i\sqrt{w_i}e^{\mathrm i\theta_i}e_i$ over the eigenvectors of $\rho^{\otimes n}$ with independent
uniform phases, has entropy at least $NS(\rho^{\otimes n})-\log_2N!$, which gives the upper bound for the
infima. Item 4 mixes the two-boson Bell-product law, $0.59436094$, with a flat law, $0.29456522$, with
weight $\lambda_*=0.5788810946$ to hit $F(\tfrac12)=0.35457890$, and draws independently across the uses:
$0.3545789027$ at $n=1,2,3$ (`runs/sh-rates/check_sh-rates.json`). The eigenbasis matters: at $n=N=2$,
rotating the two words $+-,-+$ of equal eigenvalue gives $0.5683704959$ instead of $0.5943609378$.

The exponent of item 2 bounds the *infimum over sources*, not every source (as the node's first
version claimed); at $s=\frac12$ it lies in $[0.1658570271,\,1]$. Neither $E_D$ ($0.1887218755<E_F$ at
$s=\frac12$) nor, by Theorem 11, $E_C$ is a convex roof ([sh-rates-2]{.node}, Statement 5).

## Infinite volume {#sec-infinite}

At the centre of the house disc a source can toss a coin on every rung and prepare $|00\rangle$ or
$|11\rangle$: once Alice sees the coins she knows her whole string, and her leg costs nothing. The same
density matrices, on every finite stretch of rungs, arise if the coins choose between
$(|00\rangle\pm|11\rangle)/\sqrt2$ instead: now Alice's leg carries one bit per rung even after she
sees the coins. The infinite product state fixes every experiment on finite stretches; a
preparation says which story produced them. The cheapest story for the whole infinite ladder costs
$E_C$ per site.

**The infinite ladder in plain terms** ([mc-infinite]{.node}, Statement 1, standard). The rungs are
indexed by $j\in\mathbb Z$. An observable of a finite stretch $I$ is a matrix on $(A\otimes B)^{\otimes I}$,
extended by identities; their completion in the operator norm is the *quasi-local algebra*. A state
of the infinite ladder is one density matrix $\eta_I$ per finite stretch $I$, consistent under
partial trace; the product state $\omega$ has $\omega_I=\rho^{\otimes I}$. A *decomposition* of $\omega$ is a
probability measure $\mu$ on these states with mean $\omega_I$ on every stretch, a *preparation* if its
draws are pure (not a mixture of two different states) with probability one. Purity concerns the whole
infinite draw: a single Bell pair has mixed one-site parts.

::: {.hyp #H7}
[H1]{.usehyp} on every rung $j\in\mathbb Z$; $L=\log_2\dim A$. For a state $\eta$ of the infinite
ladder, $a_m(\eta)=S(\eta_{A_1\cdots A_m})$ is the entropy of Alice's window of the first $m$ rungs and
$\bar s_A(\eta)=\limsup_ma_m(\eta)/m$ its *upper entropy density*.
:::

::: {.theorem #thm-density number="25" title="The cost is the least entropy density of one infinite state"}
([mc-infinite]{.node}, Statement 2; **accepted**.) Under [H7]{.usehyp},
$$
E_C(\rho)=\min_\mu\int\bar s_A\,d\mu ,
$$
the minimum over all decompositions of the product state $\omega$. A preparation by pure states
attains it, with $a_m/m\to E_C(\rho)$ almost surely. In **every** decomposition, pure or mixed,
almost every draw has $\bar s_A\ge E_C(\rho)$; so a decomposition is minimal exactly when
$\bar s_A=E_C(\rho)$ almost surely, and then $a_m/m\to E_C(\rho)$ in mean absolute error.
:::

::: proof
::: {.step #t19-s1}
Every decomposition has $F_m(\rho)\le\int a_m\,d\mu\le mL$, so $\int\bar s_A\,d\mu\ge E_C(\rho)$.

::: pf
The windows of the draws average to $\rho^{\otimes m}$, and $E_F$ is convex, so the mean of
$E_F(\eta_{[1,m]})$ is at least $F_m$; and $E_F(\sigma)\le S(\sigma_A)$ for every state. Fatou's
inequality for $L-a_m/m$ and @eq-ec give the bound.
:::
:::

::: {.step #t19-s2}
Growing blocks attain it: prepare rungs $1$, then $2,3$, then $4,5,6$, and so on, each block of
length $i$ by an independent optimal preparation of $\rho^{\otimes i}$; rungs $j\le0$ one at a time.

::: pf
The mean is $\omega$. Each draw is pure: any splitting of it must agree on every finite union of
complete blocks, whose draw has rank one. After $k$ blocks, $t_k=k(k+1)/2$ rungs, Alice's entropy is a
sum $Y_k$ of independent terms $X_i$ with $\mathbb EX_i=F_i$ and $0\le X_i\le iL$. So $\mathbb EY_k/t_k$, a
weighted mean of the $F_i/i$, tends to $E_C$, and $\operatorname{Var}Y_k/t_k^2\le4L^2/(3k)$. Along $k=j^2$ the
probabilities of deviations above any $\epsilon>0$ are summable, so $Y_k/t_k\to E_C$ almost surely
there; $Y_k$ is nondecreasing and $t_{(j+1)^2}/t_{j^2}\to1$, which fills the gaps. The completed pure blocks factor from the unfinished block, whose Alice entropy and formation
are each between $0$ and $(k+1)L$. Thus on these one-sided windows both costs divided by $m$ tend to
$E_C$ almost surely.
:::
:::

::: {.step .qed}
::: pf
Condition on an event $C$ of probability $\mu(C)>0$. By Proposition 27(1) below ($\Omega$ the product of
purifications, $Q$ the measurement of the references that yields the decomposition, @sec-factor) the
conditioned mean is the state of the unit vector $\xi=Q(C)^{1/2}\Omega/\sqrt{\mu(C)}$. Approximate $\xi$ within $\epsilon$ by a
unit vector changed from $\Omega$ only on $[-k,k]$: its state is exactly $\rho^{\otimes(m-k)}$ on
$J=[k+1,m]$, so the conditioned mean $\tau_J$ is within half trace distance $\epsilon$ of $\rho^{\otimes(m-k)}$,
uniformly in $m>k$. Dropping Alice's first $k$ sites changes her entropy by at most $kL$. The window
bound of ⟨1⟩1 for the conditioned law and Winter's Corollary 4 give, with $\delta=\sqrt{\epsilon(2-\epsilon)}$,
$$
\mathbb E[a_m\mid C]\ge F_{m-k}-kL-\delta(m-k)L-(1+\delta)h_2\bigl(\tfrac\delta{1+\delta}\bigr).
$$
Divide by $m$, let $m\to\infty$ at fixed $k$, then $\epsilon\downarrow0$; reverse Fatou under the
conditioned law gives $\mathbb E[\bar s_A\mid C]\ge E_C$. So $C=\{\bar s_A<E_C\}$ has probability zero.
For a minimiser, $a_m/m-E_C$ has positive part tending to zero almost surely and in mean, and a
negative part of no larger mean, since $\mathbb E[a_m/m]\ge F_m/m\ge E_C$.
:::
:::
:::

The number is Hayden, Horodecki and Terhal's; the theorem adds one preparation of the infinite
ladder that attains it with an ordinary limit, and the almost-sure lower bound, but no new value of
$E_C$ and no new criterion for binding. Only the upper limit has the almost-sure lower bound; for
$E_C>0$ the problem with the lower limit is open. Centred windows $[1-m,m]$, divided by $2m$, behave
alike: independent growing blocks outward on both sides attain $E_C$, for Alice's entropy and for the
formation of the window. Alice's window entropy need not be a boundary term: pairing her qubits at
$j$ and $1-j$ in random Bell vectors, Bob fixed at $|0\rangle$, gives $a_m=m$ on $[1,m]$ and zero on
$[1-m,m]$; pairing in growing shells gives centred windows of upper density $\tfrac12$, lower density
zero and zero window formation ([mc-infinite]{.node}, remarks after Statement 2).

::: {.proposition #prop-stationary number="26" title="Translation-invariant preparations"}
([mc-infinite]{.node}, Statements 3 and 4; **accepted**.) Call a law *stationary* if shifting every
draw by one rung leaves it unchanged, and *ergodic* if moreover every shift-invariant event has
probability $0$ or $1$.

1. On the two-sided ladder $\mathbb Z$, every stationary decomposition has an almost sure entropy
   density $s_A=\lim a_m/m\ge E_C$, constant for ergodic laws; the infimum of $\int s_A\,d\mu$ over
   stationary ergodic preparations is $E_C(\rho)$, attained when $F_k/k=E_C$ for some $k$, in
   particular whenever $b(\rho)=0$; attainment when every $F_k/k>E_C$ is open.
2. On the half-ladder $\{1,2,\dots\}$ the shift discards the first rung. A stationary *pure*
   preparation is almost surely a product of single-rung pure states, so its least mean density is
   $E_F(\rho)$, which differs from the mixed-draw infimum $E_C(\rho)$ of stationary ergodic
   decompositions precisely when $b(\rho)>0$.
:::

*Proof of item 2.* If a draw and its shift are both pure, each effect $C$ on the first rung defines
the positive functional $Y\mapsto\eta(C\otimes Y)$ on the tail, dominated by the pure tail state and
therefore a multiple of it: the first rung factors off, and is pure. Stationarity gives a single
event of probability one on which this holds after every shift. A product of single-rung rays
costs the sum of their entropies, and each rung's law prepares $\rho$; independent optimal one-rung
draws attain $E_F$. For the mixed infimum restrict to the half-chain the bilateral laws of item 1
built from independent optimal $k$-blocks with a random offset: restriction keeps stationarity,
ergodicity and every reading of a window of positive sites, and $F_k/k\to E_C$. ∎

Item 1 rests on Kingman's subadditive ergodic theorem (Steele, Eq. (1.1)); a fair coin between the
two stationary preparations of the opening paragraph shows that stationarity alone does not make
the density constant.

### What the algebra of the ladder does and does not see {#sec-factor}

What the algebra cannot see comes first: two full-rank states with the same eigenvalues, one binding
and one not, give isomorphic algebras (Proposition 27(3)). The product state comes with a Hilbert
space: purify $\rho$ on a reference $R=\mathbb C^r$ at each rung, take the linear span of the vectors
that differ from the product $\Omega$ of purifications on finitely many rungs, and complete it (the
Gelfand–Naimark–Segal representation; $\pi(O)$ is the operator of an observable $O$). The weak
operator limits (convergence of every matrix element) of physical matrices form an algebra $M$; the
operators commuting with all of them, the *commutant* $M'$, are the weak limits of reference
matrices. A preparation is a measurement of the references, in infinite volume one in $M'$.

::: {.proposition #prop-commutant number="27" title="Preparations are measurements in the commutant; the type sees only the spectrum"}
([mc-infinite]{.node}, Statements 5–7; **accepted**; the correspondence is Halvorson's, Lemma 1 and
Theorem 1; the type table is Araki and Woods's and Connes's.)

1. On a fixed standard Borel label space (an interval, or sequences over a finite alphabet),
   labelled decompositions of $\omega$ correspond one to one, up to null sets, to measurements
   $Q$ with effects in $M'$, by $\int_C\eta_x(O)\,dq(x)=\langle\Omega,\pi(O)Q(C)\Omega\rangle$. A
   sharp state-labelled record gives a pure preparation exactly when its effects generate a
   commutative algebra that no larger commutative algebra in $M'$ contains (Tomita, Corollary 1, p. 93).
2. $M$ is a *factor*: only multiples of the identity commute with both $M$ and $M'$. For
   $D_0=\dim(A\otimes B)>1$ its *type* depends only on the eigenvalues of $\rho$ and its rank $r$: all
   bounded operators (type I$_\infty$) for a pure rung; a factor with a normalised trace and no minimal
   projections (type II$_1$) for $\rho$ flat of full rank; type II$_\infty$ for $\rho$ flat of rank
   $1<r<D_0$; type III$_\lambda$ or III$_1$ for unequal positive eigenvalues, according as the natural
   logarithms of the ratios of positive eigenvalues generate $(\ln\lambda)\mathbb Z$ or a dense subgroup of
   $\mathbb R$. At $D_0=1$ the algebra is the scalars.
3. There are two full-rank states on the same rung, with the same eigenvalues, one with $b>0$ and one
   with $b=0$; even their representations together with the product state are isomorphic. So **the
   factor and its type cannot detect binding.** With Alice's window algebras restored,
   $b_m=J_m/m-J_1$, $J_m$ the entropy reduction of @eq-kw.
:::

*Idea of the proof of item 3.* Take the flagged state $\zeta$ of Theorem 11, mix in a little of the
maximally mixed state to reach full rank, $\zeta_t=(1-t)\zeta+tI/\dim$; continuity keeps
$b(\zeta_t)\ge\Delta/8>0$ for small $t$. Put the same eigenvalues on a product basis: a separable
state, $b=0$. A unitary of one rung carries one to the other, and so intertwines the two product
states and their representations. ∎

**A source with memory.** Choosing once, with probability $p$, $0<p<1$, the ladder of Bell pairs and
otherwise that of $|00\rangle$ gives least mean density $p$ but operational cost one Bell pair per rung
([mc-infinite]{.node}, Statement 8; **accepted**; behind it, Matsumoto 2007, Theorem 2): an example
of a stationary non-product source where the two differ. For ergodic sources with stationary pure
preparations, whether they agree is open.

**On the house example.** Independent chord preparations give every window of every draw Alice
entropy $mF(|x|)$ exactly; all minima above are attained, $b=0$, $J_m=m[h_2(\tfrac{1+z}2)-F(|x|)]$.
With eigenvalues $(1\pm u)/2$, $u=\sqrt{x^2+z^2}$, the factor has type III$_{(1-u)/(1+u)}$ for
$0<u<1$; at the centre the support ladder gives II$_1$ and the physical rung II$_\infty$; on the rim,
I$_\infty$. For interior states the chord preparation measures each reference qubit in the two
complementary rank-one projections the chord's rays define; on the rim the reference is
one-dimensional and the only draw is the fixed product.

## What is known, what is ours, what is open {#sec-ledger}

Most of the ground here is older than the project. The entanglement cost is the regularised
formation (Hayden, Horodecki and Terhal, Theorem 1, Eq. (7)), and the same paper remarks (§I) that
"it might be more economical to produce the state $\rho^{\otimes n}$ all at once than it is to
produce its $n$ constituents one by one", which is binding in this account's words. Additivity of formation is
equivalent to the additivity questions for channels (Shor, Theorem 1; Matsumoto, Shimono and Winter,
Theorem 1, Eq. (7), which writes a channel capacity as an entropy minus a formation), and it fails
(Hastings, Theorem 1). The conjugate-function form of formation is Audenaert and Braunstein
(Eqs. (4)–(5)), and Pomeransky (Eqs. (6), (7), (9)) writes the conjugate as a maximum over pure
states of an expectation minus the cost; strong superadditivity is equivalent to subadditivity of
the conjugate under a Kronecker sum (Audenaert and Braunstein, Lemma 1, Eq. (9)).
Local additivity of the least output entropy, the flat case of Theorem 13, is Gour and Friedland
(Theorem 5), who call the non-additivity "a global effect of quantum channels" (abstract).
Christandl, Schuch and Winter (Lemma 8, Eqs. (12)–(13), the end of its proof, and Theorem 2) relax the purity of many
copies of the antisymmetric state to a linear programme over mixtures of two-fold products of one
pure state, states on a symmetric subspace, with a dual feasible point as certificate; they do not
use the language of bosons.

What these searches did not find stated elsewhere (`explore/prior-art/manycopy.md`; the search of
the citing literature was partial, so this is weak evidence): the ladder reading and its exact free
part; the uniqueness route to the one-plane test; the code window; the flag identity and the
conversion of a Bell-input gap into binding of one specified state; absence of downhill quadratic
directions at each fixed number of copies; the laboratory's stability proofs and qutrit fourth
moment; the two Bose spaces and their orders of limits; the window, infima and exponents of block
sources; infinite-volume attainment with an almost-sure lower bound. No priority is claimed for
any of it. No new value of $E_C$ is obtained. In the table, *proved* means in an
accepted node, *not found elsewhere* not found in that partial search, *old* a published result
reproved; *cited* is a refereed
paper read in its local copy; *preprint, checked* an unrefereed 2026 preprint checked here except
named steps; *preprint* unrefereed and not verified; then *numerical* and *open*.

| result | strength | node |
|-------------------------------|-------------------------------------|--------------------------------|
| Thm 1–2, Prop 3 | proved; ladder reading and equality cases not found elsewhere | mc-ladder |
| Prop 4: swap sign | proved, not found elsewhere | mc-ladder |
| Prop 5: house disc | cited; ladder form not found elsewhere | mc-ladder |
| Prop 6: mean field | proved from cited | mc-meanfield |
| Thm 7: one plane | proved; necessity old | mc-ladder |
| Prop 8: $b=0$ cases | cited | mc-ladder, mc-meanfield |
| $b=0$, two qubits | preprint, checked | mc-ladder |
| Prop 9: qutrits | cited; certificate not found elsewhere | mc-ladder |
| Prop 10: code window | proved, not found elsewhere | mc-meanfield |
| Thm 11: $b\ge\Delta/4$ | proved from cited | mc-meanfield |
| Prop 12 | proved, not found elsewhere | mc-meanfield |
| formula state of Prop 12 | conditional on a preprint | mc-meanfield |
| Thm 13: angle $R_n$ | proved, extends cited | mc-fluct |
| $b_2$ in Prop 9 | open | mc-ladder |
| uniform angle, flat case | open | mc-fluct |
| Props 14–15 | proved, not found elsewhere | mc-fluct, mc-renyi |
| §4.3 limits | cited; finite lift proved | mc-fluct |
| Prop 16, Thm 17 | proved; reduction old | mc-renyi |
| Prop 18(1) | cited | mc-renyi |
| Prop 18(2) | proved; vector old | mc-renyi |
| Prop 18(3) | not found elsewhere ($p\le4$); cited ($p\le2$) | mc-renyi |
| Prop 18(4) | proved, not found elsewhere | mc-renyi |
| onset $p_T$, $p_s$, $b_3=\frac23b_2$ | numerical | mc-renyi |
| purity $2^{-n}$, all $d$ | preprint | mc-renyi |
| Props 19–21 | proved, not found elsewhere; inequality cited | mc-bosons |
| Prop 22 | proved | bo-limits, mc-bosons |
| Props 23–24 | proved, not found elsewhere; rates cited | sh-rates-2 |
| Thm 25, Props 26–27 | proved; value, types cited | mc-infinite |
| field theory of volume | not claimed | — |

**Open questions.**

- Does the two-qutrit example of Proposition 9 have $b_2=0$?
- Is there a state with $b>b_2$? Can $b_{n+1}<b_n$ happen?
- Is there a binding state one can write down, proved without a preprint?
- Is there an open set of entangled states with $b=0$ beyond two qubits?
- Is the angle of Theorem 13 uniform in $n$; does one exist at flat contacts that are not square
  invertible?
- Is $m_2(p,d)=\min\{2,S_p(\Psi_T)\}$ for all $p,d$; is even $b^{(2)}_2(\alpha_4)=0$? Why is $p_s(3)=3$?
- What is the second-order term of $F_n-nE_C$ for mixed states?
- Infinite volume: the lower-limit problem for $E_C>0$; stationary pure attainment on $\mathbb Z$ when
  every $F_k/k>E_C$; density against operational cost for ergodic sources.

**Leads that failed.** Every atom of a binding preparation has $T>0$ (only the mean of $T$ must
exceed the saving). Mean field is one power at a fixed one-site mean (mixtures are needed,
Proposition 6). No explicit binding state is known (outdated, conditionally, by Proposition 12).
Hastings' Bell input is a "matrix" against a "vector" (the maximally entangled vector is the
identity under $|i\rangle\langle j|\leftrightarrow e_i\otimes\bar e_j$, a representation identity only;
[mc-meanfield]{.node}, Statement 8). Every new Schmidt
component costs a quadratic logarithm (false, @sec-second). Smooth costs lose stability at a finite
order on the antisymmetric support (Proposition 14). $T_p\ge0$ for Rényi costs (false for every
$p\ne1$, Proposition 16). At $p=2$ the laboratory is an eigenvalue problem (false for $d\ge4$). The
necessary boson exponent holds for every block source (refuted, @sec-rates).

**Measured against the user's bar.** On 2026-12-11 the user set the bar for a result to claim as new:
"a result that I would claim as new would be an application of rigourous large-N theory that
delivers a nontrivial statement about E_C", and added: "high-energy community understands a lot of
large-N stuff maybe that can be used to predict results we can then prove rigourously". By this bar
the account contains no such result yet. Proposition 6 controls uniformly averaged fixed-order linear interactions by mixtures of powers.
The fixed-size random-subset entropy after Proposition 10 tends at its minimum to $E_F$, even
when $E_C<E_F$. Theorem 13 excludes downhill quadratic directions at fixed $n$; its exclusion
angle needs extra hypotheses and has no proved uniform bound. Theorem 25 adds an attaining
preparation and an almost-sure bound without computing a new value of $E_C$. The large-$N$
question continues in `nodes/mc-largen.md`, accepted on 2026-12-11 (`dag.md`), which this account does not yet cover.

## Sources {.unnumbered #sec-sources}

Works are named where used; local copies are in `refs/` ("References fetched" in each node).
Unrefereed 2026 sources: Dong, Song, Ye, Adesso and Wang, arXiv:2611.40180; Fang, arXiv:2610.00187;
Dong et al., arXiv:2606.17729; Shou and Gorshkov, arXiv:2609.23946; Leung et al., arXiv:2607.15210;
X. Wang, two manuscripts (December 2026). Only the first two were checked here
(`explore/two-qubit-cost/referee.md`).
Further unrefereed 2026 preprints on additivity, read in their abstracts only and not used above:
Salek, Negari, Smith, Eisert and Leung, arXiv:2610.06758 (a fermionic two-mode Gaussian state under
parity superselection whose formation on two copies equals that on one); Adesso, arXiv:2608.01909
(formation is additive on tensor products of two-mode Gaussian states) and arXiv:2611.37222
(fermionic Gaussian states); Zhen, Zhu, Chen and Wang, arXiv:2608.31081 and arXiv:2609.18747
(non-additivity of the least output entropy, and of its Rényi versions at all orders).
