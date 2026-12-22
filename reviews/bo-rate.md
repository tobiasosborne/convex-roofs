# Review of bo-rate — round 1
Reviewer: Claude Opus 5.6 (author: GPT-6 Astra)
Verdict: ACCEPT

**The draft is complete.** Both statements are proved on the page, given the nodes and papers it names.
I re-derived every step before reading the survey the author was pointed to, and found no false
statement and no gap. The upper bound has order `log N/N` with constants depending only on
`a = d_A` and `q = d_A·rank(tr_A ρ)`, so not on `λ_min(ρ)`. The matching lower bound, with a
state-dependent constant, holds at every entangled state. What remains is minor; replacement texts are below.

## The points the task asked to attack

1. **Exponent and logarithm: right.** The node does not use the session's route (`O(N^{-1/3} log N)`, from
   Lewin–Nam–Rougerie Theorem 2.2) or any trace-norm rounding. It proves
   `c_ρ log N/N ≤ E_F − L_N^S ≤ C_{a,q} log N/N`.
2. **`λ_min`: absent from the upper bound.** `ρ` enters it only through `q`, an integer that can only drop
   when the rank drops. The lower constant is `Δ(ρ)²/2`, which tends to zero towards separable states, as it must.
   In Statement 2 the constants do degenerate as `s → 0` and `s → 1` (m5).
3. **Against `bo-formation`.** The node writes down no such comparison. I computed it for `d_A = d_B = 2`, `r = 2`, `q = 4`
   (`scratch/review-bo-rate/sectors.py`). "Block" is `bof-block` minimised over `k`; the trivial bound is 1:

   | N | Statement 1 | block | `bof-rate` |
   |---|---|---|---|
   | 16 | 1.401 | 1.000 | 3.818 |
   | 32 | 0.876 | 1.000 | 3.066 |
   | 128 | 0.303 | 0.924 | 1.957 |
   | 512 | 0.0960 | 0.622 | 1.244 |
   | 32768 | 0.00242 | 0.157 | 0.326 |

   Statement 1 drops below 1 at `N = 27` and is smaller than the block bound at every `N` from 27 to 1500 (all checked).
   It drops below `E_F(ρ_{4/5})` at `N = 42`; `bo-formation` gives `N = 300` for its own bound.
   Up to `N = 26` it says less than the trivial bound.
4. **Optimality.** The node claims the order at each fixed entangled state, and the coefficient `1/2` for `ρ_s`, `0 < s < 1`.
   Both are proved. It does not claim that the general constants are sharp. They are not: see m1 for this family.
5. **Pure states.** The lower bound holds. The upper bound is true but weaker than the exact deficit of `bo-schur` (m6).
   At the Bell state the coefficient of `log₂N/N` is 1, not 1/2. Statement 2 rightly excludes `s = 1`, but the node should
   say that the coefficient jumps there (m1, m5).
6. **Product and separable states.** The gap is exactly zero. This follows from `0 ≤ L_N^S ≤ E_F = 0`, not from the upper
   bound, which stays positive. The node's QED step argues it correctly.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

**m1. No paragraph "On the circle".** `CLAUDE.md` requires one. It is also where the node meets two accepted results it does not
name. Add before "Check.":

