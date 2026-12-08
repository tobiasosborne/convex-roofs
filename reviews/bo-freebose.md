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

# Review of bo-freebose — round 2
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: ACCEPT

Every statement in the revised node is true as stated, and each is proved by the proof given.
The circular step is gone. The proof of `Z_1` now runs through squared Gaussian amplitudes, the
uniform simplex and partial fractions, and nothing in it depends on the Duistermaat–Heckman
theorem (DH). The node now leads with the exact finite-`N` fixed-ray sum and gets `Z_1` as its
classical limit, which is what round 1 recommended. The closing remark answers the brief: DH
"names and predicts the shape of the answer"; the proof does not need it. That answer is honest
and, in my judgement, correct. The novelty claims are honest: Carusotto–Castin is credited with
the finite-`N` preparation, I checked it locally by equation number, and the node claims nothing
it does not have. I found no counterexample (see Checked). The fixes listed below are minor and
need no further review.

## Round-1 issues

| Round 1 | Status | Where |
|---|---|---|
| Major 1: DH step circular, not needed | **Fixed.** Statement 1 is proved by ⟨1⟩2 (Gaussians → uniform simplex), ⟨1⟩3 (Laplace transform, partial fractions), ⟨1⟩4 (Riemann sum, termwise limit). DH appears only in the closing remark. There, the volume is identified with `ν` by unitary invariance of the area `2 Im⟨u,v⟩`, without using the hat-box law, so the remark's Archimedes argument is a genuine second proof. | ll. 63–110, 304–320 |
| Major 2: "reason or name" unanswered | **Fixed, wording to sharpen (m1).** "For `Z_1` the DH theorem names and predicts the shape of the answer. The proof here needs only …". The exact finite sum and its termwise limit are stated as the reason. | ll. 295–302 |
| Major 3: symplectic notions undefined | **Fixed, enough for a remark.** Defined on the spot: the moment map (expectations of the diagonal generators, now described correctly, not as "conserved readings"), the oriented area, the volume as the product of the plane areas (DH (3.3)), regular value (the `d` coordinates vary independently to first order), isolated fixed ray, rotation speeds, continuation to complex `t`. Still implicit: why `y_K` generates the rotation through the area form. Acceptable in a remark that no proof uses. | ll. 304–328 |
| Minor 1: QED cites | Fixed | l. 105 |
| Minor 2: `Δ` used twice | Fixed: the simplex is now `S_{r−1}` and the width `Δ_K` | |
| Minor 3: continuation `it → 1` | Fixed: cites DH's Remark after Thm. 4.1 | l. 326 |
| Minor 4: sign convention | Fixed | l. 304 |
| Minor 5: prior work (HCIZ, P-representation) | Fixed: HCIZ via McSwiggen Eq. (2) and §4.2 Thm. 8; Carusotto–Castin found and fetched | ll. 243–270 |
| Minor 6: sketched induction | Fixed: partial fractions; a short slicing argument remains to show `F` is a combination of exponentials | l. 85 |
| Minor 7: check script | Fixed: the vacuous off-diagonal check is replaced by a full complex `2×2`, `N = 2` matrix; `r = 3` bound added; no hand-typed numbers in the node (but see m3) | |
| Minor 8: `fd-fock` edge | Now used, and correctly: Statement 2 ⟨1⟩1 cites `fd-fock` eq. (fdf-moment), `∫P^{⊗m}dν = Π^{(m)}/D_m`, first proof ⟨1⟩2. That is exactly what `fd-fock` states there. The node also re-proves it from the Dirichlet moments. | l. 133 |

## Blockers

None.

## Major issues

None.

## Minor issues and nits

The orchestrator or author should apply m1–m3 without further review. m4–m7 are optional.

1. **(required) Say "not the reason" in those words, and say where localisation does real
   work.** First sentence of the closing remark:
   - Replace it with something like: "DH is not the reason the formula for `Z_1` holds. It names
     the formula and predicts its shape: one term per fixed ray, with the rotation speeds there
     as denominators. The reason is elementary and already exact at every `N`. The uniform law
     on the simplex is a sum of independent exponential variables, so its Laplace transform is
     the product `Π(q−k_i)^{-1}`, and partial fractions give one term per ray. The finite trace
     has the same structure through `Π(1−b_i t)^{-1}`."
   - Add one sentence pointing to the first prior-results remark: averaging over the unitary
     orbit of a density matrix of rank > 1 (HCIZ, McSwiggen §4.2 Thm. 8) is the nearby case
     where localisation does work that this simplex computation does not reduce.
   The content is already in the node; this only makes the answer impossible to misread.
