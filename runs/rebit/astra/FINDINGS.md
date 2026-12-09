# Numerical findings on the rebit disc

The table below comes from rereading all 2885 rows of `roof.csv`. The cost discrepancy uses a separate evaluation of the circle costs on the printed atoms. The mean discrepancy is the absolute error of the first complex moment. Every tested closed formula fell within its row's numerical error estimate. The largest mass discrepancy was 2.22e-16.

| Cost | Rows | Maximum error against hand formula | Largest err_est | Its r, j | Maximum mean discrepancy | Maximum cost discrepancy |
|---|---:|---:|---:|---|---:|---:|
| sq | 577 | 7.216e-16 | 1.424e-11 | 0.95, 3 | 8.951e-16 | 2.22e-16 |
| c3 | 577 | 3.275e-15 | 3.05e-11 | 0.99, 32 | 8.951e-16 | 0 |
| c4 | 577 | 3.775e-15 | 5.224e-11 | 1, 16 | 8.951e-16 | 0 |
| q4 | 577 | — | 5.845e-11 | 1, 4 | 1.836e-13 | 3.331e-16 |
| ent | 577 | 6.661e-16 | 1.299e-11 | 0.99, 12 | 8.951e-16 | 2.22e-16 |

## Independent hand checks

For `sq`, variance gives the lower bound (Re m)². A chord with real coordinate Re m attains it. For entropy write the circle cost as F(|sin θ|), where F(t) = h₂((1 − √(1 − t²))/2). With s = √(1 − t²), differentiation gives F'(t) = t atanh(s)/(s ln 2) and F''(t) = (atanh(s) − s)/(s³ ln 2) on the open interval. Both are positive. Convexity therefore bounds the roof below by F(|Im m|), attained by the chord with imaginary coordinate Im m.

For cos(kθ), take the largest projection d of the mean onto the k directions of maximum cost. The minima form a regular polygon with inradius c = cos(π/k). The hand formula equals −1 for d ≤ c and equals Tₖ(d) outside, where T₃(d) = 4d³ − 3d and T₄(d) = 8d⁴ − 8d² + 1. On [c, 1], each polynomial starts with zero slope and has positive second derivative. Continuing by a constant gives a convex increasing function of d. Composing with the largest of the projections keeps convexity and matches the cost on the circle. Inside the polygon its vertices attain the bound. Outside, hold the maximizing projection fixed. Both endpoints of that chord have the same Tₖ(d) and attain the bound. The CSV calculation used none of these formulas.

## Contacts and degeneracies

At the origin the cubic harmonic requires the three equally weighted minima. No two of them are antipodes. For the fourth harmonic either diagonal of the square of minima realizes the origin, as does any mixture of those two decompositions. A single ensemble in a row therefore understates the contact set. At a pure state even a non-affine quadratic has only one atom. At an affine cost every ensemble is optimal and a supporting plane can touch the whole circle. The seed's unqualified finite contact count in §2 thus requires a nonzero residual polynomial, and its two-atom uniqueness in §5 requires a genuine quadratic and an interior mean.

The generic quartic produced the following repeated three-contact ensembles, grouped by the angles in radians rounded to six decimal places. A common plane is compatible with every listed mean within the corresponding triangle. These are sampled faces. The polar grid cannot establish that the list exhausts all faces.

- 229 rows with angles (0.971772, 2.519520, 5.389999)
- 92 rows with angles (2.638500, 4.100989, 5.262939)

## Limits of this check

The numerical brackets are wider than the observed discrepancies against the hand formulas. In particular the pure-state plane can have a large radial slope, which enlarges the floating-point pad, and the solver uses a uniform slope bound to limit the cost of correcting the mean near the rim. Entropy required only a lower bound on its angular second derivative, which remains valid at the two logarithmic singularities by continuity of its first derivative. For the generic quartic the printed ensemble and the independent whole-circle inequality within this method bracket the price. Its comparison with a separately implemented roof algorithm belongs to the project agreement test. Independent review remains open.
