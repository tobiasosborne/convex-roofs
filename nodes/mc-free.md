---
id: "mc-free"
title: "When a random support can be read by a measurement"
status: "draft"
status_note: "Research draft, not yet reviewed"
depends: "[mc-edge]{.node} (unreviewed at the time of writing), [mc-meanfield]{.node}, [mc-ladder]{.node}, [mc-largen]{.node}, [in-ecost]{.node}"
source: "nodes/mc-free.md"
---

For a fixed positive interval of rank fractions, preparing many copies
of the uniform state on a Haar-random support saves **zero** entanglement
per copy in the large-dimension limit. Its cost tends to its positive
one-copy formation value. Below the sufficient fraction $t_{\rm F}$
in Statement 4, almost surely the saving is exactly zero in all sufficiently
large dimensions, for every block length at once. On a larger interval,
through $t_{\rm P}$ in Statement 3, the deterministic limiting prices
are additive at every length. For a qubit these two fractions are
approximately 0.045876 and 0.066987, respectively
([numerical thresholds](../runs/mc-free/words.json)).
Whether any saving survives at a fraction
where the conjugate Bell input lowers the minimum entropy remains open.
These are draft results awaiting independent review.

The reason is a way of reading the input. If Alice can get her output by
measuring the support and preparing a state from the answer, one can
condition on that answer and pay for one site at a time. In the limit
there is an explicit measurement on a tree of words. A second construction
works directly on the original finite-dimensional support.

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
matrix $q$. The infimum of these bills on an output $\sigma$ is its entropy.
Indeed diagonalise $\sigma$, use scalar concavity of log on each diagonal
entry of $q$, then the classical relative entropy inequality. Conversely
$q=(1-\eta)\sigma+\eta I/d$ for $0<\eta<1$, $d=\dim\sigma$, overprices
by at most $e_\eta=-\log_2(1-\eta)$ and its price is bounded by
$L=\log_2(d/\eta)$. A finite list covering the prices to operator-norm
error $\delta$ (a $\delta$-net) adds at most $\delta$ more. These are the bounds in [mc-edge]{.node},
Statement 1 (unreviewed at the time of writing).

Use a projection $p$ of trace $t$ and Alice's $k$ by $k$ matrices with
trace $\operatorname{tr}_k=\operatorname{Tr}/k$. They are *free*, meaning
that the trace of an alternating product is zero when each letter has
trace zero. For instance $\operatorname{tr}(p a p b)=
t^2\operatorname{tr}_k(ab)+t(1-t)\operatorname{tr}_k(a)\operatorname{tr}_k(b)$.
The limiting rule is used in [mc-edge]{.node}, Statement 5 (unreviewed at the
time of writing). Specifically, [Collins–Male, Theorem 1.4](../refs/collins-2011-strong-haar-1105.4345/paper.pdf)
gives almost sure convergence of traces and norms for polynomials in a
Haar unitary and deterministic matrices already having both limits.
Use Alice's units and a projection onto $\lfloor D_m/k\rfloor$ whole Bob
labels. The two deterministic block types both persist, so both limits
exist. For example, each polynomial norm is the larger of the two
fixed $k$ by $k$ block norms. Conjugating this projection by the Haar unitary makes it free from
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
the same argument. For Hermitian $K$ on $n$ Alice letters set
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
Positivity follows from compression, or by testing on word vectors and
taking finite matrix limits.

::: {.statement title="1. The limiting preparation and its price"}
Under [H1]{.usehyp}, almost surely at each fixed $n$, $F_n$ tends to
$$
 f_n=\sup_{H\in\mathcal A_n,\ H=H^*,\ H\le C_K\ \forall K}\tau_n(H)
 =\inf_{\sum_i w_i\omega_i=\tau_n}\sum_i w_i S(\sigma_{\omega_i}).
$$
Finite probability lists of states suffice for the infimum. Allowing
probability measures with the same average on each observable gives the
same value. A pure state would mean a rule admitting no nontrivial probability
split, like a definite bit. Finite lists here can use arbitrary states
whose weighted sum is the trace.
The price supremum is unchanged even on allowing square-integrable prices,
as specified below, and is attained there. This is the $f_n$ of
[mc-edge]{.node}, Statement 5 (unreviewed at the time of writing).
:::

