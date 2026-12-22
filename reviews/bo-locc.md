# Review of bo-locc — round 1
Reviewer: Claude Opus 5.6
Verdict: FIX NEEDED

**Is the draft complete?** Yes: each of Statements 1–6 has a full proof on the page. I re-derived every step. Statements
1–4 and 6 are true as stated, and Statement 5 is true on the space it names, `H = A⊗B`. Three things need repair. Two
sentences drawn from Statement 5 are false for bosons on `Sym^N V`, `V` the support of `ρ`, and the house example is a
counterexample. The circle version is missing. The failure of finite-`N` monotonicity, left as numerical at `N = 3`,
has a proof by hand for **every** `N ≥ 3`. Replacement texts are below. The new Statement 7 is the reviewer's own, so
someone else must review it.

## Blockers
None.

## Major issues

**1. "No generalised measurement by Alice, other than a random choice of local isometries, acts on the bosons by the
one-particle rule" is false on the support of `ρ`.** (Text after Statement 5; again in the remark "What is not
established": "it is not linear unless the map is a mixture of isometries".)

The dictionary puts the bosons on `Sym^N V`, `V = supp ρ`. Statement 5 is proved for `V = A⊗B` only. On a smaller `V`
only the compression of `K†K` to `V` matters, and the rank-one case does occur.

*Counterexample, on the house example.* `V = span{|00>,|11>}`, and Alice measures `Z`: `k_0 = |0><0|`, `k_1 = |1><1|`.
Neither is a multiple of an isometry. But `q_0(P) = <00|P|00>` and `Φ_0(P) = |00><00|` for every ray of `V` with `q_0 > 0`,
so the rule is `Γ ↦ Tr(Γ(|00><00|⊗I^{⊗(N−1)})) |00><00|^{⊗N}`. This is linear and completely positive for every `N`. Measuring `X`
also works: `k = |+><+|` compresses to `I_V/2`, so it is an isometry on `V` up to a factor. Numerically (`N = 2`,
part of the images that is not linear in the condensates, relative size):

| `k` | on `A⊗B` | on `V` |
|---|---|---|
| multiple of an isometry | 1.7e-15 | 1.8e-15 |
| `diag(0.8, 0.6)` | 4.9e-2 | 4.8e-2 |
| `\|0><0\|` (measure `Z`) | 8.7e-2 | 7.5e-16 |
| `\|+><+\|` (measure `X`) | 9.4e-2 | 8.0e-16 |

*Replacement* for the last paragraph of Statement 5 ("For Alice's local Kraus map … record `x`''."):

```latex
For Alice's local Kraus map ($K_x=k_x\otimes I_B$, $\dim B\ge2$) and bosons whose orbitals range over all of
$A\otimes B$, the rank-one case cannot occur. The one-particle rule
$\Gamma_N[\mu]\mapsto(p_x\Gamma_N[\mu_x])_x$ on $N\ge2$ bosons is then a quantum operation exactly when every $k_x$ is a
multiple $\sqrt{c_x}\,u_x$ of an isometry: ``with probability $c_x$, apply $u_x$ to Alice's half of every boson and
record $x$''.

If the orbitals range only over a subspace $V\subseteq A\otimes B$ (the support of $\rho$), let $J:V\to A\otimes B$ be the
inclusion. The first part applies to $K_xJ:V\to H'$. The rule for an outcome $x$ that can occur is linear exactly when
$F_x=J^\dagger(k_x^\dagger k_x\otimes I_B)J$ is a multiple of $I_V$ or has rank one, and the rank-one case does occur.
On $V=\mathrm{span}\{\ket{00},\ket{11}\}$, $F_x$ is diagonal with entries $(k_x^\dagger k_x)_{00}$ and
$(k_x^\dagger k_x)_{11}$. The rule is linear when these are equal or when one of them is zero, and in no other case.
Measuring $Z$ is an example: outcome $0$ replaces every boson by $\ket{00}$.
```

Add to step ⟨1⟩6: `For orbitals in $V$, apply steps $\langle1\rangle1$--$\langle1\rangle5$ with $H$ replaced by $V$ and $K$ by $K_xJ$; $(K_xJ)^\dagger K_xJ=F_x$, and $F_x=0$ only if the outcome never occurs.`

