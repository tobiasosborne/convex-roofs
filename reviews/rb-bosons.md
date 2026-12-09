VERDICT: ACCEPT

# Review of rb-bosons — round 1

Reviewer: Claude Opus 5.5 (fresh; another provider than the author, Astra). Vital node; round 1.
Node read at commit `3950b07` (`nodes/rb-bosons.md`, 615 lines).

I tried to break all nine statements and the remarks between them. I re-derived each one by hand and
checked each one with my own code, built from the full tensor product (C²)^⊗N and my own
semidefinite programmes. That code shares nothing with the author's checker or with `src/`. Every
statement is true as printed, and every proof I followed is complete in substance, including the
two the brief singles out: the optimal lift (Statement 7) and the tuned square that erases the gap.
I found **no blocker and no major issue**. The minor issues below concern citations, one undefined
level, the elementary standard in the proof of Statement 9, and where a proved claim sits (a remark
rather than a statement). Under the round-1 rule they are fixed without another review.

## Blockers

None.

## Major issues

None.

## Minor issues and nits

1. **Minor — [H2] and Statement 2: the level is used before it is defined.** `L_N(K_k;m)` is
   named in [H2], but nowhere is it defined as the least `Tr(H_NΓ)` over all states on `Sym^N C²`
   with one-body density `ρ(m)`. That density includes `⟨Y⟩ = 0`, which is the third constraint
   of Statement 2. The definition appears only as an aside in Statement 7 ("allows all bosonic
   states with the specified real marginal"). *Fix:* add one sentence to [H2]: "`L_N(K_k;m)` is
   the dictionary's `L_N^pol` at `ρ = (I+zZ+xX)/2`; Statement 2 shows that requiring `Γ` real
   does not change it."

2. **Minor — citations by number (rule 8).**
   (a) The front matter lists `rb-toeplitz` Statements 2–3, but Statement 7 Step 2 also uses
   Statement 1 (a nonnegative polynomial is `|q|²`).
   (b) `fd-fock` and `bo-gap` name their statements; they do not number them. "fd-fock,
   Statement 1" should read "fd-fock, Lemma on finite symbols", and "bo-gap, Statement 1" should
   read "bo-gap, the statement *The gap at both parities*".
   (c) Statement 9 Step 1 attributes `M_jj` to "the two-qubit calculation following bo-formation,
   Statement 1". The calculation is in the paragraph **Two-qubit check** of `bo-formation`; cite
   that paragraph.
   (d) Statement 7 is `bo-lift` Statement 3's exactness test (`H_N − dΓ(W)/N ⪰ e(W)` for an
   optimal `W`), made satisfiable by choosing the invisible part of the operator. Say so and cite
   it: that one citation is the whole of Step Q.E.D., and it ties the node to the accepted
   main line.

3. **Minor — the uniqueness claim in "Erasing the gap of the square" is a proved claim sitting in a
   remark, and its argument is compressed.** The claim reads: for an interior target,
   `Z⊗Z + (1−s²)Y⊗Y` is the unique real two-body representative that is exact at every level. It
   is true. I checked the argument and the numbers: with `λ = ±0.1` added in front of `Y⊗Y`, the
   `N = 2` level drops strictly below `s²` for `s = 0, 0.3, −0.6`. But the step "an optimal real
   supporting field must support the differentiable roof" silently uses two facts. First, exactness
   at `N = 2` gives an optimal field `W` with `K' − dΓ(W)/2 ⪰ e(W)` (`bo-lift` Statements 2–3).
   Second, `W` can be taken real, by averaging with its complex conjugate, because `K'` and `ρ`
   are real. *Fix:* make this a numbered statement with these two steps. Also write out the
   affine field: it is the two-body operator `s(Z⊗I + I⊗Z) − s²I`.