```tex
\paragraph{On the circle.}
Take a real state $\rho=(I+zZ+xX)/2$ on the span of $\ket{00},\ket{11}$ (\texttt{rb-formation}, H1), with
$\EF(\rho)=F(\abs x)$ (\texttt{rb-formation}, Statement~1). Its distance to the separable states is
$\Delta(\rho)=\abs x/2$. Dropping the off-diagonal entries gives a separable state at that distance. For the converse
take $x\ge0$ (otherwise change the sign of $X$) and
$O=X-\ket{01}\bra{01}-\ket{10}\bra{10}$, whose eigenvalues are $\pm1$. On a product vector $\alpha\otimes\beta$ its
mean is at most $2\abs{\alpha_0\beta_1}\abs{\alpha_1\beta_0}-\abs{\alpha_0\beta_1}^2-\abs{\alpha_1\beta_0}^2\le0$,
while $\Tr(O\rho)=x$, so $\frac12\norm{\rho-\xi}_1\ge\frac12\Tr(O(\rho-\xi))\ge x/2$ for every separable $\xi$.
With $a=2$ and $q\le4$, Statement~1 reads
\[
 \frac{x^2}{8}\,\frac{\log_2(N+1)}N\le F(\abs x)-L_N^S(\rho)\le
 \log_2\!\Big(1+\frac3N\Big)+\frac{3\log_2N}{N+3}+\frac{2\log_2(N+2)}N .
\]
On this disc \texttt{rb-formation}, Statement~3, already has the better upper bound $N^{-1}\log_2D$ with
$D=(\lfloor N/2\rfloor+1)(N+1-\lfloor N/2\rfloor)$, of leading coefficient $2$ instead of $5$. Statement~2 gives
the exact coefficient, and it does not depend on $z$: for $0<\abs x<1$, \eqref{eq:bor-remainder} holds for $\rho$ with
$s=\abs x$. Changing the sign of one basis vector of Alice makes $x>0$ without changing the yield. The lower bound on
the level in step $\langle1\rangle4$ uses only the $X$-mean of the feasible state. In step $\langle1\rangle5$ mix the
same two orbitals with the unequal weights that give $\rho$ (\texttt{rb-formation}, Statement~1); each has the same loss.
So the coefficient of $\log_2N/N$ is $0$ at $x=0$, where the gap is zero, and $\frac12$ for $0<\abs x<1$.
At $\abs x=1$, the Bell state, it is $1$: for every $N\ge1$,
\[
 \log_2(N+2)-2\ \le\ N\big(1-L_N^S\big)\ \le\ \log_2N+\tfrac72 .
\]
Indeed the loss is the entropy of the pair $(n,j)$ of occupation and type (\texttt{rb-formation}, proof of Statement~3),
with probabilities $f_j/2^N$ for $j\le n\le N-j$. Binomial coefficients increase up to the middle, so
$(\lfloor N/2\rfloor-j+1)\binom Nj\le2^N$, and $f_j=\binom Nj\frac{N-2j+1}{N-j+1}$ gives $f_j/2^N\le4/(N+2)$: the lower
bound. For the upper bound let $S=N/2-j$ be Alice's total spin. Her state is maximally mixed, so $\E S(S+1)=3N/4$.
Given $j$, $n$ is uniform on $2S+1$ values, of mean entropy
$\E\log_2(2S+1)\le\frac12\log_2(3N+1)$. The integer $\lfloor N/2\rfloor-j\ge0$ has mean at most $\sqrt{3N}/2$, and
comparison with a geometric law, as in step $\langle1\rangle3$, bounds its entropy by $\log_2(e(1+\sqrt{3N}/2))$.
The sum is at most $\log_2(2e(1+\sqrt3/2)N)$.
```

The last display and the extension to `z ≠ 0` are mine, so no second model has reviewed them. I checked both numerically
(below). If the orchestrator prefers not to add unreviewed mathematics, stop after "instead of $5$."

**m2. "Closest prior results" omits the nearest ones and has a stale pointer.** The `(log N/N)^{1/3}` rate is no longer in
Statement 1 of `bo-formation`. The same order at a fixed state was derived earlier in the second survey, §10, which the author's
brief named. The node shares its sector comparison and its binomial count. Replace "In \texttt{bo-formation}, Statement~1, comparing
smaller blocks gives the convergence bound of order $(\log N/N)^{1/3}$ after minimisation at fixed marginal." by

```tex
In \texttt{bo-formation}, Eq.~\eqref{eq:bof-rate} (the corollary on the uniform rate), comparing smaller blocks gives a
bound of order $(\log N/N)^{1/3}$ after minimisation at fixed marginal. On the logical rebit, \texttt{rb-bosons},
Statement~9, and \texttt{rb-formation}, Statement~3, have the order $\log N/N$ uniformly, with a matching lower bound at
the Bell ray only. The order at every fixed entangled state was first derived in this project's second survey
(\texttt{explore/measures-on-cpn-2}, \S10, unreviewed), by the sector comparison of step $\langle1\rangle4$ and the count
of step $\langle1\rangle5$, with an upper constant that depends on $\lambda_{\min}(\rho)$. Predicting the retained
pair removes that dependence.
```

Add `\texttt{rb-formation}, Statements~1 and~3` to the header's dependencies if m1 is applied.

