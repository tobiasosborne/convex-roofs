# Review of bo-lift — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: ACCEPT

Every statement in the node is true as stated and is proved by the proof given. I tried to break
each one: the identities, the ordering of levels, the dual with a one-body field (primal and dual
computed independently on random qubit and qutrit costs of degree 2 and 3), and above all the
clause "every optimal roof witness on `V` satisfies the test". That clause is correct, but for a
reason the statement does not show: step ⟨1⟩4 proves a separate theorem (optimal witnesses are
unique up to a scalar on `V`), whose real hypothesis is differentiability of the cost, and which
fails both for a cost with a kink and for witnesses on a space larger than `V`. The node needs that
said in its statement; this is a required minor fix, not a gap. The other items are minor.

## Blockers
None.

## Major issues
None.

## Minor issues and nits
1. **Uniqueness of the optimal witness: promote it, and state its true hypotheses (required).**
   Step ⟨1⟩4 proves: *if `f` is differentiable on the rays of `V`, then any two optimal roof
   witnesses on `V` differ by a multiple of `I_V`.* I checked the proof line by line and it is
   right: the atoms of one finite optimal preparation are minima of every `g_W − e(W)` (mean zero,
   nonnegative), the difference `D` has `⟨z|D|z⟩ = 0` and zero first derivative at each atom, the
   derivative along `(z + tu)/‖z + tu‖` is `2 Re⟨u|D|z⟩` for `u ⊥ z`, so `Dz = 0`, and the atoms
   span `V`. Exactly what the argument needs:
   - **differentiability of `f` at the atoms** (polynomial is more than enough; `C¹` suffices). It
     fails without it: qubit, `f = |n_z|`, `ρ = I/2`. Every `W = cZ` with `|c| ≤ 1` has
     `min(|n_z| − c n_z) = 0` and dual value `0 = R_f(I/2)`, so the optimal witnesses form a segment
     (the roof has a kink at `I/2` along `z`). Checked numerically (below).
   - **witnesses on `V = supp ρ`**. It fails for witnesses on a larger space, which `rf-duality`
     explicitly allows in its last paragraph. Then also the clause "every optimal witness passes"
     fails: a polynomial qutrit cost around `V = span(e0, e1)`, `ρ = diag(3/4, 1/4, 0)`, level exact
     at `N = 2, 3, 4` on `V`; the ambient witnesses `(X+Z on V) ⊕ w|e2⟩⟨e2|` are all optimal (dual
     value `1`) for `w ≤ w_max`; for `w` well below `w_max` the test passes, at `w = w_max` it fails
     (least residual eigenvalue `−0.33, −0.10, −0.06` at `N = 2, 3, 4` in one trial).
   - **not** exactness of the level, and not full rank beyond `V = supp ρ` (automatic). Exactness is
     used only to have one passing witness (step ⟨1⟩3).

   The statement mentions none of this: "Whenever the level is exact, every optimal roof witness on
   `V` satisfies …" is correct only because H2 makes `f` smooth and "on `V`" excludes ambient
   witnesses. Fix: state the uniqueness as its own item of Statement 2 ("for a differentiable cost
   the optimal witness on `V` is unique up to adding `cI_V`; equivalently, the roof has a unique
   tangent plane at `ρ` within the face of `ρ`"), name differentiability as the hypothesis used,
   and add the `|n_z|` example and one sentence on ambient witnesses. Step ⟨1⟩4 then cites that
   item. (Prior: that the convex envelope of a `C¹` function is `C¹` is known in `R^n`,
   Kirchheim–Kristensen; not in `refs/`, so do not cite it unless fetched and read.)
2. **Closest prior result is incomplete for Statement 2 (required).** Tóth–Moroder–Gühne's
   Supplement, Observation 3 with eqs. (S3), (S7)–(S9), already has the dual with a one-copy
   witness `W` (`M − Π_sym(W⊗1)Π_sym = P + Π_sym Q^{T₁} Π_sym`), and remarks that strong duality holds
   when `ρ` has full rank, "otherwise one should constrain `H` anyway to the range of `ρ`" — exactly
   the node's H1. Theirs is for the two-copy PPT relaxation of the linear entropy; the node's is for
   the `N`-boson relaxation of any polynomial cost, with an elementary proof and with the exactness
   criterion. Say this in the remark. The rest of the remark is accurate: eq. (6) is the two-copy
   lift, (7) Observation 1, (8) the PPT relaxation, (10) the `N`-copy symmetric fully separable
   search; the `n:1` PPT symmetric extensions are discussed after Observation 2.
3. **Dependencies.** The node cites neither `rf-duality` nor `fd-fock`; it reproves what it needs
   (attainment of the roof via the lifted hull, the roof dual as the case "C = hull of
   condensates" of Statement 2, step ⟨1⟩2, and finite optimal preparations via the Carathéodory
   step). That is fine and uses nothing beyond those nodes, but (a) the header should say that
   Statement 2 with `C` the condensate hull reproves the dual of `rf-duality`, and (b) `dag.md`
   lists `rf-duality, fd-fock` as dependencies; the orchestrator can drop them or the node can cite
   `fd-fock` for the uniqueness of `K_k` on `Sym^kV` (which makes `H_N` well defined and independent
   of which `k ≥ deg f` is used; the node silently assumes it).
4. **The ambient case of the dual.** The task asked for the hypothesis under which the max is
   attained. The node answers by working on `V` (H1), which is right. One sentence should say what
   happens otherwise: on a larger space the same formula holds as a supremum, which may not be
   attained (as `rf-duality` says for the roof).
5. **Check script.** It tests the exactness criterion on one exact example and the trace identity
   between levels. It does not test the dual formula (eq. `bo-lift-field`) where the level is not
   exact. `bo-gap` is such a case at no cost (`W = 0`, `λ_low(H_N) = −1/(N−1)` equals the level);
   add it.
6. **"Is this the natural form?"** The remark describes but does not say what a better formulation
   would be. See "From the Book" below.
7. Nits. Statement 1's first step says "Taking `j = 1, k`"; say "`j = 1` and `j = k`". In step ⟨2⟩2
   say explicitly that the normal is taken in the space of traceless Hermitian matrices times `R`
   (it is implicit in "in the affine space `Tr σ = 1`"). "Matrix chemical potential" is fine but say
   once that it is the Lagrange multiplier of the constraint `Γ^(1) = ρ`. In the Remark,
   "symmetric extensions" is undefined; one clause ("a state on more copies, symmetric under
   permutations, whose two-copy marginal is the given state") suffices.

## The two standards
Elementary: yes, with one small exception. Every tool is explained on the spot: the
Carathéodory reduction (affine dependence, shift weights until one vanishes), the supporting plane
(projection onto a closed convex set, limit of unit normals), the Gram certificate (factor a
positive matrix as `B^†B`). No semidefinite-programming duality, no Slater condition, no
separation theorem is invoked by name. Undefined: "symmetric extensions" in the prior-work remark
(not used by the argument; minor). "Fully separable" is defined on the spot.
From the Book: the content is right, the shape can be sharper. Write `G_N(W) = H_N − dΓ(W)/N`; it is
the level-`N` operator whose condensate symbol is the adjusted cost `g_W = f − y_W`. Then the whole
node is two lines that differ in one word:
`R_f(ρ) = max_W {Tr Wρ + min_z (symbol of G_N(W))}` and
`L_N^pol(ρ) = max_W {Tr Wρ + λ_low(G_N(W))}`,
and since the optimal witness `W*` is unique (item 1), the level is exact iff the single
nonnegative function `g_{W*} − e(W*)` is the symbol of a positive operator at level `N` (its Gram
certificate). Two by-products are worth stating: the gap bound
`R_f − L_N^pol ≤ e(W*) − λ_low(G_N(W*))` (weak duality at `W*`, one line, and the form in which
`bo-twobody` will use it), and the remark that the uniqueness of `W*` is the differentiability of
the roof along the face of `ρ`. The closing remark should say this. The proof of Statement 1 is
already short; Statement 2's proof is the shortest elementary one I know.

## Checked
- **Author's script**: `bin/light -- .venv/bin/python test/bo-lift/check_bo-lift.py` →
  `N=2: residual diagonal [0, 2, 0], roof=level=1, latitude=7/4`;
  `N=3: [0, 4/3, 4/3, 0]`; `N=4: [0, 1, 4/3, 1, 0]`. Reproduced by hand: the residual is the
  level-`N` operator of `1 − n_z²`, eigenvalue `1 − ((N−2j)² − N)/(N(N−1))` on `|N−j, j⟩`;
  `e(W) = 1/2`, pole mixture `1/2 + Tr(Wρ) = 1`; latitude rays `(√3|0⟩ ± |1⟩)/2` cost
  `3/2 − 1/4 + 1/2 = 7/4`. I also checked that the witness is unique there (the roof of `3/2 − n_z²`
  is `1/2 + n_x² + n_y²` on the whole ball, by Jensen with equality on rays of fixed `(n_x, n_y)`: smooth).
- **By hand**: every step of both proofs. Statement 1: the identity `Tr(H_NΓ) = Tr(K_kΓ^(k))`,
  the Carathéodory step, attainment, `Tr(H_{N+1}Γ) = Tr(H_NΓ^(N))` with `Γ^(N)` on `Sym^NV`.
  Statement 2: the projection argument gives a non-vertical support (the vertical case forces
  `Tr A² = 0` via `ρ ± εA`); the two inequalities of step ⟨1⟩2; step ⟨1⟩3 both directions; step
  ⟨1⟩4 as in item 1; the QED's scalar invariance of the test. Matches plan item B4 and the `dag.md`
  row; no weakening (the "every" clause is a strengthening).
- **`scratch/review-bo-lift/check_lift_dual.py`** (seed 20261208; numerical, floating point).
  Random symmetric kernels, random full-rank `ρ`. Identities `Γ_N[μ]^(1) = ∫P dμ`,
  `Tr(H_NΓ_N[μ]) = ∫f dμ` and `s_N(H_N) = f` hold to `1e-10`, with `H_N` built literally as the
  dictionary's average over `k`-subsets. Primal `L_N^pol` (SLSQP over `Γ = CC^†` with the marginal
  constraint) against the dual (concave maximisation over `W`, soft-min continuation), and the roof
  bracketed by a grid linear programme (upper) and its dual witness with `e(W)` minimised locally
  (lower):
  - qubit, `k = 2`, roof in `[−0.16376, −0.16328]`: `L_N = −0.20849, −0.17633, −0.16667,
    −0.16613, −0.16521` for `N = 2..6`; primal − dual `≤ 5e-13`; increasing and below the roof.
  - qubit, `k = 3`, roof in `[−0.02781, −0.02756]`: `L_N = −0.13722, −0.11213, −0.08052, −0.06432`
    for `N = 3..6`; primal − dual `≤ 5e-13`.
  - qutrit, `k = 2` (`check_qutrit_dual.py`, seed 5, output in `qutrit_out.txt`), roof in
    `[−0.01401, −0.00784]` (20000 random rays): `L_N = −0.06086, −0.03864, −0.03098` for
    `N = 2, 3, 4`; primal − dual `= 8e-6` in each case (the dual is maximised through a smoothed
    minimum, which leaves an error of that order); increasing and below the roof.
  The qubit numbers come from the first version of `check_lift_dual.py` (dual by Nelder–Mead and
  Powell); the file now holds the smoothed dual, and its qutrit part was too slow and was replaced
  by `check_qutrit_dual.py`.
  In all these cases the test at the roof witness fails (`λ_low − e(W*) < 0`, shrinking with `N`),
  consistent with `L_N < R_f`.
- **`scratch/review-bo-lift/check_witness.py`**: (a) `f = |n_z|` at `I/2`: dual value of `cZ` is
  `0` for `c = 0, 0.5, 1` and `−0.2` for `c = 1.2` (grid of 6000 rays); in the grid LP the set of
  witnesses within `10⁻²` of optimal has `b_z ∈ [−1.01, 1.01]`. (b) polynomial costs at full-rank
  `ρ` (`n_z²` at `I/2`; `n_xn_z + n_y³`; `−n_z²` at `r = (0,0,0.5)`): the width of the near-optimal
  witness set shrinks like `√tol` (`0.40, 0.13, 0.04` for `tol = 10⁻², 10⁻³, 10⁻⁴`), i.e. uniqueness.
  (d) `f = n_z²` at `diag((1+s)/2, (1−s)/2)`, `W* = 2sZ`: the residual eigenvalues are
  `(x − s)² + (x² − 1)/(N − 1)`, `x = (N − 2j)/N`, negative for every `|s| < 1` and every `N`
  (`−1/(N−1)` at `s = 0`, matching `bo-gap`), zero at `s = 1`.
- **`scratch/review-bo-lift/check_ambient.py`** (seed 11): the ambient counterexample of item 1,
  four random trials; in three the witness at `w = w_max` fails the test at `N = 2, 3, 4`
  (e.g. `−0.0813, −0.0350, −0.0223`) while `w = w_max − 1` and `w = −30` pass (`0` to `1e-9`), all
  with dual value `1.0000 = R_f`.
- **Prior work**: Tóth–Moroder–Gühne 2015 (`refs/toth-2015-convex-roof-evaluation-1409.3806/`)
  read: eqs. (5)–(8), (10), Observation 2 and the paragraph after it, Supplement Observation 3 and
  eqs. (S3)–(S14). Lewin–Nam–Rougerie is not used by the node (the task allowed this).
  `nodes/rf-duality.tex` and `nodes/fd-fock.tex` statements read for consistency: no conflict;
  `bo-lift` uses nothing beyond them.
