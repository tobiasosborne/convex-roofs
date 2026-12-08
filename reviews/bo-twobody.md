# Review of bo-twobody — round 1
Reviewer: Claude Opus 5.5 (`claude-opus-5-5`)
Verdict: ACCEPT

The verdict assumes that the cited drafts `rf-duality` (an optimal witness on the support, strong
duality) and `bo-lift` (statement "The constrained search") are accepted as they stand. Under
CLAUDE.md the node becomes `accepted` only once they are. The minor issues below should be fixed
without another round.

## Blockers
None.

## Major issues
None. Every displayed statement is true, and the proof given proves it. I checked each step by hand
against JWX (arXiv:2608.02590), Lemma 3.3, Fact 3.4 and Prop. 3.5, eqs. (3.6)–(3.21), and tried to break
each statement numerically (section Checked).

## Minor issues and nits

1. **The node uses less of `bo-lift` than it cites. Say so; it removes a dependence on contested
   claims.** Step ⟨1⟩3 of "Proof at fixed density" quotes the *equality*
   `L_N^pol = max_W {…}` (bo-lift, "A one-body field and the equality test"). That statement is
   under review, and the dag row marks its other claims as under scrutiny. The proof uses only the
   trivial inequality: for every `Γ` with `Γ^(1)=ρ` and every `W`,
   `Tr H_NΓ = Tr((H_N − dΓ(W)/N)Γ) + Tr(Wρ) ≥ λ_low(H_N − dΓ(W)/N) + Tr(Wρ)`, because
   `Tr(Γ dΓ(W))/N = Tr(WΓ^(1))`. Write this one line in place of the citation. After that the node
   needs from `bo-lift` only its "constrained search" statement (marginals of lifts; the level is at
   most the roof), and from `rf-duality` only the attained optimal witness on `V`.

