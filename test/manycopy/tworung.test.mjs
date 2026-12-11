// tworung.test.mjs: the two-rung test of demo 5 (manycopy/web/js/plane.mjs, mc-ladder Statement 3a at n = 2,
// on the isotropic qutrit state of Statement 12). Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. At the base c ⊗ c (c the aligned pair of weights (2/3, 1/6, 1/6)) the entropy is 2 H(2/3, 1/6, 1/6), the
//    summed plane is twice the one-rung plane, and the slack is 0.
// 2. Alice's 9 × 9 state is checked against Bob's: for a pure two-rung vector their entropies agree.
// 3. The summed plane equals ⟨W ⊗ I + I ⊗ W⟩ computed from an explicit 81 × 81 matrix of W ⊗ I + I ⊗ W.
// 4. The directions are unit vectors orthogonal to the base; "one" keeps every ladder a product, and its slack
//    equals the one-rung slack (entropy minus planeOnMatrix) of the tilted first rung.
// 5. The slack is never negative on the drawn families: the three named directions and random seeds 1–20,
//    91 angles each (it may not be: b₂ = 0 is open here, and a negative value would be news).
import { test } from "node:test";
import assert from "node:assert/strict";
import * as P from "../../manycopy/web/js/plane.mjs";
import { vnEntropy, shannon, symEig, log2 } from "../../manycopy/web/js/num.mjs";

const at = (a1, b1, a2, b2) => ((a1 * 3 + b1) * 3 + a2) * 3 + b2;
const dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);

function bobTwoRung(Psi) {
  const R = Array.from({ length: 9 }, () => new Array(9).fill(0));
  for (let b1 = 0; b1 < 3; b1++) for (let b2 = 0; b2 < 3; b2++) for (let c1 = 0; c1 < 3; c1++) for (let c2 = 0; c2 < 3; c2++) {
    let s = 0;
    for (let a1 = 0; a1 < 3; a1++) for (let a2 = 0; a2 < 3; a2++) s += Psi[at(a1, b1, a2, b2)] * Psi[at(a1, c1, a2, c2)];
    R[b1 * 3 + b2][c1 * 3 + c2] = s;
  }
  return R;
}

test("the base touches the summed plane", () => {
  const S = P.twoRungStats(P.BASE);
  const h = shannon([2 / 3, 1 / 6, 1 / 6]);
  assert.ok(Math.abs(S.cost - 2 * h) < 1e-12);
  const M = [[Math.sqrt(2 / 3), 0, 0], [0, Math.sqrt(1 / 6), 0], [0, 0, Math.sqrt(1 / 6)]];
  assert.ok(Math.abs(S.plane - 2 * P.planeOnMatrix(M)) < 1e-12);
  assert.ok(Math.abs(S.slack) < 1e-12);
  assert.ok(Math.abs(P.planeOnMatrix(M) - h) < 1e-12); // c is a contact of the one-rung plane
});

test("Alice's and Bob's entropies agree on pure two-rung vectors", () => {
  for (const kind of ["one", "entangle", "random"]) for (const th of [0.2, 0.7, 1.3]) {
    const x = P.unit(P.tilted(P.direction(kind, 3), th));
    assert.ok(Math.abs(vnEntropy(P.aliceTwoRung(x)) - vnEntropy(bobTwoRung(x))) < 1e-10, `${kind} ${th}`);
  }
});

test("the summed plane against an explicit 81 × 81 matrix", () => {
  // Φ on one rung as a 9 × 9 matrix on (a, b), then W ⊗ I + I ⊗ W on (a1 b1)(a2 b2)
  const phi = Array.from({ length: 9 }, (_, i) => Array.from({ length: 9 }, (_, j) => (i % 4 === 0 && j % 4 === 0 ? 1 / 3 : 0)));
  const shift = log2(3) - 3;
  const W = phi.map((r, i) => r.map((x, j) => 3 * x + (i === j ? shift : 0)));
  for (const kind of ["one", "entangle", "random"]) {
    const x = P.unit(P.tilted(P.direction(kind, 5), 0.9));
    let v = 0;
    for (let i = 0; i < 81; i++) for (let j = 0; j < 81; j++) {
      const r1 = Math.floor(i / 9), r2 = i % 9, c1 = Math.floor(j / 9), c2 = j % 9;
      const m = (r2 === c2 ? W[r1][c1] : 0) + (r1 === c1 ? W[r2][c2] : 0);
      if (m) v += x[i] * m * x[j];
    }
    assert.ok(Math.abs(v - P.summedPlane(x)) < 1e-12, kind);
  }
});

test("directions, and the one-rung family is the one-rung slack", () => {
  for (const kind of ["one", "entangle", "random"]) {
    const y = P.direction(kind, 7);
    assert.ok(Math.abs(dot(y, y) - 1) < 1e-12);
    assert.ok(Math.abs(dot(y, P.BASE)) < 1e-12);
  }
  const y = P.direction("one");
  for (let k = 1; k <= 20; k++) {
    const th = (k / 20) * Math.PI / 2;
    const M = [0, 1, 2].map((a) => [0, 1, 2].map((b) => Math.cos(th) * P.RUNG_C[a * 3 + b] + Math.sin(th) * P.RUNG_U[a * 3 + b]));
    const MMt = M.map((r) => M.map((q) => dot(r, q)));
    const one = shannon(symEig(MMt).values.map((x) => Math.max(0, x))) - P.planeOnMatrix(M);
    assert.ok(Math.abs(P.twoRungStats(P.tilted(y, th)).slack - one) < 1e-10, `θ = ${th}`);
  }
});

test("the slack is not negative on the drawn families", () => {
  const curves = [P.tiltCurve(P.direction("one")), P.tiltCurve(P.direction("entangle"))];
  for (let seed = 1; seed <= 20; seed++) curves.push(P.tiltCurve(P.direction("random", seed)));
  for (const c of curves) {
    assert.equal(c.length, 91);
    assert.ok(Math.abs(c[0].slack) < 1e-12);
    for (const r of c) assert.ok(r.slack > -1e-12, `slack ${r.slack} at ${r.theta}`);
  }
});
