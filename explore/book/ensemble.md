# The chord ensemble, and two bosons on a qubit

Notes, 22 December 2026. Nothing here is an accepted node. Marks: `proved here`, `numerical`, `guess`.
Notation as in `urns.md`: `G` is a state (pure or mixed) of `N` bosons of density `rho`, `Abar = (A_1 + ... + A_N)/N`, `<A>_u = <u|A|u>`.
On a qubit `r` is the Bloch vector of `rho`, `sbar` the averaged Pauli vector, and `Var_Psi<A>` is the variance of the
number `<A>_Psi` over the ensemble.

What is settled: a construction without duality for **every N on a qubit** (Theorem 1), with an equality in place of the inequality;
and the open question of `urns.md` for **N = 2 on a qubit**, answered yes (Theorem 2). For `N >= 3` in dimension 3 or more there is
still no construction, and for `N >= 3` the open question stays open.

## Theorem 1 (the chord ensemble)

**Statement** (`proved here`). Let `N` bosons on a qubit have density `rho`, not pure. There is one ensemble `Psi` of `rho` with

    Var_G(Abar)  =  ( 1 + 2/(N(1-|r|^2)) )  Var_Psi <A>      for all Hermitian A at once.

**Proof.** Let `C_ab = Re<sbar_a sbar_b> - r_a r_b >= 0`. The total spin of `N` bosons is `N/2`, so `sum_a <sbar_a^2> = 1 + 2/N` and
`tr C = 1 - |r|^2 + 2/N`. Draw a random unit vector `w` with `E w w^T = C/tr C`: an eigenvector of `C`, with probability
eigenvalue over trace. The line through `r` along `w` meets the sphere at `r + t_1 w` and `r - t_2 w`. Go to one of the two ends, with
probabilities `t_2/(t_1+t_2)` and `t_1/(t_1+t_2)`, so that the mean is `r`. The variance along the line is then `t_1 t_2`, the power of the point `r`,
which is `1 - |r|^2` for every line. So the ensemble has covariance matrix `(1-|r|^2) C/tr C`. For `A = a + b.sigma` the two variances are
`b.Cb` and `(1-|r|^2) b.Cb/tr C`. QED

**The idea in a sentence.** All chords through a point have the same product of segments, so a random chord can be given any
shape of covariance, and its size is always `1 - |r|^2`.

**Consequences** (all `proved here`).

1. *Which quadratic forms are possible.* A symmetric matrix `M` dominates `E v v^T` for some ensemble of `r` if and only if

       M >= r r^T   and   tr M >= 1 .

   Necessary: `E v v^T >= r r^T` and has trace 1. Sufficient: use the proof with `C = M - r r^T`, and `(1-|r|^2)/tr C <= 1`. (If `|r| = 1` there is nothing to do.)
2. *The least excess.* Ensemble covariances are exactly the matrices `P >= 0` with `tr P = 1 - |r|^2`. None lies below another. Bosons have
   trace larger by exactly `2/N`, whatever the state. This is Theorem 3 of `urns.md` for the qubit, for all `N`, with an ensemble and the exact excess.
3. *The roof of a quadratic cost.* For `f(v) = v.Kv + k.v` on the sphere, `R_f(r) = f(r) + (1-|r|^2) lambda_min(K)`: minimise
   `tr KP` over the matrices `P` in 2; one chord, along the lowest eigenvector of `K`, is optimal.
4. *Pairs.* A state of two qubits on the symmetric space is separable if and only if `<A (x) A> >= <A (x) 1>^2` for all `A`. Here the matrix `<sigma_a (x) sigma_b>` has trace 1,
   and with `r` it determines the state, so the chord ensemble of `C = <sigma_a (x) sigma_b> - r r^T` reproduces the state itself: `E |Psi><Psi| (x) |Psi><Psi|`.
   The converse is Cauchy-Schwarz for the ensemble.
5. *Spin squeezing.* For the pair density of `G`, `<Abar^2> = <A^2>/N + (1-1/N) <A (x) A>`. So 4 says: two of the particles are entangled if and only if some
   average has less variance than `N` independent draws from `rho`, `Var_G(Abar) < Var_rho(A)/N`. Squeezing may push a variance below `1/N` of the
   one-particle one, and even to zero; the trace `1 - |r|^2 + 2/N` cannot move. So `G` never gets below its chord ensemble.
6. *Rank two.* If `rho` has rank two in any dimension, with support projection `P`, then `<Abar^2>_G = <(PAP)bar^2>_G + (1/N) tr rho A(1-P)A`. So Theorem 1 gives
   an ensemble with `Var_Psi<A> <= Var_G(Abar)` for all `A` there too.

