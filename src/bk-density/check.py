"""Question: do the identities and inequalities in the proof of nodes/bk-density.md hold on random states, and is the inequality
of Statement 4 respected on the circle?  Floating point, seeds fixed.
Command: bin/light -- .venv/bin/python src/bk-density/check.py        (writes runs/bk-density/check.json)
Domain of `extension`: a density matrix of n systems of dimension D whose one-system states have eigenvalues at least 1e-9, and t > 0 with
0 < c t^2 <= 1/2.  Domain of `circle_gap`: a nonzero real vector of length 2^n, n >= 1.  Other input is refused with ValueError.
"""
import json, subprocess
import numpy as np

def herm_pow(M, p):
    w, U = np.linalg.eigh(M)
    if w[0] <= 0:
        raise ValueError("full rank needed")
    return (U * w**p) @ U.conj().T

def entropy(M):
    w = np.linalg.eigvalsh(M); w = w[w > 1e-15]
    return float(-(w * np.log2(w)).sum())

def h(x):
    return 0.0 if x <= 0 or x >= 1 else float(-x*np.log2(x) - (1-x)*np.log2(1-x))

def kron(*Ms):
    out = np.eye(1)
    for M in Ms:
        out = np.kron(out, M)
    return out

def ptrace(M, dims, keep):
    """Reduced matrix on the factors `keep` (sorted) of a matrix on the factors dims."""
    n = len(dims); T = M.reshape(list(dims)*2)
    for q, i in enumerate(sorted(set(range(n)) - set(keep), reverse=True)):
        T = np.trace(T, axis1=i, axis2=i + n - q)
    d = int(np.prod([dims[i] for i in keep]))
    return T.reshape(d, d)

def random_state(D, rng, rank=None):
    G = rng.normal(size=(D, rank or D)) + 1j*rng.normal(size=(D, rank or D))
    M = G @ G.conj().T
    return M / np.trace(M).real

def extension(omega, D, n, t):
    """sigma-hat of @eq-bk-density-extension for a state of n systems of dimension D.  Factors: S_1..S_n, Q_1..Q_n."""
    if omega.shape != (D**n, D**n):
        raise ValueError("wrong size")
    if np.abs(omega - omega.conj().T).max() > 1e-10 or abs(np.trace(omega) - 1) > 1e-10 or np.linalg.eigvalsh(omega)[0] < -1e-10:
        raise ValueError("not a density matrix")
    if not t > 0:
        raise ValueError("need t > 0")
    rhos = [ptrace(omega, [D]*n, [k]) for k in range(n)]
    if min(np.linalg.eigvalsh(r)[0] for r in rhos) < 1e-9:
        raise ValueError("one-pair states must have full rank")
    R = kron(*rhos); Delta = omega - R; Ri = herm_pow(R, -1)
    c = float(np.trace(Delta @ Ri @ Delta @ Ri @ Ri).real)
    eps = c*t*t
    if not 0 < eps <= 0.5 + 1e-9:           # room for rounding of t
        raise ValueError("need 0 < c t^2 <= 1/2")
    # phi = (sqrt(R) x 1) sum |i>|i>.  Here Q carries the transpose of R in the computational basis.
    phi = herm_pow(R, .5).reshape(-1)
    v = (Delta @ Ri @ herm_pow(R, .5)).reshape(-1)
    W = np.kron(R, R.T)
    sig = (1-eps)*np.outer(phi, phi.conj()) - t/2*(np.outer(v, phi.conj()) + np.outer(phi, v.conj())) + eps*W
    return dict(rhos=rhos, R=R, Delta=Delta, c=c, eps=eps, phi=phi, v=v, W=W, sig=sig, target=R - t*Delta)

