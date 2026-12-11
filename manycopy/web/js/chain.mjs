// chain.mjs: demo 9, windows on an infinite ladder (mc-infinite, "A boundary can cost a full bit per
// site" and the shell pairing). No drawing code.
//
// Sites j in Z; radius r(j) = j for j >= 1 and 1 - j for j <= 0. Bob's qubits are all |0>; Alice's are
// paired, each pair in an independent uniformly random Bell vector, so every draw is pure, the mean is
// the product of (I/2) ⊗ |0><0| on every rung, and the cost is zero. Alice's entropy on a window is the
// number of pairs with exactly one end inside it (one bit each).
//   reflected: site j with site 1 - j (the same radius on the two sides);
//   shells:    on each side separately, for s = 3^k, radius s + i with radius 2s + i, 0 <= i < s.
// Windows: centred [1 - m, m] (length 2m) or one-sided [1, m] (length m).
import { h2, rng } from "./num.mjs";
import { dial, chord } from "./ladder.mjs";

export function partnerRadius(kind, r) {
  if (!(Number.isInteger(r) && r >= 1)) throw new RangeError("partnerRadius: r is a positive integer");
  if (kind === "reflect") return { side: "other", r };
  if (kind !== "shell") throw new RangeError("partnerRadius: kind is 'reflect' or 'shell'");
  let s = 1;
  while (3 * s - 1 < r) s *= 3;
  return { side: "same", r: r < 2 * s ? r + s : r - s };
}

// list the pairs among sites of radius <= R, as [j, k] with j < k (site indices in Z)
export function pairs(kind, R) {
  const site = (side, r) => (side > 0 ? r : 1 - r);
  const out = [];
  for (let r = 1; r <= R; r++) {
    for (const side of [1, -1]) {
      const p = partnerRadius(kind, r);
      const j = site(side, r);
      const k = p.side === "other" ? site(-side, p.r) : site(side, p.r);
      if (j < k) out.push([j, k]);
    }
  }
  return out;
}

// Alice's entropy on a window, by counting cut pairs directly
export function windowEntropy(kind, windowKind, m) {
  if (!(Number.isInteger(m) && m >= 1)) throw new RangeError("windowEntropy: m is a positive integer");
  const [lo, hi] = windowKind === "centred" ? [1 - m, m] : windowKind === "one-sided" ? [1, m] : (() => { throw new RangeError("windowKind"); })();
  const R = 3 * m + 3; // every partner of a site of radius <= m has radius < 3m + 3
  let cuts = 0;
  for (const [j, k] of pairs(kind, R)) {
    const a = j >= lo && j <= hi, b = k >= lo && k <= hi;
    if (a !== b) cuts++;
  }
  return { cuts, length: hi - lo + 1, density: cuts / (hi - lo + 1) };
}

// the closed form of mc-infinite for the shells: cuts per side min(m - s + 1, 3s - 1 - m) for s <= m < 3s
export function shellCutsPerSide(m) {
  let s = 1;
  while (3 * s - 1 < m) s *= 3;
  return Math.min(m - s + 1, 3 * s - 1 - m);
}

// ── Preparations of one target (mc-infinite, Statements 2–3) ─────────────────────────────────────────
// The target is the house state ρ_s = (I + sX)/2 on every rung of an infinite ladder (s = 0.6 on the page),
// whose cost is E_C = F(s). Three preparations, each drawing blocks independently:
//   chord:  each rung the chord ray u or v, weight ½ each; Alice's entropy F(s) per rung;
//   bell:   each rung Φ⁺ = (|00⟩ + |11⟩)/√2 with weight (1 + s)/2 or Φ⁻ with weight (1 − s)/2; one bit each;
//   dial:   rungs (2k − 1, 2k) together, one of the atoms of the §1 dial at angle t (they entangle the pair).
// Each atom lists its weight, Alice's entropy on the whole block (cost) and on the block's first rung (first).
export function prepAtoms(kind, s, t = Math.PI / 4) {
  if (!(s >= 0 && s <= 1)) throw new RangeError("prepAtoms: s in [0, 1]");
  if (kind === "chord") {
    // the Schmidt weights of a chord ray are the squares of its two amplitudes
    const { u, v } = chord(s), cu = h2(u[0] * u[0]), cv = h2(v[0] * v[0]);
    return { block: 1, atoms: [{ w: 0.5, label: "u", cost: cu, first: cu }, { w: 0.5, label: "v", cost: cv, first: cv }] };
  }
  if (kind === "bell") return { block: 1, atoms: [{ w: (1 + s) / 2, label: "+", cost: 1, first: 1 }, { w: (1 - s) / 2, label: "−", cost: 1, first: 1 }] };
  if (kind === "dial") {
    const D = dial(s, t);
    return { block: 2, atoms: D.atoms.map((a, i) => ({ w: a.p, label: String(i + 1), cost: a.cost, first: a.S1, entangled: a.entangled })).filter((a) => a.w > 0) };
  }
  throw new RangeError("prepAtoms: kind is chord, bell or dial");
}
// the mean entropy per rung of a preparation: its limit for almost every draw (independent blocks)
export function prepMean(kind, s, t) {
  const P = prepAtoms(kind, s, t);
  return P.atoms.reduce((a, x) => a + x.w * x.cost, 0) / P.block;
}
// one draw: the atom index of each block covering rungs 1..L, from a seeded generator
export function drawBlocks(kind, s, t, L, seed) {
  const P = prepAtoms(kind, s, t), R = rng(seed), out = [];
  for (let k = 0; k * P.block < L; k++) {
    let u = R(), i = 0;
    while (i < P.atoms.length - 1 && u >= P.atoms[i].w) { u -= P.atoms[i].w; i++; }
    out.push(i);
  }
  return out;
}
// Alice's entropy per rung on the windows [1, m], m = 1..L, for one draw: whole blocks add their cost, a
// block cut by the window's right end adds the entropy of its first rung
export function drawDensities(kind, s, t, blocks, L) {
  const P = prepAtoms(kind, s, t), out = [];
  let whole = 0;
  for (let m = 1; m <= L; m++) {
    const k = Math.floor((m - 1) / P.block), inBlock = m - k * P.block;
    const a = P.atoms[blocks[k]];
    if (inBlock === P.block) { whole += a.cost; out.push(whole / m); }
    else out.push((whole + a.first) / m);
  }
  return out;
}
