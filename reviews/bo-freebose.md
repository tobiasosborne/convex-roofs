# Review of bo-freebose — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: FIX NEEDED

All three statements are true as stated, and statements 2 and 3 are proved by the proofs given.
Statement 1 is proved by steps ⟨1⟩1 and ⟨1⟩3 alone. The trouble is step ⟨1⟩2, the step meant to
show Duistermaat–Heckman (DH) at work. It is circular, it uses notions it never defines, and the
node never gives the plain answer its brief asked for: is DH the reason the formula holds, or only
a name for it? This node exists to answer that question, so the gap is major, although the
mathematics is sound. The new trace-norm bound (3) is correct. I checked every step and found no
counterexample (see Checked).

## Blockers

None.

## Major issues

1. **Step ⟨1⟩2, ⟨2⟩1 is circular, and the theorem it cites is not needed.** It identifies the
   normalised volume `dx dφ` with `ν` "by step ⟨1⟩1 and the uniform independent relative angles".
   In other words it uses the hat-box law to show that the symplectic volume is `ν`, and then cites
   DH Cor. 3.3 to conclude "This is the hat-box law". Step ⟨2⟩2 divides by the same total volume,
   so it also rests on ⟨1⟩1. As written, the DH route is not a second proof. It is a consistency
   check that depends on the first proof.
   Once the volume is written as `dx dφ` in population–angle coordinates (which the node does), the
   law of `x` is uniform by Fubini: each fibre is a whole torus of volume `(2π)^n`. Cor. 3.3 adds
   nothing here. For a torus of full dimension it says "degree ≤ 0", which this coordinate
   computation already shows.
   *Fix:* identify the volume with `ν` without the hat-box law. The area `2 Im⟨u,v⟩` is unchanged
   by unitaries, so its volume is a unitarily invariant probability after normalisation, which is
   `ν` (dictionary). Then say plainly that the population–angle form of the volume gives the
   hat-box law at once. That is Archimedes' proof, a genuine second elementary proof. DH Cor. 3.3
   is the general statement of which this is the trivial case (fibres are whole tori). Either
   demote ⟨1⟩2 to a remark, or keep it as a non-circular proof step. The QED step must then cite
   the steps it actually uses (see minor 1).

2. **The question the brief asks is not answered (a silent weakening).** The task
   (`waves/wave-02-tasks/bo-freebose.md`, items 1(c) and "The Book standard") asks the node to
   "state honestly where the theorem is needed and where an elementary computation suffices". It
   also asks the closing remark to "say plainly … whether the DH theorem is the reason the formula
   is true or only a name for an elementary fact". The remark says only that DH "explains why"
   the integral is a sum over fixed rays, and that Gaussians plus edge integration give "a
   self-contained proof of this instance". That does not answer the question.
   My answer, for the author to check and adopt or refute: **here DH is a name, not the reason.**
   For the full torus of diagonal unitaries acting on rays, both halves reduce to elementary facts:
   - Cor. 3.3 becomes the population–angle form of the volume (issue 1).
   - Thm. 4.1, Eq. (4.6) becomes a partial-fraction identity. The Laplace transform in the
     total mass `t` of `F(t)=∫_{tΔ} e^{k·x}dx` is `Π_j 1/(λ−k_j)`, using the same exponential
     variables as step ⟨1⟩1. Partial fractions and inversion give the vertex sum in three lines.
   DH still earns an *explanatory* role. It predicts the shape of the answer: one term per fixed
   ray, with the rotation speeds at that ray as denominators.

   DH would be the reason in two places, and the node should name them:
   - **The unitary orbit of a mixed state.** Replace `P` by `UσU†` for a density matrix `σ` of
     rank > 1. That integral is the Harish-Chandra–Itzykson–Zuber (HCIZ) integral, McSwiggen
     (2017) Eq. (2) (`refs/mcswiggen-2017-harish-chandra-1712.03995/`). DH's own introduction
     (p. 261, on coadjoint orbits) names it as the motivating case of (4.6). `Z_1` is its
     rank-one limit; I checked this numerically (Checked).
   - **The exact finite-N fixed-point sum (see "From the Book").** DH is then its classical limit.

   *Fix:* write that answer, or a better-argued one, in the closing remark and at the head of
   step ⟨1⟩2.

