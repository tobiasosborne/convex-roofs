// plane.mjs: demo 5, the one-rung test on the two-qutrit isotropic state of mc-ladder Statement 12.
// No drawing code.
//
// rho = f Φ + (1 - f)(I - Φ)/8 with f = 8/9, Φ the projector on (|00> + |11> + |22>)/sqrt 3. The plane is
// W = 3Φ + (log2 3 - 3) I. On a pure pair with squared Schmidt coefficients mu its expectation is at most
// (sum_i sqrt mu_i)^2 + log2 3 - 3 (equality when the Schmidt bases are aligned), so the plane stays under
// the cost exactly when gap(mu) = H(mu) - (sum sqrt mu_i)^2 - log2 3 + 3 >= 0 on the triangle of triples.
import { shannon, log2, vnEntropy, rng } from "./num.mjs";

export const F_ISO = 8 / 9;
export const PLANE_SHIFT = log2(3) - 3;

export function planeBound(mu) {
  const s = Math.sqrt(Math.max(0, mu[0])) + Math.sqrt(Math.max(0, mu[1])) + Math.sqrt(Math.max(0, mu[2]));
  return s * s + PLANE_SHIFT;
}
export function gap(mu) { return shannon(mu) - planeBound(mu); }

// the contact points: the centre and the three permutations of (2/3, 1/6, 1/6)
export const CONTACTS = [[1 / 3, 1 / 3, 1 / 3], [2 / 3, 1 / 6, 1 / 6], [1 / 6, 2 / 3, 1 / 6], [1 / 6, 1 / 6, 2 / 3]];

// the plane's average at rho: Tr(W rho) = 3 f + log2 3 - 3, the one-copy price log2 3 - 1/3
export function planePrice(f = F_ISO) { return 3 * f + PLANE_SHIFT; }

// <W> on a pure pair with coefficient matrix M (3x3, real here): |Tr M|^2 + log2 3 - 3, with M of unit norm
export function planeOnMatrix(M) {
  const tr = M[0][0] + M[1][1] + M[2][2];
  return tr * tr + PLANE_SHIFT;
}

// the curve of the proof (mc-ladder, Statement 12, step "Find the minimum"): mu = (t^2, 1, 1)/(t^2 + 2)
export function onCurve(t) { const z = t * t + 2; return [t * t / z, 1 / z, 1 / z]; }
export function gapOnCurve(t) { return gap(onCurve(t)); }

// clamp a triple to the triangle (renormalised, non-negative)
export function toSimplex(mu) {
  const c = mu.map((x) => Math.max(0, x));
  const s = c[0] + c[1] + c[2];
  return s > 0 ? c.map((x) => x / s) : [1 / 3, 1 / 3, 1 / 3];
}

// ── Two rungs (mc-ladder, Statement 3a at n = 2) ─────────────────────────────────────────────────────
// A two-rung vector is a real array of 81 amplitudes Ψ[a1, b1, a2, b2] (Alice's site of rung j is a_j),
// stored at ((a1·3 + b1)·3 + a2)·3 + b2. Its cost is the entropy of Alice's two sites (a 9 × 9 matrix);
// the summed plane is ⟨W⊗I + I⊗W⟩ = 3⟨Φ⊗I⟩ + 3⟨I⊗Φ⟩ + 2(log₂3 − 3), with
// ⟨Φ⊗I⟩ = Σ_{a2,b2} |Σ_i Ψ[i, i, a2, b2]|²/3. The slack is cost minus summed plane; b₂ = 0 exactly when it
// is never negative.

const at = (a1, b1, a2, b2) => ((a1 * 3 + b1) * 3 + a2) * 3 + b2;
const R2 = Math.SQRT1_2;
// one rung as a 3 × 3 coefficient matrix M[a][b], flattened
export const RUNG_C = [Math.sqrt(2 / 3), 0, 0, 0, Math.sqrt(1 / 6), 0, 0, 0, Math.sqrt(1 / 6)];
export const RUNG_U = [0, R2, 0, R2, 0, 0, 0, 0, 0]; // (|01⟩ + |10⟩)/√2, orthogonal to RUNG_C
export const RUNG_V = [0, 0, 0, 0, 0, R2, 0, R2, 0]; // (|12⟩ + |21⟩)/√2, orthogonal to both

export function rungProduct(x, y) {
  const z = new Array(81);
  for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) z[at(Math.floor(i / 3), i % 3, Math.floor(j / 3), j % 3)] = x[i] * y[j];
  return z;
}
const dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);
export function unit(v) { const n = Math.sqrt(dot(v, v)); if (!(n > 0)) throw new RangeError("unit: zero vector"); return v.map((x) => x / n); }

export function aliceTwoRung(P) {
  const R = Array.from({ length: 9 }, () => new Array(9).fill(0));
  for (let a1 = 0; a1 < 3; a1++) for (let a2 = 0; a2 < 3; a2++) for (let c1 = 0; c1 < 3; c1++) for (let c2 = 0; c2 < 3; c2++) {
    let s = 0;
    for (let b1 = 0; b1 < 3; b1++) for (let b2 = 0; b2 < 3; b2++) s += P[at(a1, b1, a2, b2)] * P[at(c1, b1, c2, b2)];
    R[a1 * 3 + a2][c1 * 3 + c2] = s;
  }
  return R;
}
export function summedPlane(P) {
  let p1 = 0, p2 = 0;
  for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) {
    let s1 = 0, s2 = 0;
    for (let i = 0; i < 3; i++) { s1 += P[at(i, i, a, b)]; s2 += P[at(a, b, i, i)]; }
    p1 += s1 * s1 / 3; p2 += s2 * s2 / 3;
  }
  return 3 * p1 + 3 * p2 + 2 * PLANE_SHIFT;
}
export function twoRungStats(P) {
  const u = unit(P);
  const cost = vnEntropy(aliceTwoRung(u)), plane = summedPlane(u);
  return { cost, plane, slack: cost - plane };
}

// the base of the test and its directions, each a unit vector orthogonal to the base
export const BASE = rungProduct(RUNG_C, RUNG_C);
export function direction(kind, seed = 1) {
  let y;
  if (kind === "one") y = rungProduct(RUNG_U, RUNG_C); // tilt the first rung only: a product throughout
  else if (kind === "entangle") { const a = rungProduct(RUNG_U, RUNG_V), b = rungProduct(RUNG_V, RUNG_U); y = a.map((x, i) => x + b[i]); }
  else if (kind === "random") {
    const R = rng(seed);
    y = Array.from({ length: 81 }, () => Math.sqrt(-2 * Math.log(R() || 1e-300)) * Math.cos(2 * Math.PI * R()));
  } else throw new RangeError("direction: one, entangle or random");
  const k = dot(y, BASE);
  return unit(y.map((x, i) => x - k * BASE[i]));
}
// x(θ) = cos θ · base + sin θ · y
export function tilted(y, theta) { return BASE.map((x, i) => Math.cos(theta) * x + Math.sin(theta) * y[i]); }
export function tiltCurve(y, K = 90) {
  return Array.from({ length: K + 1 }, (_, i) => { const th = (i / K) * Math.PI / 2; return { theta: th, ...twoRungStats(tilted(y, th)) }; });
}
