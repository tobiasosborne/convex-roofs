// meanfield.mjs: demos 3 and 4 (mc-meanfield, Statements 1 and 2). No drawing code.
import { shannon } from "./num.mjs";

// ── Demo 3: the pair interaction J Z⊗Z on n qubit sites, every pair with equal weight ────────────────
// Energy per site H_n/n = C(n,2)^{-1} sum_{i<j} J Z_i Z_j = J (M^2 - n) / (n (n - 1)) on a string with
// magnetisation M = sum_i Z_i. The prescribed mean one-site state is diag((1+m)/2, (1-m)/2).
// The Hamiltonian is diagonal in the Z basis, so dephasing any state keeps its energy and its diagonal
// marginals: the constrained minimum is a linear programme over laws of M with mean n m (exact below).
// the lower end of Fig. 4's log scale: every positive gap the demo can show (m on its 0.01 grid, 2 ≤ n ≤ 1024)
// lies above it, the least being 1559/81840000 ≈ 1.905×10⁻⁵ at |m| = 0.99, n = 1024 (meanfield.test.mjs)
export const GAP_FLOOR = 1e-5;
// a computed gap at most this is an analytic zero (J = −1 at every m, or |m| = 1): the zero row of Fig. 4
export const GAP_ZERO = 1e-12;
export function pairPrices(J, m, n) {
  if (!(J === 1 || J === -1)) throw new RangeError("pairPrices: J is +1 or -1");
  if (!(m >= -1 && m <= 1)) throw new RangeError("pairPrices: m must lie in [-1, 1]");
  if (!(Number.isInteger(n) && n >= 2)) throw new RangeError("pairPrices: n is an integer >= 2");
  const single = J * m * m || 0; // the one product power with this marginal: f(gamma) = J (Tr Z gamma)^2
  const mixture = J > 0 ? J * m * m : J; // least mean of J z^2 over laws on the Bloch ball with mean z = m
  const EM2 = J > 0 ? leastSecondMoment(n, m) : n * n; // J < 0: put all weight on M = ±n
  const exact = (J * (EM2 - n)) / (n * (n - 1));
  const bound = Math.min(2, (6 * (2 + Math.SQRT2)) / n); // ‖h‖ = 1, d = 2, k = 2 in Statement 1
  // the components of the best mixture of powers: for J = −1, "all up" and "all down" with weights (1 ± m)/2;
  // for J = +1, the single power of the prescribed state
  const parts = J < 0 ? [{ z: 1, w: (1 + m) / 2 }, { z: -1, w: (1 - m) / 2 }] : [{ z: m, w: 1 }];
  return { single, mixture, exact, gap: mixture - exact, bound, parts };
}

// least E[M^2] over laws on M in {-n, -n+2, …, n} with E[M] = n m: the lower convex envelope of M^2
export function leastSecondMoment(n, m) {
  const target = n * m;
  let k = Math.floor((target + n) / 2);
  k = Math.max(0, Math.min(n - 1, k));
  const M0 = -n + 2 * k, M1 = M0 + 2;
  const w = Math.max(0, Math.min(1, (target - M0) / 2));
  return (1 - w) * M0 * M0 + w * M1 * M1;
}

// the same minimum by the dual of the linear programme (independent check): max over a field λ of
// min_M [E(M) - λ (M - n m)/n]. The dual function is concave and piecewise linear, so its maximum is at
// one of the slopes between two values of M; all of them are tried.
export function pairExactDual(J, m, n) {
  const Ms = Array.from({ length: n + 1 }, (_, k) => -n + 2 * k);
  const E = (M) => (J * (M * M - n)) / (n * (n - 1));
  const lams = [0];
  for (const a of Ms) for (const b of Ms) if (a < b) lams.push((n * (E(b) - E(a))) / (b - a));
  let best = -Infinity;
  for (const lam of lams) {
    let mn = Infinity;
    for (const M of Ms) mn = Math.min(mn, E(M) - (lam * (M - n * m)) / n);
    best = Math.max(best, mn);
  }
  return best;
}

// ── Demo 4: two ladders with equal small marginals (mc-meanfield, Statement 2) ───────────────────────
// Sites are the m-bit words; the code is the truth tables of multilinear polynomials over GF(2) of
// degree <= t = (m - 1)/2 (Reed–Muller). A codeword is an n-bit integer, bit j = site j.
export function rmCode(m) {
  if (!(m >= 3 && m % 2 === 1 && m <= 5)) throw new RangeError("rmCode: m is 3 or 5");
  const n = 1 << m, t = (m - 1) / 2;
  const monos = [];
  for (let S = 0; S < n; S++) if (popcount(S) <= t) monos.push(S); // monomial prod_{i in S} x_i
  const rows = monos.map((S) => {
    let w = 0;
    for (let p = 0; p < n; p++) if ((p & S) === S) w |= 1 << p;
    return w >>> 0;
  });
  const code = [];
  const k = rows.length;
  for (let a = 0; a < 1 << k; a++) {
    let w = 0;
    for (let i = 0; i < k; i++) if (a >> i & 1) w ^= rows[i];
    code.push(w >>> 0);
  }
  return { m, n, t, rows, code };
}

