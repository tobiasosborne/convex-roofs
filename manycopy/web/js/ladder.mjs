// ladder.mjs: the two-rung ladder on the house support (demos 1 and 2). No drawing code.
//
// The house state rho_s = (I + s X)/2 on the logical span {|0_L> = |00>, |1_L> = |11>} (rb-formation).
// A pure two-rung ladder on this support is sum_w c_w |w>_A |w>_B over logical words w in {00,01,10,11},
// so (mc-ladder, Statement 9) both legs cost H(W1 W2), the sites cost H(W1), H(W2), and
// T = H(W1) + H(W2) - H(W1 W2), where the word probabilities are c_w^2.
//
// The dial (mc-ladder, "Two rungs with a dial"): a = sqrt((1 + sqrt(1 - s^2))/2), c = s/(2a),
// u = (a, c), v = (c, a). The product preparation has the four atoms u⊗u, u⊗v, v⊗u, v⊗v, each with
// probability 1/4 (written as columns of squared norm 1/4). The dial at angle t in [0, pi/4] rotates
// the two middle columns: U_t = cos t U + sin t V', V_t = -sin t U + cos t V'. The sum of the column
// projectors, hence the mean, is unchanged; at t > 0 (and s < 1) the middle atoms entangle the rungs.
import { shannon, h2, Fhouse } from "./num.mjs";

export const WORDS = ["00", "01", "10", "11"];

export function chord(s) {
  if (!(s >= 0 && s <= 1)) throw new RangeError("chord: s must lie in [0, 1]");
  const a = Math.sqrt((1 + Math.sqrt(1 - s * s)) / 2);
  const c = s / (2 * a);
  return { u: [a, c], v: [c, a] };
}

function kron(x, y) { return [x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1]]; }

// the entropies of one pure two-rung ladder with (unnormalised) logical amplitudes amp over WORDS
export function rungStats(amp) {
  const q = amp.map((x) => x * x);
  const tot = q[0] + q[1] + q[2] + q[3];
  if (!(tot > 0)) throw new RangeError("rungStats: zero vector");
  const p1 = (q[0] + q[1]) / tot; // first rung reads 0
  const p2 = (q[0] + q[2]) / tot; // second rung reads 0
  const S1 = h2(p1), S2 = h2(p2), cost = shannon(q);
  return { S1, S2, cost, T: S1 + S2 - cost, entangled: Math.abs(amp[0] * amp[3] - amp[1] * amp[2]) / tot > 1e-12 };
}

// the four atoms of the dial at (s, t): probabilities, normalised amplitudes and their entropies
export function dial(s, t) {
  if (!(t >= -1e-15 && t <= Math.PI / 4 + 1e-15)) throw new RangeError("dial: t must lie in [0, pi/4]");
  const { u, v } = chord(s);
  const half = (x) => x.map((y) => y / 2);
  const U = half(kron(u, v)), Vp = half(kron(v, u));
  const ct = Math.cos(t), st = Math.sin(t);
  const cols = [
    half(kron(u, u)),
    U.map((x, i) => ct * x + st * Vp[i]),
    U.map((x, i) => -st * x + ct * Vp[i]),
    half(kron(v, v)),
  ];
  // a column of zero weight is no atom (at s = 1 and t = π/4 the third column vanishes); it is kept as an
  // empty slot so that the picture keeps four places, and it enters no average
  const atoms = cols.map((col) => {
    const p = col.reduce((a, x) => a + x * x, 0);
    if (p < 1e-12) return { p: 0, empty: true, amp: null, S1: 0, S2: 0, cost: 0, T: 0, entangled: false };
    const n = Math.sqrt(p);
    return { p, amp: col.map((x) => x / n), ...rungStats(col) };
  });
  const mean = (k) => atoms.reduce((a, at) => (at.empty ? a : a + at.p * at[k]), 0);
  const free = mean("S1") + mean("S2");
  return { s, t, atoms, free, corr: mean("T"), cost: mean("cost"), product: 2 * Fhouse(s) };
}

// the mean state of a list of atoms, as a 4x4 matrix on the logical words (to check it is rho_s ⊗ rho_s)
export function meanState(atoms) {
  const M = Array.from({ length: 4 }, () => [0, 0, 0, 0]);
  for (const a of atoms) if (!a.empty) for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) M[i][j] += a.p * a.amp[i] * a.amp[j];
  return M;
}
export function houseSquared(s) {
  const r = [[0.5, s / 2], [s / 2, 0.5]];
  const M = Array.from({ length: 4 }, () => [0, 0, 0, 0]);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) M[i][j] = r[i >> 1][j >> 1] * r[i & 1][j & 1];
  return M;
}

// Demo 2, the fair bit (s = 0): reading the order of the two letters, or the sign of a swap first.
// "order": atoms 00, 01, 10, 11; "sign": 00, 11, (01 + 10)/sqrt2, (01 - 10)/sqrt2 (mc-ladder Statement 10).
export function fairBit(mode) {
  if (mode !== "order" && mode !== "sign") throw new RangeError("fairBit: mode is 'order' or 'sign'");
  const r = Math.SQRT1_2;
  const list = mode === "order"
    ? [["00", [1, 0, 0, 0]], ["01", [0, 1, 0, 0]], ["10", [0, 0, 1, 0]], ["11", [0, 0, 0, 1]]]
    : [["00", [1, 0, 0, 0]], ["11", [0, 0, 0, 1]], ["01 + 10", [0, r, r, 0]], ["01 − 10", [0, r, -r, 0]]];
  const atoms = list.map(([label, amp]) => ({ label, p: 0.25, amp, sign: swapSign(amp), ...rungStats(amp) }));
  const mean = (k) => atoms.reduce((a, at) => a + at.p * at[k], 0);
  return { mode, atoms, free: mean("S1") + mean("S2"), corr: mean("T"), cost: mean("cost") };
}

// +1 or -1 if the two-rung vector is even or odd under swapping the rungs, 0 if neither
export function swapSign(amp) {
  const sw = [amp[0], amp[2], amp[1], amp[3]];
  const same = sw.every((x, i) => Math.abs(x - amp[i]) < 1e-12);
  const opp = sw.every((x, i) => Math.abs(x + amp[i]) < 1e-12);
  return same ? 1 : opp ? -1 : 0;
}
