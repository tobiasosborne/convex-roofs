---
title: "Referee report: is formation additive for two qubits?"
doc: "report"
status: "draft"
status_note: "(referee report on two unrefereed preprints; nothing here is accepted)"
date: "2026-12-11"
author: "Claude Opus 5.5, referee for wave 6 (task waves/wave-06-tasks/referee-dong.md)"
source: "explore/two-qubit-cost/referee.md"
---

## The question and the answer in brief

Two preprints from the autumn of 2026 say that for two qubits, preparing many copies together
saves nothing: the entanglement cost $E_C$ equals Wootters' entanglement of formation $E_F$.

- **Dong, Song, Ye, Adesso and Wang** (arXiv:2611.40180v1) claim this for *every* two-qubit state.
  They prove something stronger, Theorem 1, Eq. (3): a qubit pair can be split off from any
  finite-dimensional remainder, and the formation of the whole is at least the pair's formation
  plus the remainder's.
- **Fang** (arXiv:2610.00187v1) claims it for Bell-diagonal states (Theorem 7, Eq. (40)) and,
  more generally, for states whose negativity equals their concurrence (Proposition 6). The proof
  goes through a logarithmic-Sobolev inequality. That inequality has to hold for many copies with
  the same constant, which Fang imports from Dong, Gao, Ou, Yao and Zhou (arXiv:2606.17729v3,
  Theorem 3.14).

**Verdicts.**

| result | verdict |
|---|---|
| Dong et al., Theorem 1 and its consequence $E_C=E_F=W(C)$ | **checked except for named steps** |
| Fang, Theorem 7 (Bell-diagonal states) | **checked except for named steps** |

For Dong et al. the named steps are two published inputs I did not re-prove. One is Hanner's
inequality for Schatten norms (Heinävaara, Corollary 1.1). The other is the Ruskai–Szarek–Werner
normal form of qubit channels with two Kraus operators. Both are checked numerically here. Besides
these, the proof uses only standard results that I read in their local copies (Wootters' formula,
the Horodecki separability criterion for two qubits, Hayden–Horodecki–Terhal). Every
other step I followed line by line and found correct. That includes the derivative at $p=2$, the
two-qubit Lemma 1 with all its degenerate cases, the rank reduction and Lemma 2.

For Fang the named step is the imported Theorem 3.14 of Dong–Gao–Ou–Yao–Zhou, which is itself an
unrefereed preprint. Its proof there is a three-sentence remark. I reconstructed it, but it
rests on King's norm compression for $2\times 2$ block matrices at real exponents, which is
published but not fetched. It also rests on two results inside that preprint that I read but did
not re-prove. One comparison step in Fang, attributed to Beigi–Datta–Rouzé, I proved myself in
the summed form Fang uses. The per-operator form one might read into it is false; a
counterexample is in Section [-@sec-fang].

I found no gap and no error in either paper. No numerical test came out on the wrong side. The
two proofs are independent of each other: Dong et al. never use a semigroup, and Fang never uses
Hanner's inequality.

**The sentence our documents may use about two qubits** (as strong as the verdict allows and
no stronger):

> For two qubits, formation is additive with any finite-dimensional partner, so entanglement cost
> equals Wootters' formation, $E_C=E_F=W(C)$. This is the claim of the preprint of Dong, Song, Ye,
> Adesso and Wang (arXiv:2611.40180, not refereed). Our referee checked its proof step by step and
> found no gap. Two published inputs were checked only numerically: Hanner's inequality for
> Schatten norms and the Ruskai–Szarek–Werner normal form. For Bell-diagonal states an
> independent proof is given by Fang (arXiv:2610.00187, not refereed). It rests on a
> tensorization theorem in a third preprint (arXiv:2606.17729, Theorem 3.14), whose proof our
> referee reconstructed but did not check in full.

This is a cited result, checked by us. It is not a result proved in this repository. It should
be cited as a preprint, with this report as our check, and never marked *accepted*.

**On the house example** (real states on $\mathrm{span}\{00,11\}$, see [rb-formation]{.node} and
[qb-formation]{.node}): nothing new. Vidal, Dür and Cirac proved additivity with every partner
for all states supported on $\mathrm{span}\{|00\rangle,|11\rangle\}$ in 2002 (local copy,
Example 1, Eqs. (7) and (12)–(16)). That paper is refereed. Both preprints reproduce it; details in
Section [-@sec-house].

## How the claims were checked

Each step below carries one of three marks.

- *verified*: I followed or redid the argument by hand.
- *cited*: it rests on a source I name. I say whether I read it locally.
- *numerical*: floating-point tests only. Sizes, seeds and tolerances are given, and the data
  file is named.

All code is in `scratch/referee-dong/`. Each script's header states the question and the exact
command, and its numbers are in `scratch/referee-dong/out/<script>.json`. The data live under
`scratch/` because this task could write only there. None of it is certified: floating point
throughout, no exact arithmetic.

A *gap* in a test is the larger side minus the smaller side of the inequality being tested,
as the paper states it, so a negative gap would be a counterexample. The concurrence is computed from square roots of
eigenvalues. It carries rounding noise of about $10^{-8}$ near low-rank states (measured:
$1.6\cdot 10^{-8}$ on exactly known cases), so gaps above $-10^{-8}$ count as zero.

## 1. Dong et al.: the chain of the proof {#sec-dong}

### The picture

Alice holds qubit $A_1$ and a remainder $A'$; Bob holds $B_1$ and $B'$. Start with a pure global
state. Alice measures her qubit along some axis, Bob his. For each of the four outcomes the
remainder $A'B'$ is left in a pure state, so these four states form a way of preparing the
remainder's mixed state. Their average entanglement is at least $E_F(\rho_{A'B'})$. So it is
enough to show that the measurement *loses* at least $E_F(\rho_{A_1B_1})$ of entanglement on
average:
$$
\Delta \;=\; S(\rho_{A_1A'}) - \sum_{xy} p_{xy}\, S(\rho^{xy}_{A'}) \;\ge\; E_F(\rho_{A_1B_1}).
$$
The proof finds measurement axes for which this holds, in two moves.

