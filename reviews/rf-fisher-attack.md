# Attack on rf-fisher (wave 3) — Claude Opus 5.5, stopped early by the orchestrator

## Unfinished

The wave was paused by the orchestrator while this attack was under way. Not yet done:
1. **Statement 3 by SDP with my own code.** No independent level minima $L_N^{\rm pol}(\pm f;\rho)$.
   That means no independent check of the lower bound $\FQ/4-(a_+-a_-)^2/(4(N-1))$, of strictness,
   of the balanced-qubit values in 3(d), or of the edge case described in finding 3 below.
2. **The qutrit PPT question.** Statement 2(b) asks whether the PPT relaxation equals $\FQ/4$ for
   qutrits. The planned approach: solve the dual in the eigenbasis of $\rho$, symmetrised so that
   $W_1=W_2$; repair the dual certificate exactly (project $T$ onto the PSD cone, then shift $W$
   by $\lambda_{\min}$ of the remainder); and test whether
   $M=K_A-\tfrac12(W_{\rm rf}\otimes I+I\otimes W_{\rm rf})$ is decomposable, where $W_{\rm rf}$ is
   the rf-ratio witness. Not started, so the author's "inconclusive" still stands.
3. The author's check script was not rerun, and the 130-check count was not confirmed.
   Only `runs/rf-fisher/check_rf-fisher.txt` was read.
4. The two-standards pass is only partial (below).
5. I did not compare Yu (2013) or Tóth–Moroder–Gühne (2015) against the local copies by equation
   number.

## Findings so far (most severe first)

1. **gap / citation (Statement 3, step ⟨2⟩6, and the node head).** The exactness test
   $G_N(W)\succeq e(W)I$, and the claim that "every optimal witness on $V$ is $W+cI_V$", are
   **bo-lift, Statement 3**, not Statement 2. The node cites "bo-lift, Statement 2" in step ⟨2⟩6.
   Its head says "bo-lift, Statements 1 and 2 (level ordering, equality test, uniqueness of the
   witness)"; the equality test and the uniqueness belong to Statement 3. The mathematics
   survives once the citation is corrected.

