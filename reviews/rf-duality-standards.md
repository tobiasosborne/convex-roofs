Standards: FIXES NEEDED

Reader assumed throughout: linear algebra, probability, basic quantum mechanics and what a Fock
space is, nothing else. Line numbers are those of `nodes/rf-duality.tex` as read for this review.
I checked `dictionary.tex` (v3) for every term below. The mathematics of the accepted node is not
in question here.

The node is better than most on the first standard. It defines compactness on the spot
(lines 14–19), proves Carathéodory's reduction instead of citing it, builds the separating plane
from a nearest point and one derivative, and has qubit examples for the opening, for the
ambient failure and for extreme laws. The stumbles are local and cheap to repair. The larger
issue is the second standard. The first statement packs seven results into 30 lines. The dual
is stated in the less natural of its two forms, and the qubit opening already contains the
natural one. Two proof steps have shorter, more transparent versions, written out below.

## 1. Elementary and self-contained

1. **Lines 4–9: the opening hides its own key step and does not name the witness.** The symbol
   `y_Z` appears before witnesses are mentioned. "Gives both the lower bound and all its
   equality cases" leaves the reader to see that `2sz−s²` is affine in the Bloch vector, which is
   the whole point. "Supporting plane" is used before it is defined.
   Repair: "Write `z=y_Z(P)=Tr(ZP)`, the height of the Bloch vector. The function `2sz−s²` is
   affine in the Bloch vector, so its average over any law of mean height `s` is `2s·s−s²=s²`.
   Since `z²−(2sz−s²)=(z−s)²≥0`, every law of mean height `s` costs at least `s²`. Equality holds
   exactly when the law lives on the circle `z=s`, and the disk at height `s` is the convex hull
   of that circle. Geometrically, the plane `h=2sz−s²` lies below the graph of `f` and touches it
   along that circle. In the language below, `H=2sZ−s²I` is an optimal witness and the circle is
   its contact set. The statement below finds such a plane for any continuous cost."

2. **Line 12: "law".** The dictionary's headwords are *probability measure* and *ensemble measure*.
   "Law" appears there only in passing.
   Repair: "A *law* is an ensemble measure (dictionary): a probability distribution of a random
   ray, defined on the Borel sets."

3. **Lines 14–19: compactness paragraph misses two facts the proof uses.** Line 76 uses that a
   product of compact sets is compact. "Closed" is never said to mean anything.
   Repair: append "Here *closed* means: the set contains the limit of each of its convergent
   sequences. A product of compact sets is compact, since closed and bounded pass to products."

4. **Lines 22–23 and 63: "convex hull of the graph", and `K` is named only in the proof.** The
   dictionary (entry *Convex roof*) records that the user's "convex hull of a function" means the
   roof itself. Here "convex hull of the graph" is a set of pairs. A reader who has read the
   dictionary will be confused, and `K` first appears in the proof at line 63 as "the graph hull".
   Repair (statement, line 22): "...form the set `K` of all finite averages of graph points (the
   convex hull of the graph; this is a set of pairs, not the roof, which the dictionary notes was
   also once called a convex hull), and `K` is compact."

5. **Lines 24–27: the upper endpoint is unnamed and the support sentence is obscure.**
   Repair: "Above any state `σ` the heights fill the closed interval from `R_f(σ)` to the largest
   average cost `−R_{−f}(σ)` (the literature's *concave roof*). A law of mean `σ` is carried by the
   rays of `supp σ` (proof, ⟨1⟩2). So it does not matter whether the roof at `σ` is computed with
   laws on the rays of `V`, as here, or of `supp σ`, as in the dictionary."

6. **Lines 37–38 and 43: matrix inequalities and an undecorated norm.** `A≤B` between matrices is
   not stated to mean positive semidefinite difference, and `‖·‖` is used without a subscript.
   Elsewhere in the node `‖u‖` is also the Euclidean length of a pair. Repair: "(`A≤B` means `B−A`
   is positive semidefinite.)" and write `‖MI_V−H‖_op` at line 43.

7. **Lines 40–43: the sharpness example does not show its numbers.** Repair: "Here `max f=1` (at
   rays orthogonal to `Q`) and `min f=0`, so `osc f=1`, and `MI_V−H=Q/λ_min` has operator norm
   `1/λ_min`." Add the smallest case: "For a qubit with `ρ=diag(1−λ,λ)`, `λ≤1/2`, and `Q=|1⟩⟨1|`,
   the optimal ensemble is the two rays `√(1−λ)|0⟩±√λ|1⟩` with weights `1/2`. These are the same
   two rays that appear in ⟨1⟩6."

