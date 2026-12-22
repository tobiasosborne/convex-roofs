<!-- Reader's note of track prior, wave 8, kept as evidence. The verdicts that count are in wave-08.md; where the two differ, wave-08.md holds. -->

# Item 1: equal values of functions on preparations

Literature reader (Claude Opus 5.6), 22 December 2026. Not reviewed. Statements of `explore/book/equal.md` and `balanced.md` Section 1.
**[read]** = opened, statement read in the source (proof where said). **[reader]** = my own short deduction, checked by nobody.
Notation: `F = (f_1, ..., f_d)`, `r` the rank of `rho`.

## Verdicts

| Statement | Verdict | Source |
|---|---|---|
| (a) complex, two functions | **corollary of** a printed theorem, with fewer states than ours | Kumar and Wolf, arXiv:2607.23066, Theorem 1 |
| (a) real, one function | **corollary of**, with `r` states | Yamabe and Yujobo 1950, Theorem |
| (a) quaternions, four functions | **not found** | |
| (a) general form: `X` compact, half-space sections without low holes | **not found** (the sphere is Borsuk-Ulam) | |
| (b) complex, two functions, `r` prime (2, 3, 5, 7, ...) | **known** | Kumar and Wolf, Theorem 1 with rank 1; Basu and Kundu, arXiv:2207.13302, Theorem 1.1(a) |
| (b) one function, every `r`, real or complex | **known** | Yamabe and Yujobo; Kumar and Wolf, Prop. 4 |
| (b) complex, two functions, `r` not prime (4, 6, 8, 9, ...) | **not found**, neither proof nor counterexample | |
| (b) quaternions, four functions, `r >= 3` | **not found** | |
| (c) two expectation values, `r` pure states | **corollary of** | Damm and Fassbender, arXiv:1910.08813, Prop. 13(b) |

Nothing found contradicts our statements. The main consequence: **the complex theorem "two costs at once" cannot be called new.** What was not
found in print is the general form for a compact set `X`, the quaternionic case, and the direct proof (partition of unity and Brouwer).

## 1. The key paper: Kumar and Wolf 2026 [read: Section 2 with proofs]

N. Kumar, M. M. Wolf, "The Ruskai-Audenaert conjecture & equipartitions of positive operators", arXiv:2607.23066v1, 25 July 2026.
`refs/kumar-2026-ruskai-audenaert-equipartitions-2607.23066/paper.txt`.

**Theorem 1** (lines 254-262; formula written separately): for `P >= 0` on a finite-dimensional complex space, `f : Herm(H) -> R^k`
continuous, `n` prime, `rank P <= rn`, there are positive `P_1, ..., P_n` of rank at most `r` with `P = sum P_i` and `f(P_1) = ... = f(P_n)`,
if `r = n^a q` with `q` coprime to `n` and `k <= 2(n^(a+1) - 1)/(n - 1)`.
Quotation, line 254: "Theorem 1. Given an operator P >= 0 on a finite-dimensional complex Hilbert". Line 269: "(i) r = 1 and n prime leads to k <= 2."
(In the file the signs are printed as `≥` and `≤`.) Here `r` is their rank bound, not our rank.

**Gives (b) for prime rank** [reader]. Work in the support of `rho`, of dimension `n = r` prime. Take `P = rho`, rank bound 1, and
`f(P) = F(P/tr P)`. Their parts are `P_i = rho^(1/2) Q_i rho^(1/2)`, `Q_i` orthogonal rank-one projectors (Lemma 1, lines 194-226), so
`tr P_i >= lambda_min(rho) > 0`; `f` is continuous on the compact set of such `P_i` and extends to all of `Herm(H)` by Tietze.
The result is an orthonormal basis `e_i` with `F` equal at all normalised `rho^(1/2) e_i`. This is statement (b) word for word.
For `n = 2` they give the same argument as `equal.md`: the "toy example", lines 164-178, chords and Borsuk-Ulam.

**Gives (a) for every rank** [reader]. Let `n` be the smallest prime `>= r`. Embed `C^r` in `C^n`, extend `F` continuously to the pure states of `C^n`
(Tietze), and apply the above to `(1-eps) rho + eps (projector on the complement)/(n-r)`. Let `eps -> 0` and pass to a
convergent subsequence of the `n` states and weights. The limit prepares `rho`, and `F~` is equal at all `n` limit states. Those with positive weight lie
in `C^r`, where `F~ = F`. So `n` pure states suffice, and `n < 2r` (Bertrand). Our note has `r^2` from Caratheodory. The paper does not state this.

