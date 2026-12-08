# Attack on al-entropic (wave 3) — Opus 5.5 attacker

## Unfinished

Stopped at about 12:00Z on the orchestrator's order (the wave is paused for Claude quota). Here is
what is missing:

- **My own numerical checks were not written or run.** The planned scripts in
  `scratch/attack-al-entropic/` do not exist. They were: (i) a qubit solver independent of the
  author's (full three-component witness, general ρ, roof from the rf-duality dual on a sphere
  grid); (ii) a qutrit solver for phase-invariant costs at diagonal ρ, reduced exactly to the
  uniform law on the population simplex; (iii) the counterexample of finding F1 below, run
  numerically. Every finding below is therefore by hand, not numerical.
- I did not compute the true constant `c_-` for the check's smooth cost (the grid gave 1.2, at the
  north pole), and did not check Statement 2(c) numerically.
- I checked the novelty line only against the local Carlier et al. paper. I did not search for
  prior work on entropic regularisation under moment constraints (the I-projection / exponential
  family literature).
- **Incident:** I reran the author's script `test/al-entropic/check_al-entropic.py` (77 s,
  failures 0). It rewrites the three files in `runs/al-entropic/`. The only difference was the
  commit hash on line 1 (8c8628a instead of d7c8ef8); every number was identical. I restored all
  three files at once with `git show HEAD:<path> > <path>`, and `git status` on `runs/al-entropic`
  is clean again.

## Findings, most severe first

**F1 (false, in the prose and in the closing remark; no numbered Statement is affected).** The
paragraph after Statement 4 and the remark "Is this the natural form?" say that in identity 4(a)
the free-energy term "gives the rate" and the relative-entropy term is "the selection problem".
They also say the coefficient of τ ln(1/τ) is "half the number of real directions in which the gap
rises quadratically". Both claims fail when the contact set mixes dimensions.

Counterexample (by hand, not yet numerical). Take a qutrit, ρ = diag(0.5, 0.3, 0.2) and
c = (1/3, 1/3, 1/3). Take the phase-invariant cost
`f(x) = min(A|x − c|², B·min_i(1 − x_i))`, where `x` is the vector of populations `|z_i|²`. Then
f ≥ 0 and f vanishes on the three basis rays and on the torus x = c. So R_f(ρ) = 0 and H = 0 is an
optimal witness. A law of mean ρ must put weight t ≥ 0.4 on the basis rays, because
λ_min = 0.2 ≥ (1−t)/3. Near an isolated nondegenerate contact the gap rises quadratically in
4 real directions, which costs 2·τ ln(1/τ) per unit mass. Near the torus it rises in 2 directions,
which costs 1·τ ln(1/τ) per unit mass. So the excess should be about (1+t)τ ln(1/τ) with t = 0.4,
that is **1.4 τ ln(1/τ)**. The free-energy term −τ ln ∫e^{−f/τ}dν is about 1·τ ln(1/τ), because
the torus dominates the partition function. Then τ D(p_τν‖p_Hν) carries the remaining
0.4 τ ln(1/τ): the second term is not O(τ). The coefficient 1.4 also depends on ρ and is not half
an integer. The limit law should be weight 0.6 on the torus (uniform phases) and 0.4 on the basis
rays e1, e2 with weights 0.75 and 0.25. To be confirmed numerically (item (iii) above).

Fix: restrict both claims to contact sets of one dimension, or to isolated contacts.

**F2 (gap in elementariness; a shorter proof exists).** Statement 3(c) rests on Prokhorov's
theorem, which the node uses without proof. The remark there also says compactness "also follows
from the Riesz representation", which is not enough on its own: separability and a diagonal
argument are needed too. Prokhorov can be avoided entirely, using only finite-dimensional
compactness and rf-duality, as follows.

- Fix a continuous g and ε > 0. Let μ_ε be an optimal ensemble with at most r²+1 atoms for the
  cost f − εg (rf-duality, St. 1(c)).
- Then ε∫g p_τ dν ≤ ∫f p_τ dν − R_{f−εg}(ρ). The first term tends to R_f(ρ) as τ → 0 by
  Statement 3(a). Hence limsup_τ ∫g p_τ dν ≤ (R_f − R_{f−εg})/ε ≤ ∫g dμ_ε.
- Along ε → 0, the atoms and weights of μ_ε have a convergent subsequence, with limit an ensemble
  μ_0 of mean ρ. Since ∫f dμ_ε = R_{f−εg} + ε∫g dμ_ε → R_f, μ_0 is optimal.
- So every limit point of ∫g p_τ dν lies between the least and the largest value of ∫g over the
  optimal laws. This gives "every limit is optimal" and "convergence when the optimal law is
  unique" with no measure-theoretic compactness.

Only "such limits exist" still needs Prokhorov; drop it or state it as a cited fact.

**F3 (citations).** The node cites "rf-duality, Statement 1" for an optimal ensemble with at most
r² rays, for the optimal witness and for the contact criterion. In rf-duality:

