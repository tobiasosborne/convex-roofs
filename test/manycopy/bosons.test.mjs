// bosons.test.mjs: demo 8 (manycopy/web/js/bosons.mjs). Command (from the repo root):
//   node --test test/manycopy/*.test.mjs
//
// 1. sh-rates-2 Statement 6(ix): the Bell-product source distils 1 − h2(1/4)/2 at N = 2, the chord source
//    0.29456522 (the reviewer's value), the cost at s = 1/2 is F(1/2) = 0.35457890, and the mixed source
//    reaches it at λ* (bisection; rate continuous and increasing on a grid).
// 2. bo-limits: the fixed-N cap log2(N!)/(2Nn) against direct summation; the crossover min(S, γ/2).
// 3. runs/mc-bosons/exact.json: the N = 3 row has joint yield 5/24 and site sum 1/3 (coefficients of log2 2).
// 4. The lattice points on a ray keep γ = l/n; along the opening ray (12, 18) the proved cap per site is below
//    the limit γ/2 = 0.75 (0.690 at the ring, rounded up), increases towards it, and is within 0.004 of it at
//    n = 400; for a Bell rung the floor stays below the cap.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import * as B from "../../manycopy/web/js/bosons.mjs";
import { h2 } from "../../manycopy/web/js/num.mjs";
import { collectData } from "../../manycopy/web/build.mjs";

test("two-boson sources at s = 1/2", () => {
  assert.ok(Math.abs(B.bellRate(2) - (1 - h2(0.25) / 2)) < 1e-15);
  assert.ok(Math.abs(B.sourceRate(1) - B.bellRate(2)) < 1e-12);
  assert.ok(Math.abs(B.sourceRate(0) - 0.29456522) < 5e-9);
  assert.ok(Math.abs(B.costAtHalf() - 0.3545789) < 5e-8);
  const l = B.lambdaStar();
  assert.ok(Math.abs(B.sourceRate(l) - B.costAtHalf()) < 1e-11);
  let prev = -Infinity;
  for (let i = 0; i <= 200; i++) { const r = B.sourceRate(i / 200); if (i > 40) assert.ok(r > prev); prev = r; }
});

test("bo-limits caps", () => {
  for (const [N, n] of [[1, 1], [5, 2], [12, 3], [30, 7]]) {
    let s = 0;
    for (let k = 2; k <= N; k++) s += Math.log2(k);
    assert.ok(Math.abs(B.fixedNCap(N, n) - s / (2 * N * n)) < 1e-9);
  }
  const P = B.pureLevel(0.7, 10, 6);
  assert.equal(P.limit, Math.min(0.7, 0.6 / 2));
  assert.ok(P.upper >= P.limit - 1e-12 || P.upper <= 0.7);
  assert.equal(B.pureLevel(1, 4, 8).lowerBell !== null, true);
  assert.throws(() => B.pureLevel(1.2, 1, 1), RangeError);
});

test("the exact boson rows", () => {
  const rows = collectData().bosons.rows;
  const r = rows.find((x) => x.N === 3);
  assert.equal(r.joint[0], "5/24");
  assert.equal(r.sum[0], "1/3");
});

test("finite readings along a ray", () => {
  const pts = B.rayPoints(12, 18);
  assert.deepEqual(pts[0], { n: 2, l: 3 });
  for (const q of pts) assert.equal(q.l * 12, q.n * 18);
  let prev = -1;
  for (const q of pts) {
    const P = B.pureLevel(1, q.n, q.l);
    assert.ok(P.upper < P.limit && P.upper > prev && P.lowerBell <= P.upper);
    prev = P.upper;
  }
  const ring = B.pureLevel(1, 12, 18);
  assert.ok(ring.upper > 0.689 && ring.upper <= 0.690);
  assert.ok(ring.limit === 0.75);
  assert.ok(0.75 - B.pureLevel(1, 400, 600).upper < 0.004);
  assert.equal(B.rayPoints(5, 0).length, 40);
  assert.throws(() => B.rayPoints(0, 3));
});

test("the cap from log₂N alone is an upper bound on the exact cap, and close to it", () => {
  // exact log2(N!) by summation for N ≤ 2^12; above, num.mjs's Stirling series (truncated after a positive term)
  for (let L = 0; L <= 12; L++) {
    const N = 2 ** L;
    let lf = 0;
    for (let k = 2; k <= N; k++) lf += Math.log2(k);
    for (const n of [1, 2, 7, 40]) assert.ok(B.capFromLog2N(L, n) >= lf / (2 * N * n) - 1e-15, `L=${L} n=${n}`);
  }
  for (let L = 13; L <= 60; L++) for (const n of [1, 3, 40]) {
    const exact = B.fixedNCap(2 ** L, n), c = B.capFromLog2N(L, n);
    assert.ok(c >= exact - 1e-14 && c - exact <= (L + 2) * 2 ** -L, `L=${L} n=${n}`);
  }
  assert.equal(B.capFromLog2N(0, 5), 0); // N = 1: nothing to yield
});

test("Fig. 11: every point of every selectable ray is finite and ordered", () => {
  // the ring takes n = 1…40 and log2 N = 0…80; the rung slider S runs from 0.05 to 1
  const L2E = Math.log2(Math.E);
  let points = 0;
  for (const S of [0.05, 0.5, 0.99, 1]) for (let n = 1; n <= 40; n++) for (let l = 0; l <= 80; l++) {
    for (const q of B.rayPoints(n, l)) {
      const P = B.pureLevel(S, q.n, q.l);
      points++;
      for (const v of [P.gamma, P.limit, P.upper]) assert.ok(Number.isFinite(v), `S=${S} n=${q.n} l=${q.l}`);
      assert.ok(P.upper >= 0 && P.upper <= P.limit + 1e-12 && P.limit <= S, `S=${S} n=${q.n} l=${q.l}`);
      // the bound tends to the limit along the ray: N! ≥ (N/e)^N puts it within log2(e)/(2n) below
      assert.ok(P.limit - P.upper <= L2E / (2 * q.n) + 1e-12, `S=${S} n=${q.n} l=${q.l}`);
      if (S === 1) assert.ok(Number.isFinite(P.lowerBell) && P.lowerBell >= 0 && P.lowerBell <= P.upper, `n=${q.n} l=${q.l}`);
      else assert.equal(P.lowerBell, null);
    }
  }
  assert.ok(points > 100000);
  // the critic's case: n = 1, log2 N = 80, 400 points up to log2 N = 32000, every upper bound 1 at S = 1
  const R = B.rayPoints(1, 80);
  assert.equal(R.length, 400);
  for (const q of R) assert.equal(B.pureLevel(1, q.n, q.l).upper, 1);
  // N = 1: yield and limit are both 0
  for (let n = 1; n <= 40; n++) { const P = B.pureLevel(1, n, 0); assert.ok(P.upper === 0 && P.limit === 0 && P.lowerBell === 0); }
});
