// num.mjs: small numerical helpers shared by the maths modules of the explainer. No drawing code.
// Entropies in bits.

export const LN2 = Math.LN2;
export function log2(x) { return Math.log(x) / LN2; }

// -x log2 x, with 0 log 0 = 0
export function eta(x) { return x > 0 ? -x * Math.log(x) / LN2 : 0; }

// Shannon entropy of a list of non-negative weights (normalised here; an all-zero list has entropy 0)
export function shannon(w) {
  let t = 0;
  for (const x of w) t += x;
  if (!(t > 0)) return 0;
  let h = 0;
  for (const x of w) h += eta(x / t);
  return h;
}

// binary entropy
export function h2(p) { return eta(p) + eta(1 - p); }

// formation of the house state rho_s = (I + s X)/2 on span{00, 11} (rb-formation): F(s) = h2((1 + sqrt(1 - s^2))/2)
export function Fhouse(s) {
  const a = Math.abs(s);
  if (a > 1 + 1e-12) throw new RangeError("Fhouse: |s| must be at most 1");
  return h2((1 + Math.sqrt(Math.max(0, 1 - a * a))) / 2);
}

// Rényi entropy of order p (p > 0, p != 1; p = Infinity allowed) of a probability list, in bits
export function renyi(w, p) {
  let t = 0;
  for (const x of w) t += x;
  if (!(t > 0)) return 0;
  // next to order 1 the power-sum formula divides a cancellation by 1 − p; the Shannon value is then
  // accurate to |p − 1| times a bounded factor, far below display precision
  if (p === 1 || Math.abs(p - 1) < 1e-7) return shannon(w);
  if (p === Infinity) return -log2(Math.max(...w) / t);
  let s = 0;
  for (const x of w) if (x > 0) s += Math.pow(x / t, p);
  return log2(s) / (1 - p);
}

// eigenvalues (ascending) and eigenvectors (columns) of a real symmetric matrix, cyclic Jacobi
export function symEig(A0) {
  const n = A0.length;
  const A = A0.map((r) => r.slice());
  const V = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => (i === j ? 1 : 0)));
  for (let sweep = 0; sweep < 100; sweep++) {
    let off = 0;
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) off += A[i][j] * A[i][j];
    if (off < 1e-30) break;
    for (let p = 0; p < n; p++) {
      for (let q = p + 1; q < n; q++) {
        if (Math.abs(A[p][q]) < 1e-300) continue;
        const theta = (A[q][q] - A[p][p]) / (2 * A[p][q]);
        const t = Math.sign(theta || 1) / (Math.abs(theta) + Math.sqrt(theta * theta + 1));
        const c = 1 / Math.sqrt(t * t + 1), s = t * c;
        for (let k = 0; k < n; k++) {
          const akp = A[k][p], akq = A[k][q];
          A[k][p] = c * akp - s * akq;
          A[k][q] = s * akp + c * akq;
        }
        for (let k = 0; k < n; k++) {
          const apk = A[p][k], aqk = A[q][k];
          A[p][k] = c * apk - s * aqk;
          A[q][k] = s * apk + c * aqk;
        }
        for (let k = 0; k < n; k++) {
          const vkp = V[k][p], vkq = V[k][q];
          V[k][p] = c * vkp - s * vkq;
          V[k][q] = s * vkp + c * vkq;
        }
      }
    }
  }
  const idx = [...Array(n).keys()].sort((i, j) => A[i][i] - A[j][j]);
  return { values: idx.map((i) => A[i][i]), vectors: idx.map((i) => V.map((r) => r[i])) };
}

// von Neumann entropy (bits) of a real symmetric positive matrix
export function vnEntropy(A) { return shannon(symEig(A).values.map((x) => Math.max(0, x))); }

// log2(N!) for real N >= 0, by a Stirling series above 20 and an exact sum below
export function log2Factorial(N) {
  if (!(N >= 0)) throw new RangeError("log2Factorial: N must be non-negative");
  if (N < 20 && Number.isInteger(N)) {
    let s = 0;
    for (let k = 2; k <= N; k++) s += Math.log(k);
    return s / LN2;
  }
  const x = N + 1;
  const lg = (x - 0.5) * Math.log(x) - x + 0.5 * Math.log(2 * Math.PI) + 1 / (12 * x) - 1 / (360 * x ** 3) + 1 / (1260 * x ** 5);
  return lg / LN2;
}

// bisection for a root of a continuous f on [a, b] with f(a), f(b) of opposite signs
export function bisect(f, a, b, tol = 1e-13) {
  let fa = f(a), fb = f(b);
  if (fa === 0) return a;
  if (fb === 0) return b;
  if (fa * fb > 0) throw new RangeError("bisect: no sign change");
  for (let i = 0; i < 200 && b - a > tol; i++) {
    const m = (a + b) / 2, fm = f(m);
    if (fm === 0) return m;
    if (fa * fm < 0) { b = m; fb = fm; } else { a = m; fa = fm; }
  }
  return (a + b) / 2;
}

// a seeded generator of uniform numbers in [0, 1) (mulberry32), for reproducible random draws
export function rng(seed) {
  let a = seed | 0;
  return () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
