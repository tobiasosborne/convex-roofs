# Review of fd-fock — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: ACCEPT

Node `nodes/fd-fock.tex` (commit e4e40ce), author GPT-6.2 Astra. Vital. Both statements are true
as stated, every constant is right, and the proofs given prove them. What remains is minor: one
wrong cross-reference, some compressed steps, and a closing remark that should say more.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

1. **The stability bound is cited to the wrong node.** Statement 1, step ⟨1⟩5 calls
   `|R_f − R_g| ≤ ‖f − g‖_∞` "the stability statement of `rf-duality`", and the header says
   "Roof stability also appears in `rf-duality`". `nodes/rf-duality.tex` (draft) does not state it.
   It is in `nodes/rf-continuity.tex`, lines 12–13, together with the same supremum equality.
   No harm is done to the proof, which proves both the bound and the equality in three lines and
   needs nothing from `rf-duality`: it uses the roof only as an infimum, and it proves inline that
   a pure input has only the law δ_Q. Fix: cite `rf-continuity`, or say that the line is proved here.
   **For the orchestrator:** the dag row lists `rf-duality (uniform bound), in-berezin` as
   dependencies. In fact the node uses neither. It proves the stability bound itself, and it proves
   the uniform convergence of `B_N` itself in step ⟨1⟩3, citing Aschieri Prop. 11 and Cor. 12 only
   as prior work. Both edges can be dropped, or `rf-duality` replaced by `rf-continuity`.
2. **The word "compression" is used before it is defined.** Statement 1 uses "the compression
   of `K ⊗ I_V` to `Sym^{N+1}V`". The formula `Π^{(ℓ)}(L ⊗ I_V)Π^{(ℓ)}` appears only in the proof
   of Statement 2. Give the formula in Statement 1.
3. **Step ⟨1⟩1 of Statement 2 skips the computation of the coefficient √(n_i/ℓ).** "The fraction
   of tensor words ending in `i` is `n_i/ℓ`" does not by itself give the coefficient √(n_i/ℓ). One
   more line is needed: the normalised occupation vector is `√(n!/ℓ!)` times the sum of its words.
   Contracting the last slot with `e_i` leaves `√(n!/ℓ!)` times the sum of the words of `n − e_i`,
   which is `√(n!/ℓ!)·√((ℓ−1)!/(n−e_i)!)·|n−e_i⟩ = √(n_i/ℓ)|n−e_i⟩`. I checked the resulting
   identity `Σ a_i b_i = ℓ Tr_1` numerically (item 3 under Checked).
4. **One paragraph in step ⟨1⟩2 of Statement 1 has no visible use.** It says that every nonempty
   open patch has positive ν-mass, so continuous functions equal ν-almost everywhere agree
   everywhere. The step never says why this is needed. It is what lets a polynomial be treated as
   an element of `L²(ν)` without losing injectivity, which Statements 1 (adjoint) and 2 (onto
   `H_ℓ`) both use. Say so, or move the paragraph there.
5. **Step ⟨1⟩4 of Statement 2 ("Completing therefore gives the claimed unitary") should name
   the fact it uses.** An isometry defined on a dense subspace extends uniquely to the closure.
   Its range is then complete, hence closed, and it contains the polynomials, which are dense.
   One clause would do.
6. **Step ⟨1⟩4 of Statement 1 proves a standard fact at length.** It spends ten lines showing
   that continuous functions are dense in `L²(ν)`. The argument is correct (the events whose
   indicators can be approximated form a σ-algebra that contains the closed sets). A sentence
   naming the fact, with this proof kept as a footnote-length aside, would read better. Not
   required.
7. **The new projector symbol `Π^{(m)}` sits next to the dictionary's `Π_sym`.** The dictionary
   fixes `Π_sym` for the projector at fixed `N`. A projector that carries the number of factors is
   needed here, so the node should propose `Π^{(m)}` as a dictionary entry (or as a refinement of
   `Π_sym`) in its "Proposed dictionary entries" remark.