def check_extension(D, n, rng, frac):
    omega = random_state(D**n, rng, rank=int(rng.integers(1, D**n + 1)))
    x0 = extension(omega, D, n, 1e-6)
    t = np.sqrt(frac/x0["c"]); x = extension(omega, D, n, t)
    dims = [D]*(2*n)
    err_pairs = np.abs(ptrace(x["sig"], dims, list(range(n))) - x["target"]).max()
    err_col = 0.0
    for k in range(n):
        p = herm_pow(x["rhos"][k], .5).reshape(-1)
        want = (1-x["eps"])*np.outer(p, p.conj()) + x["eps"]*np.kron(x["rhos"][k], x["rhos"][k].T)
        err_col = max(err_col, np.abs(ptrace(x["sig"], dims, [k, n+k]) - want).max())
    c_direct = float((x["v"].conj() @ np.linalg.solve(x["W"], x["v"])).real)
    return dict(err_pairs=float(err_pairs), err_column=float(err_col), min_eig=float(np.linalg.eigvalsh(x["sig"])[0]),
                rel_err_c=abs(c_direct/x["c"] - 1))

SY = np.array([[0, -1j], [1j, 0]])

def wootters(rho):
    """Formation of a two-qubit state and an optimal preparation (columns, unnormalised).  Wootters 1998."""
    w, U = np.linalg.eigh(rho); V = U*np.sqrt(np.clip(w, 0, None))
    YY = np.kron(SY, SY); tau = V.T @ YY @ V                       # complex symmetric
    # Takagi: tau = Z diag(s) Z^T through the real symmetric double
    B = np.block([[tau.real, tau.imag], [tau.imag, -tau.real]])
    lam, X = np.linalg.eigh(B); order = np.argsort(-lam)[:4]
    s = lam[order]; Z = X[:4, order] + 1j*X[4:, order]              # tau conj(z) = s z
    if np.abs(Z.conj().T @ Z - np.eye(4)).max() > 1e-6:
        raise ValueError("degenerate spectrum")
    x = V @ Z.conj()                                               # x^T YY x = diag(s)
    C = max(0.0, s[0]-s[1]-s[2]-s[3])
    if C == 0.0:
        raise ValueError("separable")
    y = x * np.array([1, 1j, 1j, 1j])                               # signs +,-,-,-
    # real rotations until every column has the same concurrence C * weight
    G = (y.T @ YY @ y).real
    for _ in range(3):
        g = np.array([G[i, i] - C*np.vdot(y[:, i], y[:, i]).real for i in range(4)])
        i, j = int(np.argmax(g)), int(np.argmin(g))
        if g[i] - g[j] < 1e-13:
            break
        def f(a):
            u = np.cos(a)*y[:, i] + np.sin(a)*y[:, j]
            return (u @ YY @ u).real - C*np.vdot(u, u).real
        lo, hi = 0.0, np.pi/2
        for _ in range(80):
            m = (lo+hi)/2
            lo, hi = (m, hi) if f(m) > 0 else (lo, m)
        ca, sa = np.cos(lo), np.sin(lo)
        yi, yj = ca*y[:, i] + sa*y[:, j], -sa*y[:, i] + ca*y[:, j]
        y[:, i], y[:, j] = yi, yj
        G = (y.T @ YY @ y).real
    return h((1 + np.sqrt(max(0., 1 - C*C)))/2), y

def pure_E(psi, da, db):
    s = np.linalg.svd(psi.reshape(da, db), compute_uv=False)**2
    s = s/s.sum(); s = s[s > 1e-15]
    return float(-(s*np.log2(s)).sum())

