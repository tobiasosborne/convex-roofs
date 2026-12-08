# A different take — muse-alt

*Independent draft. Sources read: `NORTHSTAR.md`, `CLAUDE.md`, `dictionary.tex`,
`plan/drafts/BRIEF.md`, `refs/README.md`, plus the local sources named where cited.
Not read: `dag.md`, `session/`, `explore/`, other drafts.*

Tags: **[PROVED]** complete argument in this file or in `plan/scratch/muse-alt/`;
**[NUMERICS]** with script, sizes, seeds, tolerances; **[CITED]** local source read,
theorem/equation number; **[GUESS]** expectation, sketch, or open question.
Notation is that of `dictionary.tex`: $V=\mathrm{supp}\,\rho$, $r=\dim V$,
$P_z=|z\rangle\langle z|$, $\nu$ the unitarily invariant probability on
$\mathbb{CP}^{r-1}$, $\mathcal M(\rho)=\{\mu:\int P\,d\mu=\rho\}$,
$\mathrm{roof}_f(\rho)=\min_{\mu\in\mathcal M(\rho)}\int f\,d\mu$,
$y_W(P)=\mathrm{Tr}(WP)$, $g_W=f-y_W$, $e(W)=\min g_W$,
$\mathcal C(W)=\{g_W=e(W)\}$, $\Gamma_N[\mu]=\int P^{\otimes N}d\mu$,
$T_N,B_N,H_N,L_N^{\rm pol},L_N^T,U_N,\eta_N,\delta_N$,
$\mathrm{EF},\mathrm{EC},M_N,L_N^S$, $\mathcal H_\ell$, $\mathrm{d}\Gamma(W)$,
$F_Q$. New symbols are only proposed in §10. ★ marks the three statements I
think are best.

## 1. The story in one page

**My formulation in two sentences. [GUESS — this is the viewpoint, not a claim]**
A convex roof is a *moment problem*: $\rho$ records only the averages of the
$r^2$ functions $P\mapsto\mathrm{Tr}(WP)$ (for one qubit: only the mean point of
a distribution on the Bloch sphere), and the roof is the cheapest mean of $f$
among all distributions with that one recorded moment; everything else follows
from asking *what a richer record of the same distribution would see*.
Bosons enter because the $k$-th richer record of $\mu$ is exactly a $k$-particle
density matrix $\int P^{\otimes k}d\mu$ — so Fock space is the ledger of all
moment records at once, not a new physical system that happens to compute the
roof.

That shift of emphasis — ledger, not machine — is the whole of my different
take, and it changes what is exact and what is approximate. **[PROVED in §3]**
Three facts are exact and need no limit: (i) measures $\leftrightarrow$
decompositions, with Schrödinger–Hughston–Jozsa–Wootters unitary freedom as a
change of orthonormal basis in $L^2(\mu)$ (§3.1); (ii) duality, the roof equals
the best "tangent plane" bound $\max_W[\mathrm{Tr}(W\rho)+e(W)]$, with every
optimal $\mu$ living on the contact set $\mathcal C(W)$ (§3.2); (iii) for a
polynomial $f$ of degree $k$, the roof depends on $\mu$ only through its
$k$-particle record $\Gamma^{(k)}=\int P^{\otimes k}d\mu$, hence through any
$N\ge k$ lift $\Gamma_N[\mu]$ (§3.3). Everything beyond that — replacing the
thin set $\{\Gamma_N[\mu]\}$ ("mixtures of condensates", i.e. $N$ bosons all in
one randomly chosen one-particle state) by *all* $N$-boson states with the same
one-particle density, reading $L^2(\mathbb{CP}^{r-1})$ *as* a Fock space,
finding an $N$-boson operator whose energy *is* the entropy of entanglement,
and identifying the bosonic $N$ with the Shannon-theoretic number of copies
$n_{\rm uses}$ in the entanglement cost — is either false at finite $N$,
true only as a limit with an error that must be carried along, or an analogy
between two different limits. §8 gives a closed-form counterexample for the
first, a dimension count for the second, a regularity obstruction for the
third, and a double-limit diagram for the fourth.

What survives, and is in my view more beautiful than the stronger slogan, is a
two-sided sandwich that can be proved with constants: bosonic ground-state
energies at fixed (slightly shifted) one-particle density trap the roof from
both sides, the gap is governed by how close an arbitrary symmetric state's
few-particle records are to those of a mixture of condensates — the quantum
de Finetti theorem, **[CITED: Lewin–Nam–Rougerie, Theorem 2.1, eq. (2.6)–(2.7)]**
— and the optimal bosonic state's own "where would a condensate test find it"
distribution (the Husimi density $p_\Gamma$) hands back an almost-feasible,
almost-optimal ensemble. The roof is then, provably, a *classical limit*
$\hbar_{\rm eff}=1/N\to0$ of bosonic problems, in the same honest sense that
geometric optics is a limit of wave optics. The entanglement of formation fits
this picture only after one admits that its cost function
$f(Z)=S(ZZ^\dagger)$ is not a polynomial, is not smooth where it matters most
(at product states), and that its natural $N$-boson operator $M_N$ is an
genuinely $N$-body "count the symmetry type" observable rather than a fixed
few-body Hamiltonian. The entanglement *cost* needs the second limit
$n_{\rm uses}\to\infty$ of $\mathrm{EF}(\rho^{\otimes n})/n$
**[CITED: Hayden–Horodecki–Terhal, Theorem 1, eq. (7)]**, and whether the two
limits can be taken together is precisely the additivity question in disguise.

The rest of this draft makes each clause precise (§2), proves what I can (§3),
and says plainly where I am guessing.

## 2. The chain of statements

Dependencies are by label. "Elementary" means: linear algebra, probability,
basic quantum mechanics, Fock space; anything else is defined where used.

**S1 ★ (Warm-up, exact; advisor (a)). [PROVED in §3.1 for finite support;
general case PROVED modulo standard facts about $L^2$ of a probability space
stated there]**
Fix $\rho$ of rank $r$ on $V$.
(a) $\mathcal M(\rho)$ is non-empty (it contains the spectral ensemble),
convex, and compact when measures that agree on all continuous functions are
identified ("weak" topology; for the qubit: distributions on the sphere
judged only by their averages of continuous observables).
(b) The map $\mu\mapsto M$, $M(A)=\int_A\rho^{-1/2}P\rho^{-1/2}\,d\mu(P)$
(inverses on $V$), is a bijection between $\mathcal M(\rho)$ and *rank-one
measurements on $V$ with outcome space $\mathbb{CP}^{r-1}$*: families
$M(A)\ge0$ with $M(\mathbb{CP}^{r-1})=I_V$ and $M$ having a density
proportional to a pure-state projector (a "POVM", defined by exactly these
two properties). Finite ensembles correspond to finite-outcome rank-one
POVMs. Under this bijection $\mu(A)=\mathrm{Tr}(\rho\,M(A))$: *an ensemble of
$\rho$ is the outcome statistics of a pure-outcome measurement that, fed the
state $\rho$, reports the pure state it found.*
(c) (Unitary freedom, all measures.) Write a "square root" of $\mu$ as the
$V$-valued function $P\mapsto \rho^{1/2}$-weighted vector $v_\mu\in
L^2(\mu;V)$ with $|v_\mu(P)\rangle$ a unit vector representing $P$ and
$\int|v_\mu\rangle\langle v_\mu|d\mu=\rho$. Then $\mu,\mu'\in\mathcal M(\rho)$
iff there is a unitary (in general only an isometry between the two
$L^2$ spaces, after embedding both in a common one) carrying one square
root to the other. For finite ensembles with $\le m$ atoms padded by zeros
this is exactly: $\sqrt{p_i}|z_i\rangle=\sum_j U_{ij}\sqrt{\lambda_j}|e_j\rangle$
for a unitary $U$ — the Schrödinger–HJW theorem (name given once, as in
`NORTHSTAR.md`). *Where the unitary goes for non-finite $\mu$:* it becomes a
unitary on the infinite-dimensional $L^2(\mu)$; there is no finite matrix,
and two measures with different supports need the common-embedding clause.
(d) (Reduction to the maximally mixed state.) $\mu\in\mathcal M(\rho)$ iff
the pushforward-like reweighting $P\mapsto P_{\rho^{-1/2}z/\|\rho^{-1/2}z\|}$
with density $\|\rho^{-1/2}z\|^{-2}/r$ lies in $\mathcal M(I_V/r)$; i.e. the
advisor's second candidate is true, and is the same statement as (b) seen
from the other side: (b) divides by $\rho$, (d) multiplies by it.
Both candidates are correct; (b) is the more natural *statement* because it
needs no choice of representatives $z$ of $P$.

