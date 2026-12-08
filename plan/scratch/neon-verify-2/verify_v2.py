"""Verify V2: astra-symplectic Statement 13.
Question: Check R_tau(I/(ab)) = k*tau*ln(1/tau) + k*tau*ln(ln(1/tau)) + O(tau)
with k = (a-1)(b-1) for (a,b) = (2,2), (2,3), and (3,3), plus verify the
constant c_{a,b} and whether the draft's numerics support it.
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-2/verify_v2.py
"""
from math import log, factorial
import numpy as np
from scipy.integrate import quad, dblquad
from scipy.special import entr


EULER_GAMMA = 0.5772156649015328606


def h2_bits(x):
    return (entr(x) - (1.0 - x) * np.log1p(-x)) / log(2.0)


def check_case_2x2():
    print("=== V2 Case (a,b)=(2,2): k=1, c_{2,2}=6 ===")
    c_ab = 6.0
    k = 1
    C_const = -log(c_ab * factorial(k - 1) * (log(2.0) ** k))
    print(f"  Predicted O(tau) constant: -ln(6 ln 2) = {C_const:.8f}")
    for tau in (1e-2, 1e-4, 1e-8, 1e-16, 1e-24, 1e-32):
        L = log(1.0 / tau)
        scale = tau * log(2.0) / L

        def integrand(v):
            x = scale * v / (1.0 - v)
            bits = h2_bits(x)
            return (1.0 - 2.0 * x)**2 * np.exp(-bits / tau) / (1.0 - v)**2

        ratio, qerr = quad(integrand, 0.0, 1.0 / (1.0 + 2.0 * scale),
                           epsabs=1e-13, epsrel=1e-12, limit=200)
        # First-order refined prediction for ratio:
        # 1 - (ln L + gamma - ln ln 2) / L
        ratio_pred1 = 1.0 - (log(L) + EULER_GAMMA - log(log(2.0))) / L
        # R_tau / tau = -ln(6 * scale * ratio) = ln(1/tau) + ln(ln(1/tau)) - ln(6 ln 2) - ln(ratio)
        residual_over_tau = -log(c_ab * scale * ratio) - k * L - k * log(L)
        # Predicted next term: + (ln L + gamma - ln ln 2)/L
        res_pred = C_const + (log(L) + EULER_GAMMA - log(log(2.0))) / L
        print(f"  tau={tau:7.0e}: Z/(6*scale)={ratio:.6f} (1st-order pred={ratio_pred1:.6f}, qerr={qerr:.1e}) | "
              f"(R_tau - k*tau*ln(1/tau) - k*tau*lnln(1/tau))/tau = {residual_over_tau:+.6f} "
              f"(lim={C_const:+.6f}, pred={res_pred:+.6f})")
        assert qerr < 1e-11