def check_second_order(rng, frac):
    """N = 1, n = 2 two-qubit pairs: measure the optimal M^1, M^2 on sigma-hat; compare the mean entropy of Alice with the bound."""
    while True:
        a = random_state(4, rng, 2); omega = .8*random_state(16, rng, 1) + .2*np.kron(a, a)
        try:
            x0 = extension(omega, 4, 2, 1e-6); prep = [wootters(r) for r in x0["rhos"]]; break
        except ValueError:
            continue
    t = np.sqrt(frac/x0["c"]); x = extension(omega, 4, 2, t); eps = x["eps"]
    S4 = x["sig"].reshape(16, 16, 16, 16)
    tot, acc = 0.0, np.zeros((16, 16), complex)
    m = [herm_pow(r, -.5) @ y for r, (_, y) in zip(x["rhos"], prep)]
    complete = max(np.abs(q @ q.conj().T - np.eye(4)).max() for q in m)
    for i in range(4):
        for j in range(4):
            e = np.kron(m[0][:, i], m[1][:, j])                    # element |e><e|, transposed on Q
            th = np.einsum('aibj,i,j->ab', S4, e, e.conj())
            q = np.trace(th).real; acc += th
            alice = ptrace(th/q, [2, 2, 2, 2], [0, 2])
            tot += q*entropy(alice)
    formation = sum(p[0] for p in prep)
    bound = formation + 2*(h(eps) + 2*eps)
    return dict(slack=bound - tot, over_formation=tot - formation, eps=eps, err_mix=float(np.abs(acc - x["target"]).max()),
                err_complete=float(complete))

def circle_gap(c):
    c = np.asarray(c); n = int(round(np.log2(max(len(c), 1))))
    if n < 1 or len(c) != 2**n or np.iscomplexobj(c) or not np.isfinite(c).all() or not np.linalg.norm(c) > 0:
        raise ValueError("needs a nonzero real vector of length 2^n, n >= 1")
    c = c/np.linalg.norm(c); w = np.arange(len(c))
    s = abs(sum((c[w ^ (1 << k)]*c).sum() for k in range(n))/n)
    p = c**2; p = p[p > 1e-300]
    return float(-(p*np.log2(p)).sum() - n*h((1 + np.sqrt(max(0., 1 - s*s)))/2))

def check_circle(rng, n, runs):
    """Least H(|c|^2) - n F(|x|) over random c and over products of the two chord ends in all proportions."""
    worst = np.inf
    for _ in range(runs):
        c = np.abs(rng.normal(size=2**n))**rng.uniform(.1, 6)
        if rng.random() < .3:
            c = c*rng.choice([-1, 1], size=2**n)
        worst = min(worst, circle_gap(c))
    prod = 0.0
    for a in np.linspace(.05, .75, 15):
        for k in range(n+1):
            v = np.ones(1)
            for i in range(n):
                v = np.kron(v, [np.cos(a), np.sin(a)] if i < k else [np.sin(a), np.cos(a)])
            prod = max(prod, abs(circle_gap(v)))
    return dict(n=n, runs=runs, least_gap=worst, product_gap=prod)

def main():
    rng = np.random.default_rng(20261222)
    ext = [dict(D=D, n=n, **check_extension(D, n, rng, f)) for (D, n) in [(2, 2), (2, 3), (3, 2), (4, 2)]
           for f in (.5, .1, .001) for _ in range(5 if D**n < 16 else 2)]
    sec = [check_second_order(rng, f) for f in (.5, .1, .01, 1e-3, 1e-4) for _ in range(8)]
    circ = [check_circle(rng, n, 4000) for n in range(1, 8)]
    out = dict(commit=subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip(),
               code="src/bk-density/check.py", seed=20261222, kind="numerical (floating point)",
               extension=dict(cases=len(ext), max_err_pairs=max(e["err_pairs"] for e in ext), max_err_column=max(e["err_column"] for e in ext),
                              min_eig=min(e["min_eig"] for e in ext), max_rel_err_c=max(e["rel_err_c"] for e in ext)),
               second_order=dict(cases=len(sec), least_slack=min(e["slack"] for e in sec), max_err_mix=max(e["err_mix"] for e in sec),
                                 max_err_complete=max(e["err_complete"] for e in sec),
                                 by_eps=[dict(eps=f, max_over_formation=max(e["over_formation"] for e in sec if abs(e["eps"]/f - 1) < 1e-6),
                                              allowed=2*(h(f) + 2*f)) for f in (.5, .1, .01, 1e-3, 1e-4)]),
               circle=circ)
    with open("runs/bk-density/check.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
