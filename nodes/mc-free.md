---
id: "mc-free"
title: "When a random support can be read by a measurement"
status: "draft"
status_note: "Research draft, reviewed twice, the second time as a whole. It stays a draft until a model other than Opus 5.6 has read the passages added on 22 December 2026"
depends: "[mc-edge]{.node}, [mc-meanfield]{.node}, [mc-ladder]{.node}, [mc-largen]{.node}, [in-ecost]{.node}"
source: "nodes/mc-free.md"
---

For a fixed positive interval of rank fractions, preparing many copies
of the uniform state on a Haar-random support saves **zero** entanglement
per copy in the large-dimension limit. Its cost tends to its positive
one-copy formation value. Below the sufficient fraction $t_{\rm F}$
in Statement 4, almost surely the saving is exactly zero in all sufficiently
large dimensions, for every block length at once. For $k\ge3$ Statement 13
extends this to $t\le1/(12k^2)$. On a larger interval,
through $t_{\rm P}$ in Statement 3, the deterministic limiting prices
are additive at every length. Statement 11 extends this one to a fraction
$t_{\rm I}$ about twice as large for large $k$. For a qubit the fractions
$t_{\rm F}$ and $t_{\rm P}$ are
approximately 0.045876 and 0.066987, respectively
([numerical thresholds](../runs/mc-free/words.json)).
Whether any saving survives at a fraction
where the conjugate Bell input lowers the minimum entropy remains open.
These are draft results. The two reviews found no false numbered statement,
apart from a remark on uniformity in Statement 14, now corrected. The
passages added on 22 December 2026 have still to be read by a model other
than the one that wrote and reviewed them.

**Reading status.** The passages marked † were written on 22 December 2026
by Claude Opus 5.6, have been read by no other model and are **not yet
accepted**. A mark covers the statement, step or paragraph that it opens, or
the rest of the paragraph when it stands inside one. Small changes of wording
are not marked. The step on positive parts in the proof of Statement 1
carries Statements 1, 5 and 5a.

† The mechanism is the known one. In the first range the random support is
*entanglement breaking*: tracing out Bob can be replaced by a measurement
of the support followed by the preparation of a state that depends only on
the answer. [Vidal–Dür–Cirac](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf)
(2002) showed that every state on such a support has $E_C=E_F$: one
conditions on the answer and pays for one site at a time. That random
supports of a small enough positive fraction are of this kind can also
be drawn, without a value for the fraction, from work of
[Aubrun–Szarek–Ye](../refs/aubrun-2011-entanglement-thresholds-1106.2264/paper.pdf) on random states
(see the end of the section on Statement 4). What is added here is
an explicit fraction. That the formation itself has a deterministic limit is
[mc-edge]{.node}, Statement 5.

† On the larger range the measurement exists only in the limit model. It
acts on a tree of words, and there the known partial-transpose threshold
of Fukuda–Nechita is also the exact threshold for measuring and preparing.

## A trace as the prescribed average

