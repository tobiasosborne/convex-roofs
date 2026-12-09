// roof.mjs: the mathematics of the page "The roof on a circle", and nothing else.
//
// Question: for a cost f on the circle and a state m in the disc (m = z + i x, |m| <= 1), what is
// the rebit roof R_f(m) = min { sum_i p_i f(theta_i) : p_i >= 0, sum p_i = 1, sum p_i e^{i theta_i} = m },
// which ensemble attains it, and which affine function y(theta) = a + b1 cos(theta) + b2 sin(theta)
// certifies it (f - y >= 0 on the circle, = 0 at the atoms)?
//
// Method, in two stages.
//  1. The lower convex hull of the sampled curve (cos theta_j, sin theta_j, f(theta_j)), j < N, by
//     gift-wrapping across hull edges (every sample is a vertex, since the samples are in convex
//     position in the plane; the hull is a triangulation of the N-gon). This draws the pictures and
//     locates the piece of the roof that lies over m.
//  2. Newton's method on the exact optimality conditions, started from that piece: two atoms on a
//     chord (unknowns a, b1, b2, t1, t2, p) or three atoms of a flat face (a, b1, b2, t1, t2, t3), with
//     g = f - y vanishing to second order at each atom. Every answer carries a certificate: the
//     ensemble gives an upper bound (its cost), the witness y shifted down by the most negative value
//     of g on the circle gives a lower bound; err = upper - lower. No closed formula for a roof is used.
//
// The page inlines this file verbatim (rebit/web/build.mjs strips only the word `export`), and
// test/rebit/web/roof.test.mjs runs it in Node against runs/rebit/core/roof.csv.

export const TAU = 2 * Math.PI;

// ─── costs ─────────────────────────────────────────────────────────────────────────────────────
// A cost is { f(t), d1(t), d2(t) }: the function and its first two derivatives in theta.

// f(t) = a[0] + sum_{l>=1} a[l] cos(l t) + b[l] sin(l t)
export function trigCost(a, b = []) {
  const K = Math.max(a.length, b.length) - 1;
  const A = Array.from({ length: K + 1 }, (_, l) => a[l] || 0);
  const B = Array.from({ length: K + 1 }, (_, l) => (l ? b[l] || 0 : 0));
  return {
    kind: "trig", a: A, b: B, K,
    f(t) { let s = A[0]; for (let l = 1; l <= K; l++) s += A[l] * Math.cos(l * t) + B[l] * Math.sin(l * t); return s; },
    d1(t) { let s = 0; for (let l = 1; l <= K; l++) s += l * (B[l] * Math.cos(l * t) - A[l] * Math.sin(l * t)); return s; },
    d2(t) { let s = 0; for (let l = 1; l <= K; l++) s -= l * l * (A[l] * Math.cos(l * t) + B[l] * Math.sin(l * t)); return s; },
  };
}

// f(t) = h2((1 + cos t)/2) = h2(cos^2(t/2)), the entropy of a Z measurement on the pure rebit at t.
// f'(t) = -sin t log2|tan(t/2)|,  f''(t) = -1/ln 2 - cos t log2|tan(t/2)|  (+infinity at t = 0, pi).
const LN2 = Math.LN2;
export function entropyCost() {
  const xlx = (p) => (p > 0 ? p * Math.log2(p) : 0);
  return {
    kind: "ent",
    f(t) { const c = Math.cos(t / 2) ** 2, s = Math.sin(t / 2) ** 2; return -(xlx(c) + xlx(s)); },
    d1(t) { const s = Math.sin(t), q = Math.abs(Math.tan(t / 2)); return q === 0 || !isFinite(q) || s === 0 ? 0 : -s * Math.log2(q); },
    d2(t) { const q = Math.abs(Math.tan(t / 2)); if (q < 1e-150 || q > 1e150) return 1e15; return -1 / LN2 - Math.cos(t) * Math.log2(q); },
  };
}

// (1 - s) A + s B, for the page's calm change from one cost to the next.
export function mixCost(A, B, s) {
  return {
    kind: "mix",
    f: (t) => (1 - s) * A.f(t) + s * B.f(t),
    d1: (t) => (1 - s) * A.d1(t) + s * B.d1(t),
    d2: (t) => (1 - s) * A.d2(t) + s * B.d2(t),
  };
}