**m3. Relative entropy is used without its formula** (Statement 1, step ⟨1⟩2); the dictionary only names it. Replace
"The excess at $(z,w)$ is the relative entropy $D(\sigma_w\Vert T_{z,A})$. It is nonnegative, and discarding Bob can only
decrease it" by "The excess at $(z,w)$ is the relative entropy $D(\sigma_w\Vert T_{z,A})$, where
$D(\sigma\Vert\tau)=\Tr\sigma(\log_2\sigma-\log_2\tau)$. It is nonnegative, and taking the partial trace of both arguments
can only decrease it".

**m4. Step ⟨2⟩1 of ⟨1⟩3 uses two representation facts without saying where they come from.** (a) That different `U_λ^A` are
inequivalent. After "Alice's unitaries has zero blocks between inequivalent $U_\lambda^A$" insert "(they are irreducible by the
dictionary, and inequivalent because their highest weights $\lambda$ differ, Keyl--Werner, text following Eq.~(16))".
(b) "can be taken real orthogonal" is standard but unsourced. It serves only to match the labels, and the scalar argument needs only one
copy of each pair of local actions. Insert after "real orthogonal": "(a standard fact, used only to make the two labels equal)".

**m5. Say where Statement 2 starts to bind, and that its coefficient is not continuous.** At `s = 4/5` the threshold on `N` is
about 233,508 (my evaluation), so of the 20 tabulated sizes only the last, 262,144, lies in the proved range of the upper half.
There the certified remainder is 2.1412, inside the proved window `[−0.661, 6.380]`. The threshold grows as `s` approaches
either end (1.8·10⁷ at `s = 0.05`, 9.3·10⁷ at `s = 0.95`). Have `check_bo-rate.py` print the threshold and the window into
`check.tex`, so that no number is typed. Then replace the last sentence of the "Closest prior results" remark by "The general
state-dependent leading coefficient and the constant term in \eqref{eq:bor-half} remain open here. The coefficient is not a
continuous function of the state (paragraph ``On the circle''), and the constants in \eqref{eq:bor-remainder} are not uniform as
$s\to0$ or $s\to1$." If the Bell part of m1 is not applied, leave out the clause about continuity.

**m6. Pure states.** After "The estimate is uniform as $\lambda_{\min}$ tends to zero." add: "At a pure state the condensate is the
only feasible preparation, so the gap is the exact deficit \eqref{eq:bo-schur-deficit} divided by $N$, at most $\delta_N^S$
(\texttt{bo-schur}, Statement~1). At a separable state the gap is zero because $0\le L_N^S\le\EF=0$; the upper bound in
\eqref{eq:bor-rate} is not zero there."

**m7. `dag.md` row (orchestrator).** It still states the session's bound. Suggested:
"`Δ(ρ)²/2·log₂(N+1)/N ≤ E_F − L_N^S ≤ log₂(1+(q−1)/N) + (q−1)/(N+q−1)·log₂N + (a−1)(a+2)/(2N)·log₂(N+a)`, `a = d_A`,
`q = a·rank tr_A ρ`, no `λ_min`; for `ρ_s`, `0 < s < 1`, the loss per block is `½ log₂N + O_s(1)`". Depends on: `bo-lastparticle`,
`bo-schur`, `rf-duality`, `rf-flat`. `bo-formation` is only a comparison.

**Nits.** (a) In step ⟨1⟩6 of the first proof "Forgetting $J$ increases entropy" should be "Forgetting $J$
cannot decrease the entropy". (b) `runs/bo-rate/rate.png` is made but never shown. (c) `check_bo-rate.py` compares the levels with Statement 1 only.
Nothing in it tests `e_N`, the sector comparison or the window of Statement 2; I did (below).

## The two standards
**Elementary.** Relative entropy lacks its formula (m3). Highest weight, irreducible action, binomial law and Young diagram are explained in the
node or the dictionary. The one deep import is that relative entropy decreases under partial trace, cited from Ruskai.

**From the Book.** Statement 1 has a good form, and the idea is right: predict the retained pair, and use local symmetry to turn the
prediction into a number per sector. The two parts of the upper bound have a meaning the last remark could state: `e_N` is the price of
predicting one pair from the others, and the last term is the price of reading `H(λ/N)` as `log₂f^λ/N`. The full space `A⊗B_0` is needed
only for the symmetry in step ⟨1⟩3, which is why `q` appears and not `r`. Statement 2 is more natural on the whole logical qubit, with `s` the
size of the transverse Bloch vector (m1). A later revision could state it so.

