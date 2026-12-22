# qb-hull: answers to the review, the author's own attacks, and what is open

*Erratum (orchestrator, after round 2): under Major 1 below, the remark that the entropy does not satisfy H2 at the product state is wrong; on the sphere it does (`reviews/qb-hull.md`, round 2, minor 1). The node is corrected.*

## Answers to review round 1 (2026-12-22)

The reviewer is the author's own model. Each point was re-derived before it went in.

**Major 1, accepted.** The sentence about costs of `z` only was false. The replacement was checked: for `|s|<1` the
tangent line touches along a whole latitude, so it is the last plane of each of its points by Statement 1(b). I added
the two poles, which the proposed text did not treat (the gradient vanishes there, so the last plane depends on `z`
only), and that the entropy does not satisfy H2 at the product state.

**Major 2, accepted and put into Statement 3.** `nu(j)` is now `(j-1)^2+1` for `j <= 4` and `(j-1)^2` for `j >= 5`, so one
symbol serves every place. The new part is in step 3 of the proof, and step 6 has the sums for the new `nu`.
Khavinson and Neumann, Theorem 1, was read again at the source. Its hypotheses are `p, q` relatively prime and
`n = max(deg p, deg q) > 1`, it counts zeros in the finite plane, and `conj(zeta) = p/q`. All hold: `H` does not factor, so
`p, q` have no common factor. `deg q = n` exactly, as `H` contains `zeta^n eta`. `q` is not zero at a solution. The south
pole is not a zero, by the turn in step 1. The cases, checked again by hand and in integers up to 200
(`attack-bound.json`): `b` or `c` zero; both at least 2; one equal to 1 with `j <= 4` and `j >= 5`; a real factor; sums.
Added beyond the review: Khavinson and Neumann report in §6 that Rhie attains `5n-5` for every `n > 1`, so the largest
finite contact set for `k >= 5` has between `5k-10` and `(k-1)^2` points (15 or 16 for `k = 5`). Rhie's paper was not read, the
node says so, and nothing depends on it.

**Major 3, accepted.** Text and column head changed as proposed. I compared the numbers 25 of 30, 10 of 10 and seed 22
with the reviewer's outputs. `survey.py` now calls the count `ends_found_joined_in_pairs`, adds the number of costs with no
end found, and writes a note on what is missed into `survey.json`. Only the merge was rerun; the search is unchanged.

**Minors, all ten accepted.** 1 opening. 2 the last line of Statement 7 cites the passage marked †, and says that for
smaller degree it is part of the sketch. 3 second equation in the statement, with the remark on the count of ends, and the
sentence on the tree replaced. 4 two rows in the circle table; both counts re-derived. 5 "not affine". 6 `depends`.
7 Ranestad and Sturmfels. 8 one sentence in the statement and its proof in step 3. 9 `g_5` as a squared modulus, checked
by hand. 10 `v` satisfies H2.

**The offered proof of the arcs, taken.** I could derive every step, and it stands after Statement 7, marked †. The three
points named in the task:

1. *The six equations have a smooth curve of solutions.* Sard's theorem is applied to the projection to the space of costs
   of the set of all (cost, point, direction, plane) that solve the equations. This set is smooth of dimension
   `dim P_D + 1`, because the equations are onto in the cost alone. For a cost that is a regular value, the equations are
   onto in the seven unknowns.
2. *Case (ii).* The three further equations are affine in the cost once `alpha` is fixed. The seventh contains the
   coefficient of `s^2 y`, the eighth that of `s^4`, the ninth that of `s^5`, each new, so the nine are independent as soon
   as all derivatives up to order five can be prescribed, which degree five does.
3. *Solutions near a point of T_1 give planes with one contact.* The offered text only asserted this. It needs a lower
   bound on the gap that is uniform in the solution. Give `s` weight 1 and `y` weight 2: the leading part is at least
   `kappa (y^2+s^4)`, and all else has weight five or more. This is step 4. It also shows that the plane is the last
   plane at its contact, which the offered text did not mention and which is needed.

Tested in degree 5 (`attack-arcs.json`, numerical): the ten and the nine conditions have full rank at 500 random points,
and at 299 one-point contacts of 8 random costs the six equations have rank six in the unknowns and the reduced
fourth-order coefficient is positive.

## The author's own attacks

Written before the review. "Numerical" means floating point: it can refute, it proves nothing.
Outputs are in `runs/qubit/hull/`, code in `src/qubit/hull/`.

