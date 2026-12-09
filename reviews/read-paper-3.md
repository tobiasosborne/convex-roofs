NOT READY

**Blockers 14, 15, 16, 18, 20 resolved.** Proposition 3 uses the vector $e^{i\alpha}(\max B_\alpha+if'(\alpha))$. Quadratic contacts suffice for the half coefficient. The moment rule uses real and imaginary parts, complex extension, sphere identities and conjugation. The affine rim example gives a nonzero gap. Rationality is restricted to the boosted cubic and quartic cosines.

**19 partly resolved.** Rescaling, separability and the §12 example are correct. “For a quadratic cost the node computes the level ([rb-bosons]{.node}, Statement 5; **accepted**):
explicitly where two neighbouring occupations suffice and by radicals at $N=2$; otherwise only
implicitly, as a maximum over two real fields of the lowest eigenvalue of a tridiagonal matrix (an
algebraic system).” Statement 5 assumes its square extension. At $N=2,m=0$, $Z\otimes Z$ and $Z\otimes Z+Y\otimes Y$ have the same circle cost and levels $-1$ and $0$. Replace the sentence with “For the square extension of a quadratic cost ([rb-bosons]{.node}, Statement 5; **accepted**), two neighbouring occupations give an explicit level in part of the disc, and radicals suffice throughout at $N=2$. Elsewhere in the open disc the node maximises a lowest eigenvalue plus a linear function of the two fields.” In “An elementary closed form at general $N$ is open.” replace “is open” with “remains open here”.

**Majors 17 and 21 resolved.** Theorem 7 assumes degree at most $k$, $k\ge1$. All twelve theory nodes are accepted. `status.py --check` exited 0 with 43 tied, zero changed, one ledger and zero untied. All four mismatch tests exited 1.

**Remaining sentence edits**

- Fig. 1. “The printed numbers are the weights, rounded: they add up to 1 and their weighted mean is $m$.” Replace “their weighted mean is $m$” with “their weighted mean approximates $m$”. The printed triangle gives $0.350478+0.199878i$.
- §1. “Numerical checks are floating-point, never
proofs; every number names its file in `runs/rebit/`.” Fig. 2’s chord coordinate comes from its drawing script. Delete “; every number names its file in `runs/rebit/`”.
- §4. “At an interior point Theorem 2 gives a plane under the curve that touches the roof.” Theorem 2 requires actual degree at least two. Append “ for a nonaffine cost, while $y=f$ works for an affine cost” before the period.
- §4. “Neither reaches the rim: a density prepares no rim point, and a grid prepares only the rim
points on it.” A grid prepares its vertices. Replace “Neither reaches the rim: a density” with “A density”.
- Proposition 17. “Wherever it has a second
derivative,
$$
D^2R_f\succeq0,\qquad\det D^2R_f=0,
$$
the homogeneous Monge–Ampère equation; with the rim values it characterises the roof among
continuous convex functions by touching tests, also across the sides of flat pieces: a twice
differentiable function that touches the graph from above has a positive semidefinite Hessian at the
point of contact, and one that touches from below has a direction of nonpositive second derivative there.” Replace “by touching tests” with “by touching tests in the open disc”. For the zero roof, $1-z^2-x^2$ touches from above at the rim with Hessian $-2I$.
- §13. “A double lowest eigenvalue lets a whole circle of pure states carry an optimal preparation; on the
rebit that happens only for an affine cost.” Replace “A double” with “In the open ball, a double”. At a pure target only its point mass is feasible.
- §13. “This rules out the four-copy test only: whether some
other finite semidefinite programme describes the sphere moments of degree four or five is open.” Replace “is open” with “is left open by the cited results”. The node qualifies this.
- §14. “The roofs of the five example costs at 577 states were computed by three
implementations sharing no code, each value bracketed by a preparation above and
a plane below.” Replace “each value bracketed” with “each interior value bracketed”. All 240 core rim rows use the point mass for both bounds. Neon returns no rim plane.
- §14. “**Reviewed.** [rb-setup]{.node}, [rb-toeplitz]{.node}, [rb-shape]{.node}, [rb-schur]{.node}, [rb-closed]{.node}, [rb-real]{.node}, [rb-bosons]{.node}, [rb-formation]{.node}, [rb-analysis]{.node}, [rb-symplectic]{.node}, [rb-table]{.node} and [rb-beyond]{.node} are **accepted** in `dag.md`: an independent reviewer from another model provider accepted the proof and its minors were applied.” Delete “ and its minors were applied” in the generator. Round-two minor 1 of `rb-beyond` still applies to its opening. Delete the now-dated sentence “**This paper itself** had two independent readings (both not ready); this is its third version, not yet read again.” there too.

**Earlier findings.** 1, 3, 5, 6, 7, 12 and 22 are resolved, including the abstract, stopped-tail topology, formation convergence, Bakry–Zribi locators and 22’s chord condition, radial derivative, singleton, trace normalisation and negative Poisson moments. Laraki–Lasserre 3.2(a) applies with denominator one and the containing-ball certificate. Items 2, 4, 8–11 retain the exceptions above. Both tables remain literal Markdown. The checker passed 41 printed values, 2,885 common rows and boundary checks. Maximum pairwise difference $1.859\times10^{-13}$.

**Pipeline layout (13).** Inspected all 35 rendered pages. Pages 11–12 print three lines twice, beginning “which needs an affine cost”. Figure 4 now precedes Theorem 7. Figure 6 now labels the log-density band but separates Proposition 12 from its proof on p. 18. Figure 8 appears inside §11 on p. 30. The formation table loses its headings across 26–27, and the §12 header sits alone on p. 31. Propositions 11, 12, 17 and 18 split across 16–17, 17–18, 27–28 and 28–29. The $P(\theta)$ formula splits across 2–3. The final step label disappears across 9–10. No clipped display found.
