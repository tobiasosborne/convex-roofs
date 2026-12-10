# Lower bounds for the entanglement of formation: an independent take

Muse (`muse-wonder-full-1.0`), 2026-12-10. Written for the brief in
`waves/algorithm-01-lower.md`, which lists a catalogue of eight families of bounds that two
other delegates are proving and implementing. This note does not repeat that catalogue. It
gives eight further ideas, with the emphasis on what my own small computations say about
them, including where they fail.

**How to read the flags.** Every claim carries one: *proved here* means a proof is written
out in this note (it has not been reviewed; per the house rule nothing here is `accepted`,
and "proved" in this note never means more than "the argument below is, as far as I can
check, complete"); *cited* names the source inside this repository; *sketch* means the
argument is outlined and the missing step is named; *guess* means I have no argument;
*numerical* means a run described in the text, with seed and construction, on this machine
(12 cores, system Python 3 with NumPy 1.26.4 and SciPy 1.11.4; every run under five minutes
and under 1 GB). The scripts are not in the repository, as instructed; the constructions
are specified closely enough to rebuild them.

## The setting, in one page

Two parties, $A$ and $B$, each with a $d$-level system, share a state $\rho$: a positive
semidefinite $d^2 \times d^2$ matrix of trace one. A *pure* state $\psi$ is a unit vector,
read as a $d \times d$ matrix $\Psi$; its *reduced state* is $\sigma_A = \Psi\Psi^\dagger$
(same eigenvalues as $\Psi^\dagger\Psi$ on $B$), and its *entropy of entanglement* is
$S(\psi) = -\sum_i p_i \log_2 p_i$, where $p_1,\dots,p_d$ are the eigenvalues of $\sigma_A$
(the squares of the *Schmidt coefficients*). The *entanglement of formation* is

$$E_F(\rho) = \min \Big\{ \sum_i p_i S(\psi_i) : \sum_i p_i |\psi_i\rangle\langle\psi_i| = \rho \Big\},$$

the least average entropy over all ways of writing $\rho$ as a mixture of pure states. The
upper side of the solver returns such a mixture (an *ensemble*, its members are *atoms*)
with cost $U$. We need proved numbers $L \le E_F(\rho)$ with $U - L \le 0.05$ bit (gold) at
$d = 20$, where $\rho$ is $400 \times 400$ and nothing about it is special.

Every idea here goes through one identity. For a Hermitian matrix $W$ (a *field*) write
$g_W(\psi) = S(\psi) - \langle\psi|W|\psi\rangle$ and $e(W) = \min_\psi g_W(\psi)$ (the
*price* of the field; minimising over $\psi$ is *pricing*). Averaging
$S(\psi) \ge \langle\psi|W|\psi\rangle + e(W)$ over any ensemble for $\rho$ gives
$E_F(\rho) \ge \mathrm{tr}(W\rho) + e(W)$ [*proved here*: one line, as just done]. The best
$W$ to use is known once a good ensemble is known: at a stationary ensemble,
$W = \mathrm{Herm}(S\rho^{-1})$ on the support $V$ of $\rho$, with
$S = \sum_i p_i \Pi_V (K_i \otimes I) P_i$ and $K_i = -\log_2 \sigma_{A,i}$, and then
$\mathrm{tr}(W\rho) = U$, so the whole gap is $-e(W)$ [*cited*: `nodes/al-simplex.md`,
Statement 12]. So lower bounds are lower bounds on one number, $e(W)$, for a field the
upper solver hands us. The rest of this note is eight ways to bound $e(W)$ from below that
are not in the catalogue, of which the last (Idea 8) bounds $E_F$ directly rather than
through a field.

**What the catalogue already has** (so the reader can check I am not repeating it):
the entropy difference $S(\rho_A) - S(\rho)$; the bound of Chen, Albeverio and Fei from
$\|\rho^\Gamma\|_1$ and $\|R(\rho)\|_1$; subspace bounds from the support; the general
mechanism "a convex function of $\rho$ below an entanglement measure"; fields whose pricing
is exactly solvable; two-copy pricing with the minorant $S \ge -\log_2 \mathrm{tr}\,\sigma_A^2$
and its tangents; local measurements and branching; continuity from a nearby known state
[*cited*: `waves/algorithm-01-lower.md`, items 1–8].

**The one observation that organises my ranking** [*numerical*, $d = 2,3$ only]. In every
two-copy bound (catalogue item 6 and my Ideas 1–3 below) the error splits as
*e(W) − L = (minorant error) + (relaxation error)*: one replaces $S$ by a simpler function
of $\psi$ whose pricing is a smallest-eigenvalue problem on two copies, and one then allows
the two copies to be any symmetric state, not only $\psi^{\otimes 2}$. In my tests the
second error is the larger one and the first barely matters: changing the minorant's shape
in the most favourable way I could (Idea 3) moved the bound by less than $0.005$ bit, while
four crude steps of tightening the relaxation (Idea 1) recovered $0.073$ of a $0.132$-bit
gap. If this survives at $d = 20$ — and that is a *guess*, the tests are at $d \le 3$ — then
work on the relaxation buys more than work on the minorant, and the catalogue's item 6
should be implemented with Idea 1's extra terms from the start.

**A caveat that applies to every eigenvalue bound below.** A smallest eigenvalue returned
by an iterative method (Lanczos) is an upper estimate of the true smallest eigenvalue, so
plugging it into $L$ does not by itself prove $L$. A residual gives an interval containing
*some* eigenvalue near the estimate; excluding a much smaller eigenvalue that the iteration
missed needs more (a shift and a factorisation at small size, or a certified inertia test).
I do not settle this. Every eigenvalue-based $L$ below is proved *modulo* a certified
smallest eigenvalue for Hermitian matrices up to size $80{,}000$; the catalogue's item 6
carries the same open point [*cited*: the brief asks its implementers to say how the rigour
is secured]. At rank $r \le 200$ the two-copy matrix has size at most $20{,}100$ and a dense
eigendecomposition with residual-based outward bounds is realistic; at $r = 400$ it is not.

**Costs are calibrated to these measured kernels** [*numerical*, 4 threads, this shared
machine]: one $400 \times 400$ complex matrix product, $53$ ms; one full eigendecomposition
at size $400$, $38$ ms; one step of Lanczos for a two-copy operator of the form used below
(apply a one-body $W$ on either copy plus a swap of the $A$ indices, to a symmetric
$400 \times 400$ matrix), $105$ ms. So one pricing (say 200 Lanczos steps) is about $20$ s
in plain NumPy; with warm starts after a small change of $W$, about $30$ steps, about $3$ s.
Twelve cores and a compiled kernel would improve these; I use them as measured.

## Idea 1 — Keep the two copies honest: partial-transpose terms in the pricing operator

**Statement.** Fix any of the usual two-copy minorants: a Hermitian operator $\hat G$ on
$V \otimes V$, symmetric under swapping the copies, with
$\langle\psi^{\otimes 2}|\hat G|\psi^{\otimes 2}\rangle \le g_W(\psi)$ for every pure $\psi$
(this is exactly the input of catalogue item 6, and of my Ideas 2 and 3). Write $\Gamma$ for
a density matrix on $V \otimes V$ supported on the symmetric subspace, and $\Gamma^\Gamma$
for its *partial transpose* over the second copy (transpose in a fixed basis, applied to
that factor only). Then:

1. For every positive semidefinite $Y$ on $V \otimes V$,
   $e(W) \ge \lambda_{\min}\big(\hat G - Y^\Gamma\big|_{\mathrm{Sym}^2 V}\big)$. [*proved here*]
2. The same with the partial transpose taken instead within the two $A$ systems after
   tracing out $B$: for every positive semidefinite $Z_A$ on $A \otimes A$,
   $e(W) \ge \lambda_{\min}\big(\hat G - \mathrm{lift}(Z_A^{\Gamma_A})\big|_{\mathrm{Sym}^2V}\big)$,
   where $\mathrm{lift}$ embeds $Z_A \otimes I_{B \otimes B}$ into the two-copy space with
   the $A$ indices beside each other. [*proved here*]
3. Any operator $D$ with $\langle\psi^{\otimes 2}|D|\psi^{\otimes 2}\rangle = 0$ for all
   $\psi$ (an *annihilator*) may be added to $\hat G$ with any coefficient, for instance
   $D = \mathrm{Swap}_A - \mathrm{Swap}_B$. [*proved here*]

*Proof.* The state $\psi^{\otimes 2}$ is a product across the two copies, so its partial
transpose $\psi^{\otimes 2}$ transposed on copy 2 is again a pure product state, in
particular positive semidefinite; its $A$-reduction is $\sigma_A \otimes \sigma_A$, a product
state, also with positive partial transpose. For $Y \succeq 0$,
$\mathrm{tr}(Y^\Gamma \psi^{\otimes 2}\psi^{\dagger\otimes 2})
= \mathrm{tr}(Y \, (\psi^{\otimes 2}\psi^{\dagger\otimes 2})^\Gamma) \ge 0$ (the trace of a
product of two positive semidefinite matrices is nonnegative, and transposing both factors
does not change the trace). Hence
$g_W(\psi) \ge \langle\hat G\rangle_{\psi^{\otimes 2}} \ge
\langle\hat G - Y^\Gamma\rangle_{\psi^{\otimes 2}} \ge \lambda_{\min}(\hat G - Y^\Gamma)$
on the symmetric subspace, and minimising over $\psi$ gives 1. Item 2 is the same argument
with $\Gamma$ replaced by its $A$-reduction, using
$\mathrm{tr}(Z_A^{\Gamma_A} \Gamma) = \mathrm{tr}(Z_A (\mathrm{tr}_{BB}\Gamma)^{\Gamma_A}) \ge 0$
on condensates. Item 3 is immediate since the added term vanishes where it matters;
$\langle\psi^{\otimes2}|\mathrm{Swap}_A|\psi^{\otimes2}\rangle = \mathrm{tr}\,\sigma_A^2
= \mathrm{tr}\,\sigma_B^2$ gives the example. $\square$

The point is that the two-copy ground state found by Lanczos is usually *not* close to a
condensate: across the copy cut it can be entangled, which a condensate never is, and that
is precisely where the relaxation loses. Items 1–3 are the cheapest constraints that see
this, kept on the dual side so the pricing stays an eigenvalue problem. The natural
algorithm is a cutting-plane loop: price $\hat G$; take a ground vector $\Gamma$; if
$\Gamma^\Gamma$ has negative eigenvalues, let $Y$ be the projector onto its negative part
(or the sum $-\lambda\,|v\rangle\langle v|$ over the few most negative), choose $s \ge 0$ to
maximise $\lambda_{\min}(\hat G - s Y^\Gamma)$, add it, and repeat. Every iterate is a proof
(the loop is search; the output is one inequality for one explicit $Y$). One may also
optimise $W$ itself against the tightened bound: with $W$ restricted to the affine space of
fields that satisfy the contact conditions at the atoms of the upper ensemble (value and
gradient of $g_W$ zero there — the conditions are linear in $W$), the tightened price is a
minimum of linear functions of $W$, hence concave in $W$, with subgradient
$\rho - $ (one-copy marginal of the ground state); projected subgradient ascent applies
[*sketch*: the concavity and subgradient are as stated, but step sizes and the interaction
with the $Y$ updates are not worked out].

**Cost at $d = 20$.** Each Lanczos step must apply $\hat G$ (105 ms, measured) plus the
accumulated extra terms. Item 2 with a dense $Z_A$ (it lives on $A \otimes A$, size
$400 \times 400$) is one more $400 \times 400$ product after reshaping the vector so that
the $A$ indices are adjacent: about double the step cost. Item 1 with $Y$ a sum of $K$
rank-one terms costs about $K$ tensor contractions of the same order if implemented by
reshaping, so $K \le 20$ terms make a pricing about ten times the bare one — minutes for
one pricing, which prices this idea out of a long outer loop at $r = 400$ but not out of a
single final certificate. Memory: one symmetric vector stored as a full $400 \times 400$
complex matrix is $2.6$ MB [*numerical*]. My recommendation: item 2 (dense, optimisable by
subgradient steps on $Z_A$ with projection onto the positive cone, one $400 \times 400$
eigendecomposition per step, $38$ ms) for the outer loop; item 1's cuts only at the end.

**Where it is tight, where it is not.** It tightens exactly when the two-copy ground state
cheats across the copy cut. It cannot beat the minorant error: once the ground state is
nearly a mixture of condensates, extra terms buy nothing and the remaining gap is the
minorant's (Ideas 2, 3, 6 address that side). For states whose optimal atoms are nearly
product (low entanglement), the minorant is already poor near product states and I expect
little from this idea [*guess*].

**Check** [*numerical*]. $d = 3$, $W$ a random Hermitian $9 \times 9$ matrix (real and
imaginary parts standard normal, symmetrised, rescaled to operator norm $1.5$; seed 7).
Search over $\psi$ (90 starts of L-BFGS-B on the $18$ real coordinates) gives
$e(W) \le -1.1362$ bit. The bare two-copy bound (best $\tau = tI$ minorant, Idea 3 notation)
is $-1.2677$: gap $0.1315$. Four cutting-plane rounds of item 1 (projector onto all negative
eigenvectors of the ground state's partial transpose, whose smallest eigenvalue starts at
$-0.169$; $s$ chosen on a 14-point geometric grid) give $-1.2238, -1.2075, -1.1987, -1.1951$:
$55\%$ of the gap recovered by a deliberately crude loop. Item 3's
$\gamma(\mathrm{Swap}_A - \mathrm{Swap}_B)$ term, scanned over $\gamma \in [-3,3]$, gains
$+0.0000$ — the ground state already has
$\langle\mathrm{Swap}_A\rangle = \langle\mathrm{Swap}_B\rangle$ to four decimals here, so
that particular annihilator is worth one line: do not implement it first. The $A$-reduction
of the ground state has partial transpose smallest eigenvalue $-0.0136$, ten times smaller
than across the copy cut, so in this instance item 1 sees more cheating than item 2 — one
instance, one $W$.

## Idea 2 — The exact least entropy at fixed purity, and branching on the purity

Write $q(\psi) = \mathrm{tr}\,\sigma_A^2$ (the *purity*), so catalogue item 6 uses
$S(\psi) \ge -\log_2 q$ and then a tangent line $a - bq$ to the convex function $-\log_2$.
Both steps lose. The sharp statement uses
$S_{\min}(q) = \min\{ -\sum_i p_i \log_2 p_i : \sum_i p_i = 1, \sum_i p_i^2 = q \}$ over
probability vectors of length $d$.

**Statement.** (i) The minimum is attained at a vector with at most two distinct nonzero
values. (ii) Any line $a - bq$ lying below the graph of $S_{\min}$ gives a valid minorant
$S(\psi) \ge a - b\,q(\psi)$, and the best such lines are the tangents of the convex
envelope of $S_{\min}$, not of $-\log_2 q$. (iii) Branching: split $[1/d, 1]$ into intervals
$[q_j, q_{j+1}]$; on each, any line below $S_{\min}$ *on that interval* is allowed, with the
interval constraint enforced in the two-copy pricing by a Lagrange term
$\tau(\mathrm{Swap}_A - q_j I)$ or $\tau(q_{j+1} I - \mathrm{Swap}_A)$, $\tau \ge 0$; the
minimum of the interval bounds is a bound for $e(W)$. [*proved here*, (i)–(iii)]

*Proof.* (i) At a minimiser with support $p_i > 0$, Lagrange's equations give
$-(\log_2 p_i) - 1/\ln 2 - 2\mu p_i - \nu = 0$, i.e. $\ln p_i + 2(\ln 2)\mu p_i = $ const.
The function $h(p) = \ln p + cp$ has $h''(p) = -1/p^2 < 0$, so it is strictly concave and
the equation $h(p) = $ const has at most two solutions; boundary cases (some $p_i = 0$)
reduce $d$. (ii) is the definition of $S_{\min}$ plus: at fixed $q$, no line through
$(q, y)$ with $y > S_{\min}(q)$ is a minorant, and a line below $S_{\min}$ everywhere is
below its convex envelope, with equality of the best lines at tangents of the envelope.
(iii) On pure states with $q(\psi) \in [q_j, q_{j+1}]$,
$a_j - b_j q$ is a minorant by (ii) localised; the pricing on that set is at least the
unconstrained two-copy pricing of the operator with $b_j$ replaced by $b_j + \tau$ and $a_j$
shifted by $-\tau q_j$ (for the left end), because
$\langle\tau(\mathrm{Swap}_A - q_j)\rangle = \tau(q(\psi) - q_j) \ge 0$ there; the right end
is symmetric. Every $\psi$ lies in some interval. $\square$

On the house example (two-level parties, $p = (t, 1-t)$): $q$ determines $t$ up to exchange,
so $S_{\min}(q) = S$ exactly — at $d = 2$ this idea has no minorant error at all, and what
remains is purely relaxation error. That is the cleanest test bed for Idea 1.

**Cost at $d = 20$.** Precompute $S_{\min}$ once per $d$ by scanning the two-value families
($d - 1$ multiplicity patterns, each a one-parameter curve): seconds. Part (ii) is free —
same pricing, better constants. Part (iii) multiplies the number of pricings by the number
of intervals, but adjacent intervals share Lanczos warm starts [*guess*: the ground states
move continuously; untested]. The gain available is measured next.

**Check** [*numerical*]. Scanning two-value vectors ($4001$ points per multiplicity) and
taking the lower envelope on a grid of $801$ values of $q$: at $d = 20$,
$\max_q [S_{\min}(q) + \log_2 q] = 0.187$ bit (at $q = 0.78$, where $S_{\min} = 0.55$ bit) and
the mean excess over $q \in [1/d, 1]$ is $0.089$ bit; the numbers at $d = 3, 5$ are nearly
the same ($0.181, 0.182$). The convex-envelope defect
$\max_q [S_{\min}(q) - \mathrm{conv}(S_{\min})(q)] = 0.108$ bit at all three sizes: that is
the most branching (iii) can add over the best single tangent. Both numbers exceed the gold
tolerance of $0.05$ bit, so neither improvement is negligible a priori; how much of either
survives pricing depends on which $q$ the pricing ground state chooses, which the scan does
not say.

**Where it is tight, where it is not.** $S_{\min}(q) = -\log_2 q$ exactly when the minimising
vector is uniform on its support (e.g. $q = 1/k$): atoms with flat Schmidt spectra gain
nothing from (ii). The gain is largest at high purity (weakly entangled atoms, one large
Schmidt coefficient and a flat tail). Branching gains most where $S_{\min}$ is far from
convex, again at large $q$ in the scan.

## Idea 3 — A minorant fitted to a reference reduced state, from the concavity of log

Idea 2 fits the minorant to the purity alone. One can fit it to a whole reference state.
Let $\tau$ be any positive definite $d \times d$ matrix (the *reference*), with eigenvalues
$\tau_j$ and eigenbasis $|j\rangle$, and set
$w_{jk} = (\ln \tau_j - \ln \tau_k)/(\tau_j - \tau_k) \ge 0$ (with $w_{jj} = 1/\tau_j$).

**Statement.** For every density matrix $\sigma$ (entropy in nats in this line),
$S(\sigma) \ge 1 - \mathrm{tr}(\sigma \ln \tau) - \sum_{j,k} w_{jk} |\sigma_{jk}|^2$,
with equality at $\sigma = \tau$ when $\tau$ has trace one. Consequently, with
$\hat W_\tau = \sum_{j,k} w_{jk} (U E_{jk} U^\dagger) \otimes (U E_{kj} U^\dagger)$ acting on
the two $A$ copies ($U$ the eigenbasis of $\tau$, $E_{jk} = |j\rangle\langle k|$), and
$\mathrm{lift}(M) = (M \otimes I + I \otimes M)/2$ on copies of $V$,
$e(W) \ge \lambda_{\min}(\hat G_\tau|_{\mathrm{Sym}^2 V})$ for
$\hat G_\tau = (\ln 2)^{-1}\big[I - \mathrm{lift}(\ln\tau \otimes I_B) - \hat W_\tau \otimes I_{B\otimes B}\big]
- \mathrm{lift}(W)$. [*proved here*]

*Proof.* The logarithm is operator concave, and the route through resolvents is elementary.
For positive definite $X, Y$: $X^{-1} \succeq Y^{-1} - Y^{-1}(X - Y)Y^{-1}$, because the
difference equals $(I - Y^{-1}X)X^{-1}(I - XY^{-1})$ — expand the right side to check — and
that is of the form $C^\dagger X^{-1} C \succeq 0$. Integrate the identity
$\ln X - \ln Y = \int_0^\infty [(Y + t)^{-1} - (X + t)^{-1}]\,dt$ (valid eigenvalue by
eigenvalue) against the resolvent inequality at $X = \sigma + t$, $Y = \tau + t$ to get
$\ln \sigma \preceq \ln \tau + D_\tau[\sigma - \tau]$, where $D_\tau$ is the linear map with
$(D_\tau[H])_{jk} = w_{jk} H_{jk}$ in the eigenbasis of $\tau$ (the integral gives exactly
the divided differences). Take the trace against $\sigma$:
$-S(\sigma) = \mathrm{tr}(\sigma \ln \sigma) \le \mathrm{tr}(\sigma \ln \tau)
+ \mathrm{tr}(\sigma D_\tau[\sigma]) - \mathrm{tr}(\sigma D_\tau[\tau])$;
now $\mathrm{tr}(\sigma D_\tau[\sigma]) = \sum w_{jk} |\sigma_{jk}|^2$ and
$D_\tau[\tau] = I$ (scale $\tau$ by $1 + s$ and differentiate $\ln((1+s)\tau)$ at $s = 0$),
so the last term is $1$. At $\sigma = \tau$ of trace one,
$\sum w_{jk}|\tau_{jk}|^2 = \sum_j \tau_j = 1$, giving equality. For the pricing: applied to
$\sigma = \sigma_A(\psi)$, the minorant's terms are expectations:
$\mathrm{tr}(\sigma_A \ln\tau) = \langle\psi|\ln\tau \otimes I|\psi\rangle$ and
$\sum w_{jk}|\sigma_{jk}|^2 = \mathrm{tr}\big((\sigma_A \otimes \sigma_A)\hat W_\tau\big)
= \langle\psi^{\otimes 2}|\hat W_\tau \otimes I_{B\otimes B}|\psi^{\otimes 2}\rangle$.
Minimising over condensates, then relaxing to the symmetric subspace, gives the eigenvalue
bound. $\square$

For $\tau = tI$ this is exactly a tangent of $-\log_2 q$ at $q = t$ (check: the minorant
becomes $(1 - \ln t - q/t)/\ln 2$), so the family contains catalogue item 6's minorants and
is strictly larger. It is first-order tight at $\sigma = \tau$ as a function of the whole
matrix $\sigma$, not only of its purity. The natural choices are $\tau = \rho_A$ (the average
atom marginal), $\tau$ a shrunk version $s(\rho_A + \alpha I)$, or $\tau$ optimised against
the bound (the bound is not concave in $\tau$, so this is a heuristic search — every $\tau$
gives a proof).

**Cost at $d = 20$.** One pricing: applying $\hat W_\tau$ to a symmetric matrix is, after
reshaping so the two $A$ indices are adjacent, a Schur (entrywise) product with $w_{jk}$,
an $A$-swap, and two basis changes — cheaper than the one-body term; same $105$ ms class per
Lanczos step [*guess* for the constant; the kernel was not separately timed].

**Check, and the failure mode** [*numerical*]. On the $d = 3$ instance of Idea 1, first the
validity: for $\tau = \mathrm{diag}(0.5, 0.3, 0.2)$, the minorant operator's expectation on
$30$ random condensates never exceeded $g_W$ (largest violation $0.0$ to machine precision).
Best bound with $\tau = tI$: $-1.2678$ at $t = 0.91$. With $\tau$ = the reduced state of the
best search minimiser plus $0.02 I$: $-64.8$ bit — useless. The reason is plain: that reduced
state has eigenvalues $(0.997, 0.002, 0)$; the weights $w_{jk}$ reach $1/\tau_{\min} \approx 50$,
the operator's spread becomes enormous, and the symmetric-subspace relaxation — whose error
scales with the spread — explodes, while on condensates the minorant dives only where
$S$ itself is small. Shrinking $\tau = (1-u)\sigma + u I/3$ and rescaling: the best over a
grid is $-1.2675$ at $u = 0.9$, i.e. no gain over $tI$ at all. A second test (planted
ensemble: four atoms with Schmidt spectrum $(0.5, 0.3, 0.2)$, $d = 3$, $W$ from Statement 12,
pricing on the rank-4 support; search gives $e(W) \le -1.5696$): best $\tau = tI$ bound
$-1.6801$, best $\tau = s(\rho_A + \alpha I)$ over a $13 \times 4$ grid $-1.6943$ — again no
gain, this time with a well-conditioned $\rho_A$ (eigenvalues $0.44, 0.33, 0.23$).

Honest conclusion: the family is correct and free to implement on top of item 6, and the
$\tau = tI$ member must always be included so it can only help once $\tau$-search is
allowed; but in both tests the binding error was the two-copy relaxation, not the
minorant's shape, and adaptation bought nothing. I would implement it only after Idea 1,
with $\tau$ constrained to be well conditioned (eigenvalues within a factor of about $5$,
say — *guess*), and I would expect it to matter only when the atoms' reduced states are
both anisotropic and similar to each other (so that one $\tau$ is near all of them) *and*
Idea 1 has already squeezed the relaxation.

## Idea 4 — Split the price: a proved neighbourhood of the atoms, a penalised bound outside

The field $W$ from the upper solver is built so that $g_W \approx 0$ at the atoms (in the
gauge $\mathrm{tr}(W\rho) = U$). Idea 4 certifies $g_W$ near the atoms by local analysis
and far from them by a two-copy bound that is *penalised* so that it only has to be good
far away. Write $d(P, Q) = \sqrt{1 - |\langle\psi|\phi\rangle|^2}$ for the distance of two
rays [*cited*: `nodes/al-simplex.md`, hypothesis H1], and $B_\delta$ for the union of the
balls of radius $\delta$ around the atoms.

**Statement.** Suppose (H-local) a number $\ell_{\mathrm{loc}}$ is known with
$g_W(\psi) \ge \ell_{\mathrm{loc}}$ for all $\psi \in B_\delta$. Then for every $\tau \ge 0$
and every two-copy operator $\hat G$ as in Idea 1,
$$e(W) \ge \min\Big(\ell_{\mathrm{loc}},\;
\lambda_{\min}\big(\hat G + \tau\,\mathrm{lift}(\rho)\big|_{\mathrm{Sym}^2V}\big) - \tau(1 - \delta^2)\Big).$$
[*proved here*, given (H-local)]

*Proof.* If $\psi \notin B_\delta$ then
$\langle\psi|\rho|\psi\rangle = \sum_i p_i |\langle\psi_i|\psi\rangle|^2 \le 1 - \delta^2$,
since every term with $p_i > 0$ is at most $1 - \delta^2$. Hence on such $\psi$,
$g_W(\psi) \ge \langle\psi^{\otimes2}|\hat G|\psi^{\otimes2}\rangle
= \langle\psi^{\otimes2}|\hat G + \tau\mathrm{lift}(\rho)|\psi^{\otimes2}\rangle
- \tau\langle\psi|\rho|\psi\rangle
\ge \lambda_{\min}(\hat G + \tau\mathrm{lift}(\rho)) - \tau(1-\delta^2)$.
Inside $B_\delta$ use (H-local). $\square$

The penalty operator being $\rho$ itself is what makes this cheap: no new machinery, only a
shifted field $W \to W - \tau\rho$ in the pricing (signs as above; check them in code, as I
did numerically below). The proof is the easy half. The content is (H-local), and here is
the honest status. At an atom where the gradient of $g_W$ is small (residual $\varepsilon_g$,
computable) and the Hessian (second derivative on the $2(r-1)$ tangent coordinates,
computable where the reduced state is twice differentiable, i.e. at full Schmidt rank) has
smallest eigenvalue $\mu > 0$, a third-order remainder bound gives
$g_W \ge g_W(\text{atom}) - \varepsilon_g t
+ \mu t^2/2 - K t^3/6$ at tangent distance $t$, as in the closing step of Statement 5 of
`nodes/al-simplex.md` [*cited*], which states exactly this with $\mu$ replaced by a verified
floor $\mu = \mu_0 - Ks$ on a ball of radius $s$. What is *not* in hand is an explicit,
usable $K$ (a Lipschitz constant for the Hessian of the entropy as a function of the ray).
The entropy's Hessian blows up as a Schmidt coefficient tends to zero (along
$\cos t\,|00\rangle + \sin t\,|11\rangle$ the second difference of $h_2(\sin^2 t)$ divided
by $t^2$ is unbounded [*cited*: Statement 2 there]), so $K$ needs a margin: all atoms'
Schmidt coefficients $\ge \eta > 0$ and $\delta$ small enough that the margin persists in
the ball. Deriving $K(d, \eta)$ is a finite computation with the singular-value formulas of
Statement 2, but I have not done it: (H-local) is a *sketch* with that step missing. Note
also that at full rank the Hessian is a $798 \times 798$ matrix per atom and there are of
order $r = 400$ atoms; assembling each Hessian costs of order $r$ applications of the
entropy gradient (each $O(d^2 r + d^3)$ [*cited*: Statement 14 there]), so certifying all
atoms is $O(r^2)$ gradient steps — minutes to tens of minutes [*guess*], and only worth it
for the atoms that carry most of the weight or have the smallest $\mu$.

