// bosons.mjs: the mathematics of the page "Bosons on a circle", and nothing else.
//
// Question: for N bosons in two modes, a cost given on the circle of real pure states, and a rebit
// state m = z + i x (|m| <= 1), what is the level
//     L_N(m) = min { Tr(H_N Γ) : Γ a state of the N bosons whose one-particle state is ρ(m) },
// which N-boson state attains it, and what does that state look like as the matrix G of
// nodes/rb-bosons.md (Statement 1: G = D_a^{-1} Γ D_a^{-1} in the circular occupation basis, which is
// constant along its diagonals exactly for mixtures of real condensates)?
//
// Method. Everything is done in the computational occupation basis |b> (b = number of bosons in
// |1>), where every operator of the page is a real symmetric (N+1)x(N+1) matrix: the one-body means
// Zbar = dΓ(Z)/N (diagonal) and Xbar = dΓ(X)/N (tridiagonal), and the cost operator H_N. A real Γ has
// <Y> = 0 automatically, and for a real H_N a real minimiser exists (average Γ with its conjugate),
// so the level is the small semidefinite programme
//     min <H, Γ>  subject to  Γ >= 0,  Tr Γ = 1,  <Zbar, Γ> = z,  <Xbar, Γ> = x,
// solved by a primal-dual interior-point method (the HKM direction with Mehrotra's corrector). Every
// answer carries its own check: the dual fields (y_z, y_x) give the lower bound
//     λ_min(H - y_z Zbar - y_x Xbar) + y_z z + y_x x       (valid for any fields),
// and the primal Γ gives the upper bound <H, Γ> up to its residual; `err` is their distance.
// On the rim (|m| = 1) the only state is the condensate, and its energy is returned directly.
// No closed formula for a level is used; test/rebit/web/bosons.test.mjs compares the answers with
// the closed forms of rb-bosons Statement 4 and with runs/rebit/rb-bosons/levels.json.
//
// The cost operators, as in nodes/rb-bosons.md and runs/rebit/rb-bosons/levels.json:
//   "zz"   cos^2 θ as Z⊗Z averaged over pairs of distinct bosons (the operator of bo-gap):
//          H = (dΓ(Z)^2 - N) / (N(N-1)), diagonal;
//   "harm" a trigonometric polynomial of degree k <= N by its harmonic extension (Statement 3):
//          frequency d is read off diagonal d of G alone;
//   "ent"  the entropy cost h2((1+cos θ)/2) by the logical yield M_N of Statement 9, diagonal.
//
// The page inlines this file verbatim (rebit/web/build.mjs strips only the word `export`), and test/rebit/web/bosons.test.mjs runs it in Node.

// ─── numbers ──────────────────────────────────────────────────────────────────────────────────
const LOGF = [0];
for (let i = 1; i <= 200; i++) LOGF[i] = LOGF[i - 1] + Math.log(i);
export function binom(n, k) { if (k < 0 || k > n) return 0; return Math.round(Math.exp(LOGF[n] - LOGF[k] - LOGF[n - k])); }
// a_{N,j}^2 = binom(N, j) / 2^N
export const aw = (N, j) => Math.exp(0.5 * (LOGF[N] - LOGF[j] - LOGF[N - j] - N * Math.LN2));

// dense real matrices as arrays of Float64Array rows
const zeros = (n) => Array.from({ length: n }, () => new Float64Array(n));
const eye = (n) => { const A = zeros(n); for (let i = 0; i < n; i++) A[i][i] = 1; return A; };
function mul(A, B) {
  const n = A.length, C = zeros(n);
  for (let i = 0; i < n; i++) { const Ai = A[i], Ci = C[i]; for (let k = 0; k < n; k++) { const a = Ai[k]; if (a === 0) continue; const Bk = B[k]; for (let j = 0; j < n; j++) Ci[j] += a * Bk[j]; } }
  return C;
}
const dot = (A, B) => { let s = 0; for (let i = 0; i < A.length; i++) for (let j = 0; j < A.length; j++) s += A[i][j] * B[i][j]; return s; };
// Tr(A B) for any square A, B
const trAB = (A, B) => { let s = 0; for (let i = 0; i < A.length; i++) for (let j = 0; j < A.length; j++) s += A[i][j] * B[j][i]; return s; };
const sym = (A) => { const n = A.length, S = zeros(n); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) S[i][j] = 0.5 * (A[i][j] + A[j][i]); return S; };
const lin = (terms, n) => { const R = zeros(n); for (const [c, M] of terms) if (c) for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) R[i][j] += c * M[i][j]; return R; };
const fro = (A) => Math.sqrt(dot(A, A));