| What the node uses | Where it is in rf-duality |
|---|---|
| Attainment | Statement 1(c), with r²+1 rays |
| At most r² rays | Statement 5(b) |
| Optimal witness with e(H) = 0 and contact criterion | Statement 3 and 3(a) |

The wrong number appears in the header, in Statement 3 step ⟨2⟩1, in Statement 4 (twice) and in
Statement 5 step ⟨1⟩3.

**F4 (nit; the claim about the open problem is inaccurate).** The conjecture remark says "the
missing step is a proof that K_τ stays bounded". Counterexample: one qubit, f = k·min dist² to the
three rays Q_x, Q_{−x}, Q_y, at ρ = (I + 0.3X)/2. The optimal law is unique
(0.65 Q_x + 0.35 Q_{−x}), so p_τν converges to it by 3(c), and the conjecture predicts it
correctly. But the mass near Q_y must tend to 0, which forces y_{K_τ}(Q_y) → −∞. So K_τ is
unbounded, by a heuristic estimate of order ln(1/τ), while the conjecture holds. The heuristic's
claim that "weights a_i e^{y_K(Q_i)} are exactly the minimiser" fails when the minimiser has a
zero weight. The conjecture itself is correctly marked open, and nothing in the node rests on it.

**F5 (nit).** Statement 2(a), step ⟨1⟩1 says that if μ = qν then ∫q ln q dν is finite. It is only
bounded below by −1/e and can be +∞. The inequality is then trivial, so nothing breaks.

**F6 (standards / nit).** Several labels and phrasings in the check and its output do not match
the node:

- The check paragraph and the runs file write `D = Rtau − Rf` for the excess. This clashes with
  the dictionary's D(·‖·), the relative entropy, which the same paragraph also uses.
- The runs file labels "3(a) bound", "3(b) bound" and "H5 constant" are stale. They are in fact
  Statement 4(c), Statement 4(d) and c_−. I checked by hand that 5.223e-3 is the 4(c) bound with
  A = 6.333, and 3.545e-3 is the 4(d) lower bound with c_− = 1.2, k = 2.
- The script docstring numbers the statements differently from the node ("Statement 1" for the
  dual, "Statement A").
- The opening sentence "twice as large for a cost with a corner as for a smooth cost" is true only
  for isolated nondegenerate contacts. The band z², a smooth cost, has coefficient ½, not 1.

**F7 (standards / nit).** Statement 5(b) says the two costs "have the same roof". Their roofs
differ as functions, since R_f = f on rays. What they share is the roof value 0 at I/2, the
contacts and the optimal laws. The text should say so.

## What I verified by hand (each holds)

- **St. 1(a),(b):** simplex volume, cap mass h^{2(r−1)}, conditional mean (r−1)h²/r, cap mean
  (1−h²)Q + h²I/r.
- **St. 2(a)–(c):** the bound of step ⟨1⟩4 including the choice h² = λ_min/2, and the field bound
  constant 2(r−1)/(rλ_min)·[osc f + (r−1)τ ln(2/λ_min)].
- **St. 3(b):** κ solved exactly from the eigenvalue inequality; κ ≤ 1 ⇔ h² ≤ rλ_min. The radius
  condition is exactly the positivity of ρ⁻, and that is what the proof uses. For
  h² > rλ_min, a smeared law has least eigenvalue ≥ h²/r > λ_min.
- **St. 3(a):** the mixture with weights (1−κ, κ) is legitimate since κ ≤ 1, and the bound follows.
- **St. 3(d):** the optimal h, τ_0, and the τ² coefficient 8(r−1)²(1−rλ_min)osc f/(rλ_min L²).
- **St. 3(e)(i):** 2(r−1)(2r−3)! = (2r−2)!, so the leading constant 2(r−1) is sharp at I/r.
- **St. 3(e)(ii):** ∫e^{−tv} density ≤ (r−1)/t, then t = 1/λ_min.
- **St. 4(a)–(d):** identity (a) via Tr(Hρ) = R_f; the mixing algebra of (b); A and the τ range of
  (c); ‖w‖² = d²/(1−d²); the Γ-integral (r−1)!(τ/c_−)^{r−1} of (d).
- **St. 5(a):** Z, the closed form, and the tail bound.
- **St. 5(b):** the cap separation 1/8, the masses τ/k_j, and α = k_y/(k_x+k_y).
- **Check data:** g_H = y² + (z−0.4)², c_+ = 4, R_f = 0.16, and 0.7 ln 1.4 + 0.3 ln 0.6 = 0.08228.
- **Carlier et al. (local copy):** Thm 1.1 (C², infinitesimal twist, d/2), Prop 3.1/Eq. (3.4),
  Example 3.3, Prop 3.4/Eq. (3.6), Remark 3.5 and Cor 2.4/Eqs. (2.12)–(2.13). All are quoted
  correctly.
- **Author's script:** rerun gives failures 0, with every number identical to the committed
  summary.