8. **The check script runs no tests under pytest.** `test/fd-fock/check_fd_fock.py` is a plain
   script with no `test_*` functions, so `bin/light -- .venv/bin/pytest test/fd-fock` reports
   "no tests ran". CLAUDE.md asks for suites run that way. Rename the file to
   `test_fd_fock.py` and wrap the checks as `test_*` functions. Coverage is also narrow. The
   script never checks `r ≥ 4`, the `B_N` bound, the counterexample of step ⟨1⟩5, or the equality
   `Σ a_i b_i = ℓ Tr_1`, because it applies the pair annihilator directly. My probe below covers
   these.
9. **The charge-zero paragraph is a heuristic, not a statement.** That is acceptable, since the
   brief asked for an explanation. Item (b) under "From the Book" shows how to make it a theorem
   with no extra proof.
10. **The closing remark "Is this the natural form?" summarises the node instead of judging its
    form.** CLAUDE.md asks the remark to say what a better formulation might be, or why this one
    is it. See the suggestions under "From the Book" below. The remark should take up at least (b).

## The two standards

**Elementary.** No notion that the argument needs goes undefined. The node uses the following
terms without defining them on the spot. Each is either within the assumed background or defined
in `dictionary.tex`:
- In the dictionary: invariant measure ν, symbol `s_N`, `T_N`, `B_N`, harmonics `H_ℓ`, doubled
  modes and charge, pair annihilator, `m_f`, Borel events, Γ_N[μ].
- Background (analysis and probability): uniform density, bounded (dominated) convergence,
  Hilbert-space completion and adjoint.
- Defined in words on the spot: "Hilbert–Schmidt" (named once, equal to `Tr K†K`), `Tr_1`.
Two notions need small fixes: "compression" (minor 2) and completion (minor 5). The moment
identity `∫P^{⊗m} dν = Π^{(m)}/D_m` is proved without Schur's lemma: invariance, injectivity of
the symbol and trace one. This is exactly the elementary route the brief asked for, and it is good.

**From the Book.** The proof of Statement 2 is close to the Book version. It needs the moment
identity once, and then the observation that only the (ℓ!)² block-swapping permutations survive
against a matrix with `Tr_1 K = 0`. Three things I would change:

- **(a) Fold the two statements into one decomposition.** The lift and `Tr_1` are adjoint, so
  ```
  End(Sym^N V) = ⊕_{ℓ=0}^{N} lift^{N−ℓ}( ker Tr_1 at level ℓ ),
  ```
  an orthogonal sum. The symbol map sends it onto `⊕_{ℓ≤N} H_ℓ`, with norm `c_ℓ` on the
  level-ℓ piece. This single sentence contains Statement 1 (the bijection and the nesting in `N`)
  and Statement 2 at finite `N`. Statement 2 then just lets `N → ∞`.
- **(b) State the theorem on the sphere, with all charges.** The natural form is the one
  Aschieri–Ruba–Solovej actually prove (thesis ch. 4, Prop. 4, eqs. (2.12)–(2.13)):
  - The whole pair-free Fock space over `V ⊕ V̄` is `L²` of the unit sphere of `V`.
  - The `(p, q)` sector maps to `z ↦ ⟨z^{⊗p}|K|z^{⊗q}⟩` with constant
    `c_{p,q} = p! q! / ((p+q)! D_{p+q})`.
  - The charge `p − q` is the Fourier mode of `z ↦ e^{iθ}z`.

  Rays are then exactly the charge-zero part, and functions of charge `m` are Prop. 6's
  `L²(CP^{r−1}, m)`. This turns the charge-zero paragraph into a theorem, and the node's own
  permutation count proves it word for word: the survivors number `p! q!` and require equal block
  sizes across the swap. I checked `c_{p,q}` by Monte Carlo for `(r, p, q) = (3,2,1)`, `(2,3,1)`
  and `(3,2,0)` (`scratch/review-fd-fock/charge_pq.py`; all agree with the formula to MC noise,
  about 0.1%).
- **(c) Say outright which completion the main line uses.** The uniform statement
  (`B_N f → f` and equation (fdf-roofs)) is the only part used by roofs. The `L²` unitary is
  context, and the node's example `f_m = −n_z^{2m}` shows why `L²` does not control roofs. The
  node says this; the closing remark should say it plainly.

## Checked