## Checked
**By hand, all correct.** Statement 1: the overlap `N/(N+q−1)`, also at `N = 1`; the exact mean `e_N`; multiplicity one and the scalar;
the one-site state `diag(λ/N)`; the determinant and the loss of `a(a−1)/2` factors; the mode argument; the sum `(a−1)(a+2)/2`; the
stated coefficient for `N ≥ 2`; the count entropy and both bounds of step ⟨1⟩6, for odd and even numbers of coins; `v ≥ 1−m`;
`E(1−m) ≥ Δ²`. Statement 2: the yield formula, the bound 2 in step ⟨1⟩2, the tail bound, the row sums at both poles, `R_N−x ≤ √(2/N)`,
the threshold, and the lower half at every `N`. The `N = 3` value `(9−√17)/60` agrees with the closed form in `bo-formation`.

**Citations.** The three papers were missing from this checkout. I fetched them from arXiv into the folders `refs/README.md` names and opened
each one. Matsumoto–Hayashi Eqs. (1), (2), (8), (C1), Lemma 1 and Appendices B–C say what the node uses, and the logarithmic term at
distinct positive weights is theirs. Their product form (C2), as printed, has a prefactor that fails at `d = 2`, `n = (1,0)`; the node rightly cites (C1)
and derives the product itself. Their Eq. (3), first line, is the sector comparison, with coefficient `(d²+2d)/(2n)`; the
node's `(a−1)(a+2)/(2N)` is smaller. Keyl–Werner Eq. (16) and the text after it, and Ruskai Theorem 3
Eq. (16) and Theorem 6 Eq. (32), are as cited.

**The author's checks, rerun** (output redirected to `scratch/review-bo-rate/rerun/`): 13 s, all 20 certificates accepted. `levels.csv` and `check.tex` are
identical to `runs/bo-rate/` in every number; only the commit line differs. That covers the certified interval at `N = 262144`,
the normalised gap `[0.618956926944, 0.618957218754]` and the numerical slope 0.499495.

**My own checks** (floating point, no imports from `src/` or `test/`, each run as `nice -n 10 bin/light -- .venv/bin/python -B <script>`):
- `scratch/review-bo-rate/sectors.py` (seed 7). Sector comparison over all diagrams, `a = 2,3,4,5` up to `N = 200, 60, 30, 18`: the largest
  ratio of left side to bound is 0.706. The prediction observable by Monte Carlo (400,000 rays) on six vectors covering the four
  sectors at `N = 2, 3`: the overlap is `N/(N+3)`, two different vectors of one sector give the same value
  (0.9604 and 0.9592; 1.2087 and 1.2066; errors about 0.001), and all values lie below `H(λ/N)+e_N`.
- `scratch/review-bo-rate/disc.py`. Eight states of the logical disc, six of them with `z ≠ 0`, at `N = 8` to `2048`: Statement 1, the
  bound of `rb-formation` and the lower half of Statement 2 hold at every one. The remainders also lie below the upper window, though these `N`
  are below its threshold, so that is only consistent with the statement. At the Bell ray the slope of the loss against
  `log₂N` is 0.991 to 0.9998.
- `scratch/review-bo-rate/bell.py`. The Bell display of m1 for every `1 ≤ N ≤ 2048`: holds; the loss minus `log₂N` is 0.964 at `N = 2048`.
- `scratch/review-bo-rate/orbits.py` (seed 3). Random qutrit condensates up to `N = 20` satisfy both bounds. The operator `O` of m1 has
  eigenvalues ±1 and no positive mean on 200,000 random product vectors.

The node compiles alone (5 pages) with no error, undefined reference or overfull line. With the texts of m1 and m2 inserted it
compiles too; the one unresolved label is `eq:bof-rate`, which lives in `bo-formation`.

**Not checked.** The upper half of Statement 2 numerically at `z ≠ 0` above its threshold; Statement 1's upper bound on generic mixed states
outside the logical disc, except through its proof; whether the general rate is already printed in a paper outside the local folders.