**S2 (Duality and contact sets). [PROVED in §3.2]**
For continuous $f$: the minimum defining $\mathrm{roof}_f(\rho)$ is attained;
$$\mathrm{roof}_f(\rho)=\max_{W=W^\dagger\text{ on }V}\big[\mathrm{Tr}(W\rho)+e(W)\big],$$
the max is attained, and $\mu$ is optimal with optimal witness $W$ iff
$\mu$ is supported on $\mathcal C(W)$ (plus $\mu\in\mathcal M(\rho)$).
Consequently there is an optimal $\mu$ with at most $r^2$ atoms: the roof
never *needs* a truly continuous ensemble, although continuous ones may also
be optimal. (Reason: $\rho$ is determined by $r^2$ real numbers
$\mathrm{Tr}(W\rho)$, so among measures on $\mathcal C(W)$ with barycentre
$\rho$ an extreme one has $\le r^2$ atoms — Carathéodory's theorem, i.e.
"a point in a convex hull in $\mathbb R^{m}$ is a mixture of $\le m+1$
extreme points", applied with $m=r^2-1$ after fixing the trace.)
*Depends on: S1(a).*

**S3 (What $\rho$ sees of $\mu$; advisor (b), first half). [PROVED in §3.3]**
Expand functions on $\mathbb{CP}^{r-1}$ in the dictionary's harmonics
$\mathcal H_\ell$ (for the qubit: spherical harmonics of degree $\ell$ on the
Bloch sphere). The functions $y_W$ are exactly $\mathcal H_0\oplus\mathcal
H_1$ (constants plus linear functions of the Bloch vector). Hence the
constraint $\int P\,d\mu=\rho$ fixes exactly the $\mathcal H_0\oplus\mathcal
H_1$ "Fourier coefficients" $\int h\,d\mu$, $h\in\mathcal H_0\oplus\mathcal
H_1$, of $\mu$, and nothing else. Two measures in the same $\mathcal M(\rho)$
can differ arbitrarily in all higher coefficients subject only to staying
probability measures. *Depends on: definitions only.*

**S4 ★ (Functions are operators, not vectors; advisor (c)). [PROVED:
dimension count and qubit case in §3.4. GUESS: that the Toeplitz map below
is the unique unitarily natural identification in general — the naturality
argument is sketched, not written to node standard]**
Let $\mathcal P_{\le N}$ be the functions on $\mathbb{CP}^{r-1}$ that are
polynomials of degree $\le N$ in the dictionary's sense (finite sums of
harmonics $\mathcal H_\ell$, $\ell\le N$). Then
$\dim\mathcal P_{\le N}=D_N^2=\dim\mathrm{End}(\mathrm{Sym}^N V)$, and the
dictionary's Toeplitz map $T_N:\mathcal P_{\le N}\to\mathrm{End}(\mathrm{Sym}^N V)$
is the natural identification: it intertwines the two actions of the unitary
group (rotate the argument of $f$; conjugate the operator), sends $1$ to
$I$, and satisfies $\langle z;N|T_N(f)|z;N\rangle=B_Nf(P_z)$, a blurred copy
of $f$ with blur width $\sim1/\sqrt N$. Therefore:
$L^2(\mathbb{CP}^{r-1})=\overline{\bigoplus_\ell\mathcal H_\ell}$ is the
*inductive limit of the operator spaces* $\mathrm{End}(\mathrm{Sym}^N V)$,
not the bosonic Fock space $\bigoplus_N\mathrm{Sym}^N V$. The other standard
candidate — holomorphic functions on $\mathbb C^r$ square-integrable against
a Gaussian weight (the Bargmann picture, name given once) — *is* unitarily
the Fock space, but it sees only the holomorphic half of a function: a real
$f$ such as $f(P)=\mathrm{Tr}(WP)^2$ or $S(ZZ^\dagger)$ is not holomorphic
and has no Fock vector. **Roofs want Toeplitz (functions as observables),
not Bargmann (functions as states).** Any statement of the form "$L^2$ is a
Fock space" used for roofs must be repaired to "$L^2$ is an inductive limit
of observable algebras on Fock sectors". *Depends on: S3.*

**S5 (Which bosonic states come from measures; advisor (d), first half).
[PROVED in §3.5]**
$\{\Gamma_N[\mu]:\mu\text{ probability}\}$ is the convex hull of the
condensate projectors $P_z^{\otimes N}$: exactly the $N$-boson states that
are *separable* across every split of the $N$ bosons into two groups
("separable" defined as: a mixture of product states). For $N\ge2$, $r\ge2$
it is a strict, thin subset of all states on $\mathrm{Sym}^N V$: e.g. for
one qubit the Dicke state with half the bosons excited (the equal
superposition of all $\binom N{N/2}$ patterns with $N/2$ ones) is symmetric,
pure, and not a condensate mixture. Gauging "thin" by dimension: the set is
the convex hull of a $2(r-1)$-real-dimensional manifold inside a
$(D_N^2-1)$-dimensional state space. *Depends on: definitions.*

**S6 ★ (The sandwich, with an exact gap example; advisors (b),(d)).
[PROVED: ordering and exact example in §3.5. CITED: convergence input.
GUESS: sharp constants]**
For polynomial $f$ of degree $k$ with dictionary Hamiltonian $H_N$
($N\ge k$): $L_N^{\rm pol}(f;\rho)\le\mathrm{roof}_f(\rho)$, because every
$\Gamma_N[\mu]$, $\mu\in\mathcal M(\rho)$, is admissible for $L_N^{\rm pol}$
and has energy $\int f\,d\mu$. The inequality can be strict by a known
amount: for one qubit, $f(P)=y_Z(P)^2$ (square of the Bloch $z$-coordinate;
degree 2, $f\ge0$) and $\rho=I/2$,
$$\mathrm{roof}_f(\rho)=0,\qquad
L_N^{\rm pol}(f;\rho)=-\tfrac1{N-1}\ (N\text{ even}),\quad -\tfrac1N\ (N\text{ odd}),$$
attained by Dicke states (§3.5, §8.1). In particular *"the roof is the
constrained search over $N$-boson states at fixed one-particle density" is
false at every finite $N$*, even though both sides agree on condensates.
What is true: the gap closes as $N\to\infty$, because any symmetric state's
$k$-particle record is within trace distance $4kr/N$ of the record of a
mixture of condensates (its own Husimi measure)
**[CITED: Lewin–Nam–Rougerie, Theorem 2.1, eqs. (2.6)–(2.7); explicit
Husimi construction eq. (2.5), formula Theorem 2.2, eq. (2.8)]**, whence
$0\le\mathrm{roof}_f(\rho)-L_N^{\rm pol}(f;\rho)=O(kr\|K_k\|/N)$ up to the
marginal-mismatch correction that the dictionary's shifted quantity $U_N$
and factors $\eta_N,\tilde\eta_N$ are designed to absorb. The clean theorem
to aim for is the two-sided version with $L_N^T,U_N$ and explicit
$\delta_N,\eta_N$; I have not proved those bounds here. *Depends on: S3–S5.*

**S7 (Exactness verdict; advisor (b), second half). [PROVED by S6 example;
scope GUESS]** The sentence "the roof is the constrained-search functional
of a many-boson Hamiltonian at fixed one-particle density matrix" is exact
only in three degenerate senses: (i) if the search is restricted to mixtures
of condensates (then it is a restatement, no bosons needed); (ii) in the
limit $N\to\infty$ for polynomial $f$ (S6); (iii) for degree $\le1$ $f$
(trivial: roof $=\mathrm{Tr}(W\rho)$). For continuous non-polynomial $f$ one
must in addition replace $H_N$ by $T_N(f)$ and pay the Berezin blur
$\delta_N$. For which $f$ is finite-$N$ exactness with *unrestricted* $\Gamma$
nevertheless true? Conjecture: exactly when an optimal bosonic minimiser can
be chosen separable, which holds for the Fisher cost (S14) and fails
generically. Characterising this class is, I believe, the right form of the
session's "class" question (NORTHSTAR, message 6). *Depends on: S6.*

**S8 (Symplectic reading; advisor (e)). [PROVED: (a),(c) are restatements of
S1–S3. GUESS: (b) as a useful theorem]** (a) The map $P\mapsto P$ is the
conserved quantity ("moment map", name given once) of the unitary group's
action on pure states in the following elementary sense: for every Hermitian
$W$, the function $y_W$ generates, via the standard phase-space structure on
$\mathbb{CP}^{r-1}$ (for the qubit: rotations of the Bloch sphere), the
one-parameter group $P\mapsto e^{-itW}Pe^{itW}$. Fixing $\int P\,d\mu=\rho$
means fixing the mean of *all* these conserved quantities at once.
(b) What the geometry buys: existence is already S1(a); *non*-uniqueness is
generic — the set of optimal measures is a face of $\mathcal M(\rho)$, of
dimension $\ge0$, and is a single point only in special cases (e.g. when
$\mathcal C(W)$ contains exactly $r^2$ points in "general position" spanning
$\rho$). So "the optimal decomposition" is usually not a thing; "the optimal
face" is. (c) Canonical ensemble: among $\mu\in\mathcal M(\rho)$ there is a
unique one of maximal entropy relative to $\nu$ when the maximum is finite
(unique by strict concavity of entropy — elementary); it has a Gibbs density
in the $y_W$'s. This canonical $\mu$ is *not* generally optimal for the roof;
it is the $\tau\to\infty$ end of the entropic regularisation S10. I expect
the genuinely symplectic extra — a quantisation $\hbar_{\rm eff}=1/N$ with
$T_N$ as quantisation of functions — to be exactly S4 restated, not an
additional theorem. *Depends on: S1–S4.*