// The five example costs of waves/wave-04-tasks/_numerics-spec.md, exactly.
export const EXAMPLES = {
  sq: { label: "cos² θ", make: () => trigCost([0.5, 0, 0.5]) },
  c3: { label: "cos 3θ", make: () => trigCost([0, 0, 0, 1]) },
  c4: { label: "cos 4θ", make: () => trigCost([0, 0, 0, 0, 1]) },
  q4: { label: "a quartic", make: () => trigCost([0, 0.1, 0.4, 0.5, 0.6], [0, 0, 0.3, -0.2, 0.25]) },
  ent: { label: "entropy", make: () => entropyCost() },
};

// Real Fourier coefficients a_l, b_l (l <= L) of any cost, by the trapezoid rule on M points
// (exact for trigonometric polynomials of degree < M/2). Used only to show the entropy's sliders.
export function fourier(cost, L, M = 4096) {
  const a = new Array(L + 1).fill(0), b = new Array(L + 1).fill(0);
  for (let j = 0; j < M; j++) {
    const t = (TAU * j) / M, v = cost.f(t);
    for (let l = 0; l <= L; l++) { a[l] += v * Math.cos(l * t); b[l] += v * Math.sin(l * t); }
  }
  for (let l = 0; l <= L; l++) { a[l] *= (l ? 2 : 1) / M; b[l] *= (l ? 2 : 0) / M; }
  return { a, b };
}

// ─── stage 1: the lower hull of the sampled curve ──────────────────────────────────────────────

export function buildHull(cost, N = 360) {
  const th = new Float64Array(N), X = new Float64Array(N), Y = new Float64Array(N), H = new Float64Array(N);
  for (let j = 0; j < N; j++) { th[j] = (TAU * j) / N; X[j] = Math.cos(th[j]); Y[j] = Math.sin(th[j]); H[j] = cost.f(th[j]); }

  // Is sample c below the plane through samples i, j, k?
  const below = (i, j, k, c) => {
    const ux = X[j] - X[i], uy = Y[j] - Y[i], uz = H[j] - H[i];
    const vx = X[k] - X[i], vy = Y[k] - Y[i], vz = H[k] - H[i];
    let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    if (nz < 0) { nx = -nx; ny = -ny; nz = -nz; }
    return nx * (X[c] - X[i]) + ny * (Y[c] - Y[i]) + nz * (H[c] - H[i]) < -1e-15 * nz;
  };

  // Every boundary edge of the N-gon is a hull edge; (0, N-1) bounds the whole polygon. Each hull
  // edge (i, j), i < j, with samples strictly between, has one face on that side: its third vertex
  // is the first sample hit by a plane turning about the edge (one pass: the order is total).
  const tris = [];
  const stack = [[0, N - 1]];
  while (stack.length) {
    const [i, j] = stack.pop();
    if (j - i < 2) continue;
    let k = i + 1;
    for (let c = i + 2; c < j; c++) if (below(i, j, k, c)) k = c;
    tris.push([i, k, j]);
    stack.push([i, k], [k, j]);
  }

  // Each triangle: its plane y = a + b1 X + b2 Y, and whether it is part of a flat face (no side
  // joins neighbouring samples) or a thin piece of a ruled strip of chords.
  const info = tris.map(([i, k, j]) => {
    const gaps = [k - i, j - k, N - (j - i)];
    return { v: [i, k, j], gaps, flat: Math.min(...gaps) >= 2, plane: planeThrough(th[i], H[i], th[k], H[k], th[j], H[j]) };
  });

  // Flat faces: flat triangles that share an edge and a plane are one polygon (cos 4θ: a square).
  const parent = info.map((_, n) => n);
  const find = (n) => (parent[n] === n ? n : (parent[n] = find(parent[n])));
  const edgeOwner = new Map();
  const scale = 1 + Math.max(...H.map(Math.abs));
  info.forEach((T, n) => {
    if (!T.flat) return;
    const [i, k, j] = T.v;
    for (const [p, q] of [[i, k], [k, j], [i, j]]) {
      const key = p * N + q;
      if (edgeOwner.has(key)) {
        const m = edgeOwner.get(key), U = info[m];
        const other = U.v.find((w) => w !== p && w !== q);
        const off = H[other] - (T.plane.a + T.plane.b1 * X[other] + T.plane.b2 * Y[other]);
        if (Math.abs(off) < 1e-9 * scale) parent[find(m)] = find(n);
      } else edgeOwner.set(key, n);
    }
  });
  const groups = new Map();
  info.forEach((T, n) => {
    if (!T.flat) return;
    const r = find(n);
    if (!groups.has(r)) groups.set(r, new Set());
    T.v.forEach((w) => groups.get(r).add(w));
    T.face = r;
  });
  const faces = [...groups.entries()].map(([r, set]) => ({ id: r, v: [...set].sort((p, q) => p - q), plane: info[r].plane }));
  info.forEach((T) => { if (T.flat) T.face = faces.findIndex((F) => F.id === T.face); });

  // Interior edges (chords of the roof), each once, marked if it lies inside or on a flat face.
  const edges = new Map();
  info.forEach((T) => {
    const [i, k, j] = T.v;
    for (const [p, q] of [[i, k], [k, j], [i, j]]) {
      const gap = Math.min(q - p, N - (q - p));
      if (gap < 2) continue;
      const key = p * N + q;
      const e = edges.get(key) || { i: p, j: q, flat: false };
      if (T.flat) e.flat = true;
      edges.set(key, e);
    }
  });

  return { N, th, X, Y, H, tris: info, faces, edges: [...edges.values()], cost };
}

