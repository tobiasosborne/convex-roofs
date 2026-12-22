# Review of bo-sectors — round 1
Reviewer: Claude Opus 5.6 (another instance of the author's model; the node stays `draft` until a reader from another provider has seen it)
Verdict: ACCEPT

Statements 1–4 are true as stated, and every step follows from what it names. The constants are right. I found no false
number. Minor 1 is a comparison that is not supported and must be applied. Minor 2 is a shorter form of Statement 3, which
I recommend.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

1. **The comparison with `bo-toeplitz` leaves out half of that bound (apply this one).** The upper side of `bo-toeplitz`,
   Statement 2, is `min{b_N, η_N osc f}`, not `b_N`. At a fixed `ρ` of full rank on `A⊗B`, `η_N = O(1/N)`, so there it gives
   `E_F − L_N^T ≤ η_N log₂a = O(1/N)`. The explicit bound the node gets from (bor-rate) is `O(log N/N)`, which is weaker at
   such a state. In the remark "What this says, and what is open", replace the first sentence ("For the entropy … not on
   $\supp\rho$.") by
   > For the entropy, \eqref{eq:bos-levels} improves the part of \texttt{bo-toeplitz}, Statement~2, that is uniform in $\rho$: its
   > $\varepsilon_N$ and $b_N$ are at best of order $N^{-1/2}$ for a cost that is not constant. At a fixed $\rho$ of full rank on
   > $A\otimes B$ the upper side there is also at most $\eta_N\log_2a=O(1/N)$, which \eqref{eq:bos-levels} with
   > \eqref{eq:bor-rate} does not reach. Here $T_N$ is formed on all of $A\otimes B$, not on $\supp\rho$.

2. **Statement 3 has a shorter form with a meaning, and it answers the last remark of the node.** The sum over subsets
   collapses, because `Σ_{K∋j} ∏_{i∈K∖j} 1/(v_j−v_i) = ∏_{i≠j}(1+1/(v_j−v_i))`. The coefficients that result are the
   probabilities that the next particle adds a box in row `j`. Checked exactly in 151 sectors, and the meaning of `p_j` by sampling.
   Replace the statement, from "Put $M=N+ab$" to the end of the two-qubit display, by
   > Put $M=N+ab$, $v_i=\lambda_i+b-i+1$, $H_n=\sum_{k\le n}1/k$ and
   > \begin{equation}\label{eq:bos-t}
   >  (\ln2)\,t_\lambda=H_M-\frac1M\binom a2-\sum_{j=1}^ap_jH_{v_j},\qquad
   >  p_j=\frac{v_j}M\prod_{i\ne j}\Big(1+\frac1{v_j-v_i}\Big).
   > \end{equation}
   > Here $p_j$ is a probability: if Alice's type on $N$ copies of a random $P$ is $\lambda$, then on $N+1$ copies it is $\lambda$ with
   > row $j$ longer by one with probability $p_j$. In particular $(\ln2)t_\lambda$ is rational. Two qubits, with $v_1=N-j+2$, $v_2=j+1$:
   > \[
   >  (\ln2)\,t_{(N-j,j)}=H_{N+4}-\frac{1+v_1H_{v_1}\big(1+\frac1{v_1-v_2}\big)+v_2H_{v_2}\big(1-\frac1{v_1-v_2}\big)}{N+4}.
   > \]

   (The line "At $N=2$ this is …" stays.) In the proof, put at the start of step ⟨1⟩3:
   > Write $h[y_1,\dots,y_k]=\sum_jh(y_j)\prod_{i\ne j}(y_j-y_i)^{-1}$ (divided differences) and $h[l_K]$ for the points $l_i$, $i\in K$.

   Replace the claim of step ⟨1⟩4 by
   > $\E\sum y_i\ln y_i=G'(1)=\binom a2+\sum_K\chi[v_K]=\binom a2+\sum_j\chi(v_j)\prod_{i\ne j}\big(1+\frac1{v_j-v_i}\big)$, with
   > $\chi(v)=v(H_v-\gamma)$, $v_K=(v_i)_{i\in K}$ and $\gamma$ Euler's constant.

   Replace the QED step by
   > \step{1}{5} $p_j$ is the probability named in the statement.
   > \pf Let $s_\lambda(x)=\det[x_i^{l_j}]/\prod_{i<j}(x_i-x_j)$, the trace on $U^A_\lambda$ of a matrix with eigenvalues $x$. As in step
   > $\langle1\rangle3$ with $q=1$, $s_\lambda(x)\sum_ix_i=\sum_js_{\lambda+e_j}(x)$, where $s_{\lambda+e_j}=0$ if row $j$ cannot grow. So
   > $U^A_\lambda\otimes A$ contains each allowed $U^A_{\lambda+e_j}$ once (characters determine the multiplicities), and given $x$ the
   > two types $\lambda$, $\lambda+e_j$ occur together with probability $f_\lambda s_{\lambda+e_j}(x)$. Given $\lambda$ the second therefore has probability
   > $\E[s_{\lambda+e_j}(x)/s_\lambda(x)]=\frac1M\E[s_{\lambda+e_j}(y)/s_\lambda(y)]$, which is $p_j$ by the $j$-th term of step $\langle1\rangle3$ at $q=1$.
   > \qedstep{1} \pf $\E[s\ln s]=M(H_M-\gamma)$ in the same way. Since $\sum_jp_j=1$, the terms with $\gamma$ cancel. Insert in step
   > $\langle1\rangle2$ and divide by $M$.

   In step ⟨2⟩2 of Statement 4 replace "By \eqref{eq:bos-t} (with $\chi$ for $\eta$, $H_M-\gamma$ for $H_M$)," by
   > By steps $\langle1\rangle2$ and $\langle1\rangle4$ of the proof of Statement~3,

   In "Is this the natural form?" replace the first two sentences by
   > Statements~1 and~3, we think, yes: \eqref{eq:bos-t} has Page's formula as its case without particles, and its weights are the
   > law of the next box. We have no derivation that uses only this and avoids the integral over $y$.

3. **The open question has a precise candidate route.** The means satisfy `t_λ = Σ_j p_j t_{λ+e_j}` (conditional means; checked
   exactly). If also `m_λ ≤ Σ_j p_j m_{λ+e_j}` in every sector, then iterating and letting the number of particles grow gives
   `m_λ ≤ E[S|λ] = t_λ`, that is `T_N(S) ⪰ M_N` for all `N`. I tested the inequality in floating point. It held in every sector tried:
   2×2 to `N=400`, 2×3 to 300, 2×12 to 200, 3×3 to 50, 3×8 to 40, 4×4 to 20, 5×6 to 13. The least value of `N²·(difference)` was
   0.10 nats, for `N ≥ 2`; at `N=1` it is an equality. **It is not proved.** After "and it held in every sector computed." insert, if wanted:
   > It would follow from $m_\lambda\le\sum_jp_jm_{\lambda+e_j}$ for all $\lambda$: $t_\lambda$ satisfies this with equality, and as particles are added
   > the mean of $m$ tends to $\E[S\mid\lambda]=t_\lambda$. This inequality is numerical only (the review, \texttt{scratch/review-bo-sectors/mart.py}).

   The script is in untracked scratch: port it into the node's check before citing a number.

4. **"reached at the smallest spin" holds in the limit only.** The node's own table run has the largest difference at `N=50` on
   the type `(50,0)`. In Statement 4 replace "for two qubits $\kappa=\frac32$, reached at the smallest spin." by
   > for two qubits $\kappa=\frac32$, the coefficient at the smallest spin (at a given $N$ the largest difference can sit elsewhere:
   > at $N=50$ it is at $(50,0)$).

5. **On the circle, two sentences say something else than they mean.**
   (a) "No type is a subspace of it" can be read as false: `|00⟩^{⊗N}` has type `(N)` with certainty. Replace the sentence up to the semicolon by
   > For $N\ge2$ this space does not split into types: the projectors $Q_\lambda$ do not map it to itself;

   and continue "the occupation $n$ has type …" as before.
   (b) "This is the circle's $t_\lambda$, and $b_n$ is its $m_\lambda$" pairs a number indexed by `j` with one indexed by `n`. Replace from
   "and $\E[f\mid j]$ is its average" to "on a sector." by
   > and $\E[f\mid j]$ is its average over $n$ given $j$. With $n$ in place of the sector, $\E[f\mid n]$ plays the part of $t_\lambda$ and $b_n$ that
   > of $m_\lambda$; but $\E[f\mid n]$ is a conditional mean, not the value of an operator on a sector.

   (c) Optional, for the second house example. Over all complex rays of the same span the phase symmetry is back, `n` is a true
   sector, and the formula is rational again. After the previous text:
   > For the uniform law on all complex rays of this span (the sphere), $t$ is uniform on $[0,1]$, $T_N(S)$ is diagonal in $n$, and
   > its entries are $\frac1{\ln2}\big[H_{N+2}-\frac{(n+1)H_{n+1}+(N-n+1)H_{N-n+1}}{N+2}\big]$ (the same integral).

6. **A consequence for the house example is left unsaid.** At `ρ_s` the two half logarithms cancel. After Eq. (bos-levels) add
   > For the logical state $\rho_s$, $0<s<1$ fixed (on the circle's disc the point $x=s$, $z=0$), the bracket is $\frac12\log_2N/N+O_s(1/N)$
   > (\texttt{bo-rate}, Eq.~\eqref{eq:bor-half}), so $\EF(\rho_s)-L_N^T(\rho_s)\le O_s(1/N)$.

   Add `bo-rate`, Statement 2, to the header in that case.

7. **The level in Eq. (bos-levels).** `bo-schur`, Statement 2, forms `L_N^S` on `supp ρ`; the node works on `A⊗B`. They agree, but this
   should be said. Append to the QED step of Statement 4:
   > (There $L_N^S$ is formed on $\supp\rho$. It is the same number here: a state $\Gamma$ with $\Gamma^{(1)}=\rho$ lives on $\Sym^N\supp\rho$, and $M_N$
   > there is the compression of $M_N$ here. For $T_N(S)$ this fails.)

   The header should read "\texttt{bo-schur}, the decomposition before Statement~1 and Statement~2".

8. **Lahiry.** The closing sentence of Theorem 5.10 stands under Assumptions 5.7–5.8, and 5.8 asks for a continuously
   differentiable function up to the boundary, which the entropy is not. What is needed follows from Theorem 5.4 alone. Replace
   "Lahiry (2026), Theorem~5.4 and the text after Theorem~5.10, shows that for any unitarily invariant prior the best estimate of a
   function of the spectrum, in mean square, is its mean given the type;" by
   > Lahiry (2026), Theorem~5.4, shows that for a unitarily invariant prior and a loss that depends on the spectrum only, measuring the
   > type loses nothing; for the squared error the best estimate is then the mean given the type (stated after Theorem~5.10's
   > expansion for smooth functions; the entropy is not smooth at the boundary, but this step does not need it);

9. **Plain words.** Three things are used before they are said.
   After "and permutations act on $[\lambda]$ only, irreducibly" insert "(no proper nonzero subspace is kept by all of them)".
   At the end of "What is already accepted" insert
   > In words: $T_N(S)$ weighs each state $P^{\otimes N}$ by its entropy; $m_\lambda$ is the number of ebits per pair that Alice and Bob share for certain
   > once the type $\lambda$ is known. The least mean of either operator at one-body density $\rho$ (its \emph{level}) approximates the entanglement of
   > formation $\EF(\rho)$.

   In Statement 1 replace "the two level problems" by "the two levels".

10. Nits.
    - Step ⟨2⟩1(iii): add "(here $l_i\ge1$, since $i<j$)" after "$v_i=l_i+c+1\le(c+2)l_i$".
    - Step ⟨1⟩2 of Statement 2: "There are at most $(N+1)^{a-1}$ types, one for each" → "There is one type for each". The count is not used.
    - `Λ` is the dictionary's lift and `σ` is Alice's state. Add "($\Lambda$ and $\sigma$ are local to this proof)" at "Work in nats."
    - The last parenthesis of "Closest prior results", on a slip in a draft of the plan, is true but does not help the reader. Delete it.

## The two standards
**Elementary.** Type, sector, divided difference and harmonic number are defined on the spot. "Irreducibly", the yield and the
level are not (minor 9 supplies them; all are in `dictionary.tex`). Weyl's dimension and character formulas are cited, with
their explicit form written out. The Duistermaat–Heckman measure is named only, and the node says that it is not used.
**From the Book.** Statement 1 is the natural form and short. In Statement 2 the proof is a count, as it should be. Statement 3
should be restated (minor 2). Statement 4 is the natural statement and `κ` is the right number; the proof is bookkeeping, but I
see no shorter one that gives the bound for every `N` and every row of length zero. To shorten the node I would cut the prose
of "Check" to items (1)–(4) in one line each and keep the table.

## Checked
All my scripts are in `scratch/review-bo-sectors/`, import nothing from `src/` or `test/`, and are run with
`nice -n 10 bin/light -- .venv/bin/python -B <script>` (`check.py`, 7 s, seed 7; `mart.py`).
- **Statement 1.** `bo-rate`, step ⟨1⟩3 (⟨2⟩1), gives the single copy and the scalar for any `B`; the rest is a trace. `Σ d_λ = D_N`
  exactly for five pairs `(a,b)`. `Pr(λ)` by sampling: 0.38075 against 0.38095 for (4,1) in 2×3, 0.02132 against 0.02131 for (3,2,1) in 3×3.
- **Statement 2.** Re-derived: denominators, degree `ab−a`, the powers of `N`, the constant (6 for two qubits). The weights are ordered on
  both sides of the limit, so no factor `a!` is missing.
- **Statement 3.** Every step re-derived: the density, the homogeneity degree `M−a`, the determinant integral, the expansion over
  subsets, the derivative at `q=1` (one per pair), and `Σv_i + C(a,2) = M`. My values, in nats: (5,2) in 2×2 by integration 0.4914683,
  formula 0.4914683. By sampling 400 000 states: (4,1) in 2×3 0.49126 ± 0.00019 (0.49147); (3,2,1) in 3×3 0.78912 ± 0.00027 (0.78906);
  (2,2,2) in 3×3 0.83463 ± 0.00034 (0.83490); (4,1,0) in 3×4 0.77284 ± 0.00018 (0.77289). 173/540 and 9/20 by hand.
- **Statement 4.** The four bounds, both constants of the assembly, `S_r`, `σ`, `ab−½−σ = κ` and the three cases re-derived by hand, with
  `l_a = 0` and `N=1` separately. Steps ⟨1⟩1 and ⟨1⟩2 hold with positive slack in every sector of seven pairs from 2×2 (`N ≤ 120`) to 5×5
  (`N ≤ 9`), zero rows included. Signs of Eq. (bos-levels) checked from the operator inequality. `c_{22} = 35.9`.
- **On the circle.** `Pr(n)` and `E[f|n]` against integration for all `n` at `N=2` and `9`; the singlet's 1/8; the limit density. The
  positivity of `E[f|n]−b_n` and the coefficients at `N=400` are marked numerical, and no rate is claimed.
- **Numbers.** The table, the slopes, 0.0577, 0.0149, 0.997, 0.571 and "below 0.9" agree with `runs/bo-sectors/check.txt`. I did not rerun the
  author's script. The node compiles on its own (5 pages, no overfull lines).
- **Citations opened.** Matsumoto–Hayashi (3), (C1)–(C2) and the display after; Christandl–Schuch–Winter (10); Keyl–Werner (10); Christandl et
  al., Cor. 5.16 and (6.1)–(6.2); Hayden–Leung–Winter, Lemma II.4; Lahiry, Theorems 5.4 and 5.10 with Assumptions 5.7–5.8; `bo-toeplitz`
  Statement 2; `rb-formation` Statements 1 and 3. All are as cited, except as in minors 1 and 8. `an-smoothed-ef` is used for comparison only.
- **Novelty of Statement 3.** One more search found no such formula, which again does not show that it is new. It turned up
  arXiv:2512.22942, on the mean entanglement entropy of random states of fixed total spin. From the search summary this is a different
  question (a random state inside a sector, not a random `P` given its type). I did not read it; a reader should before the node is called new.

**Not checked.** The author's dense-matrix check (2) and the slopes at `N = 24000`; the text of `rf-duality` and `fd-fock` beyond the
equations cited; a proof of the inequality in minor 3.
