# Convex roofs on complex projective space

Read **THEORY.md** for the harmonic-density hierarchy, the entropy-regularized problem, and proofs of convergence and certificates. The three numerical entry points serve different input representations.

| File | Input and output |
| --- | --- |
| general.py | grid_roof takes a density matrix, a pointwise interval oracle, a modulus of continuity, a size bound and a tolerance. It returns a history of certified intervals and exact feasible ensembles. The uncapped method converges for every permitted input. |
| roof.py | solve takes a rational pure-state polynomial and produces a bracket, an exact ensemble and a factor proving the global witness bound. The numerical search has a user-selected budget. |
| husimi.py | Builds exact rational objective and constraint matrices for the positive-density SDP, verifies externally supplied feasible primal and dual matrices, and solves an analytic qubit calibration at six orders. |
| verify.py | Independently re-evaluates the reported polynomial intervals from the stored matrices, weights, rays and factor. |
| results/ | All 34 polynomial certificate bundles, timing and gap summaries, and the nonsmooth oracle run. |

## Run

Tested with Python 3.12.16 and the versions in requirements.txt. From this directory:

~~~sh
python -m pip install -r requirements.txt
python husimi.py
OPENBLAS_NUM_THREADS=1 python verify.py results/qfi.json results/four_ray.json results/random_*.json
OPENBLAS_NUM_THREADS=1 python bench.py --count 32 --orders 2 4 8 12 --steps 18 --starts 3 --out rerun
OPENBLAS_NUM_THREADS=1 python oracle_example.py
~~~

## An arbitrary continuous cost

~~~python
import sympy as sp
from general import grid_roof

q = sp.Rational
rho = sp.Matrix([[q(1,2), q(3,10)], [q(3,10), q(1,2)]])
def interval(v, bits):
    a, b = [(t*sp.conjugate(t)).expand() for t in v]
    f = -abs(a-b)/(a+b)
    return f, f

result = grid_roof(rho, interval, lambda h: 2*h, 1, q(1,10))
step = result[-1]
print(step['lower'], step['upper'], step['ensemble'])
~~~

Supply exact rational bounds for point evaluations at the provided, possibly unnormalized, physical ray. Return an interval of width at most two to the power minus bits. A known rational modulus is a function of trace distance, and bound bounds the absolute pure-state cost. Mathematical correctness depends on these user-provided guarantees. If supplied, max_level caps the computation, so check the returned width. The uncapped run terminates at the requested width. Upper-bound ensembles contain physical probabilities and unnormalized kets. The pure and rank-deficient cases are covered. Rational density matrices have rational real and imaginary parts; arbitrary rank is allowed.

In this example the roof equals -4/5. For a pure Bloch vector with transverse component t, the cost is minus the square root of one minus the squared norm of t. This is a convex function of t, giving the lower bound by Jensen. The two opposite z branches at the target transverse vector attain it. The recorded reference run stopped at 8,442 rays with interval approximately [-0.877797, -0.799562] and runtime 113 seconds. This illustrates both certified convergence and the cost of the general grid.

## A pure-state polynomial

~~~python
import sympy as sp
from roof import Problem, solve
p = Problem(rho=sp.eye(2)/2, K=sp.diag(0,4,0), degree=2)
s = solve(p, orders=(2,4,8), seed=42, steps=18, starts=3, anneal=True)
print([(a['level'], float(a['lower']), float(a['upper'])) for a in s['records']])
~~~

K represents a Hermitian polynomial in the raw monomials of degree k, enumerated by powers(d,k). On an unnormalized ket z, divide the polynomial by the kth power of its squared norm. A cost known only to uniform error e can be certified by supplying tail=e. The caller must justify e separately. A certified interval of width w gives a midpoint estimate accurate to w/2. For inputs with a general interval oracle, the grid can continue independently if the polynomial budget yields too wide a bracket.

## Pilot results

Thirty-two independently seeded qutrit costs and targets used the integer sampling distribution specified in bench.py. Costs are bounded in magnitude by one. The state generator forms and normalizes a complex integer Gram matrix plus four times the identity. The cost generator symmetrizes and bounds a random matrix in the raw quadratic monomial basis; the resulting distribution is basis dependent. The search used 18 outer iterations, three local starts per iteration, and one additional exploration ray per iteration. The solver fixed the resulting witness and ensemble while increasing its proof order.

| Proof order | Median absolute interval width | Largest width |
| ---: | ---: | ---: |
| 2 | 0.12134 | 0.24131 |
| 4 | 0.03415 | 0.05545 |
| 8 | 0.01429 | 0.02236 |
| 12 | 0.00906 | 0.01390 |

At level 12, 20 of the 32 random widths were below 0.01 and the 90th percentile was 0.01226. The median time for search and four certificates together was 1.31 seconds in the recorded environment. Serialization and separate verification are excluded. Search used a finite-support Gibbs warm start and local minimization. The measured timings apply to this polynomial column-generation and Gram-verification code. The continuum diffusion and generic dense SDP runtime were not benchmarked.

A qutrit variance instance with exact roof 4/45 (one quarter of its SLD quantum Fisher information) produced [0.08514235..., 0.09275194...] with decimal endpoints rounded outward here. A degree-two qutrit cost with four exact zero-cost rays at the target I/3 produced [-0.00787600, 0.00252372] rounded outward. All stored polynomial endpoints and barycentres were rechecked with rational arithmetic; the machine-readable files contain the exact fractions.

## Positive-density SDP data

For a degree-k rational polynomial use toeplitz_cost(K,k,m,r) to form C. The optimization is to minimize trace(C X) over X positive semidefinite with marginal(X,r,m) equal to corrected(rho,m). The raw occupation basis absorbs square roots into the variable via a congruence, as detailed in husimi.py. A dual variable W is feasible when C-adjoint(W,m) is positive semidefinite. level_certificate verifies both matrices exactly and returns the roof bracket after subtracting the supplied analytical bias. The bound on that bias must be proved for the given f as described in THEORY.md. Reduce to the physical support before constructing this SDP. For the qubit calibration, the script provides the optimal primal and dual matrices explicitly; the core grid and polynomial solvers above can be run on new inputs directly.
