# Recovering optimal ensembles by annealing on projective space

We tested whether the equilibrium peaks of a fixed-marginal Gibbs law identify the rays and weights of a convex-roof decomposition. The experiments include a four-level variance roof, a six-contact qutrit polynomial, a quartically flat perturbation of that polynomial, and a random qutrit polynomial with an unknown exact roof. The PNG figure shows the two qutrit controls. The exact answers and witness operators were withheld from mode discovery, marginal fitting, covariance estimation and weight fitting.

## Results

Four independent randomizations per control, 11 temperatures from 0.16 to 0.0000024. Distances are pure-state trace distances. Across the four seeds:

| Cost | Positive modes found at final temperature | Worst matched mode error over all seeds | Median max basin-weight error | Worst rigorous gap for a repaired ensemble |
| --- | ---: | ---: | ---: | ---: |
| Four-level variance | 4 | 0.00000829 | 0.000581 | 0.000000000021608 |
| Six-contact qutrit | 6 | 0.00000578 | 0.000578 | 0.000000000015981 |
| Six-contact qutrit with one quartic minimum | 6 | 0.01919 | 0.00251 | 0.000000054627 |

For the variance example the covariance affine hull recovered four rays from 100 independently initialized rank-one searches in every run. The largest distance from any true ray to the nearest covariance-only candidate was below 0.000008. For the six-contact qutrit, the same search returned 100 distinct candidates in every run. The exact affine hull includes every real ray in the rotated basis. The particular false ray $(1,1,1)/\sqrt3$ has cost $4/27$ yet its largest estimated affine-hull distance was 0.000011. This distance is the Hilbert–Schmidt norm of the component outside the estimated affine hull.

For the flat qutrit ray, the median basin mass was 0.2823 (true limiting weight 0.28). The quadratic Laplace approximation assigned 0.7221. Peak height relative to the tallest peak was about 0.00000716. The median fitted exponent of the within-basin RMS width was 0.2541, compared with 0.5005 for the same ray of the original cost. The other five flat-model mode-location errors were below 0.0000580. Terminal marginal errors on independent samples were at most 0.00151 in Hilbert–Schmidt norm across all controls. The finite-temperature numerical masses are estimates.

The flat peak illustrates the role of volume. In four real dimensions a quadratic well fills a region of volume of order $\tau^2$ while an isotropic quartic well fills one of order $\tau$. Maintaining an order-one mass ratio can therefore give a flat peak much lower height. The slope of the observed effective depth range divided by $\tau$, versus $\log(1/\tau)$, was 0.988 over the coldest five temperatures.

Discarding a well whenever the current effective potential was more than $16\tau$ above its minimum caused all four flat-control runs to collapse to one mode. Their independent marginal errors were 0.726 to 0.847. The cutoff is applied before refitting the marginal potential at each temperature and can discard a well needed by the next fit. Keeping every discovered local minimum in the importance proposal gave six modes in every retained run. The comparison uses the same seeds, sample sizes and schedule. The qutrit cost interval itself is insensitive to modest mislocation of the flat peak.

For the unplanted instance the density matrix and cost were drawn independently by a fixed random generator (instance seed 41). Two independent anneals found four peaks, with maximum matched ray discrepancy 0.00000526 and fitted weights approximately 0.2678, 0.2951, 0.2567 and 0.1805. Combining the best endpoints across both runs gives the outward-rounded certified interval $[-0.09491473,-0.08985601]$. This certifies the value to the interval width. Uniqueness and the exact number of optimal atoms remain open for this instance.

## Control problems and their exact roofs

**Four-level variance.** Choose the invertible complex matrix $V$ and four distinct real eigenvalues given in models.py. Set $B=V\operatorname{diag}(-1.35,-0.4,0.45,1.3)V^{-1}$ and $A=(B+B^\dagger)/2$. The cost is $\mathrm{Var}_P A$ and the marginal is the mixture of the projectors onto the columns of $V$ with weights $(0.42,0.29,0.19,0.10)$. With $W=A^2-B^\dagger B$ one has on normalized kets

$$
\mathrm{Var}_\psi A-\langle W\rangle_\psi
=\|(B-\langle B\rangle_\psi)\psi\|^2+(\mathrm{Im}\langle B\rangle_\psi)^2\ge0.
$$

Equality holds exactly on the four eigenrays of $B$. Congruence by $V^{-1}$ shows their projectors are linearly independent. Their mixture gives a unique optimal ensemble and exact roof $469151972483/3074200000000$. The usual spectral formula for one quarter of SLD quantum Fisher information independently gives 0.152609450420597. Any Hermitian matrix in their affine hull is congruent to a real diagonal matrix. Rank one selects a single diagonal entry, which explains the success of covariance-only recovery. For the general convex-roof identity see Sixia Yu (2013). https://arxiv.org/abs/1302.5311

**Six-contact qutrit.** In the intrinsic basis, write the normalized state vector as $x$. The cost is

$$
f(x)=\sum_{i<j}|x_i x_j(x_i-x_j)|^2+4|x_0x_1x_2|^2.
$$

