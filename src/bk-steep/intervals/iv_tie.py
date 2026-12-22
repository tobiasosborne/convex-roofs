"""Question: what are q*, c*, and is S(q*) > c* for m = 3..46 and S(q*) < c* for m >= 47 (one m at a time)? And what is pi_m = max_q 2 sqrt(Var)?
Command: bin/light -- .venv/bin/python src/bk-steep/intervals/certify.py tie --out scratch/bk-steep-1/tie.json

Notation: u = 1-q, N = m-1, Lam = ln N, L = ln m, lam = L - Lam, c(q) = (1/2) ln(N/(q u)) - 1, z = (1/2) ln(q/u), kappa = -1 - (1/2) ln(q u).
For q in (1/2, 1) the map q -> c(q) is increasing onto (c0, infinity) and inverts c -> q_+(c). README.md, step 1, shows
    T(q) := V(q, c(q)) - (L - c(q))^2 = Lam (-2q - ln u - lam) + 1 + z^2 - 2 z (2q-1) - (kappa - lam)^2,
and T is strictly increasing on (1/2, 1). So T(q1) < 0 < T(q2) proves q1 < q* < q2. The floating-point root below is only a guess for q1, q2."""
from mpmath import mp, mpf
from iv_core import I, iv, log, sqrt, lo, hi, pos, neg, xlogx, check_m, DomainError

RADIUS = mpf(2) ** -56


def tie_function(m, q):
    N = I(m - 1); Lam = log(N); lam = log(I(m) / N); u = 1 - q
    z = log(q / u) / 2; kappa = -1 - log(q * u) / 2
    return Lam * (-2 * q - log(u) - lam) + 1 + z**2 - 2 * z * (2 * q - 1) - (kappa - lam)**2


def c_of_q(m, q):
    return log(I(m - 1) / (q * (1 - q))) / 2 - 1


def S(m, q):
    u = 1 - q
    return -xlogx(q) - xlogx(u) + u * log(I(m - 1))


def _guess(f, a, b):
    """Floating-point bisection for an increasing f."""
    with mp.workprec(140):
        a, b = mpf(a), mpf(b)
        for _ in range(80):
            c = (a + b) / 2
            if f(c) > 0: b = c
            else: a = c
        return (a + b) / 2


def tie(m):
    """Enclosure of (q*, c*). Raises if the sign change is not certified."""
    check_m(m, 3)
    def T(q):
        N = mpf(m - 1); u = 1 - q; c = mp.log(N / (q * u)) / 2 - 1
        return q * (-mp.log(q) - c)**2 + u * (mp.log(N / u) - c)**2 - (mp.log(m) - c)**2
    g = _guess(T, mpf(1) / 2, mpf(1) - mpf(2) ** -20)
    q1, q2 = iv.mpf(g - RADIUS), iv.mpf(g + RADIUS)
    if not (lo(q1) > mpf(1) / 2 and hi(q2) < 1 and neg(tie_function(m, q1)) and pos(tie_function(m, q2))):
        raise ArithmeticError(f"tie not certified at m = {m}")
    q = iv.mpf([lo(q1), hi(q2)])
    return q, c_of_q(m, q)


def spread(m):
    """Enclosure of (argmax, pi_m), pi_m = max_q 2 sqrt(Var(q)), Var(q) = q u psi^2, psi = ln(q N/u).

    For q <= 1/m put v = q N/u in [0,1]: Var = u^2 v ln^2(v)/N <= 4 e^-2 / N. For 1/m < q <= 1/2 Var increases. For q > 1/2 the derivative of
    ln sqrt(Var) is (1 - (2q-1) psi/2)/(q u psi), and (2q-1) psi increases, so the maximum is at the root of (2q-1) psi = 2 (README.md, step 2).
    At m = 2, Var(q) = Var(1-q), so q >= 1/2 is enough."""
    check_m(m, 2)
    N = m - 1
    def h(q): return (2 * q - 1) * mp.log(q * N / (1 - q)) - 2
    g = _guess(h, mpf(1) / 2, mpf(1) - mpf(2) ** -20)
    q1, q2 = iv.mpf(g - RADIUS), iv.mpf(g + RADIUS)
    H = lambda q: (2 * q - 1) * log(q * N / (1 - q)) - 2
    if not (neg(H(q1)) and pos(H(q2))):
        raise ArithmeticError(f"maximum of Var not certified at m = {m}")
    q = iv.mpf([lo(q1), hi(q2)]); u = 1 - q
    pi = 2 * sqrt(q * u) * log(q * N / u)
    if m > 2 and not hi(iv.mpf(16) * iv.exp(iv.mpf(-2)) / N) < lo(pi**2):   # (2 sqrt Var)^2 <= 16 e^-2/N on [0, 1/m]
        raise ArithmeticError("the piece q <= 1/m is not excluded")
    return q, pi


def record(m):
    """q*, c*, S(q*) - c*, sign, and the slope (in units of ln 2) for the case that applies."""
    q, c = tie(m); gap = S(m, q) - c
    return dict(q=q, c=c, gap=gap, sign=1 if pos(gap) else -1 if neg(gap) else 0,
                slope=2 * (log(I(m)) - c) / log(I(2)))