**What the split buys, measured on the far side only** [*numerical*]. Same $d = 3$ instance;
penalty with $\rho$ replaced by the average of the five best search minimisers (standing in
for the atom mixture); the far-field term at the best penalty is: $\delta = 0.5$: gain
$+0.008$ bit over the unpenalised bound; $\delta = 0.7$: $+0.065$; $\delta = 0.9$: $+0.212$
(and falsely "closes" the gap, because at $\delta = 0.9$ the balls cover almost everything
and the missing (H-local) is doing unstated work). Reading: the penalty only pays if the
local certificate reaches $\delta \approx 0.7$, which means local balls in which
$|\langle\psi_i|\psi\rangle|^2 \ge 1/2$ — a large neighbourhood for a pure Hessian argument
around one atom. Two things could make that reach honest: many atoms (at full rank,
hundreds of balls, and the penalty only needs the *mixture* overlap small), and the fact
that between atoms $g_W$ is typically well above zero, so a *coarse* local bound (sampling
plus the Lipschitz constant $3\sqrt{2d}$ for the entropy part [*cited*: Statement 2] plus
$\mathrm{spread}(W)$ for the field part) may certify mid-range distances without Hessians.
That mid-range cover is a chart cover restricted to a union of balls — plausible at
$r = 400$ only because the balls need radius, not fineness: with Lipschitz constant
$L \approx 3\sqrt{40} + \mathrm{spread}(W) \approx 25$ per unit distance, certifying
$g_W \ge -0.02$ needs samples on a $0.001$-net of the ball surface, which in $798$
dimensions is not a cover, it is a fantasy. So the mid-range must come from curvature
(Hessian along segments), not samples. *Sketch*, with the hard step exactly there.

