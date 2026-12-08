# What the symplectic view gives — the alternative take (explorer "muse", wave 3)

Notation is `dictionary.tex` throughout; nothing is redefined. Every claim carries
`[PROVED]` (argument written here), `[NUMERICS]` (script in
`scratch/symplectic-2-muse/`, run with
`bin/light -- /home/tobias/Projects/convex-roofs/.venv/bin/python ...`),
`[CITED]` (source read locally in `refs/`, theorem/equation number given), or
`[GUESS]`. Accepted nodes are cited by id (`bo-freebose`, `sy-count`, `fd-fock`,
`rf-duality`, `fd-ensembles`, `bo-lift`); `plan/drafts/astra-symplectic.md` and
`explore/measures-on-cpn-2/` are unreviewed surveys and are named as such where used.

**My angle.** The obvious symplectic story (the average map is the conserved quantity
of the unitary group; $Z_1$ is a fixed-point sum) is already in the accepted nodes,
with the verdict that partial fractions do the work. So I looked first for
*negative* theorems — places where the phase-space route is provably blocked — and
for the one place where the orbit language is strictly more general than the main
line. Three findings, in the order I would defend them:

1. No local field $W_A\otimes 1+1\otimes W_B$ ever certifies $E_F(\rho)>0$
   (§2, [PROVED]). The hoped Harish-Chandra–Itzykson–Zuber route to formation
   lower bounds is therefore dead, not merely unused. What local-unitary symmetry
   *does* give is the opposite move: twirl an optimal ensemble and reduce the roof
   to the orbit space (the Schmidt coefficients) for invariant states (§2).
2. The main line is really about an *orbit*: replace all rays by any compact set of
   matrices carried round by a group of unitaries (Slater determinants, product
   states) and `rf-duality` Statement 2 transfers verbatim, while the warm-up and
   the bosonic levels change their meaning or fail (§3). In that generality the
   Slater partition function is a Harish-Chandra determinant with no
   partial-fraction shortcut (§3, [CITED]+[NUMERICS]) — the single place below
   where localisation does real work, and it still computes no zero-temperature roof.
3. "Bogoliubov is exact" has a clean converse in the smallest case: for the qubit
   cost $y_Z^2$ the classical partition function is *not* any finite fixed-point
   sum, with the first omitted term computed (§4, [PROVED]+[NUMERICS]). Exactness
   is a one-body accident, already fully explained by `bo-freebose`.

## 1. The phase space in elementary terms

