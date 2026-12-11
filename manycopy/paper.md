---
title: "Many copies as a lattice"
subtitle: "The entanglement of formation of many copies, read as a ladder of labelled sites: mean field, where it fails, how stable it is, a laboratory, two large numbers and infinite volume"
pagetitle: "Copies as a lattice"
version: "1.0"
date: "2026-12-11 (wave 6, first version)"
---

::: abstract
Preparing $n$ copies of a bipartite state $\rho$ costs at best $E_F(\rho^{\otimes n})$, and its rate per
copy is the entanglement cost $E_C(\rho)$. Read the copies as the labelled sites of a two-leg ladder.
The price of a pure ladder state splits exactly into the entropies of Alice's single sites minus their
*total correlation*; the on-site part costs exactly $nE_F(\rho)$, attained by product (mean-field)
preparations, so $b=E_F-E_C$ is a binding energy per site and **mean field is exact in the volume
exactly when formation is additive on copies of $\rho$**. One summed one-rung plane decides this at
each block length. By the theorems of Hastings and Shor mean field fails strictly for some states,
already on two sites, and few-site marginals cannot see why. At a fixed number of copies mean field
has no downhill quadratic direction for formation; a Rényi laboratory shows binding arriving by a
jump, another smooth cost goes soft. Bosons give a second large number, per site exact and across
whole rows exponentially slow; in infinite volume $E_C$ is a least entropy density of one infinite
state. Every statement is proved here or cited to the node that proves it.
:::

## The picture {#sec-picture}

One copy of a bipartite state gave this project a system with no space in it: $N$ bosons in $r$
modes, with $1/N$ in the role of Planck's constant and the pure states as its classical
configurations. That is quantum mechanics of a single site, a field theory in zero space
dimensions plus time. On rereading the whole project the user wrote:

> "the many copy case feels very suspiciously to me like a quantum field theory lurking in the
> background ... the case of a bipartite state led us to a 0+1 QFT. Many copies feels pretty much
> like a second dimension"