Replace the sentence after the proof by: `So, for orbitals ranging over all of $A\otimes B$, no measurement by Alice other than a random choice of local isometries acts on the bosons by the one-particle rule. On a smaller support there are further cases, and a weak measurement such as the opening example ($\cos^2\theta\ne\sin^2\theta$, both nonzero) is still excluded. Measuring each boson separately acts by the rule of Statement~4, with weight $\prod_yq_y^{n_y}$ in place of $q$.`

In the remark, replace "(it is not linear unless the map is a mixture of isometries)" by
`(in general it is not linear; Statement~5 lists the exceptions)`.

**2. The circle statement is missing.** `CLAUDE.md` asks every node to write its main statement out on the circle. The
opening example is on the right plane but stops at one ray. *Insert before "Check":*

```latex
\paragraph{On the circle.}
Take real orbitals $\cos(\theta/2)\ket{00}+\sin(\theta/2)\ket{11}$, a law $\mu$ of the angle with $c_1(\mu)=m=z+\ii x$, and
Alice's filters $K_\pm$ with diagonals $(\cos\vartheta,\sin\vartheta)$ and $(\sin\vartheta,\cos\vartheta)$. Put
$a=\cos2\vartheta$. Then
\[
 q_\pm(\theta)=\frac{1\pm a\cos\theta}2,\qquad
 e^{\ii\theta}\mapsto\frac{(\cos\theta\pm a)+\ii\sqrt{1-a^2}\,\sin\theta}{1\pm a\cos\theta},\qquad
 p_\pm=\frac{1\pm az}2,\qquad
 m_\pm=\frac{(z\pm a)+\ii\sqrt{1-a^2}\,x}{1\pm az}.
\]
The new law is the image of $q_\pm\mu/p_\pm$ under the middle map, and its mean is $m_\pm$: the disc is pushed along its
$z$ axis, one way for each outcome (\texttt{rb-symplectic}, Statements~2--4). By \texttt{rb-formation}, Statement~1,
$\EF=F(\abs x)$, so Statement~3(b) reads
\[
 \sum_\pm\frac{1\pm az}2\,F\!\Big(\frac{\sqrt{1-a^2}\,\abs x}{1\pm az}\Big)\le F(\abs x).
\]
The mean concurrence is exactly $\sqrt{1-a^2}\,\abs x$. If $k$ of $N$ pairs are measured and $n_\pm$ give $\pm$, the law
of the common angle becomes proportional to $(1+a\cos\theta)^{n_+}(1-a\cos\theta)^{n_-}\,\dd\mu(\theta)$ (Statement~4).
The one-particle rule is linear on real condensates, for $N\ge2$, only at $a=0$ (a coin toss) and $a=\pm1$ (measuring
$Z$) (Statement~5).
```

Checked: the formulas on 20,000 random points (error 3.9e-13, no violation of the inequality) and the last sentence at
`N = 2, 3` (defects below 1e-15 at `a = 0, ±1`; 4.6e-2 and 4.5e-2 at `cos ϑ = 0.8`). Add `rb-symplectic` and
`rb-formation` to the dependencies.

**3. The question of finite `N` can be settled.** The node says the inequality `Σ p_x L_N^S(ρ_x) ≤ L_N^S(ρ)` "fails at
`N = 3`, numerically" and that no excess at `N = 4` "says little". The numerics are right. But the inequality is trivial for
`N ≤ 2` and false for every `N ≥ 3`, with an example by hand whose excess at `N = 3` is exactly `1/108 = 0.00926`, about
35 times the largest one quoted. *Insert after Statement 6:*

