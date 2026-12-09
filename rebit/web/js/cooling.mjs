// cooling.mjs: the mathematics of the page "Cooling", and nothing else.
//
// Question: for a cost f on the circle, a state m (|m| < 1) and a temperature tau > 0, what is the
// cheapest smooth spread of pure states with mean m once every spread is charged tau times its
// relative entropy to the uniform one,
//     R_{f,tau}(m) = min { ∫ f dμ + tau D(μ || dθ/2π) : ∫ e^{iθ} dμ = m } ,
// and how does it gather onto the atoms of the roof as tau -> 0? (nodes/rb-analysis.md, Statements
// 2-4: a draft, not yet reviewed.)
//
// Method.
//  1. The minimiser is the Gibbs density p(θ) = exp((a + b·u(θ) - f(θ))/tau), u = (cos θ, sin θ),
//     with the slope b fitted so that the mean is m (Statement 2). Put K = b/tau; K minimises the
//     smooth convex function  Φ(K) = log ∫ e^{K·u - f/tau} dν - K·m  (gradient E u - m, Hessian Cov u),
//     so damped Newton's method on two unknowns finds it. Integrals are the trapezoid rule on N equal
//     angles (spectrally accurate for a smooth periodic integrand), with the exponent shifted by its
//     largest value. a = -tau log Z, the price is a + b·m = E f + tau D.
//  2. The cold limit (Statement 4, quadratic wells): the plane of the roof at m touches f at the
//     contacts θ_j (roof.mjs, contacts); the well of contact j has width A_j = (2π g_j'')^{-1/2},
//     g = f - plane. If the roof's mixture is the only one, cooling selects it. If the contacts are more
//     than the mixture needs (a flat face with m strictly inside), cooling selects the weights of least
//     Σ w_j log(w_j/A_j) with mean m, i.e. w_j ∝ A_j e^{λ·u_j}: a Gibbs law on the contacts, found by the
//     same Newton's method. The price then has the leading terms
//        R_{f,tau} - R_f ≈ ½ tau log(1/tau) + tau Σ w_j log(w_j/A_j)        (Statements 3, 4).
//  3. At very high temperature the cost stops mattering: the spread is the von Mises law
//     e^{k cos(θ-φ)}/I_0(k) with I_1(k)/I_0(k) = |m| (Statement 2, f = 0).
//
// The page inlines this file verbatim (rebit/web/build.mjs strips only the word `export`), and
// test/rebit/web/cooling.test.mjs runs it in Node against runs/rebit/rb-analysis/cooling.json.
import { TAU, wrap, roofAt, contacts } from "./roof.mjs";

// ─── the Gibbs fit ─────────────────────────────────────────────────────────────────────────────

// The cost sampled on N equal angles (reused for every temperature and state).
export function costGrid(cost, N = 8192) {
  const c = new Float64Array(N), s = new Float64Array(N), f = new Float64Array(N);
  for (let j = 0; j < N; j++) { const t = (TAU * j) / N; c[j] = Math.cos(t); s[j] = Math.sin(t); f[j] = cost.f(t); }
  return { N, c, s, f };
}

// The normalised weights of e^{K·u - f/tau} on the grid, with log Z (Z relative to dν).
function gibbs(G, K1, K2, beta, w) {
  const { N, c, s, f } = G;
  let mx = -Infinity;
  for (let j = 0; j < N; j++) { const e = K1 * c[j] + K2 * s[j] - beta * f[j]; w[j] = e; if (e > mx) mx = e; }
  let S = 0;
  for (let j = 0; j < N; j++) { const v = Math.exp(w[j] - mx); w[j] = v; S += v; }
  for (let j = 0; j < N; j++) w[j] /= S;
  return mx + Math.log(S / N);
}
function moments(G, w) {
  const { N, c, s } = G;
  let e1 = 0, e2 = 0, c11 = 0, c12 = 0, c22 = 0;
  for (let j = 0; j < N; j++) { e1 += w[j] * c[j]; e2 += w[j] * s[j]; }
  for (let j = 0; j < N; j++) { const d1 = c[j] - e1, d2 = s[j] - e2; c11 += w[j] * d1 * d1; c12 += w[j] * d1 * d2; c22 += w[j] * d2 * d2; }
  return { e1, e2, c11, c12, c22 };
}