// Cholesky factor (lower), or null when A is not positive definite
function chol(A) {
  const n = A.length, L = zeros(n);
  for (let j = 0; j < n; j++) {
    let d = A[j][j];
    for (let k = 0; k < j; k++) d -= L[j][k] * L[j][k];
    if (!(d > 0)) return null;
    const l = Math.sqrt(d); L[j][j] = l;
    for (let i = j + 1; i < n; i++) { let s = A[i][j]; for (let k = 0; k < j; k++) s -= L[i][k] * L[j][k]; L[i][j] = s / l; }
  }
  return L;
}
// L^{-1} (lower triangular)
function invL(L) {
  const n = L.length, R = zeros(n);
  for (let j = 0; j < n; j++) {
    R[j][j] = 1 / L[j][j];
    for (let i = j + 1; i < n; i++) { let s = 0; for (let k = j; k < i; k++) s -= L[i][k] * R[k][j]; R[i][j] = s / L[i][i]; }
  }
  return R;
}
const transpose = (A) => { const n = A.length, T = zeros(n); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) T[j][i] = A[i][j]; return T; };

// Eigenvalues (ascending) and eigenvectors (columns of V) of a real symmetric matrix, by cyclic Jacobi.
export function eigSym(A0) {
  const n = A0.length, A = A0.map((r) => Float64Array.from(r)), V = eye(n);
  for (let sweep = 0; sweep < 60; sweep++) {
    let off = 0, tot = 0;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = A[i][j] * A[i][j]; tot += v; if (i !== j) off += v; }
    if (off <= 1e-30 * tot || off === 0) break;
    for (let p = 0; p < n - 1; p++) for (let q = p + 1; q < n; q++) {
      const apq = A[p][q];
      if (Math.abs(apq) < 1e-300) continue;
      const th = (A[q][q] - A[p][p]) / (2 * apq);
      const t = Math.sign(th || 1) / (Math.abs(th) + Math.sqrt(th * th + 1));
      const c = 1 / Math.sqrt(t * t + 1), s = t * c;
      for (let k = 0; k < n; k++) { const akp = A[k][p], akq = A[k][q]; A[k][p] = c * akp - s * akq; A[k][q] = s * akp + c * akq; }
      for (let k = 0; k < n; k++) { const apk = A[p][k], aqk = A[q][k]; A[p][k] = c * apk - s * aqk; A[q][k] = s * apk + c * aqk; }
      for (let k = 0; k < n; k++) { const vkp = V[k][p], vkq = V[k][q]; V[k][p] = c * vkp - s * vkq; V[k][q] = s * vkp + c * vkq; }
    }
  }
  const idx = [...Array(n).keys()].sort((i, j) => A[i][i] - A[j][j]);
  return { values: idx.map((i) => A[i][i]), vectors: V.map((row) => Float64Array.from(idx.map((i) => row[i]))) };
}
export const lambdaMin = (A) => eigSym(A).values[0];

// The largest step a with M + a dM >= 0 (M positive definite); Infinity if every step is allowed.
function maxStep(M, dM) {
  const L = chol(M); if (!L) return 0;
  const Li = invL(L), K = mul(mul(Li, dM), transpose(Li));
  const lo = lambdaMin(sym(K));
  return lo >= 0 ? Infinity : -1 / lo;
}