1. **A four-block entropy estimate.** Choose axes that are *unbiased*: each qubit's outcome is a
   fair coin. Then the loss is at least $W(|t|)$, where $t$ is the correlation of the two outcomes
   and $W$ is Wootters' function. This is Eq. (S11). It comes from a matrix-norm inequality
   (Hanner's) differentiated at exponent 2.
2. **A two-qubit lemma.** For every two-qubit state there are unbiased axes whose correlation is
   at least the concurrence, $|t|\ge C$ (Lemma 1, Eq. (S12)). Since $W$ increases,
   $W(|t|)\ge W(C)=E_F$.

Mixed global states follow by averaging. Applied to a product $\rho\otimes\sigma$, the theorem gives
$E_F(\rho\otimes\sigma)=E_F(\rho)+E_F(\sigma)$. With $\sigma=\rho^{\otimes(k-1)}$ this gives
$E_F(\rho^{\otimes k})=kE_F(\rho)$, and so $E_C=E_F$.

### Step by step

| # | step (supplement of arXiv:2611.40180v1) | status |
|---|---|---|
| 1 | Coefficient matrix $V$, branch probabilities, loss $\Delta(V)$, Eqs. (S2)–(S3) | verified (definitions; the branch states form an ensemble of $\rho_{A'B'}$) |
| 2 | Split $V=U+Q$ into even and odd blocks; $U-Q=Z_dVZ_e$ has the singular values of $V$, Eq. (S4) | verified |
| 3 | Hanner's inequality in Schatten classes, $p\ge 2$, Eq. (S5) | **cited**: Heinävaara, arXiv:2310.03227v1, Corollary 1.1 (with Corollary 1.5 for general complex matrices). Statement read; proof not read; published in Invent. Math. 239 (2025) per Dong's reference [14]. **numerical**, see below |
| 4 | Right derivatives at $p=2$, Eq. (S6), and the entropy inequality (S7) | verified by hand, including the three boundary cases ($p_e=p_o$; $p_e$ or $p_o=0$; zero singular values). **numerical** |
| 5 | Direct-sum entropy formula, Eq. (S8) | verified |
| 6 | Unbiased axes give $p_{00}=p_{11}=(1+t)/4$, so $\Delta\ge W(\lvert t\rvert)$, Eqs. (S9)–(S11) | verified. **numerical** |
| 7 | Lemma 1, first part: transverse axes at azimuths $\phi,\theta$ reach $\lvert t\rvert=2(\lvert z\rvert+\lvert w\rvert)$ with $z=\omega_{00,11}$, $w=\omega_{01,10}$ | verified |
| 8 | Lemma 1, rank $\le 2$: the filter $J$ and the identity $\omega=(F\otimes I)J(F\otimes I)^\dagger$, Eq. (S13); homogeneous concurrence scales by $\lvert\det F\rvert$, Eq. (S16) | verified. **numerical** |
| 9 | Normal form of a qubit channel with at most two Kraus operators, $D=\mathrm{diag}(d_1,d_2,d_1d_2)$, $\kappa^2=(1-d_1^2)(1-d_2^2)$, Eq. (S14) | **cited**: Ruskai–Szarek–Werner, Linear Algebra Appl. 347 (2002), Theorem 12 and Eq. (17). **Not fetched, not read.** **numerical** |
| 10 | $C(J_D)=d_2$, Eq. (S15) | verified by hand (X-state formula and $(1\mp d_1d_2)^2-\kappa^2=(d_1\mp d_2)^2$). **numerical**, also with $\kappa<0$ |
| 11 | Eqs. (S17)–(S19): the choice $y\in\mathrm{span}(e_1,e_2)$ with $r^\mathsf TDy=0$ gives $x^\mathsf TTy=c_0\lVert Dy\rVert\ge c_0d_2=C(\omega)$; the three degenerate-marginal subcases | verified, each subcase |
| 12 | Rank reduction, Eq. (S20): the count $r^2\ge 9>8$ of free directions; endpoints drop the rank or zero a coherence; termination | verified. **numerical** (run as an algorithm) |
| 13 | Terminal case $z=w=0$: the form (S21), real phases, $\omega^{T_B}=\omega$, hence separable | verified. Separability from the Peres–Horodecki criterion: **cited**, Horodecki 1996, Theorem 3, local copy read |
| 14 | Completion (S22) by convexity of concurrence | verified (concurrence is a convex roof, hence convex) |
| 15 | Lemma 2, Eq. (S23) | verified (combines 6 and 7–14 with monotonicity of $W$) |
| 16 | Theorem 1 for pure, then mixed states, Eq. (S24) | verified (average over a decomposition; convexity of $E_F$ on both marginals) |
| 17 | Additivity Eq. (4) and $E_C=E_F=W(C)$, Eq. (5) | verified, using Hayden–Horodecki–Terhal Theorem 1 (local) for $E_C=\lim E_F(\rho^{\otimes k})/k$ and Wootters Eqs. (9)–(10) (local) |
| 18 | Matching bound Eq. (6), channel results Eqs. (7)–(8) | Eq. (6): verified (iterate (S24)). Eqs. (7)–(8): **not checked**, outside the task |

### The matrix-norm step in detail

This is the step the task singled out, and the one most likely to hide an error. It does not.

The inequality used is Hanner's, $\lVert A+B\rVert_p^p+\lVert A-B\rVert_p^p\le(\lVert A\rVert_p+\lVert B\rVert_p)^p+\bigl|\lVert A\rVert_p-\lVert B\rVert_p\bigr|^p$ for $p\ge 2$. With $A=U$ and $B=Q$, the two left terms are equal, because $U-Q$ is $V$ with signs flipped on blocks. At $p=2$ both sides equal 1. So the right derivative of the left side at $p=2$ is at most that of the right side. The derivative of a Schatten norm power at $p=2$ is an entropy. Working it out gives (S7):
$$
S(VV^\dagger)\;\ge\;p_eS(UU^\dagger/p_e)+p_oS(QQ^\dagger/p_o)+h_2\!\bigl(\tfrac12+\sqrt{p_ep_o}\bigr)-1 .
$$

I redid each derivative. $f'(2)=-\tfrac12 s(VV^\dagger)$ is immediate from $f(p)=\sum\lambda_i^{p/2}$.
For $u(p)=\lVert U\rVert_p$ one writes $\ln u=\tfrac12\ln p_e+\tfrac1p\ln\mathrm{Tr}(UU^\dagger/p_e)^{p/2}$. The second term has derivative $-\tfrac14 s$ at $p=2$, because the trace is 1 there. In $g$, the explicit powers give
$\tfrac12[q\ln 2q+(1-q)\ln 2(1-q)]=\tfrac12(\ln2-h_{\rm nat}(q))$ with $2q=(\sqrt{p_e}+\sqrt{p_o})^2$. The chain rule through $u,v$ gives $2(uu'+vv')=-\tfrac12(p_es_U+p_os_Q)$. Finally, $h_2(\tfrac12+\sqrt{p_ep_o})=W(|p_e-p_o|)$ because $1-(p_e-p_o)^2=4p_ep_o$. The direction is right: $f\le g$ on $[2,\infty)$ with equality at 2 gives $f'(2^+)\le g'(2^+)$. The boundary cases are as the paper says. When $p_e=p_o$, $|u-v|^p=O((p-2)^p)$ has zero right derivative. When $p_e$ or $p_o$ is 0, (S7) is an identity.

**What is used from Hanner.** Only the behaviour for $p$ just above 2 matters. According to Heinävaara's introduction (copy in `scratch/referee-dong/downloads/`, p. 1), that is exactly the range where Hanner's inequality for Schatten classes was open until their paper. Before it the inequality was known only for $p\ge 4$ (Ball–Carlen–Lieb) and $p=3$. So the proof leans on the newest part of a recent theorem. That is a reason to test it, not a defect.

**Numerical attack** (`check_s7.py`, seed 20261211, `out/check_s7.json`, 53 s):

- Hanner itself at $p\in\{2.001,2.05,2.5,3,3.5\}$ on complex $n\times n$ matrices, $n=2,3,4$. Over the random draws the smallest relative gap was $1.4\cdot10^{-5}$. Optimised (minimising the gap) it was $1.0\cdot10^{-11}$, and $1.5\cdot10^{-10}$ in Dong's block form. No violation.
- Closed-form derivatives against finite differences: largest difference $2.2\cdot10^{-10}$.
- (S7) on normalised $(2d)\times(2e)$ matrices, 3000 Gaussian and 3000 low-rank draws per size. The random minima were from $2.9\cdot10^{-5}$ up. Optimised minima, for $(d,e)=(1,1),(1,2),(2,2),(2,3),(3,3),(2,4),(4,4)$: $5.5\cdot10^{-15}$, $2.1\cdot10^{-14}$, $6.6\cdot10^{-12}$, $1.1\cdot10^{-11}$, $1.3\cdot10^{-10}$, $1.8\cdot10^{-11}$, $2.2\cdot10^{-10}$. The optimiser drives the gap to equality, which is attained for example on $V$ with $U$ or $Q$ zero. It never crosses.

### Lemma 1, and where it leans on a source I did not read

Lemma 1 says: in the local eigenbases of the two marginals,
$C(\omega)\le 2(|\omega_{00,11}|+|\omega_{01,10}|)$, whatever bases one picks when a marginal is
$I/2$. The proof has three parts. Each is elementary except one citation.

*Rank at most two.* Filter Alice's marginal to $I/2$. The state becomes the Choi state of a qubit
channel with at most two Kraus operators. Such channels have, up to rotations, the
Ruskai–Szarek–Werner normal form. In that form everything is explicit, and the inequality reduces to
the smallest singular value of $D$ restricted to a plane. I checked every algebraic line, including the three
degenerate subcases. The degenerate subcases need the prescribed eigenaxes, and the paper handles them
correctly. The normal form itself I did not read (the paper is not in `refs/`). Instead I tested what the
proof uses from it on 5000 random channels with two Kraus operators (`check_lemma1.py`). After sorting the singular values of
the Bloch matrix, $s_3=s_1s_2$ to $1.1\cdot10^{-15}$. The translation has length
$\sqrt{(1-s_1^2)(1-s_2^2)}$ to $3.5\cdot10^{-14}$ and lies along the third singular axis to
$1.1\cdot10^{-13}$. On 20000 further channels, $\det T=(s_1s_2)^2$ to $2\cdot10^{-13}$, so the third entry
has the sign of $d_1d_2$, as the form requires (`check_extra.py`, section (d)). The end result
of the rank-two case, $C(\omega)=c_0d_2$ in Eq. (S18), holds to $1.7\cdot10^{-8}$ on 3000 random
states of rank 2. This normal form is a published result; I rate it a small risk.

*Higher rank.* Perturb within the support, keeping the marginals diagonal and $z,w\ge0$, until
either the rank drops or a coherence vanishes. The count of constraints, $7$ or $8$, against
$r^2\ge 9$ free real directions is right. Running the reduction as an algorithm on 300 random states of
rank 3 and 300 of rank 4 did what the paper says. The components reconstruct the state to
$3\cdot10^{-15}$. Every component has rank $\le2$ or $z=w=0$ (no exceptions), with diagonal
marginals to $1.4\cdot10^{-15}$. In every component $z$ and $w$ stay real and $\ge0$ to $2\cdot10^{-16}$. The weighted
sum of $z+w$ over components equals that of the state to $10^{-15}$. Each component satisfies (S12)
to $-8\cdot10^{-16}$, and the chain (S22) holds with no violation. At most 4 components were needed for rank 3 and 8 for rank 4.

> An earlier run of my code reported negative coherences in the components. The fault was mine:
> I had set the initial local phases with the wrong sign, so $z,w$ did not start real and
> nonnegative. With the sign fixed (commented in `check_lemma1.py`) the reduction behaves as stated.

*Terminal case $z=w=0$.* Diagonal marginals force the pattern (S21). Real phases make every
$2\times2$ block symmetric, so the partial transpose leaves the state unchanged. Then the state is
separable (Horodecki 1996, Theorem 3, local).

**Numerical attack on (S12) itself** (`check_lemma1.py`, seed 20261212, `out/check_lemma1.json`):
20000 random states per rank. The minimum gaps were $-1.3\cdot10^{-15}$ (rank 1, where equality holds), $1.2\cdot10^{-8}$
(rank 2), $4.1\cdot10^{-5}$ (rank 3) and $3.2\cdot10^{-3}$ (rank 4). With Alice's marginal $I/2$ and a random
basis they were $4.2\cdot10^{-9}$, $9.8\cdot10^{-5}$ and $4.0\cdot10^{-3}$, and for Bell-diagonal states in random bases on both sides
$2.5\cdot10^{-4}$. Optimised over states and, where degenerate, over bases, every case went to zero within
rounding ($|\text{gap}|\le 10^{-12}$). For Bell-diagonal states with both bases free the
optimised minimum is $-2.4\cdot10^{-15}$, using the exact $C=\max(0,2q_{\max}-1)$. An earlier run with the
numerically computed concurrence gave $-7\cdot10^{-9}$, which is the noise of that computation. The rank-two
facts hold as well: $C(J_D)=d_2$ to $1.6\cdot10^{-8}$ (5000 draws), and the filter identity (S16) to
$1\cdot10^{-7}$ (5000 draws, filters with large $|\det F|$ magnify the concurrence noise).

### Lemma 2 and Theorem 1 tested directly

`check_lemma2.py` (seed 20261213, `out/check_lemma2.json`). Order of systems $A_1A'B_1B'$ with
$\dim A'=d$, $\dim B'=e$.

- **Eq. (S11) for every unbiased measurement** (azimuths free), random and then optimised over
  states and azimuths. Optimised minimum gaps: $(2,2)$ $2.8\cdot10^{-12}$; $(2,3)$
  $7.6\cdot10^{-12}$; $(3,3)$ $9.7\cdot10^{-11}$; $(2,4)$ $1.4\cdot10^{-12}$; $(3,4)$
  $1.9\cdot10^{-10}$; $(4,4)$ $4.4\cdot10^{-11}$. Equality is approached and never crossed.
- **Lemma 2 with the paper's own measurement** (marginal eigenbases, azimuths aligned with the
  phases of $z,w$). In every one of 2000 random states per size, the realised correlation equals the
  claimed $2(|z|+|w|)$ to $10^{-15}$, both outcome distributions are uniform to $10^{-15}$, and
  Lemma 1 holds. The left side minus the right side of (S23) had random minima of $3\cdot10^{-3}$ to $5.5\cdot10^{-3}$. The optimised minima were
  $1.1\cdot10^{-5}$ $(2,2)$, $8.0\cdot10^{-6}$ $(2,3)$, $5.4\cdot10^{-6}$ $(3,3)$, $5.6\cdot10^{-6}$
  $(2,4)$, $9.0\cdot10^{-6}$ $(3,4)$, $1.9\cdot10^{-5}$ $(4,4)$ and $1.2\cdot10^{-5}$ $(5,5)$, always
  positive. Equality is attained, for a pure pair times a pure remainder. The optimiser stops near
  $10^{-5}$ only because this test has many more parameters, so these minima show no violation;
  they say nothing about how tight the inequality is. **Which side this is on:** the average over branches is the cost of one particular
  ensemble of $\rho_{A'B'}$, so it is an *upper* bound on $E_F(\rho_{A'B'})$. A nonnegative gap
  therefore *proves* Eq. (3) at that state, up to rounding. A negative gap would have refuted
  Lemma 2 but not yet Theorem 1.