A zero has at most two nonzero components, and if two are nonzero then those components are equal. The zero rays are therefore $e_0,e_1,e_2,(e_0+e_1)/\sqrt2,(e_0+e_2)/\sqrt2,(e_1+e_2)/\sqrt2$. Their positive weights are $(0.28,0.21,0.17,0.15,0.11,0.08)$. Their projectors are linearly independent: the three pairwise off-diagonal entries first determine the three pair weights and the diagonal entries determine the rest. They span the real symmetric matrices, hence the affine-hull obstruction. A fixed complex unitary rotates all rays, the target and the cost before computation. Searching in the laboratory basis does not reveal the real structure in advance.

**Quartic perturbation.** Multiply the preceding cost by $1-|x_0|^2$. The extra factor vanishes only at the existing zero $e_0$, so the target and unique optimal ensemble are identical. In local coordinates $u$ at $e_0$, the original cost has leading term $\|u\|^2$ and the extra factor also has leading term $\|u\|^2$. Thus the perturbation makes just this contact quartic. All other contacts remain nondegenerate. The nonuniform target matters here: at positive temperature the fitted witness generally moves the mode away from the zero-temperature contact.

**Unplanted quadratic.** The fixture generator in random_case.py draws two complex matrices with integer entries. It forms and normalizes a positive-definite qutrit marginal from the first and constructs the cost from a Hermitian six-by-six matrix from the second. The cost uses the raw holomorphic monomials of degree two on a unit ray. The solver receives the marginal, the cost and its derivative.

## Numerics and verification

At each temperature we fitted the Gibbs density proportional to $\exp[(\langle W,P\rangle-f(P))/\tau]$ to the prescribed barycentre. A multistart, gradient-based search on normalized complex vectors tracked minima of the effective potential, warm-starting with the preceding modes and adding 26 random starts per proposal pass. The final pass used 36 additional starts. Thermodynamic equilibrium was approximated separately at each temperature.

Importance proposals mixed Haar probability with projective-chart Student distributions at all discovered wells. Hessian eigenvectors set local axes. The two distances at which the energy rose by approximately $\tau/2$ along each axis set its proposal width. The code evaluates each chart's exact density relative to Haar measure. Each of two marginal-fitting passes used 65,536 randomized Sobol points. A separate 131,072-point draw evaluated the marginal, covariance and masses. Basins for the mass estimates were projective nearest-mode Voronoi cells. These agree locally with isolated, well-separated peaks as temperature decreases.

We estimated the affine-hull dimension by the largest successive eigenvalue ratio of the covariance of traceless Hermitian coordinates. At intermediate temperatures competing ratios can select the wrong dimension, particularly near the flat contact. At the final temperature the estimated dimensions were 3, 5 and 5 for the three controls. We minimized squared distance to the estimated affine hull over rank-one projectors using 100 random initial rays. We kept results with affine residual at most 0.012, merging rays within trace distance $\sqrt{10^{-5}}$. Covariance-only candidates use no cost evaluations, starting rays or ensemble cardinality from the mode finder.

A simplex least-squares fit gave candidate weights on the modes. For the three controls, certify.py corrected the barycentre by Cholesky transport, rounded to dyadic coordinates and decomposed the exact positive residual. It verified the barycentre and expected cost with rational arithmetic and compared them with the analytic supporting witness. The repair adds at most $r$ atoms. For rotated qutrits, exact checking takes place back in the intrinsic coordinates where the problem data are rational. Each number in certificates.json is rounded outward.

For the unplanted control there is no analytic witness. We used the fitted temperature-dependent witness and certified a global downward shift by lifting the homogeneous quartic residual to a higher-order polynomial Gram matrix. At orders 8, 12, 16 and 20 the first run's widths were 0.01663, 0.00986, 0.00680 and 0.00506. Dyadic Gram factors give independent rational lower checks, and an exact barycentre-repaired ensemble gives the upper endpoint. The bundled records contain both. A raw sample average from a finite marginal fit can lie below the true roof if its mean differs from the target. All certified gaps here derive from exactly feasible ensembles.

## Reproduction

The runs used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Matplotlib 3.10.8. Start in the extracted directory.

~~~sh
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
for kind in variance4 six3 flat6; do
    for seed in 173 947 2407 8429; do
        python experiment.py --case "$kind" --seed "$seed" --ntrain 65536 --ntest 131072 --starts 26 --out results/retained
    done
done
for seed in 173 947 2407 8429; do
    python experiment.py --case flat6 --seed "$seed" --prune --ntrain 65536 --ntest 131072 --starts 26 --out results/pruned_flat
done
python certify.py results/retained
python analyze.py
for seed in 173 947; do
    python random_case.py --seed "$seed" --out results/unplanted
    python random_case.py --verify "results/unplanted/random41_$seed.json"
done
~~~

Results and figure-generation code are included. The controls were deliberately chosen to distinguish geometric identifiability and curvature degeneracy. They provide no average-case complexity estimate.