// Fit the Gibbs density with mean m at temperature tau. b0 = starting guess for the slope b (the
// roof's plane, or the fit at a nearby temperature, is a good one); tol = how closely the mean must
// match (the page's curves use 1e-9, everything else the default, rounding level).
// Returns { a, b: [b1, b2], K, value, meanCost, relEnt, w (grid probabilities), iters, err }.
export function fitGibbs(G, mx, my, tau, b0 = null, tol = 2e-15) {
  if (!(tau > 0)) throw new RangeError("fitGibbs: tau must be positive");
  if (Math.hypot(mx, my) >= 1) throw new RangeError("fitGibbs: |m| must be below 1");
  const beta = 1 / tau, w = new Float64Array(G.N), wt = new Float64Array(G.N);
  let K1 = b0 ? b0[0] / tau : 0, K2 = b0 ? b0[1] / tau : 0;
  let logZ = gibbs(G, K1, K2, beta, w), M = moments(G, w);
  let phi = logZ - K1 * mx - K2 * my, iters = 0, prev = Infinity, stall = 0;
  for (; iters < 100; iters++) {
    const g1 = M.e1 - mx, g2 = M.e2 - my, gn = Math.hypot(g1, g2);
    if (gn < tol) break;
    // at rounding level the residual stops shrinking: stop there
    stall = gn < 1e-11 && gn > 0.5 * prev ? stall + 1 : 0;
    if (stall >= 2) break;
    prev = gn;
    // Newton step on Φ (Hessian = Cov u), lightly damped against a near-singular covariance
    const eps = 1e-14 * (M.c11 + M.c22) + 1e-300;
    const h11 = M.c11 + eps, h22 = M.c22 + eps, h12 = M.c12, det = h11 * h22 - h12 * h12;
    const d1 = -(h22 * g1 - h12 * g2) / det, d2 = -(h11 * g2 - h12 * g1) / det;
    const slope = g1 * d1 + g2 * d2;
    let st = 1, ok = false;
    for (let k = 0; k < 60; k++, st *= 0.5) {
      const L = gibbs(G, K1 + st * d1, K2 + st * d2, beta, wt);
      const ph = L - (K1 + st * d1) * mx - (K2 + st * d2) * my;
      if (ph <= phi + 1e-4 * st * slope || (gn < 1e-7 && ph <= phi + 1e-15 * Math.abs(phi) + 1e-300)) {
        K1 += st * d1; K2 += st * d2; logZ = L; phi = ph; w.set(wt); ok = true; break;
      }
    }
    M = moments(G, w);
    if (!ok) break;
  }
  const { N, f } = G;
  let Ef = 0, D = 0;
  for (let j = 0; j < N; j++) { Ef += w[j] * f[j]; if (w[j] > 0) D += w[j] * Math.log(w[j] * N); }
  const a = -tau * logZ, b = [tau * K1, tau * K2];
  return { a, b, K: [K1, K2], value: a + b[0] * mx + b[1] * my, meanCost: Ef, relEnt: D, w, iters, err: Math.hypot(M.e1 - mx, M.e2 - my) };
}

// The density relative to dθ/2π at any angle, from a fit (the continuous formula, not the grid).
export function densityAt(cost, fit, t, tau) {
  return Math.exp((fit.a + fit.b[0] * Math.cos(t) + fit.b[1] * Math.sin(t) - cost.f(t)) / tau);
}

// ─── the cold limit ────────────────────────────────────────────────────────────────────────────