```latex
\begin{statement}[7. No finite level from three bosons on is monotone]
For $N\le2$, $L_N^S=0$ for every state. For every $N\ge3$ there are a two-qubit state $\rho$ and a two-outcome local Kraus
map of Alice with
\[
 L_N^S(\rho)=0<\sum_xp_x\,L_N^S(\rho_x).
\]
At $N=3$ the right side can be $1/108$.
\end{statement}
\begin{proof}
\step{1}{1} $N\le2$. \pf Every permutation type of one or two particles has $f^\lambda=1$, so $M_N=0$.
\step{1}{2} The state. Let $\psi=(\ket{01}+\ket{10})/\sqrt2$ and
$\rho=(1-\frac1N)\ket{00}\bra{00}+\frac1N\ket\psi\bra\psi$. Then $L_N^S(\rho)=0$.
\pf Let $\ket{W}=N^{-1/2}\sum_i\ket{1_i}$ be the equal superposition of the $N$-bit words with a single $1$. The vector
$N^{-1/2}\sum_i(\psi\text{ on pair }i,\ \ket{00}\text{ on the others})
=(\ket{W}_A\ket{0^N}_B+\ket{0^N}_A\ket{W}_B)/\sqrt2$ lies in $\Sym^NV$ and has one-pair marginal $\rho$. Alice's halves are
in a symmetric state, where $f^\lambda=1$, so its yield is $0$.
\step{1}{3} The measurement. For $0<t<1$ let $k_0=\mathrm{diag}(t,1)$ and $k_1=\mathrm{diag}(\sqrt{1-t^2},0)$. After outcome
$0$ the state is $\rho_0=(1-w)\ket{00}\bra{00}+w\ket\chi\bra\chi$, with $\chi=(t\ket{01}+\ket{10})/\sqrt{1+t^2}$,
\[
 p_0=\frac{(N-1)t^2}N+\frac{1+t^2}{2N},\qquad w=\frac{1+t^2}{2Np_0},\qquad Nw>1 .
\]
\pf Apply $k_0\otimes I$ to $\ket{00}$ and $\psi$. $Nw>1$ says $N(1+t^2)>2(N-1)t^2+1+t^2$, that is $t^2<1$.
\step{1}{4} On $\Sym^N\mathrm{span}\{\ket{00},\chi\}$ let $\ket n$ be the occupation vector with $n$ pairs in $\chi$. The
yield is diagonal in $n$, and its entries $b_n$ are positive for $n\ge2$.
\pf $M_N$ commutes with the total number of $1$s in Alice's and Bob's words, which is $n$ on $\ket n$. This gives the diagonal
form. Keep the part of $\ket n$ in which Alice's word has a single $1$. Up to a nonzero factor it is
$\sum_i\ket{1_i}_A\sum_{J\not\ni i}\ket{1_J}_B$, with $\abs J=n-1\ge1$. If Alice's halves were in the symmetric subspace, the
inner sum would not depend on $i$. But for $i'\ne i$ some $J$ contains $i'$ and not $i$. So another permutation type has positive
probability, and for $N\ge3$ qubits every other type has $f^\lambda\ge2$.
\qedstep{1} \pf A state $\Gamma$ with $\Gamma^{(1)}=\rho_0$ has $\sum_nn\,\Gamma_{nn}=Nw>1$, so $\Gamma_{nn}>0$ for some
$n\ge2$, and its yield $\sum_n\Gamma_{nn}b_n$ is positive. The minimum is attained, so $L_N^S(\rho_0)>0$; also $p_0>0$ and
$L_N^S(\rho_1)\ge0$. For $N=3$ direct expansion gives $b=(0,0,\tfrac29\tau,\tfrac23\tau)$ with $\tau=t^2/(1+t^2)^2$. This
sequence is convex, so for $1\le3w\le2$, that is $t^2\ge\tfrac17$, $L_3^S(\rho_0)=\tfrac29\tau(3w-1)$. Outcome $1$ leaves a
mixture of products, of level $0$. Hence
$\sum_xp_xL_3^S(\rho_x)=\tfrac2{27}\,t^2(1-t^2)/(1+t^2)^2$, which is $1/108$ at $t^2=1/3$.
\end{proof}
```

*Then adjust the text that depends on it:*
- After Statement 6: "The error term cannot be dropped: for two qubits at `N=3` the inequality without it fails
  numerically (remark below)." → `The error term cannot be dropped for any $N\ge3$ (Statement~7).` "This is the only statement
  … in this node" → `Statements~6 and~7 are the only ones relating local operations to the Bose ground-state problem in this node; Statement~6 is a corollary: …`
- Remark, from "The first candidate …" to "(for two qubits at `N=3`).": →
  `The first candidate for a natural Bose statement, exactness at each $N$, is false for every $N\ge3$ (Statement~7): the levels $L_N^S$ are lower bounds that converge to a monotone and are not monotones themselves. The numerical search that first showed this (\texttt{test/bo-locc/explore\_levels.py}, \texttt{verify\_violation.py}; outputs \texttt{levels.txt}, \texttt{violation\_check.txt} in \texttt{runs/bo-locc/}) found four excesses among $40$ random trials at $N=3$, the largest $2.637\cdot10^{-4}$, and none in six at $N=4$: random states rarely show the failure.`
