---
title: The qubit, worked out explicitly (paused)
---

# Unfinished

This text was paused at 11:48Z on 2026-12-08 because of the Claude quota wind-up the advisor ordered, before any work had started. **Nothing below is done.** No mathematics has been checked, no source fetched, no script written, no figure drawn. The task and the plan are recorded here so the work can resume from them.

Where I was: I had read the task brief and listed the repository. I had not yet read NORTHSTAR.md, CLAUDE.md, dictionary.tex or the nodes (fd-ensembles, rf-duality, fd-fock, bo-lift, bo-gap, bo-lastparticle, bo-freebose, rf-ratio). explore/rebit/rebit.md did not exist yet, so its conventions are not yet known. The rebit has to be the great circle y = 0 of the Bloch sphere used here.

Missing, all of it:

1. **Setting.** Bloch ball, P(n) = (I + n·σ)/2. Costs of degree N are polynomials of degree ≤ N in n (spherical harmonics ℓ ≤ N, explained from scratch). The roof as a linear programme in the moments of μ up to degree N, with degrees 0 and 1 fixed.
2. **Circle against sphere.** On the circle, truncated moment sequences are exactly the PSD Toeplitz matrices. On the sphere, expected: no finite exact test in general. The N-boson relaxation: Γ on Sym^N(C²), (N+1)×(N+1), with fixed one-body density. Still to write out: the multipole map, which Γ are mixtures of spin coherent states, P-functions, Majorana stars. Literature on "classical spin states" (spin 1/2, 1, 3/2: where PPT or a similar finite test is exact) still to fetch into refs/ and read. All of it is open and none of it is claimed here.
3. **Quadratic costs in closed form** (rf-ratio; variance; Fisher information; (n·a)²); the bo-gap example (level −1/(N−1) against roof 0); the levels L_N against the roof as N grows.
4. **Examples:** a quadratic, a tetrahedral cubic, a cubic/octahedral quartic, one cost with no symmetry, and the entropy cost h₂((1+n_z)/2), which gives the entanglement of formation on span{00, 11}. Still to say how its roof restricts to the rebit disc.
5. **Geometry pictures:** the ball tiled by optimal ensembles (at most four states), slices coloured by roof value, contact sets, the dual function touching zero.
6. **Other views:** the Gibbs ensemble (Archimedes' hat-box: n_z is exponential on [−1, 1]), smoothing and cooling, and "measure N−1, keep the last" for small N.
7. **Checks:** every roof value computed two ways (an LP on a fine sphere grid, and a direct optimisation over ensembles of ≤ 4 states with restarts, plus closed forms), and every L_N computed by an SDP with its dual bound reported. Scripts go in src/, numbers in runs/, with one command to rerun everything.
8. **Pictures:** index.html (self-contained, `series` design without the blue band, light and dark), and figures/*.svg and *.png, screenshotted with Playwright.

# Dictionary proposals

None yet.

# What surprised me

Nothing yet: no work done.

# Top risks

- Claiming without proof that the N-boson level is exact for small N on the sphere. This is to be read from the literature, not assumed.
- Clashing with the rebit's conventions, which are not yet written.