// The contacts of the roof's plane at m, the width of each well, and the weights cooling selects.
// Returns { roof, contacts: [{ t, g2, A, w, lo, hi }], tie, H, ok }:
//   w = selected cold weight; [lo, hi] = the range of that weight over all optimal mixtures;
//   tie = more than one optimal mixture; H = Σ w log(w/A) (the τ-coefficient of the price);
//   ok = false where the rule's hypothesis (quadratic wells) fails or the solve did not converge.
export function coldLimit(cost, mx, my, hull = null) {
  const roof = roofAt(cost, mx, my, hull);
  const P = roof.plane;
  let ts = contacts(cost, P, 1e-7);
  // every atom of the roof's mixture is a contact (keep the solver's angle if the grid missed one)
  for (const A of roof.atoms) if (!ts.some((t) => Math.abs(Math.atan2(Math.sin(t - A.t), Math.cos(t - A.t))) < 1e-4)) ts.push(A.t);
  ts = ts.map(wrap).sort((p, q) => p - q);
  const C = ts.map((t) => {
    const g2 = cost.d2(t) + P.b1 * Math.cos(t) + P.b2 * Math.sin(t);
    return { t, g2, A: g2 > 0 ? 1 / Math.sqrt(TAU * g2) : Infinity, w: 0, lo: 0, hi: 0 };
  });
  let ok = C.every((c) => c.g2 > 1e-6 && c.g2 < 1e6);  // quadratic wells only (the entropy at 0, π is not)
  const used = (c) => roof.atoms.find((A) => Math.abs(Math.atan2(Math.sin(c.t - A.t), Math.cos(c.t - A.t))) < 1e-4);
  let tie = false;
  if (C.length >= 4 && roof.atoms.length >= 2 && insideStrictly(C.map((c) => c.t), mx, my)) {
    tie = true;
    const sel = maxEntWeights(C.map((c) => c.t), C.map((c) => c.A), mx, my);
    if (sel) sel.forEach((v, j) => (C[j].w = v)); else ok = false;
    const R = weightRanges(C.map((c) => c.t), mx, my);
    R.forEach((r, j) => { C[j].lo = r[0]; C[j].hi = r[1]; });
  } else {
    for (const c of C) { const A = used(c); c.w = c.lo = c.hi = A ? A.w : 0; }
  }
  let H = 0;
  for (const c of C) if (c.w > 0) H += c.w * Math.log(c.w / c.A);
  return { roof, contacts: C, tie, H, ok };
}

// Is m strictly inside the convex polygon with corners at these angles (sorted)?
function insideStrictly(ts, mx, my) {
  const n = ts.length;
  let minD = Infinity;
  for (let j = 0; j < n; j++) {
    const a = ts[j], b = ts[(j + 1) % n];
    const ax = Math.cos(a), ay = Math.sin(a), bx = Math.cos(b), by = Math.sin(b);
    const cr = (bx - ax) * (my - ay) - (by - ay) * (mx - ax);
    minD = Math.min(minD, cr / Math.hypot(bx - ax, by - ay));
  }
  return minD > 1e-6;
}

// w_j ∝ A_j e^{λ·u_j} with mean m: Newton's method on the convex log Σ A_j e^{λ·u_j} - λ·m.
export function maxEntWeights(ts, As, mx, my) {
  const n = ts.length, cx = ts.map(Math.cos), sx = ts.map(Math.sin);
  let l1 = 0, l2 = 0;
  const evalAt = (l1, l2) => {
    const e = ts.map((_, j) => Math.log(As[j]) + l1 * cx[j] + l2 * sx[j]), M = Math.max(...e);
    const v = e.map((x) => Math.exp(x - M)), S = v.reduce((p, q) => p + q, 0);
    return { w: v.map((x) => x / S), F: M + Math.log(S) - l1 * mx - l2 * my };
  };
  let cur = evalAt(l1, l2);
  for (let it = 0; it < 200; it++) {
    const w = cur.w;
    let e1 = 0, e2 = 0; for (let j = 0; j < n; j++) { e1 += w[j] * cx[j]; e2 += w[j] * sx[j]; }
    const g1 = e1 - mx, g2 = e2 - my;
    if (Math.hypot(g1, g2) < 1e-15) return w;
    let c11 = 0, c12 = 0, c22 = 0;
    for (let j = 0; j < n; j++) { const d1 = cx[j] - e1, d2 = sx[j] - e2; c11 += w[j] * d1 * d1; c12 += w[j] * d1 * d2; c22 += w[j] * d2 * d2; }
    const det = c11 * c22 - c12 * c12;
    if (!(det > 0)) return null;
    const d1 = -(c22 * g1 - c12 * g2) / det, d2 = -(c11 * g2 - c12 * g1) / det;
    let st = 1, moved = false;
    for (let k = 0; k < 60; k++, st *= 0.5) {
      const nx = evalAt(l1 + st * d1, l2 + st * d2);
      if (nx.F <= cur.F + 1e-4 * st * (g1 * d1 + g2 * d2) || Math.hypot(g1, g2) < 1e-9) { l1 += st * d1; l2 += st * d2; cur = nx; moved = true; break; }
    }
    if (!moved) return Math.hypot(g1, g2) < 1e-10 ? w : null;
  }
  return null;
}