**Where it is tight.** Low rank (few atoms, Hessians of size $2(r-1)$ small, far field
genuinely far) and as a finishing step when Ideas 1–3 leave a gap of a few hundredths of a
bit concentrated near the atoms. At generic full rank I expect the far-field gain at
honest $\delta$ to be small [*guess*, from the $\delta = 0.5$ line above].

## Idea 5 — Feasible fields from data processing, fitted to the solver's field

This idea never prices. It exhibits fields $H$ with
$\langle\psi|H|\psi\rangle \le S(\psi)$ for every pure $\psi$ (call such $H$ *feasible*;
then $E_F(\rho) \ge \mathrm{tr}(H\rho)$, and more generally
$e(W) \ge \lambda_{\min}(H - W)$ for any $W$ [*proved here*: $g_W(\psi) \ge
\langle\psi|H - W|\psi\rangle \ge \lambda_{\min}(H - W)$]). For any state $\gamma$ positive
definite on $V$, with $\gamma_B$ its $B$-reduction,
$H_\gamma = \log_2 \gamma - \Pi_V(I \otimes \log_2\gamma_B)\Pi_V$ is feasible, and likewise
with $A, B$ exchanged, and any average of feasible fields is feasible. [*cited*:
`nodes/al-simplex.md`, Statement 15, step 3, from monotonicity of relative entropy under
partial trace; the one-paragraph expansion is $D(P\|\gamma) \ge D(P_B\|\gamma_B)$ for a
pure $P$, i.e. $-\langle\log_2\gamma\rangle \ge -S(\psi) - \langle I\otimes\log_2\gamma_B\rangle$.]
At $\gamma = \rho$ the value $\mathrm{tr}(H_\rho\rho) = S(\rho_B) - S(\rho)$ is catalogue
item 1, and indeed $\mathrm{tr}(H_\gamma\rho) \le S(\rho_B) - S(\rho)$ for every $\gamma$
(data processing again), so used directly the family is item 1 and nothing more. The new
use is as an *approximant to the solver's field*: with $W$ from the ensemble,
$$L = \mathrm{tr}(W\rho) + \max_\gamma \lambda_{\min}(H_\gamma - W) = U - \text{(approximation error)},$$
where the error is the smallest $t$ with $H_\gamma + tI \succeq W$ for some $\gamma$, i.e.
how well $W$ can be majorised in the positive-semidefinite order by a field of this family.
Every $\gamma$ gives a proof, so $\gamma$ can be searched freely; evaluating one $\gamma$
costs two matrix logarithms and one smallest eigenvalue at size $400$ — under a second.
A natural parametrisation is $\gamma \propto 2^{\,W + A \otimes I + I \otimes B}$ with local
corrections $A, B$ (about $800$ real parameters at $d = 20$), optimised to raise
$\lambda_{\min}(H_\gamma - W)$; if $\gamma$ could be chosen with $H_\gamma = W + cI$ exactly
it would satisfy the fixed-point equation $\log_2\gamma_B = B + $ const, a Sinkhorn-like
marginal-matching problem whose solvability I do not know [*sketch*: iteration proposed,
existence not proved; the family is a proper subset of all fields — e.g. no $H_\gamma$
equals twice a Bell projector, since that field is infeasible, so exact fitting is
impossible in general].

