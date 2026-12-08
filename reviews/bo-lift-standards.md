# The two standards: bo-lift (wave 2)
Reader: Claude Opus 5.5 (Anthropic), standards reading only. The mathematics was accepted in
`reviews/bo-lift.md` and is not in question here.

Standards: FIXES NEEDED

Line numbers are those of `nodes/bo-lift.tex` as read for this reading. Every term below was
checked against `dictionary.tex` (v3). The reader assumed throughout knows linear algebra,
probability, basic quantum mechanics and what a Fock space is, and nothing else.

**Summary.** The content is right and most of it is elementary. Three things keep it from the
standard. (1) The node has no smallest worked example. The qubit lede (lines 7–10) points at one
and stops. (2) About half the proof text (lines 41–49 and 93–115) reproves `rf-duality`,
Statement 1, nearly line for line. The node's own content is shorter than it looks. (3) The
closing remark finds the better statement and then leaves it unused. Its sharpest form, *the
level is exact exactly when, in the optimal field, the best condensate is a ground state*,
appears nowhere. Both lists follow. Part 2 gives the restated node in full.

---

## 1. Elementary and self-contained

1. **Lines 7–10: the lede has no example and no point.** "Conditional mean $\Tr(ZP)^2$" does not
   say that the outcomes are $\pm1$ and independent given $P$. The last sentence does not say why
   reading a quadratic cost matters. This is also the only candidate for the standard's
   "smallest example", and nothing in it is computed.
   *Repair (replace lines 7–10):* "Take a qubit, $\rho=I/2$ and $f(P)=\Tr(ZP)^2$, and prepare
   two bosons in one random ray $P$. Measure $Z$ on each boson. Given $P$, the two outcomes $\pm1$
   are independent with mean $\Tr(ZP)$, so their product has mean $f(P)$. Averaged over the
   preparation, this gives the cost of the ensemble. The cost cannot be read from $\rho$: the two
   poles give $1$, and any equator law with mean zero gives $0$, which is the roof. A
   bosonic state need not come from a common ray, though. The Dicke state
   $\ket{1,1}=(\ket{01}+\ket{10})/\sqrt2$ also has one-body density $I/2$, and its product of
   outcomes is $-1$ every time. Statement 1 says that the common-ray states reproduce the roof
   exactly. Statement 2 says how to detect, from one matrix, whether the other states can do
   better." (Numbers: $Z\otimes Z$ on $\Sym^2\C^2$ has eigenvalues $1,1,-1$ on
   $\ket{2,0},\ket{0,2},\ket{1,1}$. This is `bo-gap` at $N=2$.)

2. **Lines 15–17 (H2): the representative $K_k$ is called "the" representative, but nothing says
   it is unique.** $H_N$, and with it $L_N^{\rm pol}$, depends on $K_k$. Also, "Constants are
   included by taking $k=1$" is a puzzle for this reader.
   *Repair:* "$K_k$ is unique (`fd-fock`, *Lemma on finite symbols*: the condensate
   expectation is a bijection from matrices on $\Sym^kV$ to polynomials of degree $\le k$), so
   $H_N$ is well defined. A constant $c$ has degree $0$. Since $\Tr P=1$ it also has degree $1$,
   with $K_1=cI_V$, which is why $k\ge1$ costs nothing."

3. **Lines 19–30 and throughout: five words for two dictionary objects.** The node uses
   "probability law", "law", "preparation", "lifted preparation" and "search", and "level" for
   $L_N^{\rm pol}$. None of these is a dictionary term. The dictionary's terms are *ensemble
   measure* and *level minimum*.
   *Repair:* write "ensemble measure $\mu$" in Statement 1. Add once: "Call
   $L_N^{\rm pol}(f;\rho)$ the level-$N$ minimum, or the level. The two searches are the
   minimum over mixtures of condensates and the minimum over all states on $\Sym^NV$, both at
   one-body density $\rho$."