// ─── the bosons ───────────────────────────────────────────────────────────────────────────────
// One-body means in computational occupations |b>, b = number of bosons in |1>.
export function oneBody(N) {
  const n = N + 1, Z = zeros(n), X = zeros(n);
  for (let b = 0; b <= N; b++) Z[b][b] = (N - 2 * b) / N;
  for (let b = 0; b < N; b++) X[b][b + 1] = X[b + 1][b] = Math.sqrt((b + 1) * (N - b)) / N;
  return { Z, X };
}

// The change of basis W[j][b] = <circular occupation j | computational occupation b>, as {re, im}:
// with |±> = (|0> ± i|1>)/√2 and j the number of bosons in |+>,
//   W[j][b] = i^b 2^{-N/2} sqrt(j!(N-j)!/(b!(N-b)!)) [v^j] (1+v)^{N-b} (1-v)^b.
export function circBasis(N) {
  const n = N + 1, re = zeros(n), im = zeros(n);
  for (let b = 0; b <= N; b++) {
    let poly = [1];
    const step = (sgn) => { const p = new Array(poly.length + 1).fill(0); for (let i = 0; i < poly.length; i++) { p[i] += poly[i]; p[i + 1] += sgn * poly[i]; } poly = p; };
    for (let k = 0; k < N - b; k++) step(1);
    for (let k = 0; k < b; k++) step(-1);
    const ph = [[1, 0], [0, 1], [-1, 0], [0, -1]][b % 4];
    for (let j = 0; j <= N; j++) {
      const mag = poly[j] * Math.exp(0.5 * (LOGF[j] + LOGF[N - j] - LOGF[b] - LOGF[N - b]) - 0.5 * N * Math.LN2);
      re[j][b] = mag * ph[0]; im[j][b] = mag * ph[1];
    }
  }
  return { re, im };
}

// complex helpers on {re, im} pairs of real matrices
function cmul(A, B) {
  const rr = mul(A.re, B.re), ii = mul(A.im, B.im), ri = mul(A.re, B.im), ir = mul(A.im, B.re), n = rr.length;
  const re = zeros(n), im = zeros(n);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { re[i][j] = rr[i][j] - ii[i][j]; im[i][j] = ri[i][j] + ir[i][j]; }
  return { re, im };
}
const cadj = (A) => ({ re: transpose(A.re), im: transpose(A.im).map((r) => r.map((v) => -v)) });

// The cost operator H_N (real symmetric, computational occupations) of a cost spec:
//   { op: "zz" } | { op: "harm", a: [a0, a1, ...], b: [0, b1, ...] } | { op: "ent" }
// For "harm", f(θ) = a0 + Σ a_l cos lθ + b_l sin lθ and f̂_l = (a_l - i b_l)/2.
export function costOperator(spec, N) {
  const n = N + 1;
  if (spec.op === "zz") {
    const H = zeros(n);
    for (let b = 0; b <= N; b++) H[b][b] = ((N - 2 * b) ** 2 - N) / (N * (N - 1));
    return H;
  }
  if (spec.op === "ent") {
    const H = zeros(n);
    for (let j = 0; j <= N; j++) {
      let s = 0;
      for (let l = 0; l <= Math.min(j, N - j); l++) { const f = binom(N, l) - binom(N, l - 1); if (f > 0) s += (f / binom(N, j)) * Math.log2(f); }
      H[j][j] = s / N;
    }
    return H;
  }
  if (spec.op === "harm") {
    const K = degree(spec);
    if (K > N) throw new Error(`a cost of degree ${K} needs at least ${K} bosons`);
    // in circular occupations: H = f̂_0 + Σ_d (f̂_d P_d + conj(f̂_d) P_d†), (P_d)_{t+d,t} = b_{N-d,t} / (a_t a_{t+d})
    const Hc = { re: zeros(n), im: zeros(n) };
    for (let j = 0; j <= N; j++) Hc.re[j][j] = spec.a[0] || 0;
    for (let d = 1; d <= K; d++) {
      const fr = (spec.a[d] || 0) / 2, fi = -(spec.b[d] || 0) / 2;
      if (!fr && !fi) continue;
      for (let t = 0; t + d <= N; t++) {
        const p = Math.exp(LOGF[N - d] - LOGF[t] - LOGF[N - d - t] - (N - d) * Math.LN2) / (aw(N, t) * aw(N, t + d));
        Hc.re[t + d][t] += fr * p; Hc.im[t + d][t] += fi * p;     // f̂_d P_d
        Hc.re[t][t + d] += fr * p; Hc.im[t][t + d] -= fi * p;     // its adjoint
      }
    }
    const W = circBasis(N), R = cmul(cadj(W), cmul(Hc, W));
    return sym(R.re);                                             // R.im vanishes (tested)
  }
  throw new Error(`unknown cost operator ${spec.op}`);
}
export function degree(spec) {
  if (spec.op === "zz") return 2;
  if (spec.op === "ent") return 1;
  let K = 0;
  for (let l = 1; l < Math.max(spec.a.length, spec.b.length); l++) if (Math.abs(spec.a[l] || 0) > 1e-12 || Math.abs(spec.b[l] || 0) > 1e-12) K = l;
  return K;
}
// The fewest bosons the page computes for: two, or the degree of the cost.
export const minBosons = (spec) => Math.max(2, degree(spec));