- **Read** in the order set by the brief: `_reviewer-common.md`, `REVIEWER.md`, `CLAUDE.md`,
  `NORTHSTAR.md`, `dictionary.tex`, the dag rows `fd-fock`, `rf-duality` and `rf-continuity`,
  `waves/wave-02-tasks/fd-fock.md`, the node, `nodes/rf-duality.tex`, and
  `nodes/rf-continuity.tex` (stability lines only). I did not read `session/` or `plan/drafts/`.
- **Brief against node.** There is no silent weakening. Every item of the brief is present: the
  bijection, Hermitian ↔ real, the nesting `N → N+1`, uniform and `L²` density, the adjoint
  `T_N/D_N`, the pair-free/charge-zero form, `c_ℓ`, the unitary with `1/√c_ℓ`, the corrected
  counterexample without the factors, the qubit check, the charge-zero explanation, the uniform
  roof bound with an `L²` counterexample, and the honest-scope sentence on `Γ_N[μ]`. Equation
  (fdf-roofs) is stronger than the dag row: it gives the supremum equality, not just `≤`.
- **Statement 1 by hand.**
  - The multinomial expansion `s_N(K)(z) = Σ N!/√(α!β!) K_{αβ} z̄^α z^β`: correct.
  - Injectivity: the polynomial is bihomogeneous of degree `(N,N)`, so it vanishes on all of `V`;
    then its `(x, y)` coefficients vanish, and so do its `(z, z̄)` coefficients.
  - The symbol of `K ⊗ I` is preserved.
  - The adjoint: `conj Tr(K P^{⊗N}) = Tr(K† P^{⊗N})` because `P^{⊗N}` is Hermitian.
  - The moment identity.
  - The `B_N` bound: the weight has mass one, and its mass beyond distance `h` is at most
    `D_N(1−h²)^N` because `Tr PQ = 1 − dist²`.
  - Equality in (fdf-roofs): `∫(1 − Tr QP) dμ = 0` forces `μ = δ_Q`.
  - The `L²` counterexample: `‖f_m‖₂² = ∫_{−1}^{1} t^{4m} dt/2 = 1/(4m+1)`, and the pole ensemble
    costs −1 at `I/2`.

  All correct.
- **Statement 2 by hand.**
  - `a_i = √ℓ C_i` and `Σ a_i b_i K = ℓ Tr_1 K`, under the identification `u ⊗ v̄ ↔ |u⟩⟨v|`,
    using `b_i v̄ = conj(a_i v)` with the dictionary's conventions.
  - The Hilbert–Schmidt inner product equals the Fock inner product.
  - `Tr_1` is the adjoint of the lift.
  - The permutation count. For `k < ℓ` every permutation contracts some output of `K†` with an
    input of `K†`, which gives `Tr_1 K† = (Tr_1 K)† = 0`. For `k = ℓ` the (ℓ!)² block swaps each
    give `Tr(K† L)`.
  - `c_ℓ = (ℓ!)²/((2ℓ)! D_{2ℓ}) = (r−1)!(ℓ!)²/(2ℓ+r−1)!`: both forms agree.
  - `dim H_ℓ = D_ℓ² − D_{ℓ−1}²`, which is `2ℓ+1` for a qubit.
  - Unitarity and onto-ness.
  - The counterexample `K_ℓ = |e_0^{⊗ℓ}⟩⟨e_1^{⊗ℓ}|`: pair-free, Hilbert–Schmidt norm 1, symbol
    `(z̄_0 z_1)^ℓ` bounded by `2^{−ℓ}`. Projecting onto `H_ℓ` forces every preimage to be `K_ℓ`.

  All correct.
- **Author's script.** `bin/light -- .venv/bin/python test/fd-fock/check_fd_fock.py` gives:
  ```
  r=2, degree=1: symbol rank=4, pair-free dimension=3, c=1/6
  r=2, degree=2: symbol rank=9, pair-free dimension=5, c=1/30
  r=2, degree=3: symbol rank=16, pair-free dimension=7, c=1/140
  r=3, degree=2: symbol rank=36, pair-free dimension=27, c=1/90
  qubit Z: integral of squared symbol = 1/3
  N=2 adjoint: both pairings = 2/5 + 2*I/15
  ```
  These are exactly the numbers in the node's "Exact check" paragraph. The script's qutrit
  population density `2(1−x)` with `y` uniform is the correct uniform law on the triangle. Run
  under pytest it gives "no tests ran" (minor 8).