**Check** [*numerical*]. $d = 2$, random $W$ as before scaled to norm $1.2$ (seed 3); search
gives $e(W) \le -1.1651$. Maximising $\lambda_{\min}(H_\gamma - W)$ over
$\gamma = e^{X}/\mathrm{tr}\,e^X$, $X$ an arbitrary Hermitian $4 \times 4$ matrix ($32$ real
parameters after the redundant parametrisation), by Nelder–Mead from five starts including
$X \propto W$, best of the two sides and their average: $-1.4613$, a gap of $0.296$ bit —
against $0.017$ for the two-copy bound on the same $W$ (Idea 6 check). Either the optimiser
(Nelder–Mead on a nonsmooth objective in $32$ dimensions) is far from the family's best, or
the family is thin. I cannot separate the two with this run, and I say so. The idea's
remaining attractions: zero copy space (it is the only idea here whose cost is completely
insensitive to rank beyond size-$400$ dense algebra), and exactness in the cases item 1 is
exact — for mixtures over locally orthogonal blocks (`waves/algorithm-01-lower.md`,
presolve) it already gives $E_F$ at $\gamma = \rho$, so for *near*-block states a fitted
$\gamma$ is a plausible perturbation of an exact certificate [*guess*].

## Idea 6 — Three copies at low rank: minorants in the purity and the third moment

