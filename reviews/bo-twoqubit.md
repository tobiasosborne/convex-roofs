# Review of bo-twoqubit — round 1
Reviewer: Claude Opus 5.6 (another instance of the author's model; the node stays `draft` whatever this says)
Verdict: FIX NEEDED

All displayed formulas, inequalities and constants of Statements 1–4 are right; I re-derived each. One sentence inside
Statement 1 is false as worded, and the bound of Statement 2 is, up to a shift of `N`, already in an accepted node that
the file does not credit for it. Both repairs are text only and are given below.

## Blockers
None.

## Major issues

**1. `½D†D` does not count pairs (Statement 1, its title, the opening, "On the circle").** The node says "So `½D†D`
counts the pairs of bosons whose Alice halves form a singlet". By (btq-pair) the eigenvalues of `½D†D` are
`j(N−j+1)/2`; at `N = 3`, `j = 1` this is `3/2`, which is not a number of pairs (the node's own example has `D†D = 0, 3`).
`½D†D` is a sum of singlet projectors, and those of overlapping pairs do not commute, so there is no joint count. What
is true: its mean is the sum over pairs of the probability that the pair is found in a singlet. Replace:

- Opening, "it is a function of the number of singlet pairs. It then says" →
  > it is a function of one operator, the sum over all pairs of the projector onto a singlet of Alice's halves. It then says
- Title of Statement 1 →
  > 1. The yield is a function of one pair operator
- "So $\tfrac12D^\dagger D$ counts … whose Bob halves do." →
  > So $\tfrac12D^\dagger D=\sum_{i<k}\tfrac12(I-S_{ik})$ is the sum over pairs of the projector onto a singlet of Alice's
  > halves, and its mean is the sum over pairs of the probability of finding that singlet; the same holds with Bob's halves.
  > It is not a count: the projectors of two pairs that share a boson do not commute, and at $N=3$, $j=1$ the eigenvalue is $\tfrac32$.
- Proof, step ⟨1⟩2, "The first equality of \eqref{eq:btq-pair}, and the counting." →
  > The first equality of \eqref{eq:btq-pair}, for Alice's halves and for Bob's.
- "On the circle", "and mean pair number $\sum_j\dots$" →
  > and the mean of $j(N-j+1)$ over them is $\sum_jf_jj(N-j+1)/\binom Nn=n(N-n)$

**2. Statement 2 is close to an accepted step, which is not said.** `bo-rate`, Statement 1, step ⟨1⟩4, proves for every
`a = d_A` that `H(λ/N) ≤ log₂f^λ/N + (a−1)(a+2)/(2N)·log₂(N+a)`, by the same argument (the count is a mode, so its mass is at
least one over the number of counts). At `a = 2` it reads `h₂(j/N) − log₂f_j/N ≤ 2log₂(N+2)/N`: the same function, the same
order and the same leading constant 2 as (btq-large). `rb-bosons`, Statement 9, step 2, uses the binomial form of it on the
circle. The node cites `bo-rate` only for the rate of `L_N^S`. New in Statement 2 are the shift `N → N+1`, which gives the
difference a sign, and the reading of `j` from `D†D`. In "What is already there", replace the last sentence ("New here are …") by:

> That $\frac1N\log_2f^\lambda$ is the entropy of $\lambda/N$ up to order $\log N/N$ is \texttt{bo-rate}, Statement~1, step
> $\langle1\rangle4$, for every $d_A$ (and, at each occupation, \texttt{rb-bosons}, Statement~9); for a qubit it is
> $h_2(j/N)-\frac1N\log_2f_j\le\frac2N\log_2(N+2)$. New here are the pair operator, $M_N$ as an explicit function of it,
> the form of that comparison with $N+1$ in place of $N$, in which the difference is never negative, and the comparison of the two level problems.

Add
`\texttt{bo-rate}, Statement~1 with step $\langle1\rangle4$; \texttt{rb-bosons}, Statement~9` to the header.

## Minor issues and nits

1. **Statement 4(ii), what fails.** "The last conclusion of Statement 3" is ambiguous (the last sentence there is about
   rates), and `t_N` is defined in H2 with `D`, so only for two qubits. Replace the first sentence of (ii) by
   > For $d_A=2$, $d_B=3$ formation is not $F$ of the square root of the least pair energy in the limit. Let $t_N(\rho)$ now be the least mean,
   > over $\Gamma$ on $\Sym^NV$ with $\Gamma^{(1)}=\rho$, of twice the average over pairs of $I-S_{ik}$; then
   > $t_N(\rho)\to\roof_{c^2}(\rho)$ (\texttt{bo-twobody}, Statement~2).

   and end (ii) with
   > so $\lim_NF(\sqrt{t_N(\rho)})=F(\sqrt{1/2})$ lies strictly above $\EF(\rho)$.
2. **Statement 4(iii), one-body parts and two missing reasons.** The claim is right with one-body parts and constants
   included, but the proof does not say so; nor does it say why `Σ S_ik` is a number on a sector. Replace the text from
   "They are irreducible" to "On $N$ bosons it is $\alpha I+\beta\sum_{i<k}S_{ik}$." by
   > No proper nonzero subspace of either part is mapped into itself by all $u\otimes v$, and the two actions are not related by a change of basis.
   > So a pair operator that commutes with the local unitaries is a number on each part (the kernel argument of \texttt{bo-schur}, Statement~1, step
   > $\langle1\rangle1$), that is, a combination of $I$ and $S_{12}$. If only the sum over pairs is invariant, average the pair operator over the local
   > unitaries: the sum does not change. One-body terms and constants are included, since $\sum_iA_i=\frac1{N-1}\sum_{i<k}(A_i+A_k)$. On $N$ bosons the
   > operator is therefore $\alpha I+\beta\sum_{i<k}S_{ik}$. The sum $\sum_{i<k}S_{ik}$ commutes with all permutations of Alice's halves and with every
   > $u^{\otimes N}$, so it is a number on each of her blocks $U_\lambda^A\otimes[\lambda]$, and one vector is enough to find it.
3. **Six is the least such `N`** (optional). I enumerated all diagrams with `2 ≤ n ≤ 7` boxes: diagrams with the same value of
   `Σ S_ik` have the same `f^λ` except at `n = 6`, where the clashes are `(4,1,1),(3,3)` and their transposes. One may add to (iii):
   > For $N\le5$ the value of $\sum_{i<k}S_{ik}$ still determines $f^\lambda$ (enumeration), so $6$ is the least such $N$.
4. **Tóth, Moroder and Gühne, Eq. (10)**, is a minimum over symmetric *fully separable* `N`-copy states with first
   marginal `ρ`, equal to the roof; the relaxation follows in their text after Eq. (11) (positive partial transposes). Replace "The search over symmetric
   extensions for a two-copy cost is …, Eq.~(10)." by
   > T\'oth, Moroder and G\"uhne (2015), Eq.~(10), write the roof of a polynomial cost as a minimum over symmetric, fully separable $N$-copy states with
   > first marginal $\rho$, and relax separability to positive partial transposes; $t_N$ drops separability altogether.
5. **Stale remark.** Mintert–Kuś–Buchleitner is now in `refs/mintert-2005-concurrence-of-mixed-quant-ph-0411127` and indexed in
   `refs/README.md`. Delete "Fetched into … quant-ph/0411127v2." and "; reference fetched" from the remark's title.
6. **`N = 1`.** H1 allows it, but step ⟨1⟩1 of Statement 1 removes two bosons. Begin its proof with
   > For $N=1$ all three expressions in \eqref{eq:btq-pair} vanish; let $N\ge2$.

## The two standards

**Elementary.** Followable. "Condensate", "symbol", "Schur sectors", "compressed" are dictionary entries. "Irreducible and inequivalent" in
4(iii) is used bare; minor 2 puts it in words. The highest-weight vector is defined on the spot.

**From the Book.** The identity on two bosons, the shift to `N+1` and the 2×3 example are the right ones; I found no shorter proof of
Statements 1–3. One sentence is missing that would explain Statement 4 before it is proved. Suggested first sentence of "Is this the natural form?":
> For every $d_A$ the yield is, up to order $\log N/N$, the entropy of the normalised row lengths $\lambda/N$ (\texttt{bo-rate}). A pair operator
> invariant under local unitaries reads one number from $\lambda$. For a qubit $\lambda=(N-j,j)$ has only one free number, so the pair operator
> is enough; for $d_A\ge3$ it is not.

## Checked

Own scripts `scratch/review-bo-twoqubit/check.py`, output `check.txt` (nothing imported from `src/` or `test/`); the author's checks were not rerun.

- **Statement 1.** By hand: `s_A⊗s_B = ½(|00⟩|11⟩+|11⟩|00⟩−|01⟩|10⟩−|10⟩|01⟩)`, so `D = √(N(N−1))⟨s_As_B|₁₂` with factor 1; `N(N−1)` = twice the number of pairs,
  hence `‖DΨ‖² = 2Σ⟨P^A⟩ = Σ⟨I−S_ik⟩`; the spin algebra; increments `N−2j`; `f_j` through `C(N+1,j)`; the `N = 3` example.
  Numerically, `‖DΨ‖²` against the swaps on a random symmetric vector of `(C⁴)^{⊗N}`, `N = 2,3,4`: equal to 14 digits.
- **Statement 2.** The ratio of successive probabilities, the mode, both neighbours (`j ≥ 1` and `M−j ≥ 1` hold up to `j = N/2`), `1−2p ≥ 1/(N+1)`; `j = 0` gives `0 = 0`.
  Floating point over all `N ≤ 300`, all `j`: both bounds hold; least value of `N(F(X_N)−M_N)` for `j ≥ 1` is `1.2187`; largest ratio to the bound `0.7089`. At `N = 2, 3`, `j = 1`: `1.8366`, `1.4338`.
- **Statement 3.** `4D†D/(N(N−1))` is the pair average of `4|s_As_B⟩⟨s_As_B|`. The bound on `t(K_2)`: `c(r−1) ≤ r−1`; on 3000 random rays in random supports of rank 2, 3, 4 the largest
  sums are `0.956`, `1.952`, `2.989`. `bo-twobody`, Statement 2, applies on `V = supp ρ` without change. `rf-flat` is used correctly: Statement 2 gives the flat optimal law, Statement 1 with `h(c) = c²` the roof of `c²`.
  The chain, `Tr X_N²Γ = N(N−1)t_N/(N+1)²`, both concavity steps and `O(1/N)` at fixed `κ > 0` are right. `bo-rate`, Statement 1, does give exact order `log N/N` at every fixed entangled state.
- **Statement 4.** (i) by hand. (ii) by hand, and 2000 random preparations of the 2×3 state have mean `c`, `c²` and entropy at least `½`; `F(½) = 0.354579`, `F(√½) = 0.600876`. (iii) contents and dimensions by hand (`3, 3`; `10, 5`), and the enumeration of minor 3.
- **Circle.** `n(N−n)`, `4n(N−n)/(N(N−1))`, the `N = 2` closed form by hand. Table, own dual at `s = 0.8`: `N = 4`: `0.140177`, `0.626340`; `N = 8`: `0.316289`, `0.679303`; `N = 32`: `0.574026`, `0.715974`. All agree.
- **Overlap.** `bo-schur`, `bo-formation`, `rb-formation`: nothing beyond what the node credits. `sh-series`: finite-body operators that are numbers on the sectors, credited. `bo-rate`, `rb-bosons`: major 2.
  Van Cleemput–Gühne–Rico (Eqs. (15), (17)): no pair annihilator or closed form for `M_N` found by a text search and a partial reading (§III and the opening of §V).
- **Citations opened.** Mintert et al., Eq. (2) and the choice `A = 4P₋⊗P₋` after it: right. Tóth et al., Eq. (10): minor 4. Van Cleemput et al., Eq. (15): right.

Not checked: the web searches; the session files; the entries of the table at `N = 128, 512` (the entry `s = 0.6`, `N = 128` of `check.txt` was, and agrees).
