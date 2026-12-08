Standards: FIXES NEEDED

Reader of `nodes/bo-lastparticle.tex`, two standards only. Reviewer: Claude Opus 5.5. I read
`CLAUDE.md`, `NORTHSTAR.md`, `dictionary.tex` (v3), the node and `reviews/bo-lastparticle.md`.
Line numbers refer to the node as it stands (271 lines). The mathematics is accepted and not in
question. I checked the few formulas I propose below by hand; they are marked as checked or not.

In short: a reader with the stated background can follow almost all of it. The stumbles are small
and local, except for one: the imported channel bound (Chiribella) appears with no example. The
Book verdict is the one that calls for a restatement. Stated for a **pure** input, the construction
needs no conditional states, no measurable choice and no rule for measuring one part of a joint
state. The mixed case follows by mixing, and two thirds of the setup goes away. The bounds also
take a one-parameter form.

## 1. Elementary and self-contained

1. **Lines 6–12, the opening example stops one sentence short.** It shows that the mean is exact,
   but not the second identity, the size of the error, or why one would not measure every particle.
   All of this is visible on the Bloch sphere. Repair, to append after line 10: "On the Bloch
   sphere, $w$ is the mirror image of $z$ in the equatorial plane: $(x,y,z)\mapsto(x,y,-z)$. So
   $\operatorname{dist}(P_w,P_z)^2=1-\Tr P_wP_z=z^2$, the squared height of $z$, and its mean is
   $1/3=\theta_2$. The pair is not reproduced: $w$ is uniform, so $\Gamma_2[\mu]=I_{\Sym^2V}/3$,
   at trace distance $4/3$ from the Bell pair. Had we measured both qubits with
   $3P_z^{\otimes2}\dd\nu$, the reported ray would have mean $(2\Gamma^{(1)}+I)/4$. That is right
   here by symmetry, but for $\ket{00}$ it gives $(3\ket0\bra0+\ket1\bra1)/4$ instead of
   $\ket0\bra0$." (Checked: $\braket{w|z}=2ab$, $|2ab|^2=x^2+y^2$, and $\E z^2=1/3$ for the
   uniform sphere. The last sentence is Lewin–Nam–Rougerie (2.8), quoted in lines 212–213, at
   $N=r=2$.) Also harmonise the example with the proof: here the *second* qubit is kept, while the
   proof (line 62) keeps the *first* factor.

2. **Lines 14–15, H1: $V$ is arbitrary, but the dictionary fixes $V=\supp\rho$ and $r=\dim V$.**
   Repair: "Let $V$ be any space of finite dimension $r\ge1$ (in the energy statement, the support
   of $\rho$ as in the dictionary)."

3. **Lines 20–23, the statement uses two notions that the proof introduces only later.** "Measure $M$
   of the $N$ bosons" and "the conditional state of the remaining particle" come before both are
   defined (lines 62–72). Repair, in the statement: "A symmetric vector of $V^{\otimes N}$ is
   symmetric in its last $M$ factors, so $\Sym^NV\subset V\otimes\Sym^MV$. Measuring those $M$
   particles with $D_MP_z^{\otimes M}\dd\nu(z)$ gives an outcome $z$ of density
   $p(z)=\Tr S(z)$ against $\nu$, and leaves the first particle in the state $S(z)/p(z)$, where
   $S(z)=D_M(I_V\otimes\bra{z;M})\,\Gamma\,(I_V\otimes\ket{z;M})$." This partial matrix element
   needs no decomposition of $\Gamma$. With the pure-state form of item B below, the whole item
   disappears.

4. **Lines 42 and 56, "effect", "total effect".** This is measurement jargon, and the dictionary's
   *Measurement* entry does not use the word. Repair: "the matrices
   $D_m\int_BP_z^{\otimes m}\dd\nu$ of the events $B$ are positive and add up to the identity."

5. **Lines 43–44, "normalised occupation $\alpha$" and $z^\alpha$.** The dictionary defines
   occupation vectors only for a qubit, and it does not define $z^\alpha$. Repair: "$\ket\alpha$ is
   the normalised symmetrisation of $e_1^{\otimes\alpha_1}\otimes\cdots\otimes e_r^{\otimes\alpha_r}$
   (in Fock language, $\alpha_i$ bosons in mode $i$), and $z^\alpha=\prod_iz_i^{\alpha_i}$."