8. **Lines 54–60: "discrete Fourier basis" is used without a formula, and the block floats
   between statement and proof.** Repair: write it as "`u_k=r^{−1/2}Σ_j e^{2πijk/r}e_j`,
   `k=1,…,r`". Note that the construction is the dictionary's *ray map* `F_ρ` applied to the
   uniform ensemble of `I/r` on the `u_k`, so no new idea is introduced. Move the block into the
   proof as the step that proves the sharpness claim (see 2.5).

9. **Lines 67–69: Carathéodory step, two missing clauses.** The step does not say why some
   `c_i>0`, or why the new weights stay nonnegative. Repair: "Some `c_i` is positive, since the
   `c_i` sum to zero and are not all zero. The choice of `t` keeps every `p_i−tc_i≥0` and makes
   at least one of them zero."

10. **Line 75: "continuous image of r²+1 graph points and their nonnegative weights".** Repair:
    "`K` is the image of the compact set (graph)^{r²+1} × {weights `p_i≥0`, `Σp_i=1`} under the
    continuous map that forms the weighted average."

11. **Line 86: "atomic law".** Repair: "a law carried by finitely many rays (an ensemble)".

12. **Line 93: "almost every ray".** Repair: "with probability one under the law, the ray lies
    in `supp σ`".

13. **Line 95: "Mixing two lowest points shows convexity" is too terse.** Repair: "If `μ_1`,
    `μ_2` attain the roof at `σ_1`, `σ_2`, then `tμ_1+(1−t)μ_2` has mean `tσ_1+(1−t)σ_2` and cost
    `tR_f(σ_1)+(1−t)R_f(σ_2)`, which therefore bounds the roof there."

14. **Lines 96–97: "including a lowest one" silently needs a finite lowest law.** Repair: "A
    lowest point of `K` above `σ` is a finite mixture `Σp_iP_i` by ⟨1⟩1. For a convex `φ≤f` on
    rays, `φ(σ)≤Σp_iφ(P_i)≤Σp_if(P_i)=R_f(σ)`."

15. **Lines 104–111: `E` and the inner product on pairs.** `E` is the epigraph. Give that name
    once, and write the set and the inner product as formulas. Repair: "`E={(X,h): X` a state of
    `V`, `h≥R_f(X)}` (the *epigraph* of the roof). On pairs use
    `(A,s)·(B,t)=Tr(AB)+st`."

16. **Line 128: "least eigenvalue `m` of `A`".** The dictionary reserves `λ_low(A)` for this. In
    its clash table `m` is an old name for `λ_min`, and the node also uses `M=max f`. Write
    `λ_low(A)`, and "a ray of an eigenvector of `A` for `λ_low(A)`". (Item 2.3 removes the
    passage altogether.)

17. **Line 130: the second inequality is not justified.** If 2.3 is not adopted, add: "since
    `ρ≥λ_min I_V` on `V` and `A−mI_V≥0`, `Tr[ρ(A−mI_V)]≥λ_min Tr(A−mI_V)`".

18. **Lines 132–133: "(equivalently of K, since only rays are used)".** This adds nothing a
    reader can use. Delete it.

19. **Lines 141–143: the gap identity is stated without its reason.** Repair: "since `P↦Tr(WP)`
    is linear, its average under any law of mean `ρ` is `Tr(Wρ)`."

20. **Lines 148–149: a result proved but never stated.** "On the convex hull of `C(W)` the roof
    is `Tr(W·)+e(W)`" is the most geometric fact in the node: the roof is flat over every contact
    set. It is the link to `rf-flat`. Put it in the statement, or drop it from the proof.

21. **Line 151: "Then `D=MI_V−H≥0`" without reason.** Repair: "since `Tr(HP)=y_H(P)≤f(P)≤M` at
    every ray, in particular at an eigenvector for the top eigenvalue of `H`".

22. **Lines 165–169: the independence of the `r²` rays has no smallest case.** Repair: "For a
    qubit the four rays have Bloch vectors `+e_z`, `−e_z`, `e_x`, `e_y`. These are the corners of
    a tetrahedron, so the projectors are independent, and the mean has Bloch vector
    `(1/4,1/4,0)`. The cost is zero at those four points and positive elsewhere. A law of cost
    zero lives on the four points, and four non-coplanar points with a given mean have unique
    weights, here `1/4` each."

