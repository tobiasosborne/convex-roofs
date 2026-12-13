# Review of bo-hbar — round 1

Reviewer: GPT-6.2 Astra  
Verdict: FIX NEEDED

## Blockers

1. **Statement 5(2) overstates the sharpness at fixed displacement.** The rate, the displayed inequality, and the limit are correct. At lines 248–254 the heading also calls the constant sharp for nonzero $v$, and the text says $\Xi_0$ cannot be lowered uniformly in $N$. Put $s=\|v\|^2$. The following strictly smaller coefficient works for **every** $s>0$ and **every** $N\ge1$, with the very same exponential factor:
   $$
   \|\mathcal E_N|\hat z_N(v);N\rangle-|\alpha_v\rangle\|
   \le \frac{e^{s^2/(4N)}}N\sqrt{\tfrac5{16}s^4+s^3+\tfrac12s^2}.
   $$
   In the coefficient estimate at lines 302–309 put $R=e^{s/2}(1+s/N)^{-N/2}$ and set $c_{N,j}=0$ past $N$. Then $Rc_{N,j}-1=(R-1)-R(1-c_{N,j})$. Both subtracted terms are nonnegative. The square of their difference is at most the **sum of their squares**. They are bounded respectively by $e^{s^2/(4N)}s^2/(4N)$ and $e^{s^2/(4N)}j(j-1)/(2N)$, including the tail. Average the squares under $J\sim\mathrm{Poisson}(s)$ and use $\mathbb E[(J)_2^2]=s^4+4s^3+2s^2$. This gives the displayed improvement from $9/16$ to $5/16$.

   Retain the exact limit $N\,\mathrm{distance}\to (s/2)\sqrt{s+1/2}$ for each fixed $s$. The argument at $N=1$, $s\downarrow0$ proves precisely that no **single multiplier** $c<1$ on the printed right-hand side works simultaneously for every $s,N$. These two sharpness statements and the original upper bound suffice. The smaller bound above is a counterexample to pointwise optimality, with no claim that it is itself optimal.

## Major issues

None beyond the blocker.

## Minor issues and nits

- In “Why this is the classical limit” (lines 381–390), the spread quoted for an observable is its standard deviation. Statement 4 gives exponential suppression of overlaps. At finite $N$ exact orthogonality occurs only for orthogonal one-particle rays. For the north pole and a $+X$ ray the squared overlap is $2^{-N}$ at every $N$.
- In the circle zoom (lines 431–436), say that $v=\sqrt N\tan(\theta/2)$ stays fixed as $N$ grows. A fixed nonzero $\theta$ describes a different limit. In the sphere paragraph the exact relation is $p=\sqrt{2N}\,n_y/(1+n_z)$ off the south pole. Proportionality with a constant coefficient holds to first order at the north pole. For the sphere's mixtures of spin coherent states there is now also `qb-moments`, Statement 1. The contraction to an oscillator is treated here.
- In the proof of 5(4), lines 342–351, write the creation formula as the adjoint **on the truncated space**, or include the projection onto at most $N$ bosons. For instance, raising the top occupation gives zero there. State the quadratic-form estimate for vectors with finite displayed moment, which includes all vectors to which the proof applies. This avoids applying an unbounded annihilator to an arbitrary Fock vector.
- At line 521 the centring of an observable would be $\mathrm d\Gamma(A)-N y_A(z_*)I$.

## The two standards

**Elementary.** The tangent space, bracket, excitation map and normal ordering are given by explicit vector or occupation formulas. The summable-tail argument supplies the needed limit interchange. In the optional volume aside, the notation $\varpi^{r-1}/(r-1)!$ could be explained as the volume element that is $2^{r-1}$ times ordinary volume in orthonormal complex tangent coordinates.

**From the Book.** The sum over independent particle slots gives the commutator and the measurement law directly. The coherent-state norm is the distance between the square roots of a binomial law and a Poisson law in the occupied transverse mode. This makes the rate argument and its quantifiers easier to see. A one-line instance of 5(4) attaining order $1/N$ is one lowering operator in a single mode at $v'=v\ne0$. Its exact mean is $v/(1+s/N)$, compared with $v$ in the oscillator.

## Checked

