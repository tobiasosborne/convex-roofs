// cooling.mjs: the mathematics of the page "Cooling", and nothing else.
//
// Question: for a cost f on the circle, a state m (|m| < 1) and a temperature tau > 0, what is the
// cheapest smooth spread of pure states with mean m once every spread is charged tau times its
// relative entropy to the uniform one,
//     R_{f,tau}(m) = min { ∫ f dμ + tau D(μ || dθ/2π) : ∫ e^{iθ} dμ = m } ,
// and how does it gather onto the atoms of the roof as tau -> 0? (nodes/rb-analysis.md, Statements
// 2-4: accepted, review round 1.)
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
import { TAU, wrap, roofAt, contacts, buildHull } from "./roof.mjs";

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

// The roof, certified. roofAt (roof.mjs) returns a mixture with mean m (its cost: an upper bound)
// and a plane (shifted below the cost: a lower bound); err = upper − lower. Its Newton's method is
// started from a sampled hull, and where that start is poor (the quartic at m = 0.6 − 0.1i on 360
// angles) it falls back to the sampled hull itself, whose bracket is wide. So: retry on other hulls
// until the two bounds agree to ROOF_TOL; if none does, return the bracket, certified = false, and
// the page draws no cold limit. `hullOf(N)` gives the hull on N angles (cached: see hullsOf).
export const ROOF_TOL = 1e-9;
export const ROOF_RETRY = [360, 361, 719, 1440, 2881];
export function hullsOf(cost, first = null) {
  const cache = new Map();
  if (first) cache.set(first.N, first);
  return (N) => { if (!cache.has(N)) cache.set(N, buildHull(cost, N)); return cache.get(N); };
}
export function certifiedRoof(cost, mx, my, hullOf = hullsOf(cost)) {
  let best = null;
  for (const N of ROOF_RETRY) {
    const r = roofAt(cost, mx, my, hullOf(N));
    if (!best || r.err < best.err) best = { ...r, hullN: N };
    if (best.err <= ROOF_TOL) break;
  }
  return { ...best, certified: best.err <= ROOF_TOL, upper: best.value, lower: best.value - best.err };
}

// Are these weights a mixture of the contacts with mean m (non-negative, total one, mean m)?
export function checkWeights(w, ts, mx, my, tol = 1e-9) {
  if (!w || w.length !== ts.length || w.some((v) => !Number.isFinite(v) || v < -tol)) return false;
  let s = 0, ex = 0, ey = 0;
  w.forEach((v, j) => { s += v; ex += v * Math.cos(ts[j]); ey += v * Math.sin(ts[j]); });
  return Math.abs(s - 1) <= tol && Math.hypot(ex - mx, ey - my) <= tol;
}

// The contacts of the roof's plane at m, the width of each well, and the weights cooling selects.
// Returns { roof, contacts: [{ t, g2, well, kinkDist, quad, A, w, lo, hi }], tie, H, ok, certified, wOk }:
//   well = "parabola" | "kink" | "unsure" (wellOf), kinkDist = the distance to the cost's nearest kink;
//   quad = the well at t is a parabola at the bottom (well === "parabola");
//   w = selected cold weight; [lo, hi] = the range of that weight over all optimal mixtures;
//   tie = more than one optimal mixture; H = Σ w log(w/A) (the τ-coefficient of the price);
//   certified = the roof's two bounds agree (else no contacts, and nothing of the cold limit is drawn);
//   wOk = the weights pass checkWeights; ok = also every well quadratic (the rule's hypothesis).
// `hull` is a hull (buildHull) or a hullsOf function.
export function coldLimit(cost, mx, my, hull = null) {
  const hullOf = typeof hull === "function" ? hull : hullsOf(cost, hull);
  const roof = certifiedRoof(cost, mx, my, hullOf);
  if (!roof.certified) return { roof, contacts: [], tie: false, H: NaN, ok: false, certified: false, wOk: false };
  const P = roof.plane;
  let ts = contacts(cost, P, 1e-7);
  // every atom of the roof's mixture is a contact (keep the solver's angle if the grid missed one)
  for (const A of roof.atoms) if (!ts.some((t) => Math.abs(Math.atan2(Math.sin(t - A.t), Math.cos(t - A.t))) < 1e-4)) ts.push(A.t);
  ts = ts.map(wrap).sort((p, q) => p - q);
  const C = ts.map((t) => {
    const g2 = cost.d2(t) + P.b1 * Math.cos(t) + P.b2 * Math.sin(t), W = wellOf(cost, P, t, g2);
    return { t, g2, well: W.well, kinkDist: W.kinkDist, quad: W.well === "parabola", A: g2 > 0 ? 1 / Math.sqrt(TAU * g2) : Infinity, w: 0, lo: 0, hi: 0 };
  });
  const quad = C.every((c) => c.quad);  // quadratic wells only (the entropy at 0, π is not)
  const used = (c) => roof.atoms.find((A) => Math.abs(Math.atan2(Math.sin(c.t - A.t), Math.cos(c.t - A.t))) < 1e-4);
  let tie = false, sel = null;
  if (C.length >= 4 && roof.atoms.length >= 2 && insideStrictly(C.map((c) => c.t), mx, my)) {
    tie = true;
    sel = quad ? selectWeights(C.map((c) => c.t), C.map((c) => c.A), mx, my) : null;
    const R = weightRanges(C.map((c) => c.t), mx, my);
    R.forEach((r, j) => { C[j].lo = r[0]; C[j].hi = r[1]; });
  } else {
    sel = C.map((c) => { const A = used(c); return A ? A.w : 0; });
    C.forEach((c, j) => (c.lo = c.hi = sel[j]));
  }
  const wOk = checkWeights(sel, ts, mx, my, 1e-7);
  if (wOk) sel.forEach((v, j) => (C[j].w = Math.max(0, v)));
  let H = 0;
  for (const c of C) if (c.w > 0) H += c.w * Math.log(c.w / c.A);
  return { roof, contacts: C, tie, H: wOk ? H : NaN, ok: quad && wOk, certified: true, wOk };
}

