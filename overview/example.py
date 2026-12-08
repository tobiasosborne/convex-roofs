"""The running example of the overview (overview/overview.tex).

Question: every number the overview quotes for the two-qubit state
    rho_s = (I + s X)/2  on span{|00>, |11>}   (dictionary, "The two-qubit model"),
computed from the formulas of the accepted nodes it illustrates, plus the numerical illustrations
of the views whose nodes are not yet proved. Nothing here is a proof; every number is
floating-point (numerical), with the grid sizes, seeds and tolerances printed next to it.

Command (from the repository root):
    bin/light -- .venv/bin/python overview/example.py
Outputs: overview/example.txt (human-readable log) and overview/example-numbers.tex (LaTeX macros
that overview.tex inputs, so that no number in the overview is typed by hand; CLAUDE.md rule 6).

Conventions (dictionary.tex): log2 and bits for entropies; ln for the relative entropy D in the
regularised roof; logical qubit basis |0>_L = |00>, |1>_L = |11>, logical Pauli X, Y, Z; a logical
ray sqrt(1-t)|00> + e^{i phi} sqrt(t)|11> has Bloch vector (x(t) cos phi, x(t) sin phi, 1 - 2t),
x(t) = 2 sqrt(t(1-t)).
"""
import math
import os
import subprocess

import warnings

import numpy as np
from scipy.linalg import eigh_tridiagonal, sqrtm
from scipy.optimize import brentq, minimize_scalar

warnings.filterwarnings("ignore", message="Matrix is singular")  # sqrtm of a rank-2 state on C^4
S = 0.6                      # the parameter of the running example
SEED = 20261208
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = []
MACROS = {}


def out(line=""):
    LOG.append(line)
    print(line)


def mac(name, value, fmt):
    """Record a LaTeX macro \\ex<name> holding value formatted with fmt ("sci": a x 10^b)."""
    if fmt == "sci":
        mant, ex = f"{value:.0e}".split("e")
        text = f"${mant}\\times10^{{{int(ex)}}}$"
    else:
        text = fmt.format(value) if not isinstance(value, str) else value
    MACROS[name] = text
    return text


