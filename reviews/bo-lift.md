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

# Check of the standards revision

Reviewer: GPT-6.2 Astra

Verdict: FIX NEEDED

Statements 1–3 hold on $V=\operatorname{supp}\rho$. The new qutrit example is correct. The paragraph following Statement 3 omits a true boundary claim from the accepted text and assigns the nonsmooth example a conclusion it does not establish.

## Blockers

None.

## Major issues

1. **Restore the accepted ambient nonattainment claim for the polynomial level, with a proof (lines 177–193, 295–299).** The revision proves equality with a supremum. The possibility that *no* finite field attains it was a separate assertion in the accepted version. The qutrit example actually has an attaining level field $-Q$. Here is a polynomial qubit example at $k=N=2$. Take $\rho=|0\rangle\langle0|$ and $H_2=|00\rangle\langle11|+|11\rangle\langle00|$. Its symbol is the real polynomial $2\operatorname{Re}(P_{01}^2)$. A pure first marginal and particle symmetry force the unique feasible state $|00\rangle\langle00|$, of energy zero; the roof is zero too. For any Hermitian $W$, $\langle00|G_2(W)|00\rangle=-W_{00}$, but $\langle11|G_2(W)|00\rangle=1$: a one-body term cannot change both slots. If $W$ attained level value zero, $|00\rangle$ would attain the least eigenvalue $-W_{00}$ and would therefore be an eigenvector. The off-diagonal entry rules this out. Explicitly, $W=-t|1\rangle\langle1|$ gives the block $\left(\begin{smallmatrix}0&1\\1&t\end{smallmatrix}\right)$ and the remaining eigenvalue $t/2$. The dual value is $-2/(t+\sqrt{t^2+4})\uparrow0$. This restores exactly the missing claim under the node's polynomial hypothesis.
2. **The nonsmooth example proves failure of general witness uniqueness, not failure of the finite-level “every” test (lines 177–179).** The proof of “every” uses uniqueness. Its converse does not follow. On the qubit, $|y_Z|$ has no finite-degree polynomial symbol, so there is no $H_N$ or matrix test for that example. Write that differentiability gives uniqueness on the support, and that the support restriction is essential even for “every” in the polynomial test. The qutrit supplies precisely the latter counterexample. Specify “on the larger space” in place of “There” at line 182 and “roof-optimal field” for $W=0$. Its *level* dual value is $-1$.

## Minor issues and nits

- The accepted proof explicitly identified **all** condensate mixtures, including integrals, with the compact finite hull of $P^{\otimes N}$. The revised proof of 2⟨1⟩2 gives compactness of the finite hull and equality of the minima. The set identity is used by `bo-twobody.tex` at the closed-slice citation (line 183 in the snapshot). Restore it in one sentence: separating any integral outside that compact hull by the nearest-point lemma and averaging the separator gives a contradiction. Then intersect with the closed marginal constraint. The finite bound $D_N^2$ is correct.
- For the general ambient formula, say that the polynomial and its representative are given on $V'$ and $e(W)$ uses *all* its rays. Each particle has zero expected projection onto $V^\perp$ for a feasible state. Positivity therefore confines the state to $\operatorname{Sym}^N V$, giving the same primal value under compression. The two ambient suprema follow from `rf-duality` 2(b,d); the $W$ form uses (d).
- The finite-dimensional hypothesis in old H1 is implicit in the dictionary and in the positive lower spectral bound for a trace-one state. It is worth writing it explicitly again. In Statement 1's QED use “the lifts $\Gamma_j[\mu]$ are admissible at every $j$” for the same law at different particle numbers.
- The local Benavides-Riveros–Wolff–Marques–Schilling paper, Eq. (4), is directly prior for the bosonic fixed-marginal search (its general marginal has trace $N$). Eq. (A11) writes the ground energy in a one-body potential as the minimisation over marginals, in its pure-functional notation. The revision correctly limits its literature claim to the three papers listed, but this fourth paper already in `refs/` makes the scope of the exactness-test contribution clearer.

## The two standards

**Elementary.** The opening now gives the actual measurement outcomes and the marginal. The field, the least condensate energy, positivity and the sum of squares are explained in terms of expectations or matrices. “Lagrange multiplier” and “matrix chemical potential” are optional names. The operative meaning is the one-body matrix subtracted to price the marginal constraint. If retaining “PPT symmetric extension”, say that the additional copies have the stated marginal and the extension stays positive under the specified partial transposes.

**From the Book.** The two minima of $G_N(W)$ side by side, followed by the gap inequality and its equality case, meet the main request. The node grew from 221 to 301 source lines although the separation and uniqueness proofs moved out. Keep the qutrit's distinction between the two optimal fields. The opening, worked balanced-qubit paragraph, and check paragraph each reintroduce the same example; only the worked paragraph needs its full calculation. Put the change log before the mathematical closing remark.

## Checked