// The condensate |θ>^{⊗N}, |θ> = cos(θ/2)|0> + sin(θ/2)|1>, in computational occupations.
export function condensate(N, t) {
  const c = Math.cos(t / 2), s = Math.sin(t / 2), v = new Float64Array(N + 1);
  for (let b = 0; b <= N; b++) v[b] = Math.sqrt(binom(N, b)) * c ** (N - b) * s ** b;
  return v;
}

// ─── the semidefinite programme ────────────────────────────────────────────────────────────
// min <C, X> s.t. <A_i, X> = b_i (i < 3), X >= 0. Primal-dual interior point, HKM direction,
// Mehrotra predictor-corrector. Returns the best iterate seen, { X, y, iters }: in floating point
// the residuals stall near 1e-11, and the method is stopped there, or when a step fails.
function sdp(C, A, bv, tol = 1e-10) {
  const n = C.length, m = A.length;
  let X = lin([[1 / n, eye(n)]], n), S = eye(n), y = new Float64Array(m);
  let it = 0, best = null;
  const Aop = (M) => A.map((Ai) => trAB(Ai, M));
  const nb = 1 + Math.hypot(...bv), nc = 1 + fro(C);
  for (; it < 150; it++) {
    const Ax = Aop(X), rp = bv.map((v, i) => v - Ax[i]);
    const Rd = lin([[1, C], [-1, S], ...A.map((Ai, i) => [-y[i], Ai])], n);
    const mu = dot(X, S) / n;
    const ep = Math.hypot(...rp) / nb, ed = fro(Rd) / nc, gap = Math.abs(dot(C, X) - bv.reduce((s, v, i) => s + v * y[i], 0)) / (1 + Math.abs(dot(C, X)));
    const bad = Math.max(ep, ed, Math.min(n * mu, gap));
    if (!isFinite(bad)) break;
    if (!best || bad < best.bad) best = { X, y: Float64Array.from(y), bad, it };
    if (bad < tol || (best.bad < 1e-7 && it - best.it > 4)) break;
    const LS = chol(S); if (!LS) break;
    const Li = invL(LS), Si = mul(transpose(Li), Li);
    const XA = A.map((Aj) => mul(mul(X, Aj), Si));                 // X A_j S^{-1}
    const M = A.map((Ai) => XA.map((G) => trAB(Ai, G)));
    const XRdSi = mul(mul(X, Rd), Si);
    const direction = (sigma, corr) => {
      // rhs = rp - A(σμ S^{-1}) + A(X) + A(X Rd S^{-1}) + A(corr S^{-1})
      const T = lin([[-sigma * mu, Si], [1, X], [1, XRdSi], ...(corr ? [[1, mul(corr, Si)]] : [])], n);
      const rhs = rp.map((v, i) => v + trAB(A[i], T));
      const dy = solveSmall(M, rhs);
      const dS = lin([[1, Rd], ...A.map((Ai, i) => [-dy[i], Ai])], n);
      const dX = sym(lin([[sigma * mu, Si], [-1, X], [-1, mul(mul(X, dS), Si)], ...(corr ? [[-1, mul(corr, Si)]] : [])], n));
      return { dX, dS, dy };
    };
    const pre = direction(0, null);
    const ap = Math.min(1, maxStep(X, pre.dX)), ad = Math.min(1, maxStep(S, pre.dS));
    const muA = dot(lin([[1, X], [ap, pre.dX]], n), lin([[1, S], [ad, pre.dS]], n)) / n;
    const sigma = Math.min(1, Math.max(0, (muA / mu) ** 3));
    const D = direction(sigma, mul(pre.dX, pre.dS));
    const sp = Math.min(1, 0.98 * maxStep(X, D.dX)), sd = Math.min(1, 0.98 * maxStep(S, D.dS));
    X = lin([[1, X], [sp, D.dX]], n); S = lin([[1, S], [sd, D.dS]], n);
    for (let i = 0; i < m; i++) y[i] += sd * D.dy[i];
  }
  return { X: best.X, y: best.y, iters: it };
}
// Gaussian elimination with partial pivoting, for the 3x3 Schur complement.
function solveSmall(M0, r0) {
  const m = r0.length, M = M0.map((r) => Float64Array.from(r)), r = Float64Array.from(r0);
  for (let c = 0; c < m; c++) {
    let p = c; for (let i = c + 1; i < m; i++) if (Math.abs(M[i][c]) > Math.abs(M[p][c])) p = i;
    [M[c], M[p]] = [M[p], M[c]]; [r[c], r[p]] = [r[p], r[c]];
    for (let i = c + 1; i < m; i++) { const f = M[i][c] / M[c][c]; for (let k = c; k < m; k++) M[i][k] -= f * M[c][k]; r[i] -= f * r[c]; }
  }
  const x = new Float64Array(m);
  for (let i = m - 1; i >= 0; i--) { let s = r[i]; for (let k = i + 1; k < m; k++) s -= M[i][k] * x[k]; x[i] = s / M[i][i]; }
  return x;
}