def h2(t):
    t = np.asarray(t, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        v = -t * np.log2(t) - (1 - t) * np.log2(1 - t)
    return np.where((t <= 0) | (t >= 1), 0.0, v)


def F(c):
    """Dictionary's rate function F(s) = h2((1 - sqrt(1 - s^2))/2)."""
    return float(h2((1 - math.sqrt(1 - c * c)) / 2))


def Fprime(c):
    """rf-flat, step <1>1: F'(t) = t u(q)/(q ln 2), q = sqrt(1-t^2), u(q) = artanh(q)."""
    q = math.sqrt(1 - c * c)
    return c * math.atanh(q) / (q * math.log(2))


def vN(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-15]
    return float(-(w * np.log2(w)).sum())


# ----------------------------------------------------------------------------------------------
# Section 1. The state, its pure rays, the closed form (rf-flat)
# ----------------------------------------------------------------------------------------------
out("Running example of the overview: rho_s = (I + s X)/2 on span{|00>,|11>}")
out(f"s = {S}")
mac("s", S, "{:.1f}")
k00 = np.array([1, 0, 0, 0], complex)
k11 = np.array([0, 0, 0, 1], complex)
XL = np.outer(k00, k11) + np.outer(k11, k00)
IL = np.outer(k00, k00) + np.outer(k11, k11)
rho = (IL + S * XL) / 2
lam = np.sort(np.linalg.eigvalsh(rho))[::-1]
lam = lam[lam > 1e-12]
out(f"nonzero eigenvalues of rho_s: {lam}  (lambda_min = {lam[-1]:.6f})")
mac("lmax", lam[0], "{:.1f}")
mac("lmin", lam[-1], "{:.1f}")

# Wootters' quantities as in rf-flat, Statement 2: R = (sqrt(rho) rho~ sqrt(rho))^{1/2}
YY = np.kron(np.array([[0, -1j], [1j, 0]]), np.array([[0, -1j], [1j, 0]]))


def kappa_of(r):
    sr = sqrtm(r)
    rt = YY @ r.conj() @ YY
    Rm = sqrtm(sr @ rt @ sr)
    d = np.sort(np.abs(np.linalg.eigvals(Rm)))[::-1]
    return max(0.0, d[0] - d[1] - d[2] - d[3]), d


kap, dvals = kappa_of(rho)
out(f"rf-flat: eigenvalues d_j of R = {np.round(dvals, 12)}, kappa = {kap:.12f}")
tstar = (1 - math.sqrt(1 - S * S)) / 2
EF = F(S)
out(f"t_* = {tstar:.6f};  E_F(rho_s) = F(kappa) = h2(t_*) = {EF:.6f} bits")
mac("kappa", kap, "{:.1f}")
mac("tstar", tstar, "{:.1f}")
mac("EF", EF, "{:.4f}")
mac("EFlong", EF, "{:.6f}")

# The two optimal rays: logical Bloch vectors (s, 0, +-sqrt(1-s^2))
nz = math.sqrt(1 - S * S)
mac("nz", nz, "{:.1f}")
zp = math.sqrt(1 - tstar) * k00 + math.sqrt(tstar) * k11
zm = math.sqrt(tstar) * k00 + math.sqrt(1 - tstar) * k11
mean = 0.5 * np.outer(zp, zp.conj()) + 0.5 * np.outer(zm, zm.conj())
out(f"optimal ensemble: rays sqrt(1-t*)|00>+sqrt(t*)|11> and sqrt(t*)|00>+sqrt(1-t*)|11>, weights 1/2;"
    f" barycentre error {np.abs(mean - rho).max():.2e}")


def ent_entropy(z):
    Z = z.reshape(2, 2)
    return vN(Z @ Z.conj().T)


def concurrence(z):
    Z = z.reshape(2, 2)
    return 2 * abs(np.linalg.det(Z))


out(f"  entanglement of each ray: {ent_entropy(zp):.6f}, {ent_entropy(zm):.6f} bits;"
    f" concurrence {concurrence(zp):.6f}, {concurrence(zm):.6f}")
mac("tstarcomp", 1 - tstar, "{:.1f}")

# The eigen-ensemble: Bell vectors Phi+- with weights (1+-s)/2, each 1 bit
phip = (k00 + k11) / math.sqrt(2)
phim = (k00 - k11) / math.sqrt(2)
cost_eig = (1 + S) / 2 * ent_entropy(phip) + (1 - S) / 2 * ent_entropy(phim)
out(f"eigen-ensemble (Phi+, Phi-) with weights {(1+S)/2:.1f}, {(1-S)/2:.1f}: mean entanglement {cost_eig:.6f} bits")
mac("costeig", cost_eig, "{:.0f}")

# ----------------------------------------------------------------------------------------------
# Section 2. Witness, contact set, witness bound (rf-duality, rf-flat)
# ----------------------------------------------------------------------------------------------
b = Fprime(S)
hstep = 1e-6
b_num = (F(S + hstep) - F(S - hstep)) / (2 * hstep)
out(f"b = F'(s) = {b:.6f} (closed form of rf-flat); central difference {b_num:.6f}")
out(f"  note: F'(0.6) = (3/4) log2 3 = {0.75*math.log2(3):.6f}")
mac("b", b, "{:.4f}")
c0 = EF - S * b
out(f"formation witness W = b X + (F(s) - s b) I_V,  F(s) - s b = {c0:.6f}")
mac("cnought", c0, "{:.4f}")
wW = np.array([c0 + b, c0 - b])
out(f"  eigenvalues of W on V: {wW}")
out(f"  Tr(W rho_s) = {c0 + b * S:.6f}  (= E_F)")

# Grid over the logical Bloch sphere (cos theta uniform: the invariant law nu)
NG = 1201
zs = np.linspace(-1, 1, NG)
phis = np.linspace(0, 2 * np.pi, 2 * NG, endpoint=False)
ZZ, PP = np.meshgrid(zs, phis, indexing="ij")
XX = np.sqrt(np.clip(1 - ZZ ** 2, 0, None)) * np.cos(PP)
fgrid = h2((1 - ZZ) / 2)
slack = fgrid - (c0 + b * XX)
imin = np.unravel_index(np.argmin(slack), slack.shape)
out(f"grid {NG} x {2*NG} on the logical sphere: min of f - y_W = {slack.min():.2e} at n_z = {ZZ[imin]:.4f},"
    f" n_x = {XX[imin]:.4f}")
near = slack < 1e-4
out(f"  grid points with slack < 1e-4 have |n_z| in [{np.abs(ZZ[near]).min():.3f}, {np.abs(ZZ[near]).max():.3f}],"
    f" n_x in [{XX[near].min():.3f}, {XX[near].max():.3f}]")
# witness bound of rf-duality: 0 <= M I - H <= (osc f / lambda_min) I with H = W + e(W) I, e(W)=0
Mf = 1.0
oscf = 1.0
gap_hi = Mf - wW.min()
gap_lo = Mf - wW.max()
out(f"rf-duality witness bound: eigenvalues of M I - W: {gap_lo:.6f}, {gap_hi:.6f};"
    f" bound osc f / lambda_min = {oscf/lam[-1]:.1f}")
mac("Wtop", wW.max(), "{:.4f}")
mac("Wbot", wW.min(), "{:.4f}")
mac("MWlo", gap_lo, "{:.4f}")
mac("MWhi", gap_hi, "{:.4f}")
mac("witbound", oscf / lam[-1], "{:.0f}")

# ----------------------------------------------------------------------------------------------
# Section 3. Ensembles as measurements on the partner (fd-ensembles); environment (sh-reference)
# ----------------------------------------------------------------------------------------------
# On V (logical qubit, basis |00>,|11>): rho_V = [[1/2, s/2],[s/2,1/2]]
rhoV = np.array([[0.5, S / 2], [S / 2, 0.5]])
w, U = np.linalg.eigh(rhoV)
rinv = U @ np.diag(w ** -0.5) @ U.T
vp = np.array([math.sqrt(1 - tstar), math.sqrt(tstar)])
vm = np.array([math.sqrt(tstar), math.sqrt(1 - tstar)])
Mp = 0.5 * rinv @ np.outer(vp, vp) @ rinv
Mm = 0.5 * rinv @ np.outer(vm, vm) @ rinv
out(f"fd-ensembles: effects M_+-; M_+ + M_- - I = {np.abs(Mp + Mm - np.eye(2)).max():.2e};"
    f" eigenvalues of M_+ = {np.round(np.linalg.eigvalsh(Mp), 10)}")


def bloch(Mat):
    return np.real([Mat[0, 1] + Mat[1, 0], 1j * (Mat[0, 1] - Mat[1, 0]), Mat[0, 0] - Mat[1, 1]])


bp = bloch(Mp)
out(f"  M_+ is a projector with Bloch vector {np.round(bp, 6)} (unit length {np.linalg.norm(bp):.6f})")
mac("Mpz", bp[2], "{:.0f}")
# The effects are orthogonal projectors along the logical z axis: measuring the partner in its
# eigen-basis-paired "letter" basis prepares the optimal ensemble.
SA = 1.0  # rho_A = I/2
rhoA = np.diag([0.5, 0.5])
out(f"S(rho_A) = {vN(rhoA):.6f} bit; J(A|R) = S(rho_A) - E_F = {SA - EF:.6f} bits (sh-reference note, eq. (1), n = 1)")
mac("J", SA - EF, "{:.4f}")

# ----------------------------------------------------------------------------------------------
# Section 4. Counting ensembles (sy-count), Scrooge law, largest-entropy law (bo-freebose)
# ----------------------------------------------------------------------------------------------
rng = np.random.default_rng(SEED)
nmc = 200000


def haar(m):
    A = (rng.standard_normal((m, m)) + 1j * rng.standard_normal((m, m))) / math.sqrt(2)
    Q, R = np.linalg.qr(A)
    return Q * (np.diag(R) / np.abs(np.diag(R)))


p1 = np.empty(nmc)
for i in range(nmc):
    Uh = haar(2)
    p1[i] = (np.abs(Uh[0, :]) ** 2) @ lam
edges = np.linspace(0, 1, 21)
hist, _ = np.histogram(p1, bins=edges)
out(f"sy-count, m = 2 labels, {nmc} Haar frames (seed {SEED}): p_1 in [{p1.min():.4f}, {p1.max():.4f}];"
    f" predicted uniform on [{lam[-1]:.1f}, {lam[0]:.1f}]")
# Kolmogorov distance to the uniform law on [lam_min, lam_max]
ps = np.sort(p1)
cdf = np.clip((ps - lam[-1]) / (lam[0] - lam[-1]), 0, 1)
ks = np.max(np.abs(np.arange(1, nmc + 1) / nmc - cdf))
out(f"  Kolmogorov distance to that uniform law: {ks:.4f} (sampling scale 1/sqrt(n) = {1/math.sqrt(nmc):.4f})")
mac("ks", ks, "{:.4f}")
mac("nmc", nmc, "{:d}")


# Scrooge law upper bound: r * int Tr(rho Q) f(F_rho(Q)) dnu(Q), r = 2, on the logical sphere.
# Q with Bloch n: Tr(rho Q) = (1 + s n_x)/2; F_rho(Q) has Bloch vector of sqrt(rho) Q sqrt(rho) normalised.
def scrooge_cost(ng=1601):
    zz = np.linspace(-1, 1, ng)
    ph = np.linspace(0, 2 * np.pi, 2 * ng, endpoint=False)
    Zg, Pg = np.meshgrid(zz, ph, indexing="ij")
    rr = np.sqrt(np.clip(1 - Zg ** 2, 0, None))
    nx, ny, nzz = rr * np.cos(Pg), rr * np.sin(Pg), Zg
    sr = np.real(sqrtm(rhoV))  # [[a, c],[c, a]]
    a, c = sr[0, 0], sr[0, 1]
    # Q = (I + n.sigma)/2 ; sqrt(rho) Q sqrt(rho) entries
    q00, q11 = (1 + nzz) / 2, (1 - nzz) / 2
    q01 = (nx - 1j * ny) / 2
    q10 = np.conj(q01)
    m00 = a * a * q00 + a * c * (q01 + q10) + c * c * q11
    m11 = c * c * q00 + a * c * (q01 + q10) + a * a * q11
    tr = m00 + m11
    t_new = np.real(m11 / tr)  # population of |11> after the ray map
    cost = 2 * np.real(tr) * h2(t_new)
    # weights: trapezoid in n_z, uniform in phi; nu = dn_z dphi / (4 pi)
    wz = np.full(ng, 2 / (ng - 1)); wz[0] /= 2; wz[-1] /= 2
    integ = (cost.mean(axis=1) * wz).sum() / 2
    return integ


sc1 = scrooge_cost(1201)
sc2 = scrooge_cost(2401)
out(f"sy-count / bo-freebose: Scrooge-law mean entanglement (upper bound on E_F) = {sc2:.6f} bits"
    f" (grids 1201 and 2401 differ by {abs(sc1-sc2):.1e})")
mac("scrooge", sc2, "{:.4f}")


# Largest-entropy law with mean rho_s: pi_K, K = k X, density e^{k n_x}/Z_1, Z_1 = sinh k / k.
def langevin(k):
    return 1 / math.tanh(k) - 1 / k


kK = brentq(lambda k: langevin(k) - S, 1e-6, 50)
Z1 = math.sinh(kK) / kK
# Z_1 by bo-freebose's fixed-ray sum: (r-1)! sum_i e^{k_i}/prod(k_i-k_j), k = +-kK
Z1sum = math.exp(kK) / (2 * kK) + math.exp(-kK) / (-2 * kK)
# its mean entanglement: int h2((1-n_z)/2) e^{k n_x} dnu / Z_1
dens = np.exp(kK * XX) / Z1
wz = np.full(NG, 2 / (NG - 1)); wz[0] /= 2; wz[-1] /= 2
norm_chk = ((dens.mean(axis=1)) * wz).sum() / 2
mx = ((dens * XX).mean(axis=1) * wz).sum() / 2
cost_pi = ((dens * fgrid).mean(axis=1) * wz).sum() / 2
out(f"bo-freebose: largest-entropy law pi_K with mean rho_s: K = k X, coth k - 1/k = s gives k = {kK:.6f};"
    f" Z_1 = sinh k / k = {Z1:.6f}; fixed-ray sum = {Z1sum:.6f}")
out(f"  quadrature check: mass {norm_chk:.6f}, mean n_x {mx:.6f}; mean entanglement {cost_pi:.6f} bits (upper bound on E_F)")
DeltaK = 2 * kK
fbcoef = (2 * DeltaK + DeltaK ** 2 / 8) / 2
out(f"  bo-freebose classical limit: ||omega_N(e^(K/N)) - Gamma_N[pi_K]||_1 <= (r Delta + Delta^2/8)/(2N) = {fbcoef:.4f}/N"
    f" (Delta_K = 2k = {DeltaK:.4f}, r = 2)")
mac("fbcoef", fbcoef, "{:.2f}")
mac("DeltaK", DeltaK, "{:.3f}")
mac("kK", kK, "{:.4f}")
mac("Zone", Z1, "{:.4f}")
mac("costpi", cost_pi, "{:.4f}")

# ----------------------------------------------------------------------------------------------
# Section 5. Many bosons. Occupation basis |N-n, n>: n bosons in |11>.
#   dGamma(Z) = N - 2n (diagonal), dGamma(X) has <n+1|.|n> = sqrt((n+1)(N-n)).
# ----------------------------------------------------------------------------------------------
def dGX_offdiag(N):
    n = np.arange(N)
    return np.sqrt((n + 1.0) * (N - n))


def level(diag, N, s=S):
    """min Tr(D Gamma) over states on Sym^N V with Gamma^(1) = rho_s, for a real diagonal D symmetric
    under n -> N-n. Dual over the field W = beta X (the symmetry reduction is explained in the
    overview): max_beta { beta s + lambda_low(D - beta dGamma(X)/N) }. Returns (value, beta, primal
    value of the ground state, its <dGamma(X)>/N)."""
    off = dGX_offdiag(N) / N

    def neg(beta):
        e = eigh_tridiagonal(diag, -beta * off, select="i", select_range=(0, 0), eigvals_only=True)[0]
        return -(beta * s + e)

    res = minimize_scalar(neg, bounds=(0, 50), method="bounded", options={"xatol": 1e-12})
    beta = res.x
    e, v = eigh_tridiagonal(diag, -beta * off, select="i", select_range=(0, 0))
    v = v[:, 0]
    # Primal candidate: the equal mixture of the ground vector and its reflection n -> N-n (same
    # energy, since D and dGamma(X) commute with the reflection). Real amplitudes give <dGamma(Y)> = 0.
    vr = v[::-1]
    primal = float(0.5 * (v @ (diag * v) + vr @ (diag * vr)))
    xmean = float((v[:-1] * v[1:] * off).sum() + (vr[:-1] * vr[1:] * off).sum())
    nmean = float(0.5 * (np.arange(N + 1) * (v * v + vr * vr)).sum())
    return -res.fun, beta, primal, xmean, nmean


# 5a. The tangle c^2 = 1 - y_Z^2 (a polynomial cost of degree 2). H_N = I - (dGamma(Z)^2 - N)/(N(N-1)).
out("")
out("Tangle tau = c^2 = 1 - (Tr Z P)^2 on the logical sphere; roof R_tau(rho_s) = s^2 (rf-flat, Statement 1 with h(x)=x^2)")
mac("tangle", S * S, "{:.2f}")
tang_rows = []
TRESID = []
for N in [2, 3, 4, 6, 8, 16, 32, 64, 128]:
    n = np.arange(N + 1)
    dZ = N - 2.0 * n
    HN = 1 - (dZ ** 2 - N) / (N * (N - 1))
    val, beta, prim, xm, nm = level(HN, N)
    # bo-lift gap bound with the roof witness W* = 2 s X - s^2 I, e(W*) = 0
    e = eigh_tridiagonal(HN + S * S, -2 * S * dGX_offdiag(N) / N, select="i", select_range=(0, 0),
                         eigvals_only=True)[0]
    liftbound = 0.0 - e
    tang_rows.append((N, val, S * S - val, 1 / (N - 1), liftbound, abs(prim - val), xm, nm))
    assert abs(xm - S) < 1e-7 and abs(nm / N - 0.5) < 1e-9, "primal mixture is not feasible"
    TRESID.append(abs(xm - S))
out(" N   L_N^pol      gap R-L      t(K2)/(N-1)  bo-lift bound  |primal-dual|  <X>/N   <n>/N")
for r_ in tang_rows:
    out(f"{r_[0]:3d}  {r_[1]:.6f}   {r_[2]:.6f}    {r_[3]:.6f}     {r_[4]:.6f}       {r_[5]:.1e}     {r_[6]:.4f}  {r_[7]/r_[0]:.4f}")
for r_ in tang_rows:
    if r_[0] in (2, 4, 16, 128):
        key = {2: "ii", 4: "iv", 16: "xvi", 128: "cxxviii"}[r_[0]]
        mac(f"tanL{key}", r_[1], "{:.4f}")
        mac(f"tanG{key}", r_[2], "{:.4f}")
        mac(f"tanB{key}", r_[3], "{:.4f}")
        mac(f"tanLB{key}", r_[4], "{:.4f}")
# t(K_2) for K_2 = I - Z (x) Z on Sym^2 V: |<e|Z|z>|^2 maximised over unit z (e orthogonal to z)
tt = 0.0
for th in np.linspace(0, np.pi, 2001):
    z = np.array([math.cos(th / 2), math.sin(th / 2)])
    e_ = np.array([-math.sin(th / 2), math.cos(th / 2)])
    tt = max(tt, abs(e_ @ np.diag([1, -1]) @ z) ** 2)
out(f"t(K_2) for K_2 = I - Z(x)Z: {tt:.6f} (maximum over 2001 real rays; phases do not change it)")
mac("tK", tt, "{:.0f}")


# 5b. The Schur yield M_N on span{00,11}: diagonal in the occupation basis.
def logf(N, j):
    # log2 of f^{(N-j,j)} = C(N,j) (N-2j+1)/(N-j+1)
    return (math.lgamma(N + 1) - math.lgamma(j + 1) - math.lgamma(N - j + 1)) / math.log(2) \
        + math.log2((N - 2 * j + 1) / (N - j + 1))


def MN_diag_formula(N):
    d = np.zeros(N + 1)
    for n in range(N + 1):
        lcn = (math.lgamma(N + 1) - math.lgamma(n + 1) - math.lgamma(N - n + 1)) / math.log(2)
        acc = 0.0
        for j in range(min(n, N - n) + 1):
            lf = logf(N, j)
            acc += 2.0 ** (lf - lcn) * lf
        d[n] = acc / N
    return d


def MN_diag_bruteforce(N):
    """Alice's N qubits: Pi_lambda from total spin; C_N = sum log2 f^lambda Pi_lambda; then
    <D_n| C_N (x) I_B |D_n> with |D_n> = C(N,n)^{-1/2} sum_{|a|=n} |a>_A |a>_B,
    which equals the mean of <a|C_N|a> over the strings a of weight n."""
    dim = 2 ** N
    sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1.0, -1.0])
    S2 = np.zeros((dim, dim), complex)
    for P in (sx, sy, sz):
        tot = np.zeros((dim, dim), complex)
        for i in range(N):
            ops = [np.eye(2)] * N
            ops[i] = P / 2
            m = ops[0]
            for o in ops[1:]:
                m = np.kron(m, o)
            tot += m
        S2 += tot @ tot
    ev, evec = np.linalg.eigh(S2)
    # S(S+1) -> j = N/2 - S
    Sval = (-1 + np.sqrt(1 + 4 * np.clip(ev, 0, None))) / 2
    jj = np.rint(N / 2 - Sval).astype(int)
    yld = np.array([logf(N, j) if j >= 1 or True else 0.0 for j in jj])
    CN = (evec * yld) @ evec.conj().T
    diagC = np.real(np.diag(CN))
    weights = np.array([bin(a).count("1") for a in range(dim)])
    return np.array([diagC[weights == n].mean() for n in range(N + 1)]) / N