// The angles where the cost is not twice differentiable: the entropy's kinks at 0 and π (there f″ = +∞:
// near 0, f ≈ (θ²/4 ln 2) log(1/θ²)); the trigonometric costs have none. Known from the cost, not measured.
export const kinksOf = (cost) => (cost.kind === "ent" ? [0, Math.PI] : []);
const angDist = (a, b) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b)));

// What kind of well the plane's gap g = f − plane has at its zero t (Statement 4 needs the hypothesis
// "a parabola at the bottom", g ≈ ½ g″ (θ − t)² with 0 < g″ < ∞, for the √τ width and A = (2π g″)^{-1/2}):
//   "kink"     t is a kink of the cost (kinksOf, to rounding, 10⁻¹⁵): g″ is infinite, not a parabola
//              (for the entropy: m on its real axis, where its contacts lie within 3·10⁻¹⁸ of 0 and π;
//              r4/kinkdist.mjs). Decided from the cost and the contact alone.
//   "parabola" t is a smooth point and the well, measured, is one (quadraticWell, with steps that stay
//              on t's side of the nearest kink: at most an eighth of the way to it).
//   "unsure"   anything else: a smooth point whose measurement fails or would need steps too small to
//              trust (a kink closer than 8·10⁻⁵), or g″ outside (10⁻⁶, 10⁶). The page then says nothing.
export function wellOf(cost, P, t, g2) {
  const kinkDist = Math.min(Infinity, ...kinksOf(cost).map((k) => angDist(t, k)));
  if (kinkDist < 1e-15) return { well: "kink", kinkDist };
  const h = Math.min(1e-3, kinkDist / 8);
  if (h < 1e-5) return { well: "unsure", kinkDist };
  return { well: quadraticWell(cost, P, t, g2, h) ? "parabola" : "unsure", kinkDist };
}

// Does the well of g = f − plane at its zero t, measured, look like the parabola ½ g2 (θ − t)²? Its second
// differences 2g(t ± h)/h² at steps h and 3h (default 10⁻³) must both agree with g2 to 2 % (for a smooth
// cost they differ from it by about h² g⁗/12; for θ² log(1/θ) by the change of log(1/h), about 15 %). The
// steps must not reach a kink (wellOf chooses them): a step across one measures the kink, not the well.
export function quadraticWell(cost, P, t, g2, h0 = 1e-3) {
  if (!(g2 > 1e-6 && g2 < 1e6)) return false;
  const g = (u) => cost.f(u) - P.a - P.b1 * Math.cos(u) - P.b2 * Math.sin(u);
  return [h0, 3 * h0].every((h) => Math.abs((g(t + h) + g(t - h) - 2 * g(t)) / (h * h) / g2 - 1) < 0.02);
}

