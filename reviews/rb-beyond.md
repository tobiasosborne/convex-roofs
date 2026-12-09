VERDICT: FIX NEEDED

# Review of rb-beyond — round 1

Reviewer: Claude Opus 5.5 (fresh; author Astra, another provider)
Verdict: FIX NEEDED (one major issue, in the opening; the mathematics passed every check)

**Summary.** I checked every numbered statement line by line. I attacked Statements 1–3 with my own code
(no import from `src/` or from the author's checker), and opened every literature citation in its local
copy under `refs/`. I found nothing false. Statements 1–5 are true and proved on the page. The cited
theorem numbers are right, and each source says what the node says it says. The degree-4 counterexample
holds, and I reproduced it exactly, including both kernel polynomials. What needs fixing is the opening.
It is the user's answer, and it does not yet tell the reader what replaces the Toeplitz matrix. It does not
separate what is proved here, what is read in the literature and what is open. It also leaves the user's
"any semialgebraic set" question unanswered until the last section.

## Blockers

None.

## Major issues

**1. The opening does not yet give the right picture of what generalises (the two paragraphs before
"Where the variance can go").** The user asked two things: what takes the role of the Toeplitz matrix
for the sphere, and whether every (semi)algebraic set can be handled the same way.

(a) The opening says "There is also a sphere counterpart of the rebit's moment matrix" but does not say
what it is. That is the user's literal question, and Statement 2 answers it in one picture. Average the
products of all functions of degree at most `j`. After a fixed change of basis, this is the `2j`-boson
state of the ensemble with half the bosons turned into antiparticles, which is the partial transpose
across `j | j`. On the circle the same matrix is Toeplitz.

(b) "Keeping more moments repairs the test for each given cost and state. These statements have different
quantifiers. The circle gives one matrix size in advance for every cost of a given degree." This is
insider shorthand ("quantifiers"). It also invites a false reading: that on the sphere no fixed matrix
size works for any degree from four on. The node proves something narrower. At degree four, the natural
tests (all partial transposes of `Γ_4`) fail (Statement 3). Whether some larger or other finite matrix
works for every quartic is left open (end of "No single matrix size"). Only from degree six on is it known
(read: Scheiderer, *Spectrahedral shadows*, Cor. 4.24) that no finite matrix programme of any size is
exact for every cost.

(c) The user's intuition about general sets gets no sentence in the opening. The node itself has the
answer, spread over Statement 4, Statement 5 and "Other compact sets". On any compact set, the moment
matrix is exact for every cost of a degree exactly when every nonnegative function of that degree is a sum
of squares (Statement 4). Growing matrices always converge (read: Laraki–Lasserre Thm 3.2). On the sphere
some finite size is exact for each cost and state (Statement 5, from Scheiderer 2006). In dimension three
and more that route is closed (read: Scheiderer 2000, Prop. 6.1), and that already includes the pure
states of a qutrit (see minor 2).

*Fix.* Rewrite the opening in the register of `rebit/summary.md` as three short paragraphs: (i) the chord
picture for quadratics, which is already good; (ii) the replacement for Toeplitz, in the words of (a);
(iii) where exactness stops, as a short ladder marked proved / read / open:

- circle: one matrix, every degree;
- sphere: exact at degrees 2 and 3 (proved; degree 3 uses Eckert et al.);
- degree 4: the natural test fails (proved here, on the Tura et al. state);
- degree 6: no finite programme for all costs at once (read);
- every degree: a finite size for each cost and state (proved here from Scheiderer 2006);
- general sets: (c).

Drop "quantifiers".

## Minor issues and nits

1. **Statement 3, step ⟨1⟩1: an unread literature claim.** "The cut has dimensions 2 and 3 on its support,
   where positive partial transpose (PPT) suffices for bipartite separability" is the Horodecki 2 ⊗ 3
   theorem (1996). It is not in `refs/NEW-wave04.md` and is not what Eckert et al. use: their proof of
   Thm 6.2 at `N = 3` uses the 2 × N, rank N result of their Ref. [69] (local copy, lines 1667–1683). The
   claim is true. Either cite Eckert Thm 6.2 alone (it already gives separability, and its proof already
   shows the product vectors are `e⊗e⊗e`), or name Horodecki (1996) and mark it "not read locally".

2. **"Other compact sets", Scheiderer (2000).** The reading of Prop. 6.1 is right. The polynomial it
   produces is nonnegative on the whole variety (local text, lines 1430–1432). Two changes:
   - "can omit" should be "always omits some".
   - "unrestricted degrees of plain squares cannot repair every example in that dimension" is
     ambiguous. Say exactly what follows: some nonnegative function is not a sum of squares at any
     degree, so the proof of Statement 5 does not transfer. Whether each roof value is still reached at
     a finite order is not settled by this.

   Add the sentence the user will want: the pure states of a qutrit form a real four-dimensional set
   (no inequalities, `P = ΣA²`), so Prop. 6.1, or Thm 6.2 of the same paper, applies to them.

3. **Statement 5, step ⟨1⟩1.** Say in one clause why the supporting plane lies below `f` on the sphere:
   `ℓ ≤ R_f` on the closed ball, and `R_f = f` at pure points because the point mass is the only law there.
   Also mark that the Taylor construction is for the boundary case only. As written, "At a boundary point
   the only law is the point mass. Choose a polynomial representative …" reads as if it applied in both
   cases.

4. **Elementary standard: terms used without a definition.**
   - "linear matrix inequalities" and "linear projection of any finite system of" them ("No single matrix
     size"): one clause, "a set of the form {x : some matrix depending affinely on x and on extra
     variables y is positive}".
   - "compact basic semialgebraic set" and "Assumption 3.1" (Laraki–Lasserre paragraph): say "a compact
     set cut out by finitely many polynomial inequalities", and say what the assumption asks (it holds
     once a redundant ball inequality is added, which the node already says).
   - "strict separation" (Statement 4, step ⟨1⟩1): the nearest-point argument of [rb-toeplitz] Statement
     2, step ⟨1⟩3 is the elementary proof; cite it.

5. **Remark after Statement 1, Pauli variance.** "This is the qubit instance of … [rf-ratio] Statement 2"
   is right: for `A = h·σ`, `F_Q = 4|h×r|²` because the Bloch vector moves with velocity `2h×r`. One line
   of this would let the reader check it.

6. **Motzkin (nit).** The survey (Remark 1.1.2(1)) gives `1 + x₁²x₂²(x₁² + x₂² − 3)`. The node displays the
   homogeneous form. Say "whose affine form, setting z = 1, is in Scheiderer's survey".

7. **Format (nit).** The other `rb-*` nodes close with a section `## Is this the natural form?`. This one
   uses `::: {.remark title=…}`. Align with the house form.

8. **Run file (nit).** `runs/rebit/rb-beyond/check.json` records `head: 0d96b2c`, but the checker and node
   were committed in `ae7623f`, so the recorded revision does not contain the script. Also, running the
   checker rewrites the run file, so a reviewer's run dirties `runs/`. I ran it once: every number
   reproduced bit for bit and only `head` changed, so I restored that one field by hand.

## The two standards

**Elementary.** Partial transpose, PPT, symmetric extension, preordering, forms and the nonsingular surface
are each defined on the spot, which is good. The terms in minor 4 are not. "Condensate", "occupation basis"
and "antiparticle in the doubled Fock notation" are house terms from accepted nodes.

**From the Book: is this the natural form?** The statements are the right ones, and Statement 1 with its
full equality criterion (every attaining law, including ties) is the natural degree-2 theorem. The proofs
are short. One suggestion would make the node's answer to the user feel inevitable rather than
assembled. Blekherman–Smith–Velasco, Theorem 1.1 (read locally, already cited), extended to forms of degree
`2d` by their Remark 4.6, says when one moment matrix is exact for every cost of degree `2d`: exactly when
the degree-`d` Veronese image of the set is a "variety of minimal degree" (degree = codimension + 1).

- The circle is a conic. Its Veronese images are rational normal curves (degree `2d` in `P^{2d}`,
  codimension `2d − 1`), so the circle is exact at every degree. That is Fejér–Riesz, [rb-toeplitz]
  Statement 1, seen from above.
- The sphere is a quadric surface, a minimal-degree variety (their Example 4.3), so it is exact at degree 2.
  That is the matrix half of Statement 1.
- At `d = 2` the Veronese image of the sphere has degree 8 in `P^8`, codimension 6, so it is not of
  minimal degree. The single matrix `M_2` must fail at degree 4, and Statement 3 shows more: it fails even
  with the extra cut `T_1`.

In one sentence: *the circle is special because its moment curve has the least degree possible, and the
sphere has that property only for quadratics.* This could be the closing remark, stated in passing with
the literature name, and it also answers "which semialgebraic sets behave like the circle". The author's
own closing remark ("where a variance can go" versus "whether several averages could have come from the
same pure states") is a good picture and can stay beside it.

## Checked

All my code is in `scratch/rb-beyond-review/` and runs with `bin/light -- .venv/bin/python -I <script>`. It
imports nothing from `src/` or from the author's checker.

- **Statement 1 against a direct roof** (`roof_lp.py`). An LP over 40 000 Fibonacci-grid sphere atoms with
  the mean constraint, at 80 random `(a, b, Q, r)`: 12 generic, 6 with a double `λ_min`, 2 scalar,
  each at `|r| ∈ {0, 0.3, 0.7, 0.95}`. The LP was never below the closed form, and the largest gap was
  2.3e-4, from grid resolution at `|r| = 0.95`. Refining the grid at `|r| = 0.95` (2 500 → 160 000 atoms)
  shrinks the gap: across 9 further cases the largest gap falls from 3.4e-3 to 8.0e-4, 2.0e-4 and 2.3e-5.
  It is never negative; the smallest gap at 160 000 atoms is +1.4e-8. The falls are roughly fourfold,
  so the gap shrinks with the grid spacing squared, as it should for an exact formula approached from
  above. With a double `λ_min` at `|r| = 0.7`, the LP's optimal atoms lie within 7e-5 to
  4.5e-4 of the plane `r + E`. There were 4 atoms each time, which is more than two, as Statement 1
  allows when `λ_min` is double. The Pauli variance roof `|h×r|²` was checked too: LP 0.54278 against the
  formula 0.54261 on the same grid. Statement 1's excess identity
  `E[(n−r)ᵀ(Q−λ)(n−r)]` and the chord weights and variance `−t₊t₋ = δ` I re-derived by hand.
- **Statement 2 for j = 1, 2** (`moment_pt.py`). `h` is the Cartesian monomials of degree `≤ j`, dropping
  `n_z²` at `j = 2`. Γ is built in the full `2^{2j}` computational basis from random spinors with random
  global phases, partially transposed there, and compressed with real occupation vectors. The
  single-ray identity `PT(P^{⊗2j}) = g g†`, with `g_{st} = v̄_s v_t`, holds to 1e-13. `A` was fitted once
  (residual 3e-15) and is invertible (singular values in [1.414, 1.414] at `j = 1` and [1, 2] at `j = 2`).
  The identity `L(hh†) = A Γ^{T_{1..j}} A†` then holds on 10 fresh probability laws and 10 signed rules
  (arbitrary linear `L`), with errors 5e-14 (`j = 1`) and 1.4e-13 (`j = 2`).
- **Statement 3, numerically** (`quartic_gap.py`). G was built from the node's description in the full
  16-dimensional basis:
  - Ranks of `G`, `G^{T1}`, `G^{T12}` and also `G^{T13}`: 5, 7, 8, 7. All are positive.
  - The Bloch vector is exactly 0.
  - The kernels were found numerically (one each). The cost `f` is the sum of the squared kernel
    overlaps. Its minimum on the sphere is 1.08e-4: a 60 000-point grid, then polished.
  - `L(f)` at G is 6e-17. An SDP (Clarabel) over all lists on `Sym⁴` with Γ, `Γ^{T1}`, `Γ^{T12} ⪰ 0`
    and mean 0 gives 3e-10, which is zero.
  - The true roof at the centre is at least 1.08e-4. A grid LP gives the upper bound 3.4e-4.
  - The three-copy marginal of G passes `Γ₃ ⪰ 0`, `Γ₃^{T1} ⪰ 0`, as the last sentence of the proof needs.
- **Statement 3, exactly** (`quartic_exact.py`, sympy).
  - `B_k[(i,j),(s,t)] = H_{s+j,i+t}` agrees with the exact partial transpose of the 16 × 16 G up to a
    positive product scaling, so the change is a congruence.
  - Ranks 7 and 8. The block orders `(0,5,3),(1,6),(2,7,4)` and `(0,4,8),(1,5,6),(2,7,3)` are invariant
    blocks, and their leading minors are exactly the node's: (7,5,0), (3,5), (2,5,75/7) and (7,5,0),
    (3,5,25/7), (2,27/7,25/7).
  - The kernel overlaps are exactly `p₁ = u − 3/7 + (√105/21)t³` and `p₂ = 1 − 3u + u²`.
  - The remainder of `3(7u−3)² − 35u³` modulo `u² − 3u + 1` is `35u − 15`, and `p₂(3/7) = −5/49`.
- **The author's checker.** Run under `bin/light`: every number in check.json reproduced, and the node's
  1.52e-14, 2.23e-16 and 3.33e-16 match it. It is a 4-atom SLSQP seeded by a 500-point LP, so it is
  local, as the node says. My LP is the independent global check.
- **By hand.** Statement 4 (all three steps, including the closedness argument and the mass-one
  normalisation). Statement 5 (the supporting plane, the Taylor bound with `|n−r|² = 2(1 − r·n)`, and
  the nonsingularity of the sphere over ℂ). The `[−1,1]` example. The Motzkin coefficient argument (the
  four surviving cubic monomials are right). The degree-6 projection argument. The "back on the circle"
  formula for `γ₂` and the eigenvalues `(1 ± |γ₂|)/2`. The `n_z²` gap in [rb-bosons] Statement 4, which
  is the complex `Sym^N` programme (its H2), so the citation fits.
- **Accepted-node citations.** [rb-toeplitz] Statements 1–3, [fd-fock] Statement 1 (Lemma on finite
  symbols, `𝒫_N` = degree in `P_{ij}`, matching H2), [rf-ratio] Statements 1–2 and [rb-bosons]
  Statements 1 and 4 are cited by the right numbers and say what is used.
- **Literature, each opened locally, theorem number and content confirmed.**
  - Osborne Thm 1, Eqs. (13), (19)–(20): `τ = tr(ρρ̃) + 2λ_min(1 − tr ρ²)`, `g = f − λ_min(|r|² − 1)`,
    `N = M − λ_min I`.
  - Eckert et al. Thm 6.2: `N = 3` without a rank hypothesis, and rank `≤ N` for `N > 3`.
  - Tura et al. 2012 Thm 1: rank `≤ 4` implies separable. The numerical stages follow Eq. (8).
  - Tura et al. 2018 Example E.1, Eq. (105): `ρ = (1/(50√7))`, with diagonal `7√7, 12√7 (×3), 7√7`
    and `(1,4)` entry `−2√15`, ranks 5/7/8. This equals the node's G.
  - DPS Thm 1 (completeness).
  - Tóth–Moroder–Gühne Observation 1 and Eqs. (9)–(10).
  - Bohnet-Waldraff et al. Eqs. (14), (25), (33)–(34).
  - Blekherman–Smith–Velasco Thm 1.1, Remark 4.7 (the truncated moment problem in degree two) and
    Example 5.5 (Hilbert's three cases).
  - Scheiderer 2006 Cor. 3.4: nonsingular affine surface with compact real points, so psd implies a sum
    of squares in `R[V]`.
  - Scheiderer 2000 Prop. 6.1 (the text copy, marked as such in the index).
  - Scheiderer 2009 Remark 1.1.2(1).
  - Scheiderer, *Spectrahedral shadows* Cor. 4.24: `n = 2`, `d ≥ 6`, any semialgebraic set with
    nonempty interior.
  - Laraki–Lasserre Thm 2.2, Assumption 3.1, Thm 3.2(a) and Cor. 3.3.

  No claim rests on a source marked "not read". Hilbert 1888 is correctly routed through BSV. The one
  unread input is the 2 ⊗ 3 fact in minor 1.
- **Nothing in the node, the brief or the advisor's leads turned out false.** Lead 4's "Scheiderer
  (2006) … with no bound on the degrees" and lead 5's Hilbert list are stated correctly in the node:
  binary forms, quadratics, ternary quartics, so bivariate quartics affinely.