export function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

export function minWeight(code) {
  let mw = Infinity;
  for (const w of code) if (w) mw = Math.min(mw, popcount(w));
  return mw;
}

// information positions: the first columns that are independent over GF(2) in the generator rows
export function infoPositions(rows, n) {
  const lead = new Map(); // highest set bit -> reduced column
  const pos = [];
  for (let p = 0; p < n && pos.length < rows.length; p++) {
    let col = 0;
    rows.forEach((r, i) => { if (r >> p & 1) col |= 1 << i; });
    while (col) {
      const h = 31 - Math.clz32(col);
      if (lead.has(h)) col ^= lead.get(h);
      else { lead.set(h, col); pos.push(p); break; }
    }
  }
  return pos;
}

// the two eight-rung ladders as real logical amplitude vectors over 256 words
export function eightRung() {
  const { n, rows, code } = rmCode(3);
  const N = 1 << n;
  const a = new Float64Array(N);
  for (const w of code) a[w] = 1 / Math.sqrt(code.length);
  const info = infoPositions(rows, n);
  const had = [...Array(n).keys()].filter((j) => !info.includes(j));
  let b = a;
  for (const j of had) b = hadamard(b, j);
  return { n, code, info, had, states: [a, b] };
}

export function hadamard(v, j) {
  const out = new Float64Array(v.length), r = Math.SQRT1_2, bit = 1 << j;
  for (let w = 0; w < v.length; w++) {
    if (w & bit) continue;
    const x = v[w], y = v[w | bit];
    out[w] = r * (x + y);
    out[w | bit] = r * (x - y);
  }
  return out;
}

// the logical state of the rungs in J (a list of site indices), as a 2^|J| × 2^|J| matrix
export function rungState(v, J) {
  const k = J.length, D = 1 << k, n = Math.log2(v.length);
  const rest = [...Array(n).keys()].filter((j) => !J.includes(j));
  const R = Array.from({ length: D }, () => new Float64Array(D));
  const word = (x, z) => {
    let w = 0;
    J.forEach((j, i) => { if (x >> i & 1) w |= 1 << j; });
    rest.forEach((j, i) => { if (z >> i & 1) w |= 1 << j; });
    return w;
  };
  for (let z = 0; z < 1 << rest.length; z++) {
    for (let x = 0; x < D; x++) {
      const vx = v[word(x, z)];
      if (!vx) continue;
      for (let y = 0; y < D; y++) R[x][y] += vx * v[word(y, z)];
    }
  }
  return R;
}

// Alice's entropy on the rungs J: the Shannon entropy of the word marginal (both legs read the word)
export function aliceEntropy(v, J) {
  const D = 1 << J.length, p = new Float64Array(D);
  for (let w = 0; w < v.length; w++) {
    if (!v[w]) continue;
    let x = 0;
    J.forEach((j, i) => { if (w >> j & 1) x |= 1 << i; });
    p[x] += v[w] * v[w];
  }
  return shannon(p);
}

// compare the two ladders on a window J
export function compareWindow(E, J) {
  const sorted = [...J].sort((a, b) => a - b);
  if (!sorted.length) return { k: 0, diff: 0, product: true, S: [0, 0], T: [0, 0] };
  const R0 = rungState(E.states[0], sorted), R1 = rungState(E.states[1], sorted);
  let diff = 0, offProd = 0;
  const D = 1 << sorted.length;
  for (let x = 0; x < D; x++) for (let y = 0; y < D; y++) {
    diff = Math.max(diff, Math.abs(R0[x][y] - R1[x][y]));
    offProd = Math.max(offProd, Math.abs(R0[x][y] - (x === y ? 1 / D : 0)));
  }
  const S = E.states.map((v) => aliceEntropy(v, sorted));
  const sites = E.states.map((v) => sorted.reduce((a, j) => a + aliceEntropy(v, [j]), 0));
  return { k: sorted.length, diff, product: offProd < 1e-12, S, T: [sites[0] - S[0], sites[1] - S[1]] };
}

// the words of the code seen on the rungs J (letters in the order of J), with how often each occurs among
// the code words, and whether every seen word has even parity (a parity check of the code lives on J)
export function windowWords(E, J) {
  const sorted = [...J].sort((a, b) => a - b);
  const count = new Map();
  for (const w of E.code) {
    const x = sorted.map((j) => (w >> j & 1 ? "1" : "0")).join("");
    count.set(x, (count.get(x) || 0) + 1);
  }
  const words = [...count.keys()].sort();
  const even = words.every((x) => [...x].filter((c) => c === "1").length % 2 === 0);
  return { words, counts: words.map((x) => count.get(x)), even };
}

// the first set of four rungs (in lexicographic order) on which the two ladders differ
export function tellingFour(E) {
  const n = E.n;
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
    if (compareWindow(E, [a, b, c, d]).diff > 1e-9) return [a, b, c, d];
  }
  return null;
}