4. **Minor — the elementary standard in Statement 9, Step 1.** The proof counts with the phrases
   "permutation sector of spin `N/2−ℓ`", "one vector of each weight `j` … per copy" and
   "subtracting successive weight-space dimensions gives its multiplicity". It also uses, without
   saying so, that the number of copies of the spin multiplet equals the dictionary's `f^λ` for
   `λ = (N−ℓ, ℓ)`. *Fix:* say it in elementary terms. Alice's `N` qubits split by total spin
   `S = N/2 − ℓ`. The number of independent spin-`S` multiplets is
   `C(N,ℓ) − C(N,ℓ−1)`: the states with `S_z = S` minus those with `S_z = S+1`. Each multiplet
   with `ℓ ≤ min(j, N−j)` contains exactly one state with `j` ones. The dictionary's `f^λ` is this
   number (it is the dimension of the matching block of permutations), so Alice's uniform state on
   the `j`-strings lies in type `ℓ` with probability `f_ℓ/C(N,j)`. The formula itself is right: I
   checked it against projectors onto total spin, computed from `S²`, for `N ≤ 8`.

5. **Minor — Statement 5, third case.** The node says the determinant system
   `P = 0, P_a = sP_e, P_b = vP_e` gives "the value for every `m, N` without a search over density
   matrices". That is true, but solving the system is still a search: a root-finding problem in
   `(e, a, b)`. The system is the first-order condition of the two-variable concave problem
   `Q_N = max_{a,b} {λ_low(H_N − aS − bT) + as + bv}`, which Step 4 proves and which is what one
   actually computes (and what I computed). *Fix:* state the maximum over fields first, and give
   the determinant system as its algebraic form.

6. **Minor — rule 7 (closest prior result) for Statements 7 and 9.** The prior-work paragraph
   covers Statements 1, 2, 4 and 5.
   - Statement 7 is the sum-of-squares certificate of `rb-toeplitz`, written as an operator. That
     is the Gram certificate merged into `bo-lift` (row `al-gram`) and is classical moment and
     sum-of-squares duality, as Neon's note itself says. Name it and state the difference: here the
     certificate is produced by choosing an operator invisible to real condensates.
   - Statement 9 proves, with explicit constants, the `Θ(log N/N)` rate on the logical rebit. The
     `bo-rate` row in `dag.md` records this rate as an unreviewed survey derivation, for fixed
     entangled states. Say that this statement settles it on span{00, 11}.
   - The wave brief also gives "the levels `L_N^S` here" to `rb-formation`. Coordinate, so that the
     same rate is not proved twice.

7. **Minor — Statement 8, the sentence "there is no circle-supported version with a vanishing
   uniform two-particle error".** It is informal. What Step 2 proves is precise: for the real
   state `½(|+⟩⟨+|^⊗N + |−⟩⟨−|^⊗N)`, whose marginal is `I/2`, every circle law with mean `I/2` has
   two-particle trace-norm error at least 1, at every `N ≥ 2`. State that.

8. **Nit — format (rule 5, `print/FORMAT.md`).** Steps `p3-s1`, `p5-s2` and `p7-s1` run claim and
   justification together, with no `pf` block. Several Q.E.D. steps do not name the steps they
   combine (for example Statement 1: "The preceding step").

9. **Nit — notation clashes.**
   - `s` is the longitudinal mean (Statements 5–6) and also the variable of the generating
     polynomial `[s^j](1+s)^{N−b}(1−s)^b` (Statement 4).
   - `h` is `h_j` (Statement 5) and also `⌊N/2⌋` (Statement 9); the dictionary reserves `h` for a
     radius.
   - `D` is `diag(a_{k,j})` (Statement 7), the determinants `D_i` (Statement 5), and the dual
     matrix of `rb-toeplitz` Statement 3.
   - Statement 6's "unit square" means `f = cos²(θ−φ)`, that is `C = 1`, `A_0 = 0`, `f̂_1 = 0`;
     say so.

10. **Nit — process.**
    - The numerical code is in `test/rebit/rb-bosons/`, not `src/rebit/` as the wave brief asks.
    - The brief's independent implementation by another provider does not exist yet. My scripts
      in `scratch/rb-bosons-review/` share no code with the author's and agree with it; they can
      serve as a seed for it.
    - Running the checker rewrites the three tracked JSON files, but only their `commit` field
      changes. I restored them with `git show HEAD:…`.
    - "**Draft, not yet reviewed.**" in the opening needs updating.

## The two standards

**Elementary.** These are the notions used beyond linear algebra, probability, basic quantum
mechanics and Fock space:

