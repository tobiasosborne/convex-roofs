VERDICT: ACCEPT

# Review of rb-table — round 1

Reviewer: Muse (muse-wonder-full-1.0). Author: Astra, another provider.
Node: [rb-table.md](/home/tobias/Projects/convex-roofs/nodes/rb-table.md).
Check: [check_rb_table.py](/home/tobias/Projects/convex-roofs/test/rebit/rb-table/check_rb_table.py)
and [check.json](/home/tobias/Projects/convex-roofs/runs/rebit/rb-table/check.json).

No cell states a false claim, so there is no blocker and no major issue.
Every statement number in the table and in the text after it exists, and the cited node proves each cell content somewhere in its statement, its proof or the paragraph after it.
The four columns do record one height for the polynomial rows, but only when the Bosons column means a mixture of condensates.
The finite levels of fixed operators in the example cells are lower numbers, and the node itself says so.
One review mark is now stale and it makes the author checker fail today, so the author must fix that mark before the node is used.
That fix and the other items below are minor, so they need no second round.

## Blockers

None.

## Major issues

None.

## Findings (minor issues and nits)

1. **[minor, mandatory] Lines 28 and 57: the rb-schur review mark is stale, and the author checker now fails.**
Both places cite [rb-schur], Statement 2 with `(not yet reviewed)`.
But `dag.md` now records rb-schur as **accepted**, so the mark is false today.
My rerun stopped with `ValueError: Where the weight sits / Matrices: stale review label`.
All rb-beyond marks still match `dag.md`, because that node is still a draft there.
*Fix:* delete `(not yet reviewed)` after rb-schur in the table cell at line 28 and in the proof at line 57.
Then the author or orchestrator should rerun the checker, because its saved JSON holds the node hash and commit.

2. **[minor] Statement 1, line 19, with the Bosons example cells and the last two rows: the sameness claim needs its scope in one sentence.**
Line 19 says that a plane, a moment list and a mixture of condensates each record the same height.
That is exact for the first two rows and for the polynomial examples.
But the Bosons cells at lines 29 to 31 also give levels of fixed operators, such as $-4$ and $-8$, and those levels are not the roof.
The entropy row uses a truncation and an $N$-pair level that only approach the height.
The sphere row collects four analogues with four scopes, namely quadratics, cubics and quartics, a finite certificate per cost and state, and the $2j$ matrix identity.
The Q.E.D. step at line 91 already separates exact rows from limits and qualifications, so nothing here is false.
*Fix:* add that scope sentence before the table.
Say that exact sameness is for condensate mixtures in the polynomial rows, and that example levels, the entropy row and the sphere row show gaps, limits and analogues as their cells state.

3. **[minor] Four citations point one statement away from the words in their cell.**
At line 27, the gap $|q(w)|^2$ needs [rb-toeplitz] Statement 1, or Statement 4, and not only the duality of Statement 3.
At line 29, the square $(\cos\theta-z)^2$ follows from the tangent plane in the proof of [rb-bosons] Statement 7.1, but that statement itself is about the unique two-body lift.
At line 30, the touching plane and its tangent are not in the text of [rb-closed] Statement 2, although its profile proof gives the bound and [rb-toeplitz] Statement 3 gives the plane.
At lines 30 and 31, the levels $-4$ and $-8$ sit in the paragraph after [rb-bosons] Statement 3, and the proof at line 66 already says computed after Statement 3.
Each cell is true, so only the pointer is imprecise.
*Fix:* add the missing statement number in the first and third cells, and use the words after Statement 7.1 and after Statement 3, or prove the one line in the table proof.
Likewise, the open programme at line 100 rests on the text of [rb-beyond] after its Statement 5, and not on Statements 3 and 5 alone.

4. **[minor] Line 28, Matrices and Certificates cells: two weight sentences need their list and their verb.**
The kernel sentence needs a chosen optimal moment list, because the square at the centre has several optimal lists with different occupied atoms.
For each such list [rb-toeplitz] Statement 4 does give the atoms as the roots of the least monic kernel polynomial, because an optimal dual factor puts a nonzero vector in the kernel.
The Schur sentence also compresses Statement 2 of [rb-schur], where a tail that stops at $\gamma_n$ on the rim has exactly $n$ atoms.
Some cheapest law needs at most three should read uses at most three points, because needs can sound like a lower bound.
*Fix:* say for a given optimal list, say stops at $\gamma_n$, and change needs to uses.