6. **Lines 45–46, "independent phase changes … kill all off-diagonal entries".** This is one clause
   short. Repair: "Replacing $z_i$ by $e^{\ii\varphi_i}z_i$ does not change $\nu$. It multiplies the
   $(\alpha,\beta)$ entry by $e^{\ii(\beta-\alpha)\cdot\varphi}$, so that entry vanishes unless
   $\alpha=\beta$."

7. **Lines 47–52, the factorisation is never written.** The step uses
   $\E|g^\alpha|^2=\E\norm g^{2m}\,\E|z^\alpha|^2$, and the text says only "the radius is
   independent of the direction". Repair: write that equation. Then
   $\E|z^\alpha|^2=\alpha!/(m!D_m)$ and the diagonal entry is $(m!/\alpha!)\E|z^\alpha|^2=1/D_m$.

8. **Lines 62–63, "View the last particle as the first displayed factor".** Last and first in one
   sentence. Repair: "Write $\Sym^NV\subset V\otimes\Sym^MV$. The first factor is the particle we
   keep."

9. **Lines 68–72, "the rule for a measurement on one factor of a joint state", with a forward
   reference to ⟨1⟩3.** The reader has to accept the rule on trust. Repair, one line on the spot:
   "Measuring $B$ on the kept particle together with the outcome gives the joint expectation
   $\Tr[\Gamma(B\otimes D_MP_z^{\otimes M})]\dd\nu(z)=\Tr(BS(z))\dd\nu(z)$." Item B removes the
   need for it.

10. **Lines 81 and 83, "testing with $B$", "testing the conditional mean with $Q$".** This is jargon.
    Repair: "taking $\Tr(B\,\cdot)$ of both sides for every Hermitian $B$".

11. **Lines 89–90, "the support in H1".** Repair: "because $\Gamma$ acts on $\Sym^NV$,
    \eqref{eq:bolp-resolution} at $m=N$ gives $D_N\int\bra{z;N}\Gamma\ket{z;N}\dd\nu=\Tr\Gamma=1$."

12. **Lines 30 and 95–98, definitions that are already in the dictionary.** The dictionary (v3) now
    has *Norms* and *Diamond norm*, and rule 3 says a node does not redefine either. "Operation"
    (line 93) is defined nowhere. Repair: "$U_{M,j}$ and $T_{M,j}$ are linear maps from operators
    on $\Sym^MV$ to operators on $V^{\otimes j}$; $\norm{\cdot}_\diamond$ is the dictionary's
    diamond norm." Delete the definition at lines 95–98 and the one in line 30.

13. **Lines 99–104, the one imported result has no smallest example.** Eq. (bolp-channel) carries
    every rate in the node. The reader cannot check it and gets no picture of what it says.
    Repair, two sentences after the display: "This is the only result taken from outside. For one
    qubit and $j=M=1$, $U_{1,1}$ is $X\mapsto(X+\Tr X\,I)/3$. On a Bell pair with the other half
    as the auxiliary system, the difference of the outputs is $\tfrac23\Phi-\tfrac16I$, of trace norm
    $1$, against the bound $4(1-1/\sqrt2)\approx1.17$." (Checked by hand:
    $\int P_z\otimes P_z\,\dd\nu=(I+\mathrm{SWAP})/6$ for a qubit. The eigenvalues are $1/2$ once
    and $-1/6$ three times.)

14. **Lines 105–109, Chiribella's notation table and the arXiv heading anomaly.** These help someone
    checking the source, and they interrupt the proof for everyone else. Repair: move them to the
    remark on prior results (line 207 on). In the proof, keep only "Chiribella (2010), Thm. 3,
    Eq. (13), with his full trace norm; translation in the remark."

15. **Lines 131–132, a fact used before it is justified.** The text says "tensoring with $P$
    preserves the norm", which is $\norm{A\otimes B}_1=\norm A_1\norm B_1$. The justification comes
    24 lines later (155–156). Repair: move the sentence "The trace norm of a tensor product is the
    product of the trace norms, since its singular values are pairwise products" to line 131.

16. **Line 145, "apply with $j=k$ to the marginal $\Gamma^{(M)}$".** The reader needs to see why
    $A$ is that channel's output. Repair: "The law of $z$, $D_M\bra{z;M}\Gamma^{(M)}\ket{z;M}\dd\nu$,
    depends on $\Gamma$ only through $\Gamma^{(M)}$, so $A=U_{M,k}(\Gamma^{(M)})$, while
    $T_{M,k}(\Gamma^{(M)})=\Gamma^{(k)}$."