At rank $r$ the symmetric three-copy space has dimension $r(r+1)(r+2)/6$: $5{,}984$ at
$r = 32$, $45{,}760$ at $r = 64$, and $1.07 \times 10^7$ at $r = 400$ (one vector would be
$0.2$ GB; and the product by a one-body operator, done as a $400 \times 160{,}000$ matrix
product, is $2.6 \times 10^{10}$ operations before orthogonalisation — I count full rank as
out of reach). But half the benchmark suite has rank at most $64$, and there a richer
minorant is available. Write $q_3(\psi) = \mathrm{tr}\,\sigma_A^3$, a three-copy
expectation: $q_3 = \langle\psi^{\otimes 3}|C_A|\psi^{\otimes3}\rangle$ with
$C_A$ the cyclic permutation of the three $A$ systems.

**Statement.** (i) $S_{\min}(q_2, q_3) = \min\{S(p) : \sum p_i^2 = q_2, \sum p_i^3 = q_3\}$
is attained at a vector with at most three distinct nonzero values. (ii) Any affine
$a - b q_2 - c q_3$ below $S_{\min}(q_2, q_3)$ on its domain gives
$e(W) \ge a + \lambda_{\min}\big(({-b\,\mathrm{Swap}_{A,12} - c\,C_A - \mathrm{lift}_3(W)})\big|_{\mathrm{Sym}^3 V}\big)$.
[*sketch* for (i), *proved here* for (ii) given the minorant]

