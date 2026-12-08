# Attack on `an-equation` (wave 3, vital)
Attacker: Claude Opus 5.5 (Claude Code), 2026-12-08, written 11:35Z. Not the review.

Read: `CLAUDE.md`, `dictionary.tex`, `reviews/REVIEWER.md`, `waves/wave-03-tasks/_reviewer-common.md`,
`waves/wave-03-tasks/an-equation.md`, `nodes/an-equation.tex`, `nodes/rf-duality.tex`,
`nodes/rf-continuity.tex` (statement and steps ⟨1⟩1–⟨1⟩2), `test/an-equation/check_an-equation.py`,
`runs/an-equation/check.txt`, and the local copies of Oberman–Silvestre (1007.0773), Uhlmann
(1108.3218 = Entropy 2010) and Bucicovschi–Lebl (1012.5796v5) at the cited places.
Not read: `session/`, `plan/drafts/`.

**Bottom line.** I found no counterexample to any of Statements 1–3, and none to Statement 4 once its
segments are required to have positive length. The comparison principle (steps ⟨1⟩5 and ⟨1⟩6), its
induction on rank, the bound r−1, the claim that full-rank states suffice for the qubit, the second
solution for d ≥ 3 with its exact failure set for d = 3, and the derivative-free Statement 4 all hold.
I checked each line of the proofs, and my own code confirms the claims numerically for d = 2, 3, 4, 5.
The findings are: one sentence that is false as literally written (Statement 4), one false formula
inside a proof whose conclusion still holds, citations that give the wrong statement number, two
missing or understated prior results, one redundant clause, and some standards nits.

Counts: **false** 2 (both minor in effect), **gap** 1 (citations), **constant** 1, **standards** 4, **nit** 3.

---

## Findings, most severe first

### 1. **false** (wording of the main "Book" statement): Statement 4(iii) allows a segment of length zero
Statement 4 says "every state σ of rank ≥ 2 is the midpoint of a segment … on which u is affine". A
segment of length zero, {σ}, makes (iii) vacuous, and the statement then fails.
**Counterexample:** f = 0, d = 3, u(σ) = Tr σ² − 1. This u is continuous and convex, vanishes on pure
states, and u(I/3) = −2/3 ≠ 0 = roof (`attack-output.txt`, line (d)). It is strictly convex, so only
segments of length zero meet (iii). The proof uses positive length: step ⟨1⟩8 needs "the whole segment
lies in K, contradicting extremality", and step ⟨1⟩4 already says "any *nonzero* X ∈ S_σ".
**Fix:** say "a segment of positive length" (or "σ ± X with X ≠ 0"). With that change the proof is
correct. I checked it line by line: the minimiser set K of w = u − a is convex, compact and inside
F_U°; a point of K farthest from 0 is extreme in K; and an affine function on a segment that is
minimal at the midpoint is constant.

### 2. **false** (inside a proof; the conclusion still holds): the derivative of k̂ in the proof of Statement 2(b)
Step ⟨1⟩2 of the proof of Statement 2 says "Its first derivative max(2s+3s², 0)". The correct
derivative is 0 for s ≤ 0 and 2s + 3s² for s ≥ 0. These differ on [−1, −2/3), because 2s + 3s² > 0
there. For example, at s = −0.8 the stated formula gives 0.32 while k̂′(−0.8) = 0 (output line (a5)).
The one-sided second derivatives at 0 (0 and 2) are still right, so Statement 2(b) stands.
**Fix:** replace the formula with "0 for s ≤ 0 and 2s+3s² for s ≥ 0", as the sentence before it
already says.

### 3. **gap** (citations, each easily repaired): wrong statement names and numbers for the accepted nodes
- The node header cites `rf-duality`, Statement "Graph, witnesses and optimal laws". No statement in
  `nodes/rf-duality.tex` has that name. Its statements are: Nearest point; 1 The roof as a convex
  function; 2 Fixed-average duality; 3 The roof is the best linear lower bound; 4; 5 Extreme laws
  and the count r²; 6 A larger space.
- Proof of Statement 1, step ⟨1⟩2: "with n ≤ r², by rf-duality, Statement 1". Statement 1(c) gives at
  most **r²+1** rays. The bound r² is Statement 5(b). The bound is never used, so nothing breaks.