2. **(required) Retitle or reword the QED of statement 1 so the two proofs of the vertex sum
   are visible.** Step ⟨1⟩4 by itself proves the vertex sum for distinct `k_i`: the Riemann sum
   gives `(r−1)!∫e^{k·x}dx`, and the termwise limit gives `(r−1)!Σ e^{k_i}/Π(k_i−k_j)`. So ⟨1⟩3
   is a second, continuous proof of the same identity. Say so in the QED, e.g. "⟨1⟩3 is the
   continuous analogue of ⟨1⟩1; ⟨1⟩4 alone also gives the vertex sum". For the Book version,
   see below.
3. **(required) The Check paragraph points to `scratch/bo-freebose/check.out`.** That directory
   is untracked (CLAUDE.md layout). Point to the script's printed output instead, or write it
   to `runs/bo-freebose/` with its parameters and commit.
4. (nit) **Remark, l. 322–325, "signed speed differences in the denominator".**
   - Under the stated convention `z_j ↦ e^{+itk_j}z_j`, the speed of `z_j/z_i` is `k_j − k_i`.
     The denominator of (bfb-partition) is `Π_{j≠i}(k_i − k_j)`, which differs by `(−1)^{r−1}`.
   - DH absorbs this sign through the factor `i` in (4.3)/(4.6). The weight at the `i`th ray is
     the Hessian coefficient `k_j − k_i` divided by `i`, and the right side carries
     `Π(i⟨X,λ⟩/2π)`. I checked at `r = 2` that `∫e^{ity_K}dm = Σ_i 2π e^{itk_i}/(it(k_i−k_j))`.
   - One clause would make this exact: "up to the factor `i` in DH's weights, which turns
     `k_j − k_i` into `k_i − k_j` after `t = −i`".
5. (nit, rule 7) **Add one explicit sentence on what is new.** By my reading of the sources
   cited:
   - Already known: the finite trace formula (the character formula), the `Z_1` sum (Kurz et
     al.), the finite-`N` preparation (Carusotto–Castin, input rays) and its `N = 1` case
     (Wootters).
   - New here: the normalised output-ray density `μ_{N,B}` (a change of variables) and the
     whole-state bound (bfb-bound).
   The node implies this but never says it.
6. (nit) **Cor. 3.3 hypotheses.** DH §3 assumes `M` connected and `T` effective. Add a phrase
   to the remark: the torus is the diagonal phases modulo the common phase, which acts
   effectively on rays.
7. (nit) **"Is this the natural form?" covers only `Z_1` and DH.** One sentence on statements 2–3
   would complete it. For example: the natural object is `μ_{N,B}` itself, and (bfb-bound) is a
   statement in `ħ_eff = 1/N` with no `λ_min`.

## The two standards

**Elementary.** All three proofs are elementary and self-contained. They use:
- independent exponential variables and a Jacobian;
- partial fractions of a geometric series and of a Laplace transform;
- a Riemann sum;
- the Gaussian change of density under `√B`;
- the Gibbs variational identity;
- a convexity bound on `g''`;
- the covariance bound `|Cov(1_A, L)| ≤ osc L/4`.

Total variation and the complete homogeneous polynomial are defined on the spot. The character
formula, the complex Bingham law and HCIZ are named in passing. The symplectic vocabulary sits
only in the closing remark, and each term is given a plain meaning there (round-1 major 3). One
notion is still implicit: why `y_K` generates the phase rotation through the area form. That is
acceptable because no proof step uses it.

**From the Book.** The statements are now the right ones and form one story:
1. an exact fixed-ray sum at every `N`;
2. an exact condensate preparation at every `N`;
3. a whole-state classical limit with an explicit `1/N` bound.