*Sketch of (i).* Lagrange: $\ln p + 2\alpha p + 3\beta p^2 = $ const on the support. The
derivative of the left side is $1/p + 2\alpha + 6\beta p = (6\beta p^2 + 2\alpha p + 1)/p$,
a quadratic over $p$, so it vanishes at most twice; the function is monotone on at most
three intervals, and a horizontal line meets its graph at most three times. The missing
care is at the boundary of the $(q_2, q_3)$ domain (minimisers with some $p_i = 0$ reduce
$d$; and one must confirm the constrained minimum is not approached along a sequence with
changing support size — the domain is compact, so this is bookkeeping, not analysis).
(ii) is the same relaxation as before, one copy deeper. *Note the trade:* at fixed minorant,
three copies *weaken* the relaxation relative to two (a larger symmetric space); the win
must come from the better minorant ($c \ne 0$), and combining with Idea 1's constraints
across copies matters more, not less, as copies increase.

**Cost.** At $r \le 32$ the compressed operator can be built densely (size $\le 6{,}000$;
building it from the full three-copy operator needs care to avoid the $r^3 \times r^3$
intermediate — build in the symmetric basis directly from index triples; sketched, not
implemented by me at that size). At $r = 64$, matrix-free: represent the vector as a
symmetric $64 \times 64 \times 64$ tensor ($262{,}144$ entries unsymmetrised, $4$ MB);
one-body products are three tensor contractions of about $64^4 = 1.7\times10^7$ operations
each — cheaper per step than the $r = 400$ two-copy kernel. The envelope
$S_{\min}(q_2, q_3)$ is a two-dimensional precomputation over three-value families
(multiplicities $m_1 + m_2 + m_3 \le d$; at $d = 20$ about $200$ patterns, each a
two-parameter surface): minutes once, then a table.

**Check** [*numerical*, and it tests the wrong regime — stated plainly]. At $d = 2$ ($r = 4$),
on the $W$ of Idea 5: two-copy bound with the exact $S_{\min}(q_2)$ (Idea 2; at $d = 2$ it
is $S$ itself) $-1.1819$, gap $0.0168$; three-copy with $(b, c)$ on a $25 \times 25$ grid,
$a$ set from a $4001$-point scan of $p = (t, 1-t)$ minus $10^{-3}$ safety: $-1.1782$ at
$(b, c) = (3.5, -1.0)$, gap $0.0130$. A gain of $0.004$ bit where there was almost nothing
left to gain. This shows the construction is correct and the minorant direction helps; it
says nothing about $r = 16$–$64$, where the two-copy relaxation error is larger and the
three-copy error could be larger still. The decisive test — planted ensembles at
$d = 20$, rank $16$ and $32$, two copies versus three with Idea 1's constraints in both —
is the first experiment I would run; I did not run it. [*guess*: net gain at rank $32$ of
the same order as the nonconvexity defect of the $(q_2,q_3)$ envelope, which I also did not
measure.]

## Idea 7 — Reduce pricing to the Schmidt coefficients via the realigned field (proved, and too weak)

**Statement.** Let $W^R$ be the realigned matrix, $(W^R)_{(a,a'),(b,b')} = W_{(a,b),(a',b')}$,
and $\omega = \|W^R\|_{\mathrm{op}}$ its largest singular value. Then for every pure $\psi$
with Schmidt coefficients $\sqrt{p_i}$,
$\langle\psi|W|\psi\rangle \le \omega\,(\sum_i \sqrt{p_i})^2$, and therefore
$e(W) \ge \min_{p \in \Delta_{d-1}} \big[H(p) - \omega(\sum_i\sqrt{p_i})^2\big]$, a problem
in $d - 1 = 19$ variables. [*proved here*]

*Proof.* Write $\psi = \sum_i \sqrt{p_i}\, a_i \otimes b_i$ in Schmidt bases. Then
$\langle\psi|W|\psi\rangle = \sum_{ij}\sqrt{p_ip_j}\,\langle a_i b_i|W|a_j b_j\rangle$ and,
in indices,
$\langle a b|W|a' b'\rangle = \sum W_{(a,b),(a',b')}\,\bar a_{x}\bar b_{y}\,a'_{x'}b'_{y'}$,
which is exactly the bilinear
form of $W^R$ on the two rank-one matrices $|a\rangle\langle a'|$ and $|b\rangle\langle b'|$
read as vectors; both have Frobenius norm $1$, so each term is at most $\omega$ in absolute
value. Sum and optimise. $\square$ (Using all singular values of $W^R$ instead of only the
largest refines the bound — the terms $\langle a_ib_i|W|a_jb_j\rangle$ cannot all saturate
$\omega$ at once — but the refinement needs the same bases for all Schmidt components
simultaneously, which is the original problem; I did not find a proved refinement that
stays in $p$ alone. [*sketch* ends there.])