// The affine function a + b1 cos t + b2 sin t through three points (t, h) of the curve.
export function planeThrough(t1, h1, t2, h2, t3, h3) {
  const s = solve([[1, Math.cos(t1), Math.sin(t1)], [1, Math.cos(t2), Math.sin(t2)], [1, Math.cos(t3), Math.sin(t3)]], [h1, h2, h3]);
  return s ? { a: s[0], b1: s[1], b2: s[2] } : { a: (h1 + h2 + h3) / 3, b1: 0, b2: 0 };
}

// The hull triangle over (mx, my), with barycentric weights.
export function locate(hull, mx, my) {
  const { X, Y } = hull;
  let best = null, bestMin = -Infinity;
  for (const T of hull.tris) {
    const [i, k, j] = T.v;
    const d = (Y[k] - Y[j]) * (X[i] - X[j]) + (X[j] - X[k]) * (Y[i] - Y[j]);
    const l1 = ((Y[k] - Y[j]) * (mx - X[j]) + (X[j] - X[k]) * (my - Y[j])) / d;
    const l2 = ((Y[j] - Y[i]) * (mx - X[j]) + (X[i] - X[j]) * (my - Y[j])) / d;
    const l3 = 1 - l1 - l2, mn = Math.min(l1, l2, l3);
    if (mn > bestMin) { bestMin = mn; best = { T, w: [l1, l2, l3] }; if (mn >= 0) break; }
  }
  return best;
}

// ─── stage 2: exact optimality conditions, and the certificate ─────────────────────────────────

// Gaussian elimination with partial pivoting; null if singular.
export function solve(A0, b0) {
  const n = b0.length, A = A0.map((r) => r.slice()), b = b0.slice();
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
    if (!(Math.abs(A[p][c]) > 1e-300)) return null;
    [A[c], A[p]] = [A[p], A[c]]; [b[c], b[p]] = [b[p], b[c]];
    for (let r = c + 1; r < n; r++) {
      const f = A[r][c] / A[c][c];
      if (f === 0) continue;
      for (let q = c; q < n; q++) A[r][q] -= f * A[c][q];
      b[r] -= f * b[c];
    }
  }
  const x = new Array(n);
  for (let r = n - 1; r >= 0; r--) { let s = b[r]; for (let q = r + 1; q < n; q++) s -= A[r][q] * x[q]; x[r] = s / A[r][r]; }
  return x.every(Number.isFinite) ? x : null;
}

const norm = (r) => Math.sqrt(r.reduce((s, v) => s + v * v, 0));

function newton(res, jac, u0, iters = 60) {
  let u = u0.slice(), r = res(u), nr = norm(r);
  for (let it = 0; it < iters && nr > 1e-14; it++) {
    const d = solve(jac(u), r.map((v) => -v));
    if (!d) return null;
    let lam = 1, ok = false;
    while (lam > 1e-6) {
      const v = u.map((x, n) => x + lam * d[n]), rv = res(v), nv = norm(rv);
      if (Number.isFinite(nv) && nv < nr) { u = v; r = rv; nr = nv; ok = true; break; }
      lam /= 2;
    }
    if (!ok) break;
  }
  return nr < 1e-10 ? u : null;
}