The shortest proof of statement 1 is ⟨1⟩1 + ⟨1⟩4 alone: partial fractions of
`Π(1−b_i t)^{-1}`, then a Riemann sum and a termwise limit. ⟨1⟩2 is still needed for the
simplex form of `Z_1` and for statement 2. ⟨1⟩3 could move to the closing remark as "the same
computation one level down: `Π(q−k_i)^{-1}` in place of `Π(1−b_i t)^{-1}`". That would make
the parallel the point of the remark rather than a duplicate proof. This is optional.

**DH, reason or name.** The node now says, correctly and honestly, that for `Z_1` DH is a name
and a prediction of the shape, not the reason. The reason is the partial-fraction structure,
which is already exact at finite `N`. m1 asks for this to be said in so many words.

## Checked

- **Author's script.** `bin/light -- .venv/bin/python test/bo-freebose/check_bo-freebose.py`
  passes in 6 s. Output in `scratch/review-bo-freebose-r2/author-check.out`. Among others:
  - qutrit `Z = 1.086161270` against MC `1.087697748` (z = +1.67, seed 18473);
  - the exact finite-trace identity at `N = 1, 2, 5, 20`;
  - `trace/D_N → Z` with gap `6.5e−5` at `N = 4096`;
  - the complex rotated-qubit `N = 2` matrix to `7e−16`;
  - every row of the trace-norm ≤ 2TV ≤ bound tables (qubit `N = 2…64`, qutrit `N = 2, 8, 16`).
- **My script.** `bin/light -- .venv/bin/python scratch/review-bo-freebose-r2/stress.py`, 26 s,
  output in `scratch/review-bo-freebose-r2/stress.out`.
  1. (bfb-trace) holds exactly (Fractions) against the occupation sum for `r = 2…5`,
     `N = 0, 1, 3, 7`, random rational spectra.
  2. Statement 2 holds exactly (sympy) at `r = 2`, `B = diag(7/2, 1/5)` and `diag(1/9, 4/3)`,
     `N = 1…4`, every diagonal entry.
  3. Statement 2, `r = 3`, random complex non-diagonal `B`, sampling `P ~ ν` weighted by the
     claimed density against `B^{⊗N}Π_sym/h_N` (4·10⁵ draws, seed 20261208):
     - `N = 1`: mass 1.0015, max entry error 8.1e−4 (entries up to 0.43);
     - `N = 2`, full `9×9` matrix: mass 1.0023, max entry error 8.1e−4.
     Both are consistent with Monte Carlo noise.
  4. Bound (bfb-bound), with an exact limit state: diagonal entries of `Γ_N[π_K]` from
     `N!(r−1)! exp[k_i repeated α_i+1 times]/Z_1` (derivatives of the divided difference,
     series evaluation). Spectra:
     - `(±3)`, `(±12)`;
     - `(1, −0.4, −0.6)`, `(6, 0, −6)`, `(5, 5, −5)` (repeated);
     - `(2, 1, −0.5, −2.5)`, `(8, −8, 0, 0)`, `(0.3, 0.1, −0.1, −0.3)`.
     `N` runs up to 34 for `r ≤ 3` and up to 12 for `r = 4`. The trace norm is always below the
     bound; the worst ratio is 0.353.
  5. Repeated eigenvalues, `r = 4`, `k = (1, 1, −0.5, −0.5)`: `h_N(e^{K/N})/D_N` =
     1.38797, 1.36525, 1.36023 at `N = 10, 40, 120`. These tend to
     `Z_1 = 6·exp[k] = 1.357718`, and Gaussian MC gives `1.357692 ± 7e−4`. The gap decays like
     `1/N`.
