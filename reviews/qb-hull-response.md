# qb-hull: the author's own attacks, and what is open

Draft of 2026-12-22. No external review yet. This file lists what I tried against each statement, what
broke on the way, and what is left. "Numerical" means floating point: it can refute, it proves nothing.
Outputs are in `runs/qubit/hull/`, code in `src/qubit/hull/`.

## Attacks

| Statement | Attack | Result |
|---|---|---|
| 1(b) | 150 random pure states on 6 random cubics and quartics: find the last plane at `p` and its second contact `q`, then the last plane at `q` (`attack-partners.json`) | 117 states had a clear second contact, and the two slopes agree within 1.2e-7. 33 were set aside because the second contact was closer than 0.35, where this search does not decide |
| 1(b) | A cost that is not differentiable, `abs(z)` | The claim fails there: two hemispheres share a face. So H2 is needed. Said in the node |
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
| 7 | `z^2` and `-z^2` by hand. For random costs, do one-point curves join the ends of the triangle curves in pairs? (`survey.json`) | Yes, in 48 cubics (18 with a tetrahedron) and 24 quartics (14 with one) |

In the survey a first run left the ends of three quartics (seeds 5, 15, 17) unpaired. In seed 17 a curve of triangles
that touches no tetrahedron had been missed. In seed 5 the tolerance for matching two ends was too small (0.254 apart).
I changed the code for both reasons and reran everything. A reader should weigh the "all paired" with that in mind.

## Where a reviewer should look first

1. Statement 3, steps 2 to 6: the factorisation into real factors and pairs, and the multiplicities at infinity.
2. Statement 5, step 4 (degree 3), the only case that uses the list of Statement 3.
3. Statement 6(d), step 5: that `m_i/eps` extends with continuous first derivatives to `eps = 0`.
4. Statement 7: that all the maps are described by polynomials, inequalities and quantifiers, and the use of
   Theorem 4.5 of Curry, Ghrist and Robinson.
5. "At least seven tetrahedra" uses one exact computation, the rank ten in `exact.py`.

## Open

- Whether `nu(k)=(k-1)^2+1` is attained for `k >= 5`. A single pair of degrees `(k-1,1)` cannot reach it.
- A bound on the number of solids in terms of the degree. Only finiteness is proved.
- The full picture for almost every smooth cost (curves of triangles and one-point contacts ending at planes with one
  degenerate contact) is a sketch, called so in the node. So `a_3=a_1+2v_4` is proved only under its stated assumption.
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