3. **Notions used without definition in step ⟨1⟩2.** This matters only if ⟨1⟩2 stays a proof
   step; as a remark, a sentence each suffices. Undefined notions:
   - the flow a function generates through the area form (the meaning of "conjugate variables",
     and of "the field … turns φ_j at speed k_j − k_r");
   - how a volume element is formed from the area form (DH's `σ^n/n!`, Eq. (3.3)); the node
     asserts "the corresponding volume element is the product `dx dφ`" without saying how it is
     formed;
   - "polynomial density of degree at most n−n" and the *regular values* on whose connected
     components Cor. 3.3 asserts it; "at every interior population its n free coordinates can vary
     independently" is a hint at regularity, not a definition;
   - "in its volume convention", the oscillatory weight, and the continuation `it → 1`.
   "Moment map" is introduced as "conserved readings". That is inaccurate: the populations are
   the generators of the rotations, and conservation is a consequence. It should say that.

## Minor issues and nits

1. **QED of statement 1** cites only ⟨1⟩1. The vertex sum for distinct eigenvalues comes from
   ⟨1⟩3, or from ⟨1⟩2 once that is non-circular. It should name the steps it uses.
2. **`Δ` names two things:** the simplex (statement 1) and the spectral width `Δ_K` (statement 3).
   Rename one, e.g. the simplex `S_{r−1}`.
3. **Continuation `it → 1` in ⟨2⟩2.** DH's own Remark after Thm. 4.1 (p. 267: "the identity (4.6)
   extends to X ∈ t⊗C") gives this directly; cite it. The node's sentence ("everywhere convergent
   power series") shows only that the left side is analytic. Equality also needs the right side to
   be analytic away from `t = 0`, and then the identity theorem.
4. **Sign convention.** `z_j ↦ e^{itk_j}z_j` is the opposite of Schrödinger evolution under `K`.
   This is harmless, but state the convention once.
5. **Closest prior.** Add HCIZ (major 2) to the remark on prior results. The remark on Gottlieb is
   accurate; I read it locally:
   - Eq. (14) is the finite state in the occupation basis.
   - Prop. 3(i) gives the limit of fixed `m`-marginals at `β/n`, which is statement 3 for fixed
     marginals.
   - Eqs. (17)–(19) represent the finite-`n` state through *atomic* population measures at the
     lattice points `n/N`. That is not a mixture of condensates, so statement 2 is not in Gottlieb.
   Before anything is called new: a density of the form `⟨z|B^{-1}|z⟩^{-(N+r)}` is likely known.
   It is the "P-representation" of a thermal state in coherent states of SU(r). At `N = 0` it is
   the complex angular central Gaussian law. This is from memory, so not to be cited; neither is
   in `refs/`. A short search is worth it.
6. **Step ⟨1⟩3 of statement 1** is a sketched induction. The partial-fraction proof (major 2) is
   shorter, and it is the same computation as the finite-N formula below.
7. **Check script.**
   - The "all off-diagonals zero" check integrates `e^{imφ}` over a full period. It is true for
     any phase-independent density and so tests nothing about the node.
   - Statement 3 is tested only at `r = 2`. My script adds `r = 3`.
   - The numbers in the node's "Check" paragraph are typed by hand (CLAUDE.md rule 6). Point them
     to the script's printed output, or to `runs/bo-freebose/`.
8. **The `dag.md` edge to `fd-fock` is unused.** The node proves `∫P^{⊗N}dν = Π_sym/D_N` itself
   (statement 2, ⟨1⟩1), which is right for a self-contained node. It cites nothing from `fd-fock`,
   so it uses no more than that node states.
9. **The bound in (3) is not tight, but that is fine.** On my tests, `2TV/bound` lies between 0.15
   and 0.37, and the trace norm is below `2TV`. The node does not claim the constant is sharp.

## The two standards

**Elementary.** Statements 2 and 3 and steps ⟨1⟩1 and ⟨1⟩3 are fully elementary and
self-contained. They need only Gaussians, exponential variables, Jacobians, Cauchy–Schwarz and the
dictionary (`ν`, `y_W`, `D(·‖·)`, Scrooge law, ray map, lift `Γ_N`). Total variation is defined on
the spot. Not defined, all in step ⟨1⟩2:
- the flow generated by a function, and "conjugate variables";
- the volume formed from the area form;
- regular value, and a polynomial density on its components;
- "moment map", described inaccurately as conserved readings;
- "tangent weights", which is explained adequately as rotation speeds;
- "isolated fixed points", which is adequate;
- the oscillatory continuation.
"Complex Bingham distribution" appears only in the prior-results remark, which is fine.

**From the Book.** The statements are the right ones. Statement 3 is stronger than the brief asked
for: a whole-state trace-norm bound at every `N`, with explicit dependence on `r`, `Δ_K` and `N`,
and no dependence on `λ_min`. What I would change: make the three statements one story, in which
localisation is exact at every `N` and DH is its classical shadow. The exact formula:

```
h_N(B) = Tr_{Sym^N V} B^{⊗N} = Σ_i b_i^{N+r−1} / Π_{j≠i}(b_i − b_j)
```

This follows from partial fractions of `Σ_N h_N s^N = Π_i (1 − b_i s)^{-1}`. It is the character
formula for `Sym^N`; name it once in passing. It is a sum over the same `r` fixed rays, with
`b_i − b_j` in place of the rotation speeds, and it holds exactly at finite `N`. Statement 2's mass
identity, `∫ y_{B^{-1}}^{-(N+r)} dν = det(B) h_N(B)/D_N`, with `B = e^{K/N}` and the uniform
convergence already proved in statement 3, then gives

```
Z_1(K) = lim_N h_N(e^{K/N}) / D_N,
```

and the vertex sum of statement 1 is the `ħ_eff = 1/N → 0` limit of the finite one. I checked this
numerically (below). It ties `Z_1` to free bosons through the classical limit, which is this
project's own theme, and it leaves DH where it belongs: the general theorem behind a pattern that
is already exact and elementary at every `N`. The honest closing remark then reads: "DH is not
needed; it predicts the shape. The theorem is not forced in the generalisation from `P` to `UσU†`
(HCIZ)."

## Checked

- **Author's script.** `bin/light -- .venv/bin/python test/bo-freebose/check_bo-freebose.py`
  passes in 3 s. Its output reproduces every number in the node's Check paragraph: qubit
  `Z = 1.2815352642`; qutrit sum `1.086161270`, MC `1.087697748`, z = +1.67, seed 18473, 240000
  draws; `2e−4` at (0,0,1); exact diagonals `(2,1)/3`, `(4,2,1)/7`, `(8,4,2,1)/15`; N = 64:
  `0.01824537 / 0.01865700 / 0.04516602`.
- **My script.** `bin/light -- .venv/bin/python scratch/review-bo-freebose/stress.py`, seed
  20261208, about 38 s.
  - **Statement 1.**
    - Random non-diagonal `K`, `r = 3`: sum `1.481628`, MC `1.483613` (z = +1.14).
    - Random non-diagonal `K`, `r = 4`: sum `1.735166`, MC `1.735729` (z = +0.30), 4·10⁵ draws.
    - Repeated eigenvalues `(0.3,0.3,−1.1)`, `(2,2,2)`, `(−0.5,1.5,1.5)`: simplex quadrature
      agrees with the sum at a perturbation of 1e−4 to O(1e−4); `(2,2,2)` gives `e²`.
  - **Finite-N fixed-point sum.**
    - `h_N` agrees with the direct sum over occupations for N = 1, 2, 5, 20, `r = 3`.
    - `h_N(e^{K/N})/D_N` = 1.3496, 1.2339, 1.1617, 1.1253, 1.1163 at N = 1, 2, 5, 20, 80, which
      tends to `Z_1 = 1.113251`.
  - **Statement 2.**
    - `r = 3`, `B = diag(0.55, 0.30, 0.15)`, N = 1–4: the mass is 1 and every diagonal entry of
      `Γ_N[μ_{N,B}]` matches `B^{⊗N}/h_N` to within 6e−17 (2D quadrature on the simplex).
    - Non-diagonal random `B`, `r = 2`, N = 2: the full 4×4 matrix matches to 4e−4 (MC, 4·10⁵).
  - **Statement 3, bound (3).** Trace norm (exact, diagonal), `2TV` (quadrature) and bound, for:
    - `r = 2`, `k = ±3`, N = 1…256;
    - `r = 2`, `k = ±10`, N = 4…1024;
    - `r = 3`, `k = (1, −0.4, −0.6)`, N = 1…16;
    - `r = 3`, `k = (4, 0, −4)`, N = 2…16.
    Every case satisfies trace norm ≤ `2TV` ≤ bound. At N = 1 with large `Δ` the bound exceeds 2,
    so it is vacuous there, as expected.
- **HCIZ.** `scratch/review-bo-freebose/hciz.py`: McSwiggen Eq. (2) at `B = (0, ε, 1)`, `r = 3`,
  gives 1.10980, 1.11283, 1.11321 for ε = 1e−1, 1e−2, 1e−3, which tends to `Z_1 = 1.11325`.
- **By hand.** Every step of statements 1–3:
  - Statement 1: the Jacobian `s^{r−1}`; `E s^N = N! D_N`.
  - Statement 2: `y_B(Q) y_{B^{-1}}(P) = 1`; the pushforward density `(det B)^{-1} y_{B^{-1}}^{-r}`;
    invariance under `B → cB`; the constant `D_N/(det B · h_N)`.
  - Statement 3: `g'' = Var_t ≤ Δ²/4`, so `−Δ²/(8N) ≤ −Ng(1/N) − y_K ≤ 0`; `osc L ≤ (rΔ + Δ²/8)/N`;
    `|d/ds μ_s(A)| ≤ osc L/4`, so `TV ≤ osc L/4`; trace norm ≤ `2TV`.
  - The edge recursion is the divided-difference recursion.
- **Citations, read locally by number.**
  - **DH 1982.** Cor. 3.3 (p. 266) reads "f is a polynomial (of degree ≤ n−l) on each connected
    component of the set of regular values" under §3's hypotheses (M connected, T effective). Here
    l = n = r−1, the torus is the diagonal phases modulo the common phase, and the regular values
    are the open simplex.
  - Thm. 4.1, Eq. (4.6) (p. 267): `∫ e^{i⟨X,J⟩} dm = Σ_j vol(M_j) e^{i⟨X,J(M_j)⟩}/Π_k(⟨X,λ_jk⟩/2π)`,
    with `dm = σ^n/n!` and condition (4.7). The node's per-plane factor `2π/[it(k_i−k_j)]`, the
    total volume `(2π)^n/n!` and the result `n! e^{k_i}/Π(k_i−k_j)` agree with this.
  - DH's Note added in proof (p. 268) does restrict (4.6) to isolated fixed points.
  - DH, p. 267, Remark: extension to `X ∈ t⊗C` (minor 3).
  - **Wootters 2018, Eq. (18):** `n!/(λ_1⋯λ_n) · (Σ x_i/λ_i)^{-(n+1)}` on the simplex. This
    equals the node's `r y_{ρ^{-1}}^{-(r+1)}/det ρ` times `(r−1)!`. ✓
  - **Kurz et al. 2017, §3.4, Eq. (3):** `c_B = 2π^n Σ a_k e^{λ_k}`, and dividing by
    `2π^n/(n−1)!` gives the node's sum. ✓
  - **Gottlieb 2005:** Eq. (14), Prop. 3(i), Prop. 4 and Eqs. (17)–(19), as in minor 5. ✓
- **Brief compared with the node.** Items 1(a), 1(c), 2 and 3 are delivered, and 3 is
  strengthened. Item 1(b) is delivered only circularly (major 1). The honesty requirement is
  missing (major 2).
- I did not read `session/` or `plan/drafts/`.