- **Theorem 1 exactly, all four systems qubits.** There both formations are exact (Wootters), so
  the gap $S(\rho_{A_1A'})-E_F(\rho_{A_1B_1})-E_F(\rho_{A'B'})$ is exact. Over 20000 random and
  structured states (an entangled pair times an entangled partner, plus noise) the minimum was
  $2.9\cdot10^{-3}$. Over 40 optimised runs it was $4.0\cdot10^{-11}$. The mc-ladder reviewer's search found
  $4\cdot10^{-11}$, so the two agree.

### A direct search for a counterexample to additivity

`check_additivity.py` (seed 20261215, `out/check_additivity.json`). It tests the consequence
$E_F(\rho\otimes\sigma)=E_F(\rho)+E_F(\sigma)$ on two pairs of qubits. Every ensemble of $\rho\otimes\sigma$
gives an upper bound on the left side, and the right side is exact. So an ensemble that came out
cheaper than $E_F(\rho)+E_F(\sigma)$ by more than rounding would be a genuine counterexample. I minimised the mean
entanglement over ensembles with $K$ members ($K=r$, $r+4$, $2r$ for $r=\mathrm{rank}(\rho\otimes\sigma)$). The method was
Riemannian gradient descent with an analytic gradient, checked against finite differences, started from random ensembles
and from products of one-copy optima. States: Dong's $\rho_\star$ with itself; random
states of rank 2, 3, 4 with themselves; a rank-2 state with a rank-3 state.
Results (925 s; gradient agrees with finite differences to $3\cdot10^{-10}$ relative):

| $\rho\otimes\sigma$ | $E_F(\rho)+E_F(\sigma)$ | runs | least found minus target |
|---|---|---|---|
| $\rho_\star\otimes\rho_\star$ | 0.0505 | 12 | $+4.0\cdot10^{-9}$ |
| random rank 2, with itself | 0.4143 | 9 | $+5.0\cdot10^{-9}$ |
| random rank 3, with itself | 0.1387 | 12 | $+5.7\cdot10^{-12}$ |
| random rank 4, with itself | 0.5704 | 12 | $+8.4\cdot10^{-7}$ |
| rank 2 with rank 3 | 0.5726 | 12 | $+2.0\cdot10^{-8}$ |

Every run ends above $E_F(\rho)+E_F(\sigma)$. The best runs come down to it from above, so the
product of the two optimal ensembles is the cheapest thing the search finds. This is a local search
on small cases. It supports the theorem but proves nothing; it would have been able to refute
it.

## 2. Fang: Bell-diagonal states through a log-Sobolev inequality {#sec-fang}

### The picture

Fang's Theorem 1 says $E_C(\rho)\ge W(F(\rho))$, where $F=2\max_\Phi\langle\Phi|\rho|\Phi\rangle-1$ is the normalised
overlap with the best maximally entangled state. For a Bell-diagonal state with largest weight
$q_{\max}$ one has $F=2q_{\max}-1$ and $C=\max(0,F)$. So the lower bound meets Wootters' upper bound, and
$E_C=E_F=W(2q_{\max}-1)$, with $W$ read as 0 for negative arguments. That is all of Theorem 7.

The lower bound comes from one inequality for a pure state of $n$ pairs, Lemma 3, Eq. (21): the
entanglement is at least the sum over pairs of a supporting line of $W$, evaluated at each pair's
Bell overlap. Fang gets it from a log-Sobolev inequality for a qubit noise process tuned so that
its entropy term and its dissipation term combine into exactly that line. The inequality must
hold for $n$ copies of the process with the *same* constant. That is the imported tensorization
theorem.

### Step by step

| # | step (arXiv:2610.00187v1) | status |
|---|---|---|
| 1 | Theorem 7 from Proposition 6: for Bell-diagonal states $F=2q_{\max}-1$ and $N=C$ | verified (for Theorem 7 only $F=C$ is needed, which is elementary; Lemma 5 and its citation of Verstraete et al. are needed only for Proposition 6). **numerical** |
| 2 | Theorem 1 from Lemma 3: average over any ensemble of $\rho^{\otimes n}$, linearity in the pair marginals, supremum over supporting lines, Eqs. (31)–(33) | verified |
| 3 | Lemma 2, identity (19) and the reality of the Dirichlet form, Eq. (18) | verified |
| 4 | Lemma 2, the comparison in Eq. (17), $\mathcal E(A)+\mathcal E(B)\le\mathcal E(X)+\mathcal E(X^\dagger)$, attributed to Beigi–Datta–Rouzé 2020, Lemma 23 | BDR20 **not fetched**. **Verified by my own proof** of the summed form, below. **numerical** |
| 5 | The tuned generator $\mathcal L_c$, Eq. (23): unital, reversible for $\sigma_c$, completely positive semigroup, off-diagonal scaling | unital and off-diagonal scaling: verified by inspection of (23). Reversibility, the Lindblad form (89) and complete positivity: **numerical** (deviations $\le2\cdot10^{-15}$; Choi matrix of $e^{-t\mathcal L_c}$ positive) |
| 6 | $\alpha_2(\mathcal L_c)=a_c$, Appendix A.2 | The reduction to diagonal $X$ is by the cancellation (95), $a_c\ln(\nu_c/\mu_c)=\sqrt{1-c^2}$: verified. Eqs. (91)–(93): not redone by hand. The sharp classical two-point constant, Eq. (96), is used by Fang without a citation and was not fetched. **numerical** |
| 7 | $\alpha_2(\mathcal L_c^{(n)})=a_c$ for all $n$, Eq. (26), from DGO Theorem 3.14 | **cited**, preprint. Its proof reconstructed, see below. **numerical** for $n=2,3$ |
| 8 | Eqs. (28)–(30): Dirichlet form and reference term reduce to pair marginals; the rates in (24) make them combine to $\sum_i L_c(f_i)$ | verified by hand (identities (86)–(88), then $\text{ref}-\mathcal E/a_c=(\ln2)\sum_i[W-cW'+W'f_i]$). **numerical** |

### The comparison step: the summed form is true, the per-operator form is false

Write $M=\Sigma^{1/4}X\Sigma^{1/4}$, $A=\Sigma^{-1/4}|M|\Sigma^{-1/4}$, $B=\Sigma^{-1/4}|M^\dagger|\Sigma^{-1/4}$,
and $\mathcal E$ for the Dirichlet form of a reversible quantum Markov semigroup with reference state $\Sigma$.

**Claim (true).** $\mathcal E(A)+\mathcal E(B)\le\mathcal E(X)+\mathcal E(X^\dagger)$. This is
what Eq. (17) uses.

*Proof (mine).* Move to the Hilbert–Schmidt picture, $X\mapsto M$. The semigroup becomes
$T_t(M)=\Sigma^{1/4}\Psi_t(\Sigma^{-1/4}M\Sigma^{-1/4})\Sigma^{1/4}$. It maps positive matrices to positive
matrices because $\Psi_t$ is positive, and $\mathcal E$ is the derivative at $t=0$ of
$\lVert M\rVert^2-\langle M,T_tM\rangle$. For Hermitian $M=M_+-M_-$:
$$
\langle |M|,T_t|M|\rangle-\langle M,T_tM\rangle=2\langle M_+,T_tM_-\rangle+2\langle M_-,T_tM_+\rangle\ge0,
$$
while $\lVert |M|\rVert=\lVert M\rVert$. So $\mathcal E(|M|)\le\mathcal E(M)$. For general $M$ apply this
to the Hermitian matrix $\hat M=\begin{pmatrix}0&M\\M^\dagger&0\end{pmatrix}$ with the semigroup
$\mathrm{id}_2\otimes T_t$. That semigroup is again positivity-preserving, because $\Psi_t$ is
completely positive, so 2-positivity suffices. Now $|\hat M|=\mathrm{diag}(|M^\dagger|,|M|)$, and the form splits over the blocks. ∎

**Per-operator form (false).** $\mathcal E(A)\le\mathcal E(X)$ fails. Take one qubit, Fang's
$\mathcal L_c$, and $M=|0\rangle\langle1|$. Then exactly $\mathcal E(X)=\mathcal E(X^\dagger)=\eta_c=(1+c)/2$,
$\mathcal E(A)=\mu_c$ and $\mathcal E(B)=\nu_c$. So $\mathcal E(B)>\mathcal E(X^\dagger)$ whenever $c<1/\sqrt2$. At $c=0.1$,
$\nu_c=0.9975>0.55$. The sum is fine: $\mu_c+\nu_c=1\le1+c$. Fang never uses the
per-operator form, so the paper is unaffected. A reader who cites "BDR20 Lemma 23" for it
should not.

**Numerical** (`check_fang_bdr.py`, seed 20261217, `out/check_fang_bdr.json`, 650 s). For
$c\in\{0.1,0.3,0.7,0.95\}$ and $n\in\{1,2\}$, 2000 random $X$ and 8 optimiser runs per case:

| $c$ | $n$ | summed form, random min | summed form, optimised min | per-operator form, optimised min |
|---|---|---|---|---|
| 0.1 | 1 | $1.7\cdot10^{-5}$ | $8\cdot10^{-18}$ | $-0.45$ |
| 0.1 | 2 | $3.1\cdot10^{-3}$ | $1.3\cdot10^{-6}$ | $-0.86$ |
| 0.3 | 1 | $7.5\cdot10^{-4}$ | $-6\cdot10^{-17}$ | $-0.33$ |
| 0.3 | 2 | $5.0\cdot10^{-2}$ | $8.3\cdot10^{-6}$ | $-0.65$ |
| 0.7 | 1 | $1.4\cdot10^{-2}$ | $4\cdot10^{-13}$ | $-0.09$ |
| 0.7 | 2 | $0.31$ | $2.2\cdot10^{-4}$ | $-0.35$ |
| 0.95 | 1 | $5.2\cdot10^{-3}$ | $3\cdot10^{-13}$ | $-0.013$ |
| 0.95 | 2 | $0.71$ | $7.9\cdot10^{-4}$ | $-0.19$ |

Gaps are divided by $\lVert M\rVert^2$. The summed form reaches zero within rounding and never
goes below. The per-operator form fails at every $c$ tested. At $c=0.95$ the explicit example
above does not fail, but the optimiser finds others that do. The closed-form values of the
explicit example are reproduced to $10^{-16}$ (for instance $\mathcal E(B)=0.8571>0.85=\mathcal E(X^\dagger)$
at $c=0.7<1/\sqrt2$). $\mathcal E(X)=\mathcal E(X^\dagger)$ holds to $4\cdot10^{-15}$, as Eq. (18) says.

### The imported theorem: DGO Theorem 3.14

Statement (local copy `refs/dong-2026-qubit-tensorization-2606.17729/`, v3, p. 20). Take a full-rank qubit
state $\sigma$ and a primitive $\sigma$-reversible generator $L$ whose semigroup
preserves diagonal matrices and scales off-diagonal ones by nonnegative numbers (PODS,
Definition 2.11). Then the $n$-fold product semigroup is $(q,2)$-hypercontractive at time
$\ln(q-1)/(4\alpha_2(L))$ for every real $q\ge2$. Consequently $\alpha_2(L^{(n)})=\alpha_2(L)$.

Fang's $\mathcal L_c$ satisfies the hypotheses. The diagonal action
$\mathrm{diag}(x,y)\mapsto\mathrm{diag}(\nu_c(x-y),\mu_c(y-x))$ and the off-diagonal rate $\eta_c\ge0$ are
verified by inspection. Reversibility and complete positivity are as in step 5 (numerical).

The proof in DGO is a remark of three sentences before the theorem. King's $2\times2$ block norm compression
holds for all real $q\ge2$, so the proof of Theorem 3.7 runs without its integer restriction. Then
Lemmas 2.16 and 2.20 and the equivalence of hypercontractivity with log-Sobolev finish it. I
reconstructed that argument. The proof of Theorem 3.7 uses four things: the reduction to positive inputs (Lemma 3.2, proof in
Appendix A, not read); Lemmas 2.2–2.4; the weighted form of the norm compression (as in the proof
of Corollary 3.5); and a lift of the diagonal blocks via Lemma 2.3. None of these needs $q$ to be an integer once
King's compression is available at real $q$. DGO's Remark 3.4 states that King proved it for all real
$p\ge2$, with a positive semidefinite compressed matrix. That is King, Commun. Math. Phys. 242 (2003) 531–545,
cited as DGO [27]. **Not fetched.** Hypercontractivity at all real $q\ge2$ with that time gives
$\alpha_2(L^{(n)})\ge\alpha_2(L)$ by differentiating at $q=2$. The reverse inequality is trivial.

So this step stands on King's theorem, DGO's Lemma 3.2 and standard semigroup facts. None of the
three is in doubt as far as I can see, but I did not check them. Hence "checked except for named steps".

**Numerical** (`check_fang.py`, seed 20261214, `out/check_fang.json`). I minimised the
log-Sobolev ratio over positive $X$ on $n$ qubits:

- $n=1$: $\alpha_2(\mathcal L_c)=a_c$ to 6 digits at $c=0.1,0.3,0.5,0.7,0.9,0.99$ (e.g. $0.254544$
  at $c=0.3$, $0.466546$ at $c=0.9$).
- $n=2$: the same six values.
- $n=3$: $0.254544$ at $c=0.3$ and $0.398701$ at $c=0.7$. At $c=0.9$ the optimiser stopped at
  $0.5598>a_c$, which is inconclusive but not a violation.

A value below $a_c$ would have refuted Eq. (26). None appeared.

Fang's Lemma 3, Eq. (21), was tested directly on pure states of $n=1,2,3$ pairs at $c=0.2,0.5,0.8,0.95$.
The pair-marginal formulas (28)–(29) agree to $3\cdot10^{-15}$. Eq. (21) has random minima
$\ge 9\cdot10^{-4}$. Optimised minima are $\ge 1.1\cdot10^{-13}$ ($n=1$), $\ge1.2\cdot10^{-10}$ ($n=2$) and
$\ge 9.6\cdot10^{-9}$ ($n=3$). No violation.

Bell-diagonal evaluation (`check_fang.py` (g), 300 random Bell-diagonal states):
$|F-(2q_{\max}-1)|\le1.6\cdot10^{-15}$, $|N-C|\le3\cdot10^{-13}$ and
$|C-\max(0,2q_{\max}-1)|\le3\cdot10^{-13}$. Lemma 5's chain $F\le N\le C$ held on 200 random states up
to $1.7\cdot10^{-8}$, which is concurrence noise. Dong's example
$\rho_\star=\tfrac25(\Phi^++|01\rangle\langle01|)+I/20$ has $C=0.1$, $N=0.065685$ (equal to
$(4\sqrt2-5)/10$ to $3\cdot10^{-16}$) and $F=-0.1$. So Fang's bound $W(F)$ says nothing there, while
Dong's theorem gives $E_C(\rho_\star)=W(0.1)=0.0253$.

## 3. The house example {#sec-house}

Real states on $\mathrm{span}\{00,11\}$:
$\omega=p|00\rangle\langle00|+(1-p)|11\rangle\langle11|+x(|00\rangle\langle11|+|11\rangle\langle00|)$ with
$|x|\le\sqrt{p(1-p)}$.

- **Dong's Lemma 1** holds with equality. The marginals are diagonal, $z=x$ and $w=0$, so the bound
  is $2|x|=C$. The measurement the proof picks is $\sigma_x$ on both sides (verified; numerical
  grid in `out/check_extra.json`, $|C-2|x||\le 9\cdot10^{-9}$).
- **Dong's Lemma 2** on a house state purified into two more qubits. The gap of (S23) is zero on
  the rim $x=\pm\sqrt{p(1-p)}$, where the state is pure, and positive inside. The realised
  correlation equals $C$ to $7\cdot10^{-9}$ (`check_extra.py`).
- **Fang.** For every house state the negative eigenvector of the partial transpose is maximally
  entangled, so $N=C=F$ (verified; numerically to $9\cdot10^{-9}$). Fang's Proposition 6 therefore covers the whole family. Theorem 7
  (Bell-diagonal) covers only the diameter $p=\tfrac12$.
- **Known before both.** Vidal, Dür and Cirac (Phys. Rev. Lett. 89, 027901 (2002), local copy,
  Example 1 with Eqs. (7)–(16)) prove $E_F(\rho_V\otimes\sigma)=E_F(\rho_V)+E_F(\sigma)$ for every state
  $\rho_V$ supported on $V=\mathrm{span}\{|00\rangle,|11\rangle\}$ and every partner $\sigma$. Their
  inequality (16) is Dong's Theorem 1 for pure global states whose pair part lies in $V$. Their reason is that
  tracing out $B$ on $V$ is an entanglement-breaking map. So on the house example $E_C=E_F=W(2|x|)$ is
  a refereed result of 2002, and neither preprint adds to it.

## 4. Prior work, later work, and what was searched

**Local sources read for this question.**

- Audenaert–Braunstein (CMP 246 (2004) 443, local; abstract and Section 4 read): strong
  superadditivity is equivalent to subadditivity of a conjugate function. Nothing there is specific
  to two qubits, and nothing contradicts Dong et al.
- Pomeransky (PRA 68 (2003), local, abstract read): recalls that strong superadditivity implies
  additivity of formation, and proves the converse. Additivity of formation fails for some states in
  general: Hastings' counterexample to additivity of the classical capacity combined with Shor's
  equivalence. Both are cited by Dong et al., not read here. So strong superadditivity fails in
  general. Dong et al. claim it only when one of the two parts is a qubit pair, which is no
  contradiction.
- Vidal–Dür–Cirac (2002, local): the subspace results above. They are the closest refereed prior
  result: strong superadditivity when the pair lives on a subspace where tracing out is
  entanglement-breaking.
- Holevo–Shirokov arXiv:2608.27363v1 (local): a two-qubit state, $\tfrac12\Phi^++\tfrac12|01\rangle\langle01|$, with no global
  supporting affine functional for $E_F$ (Proposition 3). That is a statement about one copy;
  it has no bearing on additivity.
- Holevo–Shirokov arXiv:2609.12667v3 and Shirokov arXiv:2609.30246v2 (local, abstracts read):
  continuity bounds and smooth approximations of $E_F$. Nothing on additivity or cost.
- Horodecki 1996 (Theorem 3), Wootters 1998 (Eqs. (9)–(10)), Hayden–Horodecki–Terhal 2001
  (Theorem 1): standard inputs, read where cited.

Closest prior results named by Dong et al. themselves, *not fetched*: Tang, Zhu, Bai and Wang
(arXiv:2609.28592) prove strong superadditivity when the kernel of the pair's state contains a product
vector. Dong et al. say this covers every pair state of rank at most two. So the genuinely new part of
Dong's theorem is pair states of rank 3 whose kernel vector is entangled, and all states of rank 4,
such as Dong's $\rho_\star$.

**Searches** (2026-12-11, generic client name, no personal data).

- arXiv API, `id_list` for 2611.40180 and 2610.00187: both still **v1**, no journal reference.
  Comments "Comments are welcome" / "comments are welcome". So no revised version and no published
  version.
- arXiv API, `abs:"entanglement cost"`, 40 most recent. Fang, arXiv:2612.03467 (2 Dec 2026),
  "Entanglement cost of simulating qubit channels", uses Dong's theorem, so it is not independent.
  arXiv:2611.41528 (exact PPT cost) and arXiv:2609.20698 (multinegativity) concern other
  quantities.
- Semantic Scholar, citations of 2611.40180: 2612.03467 (above) and 2612.03033 (Liu, Zhao, Chen,
  Sun, "Characterization of equal-entanglement subspaces"). I saw abstracts only. Citations of 2606.17729:
  2610.33686, 2609.37240, and Fang. The citation query for Fang's paper was rate-limited and is
  not done.
- No comment, erratum, refutation or independent re-derivation of either result was found.
  Semantic Scholar's coverage of papers a few weeks old is thin, so this is weak evidence.

**AI assistance stated by the authors.** Dong et al.: "using OpenAI Codex (GPT-6 Astra) to help
develop and check the proof of Theorem 1 … We reviewed the proof of Theorem 1 step by step".
Fang: "OpenAI GPT-6 Astra was used to explore proof strategies". DGO (2606.17729v3): no statement
in the acknowledgements. None of this changes the verdicts, which rest on the checks above. It is
one more reason the status stays *cited*, not *accepted*, until the papers are refereed.

## Is this the natural form?

For Dong et al., the heart is an entropy inequality, (S7). It is only the first-order content of
Hanner's inequality at $p=2$. A statement purely about entropies should have a proof purely about
entropies. In the language of the pure state, (S7) compares the entanglement of $\psi$ with that of its parity-even and parity-odd
parts on the pair, $\psi=\psi_e+\psi_o$, using that $\psi_e-\psi_o$ is a local unitary image of $\psi$. A
direct proof would remove the dependence on the deepest cited input. I did not find one.

For Fang, the supporting-line construction is natural: one semigroup per supporting line of $W$. But it reaches
only states where $F=C$. Dong's measurement argument reaches all states and is shorter. If both
survive refereeing, Dong's is the form to cite, and Fang's is a second proof on the Bell-diagonal
part.

## Unresolved / failed

- Not done: the proof of Hanner's inequality (Heinävaara), the Ruskai–Szarek–Werner normal form,
  King's norm compression, DGO Lemma 3.2 (Appendix A), Fang's Eqs. (91)–(93) and the classical
  two-point constant (96) (both checked only numerically through $\alpha_2(\mathcal L_c)=a_c$),
  Beigi–Datta–Rouzé Lemma 23 as stated there.
- Not done: Dong's channel results, Eqs. (7)–(8).
- `check_fang.py` (c) at $n=3$, $c=0.9$: the optimiser did not reach the infimum. This is inconclusive, not a
  failure.
- **False lead, recorded.** The per-operator comparison $\mathcal E(A)\le\mathcal E(X)$ is false (Section [-@sec-fang]).
- **My own error, recorded.** The first run of the rank reduction in `check_lemma1.py` used the
  wrong sign for the initial phases and reported spurious failures. It was fixed and rerun.

## Proposed dictionary entries

- **Strong superadditivity (of formation).** For a state on $AA'|BB'$,
  $E_F(\rho_{AA'|BB'})\ge E_F(\rho_{AB})+E_F(\rho_{A'B'})$. In words: splitting a system into two parts
  never makes the parts' formations add up to more than the whole's. False in general (Hastings,
  via Pomeransky and Shor). Claimed when $AB$ is a qubit pair (Dong et al., preprint).
- **Unbiased local measurement.** A measurement of one qubit along an axis perpendicular to its
  Bloch vector, so that the two outcomes are equally likely.

## References fetched

- Dong, Gao, Ou, Yao, Zhou, arXiv:2606.17729v3. Fetched into
  `refs/dong-2026-tensorization-hypercontractivity-2606.17729/`. The mc-ladder round-2 author had fetched the same PDF two minutes earlier into
  `refs/dong-2026-qubit-tensorization-2606.17729/` (byte-identical PDF; my `abstract.txt` also
  records the v1 and v3 dates). This report cites the earlier folder; the advisor may delete
  mine.
- Heinävaara, arXiv:2310.03227v1, kept in
  `scratch/referee-dong/downloads/heinavaara-2023-tracial-joint-spectral-2310.03227/` (PDF and text),
  because this task allowed only one new `refs/` folder. The advisor may move it to
  `refs/heinavaara-2023-tracial-joint-spectral-2310.03227/`.
- Not fetched: Ruskai–Szarek–Werner (quant-ph/0101003); King, CMP 242 (2003); Beigi–Datta–Rouzé
  2020; Tang–Zhu–Bai–Wang (arXiv:2609.28592).