**What else is there.**
- Corollary 4, lines 346-359: `rho` is an equal-weight mixture of `N` pure states with one continuous `g` equal on them, if `N >= rank` is prime or `g` is linear.
  This is the case "trace and one cost". We do not have it: equal weights and equal entanglement at once, for prime `N`.
- Proposition 4, line 374: "Proposition 4 (Balanced ONB)": one continuous function, an orthonormal basis in every dimension, by Yamabe and Yujobo on the real span.
- Corollary 3: `n` prime, two `n`-level systems: `n` equal-weight parts of rank at most `n` with equal marginal spectra and two more functions equal.
- The authors leave composite `n` open, lines 371-372: "While we do not know to what extent the restriction to prime n in Cor.3 or the nonlinear case of
  Cor.4 is necessary, the following implication is an example".

**Difference from ours.** Complex only. No convex hull of a fibre, no general `X`, no failure for three functions, no prescribed values, no roofs or
entanglement. Proof by equivariant cohomology of the flag manifold, not by Brouwer. No citing papers found (Semantic Scholar, 22 December).

## 2. The topological input: Basu and Kundu [read: introduction with proof of Theorem 1.1, Theorem 5.4 with proof]

S. Basu, B. Kundu, "The index of equidimensional flag manifolds", arXiv:2207.13302v2; Mathematika 71 (2025) e70001, doi 10.1112/mtk.70001 (journal version not opened).
`refs/basu-2022-index-flag-2207.13302/paper.txt`.
- **Theorem A** (Theorems 5.4 and 5.17): the index of the space of `p` orthogonal `n`-planes in `C^(pn)`, `p` an odd prime, under cyclic shift. For `n = 1` it is
  `(u v^(p-1), v^p)`. Quotation, line 1046: "Theorem 5.4. Suppose that p ∤ n. Then the index of FnU is given by the formula".
- **Theorem 1.1(a)**, lines 78-81 (formula checked on the page image): for at most `2 (p^(a+1) - 1)/(p-1)` continuous real functions of convex bodies and a convex body `C`, there are `p` mutually
  orthogonal `n`-planes (`n = p^a q`) such that every function is equal at the `p` projections of `C`. Quotation, line 79: "For every proper convex body C ⊂ Cpn , there exist p mutually orthogonal".
- For `n = 1` this allows **two** functions. With `C` the unit ball, the projection to a line is the disc in that line, so any continuous function of the line is allowed (Tietze) [reader].
- This contains the qutrit sketch of `equal.md`, Section 3, and settles its loose end on primes `r >= 5`: the class `x^(r-1)` does survive.
- [reader] One step to look at if the result is used as an input: (5.2) says that the kernel of `H*(BN) -> H*(flag manifold / C_p)` is the *ideal* of the Chern classes, justified in one sentence by transgression.
  For `p = 3` this is clear by degrees. For larger `p` secondary operations must be excluded; I convinced myself that they are, by symmetry weights, but did not write it out.

**The earlier paper is weaker for us.** Basu and Kundu, "The index of certain Stiefel manifolds", arXiv:2103.02500v2, J. Fixed Point Theory Appl. 2024, doi 10.1007/s11784-024-01136-5 **[read, Section 5 with proofs]**.
`refs/basu-2021-index-stiefel-2103.02500/paper.txt`. Theorem 5.7 A2 (line 1019): for `f : S(C^l) -> R^m` and an odd prime `p` with `l >= (floor(m/2)+1)(p-1)+1`, `p` orthonormal vectors with equal `f`.
For `m = 2` this needs `l >= 2p-1`, so not a full basis: it does not use that our functions ignore phases. B2 is the quaternionic version; for `m = 4`, `p = 3` it gives three orthonormal
vectors in `H^4`, not in `H^3`. So the quaternionic case of (b) is **not** covered. On composite numbers, line 914: "significantly weaker results for prime powers, and no results for non prime powers."

## 3. One function: Yamabe and Yujobo 1950 [read, with proof]