// What the page may say of the peak at contact c (from coldLimit) at temperature tau:
//   { width }             about √(τ/g″) wide: the well is a parabola and the peak lies well inside the
//                         smooth part around t (width at most a quarter of the way to the nearest kink);
//   { notParabola: true } t is a kink (the entropy on its real axis): no width, and the node gives none;
//   null                  unsure: say nothing.
export function peakWidth(c, tau) {
  if (c.well === "kink") return { notParabola: true };
  if (c.well !== "parabola") return null;
  const width = Math.sqrt(tau / c.g2);
  return width <= c.kinkDist / 4 ? { width } : null;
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

// The weights cooling selects at a tie (Statement 4, quadratic wells): among the mixtures of the
// contacts with mean m, the one of least H_A(w) = Σ w_j log(w_j/A_j). Four corners (every tie of the
// page's costs) leave one free weight: w = w0 + s d on an interval, and H_A is strictly convex in s,
// so bisection on its derivative Σ d_j log(w_j/A_j) finds it (it runs from −∞ to +∞ across the
// interval). More corners: Newton on the dual, w_j ∝ A_j e^{λ·u_j}. Either way the answer is checked
// (checkWeights) before it is returned; null if it fails.
export function selectWeights(ts, As, mx, my) {
  const w = ts.length === 4 ? fourCorners(ts, As, mx, my) : maxEntWeights(ts, As, mx, my);
  return checkWeights(w, ts, mx, my, 1e-9) ? w : null;
}
function fourCorners(ts, As, mx, my) {
  const u = ts.map((t) => [1, Math.cos(t), Math.sin(t)]);
  // a mixture with mean m: the corners of some triangle that contains m
  let w0 = null;
  for (let i = 0; i < 4 && !w0; i++) {
    const T = [0, 1, 2, 3].filter((q) => q !== i);
    const M = [0, 1, 2].map((r) => T.map((q) => u[q][r])), rhs = [1, mx, my];
    const x = solve3(M, rhs);
    if (x && x.every((v) => v >= -1e-12)) { w0 = [0, 0, 0, 0]; T.forEach((q, n) => (w0[q] = Math.max(0, x[n]))); }
  }
  if (!w0) return null;
  // the direction that keeps total and mean: the 3×4 system's null vector (signed 3×3 minors)
  const d = [0, 1, 2, 3].map((q) => { const T = [0, 1, 2, 3].filter((r) => r !== q); return (q % 2 ? -1 : 1) * det3([0, 1, 2].map((r) => T.map((c) => u[c][r]))); });
  let lo = -Infinity, hi = Infinity;
  d.forEach((dj, j) => { if (dj > 0) lo = Math.max(lo, -w0[j] / dj); else if (dj < 0) hi = Math.min(hi, -w0[j] / dj); });
  if (!(hi > lo)) return w0;                                     // a single mixture (m on a side)
  const at = (s) => w0.map((v, j) => Math.max(0, v + s * d[j]));
  const slope = (s) => at(s).reduce((acc, v, j) => acc + d[j] * Math.log(v / As[j]), 0);
  for (let it = 0; it < 200 && hi - lo > 1e-17 * (1 + Math.abs(lo)); it++) {
    const mid = (lo + hi) / 2, g = slope(mid);
    if (g < 0) lo = mid; else if (g > 0) hi = mid; else { lo = hi = mid; }
  }
  return at((lo + hi) / 2);
}
const det3 = (M) => M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
function solve3(M, b) {
  const D = det3(M);
  if (Math.abs(D) < 1e-14) return null;
  return [0, 1, 2].map((c) => det3(M.map((row, r) => row.map((v, k) => (k === c ? b[r] : v)))) / D);
}

// w_j ∝ A_j e^{λ·u_j} with mean m: Newton's method on the convex log Σ A_j e^{λ·u_j} - λ·m. Stops when
// the residual stops shrinking (at rounding level); the caller checks the answer.
export function maxEntWeights(ts, As, mx, my) {
  const n = ts.length, cx = ts.map(Math.cos), sx = ts.map(Math.sin);
  let l1 = 0, l2 = 0;
  const evalAt = (l1, l2) => {
    const e = ts.map((_, j) => Math.log(As[j]) + l1 * cx[j] + l2 * sx[j]), M = Math.max(...e);
    const v = e.map((x) => Math.exp(x - M)), S = v.reduce((p, q) => p + q, 0);
    return { w: v.map((x) => x / S), F: M + Math.log(S) - l1 * mx - l2 * my };
  };
  let cur = evalAt(l1, l2), prev = Infinity;
  for (let it = 0; it < 200; it++) {
    const w = cur.w;
    let e1 = 0, e2 = 0; for (let j = 0; j < n; j++) { e1 += w[j] * cx[j]; e2 += w[j] * sx[j]; }
    const g1 = e1 - mx, g2 = e2 - my, gn = Math.hypot(g1, g2);
    if (gn < 1e-15 || (gn < 1e-11 && gn > 0.5 * prev)) return w;
    prev = gn;
    let c11 = 0, c12 = 0, c22 = 0;
    for (let j = 0; j < n; j++) { const d1 = cx[j] - e1, d2 = sx[j] - e2; c11 += w[j] * d1 * d1; c12 += w[j] * d1 * d2; c22 += w[j] * d2 * d2; }
    const det = c11 * c22 - c12 * c12;
    if (!(det > 0)) return null;
    const d1 = -(c22 * g1 - c12 * g2) / det, d2 = -(c11 * g2 - c12 * g1) / det;
    let st = 1, moved = false;
    for (let k = 0; k < 60; k++, st *= 0.5) {
      const nx = evalAt(l1 + st * d1, l2 + st * d2);
      if (nx.F <= cur.F + 1e-4 * st * (g1 * d1 + g2 * d2) || gn < 1e-9) { l1 += st * d1; l2 += st * d2; cur = nx; moved = true; break; }
    }
    if (!moved) return w;
  }
  return cur.w;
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