// The level L_N(m) for the cost operator H (from costOperator(spec, N)) at m = mx + i my.
// Returns { value, lower, upper, err, Gamma (real, computational occupations), fields: {yz, yx} }.
// The one test for "m is on the rim" (a pure state), used by the solver and by everything the page
// says about the rim; the same tolerance as roof.mjs's roofAt.
export const RIM_TOL = 1e-12;
export const onRim = (mx, my) => Math.hypot(mx, my) >= 1 - RIM_TOL;
export function levelAt(H, N, mx, my) {
  const r = Math.hypot(mx, my), { Z, X } = oneBody(N);
  if (r > 1 + RIM_TOL) throw new Error("the state must lie in the disc, |m| <= 1");
  if (onRim(mx, my)) {
    const v = condensate(N, Math.atan2(my, mx)), n = N + 1, Gamma = zeros(n);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) Gamma[i][j] = v[i] * v[j];
    const e = dot(H, Gamma);
    return { value: e, lower: e, upper: e, err: 0, Gamma, fields: null, rim: true };
  }
  const { X: G, y } = sdp(H, [eye(N + 1), Z, X], [1, mx, my]);
  const yz = y[1], yx = y[2];
  const lower = lambdaMin(lin([[1, H], [-yz, Z], [-yx, X]], N + 1)) + yz * mx + yx * my;
  // the primal: make it a state (clip, renormalise), then restore its mean exactly by mixing in a
  // condensate (rb-bosons, "Numerical"); its energy is an upper bound
  const E = eigSym(G), n = N + 1, P = zeros(n);
  let tr = 0;
  for (let k = 0; k < n; k++) { const l = Math.max(0, E.values[k]); tr += l; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) P[i][j] += l * E.vectors[i][k] * E.vectors[j][k]; }
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) P[i][j] /= tr;
  const ez = dot(Z, P), ex = dot(X, P);
  // m = (1-w) e + w u with |u| = 1, w smallest: u = e + (m - e)/w on the circle
  const dx = mx - ez, dyv = my - ex;
  let Gamma = P, upper = dot(H, P);
  if (Math.hypot(dx, dyv) > 1e-15) {
    // solve |e + (m-e)/w| = 1 for w in (0, 1]
    const A2 = dx * dx + dyv * dyv, B2 = ez * dx + ex * dyv, C2 = ez * ez + ex * ex - 1;     // A s^2 + 2 B s + C = 0, s = 1/w
    const s = (-B2 + Math.sqrt(Math.max(0, B2 * B2 - A2 * C2))) / A2;                       // 1/w > 1
    const w = Math.min(1, 1 / s), ux = ez + dx / w, uy = ex + dyv / w;
    const v = condensate(N, Math.atan2(uy, ux)), Q = zeros(n);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) Q[i][j] = (1 - w) * P[i][j] + w * v[i] * v[j];
    Gamma = Q; upper = dot(H, Q);
  }
  const value = 0.5 * (lower + upper);
  return { value, lower, upper, err: upper - lower, Gamma, fields: { yz, yx }, rim: false };
}