**On the circle.** Take `G` real. Real ensembles live on the circle, and the same proof in the disc needs `<Xbar^2+Zbar^2> >= 1`.
So real bosons have a real ensemble with `E<A>^2 <= <Abar^2>` for all real `A` if and only if `<Ybar^2> <= 2/N`.
For `N = 2` this always holds, since `Ybar^2 <= 1`. The state `(|y+>^N + |y->^N)/sqrt2` has `<Ybar^2> = 1` and fails from `N = 3` on. This is
the counterexample in `BOOK.md`, and now one sees the exact border.

**Sharp.** It is an equality. For the spin state with `Zbar = 0` (`N` even), `r = 0` and `C = diag(1/2+1/N, 1/2+1/N, 0)`: the ensemble is four points on the equator.

**Known before.** Consequence 3 is the formula of T. J. Osborne for rank-two mixtures (`refs/osborne-2005-rank-two-quant-ph-0203087`, Theorem 1 and
Eq. (19): subtract the least eigenvalue times `|r|^2-1`; chord along that eigenvector). Consequence 4 is contained in Toth and Guehne
(`refs/toth-2009-separability-symmetric-0908.3679` and `refs/toth-2009-permutational-symmetry-0812.4453`, Observation 1: for symmetric states, positivity of the correlation matrix is
equivalent to a positive partial transpose), together with the fact that this suffices for two qubits. Only these passages were read. Consequence 5 is a form of the generalised
spin squeezing inequalities of Korbicz, Cirac and Lewenstein (recalled, not checked). Consequence 1 is an instance of the S-lemma, or of the rank-one decomposition of Sturm and Zhang
(recalled, not checked). I did not search for the equality of Theorem 1.

## Theorem 2 (two bosons on a qubit: the open question has the answer yes)

**Statement** (`proved here`). Let `N = 2` on a qubit. There is one ensemble of `rho` with `E phi(<A>_Psi) <= <phi(Abar)>_G` for all Hermitian `A`
and all `phi` on the line with `phi` and `phi''` convex. So `sum_k <phi_k(Abar_k)>_G >= R_f(rho)` for `f = sum_k phi_k(<A_k>)`, for example
with `phi = x^4` and `phi = e^x`.

**Proof.** It is enough to take `G` pure (mix the ensembles). In a suitable basis `G = sqrt(l_1) e_1e_1 + sqrt(l_2) e_2e_2`, `l_1 >= l_2`. Take the coin toss
`Psi = sqrt(l_1) e_1 ± sqrt(l_2) e_2`, with Bloch vectors `(±s,0,r)`, `r = l_1-l_2`, `s = 2 sqrt(l_1l_2)`, `r^2+s^2 = 1`. Shifting and scaling `phi`, let `A = n.sigma` with `n = (x,y,z)` a unit vector.
Put `a = rz`, `c = s|x|`. The ensemble gives `a+c` and `a-c` with probability 1/2 each. The bosons give `1, 0, -1` with probabilities `P+, P0, P-`.

1. *The bosons.* `P+ - P- = a`, and `4P+ = (sqrt(1-s) + sqrt(1+s) z)^2 + 2 s x^2`, from `<Abar^2> = (1+z^2+s(x^2-y^2))/2`. As `(p+q)^2 >= 4pq` and `s >= s^2`, this gives
   `P+ >= max(a,0) + c^2/2`. At fixed `a` the mean of `phi` grows with `P+`, because `phi(1)+phi(-1) >= 2 phi(0)`.
   Reflecting `phi` if needed, let `a >= 0`. So it is enough to show, for `a, c >= 0` with `a+c <= 1`,

       [phi(a+c) + phi(a-c)]/2  <=  (1-a) phi(0) + a phi(1) + (c^2/2) [phi(1) + phi(-1) - 2 phi(0)].            (*)

2. The left side of (*) is convex in `a` and the right side is affine. So only `a = 0` and `a = 1-c` need a check.
3. *`a = 0`.* The even part `g` of `phi` is a convex function of `y^2`, because `g''` is even and convex (Theorem 4 of `urns.md`). So `g(c) <= (1-c^2) g(0) + c^2 g(1)`, which is (*).
4. *`a = 1-c`.* Both sides of (*) agree on affine functions, so let `phi(0) = 0` and `phi >= 0`. With `u = 1-2c` in `[-1,1]`, (*) reads
   `phi(u) <= u phi(1) + (1-u)^2 [phi(1)+phi(-1)]/4 = [(1+u)^2 phi(1) + (1-u)^2 phi(-1)]/4`. Convexity gives `phi(u) <= |u| phi(±1)`, with the sign of `u`,
   and `4|u| <= (1+|u|)^2`. QED

**The idea in a sentence.** The three boson outcomes are always spread at least as much as one explicit three-point law, and
against that law convexity in the mean leaves only the two ends to check.

**What is used.** The condition on `phi''` enters only in step 3, where the mean is 0. That is where the counterexample of `urns.md` lives.