- **My probe:** `bin/light -- .venv/bin/python scratch/review-fd-fock/probe.py`, seed 1. It works
  in the tensor representation on `V^{⊗ℓ}`, not the author's occupation basis, and computes
  integrals with exact sphere moments `E|z^γ|² = γ!(r−1)!/(|γ|+r−1)!`, plus Haar Monte Carlo
  (2·10⁵ points).
  1. `‖s_ℓ(K)‖²/Tr K†K` for random pair-free `K`, at
     `(r,ℓ) = (2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2)`, equals `c_ℓ` to `1e−10` (exact
     moments). Monte Carlo agrees to about 0.5%. Both closed forms of `c_ℓ` agree.
  2. Exact orthogonality (`scratch/review-fd-fock/orth_exact.py`), for `(r,ℓ) = (2,3),(3,2),(4,2)`:
     - `|⟨s_ℓ(K), s_k(L)⟩| ≤ 5e−16` for every `k < ℓ` and random `L`;
     - `⟨s_ℓ(K), s_ℓ(L)⟩ = c_ℓ Tr(K†L)` for arbitrary, not necessarily pair-free, `L`, to `3e−15`.
  3. `Σ a_i b_i` in the occupation basis equals `ℓ Tr_1` in the tensor representation, to `1e−14`,
     at `(r,ℓ) = (2,2),(3,2),(2,3),(3,3)`.
  4. The rank of the symbol map equals the rank of the polynomials of degree `≤ N` in the entries
     of `P`, and the joint rank of the two is also `D_N²`. Values: `(r,N) = (2,3)`: 16;
     `(3,2)`: 36; `(3,3)`: 100; `(4,2)`: 100. So the two spaces coincide.
  5. The lift preserves the symbol to `1e−14`. The moment identity holds to Monte Carlo accuracy
     (`‖·‖ ≈ 1.3e−3` with 4·10⁵ points).
  6. The `B_N` bound for the qubit with `f = |n_z|` (`m_f(h) = 2h`), by quadrature, at `N = 10`, 50
     and 200: the true error is 0.31, 0.15 and 0.079, against bounds 1.39, 0.80 and 0.46. The bound
     holds, and it is loose, as expected.
  7. The counterexample: `∫|z̄_0 z_1|^{2ℓ} dν = c_ℓ` (MC, r = 2 and 3, ℓ = 1, 2, 4), consistent
     with `K_ℓ` being pair-free with norm 1.
- **Extra:** `scratch/review-fd-fock/charge_pq.py` checks the all-charge constant `c_{p,q}` behind
  suggestion (b).
- **Citation**, `refs/aschieri-2025-sharp-quantization-thesis/paper.txt`. Ch. 4 is the
  Aschieri–Ruba–Solovej paper "Optimal Remainder Estimates in the Quantization of Complex
  Projective Spaces" (joint work, as the node says).
  - Eq. (2.4) defines `H_{n,m}` as the kernel of the contraction `A`.
  - Prop. 4, eq. (2.12), is the isometric embedding with factor
    `√((d+n+m−1)!/((d−1)! n! m!))`. At `n = m = ℓ`, `d = r` this is exactly `1/√c_ℓ`.
  - Eq. (2.13) is the sphere decomposition.
  - Prop. 5, eq. (2.16), gives `L²(CP^{d−1}) = ⊕ H_{n,n}`.
  - Prop. 11, eq. (4.4), gives the `B_m` eigenvalues.
  - Cor. 12 states `B_m → 1` strongly on `C(CP^{d−1})`, which is uniform convergence.

  All the numbers cited are correct. The proof of Prop. 4 in the thesis is a sketch: "one can
  check it is isometric…", "it is easy to check that different `H_{n,m}` are orthogonal". So the
  node's self-contained proof does real work. The novelty claim (only the particle–antiparticle
  reading is new) is honest.