- "Toeplitz": named in passing, with the definition on the spot (Statement 1). Fine.
- Hilbert–Schmidt inner product: defined. Fine.
- Trace norm: used in Statement 8 through `bo-lastparticle`. Acceptable.
- Supporting affine function (Statement 5, Step 4): elementary convexity. Fine.
- The Poisson density: its formula and its moments are given, so it is defined in place. Fine.
- Implicit differentiation of a determinant: fine.
- The Schur–Weyl counting in Statement 9 ("permutation sector", "weight", "multiplicity" and the
  identification of `f^λ`): see minor 4. It is covered by the dictionary and by `bo-formation`,
  but it should be said in elementary terms.

Nothing the argument needs is left undefined.

**From the Book.** The core of the node is right, and it is natural.

- In circular coordinates, the rescaled state `G` turns "mixture of real condensates" into
  "constant along diagonals".
- Taking the `k`-particle marginal (Statement 2) is a binomial average along each diagonal:
  `(S_{N→k}G)_{pq} = Σ_t b_{N−k,t} G_{p+t,q+t}`. One more line would make the picture complete:
  this average sends `𝕋_N(c)` to `𝕋_k(c)`, so the marginal of a mixture is again a mixture, with
  the same moments.
- Level and roof are then visibly the same programme, over positive matrices and over positive
  constant-diagonal matrices. The gap is the part of `G` that is not constant along diagonals.
  The operators the circle cannot see (Statement 3) are exactly those that can charge for that
  part. Statement 7 says they can charge enough to close the gap completely, at one target at a
  time.

The node's own "Is this the natural form?" paragraph says roughly this, but in three thin
sentences. I would replace it with the paragraph above.

Shorter proofs:

- Statement 7 Q.E.D. is `bo-lift` Statement 3 (minor 2d).
- Statement 5 should lead with the maximum over fields (minor 5).

The node is long: nine statements. The quadratic (Statements 5–6) and the entropy (Statement 9)
could be split off, the latter into `rb-formation`. That is a judgement for the advisor, not a
defect.

**Prior work.** I read the local copies and found each cited location:

| Reference | Cited location | Found in `refs/` at |
|---|---|---|
| Sanyal–Sottile–Sturmfels | Theorem 5.2 and (5.2) | `paper.txt` l. 961–970 |
| Tóth–Moroder–Gühne | (10) | l. 160 |
| Benavides-Riveros et al. | (A2), (A3), (A7), (A8), (B7)–(B11) | l. 439–645 |
| Wang–Mølmer | (10) | l. 75 |

## Checked

All runs under `bin/light`, with `.venv/bin/python -I`. Code and logs are in
`scratch/rb-bosons-review/`.

- **The author's checker** (`test/rebit/rb-bosons/check_rb_bosons.py`) runs cleanly in 59 s.
  - It reproduces "23325 level/roof comparisons; maximum numerical bracket width 9.15e-08; 698
    independent quadratic checks".
  - The regenerated JSON equals the committed JSON except for the `commit` field. I restored all
    three files with `git show HEAD:<path> > <path>`.
- **`verify1.py`**, 105 checks, all pass. Everything is built from words in `(C²)^⊗N`.
  - **Statement 1**, `N = 1…6`:
    - the amplitudes of a real condensate are `a_{N,j}e^{−i(j−N/2)θ}`, with `a_{N,j} > 0`;
    - for random finite measures, `D_a^{−1}ΓD_a^{−1} = 𝕋_N(c)`;
    - the marginal Bloch number is `c_1`;
    - the printed `2^NΓ_N` for `N = 2, 3, 4` agree symbolically, entry by entry
      (`√(C(N,j)C(N,l)) c_{l−j}`).
  - **Statement 2**, `N = 2…6` and every `k ≤ N`, on random complex positive `G` (not Toeplitz):
    - `B^{(k)}` equals the partial trace, computed in the full tensor space;
    - the trace, `⟨Y⟩` and `m` constraints hold;
    - computational conjugation acts as `G_{jl} → conj G_{N−j,N−l}`.
  - **Statement 3**, `N = 1…6`:
    - the formula for `f̂_d` agrees with an FFT of the symbol of a random Hermitian `K`;
    - the invisible dimension is `N²` (Hermitian) and `N(N−1)/2` (computationally real
      symmetric), by rank computation.
  - **Statement 4**, `N = 2…9`:
    - the minimiser energies are `−1/(N−1)` and `−1/N`;
    - the parity pattern of `G` is exactly as stated;
    - the printed `G_2, G_3, G_4` agree;
    - `v_j(b)` agrees, with common phase exactly `i^b`.