"On the continuous function defined on a sphere", Osaka Math. J. 2 (1950) 19-22, doi 10.18910/4429, open copy from Osaka University. `refs/yamabe-1950-continuous-function-sphere/paper.txt` (rough OCR).
Theorem, line 182: "THEOREM. For a continuous function /(#) on SH, there exist (n + I)" points, line 183: "perpendicular to one another on Sn such that" `f` is equal at all of them.
- Gives `d = 1` with exactly `r` states: apply it to `t -> f(rho^(1/2) t / |rho^(1/2) t|)` on the real unit sphere of `K^r`, in a real basis. An orthonormal real basis is one of `K^r` too. Works over `R`, `C` and quaternions [reader].
- Every `r`, no primes: the proof is by induction on the dimension with separating sets, no cohomology. It is the only method seen that does not care about primes.
- The "recalled, not checked" in `equal.md` can be removed for this item.

## 4. Is (b) false for some `r`? Counterexamples of Knaster type

No counterexample for orthonormal bases was found.
- Knaster's question: `m = d-k+1` given points on `S^(d-1)`, a map to `R^k`, a rotation making the values equal. Karasev and Volovikov, arXiv:0905.2047 **[read: introduction]**, say it
  fails for certain point sets for every `k > 2`, for `k = 2` and `d >= 5`, and for `k = 1` and `d >= 67`. These are special sets, not orthonormal bases.