::: proof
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
This is the positive-penalty step in [mc-edge]{.node}, Statement 5
(unreviewed at the time of writing). For clarity, group an optimal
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
Indeed the norms obey $\|H_{a+1}\|\le2\|H_a\|+L+1/(\gamma s)$,
and $x_+=\max(x,0)$ is uniformly polynomially approximable on bounded
intervals. So in the limit subtract $\sum_i(H_a-C_i)_+$ to meet every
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
as in [mc-edge]{.node}, Statement 1 (unreviewed at the time of writing).
On a contact vector $v$ of output $\sigma_v$ the price acts as
$J^*((-\log_2\sigma_v)\otimes I)Jv$, where $J=W_m^{\otimes n}$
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

::: {.statement title="2. The price test can use a measurement outside the algebra"}
If $T$ on the one-site word Hilbert space admits such a measurement, then
$f_n=n f_1$ for every $n$. In finite dimensions the analogous hypothesis
on a support gives $E_F=E_C$ for every state on it, even additivity of
formation with every finite partner.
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

::: {.statement title="3. Additivity through the partial-transpose threshold"}
Under [H1]{.usehyp} put
$$
 t_{\rm P}=\frac{1-\sqrt{1-k^{-2}}}{2}.
$$
The one-site map on the word Hilbert space admits a measurement as in
Statement 2 **if and only if** $t\le t_{\rm P}$. Consequently
$f_n=n f_1$ simultaneously for every $n$ and
$f_*:=\inf_n f_n/n=f_1$ throughout this interval.
The threshold concerns the measurement. No converse for additivity is asserted.

The same number appears in [Fukuda–Nechita, Theorem 10.1](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf).
They test positivity after transposing one set of indices of the channel
matrix. A product of positive matrices passes this test because transpose
preserves positivity, whereas a Bell projector fails. Here there is an
explicit measurement on the limit Hilbert space all the way to equality.
:::