- **By hand, every step.**
  - **Statement 1.**
    - Partial-fraction coefficient `b_i^{r−1}/Π(b_i−b_j)`.
    - Jacobian `s^{r−1}`.
    - Laplace transform `Π(q−k_i)^{-1}` and its partial fractions.
    - Slicing `∫_0^s e^{a(s−u)+bu}du = (e^{bs}−e^{as})/(b−a)`.
    - Riemann sum on the grid of mesh `1/N` with `D_N` points.
    - `D_N/N^{r−1} → 1/(r−1)!`.
    - Termwise limit `N(e^{k_i/N} − e^{k_j/N}) → k_i − k_j`, giving `(r−1)!e^{k_i}/Π(k_i−k_j)`.
    - `r = 1` and the qubit opening example `sinh t/t`.
  - **Statement 2.**
    - Diagonal `1/D_N` from `E s^N = N!D_N`.
    - Conjugation by `(√B)^{⊗N}`.
    - `y_B(Q)y_{B^{-1}}(P) = 1`.
    - The density `(det B)^{-1}e^{s(1−y)}` relative to the standard Gaussian, integrated against
      `s^{r−1}e^{-s}/(r−1)!` to give `y^{-r}/det B`.
    - The constant `D_N/(det B·h_N)`.
    - At `N = 1`: weight `r y_ρ(Q)` at `F_ρ(Q)`, density `r y_{ρ^{-1}}^{-(r+1)}/det ρ`; times
      `(r−1)!` this is Wootters Eq. (18).
  - **Statement 3.**
    - `D(μ‖ν) − D(π_K‖ν) = D(μ‖π_K)`.
    - `L = −(N+r)g(1/N) − y_K` with `g(t) = ln E e^{−tX}`, `g'' = Var ≤ Δ²/4`, so
      `−Δ²/(8N) ≤ −Ng(1/N) − y_K ≤ 0`, and `−rg(1/N) ∈ [ra/N, rb/N]`; hence
      `osc L ≤ (rΔ+Δ²/8)/N`.
    - `|∂_s μ_s(A)| ≤ √(1/4 · (osc L)²/4)`, so `TV ≤ osc L/4` and `2TV ≤ (rΔ+Δ²/8)/(2N)`.
    - Lift is a contraction: `‖Γ_N[μ]−Γ_N[π]‖_1 ≤ 2TV`.
  - **Remark (area form).** With `z_j = √x_j e^{iθ_j}`, `2 Im⟨u,v⟩ = Σ_j dx_j∧dθ_j`, which is
    `Σ_{j<r} dx_j∧dφ_j` because `Σdx_j = 0`. It vanishes on a common phase change for tangent
    variations, as claimed.
- **Citations, read locally by number.**
  - **Carusotto–Castin 2001** (`refs/carusotto-2001-thermal-bose-cond-mat-0108042/paper.txt`).
    - Eq. (5) is the identity as `∫Dφ|N:φ⟩⟨N:φ|`. Eq. (24) is the importance-sampled
      representation `∫P[φ]Dφ |N:φ⟩⟨N:φ|/P[φ]`.
    - The text before (25) says that for the ideal gas there is no noise and `φ₁ = φ₂`.
    - Eq. (25): `φ_k(τ) = φ_k(0)e^{−τE_k/2}`, i.e. `√B` with `B = e^{−βh₀}` at `τ = β`.
    - Eq. (26): `P[φ(0)] = ‖φ(β)‖^{2N} = (Σ|φ_k(0)|²e^{−βE_k})^N = y_B^N`.
    - Together these are exactly the node's ⟨1⟩2 identity in input-ray coordinates, as the
      node says. The node's attribution is accurate and its novelty claim is honest: it claims
      only the output-ray form and the whole-state bound as its own.
  - **DH 1982.** (3.3) `dm = σ^n/n!` (p. 265); Cor. 3.3, degree `≤ n − l` on components of
    regular values (p. 266, hypotheses of §3: connected, effective); (4.1)–(4.3) weights from
    the Hessian of `J`; Thm. 4.1, (4.6)–(4.7) (p. 267); the Remark after it on extension to
    `t ⊗ C`; Note added in proof on isolated fixed points (p. 268). All as the node uses them.
  - **`fd-fock` eq. (fdf-moment):** as used.
  - **Gottlieb, Wootters, Kurz, McSwiggen:** I checked these in round 1, and the revised wording
    still matches.
- **Comparison with the brief.** Items 1(a), 1(c), 2 and 3 are delivered, and 3 is
  strengthened. 1(b) is answered honestly: DH is the general theorem, and here it is a name and
  a prediction. Gottlieb's part is stated exactly.
- I did not read `session/` or `plan/drafts/`.
