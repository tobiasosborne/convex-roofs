# What the symplectic view gives for roofs — explorer opus-a (wave 3)

Tags as in `plan/drafts/BRIEF.md`: **[PROVED]** argument written here; **[NUMERICS]** with sizes,
seeds and script; **[CITED]** read locally, by theorem number; **[GUESS]** expectation. Notation is
`dictionary.tex` (v3); new symbols are proposed at the end. Scripts are in
`scratch/symplectic-2-opus-a/`, run as
`bin/light -- /home/tobias/Projects/convex-roofs/.venv/bin/python scratch/symplectic-2-opus-a/<script>.py`.

## Unfinished (stopped by the orchestrator, 2026-12-08)

- **Qutrit (two-mode) test of (G2), §3.1: not run to completion.** The first run had a sign error in
  reading the witness off the LP dual (imaginary off-diagonal parts), fixed in
  `scratch/symplectic-2-opus-a/gap_qutrit.py` line 187 but not rerun. No qutrit number exists. (G2)
  rests on the five one-mode qubit cases only.
- **Fermion roof bounds, §6.2: partly run.** `slater_lieb.py` had the same sign error (line 90, fixed,
  not rerun). Its **upper** bounds on the roof are valid (LP over explicit projectors), but its lower
  bounds are not. The identity F1.2 was verified in three cases `d=4, k=2` (see §6.2). The cases
  `d=6, k=3` and the attractive counterexample were not reached numerically (the counterexample is
  proved analytically).
- Not done: a node-ready write-up of the "≤" half of (G2); reading Lieb 1981 / Bach 1992 (arXiv
  unreachable from here); a check of (G2) against `t(K_2)` of `bo-twobody`.

## 0. The answer in five lines

1. **The one place where the phase-space structure does work for roofs is the first quantum
   correction.** Bosons at fixed one-body density can lower the energy below the roof by
   *squeezing* their fluctuations into the shape of the well at each contact. The gain at order
   `1/N` is the average, over the optimal ensemble, of the **Williamson defect**
   `D = ½(Tr A − Σ_j ω_j)` of the Hessian at the contact: the round (metric) trace minus the
   symplectic trace (the sum of the small-oscillation frequencies). `[GUESS]`, with a proof sketch
   that leans on Nam–Seiringer Thm. 4 and `[NUMERICS]` on five qubit costs and a qutrit (§3).
2. **The Duistermaat–Heckman theorem does no work for roofs.** Its exactness statement is
   *Bogoliubov is exact* (§2), which holds at every finite `N` for free bosons and for Slater
   determinants and is a partial-fraction (respectively bialternant) identity. Exactness is a
   property of the *law* of the cost under the uniform measure only; costs with the same law have
   different roofs (§2.4, a twisted height function). Verdict everywhere: *names a result provable
   more simply*.
3. **Other families of pure states work, with the same proofs where convexity is all that is
   used.** For Slater determinants the advisor's lead gives a clean theorem: *Lieb's variational
   principle in roof form*, `Roof(γ) ≤ E_HF(γ)` for repulsive pair interactions, with an exact
   identity for the gap through the occupation measurement of one Slater determinant (§6). `[PROVED]`.
4. Local unitaries (HCIZ) compute the smoothed formation roof exactly only where the formation roof
   is zero (§5). Polynomial costs at positive temperature give explicit high-temperature
   coefficients and a maximum-entropy upper bound, but no cooling algorithm (§4). The warm-up as
   geometry without reweighting gives nothing for roofs (§7).

## 1. The story in one page

A pure state of `V = C^r` is a point of a *phase space*: for a qubit, the Bloch sphere with its
area. "Phase space" means three things, each elementary.

- **Area.** Two small changes `u, v` of a unit vector `z`, both orthogonal to `z`, span an oriented
  area `2 Im⟨u, v⟩`. For a qubit this is the ordinary area on the Bloch sphere (`bo-freebose`,
  remark "Is this the natural form?"). The uniform law `ν` is the normalised volume built from it.