bf_err = 0.0
for N in range(1, 9):
    bf_err = max(bf_err, np.abs(MN_diag_formula(N) - MN_diag_bruteforce(N)).max())
out("")
out(f"Schur yield M_N on span(00,11): counting formula vs brute force (total spin on 2^N), N = 1..8:"
    f" max difference {bf_err:.1e}")
mac("bferr", bf_err, "sci")


def delta_S(k):
    # qubit Alice: sum over lambda = (k-j, j) of dim U_lambda = k - 2j + 1
    return math.log2(sum(k - 2 * j + 1 for j in range(k // 2 + 1))) / k


def formation_bound(N, r=2, dA=2):
    theta = (r - 1) / (N + r - 1)
    best = float("inf")
    for k in range(1, N):
        m = N % k
        v = delta_S(k) + (min(1.0, r * (k - 1) / (N - 1) + math.sqrt((k - 1) * theta)) + m / N) * math.log2(dA)
        best = min(best, v)
    return best


form_rows = []
RESID = []
for N in [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]:
    d = MN_diag_formula(N)
    if np.allclose(d, 0, atol=1e-14):  # N = 2: every type has f = 1, so M_2 = 0 and L_2^S = 0 exactly
        val, prim, xm = 0.0, 0.0, S
    else:
        val, beta, prim, xm, nm = level(d, N)
        assert abs(xm - S) < 1e-7 and abs(nm / N - 0.5) < 1e-9, "primal mixture is not feasible"
        RESID.append(abs(xm - S))
    form_rows.append((N, val, EF - val, (EF - val) * N / math.log2(N), formation_bound(N), abs(prim - val), xm))
out("Formation levels L_N^S(rho_s) (dual over beta X; primal = ground state of M_N - beta dGamma(X)/N)")
out("   N   L_N^S      E_F - L_N^S   N(E_F-L)/log2 N   bo-formation bound   |primal-dual|  <X>/N")
for r_ in form_rows:
    out(f"{r_[0]:5d}  {r_[1]:.6f}   {r_[2]:.6f}      {r_[3]:.4f}            {r_[4]:.4f}             {r_[5]:.1e}     {r_[6]:.5f}")
names = {2: "ii", 8: "viii", 32: "xxxii", 128: "cxxviii", 512: "dxii", 2048: "mmxlviii"}
for r_ in form_rows:
    if r_[0] in names:
        k = names[r_[0]]
        mac(f"LS{k}", r_[1], "{:.4f}")
        mac(f"GS{k}", r_[2], "{:.4f}")
        mac(f"RS{k}", r_[3], "{:.3f}")
        mac(f"BS{k}", r_[4], "{:.2f}")
mac("Nform", form_rows[-1][0], "{:d}")
out(f"primal mixtures: largest violation of <dGamma(X)>/N = s is {max(TRESID):.1e} (tangle),"
    f" {max(RESID):.1e} (formation); <n>/N = 1/2 and <dGamma(Y)> = 0 hold exactly by the reflection")
mac("resid", max(TRESID + RESID), "sci")
# smallest N at which the proved bound drops below E_F itself (before that it says nothing, since
# E_F - L_N^S <= E_F holds anyway); scan every N up to 2048
nonvac = next(N for N in range(2, 2049) if formation_bound(N) < EF)
mac("Nnonvac", nonvac, "{:d}")
out(f"smallest N with bo-formation bound < E_F (every N scanned): {nonvac}")
first_small = next(r_[0] for r_ in form_rows if r_[2] < 0.1 * EF)
out(f"first tabulated N with computed gap below 10% of E_F: {first_small}")
mac("Ntenpc", first_small, "{:d}")

# Bell-pair example of bo-formation's preamble: three Bell pairs, yield 1/6 bit per pair
d3 = MN_diag_formula(3)
amp2 = np.array([math.comb(3, n) for n in range(4)]) / 8.0
out(f"check of bo-formation's opening example: three Bell pairs in a condensate yield"
    f" {float(amp2 @ d3):.6f} bit per pair (the node says 1/6 = {1/6:.6f})")

# ----------------------------------------------------------------------------------------------
# Section 6. Analysis: the roof on the whole logical ball, and cooling (numerical illustrations)
# ----------------------------------------------------------------------------------------------
out("")
rng2 = np.random.default_rng(SEED + 1)
maxdev = 0.0
for _ in range(200):
    v = rng2.standard_normal(3)
    v *= rng2.uniform(0, 1) ** (1 / 3) / np.linalg.norm(v)
    rL = 0.5 * (IL + v[0] * XL + v[1] * (1j * np.outer(k11, k00) - 1j * np.outer(k00, k11))
                + v[2] * (np.outer(k00, k00) - np.outer(k11, k11)))
    kv, _ = kappa_of(rL)
    maxdev = max(maxdev, abs(kv - math.hypot(v[0], v[1])))
out(f"logical ball, 200 random states (seed {SEED+1}): max |kappa - sqrt(x^2+y^2)| = {maxdev:.1e}")
mac("kapdev", maxdev, "sci")


# Cooling: R_tau(rho_s) = min int f dmu + tau D(mu || nu); Gibbs density p ∝ exp(-(f - beta n_x)/tau),
# beta fitted so that the mean of n_x is s (means of n_y, n_z vanish by symmetry).
# Dual value: beta s - tau ln int exp(-(f - beta n_x)/tau) dnu.
def regularised(tau, ng=2001):
    zz = np.linspace(-1, 1, ng)
    ph = np.linspace(0, 2 * np.pi, 2 * ng, endpoint=False)
    Zg, Pg = np.meshgrid(zz, ph, indexing="ij")
    nx = np.sqrt(np.clip(1 - Zg ** 2, 0, None)) * np.cos(Pg)
    fg = h2((1 - Zg) / 2)
    wz = np.full(ng, 2 / (ng - 1)); wz[0] /= 2; wz[-1] /= 2

    def integ(A):
        return (A.mean(axis=1) * wz).sum() / 2

    def stats(beta):
        g = fg - beta * nx
        g0 = g.min()
        e = np.exp(-(g - g0) / tau)
        Zp = integ(e)
        return Zp, g0, integ(e * nx) / Zp, e

    beta = brentq(lambda bb: stats(bb)[2] - S, 0.0, 20.0, xtol=1e-12)
    Zp, g0, _, e = stats(beta)
    val = beta * S - tau * (math.log(Zp) - g0 / tau)
    p = e / Zp
    meanf = integ(p * fg)
    return val, beta, meanf


cool_rows = []
for tau in [0.3, 0.1, 0.03, 0.01, 0.003]:
    v1, be1, mf1 = regularised(tau, 1201)
    v2, be2, mf2 = regularised(tau, 2001)
    cool_rows.append((tau, v2, v2 - EF, be2, mf2, abs(v1 - v2)))
out("Cooling (numerical): R_tau(rho_s), Gibbs field beta X, mean entanglement of the Gibbs law")
out("  tau    R_tau      R_tau - E_F   beta      mean f     grid change")
for r_ in cool_rows:
    out(f"  {r_[0]:<5}  {r_[1]:.5f}    {r_[2]:.5f}      {r_[3]:.4f}    {r_[4]:.5f}    {r_[5]:.1e}")
cn = {0.3: "a", 0.1: "b", 0.03: "c", 0.01: "d", 0.003: "e"}
for r_ in cool_rows:
    k = cn[r_[0]]
    mac(f"tau{k}", r_[0], "{:g}")
    mac(f"Rtau{k}", r_[1], "{:.4f}")
    mac(f"Gtau{k}", r_[2], "{:.4f}")
    mac(f"btau{k}", r_[3], "{:.3f}")
    mac(f"Ltau{k}", r_[0] * math.log(1 / r_[0]), "{:.4f}")

# ----------------------------------------------------------------------------------------------
try:
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=HERE, capture_output=True,
                         text=True).stdout.strip()
except Exception:
    rev = "unknown"
out("")
out(f"git HEAD at run time: {rev}; numpy {np.__version__}")
with open(os.path.join(HERE, "example.txt"), "w") as fh:
    fh.write("\n".join(LOG) + "\n")
with open(os.path.join(HERE, "example-numbers.tex"), "w") as fh:
    fh.write("% Generated by overview/example.py; do not edit by hand.\n")
    for k, v in MACROS.items():
        fh.write(f"\\newcommand{{\\ex{k}}}{{{v}}}\n")
