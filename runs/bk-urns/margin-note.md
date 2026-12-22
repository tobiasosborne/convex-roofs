Status: **open** in dimension 3 and more. No counterexample found. Proved here (by hand, no referee, not checked by a script): four special cases and one reduction. Stopped early on request, 2026-12-22.

# The margin 1 + 2/N

(M): for a state `G` of `N` bosons with density `rho` there is one ensemble `Psi` of `rho` with `Var_G(Abar) >= (1+2/N) Var_Psi<A>` for all Hermitian `A`.

Notation. `C_G(A) = Var_G(Abar)`, `C_Psi(A) = Var_Psi<A>`, `V_rho(A) = tr A^2 rho - (tr A rho)^2`. `l1 >= l2` are the two largest eigenvalues of `rho`, and
`theta = (1/l1 + 1/l2)/2`. As `l1 + l2 <= 1`, `theta >= 2`, with equality only for `l1 = l2 = 1/2`. If `l2 = 0`, `rho` is pure and (M) is trivial.
(M') is (M) with `1 + theta/N` in place of `1 + 2/N`. It is stronger. In `d = 2`, `theta = 2/(1-|r|^2)`, so (M') is the known equality there.

Remark used below. At a fixed `rho` both sides are linear in `G` and in the ensemble. So (M) and (M') pass to mixtures of states with the **same** density.
Mixtures of states with different densities are not covered: the variance of the means enters the left side with factor 1 and the right side with factor `1+2/N`.

## Proved

**1. Mixtures of occupation-number states in one basis, every d and N: (M') holds. This contains N = 1, every density matrix.**
Let the occupation `n = (n_1..n_d)` be random, `m = E n/N`, so `rho = diag(m)`. Put `k = N/(N+theta)`, `v = m + sqrt(k) (n/N - m)`. This is a convex combination of `m` and `n/N`, so a
probability vector. Let `Psi = sum_i sqrt(v_i) e^{i t_i} e_i` with independent uniform phases. Its density is `diag(m)`.
- Diagonal `A`: `C_G = Var(sum a_i n_i/N)` and `C_Psi = k C_G`, so `C_G = (1+theta/N) C_Psi`.
- Mixed terms of diagonal and off-diagonal parts vanish on both sides.
- Off-diagonal `A`: let `c_ij = Cov(n_i/N, n_j/N)`. Then `<Abar^2>_G = sum_{i<j} |A_ij|^2 [2(m_i m_j + c_ij) + (m_i+m_j)/N]` and
  `E<A>^2 = sum_{i<j} 2|A_ij|^2 (m_i m_j + k c_ij)`. Since `(1+theta/N) k = 1`, the claim is `m_i + m_j >= 2 theta m_i m_j`, that is `theta <= (1/m_i + 1/m_j)/2`. True for every pair. QED
- `N = 1`: `G = rho` is a mixture of the states `e_i` of its eigenbasis. So `V_rho >= (1+theta) C_Psi >= 3 C_Psi`. This answers the first question of the task: yes.

**2. Mixtures of condensates `u^N`, every d and N: (M') holds.**
`N C_G = (N-1) C_u + V_rho`, with `C_u` the covariance of the ensemble `u`. Take `Psi_1` from item 1 with `(1+theta) C_{Psi_1} <= V_rho`. Use `u` with probability `(N-1)/(N+theta)` and `Psi_1` with
probability `(1+theta)/(N+theta)`. Both have mean `rho`, so the covariances add with these weights and `(N+theta) C_Psi <= N C_G`. QED

**3. N = 2, G pure, every d: (M) holds.** By the remark also for mixtures of pure states of equal density. General mixed `G` is open.
Takagi basis: `G = sum_i sqrt(l_i) e_i e_i`. Take `Psi = sum_i ± sqrt(v_i) e_i`, independent signs, `v` Dirichlet distributed with parameters `(l_1..l_d)` (sum 1). Then `E v = l`,
`Cov v = (diag l - l l^T)/2`, `E v_i v_j = l_i l_j/2`.
- Diagonal: `C_G = Var_l(a) = 2 C_Psi`. Mixed terms vanish on both sides.
- Off-diagonal, `A_ij = R_ij + i I_ij`: `C_G = sum_{i<j} [R^2 (sqrt l_i + sqrt l_j)^2 + I^2 (sqrt l_i - sqrt l_j)^2]/2` and `C_Psi = sum_{i<j} 2 l_i l_j R^2`. Needed: `(sqrt l_i + sqrt l_j)^2 >= 8 l_i l_j`.
  With `p = sqrt(l_i l_j) <= 1/2` the left side is at least `4p >= 8p^2`. QED

**4. N = 2, G pure, rho = I/d: (M') is an equality on traceless A.** Average `|vv><vv|` over real unit vectors `v` in the Takagi basis: the result is `(d |G><G| + 2 P_sym)/(d(d+2))`.

**5. Reduction to a statement without N** (uses the decomposition of the orchestrator, `G = sum p_i Re|u_i^N><Phi_i|`, as given in the task; I did not re-prove it).
For a unit vector `u` and an orthonormal basis `y_1..y_{d-1}` of its complement let `q(A) = <A>_u^2 + 2 sum_j (Re <y_j|A|u>)^2`.

    (T1)  for every ensemble (u_i, y_i) with density rho there is an ensemble Psi of rho with  E q(A) - (tr A rho)^2 >= (1+theta) C_Psi(A)  for all A.

*(T1) implies (M') for all N. (T1) with 2 in place of theta implies (M) for all N.* Proof. Let `x_i = (A - <A>)u_i`. The decomposition gives `<A (x) A>_G = E[<A>^2 + Re b_i(x_i,x_i)]`, `b_i` a symmetric complex bilinear form with
`(N-1)|b_i(x,x)| <= |x|^2`. So `N C_G = (N-1) C_u + { E[<A>^2 + |x_i|^2 + (N-1) Re b_i(x_i,x_i)] - (tr A rho)^2 }`. By Takagi `(N-1) b_i` is an average of forms `sum_j <y_j|x>^2` with orthonormal `y_j`
(singular values in [0,1] are averages of signs, and a sign is absorbed in `y_j`). As `|x|^2 + Re sum_j <y_j|x>^2 = 2 sum_j (Re<y_j|x>)^2`, the bracket is an average of the left side of (T1). Mix as in item 2. QED
(T1) holds in `d = 2`: the left side has trace `3 - |r|^2 = (1+theta)(1-|r|^2)` over the three Pauli matrices, and every positive matrix of trace `1-|r|^2` is an ensemble covariance (`ensemble.md`, consequence 1).
For `d >= 3` (T1) is a **guess**. It may be false even if (M) is true. The one hard case done by hand passes with equality: `d = 3`, `rho = I/3`, `u_i = e_i`, frames with incompatible phases; `Psi` sits at the midpoints of the edges, `(e_i ± phase e_j)/sqrt2`.

## Only numerical

Floating point, Clarabel 0.11.1. `lib.py`: for given `G` the best margin over ensembles on sampled pure states (`lo`), with new pure states added from the dual. `up` is the value of the dual pair `(K, W)`; its minimum over pure states
comes from local searches, so `up` is **not certified**. `seesaw.py`: fix the dual pair, minimise over `G` (all ranks), repeat; this lowers the margin. Command: `bin/light -- .venv/bin/python scratch/bk-urns-margin/seesaw.py d N seed seconds`.

| d, N | descents that reached the end | final lo / up | 1+2/N |
|---|---|---|---|
| 3, 1 | 3 | 3.00004/3.00240, 3.00000/3.00009, 3.00022/3.00445 | 3 |
| 3, 2 | 1 (a second stopped at 2.5546 after one step, not understood) | 1.99999/2.00189 | 2 |
| 3, 3 | 2 | 1.66667/1.66672, 1.66668/1.66676 | 1.66667 |
| 3, 4 | 1 | 1.50000/1.50047 | 1.5 |
| 3, 7 | 1 | 1.28572/1.28578 | 1.28571 |
| 4, 2 | 1 (cut off by time, still descending) | 2.00190/2.00569 | 2 |

All complete descents end at a density with eigenvalues `1/2, 1/2, 0`. The value 1.99999 is within the tolerance of the solver. No failure of (M) was seen. This is 9 descents, a small search. `d = 4, N = 1` and one more run for `d = 3, N = 2` were killed or
timed out without output; `d = 4, N = 3` was not run. The searches minimise the margin, so they say little about (M'). For (M') there are only the 7 random states with `d >= 3` of `t0.py`: the margin was at least `1 + theta/N` in all,
compared by hand from printed, rounded spectra. In four of them `lo` and `up` were still 0.02 to 0.4 apart.
**(T1) has no numerical test**: `frames.py` is written, it was stopped before it printed anything, and it is not debugged.

## What failed, and why

- *Mixing the ensembles of the pure parts of a mixed G.* The variance between the parts is not reduced. This is the only gap for `N = 2`.
- *An (N+2)-boson state with pair density `((N-1)G_2 + 2 rho (x) rho)/(N+1)`.* Impossible by the trace: `<swap>` would be below 1.
- *(T1) without the term `<A>_u^2`* (it would be the case "N = 0"). False for every `theta > 0`: `d = 3`, `u_i = e_i`, frames whose three relative phases are incompatible.
- *Nearest condensate plus positivity along each Takagi direction.* With `z(u) = <uu|Z|uu> >= 0` and `h` the second derivative this gives `2|h_jj| <= m_jj + 2 sqrt(z(u) z(y_j))`. The square root is not controlled when `z(u)` is of order `1/N^2`.
  At exact zeros of `z` and `rho = I/d` the bound is what is needed; for `N -> infinity` this suggests (M') at `rho = I/d` to order `1/N`. Sketch only.
- *A local diffusion of each `u_i` with drift to `rho`.* Works for `rho = I/d` to order `1/N` (sketch). For other `rho` it fails point by point when two directions are squeezed together. The rearrangement has to be global, as with chords.

## Next step

Debug `frames.py` and test (T1), first with `rho = I/3`, `theta = 3`, then with free `rho`, `theta = 2`. If (T1) survives, prove it: it has no `N`, and `d = 2` is the chord theorem. At `rho = I/d` its dual form is `E ||h_u||_1 <= (d+1) * (mean of z over all pure states)` for
every `z >= 0` and every ensemble of density `I/d`. If (T1) fails, look at mixed `G` for `N = 2`, `d = 3`.

Unfinished: the main question; any test of (T1); a script that checks items 1 to 5; a certified lower bound on the margin; the search in `d = 4` beyond one run.