23. **Line 177: "The kernel argument in step ⟨1⟩2 fixes the primal value on the support".**
    Repair: "A law of mean `ρ` on ambient rays lives on the rays of `V` (⟨1⟩2), so the roof is the
    same whether computed in `V` or in the larger space."

24. **Lines 183–184: "a supporting plane from below whose height is a function of X".** Repair:
    "a supporting plane that is not vertical".

25. **Lines 200–205 (Remark "Scalar witnesses"): unclear purpose and an imprecise phrase.**
    "Average eigenvalue `Tr(Wρ)`" is wrong unless `W` and `ρ` commute: it is the expectation of
    `W` in `ρ`. A reader cannot tell why the remark is there. It answers a council item. Repair:
    rewrite it as a smallest example. "Constant cost `f=1`: the optimal `H` are exactly `I_V`.
    Indeed `Tr(HP)≤1` on rays means every eigenvalue of `H` is at most 1, and `Tr(Hρ)=1` at full
    rank forces every eigenvalue to equal 1. The optimal `W` are the `W=cI_V`."

26. **Lines 218–221: "densities `1±h` relative to `μ`".** Repair: "the laws `B↦∫_B(1±h)dμ`,
    i.e. `μ` reweighted by `1±h`".

27. **Lines 224–229: the support argument says the same thing twice and is hard to parse.**
    Repair, replacing lines 225–229 up to "has mass zero": "Every point outside the support lies
    in an open ball of mass zero with rational centre and rational radius in real matrix
    coordinates. There are countably many such balls, so the complement of the support has mass
    zero."

28. **Lines 280–295 (Check): unexplained terms.** "Grid linear programme", "exact tangents",
    "spectral spread", "cap bounds", "intercept" and "active projectors" are not in the reader's
    list or the dictionary. Repair, first sentence: "...compares the least cost over laws on a
    finite grid of rays (a linear programme: nonnegative weights, a linear cost, and the linear
    constraint that the mean is `ρ`) with the exact roof of `z²` and `exp(z)`." Write "spectral
    spread" as "`λ_max(W)−λ_low(W)`".

29. **Lines 304–315: stale and process remarks.** "Proposed dictionary entries" has already been
    merged into dictionary v3 (*Extreme and flat laws*). "Changes after review round 1" concerns
    the review process, not the mathematics. Both belong in `reviews/rf-duality.md`, not in the
    reader's text.

## 2. The statement from the Book

1. **State the dual in its natural form: the roof is the best linear lower bound.** Because
   `Tr X=1` on states, an affine function of the state is linear, `X↦Tr(HX)`. The statement
   should lead with:

   > **Duality.** Under H1–H2,
   > `R_f(ρ) = max { Tr(Hρ) : H=H^† on V, Tr(HP) ≤ f(P) for every ray P of V }.`
   > The maximum is attained. A law of mean `ρ` is optimal exactly when it is carried by the
   > contact set `{P : Tr(HP)=f(P)}` of some optimal `H`, equivalently of every optimal `H`.
   > Every optimal `H` satisfies `0 ≤ MI_V−H ≤ (osc f/λ_min)I_V`, and the constant is sharp.

   The unconstrained form `max_W{Tr(Wρ)+e(W)}` follows in one line (`H=W+e(W)I_V`). It is the
   form an algorithm wants, since it is concave in `W` with no constraint. In the H-form, the
   qubit opening *is* the theorem (`H=2sZ−s²I`). The sentence "its normalisation
   `H=W+e(W)I_V` satisfies `e(H)=0`" (lines 35–36) disappears, and the bound is about the
   variable itself rather than a derived matrix. The weak inequality is one line: integrate
   `Tr(HP)≤f(P)` against a law of mean `ρ`. The node already reaches `H` first in its proof
   (line 135) and passes to `W` afterwards. The statement should follow the proof.

2. **Split the first statement by what each part is about.** Lines 21–53 now hold seven claims:
   graph hull, vertical intervals, largest convex minorant, duality, witness bound with
   sharpness, contact criterion, atom count with sharpness, and ambient non-attainment. One
   organisation that reads as inevitable:
   - *Statement 1 (the roof as a convex function).* `K` is compact and convex; the roof is
     attained; laws of mean `σ` live on `supp σ`; the roof is the largest convex function below
     `f` on rays. (Proof: ⟨1⟩1, ⟨1⟩2.)
   - *Statement 2 (duality at full rank).* The boxed form above, together with "over the convex
     hull of each contact set the roof equals `Tr(H·)`" (item 1.20). (Proof: separation, ⟨1⟩4,
     and the sharpness example of lines 54–60, moved into the proof.)
   - *Statement 3 (counting).* Extreme laws are the finite laws with independent projectors,
     hence have at most `r²` atoms; some optimal law is extreme; `r²` is needed. This puts the
     two "dimension `r²`" results together, which is what the closing remark is reaching for.
   - *Statement 4 (a larger space).* The same value as a supremum, not always attained, with
     the qubit example.