**Check** [*numerical*]. The inequality held on $200$ random $\psi$ at $d = 3$ (largest
violation $0.0$). On the Idea 1 field ($\omega = 1.53$), minimising over a $201$-point grid
on the simplex: bound $-3.005$ bit, against search $-1.136$ — a gap of $1.87$ bit. Hopeless
as a standalone bound, and the reason is visible: $\omega$ is of the order of $\|W\|$ and
$(\sum\sqrt{p_i})^2$ reaches $d = 20$, so the product swamps $H(p) \le \log_2 20$.
Verdict: do not pursue, except possibly as a far-field bound inside Idea 4 for the region
of *small* $\sum\sqrt{p_i}$ (nearly product $\psi$), where it is the only bound in this note
that is exact in form as $p \to (1, 0, \dots)$ — even there, Idea 1's operator already sees
that region. I include it because the reduction to $19$ variables is the only polynomial
pricing idea I found, and its failure is quantitative, not vague.

## Idea 8 — The PPT relative entropy: a measure below $E_F$ with a finite dual

Let $E_R^{\mathrm{PPT}}(\rho) = \min\{D(\rho\|\sigma) : \sigma \succeq 0,\ \mathrm{tr}\,\sigma = 1,\ \sigma^\Gamma \succeq 0\}$,
with $D$ the quantum relative entropy in bits, $D(\rho\|\sigma) = -S(\rho) - \mathrm{tr}(\rho\log_2\sigma)$
when the support of $\rho$ lies in that of $\sigma$.

**Statement.** $E_F(\rho) \ge E_R^{\mathrm{PPT}}(\rho)$. Moreover the bound has a finite
dual certificate: for any positive definite $\tau$, with $G =$
$\int_0^\infty (\tau + t)^{-1}\rho(\tau + t)^{-1}dt\,/\ln 2$ (the gradient of
$\mathrm{tr}(\rho\log_2\sigma)$ at $\sigma = \tau$),
$$E_R^{\mathrm{PPT}}(\rho) \ge -S(\rho) - \mathrm{tr}(\rho\log_2\tau) - \max_{\sigma\ \mathrm{PPT\ density}} \mathrm{tr}\big(G(\sigma - \tau)\big),$$
and the maximum is the value of a semidefinite programme whose dual asks for a decomposition
$tI - G = P + Q^\Gamma$ with $P, Q \succeq 0$ — checkable by two eigenvalue computations at
size $400$. [*proved here*, modulo joint convexity of $D$]

*Proof.* For the inequality: given an ensemble $\rho = \sum_i p_i P_i$, let $\sigma_i$ be the
dephased state of atom $i$ in its own Schmidt bases,
$\sigma_i = \sum_k \lambda_k |a_k b_k\rangle\langle a_k b_k|$; it is separable, hence has
positive partial transpose. Directly,
$D(P_i\|\sigma_i) = -\langle\psi_i|\log_2\sigma_i|\psi_i\rangle = -\sum_k\lambda_k\log_2\lambda_k
= S(\psi_i)$ (terms with $\lambda_k = 0$ are outside the support and have zero weight).
With $\sigma^* = \sum_i p_i\sigma_i$ (still PPT), joint convexity gives
$D(\rho\|\sigma^*) \le \sum_i p_i D(P_i\|\sigma_i) = \sum_i p_i S(\psi_i)$; minimise over
ensembles. Joint convexity of relative entropy is the one standard input I use without
proof (it follows from operator concavity of log by the same integral trick as Idea 3, but
the two-variable step is longer than this note; flagged, not hidden). For the certificate:
$-\log_2$ is operator convex with the tangent below it (Idea 3's resolvent inequality,
signs flipped), so $-\mathrm{tr}(\rho\log_2\sigma) \ge -\mathrm{tr}(\rho\log_2\tau)
- \mathrm{tr}(G(\sigma-\tau))$ for the displayed $G$; minimise over PPT $\sigma$. The
maximisation of a linear function over PPT densities is an SDP; its dual (weak duality is
elementary: $\mathrm{tr}(G\sigma) = t - \mathrm{tr}(P\sigma) - \mathrm{tr}(Q\sigma^\Gamma)
\le t$ for feasible $\sigma$) gives the checkable form. $\square$

**Cost at $d = 20$.** Finding a good $\tau$ (i.e. approximately solving the primal) by
projected gradient needs, per step, one eigendecomposition for the log ($38$ ms), one for
the gradient (same basis), and projections onto the positive cone and the PPT cone
(two more at size $400$, repeated in an alternating-projection inner loop) — of order a
second per step, hundreds of steps: minutes. The certificate step then needs the SDP dual
solved or at least a good feasible $(t, P, Q)$ found, e.g. by alternating projections onto
the two cones — *sketch*: I implemented neither the certificate nor a reliable primal at
size $400$.

**Check** [*numerical*]. At $d = 2$ I compared against exact $E_F$ from the spin-flip
formula (Wootters, as cited in Statement 16 of `nodes/al-simplex.md`; my implementation
reproduces the Statement-16 Werner values at swap mean $-1$ and $-0.5$ to four decimals,
and $1$/$0$ on Bell/product states). For five Ginibre random states (ranks $2,2,4,4,3$),
$E_F = 0.074, 0.160, 0.061, 0.005, 0.509$ bit. My projected-gradient *upper* estimates of
$E_R^{\mathrm{PPT}}$ (an explicitly PPT-feasible $\sigma$, verified, so its $D$ value is
$\ge E_R^{\mathrm{PPT}}$ and $E_F - D \le$ the true gap) were $0.232$ (optimiser failed;
value above $E_F$, no information), $0.080$, $0.023$, $0.001$, $0.379$: where the optimiser
worked, the true gap $E_F - E_R^{\mathrm{PPT}}$ is at least $0.080, 0.038, 0.004, 0.129$
bit — i.e. already at $d = 2$, on states with $E_F \le 0.51$, this bound misses gold by up
to a quarter of the value. Coherent information ($=\,$catalogue item 1, for comparison)
was below $E_F$ by $0.005$ to $0.21$ bit on the same states. Extrapolation to $d = 20$ is a
*guess*; the direction of the evidence is that single-number and single-measure bounds
plateau well below $E_F$ on generic states, because $E_F$ is not a function of any few
convex quantities — the pricing bounds (Ideas 1–4) are the ones that see the whole field
$W$, all $160{,}000$ parameters of it. Where Idea 8 could still earn its place in a raced
portfolio: states with very small $E_F$ near the PPT boundary (where a relative error, not
$0.05$ bit, is the target) and PPT-entangled states, where catalogue item 2 gives zero and
this gives something, since the minimisation is over PPT states, not over PPT-ness of
$\rho$ itself [*proved here* that it can be positive there in principle: $\rho$ PPT does
not make the minimum zero unless $\rho$ is separable… to be careful: the minimum is zero
iff $\rho$ itself is a PPT density, which PPT-entangled states are — so no, on a
PPT-entangled input this bound is $0$ by taking $\sigma = \rho$. That kills that niche;
the surviving niche is small-$E_F$ NPT states only.]