def check_case_2x3():
    print("\n=== V2 Case (a,b)=(2,3): k=2, c_{2,3}=60 ===")
    # Density of smaller eigenvalue x in [0, 1/2]: rho(x) = 60 x(1-x)(1-2x)^2
    norm_check, _ = quad(lambda x: 60.0 * x * (1 - x) * (1 - 2 * x)**2, 0.0, 0.5)
    assert abs(norm_check - 1.0) < 1e-14

    # Monte Carlo check that Haar pure states in C^2 x C^3 match 60 x(1-x)(1-2x)^2
    rng = np.random.default_rng(20261208)
    M = 100_000
    G = rng.normal(size=(M, 2, 3)) + 1j * rng.normal(size=(M, 2, 3))
    norms = np.linalg.norm(G.reshape(M, 6), axis=1)
    G /= norms[:, None, None]
    svals = np.linalg.svd(G, compute_uv=False)
    x_mc = svals[:, 1]**2
    tau_mc = 0.25
    Z_mc_samples = np.exp(-h2_bits(x_mc) / tau_mc)
    Z_mc, se_mc = np.mean(Z_mc_samples), np.std(Z_mc_samples, ddof=1) / np.sqrt(M)
    Z_exact_mc, _ = quad(lambda x: 60.0 * x * (1 - x) * (1 - 2 * x)**2 * np.exp(-h2_bits(x) / tau_mc),
                         0.0, 0.5, epsabs=1e-13, epsrel=1e-13)
    print(f"  Haar MC sanity check (M={M}, tau={tau_mc}): exact={Z_exact_mc:.6f}, MC={Z_mc:.6f} +/- {se_mc:.6f} "
          f"(z={abs(Z_exact_mc-Z_mc)/se_mc:.2f})")
    assert abs(Z_exact_mc - Z_mc) < 4 * se_mc

    c_ab = 60.0
    k = 2
    C_const = -log(c_ab * factorial(k - 1) * (log(2.0) ** k))
    print(f"  Predicted O(tau) constant: -ln(60 (ln 2)^2) = {C_const:.8f}")
    # Note: integral of v^2 ln v e^{-v} / integral of v^2 e^{-v} = Gamma'(3)/Gamma(3) = 3/2 - gamma
    psi3 = 1.5 - EULER_GAMMA
    for tau in (1e-2, 1e-4, 1e-8, 1e-16, 1e-24, 1e-32):
        L = log(1.0 / tau)
        scale = tau * log(2.0) / L

        def integrand(v):
            x = scale * v / (1.0 - v)
            bits = h2_bits(x)
            # x / scale = v / (1 - v), dx / scale = dv / (1 - v)^2
            return (v / (1.0 - v)) * (1.0 - x) * (1.0 - 2.0 * x)**2 * np.exp(-bits / tau) / (1.0 - v)**2

        # Z / (60 * scale^2)
        ratio, qerr = quad(integrand, 0.0, 1.0 / (1.0 + 2.0 * scale),
                           epsabs=1e-13, epsrel=1e-12, limit=200)
        # Pred: 1 - 2*(ln L - psi3 + 1 - ln ln 2)/L
        corr1 = 2.0 * (log(L) - psi3 + 1.0 - log(log(2.0))) / L
        ratio_pred1 = 1.0 - corr1
        residual_over_tau = -log(c_ab * (scale**2) * ratio) - k * L - k * log(L)
        res_pred = C_const + corr1
        print(f"  tau={tau:7.0e}: Z/(60*scale^2)={ratio:.6f} (1st-order pred={ratio_pred1:.6f}, qerr={qerr:.1e}) | "
              f"(R_tau - 2*tau*ln(1/tau) - 2*tau*lnln(1/tau))/tau = {residual_over_tau:+.6f} "
              f"(lim={C_const:+.6f}, pred={res_pred:+.6f})")
        assert qerr < 1e-11


