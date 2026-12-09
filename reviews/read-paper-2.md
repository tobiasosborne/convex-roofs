NOT READY

### Round 1 findings and the author's responses

**5. §9 blocker, partly resolved.** Theorem 16 now states the real-matrix hypothesis, uses a single ray at either Bell endpoint and gives the correct complex formula. The Fourier constant, permutation yield and conditional-bit bound check out. I accept the response on formation. “It rises” still suggests consecutive monotonicity. The bound proves convergence, and `bo-schur` 2 proves increase along multiples. The “multiples” sentence later concerns a different quantity, $E_F$.

**6. §10 blocker, partly resolved.** The fixed-interior $C^2$ upper bound, zero-cost example, Gibbs sign, inverse-temperature derivative and two-contact curvature hypotheses are correct. The response on sharpness needs correction in finding 15.

**8. §13 blocker, partly resolved.** Compactness, the counterexample on the line, the boundedness certificate, the cubic and quartic cuts, the open degrees and Proposition 20 are correct. The compact criterion still changes the node's function space (finding 16). Carry “polynomial cost” into the Laraki–Lasserre sentence, or state their full $p/q$ hypothesis with $q>0$ on the set.

**1. §§1–3 major, partly resolved.** Continuity, Fourier summability, support inverses, possible unused contacts and the rim example are repaired. Proposition 3 still confuses two slopes (finding 14). Qualify the abstract's polygon partition by the nonaffine polynomial hypothesis of Theorem 2.

**2. §4 major, resolved on the requested fixes.** The rates now specify interior means and feasibility. Positivity, the constant case, separation and the Taylor bound are repaired. The shortened Theorem 7 needs its degree hypothesis (finding 17).

**3. §§5–7 major, partly resolved.** The chord counterexamples, strict Jensen argument, reciprocal roots, complex Schur price and ball witness are correct. Specify the quotient of the entrywise topology for stopped tails. Later coordinates can oscillate freely as an earlier coordinate reaches the rim.

**4. §8 major, partly resolved.** The two-particle matrix, rescaling, odd occupations, operator lifts, interior limit and pure-target exception are correct. The description of the general quadratic level and the separability attribution still overstate the result (finding 19).

**7. §§11–12 major, partly resolved.** Inverse weights, the positive boost, denominator constraints, ratio hypotheses and table citations are correct. The worked row loses the rescaling, and §11 broadens the rationality claim (findings 19–20).

**9. Status major, partly resolved.** All twelve theory nodes, including `rb-table`, are accepted in `dag.md`. All printed labels agree. The claim that the script generates every label fails (finding 21).

**10. Numbers minor, partly resolved.** The bracket rounds up and the scope and Fig. 3 count are accurate. Keeping example coordinates and coefficients is reasonable. Fig. 2’s chord coordinate comes from the figure script. The two tables remain literal Markdown and the rounded Fig. 1 weights recover the mean only approximately.

**11. Exposition minor, partly resolved.** The worked openings of §§12–13 help. I accept the stated space tradeoffs. Proposition 17 still leaves the touching test unspecified. An upper test has positive semidefinite Hessian. A lower test has a direction of nonpositive curvature.

**12. Sources minor, partly resolved.** The entropy and sphere attributions and most locators are restored. Bakry–Zribi still lacks Eqs. (3.1), (3.2), (3.4), and Pisarenko lacks a local locator.

**13. PDF minor, partly resolved.** The tables stay together. The sign and cooling keys are fixed. Fig. 6 still calls the logarithmic density band a comb.

### New findings

14. **Blocker, Proposition 3.** The scalar $u=\max B_\alpha$ cannot trace a branching planar tree. The cubic triangle already requires three leaves. The tree in `rb-shape` 9 consists of the vectors $b=e^{i\alpha}(u+i f'(\alpha))$.

15. **Blocker, §10.** Quadratic contacts suffice for the half coefficient. The converse and the single-quartic-well rule exceed `rb-analysis` 3–4. Take $g=(1-\cos3\theta)(1-\cos\theta)$. At zero mean the three cube roots require equal weights. Their orders are $4,2,2$, giving coefficient $(1/4+1/2+1/2)/3=5/12$. At $m=-1/2$ only the two quadratic wells carry weight. A dual tilt $b_z=-\tau\log(1/\tau)$ suppresses the unused quartic well and leaves a partition integral of order $\sqrt\tau$ at the other two. The half coefficient survives.

16. **Blocker, §13.** Use the real and imaginary parts of the products and extend $L$ complex linearly, as in `rb-beyond` H3. On $K=\{-1,1\}$ with $h=(1,x+i)$, every nonnegative pair has an interpolated square root. On the paper's real span, $L(g)=\operatorname{Re}g(1)$ gives a moment matrix with rows $(1,1),(1,2)$, yet sends the constant $i$ to zero. For sphere lists also impose the sphere identities and conjugation from H2. Evaluation at the origin on unrestricted polynomials passes every transpose test and assigns zero to $|\mathbf n|^2$.

17. **Major, Theorem 7.** Specify degree at most $k$, $k\ge1$, as in `rb-toeplitz` H2. H1 alone permits $f=\max(0,\cos 2\theta)$. At the centre, uniform density on its zero arcs is optimal.

18. **Blocker, paragraph before Theorem 7.** At $m=1$, $f=0$, the optimal plane $y=z-1$ gives $|q|^2=1-\cos\theta\ne0$ despite affinity.

19. **Blocker, §§8,12.** `rb-bosons` 5 gives an implicit eigenvalue/root calculation in the general case and explicitly leaves an elementary closed form open. Constant diagonals describe rescaled real-condensate mixtures. In physical coordinates even their diagonal is binomial. General symmetric separable states also include the equal mixture of the two circular-mode condensates, with $G=\operatorname{diag}(2,0,2)$ at $N=2$.

20. **Blocker, §11.** `rb-symplectic` 7 proves piecewise rationality for boosts of $\cos3\theta,\cos4\theta$. A boost of $f=1$ gives the affine $t_A$ with no pole. A positive diagonal boost of the entropy gives a constant multiple of $F(c|x|)$ on $z=0$, with a logarithmic term at zero that precludes rationality.

21. **Major, status generation.** The `status.py --check` run exits 0 and reports 39 tied labels, zero changes, one ledger and three untied. Four body labels actually escape replacement (source lines 526, 535, 635, 895). The ledger matches the regex and gets subtracted again.

22. **Minor, shortened proofs.** In Proposition 8 the chord equality condition needs $\hat f_2\ne0$. In Proposition 11 the radial derivative also vanishes at the origin. In Theorem 2's proof, at most one plane through a given contact touches again, since a singleton has none. In Theorem 14, trace one gives $c_0=1$ because $\sum_j a_j^2=1$. The statements of Lemma 1, Theorems 2, 14, 16 and Propositions 8, 11, 12, 20 retain their conclusions. The Poisson moment formula after Proposition 12 uses $\ell\ge0$ and conjugation for negative indices.

**Independent checker.** The path-only copy at `scratch/read-paper-2/check.py` passed all 41 printed values, 2,885 common rows and boundary checks. The largest pairwise difference was $1.86\times10^{-13}$.

**Pipeline layout.** Inspected all 35 pages. Pages 21, 30 and 33 end early. Theorems 6, 7, 16 and Proposition 18 cross pages 10–11, 11–12, 24–25 and 28–29. Fig. 4 separates Theorem 7 from its proof. Page 15 opens with a stray proof square. Inline formulas break across 12–13 (density threshold), 13–14 ($w-m$), 18–19 (Poisson density) and 25–26 (entropy inequality). No clipped display found.