**On the circle.** `y = 0` and the two points `(±s, r)` are the chord perpendicular to the axis of `rho`. For real `G` with real Takagi basis and equal signs this is a real ensemble.
For real `G` with opposite signs, such as `(|00>-|11>)/sqrt2`, the toss is `sqrt(l_1) e_1 ± i sqrt(l_2) e_2`, not real, and the theorem says nothing about real ensembles.

**Sharp.** At `r = 0`, `n = (1,0,0)` both sides are equal for every `phi`. At `a = 0` in (*) and `phi = |x|` it fails.

## Is the guess true for N >= 3?

`numerical`: no counterexample. On the qubit, `dual3.py` minimises the slack of the dual inequality (least eigenvalue of `sum_k y_k phi_k(Abar_k)`, with or without a linear term,
against the minimum of `sum_k y_k phi_k(b_k.v)` over the sphere), starting from one heavy sharp axis with tilted ones. For cubic hinges at `N = 3, 4`, about 113000 evaluations in four runs gave no
violation; the least relative slacks were `7e-13, 5e-4, 1e-3, 1.5e-3`. With hinges replaced by `(x-c)_+` its predecessor `dual2.py` finds violations within 10 seconds at `N = 2` and `N = 4` (relative `-0.41, -0.25`), so the method
does see the known failure. It is still a small search: qubit only, `N <= 4`, few tests at a time, and the near-zero slack was not analysed.
One exact family was also tested: a Dicke state (`Zbar = a` sharply, spin `j = N/2`) and axes tilted slightly from `z`, averaged over the direction of the tilt. This is where all known
counterexamples live. To second order in the tilt the guess needs, with `h = 1/j`, `m = ja`,

    [j(j+1)-m^2-m][phi(a+h)-phi(a)] + [j(j+1)-m^2+m][phi(a-h)-phi(a)] + 2a phi'(a)  >=  (1-a^2) phi''(a).

It holds on a grid of right-hand cubic hinges for all `j <= 20` and all `m` (`numerical`, least value 0). So a counterexample would have to be of another kind.

## Checked how

Scripts in `scratch/book-ensemble/`, floating point, fixed seeds.
- `chord.py`: the identity of Theorem 1 for 1000 random states, `N = 2, 3, 4, 7, 10`: mean to `3e-16`, matrices to `4e-8` (the worst are nearly pure, where the factor blows up).
- `lemma.py`: (*) and Theorem 2 for cubic hinges on both sides, `(x-k)^4` and `e^{Lx}`, `|L| <= 6`, about 1000000 random cases each: no violation. For `|x-k|` and `(x-k)_+^2` the coin toss fails, by up to `0.24` and `0.043`.
- `coin.py`: the tilt inequality above.
- `dual3.py`, `dual2.py`: the search described above. The first version of `dual2.py` normalised by a number that can vanish and printed large negative ratios; they were discarded, not studied, and the
  corrected normalisation in `dual3.py` with the linear term shows none. `dual.py` (random starts) failed its control and counts for nothing.
- `lp3.py N`: a weaker search on the qubit over `G` (random, Dicke plus noise, GHZ plus noise, sparse, then local). For each `G` a linear program looks for an ensemble on about 560 points of the sphere against about 1300 tests
  (variances and cubic hinges, with extra axes tilted from the sharpest one); its dual is then checked with a finer minimisation over the sphere.
  About 100 states each for `N = 2, 3, 4`, no violation (the runs at `N = 3` with seed 1 and at `N = 5` were cut off by the time limit). A control (`ctrl.py`) with `|x|`-type hinges `(x-c)_+` at the state `(|00>+|11>)/sqrt2` finds the known failure.

## Rejected formulations

- *Measure `N-1` particles and keep the last.* The density is kept exactly, and the coin toss is of this kind (measure one particle in a basis unbiased to the Takagi basis). But for pure `G` every ensemble of `rho` arises so,
  and the measurement would have to depend on `G`. A fixed one fails: coherent states give `E<b.sigma>^2 = 1/3` for the state with `Zbar = 0`, where the bosons have 0 along `z`.
- *One chord ensemble for all of the class.* Chords along `w = sum_i ± sqrt(p_i) e_i` (`e_i, p_i` from `C/tr C`) have the covariance of Theorem 1 but fail for cubic hinges, already at `N = 2` (`numerical`, by up to 0.02). The coin toss has a
  different covariance. So Theorems 1 and 2 use different ensembles.
- *Bounding `<phi(Abar)>` by the coherent-state density.* The Berezin-Lieb inequality goes the wrong way: that ensemble is spread more than the bosons, and its density is not `rho`.

## Loose ends

- Dimension 3 and more: positivity and trace are necessary conditions there and presumably not sufficient, because the pure states no longer fill the sphere around the centre. No construction for `N >= 3`.
- `N = 2` in every dimension for the class of Theorem 2: the coin toss works numerically (`urns.md`); (*) is the qubit case.
- `N >= 3` on a qubit: is there an analogue of step 1, a least spread three-point or `N+1`-point law?
