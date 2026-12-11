// plane.mjs: demo 5, the one-rung test on the two-qutrit isotropic state of mc-ladder Statement 12.
// No drawing code.
//
// rho = f Φ + (1 - f)(I - Φ)/8 with f = 8/9, Φ the projector on (|00> + |11> + |22>)/sqrt 3. The plane is
// W = 3Φ + (log2 3 - 3) I. On a pure pair with squared Schmidt coefficients mu its expectation is at most
// (sum_i sqrt mu_i)^2 + log2 3 - 3 (equality when the Schmidt bases are aligned), so the plane stays under
// the cost exactly when gap(mu) = H(mu) - (sum sqrt mu_i)^2 - log2 3 + 3 >= 0 on the triangle of triples.
import { shannon, log2 } from "./num.mjs";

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
