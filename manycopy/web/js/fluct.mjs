// fluct.mjs: demo 7, soft or stiff (mc-fluct Statements 4 and 5). No drawing code.
//
// The rank-two example of Statement 4: u = |00⟩, v = (|11⟩ + |22⟩ + |33⟩)/√3, ρ = (P_u + P_v)/2.
// A pure state of the span with weight s on v has Alice spectrum (1 − s, s/3, s/3, s/3); the one-site
// field is H = (log₂ 3) P_v. On two copies the ray √(1 − s) uu + √s vv has spectrum (1 − s, s/9 × 9)
// and field price 2 s log₂ 3. Its slack (cost minus field price) is negative near s = 0 exactly when
// p > p* = 2 ln 3/(2 ln 3 − 1): then mixing in a little of it makes two copies cheaper.
import { log2, LN2, renyi, bisect } from "./num.mjs";

export const LOG2_3 = log2(3);
export function pStar() { return (2 * Math.log(3)) / (2 * Math.log(3) - 1); }
// above this order the one-site field stops supporting (Statement 4, last step)
export function fieldEnd() { return Math.log(3) / (Math.log(3) - 1); }

function checkS(s) { if (!(s >= 0 && s <= 1)) throw new RangeError("weight s in [0, 1]"); }
export function oneSiteSlack(p, s) { checkS(s); return renyi([1 - s, s / 3, s / 3, s / 3], p) - s * LOG2_3; }
export function twoCopySpectrum(s) { checkS(s); return [1 - s, ...new Array(9).fill(s / 9)]; }
// at finite p ≠ 1 the power sum is T = (1 − s)^p + 9^{1−p} s^p, and log T is formed from T − 1 by log1p and
// expm1, so that the slack keeps its digits when s is tiny (at p* it is of order s^{p*}, far below s)
export function twoCopySlack(p, s) {
  checkS(s);
  if (Number.isFinite(p) && p > 0 && Math.abs(p - 1) >= 1e-7) {
    const a = Math.expm1(p * Math.log1p(-s)) + 9 * Math.pow(s / 9, p);
    return Math.log1p(a) / ((1 - p) * LN2) - 2 * s * LOG2_3;
  }
  return renyi(twoCopySpectrum(s), p) - 2 * s * LOG2_3;
}
// along the great circle at angle t from uu, s = sin² t
export function slackAtAngle(p, t) { return twoCopySlack(p, Math.sin(t) ** 2); }

// coefficient of t² in the slack at the product uu (1 < p < ∞); at p = 1 the cost opens as t² log₂(1/t²)
export function rankTwoCoefficient(p) {
  if (!(p > 1 && p < Infinity)) throw new RangeError("rankTwoCoefficient: 1 < p < ∞");
  return p / ((p - 1) * LN2) - 2 * LOG2_3;
}
// Statement 5: on two antisymmetric rungs the half-Hessian eigenvalues are p/((p − 1) ln 2) × {0, ½, 1};
// the least one off the orbit is p/(2 (p − 1) ln 2), positive at every finite p > 1
export function wedgeCoefficient(p) {
  if (!(p > 1 && p < Infinity)) throw new RangeError("wedgeCoefficient: 1 < p < ∞");
  return p / (2 * (p - 1) * LN2);
}
// and their complex multiplicities: m = C(d, 2), a = 2(d − 2): weight 0 (the orbit) 2a, ½ a², 1 the rest
export function wedgeModes(d) {
  if (!(Number.isInteger(d) && d >= 3)) throw new RangeError("wedgeModes: integer d >= 3");
  const m = (d * (d - 1)) / 2, a = 2 * (d - 2);
  return { 0: 2 * a, 0.5: a * a, 1: m * m - 1 - 2 * a - a * a };
}
// the saving per pair when the ray at angle t replaces part of the product preparation (Statement 4):
// mass 1/[4(1 − s)] moved onto √(1 − s) uu ± √s vv, cost change = that mass times the slack
// the weights of that move: s = sin²t; mass m = 1/[4(1 − s)] leaves the product preparation, all ¼ of uu and
// m·s of vv (possible while s ≤ ½), and goes half to each sign; the coherences of the two signs cancel, so the
// average stays ρ ⊗ ρ
export function pairWeights(t) {
  const s = Math.sin(t) ** 2;
  if (!(s <= 0.5 + 1e-15)) throw new RangeError("pairWeights: needs sin²t <= 1/2");
  const m = 1 / (4 * (1 - s));
  return { s, moved: m, fromUU: m * (1 - s), fromVV: m * s, perSign: m / 2 };
}
export function savingAtAngle(p, t) {
  const s = Math.sin(t) ** 2;
  return -twoCopySlack(p, s) / (4 * (1 - s));
}
// Statement 5, step 3: an explicit radius about the wedge orbit, valid for 1 <= p <= k (integer k >= 2):
// min(π/2, 3 m_k/(2k)³) with m_k = k 4^{1-k}/2. At k = 2 it is 3/256 rad, for the entropy itself.
export function wedgeRadius(k) {
  if (!(Number.isInteger(k) && k >= 2)) throw new RangeError("wedgeRadius: integer k >= 2");
  const m = (k * Math.pow(4, 1 - k)) / 2;
  return Math.min(Math.PI / 2, (3 * m) / Math.pow(2 * k, 3));
}

// the tilt below which the slack is negative (how far the soft range reaches from the product), searched on
// a logarithmic grid from lo; null if the slack is not negative at lo
export function softEdge(p, lo = 1e-6, hi = Math.PI / 4) {
  if (!(slackAtAngle(p, lo) < 0)) return null;
  let prev = lo;
  for (let k = 1; k <= 600; k++) {
    const t = lo * Math.pow(hi / lo, k / 600);
    if (slackAtAngle(p, t) >= 0) return bisect((x) => slackAtAngle(p, x), prev, t, 1e-13);
    prev = t;
  }
  return hi;
}