::: proof
::: {.step #words}
The space is a stack of word lengths. Its alphabet $E$ consists of
traceless $k$ by $k$ complex matrices with inner product
$\operatorname{tr}_k(x^*y)$, for a qubit the three Pauli letters.
Writing $q=(p-tI)/\sqrt{t(1-t)}$, the empty word is $p$ and a nonempty
word is
$$
 x_1\otimes\cdots\otimes x_l
 \longleftrightarrow t^{-1/2}p x_1 q x_2 q\cdots q x_l p .
$$
These are isometric copies of $E^{\otimes l}$, orthogonal across lengths.
Indeed expand the two outside $p$'s as $tI+\sqrt{t(1-t)}q$.
Alternating centred words have inner product zero unless the letter
types and lengths match, in which case the inner products multiply.
To see this, at the meeting of the two words split the product of adjacent
letters of like type into scalar and centred parts. The centred term vanishes
by freeness, and the scalar shortens both words. Unlike types already give
zero. The outside factors thus give $t^2$ before the corner trace and word
normalisations. The words span by expanding internal $p$'s and centring
Alice letters, using that products of $q$'s reduce to $I,q$.

For traceless Hermitian $a$, $T_a$ inserts $a$ at the front with coefficient
$\sqrt{t}$ on the empty word and $c=\sqrt{t(1-t)}$ on all other words.
It also deletes the first letter by the adjoint operation. At fixed
positive length it acts as $tL_a$ on the first letter, where
$L_a x=ax-\operatorname{tr}_k(ax)I$. Indeed expand $p a p x_1$ at the
middle $p$, split $ax_1$ into its two parts and use
$pq=\sqrt{(1-t)/t}\,p$. This gives all three terms. The identity
letter acts as identity.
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
For necessity let $a_1,\ldots,a_h$ be an orthonormal Hermitian basis of
$E$, $h=k^2-1$. Any such measurement forces
$$
 D=I+\sum_i a_i\otimes T_{a_i}\ge0,
$$
since the integrand is $kP\otimes M_P$ (or the corresponding measure).
Write $l_i$ for prepending $a_i$. The operator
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
$t>t_{\rm P}$. This proves necessity without assuming a finite random
channel is entanglement breaking at the threshold.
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
Here $f_1>0$. Optimality of the finite-support threshold is open.
:::

::: proof
::: {.step #linear-measure}
A finite support suffices if $T_P\ge I/(k+1)$ for every Alice ray $P$.

::: pf
Use the input density $M_P=k[(k+1)T_P-I]$ against uniform $P$,
then prepare $P$. The second moment in Statement 3 gives both
normalisation and the required map. This version only requires positivity
after testing the output against each ray. For comparison,
[Nechita, Proposition 7.1, Eq. (5), and Corollary 7.4](../refs/nechita-2018-unbalanced-1802.00067/paper.pdf)
uses a positive matrix before that test and gives a sufficient bound
for unitarily invariant matrices with a specified limiting law.

The smallest eigenvalue on the support tends almost surely, uniformly in
$P$, to
$$
 x_-(t)=\frac{(\sqrt{1-t}-\sqrt{(k-1)t})^2}{k}\quad(0<t<1/k).
$$
Indeed use the norm of the compression of $I-P$ and subtract from one.
The free two-projection law in [Fukuda–Nechita, Proposition 2.9,
Eqs. (2.27)–(2.28)](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf)
has top support point $1-x_-(t)$ and no atom above it. Faithfulness
identifies this with the limiting norm. Apply the whole-label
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
projections and then compress. [Fukuda–Nechita, Proposition 2.9,
Eq. (2.29)](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf)
gives its upper edge for $0<t<1/2$ as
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
In fact even the larger range $t\le t_{\rm P}$ misses the example of
a strict limiting Bell-input violation. Here is a direct check.

::: proof
::: {.step #bell-comparison}
Use natural logarithms just for this comparison. By
[Belinschi–Collins–Nechita, Theorems 5.2 and 6.2, Eqs. (6) and (57)](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf),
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
[mc-edge]{.node}, Statement 9 (unreviewed at the time of writing),
with $n$ in place of two. In particular any single $R_K>0$ would imply
$$
 \liminf_m (E_F-E_C)(\alpha_m)
 \ \ge\ \frac1n\left[\left(\frac{R_K}{\sqrt{nL}}-
 \sqrt{n e_\eta}\right)_+^2-n e_\eta\right]_+
$$
for every $\eta$, strictly positive for sufficiently small $\eta$.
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
For the approximants the trace converges by polynomial approximation,
including the positive parts. Their deterministic limits therefore specify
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
Statement 6 (unreviewed at the time of writing).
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
smallest eigenvalue at least $x_-(t)/2$ eventually. On an optimal
finite ensemble with effects $M_i$ and output logarithms
$K_i=-\log_2\sigma_i$, contact gives
$A_m=\sum_i T_{K_i}M_i$. Expand in Alice matrix units $e_{ab}$.
Each $\sum_i(K_i)_{ab}M_i$ has norm at most
$\log_2(2/x_-(t))$ by Cauchy–Schwarz on the lists $M_i^{1/2}v$ and
$M_i^{1/2}w$ for unit vectors $v,w$. Hence
$\|A_m\|\le C=k^2\log_2(2/x_-(t))$ eventually.
:::
::: {.step #bounded-approximation}
Use the price approximants in Statement 5 and clip their eigenvalues
to $[-C,C]$. This at most doubles their mean absolute error against
$A_m$. Indeed the trace of the amount clipped is bounded by the trace
norm of the difference by testing against the upper minus the lower
spectral projection. The clipped approximants $Y_{jm}$ still pass to
the word model in all joint trace moments for each fixed index $j$,
by continuous polynomial approximation. Choose the errors tending
to zero with $j$. Their limiting operators $Y_j$ are Cauchy in trace
length because for bounded differences
$\tau((Y_j-Y_l)^2)\le2C\tau|Y_j-Y_l|$ and the latter absolute moment
passes to the limit as well.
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
[mc-edge]{.node}, Statement 9 (unreviewed at the time of writing).

## What the symmetry actually fixes

::: {.statement title="6. Alice rotations and permutations exhaust the price symmetries"}
On $\mathcal A_n$, for $0<t<1$, the trace-preserving automorphisms
carrying the whole set $\{C_K\}$ onto itself are independent conjugations
of the Alice letters by unitaries, followed by a permutation of the sites.
An automorphism here is an invertible complex-linear change of observables
preserving products, adjoints and identity, as in changing the basis of
a qubit. The fixed algebra is the norm closure of linear combinations of
words averaged over these operations. Even for one site it contains two
noncommuting observables. In particular it is strictly larger than the
algebra of functions of Bob's compressed partial trace.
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
by the word action of Statement 3. Mixed-site triples have zero trace.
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
Thus $B,C$ do not commute. An optimal price might still be a function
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
[Fukuda–Nechita, Proposition 2.9, Eq. (2.29)](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf).
:::

::: proof
::: {.step #means}
At each $m$, subadditivity of $F_n$ gives $F_n/n\to E_C$ by splitting
into blocks of any fixed length and a bounded remainder. Since
$0\le F_n/n\le\log_2 k$, bounded convergence and subadditivity of
the means give $\mathbb E E_C=\inf_n a_{m,n}$. At fixed $n$, Statement 1
gives $a_{m,n}\to f_n/n$, hence $\limsup_m\mathbb E E_C\le f_*$.
By [mc-edge]{.node}, Statement 13 (unreviewed at the time of writing),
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
twirl calculation of [mc-edge]{.node}, Statement 14 (unreviewed at the
time of writing). Polynomial approximation of $x\log x$ on $[0,k]$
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
[Belinschi–Collins–Nechita, Theorems 5.2 and 6.2](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf)
compute the one-copy minimum and the Bell output, and
[Fukuda–Nechita, Proposition 4.4 and Theorem 10.1](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf)
give uniform lower bounds on minima and the partial-transpose threshold.
The additions proposed here are an explicit measurement on the free
word space up to that threshold, a finite-support interval for actual
cost, and the limiting trace and price arguments. Neither interval is
evidence of equality at a fraction where the Bell input violates
additivity of the minimum.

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
free word tree, random fraction or measurement threshold. The sphere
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

The measurement on one parent and its children makes the positive
result a two-by-two determinant. The alternating chain that obstructs
it gives the very same determinant. This explains why the threshold
occurs in the deterministic problem. It leaves open whether the
entropy inequality itself has a wider range.

## Unresolved / failed

- For $t>t_{\rm P}$ the sign of $2f_1-f_2$ and equality $f_*=f_1$
  are open here, in particular at rank fractions with a strict
  Bell-input violation. No positive limiting binding gap was found.
- For $t_{\rm F}<t\le t_{\rm P}$ every fixed block is additive in
  the limit. The measurement acts on the word Hilbert space, and the
  proof does not transfer it to finite matrices uniformly in block
  length. Equality of the actual cost limit with $f_*$ remains open
  there and above. Concentration controls fluctuations only.
- The one-site optimal price has no closed formula here. The invariant
  algebra is noncommutative. The sphere integral alone does not remove
  its optimisation. Statement 5 gives a computable trace obstruction
  at any fixed field, with no identified violating field.
- Review priorities are the word normalisation at the empty parent,
  the cancellation in the first moment of $Q_P$, the distinction between
  the two measurement spaces, and the uniform clipping in Statement 5.

## Proposed dictionary entries

Local to this node, $t_{\rm P}$ is the exact threshold for the
measurement on word vectors and $t_{\rm F}$ a sufficient fraction for
vanishing binding in the original sequence. $R_K$ denotes limiting
positive-defect trace for the sum of the exact one-site prices.

## References fetched

Each new directory contains `abstract.txt`, `paper.pdf` and
`paper.txt` from the indicated arXiv copy.

- [Hayden–Leung–Winter, *Aspects of generic entanglement*, quant-ph/0407049](../refs/hayden-2004-generic-quant-ph-0407049/paper.pdf).
- [Nechita, *On the separability of unitarily invariant random quantum states*, 1802.00067](../refs/nechita-2018-unbalanced-1802.00067/paper.pdf).
- [Zhao–Chen, *Additivity of entanglement of formation via entanglement-breaking space*, 1901.04389](../refs/zhao-2019-eb-1901.04389/paper.pdf).