5. **[minor] H1 and the table leave three local meanings to the cited nodes alone.**
The harmonic extension at lines 30 and 31 is never named in H1, although which operator it is decides the numbers $-4$ and $-8$.
The letter $k$ in the entropy Matrices cell is the truncation index $k\ge1$ of [rb-formation] Statement 2, but H1 defines $k$ only for the first two rows.
The sphere row speaks of copies, a transpose and a polynomial basis, while H1 sets up only the disc.
A reader who opens the citations gets each meaning, so this is a self-containment point only.
*Fix:* let the new scope sentence of Finding 2 also name the harmonic operator choice, the truncation index, and the Bloch ball setting of the last row.

6. **[nit] Three wording points, and one checker point.**
At line 66, for the square means the cost $\cos^2\theta$, but a reader can take it as the square face of $\cos4\theta$, so write $\cos^2\theta$ there.
At line 84, [rb-beyond] Statement 2 uses basis functions of degree at most $j$, and not only of degree $j$, and its basis change is a fixed congruence $A\,\Gamma_{2j}^{T}A^\dagger$.
The heights at line 21 are exact values such as $0.6075$ and $-0.90755$, so rounded to six decimal places is true only up to dropped trailing zeros.
The checker reads review marks only inside table cells, so it cannot catch the same stale mark in the proof at line 57.
*Fix:* make those three word changes, and consider extending the checker to the whole document.

## The two standards

Elementary: the node passes apart from Finding 5, because each cell is a short picture or formula and each hard word is defined in the node it cites.
The opening square and its two diagonals give the right first picture, in the register of `rebit/summary.md`.
From the Book: four columns are the right shape for this material, because the same list of moments is a hull section, a matrix, a witness kernel and a condensate mixture.
The one strain is that the Bosons column holds two objects, namely the exact mixture and the level of a fixed operator, and Finding 2 names the fix.

## Checked

1. **Every citation opened.** I read [rb-shape] Statement 1, [rb-toeplitz] Statements 2 to 4, [rb-schur] Statement 2, [rb-closed] Statements 1 to 3, [rb-bosons] Statements 1 to 4, 6, 7, 7.1 and 8 with the paragraph after Statement 3, [rb-formation] Statements 1 to 3, [rb-analysis] Statements 2 and 4, and [rb-beyond] Statements 1, 2, 3 and 5.
Each cell matches its source in content, subject to the pointer points in Finding 3.
I checked in particular that the gap $|1+w^4|^2/2$ equals $1+\cos4\theta$.
I checked that the tangent plane $2z\cos\theta-z^2$ leaves $(\cos\theta-z)^2$.
I checked that $Z\otimes Z$ at the centre and the harmonic levels $-2^{k-1}$ are levels of named operators, while condensate mixtures still pay the roof.
Nothing in the table claims a theorem that no cited node supports.
2. **Review marks against `dag.md`.** My script listed every citation and mark in the whole document.
All cited circle nodes are accepted in `dag.md`, and rb-beyond is not accepted.
So the four sphere cells and the proof and Gaps marks for rb-beyond are still right, and only the two rb-schur marks of Finding 1 are stale.
3. **Heights by my own code.** `bin/light -- .venv/bin/python -I scratch/rb-symplectic-table-review/attack_table.py` solves direct LPs on 8,192 rim atoms.
It uses neither the closed formulas nor `runs/rebit/core/roof.csv`.
All twelve values agreed with the printed heights to at most $9.4\times10^{-7}$, which is the grid excess plus the six-place rounding.
Exact spot values confirmed the grid, since $z^2=0.6075$ and $8z^4-8z^2+1=-0.90755$ at the middle point.
The script also confirmed that all 32 table citations and all proof citations name statements that exist.
4. **Author check rerun.** `bin/light -- .venv/bin/python -I test/rebit/rb-table/check_rb_table.py` fails today only at the stale rb-schur label in Finding 1, and it wrote no file.
As a diagnostic only, `scratch/rb-symplectic-table-review/table_would_pass.py` removed that one table mark in memory and the checker then passed with 7 rows, 32 citations, 12 heights and largest formula error $3.5\times10^{-15}$.
That diagnostic did not edit the node, and I did not restore `runs/rebit/rb-table/check.json` because the failed rerun never rewrote it.

## Is this the natural form?

Yes for the table itself, because one row per question and one column per language is how a reader will actually compare the nodes.
The natural repair is also small.
The scope sentence of Finding 2 would let the Bosons column keep both of its objects without blurring them.
A fifth column for fixed-operator levels would be more machinery than this one-table node needs.