- Last sentence of the final remark: "which fails numerically at `N=3`" → `which is false for every $N\ge3$ (Statement~7)`.

I found no violation on the house plane `span{|00>,|11>}` itself (numerical: 468 pairs of real state and diagonal filter at each
of `N = 3, 4, 5, 6, 8`). The example above lives on `span{|00>, (|01>+|10>)/√2}`, the plane with one product point.

## Minor issues and nits
Each can be applied as written.
1. **Statement 6, which dimension.** `bo-formation` H1 assumes `d_A ≤ d_B`; this node does not. The bound is still right,
   because `ε_N(r,d)` increases with `d` and `L_N^S`, `E_F` are symmetric in the parties. Add to step ⟨1⟩1: `If $d_A>d_B$,
   exchange the parties: neither side changes, and the bound with $d_B$ is smaller than the one with $d_A$. The same exchange applies on the output spaces.`
2. **Statement 3(c), leaves of probability zero** have no `ρ_ℓ`. Add before Statement 3: `Leaves with $p_\ell=0$ are dropped from every sum.`
3. **Statement 3(c), classes.** `ρ_c` needs one common space. After "grouped into classes `c`" add `whose leaves have the same
   output spaces`; at the channel `Λ` add `if all leaves have the same output spaces`.
4. **Step ⟨1⟩3 of Statement 3:** the trace on the left is over `A'`: write `$\Tr_{A'}[(k_x\otimes I)P(k_x^\dagger\otimes I)]$`, and
   "(moving `k_x` around the trace, from `A'` to `A`)".
5. **Statement 4:** say `with $0^0=1$` at the definition of `w_n`, and `for $n_y\ge1$` in (c).
6. **After Statement 4:** "When two measured bosons have different outcomes their states differ" is not always true (take
   `K_1 ∝ K_0`). Write "their states can differ".
7. **Statement 5:** "quantum operations (completely positive maps)" is undefined and omits the trace. Write `Both have the form
   $\Gamma\mapsto\sum_jL_j\Gamma L_j^\dagger$, so they are quantum operations (the literature's completely positive maps); they do not increase the trace when $F\le I$, as for every $K_x$ of \usehyp{H2}.`
8. **Closest prior results, inside the project.** Statement 1 with one invertible matrix is already in the repo. Add: `For one
   invertible $K$ the map $\mu\mapsto\mu_x$ is a bijection onto $\mathcal M(\rho_x)$ and is known here: \texttt{fd-ensembles},
   ``Changing the input state'' ($K=\sqrt\rho$), \texttt{rb-symplectic}, Statement~4 (real), and \texttt{qb-symmetry}, Statement~4 (complex $2\times2$, under review). New here are singular and non-square $K$, where rays can be lost, and the sum over outcomes.`
9. **Vidal's equations.** The mixed-state step that Statement 2 generalises is Eqs. (25)–(28); (22)–(24) are the pure-state step,
   our 3(a). Replace "Eqs. (24)–(28)" by "Eqs. (25)–(28)".
10. "any instrument with one matrix per outcome": "instrument" is undefined; write "any measurement".
11. `dag.md` (orchestrator): the row lists only `rf-duality`; the node also uses `fd-ensembles`, `fd-fock`, `bo-formation`, and
    `rf-flat` for the check. The row should also carry Statements 5–7.
12. `test/bo-locc/verify_violation.py` ignores its arguments and always overwrites its file in `runs/`.

## The points the task named
- **Annihilated rays (`q_x(P)=0`).** Handled: `K_xPK_x†` is then the zero matrix, and `q_x g∘Φ_x` extends continuously by zero.
- **Measurability.** Handled: `Φ_x` is continuous on the open set `{q_x>0}`.
- **Outcomes of probability zero.** Handled in Statements 1–2; one sentence is missing in 3(c) (minor 2).
- **Non-square `K_x`.** Allowed by H2; `μ_x` lives on rays of `H'` and gives full mass to those of `supp ρ_x`.
- **Where locality is used.** Only in 3(a): Alice's map leaves Bob's reduced state unchanged on average. It is proved on the page,
  with concavity of entropy, not cited. The proof is not restricted to one-way messages: (c) covers any finite tree of rounds.