// ─── the matrix G of Statement 1, and the Toeplitz matrix of a mixture of condensates ──────────
// G = D^{-1} W Γ W† D^{-1}: complex, (N+1)x(N+1), rows and columns counting bosons in |+>.
export function toG(Gamma, N) {
  const W = circBasis(N), Gc = cmul(cmul(W, { re: Gamma, im: zeros(N + 1) }), cadj(W));
  for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) { const s = aw(N, j) * aw(N, l); Gc.re[j][l] /= s; Gc.im[j][l] /= s; }
  return Gc;
}
// T_{jl} = c_{l-j}, c_d = Σ_i p_i e^{i d θ_i}, for atoms [{t, w}]
export function toeplitz(atoms, N) {
  const n = N + 1, re = zeros(n), im = zeros(n);
  for (let j = 0; j < n; j++) for (let l = 0; l < n; l++) {
    const d = l - j; let cr = 0, ci = 0;
    for (const A of atoms) { cr += A.w * Math.cos(d * A.t); ci += A.w * Math.sin(d * A.t); }
    re[j][l] = cr; im[j][l] = ci;
  }
  return { re, im };
}
// The state of a mixture of condensates, Γ = W† D T D W (computational occupations, real part):
// used by the test to check Statement 1 both ways.
export function mixtureState(atoms, N) {
  const n = N + 1, G = zeros(n);
  for (const A of atoms) { const v = condensate(N, A.t); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) G[i][j] += A.w * v[i] * v[j]; }
  return G;
}
// How far a matrix is from being constant along its diagonals, in the weighted sense of the
// programme: the largest |G_{t,t+d} - (weighted mean of diagonal d)| over entries with weight.
export function offToeplitz(G, N) {
  let worst = 0;
  for (let d = 0; d <= N; d++) {
    let sr = 0, si = 0, sw = 0;
    for (let t = 0; t + d <= N; t++) { const w = Math.exp(LOGF[N - d] - LOGF[t] - LOGF[N - d - t] - (N - d) * Math.LN2); sr += w * G.re[t][t + d]; si += w * G.im[t][t + d]; sw += w; }
    for (let t = 0; t + d <= N; t++) worst = Math.max(worst, Math.hypot(G.re[t][t + d] - sr / sw, G.im[t][t + d] - si / sw));
  }
  return worst;
}

export const energy = (H, Gamma) => dot(H, Gamma);
export const means = (Gamma, N) => { const { Z, X } = oneBody(N); return { z: dot(Z, Gamma), x: dot(X, Gamma) }; };
