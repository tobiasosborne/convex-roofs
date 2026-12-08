"""Check the random-ensemble law and simultaneous ratio contacts.
From the repository root: bin/light -- .venv/bin/python plan/scratch/astra-measures/check.py
"""
import numpy as np
from scipy.integrate import quad, quad_vec
from scipy.linalg import solve_sylvester
from scipy.stats import kstest

SEED = 813271
TOL = 1e-10
rng = np.random.default_rng(SEED)


def complex_normal(shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)


def haar_frame(m, r):
    columns, upper = np.linalg.qr(complex_normal((m, r)), mode="reduced")
    return columns * (np.diag(upper) / np.abs(np.diag(upper)))


def random_ensembles():
    # Qubit eigenvalues .8, .2 and cost y_Z squared. Squared first coordinate
    # of a uniform input ray has Lebesgue law on [0,1].
    target = np.diag([0.8, 0.2])
    expected = quad(lambda t: 2 * (t - 0.2) ** 2 / (0.2 + 0.6 * t),
                    0, 1, epsabs=1e-13, epsrel=1e-13)[0]
    for m in (2, 4, 8):
        costs, weights = [], []
        max_residual = 0.
        for _ in range(4096):
            vectors = np.diag(np.sqrt(np.diag(target))) @ haar_frame(m, 2).conj().T
            squared = np.abs(vectors) ** 2
            probs = squared.sum(axis=0)
            costs.append(np.sum((squared[0] - squared[1]) ** 2 / probs))
            weights.append(probs[0])
            max_residual = max(max_residual,
                               np.linalg.norm(vectors @ vectors.conj().T - target))
        mean = np.mean(costs)
        se = np.std(costs, ddof=1) / np.sqrt(len(costs))
        assert abs(mean - expected) < 5 * se and max_residual < TOL
        print(f"m={m} Scrooge={expected:.8f} sample_mean={mean:.8f} "
              f"SE={se:.8f} max_bary_error={max_residual:.2e}")
        if m == 2:
            ks = kstest((np.array(weights) - .2) / .6, "uniform").statistic
            print(f"two-weight KS={ks:.6f} (threshold 0.04)")
            assert ks < .04


def continuous_ensemble():
    # 3/5 uniform arc angle around a great circle and 1/5 at each pole.
    # After the rho filter, positive off-diagonal entries still pick the same
    # open semicircle, containing neither atom. Its event effect is rank two.
    root = np.diag(np.sqrt([.8, .2]))
    inv = np.linalg.inv(root)

    def contribution(angle):
        vector = np.array([np.cos(angle / 2), np.sin(angle / 2)])
        filtered = root @ vector
        prob_density = .6 * 2 * (filtered @ filtered) / (2 * np.pi)
        ray = np.outer(filtered, filtered) / (filtered @ filtered)
        return prob_density * ray

    arc, _ = quad_vec(contribution, 0, np.pi, epsabs=1e-13, epsrel=1e-13)
    matrix, _ = quad_vec(contribution, 0, 2 * np.pi, epsabs=1e-13, epsrel=1e-13)
    matrix += .4 * (root @ root)
    expected = np.array([[.3, .6 / np.pi], [.6 / np.pi, .3]])
    arc_error = np.linalg.norm(inv @ arc @ inv - expected)
    total_error = np.linalg.norm(matrix - root @ root)
    assert max(arc_error, total_error) < TOL
    print(f"mixed_law_half_circle_effect_error={arc_error:.2e} "
          f"total_bary_error={total_error:.2e}")


def simultaneous_ratios():
    # Generate independent input denominators and impose a shared eigenbasis
    # (or draw unrelated eigenbases). Evaluate actual negative ratios on rays.
    max_error = 0.
    min_slack = np.inf
    num_frames = 0
    for r in (2, 3, 4):
        root = np.diag(np.sqrt(np.arange(1, r + 1) / sum(range(1, r + 1))))
        inv = np.linalg.inv(root)
        for commuting in (True, False):
            for _ in range(8):
                basis = haar_frame(r, r)
                Ds, Xs, Cs, As = [], [], [], []
                for j in range(2):
                    gauss = complex_normal((r, r))
                    coef = gauss.conj().T @ gauss / r + np.eye(r)
                    D = root @ coef @ root
                    vectors = basis if commuting or j == 0 else haar_frame(r, r)
                    X = (vectors * np.arange(r)) @ vectors.conj().T
                    E = (D @ X + X @ D) / 2
                    recovered = solve_sylvester(D, D, 2 * E)
                    max_error = max(max_error, np.linalg.norm(X - recovered))
                    Ds.append(D)
                    Xs.append(recovered)
                    As.append(inv @ E @ inv)
                    Cs.append(coef)
                baseline = -sum(np.trace(D @ X @ X).real for D, X in zip(Ds, Xs))
                spreads = [np.ptp(np.linalg.eigvalsh(X)) for X in Xs]
                masses = [np.linalg.eigvalsh(D)[0] for D in Ds]
                comm = Xs[0] @ Xs[1] - Xs[1] @ Xs[0]
                lower = np.linalg.norm(comm) ** 2 / (
                    spreads[0] ** 2 / masses[1] + spreads[1] ** 2 / masses[0])
                for V in [basis, *(haar_frame(2 * r, r).conj().T for _ in range(12))]:
                    num_frames += 1
                    Y = root @ V
                    mean = 0.
                    for A, C in zip(As, Cs):
                        av = np.sum(Y.conj() * (A @ Y), axis=0).real
                        cv = np.sum(Y.conj() * (C @ Y), axis=0).real
                        mean -= np.sum(av ** 2 / cv)
                    if commuting and V is basis:
                        max_error = max(max_error, abs(mean - baseline))
                    if not commuting:
                        min_slack = min(min_slack, mean - baseline - lower)
                    assert mean >= baseline + lower - TOL
    assert max_error < TOL and min_slack > 0
    print(f"ratio_frames={num_frames} max_contact_or_solve_error={max_error:.2e} "
          f"min_noncommuting_sample_slack={min_slack:.8f}")


if __name__ == "__main__":
    print(f"seed={SEED} tolerance={TOL:g}")
    random_ensembles()
    continuous_ensemble()
    simultaneous_ratios()