17. **Lines 187–189, "a minimiser $\Gamma$ at $\rho$", "the feasible slice".** Repair: "Take a
    state $\Gamma$ on $\Sym^NV$ with $\Gamma^{(1)}=\rho$ and $\Tr(H_N\Gamma)=L_N^{\rm pol}(f;\rho)$.
    It exists because the states with first marginal $\rho$ form a closed, bounded set of matrices,
    and the set is not empty: it contains the lift of a spectral decomposition of $\rho$."

18. **Line 180, $\min_{c}\norm{K_k-cI}_{\rm op}$.** Lines 201–202 show that this is half the
    spread of the eigenvalues. Say that in the statement:
    "$\le\tfrac b2\,(\lambda_{\max}(K_k)-\lambda_{\rm low}(K_k))$", using the dictionary's
    $\lambda_{\rm low}$ (not $\lambda_{\min}$, which is reserved for $\rho$).

19. **Lines 251–254, "Proposed dictionary entries".** Stale: dictionary v3 has merged both entries.
    Delete the paragraph.

20. **Nit, lines 232–236.** "Quadrature in the populations", "Gauss points": a numerical paragraph
    may use them, but one gloss helps ("integrals over $|z_i|^2$ computed by Gauss–Legendre rules
    with 64, then 128, nodes").

## 2. The statement from the Book

The construction is the right one, and the exact identities are the real content. The proof is
correct and mostly forced. The statement and setup are heavier than the idea, for two reasons.

**A. State it for a pure input; get the mixed case by mixing.** The node's own measurable choice
(lines 73–76) has exactly the law of "draw a component $\Psi_a$ with probability $t_a$, then round
$\Psi_a$". Both identities are linear in $\Gamma$ and $\mu$, and $e_k$ is convex. The statement
then becomes:

> **Statement (Keep the last particle).** Let $\Psi\in\Sym^NV$ be a unit vector, $N\ge2$, $M=N-1$.
> For a ray $z$ put $v(z)=(I_V\otimes\bra{z;M})\Psi\in V$. Draw $z$ with density
> $D_M\norm{v(z)}^2$ against $\nu$, and let $w$ be the ray of $v(z)$. Then the law $\mu$ of $w$
> has $\int P_w\,\dd\mu=\Gamma^{(1)}$ and $\E\operatorname{dist}(P_w,P_z)^2=\theta_N$, and the
> marginal bounds hold. For a mixed $\Gamma=\sum_at_a\ket{\Psi_a}\bra{\Psi_a}$, take
> $\mu=\sum_at_a\mu_{\Psi_a}$. All of this still holds, since the two identities are linear and
> $e_k$ is convex.

The proof of both identities is then three lines:
$\int P_w\,\dd\mu=D_M\int\ket{v(z)}\bra{v(z)}\dd\nu=\Tr_M\ket\Psi\bra\Psi=\Gamma^{(1)}$ by
\eqref{eq:bolp-resolution} at $m=M$. Next, $\norm{v(z)}^2\Tr(P_zP_w)=|\braket{z|v(z)}|^2=|\braket{z;N|\Psi}|^2$,
whose $D_M\,\dd\nu$-integral is $D_M/D_N$ by \eqref{eq:bolp-resolution} at $m=N$. (Checked.)
The crux identity of ⟨1⟩3 becomes
$(\mathrm{id}_V\otimes U_{M,j})(\ket\Psi\bra\Psi)=D_M\int\ket{v(z)}\bra{v(z)}\otimes P_z^{\otimes j}\dd\nu=\E[P_w\otimes P_z^{\otimes j}]$,
with no conditioning. This change deletes lines 21–23 (any measurable choice; $\mu$ depends on it),
lines 61–78 (decomposition, conditional state, the measurement rule, measurability) and line 109–110
("decomposing a mixed input…"). It also removes items 3, 8 and 9 of list 1. No proof shows that
the generality "any measurable decomposition of the conditional state" is needed. Keep it as one
sentence in the closing remark: "only $\E(P_w\mid z)$ enters the proofs".

**B. Give the bounds one parameter.** With $x=r(k-1)/(N-1)$, and using
$\theta_N=(r-1)/(N+r-1)<r/(N-1)$ (checked):
$$e_k\le2(x+\sqrt x)\quad(1\le k\le N),\qquad e_k\le6kx\quad(k<N).$$
The first follows from \eqref{eq:bolp-growing}. The second follows from \eqref{eq:bolp-fixed},
since $2k(k-1)\theta_N+4rk(k-1)/M\le6rk(k-1)/M$. The sharp forms with $a_j$ and $\theta_N$ move to
the proof. This drops the cap $\min\{2,\cdot\}$ (every trace distance of states is at most 2), the
plan's weaker form (lines 37–38), and "in particular $e_1=0$", which is $x=0$. The cost is a
factor of at most $\sqrt{r/(r-1)}\le\sqrt2$ on the root term, and similar on the other; the
advisor may prefer $2x+2\sqrt{(k-1)\theta_N}$. The energy statement becomes "gap
$\le\tfrac12(\lambda_{\max}-\lambda_{\rm low})(K_k)\cdot\min\{2(x+\sqrt x),\,6kx\}$", the second
entry for $k<N$.

**C. Organise the proof around the idea.** The measured ray $z$ predicts the marginals; that is
the imported estimate. The kept ray $w$ has the right mean. The two are coupled at mean-square
cost exactly $\theta_N$. Suggested steps:
- ⟨1⟩1: the resolution of the identity.
- ⟨1⟩2: the two identities (the coupling).
- ⟨1⟩3: one application of Chiribella, stated once for $j\le M$ with an auxiliary system. It gives
  both $\norm{J_1-\Gamma^{(k)}}_1\le a_{k-1}$ and $\norm{A-\Gamma^{(k)}}_1\le a_k$. At present the
  second is re-derived in ⟨1⟩4⟨2⟩1.
- ⟨1⟩4: two ways to move from $z$ to $w$. Crudely, replace $k-1$ copies, which gives the $\sqrt{}$
  bound. Finely, use the second-order expansion, which gives the $k^2$ bound.

The reader then sees one imported estimate used twice, and one exact identity used twice.

**D. Optional, a proof of ⟨1⟩1 without Gaussians.** $X=\int P_z^{\otimes m}\dd\nu$ commutes with
every $U^{\otimes m}$. Take an orthonormal basis with $e_1=u$, and phases on $e_2,\dots,e_r$. These
fix $\ket{u;m}$, and the only vectors of $\Sym^mV$ they fix are its multiples, so
$X\ket{u;m}=\lambda\ket{u;m}$, with $\lambda$ independent of $u$ by invariance. Condensates span
$\Sym^mV$: a $\Phi$ orthogonal to all of them makes the polynomial
$\sum_\alpha\sqrt{m!/\alpha!}\,\bar u^\alpha\Phi_\alpha$ vanish identically. So $X=\lambda I$, and
taking the trace gives $\lambda=1/D_m$. The length is about the same as the Gaussian proof. It
avoids moments of Gaussians, at the price of the spanning fact. Either is acceptable.

**E. The energy statement** is the right corollary, at the right length. Nothing to change beyond
items 17–18 and B.

**F. The closing remark, "Is this the natural form?"** It is essentially right: it names the two
rays, says which bound comes from where, and asks the right open question,
$e_k\le C\,rk/N$, supported by the numerics. Three corrections:
1. In the combined minimum (lines 262–264), the third entry is valid only for $k<N$, because $a_k$
   needs $k\le M$. Say so.
2. "Middle Dicke states give $Ne_k/k\approx1$ up to $k=N/2$" overstates the evidence. The review
   tested $k=N/2$ only at $N=8$, where the value was $0.845$; at $N=64$ it tested only up to $k=8$.
   Write "up to $k=N/2$ at $N=8$, and $k\le8$ at $N=64$".
3. The remark should say what the natural form is now, not only what is open: the pure-state
   rounding of A, read as a coupling of two laws. The law of $z$ approximates the marginals and has
   the wrong mean. The law of $w$ has the exact mean. The coupling cost is exactly $\theta_N$, the
   same for every input.

   One possible route to the $rk/N$ form, which I have not checked: the
   measure-and-prepare map on symmetric inputs has an exact expression as a mixture of
   symmetrised "keep $i$, fill the rest with $I$" terms. With it, the first-order term
   $\sum_iJ_i-(k-1)A-\Gamma^{(k)}$ could be computed exactly instead of bounded term by term. The
   $k$-fold triangle inequality in the QED step is where the extra factor $k$ enters.