- Statements 1–4 match the DAG and dictionary. Projecting the unitary velocity gives $-i(A-y_A)z$, hence the bracket sign and the half-area density on the Bloch sphere. Tensor slots give the commutator, symbol and motion at all times. The independent measurement law gives the variance, tail bound and Robertson equality criterion. Conditioning gives the mixture variance. Products give the overlap with the dictionary's trace distance.
- In Statement 5 the binomial expansion gives $c_{N,j}/j!$. The leading coefficient error is $(s^2-j(j-1))/4$ times the coherent coefficient. The Poisson second moment gives the asserted norm limit. Moving each annihilation past the square root gives shifts $j-i$ in 5(4). The weighted sums used in that estimate are finite. The author was justified in declining F11. The second summand only needs $e^{s'^2/(4N)}$ and enlarging it to the common factor preserves the inequality. The two exact zero-error cases also hold. Orthogonal projection of the differentiated spinor gives the pullback in 5(5), including its $4s/N$ error bound.
- `rb-symplectic`, Statement 1, proves the vanishing restriction and half-area normalisation. `rb-bosons`, H1 and Statement 1, give the binomial weights, phases and mixture matrix with the required sign. In a real mixture the two displayed variances sum to $1-|c_1|^2+1/N$. The circle rotation is generated on the sphere by $n_y/2$. Joint scaling of the form and $\hbar$ preserves Dirac's rule. `fd-fock`'s lemma on finite symbols gives the stated condensate symbol.
- In the local papers, Lieb–Solovej (2015), §2 and Eq. (10), give the tensor powers and their resolution of the identity. Lieb–Solovej (2012), Eq. (2), has $(2J+1)/(4\pi)$. Appendix A, Eq. (31) and the limit just after the spin-vector expansion, use the scale $\sqrt{2/J}$ and test a density matrix supported in finitely many oscillator levels. Nam–Seiringer, Eqs. (7)–(8) and the second identity below (8), give the excitation map and the adjoint of the lowering identity. These citations support the qualitative antecedents. The explicit norm-limit coefficient and monomial bounds are calculations made on this page. The cited papers do not settle priority for those constants.
- Ran the repository's `test/bo-hbar/check_bo-hbar.py` under `bin/light` with the project Python, from a byte-for-byte copy inside a temporary review directory so all output stayed there. Every numerical JSON field and every text line after the run header matched `runs/bo-hbar/check_bo-hbar.{json,txt}`. This includes the exact commutators and variances, 160 qubit and 490 three-mode monomial checks, and the circle checks.
- Ran the independent command below. It builds operators on the full tensor-product word basis, tests characteristic functions and finite-time conjugation, and checks 675 matrix elements including the vacuum, off-diagonal modes and orders exceeding $N$. The chart derivative uses centred differences. For a separate state-norm check it takes square roots of binomial and Poisson probabilities and includes the full Poisson tail. At $s=1$, $N=8192$, it gives $N\,\mathrm{distance}=0.612354$ against the limit $0.612372$. The old and smaller coefficients are $1.436141$ and $1.346291$. At $N=1$, $s=10^{-4}$ the original bound/distance is $1.00013334$. These observations are numerical. The coefficient improvement above is algebraic.

```sh
/home/tobias/Projects/convex-roofs/bin/light -- /home/tobias/Projects/convex-roofs/.venv/bin/python -IB /home/tobias/Projects/convex-roofs/scratch/review-bo-hbar/check.py > /home/tobias/Projects/convex-roofs/scratch/review-bo-hbar/check.txt
```

## Round 2

# Review of bo-hbar, round 2 (final)
Reviewer: Muse (muse-wonder-full-1.0), taking over from Astra
Verdict: ACCEPT

### Blockers

None. The round 1 blocker is repaired on the page, not only in the response.

### Major issues

None.

### Round 1 findings, checked at the repaired step

- Blocker, Statement 5(2) sharpness: repaired. The false phrases are gone. Statement 5(2) now claims only the exact limit, that no single factor c below 1 on the whole right side works for all displacements and all N, and that at fixed nonzero displacement the bound is not best possible, with ratio tending to the stated factor at least 2. I checked step 1.2 as rewritten: with R in [1, exp(x)], x the squared displacement over 4N, and the coefficient set to 0 past N, the error factor is a difference of two nonnegative terms, its square is at most the sum of their squares, and the tail case j above N is covered because j(j-1)/(2N) is at least 1 there. The Poisson sum then gives 5/16, 1, 1/2 as printed, and the reviewer is credited at that step. Step 1.3 proves the no-uniform-factor claim at N = 1 from the j = 2 coefficient, and the fixed displacement ratio from the two limits. Both arguments are correct as written.
- Minor, spread wording and exact orthogonality: repaired in the remark "Why this is the classical limit" (standard deviation, exponentially small, exactly zero only for orthogonal rays, 2 to the power minus N for the named pair).
- Minor, circle zoom and sphere momentum: repaired. The circle paragraph holds v fixed, says a fixed nonzero angle is a different limit about which item 2 says nothing, and the sphere paragraph gives p exactly off the south pole and only to first order at the north pole, citing qb-moments, Statement 1.
- Minor, raising formula and finite moments in 5(4): repaired. Step 1.5.1 uses only lowering operators and states that a raising formula would need the projection onto at most N transverse bosons. Step 1.5.2 is stated for vectors with finite displayed moment and proved coefficient by coefficient.
- Minor, centring: repaired (the centred operator is now dGamma(A) minus N times the symbol, in "Is this the natural form?").
- Elementary note on the volume form, and the Book note on one lowering operator: both applied. The exact mean v_k/(1 + s/N) and error |v_k| s/(N + s) in 5(4) are correct by Statement 2, as the proof at the end of step 1.5.3 shows.

### Minor issues and nits (for the author; none blocks acceptance)

- Header and reference list: "Lieb and Solovej 2015, section 2 and eq. (10)". In the fetched copy (below) eq. (10) is in section 5; section 2 defines the coherent states. Say "sections 2 and 5, eq. (10)".
- Statement 5(4), the case m = n = 0: the bound gives convergence of the inner product; the squared modulus limit then follows by continuity. One half sentence saying so would close the step.

### The two standards

Elementary: no notion beyond the stated background is used without an on the spot definition in the revised text. Dominated convergence is written out as a cut sum argument and named once. The volume aside now explains its notation.

From the Book: the restated 5(2) is the natural form. The exact limit is the sharp content; the explicit bound is honestly labelled as off by a factor at least 2 at fixed displacement, and the only uniformity claimed for it is the one proved at N = 1. I would not restate further.

### Checked

- Every numbered statement read against its proof as it now stands, including the new Xi_M for general M (the same sum of squares feeds 5(4); the three estimates in step 1.5.3 follow it correctly), the 5(3) mean and excitation identity, and the 5(5) pullback with its 4s/N deviation bound. No revision-introduced false statement found.
- Citations: the three cited folders were absent in this checkout (listed as absent in refs/README.md). I fetched arXiv:1506.07633, arXiv:1208.3632 and arXiv:1402.1153 into the folder names the node cites and checked by equation number in the extracted text: Lieb and Solovej 2015 eq. (10) is the resolution of the identity by tensor powers with the dimension factor; Lieb and Solovej 2012 eq. (2) has the factor (2J+1)/(4 pi), and Appendix A uses the scale (2/J) to the power 1/2 with the finite level condition eq. (31) and no rate, as the node says; Nam and Seiringer eqs. (7) and (8) define the excitation unitary and its adjoint, and the second identity after (8) is the raising identity whose adjoint the node uses, as now stated. No statement is taken from the papers the node says are not on disk.
- On the circle: rb-symplectic, Statement 1, states no nondegenerate alternating form on the circle, half area on the sphere, and zero restriction, as cited. rb-bosons, H1, gives the binomial weights and D_a, and Statement 1 gives the mixture as D_a times the Toeplitz matrix times D_a dagger with marginal c_1, as cited. The two variance formulas and their sum were rederived and checked numerically (below). qb-moments, Statement 1, is about the averaged tensor power and its partial transposes, as the sphere paragraph says; that node is still draft, and the paragraph only names it as the place those mixtures are treated.
- Independent break attempt, own code in scratch/review-bo-hbar-r2/check.py (imports nothing from src/ or test/), run as "bin/light -- .venv/bin/python -IB scratch/review-bo-hbar-r2/check.py": full tensor word basis for Statements 2 to 4 at r = 2, 3 and N = 1, 2, 3 (worst errors at most 2.4e-14); binomial against Poisson coefficients for 5(2) at 11 displacements from 0 to 20 and 7 values of N with no violation (largest distance over bound 0.999867 at displacement 1e-4, N = 1), N times distance 0.612353 at displacement 1, N = 8000 against the limit 0.612372, bound over distance 1.137538, 1.013371, 1.001334, 1.000133 at N = 1; 1792 occupation basis matrix elements for 5(4) at r = 3 including orders above N and the vacuum pair, largest error over bound 0.1714; exact one-lowering mean to 2.7e-15; 5(3) commutator means including off diagonal to 3.4e-15; 5(5) pullback by centred differences to 3.3e-10; circle variances to 4.4e-16. No failures.
- Node check rerun: "bin/light -- .venv/bin/python test/bo-hbar/check_bo-hbar.py" passes, and its output text matches runs/bo-hbar/check_bo-hbar.txt after the header line. The numbers quoted in the node Check paragraph, including the new round 2 lines, are those in that file.