Nothing below needs more than this. A pure state is a ray $P$ (`dictionary.tex`).
Near a unit vector $z$, a change of ray is a vector $u\perp z$ (a phase change is
no change). Two such changes $u,v$ span an oriented real area
$\Omega(u,v)=2\,\mathrm{Im}\langle u,v\rangle$; for a qubit this is the ordinary
area form on the Bloch sphere, and $\nu$ is uniform area. The Schrödinger motion
$e^{-itA}z$ is the rotation that this area form assigns to the function
$y_A(P)=\mathrm{Tr}(AP)$; recording $y_A$ for *every* Hermitian $A$ stores exactly
the matrix $P$. (The literature calls $P\mapsto P$ the moment map of the unitary
group.) An *orbit* below means: fix one Hermitian matrix $\sigma_0$ and a group
$G$ of unitaries; the orbit is $\{U\sigma_0U^*:U\in G\}$ — all matrices a symmetry
can reach. All rays are the orbit of a rank-one projector under all unitaries;
the Slater determinants of $k$ fermions in $d$ modes, identified with their
rank-$k$ projectors, are the orbit of $\mathrm{diag}(1,\dots,1,0,\dots,0)$ under
all unitaries of $\mathbb C^d$; the product rays $P_a\otimes P_b$ are the orbit of
one product ray under the local unitaries $U_A\otimes U_B$. "Stationary phase is
exact" will only ever mean the elementary statement in the task: the average of
$e^{y_K}$ over $\nu$ (or over an orbit's uniform law) is a finite sum over the
eigenrays of $K$.

## 2. Lead 3: local unitaries — a wall, and the door next to it

### 2.1 [PROVED] A local witness never certifies positive formation

**Statement.** Let $V=A\otimes B$, $f(P)=S(\mathrm{Tr}_B P)$ the entropy of
entanglement, and $W=W_A\otimes 1+1\otimes W_B$. Then the dual value of $W$ at
*every* state $\rho$ satisfies $\mathrm{Tr}(W\rho)+e(W)\le 0$, while
$E_F(\rho)\ge0$. Hence no such $W$ is an optimal witness at any entangled $\rho$,
and optimising over local fields in `rf-duality` Statement 3(c) returns $0$.

**Proof.** On a pure state, $y_W(P)=\mathrm{Tr}(W_A\sigma)+\mathrm{Tr}(W_B\sigma')$
with $\sigma,\sigma'$ the two reduced states. Restrict the minimum defining
$e(W)=\min_P(f-y_W)$ to product rays, where $f=0$:
$e(W)\le -\max_{a,b}\big(\mathrm{Tr}(W_AP_a)+\mathrm{Tr}(W_BP_b)\big)
=-(\lambda_{\max}W_A+\lambda_{\max}W_B)$ (largest eigenvalues; a ray can sit in
the top eigenspace). But
$\mathrm{Tr}(W\rho)=\mathrm{Tr}(W_A\rho_A)+\mathrm{Tr}(W_B\rho_B)
\le\lambda_{\max}W_A+\lambda_{\max}W_B$. Adding gives $\le0$. ∎

The same argument works for any cost $f$ that vanishes on some ray in the top
eigenspaces' product — in particular for every cost of the form "distance from
the product rays". It is not a subtlety of entropy: a dual certificate that only
sees the two marginals is already beaten at a product ray, before the constraint
$\rho$ is consulted.

[NUMERICS] `scratch/symplectic-2-muse/local_witness.py` (seed 20261208): for the
dictionary family $\rho_s$, $s=\tfrac12$, $E_F=F(s)=0.354579$ bits; over 3000
random Hermitian pairs $(W_A,W_B)$ the local dual value, computed *exactly* as a
one-variable minimum over the Schmidt weight $t\in[0,\tfrac12]$ on a
$20\,001$-point grid (for fixed spectrum the largest $\mathrm{Tr}(W_A\sigma)$ pairs
the eigenvalues of $W_A$ and $\sigma$ in the same order), had maximum
$-0.294\le0$; the supremum $0$ is attained at $W=0$. The true optimal witness
there is $W=bX$ with $b=F'(s)\approx1.097$ and
$X=|00\rangle\langle11|+|11\rangle\langle00|$: as a matrix on two qubits
$X=\tfrac12(X\otimes X-Y\otimes Y)$ in Pauli letters — an interaction, not a sum
of local terms.

**Consequence for the lead.** The Gibbs integral over one local-unitary orbit
with a local field factorises into Harish-Chandra–Itzykson–Zuber integrals, and
that is a true formula; but by the statement it can only ever enter the
*primal* (exhibiting ensembles with prescribed marginals, e.g. at positive
temperature), never a dual certificate of $E_F>0$. The witnesses of entangled
states provably do not have the local form, except trivially. [PROVED]

### 2.2 [PROVED] What the symmetry does give: reduction to the orbit space

**Statement.** Let $G$ be any set of unitaries on $V$ closed under the averaging
used (a compact group, or a finite group). Suppose $f$ and $\rho$ are unchanged
by every $U\in G$: $f(UPU^*)=f(P)$ and $U\rho U^*=\rho$. Then some optimal
measure $\mu\in\mathcal M(\rho)$ is $G$-invariant, and $\roof_f(\rho)$ equals the
roof problem on the orbit space: minimise the mean of $f$ over probability laws
on the set of $G$-orbits whose $G$-averaged barycentre is $\rho$.

**Proof.** Average an optimal $\mu$ over $G$ (push each ray by a uniformly drawn
$U\in G$). The averaged law is $G$-invariant; its barycentre is unchanged because
$U\rho U^*=\rho$ for each $U$; its mean cost is unchanged because $f$ is constant
on orbits. A $G$-invariant law is exactly a law on orbits, spread uniformly
inside each. ∎

For $G$ = local unitaries the orbits are the Schmidt spectra, and $f$ is the
entropy of the spectrum. For states invariant under $U\otimes\bar U$ (isotropic
states $\rho=p\,|\Phi\rangle\langle\Phi|+(1-p)I/4$) §2.2 reduces $E_F$ to a
one-dimensional roof over the Schmidt weight. [NUMERICS] the same script checks
the resulting values against Wootters' eigenvalue formula for the concurrence
(read as a formula, recomputed from the matrix): at $p=0.6$, concurrence
$0.400000=\max(0,2\langle\Phi|\rho|\Phi\rangle-1)$ and $E_F=0.250225$; at
$p=0.9$, $0.850000$ and $E_F=0.789355$; agreement to $10^{-6}$ as printed. This
is a special case of `rf-flat`, not new; the point here is only that the
*mechanism* is ensemble averaging (a line of elementary probability), and the
symplectic word "reduction" is its name, not its proof. The
Duistermaat–Heckman theorem enters only if one additionally asks for the
*uniform* law's density on the Schmidt simplex — a Jacobian computation
(proportional to $\prod_i s_i^{b-a}\prod_{i<j}(s_i-s_j)^2$; unreviewed account in
`plan/drafts/astra-symplectic.md` §7) — which the zero-temperature roof never
asks for. It does enter the smoothed roof at the maximally mixed state, where
the optimal field is $W=0$ and only that density matters; even there the two
leading terms as $\tau\downarrow0$ need only the density's vanishing order at
the product corner, not its exact form (`plan/plan.tex` §5, unreviewed here).

## 3. Lead 4: other families — the main line is an orbit line, with two breaks

Fix an orbit $\mathcal O$ as in §1 (any compact set of Hermitian matrices would
do for most of this section; compactness is what is used). Write
$\mathcal M_{\mathcal O}(\sigma)$ for the probability laws on $\mathcal O$ with
barycentre $\sigma$, and
$\roof_f^{\mathcal O}(\sigma)=\min_{\mathcal M_{\mathcal O}(\sigma)}\int f\,d\mu$
($+\infty$ if the set is empty). This section's proposed notation is local to
this file; see "Dictionary proposals".

### 3.1 [PROVED] What transfers verbatim, and why

(a) **Duality, attainment, contact sets, extreme laws.** `rf-duality`
Statement 2 is already stated for an arbitrary nonempty compact convex set of
configurations with a continuous affine average map. Taking the configurations
to be the pairs $(\int P\,d\mu,\int f\,d\mu)$ for laws $\mu$ on $\mathcal O$ —
the convex hull of the compact graph $\{(P,f(P)):P\in\mathcal O\}$, compact by
the same weight-reduction step — gives, with no change in any proof step:
$\roof_f^{\mathcal O}(\sigma)=\max_W\{\mathrm{Tr}(W\sigma)+e_{\mathcal O}(W)\}$
with $e_{\mathcal O}(W)=\min_{\mathcal O}(f-y_W)$, attainment at every
$\sigma$ in the relative interior of the barycentre set, optimality exactly on
the contact set, and an extreme optimal ensemble with at most as many atoms as
the real dimension of the span of $\mathcal O$. The only place "all rays" was
ever used in those proofs is compactness of the graph. ∎

(b) **The barycentre set is a polytope-like convex body read off the orbit.**
For Slater determinants in $d$ modes the barycentres are exactly the matrices
$\gamma$ with $0\le\gamma\le I$ and $\mathrm{Tr}\gamma=k$. [PROVED] Inclusion
$\subseteq$ is immediate (each rank-$k$ projector satisfies it, and the
conditions survive averaging). For $\supseteq$: diagonalise $\gamma$; its
eigenvalues lie in $[0,1]$ and sum to $k$. Every such list is an average of
$0$–$1$ lists with exactly $k$ ones: if two entries $x_i\le x_j$ are both
strictly inside $(0,1)$, move a little mass between them in both directions —
the list is a mixture of two lists of the same kind, and repeating this
pushes all but at most one entry to $0$ or $1$; the sum $k$ being an integer
forces the last one too. Each $0$–$1$ list with $k$ ones is the spectrum of a
Slater projector, and conjugating back gives the ensemble for $\gamma$. ∎
So the Hartree–Fock constrained search ("the least two-body energy over laws
on Slater determinants with one-body barycentre $\gamma$") is literally a
roof $\roof_f^{\mathcal O}(\gamma)$ for $f$ the expectation of the two-body
Hamiltonian in a determinant, and (a) gives its dual: the best one-body field
$W$ with $f-y_W$ minimised over determinants. That lower-bound form — one
field, optimised over single determinants — is the roof content of the usual
variational principle, obtained here with no fermionic machinery. For product
rays the barycentre set is by definition the separable states, and
$\roof_0^{\mathcal O}(\rho)$ is $0$ if $\rho$ is separable, $+\infty$ if not;
its dual from (a) is $\max\{\mathrm{Tr}(W\rho): y_W\le0\text{ on all product rays}\}$,
i.e. separability duality (an "entanglement witness" is exactly such a $W$).
None of this needs the phase-space structure; the orbit only has to be a
compact set of matrices. [PROVED]

### 3.2 [PROVED] Break 1: the warm-up does not transfer

`fd-ensembles` rests on the ray map $F_\rho(Q)=\sqrt\rho\,Q\sqrt\rho/\mathrm{Tr}(\rho Q)$
carrying the whole ray space to itself, hence every ensemble of $I/r$ to one
of $\rho$ and back. On a general orbit this map leaves the orbit: for product
rays and an entangled $\rho$ (e.g. $|\Phi\rangle\langle\Phi|$ on two qubits),
$\sqrt\rho$ is not a product operator, and $F_\rho$ sends product rays to the
ray $\Phi$ only — the image is neither inside the product orbit in general
nor surjective onto it. Concretely, with $Q=|01\rangle\langle01|$,
$\sqrt\rho\,Q\sqrt\rho$ is proportional to $|\Phi\rangle\langle\Phi|$
contracted against $|01\rangle$, which is $0$: the map is not even defined on
that product ray. Likewise $\sqrt\gamma$ does not preserve the
Slater orbit: for a rank-$k$ projector $Q$ with $k>1$,
$\sqrt\gamma\,Q\sqrt\gamma/\mathrm{Tr}(\gamma Q)$ has trace one but is a
projector only in special cases (its eigenvalues are those of the
compression of $\gamma$ to the range of $Q$, divided by their sum — not
$0$'s and $1$'s in general), so it is not a Slater determinant at all. So there
is no "ensembles are measurements" theorem for these families, and no
Scrooge law by this route. The bijection of `fd-ensembles` is special to the
full ray space because the full unitary group, unlike a subgroup or a
rank constraint, is preserved under conjugation by $\sqrt\rho$ followed by
normalisation ray-by-ray. ∎

### 3.3 Break 2, and a surprise: the bosonic levels change their question

The lift $\Gamma_N[\mu]=\int P^{\otimes N}d\mu$ and `fd-fock`'s symbol calculus
live on the ambient ray space. A Slater determinant *is* a ray — of the
antisymmetric space $\wedge^k\mathbb C^d$ — so one may form condensates of $N$
determinants; but then the one-body density of the $N$-boson problem is a
density matrix on $\wedge^k\mathbb C^d$ (a $k$-body object from the fermions'
point of view), and prescribing it is strictly stronger than prescribing the
one-body $\gamma$. The levels of `bo-lift` applied in the ambient space
therefore answer a *different* constrained search than Hartree–Fock's, and
the $1/N$ gap closing has no fermionic reading inside fixed $(k,d)$: there
is no way to put $N>k$ of the *same* $k$-fermion system "in one orbital",
because the antisymmetric space $\wedge^N\mathbb C^d$ is *zero* for $N>d$.
The large number that makes the bosonic main line work is genuinely bosonic:
symmetric powers grow, antisymmetric powers terminate. [PROVED, by the two
dimension statements $\dim\mathrm{Sym}^N=D_N\to\infty$ of `fd-fock` and
$\wedge^N\mathbb C^d=0$ for $N>d$.]

For product rays the same ambient lift has a recognisable meaning instead.
A condensate at a product ray, $(P_a\otimes P_b)^{\otimes N}$, reordered as
$P_a^{\otimes N}\otimes P_b^{\otimes N}$, is a product across $A^{\otimes N}:B^{\otimes N}$;
a mixture of condensates at product rays is a separable symmetric state with
one-body density $\rho$. Relaxing "separable" to "any state on
$\mathrm{Sym}^N(A\otimes B)$ with one-body density $\rho$" is the
bosonic-symmetric-extension relaxation of separability. [PROVED as an
identification of definitions; the symmetric-extension hierarchy as an
entanglement test is the subject of the local copy
`refs/navascues-2009-symmetric-extensions-0906.2731/`, read at title/abstract
level only, so no theorem of it is cited.] So for the product family the
"levels" of the main line were already known under another name; for the
Slater family they do not exist. Both conclusions suggest the Book statement
should *not* be "the main line for every orbit", but the sharper:
**duality is for every compact family; the Fock-space main line is for the
full ray space of some one-particle space, i.e. precisely when the family
itself consists of all rays.** [GUESS as a formulation; the two breaks above
are PROVED.]

### 3.4 The Slater partition function: where the fixed-point sum stops being elementary

Let $Z^{\mathrm{Gr}}_{k,d}(K)=\int_{\mathcal O} e^{\mathrm{Tr}(KP)}\,dP$ for the
uniform law on rank-$k$ projectors in $\mathbb C^d$ and Hermitian $K$ with
eigenvalues $\kappa_1,\dots,\kappa_d$. This is the normalisation of the
largest-entropy law on determinants with a prescribed barycentre, i.e. of
the smoothed Hartree–Fock roof at positive temperature — the exact analogue
of $Z_1$ in `bo-freebose`. For $k=1$ it *is* $Z_1$, proved there by the
uniform populations on the simplex and partial fractions. For $1<k<d-1$
there is no simplex: the populations are replaced by the eigenvalues of a
random compression, whose law has the squared Vandermonde factor of §2.2,
and the partial-fraction step has no analogue. The closed form is the
Harish-Chandra formula: with $B=\mathrm{diag}(1,\dots,1,0,\dots,0)$ ($k$ ones),
$Z^{\mathrm{Gr}}_{k,d}(K)=\int e^{\mathrm{Tr}(KUBU^*)}\,dU$ over the uniform
unitary, given for distinct spectra by McSwiggen, Eq. (1) (local copy
`refs/mcswiggen-2017-harish-chandra-1712.03995/paper.txt`): a determinant of
exponentials $e^{\kappa_ib_j}$ divided by the two Vandermonde products,
times $\prod_{j<d}j!$; repeated $b_j$ by the continuous (confluent) limit.
[CITED] For $(k,d)=(2,4)$ the confluent limit is
$Z=12\det M/\prod_{i<j}(\kappa_i-\kappa_j)$ with rows
$M_i=[e^{\kappa_i},\ \kappa_ie^{\kappa_i},\ 1,\ \kappa_i]$.

[NUMERICS] `scratch/symplectic-2-muse/grassmann.py` (seed 7101): the formula
at $t\cdot(1.3,0.4,-0.5,-1.1)$ for $t=10^{-3}$ gives $1.00005019$, matching
$1+t(\sum\kappa_i)k/d=1+0.05t$ to the digits shown (an independent check of
the constant $12$). Monte Carlo over random $2$-planes (complex Gaussian
$4\times2$, orthonormalised; $M=400\,000$ samples each): at scales
$0.5,1.0,1.6$ the means $1.05406\pm0.00040$, $1.17377\pm0.00091$,
$1.43282\pm0.00187$ against the determinant values $1.05393$, $1.17320$,
$1.43173$ — pulls of $+0.32$, $+0.63$, $+0.59$ standard errors. The same
script confirms averages of four random Slater projectors have spectrum in
$[0.0438,0.9787]\subset[0,1]$ and trace $2$, as §3.1(b) requires.

**Verdict for this item.** The determinant formula's standard short proof is
exact stationary phase on the orbit (localisation); McSwiggen's local copy
gives instead a heat-flow proof of the same identity, Eq. (1) — so even here
the *theorem* is not logically forced. What is true, and seems to me the
honest strongest claim in this whole brief, is narrower: **this is the first
partition function in the project with no proof by one change of variables
plus partial fractions; every known proof is a real argument (localisation,
heat flow, or character theory), and the answer is used, at positive
temperature, by the smoothed Slater roof.** It computes no zero-temperature
roof: the field $W$ that fits a prescribed $\gamma$ still has to be found by
inverting the mean map, exactly as for $Z_1$ (`bo-freebose`).

## 4. Lead 1: Bogoliubov exactness, and its converse in the smallest case

**Exactness, restated honestly.** For a qubit with $K=tZ$, $Z_1=\sinh t/t$:
two terms, one per pole, and near the north pole, with $w$ the complex
tangent coordinate, $y_K\approx t(1-2|w|^2)$; the Gaussian integral of
$e^{y_K}$ over that tangent plane with the area density of $\nu$ reproduces
the pole's term including its $1/(k_i-k_j)$ denominator. In general the
$i$-th term of `bo-freebose`'s sum is the Gaussian (one-loop, Bogoliubov)
integral over the $r-1$ complex directions transverse to the $i$-th
eigenray. [PROVED, by reading `bo-freebose` eq. (bfb-partition) term by term:
the transverse quadratic form at eigenray $i$ has eigenvalues
$-(k_i-k_j)$, $j\ne i$.] One caveat the lead glosses over: at every eigenray
except the maximum, some $k_i-k_j$ are negative, so for real temperature the
"Gaussian integral" around that saddle *diverges*; it is defined by analytic
continuation from the oscillatory integral $e^{ity_K}$. As a statement about
a convergent physical approximation, Bogoliubov-around-saddles is formal;
as an identity of analytic functions it is exact. A node should say so.

**[PROVED] The converse fails already for the first two-body cost.** Take a
qubit and $f=y_Z^2$ (degree 2, the `bo-lift` example). Its classical
partition function at inverse temperature $\beta$ is, folding the uniform
height law to $u=|\mathrm{height}|\in[0,1]$,
$Z(\beta)=\int_0^1 e^{\beta u^2}\,du$. Substituting $v=1-u$ and expanding
$1/(2-v)= \tfrac12\sum_{m\ge0}(v/2)^m$ in
$Z=e^\beta\int_0^1 e^{-\beta(2v-v^2)}\,dv$ gives, by termwise integration
against $e^{-2\beta v}$ (the remainder after $M$ terms is $O(\beta^{-M-1})$,
standard endpoint Laplace, verifiable by the same substitution and the
bound $e^{\beta v^2}\le e^{\beta v}$ on $v\in[0,1]$),
$$
e^{-\beta}Z(\beta)=\frac1{2\beta}+\frac1{4\beta^2}+\frac3{8\beta^3}
+\frac{15}{16\beta^4}+\cdots+\frac{(2m-1)!!}{(2\beta)^{m+1}}+\cdots
$$
with *every* coefficient strictly positive. A finite Duistermaat–Heckman-type
sum for a scaling family $\beta f$ would have the form
$\beta^{-(r-1)}\sum_{i=1}^{s}p_i(\beta)e^{c_i\beta}$ with polynomials $p_i$
(here $r-1$ would be $1$ if $f$ were one-body): its $e^\beta$ coefficient is
a *finite* polynomial in $1/\beta$, and every $c_i<1$ term is exponentially
smaller than any power of $1/\beta$ relative to $e^\beta$, so it cannot
repair infinitely many nonzero coefficients. Hence $Z(\beta)$ is not such a
finite sum: the one-loop term $e^\beta/(2\beta)$ (the Gaussian around the
two poles, the maxima) is corrected at order $e^\beta/(4\beta^2)\ne0$, and
at every subsequent order. One-body is not merely sufficient for exact
stationary phase here; the first non-one-body cost already fails it, with a
completely explicit obstruction. ∎

[NUMERICS] `scratch/symplectic-2-muse/bogoliubov.py` (quadrature tolerance
$10^{-12}$): $\beta e^{-\beta}Z(\beta)$ at $\beta=5,10,20,40,80$ is
$0.57852544$, $0.53037581$, $0.51358179$, $0.50650047$, $0.50318551$, against
the four-term series $\tfrac12+\tfrac1{4\beta}+\tfrac3{8\beta^2}+\tfrac{15}{16\beta^3}$
values $0.57250000$, $0.52968750$, $0.51355469$, $0.50649902$, $0.50318542$;
and $4\beta^2e^{-\beta}(Z-\text{one-loop})=1.57,1.22,1.09,1.04,1.02\to1$,
the value $1$ being the first omitted coefficient, not $0$.

[GUESS] The general converse — if $\int e^{\beta f}d\nu$ is a finite
fixed-point sum for all $\beta$ in an interval then $f=y_W+\text{const}$ —
should follow by the same device in general: the pushforward of $\nu$ by a
degree-$\ge2$ polynomial $f$ has a density whose Laplace transform has an
all-orders endpoint expansion at $\max f$ with infinitely many nonzero
coefficients unless $f$ is affine in the populations. I have proved only the
qubit case above; the general case needs the expansion of the volume of
$\{f>\max f-\epsilon\}$ to all orders, which is plausible by the same
Morse-coordinate computation at an interior maximum but is not written here.

## 5. Lead 2: polynomial costs at positive temperature — true, and less than it looks

[PROVED] For any polynomial $p$ in the entries of $P$,
$\int p(P)e^{y_W}d\nu=p(\partial_W)Z_1(W)$, by differentiating
$Z_1(W)=\int e^{\mathrm{Tr}(WP)}d\nu$ entry by entry (the integral is over a
compact set, so differentiation passes inside). At $W=0$ this is `fd-fock`'s
moment $\int P^{\otimes m}d\nu=\Pi^{(m)}/D_m$; at general $W$ it expresses
every Gibbs moment, hence every coefficient of the high-temperature
expansion of the smoothed roof of a polynomial cost, as an explicit rational
combination of exponentials of the eigenvalues of $W$. The Gaussian trick for
a variance, $e^{\beta y_A^2}=\mathbb E_\xi e^{\sqrt{2\beta}\,\xi y_A}$ over a
standard real Gaussian $\xi$ (complete the square), likewise writes the
smoothed variance partition function as a one-dimensional integral of
$Z_1$ at shifted fields. Both are correct and occasionally useful for
*evaluating* at a trial field.

Three limits, each [PROVED] by inspection of the same formulas. (i) Nothing
here fits the field: the smoothed roof needs $W_\tau$ with Gibbs mean exactly
$\rho$ (dictionary, "Gibbs density"), a transcendental inversion already for
one qubit ($\coth b-1/b$ for the height). An exact value at each trial $W$
turns cooling into a root-finding problem with exact function values — a
modest algorithmic gain, not a formula for any roof. (ii) The Gaussian trick
reaches costs built from *few* one-body readings $y_{A_j}$ (sums of
variances need one Gaussian per variance). A general degree-$k$ cost is a
polynomial in the $r^2$ readings $y_A$ of a basis of Hermitian matrices, so
in principle the trick applies — but only as an $r^2$-dimensional Gaussian
integral of $Z_1$ evaluations, which is the original phase-space integral
wearing a disguise. It closes only when the cost genuinely involves few
readings. (iii) The vertex-sum
form of $Z_1$ is numerically the *wrong* algorithm near repeated
eigenvalues. [NUMERICS] same script: for eigenvalues
$(0,\epsilon,2\epsilon)$ the vertex sum in double precision against
simplex quadrature has relative error $2\times10^{-12}$, $4\times10^{-9}$,
$10^{-6}$, $1.0$ at $\epsilon=10^{-2},10^{-4},10^{-6},10^{-8}$ (at
$10^{-8}$ it returns $2.0$ for a quantity equal to $1.00000001$): the terms
cancel to $\epsilon^{-(r-1)}$. The integral that partial fractions replaced
is stable; the Duistermaat–Heckman closed form is, computationally, a step
backwards exactly where eigenvalues coalesce — which is where cooling starts
($W_\tau$ near a scalar at high temperature).

## 6. Lead 5: the warm-up without reweighting (balancing) is strictly weaker

Question: given a law $\mu$ with weights *fixed*, can one invertible $B$
move every ray, $P\mapsto BPB^*/\mathrm{Tr}(B^*BP)$, so the moved law has mean
$I/r$? (The literature's name is Kempf–Ness balancing.) [PROVED] Already for
a qubit the answer can be no: take three *distinct* rays with weights
$(\tfrac12,\tfrac14,\tfrac14)$. A balanced position would satisfy
$\tfrac12\mathbf n_1+\tfrac14\mathbf n_2+\tfrac14\mathbf n_3=0$ in Bloch
vectors, i.e. $\mathbf n_2+\mathbf n_3=-2\mathbf n_1$; since
$|\mathbf n_2+\mathbf n_3|\le2$ with equality only for
$\mathbf n_2=\mathbf n_3=- \mathbf n_1$, the three rays cannot stay distinct,
but an invertible $B$ acts injectively on rays. So this law is not
balanceable, while `fd-ensembles`' reweighting moves *every* law to mean
$I/r$ and back. Balancing can therefore never replace the warm-up; at most
it tests a *fixed-weight ansatz*: given a guessed support and weights (say
from a contact set), does a balanced representative exist? [CITED] The
general criterion is in the local copy
`refs/biliotti-2015-stability-measures-1512.04031/paper.txt`: Definition 3.1
(stable/polystable/semi-stable: whether the moved orbit meets, or only
approaches, the zero-mean condition) and Theorem 3.4 (these are equivalent
to mass conditions on subspaces). I read those statements; I do not reprove
them. For roofs the usable corollary is only the qubit-level warning above:
an algorithm that alternates "move rays by $B$, keep weights" will fail on
ensembles that the true correspondence handles trivially, and its failure
mode (approach to a singular $B$) mimics slow convergence. The equal-weight
case is the exception worth naming: ensembles of $I/r$ with $m$ equal
weights are exactly the unit-norm tight frames, which exist for every
$m\ge r$ by `sy-count`'s majorisation criterion ($p=(1/m,\dots)$ is
majorised by every spectrum). [PROVED from `sy-count`, "Which weights".]

## 7. What the symplectic view does give (the positive residue)

Stripped of the forced uses, I find three genuine contributions, in
decreasing order of solidity.

1. **A prediction of which polytopes appear, proved elementarily each
   time.** The set of possible readings of commuting generators under the
   uniform law is convex with piecewise-polynomial density; in this project
   that sentence has so far always unpacked into a named elementary theorem:
   the hat-box/simplex law (`bo-freebose`), majorisation and the
   interlacing polytope (`sy-count`), the barycentre set
   $\{0\le\gamma\le I,\ \mathrm{Tr}=k\}$ (§3.1). The geometry is a reliable
   *conjecture machine* for the shape of these answers and, so far, never
   the shortest proof. [PROVED case by case in the nodes cited.]
2. **The orbit as the right generality for duality** (§3.1) — including
   separability duality and the Hartree–Fock constrained search as the same
   theorem. This is symplectic only in that orbits are its native examples;
   the proof is `rf-duality`'s convexity. [PROVED]
3. **A scale and a normal form for fluctuations.** $\hbar_{\mathrm{eff}}=1/N$
   (dictionary) plus the area form turn the Hessian $G$ at a contact
   (dictionary, "Hessian at a contact") into frequencies: the eigenvalues of
   the linearised motion generated by the quadratic part of $g_W$, i.e. the
   symplectic eigenvalues of $G$. The zero-point energy
   $\tfrac12\sum\omega_i$ per the usual harmonic formula is the natural
   candidate for the coefficient in
   $\roof_f-L_N^{\mathrm{pol}}\sim c/N$ at a nondegenerate contact. For the
   qubit example $f=y_Z^2$ at $I/2$, `bo-lift`/`bo-gap` give
   $N(\roof_f-L_N)\to1$; the contact there is a whole circle (the equator):
   $g_W$ vanishes identically along it and quadratically in the one
   transverse (height) direction, so $G$ is singular, the harmonic formula
   does not apply as stated (it would need a separate treatment of the
   flat direction), and the value $1$ is *not* explained by it. I therefore record this only as a precise open
   statement, not a claim: **at a contact where $g_W$ vanishes exactly to
   second order with $G>0$, is
   $\lim_N N\,(e(W)-\lambda_{\mathrm{low}}(G_N(W)))$ the harmonic zero-point
   sum of the symplectic eigenvalues of $G$, in the dictionary's
   coordinates?** [GUESS] This, if true, would be a roof theorem that
   genuinely needs the area form: $G$ as a mere symmetric matrix does not
   determine the frequencies — pairing it with $\Omega$ does. It is the one
   place I see where symplectic linear algebra could compute a number that
   convexity cannot. It needs a smallest-case test (a cost with an isolated
   nondegenerate contact, e.g. on a qutrit) before it deserves a node; I
   have not done that test.

## Ranked statements and the Duistermaat–Heckman verdicts

**Rank 1 — Local witnesses are useless for formation; symmetry reduces
ensembles, not witnesses** (§2). [PROVED]+[NUMERICS]. To become a node: the
proof is six lines and fits in `bo-formation` or a remark in `rf-duality`;
needs the $W=bX$ two-qubit check against `rf-flat` (done numerically here)
and a sentence on general $d_A,d_B$ (the proof is already general).
*DH verdict: no use found* — stronger, the HCIZ-with-local-field route to
lower bounds is disproved; DH only names the Schmidt density used on the
primal/smoothed side.

**Rank 2 — Orbit roofs: duality for every compact family, Fock line only
for full ray spaces; the Slater $Z$ is a Harish-Chandra determinant** (§3).
[PROVED] transfer and both breaks; [CITED] McSwiggen Eq. (1) for the
determinant; [NUMERICS] $(k,d)=(2,4)$ to $0.6$ standard errors at three
fields. To become nodes: (i) an "orbit duality" corollary node quoting
`rf-duality` Statement 2 with the Slater and product specialisations and
the warm-up counterexamples; (ii) the determinant formula stays [CITED]
unless the project wants the heat-flow or localisation proof as an input
node. *DH verdict: does real work here* — in the precise, limited sense
that localisation is one of the real proofs of a formula the smoothed
Slater roof uses, and no partial-fraction proof exists; it still computes
no zero-temperature roof, and McSwiggen's heat-flow proof shows DH is a
sufficient, not necessary, route.

**Rank 3 — Bogoliubov exactness is one-body-only, with the qubit
counterexample computed to all orders** (§4). [PROVED]+[NUMERICS] for the
qubit; general converse [GUESS]. To become a node: add the all-orders
endpoint expansion as a remark/counterexample in `bo-freebose`, plus the
analytic-continuation caveat about saddle Gaussians. *DH verdict: names a
result provable more simply* — partial fractions prove exactness
(`bo-freebose`), and the failure for $y_Z^2$ shows the theorem's class is
exactly where the elementary proof already stops.

Explicitly *not* ranked, with reasons: $p(\partial_W)Z_1$ evaluation (§5,
true but fits no field, and the closed form is numerically unstable where
cooling starts — "names a result provable more simply", indeed computed
more stably by the integral it came from); balancing (§6, strictly weaker
than the warm-up, useful only as a warning — "no use found" for roofs); the
fluctuation-frequency statement (§7.3, [GUESS], the only remaining place I
can see where the area form might compute a roof number — untested, and
the one exact case to hand is degenerate in a way that excludes the
harmonic formula).

**Overall answer to the brief.** The strongest true statements about roofs
that need the phase-space structure are, today, statements *about its
limits* (Ranks 1 and 3) plus one borrowed determinant (Rank 2). The
symplectic view's productive role in this project has been to predict the
shape of answers — polytopes, fixed-point sums, $\hbar=1/N$ — each of
which the accepted nodes then proved by Gaussian populations, partial
fractions, or interlacing. If the fluctuation statement of §7.3 survives a
smallest-case test, that assessment changes; until then, a natural,
unforced use of Duistermaat–Heckman that computes a roof has not been found
— by me, in this pass, with the Slater partition function as the closest
honest miss.

## Dictionary proposals

Do not edit `dictionary.tex`; proposed for the orchestrator if §3 becomes a
node: (i) *Orbit family*: for Hermitian $\sigma_0$ and a group $G$ of
unitaries, $\mathcal O=\{U\sigma_0U^*:U\in G\}$; (ii) *Orbit roof*:
$\roof_f^{\mathcal O}(\sigma)=\min\{\int f\,d\mu:\mu$ a law on
$\mathcal O$ with barycentre $\sigma\}$, $+\infty$ if no such law exists —
with the two examples: rank-$k$ projectors (Slater determinants, barycentre
set $\{0\le\gamma\le I,\mathrm{Tr}\gamma=k\}$) and product rays (barycentre
set the separable states); (iii) *Slater partition function*
$Z^{\mathrm{Gr}}_{k,d}(K)$ as in §3.4, the rank-$k$ analogue of $Z_1$.
No existing entry needs changing; in particular $Z_1$, $\nu$, $y_W$, $G$
(Hessian at a contact) are used as defined.