- **Bosonic level.** Statement 6 holds at each finite `N ≥ 2` with an explicit error. Without the error it is false for every `N ≥ 3`.
- **What is old.** Rightly credited: 3(b) for `E_F` is Bennett et al., Theorem, Eq. (8), from the Lemma, Eqs. (6)–(7), with
  Eq. (14) for Bayes; finite rounds are their paragraph after Eq. (16). General concave costs are Vidal's Theorem 2,
  Eqs. (17)–(20); the pure-state converse is his Lemma 1 and Theorem 3.
- **Agreement with `qb-symmetry`.** The two agree. With `K` invertible on a two-dimensional `V`, `q = t_L`, `Φ = K_L` and `μ_x = L_*μ` (its
  Statements 4 and 6(a)). Its 6(b) gives `Σ p_x C(ρ_x) = Σ_x|det k_x|·C(ρ) ≤ C(ρ)`, in line with Statement 2 here. It
  covers invertible matrices only; singular ones are only here. The names differ, and the dictionary should pick one set.

## The two standards
**Elementary.** Nothing major. Undefined on the spot: "completely positive" (minor 7) and "instrument" (minor 10).

**From the Book.** Statements 1 and 2 are the natural form, and short. Statement 5 is best stated for a general `V`. A natural
finite-`N` Bose statement seems to be in reach. By Statements 2 and 3, the least condensate yield over *mixtures of condensates*,
that is the roof of `P ↦ Tr(M_N P^{⊗N})`, is monotone as soon as this yield is a concave function of Alice's reduced state. For
two qubits it is concave in the Schmidt weight on a grid of 2001 points at `N = 3, 4, 5, 6, 8, 12, 20, 40`; at `N = 3` it is
`(2/3) det τ_A`. This is numerical, except at `N = 3`. If it holds, the failure in Statement 7 comes only from
bosonic states that are not mixtures of condensates. That would be worth a remark marked open.

## Checked
All my scripts are in `scratch/review-bo-locc/` and import nothing from `src/` or `test/`.
- **Author's checks**, rerun in a scratch copy: `check.txt` and `violation_check.txt` are identical apart from commit and
  runtime. `levels.txt` agrees to at most 1e-8 in the levels and the same four violations. I compared every number quoted in "Check" with
  `runs/`, among them 0.999414, 1.4e-9, 1.06e-3, 4.5e-2, 2.637e-4 and the three margins: all match.
- **`check_statements.py`** (seed 505): Statement 1 with `C^3 → C^2, C^5`, killed rays and a zero matrix among the `K_x` (errors
  4.4e-16 and 1.1e-16); 3(a) holds, and a non-local unitary breaks it (entropy 0 → 1); Statement 4 at `N=3, k=2` with non-square
  `K_x` (5.6e-17); Statement 5 (table above); the circle formulas.
- **`w_exact.py`**: Statement 7 in exact arithmetic at `N = 3` (value 1/108), and `b_n` in closed form at `N = 3, 4`. Best excess on a
  coarse grid of `t`: 0.0092, 0.0093, 0.0077, 0.0065 at `N = 3, 4, 5, 6` (floating point). Also the concavity scan.
- **`w_dual.py`, `w_sdp.py`**: explicit dual matrices on the full 20-dimensional space approach the hand value from below at
  `t² = 0.2, 1/3, 0.5, 0.8`. The plain semidefinite programme gives 0.00925925 at `t² = 1/3`, but up to 1.1 % too little at the
  others. The cause is almost certainly the rank-deficient marginal, where the programme has no interior point. The author's instances
  have full rank and carry explicit bounds on both sides, so they are not affected.
- **`scan_disc.py`**: the house plane, no violation (numerical).
- **Sources.** Both folders were missing from `refs/` on this machine. I fetched them again from arXiv (`paper.pdf`, `paper.txt`,
  `src`; no `abstract.txt`) and read the passages cited.
- **A slip of mine.** Running `verify_violation.py --help` rewrote `runs/bo-locc/violation_check.txt`; only the commit stamp changed. I
  restored the committed content, and `git status` shows the file clean.

Not checked: a certified version of the author's three random violations (Statement 7 makes it unnecessary); whether an earlier paper has
Statement 5 or 7; protocols outside Statement 3(c). `session/` was not read.

## Round 2
Reviewer: Claude Opus 5.6 (the round 1 reviewer). Version read: `bc1a93b`.
Verdict: **ACCEPT** (final), for the node **without passages A–C below**, which must carry the mark given here. No blockers, no major issues.

