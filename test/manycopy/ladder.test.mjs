// ladder.test.mjs: demos 1 and 2 (manycopy/web/js/ladder.mjs) against the run of mc-ladder and exact values.
// Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. The dial at s = 0.6 reproduces runs/mc-ladder/examples.json (on-site, correlation, cost) at its five
//    angles to 1e-12, and 2 F(0.6) = 2 h2(1/10) (mc-ladder: "the exact values are 2 h2(1/10) …").
// 2. At every (s, t) on a grid the four atoms average to rho_s ⊗ rho_s (to 1e-14), and the on-site excess
//    pays for the correlation: free - 2 E_F >= T (Statement 9), so the mean cost never drops below 2 E_F.
// 3. The middle atoms entangle the rungs exactly when 0 < t and s < 1; the outer atoms never do.
// 4. Each atom's numbers come from its word probabilities: checked against an independent computation
//    of Alice's reduced state on the physical four-qubit vector (partial trace, eigenvalues).
// 5. The fair bit (Statement 10): reading the order costs 0; reading the swap sign costs 1/2 per block,
//    with on-site 1 and correlation 1/2 (the run's fair_bit record), and every sign atom has a sign.
// 6. Refusals: s outside [0, 1], t outside [0, pi/4], an unknown mode.
// 7. A column of zero weight is no atom: at s = 1, t = π/4 the third column vanishes, is marked empty and
//    enters no average; the one surviving ray costs 2 bits (on-site 2, correlation 0), and the mean is kept.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { dial, meanState, houseSquared, fairBit, chord } from "../../manycopy/web/js/ladder.mjs";
import { h2, Fhouse, symEig, shannon } from "../../manycopy/web/js/num.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const run = JSON.parse(readFileSync(join(root, "runs/mc-ladder/examples.json"), "utf8"));

test("the dial reproduces runs/mc-ladder/examples.json", () => {
  const s = run.house.s;
  for (const r of run.house.rows) {
    const D = dial(s, r.angle_over_pi * Math.PI);
    assert.ok(Math.abs(D.free - r.free) < 1e-12, `free at ${r.angle_over_pi}`);
    assert.ok(Math.abs(D.corr - r.correlation) < 1e-12, `correlation at ${r.angle_over_pi}`);
    assert.ok(Math.abs(D.cost - r.cost) < 1e-12, `cost at ${r.angle_over_pi}`);
  }
  assert.ok(Math.abs(dial(0.6, 0).product - 2 * h2(0.1)) < 1e-14);
  assert.ok(Math.abs(3 * Fhouse(0.6) - run.house.three_copies.cost) < 1e-12);
});

test("the dial keeps the mean and never beats the least price", () => {
  for (let i = 0; i <= 20; i++) for (let k = 0; k <= 20; k++) {
    const s = i / 20, t = (k / 20) * Math.PI / 4;
    const D = dial(s, t);
    const M = meanState(D.atoms), R = houseSquared(s);
    for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) assert.ok(Math.abs(M[a][b] - R[a][b]) < 1e-14);
    assert.ok(Math.abs(D.atoms.reduce((x, at) => x + at.p, 0) - 1) < 1e-14);
    assert.ok(D.free - D.product >= D.corr - 1e-12, `excess pays for T at s=${s}, t=${t}`);
    assert.ok(D.cost >= D.product - 1e-12);
  }
});

test("which atoms entangle the rungs", () => {
  for (const s of [0, 0.3, 0.6, 0.99, 1]) for (const t of [0, 0.1, Math.PI / 8, Math.PI / 4]) {
    const D = dial(s, t);
    assert.equal(D.atoms[0].entangled, false);
    assert.equal(D.atoms[3].entangled, false);
    const expect = t > 0 && s < 1;
    assert.equal(D.atoms[1].entangled, expect, `s=${s} t=${t}`);
  }
});

// Alice's state of the physical vector sum_w c_w |w>_A |w>_B: an independent partial trace
function aliceSpectrum(amp) {
  // physical basis: A1 A2 B1 B2; amplitude of |a1 a2 b1 b2> is c_{a1 a2} if (a1,a2) = (b1,b2)
  const psi = (a, b) => (a === b ? amp[a] : 0);
  const rho = Array.from({ length: 4 }, () => [0, 0, 0, 0]);
  for (let a = 0; a < 4; a++) for (let a2 = 0; a2 < 4; a2++) for (let b = 0; b < 4; b++) rho[a][a2] += psi(a, b) * psi(a2, b);
  return symEig(rho).values;
}
test("atom entropies agree with a physical partial trace", () => {
  for (const [s, t] of [[0.6, 0.3], [0.2, 0.7], [0.9, 0.05]]) {
    for (const at of dial(s, t).atoms) {
      const S = shannon(aliceSpectrum(at.amp).map((x) => Math.max(0, x)));
      assert.ok(Math.abs(S - at.cost) < 1e-12);
    }
  }
  const { u, v } = chord(0.6);
  assert.ok(Math.abs(u[0] * v[0] + u[1] * v[1] - 0.6) < 1e-15, "the chord vectors have overlap s");
});

test("the fair bit: order is free, the sign costs half a bit", () => {
  const O = fairBit("order"), S = fairBit("sign");
  assert.equal(O.cost, 0);
  assert.ok(Math.abs(S.cost - 0.5) < 1e-15 && Math.abs(S.free - 1) < 1e-15 && Math.abs(S.corr - 0.5) < 1e-15);
  assert.ok(Math.abs(S.cost - run.fair_bit.swap.cost) < 1e-12 && Math.abs(S.free - run.fair_bit.swap.free) < 1e-12);
  assert.ok(S.atoms.every((a) => a.sign !== 0));
  assert.deepEqual(O.atoms.map((a) => a.sign), [1, 0, 0, 1]);
  const D = dial(0, Math.PI / 4);
  assert.ok(Math.abs(D.cost - 0.5) < 1e-15, "the dial's end at s = 0 is the sign reading");
});

test("refusals", () => {
  assert.throws(() => dial(1.2, 0));
  assert.throws(() => dial(0.5, 1));
  assert.throws(() => fairBit("both"));
});

test("an empty column is no atom", () => {
  const D = dial(1, Math.PI / 4);
  assert.equal(D.atoms.filter((a) => a.empty).length, 1);
  assert.ok(D.atoms[2].empty && D.atoms[2].p === 0);
  for (const a of D.atoms.filter((x) => !x.empty)) {
    assert.ok(Math.abs(a.cost - 2) < 1e-12 && Math.abs(a.S1 + a.S2 - 2) < 1e-12 && Math.abs(a.T) < 1e-12);
  }
  assert.ok(Math.abs(D.cost - 2) < 1e-12 && Math.abs(D.free - 2) < 1e-12 && Math.abs(D.corr) < 1e-12);
  const M = meanState(D.atoms), H = houseSquared(1);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) assert.ok(Math.abs(M[i][j] - H[i][j]) < 1e-14);
  // away from that corner no column is empty
  for (const [s, t] of [[0.6, 0], [0.6, Math.PI / 4], [0.99, Math.PI / 4], [1, 0.7]]) assert.equal(dial(s, t).atoms.filter((a) => a.empty).length, 0);
});
