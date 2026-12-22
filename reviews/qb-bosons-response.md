# `qb-bosons`: what changed when the draft was finished

**Not yet reviewed.** Author of this pass: Claude Opus 5.6, 2026-12-22, on the draft of Claude Opus 5.5
(2026-12-09). There was no review to answer; this file lists the changes and why they were made, so that the
first reviewer can look at them first. The node stays a draft. The old text is in git at commit 753619b.

## Statements and proofs that changed

| Where | What was wrong or weak | What it says now |
|---|---|---|
| Statement 1(d), step ⟨1⟩4 | At $M=N=1$ last-particle rounding is not defined (it needs two particles). | That case is split off; it is trivial by (b). |
| After Statement 1 | Tura et al. (2012), Theorem 1, was quoted without its hypothesis that **all** partial transposes are positive, and the case "$\Gamma^{T_{[1]}}$ of rank at most four" was credited to them; they credit it to Eckert et al. | Hypotheses and credit as in the source. |
| Statement 2(c) | "No linear condition on $G$ singles them out": the trace condition is linear. | The only linear equation all mixtures satisfy is $\operatorname{Tr}\Gamma=1$, up to a factor. |
| Statement 3(b) | Stated for all $N\ge k$; the rounding behind it needs $N\ge2$. | $N\ge2$, with the trivial case $N=1$ said. |
| **Statement 3(d), new** | – | For a quadratic cost at an interior mean, one exact level at one $N\ge2$ forces $C$ to be a multiple of the identity on the plane orthogonal to every contact; at most four points of the sphere allow this unless the cost is affine. Proof: `bo-lift`, Statement 3, and one matrix element. |
| **Statement 4(b), stronger** | Only $L_2<R_f$ was proved off the axis; the gap at $N>2$ rested on numbers. | $L_N<R_f$ at every interior point off the axis for **every** $N\ge2$, from Statement 3(d). Also the closed form $L_2=r_\perp^2/(1+\sqrt{1-\lvert\mathbf r\rvert^2})$. The old proof, through the uniqueness in `rb-bosons` 7.1, was correct for $N=2$ and is now a remark in "On the circle". |
| **Statement 4(c), stronger** | The level was given on the axis only, as a convex hull; no rate. | On the whole cone $0\le R_f-L_N\le(3N-2)(1+r_z)/(4(N-1)(N-2))$, equality on the axis when $4\mid N$, and the limit $\frac34(1+r_z)$ of $N(R_f-L_N)$ at every point of the cone off its lateral surface. |
| Statement 4(c), step ⟨1⟩5 | At the apex $p=1$ and $\mathbf q$ divides by zero; "the laws carried by" omitted the mean. | Apex treated apart; "laws with mean $\mathbf r$". |
| Statement 5(b) | $e_2=2N/(N^2-1)$ was quoted from the *check* of `bo-lastparticle-sharp`, which is not a proved statement. | Proved in three lines (new step ⟨1⟩5). |
| Statement 5(c) | $e_2>0$ for the cat split was read off the table at two values of $N$. | Proved for every $N\ge2$: $e_2\ge1-\int n_y^2\,d\mu>0$ (new step ⟨1⟩6). |
| Prior work | Did not say that the first sentence of Statement 1(d) is the finite-dimensional quantum de Finetti theorem. | Said, with the source. |
| On the circle; "Is this the natural form?" | Followed the old Statement 4(b). | Follow the new one. |

Statements 1(a)–(c), 2 (formula, (a), (b)), 3(a), 3(c), 4(a) and 5(a) were attacked and stand as written.

## The two claims that rested on the numbers

1. *The gap of $n_x^2+n_y^2$ off the axis at $N>2$.* That it is positive is now proved in the draft, at every
   $N$ (not yet reviewed). Its **size** is numerical, except at $N=2$. The limit of $N(R_f-L_N)$,
   $(1-\sqrt{1-r_\perp^2})^2$, is a **sketch**; the node names the two missing steps.
2. *The curves of the figure.* The three for points of the $z$-axis are values of proved formulas (the solver's
   brackets contain them). The two for $n_x^2+n_y^2$ are **numerical**. Nothing here is certified in the sense
   of `CLAUDE.md`, rule 6.

## Citations checked against the accepted nodes

Read by statement and step number: `rb-bosons` 1, 2 (step ⟨1⟩1), 3, 5 (steps ⟨1⟩1 and ⟨1⟩3), 6 (step ⟨1⟩2), 7.1, 8;
`qb-moments` 1 (step ⟨1⟩1), 2, 3 (steps ⟨1⟩1–⟨1⟩2), 4; `fd-fock`, *Lemma on finite symbols*; `bo-gap`, *The gap at
both parities*, steps ⟨1⟩2 and ⟨2⟩1; `bo-lastparticle`, *Keep the last particle* and *Polynomial energy at the
prescribed density*; `bo-lastparticle-sharp`, Statement 4; `bo-lift` 1–3; `bo-twobody` 1–2 (step ⟨1⟩1 of the proof
at fixed density). All say what the node takes from them. In `refs/`, against the text: Eckert et al., Theorem 6.2;
Tura et al. (2012), Theorem 1; Tura et al. (2018), Example E.1; Bohnet-Waldraff et al. (2016), Eqs. (7)–(9), (14),
(25), (33)–(34); Lieb–Solovej, Eq. (2); Chiribella, Theorem 3; Lewin–Nam–Rougerie, Theorem 2.1;
Tóth–Moroder–Gühne, Eq. (10); Tóth–Pitrik, Eqs. (5), (6), (10), (S74); Benavides-Riveros et al., Eqs. (B9)–(B11).

## Code and data

- `src/qubit/bosons/levels.py`: the 279 brackets are now computed in 12 independent parts and merged. Targets,
  particle numbers, solver tolerances and the bracket itself are unchanged. The merge refuses missing or double
  brackets and any axis bracket that does not contain the exact level.
- `src/qubit/bosons/tables.py`: new. It writes `runs/qubit/qb-bosons/tables.md`, stops if the data violate a
  proved bound, and `--check` confirms that the node quotes exactly these numbers.
- `test/qubit/bosons/test_bosons.py`: new tests for the two-boson formula, the matrix element of Statement 3(d),
  the gap off the axis, the bound on the cone, the cat split, and the cover of the level run.
- `src/qubit/bosons/figure.py`: labels moved so that none overlap; nothing else.
- Runs: 279 brackets and 28 roundings; `runs/qubit/qb-bosons/tests.txt` has the test result. The four widest
  brackets (above $10^{-6}$, the widest named in the node) are all for $n_x^2+n_y^2$; they do not affect the
  four decimals of the table.

## Not done

- The node was not built with `bin/roofs-pdf` (that writes outside this node's paths). Checked instead: pandoc
  parses it and Temml, with `print/macros.js`, sets every formula without an error; the figure was looked at.
- No implementation by another provider; no certified (exact) brackets off the axis.
- The limit for $n_x^2+n_y^2$ stays a sketch; the limit for $n_z^3$ on the lateral surface of the cone is open.