All three majors of round 1 are met. I found no error in passages A–C either. But they are mathematics written today by Opus 5.6,
and no other model has read them. By `waves/wave-07.md` ("Who may accept what") my reading cannot accept them. It is
also not independent: A, B and the formulas of C were proposed in my own round 1.

### What is accepted, and what is only marked

| | Passage | Origin | My reading |
|---|---|---|---|
| **A** | Statement 5, third paragraph ("If the orbitals range only over a subspace `V` …"); the two examples after it; the part of step ⟨1⟩6 from "For orbitals in `V`" on; the sentence "On a smaller support there are further cases …" after the proof | my round 1, checked and extended by the author | correct |
| **B** | "At `N=3` the error term cannot be dropped: an exact example", and the sentences in the two remarks that rest on it | my round 1, recomputed by the author | correct |
| **C** | "On the circle": the last paragraph (real rays) is a new proof by the author; the formulas before it specialise Statements 1–4 and 6 | author; formulas from my round 1 | correct |

**The node can stand as accepted with A–C marked.** Statements 1–4, the first two paragraphs of Statement 5 and Statement 6 do not use
them; these are the Opus 5.5 draft with small repairs, and I re-derived them in round 1. Without B, the failure at `N = 3` is
still supported numerically (`levels.txt`, `violation_check.txt`). The open remark on mixtures of condensates is also new, but it
claims only an implication from Statements 2 and 3 and a numerical scan, and says "open". It needs no mark.

**The mark.** One paragraph directly after the header, before "Two qubits in the span of …":

```latex
\paragraph{Reading status.}
Three passages, marked $\dagger$, were written on 2026-12-22 by Claude Opus 5.6 and have been read by no other model: the part
of Statement~5 about a subspace $V$, with its examples and its part of step $\langle1\rangle6$; the exact example at $N=3$;
and the paragraph ``On the circle''. They are \textbf{not yet accepted} and need a review by another model. Statements~1--4,
the part of Statement~5 about all orbitals, and Statement~6 do not use them.
```

And the sign, at these places:
- Statement 5: `$\dagger$ If the orbitals range only over a subspace` …; `$\dagger$ Two examples on` …
- Step ⟨1⟩6: `$\dagger$ For orbitals in $V$, apply steps` …
- After that proof: `$\dagger$ On a smaller support there are` …
- `\paragraph{$\dagger$ At $N=3$ the error term cannot be dropped: an exact example.}` and `\paragraph{$\dagger$ On the circle.}`
- First remark: `\textbf{It fails at $N=3$}$^\dagger$, by the exact example` …
- Last remark: `which fails at $N=3$ (exact example after Statement~6, $\dagger$)`.

In `dag.md`, "accepted" should be followed by: "except the passages marked † (Statement 5 on a support `V`, the exact example at
`N = 3`, the circle), reviewed by the same model; they need a review by another model".