2. **standards (Statement 2, and the dictionary's $K_A$).** The dictionary defines
   $K_A$ and $\Sep(\rho,\rho)$ on $V\otimes V$. The node uses $A$ on the ambient
   $\mathcal H$, so that transitions into $\ker\rho$ count. That is the right choice: the value is
   $\FQ(\rho,A)/4$, not $\FQ(\rho,A_V)/4$. But the node must state on which space $K_A$ and
   $\Sep(\rho,\rho)$ live. The literal dictionary reading, $K_{A_V}$ on $V\otimes V$, changes the
   minimum to $\FQ(\rho,A_V)/4$.

3. **nit / framing (Statement 3(c)).** Strictness is governed by $[A_V,\rho|_V]$, not by $[A,\rho]$,
   and the node states it correctly. The task brief's "strict drop iff $[A,\rho]\ne0$" is
   **false** as worded. Counterexample class: $A$ with only $V$–$\ker\rho$ off-diagonal blocks.
   Then $[A,\rho]\ne0$ and $\FQ>0$, but $A_V$ commutes with $\rho$, so step ⟨1⟩6 gives
   $L_N=\FQ/4=\Tr(\rho\Lambda)$ exactly. Not yet checked by SDP (Unfinished, item 1). The node
   could say this explicitly, since it is the one case where $\FQ>0$ and yet there is no drop.

4. **nit (Statement 3(b), upper line).** bo-twobody applied to $-f$ also gives
   $-L_N^{\rm pol}(-f)\le\Var_\rho(A)+(a_+-a_-)^2/(4(N-1))$. That is sharper than
   $N\Var_\rho(A)/(N-1)$ whenever $\Var_\rho(A)>(a_+-a_-)^2/4$, which can happen when
   $\Tr(\rho\Lambda)$ is large. The node could state the minimum of the two bounds.

5. **nit (closing remark).** The rays of $U_\lambda$ are exactly the eigenvectors of the
   non-Hermitian matrix $M=A_V-\tfrac{\ii}2L=\sqrt\rho X\rho^{-1/2}$, since
   $M\sqrt\rho u=\sqrt\rho Xu$. This reads off the optimal rays directly, which is more direct
   than "eigenvectors of $\rho^{-1/2}M\rho^{1/2}=X$" (which is just $X$ again). It also matches the
   session's dag form.

6. **nit (Example at $N=2$).** The vector $\sum_{ij}(\sqrt\rho)_{ij}\ket{ij}$ is symmetric with
   marginals $\rho$ only when $\sqrt\rho$ is real. Then
   $\bra\Psi K_A\ket\Psi=\tfrac12\|[A,\sqrt\rho]\|_F^2$, the Wigner–Yanase skew information, for
   real symmetric $A$. So for **real** qutrits $L_2^{\rm pol}\le$ skew information. The sentence
   "for qutrits the minimum at $N=2$ lies strictly above the skew information in all cases tried"
   can therefore only hold for complex instances. The node should say its qutrits were complex,
   and why the real case differs. Not yet tested numerically (Unfinished, item 1).

## Checked so far, with my own code (`scratch/attack-rf-fisher/common.py`, `s12.py`, output `s12.out`)

Command: `bin/light -- .venv/bin/python s12.py`, run in `scratch/attack-rf-fisher/`; seed 777.
- $\FQ$ from the eigenvalue formula and from a separate solve of the SLD equation agree to
  $10^{-15}$ for $(d,r)=(2,2),(3,3),(3,2),(4,2)$. The rf-ratio eigenbasis ensemble has mean $\rho$
  and cost $\FQ/4$ to $2\cdot10^{-15}$, and $y_A$ equals the eigenvalue of $X$ on each ray.
- Statement 1(a),(b), with explicit tensors and a random 6-atom law: $d=2$ at $N=1..5$ and $d=3$
  at $N=1..3$, errors $\le4.4\cdot10^{-16}$. The constant $\tfrac12$ in $K_A$ is correct.
- Statement 2(c), multiple eigenvalue: I built $X$ with spectrum $(1,1,-\tfrac12)$ and recovered
  $A_V=\rho^{-1/2}(\rho X+X\rho)\rho^{-1/2}/2$, in three random qutrits. In each, $\omega_*$ has
  marginals $\rho$ ($10^{-15}$), $\Tr(K_A\omega_*)=\FQ/4$ ($7\cdot10^{-15}$), and antisymmetric
  weight $0.122$, $0.213$ and $0.058$, so it is not a $\Gamma_2[\mu]$. Confirmed.
- Statement 2(d): $\bra\Psi K_A\ket\Psi=1-\sqrt{1-s^2}<s^2=\FQ/4$ at $s=0.2,0.6,0.8,0.95$, exact to
  $10^{-16}$. Confirmed.
- Closing remark: $\sqrt\rho X\rho^{-1/2}=A_V-\tfrac\ii2L$ holds to $7\cdot10^{-16}$ for $d=2,3,4$.
- By hand: the proofs of Statement 1, of Statement 2(a)–(d) and of Statement 3, steps ⟨1⟩1–⟨1⟩6
  and ⟨2⟩1–⟨2⟩5, were read line by line, and I found no error. The checks:
  - $(Q_z\otimes Q_z)K_2(z\otimes z)=-w\otimes w$, giving $t(K_2)=(a_+-a_-)^2/4$.
  - The test vector $w\otimes w\otimes z^{\otimes(N-2)}$ gives the overlap
    $-\binom N2^{-1}\norm w^4$.
  - The reduction $K_2=K_{A_V}+\tfrac12(\Lambda\otimes I+I\otimes\Lambda)$.
  - The balanced-qubit values $1+1/(N-1)$ (even $N$) and $1+1/N$ (odd $N$), from bo-gap.

## The two standards (partial)

Elementary: Carathéodory's theorem is used in Statement 2, step ⟨1⟩1, and only named. "Contact"
and "symbol" are in the dictionary. Everything else is linear algebra.

From the Book: the single line $\Var_\Gamma(\dG(A)/N)=\Var_\rho(A)-(1-\tfrac1N)n(\Gamma)$ is the
natural form, as the node's own remark says. See also finding 5.