**S9 (PDE reading; advisor (f)). [GUESS throughout; no local source read for
the PDE claim, so nothing here is cited]** $\mathrm{roof}_f$ is the largest
convex function on density matrices lying below $f$ on pure states (this
reformulation is elementary: any such convex $g$ satisfies
$g(\rho)\le\int f\,d\mu$ for all $\mu\in\mathcal M(\rho)$ by Jensen's
inequality — "average of values $\ge$ value at average" — and the roof
itself is convex and agrees with $f$ on pure states) **[PROVED — the
reformulation only]**. In the Euclidean analogue (largest convex function
below a given one on a ball) the envelope is known to satisfy a degenerate
equation saying its graph is "ruled" (flat in at least one direction) off
the contact set. I conjecture the quantum analogue: where $\mathrm{roof}_f$
is twice differentiable at a full-rank $\rho$ not touched from below by $f$,
its Hessian (as a quadratic form on traceless Hermitian matrices) has a zero
eigenvalue; on the contact region it is forced by $f$. A useful equation on
$\mathbb{CP}^{r-1}$ itself, if any, should govern $g_W$ near $\mathcal C(W)$:
optimality says the contact points are global minima of $g_W$, so
$\nabla g_W=0$ and $\mathrm{Hess}\,g_W=G\ge0$ there (dictionary's $G$) —
conditions, not yet an equation. The right "$\tau\to0$" statement is in S10.
*Depends on: S2.*

**S10 (Entropic smoothing; advisors (f),(h) in part). [GUESS with NUMERICS
support for the obstruction]** With $\mathrm{roof}_\tau$ as in the
dictionary: $\mathrm{roof}_\tau(\rho)\to\mathrm{roof}_f(\rho)$ and the Gibbs
densities $p_\tau$ concentrate on $\mathcal C(W)$ as $\tau\to0$. If every
contact is nondegenerate ($G>0$) and $\mathcal C(W)$ is finite, Laplace's
method ("a sharply peaked exponential integral is governed by the quadratic
shape at the peak") predicts errors of order $\tau\log(1/\tau)$ and Gaussian
fluctuations of width $\sqrt\tau$ around contacts; the session's guess of a
"smooth density sharpening to the optimal ensemble" is exactly this.
**Obstruction:** for the entanglement of formation the contact set typically
contains product states, where $f(Z)=S(ZZ^\dagger)$ has a vertical tangent
($t\log t$ behaviour in the small Schmidt coefficient $t$), so $G$ does not
exist (formally $G=+\infty$ in the $t$ direction) and the Laplace picture,
including any Bogoliubov/harmonic frequency $\omega(s)$ built on it, needs a
separate boundary analysis. Polynomial approximation of $h_2$ degrades
accordingly (§3.6 numerics). *Depends on: S2, S8(c).*

**S11 (Formation: symmetry reduction). [PROVED: invariance claims. GUESS:
the "why two qubits close" explanation]** Now $V\subseteq A\otimes B$,
$f(Z)=S(ZZ^\dagger)$. $f$ depends only on the Schmidt coefficients of $Z$
(the singular values; for two qubits, on the single number $t$ of the
dictionary's two-qubit model), hence is invariant under independent unitaries
on $A$ and $B$. Therefore $\mathrm{EF}$ is an $A$–$B$-local-unitary invariant
roof, and in S2 one may average any witness over the local unitary group
without decreasing its dual value *for $\rho$ invariant under the same
group* (e.g. the dictionary's $\rho_s$). For general $\rho$ no such reduction
is available — a point the bosonic picture, which uses the full unitary group
of $A\otimes B$, tends to hide. Why two qubits have a closed form (Wootters;
I have not re-read the local copy line by line, so this is my reconstruction,
tagged accordingly): the space of two-qubit pure states modulo local
unitaries is one-dimensional (the interval $t\in[0,\tfrac12]$), so the
hard part of the roof collapses to taking the convex envelope of a function
of one variable, $h_2$ composed with the concurrence — a calculus exercise
once the reduction is justified. The quantum Fisher information closes for a
different-looking but, I claim in S14, related reason: its cost is degree 2
*with a sign structure that makes the two-particle record sufficient*.
*Depends on: S2.*

**S12 (Is entropy an energy per boson?; advisor (g), first half). [GUESS —
precise form proposed, not proved; one CITED input]** There is no fixed
$k$-body operator $K_k$ with $\langle Z;N|H_N|Z;N\rangle=S(ZZ^\dagger)$ for
all $Z$, because the left side is a polynomial in $Z$ and the right side is
not (it is not even differentiable at product states) **[PROVED — this
negative clause, by regularity]**. What exists is the dictionary's Schur
operator $M_N=C_N/N$, which reads the symmetry type $\lambda\vdash N$ of the
$A$-side bosons (the "shape of the arrangement" under permuting the $N$
copies; $\log_2 f^\lambda$ counts its $\log$-dimension). On a condensate
$|Z;N\rangle$ the symmetry type concentrates on shapes $\lambda/N$ close to
the Schmidt spectrum of $Z$ — this is the representation-theoretic law of
large numbers behind universal entanglement concentration, whose key
structural lemma (each Schur sector of $\phi^{\otimes n}$ carries a maximally
entangled state of the sector dimension) I located in the local copy of
Matsumoto–Hayashi as Lemma 1, §III.A **[CITED for that lemma only; the
concentration rate I need is not extracted from it here]**. Conjectured
precise form: $\langle Z;N|M_N|Z;N\rangle\to S(ZZ^\dagger)$ with error
$O(\log N/N)$ uniform for $Z$ with spectrum bounded away from $0$, and
non-uniform (slower, spectrum-dependent) near product states — the same
boundary as in S10. If true, $\mathrm{EF}(\rho)=\lim_N L_N^S(\rho)$ would
follow by the S6 sandwich *provided* the de Finetti step can be done with an
$N$-body (not $k$-body) observable, which is the real gap: de Finetti
controls fixed-$k$ records, $M_N$ reads all $N$ particles at once.
*Depends on: S4–S6.*

**S13 (Cost is a second limit; advisor (g), second half). [CITED + GUESS]**
$\mathrm{EC}(\rho)=\lim_{n\to\infty}\mathrm{EF}(\rho^{\otimes n})/n$ where
$n=n_{\rm uses}$ counts copies of the *bipartite* state
**[CITED: Hayden–Horodecki–Terhal, Theorem 1, eq. (7), with $E_f$ defined in
eq. (8) there]**. This $n$ is not the bosonic $N$: $\mathrm{EF}(\rho^{\otimes n})$
is a roof over pure states of $A^{\otimes n}\otimes B^{\otimes n}$ (dimension
$(d_Ad_B)^n$), while $\mathrm{Sym}^N(A\otimes B)$ has dimension polynomial in
$N$. The bosonic limit and the cost limit are different corners of a
two-parameter diagram (§4), and identifying them is legitimate only if
$\mathrm{EF}$ is additive on the states in question. Failure of additivity
(which I record here as **[GUESS that the project will confirm from a local
source — I did not read a proof of non-additivity locally, and will not
assert it as cited]**) would mean, in ledger language: the cheapest
$n$-copy ensemble uses pure states entangled *across copies*, whose
single-copy records do not determine their cost — exactly the information a
condensate mixture cannot hold. A bosonic "explanation" of $\mathrm{EC}$
must therefore contain an explicit symmetrisation step with a cost estimate,
or else prove additivity for the family at hand (as the dictionary records
for $\rho_s$ via `in-ecost`; I have not verified that node). *Depends on:
S11, S12.*

**S14 (Why Fisher closes; advisor (h)). [CITED identity; GUESS unification]**
For Hermitian $A$, $f(P)=4\,\mathrm{Var}_P(A)=4\mathrm{Tr}(PA^2)-4y_A(P)^2$ is
degree 2, and the non-linear part is *minus a square*. Hence for any $\mu$,
$\int f\,d\mu=4\mathrm{Tr}(\rho A^2)-4\int y_A^2\,d\mu$ with $\rho$ fixed:
the roof *maximises* a convex quadratic functional of the one-dimensional
pushforward of $\mu$ by $y_A$. Yu's theorem
$\min_\mu\int\mathrm{Var}\,d\mu=F_Q/4$ with an explicit optimal ensemble
**[CITED: Yu, eq. (4), construction eq. (8); cf. Tóth–Petz cited there]**
says this extremal problem is solved by diagonalising one auxiliary
observable — i.e. the two-particle record already contains an optimal
separable representative, so the S6 gap vanishes for algebraic reasons
(the S6 counterexample $+y_Z^2$ has the opposite sign and does have a gap).
**Conjectured common reason with Wootters (S11):** a roof has a closed form
when (i) $f$ factors through a low-dimensional record (Schmidt interval;
$y_A$-pushforward) and (ii) the induced finite-dimensional moment problem's
extreme points are attainable by genuine ensembles. Making (ii) a theorem
is the "class" question I would actually pose. *Depends on: S3, S6, S7.*

## 3. Real mathematics on the hard steps

### 3.1 Proof of S1 (finite case in full; general case stated honestly)

Work on $V$, $\dim V=r$, $\rho>0$ on $V$ with eigen-decomposition
$\rho=\sum_{j=1}^r\lambda_j|e_j\rangle\langle e_j|$, $\lambda_j>0$.
*Finite ensembles.* Let $\rho=\sum_{i=1}^m p_iP_{z_i}$, $p_i>0$,
$\sum p_i=1$. Define vectors $|a_i\rangle=\sqrt{p_i}\,\rho^{-1/2}|z_i\rangle$.
Then $\sum_i|a_i\rangle\langle a_i|
=\rho^{-1/2}(\sum_ip_iP_{z_i})\rho^{-1/2}=I_V$, so
$M_i=|a_i\rangle\langle a_i|$ is a rank-one POVM (positive operators summing
to $I$); conversely any rank-one POVM $\{M_i\}$ on $V$ gives, with
$p_i=\mathrm{Tr}(\rho M_i)$ and $P_{z_i}\propto\rho^{1/2}M_i\rho^{1/2}$
(well-defined when $p_i>0$; discard $p_i=0$ outcomes), an ensemble of $\rho$,
and the two constructions invert each other by direct substitution. This is
S1(b) for finite $\mu$, and S1(d) is the same computation read backwards
(the POVM $\{M_i\}$ *is* an ensemble of $I/r$ after renormalising by $r$).
For unitary freedom: the $m\times r$ matrix with rows
$\sqrt{p_i}\langle z_i|$ and the $r\times r$ matrix with rows
$\sqrt{\lambda_j}\langle e_j|$ have the same Gram product ($\rho$ in the
$e$-basis), hence differ by left multiplication by an isometry
$U:\mathbb C^r\to\mathbb C^m$ (standard: two factorisations of one positive
matrix differ by an isometry between their row spaces — proved by defining
$U$ on the span and extending). Padding the smaller with zero rows makes $U$
unitary. Any two finite ensembles are thus related through the spectral one.
$\square$ **[PROVED]**

*General $\mu$.* The same formulas with sums replaced by integrals give
S1(b): $M(A)=\int_A\rho^{-1/2}P\rho^{-1/2}d\mu$ is an operator-valued measure
with $M(\mathbb{CP}^{r-1})=I_V$; conversely a POVM with rank-one density,
$M(A)=\int_A P\,dm(P)$ for a positive scalar measure $m$ (such a density
exists because $P\mapsto P$ is continuous and we *define* "rank-one POVM on
$\mathbb{CP}^{r-1}$" by this form), gives $\mu=\mathrm{Tr}(\rho\,M(\cdot))$,
i.e. $d\mu=\mathrm{Tr}(\rho P)dm$, and $\int P\,d\mu
=\rho^{1/2}[\int\rho^{-1/2}P\rho^{-1/2}d\mu]\rho^{1/2}=\rho$.
The $L^2$ formulation of unitary freedom is the factorisation argument above
with $\mathbb C^m$ replaced by $L^2(\mu)$: $\rho$ as an operator equals
$X^*X$ where $X:V\to L^2(\mu)$, $(Xv)(P)=\langle z_P|v\rangle$ for a measurable
choice of representatives $z_P$ (a choice exists locally; phases cancel in
$X^*X$). Two such factorisations differ by a partial isometry between the
$L^2$ spaces. I have written the finite case completely; the measurable-choice
and null-set details of the general case are standard but are *not* written
out here, so S1(c)-general should enter the DAG as "proof sketched, details
owed", not as proved. **[PROVED finite; GUESS-grade sketch for the last
measure-theoretic details]** Compactness in S1(a): probability measures on a
compact space form a compact set in the weak topology (Prokhorov's theorem;
name given once — for the sphere this can be seen directly: averages of a
countable dense set of continuous functions determine $\mu$, and each average
lies in a compact interval, so a diagonal subsequence converges). The
barycentre map $\mu\mapsto\int P\,d\mu$ is continuous in this topology
(each matrix entry is the average of a continuous function), so
$\mathcal M(\rho)$, a closed subset, is compact; convexity is immediate.
Attainment in S2 follows since $\mu\mapsto\int f\,d\mu$ is likewise
continuous. **[PROVED modulo the diagonal argument just given]**

### 3.2 Proof of S2 (duality)

Weak duality is one line: for any $W$ and $\mu\in\mathcal M(\rho)$,
$\int f\,d\mu=\mathrm{Tr}(W\rho)+\int g_W\,d\mu\ge\mathrm{Tr}(W\rho)+e(W)$.
For equality, use finite ensembles first. The set
$K=\{( \int P\,d\mu,\int f\,d\mu):\mu\text{ probability}\}$ is the convex hull
of the compact curve $P\mapsto(P,f(P))$ in $({\rm Herm}_r)\times\mathbb R$;
it is compact convex (convex hull of a compact set in finite dimensions is
compact when the set is compact — again Carathéodory bounds the number of
terms, giving closedness). The point $(\rho,\mathrm{roof}_f(\rho))$ lies on
the lower boundary of $K$: there is a supporting hyperplane there (a linear
functional bounded below by its value at a boundary point — the finite-dimensional
separating-hyperplane theorem, used here as the one non-elementary input;
for the qubit it is the picture of a tangent plane under a convex body in
$\mathbb R^4$). Such a functional has the form
$(\sigma,t)\mapsto t-\mathrm{Tr}(W\sigma)$ after ruling out vertical planes
(a vertical plane would separate $\rho$ from other barycentres arbitrarily
close to it, impossible since $\rho$ is a convex combination of points of
$\mathbb{CP}^{r-1}$ spanning ${\rm Herm}_r$ when $\rho$ is full-rank on $V$;
rank-deficient $\rho$ is handled by restricting to $V$ throughout, as the
dictionary does). Hence $f(P)-\mathrm{Tr}(WP)\ge\mathrm{roof}_f(\rho)-
\mathrm{Tr}(W\rho)$ for all $P$, i.e. $e(W)=\mathrm{roof}_f(\rho)-
\mathrm{Tr}(W\rho)$, proving equality and attainment of the dual. If $\mu,W$
are both optimal, $\int(g_W-e(W))d\mu=0$ with non-negative integrand, so
$\mu$ is supported on $\mathcal C(W)$; conversely any $\mu\in\mathcal M(\rho)$
supported there is optimal. The atom bound: measures on $\mathcal C(W)$ with
barycentre $\rho$ form a convex set cut out by $r^2$ real affine conditions
($r^2-1$ after the trace); an extreme point is supported on $\le r^2$ atoms
(Carathéodory applied in $\mathbb R^{r^2-1}$ to the points $P\in\mathcal C(W)$
seen as vectors). $\square$ **[PROVED, with the separating-hyperplane theorem
in $\mathbb R^{r^2+1}$ as the named input]**
*Remark.* This is the linear-programming duality also found in the local
literature on roofs as semi-infinite programmes; I have deliberately *not*
cited Carrijo–Cardoso–Avelar here because, although `refs/README.md` locates
the duality there (its eqs. (1)–(3)), I did not re-read that paper for this
draft. The argument above is self-contained and is the one to review.

### 3.3 Proof of S3 and the polynomial clause of §1(iii)

$\{y_W:W=W^\dagger\}$ is the space of functions $P\mapsto\mathrm{Tr}(WP)$;
writing $W$ in an orthonormal basis of Hermitian matrices shows these are
exactly the bihomogeneous polynomials of bidegree $(1,1)$ restricted to pure
states, which split as constants ($\mathcal H_0$, from $W\propto I$) plus
traceless part ($\mathcal H_1$, by the dictionary's definition of harmonics
as the traceless part). Since $\int P\,d\mu$ is determined by, and determines,
the numbers $\int y_W\,d\mu$ for all $W$ (take $\mathrm{Tr}(W\,\cdot\,)$ of
both sides; a matrix is determined by these traces), S3 follows. If $f$ has
degree $k$, $f(P)=\mathrm{Tr}(K_kP^{\otimes k})$, then
$\int f\,d\mu=\mathrm{Tr}(K_k\Gamma^{(k)})$ with
$\Gamma^{(k)}=\int P^{\otimes k}d\mu$, and for the dictionary's $H_N$,
$\langle z;N|H_N|z;N\rangle=f(z)$ hence
$\mathrm{Tr}(H_N\Gamma_N[\mu])=\int f\,d\mu$ by linearity. $\square$
**[PROVED]**

### 3.4 Proof of the dimension part of S4; the qubit in full

General $r$: $\dim\mathrm{Sym}^N V=D_N=\binom{N+r-1}{r-1}$ (count monomials).
A bidegree-$(\ell,\ell)$ polynomial is a matrix indexed by monomials of
degree $\ell$ in $z$ and in $\bar z$: dimension $D_\ell^2$. Multiplying by
$\|z\|^2$ (which is $1$ on pure states) embeds bidegree $(\ell-1,\ell-1)$ in
$(\ell,\ell)$; $\mathcal H_\ell$ is by definition the traceless complement,
so $\dim\mathcal H_\ell=D_\ell^2-D_{\ell-1}^2$ and
$\sum_{\ell=0}^N\dim\mathcal H_\ell=D_N^2$ by telescoping. Hence a linear
identification $\mathcal P_{\le N}\cong\mathrm{End}(\mathrm{Sym}^NV)$ exists
on dimension grounds alone; that $T_N$ is one, and the natural one, follows
because $T_N$ intertwines the unitary actions ($T_N$ is defined by an
invariant integral) and each $\mathcal H_\ell$, $\ell\le N$, occurs in
$\mathrm{End}(\mathrm{Sym}^NV)$ exactly once (multiplicity-freeness: for the
qubit this is the familiar $ (N+1)^{\otimes2}=1\oplus3\oplus\cdots\oplus(2N+1)$
of angular-momentum addition; in general it is the one representation-theoretic
input I am *not* proving from scratch here — flagged **[GUESS-grade: standard,
owed a node or a local citation]**). Schur's lemma ("an intertwining map
between two copies of the same irreducible action is a scalar on each") then
forces $T_N|_{\mathcal H_\ell}=t_{N,\ell}\times$(the unique identification)
with $t_{N,\ell}\ne0$ checkable on one test function per $\ell$. Qubit in
full: $r=2$, $D_N=N+1$, $\dim\mathcal H_\ell=2\ell+1$,
$\sum_{0}^{N}(2\ell+1)=(N+1)^2$ ✓; e.g. $N=1$: functions $\{1,x,y,z\}$ on the
Bloch sphere $\leftrightarrow$ $2\times2$ Hermitian matrices via
$f=a+\mathbf b\cdot\mathbf n\mapsto aI+\mathbf b\cdot\boldsymbol\sigma$ —
the Bloch representation itself. The Bargmann contrast is already visible
here: holomorphic polynomials in $(z_1,z_2)$ of degree $N$ have dimension
$N+1=D_N$ (vectors), while real functions of degree $\le N$ have dimension
$(N+1)^2$ (operators). Any attempted "Fock vector for $f$" must choose
$N+1$ of the $(N+1)^2$ numbers and discard the rest. $\square$ (modulo the
flagged input) **[PROVED except as flagged]**

### 3.5 Proof of S5, S6 ordering, and the exact gap

S5: $\Gamma_N[\mu]$ is by definition a mixture (integral) of the product
states $P^{\otimes N}$, hence separable across every bipartition and in the
closed convex hull of condensates; compactness (§3.1) upgrades "closed" to
equality with the hull as usually stated with integrals allowed. Strictness:
the Dicke state below is a pure symmetric state that is not a product state
(its one-particle marginal is mixed, $I/2$, whereas a pure product state has
pure marginals), so it is not in the hull except as a trivial one-point
mixture, which it is not. **[PROVED]**
S6 ordering is §3.3 plus feasibility of lifts. Exact gap: one qubit,
$Z=\mathrm{diag}(1,-1)$, $f=y_Z^2$. (i) Roof: $f\ge0$ and the ensemble
$\tfrac12\delta_{|+\rangle}+\tfrac12\delta_{|-\rangle}$ (equatorial antipodes)
has barycentre $I/2$ and cost $0$, so $\mathrm{roof}_f(I/2)=0$.
(ii) Bosonic value: with $K_2=Z\otimes Z$ on $\mathrm{Sym}^2$,
$\mathrm{Tr}(H_N\Gamma)=\langle Z_1Z_2\rangle_\Gamma$ (average over pairs;
all pairs equal by symmetry). Let $S=\sum_{i=1}^N Z_i=\mathrm{d}\Gamma(Z)$.
Then $S^2=N\,I+\sum_{i\ne j}Z_iZ_j$, so for any symmetric $\Gamma$,
$\langle S^2\rangle=N+N(N-1)\langle Z_1Z_2\rangle$.
The constraint $\Gamma^{(1)}=I/2$ gives $\langle Z_1\rangle=0$ but does not
fix $\langle S^2\rangle\ge0$, with equality iff $\Gamma$ is supported on the
$S=0$ eigenspace. Hence $\langle Z_1Z_2\rangle\ge-1/(N-1)$, with equality
iff $N$ is even and $S\Gamma=0$ (e.g. the Dicke state with $N/2$ excitations,
whose marginals are $I/2$ by symmetry). For $N$ odd, $S$ has odd eigenvalues
only, so $\langle S^2\rangle\ge1$ and $\langle Z_1Z_2\rangle\ge-1/N$, attained
by the equal mixture of the Dicke states with $(N\pm1)/2$ excitations (each
has $\langle S^2\rangle=1$; the mixture has $\Gamma^{(1)}=I/2$ since the two
one-particle means $\pm1/N$ cancel). Thus $L_N^{\rm pol}=-1/(N-1)$ ($N$ even),
$-1/N$ ($N$ odd), while the roof is $0$: a strict gap $\approx1/N$ at every
finite $N$, closing only in the limit. $\square$ **[PROVED]**
*Numerical check of the Dicke correlations (even $N$ exact; my first odd-$N$
guess was wrong and the script caught it):*
**[NUMERICS: `plan/scratch/muse-alt/exp_dicke_gap.py`, command
`bin/light -- .venv/bin/python plan/scratch/muse-alt/exp_dicke_gap.py`,
$N=2,\dots,8$, exact combinatorics in float64, no sampling; output:
$\langle Z_1Z_2\rangle=-1,-1/3,-1/5,-1/7$ for $N=2,4,6,8$ matching
$-1/(N-1)$ to $\le5.6\times10^{-17}$, and odd-$N$ single-Dicke values
deviating exactly as the corrected analysis predicts.]**
*Moral.* The gap is an entanglement (here: fixed-total-magnetisation)
effect invisible to one-particle records. It is the simplest possible
instance of the general de Finetti error $O(1/N)$
**[CITED: Lewin–Nam–Rougerie Thm. 2.1]** — and it shows that error is
*sharp in order*: no finite-$N$ exactness, and no $o(1/N)$ rate in general,
can be hoped for. **[PROVED sharpness in this example]**

### 3.6 Numerics: polynomial approximation of the entropy (supports S10, S12)

**[NUMERICS: `plan/scratch/muse-alt/exp_entropy_approx.py`, command
`bin/light -- .venv/bin/python plan/scratch/muse-alt/exp_entropy_approx.py`;
least-squares Chebyshev fits of $h_2(t)$ on a 20 001-point grid of $[0,1]$,
float64, deterministic (no seed); sup-errors on the same grid:
degree $2,4,8,16,32,64,128\to0.120,0.048,0.0160,0.00468,0.00125,0.00030,
0.00005$ bits — algebraic decay ($\approx$ degree$^{-2}$ over this range),
versus the analytic comparison $\sin^2(\pi t/2)$ reaching $5\times10^{-15}$
already at degree 16.]** Least-squares on a grid overestimates the true
best-uniform error, so these numbers are upper bounds on the optimal rate,
not the rate itself **[GUESS that the optimal rate has the same algebraic
character — plausible from the $t\log t$ endpoint singularity, not proved
here]**. Either way, "approximate entropy by a fixed-degree polynomial and
use $H_N$" needs degree $\sim\varepsilon^{-1/2}$ for accuracy $\varepsilon$
in this experiment, after which S6 needs $N\gg k r$: the two errors compound.
This is why S12 insists on the genuinely $N$-body $M_N$ instead.

## 4. Entanglement of formation and cost in this view

Ledger summary. $\mathrm{EF}$ is a roof (S11) whose cost factors through the
Schmidt spectrum; $\mathrm{EC}$ is its regularisation **[CITED: Hayden et
al., Thm. 1]**. The bosonic side offers *two different* asymptotic machines,
and my main caution is not to merge them:

```
  ensembles of rho^{⊗n}  --n→∞, per-copy cost-->  EC(rho)
        |                                              ^
  restrict to symmetric/condensate-like ensembles?     | equal iff additive
        v                                              |
  Gamma_N[mu], mu in M(rho)  --N→∞, de Finetti-->  EF(rho) (single copy)
```

**[GUESS — diagram as a claim about where proofs are owed]** The bottom arrow
is S6/S12 (bosonic $N$, one bipartite copy, orbital $A\otimes B$). The top
arrow is Shannon theory ($n_{\rm uses}$ copies, LOCC protocols). The left,
vertical arrow — "symmetrising an $n$-copy ensemble loses nothing per copy"
— is *equivalent in spirit to additivity* and is exactly what cannot be
assumed. A complete bosonic account of $\mathrm{EC}$ must either prove the
vertical arrow for the family in question (true for the dictionary's
$\rho_s$ family by the cited `in-ecost` route, unverified by me) or quantify
its failure. What becomes of LOCC in second-quantised language (the session's
dictionary thread)? In ledger terms LOCC never acts on the bosonic $N$ at all:
it acts on the top row. The only honest translation I see: an LOCC monotone
is a roof whose *dual witnesses can be chosen with a locality property*
(e.g. $W$ a sum of local terms plus terms vanishing on all product states),
so that the lower bound $\mathrm{Tr}(W\rho)+e(W)$ is itself LOCC-monotone.
Whether optimal witnesses for $\mathrm{EF}$ can always be chosen so is
**[GUESS: open, and in general probably false — the optimal $W$ in §3.2 is a
generic Hermitian on $A\otimes B$]**. Fluctuations around the minimum
(dictionary thread): on the bottom row they are the $\sqrt\tau$ (entropic)
or $1/\sqrt N$ (finite-$N$) fluctuations of $\Gamma_N$ around its Husimi
measure; on the top row they are second-order Shannon corrections. Identifying
the two fluctuation theories is the same vertical-arrow problem at order
$1/\sqrt n$. **[GUESS]**

Within the bottom row, the two-qubit family $\rho_s$ is the right laboratory
precisely because everything is one-dimensional ($t_*$, $F(s)=h_2(t_*)$,
$g(t,\phi)$, $a=g_{tt}$, $d=g_{\phi\phi}$, $\omega(s)$ in the dictionary):
there the contact set is two points $\phi=0,\pi$ at $t=t_*$, $G$ is a $2\times2$
matrix, and a harmonic (Bogoliubov-type) expansion around it is at least
well-posed — *except* as $s\to0$ or at parameter values where $t_*\to0$ and
the S10 boundary singularity returns. **[GUESS: the expansion is uniform only
on compact subintervals of $s\in(0,1)$; endpoints need boundary layers]**

## 5. Bridges

**B1 (Measures $\leftrightarrow$ bosons, quantitative). [CITED + PROVED here]**
For every state $\Gamma$ on $\mathrm{Sym}^NV$ let $p_\Gamma\,\nu$ be its
Husimi measure (dictionary). Then the $k$-particle record of
$\Gamma_N[p_\Gamma\nu]$ differs from $\Gamma^{(k)}$ by at most $4kr/N$ in
the norm of Lewin–Nam–Rougerie **[CITED: Thm. 2.1, eq. (2.7), construction
eq. (2.5)]**, and conversely $\Gamma_N[\mu]^{(1)}=\int P\,d\mu$ exactly
**[PROVED, §3.3]**. So: *round-tripping* $\mu\to\Gamma_N[\mu]\to$ Husimi
measure returns a blurred $\mu$ ($B_N$-blur, width $1/\sqrt N$), and
$\Gamma\to$ Husimi $\to\Gamma_N$ returns a separable state with almost the
same few-particle records but a *shifted* one-particle record — whence the
dictionary's $\gamma_N$ and $\eta_N$. This bridge, with constants, is the
load-bearing one for S6.

**B2 (Duality $\leftrightarrow$ bosons: witnesses are one-body terms).
[PROVED algebraically; GUESS as physics]** For any witness $W$ and any
$\Gamma$ with $\Gamma^{(1)}=\rho$,
$\mathrm{Tr}(T_N(f)\Gamma)=\mathrm{Tr}(W\rho)+\tfrac1N\mathrm{Tr}(\mathrm{d}\Gamma(\cdot)\Gamma)$
in the precise form: $T_N(y_W)$ is affine in $\mathrm{d}\Gamma(W)/N$ (exactly:
$y_W\in\mathcal H_0\oplus\mathcal H_1$ quantises to
$\alpha_N I+\beta_N\mathrm{d}\Gamma(W)/N$ for scalars $\alpha_N,\beta_N$ fixed
by $t_{N,0},t_{N,1}$ of §3.4 — the "shift" behind $\gamma_N$ again)
**[GUESS on the displayed affine form until $t_{N,\ell}$ are computed in a
node; the $\ell\le1$ restriction itself is PROVED by S3–S4]**. Consequently
minimising $\mathrm{Tr}(T_N(f)\Gamma)$ over $\Gamma$ with fixed
$\Gamma^{(1)}$ is the *unconstrained* ground-state problem for
$T_N(g_W)$ plus the constant $\mathrm{Tr}(W\rho)$: a witness is exactly a
chemical-potential-like one-body field ("field" in the dictionary's own
double sense), and roof duality is the statement that the constrained search
equals the best field-adjusted ground-state energy *after* the $N\to\infty$
gap of S6 is closed. Fluctuations of the bosonic ground state around its
Husimi measure are then governed by $G$ at the contacts — the point where
Bogoliubov theory would enter, and where S10's singularity bites.

**B3 (Symplectic $\leftrightarrow$ analysis via $\tau$). [GUESS]** The Gibbs
measures $p_\tau\nu\in\mathcal M(\rho)$ of S8/S10 are the classical
($\hbar_{\rm eff}=0$) analogues of thermal bosonic states
$\propto e^{-T_N(g_W)/T}$ at temperature $T$: both are "exponentially tilt the
uniform distribution until the moment constraint $\int P=\rho$ holds". The
bridge theorem to prove: Husimi measures of those thermal states converge to
$p_\tau\nu$ when $N\to\infty$ with $T=\tau$ held fixed, *before* $\tau\to0$.
Taking $\tau\to0$ first versus $N\to\infty$ first gives the Laplace
($\sqrt\tau$) versus quantum ($1/\sqrt N$) fluctuation regimes; the double
scaling $\tau N\sim$ const is where the two meet and, I guess, where the
session's hoped-for "diffusion that sharpens" algorithm actually lives.

**B4 (Schur $\leftrightarrow$ harmonics: two different symmetry groups).
[PROVED as a distinction; GUESS as a programme]** Harmonics $\mathcal H_\ell$
diagonalise the action of the *full* unitary group of $V=A\otimes B$;
Schur sectors $\lambda$ diagonalise permutations of copies together with the
*local* groups $U_A,U_B$. $M_N$ is diagonal in the second decomposition and
dense in the first. Precise bridge statement to aim for: for $f$ depending
only on the Schmidt spectrum (S11), the Toeplitz quantisation $T_N(f)$ and
the Schur operator built from the same spectral function have the same
condensate expectations up to $O(\log N/N)$, but different ground states at
fixed $\Gamma^{(1)}$; the entanglement of formation wants the Schur one
because its cost is local-unitary invariant, while generic roofs want
Toeplitz. Confusing the two $U$-groups is, in my reading, the most likely
source of a plausible-but-wrong identification in this area.

## 6. Algorithms

**A1. Certified sandwich by bosonic relaxation (main proposal). [GUESS as an
algorithm with the stated guarantees; components PROVED/CITED above]**
Lower bound: minimise $\mathrm{Tr}(H_N\Gamma)$ (polynomial $f$) over
$\Gamma^{(1)}=\rho$ — a semidefinite programme ("optimise a linear function
over positive matrices with linear constraints", solvable by standard
software) in dimension $D_N$; any feasible dual SDP solution certifies the
lower bound numerically, and exact-arithmetic verification (dictionary's
"certified interval") is a further, separate step I do not claim. Upper
bound: take the optimiser's Husimi measure, discretise it to $\le r^2$ atoms
while restoring barycentre exactly $\rho$ (possible by S2's Carathéodory
argument applied to the discretisation error — the restoration step needs a
lemma on moving mass by $O(\eta_N)$ at cost $O(\mathrm{Lip}(f)\,\eta_N)$;
**[GUESS: lemma true with constant depending on $\lambda_{\min}^{-1}$,
not proved here]**), evaluate $\int f\,d\mu$ exactly. Gap forecast:
$O(kr\|K_k\|/N)+\delta_N$ by B1. Cost: $D_N\sim N^{r-1}$, so this is a
low-$r$, moderate-accuracy method; it cannot beat the worst-case hardness
expected for general roofs (§9.1), and should not be sold as doing so.
Relation to prior art: relaxing separability of symmetric extensions to a
PPT condition to get SDP lower bounds on roofs is already in the literature
**[CITED: Tóth–Moroder–Gühne — I verified in the local copy that symmetric
fully separable $N$-copy states with fixed one-copy marginal give the exact
polynomial roof value, their displayed programme around eq. (10) as located
by `refs/README.md`, and that PPT symmetric extensions are used for lower
bounds]**. What would be new here is not the SDP but the *two-sided*
certificate with de Finetti constants and the Husimi rounding. (I flag that
my reading of that paper was targeted grepping plus the README location aid,
not a full read; a novelty node must redo it properly.)

**A2. Cutting planes on the dual (S2). [GUESS]** Maximise
$\mathrm{Tr}(W\rho)+e(W)$ over $W$: each evaluation of $e(W)$ is a global
minimisation of $g_W$ on $\mathbb{CP}^{r-1}$ (easy for low degree/$r$, hard
in general), and each minimiser adds one linear constraint. This is the
semi-infinite-programming view; its convergence is finite-dimensional convex
analysis once a $g_W$-oracle is assumed. The oracle is the whole difficulty.

**A3. Entropic flow (S10). [GUESS]** Follow $p_\tau$ from large $\tau$ down,
tracking $W_\tau$ by Newton's method on the $r^2$ moment equations
$\int P p_\tau d\nu=\rho$; output the S2-discretisation of the small-$\tau$
measure. What could be proved: local convergence while contacts stay
nondegenerate; what will break it: S10's boundary contacts and bifurcations
where $\mathcal C(W_\tau)$ changes topology. I would *not* start here,
despite its physical appeal, because its failure modes are silent (a density
can look converged while missing a contact).

## 7. What is already known (for the ★ statements)

- **S1.** The finite-ensemble unitary freedom is Schrödinger's / HJW's
theorem (named in `NORTHSTAR.md`); I did not fetch a primary source for this
draft and prove the finite case myself in §3.1 instead of citing it. Closest
prior *form*: the POVM bijection is, to my knowledge, folklore in quantum
information (every ensemble arises from a rank-one measurement on a
purification). Difference claimed here: none mathematically — only that (b)
is the cleanest statement for arbitrary measures and should be *the* warm-up
node. **[GUESS on folklore status; the proof stands alone either way]**
- **S4.** Toeplitz quantisation of $\mathbb{CP}^{r-1}$ and the Berezin
transform are classical (Berezin; the local index names Aschieri's thesis
eq. (2.58)/Prop. 11 for the multiplier formula — **I did not read that thesis
for this draft, so this is a pointer for the node worker, not a CITED
claim**). Difference: the *negative* clause — that Bargmann/Fock-vectors are
the wrong category for roofs — is the part I have not seen stated as a
warning; it follows from the dimension count in §3.4 regardless of priority.
- **S6.** The convergence input is exactly quantitative de Finetti
**[CITED: Lewin–Nam–Rougerie, Thm. 2.1–2.2]**, and the exact-separable
formulation of polynomial roofs via symmetric extensions is
**[CITED: Tóth–Moroder–Gühne, as flagged in A1]**. Difference claimed: the
explicit $1/(N-1)$ gap example with matching lower bound (§3.5), showing
finite-$N$ exactness fails and the $1/N$ rate is best possible in general.
I do not know whether this exact example is already in the literature;
treat novelty as **[GUESS]** until checked.

## 8. Where I expect the thesis to be weaker than hoped

**W1. Finite-$N$ bosonic exactness is false. [PROVED]** §3.5: a degree-2,
non-negative $f$ on one qubit with roof $0$ and bosonic constrained minimum
$-1/(N-1)$ at every even $N$. *Propagation:* every downstream statement of
the form "compute the roof as a ground-state energy" inherits an
$\Omega(1/N)$ one-sided error; error terms like the dictionary's $\eta_N$
are not decoration but the theorem. Any numerical match at fixed $N$ to
better than $1/N$ in similar examples would indicate a bug or an extra
separability constraint smuggled in.

**W2. "$L^2(\mathbb{CP})$ is a Fock space" is the wrong category. [PROVED by
counting, §3.4]** Functions of degree $\le N$ form a $D_N^2$-dimensional
*operator* space; Fock vectors at level $N$ form a $D_N$-dimensional space.
The holomorphic (Bargmann) identification that does produce Fock space
discards the anti-holomorphic information that real costs are made of.
*Propagation:* phrases like "the field operator of $f$" must be pinned to
$T_N(f)$ sector-by-sector; there is no single Fock-space operator whose
$N$-dependence is automatic, and second-quantised formulas with
$a,a^\dagger$ will carry explicit $N$-dependent coefficients ($t_{N,\ell}$,
$\gamma_N$-shifts). Expect the "dictionary to quantum fields" to be a
*sequence* of dictionaries with a limit, not one dictionary.

**W3. The entropy of entanglement is singular exactly where it is
interesting. [PROVED regularity fact; NUMERICS §3.6; consequences GUESS]**
$f(Z)=S(ZZ^\dagger)$ behaves like $t\log_2(1/t)$ in a small Schmidt weight
$t$: continuous, not differentiable at product states. Hence: no polynomial
$H_N$ represents it (S12); Hessians $G$ and harmonic frequencies $\omega(s)$
at boundary contacts are formal; Laplace/Bogoliubov expansions need boundary
layers; Berezin errors $\delta_N$ for this $f$ will be governed by a modulus
$m_f(h)\sim h^2\log(1/h)$-type behaviour rather than a Lipschitz constant
($\mathrm{Lip}(f)=+\infty$). *Propagation:* rates proved for smooth $f$ must
be re-derived, not quoted, for $\mathrm{EF}$; in particular the two-qubit
model's $\omega(s)$ story is at risk near $s\to0$ (where $t_*\to0$), which is
also where $\mathrm{EF}$ is small and relative errors hurt most.

**W4. Two limits are being conflated in "condensate physics of cost".
[GUESS as diagnosis; CITED definitions]** Bosonic $N\to\infty$ at fixed
one-particle space $A\otimes B$ (polynomially growing dimension) versus
Shannon $n_{\rm uses}\to\infty$ (exponentially growing
$(A\otimes B)^{\otimes n}$, **[CITED: Hayden et al. Thm. 1]**). The condensate
intuition ("many particles in the same state") matches the *words* of both
but the *states* of neither perfectly: Shannon optimisers are entangled
across copies, bosonic optimisers are entangled across bosons, and the
intersection — mixtures of condensates — is generally suboptimal for both
(W1 on one side, non-additivity on the other, the latter flagged GUESS in
S13 pending a locally read source). *Strongest true statement I can see:*
$\mathrm{EF}$ (not $\mathrm{EC}$) is the $N\to\infty$ bosonic limit (S12,
still conjectural in its Schur form); $\mathrm{EC}$ is then a further
regularisation about which bosons say nothing without an additivity input.
"Why this had to work" may therefore have the honest answer: *for formation,
by de Finetti; for cost, it doesn't, except in additive families.*

**W5. Optimal ensembles are usually non-unique and need not be "physical".
[PROVED from S2 structure]** The optimal set is a face; its extreme points
($\le r^2$ atoms) are combinationally determined by $\mathcal C(W)$, not by
any dynamics. Narratives about "the" optimal decomposition, its fluctuations,
or a density sharpening *to it* (S10/A3) must specify *which* point of the
face (e.g. the max-entropy one of S8(c), or the $\tau\to0$ limit at fixed
algorithm) — different selection principles give different "the"s.
*Propagation:* second-order/fluctuation claims are claims about a selection
principle, and should be labelled as such.

**W6. General roofs are probably hard, so "an algorithm" needs a scope.
[GUESS — no hardness source read locally for this draft]** $\mathcal M(\rho)$
and the dual both contain, as special cases, optimisations over pure-state
manifolds of dimension $2(r-1)$ with $r=d_Ad_B$ for formation; I expect
worst-case hardness (in $r$) for certified roofs of arbitrary polynomial $f$,
by analogy with separability-type problems. If so, A1's polynomial-in-$N$,
exponential-in-$r$ cost is not a defect of the method but the nature of the
problem, and theorem statements should carry $r$-dependence as proudly as
$N$-dependence. (The local index lists hardness sources; I cite none here
because I did not read them.)

## 9. Points of view we have missed

**M1. Complexity and certificates as a point of view, not an afterthought.
[GUESS]** Ask of every proposed identity: what does it cost to *verify*?
The dictionary's "certified interval" (exact arithmetic, independent
checker) suggests a proof-complexity axis orthogonal to the four listed
views: which roofs admit short certificates (small $N$ in A1, small contact
sets in S2)? S14's "class" question may be exactly "which $f$ have
polynomial-size certificates".

**M2. Real algebraic geometry of contact sets. [GUESS]** For polynomial $f$
and $W$, $\mathcal C(W)$ is cut out by polynomial equations
($\nabla g_W=0$, $g_W=e(W)$) on $\mathbb{CP}^{r-1}$: an algebraic set whose
number of points/components can in principle be bounded by degree alone
(Bézout-type bounds: "a system of polynomial equations has at most the
product of the degrees many isolated solutions"). This would bound optimal
ensemble sizes *by degree*, complementing S2's bound by $r^2$, and explain
when closed forms exist (few contacts, solvable systems). Nobody needs the
words "real algebraic geometry" to use the idea: count solutions of the
contact equations.

**M3. Large deviations / typicality. [GUESS]** Both B1 (Husimi concentration)
and S12 (Schur concentration) are laws of large numbers; their *rates* are
large-deviation statements ("the probability of a fluctuation of size $x$
decays like $e^{-N\times\text{rate}(x)}$"). Framing de Finetti, Schur
sampling, and the entropic flow as one large-deviation principle on
$\mathbb{CP}^{r-1}$ with rate function built from $g_W$ might unify the error
terms $\varepsilon_N,\delta_N,\delta_N^S$ that currently look unrelated.

**M4. Optimal transport on $\mathbb{CP}^{r-1}$. [GUESS]** Moving from the
Husimi measure (barycentre $\approx\rho$) to an exactly feasible $\mu$
(barycentre $=\rho$) at minimal cost in $f$ is a transport problem with the
dictionary's $\mathrm{dist}$; the missing restoration lemma of A1 is a
transport estimate, and the natural gradient flow for A3 is a transport
(Wasserstein) flow, not an $L^2$ flow. This viewpoint also gives the right
language for "how much does it cost to change $\rho$ a little": stability of
$\mathrm{roof}_f$ in $\rho$ with constant $\mathrm{Lip}(f)/\lambda_{\min}$-type
blow-ups made explicit. (I have not proved such a stability bound here.)

**M5. The fermionic / antisymmetric mirror. [GUESS — a question, cheap to
ask]** Everything here is bosonic because $P^{\otimes N}$ is symmetric.
Replacing $\mathrm{Sym}^N$ by the antisymmetric sector would replace
condensates by Slater determinants (orthogonal one-particle states) and
$\Gamma_N[\mu]$ by something with no measure interpretation (a Slater
determinant is not determined by a distribution of one ray). Asking *why*
the mirror fails clarifies what is actually used about bosons: not "quantum
fields" in general, but that symmetric products are parametrised by the
classical space $\mathbb{CP}^{r-1}$ itself. If a fermionic roof-like object
exists, it belongs to a different classical space (a Grassmannian: $k$-planes
instead of rays) — possibly the right home for roofs of *subspace*-valued
costs. Worth one exploratory node; expected outcome: a clean no-go or a new
object. Either is valuable.

**M6. Purifications and channels (the input side). [GUESS]** NORTHSTAR's brief
mentions "or, perhaps, quantum source with states and probs" as the input
instead of $\rho$. In ledger terms a source *is* a distinguished
$\mu_0\in\mathcal M(\rho)$, and S1 says all of $\mathcal M(\rho)$ is the orbit
of $\mu_0$ under "remeasure a purification". Several Shannon quantities are
roofs *relative* to a source/channel constraint (Holevo-type quantities fix a
channel output average, not just $\rho$). Generalising $\mathcal M(\rho)$ to
$\{\mu:\int\Phi(P)d\mu=\text{given}\}$ for a channel-like map $\Phi$ costs
nothing in S1–S3 (replace $y_W$ by the constrained observables) and might be
where the bosonic picture is *more* natural, since $\Phi^{\otimes N}$ is a
bona fide $N$-boson channel. **[GUESS: worth one node on "roofs with extra
linear constraints" before specialising everything to $\Phi=\mathrm{id}$]**

## Top risks and what I would do first

**Risks, in order.**
R1. *Category errors that prove too much* (W2, W4, B4): identifying $L^2$
with Fock space, $N$ with $n_{\rm uses}$, or full-unitary with local-unitary
harmonics. Each yields fluent, plausible, wrong "theorems" — the failure
mode `CLAUDE.md` warns about. Mitigation: S4 and the §4 diagram as mandatory
reading; every bosonic statement must declare its symmetry group and which
$N$ it means (the dictionary's "three indices" rule, enforced).
R2. *Smooth-world proofs applied at the entropy singularity* (W3): Hessians,
Laplace, Bogoliubov at product-state contacts. Mitigation: prove the general
theory for Lipschitz/polynomial $f$ first; treat $\mathrm{EF}$ as a singular
limit case with its own boundary analysis, tested on $\rho_s$ as $s\to0$.
R3. *Silent one-sidedness* (W1): bosonic numerics that lower-bound the roof
mistaken for the roof. Mitigation: never report $L_N$ without the matching
upper bound $U_N$ or an explicit feasible ensemble; keep §3.5 as the
calibration example in every test suite.
R4. *Novelty overclaim* (§7): semi-infinite duality, symmetric-extension SDPs
and Toeplitz quantisation are all in the literature. Mitigation: the
difference claimed must always be of the form "same objects, new *two-sided
constants* / new *exact gap* / new *selection principle*", verified against
local copies.

**What I would do first (three nodes, in order).**
1. *Warm-up node = S1+S2* exactly as proved in §3.1–3.2, including the owed
measure-theoretic details of S1(c): it is short, exact, needs no bosons, and
every later node cites it. Acceptance test: the qubit case readable by the
stated audience with no other source.
2. *Calibration node = §3.5 example + code*: implement $L_N^{\rm pol}$ for
the qubit $y_Z^2$ example by exact diagonalisation in $\mathrm{Sym}^NV$
($N\le\sim12$), verify $-1/(N-1)$/$-1/N$ and the Dicke optimisers, and use it
as the permanent regression test for any general $L_N,U_N$ code. Cheap,
falsifiable, and it permanently guards against R3.
3. *Ledger node = S3+S4* with the $t_{N,\ell}$ multipliers computed for
$\ell=0,1$ at least (giving B2's affine form and $\gamma_N$ honestly), and
the multiplicity-freeness input either proved for $\ell\le1$ by hand
(elementary: dimensions $1$ and $r^2-1$) or cited from a locally read source
for general $\ell$. Only after these three would I spend effort on S12's
Schur concentration, which is where the real difficulty — and the real
payoff for $\mathrm{EF}$ — sits.

If forced to bet on the single most valuable theorem in the whole project:
the two-sided sandwich of S6 with all constants explicit in
$r,\lambda_{\min},N,k$ and a *matching* lower-bound example showing which
dependences are sharp. Everything else is commentary on it. **[GUESS]**

## Dictionary proposals

I used only existing symbols above. Proposals (not used in the body as
defined terms, to obey the rules):

- **`Poly_{\le N}` / degree-$\le N$ functions**: the body above writes
$\mathcal P_{\le N}$ informally for $\bigoplus_{\ell\le N}\mathcal H_\ell$.
Proposal: add entry "$\mathcal P_{\le N}=\bigoplus_{\ell=0}^N\mathcal H_\ell$,
the functions of degree $\le N$; $\dim\mathcal P_{\le N}=D_N^2$" (the dimension
identity is a theorem for a node to prove, cf. §3.4; the *definition* is what
is proposed here).
- **Toeplitz multipliers $t_{N,\ell}$**: scalars with
$T_N|_{\mathcal H_\ell}=t_{N,\ell}\cdot\iota_{N,\ell}$ once the identifications
$\iota_{N,\ell}$ of S4 are fixed; needed to state B2 precisely. The session's
$b_{N,\ell}$ (dictionary, clashes table) may already be this object — the
orchestrator should check before adding a duplicate; if so, no new entry.
- **Selection principle**: a named rule choosing one optimal measure from
the optimal face of S2 (e.g. max-entropy, $\tau\to0$ entropic limit,
Husimi-rounded bosonic optimiser). Proposal: add the *term* with the three
examples, so that fluctuation claims must name their selection (W5).
- **Clash warning worth adding**: $N$ (boson number) vs $n_{\rm uses}$ vs
$\ell$ is already in the dictionary ("Three indices"); I propose adding one
sentence: "A statement identifying any two of the three is a theorem to be
proved, never a convention." (§4, W4.)

No change to any existing entry is proposed. In particular the dictionary's
decision to define $\mathrm{roof}_f$ with $\min$ (attainment deferred to a
node) is, in light of §3.1–3.2, safe — but the deferral should stay until
that node is accepted.

## Sources fetched for this draft

None. All **[CITED]** items were already present locally and were read in the
local copies: Lewin–Nam–Rougerie (`refs/lewin-2013-definetti-bosonic-1310.2200/`,
Theorems 2.1–2.2, eqs. (2.5)–(2.8)); Hayden–Horodecki–Terhal
(`refs/hayden-2000-entanglement-cost-quant-ph-0008134/`, Theorem 1, eqs. (6)–(8));
Yu (`refs/yu-2013-qfi-convex-roof-variance-1302.5311/`, eqs. (1)–(4), (8));
Matsumoto–Hayashi (`refs/matsumoto-2005-universal-concentration-quant-ph-0509140/`,
Lemma 1 §III.A located; only that lemma is cited); Tóth–Moroder–Gühne
(`refs/toth-2015-convex-roof-evaluation-1409.3806/`, targeted reading around
the symmetric-extension programme, flagged as partial in A1/§7). Items named
but *not* read for this draft (Wootters' proof, Carrijo et al., Aschieri,
hardness and non-additivity sources) are tagged **[GUESS]** or as pointers
wherever they occur, never **[CITED]**.