::: {.hyp #H1}
Fix $k\ge2$ and $0<t<1$. For each $m$ independently take the first $D_m$
columns $W_m$ of a uniform (Haar) unitary on $\mathbb C^k\otimes\mathbb C^m$,
where $1\le D_m\le km$ are deterministic and $D_m/(km)\to t$.
Set $P_m=W_mW_m^*$, $\alpha_m=P_m/D_m$, and
$F_n=E_F(\alpha_m^{\otimes n})$. Formation is the least mean entropy in bits
of Alice's reduced state on a pure preparation of the prescribed state.
Cost is $E_C=\inf_{n\ge1}F_n/n$ by [in-ecost]{.node},
[Hayden–Horodecki–Terhal, Theorem 1](../refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.pdf).
All almost sure statements concern this product of uniform laws.
:::

A Hermitian matrix called a field $K$ asks Alice to price her output with the matrix
$K+z(K)I$, where $z(K)=\log_2\operatorname{Tr}2^{-K}$.
Equivalently this matrix is $-\log_2 q$ for a strictly positive density
matrix $q$.

The infimum of these bills on an output $\sigma$ is its entropy.
Indeed diagonalise $\sigma$, use scalar concavity of log on each diagonal
entry of $q$, then the classical relative entropy inequality. Conversely
$q=(1-\eta)\sigma+\eta I/d$ for $0<\eta<1$, $d=\dim\sigma$, overprices
by at most $e_\eta=-\log_2(1-\eta)$ and its price is bounded by
$L=\log_2(d/\eta)$. A finite list covering the prices to operator-norm
error $\delta$ (a $\delta$-net) adds at most $\delta$ more. These are the bounds in [mc-edge]{.node},
Statement 1.

Use a projection $p$ of trace $t$ and Alice's $k$ by $k$ matrices with
trace $\operatorname{tr}_k=\operatorname{Tr}/k$. They are *free*, meaning
that the trace of an alternating product is zero when each letter has
trace zero. For instance $\operatorname{tr}(p a p b)=
t^2\operatorname{tr}_k(ab)+t(1-t)\operatorname{tr}_k(a)\operatorname{tr}_k(b)$.
The limiting rule is used in [mc-edge]{.node}, Statement 5.

Specifically, [Collins–Male, Theorem 1.4](../refs/collins-2011-strong-haar-1105.4345/paper.pdf)
gives almost sure convergence of traces and norms for polynomials in a
Haar unitary and deterministic matrices already having both limits.
Use Alice's units and a projection onto $\lfloor D_m/k\rfloor$ whole Bob
labels. The two deterministic block types both persist, so both limits
exist. For example, each polynomial norm is the larger of the two
fixed $k$ by $k$ block norms.

Conjugating this projection by the Haar unitary makes it free from
Alice in the limit, by expanding the centred alternating words. Adding the
remaining fewer than $k$ columns changes each normalised trace by $o(1)$
by telescoping. Conjugation of the entries has the same law, and the limits
are deterministic. Intersect the probability-one events for all words
and any countably many independent copies. Expanding tensor fields now
factors their traces into ordinary one-site traces, even on repeated uses.

Here is a concrete space on which to do the calculation. Write $T_a=pap$,
with identity $p$ and trace $\tau=\operatorname{tr}/t$ in this corner
(the matrices restricted to the range of $p$). Make words in the $T_a$
into vectors with inner product $\tau(x^*y)$, discard zero lengths and
complete in this length. Multiplication on the left represents the words
as operators, bounded since $\|T_a\|\le\|a\|$ holds already in the finite
models. Take $n$ ordinary Hilbert tensor copies, trace $\tau_n=\tau^{\otimes n}$
given by the unit vector $1^{\otimes n}$. Let $\mathcal A_n$ be the
operator-norm closure of the tensor polynomials, including adjoints and
identity (a unital C*-algebra, like the diagonal matrices on a bit).
The trace is faithful, meaning that $\tau_n(x^*x)=0$ forces $x=0$. An operator killing the unit vector kills every
word vector by commuting with right multiplication, which is bounded by
the same argument.

For Hermitian $K$ on $n$ Alice letters set
$C_K=T^{\otimes n}(K)+z(K)I$, extending the tensor rule linearly.
The finite version uses $T_a=W_m^*(a\otimes I)W_m$. Denote its
normalised input trace on $n$ sites by $\tau_{n,m}$. In finite
dimensions the flat mean is interior on its support. A supporting
plane at this mean exists by finite-dimensional convexity and its
constant can be absorbed in a Hermitian matrix $H$. Being below the
cost on every ray is precisely $H\le C_K$ for every $K$. Thus its
maximum bill $\tau_{n,m}H$ equals the roof, also when only a finite
list of fields is allowed. A finite ensemble attains the roof since
the convex hull of a compact graph is compact in finite dimension.

A state $\omega$ here is a positive linear rule of value one at identity,
for example the expectation in a unit vector. On a diagonal bit it is
just a probability of heads. Its Alice output is the density matrix
$\sigma_\omega$ satisfying
$\operatorname{Tr}(\sigma_\omega K)=\omega(T^{\otimes n}(K))$.
† It is positive for the following reason. Let $K\ge0$. In the finite
models $T^{\otimes n}(K)$ is a compression of $K\otimes I\ge0$, hence
positive. In the word space the number $\langle x,T^{\otimes n}(K)x\rangle$
for a polynomial $x$ is a limit of such nonnegative numbers, and these
vectors $x$ are dense. So $T^{\otimes n}(K)\ge0$ there too, and $\omega$ is
nonnegative on it.

::: {.statement title="1. The limiting preparation and its price"}
Under [H1]{.usehyp}, almost surely at each fixed $n$, $F_n$ tends to
$$
 f_n=\sup_{H\in\mathcal A_n,\ H=H^*,\ H\le C_K\ \forall K}\tau_n(H)
 =\inf_{\sum_i w_i\omega_i=\tau_n}\sum_i w_i S(\sigma_{\omega_i}).
$$
Finite probability lists of states suffice for the infimum. Allowing
probability measures with the same average on each observable gives the
same value. † The states $\omega_i$ need not be pure (*pure* means admitting no
nontrivial probability split, like a definite bit). Mixed ones do no harm:
the output $\sigma_\omega$ is linear in $\omega$, so by concavity of the
entropy splitting a mixed state can only lower the bill.
The price supremum is unchanged even on allowing square-integrable prices,
as specified below, and is attained there. This is the $f_n$ of
[mc-edge]{.node}, Statement 5.
:::

::: proof
::: {.step #positive-parts}
† Traces of polynomials in the letters still converge after taking positive
parts, any fixed number of times.

::: pf
Write $\|x\|_{2}=\sqrt{\tau(x^*x)}$ for the normalised trace length in any
of the models, finite or limiting. Then
$|\tau(x)|\le\|x\|_2$ and $\|axb\|_2\le\|a\|\,\|x\|_2\|b\|$.
For Hermitian $x,y$ also
$$
 \|x_+-y_+\|_2\le\|x-y\|_2 .
$$
Indeed write $x=x_+-x_-$ with $x_+x_-=0$, and the same for $y$. In
$\|x-y\|_2^2=\|(x_+-y_+)-(x_--y_-)\|_2^2$ the cross term is
$2\tau(x_+y_-)+2\tau(y_+x_-)\ge0$.

Call a choice of one Hermitian element $x$ in every model *tame* if there
is an $R$ such that for every $0<\epsilon\le1$ some Hermitian polynomial
$Q$ in the letters, the same in all models, satisfies
$\|x\|,\|Q\|\le R$ and $\|x-Q\|_2\le\epsilon$ in all models at once.
Hermitian polynomials are tame. Real linear combinations of tame choices
are tame. So is the positive part. Take a real polynomial $g$ with
$|g(s)-s_+|\le\epsilon$ for $|s|\le R$. Then $\|g(Q)\|\le R+1$ and
$$
 \|x_+-g(Q)\|_2\le\|x_+-Q_+\|_2+\|Q_+-g(Q)\|_2\le2\epsilon .
$$
In the trace of a product of $l$ tame choices replace the factors one at a
time by their polynomials. By the first two inequalities this costs at
most $l(1+R)^{l-1}\epsilon$, with $R$ the largest bound, uniformly in $m$.
The trace of the polynomials converges. Let $\epsilon$ tend to zero.
:::
:::

::: {.step #net-lower}
An almost optimal price can be built inside $\mathcal A_n$.

::: pf
Take $d=k^n$, a finite list as above and its prices $C_i$, $1\le i\le s$.
Write $v_m$ for the finite matrix roof with cost the cheapest listed bill.
It is within $e_\eta+\delta$ above $F_n$. For $\gamma>0$ in finite matrices iterating
$$
 H_0=0,\qquad H_{a+1}=H_a+(\gamma s)^{-1}
 \left[I-\gamma\sum_i(H_a-C_i)_+\right]
$$
gives
$\tau_{n,m} H_a-\frac\gamma2\sum_i\tau_{n,m} (H_a-C_i)_+^2
\ge v_m-\gamma s^3L^2/(2a)$ for $a\ge1$.
This is the positive-penalty step in [mc-edge]{.node}, Statement 5. For clarity, group an optimal
net preparation by cheapest field and multiply its weighted projectors
by the input dimension. The resulting effects $M_i$ sum to identity
and $(C_i-H_*)M_i=0$ at the optimal net price, since a positive
matrix with zero expectation kills the vector. Thus
$H_*=\sum_i C_i M_i$ and $\|H_*\|\le sL$.

To check the iteration, write $B(H_a)$ for the left side. In the
normalised trace inner product $X\mapsto X_+$ is nearest projection
onto positive matrices, by diagonalising $X$. It is a contraction by
the projection inequalities obtained by differentiating squared distance
along segments in the cone. The gradient of half the squared trace
length of $X_+$ is $X_+$, either by differentiating the trace or by
maximising $\tau_{n,m}(XY-Y^2/2)$ over $Y\ge0$. Thus $B$ is concave
with gradient Lipschitz constant $b=\gamma s$. The update
$Y=X+\nabla B(X)/b$ gains at least $b\|Y-X\|_{2,\tau_{n,m}}^2/2$
by integration. Subtract this gain from the tangent bound
$B(H_*)-B(X)\le b\langle Y-X,H_*-X\rangle$. The result is
$b/2$ times the drop in squared distance to $H_*$. Summing and
using monotonicity gives the stated estimate since $B(H_*)=v_m$.

Each fixed iterate passes to the trace model in every polynomial trace.
Indeed the norms obey $\|H_{a+1}\|\le2\|H_a\|+L+1/(\gamma s)$
uniformly in $m$. † The iterate $H_a$ is made from the prices $C_i$ by
finitely many linear combinations and positive parts, so the first step
applies to it and to the $(H_a-C_i)_+$. The limiting iterate lies in
$\mathcal A_n$, which contains continuous functions of its Hermitian
elements.

So in the limit subtract $\sum_i(H_a-C_i)_+$ to meet every
listed constraint. Since $x-\gamma x^2/2\le1/(2\gamma)$ on $x\ge0$,
this leaves trace at least
$\limsup_m F_n-\gamma s^3L^2/(2a)-s/(2\gamma)$.
Subtract $(e_\eta+\delta)I$ as well to meet every field, by testing
all unit vectors. Choose the net first, then $\gamma$, then $a$.
:::
:::

::: {.step #split-trace}
The opposite inequality uses only splits of the limiting trace.

::: pf
Along a subsequence giving $\liminf_m F_n$, group a finite optimal
preparation by its cheapest listed bill. This gives positive matrices
$M_{im}$ summing to identity by multiplying the weighted projectors by
the input dimension. Pass to a further subsequence where
$\tau_{n,m}(M_{im}x_m)$ converges on every matrix-unit word $x$ with finite
evaluation $x_m$.
The limits $\phi_i$ are positive on squares and sum to $\tau_n$.
Cauchy–Schwarz gives
$|\phi_i(x)|^2\le\phi_i(1)\tau_n(x^*x)$,
so they descend to the word space and extend continuously, including
positivity by approximating square roots. Normalising nonzero parts gives
states of weights $\phi_i(1)$, with total entropy bill at most
$\sum_i\phi_i(C_i)\le\liminf_m F_n+e_\eta+\delta$.
Every feasible price bounds every such preparation, also with integrals,
by testing each state and taking the field infimum. Let both errors vanish.
:::
:::

::: {.step .qed}
For precision about completion, allow any Hermitian vector $H$ in the
trace length $\|x\|_{2,\tau_n}=\sqrt{\tau_n(x^*x)}$, with
$\langle H,B\rangle\le\tau_n(C_KB)$ for every positive $B\in\mathcal A_n$
and field $K$. Its bill is $\langle H,1\rangle$. This includes bounded
prices in the weak operator closure (limits of matrix elements, as for
diagonal step functions approximating bounded functions), acting on the
unit vector. Indeed they commute with right multiplication, so pairing
their unit vector image with $B$ gives their quadratic form on $B^{1/2}$.
A Hermitian vector means a trace-length limit of Hermitian polynomials.
A split $0\le\phi\le\tau_n$ extends by the preceding length
bound, with a positive representing vector, meaning a length limit of
positive elements. Indeed its real representing vector on Hermitian
elements has nonnegative pairing with every positive element. For Hermitian
approximants $x$ to it, pairing with $x_-$ shows
$\|x_-\|_{2,\tau_n}$ is at most the approximation error. Thus the enlarged
constraints still bound every finite split.

For attainment take exact finite supporting prices at the flat mean,
as in [mc-edge]{.node}, Statement 1.
† Call an atom $v$ of an optimal preparation a *contact vector* of the
optimal price $H$: there the price meets the entropy bill,
$\langle v,Hv\rangle=S(\sigma_v)$ with $\sigma_v$ the output of $v$.
Everywhere else it lies on or below the bill, so on a contact vector the
two also agree to first order and the price acts as
$Hv=J^*((-\log_2\sigma_v)\otimes I)Jv$, where $J=W_m^{\otimes n}$
and the log may be set to zero on the kernel. Equality of values gives
the radial component, equality of derivatives along unit vectors the
rest, since $x^2\log x^2$ has derivative zero at zero
([mc-ladder]{.node}, Statement 3a). Averaging squared lengths over the
contact preparation bounds the normalised squared length of the price by
$\sup_\sigma\operatorname{Tr}\sigma\log_2^2\sigma
\le4d/(e\ln2)^2$ by scalar maximisation. Extract convergent pairings with
all words as above. The same length bound gives a representing vector
by the Hilbert space inner product, and feasibility passes first on
polynomial squares and then on all positive elements. Its bill is $f_n$.
No assertion of attainment in operator norm is needed.
:::
:::

## Paying for the correlations by a measurement

Call a channel *entanglement breaking* when it can be carried out by a
measurement followed by preparing an output depending only on the outcome.
For a bit, read it in the standard basis and write the answer. In the
adjoint description this means $T_a=\int\operatorname{Tr}(aP)M(dP)$,
where $P$ ranges over pure output projectors and the positive input
effects $M$ sum to identity. Mixed outputs can be split into pure ones.

::: {.statement title="2. Known: a measurement pays for one site at a time"}
If $T$ on the one-site word Hilbert space admits such a measurement, then
$f_n=n f_1$ for every $n$. In finite dimensions the analogous hypothesis
on a support gives $E_F=E_C$ for every state on it, even additivity of
formation with every finite partner.

† The finite assertion is the Theorem of
[Vidal–Dür–Cirac, Eq. (12), proof Eqs. (13)–(21)](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf),
restated as [Zhao–Chen, Lemma 3](../refs/zhao-2019-eb-1901.04389/paper.pdf).
The limiting assertion is the same proof on the word space, read for
prices. The one point to notice is that the measurement may act on the
Hilbert space of words without belonging to $\mathcal A_1$.
:::

::: proof
::: {.step #peel}
Test an arbitrary vector on a tensor product of finite-dimensional input
subspaces. Measure the first site. On the first and remaining Alice outputs
the resulting state has form $\sum_l w_l P_l\otimes\sigma_l$, where
$\sigma_l$ is the remaining output on the conditional input, possibly
mixed. It is enough to use finite sums. Compress the effects to the
finite input and absorb their traces in the weights. The matrix of the
map is an average of products of two density matrices up to an overall
factor. The convex hull of these products is compact in finite dimension,
so the average is a finite combination. This reduction applies in particular
to the explicit densities below.

By strong subadditivity of entropy, conditioning on a further system
can only decrease conditional entropy. Here conditional entropy is joint
entropy minus entropy of the conditioning system, zero for a bit given
a copy of itself. Append a classical record $l$ and condition the remaining
outputs on that record in addition to the first Alice output. Thus
$$
 S(\text{all})\ge S(\text{first})+\sum_l w_l S(\sigma_l).
$$
This is [Vidal–Dür–Cirac, Eqs. (16), (19)–(21)](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf),
using [strong subadditivity, Eq. (3)](../refs/ruskai-2002-entropy-quant-ph-0205064/paper.pdf).
Any one-site feasible price $H$ bounds the first entropy even on a mixed
input. Repeat on the remaining inputs. Their average is the original
remaining marginal, so the resulting lower bound is the expectation
of $\sum_j H^{(j)}$.
:::
::: {.step .qed}
Finite sums of product vectors are dense. Consequently the sum of prices
lies below every $C_K$ on the whole Hilbert tensor product, by testing
on those vectors. Only $H$ has to belong to the algebra. Take the
supremum in Statement 1. The reverse bound follows by products of
preparations at each finite $m$. In finite dimensions one may instead
bound the first entropy by the roof on its marginal and the remaining
mean entropy by the roof on the other marginal. Convexity and products
give the finite assertion, as in [mc-meanfield]{.node}, Statement 7.
:::
:::

The distinction about the algebra matters. A measurement that reads the
first letter of a word is available on the word Hilbert space. It may
have no counterpart on a finite random support. We first find the exact
range of this route to the deterministic question, then give a separate
range for actual cost.

## The empty word and its children

::: {.statement number="2a" title="The limit model is a space of words"}
† Let $E$ be the space of traceless $k$ by $k$ matrices with inner product
$\operatorname{tr}_k(x^*y)$, of dimension $k^2-1$, and put
$c=\sqrt{t(1-t)}$. The one-site word Hilbert space is
$$
 \mathbb C\,\Omega\ \oplus\ E\ \oplus\ E\otimes E\ \oplus\
 E\otimes E\otimes E\ \oplus\cdots ,
$$
the Fock space over $E$ without any symmetrisation: a vector is a
superposition of words, and the order of the letters counts. The empty
word $\Omega$ gives the trace, $\tau(x)=\langle\Omega,x\Omega\rangle$.
For traceless Hermitian $a$ the operator $T_a$ prepends the letter $a$,
removes the first letter, or multiplies it. For a letter $x$ and a
nonempty word $w$,
$$\begin{aligned}
 T_a\,\Omega&=\sqrt t\;a,\\
 T_a\,x&=c\;a\otimes x+t\,(ax)_0+\sqrt t\,\operatorname{tr}_k(ax)\,\Omega,\\
 T_a\,(x\otimes w)&=c\;a\otimes x\otimes w+t\,(ax)_0\otimes w
   +c\,\operatorname{tr}_k(ax)\,w ,
\end{aligned}$$
where $(y)_0=y-\operatorname{tr}_k(y)I$ removes the scalar part.
:::

† For a qubit the letters are the three Pauli matrices. Every word $w$ has
the three children $Xw,Yw,Zw$, and the words form a tree.

```
            empty word
          /     |      \
        X       Y       Z
      / | \   / | \   / | \
    XX YX ZX XY YY ZY XZ YZ ZZ      (new letters are put in front)
```

For instance $T_X\Omega=\sqrt t\,X$ and $T_XX=c\,XX+\sqrt t\,\Omega$, while
$T_XY=c\,XY+it\,Z$ since the Pauli matrices satisfy $XY=iZ$. A step up or
down the tree has amplitude $c$, except that the steps at the empty word have
amplitude $\sqrt t$. The measurement of Statement 3 acts on one parent and
its children at a time.

::: proof
::: {.step #word-vectors}
Writing $q=(p-tI)/\sqrt{t(1-t)}$, the empty word is $p$ and a nonempty
word is
$$
 x_1\otimes\cdots\otimes x_l
 \longleftrightarrow t^{-1/2}p x_1 q x_2 q\cdots q x_l p .
$$
These are isometric copies of $E^{\otimes l}$, orthogonal across lengths,
and they span.

::: pf
Expand the two outside $p$'s as $tI+cq$.
Alternating centred words have inner product zero unless the letter
types and lengths match, in which case the inner products multiply.
To see this, at the meeting of the two words split the product of adjacent
letters of like type into scalar and centred parts. The centred term vanishes
by freeness, and the scalar shortens both words. Unlike types already give
zero. The outside factors thus give $t^2$ before the corner trace and word
normalisations. The words span by expanding internal $p$'s and centring
Alice letters, using that products of $q$'s reduce to $I,q$.
:::
:::

::: {.step .qed}
† On the empty word, $T_ap=pap$ is $\sqrt t$ times the word $a$. On a longer
word expand $p\,a\,p\,x_1$ at the middle $p=tI+cq$. The part $cq$
prepends $a$ with coefficient $c$. The part $tI$ leaves $t\,p\,(ax_1)$.
Split $ax_1$ into its centred part, which gives $t(ax_1)_0$ in front, and
its scalar $\operatorname{tr}_k(ax_1)$. The scalar meets the next letter:
$pq=\sqrt{(1-t)/t}\,p$ and $t\sqrt{(1-t)/t}=c$, which removes $x_1$ with
coefficient $c$. If $x_1$ was the only letter it meets $p$ instead, and the
normalisation $t^{-1/2}$ of the word leaves $\sqrt t$.
:::
:::

::: {.statement title="3. On the space of words, measuring and preparing is possible exactly up to the partial-transpose threshold"}
† Under [H1]{.usehyp} put
$$
 t_{\rm P}=\frac{1-\sqrt{1-k^{-2}}}{2},\qquad
 D=I+\sum_{i=1}^{k^2-1} a_i\otimes T_{a_i},
$$
with $a_1,\ldots,a_{k^2-1}$ an orthonormal Hermitian basis of $E$. For the
one-site map on the word Hilbert space the following are equivalent.

(i) It admits a measurement as in Statement 2.

(ii) $D\ge0$.

(iii) $t\le t_{\rm P}$.

Consequently $f_n=n f_1$ simultaneously for every $n$ and
$f_*:=\inf_n f_n/n=f_1$ throughout this interval.
The threshold concerns the measurement. No converse for additivity is asserted.
:::

† **What is old here.** In matrix units $D=k\sum_{ij}e_{ij}\otimes T(e_{ji})$.
Without the interchange of $i$ and $j$ in $T$ this is $T$ applied to half of
an unnormalised maximally entangled pair, the *Choi matrix* of the map. The
interchange is a *partial transpose*. A mixture of products of positive
matrices stays positive under it, whereas a Bell projector does not, and a
map with $D\ge0$ is called PPT. For the random supports at finite $m$ this
$D$ is $k$ times the matrix $C^\Gamma$ of
[Fukuda–Nechita, Eq. (5.2)](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf).
Their Theorem 10.1 says that its least eigenvalue has almost surely a
positive limit for $t<t_{\rm P}$ and a negative one for $t>t_{\rm P}$.
The limit is given by their Eq. (10.2). Put $s=(k+1)/(2k)$ and
$\varphi^-(s,t)=s+t-2st-2\sqrt{st(1-s)(1-t)}$ (Eq. (2.28)). For $t<s$ the
limit for $D$ is
$$
 k\,(2\varphi^-(s,t)-1)=1-2t-2\sqrt{(k^2-1)t(1-t)} .
$$
So "(i) only if (iii)" is their theorem moved to the limit. The chain of
words at the end of the proof below is a short separate argument for it.
What we have not found in print is the other half, an explicit measurement
for the limiting map all the way to the same threshold (the search is
recorded under "Closest prior results").

† **What it does not say.** This is an equivalence for the limiting map. It
does not say that a random support of large finite size is entanglement
breaking up to $t_{\rm P}$. For $k\ge17$ it fails on a part of this range;
see the end of the section on Statement 4.

::: proof
::: {.step #words}
We work on the words of Statement 2a. For a letter $x\in E$ write
$L_a x=(ax)_0=ax-\operatorname{tr}_k(ax)I$. In these terms $T_a$ inserts $a$
at the front with coefficient $\sqrt t$ on the empty word and
$c=\sqrt{t(1-t)}$ on all other words, deletes the first letter by the
adjoint operation, and acts at fixed positive length as $tL_a$ on the
first letter. The identity letter acts as identity.
:::

::: {.step #local-effect}
Build a measurement on each parent and its immediate children.

::: pf
Take a uniform pure projector $P$ in $\mathbb C^k$ and put
$s=(kP-I)/\sqrt{k-1}\in E$. Let $R_Px=xP-\operatorname{tr}_k(xP)I$.
The operator
$$
 Q_P=I_E-L_P-R_P+\frac{(k-1)(k+2)}k |s\rangle\langle s|
$$
has eigenvalue $k$ on $s$, zero on the two off-diagonal blocks between
$P$ and $I-P$, and one on the traceless $(I-P)$ block. These follow
by multiplying in a basis starting with $P$. Use
$\alpha=1/2-t$, $\beta=1/2+t$,
$w=(\beta-(k+1)t)(k+1)/k$ and
$$
 B_P=k(k+1)tL_P+wQ_P .
$$
On one parent and its $k^2-1$ children the effect density is
$$
 M_P=\begin{pmatrix}
  \alpha & (k+1)\sqrt{k-1}\,c\langle s|\\
  (k+1)\sqrt{k-1}\,c|s\rangle & B_P
 \end{pmatrix}.
$$
At the empty parent replace just the upper-left entry by $1$ and the
edge coefficient $c$ by $\sqrt t$.

For $t\le t_{\rm P}$, $t\le1/(2k)$, so $w\ge0$ and $B_P\ge0$.
Its eigenvalue on $s$ is $(k^2-1)t+kw=(k+1)\alpha$.
Positivity therefore reduces to
$\alpha^2\ge(k^2-1)t(1-t)$, precisely $k^2t(1-t)\le1/4$
on this branch. For the empty parent it requires
$\alpha\ge(k^2-1)t$, which follows since $\alpha\le1-t$.
:::
:::

::: {.step #moments}
The mean and first moments are exactly the required operators.

::: pf
Uniform expectation over $P$ gives, for traceless $a$,
$$
 \mathbb E B_P=\beta I_E,\qquad
 \mathbb E\operatorname{Tr}(Pa)B_P=tL_a,\qquad
 \mathbb E\operatorname{Tr}(Pa)s=\frac{a}{(k+1)\sqrt{k-1}} .
$$
Here are the contractions. For $r=1,2,3$ the mean of $P^{\otimes r}$
is the sum of all permutations of the factors divided by
$k(k+1)\cdots(k+r-1)$. Indeed take independent standard complex Gaussian
entries, whose products pair each entry with a conjugate of the same
index in every possible way (the squared modulus is exponential with
moments $j!$). The independent radius contributes that denominator by
the moments of a sum of $k$ exponentials.
Thus $\mathbb E |s\rangle\langle s|=I_E/(k^2-1)$ and
$\mathbb E\operatorname{Tr}(Pa)|s\rangle\langle s|=
(L_a+R_a)/[(k-1)(k+1)(k+2)]$.
For the last identity test between traceless $x,y$. Only the two
three-cycles of $a,x^*,y$ survive. Also
$\mathbb E\operatorname{Tr}(Pa)L_P=L_a/[k(k+1)]$ and likewise on
the right. Hence $Q_P$ has zero first moment and mean $kI_E/(k+1)$.
This gives the three displayed identities.
:::
:::

::: {.step #combine}
For each length $l$ put the block on lengths $l,l+1$, tensored with
identity on the common suffix of length $l$. Sum over $l\ge0$. This
defines a positive bounded density because each vector component occurs
in at most two blocks, whose norms are uniformly bounded for fixed $k,t$.
Its integral is identity, since $\mathbb E s=0$ and $\alpha+\beta=1$.
Its integral against $\operatorname{Tr}(Pa)$ gives exactly the three
operations of the first step. Statement 2 applies.
:::

::: {.step .qed}
† The steps so far show that (iii) gives (i). Next, (i) gives (ii).
Indeed $T(e_{ji})=\int P_{ij}\,M(dP)$, so $D=k\int P\otimes M(dP)$ is an
integral of products of positive matrices.

It remains to see that $D\ge0$ fails for $t>t_{\rm P}$. Put $h=k^2-1$ and
write $l_i$ for prepending $a_i$. The operator
$U=h^{-1/2}\sum_i a_i\otimes l_i$ is an isometry, since
$\sum_i a_i^2=hI$. In fact $\sum_i a_i\otimes a_i=k\,\mathrm{Swap}-I$
by completeness in matrix entries, which also gives the sum of squares.
Squaring the swap identity and projecting the second matrix to $E$ gives
$\sum_{ij} a_i a_j\otimes (a_i a_j)_0=-2\sum_i a_i\otimes a_i$,
where subscript zero removes the scalar part.
Thus $\sum_i a_i\otimes L_{a_i}$ acts by $-2$ on the range of $U$
on the first letter. Starting with any unit vector on the extra
$\mathbb C^k$ and the empty word, its successive images under
$U^j$, $1\le j\le r$, are orthonormal. On them $D$ has diagonal
$1-2t$ and consecutive off-diagonal $\sqrt h\,c$, all other entries
zero. Alternating equal amplitudes give
$1-2t-2(1-1/r)\sqrt h\,c$, negative for large $r$ whenever
$t>t_{\rm P}$. So (ii) gives (iii). No finite random channel was assumed
to be entanglement breaking at the threshold.
:::
:::

## A measurement before taking the limit

::: {.statement title="4. No saving on any number of copies at small positive fractions"}
Under [H1]{.usehyp} put
$$
 t_{\rm L}=\frac{(\sqrt k-\sqrt{k-1})^2}{k(k+1)},\qquad
 t_{\rm F}=\begin{cases}(3-\sqrt6)/12&k=2,\\t_{\rm L}&k>2.\end{cases}
$$
For $t<t_{\rm F}$, almost surely for every sufficiently large $m$,
formation is additive with **any partner** for every state on the support.
For $t\le t_{\rm F}$, almost surely
$$
 E_C(\alpha_m)\longrightarrow f_1,\qquad
 \sup_{n\ge1}|F_n/n-f_1|\longrightarrow0 .
$$
Here $f_1>0$. The largest fraction with either property is open.
:::

† **Old and new.** Once the support is certified entanglement breaking, the
statement on cost is the Theorem of Vidal–Dür–Cirac, Statement 2. The
certificate is an eigenvalue test. For $k>2$ it is the criterion of
[Nechita, Proposition 7.1, Eq. (5)](../refs/nechita-2018-unbalanced-1802.00067/paper.pdf),
who derives it from the entanglement-breaking threshold $1/(k+1)$ of the
depolarising channel (quoted there from M. and P. Horodecki 1999, which we
have not read). The eigenvalue itself comes from known limit laws. Added
here are the explicit fraction, the measurement along three axes for a
qubit, and the limit $f_1$ from Statement 1.

::: remark
† **Between the two fractions.** By Fukuda–Nechita, Theorem 10.1, almost
surely the finite supports are PPT in all sufficiently large dimensions for
$t<t_{\rm P}$, and are not for $t>t_{\rm P}$, where they therefore cannot
be entanglement breaking either. (At $t=t_{\rm P}$ their limit is zero and
decides nothing.) So for $t_{\rm F}<t<t_{\rm P}$ the supports are PPT, and
Statement 4 does not say whether they are entanglement breaking. We know of
no proof that PPT alone gives additivity of formation.^[A curiosity:
$t_{\rm P}$ at $k=3$ and $t_{\rm L}$ at $k=2$ are the same number,
$(3-2\sqrt2)/6$.]
:::

::: proof
::: {.step #linear-measure}
A finite support suffices if $T_P\ge I/(k+1)$ for every Alice ray $P$.

::: pf
Use the input density $M_P=k[(k+1)T_P-I]$ against uniform $P$,
then prepare $P$. The second moment in Statement 3 gives both
normalisation and the required map. This version only requires positivity
after testing the output against each ray. For comparison,
[Nechita, Proposition 7.1, Eq. (5)](../refs/nechita-2018-unbalanced-1802.00067/paper.pdf)
asks for a positive matrix before that test, a slightly stronger
hypothesis, and Corollary 7.4 there applies it to unitarily invariant
matrices with a specified limiting law.

The smallest eigenvalue on the support tends almost surely, uniformly in
$P$, to
$$
 x_-(t)=\frac{(\sqrt{1-t}-\sqrt{(k-1)t})^2}{k}\quad(0<t<1/k).
$$
† Here is the law behind this. Let $q$ be a projection of normalised trace
$s$ and $p$ an independently and uniformly rotated projection of trace $t$.
As the size grows the eigenvalues of $pqp$ on the range of $p$ settle into
a fixed distribution, the one of [Fukuda–Nechita, Proposition 2.9,
Eq. (2.27)](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
with the kernel of $p$ left out. It fills the interval between
$\varphi^\pm(s,t)=s+t-2st\pm2\sqrt{st(1-s)(1-t)}$ of Eq. (2.28).
In addition there is an atom at $1$ when the two ranges are forced to
meet ($s+t>1$), and one at $0$ when the range of $p$ is forced to meet the
kernel of $q$ ($t>s$).

† For $q=P\otimes I$ we have $s=1/k$, and for $t<1/k$ there is no atom.
The lower end is $\varphi^-(1/k,t)=x_-(t)$. To get the extreme eigenvalue
and not only the distribution, use the norm of the compression of
$I-P$ and subtract from one. Its law has top point $1-x_-(t)$ and
no atom there. Faithfulness
identifies this with the limiting norm.

Apply the whole-label
Collins–Male argument of Statement 1, bracketing the norm with ranks
rounded both down and up by inclusion. Finite nets suffice since
$\|T_P-T_{P'}\|\le\|P-P'\|$. Solving $x_->1/(k+1)$ gives precisely
$t<t_{\rm L}$. Thus Statement 2 applies.
:::
:::

::: {.step #axes}
For a qubit split the effects among the three Pauli axes.
Let $X_i=T_{a_i}$ for the three Pauli matrices $a_i$. If
$\sum_i|X_i|\le I$, the six effects $(|X_i|\pm X_i)/2$ prepare
$(I\pm a_i)/2$, with the unused effect preparing $I/2$.
They have the right three means. By
$(\sum_i |X_i|)^2\le3\sum_i X_i^2$, obtained by summing squares
of pairwise differences, it suffices that $3\|\sum_i X_i^2\|\le1$.

::: pf
In the free model $\sum_iX_i^2=\sum_{i=1}^3 p p_i p$ with
$p_i=a_i p a_i$. These three projections and $p$ are free, each of
trace $t$. Expand an alternating centred product. Successive distinct
Pauli labels, including identity, give traceless intervening matrices.
Cycle the outer pair of matrices together and split off its scalar.
Both traces vanish by freeness, as in [mc-largen]{.node}, Statement 1.

Here is the scalar law used for their sum. Write $b_t$ for the Bernoulli
law of a trace-$t$ projection and $b_t^{\boxplus r}$ for the law of a sum
of $r$ free copies for integer $r$. For real $r\ge1$ this notation means
multiplying the free cumulants by $r$. These are the coefficients of
orders $j\ge1$ given recursively by writing moment $j$ as the sum of
products of cumulants over partitions of $j$ ordered points with no
crossing blocks (no alternating pair of blocks at four ordered points).
The first two are the mean and variance. By
[Nica–Speicher, Eqs. (1.5), (1.15), Corollaries 1.12 and 1.14](../refs/nica-1996-multiplication-funct-an-9604011/paper.pdf),
compression by $p$ preserves their freeness and multiplies the cumulant
of order $j$ of each by $t^{j-1}$. Thus the corner sum has the law of
$t$ times $b_t^{\boxplus 3/t}$, since cumulants add for free variables
and scale homogeneously. Equivalently one can first sum the three
projections and then compress.

† The distribution $b_t^{\boxplus r}$ is again explicit: for integer $r$ it is
the limiting eigenvalue law of a sum of $r$ independently rotated
projections of trace $t$, and [Fukuda–Nechita, Proposition 2.9,
Eq. (2.29)](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
gives it for all real $r\ge1$. An atom at the top value $r$ requires
$r(1-t)<1$, which does not happen at $r=3/t$, $0<t<1/2$. With the factor
$t$ the upper edge there is
$$
 u(t)=t(\sqrt{3-t}+\sqrt{1-t})^2
$$
with no higher atom. This also gives the limiting norm in the finite
models. For the rounding step the norm is the supremum over supported
unit $v$ of $\sum_i\|P_m(a_i\otimes I)v\|^2$, increasing under inclusion.
On this interval $3u(t)<1$ holds precisely for
$t<(3-\sqrt6)/12$ by squaring with the positive sign.
:::
:::

::: {.step .qed}
At $t=t_{\rm F}$ nest inside the actual support a sequence with each
of countably many fractions $s\uparrow t$, using the same Haar columns.
The trace distance of the two uniform states tends to $1-s/t$ by
diagonalising their nested projectors. For trace distance $\epsilon$,
put $v=\sqrt{\epsilon(2-\epsilon)}$. By
[Winter, Corollary 4](../refs/winter-2015-tight-continuity-1507.07775/paper.pdf)
the sum of changes of formation and cost in absolute value is at most
$3v\log_2 k+2(1+v)h_2(v/(1+v))$.
The inner gap is zero eventually at each $s$, so the outer gap tends to
zero. Now $E_C\le F_n/n\le E_F$ and Statement 1 yield both assertions.
For positivity apply the uniform eigenvalue result at $t\le t_{\rm F}<1/k$.
All one-site outputs have smallest eigenvalue asymptotically at least
$x_-(t)>0$, so $f_1\ge-\log_2(1-(k-1)x_-(t))>0$.
:::
:::

The finite conclusion below $t_{\rm F}$ also excludes a strict
violation of the minimum there. Apply the first conditional-entropy
inequality in Statement 2 with each local minimum in place of its price.
In fact even the larger range $t\le t_{\rm P}$ misses the known example of
a strict limiting violation. That example does not use two copies of the
same support. It uses the conjugate pair $V\otimes\overline V$, where
$\overline V$ has complex conjugate entries, and the Bell vector on the two
inputs.

::: {.statement number="4a" title="The conjugate Bell input does not violate additivity of the minimum up to the partial-transpose threshold"}
† Under [H1]{.usehyp} let $0<t\le t_{\rm P}$. Almost surely, as
$m\to\infty$, the entropy of the output of the Bell vector on
$V\otimes\overline V$ has a limit strictly larger than twice the limit of
the one-copy minimum entropy on $V$.
:::

::: proof
::: {.step #bell-comparison}
Use natural logarithms just for this comparison. By
[Belinschi–Collins–Nechita, Theorems 5.2 and 6.2, Eqs. (6) and (57)](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf),
the minimum one-site spectrum has one large entry
$a=1/k+(1-2/k)t+2\sqrt{(k-1)t(1-t)}/k$ and otherwise equal entries.
The Bell spectrum has one large entry $t+(1-t)/k^2$ and otherwise
equal entries. The Bell entropy deficit from $2\ln k$ is at most
$(k^2-1)t^2$ by $\ln x\le x-1$ applied to each probability divided
by the uniform probability.
:::
::: {.step .qed}
The one-site deficit is the binary relative entropy at $a$ relative
to $1/k$. Its value and derivative at $1/k$ vanish, and the second
derivative on $[1/k,a]$ is $1/(x(1-x))\ge1/a$. Twice this deficit
is at least $(a-1/k)^2/a\ge4(k-1)t(1-t)/(k^2a)$.
Since $t\le t_{\rm P}\le1/(2k^2)$ one has $a\le3/k$ by substitution.
Thus twice the one-site deficit is at least $2t(1-t)/3>t/2$,
whereas the Bell deficit is below $t/2$.
:::
:::

The proof on the larger interval of Statement 3 gives no uniformity
in $n$ at finite $m$.

† **How far finite supports are entanglement breaking.** For small
fractions there is an earlier result.
[Aubrun–Szarek–Ye, §7.2](../refs/aubrun-2011-entanglement-thresholds-1106.2264/paper.pdf) carry
their Theorem 2.3 over from equal to unequal dimensions with an outline of
the proof. We have read the statement and the outline and have not checked
them. Take a uniformly random unit vector on
$\mathbb C^k\otimes\mathbb C^{D_m}\otimes\mathbb C^m$ and trace out
$\mathbb C^m$. They state that the resulting state on
$\mathbb C^k\otimes\mathbb C^{D_m}$ passes from typically entangled to typically
a mixture of products (*separable*) around a value $m=s_0(k,D_m)$, and that
for bounded $k$ one has $s_0\le C_kD_m$.

† Our question is the same one. A finite support is entanglement breaking
exactly when the Choi matrix of its map, on
$\mathbb C^k\otimes\mathbb C^{D_m}$, is a mixture of products. A Haar isometry is
a matrix of independent complex Gaussians times the inverse square root of
its Gram matrix. So this Choi matrix is
$(I\otimes g)\,GG^*\,(I\otimes g)$, where $G$ is a $kD_m$ by $m$ Gaussian
matrix and $g$ an invertible matrix on $\mathbb C^{D_m}$ (for $k=D_m$ this is
[Nechita–Park, Eq. (9)](../refs/nechita-2024-random-covariant-channels-2403.03667/paper.pdf)). Multiplying by
$I\otimes g$ and its inverse keeps mixtures of products, and
$GG^*/\operatorname{Tr}GG^*$ is their random state. With $D_m/(km)\to t$ this
gives, at fixed $k$, some positive fraction below which the supports are
entanglement breaking with probability tending to one. So the fact behind
Statement 4 was known in this form, without a value for the fraction. For
small $t$ this is what Statement 4 makes explicit, with $t_{\rm L}$ close to
$1/(4k^3)$ for large $k$.

† In the other direction there is a direct argument, which does not use that
outline. Suppose a finite support is entanglement breaking:
$T(a)=\sum_j\operatorname{Tr}(P_ja)M_j$ with Alice rays $P_j$, $M_j\ge0$ and
$\sum_jM_j=I$. Let $a_0=I$ and $a_1,\ldots,a_{k^2-1}$ be the basis of
Statement 3. Since $\sum_{i\ge0}\operatorname{Tr}(Pa_i)a_i=kP$, one has
$\sum_{i\ge0}T_{a_i}^2=k\sum_jM_jT_{P_j}$. Its normalised trace gives
$$
 1+\sum_{i\ge1}\tau_{1,m}(T_{a_i}^2)\ \le\ k\max_P\lambda_{\max}(T_P) .
$$
Almost surely $\tau_{1,m}(T_{a_i}^2)\to t$ by Statement 2a. For $t<1-1/k$ the
largest eigenvalue tends, uniformly in $P$, to the upper end
$(\sqrt{1-t}+\sqrt{(k-1)t})^2/k$ of the law used in Statement 4. (There is no
atom at $1$, so this is the limiting norm of $T_P$. Rounding of ranks and
finite nets work as there.) So if the supports are entanglement breaking in
infinitely many dimensions, then
$(k^2-1)t\le(k-2)t+2\sqrt{(k-1)t(1-t)}$, that is
$$
 t\le t_{\rm N}:=\frac{4(k-1)}{(k^2-k+1)^2+4(k-1)} ,
$$
which is close to $4/k^3$ for large $k$. For $t\ge1-1/k$ they are not
entanglement breaking either, since the right side of the inequality is at
most $k$ and the left side tends to
$1+(k^2-1)t\ge k^2-k+1/k>k$. The power $k^{-3}$ of $t_{\rm L}$ is therefore the
right one. Aubrun–Szarek–Ye state the same power in their §7.2, in the form
$s_0\ge c_0kD_m\min(k,D_m)$ with an unspecified constant. We have not
searched for the direct argument in print.

† For $k\ge17$ one has $t_{\rm N}<t_{\rm P}$. So for
$t_{\rm N}<t<t_{\rm P}$, almost surely in all sufficiently large dimensions,
the supports are PPT and *not* entanglement breaking, although the limiting
map is. (Indeed $t_{\rm P}>1/(4k^2)$, and
$(k^2-k+1)^2>k^2(k-1)^2\ge16k^2(k-1)$ for $k\ge17$.) For $k\le16$ this argument
decides nothing below $t_{\rm P}$.

† This is no contradiction. The measurement on words asks for the first
letter and whether the word is empty. These questions are not in the algebra
generated by the letters, so convergence of polynomials does not carry
them back to a finite support.

## What to test at the other fractions

::: {.statement title="5. A necessary and sufficient trace test, with a gap bound"}
At finite $m$ let $A_m$ be the exact one-site supporting price at the
flat mean. Write $W=\sum_j A_m^{(j)}$ in this section only,
$\Delta=nF_1-F_n$ and $r_K=\tau_{n,m}(W-C_K)_+$, meaning the
trace **after** taking positive part. For every $K$ and $0<\eta<1$,
$$
 r_K\le \sqrt{nL}\left(\sqrt{n e_\eta}+\sqrt{n e_\eta+\Delta}\right),
 \qquad L=\log_2(k/\eta).
$$
Under [H1]{.usehyp}, for fixed $n$, $r_K$ has a deterministic limit
$R_K$ for each fixed $K$, simultaneously almost surely.
Then $f_n=n f_1$ if and only if $R_K=0$ for every $K$.
An equivalent condition is the bounded-price net hypothesis H3 of
[mc-edge]{.node}, Statement 9,
with $n$ in place of two. In particular any single $R_K>0$ would imply
$$
 \liminf_m (E_F-E_C)(\alpha_m)
 \ \ge\ \frac1n\left[\left(\frac{R_K}{\sqrt{nL}}-
 \sqrt{n e_\eta}\right)_+^2-n e_\eta\right]_+
$$
for every $\eta$, strictly positive for sufficiently small $\eta$.
The right side is at most $R_K^2/(n^2\log_2(k/\eta))$. It certifies the
sign of a gap and is a poor guide to its size.
:::

::: proof
::: {.step #near-price}
Compare prices using the **same** product preparation.

::: pf
Let $B$ be the optimal block price. Both $B$ and $W$ lie below all
product bills, by the field formula. Use a product of optimal one-site
ensembles, with unit atoms $v_i$ and probabilities $p_i$. For atom $i$
take the sum $Q_i$ of the $n$ local bills from smoothing its local
outputs with $\eta$. Thus $0\le Q_i\le nL I$, and the weighted cost
is at most $nF_1+n e_\eta$. For $Y=B,W$ and any unitary $U$,
Cauchy–Schwarz applied to the two lists
$\sqrt{p_i}(Q_i-Y)^{1/2}v_i$ and $\sqrt{p_i}(Q_i-Y)^{1/2}Uv_i$ gives
$$
 \left|\sum_i p_i\langle v_i,(Q_i-Y)Uv_i\rangle\right|
 \le\sqrt{(nF_1+n e_\eta-\tau_{n,m}Y)(nL-\tau_{n,m}Y)} .
$$
The second factor uses that the rotated mean is still flat.
Subtract the two sums and take $U$ the sign of $W-B$, extended by $1$
on the kernel. This bounds $\tau_{n,m}|W-B|$ by the asserted right
side. Since $B\le C_K$, testing on the positive spectral subspace of
$W-C_K$ yields the claim.
:::
:::

::: {.step #rho-limit}
Approximate the exact price in mean absolute value.

::: pf
The same comparison at $n=1$ against any feasible $Y$ with
$0\le F_1-\tau_{1,m}Y\le a$ gives
$$
 \tau_{1,m}|A_m-Y|\le
 \sqrt{L e_\eta}+\sqrt{(e_\eta+a)(L+a)}.
$$
Statement 1's repaired finite iteration supplies such $Y$ to arbitrary
$a>0$, with fixed net and iteration count independent of $m$.
Choose $\eta$ small first, then $a$ small. The trace of the positive
defect changes by at most $n\tau_{1,m}|A_m-Y|$, because the trace of
positive part is the maximum pairing against an effect $0\le M\le I$.
For the approximants the trace converges, including the positive parts,
by the first step of Statement 1. Their deterministic limits therefore specify
$R_K$. The same event works for every field by continuity, or by taking
a countable dense list and using the Lipschitz bound in $C_K$.
:::
:::

::: {.step #net-test}
If $f_n=n f_1$ then $\Delta\to0$. Take the dimension limit followed by
$\eta\downarrow0$ in the first estimate. Conversely, if all $R_K=0$,
subtract from $W$ the sum of its positive defects on any one finite
net. This meets that net at a trace loss tending to zero. Sending its
approximation error to zero gives $f_n\ge n f_1$. Product preparations
give equality. The same proof works directly under the bounded-price
net hypothesis. Solving the estimate for $\Delta$ and using
$E_C\le F_n/n$ gives the gap claim, the transfer in [mc-edge]{.node},
Statement 6.
:::

::: {.step .qed}
Here is why one can also insist on **bounded** one-site prices in the
necessary condition. For a fixed net write $M=\log_2 k$,
$L_0=\max\{nM,\max_K\|K+z(K)I\|\}$ on the net.
Take $S>2L_0$, $R=S+(n-1)M$ and clip $A_m$ from below at $-R$.
The sum $W'$ of the clipped prices obeys
$$
 W'\le\max(W,-SI)\le g(W),\qquad g(x)=S^2/(S-x)-S.
$$
The first comparison is scalar on the simultaneous eigenbasis of the
sites since $A_m\le MI$. For the second, $g(x)\ge x,-S$ when $x<S$.
Set $P_K=(W-C_K)_+$. Then $W\le C_K+P_K$ and
$\|P_K\|\le nM$. Inversion reverses positive
definite order (conjugate by the square root of one side), so
$g(W)\le g(C_K+P_K)\le C_K+P_K+4L_0^2 I/(S-2L_0)$.
Subtract $4L_0^2/[n(S-2L_0)]$ per clipped site. The repaired bounded
one-site price loses arbitrarily little trace for large fixed $S$ and
its sum has trace defects at most $r_K$ on the net. This is precisely
the required bounded version.
:::
:::

::: {.statement number="5a" title="One bounded optimal price in the word model"}
For $t<1/k$ a single bounded Hermitian operator $A$ in the weak closure
of $\mathcal A_1$ attains $f_1$ and satisfies
$$
 R_K=\tau_n\left[\left(\sum_j A^{(j)}-C_K\right)_+\right]
$$
for every $n,K$. Thus throughout this range one can test the actual
operator inequality on word vectors. In particular for $t\le t_{\rm P}$
the sums of this one price attain the block optima.
:::

::: proof
::: {.step #bounded-contacts}
By Statement 4's lower-edge calculation every one-site output has
smallest eigenvalue at least $x_-(t)/2$ eventually. † Take an optimal
finite preparation with atoms $v_i$, outputs $\sigma_i$, and effects $M_i$,
the weighted projectors on the $v_i$ times the input dimension, so that
$\sum_iM_i=I$. Each $v_i$ is a contact vector as in the last step of
Statement 1: the optimal price and the entropy bill agree there, and
$A_mv_i=T_{K_i}v_i$ with $K_i=-\log_2\sigma_i$. Hence
$A_mM_i=T_{K_i}M_i$, and summing gives
$A_m=\sum_i T_{K_i}M_i$. Expand in Alice matrix units $e_{ab}$.
Each $\sum_i(K_i)_{ab}M_i$ has norm at most
$\log_2(2/x_-(t))$ by Cauchy–Schwarz on the lists $M_i^{1/2}v$ and
$M_i^{1/2}w$ for unit vectors $v,w$. Hence
$\|A_m\|\le C=k^2\log_2(2/x_-(t))$ eventually.
:::
::: {.step #bounded-approximation}
† The prices $A_m$ are limits of approximants that pass to the word model
and obey the same bound $C$.

::: pf
Statement 5 supplies feasible prices $Y$, built from the letters by finitely
many linear combinations and positive parts, with
$\tau_{1,m}|A_m-Y|$ as small as we like, uniformly in large $m$.

They may exceed the bound $C$, so clip: replace each eigenvalue of $Y$
above $C$ by $C$ and each below $-C$ by $-C$. This at most doubles the
error. Let $Q$ be the spectral projection of $Y$ above $C$ minus the one
below $-C$. Since $-C\le A_m\le C$, the trace of the amount clipped is at
most $\tau_{1,m}((Y-A_m)Q)\le\tau_{1,m}|Y-A_m|$.

Clipping is $x\mapsto x-(x-C)_++(-x-C)_+$. So the first step of
Statement 1 applies, and for each fixed $j$ the clipped approximants
$Y_{jm}$ pass to the word model in all joint trace moments. Choose the
errors tending to zero with $j$. Their limiting operators $Y_j$ are Cauchy in trace
length because for bounded differences
$\tau((Y_j-Y_l)^2)\le2C\tau|Y_j-Y_l|$ and the latter absolute moment
passes to the limit as well.
:::
:::
::: {.step .qed}
On each word vector the same Cauchy property follows by bounded right
multiplication. The common bound $C$ extends this convergence to every
vector, defining $A$ in the weak closure. Its trace is $f_1$.
For any fixed $K$ take first the finite matrix limit in the defects for
$Y_{jm}$, then $j\to\infty$. The error on the finite side is at most
$n$ times the mean absolute price error. On the limiting side, tensor
products and continuous functions preserve convergence on vectors for
uniformly bounded operators by polynomial approximation. This proves
the formula. For $n=1$ the defects vanish, so $A$ is feasible.
Indeed the positive part still commutes with right multiplication and
vanishing trace forces it to vanish by faithfulness. The same applies
at every length under Statement 3.
:::
:::

**Fields that cannot witness a violation.** For any finite model or the
word model, take a basis of Alice words built by measuring one letter
at a time, with each next orthonormal basis allowed to depend on earlier
outcomes. Every field diagonal in that basis passes the sum-of-prices
test. Indeed the bill bounds the Shannon entropy of the observed word,
by the scalar relative entropy inequality. Expand that entropy as a sum
of conditional entropies. Each is at least the mean one-site price on
the conditioned inputs, since measuring an output in a basis increases
entropy by scalar concavity on the diagonal. Summing over past histories
leaves the original marginal of each unmeasured input. This proves the
operator test by evaluating on vectors. It uses no commutation of
compressed diagonal effects. It extends the product-field check of
[mc-edge]{.node}, Statement 9.

## What the symmetry actually fixes

::: {.statement title="6. Alice rotations and permutations exhaust the complex-linear price symmetries"}
On $\mathcal A_n$, for $0<t<1$, the complex-linear trace-preserving
automorphisms carrying the whole set $\{C_K\}$ onto itself are independent conjugations
of the Alice letters by unitaries, followed by a permutation of the sites.
An automorphism here is an invertible complex-linear change of observables
preserving products, adjoints and identity, as in changing the basis of
a qubit. The fixed algebra is the norm closure of linear combinations of
words averaged over these operations. Even for one site it contains two
noncommuting observables. In particular it is strictly larger than the
algebra of functions of Bob's compressed partial trace.
† There is one more symmetry, which is not complex-linear: complex conjugation
of all letters. It does not change these conclusions.
:::

::: proof
::: {.step #recover-letters}
Write $T^{[n]}=T^{\otimes n}$. The bills span the image of this linear
map since they include $(\log_2 k^n)I$ and shifts of every Hermitian
letter. Moreover $T^{[n]}$ is injective. For tensor words in an
orthonormal basis of Alice letters formed of identity and traceless
matrices, their images remain orthogonal and have squared trace lengths
$t^j$ with $j$ the number of traceless places. This follows by the
two-letter trace at the start of the node. Thus a price symmetry induces
an invertible unital adjoint-preserving linear map $R$ on Alice matrices.
It preserves $z(K)$, since each Hermitian direction modulo scalars has
just one representative of partition sum one. Applying this to real
multiples shows $\operatorname{Tr}(RK)^l=\operatorname{Tr} K^l$ for
every positive integer $l$ by Taylor expansion of the exponential.
Polarise the second and third moments. The first preserves the trace
inner product. The second gives
$\operatorname{Tr}((RK)^2 RB)=\operatorname{Tr}(K^2 B)$ for all
Hermitian $B$, hence $R(K^2)=(RK)^2$. Thus $R$ preserves
$ab+ba$ by expanding a square.
:::
::: {.step #one-site-subspaces}
Preservation of both trace inner products forces $R$ to preserve each
weight $j$ separately since the numbers $t^j$ are distinct. On weight
one the alternating third moment also preserves commutators. Indeed
$\tau(T_a T_b T_c)=t^2\operatorname{tr}_k(abc)$ for traceless letters
by the word action of Statement 2a. Mixed-site triples have zero trace.
Subtract the formula in the opposite order of the first two letters and
pair with all weight-one tests. Since the commutator $[a,b]=ab-ba$
stays in weight one, $R[a,b]=[Ra,Rb]$ there.

The minimal nonzero linear subspaces of weight one closed under taking
commutators with arbitrary weight-one elements are the individual sites.
For a nonzero component first bracket with a matrix at that site to get
a nonzero element supported there. A nonzero traceless matrix generates
all traceless units this way. For an off-diagonal entry, repeatedly
commute with a diagonal whose ordered nonzero differences are distinct
and interpolate a polynomial in that operation to isolate a matrix
unit. A nonzero traceless diagonal first gives such a unit by commutation.
The reverse unit gives a diagonal difference, and commuting that with
matrix units and then taking further commutators generates all the rest.
Thus $R$ permutes the sites.
:::
::: {.step #conjugate}
After undoing the permutation, $R$ on each site preserves products by
the sum and difference identities. It is unitary conjugation there.
Indeed the images of the diagonal units are orthogonal rank-one
projections and the images of $e_{i1}$ carry a chosen first unit vector
to an orthonormal basis in those lines. Products across disjoint sites
are recovered from their symmetrised products, so this determines $R$.
Conversely all these transformations preserve the free word inner
products, act by unitaries on word vectors and give the claimed
automorphisms. Averaging over Haar unitaries and permutations preserves
feasibility and the trace of a price. It is a norm contraction on
polynomials, hence on their closure. Applying it to polynomial
approximations of a fixed element proves the fixed-algebra description.
:::
::: {.step .qed}
In the notation of Statement 3 take
$$
 B=\sum_i T_{a_i}^2,\qquad
 C=\sum_{ijl}\overline{\operatorname{tr}_k(a_i a_j a_l)}
           T_{a_i}T_{a_j}T_{a_l}.
$$
Both are Hermitian and invariant since changing the Hermitian
orthonormal basis gives a real orthogonal change of indices.
Including the identity letter in $B$ gives $I+B$, the compression
of $k I_A\otimes\operatorname{Tr}_A p$, with the partial trace
understood as the sum of diagonal blocks. This follows by matrix-unit
completeness. The length-five term of $[B,C]$ on the empty word is a
nonzero multiple of the difference of the two orders of concatenating
their coefficient tensors, by the insertion rule. For example take
three orthogonal Pauli letters on a two-dimensional subspace, rescaled
to unit length. Their triple trace in order is nonzero. Prepend two
copies of the first letter. The forward coefficient is nonzero and
the reversed coefficient vanishes because the last two letters differ.
Thus $B,C$ do not commute.

† Complex conjugation sends $T_a$ to $T_{\bar a}$ and complex coefficients to
their conjugates. It preserves products and adjoints. The trace of a word is
a real polynomial in traces $\operatorname{tr}_k$ of products of its letters,
so it goes to its complex conjugate, and Hermitian elements keep their
trace. Since $z(\overline K)=z(K)$, the price $C_K$ goes to
$C_{\overline K}$. The matrices $\bar a_i$ again form a Hermitian orthonormal
basis, so $B$ and $C$ are unchanged. Any other conjugate-linear symmetry of
this kind is this one followed by a complex-linear one. An optimal price might still be a function
of $B$, but averaging cannot justify that restriction.
:::
:::

## Two different limits

::: {.statement title="7. A test on means and a computable lower bound"}
Assume [H1]{.usehyp}. Write $a_{m,n}=\mathbb E F_n/n$. Then
$E_C(\alpha_m)\to f_*$ almost surely if and only if for every
$\epsilon>0$, eventually $a_{m,n}\ge f_*-\epsilon$ for **all** $n$.
One unconditional lower bound on $\liminf_m E_C(\alpha_m)$ is
$$
 \max\left(0,-\frac{1}{kt}\int \frac{y}{k}\log_2\frac{y}{k}\,
 d b_t^{\boxplus k^2}(y)\right).
$$
Here $0\log 0=0$ and the law is the explicit one of
[Fukuda–Nechita, Proposition 2.9, Eq. (2.29)](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf).
† At finite $m$ this is the known bound of formation from below by
$S(B)-S(AB)$, the *coherent information*. Only its value in the limit is
computed here.
:::

::: proof
::: {.step #means}
At each $m$, subadditivity of $F_n$ gives $F_n/n\to E_C$ by splitting
into blocks of any fixed length and a bounded remainder. Since
$0\le F_n/n\le\log_2 k$, bounded convergence and subadditivity of
the means give $\mathbb E E_C=\inf_n a_{m,n}$. At fixed $n$, Statement 1
gives $a_{m,n}\to f_n/n$, hence $\limsup_m\mathbb E E_C\le f_*$.
By [mc-edge]{.node}, Statement 13,
the cost differs from its mean by $o(1)$ almost surely. Indeed the
two-sided probability bound at any $v>0$ is
$2\exp[-kmD_m v^2/(12J_k^2)]$ with
$J_k=\pi\sqrt{\ln^2(2k)+2\ln(2k)+2}/\ln 2$, summable over $m$. The group constant comes from
[Meckes–Meckes, Corollary 17](../refs/meckes-2012-spectral-measures-1210.2681/paper.pdf)
applied with Lipschitz constant $J_k/\sqrt{D_m}$.
This proves the equivalence. Concentration alone cannot supply its
hypothesis. The deterministic array $F_{m,n}=\min(n,m)$ is subadditive,
has zero fluctuations even for arbitrary moving $n$, and has fixed-length
limits $n$ while its regularised values vanish. This example tests
the inference, without claiming these are quantum roofs.
:::
::: {.step .qed}
On a pure preparation append the label as a classical register. Strong
subadditivity bounds $S(A|B)$ from below by its conditional version
with the label, the negative mean entanglement. Thus formation is at
least $S(B)-S(AB)$ and the bound adds on powers. For $R_B=\operatorname{Tr}_A P_m$
this is $-\operatorname{Tr}(R_B\log_2 R_B)/D_m$.
Use the $k^2$ unitaries $u_{ij}e_a=e^{2\pi i ja/k}e_{a+i\bmod k}$
for $0\le i,j<k$. Summing their conjugations on the matrix units gives
$k I_A\otimes R_B=\sum_{ij}u_{ij}P_m u_{ij}^*$.
Their trace orthogonality gives free rotated projections in the limit
by precisely the alternating-word argument of Statement 4. This is the
twirl calculation of [mc-edge]{.node}, Statement 14. Polynomial approximation of $x\log x$ on $[0,k]$
and $m/D_m\to1/(kt)$ give the integral. The bound only uses an additive
entropy difference and can be zero.
:::
:::

## The sphere integral and the missing eigenvalue

::: {.statement title="8. Cooling with the average held fixed"}
For any finite support of rank $r$ with Alice output dimension $d$,
write $s(v)$ for the output entropy of a unit ray and $F$ for formation
at the flat mean. With $\nu$ uniform on rays and $\beta>0$ define
$$
 G_\beta=\sup_{H=H^*}\left\{\frac{\operatorname{Tr}H}{r}
 -\frac1{\beta r}\ln\int
 e^{-\beta r(s(v)-v^*Hv)}d\nu(v)\right\}.
$$
For $0<\eta,\delta<1$,
$$
 F\le G_\beta\le F+ e_\eta+2\sqrt\delta\log_2(d/\eta)
                        +\beta^{-1}\ln(1/\delta).
$$
Thus the zero-temperature limit (sending $\beta$ to infinity) is
uniform in input rank at fixed output dimension.
:::

::: proof
::: {.step #caps}
Use an optimal feasible price for the lower bound. For the upper bound
replace each atom $v$ of an optimal preparation by a uniform cap
$|u^*v|^2\ge1-\delta$. Its mass under $\nu$ is $\delta^{r-1}$
by normalising independent complex Gaussians. Indeed condition on
all squared moduli except the first and integrate the exponential
tail of the first. The cap mean projector is a common linear combination
of $vv^*$ and identity by unitary invariance. Consequently the mixture
of caps still has flat mean. Its density relative to $\nu$ is at most
$\delta^{1-r}$. Inside the cap the bill smoothed at $v$ gives
$s(u)\le s(v)+e_\eta+2\sqrt\delta\log_2(d/\eta)$
since the two projectors differ in trace norm by at most $2\sqrt\delta$.
:::
::: {.step .qed}
Bound the uniform integral from below by the cap mixture integral
times $\delta^{r-1}$, and apply Jensen's inequality to the exponential.
The contribution of $H$ cancels by the preserved mean. This gives
the stated bound. For example take $\eta=\delta=1/\beta$ for $\beta>1$.
:::
:::

**Where spectral density stops.** On a fixed net the integrand with the
cheapest bill is the maximum of the field integrands. Replacing maximum
by sum changes the expression by at most $\ln(s)/(\beta r)$ for $s$
fields. Each individual integral for $X=C_K-H$ is the spherical average
of $e^{-\beta r v^*Xv}$. There is an exact determinant formula after
taking a transform in the squared radius $y$. For $b> -\lambda_{\min}(X)$,
$$
 \int_0^\infty \frac{y^{r-1}e^{-by}}{(r-1)!}
    \int e^{-yv^*Xv}\,d\nu(v)\,dy=\det(bI+X)^{-1}.
$$
Diagonalise and integrate the complex Gaussian with density proportional
to $e^{-z^*(bI+X)z}$ with volume $d^{2r}z/\pi^r$, once in coordinates
and once radially. This is the commuting Gaussian integral behind the
determinant-ratio method. At fixed radius a single eigenvalue can still
matter. Compare $X=I$ with $X=I-|1\rangle\langle1|$. They have the same
limiting trace moments. For the second, the integral at $y=\beta r$ is
$(r-1)\int_0^1 u^{r-2}e^{-\beta r u}du$. Its logarithm divided by $r$
tends for $\beta>1$ to $-1-\ln\beta$ instead of $-\beta$.
To verify this, bound the integrand by the exponential of its maximum
logarithm and below on a small interval around $u=1/\beta$, then shrink
that interval. Thus the proposed evaluation from the limiting density
alone fails **before** optimising $H$. Statement 1 bypasses the
exceptional eigenvalues by repairing a price in trace. No uncontrolled
stationary-point approximation enters the additivity result.

## Closest prior results

[Hayden–Leung–Winter, Theorem IV.1, Eqs. (7)–(9), and the discussion
of Eq. (20)](../refs/hayden-2004-generic-quant-ph-0407049/paper.pdf)
already study high formation on random subspaces and ask about additivity
for random states (final question 3). The minimum over one copy bounds
formation from below. It provides no equality with cost on its own.
† Their Table I is for $d_A=d$, $d_B=d\log d$ and rank $d^2/(\log d)^6$, so both
dimensions grow. There the entry "$E_f\ (=E_c)$" carries a star on the
equality, their mark for statements that assume the additivity conjecture
for formation (§V.B).
[Matsumoto–Shimono–Winter, Theorem 1, Eq. (7), and Eq. (19)](../refs/matsumoto-2002-additivity-holevo-eof-quant-ph-0206148/paper.pdf)
identify the channel optimisation and discuss symmetry.
[Audenaert–Braunstein, Proposition 1 and Lemma 1, Eqs. (7)–(9)](../refs/audenaert-2003-strong-superadditivity-quant-ph-0303045/paper.pdf)
give the dual contact and sum-of-prices principles. The estimate in
Statement 5 is quantitative at the prescribed flat state in changing
dimension.

[Vidal–Dür–Cirac, Eqs. (16) and (19)–(21)](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf)
supply the finite measurement implication, also
[Zhao–Chen, Lemma 3](../refs/zhao-2019-eb-1901.04389/paper.pdf).
In the former paper the plus-transpose channel of Eqs. (28)–(30) is an
example. The antisymmetric qutrit support in Eqs. (22)–(23) explicitly
falls outside their measurement theorem. The antisymmetric additivity
argument is separate, as in [mc-meanfield]{.node}, Statement 7.

[Collins–Fukuda–Nechita, Theorems 3.1 and 3.4](../refs/collins-2011-entropy-input-1111.6269/paper.pdf)
and [Fukuda–Nechita, Theorem 5.2](../refs/fukuda-2012-well-behaved-inputs-1212.1630/paper.pdf)
compare prescribed classes of input sequences for conjugate channels.
[Belinschi–Collins–Nechita, Theorems 5.2 and 6.2](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf)
compute the one-copy minimum and the Bell output, and
[Fukuda–Nechita, Proposition 4.4 and Theorem 10.1](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
give uniform lower bounds on minima and the partial-transpose threshold.
† The closest statement on additivity in this very regime is
[Fukuda–Nechita, Theorem 8.4 with Remark 10.2](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf).
For $t$ of order $k^{-2}$ or smaller the same random channels are almost
additive for the minimum output Rényi entropies of every order $p\in[0,2]$:
the minimum on any number of identical copies, divided by that number, is
almost surely at least $1-o(1)$ times the one-copy minimum, as $k\to\infty$
after the large dimension. This includes the von Neumann entropy $p=1$. It
concerns the minimum. Formation and cost at the flat state are not
treated.

† For separability of random states with both dimensions large or one fixed
see [Aubrun–Szarek–Ye, Theorem 2.3 and §7.2](../refs/aubrun-2011-entanglement-thresholds-1106.2264/paper.pdf),
and for random channels with equal input and output dimension $d$
[Nechita–Park, Proposition 2.5](../refs/nechita-2024-random-covariant-channels-2403.03667/paper.pdf), who collect
from earlier work a PPT threshold at environment dimension $4d^2$ and an
entanglement-breaking threshold between $C_1d^3$ and $C_2d^3(\log d)^2$. In
that regime the two are far apart. That is why Statement 3 must be read as
a statement on the limiting map at fixed $k$.

The additions proposed here are an explicit measurement on the free
word space up to the partial-transpose threshold, an explicit
finite-support interval for actual
cost, and the limiting trace and price arguments. Neither interval is
evidence of equality at a fraction where the Bell input violates
additivity of the minimum.

† *What was searched.* For a prior form of "(iii) gives (i)" in Statement 3 and
for formation of random flat states: three web searches on 2026-12-22
(entanglement-breaking and PPT thresholds of random channels;
entanglement-breaking random subspaces; additivity of formation for random
states), the papers named in this section, and the survey of
[Collins–Nechita, §4](../refs/collins-2015-random-matrix-survey-1509.04689/paper.pdf),
whose thresholds are for random states. Nothing was found. This is a short
search and no proof of novelty.

## On the house disc

For the logical letters $|00\rangle,|11\rangle$ Alice reads a bit.
In the flat problem $T_a=\operatorname{diag}(a_{00},a_{11})$ and its
tensor powers keep the word diagonal. A state of the generated algebra
is a law on words and the trace is the fair law. Split it into point
masses. They cost zero, $H=0$ is feasible, the trace defects vanish
and the conditional-entropy lower bound is zero at every length.
The actual two-outcome measurement gives Statement 2 directly.
Conjugations preserving the diagonal need only permute the two letters
on this algebra, whose invariant observables are scalar at one site.
The injection of Alice matrices used in Statement 6 fails. There is no
free word tree, random fraction or measurement threshold. † The matrix of
Statement 3 is $D=I+Z\otimes Z$, with eigenvalues $0$ and $2$. So the map is
PPT, with nothing to spare, and it is entanglement breaking. In
Statement 4a the Bell vector on two logical bits gives Alice
$(|00\rangle\langle00|+|11\rangle\langle11|)/2$, one bit, against a one-copy
minimum of zero. The sphere
integral of a diagonal bill is the average with uniform squared
amplitudes on the probability simplex, uniform on $[0,1]$ for one bit.
Statement 8 gives its optimised cold limit zero at the centre.
The deterministic array counterexample in Statement 7 has no counterpart
for this additive family.

Away from the centre retain the full logical matrix algebra to prescribe
coherences. At $(I+xX+zZ)/2$ the endpoints of the equal-cost real chord
have Bloch numbers $\pm\sqrt{1-x^2}+ix$. Their cost is
$h_2((1+\sqrt{1-x^2})/2)$ per copy by [rb-formation]{.node},
Statement 1, and [qb-formation]{.node}, Statement 2. The same
measurement makes products of this chord optimal at every length by
Statement 2, also [mc-ladder]{.node}, Statement 9. On this disc
$S(B)-S(AB)=h_2((1+z)/2)-h_2((1+\sqrt{x^2+z^2})/2)$.
The trace-length comparison and cap averaging in Statements 5 and 8
were specifically for the flat mean.

## What was built

[Finite solver](../src/mc-free/free.py) · [all finite runs](../runs/mc-free/prices.json) ·
[word measurement](../src/mc-free/words.py) · [block checks and
thresholds](../runs/mc-free/words.json) ·
[table generator](../src/mc-free/report.py) · [full numerical
tables](../runs/mc-free/tables.md) · [tests](../test/mc-free/test_free.py).

For a qubit at one site write $X_i=T_{a_i}$ as in Statement 4. A
$D$ by $s$ matrix $V$ satisfying $VV^*=I$ gives a preparation by its
columns, with probabilities their squared lengths divided by $D$.
Optimise over row polar factors $V=(YY^*)^{-1/2}Y$ of unrestricted
full-row-rank matrices with $s=D^2+2D$. If $G$ is the half-gradient
of the sum of column costs weighted by squared lengths, fit
$H=(GV^*+VG^*)/2$. This matrix is only a candidate, irrespective of
optimiser status.

::: {.statement title="9. The one-qubit field cover"}
Use natural units for the vector $b\in\mathbb R^3$, with prices in bits.
Put
$$
 g(b)=\lambda_{\min}\left(-H-\sum_i b_i X_i/\ln2\right)
      +\ln(2\cosh |b|)/\ln2 .
$$
On a cube of half-side $h$ at minimum distance $r$ from zero a lower
bound for $g$ is the least corner value minus
$3h^2/[2\ln2\max(1,r)]$. Given a lower bound $a$ on $[-B,B]^3$,
$H+(a-\log_2(1+e^{-2B}))I$ is feasible for every field.
:::

::: proof
::: {.step #corners}
The eigenvalue term is concave as an infimum of affine functions.
The Hessian of $\ln(2\cosh |b|)$ has radial and transverse eigenvalues
$1/\cosh^2|b|$ and $\tanh(|b|)/|b|$, with continuous limits at zero.
Both are at most $1/\max(1,r)$ on the cube, since
$u\le\sinh(u)\cosh(u)$ for $u\ge0$. At an interior point use
independent endpoint choices coordinate by coordinate with that mean.
The mean squared displacement is at most $3h^2$. Taylor's inequality
for the smooth term and concavity for the other give the claim.
:::
::: {.step .qed}
All qubit fields occur up to a scalar. On a radial half-line each unit
vector's bill apart from $-H$ is
$[(1-x)|b|+\ln(1+e^{-2|b|})]/\ln2$ with $x\le1$ the mean of a
compressed Pauli direction. Past radius $B$ it therefore loses at most
the stated tail relative to radius $B$. Minimise and apply the field
criterion. On the house disc $X_1=X_2=0$, $X_3=Z$. At $H=0$ the
exact infimum is zero as $|b_3|\to\infty$.
:::
:::

The search divides each retained cube into eight equal subcubes.
A cube can be dropped if its lower bound is within the target of,
or above, the best upper estimate so far. The minimum of the current
bounds and the best upper estimate minus the target remains a lower
bound even at a budget stop. Zero can initialise the upper estimate
for the global infimum including the tail, since the fitted price
has mean equal to the preparation cost by homogeneity. Smaller sampled
values only decrease the pruning threshold. For the pruned cubes this
argument only needs a nonincreasing threshold.

For the pair we minimise the ray entropy less the sum of the **unshifted**
fitted prices, using a Bell initialisation, a product of fitted columns
and independent Gaussian starts. The reported impurity is one minus
the largest squared Schmidt coefficient across **sites**. This search
cannot supply a lower bound. The upper endpoint for $F_2/2$ uses the
product preparation. The lower endpoint uses Statement 4's axis test
if it passes, the finite entropy difference of Statement 7 and, for
$D\ge m/2$, the negative-part estimate of [mc-largen]{.node}, Statement 2.
In the latter, $A$ keeps the magnitudes of negative eigenvalues of the
support projection after transposing Alice indices. With $b=3\|A\|/2$
the estimate is
$\operatorname{Tr}(A^2)(b-\ln(1+b))/(Db^2\ln 2)$, omitted for
$b\le10^{-8}$.

## Results and domain of validity

**Numerical, without rounding certificates.** Each row below is the
first draw of a size, with endpoints rounded out after floating-point
calculation. The [full table](../runs/mc-free/tables.md) gives both
draws and all matching ranges of the earlier
[exploration, §2.3](../explore/large-n/susy.md). These are optimisation
bounds on the stated samples, with no sampling or extrapolation error
claim about $f_1$ or $f_2$.

| $t$ | $m$ | $D$ | $F_1$ | $F_2/2$ |
|---:|---:|---:|---:|---:|
| 0.5 | 5 | 5 | 0.1523 to 0.1532 | 0.0096 to 0.1532 |
| 0.5 | 6 | 6 | 0.1926 to 0.1935 | 0.0084 to 0.1935 |
| 0.5 | 8 | 8 | 0.2186 to 0.2196 | 0.0089 to 0.2196 |
| 0.25 | 12 | 6 | 0.6236 to 0.6246 | 0.4106 to 0.6246 |
| 0.25 | 16 | 8 | 0.6559 to 0.6569 | 0.4657 to 0.6569 |
| 0.25 | 24 | 12 | 0.6276 to 0.6285 | 0.4204 to 0.6285 |
| 0.1 | 30 | 6 | 0.8401 to 0.8410 | 0.7577 to 0.8410 |
| 0.1 | 60 | 12 | 0.8391 to 0.8401 | 0.7543 to 0.8401 |
| 0.06 | 50 | 6 | 0.9050 to 0.9059 | 0.9050 to 0.9059 |
| 0.06 | 100 | 12 | 0.9196 to 0.9206 | 0.9196 to 0.9206 |
| 0.04 | 100 | 8 | 0.9353 to 0.9363 | 0.9353 to 0.9363 |
| 0.04 | 150 | 12 | 0.9300 to 0.9309 | 0.9300 to 0.9309 |
| 0.04 | 200 | 16 | 0.9382 to 0.9391 | 0.9382 to 0.9391 |

All 26 covers reached their target. The largest one-site interval
width was 0.000874932 bit. The largest frame residual was
7.532e-15 in operator norm. The selected frame on draw 8075
hit the iteration limit. Its price went through the same
field cover. The axis test passed on 9 draws.
Across 364 pair starts the largest final impurity was
2.54295e-10 and the smallest unshifted bill difference was
-4.90591e-06 bit.

The searches favour additivity for these qubit samples. They have little
power to exclude a different basin. Small negative raw bills fit inside
the error of the fitted one-site prices and came from nearly product
rays. At the largest fractions the actual two-copy intervals remain
wide. The covers improve the uncertain rank-five and rank-six examples
by bounding the pricing problem globally, although on one rank-five draw
the previous local search gave a narrower numerical range.

The finite script accepts complex qubit-output isometries with
orthonormality tolerance $10^{-10}$, valid positive integer ranks and
nonnegative integer seeds. It draws by complex Gaussian QR with column
phase correction. The two draw seeds are $1000m+34+j$ for $j=41,42$,
matching the previous qubit convention. The two ranks at $m=100$
reuse seeds, so the rows need not be independent across sizes.
Frame seeds add $1+100l$ for $l=0,\ldots,3$, stopping when the
width is below $10^{-3}$, otherwise keeping the narrowest trial.
Pair seeds add two and there are twelve random starts per draw.
Both searches use L-BFGS with function tolerance $10^{-13}$, gradient
tolerance $10^{-8}$, at most 600 iterations and memory 12. The log
gradient cutoff and minimum accepted squared polar singular value are
$10^{-15}$. The cube cover has $B=5$, target $0.0008$ bit and budget
350000 cubes. All field-cover stopping flags, frame residuals and
selected pair runs are in the data.

## How it was checked

The tests use the flat house bit, a single ray of known entropy, a
Bell pair with a spectator, finite differences for both gradients
and direct tensor amplitudes independent of the Pauli implementation.
They check the six-effect measurement against the actual reduced
state, the field cover against explicit bills including a budget stop,
and refusals of invalid sizes, isometries, projectors and ranks.
The word tests separately compute trace moments by recursively centring
alternating products and compare with the empty-word matrix elements
of the insertion and deletion rules.

The block check integrates the effect against identity and every
traceless basis letter at, below and above the threshold, on the root
and on an ordinary parent. Its domain is $k=2,3,4$ and $0<t<1$.
It sums over fourth-root phases and two-point Gaussian quadrature for
each successive fraction of remaining squared amplitude. That fraction
has density $(k-i)(1-x)^{k-i-1}$ at step $i=1,\ldots,k-1$ by the
uniform simplex law of normalised exponentials, independently of the
remaining proportions. Phase averaging removes all unequal exponents
through degree three. The remaining polynomials have degree at most
three in each fraction, within the quadrature rule. The tests allow
$10^{-11}$ error, including for positivity up to the threshold, and
check failure just above it. This is a finite floating-point check of
the identities used in the proof.

## Is this the natural form?

† Statement 3 is the natural one: on the space of words, entanglement breaking
and PPT are the same condition. With the words of Statement 2a one picture
shows why. The measurement on one parent and its children makes the positive
result a two-by-two determinant. The alternating chain that obstructs
it gives the very same determinant. It leaves open whether the
entropy inequality itself has a wider range.

† Statement 2 is the theorem of Vidal–Dür–Cirac and is best read as such.
Statement 5a would read well directly after Statement 1, so that
additivity up to $t_{\rm P}$ says that the sums of one bounded price are
optimal. It stays where it is because its proof uses the eigenvalue edge of
Statement 4 and because Part 2 cites the numbers.

## Unresolved / failed

- For $t>t_{\rm I}$ (Statement 11 of Part 2 settles
  $t_{\rm P}<t\le t_{\rm I}$) the sign of $2f_1-f_2$ and equality $f_*=f_1$
  are open here, in particular at rank fractions with a strict
  Bell-input violation. No positive limiting binding gap was found.
- For $t_{\rm F}<t\le t_{\rm P}$ every fixed block is additive in
  the limit. The measurement acts on the word Hilbert space, and the
  proof does not transfer it to finite matrices uniformly in block
  length. Statement 4 leaves equality of the actual cost limit with $f_*$
  open there and above. Concentration controls fluctuations only.
  † For $k\ge17$ the gap cannot be closed by showing the finite supports
  entanglement breaking up to $t_{\rm P}$: on the part
  $t_{\rm N}<t<t_{\rm P}$, by the last paragraphs on Statement 4, they are
  not. (Statement 13 of Part 2 treats a
  part of this interval for $k\ge3$ by another measurement.)
- The one-site optimal price has no closed formula here. The invariant
  algebra is noncommutative. The sphere integral alone does not remove
  its optimisation. Statement 5 gives a computable trace obstruction
  at any fixed field, with no identified violating field.
- Added on 22 December 2026, and read so far only by the model that wrote
  them: the passages marked †. New mathematics among them, in Part 1: the
  step on positive parts in Statement 1, the written-out form of
  Statement 2a, "(i) gives (ii)" in Statement 3, the last paragraphs on
  Statement 4 with the fraction $t_{\rm N}$, the clipping in Statement 5a,
  and complex conjugation in Statement 6. In Part 2: the qubit example after
  Statement 10, the range of the second test after Statement 12, the
  paragraph before Statement 13, the last step of its proof and the two
  remarks after it, and the explicit bound and its uniformity in
  Statement 14.

## Proposed dictionary entries

Local to this node, $t_{\rm P}$ is the exact threshold for the
measurement on word vectors and $t_{\rm F}$ a sufficient fraction for
vanishing binding in the original sequence. $R_K$ denotes limiting
positive-defect trace for the sum of the exact one-site prices.

## References fetched

Each directory contains `paper.pdf` and `paper.txt` from the indicated
arXiv copy.

- [Hayden–Leung–Winter, *Aspects of generic entanglement*, quant-ph/0407049](../refs/hayden-2004-generic-quant-ph-0407049/paper.pdf).
- [Nechita, *On the separability of unitarily invariant random quantum states*, 1802.00067](../refs/nechita-2018-unbalanced-1802.00067/paper.pdf).
- [Zhao–Chen, *Additivity of entanglement of formation via entanglement-breaking space*, 1901.04389](../refs/zhao-2019-eb-1901.04389/paper.pdf).

Read for the revision:

- [Aubrun–Szarek–Ye, *Entanglement thresholds for random induced states*, 1106.2264](../refs/aubrun-2011-entanglement-thresholds-1106.2264/paper.pdf).
- [Nechita–Park, *Random covariant quantum channels*, 2403.03667](../refs/nechita-2024-random-covariant-channels-2403.03667/paper.pdf).

## Part 2

For $k\ge3$ and $0<t\le1/(12k^2)$, the flat random state's
formation and cost agree almost surely in all sufficiently large
dimensions. This extends the interval in Statement 4. At larger
fractions a measurement can still pay for one site in the limit model
after it ceases to reproduce Alice's output. It suffices that its answer tells us **at least as much
about the other sites** as that output does. In the word model this
extends additivity at every fixed length through
$$
 t_{\rm I}=\frac{(2k-1)^2}{8k^2(k^2-1)+(2k-1)^2}>t_{\rm P}.
$$
The [new fractions](../runs/mc-free/part2.json) are $3/35$ for
a qubit and $25/601$ for a qutrit. The ratio to $t_{\rm P}$ tends
to two. The proof below includes a finite polynomial sign check,
with two exact implementations. These are draft results.

This interval still ends before the Bell violations of the minimum.
At $k=183$ and $t=1/10,1/2$ we can exclude the entropy fields of both
the Bell input and its two-dimensional improvement as witnesses for
a **two-copy** formation gap. A *witness* here is a field $K$ on two sites
with $R_K>0$ in the sense of Statement 5. The decision for all fields there
remains open.

### Reading correlations

The comparison we need is called the fully quantum less noisy order in
[Hirche–Rouzé–Stilck França, definition preceding Eq. (2.9)](../refs/hirche-2020-orders-2011.05949/paper.pdf).
Mutual information $I(A:R)=S(A)+S(R)-S(AR)$ counts, for example,
one bit for two copies of a fair classical bit. For a classical record
$L$ the difference $S(R)-I(L:R)$ is the average entropy given the record,
by diagonalising its blocks.
[Belzig–Gao–Smith–Wu, Eqs. (15)–(19), Lemma 4.1](../refs/belzig-2024-reverse-2411.19890/paper.pdf)
compare channels by differentiating relative entropy twice. (The *relative
entropy* of two density matrices is
$\operatorname{Tr}\rho(\log_2\rho-\log_2\sigma)$. Mutual information is
the relative entropy of a joint state to the product of its marginals.)

† Three things here are known. For a channel compared with its own
environment, the order is the *informational degradability* of
[Cross–Li–Smith, Appendix J](../refs/cross-2016-uniform-additivity-1601.05434/paper.pdf),
as Hirche et al. remark after their Eq. (2.9). Cross, Li and Smith use it to
exchange one site at a time and prove that another quantity, the coherent
information, is additive (Proposition J.1). The step from second
derivatives to relative entropies is Lemma 4.1, (ii) $\Rightarrow$ (i), of
Belzig et al. The entropy inequality it feeds is that of
[Vidal–Dür–Cirac, Eq. (21)](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf).
What we add is the test: a finite block matrix whose positivity gives the
order against a *measurement*, for every reference, even when the
reconstruction $D_l$ is not a state because it has **negative eigenvalues**.

::: {.statement title="10. A second moment that pays for the other sites"}
On a finite input let $T$ be the adjoint of a channel to Alice.
Take a measurement $M_l$ and trace-one Hermitian matrices $D_l$ on Alice.
Suppose $T(a)=\sum_l\operatorname{Tr}(D_l a)M_l$. For a Hermitian
orthonormal basis $a_1,\ldots,a_h$ of the traceless letters $E$ of
Statement 3, $h=k^2-1$, set $b_i(l)=\operatorname{Tr}(D_l a_i)$.
Suppose the following block matrix on $E\otimes\text{input}$ is positive
semidefinite,
$$
 G_{ij}=T(a_i a_j)-\sum_l b_i(l)b_j(l) M_l .
$$
Then $I(A:R)\le I(L:R)$ for every joint input with any finite reference
$R$. The two experiments keep the same reference. Only one of the
experiments is performed at a time. Statement 2's conclusions hold
if this test is available on each finite word truncation, or on the
given finite support for its finite conclusions.
:::

::: proof
::: {.step #p10-square}
Let the measured state be $X=\bigoplus_l X_l$, where the $X_l$ are
unnormalised states of $R$. The Alice experiment gives
$Y=\sum_l D_l\otimes X_l$. For an arbitrary complex matrix
$Z=I\otimes Z_0+\sum_i a_i\otimes Z_i$ put
$z_l=Z_0+\sum_i b_i(l)Z_i$. Then
$$
 \operatorname{Tr}Y Z^*Z\ \ge\ \sum_l\operatorname{Tr}X_l z_l^*z_l .
$$
The difference is the input expectation of
$\sum_{ij}G_{ij}\otimes Z_i^*Z_j$. This is a square by writing
$G_{ij}=B_i^* B_j$ using the block columns of $\sqrt G$. Terms involving
$Z_0$ cancel by reconstruction. Replacing $Z$ by $Z^*$ gives the
other order of the factors.
:::

::: {.step #p10-integral}
Join the product of the two input marginals to their joint state by a
line, with parameter $s\in[0,1]$. Thus $Y_0$ is the product of the
output marginals and likewise for $X_0$ (here the subscript denotes
position on the line). In natural units $I(A:R)$ is
$\operatorname{Tr}Y_1(\ln Y_1-\ln Y_0)$, since the logarithm of a product
state is the sum of its local logarithms on its support. The same holds
for $I(L:R)$. Both expressions vanish along with their first derivative
at $s=0$.

At $0\le s<1$, the second derivative for $Y$ is the integral from
$v=0$ to $1$ of
$$
 \sup_Z\big\{2\Re\operatorname{Tr}\dot Y Z^*
 -(1-v)\operatorname{Tr}Y_s Z^*Z-v\operatorname{Tr}Y_s ZZ^*\big\}.
$$
Indeed in an eigenbasis of $Y_s$ with positive eigenvalues $\lambda_i$,
complete each square. Integrating gives $|\dot Y_{ij}|^2$ times
$(\ln\lambda_i-\ln\lambda_j)/(\lambda_i-\lambda_j)$, with reciprocal
at equality. These are exactly the terms of
$\operatorname{Tr}\dot Y\, (d\ln Y_s/ds)$. This follows by differentiating
$\ln y=\int_0^\infty((1+u)^{-1}-(y+u)^{-1})\,du$ on the positive
support. In particular $\operatorname{Tr}Y_s(d\ln Y_s/ds)=
\operatorname{Tr}\dot Y=0$, giving the stated derivatives. Each joint
state is supported on the product of its marginal supports, since a
zero marginal probability kills the corresponding subspace. Thus the
initial support suffices throughout, and including rows and columns
outside it cannot increase the supremum. The same argument applies to
$X$, where one may take block diagonal tests.
:::

::: {.step .qed}
The linear term is unchanged by replacing $Z$ by $\bigoplus_l z_l$,
and both penalties can only decrease by the first step. So the second
derivative for $X$ dominates that for $Y$. Integrate twice, take the
continuous endpoint and return to bits. With the other Alice outputs
as $R$, this gives precisely $S(AR)\ge S(A)+\sum_l w_l S(R_l)$
of Statement 2. That proof now applies, using the original measurement
effects to condition the remaining input. Increasing finite word lengths
give a dense union. For a continuous measurement with continuous
matrix densities on a compact outcome space one may first compress to
finite length and take a finite combination preserving the mass, first
and second moments, by compactness of the convex hull as in Statement 2.
:::
:::

† **The smallest example.** For a qubit input let
$T(a)=\tfrac{1-\lambda}2\operatorname{Tr}(a)I+\lambda a$ with
$0<\lambda\le1$, which shrinks the Bloch sphere by $\lambda$. Measure a
uniform ray, $M_P=2P$, and take $D_P=I/2+r(P-I/2)$ with $r=3\lambda$.
For the three Pauli matrices $\sigma_i$ this gives
$$
 G_{ij}=\Big(1-\frac{r^2}3\Big)\delta_{ij}I
        +\frac r3(\sigma_i\sigma_j-\delta_{ij}I).
$$
The block matrix $[\sigma_i\sigma_j]$ is a column of three unitaries times
its adjoint, with eigenvalues $3$ and $0$. So the least eigenvalue of $G$ is
$1-r/3-r^2/3$. The measurement knows at least as much as the output about
every reference for $r\le(\sqrt{13}-1)/2\approx1.303$. The channel can be
written as measuring and preparing only for $r\le1$: sending half of a Bell
pair through it gives a state whose partial transpose has the eigenvalue
$(1-r)/4$.

### The fraction reached by the comparison

::: {.statement title="11. All fields and all fixed lengths above the measurement threshold"}
Under [H1]{.usehyp}, if $0<t\le t_{\rm I}$, then $R_K=0$ for every
length and field, $f_n=n f_1$ for every $n$, and $f_*=f_1$.
Statement 5a's single price works as an operator at all lengths.
For $t_{\rm P}<t\le t_{\rm I}$ the word channel cannot be implemented
by measuring and preparing states.
:::

::: proof
::: {.step #p11-measure}
Work on the tree in Statement 3. Use
$$
 x=\sqrt{ht/(1-t)},\quad
 r=2(t+\sqrt{ht(1-t)})=\frac{2x(h+x)}{h+x^2},\quad
 u=t/r=\frac{x}{2(h+x)} .
$$
Our range is $0<x\le(2k-1)/(2\sqrt2\,k)<1$. At $t_{\rm P}$,
$r=1$ and $x=\sqrt h/(k+\sqrt h)<1/2$, below the new endpoint.
Also $t_{\rm I}<1/(2k^2)<1/k$ by substitution. The last assertion
of the statement follows from Statement 3.

Use the same block density $M_P$ as in Statement 3 with $t$ in
$\alpha,\beta,B_P,w$ replaced by $u$. In particular
$\alpha=1/2-u$, $\beta=1/2+u$, $w=(1/2-ku)(k+1)/k$.
Use edge coefficient $e/r$ in place of $c$, where $e=\sqrt{t(1-t)}$
and $e=\sqrt t$ at the empty parent. The empty parent again has mass
one. The blocks are positive since $ku\le1/2$ and
$\alpha^2=ht(1-t)/r^2$, with $\alpha\ge ht/r^2$ at the empty parent
by $h+2x\ge x^2$. The new reconstruction is
$D_P=I/k+r(P-I/k)$. The first moments in Statement 3 now multiply
by $r$ on traceless letters. Summing the blocks over the tree
therefore gives $T$ exactly. The reconstruction fails to be a state
as soon as $r>1$.
:::

::: {.step #p11-split}
We check $G$ on adjacent lengths. The scalar part of $a_i a_j$ is
$\delta_{ij}I$. We may apportion the resulting identity in $G$ between
neighbouring blocks independently of the measurement masses. Write
$$
 g=1-r^2/(k+1),\qquad z=\tfrac12+\frac{2}{5k},
 \qquad b=1-zg-\alpha r^2/(k+1).
$$
Give each nonempty parent scalar mass $zg+\alpha r^2/(k+1)$
and the child of the preceding block mass $b$. The empty parent keeps
mass one. This sums to identity at every length.

Write $m_i=\operatorname{Tr}(P a_i)$, so $b_i(P)=r m_i$.
The parent diagonal block of $G$ is $zg I_E$ or, at the root, $g I_E$,
since $\mathbb E m_i m_j=\delta_{ij}/(k+1)$.
Define $X:E\otimes E\to E$ by $X(v\otimes w)=(vw)_0$, where
the subscript removes the scalar part, and let $F$ interchange the
letters. The row from children to parent is
$$
 e X\big[I-r(I+F)/(k+2)\big].
$$
Indeed the edge of $T(a_i a_j)$ on child $v$ gives
$e\operatorname{tr}_k(a_i a_j a_v)$. The subtracted edge uses
$r e(k+1)\mathbb E m_i m_j m_v$, given by the two three-cycles
in Statement 3. The common suffix just carries identity.
:::

::: {.step #p11-child}
Here is the child diagonal block, with rows $(i,l)$ and columns $(j,v)$.
Put $\delta=\sum_i a_i\otimes a_i$, $J=|\delta\rangle\langle\delta|$,
$A_0=X^*X+J$ and $D_{il,jv}=\operatorname{tr}_k(a_i a_j a_l a_v)$.
Then $(A_0)_{il,jv}=\operatorname{tr}_k(a_l a_i a_j a_v)$.
Define
$$
 \begin{aligned}
 L&=(kI+A_0+DF)/(k+2),\\
 L'&=(kI+FA_0F+D)/(k+2),\\
 Q&=\frac1k\left[I-\frac{L+L'}k+
 \frac{k(I+F+J)+(I+F)A_0(I+F)+D+DF}{k(k+3)}\right].
 \end{aligned}
$$
The child block is
$$
 (b-t)I+t A_0-r^2\big[uL+(1/2-ku)Q\big].
$$

::: pf
The action of $T$ gives the first two terms by centring $a_i a_j$.
For the others, $L,L'$ are the matrices of
$k(k+1)\mathbb E m_i m_j L_P$ and its right multiplication version.
For example $(L_P)_{lv}=\operatorname{Tr}(P a_v a_l)/k$.
The transposition joining $i,j$ contributes $kI$ in the numerator,
and the two three-cycles give $A_0,DF$. The matrix $Q$ is
$(k+1)\mathbb E m_i m_j Q_P/k$. The last term of $Q_P$ in
Statement 3 has entries $(k+2)m_l m_v/k$.
Use that statement's Gaussian pairing proof also at order four.
Of the permutations contributing to the fourth moment of $m$, the
three pairs give $k(I+F+J)$ and the six cycles give the six displayed
four-letter traces, after removing a common factor $k$ from numerator
and denominator. This proves the formulas.
:::
:::

::: {.step #p11-small}
Only a two-dimensional matrix and scalar tests remain.
The completeness rules
$\sum_i a_i B a_i=k\operatorname{Tr}(B)I-B$ and
$\sum_i a_i\operatorname{tr}_k(a_i B)=B_0$
follow by including the identity in the basis and using matrix units.
They give
$$
 X\delta=0,\quad XX^*=(k^2-2)I,\quad XFX^*=-2I,\quad
 D\delta=-\delta,\quad DX^*=-(I+F)X^* .
$$
For instance, on traceless $B$ the last contraction is
$\sum_j\operatorname{tr}_k(a_i a_j a_l(a_jB)_0)
=-\operatorname{tr}_k((a_i a_l+a_l a_i)B)$.
For $XX^*$ and $XFX^*$ sum $a_j(a_jB)_0$ and $a_j(Ba_j)_0$
respectively. Also $D$ is Hermitian, commutes with $F$ by cyclicity
and has norm at most $k$. Indeed interchange the column indices in
a tensor of two matrices and compress back to $E\otimes E$. Its
$(il,jv)$ entry is
$\sum_{abcd}\overline{(a_i)_{ab}(a_l)_{cd}}(a_j)_{ad}(a_v)_{cb}/k^2
=D_{il,jv}/k$. The interchange preserves length.

Assume $g>0$, checked below. Complete the square in the parent variable.
This subtracts from the child block the square of the parent row divided
by its diagonal scalar. We may use the larger multiplier
$y=t(1-t)/(zg)$ at both sorts of parents since $z\le1-t$.
Use the following orthogonal spaces.

- On the line of $\delta$, $A_0=J=h$, $F=1$ and $D=-1$ as scalars.
  The row vanishes, $L=k-1$, $Q=1$. The test is
  $s=b+t(h-1)-r^2\alpha\ge0$.
- Put $p_+=(k^2-4)/2$, $p_-=k^2/2$, denoted by $p,q$ just in this
  calculation. The maps $(I\pm F)X^*/(2\sqrt{p_\pm})$ are isometries
  with orthogonal images, omitting the plus sign at $k=2$. In these
  coordinates $F$ has signs $+,-$, $D$ has entries $-2,0$ on the
  diagonal and $A_0$ is the outer product of $(\sqrt p,\sqrt q)$.
  Substitution gives $Q=\operatorname{diag}(2/(k+2),0)$.
  With $a=1-2r/(k+2)$ the remaining matrix tensored with identity is
  $$
    \begin{pmatrix} U&\sqrt{pq}\,C\\ \sqrt{pq}\,C& V\end{pmatrix},
    \qquad
    \begin{aligned}
    U&=b-t+tp-r^2(1+u(p-k-2))/(k+2)-ypa^2,\\
    V&=b-t+tq-r^2uk/2-yq,\\
    C&=t-r^2u/(k+2)-ya .
    \end{aligned}
  $$
  It suffices to check $V>0$ and $UV-pqC^2>0$. At $k=2$ only $V$
  is needed.
- On the orthogonal complement $J=A_0=FA_0F=0$ and the row vanishes.
  Diagonalise $F,D$ together. Since the expressions are affine in
  the eigenvalue of $D$, check both endpoints $\pm k$. The possible
  pairs $(L,Q)$ for $F=1$ at these endpoints are
  $(2k/(k+2),(k^2+5k+2)/(k(k+2)(k+3)))$ and $(0,1/k)$.
  For $F=-1$ the first coordinates are interchanged and the second
  is $1/(k+2)$ in both cases. The pair $(0,1/k)$ leaves at least
  $s$ since $r^2(k-1)/(2k)\ge th$ by $r^2\ge4ht$
  (expand $(h+x)^2\ge h(h+x^2)$). The other three leave at least
  $$
   o=b-t-r^2\left[\frac{2ku}{k+2}
       +\frac{(1/2-ku)(k^2+5k+2)}{k(k+2)(k+3)}\right].
  $$
:::

::: {.step #p11-integers}
Here are reproducible finite arithmetic details for the five strict
signs $g,s,o,V,UV-pqC^2$. Use $t=x^2/(h+x^2)$, divide numerator and
denominator by their common polynomial factors, and take positive
leading denominator coefficient in $k,x$. Both polynomials of each
fraction have positive value by the following coefficient test.
Substitute $k=2+j$, $x=(2k-1)\sqrt2/(4k(1+w))$ with $j,w\ge0$.
For each polynomial of degree $d$ in $x$ use this loop, beginning with
all coefficient pairs zero.

::: pf
For each monomial $c k^a x^l$ of the polynomial, and
$0\le i\le a+d-l$, $0\le v\le l$, $0\le m\le d-l$,
add to coordinate $l\bmod 2$ of pair $(i+v,m)$ the integer
$$
 c\,2^{\lfloor l/2\rfloor}4^{d-l}
 {a+d-l\choose i}2^{a+d-l-i}{l\choose v}2^v3^{l-v}{d-l\choose m}.
$$
This expands after multiplication by the positive $(4k(1+w))^d$.
For every resulting pair $(A,B)$, $A+B\sqrt2\ge0$, strictly for
the constant term. For opposite signs compare $A^2$ and $2B^2$.
[Exact loop](../src/mc-free/part2.py) and
[degrees, counts and constant terms](../runs/mc-free/part2.json)
give the arithmetic. An [independent check](../test/mc-free/test_part2.py)
forms the inequalities directly in the shifted variables with common
positive denominators, expanding the determinant before its rank-one
square term cancels. It uses no polynomial division or binomial loop.
The tests also integrate the original blocks by numerical quadrature
for $k=2,3$, checking the row, the four-letter contractions, the
small matrix and the mutual informations with a three-dimensional
reference. These checks are separate from the sign proof.
:::
:::

::: {.step .qed}
The blocks of $G$ are therefore positive. Sum over suffix lengths as
in Statement 3 and compress to arbitrary finite lengths, including the
parent contribution on the final level. Statement 10 gives additivity,
Statement 5 gives the zero defects and Statement 5a applies since
$t_{\rm I}<1/k$. The Bell comparison of Statement 4a still applies,
since its bounds only used $t\le1/(2k^2)$.
:::
:::

### What becomes of the Bell field

For the conjugate input trial the large output probability and its
optimised improvement come from
[Belinschi–Collins–Nechita, Theorem 6.2](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf)
and [mc-edge]{.node}, Statement 14.
The first is $t+(1-t)/k^2$ and the second is larger. Here we can
exclude the **entropy bills of both trials** as witnesses for a two-copy
formation gap at the two large-$k$ examples. The same field on two sites of
a longer block is not discussed. The estimates use the measurement of a
letter on the other word. They make no assumption on the form of the
optimal price.

::: {.statement title="12. Two tests for a rank-one field"}
Assume [H1]{.usehyp}. Write $d=k^2$ and
$g_j(a)=\log_2(1+(2^a-1)/j)$. Let $P$ be any Alice pair ray projector,
$\lambda$ the largest eigenvalue of either of its one-site marginals
and $K=-bP$ for $b\ge0$. Then
$$
 R_K\le\left[2g_k(tb/2)-g_d(b)+
 b\left((1-t)\lambda/k+2\sqrt{t\lambda/k}\right)\right]_+ .
$$
For a maximally entangled ray ($\lambda=1/k$) there are two consequences.

- At $k=183$, both for $t=1/10$ and for $t=1/2$, every
  $b\ge b_*=\log_2(1+dt/(1-t))$ gives $R_K=0$. The same holds for
  every fixed $0<t<1$ and all sufficiently large $k$ depending on $t$.
- Independently of this bound, if $t<1/k$ and
  $\rho=1-k x_-(t)\le\sqrt{2/(k+1)}$ with $x_-$ from Statement 4,
  then $R_K=0$ for **all** $b\ge0$.
:::

::: proof
::: {.step #p12-transfer}
At any fraction it suffices to bound the defect for every feasible
one-letter price $H\in\mathcal A_1$ on words. Indeed use precisely
the repaired approximants of Statement 1. Their bills approach $f_1$
and by Statement 5 their defects converge to $R_K$, taking the
dimension limit at each fixed approximation first. In particular
this argument also works where Statement 5a makes no assertion of
bounded attainment.
:::

::: {.step #p12-phases}
Use a basis in which the ray is $\sum_i\sqrt{\lambda_i}|ii\rangle$,
by singular value decomposition. Measure the second input by the
effects $kN(Q)$ against the uniform independent phases of
$q=k^{-1/2}\sum_i e^{i\theta_i}|i\rangle$, $Q=|q\rangle\langle q|$.
Here $N$ is any linear map from second-site matrices to operators on the
second word space that takes positive matrices to positive operators and
$I$ to $I$. These effects have mean identity.
Use the first-site field $-aP_q$, where $P_q$ projects onto
$\sum_i\sqrt{\lambda_i}e^{-i\theta_i}|i\rangle$.
By cancelling phases,
$$
 k\mathbb E(P_q\otimes Q)
 =P+\sum_{i\ne j}\lambda_i |ij\rangle\langle ij|\ \ge P .
$$
Pair each first-site price inequality with the corresponding effect
and integrate. Since the extra terms are products of positive
matrices, for $a\ge0$ this gives
$$
 H\otimes I\le (\log_2 k+g_k(a))I-a(T\otimes N)(P).
$$
:::

::: {.step #p12-letter}
Take for $N$ the normalised trace on the empty word and compressed
left multiplication on the first letter of each nonempty word,
with identity on the suffix. This has the two required properties, by evaluating
on matrices $v$ with the inner product $\operatorname{tr}_k(v^*v)$.
Write $P=\rho_1\otimes I/k+\sum_i A_i\otimes a_i$ where
$\rho_1=\operatorname{Tr}_2P$ and $a_i$ are the traceless basis of
Statement 10. Taking the second normalised partial trace of $P^2=P$
gives $\sum_i A_i^2=\rho_1/k-\rho_1^2/k^2$.

For $B=(T\otimes T)(P)$ the word action gives
$$
 B=t(T\otimes N)(P)+(1-t)T(\rho_1)\otimes I/k+V+V^*,
 \qquad \|V\|^2\le t\lambda/k .
$$
Indeed $V=\sum_i T(A_i)\otimes V_i$ with $V_i$ insertion of $a_i$
including its edge coefficient. The insertion ranges are orthogonal,
$V_i^*V_i\le tI$ and $T(A_i)^2\le T(A_i^2)$ by compression.
Thus $B\le t(T\otimes N)(P)+\epsilon I$ for
$\epsilon=(1-t)\lambda/k+2\sqrt{t\lambda/k}$.
Use this and its site reversal in the previous step at $a=tb/2$.
The two terms $-bB/2$ cancel the interaction in the pair bill.
The remaining scalar proves the first bound.
:::

::: {.step #p12-large}
For the maximally entangled ray check $g_d(b)>2g_k(tb/2)+b\epsilon$
first at $b_*$. In natural logarithms the left side is $-\ln(1-t)\ge t$.
At the two stated fractions, respectively, $b_*<12,16$ since
$1+dt/(1-t)<2^{12},2^{16}$ respectively. Hence $2^{tb_*/2}\le 2,16$.
Using $\ln(1+y)\le y$ and $\ln2<1$, the right side in natural units
is bounded above respectively by
$$
 \frac2{183}+12\left(\frac1{183^2}+\frac{2}{3\cdot183}\right)<\frac1{10},
 \qquad
 \frac{30}{183}+16\left(\frac1{183^2}+\frac{2}{183}\right)<\frac12 .
$$
For fixed $t$ as $k$ grows it is $O_t(k^{t-1}+(\ln k)/k)$,
which tends to zero.

For $b\ge b_*$ the derivative of the left side in bits is
$2^b/(d-1+2^b)\ge t$. The derivative of $2g_k(tb/2)$ is at most
$t/2$ while $2^{tb/2}\le k-1$. Thereafter the derivative difference
is at least $1-(d-1)/(k-1)^{2/t}-t$. Both lower bounds exceed
$\epsilon$ at the two fractions (use $2/t\ge4$), and eventually at
each fixed $t$. This proves the claimed half-lines. An output with
eigenvalue $p$ on $P$ and equal other eigenvalues has entropy field
$b=\log_2((d-1)p/(1-p))$. Thus these half-lines include the fields
for both trial outputs above. At $t=1/10$ the improvement is important
for the minimum comparison, as explained in [mc-edge]{.node},
Statement 14.
:::

::: {.step .qed}
For the second test take $P$ in standard maximally entangled form
and instead measure a uniform ray $Q$ by the second-site effects
$k(T(Q)-x_- I)/\rho$. These are positive by Statement 4 and have
unit mean. Use $-a\bar Q$ on the first site. By the order-two
pairing of Statement 3, $k\mathbb E(\bar Q\otimes Q)=(I+kP)/(k+1)$.
Thus the coefficient of $-a$ in the first-site inequality is now
$I/k+k(B-I/d)/(\rho(k+1))$. With the reversed inequality and
$a=cb$, $c=\rho(k+1)/(2k)$, the remaining scalar is
$2(g_k(cb)-cb/k)-(g_d(b)-b/d)$.

It is nonpositive under the stated condition. It increases with
$c\ge0$ by differentiation, so use $c=\sqrt{(k+1)/2}/k$.
At $b=0$ it vanishes. For $X=2^b>1$,
$$
 \frac{(X^c-1)/(k+X^c-1)}{(X-1)/(d+X-1)}\le ck ,
$$
since $X^c-1\le c(X-1)$ and $ck\ge1$. The ratio of the two
centred derivatives (including the factor two) is therefore at most
$2ck\cdot ck/(k+1)=1$. This proves the last assertion.
:::
:::

† **Range of the second test.** Its condition reads
$2\sqrt{(k-1)t(1-t)}-(k-2)t\le\sqrt{2/(k+1)}$. For a qubit this is
$t\le(1-1/\sqrt3)/2\approx0.211$, for a qutrit $t\le0.0860$, in both cases
more than twice $t_{\rm I}$. For large $k$ the two sides balance at
$t\approx1/(2k^2)$, the leading order of $t_{\rm I}$, so there the test
gains little over Statement 11.

The sign result at large $k$ also covers a neighbourhood in field
space. If the scalar before the positive part is $-\delta<0$, every
perturbation of norm at most $\delta/2$ keeps the test valid. Compression
changes the linear term by at most that norm, and eigenvalue order
bounds the change of $z$ by the same norm. This still leaves general
entangled eigenbases and many distinct eigenvalues to be tested.

### An interval with no need to exchange limits

The same comparison also improves the finite-support result in
Statement 4 when $k\ge3$. This time use a measurement built **in**
the algebra. Matrix entries of the second-moment test can then be
carried back to a finite random support. The following interval lies
below $t_{\rm P}$, independently of the extension in Statement 11.
† Indeed for $t_{\rm P}\le t<1/k$ the first two terms of the condition below
already sum to at least one. If $4(k^2-2)t\ge1$, the second alone does.
Otherwise use $1-kx_-(t)=2\sqrt{(k-1)t(1-t)}-(k-2)t$ and
$t(1-t)\ge t_{\rm P}(1-t_{\rm P})=1/(4k^2)$. The second term is then at least
$\sqrt{1-2/k^2}\ge1-2/k^2$. For $k\ge3$ also $(k-2)t\le1/(4k)$, so the first
is at least $(k+1)(\sqrt{k-1}-1/4)^2/k^2\ge2/k^2$. For $k=2$ the term
$(k-2)t$ is absent and the first is at least $3/4$.

::: {.statement title="13. A finite-support comparison uniform in the number of copies"}
Under [H1]{.usehyp}, suppose $0<t<1/k$. Set
$r_0=(k+1)(1-k x_-(t))$. A sufficient condition for almost sure
additivity of formation with every partner for every state on each
sufficiently large support is
$$
 \frac{r_0^2}{k+1}+2\sqrt{(k^2-2)t}
       + t\left(1+\frac{r_0(k-2)}{k+2}\right)<1 .
$$
In particular this holds on $0<t\le1/(12k^2)$ for every $k\ge3$,
strictly extending $t_{\rm F}$ there. Throughout the sufficient range
$E_C(\alpha_m)\to f_1$ and $\sup_n |F_n/n-f_1|\to0$ almost surely.
:::

::: remark
† **Against entanglement breaking.** For $t>t_{\rm L}$ one has $r_0>1$, so
$D_P$ in the proof has a negative eigenvalue and the proof does not present
the channel as a measurement followed by a preparation. The theorem of
Vidal–Dür–Cirac is therefore not what is applied. No step uses that the
finite support is entanglement breaking, or that it has positive partial
transpose. For $k\ge49$ one has $t_{\rm N}<1/(12k^2)$, and on
$t_{\rm N}<t\le1/(12k^2)$ the supports are almost surely not entanglement
breaking in all sufficiently large dimensions, as shown after Statement 4.
(The same estimate with $48$ in place of $16$.) The example after Statement 10 shows
on one qubit how both can hold.
:::

::: remark
† **What is gained over Statement 4** is a power of $k$: $t_{\rm L}$ is close to
$1/(4k^3)$ for large $k$, against $1/(12k^2)$ here. The number $1/12$ has no
meaning of its own. With $t=c/k^2$ and $k\to\infty$ the condition becomes
$4c+2\sqrt c<1$, that is $c<(3-\sqrt5)/8\approx0.0955$.
:::

::: proof
::: {.step #p13-density}
Increase $r_0$ slightly to $r$, keeping the strict inequality.
On the finite input take the effect density and reconstruction
$$
 M_P=I+\frac{k+1}{r}\,(kT_P-I),\qquad D_P=I/k+r(P-I/k).
$$
Positivity holds eventually uniformly in the ray $P$ by Statement 4's
lower edge. The mass and reconstruction follow from the first two
moments in Statement 3. Using its third moment as well, the block
matrix of Statement 10 is
$$
 G=(1-r^2/(k+1))I+\sum_i[(1-v)R_{a_i}-v L_{a_i}]\otimes T_{a_i},
 \qquad v=r/(k+2).
$$
Indeed $kP-I=\sum_i m_i a_i$ and the coefficient of $T_{a_l}$
in $T(a_i a_j)$ is $\operatorname{tr}_k(a_i a_j a_l)=(R_{a_l})_{ij}$.
The term subtracted from it is $v$ times the sum of both orders
of multiplication. Here $0<v<1$ by the strict inequality.
:::

::: {.step #p13-norm}
In the word model each of the two insertion operators with coefficients
$R_{a_i}$ or $L_{a_i}$ has norm at most $\sqrt{(k^2-2)t}$. Indeed
the insertion ranges are orthogonal and
$\sum_i L_{a_i}^2=\sum_i R_{a_i}^2=(k^2-2)I$ by the completeness
rules in Statement 11. The adjoints give the same bound. At each
positive length the term preserving length is
$t\sum_i[(1-v)R_{a_i}-vL_{a_i}]\otimes L_{a_i}$ on the first letters.
Before compression to traceless matrices the right-left sum acts on
one column and one row index as $k^2 P_{\rm Bell}-I$. The left-left
sum acts on two row indices as $kF-I$ with $F$ interchange. To check,
include the identity letter and sum the tensor products
$a_i^{\mathsf T}\otimes a_i$ and $a_i\otimes a_i$ by completeness.
Thus the first sum is bounded below by $-I$ and the second above by
$(k-1)I$, also after compression. The contribution at the empty word
is zero. Together these give the strictly positive lower bound on $G$
in the hypothesis with $r$ in place of $r_0$.
:::

::: {.step #p13-return}
For ranks rounded up to whole Bob labels, the scalar polynomial norm
convergence used at the start of the node suffices also for these
fixed-size matrices of polynomials. For Hermitian block matrix $B_m$
of size $h$ in blocks,
$\|B_m\|^{2l}\le h\max_{ij}\|(B_m^{2l})_{ij}\|$ by the triangle
inequality on the block rows. The limiting right side is at most
$h\|B\|^{2l}$. Take roots and then $l\to\infty$. To bound the smallest
eigenvalue of $G_m$, apply this to $B_m=C I-G_m$ on the corner, with
$C$ larger than the uniform norm bound from the finite sum defining
$G_m$. The corner identity is the support projection in the ambient
polynomial. The limiting corner has faithful trace as in Statement 1.
Thus $G_m$ is strictly positive eventually. Nest the actual support
in the rounded one. All entries of $G_m$ are linear compressions
including the constant, so the lower bound passes down. The continuous
measurement now meets Statement 10 at finite dimension. Products of
optimal ensembles give the reverse inequality at all lengths, hence
the claims on cost follow from Statement 1.
:::

::: {.step .qed}
† For the explicit interval,
$$
 r_0=(k+1)\big(2\sqrt{(k-1)t(1-t)}-(k-2)t\big)\le2(k+1)\sqrt{(k-1)t}.
$$
For $k\ge2$ and $t\le1/(12k^2)$ this gives $r_0^2/(k+1)\le4(k^2-1)t<1/3$,
hence $r_0<\sqrt{k+1}$. The middle term of the condition is at most
$1/\sqrt3$. For $k\ge3$ the last is at most
$(1+\sqrt{k+1})/(12k^2)\le1/36$. For $k=2$ it is $t\le1/48$. The sum is
below $0.94$.
Finally $(k+1)(1+\sqrt{1-1/k})^2>12$ for $k\ge3$ gives the strict
improvement over $t_{\rm F}$.
:::
:::

### How close is the price to a scalar at large Alice dimension?

The one-copy sandwich from [mc-edge]{.node}, Statement 8, is already enough to bound every defect in
a second limit, $k\to\infty$ after $m\to\infty$. The extra ingredient
is a tail bound on the **price**, since the sandwich itself controls
only its trace.

::: {.statement title="14. An estimate uniform over the fields"}
Fix $0<t<1$ in [H1]{.usehyp}. Write $M=\log_2 k$,
$L_k(p)=h_2(p)+(1-p)\log_2(k-1)$,
$u=t+(1-t)/k$, $a=1$ for $t+1/k\ge1$ and otherwise
$a=(\sqrt{t(1-1/k)}+\sqrt{(1-t)/k})^2$.
Put $\ell=L_k(a)$, $U=L_k(u)$, $\eta=1/k$, and
$$
 D=\sqrt{2M-\ell}\,(\sqrt{e_\eta}+\sqrt{U-\ell+e_\eta}).
$$
Then $\ell\le f_1\le U$ and almost surely
$\limsup_m\tau_{1,m}|A_m-\ell I|\le D$.
For any $\ell<c<M$ and every $n,K$,
$$
 \frac{R_K}{n}\le\frac{D^2}{4(c-\ell)}
                 +\frac{2^{-n(M-c)}}{n e\ln 2}.
$$
Here $e$ is the base of natural logarithms. † If $t+1/k<1$, then
$$
 -(a-t)\log_2\frac{a(k-1)}{1-a}-\frac{1-t}{(k-1)\ln2}
 \ \le\ f_1-(1-t)M-h_2(t)\ \le\
 \frac{1-t}k\Big[\log_2\frac{1-t}{t(k-1)}\Big]_+ ,
$$
where $a-t=\big(1-2t+2\sqrt{(k-1)t(1-t)}\big)/k$. In particular
$f_1\le(1-t)M+h_2(t)$ as soon as $t\ge1/k$. As $k\to\infty$ at fixed $t$,
$f_1=(1-t)M+h_2(t)+O_t(M/\sqrt k)$, $D=O_t(M/k^{1/4})$, and
$\sup_{n\ge2,K} R_K/n=O_t(M/\sqrt k+k^{-t})$. The first two orders hold
uniformly in $0<t<1$. In the third, the constant given by the proof grows as
$t\to0$, where $(M-\ell)/M$ becomes small.
:::

† **Old and new.** Both bounds on $f_1$ are known, the lower one from
Belinschi–Collins–Nechita, Theorem 5.2, and the upper one from
[mc-edge]{.node}, Statement 8. What is noted here is that they meet at leading
order. This bears on question 2 at the end of
[Hayden–Leung–Winter](../refs/hayden-2004-generic-quant-ph-0407049/paper.pdf),
the behaviour of the formation of random states between nearly maximal and
nearly zero. Their approximations hold "other than when $s$ is almost exactly
equal to $d_Ad_B$", where $s$ is the rank, and a fixed fraction $t$ lies in
the excepted range. The answer here is only for the uniform state on a random
support, with Bob's dimension sent to infinity before Alice's.

::: proof
::: {.step #p14-sandwich}
The minimum $m_1$ tends almost surely to $\ell$ by
[Belinschi–Collins–Nechita, Theorem 5.2 and Eq. (6)](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf).
For the upper bound project the vectors $v$ of a product basis onto
the support and use weights $\|P_m v\|^2/D_m$. This has the flat mean.
For fixed $v$, $x=\|P_m v\|^2$ tends in probability to $t$ by the
ratio of sums of squared standard complex Gaussians. The normalised
projection is $\sqrt x\,v+\sqrt{1-x}\,w$ with $w$ conditionally
uniform in $v^\perp$ by unitary invariance. The same normalised Gaussian
description gives marginal $I/k+o(1)$ for $w$ in probability by
the law of large numbers on its $k^2$ row inner products. Omitting
the coordinate of $v$ has vanishing effect. The cross term uses one
Bob column and tends to zero as well. Thus the mean bill tends to
$U$ in expectation, by exchangeability and boundedness of the
entropy and of $km x/D_m$ for large $m$. Statement 1 gives the
one-copy sandwich.
:::

::: {.step #p14-explicit}
† For the explicit bounds, $L_k$ is concave with derivative
$L_k'(p)=\log_2\frac{1-p}{p(k-1)}$, so it lies below its tangents. Also
$$
 L_k(t)=(1-t)M+h_2(t)-(1-t)\log_2\frac k{k-1},\qquad
 0\le\log_2\frac k{k-1}\le\frac1{(k-1)\ln2}.
$$
The tangent at $t$ gives $U\le L_k(t)+(u-t)L_k'(t)$ with $u-t=(1-t)/k$, the
upper bound. If $t+1/k<1$ then $a<1$, and the tangent at $a$ gives
$\ell\ge L_k(t)+(a-t)L_k'(a)$, the lower bound. The value of $a-t$ is the
square multiplied out. For $t\ge1/k$ the argument of the last logarithm is
at most one.

For the orders, put $1-2t=\cos\theta$ with $0<\theta<\pi$. The bracket in
$a-t$ is $\cos\theta+\sqrt{k-1}\sin\theta$, which lies between $-1$ and
$\sqrt k$. So $|a-t|\le1/\sqrt k$, also when $a=1$, and $|u-t|\le1/k$. By
concavity $|h_2(p)-h_2(q)|\le h_2(|p-q|)$ for $|p-q|\le1/2$. Hence for
$k\ge4$ both $\ell$ and $U$ differ from $(1-t)M+h_2(t)$ by at most
$M/\sqrt k+h_2(1/\sqrt k)+1/((k-1)\ln2)$, for every $t$. This gives the
orders of $f_1$ and of $U-\ell$, and that of $D$ since $2M-\ell\le2M$ and
$e_\eta=O(1/k)$.
:::

::: {.step #p14-tail}
At finite $m$ use the same optimal one-site ensemble and smoothed
bills as in Statement 5. Compare $A_m$ to the feasible $m_1 I$.
For an orthogonal projection $P$ put $\xi=\tau_{1,m}P$. In the
Cauchy–Schwarz step use $P$ in place of the unitary. If $P$ projects
onto $A_m>c>m_1$, the second squared lengths, for both prices, are
at most $(2M-m_1)\xi$ because each smoothed bill is at most $2M I$.
The first squared lengths are at most $e_\eta$ and
$F_1-m_1+e_\eta$. Subtracting the two comparisons gives
$$
 \tau_{1,m}(A_m-cI)_+\le D_m'\sqrt\xi-(c-m_1)\xi
 \le (D_m')^2/[4(c-m_1)],
$$
where $D_m'$ uses $m_1,F_1$ in place of $\ell,U$ in $D$.
With the sign unitary instead, the second squared lengths are at
most $2M-m_1$ since $F_1\ge m_1$. This gives
$\tau_{1,m}|A_m-m_1 I|\le D_m'$. Pass to the limit.
:::

::: {.step .qed}
By the variational formula for trace of positive part, split off
the $n$ copies of $A_m-cI$. The remaining term in the limit is
$\tau_n(ncI-C_K)_+$. Use $x_+\le2^x/(e\ln2)$.
In an eigenbasis of the compressed bill, scalar convexity gives
$\tau_n 2^{-C_K}\le \operatorname{tr}_{k^n}2^{-K-z(K)I}=k^{-n}$.
Indeed at finite dimension compare each exponential to the expectation
of the uncompressed exponential on the same vector, then take the
trace limit using Statement 1. This gives the estimate. Taking
$c=(M+\ell)/2$ proves the final order uniformly in $n\ge2$.
:::
:::

The defect bound tends to zero even with the field chosen after $k$
and the length. It does not imply $f_*=f_1$ at any fixed $k$.
The repair in Statement 5 pays the **sum** of the defects over a
cover of the bills. Its size depends on both $k$ and $n$.

### Finite calculations in the limit model

The next bounds use only word moments and one-site inequalities.
They give intervals for the exact optimal-price defect even when
the optimal price itself has not been computed to high accuracy.

::: {.statement title="15. Bounds from six moments and from a complete Alice space"}
In [H1]{.usehyp} take $n=2$. Choose any two one-site fields $H_1,H_2$
and put
$$
 J=(H_1+z(H_1)I)\otimes I+I\otimes(H_2+z(H_2)I)-K-z(K)I,\quad
 Z=(T\otimes T)(J),\qquad \mu_i=\tau_2 Z^i.
$$
For any positive $a,b$, put $s=a+b$, $p=ab$. Define the polynomial
$q$ of degree three by
$$
 q(x^2)-x=
 \frac{(x-a)^2(x-b)^2(x^2+2sx+s^2+p)}{2s^3p}.
$$
With $q_i$ its coefficients and $w=\min(1,(k^2-1)(1-t)/t)$,
$$
 0\le R_K\le\frac{\mu_1+\min\{\sqrt{\mu_2},\sum_{i=0}^3 q_i\mu_{2i}\}}{2},
 \qquad
 R_K\le w^2\operatorname{tr}_{k^2}
 \left[(2\log_2 k-z(K))I-K\right]_+ .
$$
The last trace, too, is taken after positive part.
:::

::: proof
::: {.step #p15-polynomial}
The two bills dominate the one-site prices. Test on effects as in
Statement 5 and take the dimension limit. Thus $R_K\le\tau_2 Z_+$.
On the right of the definition of $q$, odd terms of degrees five
and three vanish and the coefficient of $x$ is $-1$ by multiplication.
Taking $x\ge0$ proves $q(x^2)\ge x$. Use this or Cauchy–Schwarz
on $\tau_2|Z|$, and $Z_+=(Z+|Z|)/2$. The moments through order six
require words only up to length three at each site. Indeed compute
the four vectors $Z^j(1\otimes1)$, $0\le j\le3$, and pair them.
Each multiplication inserts at most one letter on each side.
:::

::: {.step #p15-full}
Let $c=km-D_m$. Bob's columns in a basis of the orthogonal complement
of the support span at most $kc$ dimensions, counting the $k$ rows
of each vector. Choose a Bob space $B_0$ of dimension $(m-kc)_+$
orthogonal to that span. Thus the support splits as
$(\mathbb C^k\otimes B_0)\oplus W$ with $W\subset\mathbb C^k\otimes B_0^\perp$.
The dimension fraction of $W$ tends to $w$. Every compressed Alice
matrix respects this direct sum. The flat price can be taken to be
zero on the first block and the flat optimal price of $W$ on the
other. Indeed the blocks of every bill dominate this choice and
preparations on the separate blocks attain its trace (the full block
has a product basis). The exact price is unique by Statement 5's
one-site comparison at zero loss with $\eta\downarrow0$.
:::

::: {.step .qed}
On a pair involving a full block every joint bill passes the price
test. For one full block, first condition a pure ray on its Bob basis
and use concavity of output entropy. Each conditional ray lies on
$\mathbb C^k\otimes W$ with only the first Alice and the second site
left. Its Alice pair entropy is the remaining Bob entropy, by purity.
This dominates the price of the $W$ marginal by decomposing that
marginal into pure states and using concavity again. Two full blocks
have price zero. On $W\otimes W$ use only the upper bound $\log_2 k$
on each price. Scalar convexity on the eigenbasis of the compressed
bill bounds its trace of positive defect by the corresponding
uncompressed positive part averaged on the same space. The flat
one-site Alice marginal of $W$ tends to $I/k$, by subtracting the
full block's contribution from the original trace limit and dividing
by $w>0$. This gives precisely the second bound.
:::
:::

**Numerical evaluation.** [The program](../src/mc-free/part2_fields.py)
uses $H_1=\operatorname{Tr}_2 K/k$ and $H_2=\operatorname{Tr}_1 K/k$.
The remaining nonconstant term then has zero partial traces.
For the polynomial contacts choose the positive square roots of the
two generalised eigenvalues of the matrices
$(\mu_{2(i+j+1)})$ relative to $(\mu_{2(i+j)})$ for $i,j=0,1$.
These are the eigenvalues of multiplication by $Z^2$ compressed to
the span of $1,Z^2$, by writing its two quadratic forms. This choice
is optional since the inequality holds at any positive contacts.
Use just the second moment if the matrices degenerate.

[Upper endpoints in bits](../runs/mc-free/part2_fields.md) and
[moments, contacts, field seeds and tolerances](../runs/mc-free/part2_fields.json)
cover $k=2,3$ from low to almost full fractions. There is no sampling
of supports. The fields are $-b_*P$ for the Bell ray and the ray
with Schmidt amplitudes proportional to $1,\ldots,k$, the diagonal
$-b_*\sum_i|ii\rangle\langle ii|$, and two fixed random Hermitians per
dimension. The last are seeded complex Gaussian matrices plus their
adjoints, centred and divided by their root mean square eigenvalue.
The program verifies full Schmidt rank of all their eigenvectors
numerically. The diagonal fields always give zero by the adaptive
basis argument following Statement 5a. The other intervals take the
best applicable bound from Statements 11, 12 and 15. The large-$k$
rows need only Statements 12 and 15's last bound.

These intervals control what is lost by the price relaxation and the
polynomial majorant. The endpoints are floating-point evaluations,
without a certified bound on roundoff. No truncation of higher word
lengths enters these six moments. [Independent tests](../test/mc-free/test_part2_fields.py)
recompute mixed moments by the noncrossing-partition recursion of
Statement 4, test the Bell moments and check the polynomial on scalar
laws. They also verify the phase average and the first-letter estimate
in Statement 12. The reported intervals for generic fields are narrow just above
$t_{\rm I}$ and again near full rank, and wider in the middle.
Every positive upper endpoint leaves zero possible. No lower endpoint
supports a binding claim.

### What continuity and independence give

::: {.statement title="16. Nested fractions"}
For fixed $k,n$, $f_n(k,t)$ is continuous and nonincreasing in
$0<t<1$. The nonnegative gap $2f_1-f_2$ vanishes through
$t_{\rm I}$ and tends to zero as $t\uparrow1$.
:::

::: proof
::: {.step #p16-nest}
For $t<s$ take ranks tending to the two fractions and nest a smaller
uniform subspace inside the larger one. Conditional on the larger
space, the mean of the smaller flat state is the larger flat state,
by invariance under all basis rotations there. Use independent choices
inside it for each site. Their conditional product mean is exactly the
larger tensor power, so convexity of formation gives the inequality
after averaging and taking limits. The smaller supports are correlated
across sites before conditioning. This does not change the limit in
Statement 1. Each site's polynomial traces converge on the intersection
of finitely many probability-one events, then a tensor trace factors
and the uniform price approximation applies unchanged.
:::
::: {.step .qed}
For continuity instead use the same smaller support at each site.
The trace distance of the two flat tensor powers tends to
$1-(t/s)^n$ by nesting. Apply the continuity estimate in Statement 4
with $k^n$ as Alice dimension. Its right side tends to zero as
$t/s\uparrow1$. The gap claims follow from subadditivity, Statement 11
and $0\le 2f_1-f_2\le2U$ with $U$ from Statement 14.
:::
:::

The two monotonicity inequalities do not order the gap. For instance
on $[0,1]$ use $g_1(t)=1-t$ and $g_2(t)=2g_1(t)-\epsilon h(t)$
with $h(t)=(t-a)_+^2(b-t)_+^2$ for $t_{\rm I}<a<b<1$.
For sufficiently small positive $\epsilon$ both functions are
nonnegative and decreasing, while the gap is positive between $a,b$.
Even a uniform limit of polynomials can have this behaviour. A globally
convex or monotone gap would vanish by the two endpoints. A real analytic
one (locally a convergent power series) would vanish by continuation
of the zero interval. The moment rules give polynomials at fixed order,
but approaching the optimum takes limits and uses the kink of positive
part. There is no derivative estimate here to justify continuation.

**Coherence survives independence.** Superposing products with
orthogonal Bob parts really does remove their cross terms. Independence
of supports does not ensure this orthogonality for vectors chosen using
the supports. Take the normalised traceless letter
$a=\sqrt{k/2}\operatorname{diag}(1,-1,0,\ldots,0)$ and rotate the
empty word and $a$ by an angle $0<\theta<\pi/4$. In this orthonormal
pair $v_1,v_2$, the diagonal entries of $T_a$ are
$\pm\sqrt t\sin(2\theta)$ and the off-diagonal entry is
$\sqrt t\cos(2\theta)$ by Statement 3, since
$\operatorname{tr}_k a^3=0$. Each vector therefore costs strictly
less than $\log_2 k$ by its nonuniform output. On independent tensor
sites the equal superposition of $v_1\otimes v_1$ and
$v_2\otimes v_2$ changes the $a\otimes a$ reading from that of their
equal mixture by $t\cos^2(2\theta)$. These are bounded word polynomials
acting on the trace vector, since $a$ as a word is $T_a/\sqrt t$ there.
The state of any such unit vector $X1$ is bounded on positive tests by
$\|X\|^2$ times the trace, by cycling $XX^*$ in that trace. Thus this
example needs no exceptional ray of vanishing trace. It exhibits
coherence, without showing any saving against optimal prices.

### On the house disc

For the span of $00,11$ the actual effects read the bit $l$ and
$D_l=|l\rangle\langle l|$. Statement 10's matrix on input $l$ has
entries $\langle l|a_i(I-|l\rangle\langle l|)a_j|l\rangle$, a matrix
of inner products, hence positive. The two mutual informations
are equal. This gives the conclusions of Statements 11 and 13 for
every block length directly. The real chord at $(I+xX+zZ)/2$ still
costs $h_2((1+\sqrt{1-x^2})/2)$ per site by the argument on the
house disc in Part 1. At the flat centre the price and the minimum
are zero. Thus every price tail in Statement 14 above a positive
cutoff and every defect in Statements 12 and 15 vanish.
For example the Bell projector compresses to $1/2$ on the two equal
bit words and zero on the other two. With $K=-bP_{\rm Bell}$ and
$H_1=H_2=0$, Statement 15 gives
$\mu_i=((b/2-g_4(b))^i+(-g_4(b))^i)/2$.
There is no full Alice space at a fixed Bob label, so the remaining
block is the whole support. There is no rank parameter to interpolate
in Statement 16. The gap stays zero along every path on the disc,
and the two logical basis vectors have exactly orthogonal Bob parts.

### Is this the natural form?

For the stated intervals the information comparison has a direct
meaning. Ask how much of the remaining output the record predicts.
The preparation of Alice from the record in Statement 2 is sufficient
for that comparison. Statement 11 separates the two conditions within
this very model. † The value $t_{\rm I}$ is where this estimate stops. We do not
show that the test itself fails beyond it. For the larger fractions the question remains
whether one can charge the correlations against the two prices without
a single measurement that works for every reference.

### Unresolved / failed

- This gives additivity on a larger interval. Above $t_{\rm I}$
  there is no decision for all fields here. † Statement 12 excludes specific
  two-site fields. Statement 14 bounds all defects, but only usefully at very
  large $k$: at $k=183$ and $t=1/10$ it exceeds one bit per site for every
  choice of $c$ and every $n$. The general
  fixed-$k$ question at the Bell violations of the minimum is open.
  The numerical bounds alone do not decide between the alternatives.
- The extension beyond $t_{\rm P}$ works on words. The measurement
  uses the first letter and the empty word, which are absent from
  a generic finite input description. Statement 13 uses a different
  density for that reason. Outside the finite sufficient ranges, even
  where $f_*=f_1$, what is missing is still
  $\liminf_m\inf_n\mathbb E[F_n/n]\ge f_1$. The uniform tail in
  [mc-edge]{.node}, Statement 13,
  controls fluctuations around these means. The deterministic array
  of Statement 7 already has zero fluctuations and violates the
  proposed inference from fixed lengths.
- The counterexample to automatic loss of coherence does not assert
  that the vectors used are contacts for the optimal price. The
  interpolation example only tests the inference from monotonicity
  and continuity. No failure of Statements 1–9 or 5a was found in
  these calculations.

### Proposed dictionary entries

Local to Part 2, $t_{\rm I}$ denotes a sufficient fraction for
additivity of the limiting flat formation values by comparing mutual
information with a measurement. It is not asserted optimal.

### References fetched

Each new directory contains `paper.pdf` and `paper.txt`.

- [Cross–Li–Smith, *Uniform additivity in classical and quantum information*, 1601.05434](../refs/cross-2016-uniform-additivity-1601.05434/paper.pdf).
- [Hirche–Rouzé–Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, 2011.05949](../refs/hirche-2020-orders-2011.05949/paper.pdf).
- [Belzig–Gao–Smith–Wu, *Reverse-type Data Processing Inequality*, 2411.19890](../refs/belzig-2024-reverse-2411.19890/paper.pdf).