4. **Lines 35–39, step ⟨1⟩1: the claim and the proof do not match, and "by permutation
   symmetry" hides a step.** The claim states one identity. The proof proves that identity and
   then both identities of the statement. The reader also has to supply two facts. First,
   $(K_k)_I$ acts on the particles in $I$, so its expectation is $\Tr(K_k\Gamma_I)$ with
   $\Gamma_I$ the marginal on $I$. Second, a state on $\Sym^NV$ has the same marginal on every
   set of $k$ particles.
   *Repair:* state the claim as all three identities. Add the sentence "A state on $\Sym^NV$ is
   unchanged by permuting particles, so its marginal on any $k$ of them is $\Gamma^{(k)}$, and
   each of the $\binom Nk$ terms has expectation $\Tr(K_k\Gamma^{(k)})$." A shorter route to the
   energy identity: $\Tr(H_N\Gamma_N[\mu])=\int\bra{z;N}H_N\ket{z;N}\,\dd\mu=\int f\,\dd\mu$,
   because $s_N(H_N)=f$ (dictionary, *Hamiltonian of a polynomial cost*). That route needs no
   marginals at all.

5. **Lines 41–49, step ⟨1⟩2: the hardest paragraph in the node, and it is not needed.** The
   claim does not name its "two searches". The reader must supply three things: Carathéodory's
   argument, which is unnamed and compressed into two sentences; why "integrals belong to it by
   approximation" needs the hull to be closed; and that a minimum exists because a linear function
   on a compact set attains it. `rf-duality`, Statement 1, already proves all of this, at more
   length and more clearly. It shows that the hull of the graph is compact, that the roof is
   attained, and that an optimal ensemble has at most $r^2$ rays. Its step ⟨2⟩1 is Carathéodory
   by name.
   *Repair (replace the step):* "By `rf-duality`, Statement 1, the roof is attained by an
   ensemble of at most $r^2$ rays. Its lift has marginal $\rho$ and energy $\roof_f(\rho)$ by
   step ⟨1⟩1. Conversely, every mixture of condensates with marginal $\rho$ is
   $\Gamma_N[\mu]$ for some $\mu\in\mathcal M(\rho)$, so its energy is
   $\int f\,\dd\mu\ge\roof_f(\rho)$."

6. **Lines 52–53, step ⟨1⟩3: "supported on $\Sym^NV$ since the first $N$ factors already lie
   there".** This is true, but the reader cannot see why.
   *Repair:* "$\Sym^{N+1}V\subseteq\Sym^NV\otimes V$, so tracing out the last factor leaves an
   operator on $\Sym^NV$." Alternatively, in dictionary language: $H_{N+1}=\Lambda H_N$ (same
   symbol, `fd-fock`), and the adjoint of $\Lambda$ is the one-slot trace $\Tr_1$.

7. **Lines 58–59, QED of Statement 1: the reader has to fill in the argument.**
   *Repair:* "If $\Gamma$ attains $L_{N+1}^{\rm pol}$, then $\Gamma^{(N)}$ is admissible at level
   $N$ with the same energy, so $L_N^{\rm pol}\le L_{N+1}^{\rm pol}$. Every mixture of
   condensates with marginal $\rho$ is admissible at every level, so
   $L_N^{\rm pol}\le\roof_f(\rho)$."

8. **Lines 62–74: $\succeq$ is undefined, and "matrix chemical potential" is jargon.** The
   reader knows "positive semidefinite" but not the symbol. "Chemical potential" is
   statistical-mechanics vocabulary. "Optimal roof witness" is the dictionary's *optimal
   witness* under another name.
   *Repair:* "$A\succeq B$ means that $A-B$ is positive semidefinite." Keep "chemical potential"
   only as the literature name, after the plain words: "$W$ is the Lagrange multiplier of the
   constraint $\Gamma^{(1)}=\rho$, a one-body external field (physicists: a matrix chemical
   potential)." Use "optimal witness" throughout.

9. **Lines 75–78: "differentiable on the rays" is undefined, and "equivalently, a unique tangent
   plane" is asserted without proof.** The set of rays is not an open subset of a vector space,
   so the reader does not know what differentiable means there. The "equivalently" clause is
   proved nowhere in the node. "Tangent" also says more than what is proved (a unique
   *supporting* plane).
   *Repair:* "Here $f$ is differentiable at a ray $z$ if $t\mapsto f\big((z+tu)/\norm{z+tu}\big)$
   is differentiable at $t=0$ for each $u\perp z$; a polynomial is. In terms of the graph: by
   `rf-duality`, the optimal witnesses are exactly the planes $\sigma\mapsto\Tr(W\sigma)+e(W)$
   that lie below $\roof_f$ on the states of $V$ and touch it at $\rho$. Uniqueness says that the
   graph of the roof has only one supporting plane at $\rho$ within the face of $\rho$. (The
   literature: the subgradient is unique.)"

