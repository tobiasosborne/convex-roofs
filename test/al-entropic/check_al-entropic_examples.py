"""Do the two examples after Statement 4 of al-entropic have the rates 3/4 and 1/2+s/2?
Command: nice -n 10 bin/light -- .venv/bin/python -B test/al-entropic/check_al-entropic_examples.py
Floating point, no randomness, no import from src/, test/ or the reviewer's script.
Quadrature: composite Simpson in t with z = centre +- exp(t) (all scales from 1e-18 to O(1)).
A: f=(z^2-1/4)^2 at (sqrt3/2,0,0).  B: f=min(z^2,2(1-|z|)) at (0,0,s).
For each tau: proved lower bound with the proof's field, the maximum over the one free field, the proof's trial law."""
import numpy as np
from math import log, sqrt, pi, sin
from scipy.special import i0e, i1e, logsumexp
from scipy.optimize import brentq
Lr = sqrt(3)/2

def side(centre, sign, length, n=6001):
    """nodes z = centre + sign*exp(t), log-weights for dz, plus the offset exp(t) kept exactly"""
    t = np.linspace(log(1e-18), log(length), n); h = t[1]-t[0]
    w = np.ones(n); w[1:-1:2] = 4; w[2:-1:2] = 2
    d = np.exp(t)
    return centre + sign*d, np.log(w*h/3) + t, sign*d

# ---------- pointwise inequalities of the proof, example A
z = np.linspace(-1, 1, 2001)[:, None]; ph = np.linspace(-pi, pi, 1001)[None]
q = z*z-.25; R = np.sqrt(1-z*z)
worst = min(((q*q - sqrt(t)*(R*np.cos(ph)-Lr)) - (q*q/2 - t/6 + 2*sqrt(t)*R*ph**2/pi**2)).min() for t in 10.**-np.arange(0, 9))
assert worst > 0
print("A pointwise lower bound, least margin over grid: %.2e" % worst)
assert (q*q-(abs(z)-.5)**2/4).min() > -1e-15
print("A q^2-(|z|-1/2)^2/4 least: %.2e" % (q*q-(abs(z)-.5)**2/4).min())

# ---------- example A.  By z -> -z integrate over 0<z<1, where nu has weight dz
parts = [side(.5, 1, .25), side(.5, -1, .5), side(1., -1, .25)]
Z = np.concatenate([p[0] for p in parts]); lw = np.concatenate([p[1] for p in parts])
off = np.concatenate([parts[0][2], parts[1][2], .5+parts[2][2]])      # z-1/2
Q = off*(off+1); om = np.concatenate([1-parts[0][0], 1-parts[1][0], -parts[2][2]])
Rz = np.sqrt(om*(1+Z)); dR = -Q/(Rz+Lr)                              # R - sqrt3/2, no cancellation
def A(tau):
    base = lw - Q*Q/tau
    lg = lambda b: base + np.log(i0e(b*Rz)) + b*dR
    def grad(b):
        l = lg(b); p = np.exp(l-logsumexp(l)); r = i1e(b*Rz)/i0e(b*Rz)
        return float(p @ (dR - Rz*(1-r)))
    b = brentq(grad, 1e-8, 1e3/tau, xtol=1e-14, rtol=1e-14)
    E = -logsumexp(lg(b)); low = -logsumexp(lg(1/sqrt(tau))); free = -logsumexp(base)
    d = tau**.25; a = sqrt(tau)/2; x, w = np.polynomial.legendre.leggauss(40)
    mean = lambda c: float((w/2) @ np.sqrt(1-(c+a*x)**2))*sin(d)/d - Lr
    c = brentq(mean, .5-3*sqrt(tau)-1e-9, .5, xtol=1e-16)
    cost = float((w/2) @ ((c+a*x)**2-.25)**2)
    return E, low, free, cost/tau + log(pi) + .75*log(1/tau), (0.5-c)/sqrt(tau), b*sqrt(tau)
print("A   tau     [low, E, trial]/tau - 0.75 ln(1/tau)     free - 0.5 ln    slope E  slope free  (1/2-z0)/sqrt(tau)  field/sqrt(tau)")
prev = None
for k in range(2, 13):
    tau = 10.**-k; L = log(1/tau); E, lo, fr, up, c, b = A(tau)
    sl = "" if prev is None else "%.5f  %.5f" % ((E-prev[0])/log(10), (fr-prev[1])/log(10)); prev = E, fr
    assert lo <= E+1e-9 and E <= up+1e-9
    if k >= 8: assert all(abs(float(u)-v) < 1e-3 for u, v in zip(sl.split(), (.75, .5)))
    print("%.0e  %.4f %.4f %.4f   %.4f   %s   %.3f  %.3f" % (tau, lo-.75*L, E-.75*L, up-.75*L, fr-.5*L, sl, c, b))

# ---------- example B, nu = dz/2
c0 = sqrt(3)-1
pb = [side(0., 1, c0), side(0., -1, c0), side(1., -1, 1-c0), side(-1., 1, 1-c0)]
F = [pb[0][2]**2, pb[1][2]**2, 2*np.abs(pb[2][2]), 2*np.abs(pb[3][2])]
zz = np.concatenate([p[0] for p in pb]); lwb = np.concatenate([p[1] for p in pb])-log(2); Fb = np.concatenate(F)
for s in (.2, .5, .8):
    print("B s=%.1f  tau   [low, E, trial]/tau - (1+s)/2 ln(1/tau)   slope E   (1+s)/2=%.2f   N mass, S mass; piece bounds hold" % (s, (1+s)/2))
    prev = None
    for k in range(2, 13):
        tau = 10.**-k; L = log(1/tau); base = lwb-Fb/tau
        def grad(b):
            l = base+b*zz; p = np.exp(l-logsumexp(l)); return float(p@zz)-s
        b = brentq(grad, 0, 1e3*L, xtol=1e-14, rtol=1e-14); l = base+b*zz; E = b*s-logsumexp(l); p = np.exp(l-logsumexp(l))
        lb = base+.5*L*zz; low = .5*L*s-logsumexp(lb); n = 6001
        pieces = [logsumexp(lb[:2*n]), logsumexp(lb[2*n:3*n]), logsumexp(lb[3*n:])]
        bounds = [log(.5*sqrt(pi*tau))+tau*L*L/16, log(tau/4)+L/2, log(tau/2)-L/2]
        ok = all(x <= y+1e-7 for x, y in zip(pieces, bounds))
        m = s/(1-tau); up = (1-m)/3+2*m+(1-m)*log((1-m)/sqrt(tau))+m*log(m/tau)
        assert ok and low <= E+1e-9 and E <= up+1e-9 and 2*tau+sqrt(tau) < 1
        sl = "" if prev is None else "%.5f" % ((E-prev)/log(10)); prev = E
        if k >= 8: assert abs(float(sl)-(1+s)/2) < 1e-3
        if k % 2 == 0: print("   %.0e  %.4f %.4f %.4f   %s   %.4f %.4f %s" % (tau, low-(1+s)/2*L, E-(1+s)/2*L, up-(1+s)/2*L, sl, p[2*n:3*n].sum(), p[3*n:].sum(), ok))
print("ALL CHECKS PASSED")