- Compared the accepted text at `e522e87` with the revision (blob `2ee851f5`). H2 still specifies a real degree-at-most-$k$ cost with Hermitian representative, $1\le k\le N$. Constants have the representative $cI$ at level one. `fd-fock`, Lemma on finite symbols, proves existence and uniqueness at each fixed level. The constrained minima and ordering are preserved: each term in the symmetrised Hamiltonian tests the same marginal, and discarding a particle preserves both the energy and the first marginal. Taking an attaining ensemble gives equality for mixtures of condensates.
- For each of the two compact configuration sets, a mixture from a spectral decomposition realises every first marginal. The energy and marginal maps are affine. Minimising the adjusted energy gives $e(W)$ on condensates and the smallest eigenvalue on all states. Full rank on $V$ gives both maxima by `rf-duality` 2(c,d). Statement 3's upper bound works for each optimal roof witness even before invoking uniqueness. A maximising *level* field gives the necessary test at exactness. Shifting $W$ by $cI$ lowers both adjusted energies by $c$ and preserves the test. The real polynomial hypothesis supplies the directional regularity in `rf-duality` 4. The Gram factorisation follows by taking the square root of the positive residual.
- Qutrit, in the author's stated order: $G_2(0)$ has diagonal $(0,0,0,1,1,-1)$; subtracting the one-body field $-Q$ adds $(0,1/2,1/2,1,1,1)$. Both roof-adjusted condensate minima are zero at $|0\rangle$, and the primal energy is zero. Thus both fields optimise the roof, and only the latter of these two optimises the level and passes. For the balanced qubit the Dicke energies are $(1,-1,1)$, the middle state has marginal $I/2$, and the equator ensemble costs zero. For the engineered example the diagonal entry with $j$ spins down is $4j(N-j)/(N(N-1))$, by counting ordered opposite-spin pairs. The pole and latitude means have $y_W(\rho)=1/2$, with respective mean $y_Z^2$ equal to $1$ and $1/4$; their costs are $1$ and $7/4$.
- `bin/light -- .venv/bin/python -B test/bo-lift/check_bo-lift.py` passed in exact arithmetic. Balanced qubit: level $-1$, roof $0$, bound $1$, and $17^3-1=4912$ nonzero traceless grid fields rejected. Qutrit: failing eigenvalue $-1$, passing diagonal $(0,1/2,1/2,2,2,0)$. For $N=2,3,4$ the residuals were $(0,2,0)$, $(0,4/3,4/3,0)$ and $(0,1,4/3,1,0)$, with roof and level $1$ and latitude cost $7/4$ throughout. The script also checks successive compressions.
- Independent exact checker `scratch/review-bo-lift-standards-check/check.py` under the same `bin/light` command verified the four-real-parameter Hermitian field in issue 1, its penalised-field spectrum, the qutrit diagonals and the three residual formulas. At 21 axial qubit means of height $s$, the $N=2$ level for $y_Z^2$ was $2|s|-1$, attained by mixing the middle occupation with the appropriate pole. The gap $(1-|s|)^2$ is bounded by $1-s^2$ in the optimal roof field, with equality at the centre.
- Checked Tóth–Moroder–Gühne (6)–(8), (10), and Supplement Observation 3, (S3), (S7)–(S9), including its range qualification. Eq. (10) gives the separable search. Dropping separability gives the node's different level. The local Lewin–Nam–Rougerie Thm. 2.1 concerns fixed-$k$ marginals in finite dimension as $N$ grows. Jeronimo–Wu–Xu (1.1),(1.3) compare the indicated sets without fixing a first marginal. The qubit specialisation also agrees with `bo-gap`.

### Citation migration

The actual `eq:bo-lift-field`, `eq:bo-lift-test` and `eq:bo-lift-gap` labels all survive with their original meanings. The new label `eq:bo-lift-roofdual` is distinct. The compact-hull identity used by `bo-twobody` is discussed above. The other constrained-search/ordering citations still use Statement 1, including `bo-lastparticle`, `bo-toeplitz`, `sh-series` and `sh-reference`. The prose in `bo-gap` still points to the correct test.

- `rf-fisher.tex` 3 and 346 in the snapshot (339 in the earlier draft): Statement 3 for the exactness test, Statement 1 for ordering, and `rf-duality` 4 for uniqueness.
- `al-flow.tex` 6, 27 and 265: the directional hypothesis and proof formerly in `bo-lift` Statement 2, step ⟨1⟩4, are in `rf-duality` Statement 4, steps ⟨1⟩1–2. The dictionary “Witness” entry needs the same move.
- The `dag.md` row still describes a self-contained reproof. The revised node relies on `rf-duality` 1–4 and the finite-symbol lemma of `fd-fock`. A snapshot of the caller lines is in `scratch/review-bo-lift-standards-check/citations.txt`.

## Orchestrator's action on the check (wave 2, 11:50Z)

Astra's FIX NEEDED named each defect with its correction; the orchestrator applied exactly those
corrections and verified them (`test/bo-lift/check_boundary.py` under `bin/light`, covering both nodes; both node checks
rerun; the node compiles alone without warnings). The node stays **accepted** in its revised form.
Applied: the ambient non-attainment claim restored with Astra's polynomial qubit example
(ρ = |0⟩⟨0|, H₂ = |00⟩⟨11| + h.c.; no field attains; W = −t|1⟩⟨1| gives −2/(t+√(t²+4)) ↑ 0; checked
over 20 000 random fields); the paragraph now separates non-uniqueness (|y_Z|, no polynomial test)
from the support restriction ("roof-optimal" W = 0, level dual value −1); the compact-hull identity
for all condensate mixtures restored (used by `bo-twobody`); Benavides-Riveros et al. (2020), Eqs. (4),
(A11), added as prior work for the fixed-marginal search, and the novelty sentence narrowed to the
comparison with the roof, the test and the gap bound; change log moved before the closing remark.
Not applied: explicit finite-dimension clause in H1; trimming the thrice-introduced qubit example.