// The range of each weight over all mixtures of these corners with mean m (an optimal mixture of a
// flat face is any of them). Every vertex of that set of mixtures uses at most three corners, so it
// is enough to try every triangle of corners that contains m.
export function weightRanges(ts, mx, my) {
  const n = ts.length, lo = new Array(n).fill(Infinity), hi = new Array(n).fill(-Infinity);
  const P = ts.map((t) => [Math.cos(t), Math.sin(t)]);
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const [ax, ay] = P[i], [bx, by] = P[j], [cx, cy] = P[k];
    const det = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay);
    if (Math.abs(det) < 1e-14) continue;
    const wb = ((mx - ax) * (cy - ay) - (cx - ax) * (my - ay)) / det;
    const wc = ((bx - ax) * (my - ay) - (mx - ax) * (by - ay)) / det;
    const wa = 1 - wb - wc;
    if (Math.min(wa, wb, wc) < -1e-12) continue;
    const W = new Array(n).fill(0); W[i] = wa; W[j] = wb; W[k] = wc;
    for (let q = 0; q < n; q++) { lo[q] = Math.min(lo[q], Math.max(0, W[q])); hi[q] = Math.max(hi[q], Math.max(0, W[q])); }
  }
  return lo.map((l, q) => [l, hi[q]]);
}

// The probability the spread puts near each contact: every grid angle goes to the nearest contact
// (as in the node's Statement 4, Step 2). `nearest(G, ts)` is the assignment, reusable at every tau.
export function nearest(G, ts) {
  const idx = new Int8Array(G.N);
  for (let j = 0; j < G.N; j++) {
    let best = 0, bd = -Infinity;
    for (let q = 0; q < ts.length; q++) { const d = G.c[j] * Math.cos(ts[q]) + G.s[j] * Math.sin(ts[q]); if (d > bd) { bd = d; best = q; } }
    idx[j] = best;
  }
  return idx;
}
export function arcMasses(G, w, ts, idx = null) {
  const out = new Array(ts.length).fill(0);
  if (!ts.length) return out;
  idx = idx || nearest(G, ts);
  for (let j = 0; j < G.N; j++) out[idx[j]] += w[j];
  return out;
}

// The node's leading terms of the price above the roof: ½ τ log(1/τ) + τ H (quadratic wells).
export const leadingGap = (tau, H) => 0.5 * tau * Math.log(1 / tau) + tau * H;

// ─── infinitely hot: the von Mises law ─────────────────────────────────────────────────────────

// I_0(k) e^{-k} and I_1(k) e^{-k} by the trapezoid rule on M angles (exact to rounding for k ≤ ~500).
export function besselScaled(k, M = 2048) {
  let i0 = 0, i1 = 0;
  for (let j = 0; j < M; j++) { const t = (TAU * j) / M, e = Math.exp(k * (Math.cos(t) - 1)); i0 += e; i1 += e * Math.cos(t); }
  return { i0: i0 / M, i1: i1 / M };
}
// The concentration k with I_1(k)/I_0(k) = r (bisection on the increasing ratio).
export function vonMisesK(r) {
  if (r <= 0) return 0;
  let lo = 0, hi = 1;
  const ratio = (k) => { const B = besselScaled(k); return B.i1 / B.i0; };
  while (ratio(hi) < r && hi < 1e4) hi *= 2;
  for (let it = 0; it < 80; it++) { const mid = (lo + hi) / 2; if (ratio(mid) < r) lo = mid; else hi = mid; }
  return (lo + hi) / 2;
}
// The von Mises density relative to dθ/2π with mean m.
export function vonMises(mx, my) {
  const r = Math.hypot(mx, my), k = vonMisesK(r), phi = Math.atan2(my, mx), B = besselScaled(k);
  return { k, phi, p: (t) => Math.exp(k * (Math.cos(t - phi) - 1)) / B.i0 };
}

// ─── a sixth cost: four wells of unequal width ─────────────────────────────────────────────────
// f = sin²2θ (1 + 0.6 cos 2θ) = ½ + 0.15 cos 2θ − ½ cos 4θ − 0.15 cos 6θ: zero at the four quarter
// angles, so its roof is the flat square with those corners (plane y = 0), but the wells at 0 and π
// (g'' = 12.8) are narrower than those at ½π and 3π/2 (g'' = 3.2). The cost of the unequal-width
// check of test/rebit/rb-analysis/check_rb_analysis.py (runs/rebit/rb-analysis/checks.json).
export const WELLS = { label: "unequal wells", a: [0.5, 0, 0.15, 0, -0.5, 0, -0.15] };