10. **Line 86 against line 193: two notations for one function.** Line 86 has $|n_z|$ and line 193
    has $y_Z$. Both are the $z$-coordinate of the Bloch vector.
    *Repair:* write $|y_Z|$ on line 86, or add "($n_z=y_Z=\Tr(ZP)$)".

11. **Lines 94–97, step ⟨2⟩1: $m_C$ is "its minimum at $\rho$", but it is not said of what.**
    *Repair:* "$m_C=\min\{\Tr(H_N\Gamma):\Gamma\in C,\ \Gamma^{(1)}=\rho\}$: the level when $C$ is
    all states, and the roof (Statement 1) when $C$ is the hull of condensates."

12. **Lines 103–115, step ⟨2⟩2: the supporting plane is compressed in four places.** First, the
    parenthesis "(the traceless Hermitian matrices times $\R$, where the normal below is taken)"
    reads as a misprint. Second, "the nearest points tend to $(\rho,m_C)$" needs the reason:
    the distance is at most $1/j$. Third, the vertical case stops one line short: the reader must
    take $A=\epsilon H$ to get $\Tr H^2=0$. Fourth, the existence of a nearest point is not
    mentioned. `rf-duality`, steps ⟨2⟩1–⟨2⟩2, contains the same argument with all four points
    written out.
    *Repair:* see Part 2, item B. Prove this lemma once, in a form both nodes can cite. Failing
    that, add: "a nearest point exists by minimising distance over a large closed ball; it lies
    within $1/j$ of $(\rho,m_C-1/j)$; if $H\ne0$ is the horizontal part, then $A=\epsilon H$ gives
    $\pm\epsilon\Tr H^2\ge0$, so $H=0$."

13. **Lines 118 and 125–126, step ⟨1⟩2: two "by symmetry" facts are used without being shown.**
    The first is $\Tr(\Gamma\,\dG(W))/N=\Tr(W\Gamma^{(1)})$. The second is that a condensate's
    adjusted energy is $f-y_W$, which "giving $e(W)$" needs.
    *Repair:* "Each of the $N$ terms $W_i$ of $\dG(W)$ has expectation $\Tr(W\Gamma^{(1)})$. In
    the condensate $\ket{z;N}$ the same count gives $\bra{z;N}\dG(W)/N\ket{z;N}=y_W(z)$, so the
    adjusted energy of a condensate is $g_W(z)$, whose minimum is $e(W)$."

14. **Line 143: "a finite optimal preparation from the first proof" is a vague pointer.** It also
    rests on the "energy is independent of the law" clause of line 43.
    *Repair:* "By `rf-duality`, Statement 1, choose an optimal ensemble
    $\sum_ip_i\delta_{z_i}$ with all $p_i>0$."

15. **Lines 161–176, remark on prior work: undefined terms.** The terms are "PPT" (line 174;
    lines 170–171 describe the operation but never attach the acronym), "relaxation" and "linear
    entropy". Also, the literature name of the node's own relaxation is never given. The
    relaxation keeps a $k$-particle marginal that extends to $N$ bosons. In the literature these
    are bosonic or symmetric extensions, and the setting is the quantum de Finetti theorem;
    `refs/` has Lewin–Nam–Rougerie. The reader needs that name in order to look the topic up.
    *Repair:* "…positivity after transposing the matrix indices of a group of copies (positive
    partial transpose, PPT)…"; "a relaxation is a larger feasible set, which can only lower a
    minimum"; "the linear entropy $1-\Tr\sigma^2$ of the reduced state". Then: "Asking that the
    $k$-particle marginal extend to an $N$-boson state is the bosonic-extension condition of the
    quantum de Finetti theorem (Lewin–Nam–Rougerie, `refs/`)." *Before "New here"* stays, the
    orchestrator should check whether polynomial minimisation over rays by bosonic extensions
    already exists in the literature. I have not checked this, and no file in `refs/` settles
    it.

16. **Lines 182–189, Gram certificate: "occupation basis" is defined only for the qubit, and the
    remark does not say what the certificate certifies.**
    *Repair:* "In the occupation basis $\ket\alpha$, $\abs\alpha=N$ (dictionary, *Counting
    notation*; qubit: $\ket{N-j,j}$)…. The factorisation is a proof that
    $g_W\ge e(W)$ on all rays, written as a sum of squares (the literature's sum-of-squares
    certificate)."