- **Dynamics.** A real function `g` of pure states generates a motion of rays: in the chart
  `z ∝ z_* + w` (`w ⊥ z_*`, the dictionary's chart for the Hessian at a contact), Hamilton's
  equation is `i dw/dt = ∂g/∂w̄`. For `g = y_K = Tr(KP)` this is the unitary motion
  `z(t) = e^{−itK} z`; the expectation `y_K` is the quantity the motion conserves. Recording the
  conserved quantities of *all* unitaries at once gives the matrix `P` itself (the literature's
  *moment map*). So the roof constraint `∫P dμ = ρ` **fixes the total of every conserved quantity**
  of a classical ensemble of rays, and the witness `W` is the conjugate "angular velocity".
- **Small oscillations.** Near a minimum `z_*` of `g`,
  `g = g(z_*) + w†Aw + Re(wᵀBw) + O(|w|³)` with `A` Hermitian and `B` complex symmetric
  (`A, B` are the parts of the Hessian `G` that commute and anticommute with multiplication by `i`).
  The linearised motion oscillates with frequencies `ω_j > 0`, the positive eigenvalues of
  `[[A, B̄], [−B, −Ā]]` (**Williamson's** frequencies). `Σ_j ω_j ≤ Tr A`, with equality exactly when
  `B = 0`, i.e. when the well is round in the complex sense.

What a roof sees is only the first two items: the cost and the linear constraint. Exactness of
stationary phase (Duistermaat–Heckman) uses area and dynamics of *linear* costs; I show it sees
only the law of the cost under `ν`, which roofs do not (§2). The third item is new to the project:
**it measures how much more than the roof a quantum system of `N` bosons can gain**, at order
`1/N`, by shaping its quantum fluctuations (§3). That is the honest content of `ħ_eff = 1/N`
(`bo-hbar`) for roofs: the classical problem is the roof; the first quantum correction is a
symplectic invariant of the contacts, averaged with the weights of the optimal ensemble.

## 2. Lead 1: "Bogoliubov is exact", and its converse

### 2.1 Free bosons at finite N [PROVED]

**Statement B1.** Let `B > 0` on `V` with distinct eigenvalues `b_1, …, b_r`. For every `N ≥ 0`,
```
Tr_{Sym^N V} B^{⊗N}  =  Σ_i  b_i^N · Π_{j≠i} (1 − b_j/b_i)^{−1}.                    (B1)
```
The `i`-th term is the partition function of the *Bogoliubov Hamiltonian around the condensate in
`e_i`*: with `n_j` bosons in `e_j` (`j ≠ i`) and the rest in `e_i`, `dΓ(−ln B)` equals
`N(−ln b_i) + Σ_{j≠i}(ln b_i − ln b_j) n_j` **exactly** (a one-body operator has no
interaction to drop), and the only approximation Bogoliubov makes is to let each `n_j` range over
all of `0, 1, 2, …` instead of `Σ_j n_j ≤ N`. The term is that geometric series, read as the
rational function when it diverges (`b_j > b_i`: a condensate that is not a minimum).

*Proof.* `b_i^N Π_{j≠i} b_i/(b_i−b_j) = b_i^{N+r−1}/Π_{j≠i}(b_i−b_j)`, and the sum of these is
`h_N(B)` by `bo-freebose` Statement 1, eq. (bfb-trace). The exact rewriting of `dΓ` uses
`n_i = N − Σ_{j≠i} n_j`. ∎

So the overcounting of each Bogoliubov sum (configurations with more than `N` excitations) cancels
exactly across the `r` condensates. **This is the finite-`N` form of "stationary phase is exact".**
Dividing by `D_N` and letting `B = e^{K/N}` gives each term
`→ (r−1)! e^{k_i}/Π_{j≠i}(k_i−k_j)` (bo-freebose step ⟨1⟩4): the Gaussian (one-loop) integral of
`e^{y_K}` around the fixed ray `e_i`, whose Hessian in the chart is `A = diag(k_j − k_i)_{j≠i}`,
`B = 0`. `[NUMERICS]` `bogoliubov_sum.py` (1): `r = 4`, seed 20261208, `N ∈ {1,2,5,10,20}`,
relative error `≤ 3·10⁻¹⁵`.

### 2.2 Slater determinants at finite N [PROVED, modulo one standard fact]

For `k` fermions in `d` modes, the pure states are the Slater determinants, i.e. the rank-`k`
projectors `P` (the Grassmannian). Their `N`-th level space is
`V_N = span{(u_1∧⋯∧u_k)^{⊗N}} ⊂ Sym^N(Λ^k C^d)` (the analogue of `Sym^N V = span{z^{⊗N}}`).

**Statement B2.** For `B > 0` on `C^d` with distinct eigenvalues,
```
Tr_{V_N} (Λ^k B)^{⊗N} = Σ_{|S|=k}  b_S^N · Π_{i∈S, j∉S} (1 − b_j/b_i)^{−1},   b_S = Π_{i∈S} b_i.   (B2)
```
Again one term per fixed coherent state (the Slater determinants of eigenvectors), each the
unconstrained Bogoliubov sum around it.

*Proof.* The standard fact (Borel–Weil, not proved here): `V_N` is the irreducible representation of
the unitary group with highest weight `(N,…,N,0,…,0)` (`k` entries `N`), whose trace is the Schur
polynomial `s_{(N^k)}(b) = det[b_i^{λ_j+d−j}]/Δ(b)`. Expand the numerator determinant along its
first `k` columns (Laplace): the term for the row set `S` is
`± Π_{i∈S} b_i^{N+d−k} Δ(b_S)Δ(b_{S^c})`, and `Δ(b) = ± Δ(b_S)Δ(b_{S^c})Π_{i∈S,j∉S}(b_i−b_j)`;
the signs agree, giving `Π_{i∈S} b_i^{N+d−k}/Π_{i∈S,j∉S}(b_i−b_j)`, which is the term in (B2). ∎
`[NUMERICS]` `bogoliubov_sum.py` (2): (B2) against Jacobi–Trudi `det[h_{λ_i−i+j}]` for
`(k,d) = (2,4),(2,5),(3,6)`, `N ∈ {1,2,4,8}`, relative error `≤ 7·10⁻¹²`; and, independently of
Borel–Weil, for `k=2, d=4, N = 1,2,3` the span of 400 random `(u_1∧u_2)^{⊗N}` has dimension
`6, 20, 50` (Weyl: `(N+1)(N+2)²(N+3)/12`) and the trace of `(Λ²B)^{⊗N}` on it equals (B2) to 12
digits.

### 2.3 The classical limit for Slater determinants [NUMERICS]

**Statement B3.** With `ν_k` the uniform law on rank-`k` projectors and `W` Hermitian with distinct
eigenvalues `w_i`,
```
Z_k(W) := ∫ e^{Tr(WP)} dν_k(P) = c_{k,d} Σ_{|S|=k} e^{w_S} / Π_{i∈S,j∉S}(w_i − w_j),   c_{k,d} = Π_{i≤k<j≤d}(j − i).
```
`c_{1,d} = (d−1)!` recovers `Z_1`. The constant is the termwise limit of (B2) divided by
`dim V_N ~ N^{k(d−k)}/c_{k,d}` (Weyl's dimension formula). That the normalised trace tends to the
integral needs a Berezin–Lieb argument for `V_N`, not written here `[GUESS]`.
`[NUMERICS]` `bogoliubov_sum.py` (3): 400 000 Haar subspaces, `(k,d) = (1,3),(2,4),(2,5),(3,6)`;
discrepancies 1.0, 1.9, 0.6, 0.5 standard errors. This is the confluent case of the
Harish-Chandra–Itzykson–Zuber integral, `Z_k(W) = ∫ e^{Tr(W U Π_k U†)} dU`.

*Is it beyond partial fractions?* Not really. `Z_k(W) = E exp(Σ_i w_i G_ii)` where
`G = UΠ_kU†`, and the law of the diagonal `G_ii` is the weight law of `sy-count` for the spectrum
`(1^k,0^{d−k})`, obtained there by interlacing (Gelfand–Tsetlin) with no use of the theorem. Its
Laplace transform is the same iterated integral of exponentials over intervals that
`bo-freebose` evaluates for `k = 1`. `[GUESS]`: written out, this reproduces B3 and HCIZ itself.

### 2.4 The converse is false, and why that matters for roofs [PROVED]

The advisor asked whether exactness holds *only* for one-body Hamiltonians. In the classical form,
no, and the reason is instructive.

**Statement B4.** For a continuous cost `f`, the function `t ↦ ∫ e^{tf} dν` depends only on the law
of `f(P)` when `P ∼ ν`. If `φ` is a smooth bijection of the rays that preserves `ν`, then `f∘φ`
has the same partition function, the same critical values, and at corresponding critical points
the same Hessian determinant relative to `ν`; so the one-loop sum over critical points is exact for
`y_K∘φ` whenever it is for `y_K`. But `Roof_{f∘φ}` is affine only if `f∘φ` is affine on rays.

*Proof.* The first claim is the definition of the law. At a critical point `p` of `f∘φ`,
`Hess(f∘φ)(p) = dφ_pᵀ Hess f(φ(p)) dφ_p` and `|det dφ_p| = 1` in volume-normalised coordinates
because `φ` preserves `ν`. The roof equals the cost on rays (`rf-duality` Statement 1), so an affine
roof forces an affine cost. ∎

**Example (qubit).** Twist the Bloch sphere about the `x`-axis by the angle `c n_x`. This preserves
area (it is the flow generated by a function of `n_x`). The twisted height
`f_c(n) = n_y sin(c n_x) + n_z cos(c n_x)` has: law uniform on `[−1,1]`; partition function exactly
`sinh t/t`; two critical points (the poles) with the Hessian determinant of `n_z`.
`[NUMERICS]` `twist.py`, `c = 1.5`, seed 20261208: KS test against uniform, 400 000 samples,
`p = 0.52`; quadrature of `∫e^{t f_c}dν` equals `sinh t/t` to 12 digits at `t = 0.5, 2, 5`;
grid LP (20 000 Fibonacci points) gives `Roof_{f_c}(I/2) ≤ −0.629`, whereas `Roof_{n_z}(I/2) = 0`.

So **exact stationary phase is invisible to roofs**: it is a statement about volumes, and the roof is
not a function of volumes. Note one more thing about the example: at the poles the Hessian of `f_c`
has the *same Williamson frequency* as that of `n_z` (`ω = 2`; frequencies are preserved by
area-preserving maps) but not the same round part (`A = 4.25` versus `2`), so its defect is
`D = 1.125` versus `0`. The quantity of §3 sees the difference; Duistermaat–Heckman does not.

**Verdict on lead 1:** *names a result provable more simply.* At finite `N` the exactness is (B1),
a partial-fraction identity, and (B2), one Laplace expansion of a determinant. The theorem names
both and predicts the shape. A converse "only one-body costs are exact" is false (B4); the true
converse is that exactness is a property of the law of the cost.

## 3. The statement that needs the phase space: the 1/N gap is a Williamson defect

This is my addition. It ties lead 1 (Bogoliubov) to the roof, and it is where the phase-space
structure enters a roof statement in a way nothing simpler replaces: the constant depends on the
symplectic frequencies and on the round part of the Hessian. Neither alone determines it.

**Setting.** `f` polynomial of degree `k`, `H_N` its intensive Hamiltonian (`s_N(H_N) = f`), `ρ`
full rank on `V`, `W` an optimal witness at `ρ`, `e = e(W)`, contacts `C(W)`. For each contact `c`,
take `A_c, B_c` from the dictionary's Hessian `G` at `c`:
`A_{jk} = ¼(G_{x_jx_k} + G_{y_jy_k} + i(G_{y_jx_k} − G_{x_jy_k}))`,
`B_{jk} = ¼(G_{x_jx_k} − G_{y_jy_k} − i(G_{x_jy_k} + G_{y_jx_k}))`, so that
`g_W = e + w†A_c w + Re(wᵀB_c w) + O(|w|³)`. Let `ω_j(c)` be the positive eigenvalues of
`[[A_c, B̄_c], [−B_c, −Ā_c]]` and
```
D(c) = ½ (Tr A_c − Σ_j ω_j(c))       (Williamson defect),
D*(ρ) = max { Σ_c p_c D(c) : p ≥ 0 on C(W), Σ_c p_c P_c = ρ }   (best optimal ensemble).
```

**Statement G1 [PROVED, given the standard Bogoliubov diagonalisation].** `D(c) ≥ 0`, with equality
iff `B_c = 0`. For one mode, `D = ½(A − √(A² − |B|²))`.
*Proof.* The quadratic Hamiltonian `ℍ_c = Σ A_{jk} b_j†b_k + ½Σ(B_{jk} b_j†b_k† + h.c.)` has
vacuum expectation `0` and ground energy `½(Σω_j − Tr A)` (standard; for one mode it is the
elementary formula for `A b†b + ½(B b†² + B̄ b²)`). The variational principle gives `D ≥ 0`. If
`B ≠ 0`, `ℍ_c|0⟩` has the nonzero two-particle part `½ΣB_{jk}b_j†b_k†|0⟩`, so the vacuum is not an
eigenvector and the inequality is strict. ∎ For `G > 0` the existence of the `ω_j` is Williamson's
normal form; the frequencies are those of the small oscillations `i ẇ = A w + B̄ w̄` around `c`.

**Statement G2 [GUESS], with proof sketch and numerics.** Suppose `C(W)` is finite, every contact
is nondegenerate (`G > 0`), and the optimal ensemble is *stable*: moving its atoms and weights
covers a neighbourhood of `ρ` to first order. Then
```
L_N^pol(f; ρ) = Roof_f(ρ) − D*(ρ)/N + o(1/N).                                            (G2)
```
*Meaning.* Each condensate in a mixture of condensates is a round Gaussian blob of width
`N^{−1/2}`; its energy is exactly the cost (the symbol). A general `N`-boson state can deform the
blob at each contact into the Bogoliubov ground state of the well (a *squeezed* condensate), which
lowers the energy by `D(c)/N` and changes the one-body density only at order `1/N`. The bosons
choose the optimal ensemble that gains most.

*Sketch of "≤".* Take squeezed condensates `Γ_c` at the contacts. By parity (the squeezed vacuum has
vanishing odd moments) the `N^{−1/2}` and `N^{−3/2}` terms of the expansion of
`H_N − dΓ(W)/N` around `c` average to zero, so `Tr((H_N − dΓ(W)/N)Γ_c) = e − D(c)/N + O(N^{−2})`.
Their marginals are `P_c + O(1/N)`. By stability, move atoms and weights by `O(1/N)` to make the
marginal of `Σ p'_c Γ_{c'}` exactly `ρ`; since `c` minimises `g_W`, `g_W(c') = e + O(N^{−2})`. Then
`Tr(H_NΓ) = Tr(Wρ) + Σ p'_c[e − D(c)/N] + O(N^{−2}) = Roof − D*/N + O(N^{−2})` with `p` the
maximising ensemble. (Truncating the squeezed state to `≤ N` excitations costs an exponentially small
amount.)
*Sketch of "≥".* `bo-lift`, eq. (bo-lift-field): `L_N = max_{W'} {Tr(W'ρ) + λ_low(H_N − dΓ(W')/N)}`.
For quadratic `f`, `N(H_N − dΓ(W')/N)` is a mean-field Hamiltonian with interaction strength
`1/(N−1)`; when its Hartree functional `g_{W'}` has finitely many nondegenerate minimisers,
Nam–Seiringer Thm. 4 `[CITED, refs/nam-2014-collective-excitations-1402.1153, Thm. 4, eqs. (10),
(12)–(13)]` gives `λ_low → N·min g_{W'} + min_c(−D_{W'}(c))`. Their theorem is stated for
multiplication-operator interactions `w(x−y)`, not for a general Hermitian `K_2` on `Sym²V`, and for
fixed `W'`; I need it uniformly for `W' = W + δ/N`. With that, put `W' = W + δ/N`:
`L_N ≥ Roof + (1/N) max_δ min_c[Tr(δρ) − y_δ(c) − D(c)] − o(1/N)`, and linear-programming duality
turns the max–min into `−D*`. `[GUESS]` that both gaps close.

`[NUMERICS]` `L_N` by its dual SDP (cvxpy 1.9.4, Clarabel, tolerances `10⁻¹¹`), the roof by LP
on a grid followed by Newton on the contact equations (residual `< 10⁻¹⁰`, global minimality checked
on a `801×1601` angle grid). The table shows `N(Roof − L_N)` and the Richardson value
`2g(N) − g(N/2)`:

| case | prediction `D*` | `N=64` | `N=128` | Richardson at 128 |
|---|---|---|---|---|
| quadratic 1 (`gap_qubit.py`, seed 20261208) | 0.119596 | 0.123706 | 0.121613 | 0.119521 |
| quadratic 2 | 0.161378 | 0.167464 | 0.164354 | 0.161243 |
| quadratic 3 | 0.145926 | 0.151105 | 0.148465 | 0.145824 |
| cubic 1 (`gap_qubit_cubic.py`, seed 7) `D = 0.053, 0.478`, `p = 0.523, 0.477` | 0.255838 | 0.262186 | 0.258937 | 0.255687 |
| cubic 2, `D = 0.738, 0.317`, `p = 0.602, 0.398` | 0.570568 | 0.600381 | 0.585782 | 0.571182 |

In the cubic cases the two contacts have different defects; the unweighted means (0.2655, 0.5276)
are excluded, so the weights of the optimal ensemble matter as predicted. The cubic script builds
`H_N = Π_sym(K_3 ⊗ I)Π_sym` in the Dicke basis, independently of the collective-spin formula of the
quadratic script; symbol error `1.7·10⁻¹⁶`. (For the quadratic qubit costs the two contacts
happened to have equal defects; I have no explanation.) Two-mode test (qutrit): see §3.1.

**Consistency with accepted nodes.**
- `bo-lift`: for affine `f`, `L_N = Roof` exactly. Here `B = 0` at every contact, so `D* = 0`. ✓
- `bo-gap`: `f = y_Z²`, `ρ = I/2`; the contacts form the equator (degenerate: one zero mode). In the
  chart at an equator point, `g = 4(Re w)² = 2|w|² + 2Re(w²)`: `A = 2, |B| = 2, ω = 0`, `D = 1`;
  (G2) would give `Roof − L_N ≈ 1/N`; the exact values are `1/(N−1)` (even `N`), `1/N` (odd). ✓ The
  minimiser `|m,m⟩` is the maximally squeezed state at the equator.
- `bo-twobody`: `0 ≤ Roof − L_N ≤ t(K_2)/(N−1)`. (G2) predicts the constant; it must be
  `≤ t(K_2)`. Not checked.

**What needs the phase space.** `D` is the round trace `Tr A` (from the metric, i.e. from
multiplication by `i`) minus the sum of symplectic frequencies. The twisted height of §2.4 shows
the two parts are independent: an area-preserving change keeps `ω` and the Duistermaat–Heckman data
and changes `A`. Neither the volume (Duistermaat–Heckman), nor the Riemannian Hessian alone,
determines `D`.

**The two-qubit formation family** (illustration, not a level theorem: `S` is not polynomial and
the Schur operator `M_N` has a different `log N` correction, `bo-doublet`). At the two contacts of
`ρ_s` on the logical qubit (`formation_defect.py`), my `ω` equals `ω(s)` of `bo-omega`
(ratio `1.000000` at `s = 0.3, 0.6`; `1.000004` at `0.9`), which fixes the normalisation, and
`|B| = 1.44270 = log₂ e` at all three `s` (`[NUMERICS]`, unexplained). The defects are
`D(0.3) = 0.1270`, `D(0.6) = 0.2270`, `D(0.9) = 0.4249` bits: the squeezing gain available at the
formation contacts, which any level problem whose condensate expectation is exactly `S` would show at
order `1/N` `[GUESS]`.

### 3.1 Two modes (qutrit)

Not completed (see "Unfinished"). The script `gap_qutrit.py` (two modes: `ω_j` from the `4×4` Bogoliubov matrix, `H_N` in the occupation basis, `N = 6, 12, 24`) is written and its witness-sign bug is fixed, but it has not been run.

## 4. Lead 2: polynomial costs at positive temperature

**Statement P1 [PROVED].** For a polynomial `p` in the entries of `P`,
`∫ p(P) e^{y_W} dν = p(∂_W) Z_1(W)`, where `∂_W` acts on `Z_1` as `∂/∂W_{ji}` for the entry `P_{ij}`
(differentiate under the integral: `∂_{W_{ji}} e^{Tr(WP)} = P_{ij} e^{Tr(WP)}`). With `Z_1` the
vertex sum of `bo-freebose`, every moment of every Gibbs law `π_W` is an explicit divided difference.

**Statement P2 [PROVED].** Let `π_ρ = π_{W_0}` be the largest-entropy law with mean `ρ`
(`bo-freebose` Statement 3, step ⟨1⟩1). For a continuous cost and `τ > 0`,
```
τ D(π_ρ‖ν) + ∫ f dπ_ρ − ‖f − ∫f dπ_ρ‖²_∞/(2τ)  ≤  Roof_τ(ρ)  ≤  τ D(π_ρ‖ν) + ∫ f dπ_ρ .
```
*Proof.* Upper: `π_ρ` is feasible. Lower: for feasible `μ`,
`D(μ‖ν) = D(π_ρ‖ν) + D(μ‖π_ρ)` (`bo-freebose` step ⟨1⟩1), and with `f̃ = f − ∫ f dπ_ρ`,
`∫ f̃ d(μ − π_ρ) ≥ −2‖f̃‖_∞ TV(μ,π_ρ) ≥ −‖f̃‖_∞ √(2D(μ‖π_ρ))` (Pinsker, nats). Minimise
`−a√(2x) + τx` over `x ≥ 0`: the minimum is `−a²/(2τ)`. ∎
Consequences: **the maximum-entropy bound** `Roof_f(ρ) ≤ ∫ f dπ_ρ`, a second canonical upper bound
next to the Scrooge bound of `sy-count`, explicit for polynomial `f` by P1; and the
high-temperature limit `Roof_τ − τD(π_ρ‖ν) → ∫ f dπ_ρ`.

*Cooling with an exact series* fails in practice: `Z_f(W) = Σ_n (−β)^n/n! ∫ f^n e^{y_W} dν` converges
for every `β` (`|∫f^n e^{y_W}| ≤ ‖f‖^n_∞ Z_1`), but at large `β` it needs about `eβ‖f‖_∞` terms, of
degree up to `k eβ‖f‖_∞` in `∂_W`, with cancellation between terms of size `e^{β‖f‖}`. For one
square (the variance) the Gaussian identity of survey 2 (`report.tex` §"Duistermaat–Heckman
integration for a quadratic cost", unreviewed) is the better route. **Verdict:** *names a result
provable more simply* — the formulas come from differentiating `Z_1`, whose closed form is §2.1.

## 5. Lead 3: local unitaries and HCIZ

**Statement L1 [PROVED]. Local witnesses certify nothing.** For `W = W_A ⊗ I + I ⊗ W_B` and
`f(P) = S(Tr_B P)`, the dual value `Tr(Wρ) + e(W) ≤ 0` for every `ρ`.
*Proof.* With top eigenvectors `a, b` of `W_A, W_B`, the product ray `a⊗b` has `f = 0` and
`y_W = α_max + β_max ≥ y_W(P)` for all `P` (since `y_W(P) = Tr(W_Aσ_A) + Tr(W_Bσ_B)`). So
`e(W) = −α_max − β_max`, and `Tr(W_Aρ_A) ≤ α_max`, `Tr(W_Bρ_B) ≤ β_max`. ∎ So every optimal witness of
an entangled state is non-local: the cost is built from the local group, the certificate is not.

**Statement L2 [PROVED from cited inputs; NUMERICS].** For `V = C^d ⊗ C^d` and a local field with
eigenvalues `a, b`,
```
∫ e^{Tr(W_Aσ_A) + Tr(W_Bσ_B) − β S(σ_A)} dν
   = C_d /(Δ(a)Δ(b)) ∫_{simplex} e^{−βH(s)} det[e^{a_i s_j}] det[e^{b_i s_j}] ds,
C_d = (d²−1)! (Π_{j<d} j!)² / Π_{j=1}^d j!(j−1)!.
```
The squared Vandermonde `Δ(s)²` of the Schmidt law cancels against the two HCIZ denominators:
uniform rays give Schmidt weights with density `∝ Δ(s)²` and independent Haar unitaries on each
side, and each side's orbit average is HCIZ `[CITED, McSwiggen 2017, Eqs. (1)–(2)]`. The Schmidt
density is quoted from the plan (Christandl et al. 2014, Cor. 5.16), not re-read here.
`[NUMERICS]` `hciz_local.py`: `d = 2, 3`, `β ∈ {0, 2, 6}`, 10⁶ Gaussian samples, seed 20261208:
all six within 1.7 standard errors.

**Statement L3 [PROVED]. It only reaches separable states.** The Gibbs law with a local field is
invariant under the diagonal unitaries of the eigenbases of `W_A` and `W_B` (`y_W`, `S` and `ν` are),
so its mean commutes with them and is diagonal in a product basis, hence separable: `E_F = 0` there.
So HCIZ computes the smoothed formation roof `Roof_τ` exactly on a family of states (dimension
`2d − 2` up to local unitaries) on which the formation roof itself is zero. It would give the
`τ ln(1/τ)` asymptotics of `an-smoothed-ef` on that whole family, not only at `I/(ab)` `[GUESS]`.
**Verdict:** the theorem (through HCIZ) *does real computational work for the smoothed problem, but
only where the roof is zero*; for the formation roof itself, *no use found*. HCIZ itself has an
interlacing proof (§2.3), so even there it *names*.

## 6. Lead 4: other families of pure states

### 6.1 What carries over [PROVED in outline]

Replace "rays" by a closed set `X` of matrices that one group moves around, and the average by
`∫ x dμ(x)`. Two cases.
- **(a) An orbit.** `X` = Hermitian matrices with a fixed spectrum, e.g. rank-`k` projectors
  (Slater determinants). The average ranges over `conv X`. For projectors of rank `k` this is
  `{0 ≤ γ ≤ I, Tr γ = k}`: every eigenvalue list in `[0,1]` with sum `k` is a mixture of 0/1 lists
  with `k` ones (this is `sy-count` Statement 1 with `p ≺ s` read for 0/1 vectors), and eigenvectors
  then give projectors.
- **(b) A subset.** `X` = product rays of `A ⊗ B`, constraint `∫ P dμ = ρ`. The averages are the
  separable states.

`rf-duality` Statement 1 uses only compactness, finite dimension and, for the non-vertical support,
a *relative-interior* argument. In case (a) the interior condition reads "every occupation in
`(0,1)`": if `Tr(A(P − γ)) ≥ 0` for all rank-`k` `P`, then `Tr(Aγ) ≤` (sum of the `k` least
eigenvalues of `A`), which forces `A` scalar when all occupations are in `(0,1)` (Ky Fan). So
duality, attainment, contact characterisation and Carathéodory (`≤ d²` projectors) carry over with
the same proofs. In case (b), the separable states have nonempty interior, so the same holds at
interior separable states; at boundary separable states the dual may fail to be attained, as at
lower-rank states in `rf-duality`.

What does **not** carry over with the same proof: the warm-up's unitary freedom (ensembles of `γ`
by Slater determinants are not related by a single unitary; I see no analogue `[GUESS]`), and the
Fock-space levels: for Slater determinants the level spaces are `V_N` of §2.2 (irreducible spaces
of the unitary group), not symmetric powers, and the convergence `L_N → Roof` would need the
Berezin–Lieb inequalities for them `[GUESS]`. **So the main line is about an orbit of the unitary
group, its average and its level spaces `V_N`; bosons are the orbit of a rank-one projector, where
`V_N = Sym^N V`.** That is the Book generalisation, if one is wanted; I would not build it before a
second family has a real theorem. The next subsection is a candidate.

### 6.2 Lieb's variational principle as a roof inequality [PROVED]

Fermions: `k` particles in `d` modes, one-body `h`, pair interaction `V'` on `Λ²C^d` (the two-fermion
space), and `V = Π_as V' Π_as` on `C^d ⊗ C^d`. The Slater energy of the rank-`k` projector `P` is
`f(P) = Tr(hP) + Tr(V P⊗P)` (Slater–Condon; checked against `⟨u_1∧u_2|H|u_1∧u_2⟩` for `k=2, d=4` in
`slater_lieb.py`). The Hartree–Fock functional of a one-body density `0 ≤ γ ≤ I`, `Tr γ = k`, is
`E_HF(γ) = Tr(hγ) + Tr(V γ⊗γ)`. Call `V'` *pair-repulsive* if `⟨u∧v|V'|u∧v⟩ ≥ 0` for all `u, v`
(true if `V' ≥ 0`, in particular for a pointwise nonnegative potential).

**Statement F1.** Let `γ` have natural orbitals `e_i` and occupations `λ_i`. Let `K` be any rank-`k`
orthogonal projection with `⟨e_i|K|e_i⟩ = λ_i` (it exists: `sy-count` Statement 1, since
`λ ≺ (1^k, 0^{d−k})`). Write `K_{ij} = ⟨e_i|K|e_j⟩`, `c_{ij} = ⟨e_i∧e_j|V'|e_i∧e_j⟩`. Then:
1. `p_S = det K_{SS}` (`S` a `k`-subset) is a probability law, and the Slater determinants
   `P_S = Σ_{i∈S} e_ie_i†` with these weights average to `γ`. It is the law of the occupation
   numbers when the single Slater determinant of `K` is measured in the natural-orbital basis.
2. **Exact gap identity:**
   ```
   E_HF(γ) − Σ_S p_S f(P_S) = Σ_{i<j} c_{ij} |K_{ij}|².
   ```
3. Hence, for pair-repulsive `V'`: `Roof_f(γ) ≤ Σ_S p_S f(P_S) ≤ E_HF(γ)` (*Lieb's variational
   principle in roof form*), and in particular `min_γ E_HF(γ) = min_P f(P)` (Lieb's variational
   principle).
4. It fails without repulsion: for `V' = −I` on `Λ²`, `E_HF(γ) = Tr(hγ) − (k² − Tr γ²)/2` is
   strictly convex and agrees on projectors with the affine function `Tr(hP) − (k² − k)/2`, which is
   therefore the roof; `E_HF(γ) < Roof_f(γ)` whenever `γ` is not a projector.

*Proof.* Let `U` be a `d×k` isometry with `UU† = K` (columns of `U` in the natural-orbital basis),
and `Φ = u_1∧⋯∧u_k` its Slater determinant. Its amplitude on the occupation pattern `S` is
`det U_S`, so `p_S = |det U_S|² = det K_{SS} ≥ 0`, and `Σ_S p_S = det(U†U) = 1` (Cauchy–Binet). The
one- and two-body densities of a Slater determinant are `K` and `K∧K` (Wick), so the occupation
numbers `n_i` have `E n_i = K_{ii} = λ_i` and `E n_in_j = λ_iλ_j − |K_{ij}|²` for `i ≠ j`. Hence
`Σ_S p_S P_S = Σ_i λ_i e_ie_i† = γ`. In the natural-orbital basis `γ⊗γ = Σ λ_iλ_j |ij⟩⟨ij|`
and `⟨ij|V|ij⟩ = ½c_{ij}` (`Π_as|ij⟩ = |e_i∧e_j⟩/√2`), so
`E_HF(γ) = Σ_i λ_i h_{ii} + Σ_{i<j} λ_iλ_j c_{ij}` and `f(P_S) = Σ_{i∈S} h_{ii} + Σ_{i<j∈S} c_{ij}`.
Averaging the second with `E 1[i,j∈S] = λ_iλ_j − |K_{ij}|²` and subtracting gives 2. Item 3 follows
from `c_{ij} ≥ 0` and the definition of the roof; taking `min_γ` on both sides gives Lieb's
principle (the roof's minimum over `γ` is `min f`). For 4: with `V' = −I`,
`Tr(Vγ⊗γ) = −Tr(Π_as γ⊗γ) = −((Tr γ)² − Tr γ²)/2`; a convex function below `f` on projectors lies
below the roof, which here is affine; equality only on projectors since `Tr γ² < k` otherwise. ∎

`[NUMERICS]` `slater_lieb.py`, seed 20261208, `d = 4, k = 2`, random `h`, `V' = XX†/d² ≥ 0`, three random `γ`: mean error `≤ 3·10⁻¹⁵`. `E_HF − E_occ` equals `Σc_{ij}|K_{ij}|²` to 9 digits (0.439712737, 0.605894631, 0.597368245). The Slater–Condon check agrees to 12 digits. Explicit-projector LP upper bounds on the roof are 4.5017 (vs `E_HF = 4.9466`) and 1.2186 (vs 1.9227). The lower bounds of that run are invalid (sign bug, see "Unfinished").

*Is it known?* Lieb's variational principle (Lieb 1981) and Bach's concavity proof (1992) are the
closest prior results; I could not fetch them (the network to arXiv timed out), so this is
`[GUESS]` from memory and must be read by `nv-novelty`. As I remember it, the standard proof moves
`γ` along a line on which `E_HF` is concave until an occupation reaches 0 or 1. Item 2 replaces that
by one exact identity and shows the decomposition is a measurement of a single Slater determinant.
The repetition of the line move is itself a decomposition of `γ` (it gives `Roof ≤ E_HF` too). The
occupation-measurement form and the gap identity are, as far as I know, new.

*What it says about the main line.* The roof over Slater determinants at fixed one-body density is
the "mixed Hartree–Fock" functional, and the full constrained search over all `k`-fermion states
lies below it: the difference is the **correlation energy at fixed one-body density**, the fermionic
twin of the bosonic gap (`bo-gap`). Unlike bosons, `k` is fixed, so there is no `N → ∞` inside one
system; the limit lives on the level spaces `V_N` of §2.2.

### 6.3 Product states [PROVED, short]

With `X` the product rays, `Roof^{sep}_f(ρ) = min{∫ f dμ : μ on product rays, ∫ P dμ = ρ}` is defined
exactly on separable `ρ`. For `f = S(Tr_B P)` it is `0`, so nothing is learnt about formation; for
other costs (e.g. a product-basis energy) it is a new roof with the same duality on the interior of
the separable set. I found no statement here that needs the phase space.

**Verdict on lead 4:** *no use found* for the theorem in the roof statements; `Z_k` (B3) exists and
is a genuine Duistermaat–Heckman sum, but the one theorem of this family (F1) does not use it.

## 7. Lead 5: the warm-up as geometry without reweighting

**Statement W1 [PROVED].** For `μ ∈ M(ρ)` and every subspace `L`, the mass of rays inside `L` is at
most `Tr(Π_L ρ)`; for `ρ = I/r`, at most `dim L / r`.
*Proof.* `Tr(Π_L P) = 1` on rays in `L` and `≥ 0` elsewhere; integrate. ∎
So every ensemble of `I/r` passes the subspace test that, by the Kempf–Ness theorem, characterises
the measures that a projective map `z ↦ Bz/‖Bz‖` with *weights kept* can move to an ensemble of
`I/r` (survey 2, Biliotti–Ghigi Prop. 5.12, unreviewed; not re-read by me). For roofs this gives
nothing: such a move keeps the weights but changes both the cost and the average nonlinearly, while
the roof is a linear problem in the measure. The reweighted ray maps of `fd-ensembles` are the only
moves that keep it linear, and they are already the warm-up. **Verdict:** *no use found*.

## 8. The entanglement of formation from this point of view

- The cost is a function of the recorded quantity of the local group (`σ_A`), the constraint of the
  whole group. "Cost from a subgroup" does not help the certificate: local witnesses certify nothing
  (L1).
- Smoothed formation roofs are exactly computable by HCIZ where `E_F = 0` (L2, L3).
- The formation contacts of `ρ_s` have Williamson frequency equal to `ω(s)` of `bo-omega` and defect
  `D(s) ≈ 0.13, 0.23, 0.42` bits at `s = 0.3, 0.6, 0.9`: the squeezing gain at order `1/N` that a
  bosonic system with condensate expectation exactly `S` could realise below `E_F` (§3).
- The cost (`E_C`) is not touched by anything here.

## 9. Bridges

1. **Symplectic ↔ bosons.** (G2): the first correction of the bosonic level problem is the
   Williamson defect at the contacts, weighted by the optimal ensemble; `bo-gap` is its degenerate
   one-mode case, `bo-lift`'s affine exactness its `B = 0` case.
2. **Symplectic ↔ probability.** B4: Duistermaat–Heckman exactness is a statement about the law of
   the cost under `ν`; roofs are not functions of that law.
3. **Bosons ↔ fermions.** B1/B2: the same "sum of Bogoliubov partition functions" identity for
   `Sym^N V` and `V_N`; F1: Lieb's principle is the fermionic analogue of `bo-lift`'s statement that
   mixtures of condensates attain the roof, with the correlation energy as the analogue of `bo-gap`.
4. **Convexity ↔ statistics.** P2: the largest-entropy law gives the high-temperature limit of
   `Roof_τ` and an explicit upper bound for polynomial costs.

## 10. Algorithms

- **Exact `1/N` extrapolation.** If (G2) holds, `Roof ≈ L_N + D*/N` with `D*` computable from the
  Hessians at the contacts; and `2L_{2N} − L_N` removes the `1/N` term without knowing `D*`. In the
  table above the Richardson values agree with the predictions to `1.5·10⁻⁴` at `N = 128`, so the
  SDP lower bound `L_N` becomes an estimate of the roof accurate to `O(N^{−2})`. Not certified.
- **Natural-orbital upper bound for fermion roofs** (F1): choose `K` to minimise
  `Σ c_{ij}|K_{ij}|²`; a smooth problem on the isometries with prescribed diagonal.

## 11. What is already known (for the three ranked statements)

- (G2): Nam–Seiringer Thm. 4 `[CITED]`: low-lying spectrum of mean-field Bose gases with several
  nondegenerate Hartree minimisers is the union of the Bogoliubov spectra. Difference: they have no
  constraint on the one-body density, so the ground state picks the best single minimiser; here the
  constraint forces a mixture and the constant is the *weighted* defect, maximised over optimal
  ensembles. The identification of the constant as a Williamson defect relative to the condensate
  expectation is mine.
- (F1): Lieb 1981; Bach 1992 (not read; see §6.2).
- (B1, B2): the Weyl character formula in fixed-point (Atiyah–Bott) form; `bo-freebose` already has
  (B1) as a partial-fraction identity. The Bogoliubov reading is the only new thing.

## 12. Top risks and what I would do first

1. (G2) lower bound: the uniformity in `W'` and general two-body operators are not covered by the
   cited theorem. First: the qutrit numerics with more `N`, and a case with a non-unique optimal
   ensemble to test the `max` in `D*`.
2. (G2) at degenerate contacts (`bo-gap` has a circle of contacts) and at rank-deficient `ρ`: the
   formula seemed to survive the degenerate case, but stability fails there.
3. (F1): novelty. If Bach's proof is already written as a decomposition, the new content is the
   identity 2 and the occupation-measurement reading.

## 13. Dictionary proposals

- **Round and squeezing parts of the Hessian at a contact**: `A_c, B_c` defined from `G` as in §3;
  `g_W = e + w†A_cw + Re(wᵀB_cw) + O(|w|³)`.
- **Williamson frequencies** `ω_j(c)`: positive eigenvalues of `[[A_c, B̄_c], [−B_c, −Ā_c]]`; the
  frequencies of small oscillations `iẇ = A_cw + B̄_cw̄`. For `ρ_s` they equal `ω(s)` of `bo-omega`.
- **Williamson defect** `D(c) = ½(Tr A_c − Σ_jω_j(c))` and `D*(ρ)` (best weighted average over
  optimal ensembles).
- **Slater family** (local to a node unless adopted): rank-`k` projectors `P`, one-body density `γ`,
  `E_HF`, natural orbitals, occupation measurement; level spaces `V_N`.

## 14. Ranked list

1. **(G2) The `1/N` gap is a weighted Williamson defect.**
   `L_N^pol(f;ρ) = Roof_f(ρ) − D*(ρ)/N + o(1/N)` for nondegenerate finite contacts and a stable
   optimal ensemble, `D* = max_p Σ_c p_c · ½(Tr A_c − Σ_j ω_j(c))`. `[GUESS]` with proof sketch;
   `[NUMERICS]` five qubit costs (Richardson agreement `≤ 1.5·10⁻⁴`, weights tested); qutrit not run.
   *To become a node:* write the "≤" half (squeezed condensates, parity, stability) in full; for "≥",
   either extend Nam–Seiringer Thm. 4 to general two-body `K_2` in finite dimension with `W'` varying
   at scale `1/N`, or prove the lower bound directly by a localisation in the number of excitations.
   *Duistermaat–Heckman:* **no use found** — the constant needs the round part `A` as well as the
   symplectic frequencies, and an area-preserving change of the cost (B4) leaves the
   Duistermaat–Heckman data fixed while changing `D`.
2. **(F1) Lieb's variational principle in roof form, with an exact gap identity.** For pair-repulsive
   interactions `Roof_f(γ) ≤ E_HF(γ)`, through the occupation measurement of one Slater determinant,
   with `E_HF(γ) − E_occ = Σ_{i<j} c_{ij}|K_{ij}|²`; false for attractive interactions. `[PROVED]`;
   `[NUMERICS]` identity to 9 digits in three `d=4,k=2` cases. *To become a node:* read Lieb 1981 and Bach 1992 locally and state the
   difference; add the Ky Fan step that carries `rf-duality` over to the Grassmannian.
   *Duistermaat–Heckman:* **no use found** — `Z_k` of the Grassmannian is a genuine fixed-point sum
   (B3), but nothing in the roof statement integrates against `ν_k`.
3. **(B1, B2, B4) Bogoliubov is exact at every `N`, and exactness sees only the law of the cost.**
   The free-boson and Slater traces are sums over fixed coherent states of unconstrained Bogoliubov
   partition functions; in the classical limit, exact stationary phase holds for every cost with the
   law of a linear one, including non-affine twisted heights whose roofs differ. `[PROVED]` (B2 modulo
   Borel–Weil), `[NUMERICS]` to 12 digits. *To become a node:* a short node "fixed points" stating
   (B1), (B2) with the `V_N` identification, and (B4) with the twist example.
   *Duistermaat–Heckman:* **names a result provable more simply** — partial fractions (B1), one
   Laplace expansion of a determinant (B2), interlacing for the classical limits (§2.3).