def check_case_3x3():
    print("\n=== V2 Case (a,b)=(3,3): k=4 ===")
    # Unnormalised density on ordered simplex s1 >= s2 >= s3 >= 0, s1+s2+s3=1:
    # (s1-s2)^2 (s1-s3)^2 (s2-s3)^2.
    # Let x = s2+s3 = 1-s1, s2 = x*q, s3 = x*(1-q) with q in [1/2, 1].
    # Ordering s1 >= s2 iff 1-x >= x*q iff x <= 1/(1+q).
    # Jacobian ds2 ds3 = x dx dq.
    def unnorm_xq(x, q):
        s1 = 1.0 - x
        s2 = x * q
        s3 = x * (1.0 - q)
        return x * ((s1 - s2) * (s1 - s3) * (s2 - s3))**2

    norm_val, _ = dblquad(
        unnorm_xq, 0.5, 1.0,
        lambda q: 0.0, lambda q: 1.0 / (1.0 + q),
        epsabs=1e-13, epsrel=1e-13,
    )
    # Exact check: on full unordered simplex, integral of Vandermonde^2 over 3x3 is known:
    # 1 / (6 * norm_val) should be integer!
    print(f"  Ordered simplex normalizer = {norm_val:.12e} (1/norm = {1.0/norm_val:.6f})")
    # Leading coefficient c_{3,3}: as x->0, unnorm_xq(x,q) ~ x^3 * (2q-1)^2.
    # Integral over q in [0.5, 1] of (2q-1)^2 is 1/6.
    c_33 = (1.0 / 6.0) / norm_val
    k = 4
    C_const = -log(c_33 * factorial(k - 1) * (log(2.0) ** k))
    print(f"  c_{{3,3}} = {c_33:.6f}, predicted O(tau) constant = {C_const:.8f}")

    # MC check of Haar C^3 x C^3 at tau = 0.4
    rng = np.random.default_rng(20261210)
    M = 100_000
    G = rng.normal(size=(M, 3, 3)) + 1j * rng.normal(size=(M, 3, 3))
    G /= np.linalg.norm(G.reshape(M, 9), axis=1)[:, None, None]
    s = np.linalg.svd(G, compute_uv=False)**2
    H_mc = np.sum(entr(s), axis=1) / log(2.0)
    tau_mc = 0.4
    Z_mc_samp = np.exp(-H_mc / tau_mc)
    Z_mc, se_mc = np.mean(Z_mc_samp), np.std(Z_mc_samp, ddof=1) / np.sqrt(M)

    def exact_3x3_integrand(x, q, tau):
        s1 = 1.0 - x
        s2 = x * q
        s3 = x * (1.0 - q)
        H = (entr(s1) + entr(s2) + entr(s3)) / log(2.0)
        return (unnorm_xq(x, q) / norm_val) * np.exp(-H / tau)

    Z_ex, _ = dblquad(
        lambda x, q: exact_3x3_integrand(x, q, tau_mc),
        0.5, 1.0, lambda q: 0.0, lambda q: 1.0 / (1.0 + q),
        epsabs=1e-11, epsrel=1e-11,
    )
    print(f"  Haar MC sanity check (M={M}, tau={tau_mc}): exact={Z_ex:.6f}, MC={Z_mc:.6f} +/- {se_mc:.6f} "
          f"(z={abs(Z_ex-Z_mc)/se_mc:.2f})")
    assert abs(Z_ex - Z_mc) < 4 * se_mc

    # Scaled 2D quadrature for small tau
    for tau in (1e-2, 1e-4, 1e-8, 1e-14):
        L = log(1.0 / tau)
        scale = tau * log(2.0) / L

        def scaled_vq(v, q):
            x = scale * v / (1.0 - v)
            s1 = 1.0 - x
            s2 = x * q
            s3 = x * (1.0 - q)
            H = (h2_bits(x) + x * h2_bits(q))
            # (unnorm_xq / norm_val) * dx = (x^3 / norm_val) * (s1-s2)^2 (s1-s3)^2 (2q-1)^2 * dx
            # divide by c_33 * 3! * scale^4
            factor = ((v / (1.0 - v))**3) * ((s1 - s2) * (s1 - s3) * (2 * q - 1))**2 / (norm_val * c_33 * 6.0)
            return factor * np.exp(-H / tau) / (1.0 - v)**2

        ratio, qerr = dblquad(
            scaled_vq, 0.5, 1.0,
            lambda q: 0.0, lambda q: 1.0 / (1.0 + (1.0 + q) * scale),
            epsabs=1e-9, epsrel=1e-8,
        )
        Z_val = c_33 * 6.0 * (scale**4) * ratio
        residual_over_tau = -log(Z_val) - k * L - k * log(L)
        print(f"  tau={tau:7.0e}: Z/(c_33*3!*scale^4)={ratio:.6f} (qerr={qerr:.1e}) | "
              f"(R_tau - 4*tau*ln(1/tau) - 4*tau*lnln(1/tau))/tau = {residual_over_tau:+.6f} (lim={C_const:+.6f})")


if __name__ == "__main__":
    check_case_2x2()
    check_case_2x3()
    check_case_3x3()
    print("\nALL V2 CHECKS PASSED.")