### 1. The three majors
**Major 1: met.** The first part of Statement 5 uses only a matrix `H → H'`, so it applies to `K_xJ`. On `span{|00>,|11>}`, `F_x` is
diagonal because `<0|1> = 0` on Bob's side, and the two cases follow. `Z`: `F_0 = diag(1,0)`. `X`: `(k_±⊗I)(α|00>+β|11>) =
|±>(α|0>±β|1>)/√2`, so `F_± = I/2`. Neither `k` is a multiple of an isometry of `A`, so by the second paragraph neither rule is
linear on all of `A⊗B`. The table in part (F) agrees. The new title is right; the old one was false for the rank-one case.
The new matrices `L_j` in step ⟨1⟩5 give the stated map, with trace `Tr(Γ(F⊗I))`.

**Major 2: met, and the author is right.** My last sentence cited Statement 5, whose proof uses condensates of all complex rays. The new
proof, re-derived:
- For real unit `ζ` and real `u` with `v = (K_±J)^T u`, a linear extension makes `(v·ζ)^{2N}/(ζ·F_±ζ)^{N−1}` a real polynomial of degree
  `2N` in `ζ` on the unit circle. Restoring lengths gives the displayed identity.
- `K_±J` is real of rank 2 for `|a| < 1`, so some `u` gives `v ≠ 0`.
- `ζ·F_±ζ` is positive definite, so it has no real linear factor and is irreducible. It can then divide the left side only by being
  proportional to `ζ·ζ`, that is `a = 0`. This is excluded, and `N − 1 ≥ 1`. The proof is complete.

By exact division: at `a = 1/3`, `N = 2, 3`, three choices of `v`, it never divides; at `a = 0` and `a = 1` it does. The formulas
for `q_±`, the new point, `p_±`, `m_±` and the concurrence hold as symbolic identities, and `4u + 3u²` is right for `r = d_A = 2`.
`K_± = √ρ(±a)` and the reading of `rb-symplectic`, Statements 2–4 and 6, are right.

**Major 3: met for `N = 3`.** By my own code (sorting Alice's words by Bob's word, not the author's 64-dimensional routine) and by hand:
`p_0 = 4/9`, `p_1 = 5/9`, `w = 1/2`, `χ = (|01>+√3|10>)/2`, `b = (0, 0, 1/24, 1/8)`, all at least `(n−1)/24`, mean of `n` equal to
`3/2`, `L_3^S(ρ_0) = 1/48`, sum `1/108`. I also read `exact_n3.py`: the symmetriser acts on Alice's letters only, marginals are compared
on all three pairs, both bounds are explicit, and `√(1−t²)` enters only through its square. The sentence on `N ≥ 3` ("is proposed …
and is not yet accepted") claims nothing. "For `N ≥ 4` see the proposed proof named there" leans on it a little; see minor 4.

### 2. The changed sentences
Nothing is called proved, accepted or new that is not, once the mark is in place. `qb-symmetry` is cited as known and is accepted in
`dag.md`. The Vidal range (25)–(28) is right.

### 3. The numbers
Every new or changed number matches its file: `exact_n3.txt`; part (F) of `check.txt` (below 1e-15; 3.9e-2 to 4.7e-2; 3.9e-2, 5.0e-2);
part (G) (8.2e-13, 2.9e-8, no violation); `condensate_yield.txt` (`N = 3,…,60`, 1001 points); `levels.txt`; `violation_check.txt`.
Parts (A)–(E) of `check.txt` are unchanged. I did not rerun the author's scripts, as agreed.

### 4. The shorter step ⟨1⟩4 of my Statement 7
**It is right.** Write `C(N,k)` for the binomial coefficient.
- The part of `|n>` with one `1` at Alice has weight `C(N,n)·n·t^{2(n−1)}` out of `C(N,n)(1+t²)^n`.
- `Σ_i|1_i>Σ_{J∌i}|1_J>` has squared length `(N−n+1)·C(N,n−1)`. For each `J` the overlap with `W` is `(N−n+1)/√N`, so the
  symmetric share is `(N−n+1)/N` and type `(N−1,1)` has the share `(n−1)/N`.
- The other sectors add nothing negative, because `M_N` commutes with Alice's number of `1`s. So the bound on `b_n` holds, and it is positive for
  `n ≥ 2`, `N ≥ 3`, `t > 0`.

I checked the weight for symbolic `t`, `N = 3,…,7`, all `n ≥ 1`. It is better than my argument by contradiction. Statement 7 stays a proposal
read by one model only.

### Minor issues (exact text; no further round)
1. After Statement 6, "This is the only statement relating local operations …" is contradicted by the example below it. Replace "This is the only
   statement" by `This is the only general statement`.
2. Circle: "The numerators and denominators are affine in `$e^{\ii\theta}$`" → `are affine in $\cos\theta$ and $\sin\theta$`.
3. Real rays: replace "would give, for a real `$v\ne0$`, a real polynomial `$p$` with" by `would give, for each real vector $u$ with
   $v=(K_\pm J)^{\mathsf T}u\ne0$ (such $u$ exist, since $K_\pm J$ is real of rank two; $J$ as in Statement~5), a real polynomial $p$ with`.
4. First remark: "For `$N\ge4$` see the proposed proof named there." → `For $N\ge4$ nothing is established here.`
5. Closest prior results: "What this node adds:" → `What this node adds to these two papers:`.
6. First remark: "(in general it is not linear; Statement~5 lists the exceptions)" repeats "in general" →
   `(it is linear only in the cases listed there)`.
7. The status in `\nodehead` changes from `draft` when the orchestrator lands this.

### Checked
`scratch/review-bo-locc/r2.py` (exact, own code, imports nothing from `src/` or `test/`; command in its header) covers the `N = 3` example, the circle
identities, the real-ray division and the weight formula. The node compiles: 11 pages, two overfull lines below 3 pt.
Not checked: whether an earlier paper has Statement 5 or the `N = 3` example; the concavity scan beyond `N = 40`, my own range in round 1.
