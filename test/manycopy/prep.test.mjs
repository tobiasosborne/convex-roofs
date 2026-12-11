// prep.test.mjs: the preparations of demo 9b (manycopy/web/js/chain.mjs, mc-infinite Statements 2–3) on the
// house chain at s = 0.6. Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. Each preparation averages to the target: chord and Bell atoms to ρ_s = (I + sX)/2 on a rung, the dial's
//    atoms to ρ_s ⊗ ρ_s on a pair of rungs (s = 0, 0.3, 0.6, 0.9).
// 2. The means per rung: chord F(s) (= E_C on the house support, the least), Bell 1, the dial at t = π/4 its §1
//    price over two; every mean is at least F(s).
// 3. A draw's window densities are its block entropies summed, the cut block's first rung counted alone.
// 4. Over 200 draws of 240 rungs the dial's average density is within 0.01 of its mean.
import { test } from "node:test";
import assert from "node:assert/strict";
import * as C from "../../manycopy/web/js/chain.mjs";
import { dial, meanState, houseSquared, chord } from "../../manycopy/web/js/ladder.mjs";
import { Fhouse } from "../../manycopy/web/js/num.mjs";

const T = Math.PI / 4;

test("every preparation averages to the target", () => {
  for (const s of [0, 0.3, 0.6, 0.9]) {
    const { u, v } = chord(s), r = Math.SQRT1_2;
    const vec = { u, v, "+": [r, r], "−": [r, -r] };
    for (const kind of ["chord", "bell"]) {
      const M = [[0, 0], [0, 0]];
      for (const a of C.prepAtoms(kind, s).atoms) for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) M[i][j] += a.w * vec[a.label][i] * vec[a.label][j];
      assert.ok(Math.abs(M[0][0] - 0.5) < 1e-14 && Math.abs(M[1][1] - 0.5) < 1e-14 && Math.abs(M[0][1] - s / 2) < 1e-14, `${kind} s=${s}`);
    }
    const D = dial(s, T), M = meanState(D.atoms), H = houseSquared(s);
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) assert.ok(Math.abs(M[i][j] - H[i][j]) < 1e-14);
    const w = C.prepAtoms("dial", s, T).atoms.reduce((a, x) => a + x.w, 0);
    assert.ok(Math.abs(w - 1) < 1e-14);
  }
});

test("the means per rung, and the least is the cost", () => {
  for (const s of [0.3, 0.6, 0.9]) {
    const F = Fhouse(s);
    assert.ok(Math.abs(C.prepMean("chord", s, T) - F) < 1e-15);
    assert.equal(C.prepMean("bell", s, T), 1);
    assert.ok(Math.abs(C.prepMean("dial", s, T) - dial(s, T).cost / 2) < 1e-14);
    for (const k of ["chord", "bell", "dial"]) assert.ok(C.prepMean(k, s, T) >= F - 1e-14);
  }
  assert.ok(Math.abs(Fhouse(0.6) - 0.4689955935892812) < 1e-15); // h2(1/10)
});

test("window densities of a draw", () => {
  for (const kind of ["chord", "bell", "dial"]) {
    const P = C.prepAtoms(kind, 0.6, T), blocks = C.drawBlocks(kind, 0.6, T, 51, 9), d = C.drawDensities(kind, 0.6, T, blocks, 51);
    assert.equal(d.length, 51);
    for (let m = 1; m <= 51; m++) {
      let e = 0;
      for (let k = 0; k * P.block < m; k++) {
        const a = P.atoms[blocks[k]];
        e += (k + 1) * P.block <= m ? a.cost : a.first;
      }
      assert.ok(Math.abs(d[m - 1] - e / m) < 1e-13, `${kind} m=${m}`);
    }
  }
  const dc = C.drawDensities("chord", 0.6, T, C.drawBlocks("chord", 0.6, T, 240, 2), 240);
  for (const x of dc) assert.ok(Math.abs(x - Fhouse(0.6)) < 1e-14);
});

test("draws approach the mean", () => {
  let tot = 0;
  for (let seed = 1; seed <= 200; seed++) tot += C.drawDensities("dial", 0.6, T, C.drawBlocks("dial", 0.6, T, 240, seed), 240)[239];
  assert.ok(Math.abs(tot / 200 - C.prepMean("dial", 0.6, T)) < 0.01);
});

test("each chord ray costs exactly F(s): its Schmidt weights are (1 ± √(1 − s²))/2", () => {
  for (const s of [0, 0.3, 0.6, 0.9, 1]) {
    const F = Fhouse(s), r = Math.sqrt(1 - s * s);
    for (const a of C.prepAtoms("chord", s).atoms) assert.ok(Math.abs(a.cost - F) < 1e-14, `s=${s} ${a.label}`);
    assert.ok(Math.abs(chord(s).u[0] ** 2 - (1 + r) / 2) < 1e-15);
  }
  assert.ok(Math.abs(chord(0.6).u[0] ** 2 - 0.9) < 1e-15); // the 0.9 and 0.1 of Fig. 13b
});

test("Fig. 13b prints the probabilities of each preparation", () => {
  const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-15, `${a} vs ${b}`);
  const d = C.prepAtoms("dial", 0.6, Math.PI / 4).atoms.map((a) => a.w);
  [0.25, 0.34, 0.16, 0.25].forEach((w, i) => near(d[i], w)); // ¼ ± s²/4 in the middle
  const b = C.prepAtoms("bell", 0.6).atoms.map((a) => a.w);
  near(b[0], 0.8); near(b[1], 0.2);
  for (const a of C.prepAtoms("chord", 0.6).atoms) near(a.w, 0.5);
});