// Rows g(t) = f - y and g'(t), and their derivatives in (a, b1, b2, t).
const gRows = (cost, a, b1, b2, t) => {
  const c = Math.cos(t), s = Math.sin(t);
  const g = cost.f(t) - a - b1 * c - b2 * s, g1 = cost.d1(t) + b1 * s - b2 * c, g2 = cost.d2(t) + b1 * c + b2 * s;
  return { g, g1, g2, c, s };
};

// Three atoms of a flat face: g(t_i) = g'(t_i) = 0, i = 1, 2, 3; weights from the mean.
function threeAtoms(cost, mx, my, t0, P0) {
  const res = (u) => { const r = []; for (let i = 0; i < 3; i++) { const q = gRows(cost, u[0], u[1], u[2], u[3 + i]); r.push(q.g, q.g1); } return r; };
  const jac = (u) => {
    const J = [];
    for (let i = 0; i < 3; i++) {
      const q = gRows(cost, u[0], u[1], u[2], u[3 + i]);
      const r1 = [-1, -q.c, -q.s, 0, 0, 0], r2 = [0, q.s, -q.c, 0, 0, 0];
      r1[3 + i] = q.g1; r2[3 + i] = q.g2;
      J.push(r1, r2);
    }
    return J;
  };
  const u = newton(res, jac, [P0.a, P0.b1, P0.b2, ...t0]);
  if (!u) return null;
  const t = u.slice(3).map(wrap);
  const w = solve([[1, 1, 1], t.map(Math.cos), t.map(Math.sin)], [1, mx, my]);
  if (!w || w.some((x) => x < -1e-9)) return null;
  return { atoms: t.map((tt, n) => ({ t: tt, w: Math.max(0, w[n]) })), plane: { a: u[0], b1: u[1], b2: u[2] } };
}

// Two atoms on a chord through m: g(t_i) = g'(t_i) = 0 and p e^{i t1} + (1 - p) e^{i t2} = m.
function twoAtoms(cost, mx, my, t0, p0, P0) {
  const res = (u) => {
    const [a, b1, b2, t1, t2, p] = u, q1 = gRows(cost, a, b1, b2, t1), q2 = gRows(cost, a, b1, b2, t2);
    return [q1.g, q1.g1, q2.g, q2.g1, p * q1.c + (1 - p) * q2.c - mx, p * q1.s + (1 - p) * q2.s - my];
  };
  const jac = (u) => {
    const [a, b1, b2, t1, t2, p] = u, q1 = gRows(cost, a, b1, b2, t1), q2 = gRows(cost, a, b1, b2, t2);
    return [
      [-1, -q1.c, -q1.s, q1.g1, 0, 0],
      [0, q1.s, -q1.c, q1.g2, 0, 0],
      [-1, -q2.c, -q2.s, 0, q2.g1, 0],
      [0, q2.s, -q2.c, 0, q2.g2, 0],
      [0, 0, 0, -p * q1.s, -(1 - p) * q2.s, q1.c - q2.c],
      [0, 0, 0, p * q1.c, (1 - p) * q2.c, q1.s - q2.s],
    ];
  };
  const u = newton(res, jac, [P0.a, P0.b1, P0.b2, t0[0], t0[1], p0]);
  if (!u) return null;
  const p = u[5];
  if (p < -1e-9 || p > 1 + 1e-9) return null;
  return { atoms: [{ t: wrap(u[3]), w: Math.min(1, Math.max(0, p)) }, { t: wrap(u[4]), w: Math.min(1, Math.max(0, 1 - p)) }], plane: { a: u[0], b1: u[1], b2: u[2] } };
}

export const wrap = (t) => { t %= TAU; return t < 0 ? t + TAU : t; };