17. **Lines 192–199, Check: the example is engineered, and the node does not say so.**
    $f=1-y_Z^2+y_W+\tfrac12$ is built so that $W$ is the optimal witness. The residual is the
    level-$N$ operator of $1-y_Z^2$, which is diagonal in the occupation basis; that is why only
    "diagonals" are listed. "Field bound" means the dual value. The node checks only a case where
    the level is exact. The failing case is item 1's example.
    *Repair:* "The cost is built so that $f-y_W=\tfrac32-y_Z^2$, whose minimum $e(W)=\tfrac12$ is
    at the poles. The residual is then the level-$N$ operator of $1-y_Z^2$, diagonal in the
    occupation basis, with the entries below. All are nonnegative, so the level is exact. The
    pole mixture costs $1=\Tr(W\rho)+e(W)$, the dual value."

18. **Lines 201–203: stale paragraph.** The proposed entry *Gram certificate* is already in
    dictionary v3. Delete the paragraph.

---

## 2. The statement from the Book

**A. The better statement exists, and the node's own closing remark finds it.** The main result
is not "a dual exists". It is the following. *For a fixed field the roof and the level minimise
the same adjusted energy, the roof over condensates and the level over all bosonic states. The
level is exact exactly when, in the optimal field, the best condensate is a ground state.* In
physics language: the level is exact exactly when mean-field (Hartree) theory is exact for the
Bose gas in the optimal external field. The gap is bounded by the Hartree energy minus the
ground-state energy in that field. This is the reading that NORTHSTAR step 4 asks for, and it is
exactly how `bo-twobody` works: its step ⟨1⟩2 bounds ground minus Hartree by $t(K_2)/(N-1)$. The
restated node:

> **Notation.** For Hermitian $W$ on $V$ let $G_N(W)$ be the operator on $\Sym^NV$ whose
> condensate expectation is $g_W=f-y_W$. It is unique by `fd-fock` (*Lemma on finite symbols*),
> and it equals $H_N-\dG(W)/N$.
>
> **Statement 1 (condensates reproduce the roof; all bosons relax it).** For every ensemble
> measure $\mu$, $\Gamma_N[\mu]^{(1)}=\int P\,\dd\mu$ and $\Tr(H_N\Gamma_N[\mu])=\int f\,\dd\mu$.
> Hence $\roof_f(\rho)$ is the least energy of a mixture of condensates with one-body density
> $\rho$, and $L_N^{\rm pol}\le L_{N+1}^{\rm pol}\le\roof_f$.
>
> **Statement 2 (two duals, one word apart).** Both maxima are attained, at fields on $V$:
> $$\roof_f(\rho)=\max_W\big\{\Tr W\rho+\min_z\bra{z;N}G_N(W)\ket{z;N}\big\},\qquad
>   L_N^{\rm pol}(f;\rho)=\max_W\big\{\Tr W\rho+\lambda_{\rm low}(G_N(W))\big\}.$$
> The first inner minimum is $e(W)$, the Hartree energy. The second is the ground-state energy.
>
> **Statement 3 (the gap and the exactness test).** For every optimal witness $W_*$,
> $$0\le\roof_f(\rho)-L_N^{\rm pol}(f;\rho)\le e(W_*)-\lambda_{\rm low}(G_N(W_*)).$$
> The level is exact if and only if some optimal witness makes the right side zero, that is,
> $G_N(W_*)\succeq e(W_*)I$: some best condensate is a ground state. For a differentiable cost,
> the optimal witness on $V$ is unique up to $cI_V$, and "some" becomes "every".

Proofs, in the new order:
- Statement 1: item 4's one-line route for the identities, and item 7 for the ordering.
  Attainment is cited from `rf-duality`. Carathéodory and compactness disappear from this node.
- Statement 2: the first formula is `rf-duality`, Statement 1, rewritten with the symbol of
  $G_N(W)$. The second is the same lemma applied to all bosonic states (item B).
