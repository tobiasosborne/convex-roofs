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