// The least value of g = f - y on the circle: a grid of M points, then golden-section search
// on every grid minimum. Returns { gmin, tmin }.
export function minOfGap(cost, P, M = 2048) {
  const g = (t) => cost.f(t) - P.a - P.b1 * Math.cos(t) - P.b2 * Math.sin(t);
  const h = TAU / M, v = new Float64Array(M);
  for (let j = 0; j < M; j++) v[j] = g(j * h);
  let gmin = Infinity, tmin = 0;
  const R = (Math.sqrt(5) - 1) / 2;
  for (let j = 0; j < M; j++) {
    const l = v[(j + M - 1) % M], c = v[j], r = v[(j + 1) % M];
    if (!(c <= l && c <= r)) continue;
    let lo = (j - 1) * h, hi = (j + 1) * h;
    let x1 = hi - R * (hi - lo), x2 = lo + R * (hi - lo), f1 = g(x1), f2 = g(x2);
    for (let it = 0; it < 70; it++) {
      if (f1 < f2) { hi = x2; x2 = x1; f2 = f1; x1 = hi - R * (hi - lo); f1 = g(x1); }
      else { lo = x1; x1 = x2; f1 = f2; x2 = lo + R * (hi - lo); f2 = g(x2); }
    }
    const best = Math.min(c, f1, f2);
    if (best < gmin) { gmin = best; tmin = best === c ? j * h : f1 < f2 ? x1 : x2; }
  }
  return { gmin, tmin: wrap(tmin) };
}

// Where the plane touches f: every local minimum of g = f - y on the circle (grid of M points,
// golden-section search on each) at which g <= tol. On a flat face with more corners than the
// mixture uses (cos 4θ at m = 0), these are more points than the atoms. Sorted by angle.
export function contacts(cost, P, tol, M = 2048) {
  const g = (t) => cost.f(t) - P.a - P.b1 * Math.cos(t) - P.b2 * Math.sin(t);
  const h = TAU / M, v = new Float64Array(M), out = [];
  for (let j = 0; j < M; j++) v[j] = g(j * h);
  const R = (Math.sqrt(5) - 1) / 2;
  for (let j = 0; j < M; j++) {
    const l = v[(j + M - 1) % M], c = v[j], r = v[(j + 1) % M];
    if (!(c <= l && c <= r) || c > tol + 1e-2) continue;
    let lo = (j - 1) * h, hi = (j + 1) * h;
    let x1 = hi - R * (hi - lo), x2 = lo + R * (hi - lo), f1 = g(x1), f2 = g(x2);
    for (let it = 0; it < 70; it++) {
      if (f1 < f2) { hi = x2; x2 = x1; f2 = f1; x1 = hi - R * (hi - lo); f1 = g(x1); }
      else { lo = x1; x1 = x2; f1 = f2; x2 = lo + R * (hi - lo); f2 = g(x2); }
    }
    const best = Math.min(c, f1, f2), t = wrap(best === c ? j * h : f1 < f2 ? x1 : x2);
    if (best <= tol && !out.some((u) => Math.abs(Math.atan2(Math.sin(u - t), Math.cos(u - t))) < 2 * h)) out.push(t);
  }
  return out.sort((p, q) => p - q);
}

// The certificate of an ensemble and a witness: upper = its cost, lower = the witness at m shifted
// down by max(0, -min g). err = upper - lower >= 0 bounds |reported value - roof|.
export function certify(cost, mx, my, sol) {
  const atoms = sol.atoms.filter((A) => A.w >= 1e-12);
  const W = atoms.reduce((s, A) => s + A.w, 0);
  atoms.forEach((A) => (A.w /= W));
  const upper = atoms.reduce((s, A) => s + A.w * cost.f(A.t), 0);
  const ex = atoms.reduce((s, A) => s + A.w * Math.cos(A.t), 0) - mx;
  const ey = atoms.reduce((s, A) => s + A.w * Math.sin(A.t), 0) - my;
  const { gmin } = minOfGap(cost, sol.plane);
  const shift = Math.max(0, -gmin);
  const lower = sol.plane.a + sol.plane.b1 * mx + sol.plane.b2 * my - shift;
  // A mean that misses m by e moves the upper bound by at most |b| e (the witness's slope).
  const slope = Math.hypot(sol.plane.b1, sol.plane.b2), meanErr = Math.hypot(ex, ey);
  const err = Math.max(0, upper - lower) + slope * meanErr;
  return { value: upper, err, atoms: atoms.sort((p, q) => q.w - p.w), plane: sol.plane, gmin, kind: sol.kind };
}