and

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
and $d=\min(\dim A,\dim B)$. Entropies are in bits. For a unit vector $\psi\in A\otimes B$,
$s(\psi)=S(\operatorname{Tr}_B|\psi\rangle\langle\psi|)$ is its entropy of entanglement. A
*preparation* of a state $\sigma$ is a probability measure $\mu$ on the pure states (rays) with
mean $\int|\psi\rangle\langle\psi|\,d\mu=\sigma$; the *entanglement of formation* $E_F(\sigma)$ is the
least mean of $s$ over preparations of $\sigma$, attained by a finite one ([rf-duality]{.node},
Statement 1). We write $F_n(\rho)=E_F(\rho^{\otimes n})$ and
$$
E_C(\rho)=\lim_{n\to\infty}\frac{F_n(\rho)}n=\inf_{n}\frac{F_n(\rho)}n ,
$$ {#eq-ec}
the entanglement cost of Hayden, Horodecki and Terhal (their Theorem 1, Eq. (7); [in-ecost]{.node}):
the number of Bell pairs per copy that preparing many copies needs.
:::

::: {.hyp #H2}
The **house example**. $|0_L\rangle=|00\rangle$, $|1_L\rangle=|11\rangle$, and
$\rho=(I+zZ+xX)/2$ on their span, with $x^2+z^2\le1$ and $Z,X$ acting on the logical letter: the
real two-qubit states on $\operatorname{span}\{|00\rangle,|11\rangle\}$, a disc. $h_2$ is the
binary entropy and
$$
F(u)=h_2\Bigl(\tfrac{1+\sqrt{1-u^2}}2\Bigr),\qquad E_F(\rho)=F(|x|)
$$ {#eq-house}
([rb-formation]{.node}, Statements 1 and 4; [qb-formation]{.node}, Statement 2; both **accepted**):
the cheapest preparation mixes the two ends of the chord $x=\text{const}$ through the state. The
diameter $\rho_s=(I+sX)/2$, $0\le s\le1$, is the *dial*; its centre $s=0$ is the *fair bit*, Alice
and Bob holding the same uniformly random bit.
:::

**Status words.** Each statement names the node that proves it in full, with its statement
number, and the node's status in `dag.md`: **accepted** means accepted after review by a model of
another provider. Every node cited here is accepted; `scratch/manycopy-paper/status.py` checks this
against `dag.md`. Every number below comes from a data file in `runs/` and is read off by
`scratch/manycopy-paper/numbers.py`.

### The price of a ladder {#sec-identity}

A pure state of $n$ copies is a unit vector $\Psi\in V^{\otimes n}$, a state of the two-leg ladder
$A^n=A_1\cdots A_n$ against $B^n=B_1\cdots B_n$. Its price is $s(\Psi)=S(A^n)_\Psi$. Write
$\tau_j$ for its state on rung $j$, $S_j(\Psi)=S(A_j)_\Psi$ for the entropy of Alice's site $j$, and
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
Alice's state $\gamma$ to the product of its marginals, so $T\ge0$ with the stated equality case.
Every preparation of $\rho^{\otimes n}$ lives on rays of $V^{\otimes n}$, where $s=\sum_jS_j-T$; so
@eq-I is the definition of $F_n$ rewritten.

**On the house example.** Every pure ladder is $\sum_wc_w|w\rangle_A|w\rangle_B$ over binary words
$w$ of length $n$: tracing either leg removes every off-diagonal word. So the letters
$W_1,\dots,W_n$ drawn with probabilities $|c_w|^2$ are Schmidt labels; the price is the Shannon
entropy $H(W_1,\dots,W_n)$, the site entropies are $H(W_j)$, and $T$ is the classical total
correlation of the letters ([mc-ladder]{.node}, Statement 9; **accepted**). Two perfectly
correlated fair letters have $T=1$.

### Mean field costs exactly $nE_F$ {#sec-free}

Drop the interaction: what does the on-site part $\sum_jS_j$ cost on its own? A *product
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

::: proof
::: {.step #t2-s1}
On every ray, $S_j\ge E_F(\tau_j)$, and $\int\tau_j\,d\mu=\rho$.

::: pf
A pure decomposition of $\tau_j$ has mean Alice entropy at most $S_j$, by concavity of the entropy.
Partial trace is linear, and the rung-$j$ marginal of $\rho^{\otimes n}$ is $\rho$.
:::
:::

::: {.step #t2-s3}
$\int\sum_jS_j\,d\mu\ge nE_F(\rho)$.

::: pf
By ⟨1⟩1 and Jensen's inequality for the convex roof $E_F$, $\int S_j\,d\mu\ge E_F(\rho)$. Sum over $j$.
:::
:::

::: {.step .qed}
::: pf
On a product ray $S(A^n)=\sum_js(\phi_j)$ and $T=0$; each site's marginal law of rays prepares
$\rho$ and so costs at least $E_F(\rho)$. Independent draws from an optimal one-copy preparation
have mean $\rho^{\otimes n}$ and attain $nE_F(\rho)$ in both minima.
:::
:::
:::

**The free minimisers are not all products** ([mc-ladder]{.node}, Statement 2): on every rung all
vectors of the support of $\tau_j$ must have the same state on $A_j$, so $T=0$ on Alice's leg while
Bob's sites may be entangled. Example: $\rho=|0\rangle\langle0|_A\otimes I_B/2$, $n=2$, Bob's two qubits
in a random Bell vector.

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
and the total saving $nb_n$ is superadditive: $(m+n)b_{m+n}\ge mb_m+nb_n$. Hence **mean field is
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
$nb_n$ is superadditive and Fekete's lemma gives $\lim b_n=\sup b_n=E_F-E_C$ by @eq-ec. For
@eq-saving integrate $s=\sum_jS_j-T$ and use $\int\operatorname{Tr}(W\tau_j)\,d\mu=\operatorname{Tr}(W\rho)=E_F$, and
$K\ge0$ because $S_j\ge E_F(\tau_j)\ge\operatorname{Tr}(W\tau_j)$.

So $b$ is the user's question in exact form: is the large-volume limit mean field? It is, for a
given $\rho$, exactly when formation is additive on its copies. This is a reformulation, not a new
criterion; the interest is in what it makes visible. The advisor's lead that every atom of a
binding preparation has $T>0$ was false: mixing a binding preparation half and half with a product
one keeps half the saving on atoms with $T=0$; only the *mean* of $T$ must exceed the saving.
Nor does large correlation imply binding: with Alice and Bob exchanged, the Bell-basis example above
has $\int T\,d\mu=2$ bits at an optimum with $b_2=0$. By Winter's continuity bounds (his Corollary 4;
[mc-ladder]{.node}, Statement 6) $b$ and each $b_n$ are continuous, so the states with $b>0$ form an
open set.

**On the house example.** $b_n=b=0$ for every $n$ and every state of the disc, so
$F_n=nF(|x|)$ (Proposition 5 below).

### Sites, not particles {#sec-sites}

Here is the first sign that the labels of the sites matter. Measure the purifying system instead
of preparing the state: give each rung a reference $R_j$ that purifies it. By the correspondence
between preparations and measurements ([fd-ensembles]{.node}, Statements 1–2), every preparation
of $\rho^{\otimes n}$ is the outcome of a rank-one measurement on $R_1\cdots R_n$, and conversely.
So $F_n$ is the least entanglement between the two legs that a measurement of the *third* leg can
leave behind; with $J(A^n\mid R^n)$ the largest decrease of Alice's entropy on learning the outcome
of a measurement of the references,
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
$n\ge3$ no complete measurement can be symmetric at all ([sh-reference]{.node}, "Derivation of the
obstruction"; **accepted**): that wave-2 verdict treated copies as particles. Sites keep their labels;
what can be made symmetric is the *law*, by a random relabelling of the rungs kept with the ray
([mc-ladder]{.node}, Statement 7).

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

![The two-rung dial at $s=0.6$. Blue circles: the mean on-site entropy above the product value (the on-site excess). Red squares: the mean total correlation $T$ recovered. Their vertical distance is what the rotated preparation pays above mean field; it is never negative on the house disc. Lines join the five sampled angles; data `runs/mc-ladder/examples.json`.](runs/mc-ladder/dial.svg){#fig-dial}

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
states. This section states that theorem in the corrected form our problem needs, says which of its
hypotheses the price breaks, and then gives the test that decides, state by state, whether mean field
is nevertheless exact.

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

*Idea of the proof.* Symmetrise an optimal state over the sites, purify it to a symmetric vector on
sites of dimension $d^2$ (Christandl, König, Mitchison and Renner, Lemma II.5), measure all sites but
one and draw a ray from the last site's conditional state: the law of that ray has exactly the right
mean, and its mixture of powers is within the stated trace distance of every $k$-site marginal
([bo-lastparticle]{.node}, Statements 1 and 4; **accepted**).

**A single power is not enough**, as the brief expected: for qubits, $h=-Z\otimes Z$, $\gamma=I/2$, the
fair mixture of the all-zero and all-one strings has energy $-1$, the only power $0$. On the house
example $h=+Z\otimes Z$ at $n=256$ saves $1/255$ against the bound $0.08002063$
(`runs/mc-meanfield/checks.json`). The closest prior result is Raggio and Werner's mean-field theorem
at positive temperature (their Theorems II.3–II.4).

**Which hypothesis the price breaks.** In @eq-I the whole block mean is fixed, so every linear
observable of the block has the same expectation under every preparation. The price is linear in
the law $\mu$ but not in the state: it is the entropy *conditioned on the label of the preparation*,
and not even a function of the few-site marginals of the rays (@sec-window).

### The one-rung test {#sec-plane}

Mean field has a potential: the Lagrange multiplier for fixing the rung state. By the duality of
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
$\rho^{\otimes n}$ ([rf-duality]{.node}, Statement 4): both planes touch every atom of a finite optimal
preparation with zero value and zero derivative there, so their difference kills those atoms, which
span $V^{\otimes n}$. Hence $H=\mathcal W$, and $\mathcal W$ lies under $s$. The last equivalence is
$s=\sum_jS_j-T$ rewritten.
:::
:::
:::

**What is old.** Necessity at a fixed state is Pomeransky's product-witness argument (§IV,
Eqs. (39)–(46)); the route through uniqueness is the node's. The pointwise inequality
$s(\Psi)\ge\sum_jE_F(\tau_j)$, *strong superadditivity* on pure states, implies the test; Audenaert and
Braunstein (Eq. (7), Lemma 1) give it for two blocks, and Pomeransky (Eqs. (33)–(34), (46)) shows
that universal additivity and universal strong superadditivity are equivalent. The ladder adds the
reading: $\mathcal W$ is the summed mean-field potential. To conclude $b=0$ the test must pass at
every $n$.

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
   $\|\rho-I/D_0\|_2\le1/\sqrt{D_0(D_0-1)}$, $D_0=\dim A\dim B$, which is separable (Gurvits and
   Barnum, Corollary 3).
2. States whose support has an *entanglement-breaking* partial trace on one leg: tracing out Bob on
   $V$ can be done by a measurement followed by preparing a state of Alice that depends on the
   outcome. Vidal, Dür and Cirac (their theorem, Eqs. (11)–(12), (16)) prove additivity with every
   companion; the house disc is their Example 1.
3. States on the totally antisymmetric subspace of $d-1$ systems of dimension $d\ge3$, one system
   against the rest: $F_n=n\log_2(d-1)$ (Matsumoto and Yura, Theorem 1 and Corollary 2; for $d=3$,
   Yura, Theorem 1).
4. Mixtures of the input states of least output entropy of a channel whose least output entropy is
   additive, carried to the image of the channel's isometry: the constant plane $W=S_{\min}I$ passes
   the test of Theorem 7. Matsumoto, Shimono and Winter (Example 5, Eq. (14)) and King (Theorem 1,
   Eq. (6)) give the unital qubit channels.

**Conditional on unrefereed preprints.** For two qubits, Dong, Song, Ye, Adesso and Wang
(arXiv:2611.40180, Theorem 1) prove strong superadditivity against any finite partner, hence $b=0$
for *every* two-qubit state; our referee's verdict is **checked except for named steps** (Hanner's
inequality, the Ruskai–Szarek–Werner normal form; `explore/two-qubit-cost/referee.md`). For
Bell-diagonal states Fang (arXiv:2610.00187, Theorem 7) gives a proof resting on a third preprint
(arXiv:2606.17729, Theorem 3.14).
:::

The mechanisms differ: in case 2 strong subadditivity with the measurement record pays for the
correlation, in case 3 a purity bound (Matsumoto–Yura, Lemmas 2–3), in case 4 the plane is
constant ([mc-meanfield]{.node}, Statement 7). Whether an open set of *entangled* states with $b=0$
exists beyond $2\times2$ is open in the literature we read.

### Two examples that are not settled {#sec-qutrit}

The cases above are exactly those in which a proof exists. Where none exists, a numerical search for
a saving is the honest test.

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

*Idea of the proof.* The plane $3\Phi+(\log_23-3)I$ lies under the price: for Schmidt probabilities
$\mu$ it reads $H(\mu)\ge(\sum_i\sqrt{\mu_i})^2+\log_23-3$, proved in the node on every triple with
equality exactly at the uniform triple and the permutations of $(\tfrac23,\tfrac16,\tfrac16)$; this is
Terhal and Vollbrecht's line (their Eq. (24), read off a figure there). Nine pure pairs with the
second spectrum and weight $\frac19$ average to $\rho$ (checked in exact arithmetic). The lower bound for
$F_2$ is concavity of the conditional entropy.

**Numerical.** A search over two-copy preparations on 81, 108 and 6561 atoms (21 runs, seeds 13,
37, 71, 103) found nothing below the product price 2.5032583348 bits per block; the best from a
non-product start was 2.5032586079 (`runs/mc-ladder/frames.json`). That proves nothing about the
minimum, whose proved lower end is 1.4967416652, or 2.4779088035 *conditional on Fang's preprint*
(Theorem 8, Proposition 12). None of the mechanisms of Proposition 8 applies. On the Bell-diagonal
benchmark $(0.90,0.05,0.03,0.02)$ a search found the mean-field price 1.4438561898 to $10^{-10}$
(`runs/mc-ladder/examples.json`); $b_2=0$ there conditional on Fang's Theorem 7
([mc-ladder]{.node}, Statement 11).

## Where mean field fails {#sec-failure}

### What a few sites cannot see {#sec-window}

On eight rungs of the house ladder there are two real pure states that agree on **every** set of
three whole rungs: there both are the product of the mixed logical state $I/2$, so Alice sees three
independent fair bits. On all eight rungs Alice's entropy is four bits in the first state and eight
in the second (@fig-window). An observable of few sites cannot tell them apart; the price can.

![On either eight-rung ladder the three shaded logical rungs are in the state $(I/2)^{\otimes3}$, and so is every other set of three rungs. The upper rail is Alice's. Reading her whole rail distinguishes the two states: four bits of entropy in one, eight in the other, so $T=4$ against $T=0$. Data `runs/mc-meanfield/checks.json`.](runs/mc-meanfield/eight-rung-window.svg){#fig-window}

::: {.proposition #prop-window number="10" title="Identical small marginals, an extensive difference in T"}
([mc-meanfield]{.node}, Statement 2; **accepted**.) For every odd $m\ge3$ put $n=2^m$ and
$D=2^{(m+1)/2}$. There are two real pure states on the house ladder of $n$ rungs whose reductions to
every set of fewer than $D$ whole rungs agree and are products of $I/2$, with total correlations
$n/2$ and $0$. Any function of all those marginals misses $T/n$ by at least $\tfrac14$ on one of them.
:::

*Idea of the proof.* Index the rungs by $m$-bit words and let $C$ be the Reed–Muller code, the truth
tables of binary polynomials of degree at most $(m-1)/2$: it has $2^{n/2}$ words, equals its own set
of parity checks, and every nonzero word has at least $D$ ones. The uniform superposition of
$|w\rangle_A|w\rangle_B$ over $w\in C$ has uniform diagonal reductions on fewer than $D$ rungs and
$T=n/2$; a real Hadamard on the $n/2$ check rungs makes all amplitudes of one modulus, $T=0$, without
changing small marginals. The node's check enumerates both codes: on eight rungs 16 words of least
weight 4 and $T=4$ against $0$; on 32 rungs 65,536 words of least weight 8 and $T=16$ against $0$
(`runs/mc-meanfield/checks.json`, exact integers).

So no theorem about bounded-order marginals captures $T$, and the naive repair, averaging $T_J/k$ over
random $k$-subsets, has a minimum tending to $E_F$ at fixed $k$ ([mc-meanfield]{.node}, Statement 3).
Yet binding needs no large blocks: once $F_2<2E_F$, independent pairs keep the same saving per site.

### Strict failure, unconditionally {#sec-hastings}

A *channel* takes states of one system to states of another, realised by an isometry into an output
and an environment followed by forgetting the environment; its least output entropy $S_{\min}$ is the
minimum over pure inputs. Hastings (Theorem 1, Eqs. (6)–(12)) proved that for some channel
$\Phi$ and its complex conjugate $\bar\Phi$ the least output entropy of the pair is strictly below the
sum of the two. Shor (Theorem 1, (i)$\Leftrightarrow$(iii)) proved that universal additivity of the
least output entropy is equivalent to universal additivity of formation for products of two
different states. Together: there are finite bipartite states $\alpha,\beta$ with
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
fails strictly, already on two sites**, and independent pairs carry the failure to every volume.
:::

::: proof
::: {.step #p11-s1}
A local flag costs the weighted mean.

::: pf
Flagged optimal preparations of $\alpha$ and $\beta$ give "$\le$". Conversely, in any pure preparation
of $\omega_p$ let Alice measure the flag on each atom: the branches are pure, those with flag $0$
average to $\alpha$, those with flag $1$ to $\beta$. Before the measurement Bob's state is the mixture
of his branch states, whose entropy is at least their mean by concavity; so the mean price does not
increase, and each branch family costs at least its roof.
:::
:::

::: {.step #p11-s2}
Two independent flags give four sectors.

::: pf
$\omega_p^{\otimes2}$ is a flagged mixture of $\alpha\otimes\alpha$, $\alpha\otimes\beta$, $\beta\otimes\alpha$, $\beta\otimes\beta$ with
probabilities $p^2,p(1-p),p(1-p),(1-p)^2$. By ⟨1⟩1, its formation is the weighted mean of theirs; the
two unlike sectors have the same formation (swap both legs, a local unitary).
:::
:::

::: {.step .qed}
::: pf
Subtract from $2E_F(\omega_p)$ and divide by two. With $\delta\ge0$ and $p=\tfrac12$,
$b_2\ge\Delta/4$; $b\ge b_2$ by Proposition 3.
:::
:::
:::

**On the house example** flags change nothing: a flagged mixture of two house states costs the
weighted one-copy value per site, and $\Delta=0$ ([mc-ladder]{.node}, Statement 9). This is the flagged
derivation of [sh-reference]{.node} (**accepted**); for $n$ draws,
$b(\omega_p)\ge pb(\alpha)+(1-p)b(\beta)$ ([mc-ladder]{.node}, Statement 5).

**How large, how small** (cited, from the local copies; natural logarithms converted to bits). Fukuda,
King and Moser (Proposition 3) bound the least number of unitaries for Hastings' threshold by
$3.9\cdot10^4$ and the least matrix size by $7.8\cdot10^{32}$, with a channel deficit above
$9.5\cdot10^{-6}/\ln2$ bits. Brandão and Horodecki (Theorem I) and Aubrun, Szarek and Werner (Theorem 1,
Proposition 3) give savings of order $(\ln q)/q$ at output size $q$; Belinschi, Collins and Nechita
(Theorems 1.2, 6.3) reach output size 183 in an asymptotic test. Unrefereed and not verified: Leung,
Lovitz, Nechita and Wu (Proposition VI.1) reach 182; Lovitz and Wu (Theorem 4.8) and Zhen, Zhu, Chen
and Wang (Theorem 2.1) give deterministic algorithms for every large size.

**A specified state, conditionally.** In September 2026 Shou and Gorshkov gave a channel by formula
whose two identical uses violate additivity at the Bell input (Theorem 1.1, Propositions 4.2–4.3;
an unrefereed preprint whose proof of the §3 estimates has not been checked in this project). The
node converts any such Bell-input gap into a formation bound for one specified state.

::: {.proposition #prop-sg number="12" title="From a Bell-input gap to binding of one state"}
([mc-meanfield]{.node}, Statement 5; **accepted**; the example **conditional on the Shou–Gorshkov
preprint**.) Let a channel $\Lambda$ from $d$ to $q$ dimensions have every output eigenvalue at least
$\eta/q$, put $L=\log_2(q/\eta)$ and let $P$ project onto the maximally entangled input
$d^{-1/2}\sum_i|ii\rangle$. If $2S_{\min}(\Lambda)-S(\Lambda^{\otimes2}(P))\ge g>0$, then for any
isometry $J$ realising $\Lambda$ the state $\omega=J(I/d)J^\dagger$ has
$$
b(\omega)\ge b_2(\omega)\ge\frac{g^2}{4Ld^2}.
$$
Conditional on Shou and Gorshkov's theorem, their channel with a little added noise gives a state
$\omega$ written by formula, on $\mathbb C^q\otimes\mathbb C^{dq}$ with $q=2^{32}$ and $d=3\cdot2^E$,
$E=5268390106224805281791998$, with
$$
b_2(\omega)>2^{-10536780212449610563584075}\ \text{bits}.
$$
:::

*Idea of the proof.* $E_F(\omega)$ is the least mean output entropy at mean input $I/d$. Filter each
product of atoms of an optimal one-copy preparation by $I-aP$ and give the missing weight
$(2a-a^2)/d^2$ to the Bell ray, which saves $g$; a cross-entropy bound controls the filtered atoms, and
$a=g/(2L)$ gives the bound. $\log_2$ of the bound is $-1.053678\times10^{25}$
(`runs/mc-meanfield/checks.json`, 100-digit arithmetic). The matrices of this state cannot be written
down in practice. On the house disc Theorem 11 and Proposition 12 are empty: $b=0$ there.

**The user's remark at its true strength.** For some states the large-*volume* limit is not mean
field: Theorem 11 is unconditional. In the other large number, the number $N$ of bosons that carry
one block, mean field is exact for every state ([bo-formation]{.node}, [bo-lastparticle]{.node};
@sec-bosons). So the failure belongs to the volume direction, and it already appears on two sites. What a field theory of the volume
direction would be is not claimed here. The advisor's further lead, that Hastings' Bell input is a
"matrix" against a "vector" and so explains the failure, was judged: the maximally entangled vector
is the identity matrix under $|i\rangle\langle j|\leftrightarrow e_i\otimes\bar e_j$, the trace direction
([mc-meanfield]{.node}, Statement 8; **accepted**), a representation identity and nothing more. Yaffe's
1982 abstract, the only source available, derives classical limits for vector *and* matrix models.

## Is mean field stable? {#sec-fluct}

The user suggested that "a whole bunch of large-N tooling, e.g. fluctuations, could have bite in
this case". The first tool is the second variation. Write
$$
G_n(\Psi)=s(\Psi)-\langle\Psi|\mathcal W|\Psi\rangle ,\qquad \Psi\in V^{\otimes n}\ \text{a unit vector},
$$ {#eq-G}
the price of a block ray minus the summed one-rung plane of Theorem 7; binding at $n$ sites is a
ray with $G_n<0$. A *contact* is a unit $\phi\in V$ where the plane touches, $\langle\phi|W|\phi\rangle=s(\phi)$:
the atoms of optimal one-copy preparations are contacts. At a product of contacts $G_n$ is zero and
has zero derivative in every direction, including the entangled ones, because entropy and plane add
over the rungs there ([mc-fluct]{.node}, Statement 1; **accepted**). Mean field is a critical point of the
many-site problem. Is it a local minimum, and can binding start softly, by a direction of negative
curvature, or only by a jump to a distant ray?

### What a small change costs {#sec-second}

Move a block ray along the great circle $\Psi(t)=\Psi\cos t+\Upsilon\sin t$, with $\Upsilon$ a unit vector
orthogonal to $\Psi$. Write $Z,Y$ for their coefficient matrices between the legs, $P,Q$ for the
projections onto the column and row spaces of $Z$, and $\ell=\|(I-P)Y(I-Q)\|^2$ (Frobenius norm):
the part of the change that opens new Schmidt components at first order. Then
([mc-fluct]{.node}, Statement 2; **accepted**)
$$
G_n(\Psi(t))=G_n(\Psi)+g_1t+\ell\,t^2\log_2(1/t^2)+q\,t^2+o(t^2),
$$
with $g_1$ and the finite coefficient $q$ given by divided differences of $-u^2\log_2u^2$ at the signed
singular values. A direction with $\ell>0$ costs more than any quadratic. The brief's lead that every
new Schmidt component costs such a logarithm was false: the direction
$Y=(|0\rangle\langle1|+|1\rangle\langle0|)/\sqrt2$ at $Z=|0\rangle\langle0|$ opens a weight $t^4/4+O(t^6)$ with no
logarithm. So stability is decided by the finite coefficient $q$ on the directions with $\ell=0$.

Two words for the one-copy problem. A contact is *stiff* if the one-rung slack $s-\langle W\rangle$ has
strictly positive second derivative in every direction there, and *square invertible* if its
coefficient matrix is square and invertible on the *active spaces*, the smallest Alice and Bob
subspaces that contain every vector of $V$.

::: {.theorem #thm-stable number="13" title="No soft mode for formation"}
([mc-fluct]{.node}, Statements 3 and 3a; **accepted**.) Under [H1]{.usehyp}, fix $n$ and a product
$x=\phi_1\otimes\cdots\otimes\phi_n$ of contacts.

1. Every finite quadratic coefficient of $G_n$ at $x$ is $\ge0$: mean field has no downhill direction
   at second order.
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
$\mathrm i$. A third-derivative bound and Taylor's formula give $R_n$; for identical rungs the proved
$R_n$ falls exponentially in $n$ (`reviews/mc-fluct.md`, round 2).

**What is old, what is new.** Gour and Friedland (Theorems 5, 7) proved local additivity of the least
output entropy of channels, which is the case of a constant plane; Ruskai and Yard (Theorem 9) allowed
a reference output. The node allows any supporting plane, adds strictness when both contacts are flat
and square invertible, gives explicit radii, and extends to $n$ sites. The radii are tiny: about
$5.4\times10^{-7}$ rad at a house state, between $6.3\times10^{-12}$ and $2.0\times10^{-7}$ rad at six
random supports of two qubits (`runs/mc-fluct/checks.json`), and they shrink with $n$. "A jump" is
a qualitative statement.

**On the house example** the plane is $W=(F(c)-cF'(c))I+F'(c)X$ at $|x|=c\in(0,1)$, with $F$ from
@eq-house, and the contacts are the two chord ends. With $k=2F'(c)/c>2/\ln2$, the two-site
half-Hessian at each of the four products of chord ends is diagonal ([mc-fluct]{.node}, Statement 9):

| change | real amplitude | imaginary amplitude |
|---|---:|---:|
| one rung | $k-2/\ln2$ | $k$ |
| both rungs | $2k-2/\ln2$ | $2k$ |

All six curvatures are positive; and here $G_n\ge0$ globally at every $n$, by Proposition 5.

**What it does not say.** It is about rays, not preparations: mixing a distant cheaper ray into a
product preparation with small weight lowers the price by a small amount. No angle uniform in $n$ is
proved. A support with unequal active dimensions, Hastings' random supports in
$\mathbb C^k\otimes\mathbb C^m$ with $k<m$ among them, is never square invertible; there the angle is
proved when the contacts are stiff and open when they are flat. Strict positivity of the change-both
block can fail in that case: on $V=|\Phi\rangle\otimes\mathbb C^2$, a Bell pair with a free qubit on
Bob's side, every block ray has $G_n=0$, because unitaries on Bob's free qubits move a product in a
normal direction at no cost ([mc-fluct]{.node}, "Unresolved"; there every angle works).

### Smooth costs can go soft {#sec-soft}

Replace the von Neumann price by the Rényi entropy of order $p>1$ of Alice's state,
$S_p(\sigma)=\log_2\operatorname{Tr}\sigma^p/(1-p)$ (@sec-renyi is the laboratory for it). Then the
logarithm in the expansion is gone and the quadratic coefficient can change sign. Both things
happen.

::: {.proposition #prop-wedge number="14" title="Two antisymmetric rungs: stable at every finite order"}
([mc-fluct]{.node}, Statement 5, and [mc-renyi]{.node}, Statement 9; both **accepted**.) Let $d\ge3$, $V=\wedge^2\mathbb C^d$ (the
antisymmetric vectors of $\mathbb C^d\otimes\mathbb C^d$) and $\rho=I_V/\dim V$. A simple wedge
$(|12\rangle-|21\rangle)/\sqrt2$ costs one bit at every order, and the two-rung product of two wedges
is a contact product. For every finite $p>1$ its half-Hessian has the eigenvalues
$\frac p{(p-1)\ln2}\times\{0,\tfrac12,1\}$, the zero modes being the rotations of the two wedge planes;
at every finite order the product is a strict local minimum modulo its orbit. Every ray within
$3/256$ rad of the orbit costs at least two bits for all $1\le p\le2$. At $p=\infty$ the product is
not a local minimum.
:::

*Idea of the proof.* The four occupied Schmidt weights stay $\tfrac14+O(t^2)$; all the curvature comes
from weight leaking out of them, which the antisymmetry makes diagonal in a basis of wedge pairs. The
radius comes from the polynomial slack $\tfrac14-\operatorname{Tr}\sigma^2$ with a third-derivative bound
and monotonicity of $S_p$ in $p$. At $p=\infty$ the direction
$(a_{13}\otimes a_{13}+a_{23}\otimes a_{23})/\sqrt2$, $a_{ij}$ the wedge of $|i\rangle,|j\rangle$, raises the
largest Schmidt weight above $\tfrac14$ at once.

Yet these supports bind: the *pairing vector* $\sum_{i<j}a_{ij}\otimes a_{ij}$, normalised, costs less
than two bits above an order of $4.782311$ at $d=3$, $3.397945$ at $d=4$, $2.934649$ at $d=5$ and
$2.702437$ at $d=6$ (`runs/mc-fluct/checks.json`; the same thresholds as the laboratory's trial
vector, @sec-renyi). So on this support binding cannot start softly at any finite order: the radius
above is uniform for $1\le p\le k$ at each integer $k$ (with $3m_k/(2k)^3$, $m_k=k4^{1-k}/2$, in
place of $3/256$), so cheaper rays cannot approach the product orbit as the order crosses a finite
onset. The brief's lead of a finite stability threshold was false. Which ray wins at the onset is
numerical (@sec-renyi).

::: {.proposition #prop-soft number="15" title="A support where binding starts softly"}
([mc-fluct]{.node}, Statement 4; **accepted**.) Let $u=|00\rangle$,
$v=(|11\rangle+|22\rangle+|33\rangle)/\sqrt3$ and $\rho=\tfrac12(P_u+P_v)$. For
$$
p_*=\frac{2\ln3}{2\ln3-1}<p\le p_0=\frac{\ln3}{\ln3-1}
$$
(numerically $1.835265$ and $11.1407$, `runs/mc-fluct/revision.json`) the product $u\otimes u$ has a
downhill direction for the Rényi price, and for $p_*\le p\le p_0$ preparations arbitrarily close to
the product preparation are cheaper. For $1<p<p_*$ the four products of contacts are strict local
minima.
:::

*Idea of the proof.* The plane $(\log_2 3)P_v$ supports the one-copy Rényi price up to $p_0$. At the
product $u\otimes u$, moving towards $v\otimes v$ by angle $t$ costs $\frac p{(p-1)\ln2}t^2$ in entropy and
gains up to $2\log_2 3\cdot t^2$ in the plane; the difference changes sign at $p_*$, and at $p_*$
itself a fractional power $s^{p_*}$ is already negative. A two-sign mixture of
$\sqrt{1-s}\,uu\pm\sqrt s\,vv$ restores the product mean. At $p=2$ and angle $0.05$ it saves
$1.7612\times10^{-4}$ bits per pair (`runs/mc-fluct/checks.json`).

So "binding is a jump" is special to the von Neumann price and to some supports; a smooth price can
go soft on one support and stay locally stable on another.

### Fluctuations in the three large numbers {#sec-fluctN}

Each large number of this account has a fluctuation theory; what it computes is this
([mc-fluct]{.node}, Statements 6–8; **accepted**).

- **Bosons.** For a price polynomial in the pure projector, the $N$-boson operator of
  [bo-lift]{.node} converges, on any fixed finite number of excitations out of a contact, to the
  quadratic oscillator of the Hessian of the slack. The theorems on the whole low spectrum (Nam and
  Seiringer, Theorem 4; Deleporte, Theorems A–B) need hypotheses the constrained lift does not meet,
  and entropy is not a polynomial. On the house disc the classical frequencies are
  $\sqrt{k(k-2/\ln2)}$ and, for the mode that changes both rungs, $\sqrt{2k(2k-2/\ln2)}$.
- **Copies.** Collective observables $n^{-1/2}\sum_jX_j$ of $\rho^{\otimes n}$ become a Gaussian field
  (Goderis, Verbeure and Vets, Theorem 3.1; Kahn and Guţă, Theorem 4.4). It describes the state, not
  its roof: isospectral states with different formation have the same field. For mixed states only
  $0\le F_n-nE_C\le\lfloor n/k\rfloor(F_k-kE_C)+F_m-mE_C$ is known, $m$ the remainder of $n$ by $k$; on
  the house disc $F_n=nE_F$ exactly.
- **Local dimension.** For random supports in $\mathbb C^k\otimes\mathbb C^m$, $m\to\infty$, the one-rung
  spectra have an exact limit and a paired-conjugate test vector saves $2S(x_*)-S(\gamma)\to h_2(t)$
  (Belinschi, Collins and Nechita, Theorems 5.2, 6.2–6.3); through Statement 1 of the node and the
  flag of Theorem 11 a strict saving gives binding. The house disc has fixed dimension.

## The laboratory: Rényi costs {#sec-renyi}

Binding for formation is known only in dimensions that cannot be written down (@sec-hastings). To
watch mean field fail on a small ladder, change the price. For a probability vector $q$ and an order
$p\in(0,\infty]$ the *Rényi entropy* is $H_p(q)=\log_2(\sum_iq_i^p)/(1-p)$, with the Shannon entropy at
$p=1$ and $H_\infty(q)=-\log_2\max_iq_i$; large $p$ sees only the largest weight. Price a pure state by
the Rényi entropy $f_p(\psi)=S_p(\operatorname{Tr}_B|\psi\rangle\langle\psi|)$ of Alice's state, take its roof
$R_p$ (so $R_1=E_F$), and define $F^{(p)}_n$, $b^{(p)}_n=R_p-F^{(p)}_n/n$ and $T_p=\sum_jS_{p,j}-S_p(A^n)$
as in @sec-picture.

::: {.proposition #prop-renyi-free number="16" title="What survives at every order"}
([mc-renyi]{.node}, Statement 2; **accepted**.) For every state $\rho$ and every $p\in(0,\infty]$:

1. The least cost of a product (mean-field) preparation is $nR_p(\rho)$, so $b^{(p)}_n\ge0$.
2. The free part is exact: every preparation of $\rho^{\otimes n}$ has mean $\sum_jS_{p,j}\ge nR_p(\rho)$.
3. The ladder identity $F^{(p)}_n=\min\int[\sum_jS_{p,j}-T_p]\,d\mu$ holds, but for every $p\neq1$ some
   vector of two rungs has $T_p<0$: Rényi "total correlation" is not a correlation.
:::

*Idea of the proof of 2.* For any Hermitian $H$ the state $\tau$ of a rung has a pure decomposition whose
atoms all have $\langle H\rangle=\operatorname{Tr}\tau H$ (conjugate a discrete Fourier basis by $\sqrt\tau$).
With $H=\sigma^{p-1}\otimes I$, $\sigma$ Alice's marginal, Hölder's inequality gives every atom Rényi
entropy at most $S_p(\sigma)$; so $R_p(\tau)\le S_p(\sigma)$, and convexity of $R_p$ over the rungs
finishes. The argument is the round-1 reviewer's, checked in the node.

**On the house example** item 3 is explicit: for
$\Psi=(|01\rangle_{A_1A_2}|01\rangle_{B_1B_2}+|10\rangle|10\rangle+|11\rangle|11\rangle)/\sqrt3$, with both rungs in
$\operatorname{span}\{00,11\}$, $T_p=2H_p(\tfrac13,\tfrac23)-\log_23$, negative exactly for $p>3$.

The laboratory is the antisymmetric state $\alpha_d=P_V/k$ on $V=\wedge^2\mathbb C^d$, $k=d(d-1)/2$, $d\ge3$:
"one fermion pair in $d$ modes", the state behind Werner and Holevo's counterexample to the
multiplicativity of output norms.

::: {.theorem #thm-lab number="17" title="In the laboratory the roof is a minimum"}
([mc-renyi]{.node}, Statements 3–5; **accepted**.) Let $U(d)^n$ act by $U_j\otimes U_j$ on rung $j$.

1. It acts irreducibly on $V^{\otimes n}$, so $\alpha_d^{\otimes n}$ is its only invariant state there, and
   $$
   F^{(p)}_n(\alpha_d)=m_n(p,d):=\min_{\Psi\in V^{\otimes n}}S_p(A^n)_\Psi .
   $$
2. Every antisymmetric vector has Alice weights in equal pairs, so $f_p\ge1$, with equality exactly on
   the simple wedges $u\wedge v$. Hence $R_p(\alpha_d)=1$ and $b^{(p)}_n(\alpha_d)=1-m_n(p,d)/n$.
:::

*Idea of the proof.* An operator commuting with the diagonal unitaries is diagonal in the basis
$e_{ab}=(|ab\rangle-|ba\rangle)/\sqrt2$, and permutations make the diagonal constant; by Burnside's theorem
the product group then acts irreducibly on $V^{\otimes n}$. The uniform average over the orbit of a
minimiser is an invariant state on $V^{\otimes n}$, hence the flat one, and every atom costs the least
price. An antisymmetric coefficient matrix has its singular values in equal pairs.

**On the house example** the same lemma holds for the local phases and the flip on
$\operatorname{span}\{00,11\}$: the orbit of $|00\rangle$ averages to the fair bit, whose roof is zero
for every order ([mc-renyi]{.node}, round-2 review).

Two copies are a contest between two vectors. *Mean field* puts a singlet in each rung,
$e_{12}\otimes e_{12}$, at two bits. The *trial vector* $\Psi_T=k^{-1/2}\sum_ie_i\otimes\bar e_i$, $(e_i)$ any
orthonormal basis of $V$, is proportional to $(1-F_{A_1B_1})|\Phi\rangle_{A_1A_2}|\Phi\rangle_{B_1B_2}$ with $F$ the
swap: a maximally entangled pair *along* each leg, antisymmetrised on each rung (Grudka, Horodecki
and Pankowski, Eq. (5)). Its Alice weights are $\frac{d-1}{2d}$ once and $\frac1{2d(d-1)}$ with multiplicity
$d^2-1$, so its cost $S_p(\Psi_T)$ is explicit and falls with $p$; it crosses two bits at a unique order
$p_T(d)>2$, Werner and Holevo's $4.7823$ at $d=3$.

::: {.proposition #prop-lab-two number="18" title="Two copies in the laboratory"}
([mc-renyi]{.node}, Statements 6–8 and "Three copies"; **accepted**.)

1. At $p=\infty$: $m_2=\log_2\frac{2d}{d-1}$, attained by $\Psi_T$ (known: Vollbrecht and Werner §IV.A;
   Zhu, Chen and Hayashi, Proposition 21).
2. $b^{(p)}_2(\alpha_d)>0$ for every $p>p_T(d)$. The binding is non-decreasing in $p$; its onset
   $p^*(d)$, the infimum of the binding orders, satisfies $p^*\le p_T$.
3. For qutrits, $b^{(p)}_2(\alpha_3)=0$ for all $p\le4$ (a fourth-moment bound), and
   $b^{(p)}_n(\alpha_3)=0$ at every $n$ for $p\le2$ (Matsumoto and Yura, Lemma 3; Christandl, Schuch
   and Winter, Corollary 10).
4. $b^{(p)}_3\ge\frac23b^{(p)}_2$ and $b^{(p)}\ge b^{(p)}_2$.
:::

*Idea of the proof.* Item 1: the largest Schmidt weight of a vector of $V\otimes V$ is at most the
largest overlap $\langle\alpha\otimes\beta|P|\alpha\otimes\beta\rangle$ with the projection $P$ onto $V\otimes V$, by
Cauchy–Schwarz. Item 2: $\Psi_T$ is an explicit vector below two bits. Item 3: on $d=3$ every
vector of $V$ is a wedge and $U\mapsto\wedge^2U$ fills $U(3)$, which reduces the fourth moment to a few
parameters. Item 4: a two-copy minimiser times a one-copy minimiser costs $m_2+1$.

**On the house example** the flat state is the fair bit, whose roof is zero at every order, so there
is nothing to bind; whether the Rényi roof is additive elsewhere on the house disc is not examined
in the nodes.

Lower bounds for $d\ge4$ come from Christandl, Schuch and Winter's linear programme for the purity
(Lemmas 7–9), with a factor of two in their Eq. (15) corrected and all 18 optima certified in exact
arithmetic (`runs/mc-renyi/ppt_lp.json`): $-\log_2\zeta_2=2$ at $d=3$ but $1.9175$ at $d=4$, so even
$b^{(2)}_2(\alpha_4)=0$ is open.

![The laboratory: the proved interval for the two-copy binding $b_2=1-m_2/2$ against the order $p$.
Lines: the lower end, from the cheaper of the two explicit vectors, for $d=3,4,6,8$; bands: the whole
interval for $d=3$ and $d=8$, its upper end a proved lower bound on $m_2$. The lower end is zero up
to $p_T(d)$ and positive after it. Data `runs/mc-renyi/twocopy_d<d>.json`; script
`manycopy/figures/lab_binding.py`.](figures/lab-binding.svg){#fig-lab}

**How binding arrives** (numerical, [mc-renyi]{.node}, Statement 10). On a grid of 50 orders for each
$d=3,\dots,8$, with 12 to 17 starts per order, the least cost found equals
$\min\{2,S_p(\Psi_T)\}$ to within $1.1\times10^{-13}$ (`runs/mc-renyi/tables.md`, Table 3): numerically
$p^*=p_T$. The mean-field point stays a strict local minimum modulo its orbit at every finite order
(Proposition 14), and the trial vector becomes a local minimum at an order $p_s(d)<p_T(d)$. Between
the two both are local minima; at $p_T$ they tie; above it the trial vector is cheaper. The overlap
of the cheapest vector with the nearest product drops from $1$ to $1/k$. In the words of physics
this is a first-order transition from bonds *within* rungs to bonds *between* rungs, and no soft mode
announces it.

| $d$ | $p_T(d)$ | $p_s(d)$ | $b_2$ at $p=\infty$ |
|---:|---:|---:|---:|
| 3 | 4.782311 | 3.0000 | 0.2075 |
| 4 | 3.397945 | 2.0000 | 0.2925 |
| 5 | 2.934649 | 1.7147 | 0.3390 |
| 6 | 2.702437 | 1.5886 | 0.3685 |
| 7 | 2.562872 | 1.5211 | 0.3888 |
| 8 | 2.469705 | 1.4807 | 0.4037 |

($p_T$ and $b_2(\infty)$ from closed forms, $p_s$ numerical; `runs/mc-renyi/twocopy_d<d>.json` and
`trial_branch.json`. Why $p_s(3)=3$ and $p_s(4)=2$ to the tolerance is unexplained.)

**The binding vector, read on the ladder.** $\Psi_T$ makes Alice's sites maximally mixed, raising the
free part by $2(\log_2d-1)$, and the correlation $T_p=2\log_2d-S_p(\Psi_T)$ along the leg gains more:
it entangles the sites of each leg, which the price does not charge.

**Three copies and beyond.** At $d=3,4,5$ on fourteen orders the best three-copy vector found costs
$\min\{3,S_p(\Psi_T)+1\}$ (`runs/mc-renyi/threecopy_d<d>.json`), so $b_3=\frac23b_2$ is the candidate;
only $b_3\ge\frac23b_2$ is proved. Whether $b^{(p)}>b^{(p)}_2$ anywhere is open. Two December 2026
manuscripts of X. Wang, unrefereed and not verified here, claim the purity bound $2^{-n}$ on all
antisymmetric ladders (which would give $b^{(p)}_n=0$ for $p\le2$, every $d$ and $n$) and the
three-copy value at $p=\infty$, $d=3$; nothing above rests on them.

## Two large numbers {#sec-bosons}

One copy carried a large number of its own: $N$ bosons, each a copy of the pair, with $1/N$ in the
role of Planck's constant. With many copies there are two large numbers, $N$ and the volume $n$.
Put the $n$ sites in a row and stack $N$ such rows: a grid of $N\times n$ pairs, one pair at each
place. A *column* is the $N$ pairs of one site; a *row* contains one pair from every site. Bosons
can be made identical in two ways. Exchange the pairs within each column, each column separately:
then site $j$ holds $N$ bosons in the $r$ modes of $V$, an ordinary lattice Bose gas with $nr$
modes. Or exchange whole rows only: then each boson is a whole row, a chain of $n$ pairs, with $r^n$
modes. The first space lies inside the second.

::: {.hyp #H6}
[H1]{.usehyp}, with $n,N\ge1$. $\mathcal K_{N,n}=(\operatorname{Sym}^NV)^{\otimes n}$ (each column
symmetric) and $\mathcal H_{N,n}=\operatorname{Sym}^N(V^{\otimes n})$ (whole rows symmetric). A state
on either space is *feasible* when one whole row is in the state $\rho^{\otimes n}$.
$q=\min(\operatorname{rank}\rho_A,\operatorname{rank}\rho_B)$.
:::

**The reading.** Permutations of Alice's $N$ copies of a system split her space into blocks, one
for each *permutation type* $\lambda$ (a list of decreasing row lengths adding up to $N$), on which
the permutations act irreducibly in $f^\lambda$ dimensions: no proper subspace of those dimensions
is left invariant by all of them (for $N=2$ the two types are the symmetric and antisymmetric
subspaces, both with $f^\lambda=1$). Measuring the type and paying $(\log_2f^\lambda)/N$ bits per row
is the *Schur yield* $M_N$ of [bo-schur]{.node}: on a condensate $\psi^{\otimes N}$ it reads $s(\psi)$
up to an error $\delta_N(q)$ that vanishes like $\log N/N$, and its least mean over $N$-boson states
whose one-boson state is $\sigma$ is the *Schur level* $L_N^S(\sigma)$, which tends to $E_F(\sigma)$
([bo-formation]{.node}, Statement 1; **accepted**). On the grid Alice can read each column
separately and add, or read whole rows at once.

**The smallest example.** Put two Bell pairs side by side ($n=2$) and make three identical rows
($N=3$), a product of condensates. Read column by column, Alice's yields add up to $\tfrac13$ bit
per row; read as three whole rows, they give $\tfrac5{24}$ (exact, `runs/mc-bosons/exact.json`).
Even with no entanglement between the sites, one permutation measurement on whole rows loses
something.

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
$\tau_j$ is pure, that is, when site $j$ factors from the rest. Count occupations for the dimensions. ∎

**On the house example** the two dimensions are $(N+1)^n$ against $\binom{N+2^n-1}N$: at two sites
$9$ against $10$ for $N=2$, $16$ against $20$ for $N=3$, $25$ against $35$ for $N=4$
(`runs/mc-bosons/exact.json`).

::: {.proposition #prop-interaction number="20" title="The interaction is an operator with a sign"}
([mc-bosons]{.node}, Statement 2; **accepted**; the operator inequality is Christandl and
Mitchison's, their Eq. (37).) Let $M_N^{(A_j)}$ read the type of column $j$ on Alice's side and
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
and at fixed $n$ both tend to $nE_F(\rho)$ as $N\to\infty$, with an explicit error of order
$\log N/\sqrt N$ per site. On the larger space $\mathcal H_{N,n}$ the whole-row reading tends to
$F_n(\rho)$ instead. **The difference between the two limits, per site, is exactly the binding
energy $b_n(\rho)$.**
:::

*Idea of the proof.* A product of $n$ one-site minimisers is feasible on $\mathcal K$, and each
column of a feasible state is feasible for its site: so $\Sigma=nL_N^S(\rho)$. Proposition 20 and the
inclusion give the sandwich. The rate splits $N$ particles into groups of $\lfloor\sqrt N\rfloor$ and
rounds each with the sharpened last-particle estimate ([bo-lastparticle]{.node}, Statement 4),
which needs no lower bound on the eigenvalues of $\rho$. On $\mathcal H$ the whole row is one
particle with one-particle state $\rho^{\otimes n}$, and [bo-formation]{.node} applies to it.

So the user's "large-$N$ limit" is mean field in the direction of the particles: with independent
column symmetry, *no* binding survives the limit $N\to\infty$. Binding lives only in the whole-row
space, where a boson is a chain of sites. At one site the rate $O(\log N/\sqrt N)$ improves the
accepted cube-root rate of [bo-formation]{.node}. The literal last-particle recipe fails on columns
(it can leave the remaining row entangled across sites); measuring whole columns and correcting
locally works ([mc-bosons]{.node}, Statement 4).

**On the house example** $E_F=E_C=F(|x|)$, so the two limits agree. At the mixed point $x=\tfrac12$,
$z=0$, with $N=3$ and two sites the three levels are strictly ordered,
$L_3^S(\rho^{\otimes2})<J_{3,2}<\Sigma_{3,2}=(3-\sqrt5)/12$, numerically $0.058571<0.059102<0.063661$
bits per row; the first two are certified by rational enclosures of algebraic numbers
(`runs/mc-bosons/exact.json`; [mc-bosons]{.node}, Statement 7).

### Volume against Planck's constant {#sec-volume}

Now let both numbers grow. Divide every reading by $n$, bits per site.

::: {.proposition #prop-limits number="22" title="The limits do not commute"}
([mc-bosons]{.node}, Statement 6, and [bo-limits]{.node}, Statements 1–5; both **accepted**.)
Under [H6]{.usehyp}:

1. For the whole-row reading on $\mathcal H$: $N\to\infty$ first, then $n\to\infty$, gives $E_C(\rho)$;
   the other order gives $0$, because every reading is at most $c_N=(\log_2N!)/(2N)\le\frac12\log_2N$
   per row, as $f^\lambda\le\sqrt{N!}$ for every type.
2. For the whole-row reading on $\mathcal K$: the first order gives $E_F(\rho)$, the other $0$. For the
   sum of the column readings both orders give $E_F(\rho)$.
3. For a pure $\psi$ and $\log_2N(n)/n\to\gamma$, the reading per site tends to $\min\{s(\psi),\gamma/2\}$.
4. The least exponent $\liminf\log_2N/n$ that recovers $E_C$ on $\mathcal H$ lies in
   $[2E_C,\ \log_2r+2\log_2q]$; on $\mathcal K$ the least exponent that recovers $E_F$ lies in
   $[2E_F,\ 2\log_2q]$; for a pure state it is $2s(\psi)$.
:::

*Idea of the proof.* Item 1 is the cap $c_N$ and @eq-ec; item 3 is concentration on the pure
condensate ([bo-limits]{.node}, Statement 3); item 4 combines the cap with an error bound in which $N$
must beat $r^nq^{2n}$.

**On the house example** ([bo-limits]{.node}, Statement 5): $2F(|x|)\le\gamma_*\le2$, about $4^n$
bosons suffice; at a pure point of population $t$ the crossover is $\min\{h_2(t),\gamma/2\}$. The
volume wins over the particles unless their number grows exponentially in the volume. The
double-scaling parameter is $\log_2N/n$.

### What a source of boson blocks gives {#sec-rates}

A *source* draws a pure state $P$ of the pair from a law $\mu$ and emits $N$ pairs all in the state
$P$: the block $\Gamma_N[\mu]=\int P^{\otimes N}d\mu(P)$, a mixture of condensates. Let it toss a fair
coin between the product $|00\rangle$ and the Bell vector $(|00\rangle+|11\rangle)/\sqrt2$. Its pairs carry
half a bit of entanglement on average. Given many independent blocks, Alice and Bob can distil about
half a Bell pair per pair. Given a single block, they do not know which state they got: a guaranteed
yield is $0$, and a preparation that must be right in both cases costs $1$. The three numbers
$0,\tfrac12,1$ are the least, the mean and the largest entanglement that the source draws, and that
holds for every source and every operational rate ([sh-rates-2]{.node}, Statements 1–2;
**accepted**).

Here the operational rates are the usual ones: *distillable entanglement* $E_D$ is the number of
Bell pairs per copy that local operations and classical communication can extract with vanishing
error, $D_\to$ the same with messages from Alice to Bob only, and the cost $E_C$ the number of Bell
pairs per copy they need to prepare the copies; $D_\to\le E_D\le E_C\le E_F$.

::: {.proposition #prop-sources number="23" title="Every rate of a block source is its mean entropy"}
([sh-rates-2]{.node}, Statements 1 and 3; **accepted**.) For independent copies of the block
$\Gamma=\Gamma_N[\mu]$, with $\bar s=\int s\,d\mu$,
$$
\bar s-\varepsilon_N\le\frac{D_\to(\Gamma)}N\le\frac{E_D(\Gamma)}N\le\frac{E_C(\Gamma)}N\le\frac{E_F(\Gamma)}N\le\bar s,
$$
with $\varepsilon_N\le\min\{r-1,\ q^2-1\}\log_2(N+1)/N$,
whatever $\mu$ and the eigenvalues of $\rho$. Minimised over sources with one-pair state $\rho$, each
of the four rates per pair tends to $E_F(\rho)$, in this order of limits: repetition inside the
rate, then the infimum over blocks, then $N\to\infty$. In the other order (one block, then the
infimum) distillation gives the least entanglement on the support, $0$ whenever $V$ contains a
product vector, and cost gives the least largest entanglement of a preparation, $\ge E_F$
([sh-rates-2]{.node}, Statement 4).
:::

![The coin source, $\bar s=\frac12$, read with repeated blocks of $N$ pairs. Two lower bounds on the distillable entanglement per pair: hashing (circles) and Alice's type measurement with no message (squares). Both stay under the mean entropy (line at $\frac12$) and close the window of Proposition 23, whose lower edge $\bar s-\log_2(N+1)/N$ is the dashed curve. Exact spectra and type probabilities at eleven values of $N$; data `runs/sh-rates/check_sh-rates.json`.](figures/coin-rates.svg){#fig-coin}

At the coin source the hashing bound is $0.468525$ at $N=4$ and within $10^{-9}$ of $\tfrac12$ at
$N=32$ and $64$, much faster than the window's edge; the type measurement alone gives $0.445566$ at $N=64$
(@fig-coin). Now let one boson carry a whole block of $n$ uses, $V^{\otimes n}$ and $\rho^{\otimes n}$
in place of $V$ and $\rho$, as in @sec-volume, and write $q_N(\rho^{\otimes n})$ for the least rate
per particle over all feasible bosonic blocks.

::: {.proposition #prop-exponent number="24" title="How many bosons a block of uses needs"}
([sh-rates-2]{.node}, Statements 6 and 7; **accepted**.) Let $\rho$ live on a correlated support
$\operatorname{span}\{|i\rangle|i\rangle\}$, as the house disc does, and $d(\rho)=S(\rho_B)-S(\rho)$. For
distillation ($D_\to$ or $E_D$):

1. one boson gives $d(\rho)$ per use, $d(\rho)=E_D(\rho)$, and so does every subexponential
   $N(n)$;
2. if the infimum $q_{N(n)}(\rho^{\otimes n})/n$ over sources tends to $E_C(\rho)$, then
   $\liminf_n\log_2N(n)/n\ge E_C(\rho)-d(\rho)$;
3. on the house disc $N=2^n$ suffices for all four rates;
4. **a chosen source needs no exponent**: at $s=\tfrac12$, for every $n$ a source of real rays with
   one-pair state $\rho_s^{\otimes n}$ reaches $F(\tfrac12)=E_C(\rho_s)$ per use per particle exactly,
   with two bosons.

On the house disc,
$D_\to=E_D=h_2(\tfrac{1+z}2)-h_2(\tfrac{1+|\mathbf r|}2)\le F(\sqrt{x^2+y^2})=E_C=E_F$, with equality
on the axis $x=y=0$ and on the pure states, and strict inequality at every mixed state off the axis.
:::

*Idea of the proof.* On a correlated support $d$ is the exact one-way rate of Devetak and Winter
(their Theorem 10) and also an upper bound; $N$ bosons change it by at most $\log_2(N!)/(nN)$ per use.
Item 4 mixes the two-boson Bell source, $0.59436094$, with a flat source, $0.29456522$, with weight
$\lambda_*=0.5788810946$ to hit $F(\tfrac12)=0.35457890$; a tensor construction gives $0.3545789027$ at
$n=1,2,3$ (`runs/sh-rates/check_sh-rates.json`).

The node's first version claimed the exponent of item 2 for every block; the reviewer refuted it
with the Bell source above. The exponent bounds the *infimum over sources*: at $s=\frac12$ it lies in
$[0.1658570271,\,1]$. Neither $E_D$ ($0.1887218755<E_F$ at $s=\frac12$) nor, by Theorem 11, $E_C$ is a
convex roof ([sh-rates-2]{.node}, Statement 5).

## Infinite volume {#sec-infinite}

At the centre of the house disc a source can toss a coin on every rung and prepare $|00\rangle$ or
$|11\rangle$: once Alice sees the coins she knows her whole string, and her leg costs nothing. The same
density matrices, on every finite stretch of rungs, arise if the coins choose between
$(|00\rangle\pm|11\rangle)/\sqrt2$ instead: now Alice's leg carries one bit per rung even after she
sees the coins. The infinite product state fixes every experiment on finite stretches; a
preparation says which story produced them. This section makes "the cheapest story for the whole
infinite ladder" precise, and finds that its price per site is $E_C$.

**The infinite ladder in plain terms** ([mc-infinite]{.node}, Statement 1, standard). The rungs are
indexed by $j\in\mathbb Z$. An observable of a finite stretch $I$ is a matrix on $(A\otimes B)^{\otimes I}$,
extended to longer stretches by identities; the completion of all of them in the operator norm is
the *quasi-local algebra* of the ladder. A state of the infinite ladder is the same thing as one
density matrix $\eta_I$ for every finite stretch $I$, consistent under partial trace; the product
state $\omega$ has $\omega_I=\rho^{\otimes I}$. A *decomposition* of $\omega$ is a probability measure
$\mu$ on these states whose mean is $\omega_I$ on every stretch; it is a *preparation* when its draws
are pure (not a mixture of two different states) with probability one. Purity concerns the whole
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
$\bar s_A=E_C(\rho)$ almost surely.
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
Each draw is pure and the mean is $\omega$. After $k$ blocks Alice's entropy is a sum $Y_k$ of
independent terms of means $F_i$ and sizes at most $iL$; Chebyshev along $k=j^2$ and monotonicity give
$Y_k/t_k\to E_C$ almost surely, $t_k=k(k+1)/2$, and an unfinished block is $o(t_k)$.
:::
:::

::: {.step .qed}
::: pf
Conditioned on an event $C$ of positive probability, the mean state agrees with $\omega$ within
$\epsilon$ on every stretch outside some $[-k,k]$ (it is a vector state of the representation of
@sec-factor). Winter's continuity bound (his Corollary 4) and reverse Fatou give
$\mathbb E[\bar s_A\mid C]\ge E_C$; take $C=\{\bar s_A<E_C\}$.
:::
:::
:::

The number is Hayden, Horodecki and Terhal's; what the theorem adds is one preparation of the
infinite ladder that attains it with an ordinary limit, and the almost-sure lower bound. It gives no
new value of $E_C$ and no new criterion for binding. The entanglement of Alice's window with the rest
need not be a boundary term: pairing Alice's qubits at $j$ and $1-j$ in random Bell vectors, with Bob
fixed at $|0\rangle$, gives $a_m=m$ on $[1,m]$ and zero on $[1-m,m]$ ([mc-infinite]{.node}, remarks
after Statement 2).

::: {.proposition #prop-stationary number="26" title="Translation-invariant preparations"}
([mc-infinite]{.node}, Statements 3 and 4; **accepted**.) Call a law *stationary* if shifting every
draw by one rung leaves it unchanged, and *ergodic* if moreover every shift-invariant event has
probability $0$ or $1$.

1. On the two-sided ladder $\mathbb Z$, every stationary decomposition has an almost sure entropy
   density $s_A=\lim a_m/m\ge E_C$, constant for ergodic laws; the infimum of $\int s_A\,d\mu$ over
   stationary ergodic preparations is $E_C(\rho)$, attained when $F_k/k=E_C$ for some $k$, in
   particular whenever $b(\rho)=0$.
2. On the half-ladder $\{1,2,\dots\}$ the shift discards the first rung. A stationary *pure*
   preparation is almost surely a product of single-rung pure states, so its least mean density is
   $E_F(\rho)$, not $E_C(\rho)$; stationary ergodic decompositions with mixed draws still reach
   $E_C(\rho)$ in the infimum. **Purity changes the stationary half-ladder answer exactly when
   $b(\rho)>0$.**
:::

*Proof of item 2.* If a draw and its shift are both pure, each effect $C$ on the first rung defines
the positive functional $Y\mapsto\eta(C\otimes Y)$ on the tail, dominated by the pure tail state and
therefore a multiple of it: the first rung factors off, and is pure. Stationarity gives a single
event of probability one on which this holds after every shift. A product of single-rung rays
costs the sum of their entropies, and each rung's law prepares $\rho$. ∎

Item 1 rests on Kingman's subadditive ergodic theorem (Steele's statement, Eq. (1.1)); a fair coin
between the two stationary preparations of the opening paragraph shows that stationarity alone does
not make the density constant.

### What the algebra of the ladder does and does not see {#sec-factor}

The product state comes with a Hilbert space: attach a reference $R=\mathbb C^r$ to each rung,
purify $\rho$ there, and take all vectors that differ from the product of purifications on finitely
many rungs (the representation of Gelfand, Naimark and Segal for $\omega$). Matrices of the
physical rungs act on it; their limits form an algebra $M$, and the operators commuting with all of
them, the *commutant* $M'$, are exactly the limits of reference matrices. In finite volume a
preparation is a measurement of the references; in infinite volume the same holds with $M'$ in
place of the references.

::: {.proposition #prop-commutant number="27" title="Preparations are measurements in the commutant; the type sees only the spectrum"}
([mc-infinite]{.node}, Statements 5–7; **accepted**; the correspondence is Halvorson's, Lemma 1 and
Theorem 1; the type table is Araki and Woods's and Connes's.)

1. Labelled decompositions of $\omega$ correspond one to one, up to null sets, to measurements
   $Q$ with effects in $M'$, by $\int_C\eta_x(O)\,dq(x)=\langle\Omega,\pi(O)Q(C)\Omega\rangle$. A
   sharp state-labelled record gives a pure preparation exactly when its effects generate a
   commutative algebra that no larger commutative algebra in $M'$ contains (Tomita, Corollary 1, p. 93).
2. $M$ is a *factor*: only multiples of the identity commute with both $M$ and $M'$. Its *type*
   depends only on the eigenvalues of $\rho$ and on whether it has a kernel: all bounded operators
   (type I) for a pure rung on a larger space; a factor with a normalised trace and no minimal
   projections (type II$_1$) for $\rho$ flat on all of $A\otimes B$; type II$_\infty$ for a flat state with a
   kernel; type III$_\lambda$ or III$_1$ for unequal eigenvalues, according as the logarithms of their
   ratios generate $(\ln\lambda)\mathbb Z$ or a dense subgroup of $\mathbb R$.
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

**A source with memory.** Choosing once, with probability $p$, the ladder of Bell pairs and otherwise
that of $|00\rangle$ gives least mean density $p$ but operational cost one Bell pair per rung
([mc-infinite]{.node}, Statement 8; **accepted**): for stationary sources that are not products the two
differ.

**On the house example.** Independent chord preparations on every rung give every window of every
draw Alice entropy $mF(|x|)$ exactly; all the minima above are attained, $b=0$, and
$J_m=m[h_2(\tfrac{1+z}2)-F(|x|)]$. The eigenvalues are $(1\pm u)/2$, $u=\sqrt{x^2+z^2}$: for $0<u<1$ the
factor has type III$_{(1-u)/(1+u)}$; at the centre the support ladder gives II$_1$ and the physical
four-dimensional rung II$_\infty$; on the rim the physical factor is of type I$_\infty$. The chord
preparation is the independent measurement, on each reference qubit, of the two complementary
projections that the chord's two rays define.

## What is known, what is ours, what is open {#sec-ledger}

Strength words: *proved* (in an accepted node of this project, on the page or cited by statement);
*cited* (a refereed paper, read in its local copy); *preprint, checked* (an unrefereed 2026 preprint
checked here except for named steps); *preprint* (unrefereed, not verified); *numerical*; *open*.
Every node named is **accepted** in `dag.md`.

| result | strength | node |
|---|---|---|
| Thm 1–2, Prop 3: ladder, free part, $b$ | proved | mc-ladder |
| Prop 4: swap sign costs $\tfrac12$ | proved | mc-ladder |
| Prop 5: house disc, $b=0$ | proved | mc-ladder |
| Prop 6: complete graph | proved | mc-meanfield |
| Thm 7: one plane decides $b_n$ | proved; necessity cited | mc-ladder |
| Prop 8: known $b=0$ cases | cited | mc-ladder, mc-meanfield |
| $b=0$ on all two qubits | preprint, checked | mc-ladder |
| Prop 9: qutrit price | proved | mc-ladder |
| Prop 9: no qutrit saving | numerical | mc-ladder |
| Prop 10: code window | proved | mc-meanfield |
| Thm 11: $b\ge\Delta/4>0$ | proved from cited | mc-meanfield |
| Prop 12: gap to binding | proved | mc-meanfield |
| Prop 12: a formula state | preprint | mc-meanfield |
| Thm 13: no soft mode | proved, extends cited | mc-fluct |
| Angle uniform in $n$ | open | mc-fluct |
| Props 14–15: Rényi stability | proved | mc-fluct, mc-renyi |
| Fluctuation limits | proved; cited | mc-fluct |
| Prop 16, Thm 17: laboratory | proved | mc-renyi |
| Prop 18: $m_2(\infty)$ | cited | mc-renyi |
| Prop 18: other items | proved | mc-renyi |
| Onset $=p_T$; $b_3=\frac23b_2$ | numerical | mc-renyi |
| Purity $2^{-n}$ for all $d$ | preprint | mc-renyi |
| Props 19–20, Thm 21: bosons | proved; sign cited | mc-bosons |
| Prop 22: limits | proved | bo-limits |
| Props 23–24: sources | proved | sh-rates-2 |
| Thm 25, Props 26–27 | proved; types cited | mc-infinite |
| Field theory of volume | not claimed | — |

**Open questions.**

- Does the two-qutrit example of Proposition 9 have $b_2=0$?
- Is there a state with $b>b_2$? Can $b_{n+1}<b_n$ happen?
- Is there a state with matrices one can write down and binding proved without a preprint?
- Does an open set of entangled states with $b=0$ exist beyond two qubits?
- Is the angle of Theorem 13 uniform in $n$; does one exist at flat, non-square contacts?
- Is $m_2(p,d)=\min\{2,S_p(\Psi_T)\}$ for all $p,d$; is even $b^{(2)}_2(\alpha_4)=0$? Why is $p_s(3)=3$?
- What is the second-order term of $F_n-nE_C$ for mixed states?
- What exponent of bosons per block does the guaranteed source rate need (Proposition 24)?

**Leads that failed.**

- Every atom of a binding preparation has $T>0$ (only the mean of $T$ must exceed the saving).
- Mean field is one power at a fixed one-site mean (mixtures are needed, Proposition 6).
- No explicit binding state is known (outdated, conditionally, by Proposition 12).
- Hastings' Bell input is a matrix against a vector (a representation identity only).
- Every new Schmidt component costs a quadratic logarithm (false, @sec-second).
- Smooth costs lose stability at a finite order on the antisymmetric support (Proposition 14).
- $T_p\ge0$ for Rényi costs (false for every $p\ne1$, Proposition 16).
- At $p=2$ the laboratory is an eigenvalue problem (false for $d\ge4$).
- The necessary boson exponent holds for every block source (refuted, @sec-rates).

## Sources {.unnumbered #sec-sources}

Works are named in the text with the numbered items used; the local copies are in `refs/`, listed by
each node under "References fetched". The unrefereed 2026 sources: Dong, Song, Ye, Adesso and Wang,
arXiv:2611.40180; Fang, arXiv:2610.00187, with Dong et al., arXiv:2606.17729; Shou and Gorshkov,
arXiv:2609.23946; Leung, Lovitz, Nechita and Wu, arXiv:2607.15210; Lovitz and Wu, arXiv:2608.25961;
Zhen, Zhu, Chen and Wang, arXiv:2608.31081; two manuscripts of X. Wang (December 2026, no arXiv
number). Only the first two were checked here (`explore/two-qubit-cost/referee.md`).
