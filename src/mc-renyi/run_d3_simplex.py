"""Run: exhaustive check of the two-copy minimum at d = 3 (node mc-renyi).

Question: at d = 3 every unitary of V = Λ²(C³) ≅ C³ is, up to a phase, of the form Λ²U (U in
U(3)), so U ⊗ U on rung 1 and W ⊗ W on rung 2 act on the 3×3 coefficient matrix C of a vector of
V ⊗ V as C ↦ (Λ²U) C (Λ²W)^T, i.e. by arbitrary unitaries on both sides.  Hence (singular value
decomposition) the least cost is attained on Ψ_s = Σ_i s_i e_i ⊗ e_i with s_i >= 0, Σ s_i² = 1
(the reduction Werner and Holevo use for their channel).  We scan the simplex of (s_1², s_2², s_3²)
on a grid of step 1/N and report the least cost and where it is attained.  Numerical (grid);
independent of the optimiser in search.py.
Command (repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/run_d3_simplex.py
Output: runs/mc-renyi/d3_simplex.json
"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from core import to_tensor, schmidt_probs, renyi, embedding

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REV = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()


def check_reduction():
    """Check that {Λ²U} fills U(3) up to phase: dimension of the image of the Lie algebra."""
    d = 3
    E = embedding(d)
    gens = []
    for a in range(d):
        for b in range(d):
            for kind in ("re", "im"):
                X = np.zeros((d, d), complex)
                if kind == "re":
                    X[a, b] += 1; X[b, a] -= 1
                else:
                    X[a, b] += 1j; X[b, a] += 1j
                if not X.any():
                    continue
                G = np.kron(X, np.eye(d)) + np.kron(np.eye(d), X)       # derivative of U ⊗ U
                g = E.T @ G @ E                                       # restricted to V
                gens.append(np.concatenate([g.real.ravel(), g.imag.ravel()]))
    return int(np.linalg.matrix_rank(np.array(gens), tol=1e-9))     # 9 = dim u(3)


def main(N=240):
    rank = check_reduction()
    ps = [0.5, 1.0, 2.0, 3.0, 4.0, 4.5, 4.75, 4.7823, 4.8, 5.0, 6.0, math.inf]
    out = {"question": "least two-copy cost at d = 3 over Schmidt-diagonal vectors (exhaustive grid)",
           "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_d3_simplex.py", "git": REV,
           "lie_algebra_rank_of_Lambda2_U": rank, "grid_N": N, "rows": []}
    pts = [(i, j, N - i - j) for i in range(N + 1) for j in range(N + 1 - i)]
    spectra = []
    for (i, j, l) in pts:
        s = np.sqrt(np.array([i, j, l]) / N)
        C = np.diag(s)
        T = to_tensor(C.reshape(-1), 3, 2)
        spectra.append(schmidt_probs(T, 3, 2))
    for p in ps:
        vals = [renyi(q, p) for q in spectra]
        a = int(np.argmin(vals))
        corners = [renyi(spectra[pts.index(c)], p) for c in [(N, 0, 0)]]
        out["rows"].append({"p": "inf" if p == math.inf else p, "min_on_grid": vals[a],
                            "argmin_weights": [x / N for x in pts[a]], "product_value": corners[0],
                            "centre_value": renyi(spectra[pts.index((N // 3, N // 3, N - 2 * (N // 3)))], p)
                            if N % 3 == 0 else None})
        print(p, vals[a], [x / N for x in pts[a]], flush=True)
    json.dump(out, open(os.path.join(ROOT, "runs", "mc-renyi", "d3_simplex.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