- **`verify2.py`**, 142 checks, all pass. My own complex semidefinite programme in computational
  occupations, with constraints `Tr Γ = 1`, `⟨Z⟩ = z`, `⟨X⟩ = x`, `⟨Y⟩ = 0`.
  - **Remarks after Statement 3:**
    - the level of `I − Y⊗Y` at `m = 0` is `0` for `N = 2…6`;
    - the harmonic `cos kθ` at `N = k = 2, 3, 4` has level `−2^{k−1}` at `m = 0`.
  - **Statement 5**, `N = 2…7`, 14 random targets each plus points on occupations:
    - the programme's level agrees with `Q_N` (all three cases) to < 1e-6;
    - the recurrence equals the determinant;
    - at the field optimum for `N = 3, 4, 5`, the system `P = 0, P_a = sP_e, P_b = vP_e` holds,
      with `b > 0`.
  - **Statement 6:**
    - `0 ≤ s² − Q_N ≤ (1−s²)/(N−1)` at four interior points for `N` up to 800;
    - `N(s² − Q_N)` tends to `1 − s²`: 0.9103 against 0.91, 0.5071 against 0.51, 0.9893 against
      1, 0.1901 against 0.19.
  - **Statement 7**, `k = 2, 3, 4`, three random costs and random interior targets each:
    - I built `K* = dΓ_k(W)/k + D^{−1} D_dual D^{−1}` from my own dual solution of `rb-toeplitz`;
    - its symbol equals `f` on the circle;
    - its level equals `R_f(m)` at every `N = k…7`, both as built and after averaging with its
      computational conjugate.
    - My dual matrix need not have rank one. The rank-one choice `qq†` of the node is the
      special case that Fejér–Riesz guarantees.
  - **The tuned square:**
    - `K* − field = |g⟩⟨g|` exactly on `Sym²`;
    - the level is `s²` at `N = 2…7` for `s = 0, 0.3, −0.6`;
    - uniqueness, as in minor 3;
    - at `m = 0`, the balanced minimiser has energy `(N−2)/(2(N−1))` and `(N−1)/(2N)`,
      `N = 2…8`.
  - **Statement 8:** for harmonic extensions of random costs of degree 2 and 3, `0 ≤ R − L_N ≤
    ε_{N,k}/2 · (spectral width)` at `N = k…8`. The worst ratio is 0.23.
  - **Statement 9**, `N = 2…8`:
    - `M_jj` agrees with projectors onto total spin;
    - `0 ≤ F(|x|) − L_N^S ≤` the stated bound at 8 targets;
    - the level is zero at `x = 0`;
    - the gap at `m = i` is at least `log₂(⌊N/2⌋+1)/(2N)`;
    - real and complex levels are equal.
- **`verify3.py`**: eight table entries recomputed independently, at
  `m = 0.6e^{2πi·5/48}`.
  - `sq` at `N = 4, 48`, both by the field formula and by the full programme;
  - `c3` at `N = 4, 8`; `c4` at `N = 8`; `q4` at `N = 4`; `ent` at `N = 4, 8`.
  - All agree with `levels.json` to ≤ 3.1e-8, and the table's rounding is right.
- **By hand:**
  - every step of Statements 1–9;
  - the identity `2d_j = √((1+1/N)² − (s_j−1/N)²)` and the fit and variance estimates in
    Statement 6, Step 2;
  - `2(d_j² + d_{j−1}²) = 1 − s_j² + 2/N` and the chain of inequalities in Statement 9;
  - `F'(1) = 1/ln 2`, and `C(2h,h)/4^h ≤ (h+1)^{−1/2}`;
  - the transcription of `bo-lastparticle`'s bounds at `r = 2` (`θ_N = 1/(N+1)`, `M = N−1`);
  - the Poisson moments `∫e^{idθ}P_u = u^d`;
  - the harmonic extension of `cos²θ` as `n_z² + n_y²/2`;
  - the two corrections of Neon's note: orthogonality holds for `D†KD`, not for `K`; and the
    checkerboard reaches zero under the tuned operator only at `N = 2`. Both corrections are
    right.