- Kashin and Szarek (author's copy) and Hinrichs and Richter (copy at kam.mff.cuni.cz) **[read: introductions]** both list the orthonormal case, one real function, as a positive result.
- Real spheres are no guide to two functions on complex lines: over the reals two functions already fail on bases (`equal.md`, Section 1).
- H. Tan et al. 2026, "Counterexamples to the Knaster problem in all remaining dimensions", Zenodo **[abstract only]**: `n` linearly independent points, one polynomial. Not orthonormal, by Section 3.
- [reader] For `r` not a prime power, a proof that uses only the permutation symmetry of the basis probably cannot work, since equivariant maps then tend to exist (see the remark of Basu and Kundu above).
  That would not be a counterexample: such a map need not come from one function of a single state. So `r = 6` is a real question, and `r = 4, 8, 9` are the cases where the cohomological method has a chance.
  The numerics of `equal.md` (`r = 4`, 20 of 20 solved) point to yes for `r = 4`.

## 5. (c) Two expectation values with `r` pure states

- Damm and Fassbender, arXiv:1910.08813, Prop. 13(b) **[read, with proof]**, `refs/damm-2019-simultaneous-hollowisation-1910.08813/paper.txt`, line 585: "(b) There exists a unitary matrix V ∈ Cn×n such that V ∗ AV and V ∗ BV are hollow,".
  Apply it on the support to `rho^(1/2)(A - tr rho A)rho^(1/2)` and the same for `B`; the vectors `rho^(1/2) V e_i` are the `r` states. This is as in `prior-work-A.md`, Section 2.
- Second route [reader]: the recursion in the proof of Kumar and Wolf's Corollary 4(2), with `f(P) = (tr PA', tr PB')`, `A' = A - tr rho A`, `B'` alike. The values add up to 0, so equal means 0. Two linear functions are always allowed, so it runs through the prime factors of any `r`.
- **Fillmore 1969: be careful with the credit.** Not opened (closed). Damm and Fassbender credit to it the zero diagonal by *unitary* similarity (line 97: "This result has been proven in Fillmore (1969) [13]").
  But C. de Seguins Pazzis, arXiv:1207.0631 **[read: introduction]**, credits to it a statement about plain *similarity*: a non-scalar matrix is similar to one with diagonal `(tr A, 0, ..., 0)`
  (`refs/deseguinspazzis-2012-diagonal-similarity-class-1207.0631/paper.txt`, line 58: "This was proved independently by Fillmore [2] for complex numbers, and"). Similarity alone does not give our count.
  Until the original is seen, cite Damm and Fassbender Prop. 13(b) / Cor. 14 for the unitary statement. `BOOK.md` line 90 should be changed accordingly.
- Not found: the pattern one, two, four with exactly `r` states as one statement. For decompositions without the count see `prior-work-A.md` (Weis and Shirokov, Leka and Petz).

## 6. (a) in other vocabulary: searched, not found

- *KKM and balanced sets.* Musin, arXiv:1512.04612, Theorem 4.1 and Cor. 4.1 **[read: statements]**: points `v_1..v_m` in `R^n` and a cover `F_1..F_m` of a ball, not contractible on the boundary: some sets with a common
  point have their `v_i` balanced around the centre of mass. Same type of conclusion (a centre in the hull of points with a common value). It needs a boundary condition of degree type between
  ball and target; I see no way to get (a) from it, since our values live in `R^d` and our points in a much larger space.
- *Central points and waists.* Karasev, arXiv:1011.1802, Theorem 1.1 **[read: statement]**: one fibre meets all large faces of a simplex. Not the hull of a fibre. Crabb, arXiv:2302.14492 **[skimmed]**: reproves it; hulls appear only for images.
- *Connected level sets* (Hausdorff-Toeplitz proofs of Lyubich and Markus, Hiriart-Urruty and Torki): only seen as cited; about quadratic forms, not continuous functions.
- *Quantum side* ("equal entanglement", "flat", "equally entangled ensemble", more than two qubits): only Kumar and Wolf, who do not mention entanglement measures.
- *Economics* (splitting a belief into posteriors with equal value): nothing.

## 7. Needs a library copy

1. **M. C. Crabb, J. Jaworowski, "Theorems of Kakutani and Dyson revisited", J. Fixed Point Theory Appl. 5 (2009) 227-236, doi 10.1007/s11784-008-0099-9.** No open copy (publisher, OpenAlex, Semantic Scholar, author pages, web).
   I could not see any theorem number, so I cannot name one. Look at **the complex analogue** (the theorem announced in the abstract after the result on stable cohomotopy Euler classes) and **the complex version of Dyson's theorem**.
   Abstract, as given by the Consensus index: "A complex analogue is also proved and applied to establish a complex version of Dyson's theorem." Questions: how many real functions, how many orthogonal vectors, must the dimension be a prime or
   prime power, are the functions on the sphere or on complex lines. If it treats bases of `C^n` for all `n`, it would settle (b) for composite `r`. Neither Kumar and Wolf nor the two papers of Basu and Kundu cite it.
2. The same authors, "Aspects of the Borsuk-Ulam theorem", J. Fixed Point Theory Appl. 13 (2013) 459-488, doi 10.1007/s11784-013-0130-7. Cites item 1; look for a restatement of its complex theorem.
3. P. A. Fillmore, "On similarity and the diagonal of a matrix", Amer. Math. Monthly 76 (1969) 167-169. Question: is the unitary statement (trace zero, zero diagonal) in it.
4. C.-T. Yang, "On theorems of Borsuk-Ulam, Kakutani-Yamabe-Yujobo and Dyson, I", Ann. of Math. 60 (1954) 262-282. Basu and Kundu credit the orthonormal basis theorem to it. Low priority, Section 3 suffices.

## 8. Searches

Web searches (about 20) on: the title of Crabb and Jaworowski; Kakutani for unitary frames; flag manifolds and Borsuk-Ulam; hull of a fibre or level set (three wordings); KKM and extreme points; waist and central point; Knaster for bases and complex
projective space; Hausdorff-Toeplitz by connectivity; quaternionic flags; equal-entanglement decompositions (three wordings); belief splitting; Fillmore. arXiv API: Knaster, Kakutani and Yamabe, Dyson, unitary frames, complex Stiefel, flags, all Crabb.
Consensus: two searches of 40. Citing papers through OpenAlex and Semantic Scholar: Crabb and Jaworowski 2009, both papers of Basu and Kundu (this is how Kumar and Wolf was found).
Not opened: Kakutani 1942, Dyson 1951, Yang, Bourgin, Floyd 1955, Makeev's papers, Volovikov 1992, Chen 1998, Nath and Nath 2024 (the case `n = 2` in Kumar and Wolf), Au-Yeung and Tsing, Lyubich and Markus. Scite refused (needs a paid plan).

## 9. What to change in the notes

1. `equal.md`, "Known before": for complex states and two functions cite Kumar and Wolf, Theorem 1 (and Basu and Kundu for the topology). Say what is ours: a short proof without cohomology, the general form for a compact `X`, quaternions, the counterexamples, the prescribed means. For these say "not found in print", not "new".
2. `equal.md`, Section 3: `r` states for `d = 2` and prime `r` is known, not a sketch. Open cases: `d = 2` with `r` composite, `d = 4` with `r >= 3`.
3. "Number of states": for `d = 2` the smallest prime `>= r` replaces `r^2`, once the limit argument of Section 1 above has been checked.
4. `BOOK.md`: credit for the count in (c) as in Section 5.