- Step ⟨1⟩6, the central step of the comparison, says: "By rf-duality, Statement 1, applied with
  V=U, there is a Hermitian W on U with roof(σ₀) = a(σ₀) … and a ≤ roof on F_U". The existence of an
  attaining plane at a full-rank state, and the fact that it lies below the roof, are **Statement 3**
  (step ⟨1⟩1 and its "planes" paragraph) applied with ρ = σ₀ and V = U. Statement 1 gives neither.
  The same misattribution appears in step ⟨1⟩8 and in the header ("an optimal witness exists at every
  state, on its support").
- `rf-continuity`, Statement "Continuity in the state and in the cost": no such name exists. The
  accepted statement is "The roof is Lipschitz in the Bures distance", whose second paragraph
  ("Without H3, …") gives the continuity used here.
- The node writes "Uhlmann (2010), Def. 3.2". The local copy numbers *two* definitions 3.2: "g∩ and g∪"
  at line 458 of `paper.txt` and "convex leaves" at line 590. The node means the second one, and should
  say so.

The mathematics is available in the accepted nodes, so this is a repair of references, not of proofs.
Under the wave-3 rule, however, a reviewer checks each citation by statement number, and the citation
at the key step of the comparison is wrong.

### 4. **standards** (closest prior result, novelty): Uhlmann already characterises the roof without derivatives
The node calls Statement 4 "the Book form" and names prior work only for the touching-test equation.
Uhlmann (2010) has a global version of Statement 4. Definition 2.1a: ω is a *roof point* of G if some
pure decomposition ω = Σ p_j π_j has G(ω) = Σ p_j G(π_j). Definition 2.2: G is a *roof* if every point
is a roof point. Proposition 3.1 (line 425): a convex extension is ≤ G at every roof point of an
extension G. Together with "g∪ is the largest convex extension" (the first Definition 3.2), this gives:
*the convex roof is the only convex extension of g that is a roof*, i.e. affine on some pure
decomposition through every point. Statement 4 is a genuine localisation of this: it replaces "affine
on a pure decomposition" with "affine on a short segment". That is what needs the induction or the
extreme-point argument. The remark "Closest prior results" should name Prop. 3.1 and Def. 2.1a/2.2 and
say this.
Bucicovschi–Lebl Ex. 5.6 uses **the same polynomial**, (x+1)x² on the circle, with the same mechanism
(the hull of (0,±1) and (−1,0) is flat). Statement 2(b) is that example on the ball. The node says
"the same phenomenon … proved directly"; it should say "their example, lifted to the Bloch ball".

### 5. **standards** (From the Book): the clause "inside the face of σ" in Statement 4(iii) is automatic
If σ = ½(τ₁+τ₂) with τ₁, τ₂ states, then τ_i ≤ 2σ, so ker σ ⊆ ker τ_i and supp τ_i ⊆ supp σ. **Every**
segment of states with midpoint σ therefore lies in the face of σ. So (iii) is simply: *every mixed
state is the midpoint of a segment of states, of positive length, on which u is affine*. Equivalently,
the graph of u has no extreme points over mixed states. The face structure enters Statement 4 only by
requiring (iii) at **every** mixed state, not just at the full-rank ones. Statement 3's u meets (iii) at
every full-rank state (along the coupling directions C) but fails it at Π_E/2, where every segment with
that midpoint lies in F_E and u has a cone.
The remark "The face clause cannot be dropped in either form" is therefore ambiguous. Read as "the
words *inside the face of σ*", it is false for Statement 4. Read as "the condition at lower-rank
states", it is true. **Suggest:** drop the words in (iii) with the one-line argument above, and reword
the remark: "(iii) cannot be weakened to full-rank states". This makes the Book form cleaner. The
proof does not change.
(A possible alternative proof of u ≥ roof, with no rank induction and no witness from `rf-duality`:
take a supporting plane a of u at σ within F_{supp σ}. By (iii) the extreme points of the contact set
{u = a} are pure. By Minkowski's theorem σ is a mixture of them, so u(σ) = Σ p_i f(P_i) ≥ roof(σ). It
needs Minkowski's theorem, a compact convex set is the hull of its extreme points, which in turn needs a
proof to meet the elementary standard. The node's argument is no longer; I would keep it.)

### 6. **standards** (Statement 3): the count "at least 4(d−2) nonpositive eigenvalues" is true but far from sharp
At a full-rank σ, u(σ) = −½Tr σ_E + ‖(σ_E)₀‖₂/√2. It depends on σ only through the traceless part of
the 2×2 block (3 real numbers) and its trace. So u is affine near σ along every X ∈ T with
(X_E)₀ ∈ span (σ_E)₀, a subspace of dimension d²−3. At the vertex states, where σ_E ∝ I_E, it is still
affine on {X_E ∝ I_E}, of dimension d²−4. Lower tests therefore have at least **d²−4** nonpositive
eigenvalues at every full-rank state, and this is attained. My script builds a lower test at a
full-rank vertex state with exactly 3 positive eigenvalues, for d = 3, 4, 5 (output (c2): 5, 12, 21
zero eigenvalues). At generic states the count is d²−3 (output (c1): 6, 13, 22 zeros, matching the
author's "6 zero, 2 positive" for d = 3). Saying "d²−4 of the d²−1 eigenvalues" makes the point of
the remark much stronger: nearly all of the Hessian is flat, and the function is still wrong. The
proof is the same one-line argument with C replaced by {X : (X_E)₀ ∈ span (σ_E)₀}.

### 7. **standards** (elementary and self-contained; notation)
- **Undefined:** Π_E (presumably the projector onto E; it is never defined). F_U and F_U° are
  introduced "as in the dictionary", but the dictionary's entry *Face* has no symbols; they belong in
  the proposed entries. The min–max (Courant–Fischer) characterisation is used in step ⟨1⟩4 without
  being stated; one sentence would do. "Extreme in K" in step ⟨1⟩8 is defined only through how it is
  used.
- **Jargon** without definition: "Dirichlet problem" (paragraph *Why every face*); "relative
  boundary", "real-analytic", "C¹" (prior-results remark; acceptable there, but say once what they
  mean); "Fibonacci rays" (Check).
- **Symbol reuse:** K is the constant (K₀+M)/ρ₀² in step ⟨2⟩1 and the minimiser set in step ⟨1⟩8 of
  the same proof (and the graph hull in `rf-duality`). A is A_U, A_{ℂ^d}, and the real symmetric
  matrix of the Example. The local h(q) of step ⟨1⟩2 collides with the dictionary's radius h. None of
  these is a mathematical error.

### 8. **constant** (Check paragraph): "second difference over step at least 0.77"
`runs/an-equation/check.txt` reports **0.7682**, which is below 0.77. Write "at least 0.768". Every
other number in the Check paragraph matches the file. My rerun of the script, as a copy writing to
scratch, reproduces the file exactly apart from its header.

### 9. **nit**: the check tests Statement 2(a) only at full rank
The Check tests 2(a) only at diag(0.5,0.3,0.2), where r = d = 3. The statement concerns the Hessian
on T_U at any rank. I checked r = 2, 3 in d = 3 and r = 2, 3, 4 in d = 4: exactly r−1 zero and r²−r
positive eigenvalues, all equal to 2 (output (b)).

### 10. **nit**: Bucicovschi–Lebl Thm 1.4 is summarised without its hypothesis that f is convex on bd(K)
Their "convex" means (1) on p. 1. This holds automatically on a strictly convex set such as the ball
(their remark before Cor. 1.3), so it is harmless for the qubit. One clause would make the summary
exact.

### 11. **nit**: Statement 3's claim for d = 2 is stated before the qutrit example but proved only in the qed step
"For d = 2 … determine the roof (Statement 1)" is correct, because the only faces of a qubit are
points and the ball (dictionary, *Face*). It needs continuity of u on the **closed** ball, which
Statement 1 assumes. Stating that explicitly would help the reader.

---

## What I verified and found correct (focus points)

**Comparison, sub side (step ⟨1⟩5).** I checked every inequality. On the end discs
Ψ ≤ (u−L) + M/4 < 3M/4. On the side Ψ ≤ K₀ + M/4 − K₀ − M < 0. At the maximising point of the segment
Ψ ≥ M. So the maximum lies in the interior of Z relative to A, and φ ≥ u on Z with equality at x*.
φ is quadratic, and D²φ[b−a, b−a] = −2M, because y(b−a) = 0 and t changes by 1 along b−a. Passing
convexity to the closed set through (1−1/n)τ + I/(nd) is valid. Only full-rank upper tests are used,
as the definition of subsolution says.

**Comparison, super side and the rank induction (step ⟨1⟩6).** It is correct. Off F_U°,
m ≥ (roof − a) − ε‖τ−σ₀‖² ≥ −2ε = −δ/2, using ‖σ−τ‖₂² ≤ 2 and a ≤ roof on F_U. With m(σ₀) = −δ the
minimum lies in F_U°, and φ has Hessian 2ε·Id = (δ/2)·Id > 0. The induction hypothesis is used only
on the relative boundary of F_U, which is the union of the faces of proper subspaces. The base case
is v ≥ f at pure states. The only input from `rf-duality` is the plane of Statement 3 (finding 3).

**Statement 1(a).** Step ⟨1⟩2 (c concave, nonnegative, zero at an interior point of the simplex, so
identically zero) is correct; it is Statement 3(b) of `rf-duality` in other words. Step ⟨1⟩3: the
dual basis argument does show that r of the projectors are linearly independent, and the
re-expansion X = Σ b_i P_i with Σ b_i = 0 is correct, so dim S_σ ≥ r−1. Min–max gives
λ_{r−1} ≤ 0. All segments stay in F_U for small s.

**Statement 2(a)** (d = 3, 4, all ranks, output (b)) and **2(b)**: the roof on the axis equals k̂,
with LP − k̂ ∈ [8.7e−09, 2.9e−06] at 19 points on 6000 random rays plus ±m (output (a3)). Off the axis
near the rim, the LP gives 0.106 > 0 = k̂(m·r) (output (a4)), as the Example remark says.

**Statement 3, qubit part.** It is correct: the faces of the ball are the points of the sphere and
the ball itself.

**Statement 3, d ≥ 3.** u is convex, as the maximum of the linear functions −⟨v|σ|v⟩ over unit
v ∈ E. It is 0 on pure states, and u(I/d) = −1/d. The coupling directions C have real dimension
4(d−2) and leave σ_E fixed. The lower test at Π_E/2 is valid for ‖X‖₂ ≤ 1/√2, which is exactly the
condition for Π_E/2 + X to be positive.
**Exact failure set for d = 3.** I checked the analysis. B is injective iff e₃ ∉ U. The linear part
X ↦ (BXB†)₀ from T_U to T_E (both 3-dimensional) has kernel {c(B†B)⁻¹} ∩ T_U = 0, so σ_U is unique and
positive. Away from σ_U, u is affine on the line through σ_U. On faces containing e₃, σ_E has rank ≤ 1.
Numerically, on 5 random faces with e₃ ∉ U, the formula σ_U = (B†B)⁻¹/Tr agrees with an independent
minimisation to 1.7e−08. The cone at σ_U has second difference/step ≥ 0.495, and at another point the
second difference along the line to σ_U is ≤ 1.1e−16 (output (c3)).

**Example (1) and (2), qubit.** On 6000 random rays (not the author's Fibonacci grid), LP minus the
closed form lies in [2.3e−04, 5.2e−03] for a random quadratic cost and in [0, 2.0e−05] for the slab,
at 30 random interior points (outputs (a1), (a2)). The closed forms are also proved lower bounds,
since they are convex and equal f on the sphere.

**Literature, read locally.** Oberman–Silvestre: Def. 2.1 (local max of u−φ ⇒ −λ₁[φ] ≤ 0), Thm 2.2
(quoted from their ref. 17, Oberman, M3AS 2008, with no proof in the copy), Thm 3.2(4), Cor. 3.4,
§2.2 (comparison principle invoked, not proved for this equation), and §1 (discontinuity in
dimension ≥ 3, their ref. 14, Kruskal): all as the node says. Uhlmann: second Def. 3.2, Prop. 3.6,
3.6.a, and the paragraph after it on the ω-leaf and convexly inner points: as the node says, but see
finding 4. Bucicovschi–Lebl: Thm 1.4, Ex. 5.6, and §6 before (34) ("the pure states are the relative
boundary"): as the node says, but see findings 4 and 10.

## Scripts and numbers
- `scratch/attack-an-equation/attack_check.py`: my own code, independent of the author's (seed 777;
  LP on random rays; finite-difference Hessians on an explicit orthonormal basis of T_U; independent
  BFGS minimisation for σ_U). Output: `scratch/attack-an-equation/attack-output.txt`. Run:
  `bin/light -- .venv/bin/python scratch/attack-an-equation/attack_check.py` (about 17 s).
- `scratch/attack-an-equation/author_copy.py`: the author's script with only its output path changed.
  Its output `scratch/attack-an-equation/author-rerun.txt` matches `runs/an-equation/check.txt` line
  for line after the header.