| Statement | Attack | Result |
|---|---|---|
| 1(b) | 150 random pure states on 6 random cubics and quartics: find the last plane at `p` and its second contact `q`, then the last plane at `q` (`attack-partners.json`) | 117 states had a clear second contact, and the two slopes agree within 1.2e-7. 33 were set aside because the second contact was closer than 0.35, where this search does not decide |
| 1(b) | A cost that is not differentiable, `abs(z)` | The claim fails there: two hemispheres share a face. So the cost must be differentiable. Said in the node |
| 2 | The table, row by row, by hand. The affine cost broke the sentence "the plane is constant in each row but the second" | Corrected |
| 3 | Zeros of 540 random `H` of degrees (2,1), (3,1), (2,2), (3,2) by Newton from 400 starts (`attack-zeros.json`) | Never above `b^2+c^2`. The bound 5 is met for (2,1). Elsewhere the largest count seen is well below the bound. The search can miss zeros (a few counts have the wrong parity), so the counts are lower counts |
| 3 | `g10` checked exactly: squared modulus, ten zeros (`exact.json`) | Holds. That the ten zeros are nondegenerate had only been seen numerically although Statement 6(d) needs it. A proof is now in step 7 |
| 4 | `t_a`, the two and three tetrahedra, the five of `-xyz`, against the general solver (`test_hull.py`) | Agree |
| 4(c) | The sign of the second derivative at the lower end rested on a 30-digit value | Replaced by a two-line estimate |
| 5 | Rank of "value and gradient at the points" in degree 4: 2000 random sets each of five points, of five with four on a circle, of four on a circle (`attack-jets.json`) | Full rank in all. With five points on a circle the rank drops, as the proof says. In degree 3 it drops for four on a circle, which is why degree 3 has its own argument |
| 5(a), degree 3 | Rank of the same map at five zeros of a random `H` of degrees (2,1) | 15 in 20 of 20, consistent with 15 parameters in a space of dimension 16 |
| 5(a), degree 4 | The first text asked for degree 5 when a fixed `f_0` is added | Not needed. The proof works for degree 4, and the statement now says so |
| 6(a), (b) | `z^2 + eps v` with a `v` without symmetry, against a rebit roof computed separately (`test_hull.py`) | The error goes down in proportion to `eps` |
| 6(a) | Existence of the minimum was argued with four points for the cost `v` on `C` | A law that keeps the mean and the average of `v` may need five points. Corrected |
| 6(d) | `g10 + 1e-6 v` for 12 random quartics `v`: predict the tetrahedra from the values of `v` at the ten points, then solve for each (`attack-ten.json`) | All found, 11 to 15 for each cost, each plane under the cost on 40000 points |
| 7 | `z^2` and `-z^2` by hand. For random costs, do one-point curves join the ends of the triangle curves in pairs? (`survey.json`) | Yes for the ends that were found, in 48 cubics (18 with a tetrahedron) and 24 quartics (14 with one). Most curves of triangles that touch no tetrahedron were not found (Major 3) |

In the survey a first run left the ends of three quartics (seeds 5, 15, 17) unpaired. In seed 17 a curve of triangles
that touches no tetrahedron had been missed. In seed 5 the tolerance for matching two ends was too small (0.254 apart).
I changed the code for both reasons and reran everything. A reader should weigh the "all paired" with that in mind.

## Open

- Whether a finite contact set can have `(k-1)^2` points for some `k >= 5`.
- A bound on the number of solids in terms of the degree. Only finiteness is proved.
- The full picture for almost every smooth cost is a sketch, called so in the node. For polynomials of degree at least 5
  the passage marked † proves the form of the sets used in the last line of Statement 7. How the arcs end is not proved
  for any degree, nor is anything for degrees 2 to 4.
- Which finite numbers of contacts below the bound occur for a given degree is not settled.

## Literature not settled

- Sedykh's papers on supporting hyperplanes of generic hypersurfaces could not be obtained. Statement 7 may be a
  special case of relations there. The node says so.
- The zero-state locking argument in Osterloh, arXiv:2501.07084, was not checked and nothing rests on it.
- The two papers of Regula and Adesso in `refs/` were only searched by keyword, and are not cited.
- Fulton's book was read in an Internet Archive copy, §5.3 Corollary 1 and §5.4 Theorem 2 only.

## Proposed dictionary entries

Listed at the end of the node: plane under `f`, contact set, last plane and last slope, nondegenerate contact, Euler
number.

## Passages that a reader from another provider must read

1. The passage marked † after Statement 7, all four steps: written by the reviewer, filled in by the author, one model.
   Step 2 (Sard), step 3 (ii) and step 4 (the uniform bound) most of all.
2. Statement 3, steps 2 to 6: the factorisation, the multiplicities at infinity, and in step 3 the use of Khavinson and
   Neumann, Theorem 1, for `k >= 5`.
3. Statement 5, step 4 (degree 3), the only case that uses the list of Statement 3.
4. Statement 6(d), step 5: `m_i/eps` extends with continuous first derivatives to `eps = 0`.
5. Statement 7: that all sets and maps are described by polynomials, inequalities and quantifiers, and the use of Theorem
   4.5 of Curry, Ghrist and Robinson.
6. The paragraph after Statement 5 on costs `phi(z)` with `phi` convex.
7. "At least seven tetrahedra", which uses one exact computation, the rank ten in `exact.py`.