// The roof at m, its ensemble and its witness. `hull` = buildHull(cost, N) (made if absent).
export function roofAt(cost, mx, my, hull = null) {
  const r = Math.hypot(mx, my);
  if (r > 1 + 1e-12) throw new RangeError("roofAt: |m| > 1, outside the disc of states");
  if (r >= 1 - 1e-12) {
    const t = wrap(Math.atan2(my, mx)), q = gRows(cost, 0, 0, 0, t);
    // On the circle the roof is f; the witness is any supporting line, reported here as the
    // tangent plane, which need not lie below f elsewhere (err is then 0 by definition).
    return { value: cost.f(t), err: 0, atoms: [{ t, w: 1 }], plane: { a: q.g, b1: 0, b2: 0 }, gmin: 0, kind: "point" };
  }
  hull = hull || buildHull(cost, 360);
  const L = locate(hull, mx, my);
  const { T, w } = L, { th, H, N } = hull;
  const [i, k, j] = T.v;
  const cands = [];

  if (T.flat) {
    const s = threeAtoms(cost, mx, my, [th[i], th[k], th[j]], T.plane);
    if (s) cands.push({ ...s, kind: "face" });
  }
  // Two atoms: a side that joins neighbouring samples is one atom, the opposite vertex the other.
  const verts = [i, k, j];
  for (let n = 0; n < 3; n++) {
    const p = verts[n], q = verts[(n + 1) % 3], o = verts[(n + 2) % 3];
    const gap = Math.min(Math.abs(q - p), N - Math.abs(q - p));
    if (!T.flat && gap !== 1) continue;
    let tp = th[p], tq = th[q];
    if (Math.abs(tq - tp) > Math.PI) (tq < tp ? (tq += TAU) : (tp += TAU));
    const wp = w[n], wq = w[(n + 1) % 3], wo = w[(n + 2) % 3];
    const t1 = wp + wq > 1e-12 ? (wp * tp + wq * tq) / (wp + wq) : (tp + tq) / 2;
    const s = twoAtoms(cost, mx, my, [t1, th[o]], Math.min(1, Math.max(0, 1 - wo)), T.plane);
    if (s) cands.push({ ...s, kind: "chord" });
  }
  if (!T.flat) {
    const s = threeAtoms(cost, mx, my, [th[i], th[k], th[j]], T.plane);
    if (s) cands.push({ ...s, kind: "face" });
  }
  // Fallback, always valid: the sampled hull itself (atoms at the three samples).
  cands.push({ atoms: verts.map((v, n) => ({ t: th[v], w: Math.max(0, w[n]) })), plane: T.plane, kind: "sampled" });

  let best = null;
  for (const c of cands) {
    const cert = certify(cost, mx, my, c);
    if (!best || cert.err < best.err) best = cert;
    if (best.err < 1e-11) break;
  }
  // A face whose ensemble came out with two atoms (m on its edge) is a chord.
  if (best.kind === "face" && best.atoms.length === 2) best.kind = "chord";
  if (best.kind === "face" && hull.tris && T.flat) best.face = T.face;
  return best;
}

// A rival mixture, for comparison only: the two eigenstates of the state m, i.e. the two ends of the
// diameter through m, with weights (1 + |m|)/2 and (1 - |m|)/2 (at m = 0 the diameter through
// theta = 0). Its mean is m, so its cost is an upper bound on the roof.
export function eigenMix(cost, mx, my) {
  const r = Math.min(1, Math.hypot(mx, my)), phi = r > 0 ? wrap(Math.atan2(my, mx)) : 0;
  const atoms = [{ t: phi, w: (1 + r) / 2 }, { t: wrap(phi + Math.PI), w: (1 - r) / 2 }];
  return { value: atoms[0].w * cost.f(atoms[0].t) + atoms[1].w * cost.f(atoms[1].t), atoms };
}

// The points of the numerics spec: r in {0, .1, ..., .9, .95, .99, 1}, phi = 2 pi j / 48.
export function specPoints() {
  const rs = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 1];
  const pts = [];
  for (const r of rs) for (let j = 0; j < (r === 0 ? 1 : 48); j++) {
    const phi = (TAU * j) / 48;
    pts.push({ r, j, mx: r * Math.cos(phi), my: r * Math.sin(phi) });
  }
  return pts;
}