## Two lines each: routes I checked far enough to reject

- **Sampling / random nets for $e(W)$.** If $g_W(\psi_0) < \ell$, then
  $g_W < \ell + \varepsilon$ on a cap of radius $\varepsilon/L$ ($L$ a Lipschitz constant),
  whose share of the ray space is $(\varepsilon/L)^{2(r-1)}$ [*cited*: cap law,
  `nodes/al-simplex.md` Statement 4]. At $r = 400$, $\varepsilon/L = 0.1$: $10^{-798}$ per
  sample. No failure-probability version survives these numbers; the Gibbs/partition route
  has the same cap volume in it (Statement 7 there). Rejected at $d = 20$; fine at $r \le 8$.
- **Perturbation to an exactly priceable field.** $e(W) \ge e(W_0) - \|W - W_0\|$ with
  $W_0$ in catalogue item 5's family [*proved here*, one line]. The family has about
  $3d^2 = 1{,}200$ parameters against $160{,}000$ for a generic $W$; the distance for a
  generic field is of the order of $\|W\|$ itself, i.e. bits, not hundredths [*guess* on
  the size; the dimension count is exact]. Only for states already near the family, where
  item 5 applies directly.
- **Many-copy regularisation.** $E_F(\rho) \ge \tfrac1n L(\rho^{\otimes n})$ for any lower
  bound $L$, by subadditivity $E_F(\rho^{\otimes n}) \le nE_F(\rho)$ [*proved here* from
  product ensembles]. For $L = $ coherent information the right side is constant in $n$
  (additivity on product states), and for $L = E_R^{\mathrm{PPT}}$ the $n$-copy problem has
  dimension $400^n$. No gain available at $n = 2$ that I can exhibit. Rejected.
- **Squashed entanglement and other extension-based measures.** They sit below $E_F$, but
  their definitions minimise over extensions of unbounded dimension; I do not know a finite
  proved truncation, so I cannot turn any of them into a certificate at $d = 20$. Stated as
  my ignorance, not as a theorem.

## My ranking, and what I would bet on

For generic full-rank states at $d = 20$, gold needs the bound to see the whole field $W$.
Only the pricing ideas do. Among them, my small experiments point one way: the two-copy
relaxation is the loose step, the minorant is not.

| Idea | Status of the mathematics | Evidence | Cost at $d=20$, $r=400$ | Bet |
|---|---|---|---|---|
| 1. Copy-PPT terms | proved here | $+0.073$ of $0.132$ gap, 4 crude rounds, $d=3$ | $\sim 2$–$10\times$ one pricing | **yes — implement with item 6** |
| 2. Exact $S_{\min}(q)$ + branching | proved here | headroom $0.19$ / $0.11$ bit at $d=20$ (scan) | free / $\times$#intervals | **yes — free part at once** |
| 4. Basin + penalty | far half proved; local half sketched | far gain small at honest $\delta$ | Hessians: minutes+, unclear | finishing step only |
| 3. $\tau$-fitted minorant | proved here | no gain in 2 tests; blow-up mode found | same as one pricing | after Idea 1, well-conditioned $\tau$ only |
| 6. Three copies, low rank | sketched | $+0.004$ at $d=2$ (wrong regime) | fine for $r\le64$; impossible at $400$ | yes for the low-rank half of the suite |
| 5. Fitted feasible fields | proved (cited core) | gap $0.30$ at $d=2$, optimiser or family at fault | seconds per $\gamma$ | portfolio member for near-block states |
| 8. PPT relative entropy | proved modulo joint convexity | misses by $\ge 0.13$ bit at $d=2$ already | minutes, certificate sketched | silver at best; small-$E_F$ niche |
| 7. Schmidt reduction | proved here | gap $1.87$ bit at $d=3$ | cheap | no |

Concretely, for the raced portfolio I would build, in order: (1) catalogue item 6 with
Idea 2's tangents (no extra code path, strictly better constants) and Idea 1's
$A$-reduction term optimised by subgradient steps, $W$ re-optimised on the contact affine
space against the tightened price; (2) Idea 1's copy-cut terms as a final polishing pass
with a fixed budget of cuts; (3) at rank $\le 64$, the same stack one copy deeper (Idea 6);
(4) Idea 4 only when the remaining gap is already under about $0.1$ bit. Ideas 5 and 8 run
in parallel lanes of the race for the state classes named above; Idea 7 and the rejected
routes do not run.

Will that reach $0.05$ bit on a generic full-rank state at $d = 20$ in minutes? My honest
answer is: not on the evidence here. The $d = 3$ gap after Idea 1's crude rounds is still
$0.06$ bit, the relaxation error grows with $r$ in every estimate I trust, and none of my
eight ideas has a mechanism that provably keeps the two-copy error small at $r = 400$ —
Idea 1 only makes the ground state *less* unphysical, it does not force it to be a mixture
of condensates. The missing theorem, if there is one, is a quantitative statement that near
the *optimal* field (not a generic one) the two-copy ground state is close to the atom
mixture $\sum_i p_i (\psi_i\psi_i^\dagger)^{\otimes 2}$ — plausible because at the optimum
that mixture nearly saturates the pricing (complementary slackness), and exactly the kind
of statement the contact/Hessian data of `nodes/al-simplex.md` Statements 2–3 might
quantify. Proving or refuting that is, in my view, the highest-value next step for the
prover; the second is the rank-$16$/$32$ two-versus-three-copy experiment of Idea 6. If the
first statement is true with a usable constant, Ideas 1 + 2 + 4 compose into a gold
certificate; if it is false, no two-copy method reaches gold at full rank and the portfolio
should spend its $d = 20$ full-rank time elsewhere.

## On the circle

The house example is the formation of real two-qubit states on
$\mathrm{span}\{|00\rangle, |11\rangle\}$: one Schmidt coefficient, $p = (t, 1-t)$,
$S = h_2(t)$. There Idea 2 is exact ($S_{\min}(q) = S$), Idea 3 reduces to choosing a tangent
point of $h_2$ in the variable $q = t^2 + (1-t)^2$, Idea 7's simplex is the interval
$t \in [0,1]$ and the bound can be drawn against $h_2$ to see the $1.87$-bit failure at a
glance, and Idea 1's copy space is small enough that the partial-transpose constraint can
be imposed in full (a semidefinite programme at size $10$) rather than by cutting planes —
the one case where the whole stack can be checked end-to-end by hand-sized computations.
Ideas 4, 5, 6, 8 say nothing on the circle beyond what they say at $d = 2$ above.

## Is this the natural form?

The note is organised as "minorant, then relaxation", because that is how the error splits
and where my numbers say the loss sits. A more natural form might merge Ideas 1–3 into one
statement — the best bound obtainable from a given set of operators that are nonnegative or
zero on condensates — of which each idea is a choice of generating set. I kept them
separate because their proofs, costs and failure modes differ, and because the merged
statement would hide the one empirical finding I most want the implementers to see: among
those generating sets, the partial-transpose terms are the ones that moved the number.
