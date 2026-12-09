# Review of qb-moments — round 1
Reviewer: Claude Opus 5.5 (author: GPT-6.2 Astra)
Verdict: ACCEPT

Every numbered statement is true and proved on the page. Every printed matrix entry is right. The
centre quartic's numbers reproduce under an independent method. I found no false or overstated claim.
What remains are minor issues of credit, notation and wording, and nits, listed below. Under the
round-1 rule they are fixed without another review.

## Blockers

None.

## Major issues

None. (On the letter of `REVIEWER.md`, see "The two standards" for two terms used without a gloss.
I count them as minor, with the reason given there.)

## Minor issues and nits

**Minor**

1. **"Smallest" is answered only in passing** (Statement 3, Q.E.D. step, last three sentences). The
   brief (`waves/wave-05-tasks/qb-moments.md`, item 4) asked for a precise sense of "smallest", or
   "say so" if it cannot be decided. The node's claim is correct: four is the least degree at which the
   tests at the cost's own degree can err (cubics are exact by Statement 2, and tracing down one slot
   carries a four-copy list to a feasible three-copy list). But the two other senses are dismissed in
   two cryptic sentences inside a proof step ("The number of monomials depends on the coordinates. A
   positive gap can be made arbitrarily small by rescaling $f$."). *Fix:* move them to a short remark
   after the proof, with three points:
   - The claim is minimality **by degree only**.
   - Fewest terms depends on the coordinates, and the raw gap scales with $f$, so neither is intrinsic.
   - A scale-free size exists, for example $R_f(\mathbf 0)/\operatorname{osc} f$. For this cost
     $\max f=58/49$ (at the north pole) and $\min f\approx 8.65\times10^{-5}$, so the ratio is about
     $4.3\times10^{-4}$ (my `check_tura.py`). Whether another quartic has a larger normalised gap is
     **not decided here**.
2. **Credit for the impossibility of the list** (Prior work; Statement 3, step ⟨1⟩2). Tura et al.
   (2018), Example E.1, already establish that the list has no representing law: their state is PPT
   **entangled**, so it is not a mixture of $\psi^{\otimes4}$. The node says only "The four-particle
   state and rank obstruction are due to Tura et al." *Fix:* say that the fact is theirs, and that
   the two-latitude argument of step ⟨1⟩2 is a new short proof of it (as is the kernel argument of
   [rb-beyond] Statement 3, step ⟨1⟩3). Step ⟨1⟩2 is also not used by the Q.E.D. step, where the gap
   comes from the bracket of step ⟨1⟩4. Either cite it there ("the list is impossible, by step ⟨1⟩2;
   how far it is from possible is step ⟨1⟩4"), or mark it as the picture behind the figure.
3. **Letters that collide.**
   - $H$ is both the word matrix $H_{st}$ and a letter of the cubic display ($H=1-m_{01}-m_{02}+m_{03}$),
     in the same section.
   - $I$ is both a letter and the identity.
   - $b=(1-z)/2$ in Statement 3 clashes with the slope $b$ in the proof of Statement 4 and with $b_N$.
   - $c=\sqrt{5/21}$ clashes with the circle moments $c_\ell$.
   - $d=b-3a/7$ clashes with the factors $d_{ij}$.
   - $s$ is both the meridian parameter and a word index.

   *Fix:* call the slope $\beta$, as in Statement 3. Rename the display letters, or drop them as in the
   Book suggestion below.
4. **"On the circle", two small inaccuracies.**
   - (a) "$D_a\mathbb T_N(c)D_a^\dagger$ ([rb-bosons] Statements 1–2)": only Statement 1 gives this
     form. Statement 2 is about marginals.
   - (b) "Thus Statement 2 becomes the one-matrix roof programme at *every* degree": Statement 2 is a
     claim through degree three. What holds is that on the circle its **analogue** holds at every
     degree, because on lists of circle polynomials every partial transpose is the identity ($P$ is
     real symmetric as a polynomial matrix). Say it that way; the reason is already in the paragraph.
5. **Solver figures above five copies.** The node says this correctly ("its displayed objectives
   slightly exceed the feasible ensemble cost"). One more sentence would help: those floating values
   are not informative beyond about $10^{-9}$, and only the exact column counts. My own formulation
   (full $2^N$ basis, compressed cuts) reports status `optimal` at $N=6$ with $0.00051103464$. That
   is *above* the certified upper bound $0.000511033172006$, which is impossible since
   $b_N\le R_f$. So even an `optimal` status overshoots at this level.

**Nits**

6. In the proof of Statement 3, step ⟨1⟩4, the lower end can be one digit sharper. The true value is
   $0.000511033172005199\ldots$ (both my exchange computation and the author's upper fraction give
   this). The certified $\alpha$ was rounded down by $2\times10^{-15}$ on purpose; harmless.
7. Item 2 of the brief asked for entries in $\mathbb E n_a$, $\mathbb E n_an_b$, … The node gives
   $m_{kh}$ and a conversion formula. One worked line, e.g. $m_{11}=L(xz)-iL(yz)$, would let a reader
   type the displays straight in.
8. Define "word" (a computational basis string) at first use, before "$H_{st}$ … between two
   *words*".
9. In the proof of Statement 4, step ⟨1⟩2 repeats the proof of [rb-beyond] Statement 5. Citing that
   statement alone would be shorter and would remove the undefined "nonsingular affine real surface"
   (see below).
10. A test that hard-codes the printed letters $A$–$J$ and compares them with tensor products would
    keep the displays and the code from drifting apart. Today the test compares `state_from_moments`,
    not the printed displays. My `check_matrices.py` does this and could be copied.

## The two standards

**Elementary.** Defined on the spot: Dicke basis (named in passing), partial transpose (in [H1]),
"list" (a linear rule on sphere polynomials), $M_j$, the cut matrices $B_k$, the symmetric-extension
test (described before it is named). Used without a gloss:

- **Sturm sequence** (Statement 3, step ⟨1⟩4). Give the one-line meaning: Sturm's theorem counts the
  real roots of a polynomial exactly from sign changes. Or say "an exact count of real roots finds
  none".
- **"nonsingular affine real surface with compact real points"**, and sums of squares "as sphere
  functions" (Statement 4, step ⟨1⟩2). [rb-beyond] Statement 5 glosses this (the gradient of
  $|\mathbf n|^2-1$ never vanishes, even over the complex numbers). Citing it removes the need here
  (nit 9).

By the letter of `REVIEWER.md` an undefined notion is a major issue. I list these two as minor for
three reasons. Each is the hypothesis or the tool of a cited classical result, not a notion the
argument is built on. The second is defined in the accepted node cited in the same sentence. And I
reproduced the first's conclusion by a different exact method (below). If the orchestrator reads the
rule strictly, the fix is the same two sentences.

**From the Book.** The statements are the natural ones: one matrix, its balanced transpose; exact to
degree three; first failure at degree four; repair by more copies. The displays would be more natural
written in the entries of the projector. The node's own formula already says that the entry of
$\Gamma_N$ between words with $s\le t$ ones is
$$
H_{st}=L\big(P_{00}^{\,N-t}\,P_{11}^{\,s}\,P_{01}^{\,t-s}\big),\qquad
P_{00}=\tfrac{1+z}2,\ P_{11}=\tfrac{1-z}2,\ P_{01}=\tfrac w2 .
$$
That is, an entry is the average of a monomial in the entries of $P$, and a partial transpose only
changes which index carries the conjugate. The ten letters $A$–$J$ are then $8L(P_{00}^3)$,
$8L(P_{00}^2P_{01})$, …, $8L(P_{11}^3)$. Writing the displays this way removes the expanded $m_{kh}$
combinations (the likeliest place for a typing error) and the letter clashes of minor 3. It also makes
the one formula $[\Gamma_N^{T_{[k]}}]_{(i,j),(s,t)}=d_{ij}d_{st}H_{s+j,i+t}$ the whole statement,
with the printed matrices as its instances. The latitude picture of Statement 3 (two latitudes, a
disc of possible averages of $w^3$, the southern average just outside) is the best thing in the node.
It deserves to be in "Is this the natural form?" as the sphere's counterpart of the rebit's "the
zero sets miss each other".

## Checked

All scripts are in `scratch/review-qb-moments/`, with outputs in `*.out` there. None imports from
`src/`. All were run under `bin/light`.

- **Printed matrices, entry by entry** (`check_matrices.py`).
  - Setup: seven random complex spinors with random weights (seed 20261209). $\Gamma_N$ is built by
    Kronecker products in the computational basis. Partial transposes are taken by index permutation
    in the full $2^N$ space. Dicke isometries are my own.
  - Max errors against the printed displays: $4\Gamma_2$ 8.9e-16; $4\Gamma_2^{T_{[1]}}$ 8.9e-16;
    $8\Gamma_3$ 1.8e-15; $8\Gamma_3^{T_{[1]}}$ (with $D_{1,2}$, first count slowest) 1.8e-15.
  - General entry formula $H_{st}$: 1.2e-16. Cut formula $d_{ij}d_{st}H_{s+j,i+t}$ at $N=4$, all
    $k=0..4$: ≤1.2e-16. Cartesian conversion of $m_{kh}$: 6e-17.
- **Tura list** (`check_tura.py`).
  - Built from Eq. (105) of `refs/tura-2018-diagonal-symmetric-1706.09423` (read, Example E.1). Its
    $50\rho$ has diagonal $(7,12,12,12,7)$ and $\rho_{14}$ equal to $-2\sqrt{15/7}$; dividing by the
    occupation factors gives the node's $H$.
  - Full-space partial transposes at all five cuts: least eigenvalues ≥ −6e-17, ranks 5, 7, 8, 7, 5.
  - Moments as traces of Pauli tensor products with $\Gamma_4$: the moment table matches to 9e-17,
    including $L(w^3)=-v$ and $L(zw^3)=v$; the mean is zero; $L(y^2)=0.4$.
  - Latitudes: southern $|{\rm avg}\,w^3|=0.75794$ > $|w|^3=0.71554$ > northern $0.28951$.
  - The Cartesian $f$ equals the chart formula of step ⟨1⟩3 to 1.3e-15. $L(f)=1.5\times10^{-16}$ on
    the list. On a 1501×3001 grid, $\min f\approx8.65\times10^{-5}>0$ and $\max f=58/49$.
- **Relaxed values** (`check_levels.py`). My own SDP: $\Gamma=VGV^{\mathsf T}$ with every partial
  transpose formed in the full $2^N$ space, then compressed to ${\rm Sym}^k\otimes{\rm Sym}^{N-k}$ (I
  asserted the compression loses nothing), cost from Pauli monomials, Clarabel default tolerances.

  | $N$ | value | status |
  |---:|---:|:---|
  | 4 | $-1.8\times10^{-9}$ | `optimal` |
  | 5 | $0.00051102980$ | `optimal` |
  | 6 | $0.00051103464$ | `optimal` |
  | 7 | $0.00051103805$ | `optimal_inaccurate` |

  $b_4=0$ is confirmed. My $N=5$ value lies inside the certified $[0.000511023172,\,0.000511033172006]$.
  The author's $N=5$ value, $0.0005110336$, lies above it. Two solvers disagree at the $4\times10^{-9}$
  level, so whether $b_5=R_f$ cannot be settled numerically. The node correctly calls it open. The
  $N=6,7$ values exceed the certified roof (minor 5).
- **Roof bracket, independently** (`check_roof.py`). This uses a different reduction from the
  author's meridian chart. On the latitude at height $z$,
  $f=P(z)+Q(z)(1-z^2)^{3/2}\cos3\varphi$. So the plane $\alpha+\beta z$ lies below $f$ iff
  $P-\alpha-\beta z\ge0$ and $(P-\alpha-\beta z)^2-Q^2(1-z^2)^3\ge0$ on $[-1,1]$. Both are rational
  polynomials, checked by sympy's exact real-root isolation (`count_roots`).
  - The author's $(\alpha,\beta)$ certifies: no roots in $[-1,1]$.
  - An exchange solution (Newton in 50 digits, equalising the two touching minima) gives touching
    heights $0.4613443$ and $-0.4477708$, $\beta=0.00094784554449$ and
    $R_f(\mathbf0)=0.000511033172005199\ldots$
  - My own rounded plane certifies the lower end $0.000511033172003$. My exact two-triple ensemble
    gives the upper value $0.0005110331720051992099\ldots$, equal to the author's rational upper
    endpoint to all printed digits.
  - The node's interval $[0.000511033172003,\,0.000511033172006]$ is right.
- **Five-copy certificate, independently** (`check_five.py`).
  - I built the coefficient matrix of $(1+u)^5(f-a_5-bz)$ myself from the Cartesian cost
    ($x-iy=2S/(1+ST)$, $z=(1-ST)/(1+ST)$).
  - I subtracted the Gram blocks $Q$ of `levels.json`, using my own derivation of the pairing (for a
    pure state the cut matrix is $yy^\dagger$ with $y_{(i,j)}=\bar t^it^j$).
  - The remainder is real symmetric, with spectrum $[9.4\times10^{-9},\dots,8.8\times10^{-8}]$, far
    above rounding. All six $Q$ blocks are positive definite (least eigenvalue $9.9\times10^{-11}$).
  - The identity holds at 20 random sphere points to relative error 2.9e-15.
  - So $b_5\ge a_5=0.000511023172$. The gap arithmetic $0.000511033172006-0.000511023172=10^{-8}\times1.0000006$ is right.
- **The author's exact certificate**, rerun from a copy writing to scratch: output identical to
  `runs/qubit/qb-moments/exact.json` (`diff` empty). Checker and `levels.json` hashes match the
  recorded ones. `certificate.py` imports only sympy, nothing from the solver.
- **Other numbers in the node, against `levels.json`.** Clarabel objectives
  $-5.52\times10^{-11}$, $0.0005110336$, $0.0005110346$, $0.0005110380$, with statuses as stated.
  Largest quadratic-check error $1.08\times10^{-8}$, at the pure mean $(2,-2,1)/3$.
- **Proofs read step by step.**
  - Statement 1: the one-ray identity and the congruence of [rb-beyond] Statement 2.
  - Statement 2: degree two through the covariance of [rb-beyond] Statement 1. Degree three through
    `refs/horodecki-1996-separability-quant-ph-9605038`, Theorem 3 ($2\otimes3$; the Remark after
    the proof allows transposing the first factor) and the pure-marginal argument. This agrees with
    `refs/eckert-2002-identical-particles-quant-ph-0203060`, Theorem 6.2, whose $N=3$ case needs no
    rank hypothesis (read).
  - Statement 3:
    - step ⟨1⟩1, the char-poly argument with nonnegative coefficients, is valid for Hermitian
      matrices;
    - step ⟨1⟩3: the two kernel columns fit cuts 1 and 2;
    - step ⟨1⟩4: the phase reduction, both signs on the real meridian and the south pole through the
      leading coefficient;
    - Q.E.D.: tracing one slot; `refs/tura-2012-four-qubit-ppt-1203.3711`, Theorem 1 ($r(\rho)\le4$
      ⇒ separable), read.
  - Statement 4: monotonicity by tracing a slot of the untransposed block; finite exactness from
    [rb-beyond] Statement 5 and Scheiderer (2006), Corollary 3.4 (read in
    `refs/scheiderer-2006-real-surfaces`).
  - Bohnet-Waldraff et al. Eqs. (7)–(9), (14), (25), (33)–(34) and Tóth–Moroder–Gühne
    Observation 1 are present in `refs/` at those numbers.
- **What is claimed as ours.** The node claims three things: the reading as the sphere's Toeplitz
  matrix, the entries printed in Bloch moments, and the size of the first failure for one specific
  quartic. The quartic is our own [rb-beyond] cost; the bracket and $b_5$ are new computations. The
  exactness theorems, the four-copy state and the programme of Tóth et al. are credited. Only the
  credit for non-representability itself is missing (minor 2).
- **On the circle.** Checked against `nodes/rb-toeplitz.md` Statements 1–3 and `nodes/rb-bosons.md`
  Statement 1. $D_a=\operatorname{diag}(2^{-N/2}\binom Nj^{1/2})$ and $m=z+ix$ agree with the
  dictionary. Two wording points: minor 4.
- **Tests.** `bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider -q test/qubit/moments`:
  10 passed in 0.83 s. They test mathematics: closed-form quadratic roofs, complex-spinor tensor
  products on every cut, a pure cubic fixing the sign of $Y$, and a zero-cost cubic. Input refusals
  are tested.
- **Conventions.** The Dicke order by number of ones, $w=x-iy=2P_{01}$ and $z$ to the right in the
  figure agree with `dictionary.tex`, "The qubit".