3. **Where full rank enters: one line instead of an eigenvalue argument.** Replace lines 128–131
   by:

   > If `s=0`, then `Tr[A(X−ρ)]≥0` at every ray `X`, hence at every state of `V` by averaging.
   > Since `ρ≥λ_min I_V`, `X=ρ−λ_min A/‖A‖_op` is a state. It gives `−λ_min Tr(A²)/‖A‖_op≥0`,
   > so `A=0`.

   This says what is going on: a vertical supporting plane at `ρ` would be a supporting plane of
   the set of states, and a full-rank `ρ` is an interior point of that set (dictionary, *Face*).
   It also makes the ambient failure of ⟨1⟩6 obvious, since a rank-deficient `ρ` lies on the
   boundary.

4. **Prove one separation lemma and use it twice, deleting the partition argument.** State once,
   before ⟨1⟩1:

   > **Nearest point.** Let `C` be a closed convex set in a real inner-product space of finite
   > dimension and `b∉C`. Let `q` be a nearest point of `C` to `b` and `u=q−b`. Then
   > `u·x≥u·q=u·b+‖u‖²` for every `x∈C`.

   The proof is lines 110–114 of the node, verbatim. Then lines 78–86 (partition into small
   pieces, representatives, mean displacement) become:

   > Let `b=∫(P,f(P))dμ`. If `b∉K`, the lemma gives `u·(P,f(P))≥u·b+‖u‖²` at every ray.
   > Integrating against `μ` gives `u·b≥u·b+‖u‖²`, which is impossible.

   Step ⟨1⟩3⟨2⟩1 then applies the same lemma to `E`. The proof loses about seven lines and one
   idea.

5. **Move lines 54–60 into the proof.** The verification of the sharp witness bound now sits
   between the statement and the proof, where it reads as part of neither. As a proof step it is
   short: the ray map of the uniform Fourier ensemble, and three trace computations. Its qubit
   case is the pair of rays already used in ⟨1⟩6 (item 1.7). That link is worth one sentence,
   since one pair of rays then shows both the sharp bound at full rank and the failure at rank
   one.

6. **Extreme laws: the natural statement is a dimension count, and the node's proof is right to
   avoid it.** The most natural form is "`μ` is extreme exactly when the only bounded reweighting
   `h` with `∫hP dμ=0` is `h=0` with probability one". The independent-atoms form then follows
   because the matrices have real dimension `r²`. Proving the converse in that generality needs
   densities of one law with respect to another (Radon–Nikodym), which is outside the reader's
   list. So keep the node's statement and proof. Add the sentence above as the explanation of
   why `r²` appears in both statements.

7. **The closing remark "Is this the natural form?" is correct but does not answer its
   question.** Each sentence checks. If a positive mixture of two feasible laws is optimal, both
   components are optimal, since cost is linear and each is at least the roof. The contact
   condition picks out the optimal laws. On contacts the cost is a function of the mean, so
   Carathéodory runs in dimension `r²−1` and saves one atom. But the remark does not say whether
   the node's formulation is the natural one, or what would be better. It also uses "face" for
   a set of laws, while the dictionary defines *Face* only for sets of states. Proposed
   replacement:

   > The natural form is the H-form of the dual: the roof at `ρ` is the largest value at `ρ` of
   > a linear function `Tr(H·)` that lies below `f` on rays. That is, the roof is the upper
   > boundary of the intersection of the half-spaces below the graph, and duality says this
   > intersection is attained at every interior point. The laws come in through the contact
   > set. The optimal laws are exactly those carried by it. They form a convex set that is
   > closed under taking components of a mixture, so a law that is extreme among them is
   > extreme in `M(ρ)`. Carathéodory on the contacts produces an optimal law with independent
   > projectors. By the second statement it is extreme, so it has at most `r²` atoms. So both appearances of `r²` are the real
   > dimension of the Hermitian matrices on `V`. The one thing the plane picture cannot give is
   > attainment at boundary points, where the plane may be vertical (⟨1⟩6).