2. **The equivalence claim in the second statement should be stated with its quantifiers.** What is
   proved, and true, is this. For fixed `ρ` (rank `r`) and `N`, the following are equivalent: (a) every
   `Γ` on `Sym^N V` with `Γ^(1)=ρ` has some `μ∈M(ρ)` with `‖Γ^(2) − Γ_2[μ]‖_1 ≤ √(r−1)/(N−1)`;
   (b) for every Hermitian `K` on `Sym²V`, `R_{f_K}(ρ) − L_N^pol(f_K;ρ) ≤ √(r−1)/(N−1)·‖K‖_op`;
   (b') the same with `inf_W ‖K − D_W‖_op`. Step ⟨1⟩2 proves (b)⇒(a), step ⟨1⟩3 proves (a)⇒(b'),
   and (b')⇒(b) is trivial. The sharper `t(K)` bound is *not* equivalent to (a), and the node
   correctly does not claim it is. "Equivalent to the coarser operator-norm bound … for all
   Hermitian pair costs" is right but reads ambiguously. Write out (a)⇔(b) with "at fixed `ρ` and
   `N`".

3. **Name the space of the trace-norm ball** (marginal proof, step ⟨1⟩2): Hermitian operators on
   `Sym²V`. With the ball in `Herm(V⊗V)` the argument still works, because the compression to
   `Sym²V` does not increase the operator norm. But then `f_K`, `t(K)` and (gap) are applied to an
   operator not on `Sym²V`, which (H2) does not allow. One phrase fixes it.

4. **Symbol clash:** `a = √(r−1)/(N−1)` (marginal proof) and `a_M(u)` (unconstrained estimate). Rename
   the radius (e.g. `ε_N`).

5. **"Sharp" needs its scope.** The title, and the remark "preserving the sharp energy constant", read
   as if `t(K_2)/(N−1)` and `√(r−1)/(N−1)` were best possible in general. Equality is shown for one
   family: `r=2`, `Z⊗Z`, `ρ=I/2`, even `N`. For `r ≥ 3`, whether the factor `√(r−1)` in the
   trace-norm statement is attained is not addressed. My qutrit trials (energy ratio ≤ 0.45) and the
   author's (≤ 0.214) come nowhere near it. Say "attained for the qubit at every even `N`; open for
   `r ≥ 3`". At odd `N` the qubit example gives `1/N`, not `1/(N−1)`; one sentence would complete the
   picture.

6. **Attainment needs no `bo-gap`.** Step ⟨1⟩4 cites `bo-gap` for the energy `−1/(N−1)`. That
   value is one line: `H_N = (dΓ(Z)² − N)/(N(N−1))`, and `dΓ(Z)=0` on `|m,m⟩`. That the Dicke state is
   *optimal* then follows from this node's own lower bound. Inline the line and drop the dependence,
   or keep the citation as a cross-reference only.

7. **Step ⟨1⟩2 of the first proof**, phase of `v`: `γ_2` is conjugate-quadratic in `v`, so
   `v ↦ e^{iθ}v` multiplies it by `e^{−2iθ}`. "Choose the phase of `v`" is correct. Also note that the
   `N²h²|γ_1|²` term of `|g|²` vanishes because `γ_1=0`. One clause each.

8. **House rule 6.** The numbers in "Check (numerical)" (`1.67×10⁻¹⁶`, `0.656401`, `0.213861`,
   `1.14×10⁻⁴`) are typed by hand from the script's console output. Rule 6 asks for them to come from
   `runs/` or to be marked as console output of the named command. Name the command and say that the
   numbers are its printed output.

9. **Header line** "Jeronimo–Wu–Xu, Prop. 3.5, Lemma 3.3 and Fact 3.4": add the arXiv number and the
   equation numbers used, (3.6)–(3.21), as in the body.

10. **Remark "Closest prior result".** "Their Thm. 3.1 gives half the right side of
    (marginal) in trace distance" is correct (JWX use the normalised `D^tr = ½‖·‖_1`, eq. (2.1)). It is
    clearer to say: *the same trace-norm constant `√(r−1)/(N−1)`, without the constraint on the first
    marginal*. That is the interesting point of the node: fixing the one-body density costs nothing. I
    grepped JWX for a fixed-marginal version and found none. I did not search beyond `refs/`.

## The two standards

**Elementary.** Good. The node re-proves JWX Prop. 3.5 in elementary steps (an argmax, a
second-order condition, polarisation, the singular-value decomposition) instead of citing tensor
norms or Takagi's factorisation. Notions used without definition on the spot or in the dictionary:
"double excitation" and "single perpendicular excitation" (physics jargon; the formulas define them,
but give the words once, e.g. "the component of `η` in `Sym²(u^⊥)`"); "orbital" in the opening
paragraph (use "one-particle state"); "the constrained search" (a statement title of `bo-lift`,
fine as a cross-reference, but it also echoes density-functional jargon); "signed mass" (marginal
proof, step ⟨1⟩2; say "the rank-one matrix `−a·sign(k)|e⟩⟨e|`"). None of these is an undefined
notion that the argument needs, so none is a major issue. `Γ_2[μ]` is the dictionary's lift at
`N=2`; say so once.

**From the Book.** The mathematics is the natural one: apply the free estimate to `M = D_{W_*} − K_2`,
where `W_*` is the roof witness. The one-body field drops out of `t` and absorbs the constraint. I would
change the presentation:
- **Lead with the marginal statement.** "Every `N`-boson state with one-body density `ρ` has
  two-body marginal within `√(r−1)/(N−1)` in trace norm of a mixture of condensate pairs with *exactly*
  the same one-body density; equality for the balanced qubit at every even `N`." This is the
  fixed-density de Finetti theorem with JWX's constant. Then give the energy bound with `t(K_2)` as
  its sharper, cost-dependent form. As written, the headline is the energy bound and the stronger
  structural fact comes last.
- Inline the weak-duality line (minor issue 1) and the Dicke energy (minor issue 6). Then the node
  depends only on `rf-duality` (the witness) and on the lifting identity.
- The closing remark "Is this the natural form?" is present but reads as a summary. It should say
  why `t` rather than the operator norm is the right constant: `t` is invariant under one-body
  fields, which the operator norm is not, hence the `inf_W`. It should also state the open question
  for `r ≥ 3` (is `√(r−1)` attained, or is the right constant dimension-free for fixed-density
  problems?).

## Checked

- **Against the source.** JWX `refs/jeronimo-2026-argmax-definetti-2608.02590/paper.txt`: Lemma 3.3
  (eqs. (3.6)–(3.11), `|β| ≤ c/(N−1)`), the coefficient convention (3.12) (`ζ = Σ Z_ij e_i⊗e_j`,
  `Z^T = Z`), Fact 3.4 ((3.15): projective norm = `‖Mat ζ‖_1`), Prop. 3.5 ((3.16)–(3.18)) and its proof
  ((3.19)–(3.21)), Thm. 3.1 with `D^tr = ½‖·‖_1` (eq. (2.1)). The hypotheses are `N, d ≥ 2` and `M`
  Hermitian on `Sym²(C^d)`. They are met with `d=r` and `M = D_W − K_2`; the node treats `r=1`
  separately and correctly. Conventions: the node's `t(K_2)` is JWX's `τ(M)` with
  `P_{Sym²(u^⊥)}M u^{⊗2} = (Q⊗Q)M u^{⊗2}` on `Sym²`. The labelled convention matches the dictionary and
  JWX (3.12): `(e_1⊗e_2+e_2⊗e_1)/√2` has `Z_12 = Z_21 = 1/√2`, sum `√2`. Council point M13 is resolved
  correctly.
- **By hand, every step.**
  - `D_W^{[N]} = dΓ(W)/N`: each `W_i` lies in `N−1` pairs, weight `½·binom(N,2)^{-1}`.
  - `a_{D_W−K_2}(z) = Tr(WP_z) − f(z)`, hence `max a_M = −e(W)`.
  - `t(D_W − K_2) = t(K_2)`, because `(Q⊗Q)(Wz⊗z + z⊗Wz) = 0`.
  - The polarisation bound `|⟨x⊗y,ζ⟩| ≤ c/(N−1)`.
  - The pairing `|⟨B_u,ζ⟩| ≤ ‖B_u‖_1 · c/(N−1)`.
  - Cauchy–Schwarz `‖B‖_1 ≤ √(r−1)‖B‖_2 ≤ √(r−1)‖M‖_op`.
  - The separation argument: the nearest point `q` gives `Tr((q−x)y) ≥ Tr((q−x)x) + ‖q−x‖_2²`; `S` is
    compact and convex.
  - `Tr(D_W(Γ_2[μ] − Γ^(2))) = 0` for equal first marginals.
  - The Dicke lower bound `‖D‖_1 ≥ |Tr(Z⊗Z·D)| ≥ 1/(N−1)`.
- **Author's script:** `bin/light -- .venv/bin/python test/bo-twobody/check_bo-twobody.py` (6 s).
  Output: `Z tensor Z, even gaps: 1.000000000, 0.333333333, 0.200000000, 0.142857143`; parities `N=2..8`,
  error 1.67e-16; labelled qutrit pair `1.414213562`; `r=2` max conservative ratio 0.656401, dual width
  1.35e-06; qubit LP excess 1.14e-04; `r=3` max ratio 0.213861, dual width 1.99e-06. This matches the node.
- **Independent code** (`scratch/review-bo-twobody/lib.py`). It shares no code with the author's
  script: second quantisation on the occupation basis,
  `H_N = binom(N,2)^{-1}·½Σ⟨ij|K|kl⟩a_i†a_j†a_la_k`; the dual `max_W Tr Wρ + λ_low(H_N − dΓ(W)/N)` by
  L-BFGS plus a Nelder–Mead polish (a lower bound on `L_N^pol`); the roof from above by a linear
  programme over random rays with exact barycentre, plus column generation from the dual of the
  linear programme; `t` from below by multistart maximisation. All three approximations are
  conservative for the inequality.
  - `check1.py` (seed 20261208, output in `check1.out`). `Z⊗Z`, `ρ=I/2`, `N=2..8`: the dual equals
    `−1/(N−1)` (even) and `−1/N` (odd) to 1e-10. `t(Z⊗Z) = 1.0000000000000009`. Random qubit costs
    (4, one at `I/2`) and qutrit costs (3, one at `I/3`), `‖K_2‖_op = 1`, random full-rank `ρ`, `N=2..8`:
    the largest `(R − L)(N−1)/t` is 0.4648 (qubit, `N=2`), and 0.4456 for qutrits. No violation.
  - `check2.py` (seed 7, output in `check2.out`). The unconstrained JWX inequality
    `λ_max(M^[N]) − h(M) ≤ t(M)/(N−1)`, with `h` from below (dense Bloch grid for qubits, multistart
    for qutrits):
    - random qubit `M`, `N=2,3,4,6`: worst ratio 0.567;
    - random qutrit `M`: worst ratio 0.546;
    - adversarial Nelder–Mead over all Hermitian qubit `M` (9 parameters, 4 starts each), best ratio
      0.99999 (`N=2`), 0.661 (`N=3`), 0.625 (`N=4`), 0.920 (`N=5`), 0.816 (`N=6`).

    Never above 1. The free bound is reached at `N=2`, and nearly so at `N=5`, so the constant cannot be
    improved in general.
  - `check3.py` (seed 11, output in `check3.out`). The trace-norm marginal statement: the distance from
    `Γ^(2)` to the lifts of `μ∈M(Γ^(1))` is minimised from above by SLSQP over finitely many free rays
    with the barycentre constraint held to 1e-8. Qubit, `N=2,3,4,6`, Dicke `|m,m⟩` and random states of
    rank 1–3: Dicke gives exactly `1/(N−1)` (ratio 1.0000 at `N=2,4,6`). All random states lie well inside
    (ratio ≤ 0.57), and some of them reach 0. Qutrit: only one case finished before the 25-minute
    limit (`N=2`, random pure state), with distance 1.0400 against the bound `√2 = 1.4142`, ratio 0.735.
    The other qutrit cases did not run.
- **Not read:** `session/`, `plan/drafts/`.