- Statement 3: the gap bound is weak duality at $W_*$. Insert $W_*$ in the second formula and
  use $\roof_f=\Tr W_*\rho+e(W_*)$. That is one line, and it holds for *every* optimal witness,
  so it does not need uniqueness. The current text says "for the optimal roof witness $W_*$" as
  if it did. The bound gives the "if" direction of the test at once, which replaces the
  "Conversely" half of step ⟨1⟩3. "Only if" is the existing argument: the attaining level field
  is roof-optimal when the level is exact. "Every" is step ⟨1⟩4.

The structural point: the gap bound comes first, and the test follows from it. In the current
node the bound appears last, as an afterthought (lines 80–83 and 157–158). The current proof of
Statement 2 runs to about 65 lines. This version needs about 20, plus the lemma of item B.

**B. Prove the supporting-plane lemma once, and cite it twice.** Lines 93–115 repeat the
nearest-point argument of `rf-duality`, steps ⟨2⟩1–⟨2⟩2, with the same projection, the same
limiting normal and the same exclusion of vertical planes. The common lemma:

> **Fixed-average duality.** Let $C$ be a compact convex set, $\Phi$ an affine map from $C$ onto
> the states of $V$, and $E$ an affine real function on $C$. Then
> $$\min_{x\in C,\ \Phi(x)=\rho}E(x)=\max_{W\ \text{on}\ V}\Big\{\Tr W\rho+\min_{x\in C}\big(E(x)-\Tr W\Phi(x)\big)\Big\},$$
> and the maximum is attained whenever $\rho$ has full rank on $V$.

The roof is the case where $C$ is the ensemble measures (or the hull of the graph) and $\Phi$ is
the barycentre. The level is the case where $C$ is the states on $\Sym^NV$ and $\Phi$ is
$\Gamma\mapsto\Gamma^{(1)}$. The lemma belongs in `rf-duality`, or in a short node of its own,
and `bo-lift` cites it. Then "two lines that differ in one word" is visible in the proofs as well
as in the statements: they differ in the choice of $C$. This also settles the header's remark
that Statement 2 "reproves the roof dual". It should cite that dual instead.

**C. The uniqueness of the optimal witness belongs to the roof, not to the bosons.** Step ⟨1⟩4
uses no boson. It is a statement about $\roof_f$ at $\rho$: for a differentiable cost the
supporting plane is unique. The dictionary entry *Witness* already credits it to `bo-lift`,
which is the wrong home: a reader looking for facts about roofs will not search the boson
nodes. Move it to `rf-duality` or `rf-flat` as a lemma (its proof is the present step ⟨1⟩4,
unchanged), keep the $|y_Z|$ counterexample there, and cite it from Statement 3. I recommend
this but it is not a blocker: the result is correct where it stands.

**D. Is the closing remark "Is this the natural form?" right?** In substance, yes. It finds
the two-line form of A, and it correctly says that uniqueness is what turns "some" into
"every". Four corrections:
1. It describes the better form but does not adopt it. The statements should be rewritten to
   it, as in A, and the remark should then say why this is the form: same adjusted energy,
   condensates against all states, Hartree against ground state.
2. "Is the symbol of a positive operator at level $N$" is right only because a function in
   $\mathcal P_N$ is the symbol of exactly one operator at level $N$ (`fd-fock`, *Lemma on
   finite symbols*). Without that, the phrase reads as "some positive operator has this
   symbol". Cite the lemma and write "the unique operator at level $N$ with this symbol is
   positive semidefinite".
3. "Is the form in which `bo-twobody` uses the criterion" is true in content but not in the
   files. `bo-twobody` cites only Statement 1 (its header, line 2) and re-derives the gap bound
   inline (its step ⟨1⟩3). Once Statement 3 exists, `bo-twobody` ⟨1⟩3 should cite it.
4. "The uniqueness of $W_*$ is the differentiability of the roof along the face of $\rho$" says
   "differentiability" where what is proved is a unique supporting plane. For convex functions
   the two are equivalent, but nothing in the repo proves that. Say "unique supporting plane"
   (item 9).

The remark's last paragraph (lines 216–220) is prose about what the observable reads. It adds no
formulation and can go once A is in place.

**E. What is already right.** Statement 1's content is the right first lemma. The $|y_Z|$
counterexample and the sentence on ambient witnesses (lines 85–90) are exactly the right
hypotheses, stated where a reader needs them. The Gram-certificate remark connects the test to
sums of squares in two lines. Apart from the duplicated supporting-plane argument (B), the proofs
use only tools a reader from the stated background can follow.
