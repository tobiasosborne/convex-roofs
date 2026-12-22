# Review of bo-holevo — round 1
Reviewer: Claude Opus 5.6 (a fresh instance of the author's model; the node stays `draft` until another model has read it)
Verdict: ACCEPT

Both statements are true as stated, and each step follows from what it names. What is old is called old.

## Blockers
None.

## Major issues
None.

## Minor issues and nits
Each comes with its text.

1. **Two letters carry two meanings.** `H` is the input space and, in "When the average input has less than full rank", also
   the Hermitian witness. `J` is the isometry and, in the first remark, also `J(A|R)`. In the rank paragraph replace the
   passage from "By \texttt{rf-duality}, Statement~3," to the end of the paragraph by:
   > By \texttt{rf-duality}, Statement~3, $\chi_{\mathcal T}(\rho)=\min_W\{S(\mathcal T(\rho))-\Tr(W\rho)\}$ over Hermitian
   > $W$ on $\supp\rho$ with $\Tr(WP)\le S(\mathcal T(P))$ for its rays. With $W$ on a larger space the infimum is the same
   > (\texttt{rf-duality}, Statement~6). That statement shows by an example that it need not be attained for a general
   > continuous cost. Whether it can fail to be attained for an output entropy was not examined.

   The last two sentences are also a correction of strength. The example of Statement 6 is the cost `-sqrt(Tr QP)`, which is
   not an output entropy.
   In the first remark replace "$\chi_{\mathcal T}(\rho)=J(A|R)$, the most that" by
   > $\chi_{\mathcal T}(\rho)=J(A|R)$ (the dictionary's $J$, not the isometry), the most that
2. **"still exceeds $0$" is not always so.** For a pure `ρ` with a pure output, both sides are 0. Replace "and
   \eqref{eq:boh-level} still exceeds $0$ at finite $N$ by the amount by which its yield falls short of its entropy" by
   > and the bound in \eqref{eq:boh-level} exceeds $0$ at finite $N$ by the amount by which its yield falls short of its
   > entropy (nothing, if the output is pure)
3. **Permutation type, yield and condensate are not explained on the page.** After "the receiver reads the permutation type
   of the $N$ halves in $A$." in Statement 2 insert:
   > (The type says how the $N$ halves behave when they are permuted: for a qubit $A$ it is their total spin. The yield is
   > $1/N$ times $\log_2$ of the dimension of the space on which the permutations of that type act. For one pure state in all
   > $N$ pairs, a \emph{condensate}, it is at most the entropy and tends to it: \texttt{bo-schur}, Statement~1.)
4. **The size of the window.** `ε_N` is large at small `N`. For `d_A = d_B = 2` it is 3.34 bits at `N = 3` and first falls below the
   trivial one bit at `N = 27`. On the circle an accepted node has a better bound. After "at $N=3$ this is one minus the closed form in the
   opening of \texttt{bo-formation}." insert:
   > On the circle the excess over $\chi_{\mathcal T}(\rho)$ is at most $N^{-1}\log_2\big((j_*+1)(N+1-j_*)\big)$,
   > $j_*=\lfloor N/2\rfloor$ (\texttt{rb-formation}, Statement~3), which is smaller than $\varepsilon_N$.
5. **Citation of Holevo and Schumacher–Westmoreland.** MSW cite them ([17], [26]) for the product-state capacity, in the
   sentence before Eq. (1). The display after Eq. (2) carries no citation. Replace "(Matsumoto--Shimono--Winter, \S2, the
   display after Eq.~(2), citing Holevo and Schumacher--Westmoreland; those papers were not read)" by
   > (Matsumoto--Shimono--Winter, \S2: Eq.~(1) for product signals, citing Holevo and Schumacher--Westmoreland, which were not
   > read, and the display after Eq.~(2) for the limit)
6. Header: add Statement 6 of `rf-duality`, which the text uses. "ten seconds" (node) and "about a minute or less" (script
   header) should agree.

## The two standards
**Elementary.** Channel, environment and Holevo quantity are defined on the spot. The permutation type, the yield and the
condensate are not (minor 3 supplies them; all three are in `dictionary.tex`).
**From the Book.** Statement 1 is the natural form and its proof is as short as it can be. Statement 2 is a substitution and
says so. The house example is written out in full.

## Checked
- **Statement 1**, re-derived. An isometry maps ensembles of `ρ` one to one to ensembles of `JρJ†`; the converse needs
  `rf-duality` 1(b), which says what is used. Mixed signals: splitting lowers the mean output entropy, by concavity, so the
  direction is right. `r²` signals: `rf-duality` 5(b), with `r` the rank of `ρ`. Nothing uses full rank.
- **Statement 2**, re-derived. `L_N^S ≤ E_F` (`bo-schur`, last display of Statement 2) makes the level an upper bound on `χ`.
  The bound of `bo-rate` has no hypothesis `d_A ≤ d_B`, takes Alice as `a` and `q = a·dim B_0 ≤ d_A d_B`; both terms in `q` increase with `q`,
  so `q = d_A d_B` is allowed. It holds for every `N ≥ 1` and has no `λ_min`. `ε_N` therefore depends on `N, d_A, d_B` only.
  In (boh-free), every state on `Sym^N(JH)` has a one-particle state `JρJ†` for exactly one `ρ`, and it lives on
  `Sym^N(supp)`; both maxima exist.
- **References opened.** MSW: Eqs. (1), (2), (6), (7), Theorem 1; the fixed-average form is the last sentence of the proof, as
  the node says. Shirokov v1: Eqs. (3), (5), (6), and the sentence on continuity and concavity after (6). `rf-duality` 1, 3,
  5, 6; `rf-continuity`; `bo-schur` 1, 2; `bo-formation`; `bo-rate`; `rb-formation` 1, 3; `sh-reference`, the finite-block
  identity at one copy.
- **The example, by hand.** `F(1/2) = h_2(0.9330127) = 0.3545789`, so `χ = 0.6454211`. `L_3 = (1.5 − √1.25)/12 = 0.0318305`,
  so the bound is `0.9681695`; at `x = 1` it is `1 − 1/6 = 5/6`.
- **Own code**, `scratch/review-bo-dictionary/check.py`, output `check.txt` (numerical). The four levels at `N = 3, 8, 64, 512` agree to all
  eight digits. For five random channels `C² → C²` with full-rank input, a search over four-member ensembles agrees with
  Statement 1 to `1e-8`, and the level at `N = 3`, solved as a semidefinite programme, lies between `χ` and `χ + ε_3`.
- The numbers in "Check" agree with `runs/bo-holevo/check.txt`. The author's script was not rerun, as instructed.
- **Not checked:** the literature for Statement 2 (the node says it was not searched); Holevo and Schumacher–Westmoreland.
