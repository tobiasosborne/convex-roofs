// plane.test.mjs: demo 5 (manycopy/web/js/plane.mjs), the one-rung test on the two-qutrit isotropic
// state of mc-ladder Statement 12. Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. The gap H(mu) - (sum sqrt mu)^2 - log2 3 + 3 is >= -1e-14 on a grid of 180,000 triples, and its zeros
//    (gap < 1e-9) on that grid are only the centre and the permutations of (2/3, 1/6, 1/6).
// 2. On 2000 random real 3x3 coefficient matrices, <W> = |Tr M|^2 + log2 3 - 3 is at most the plane bound of
//    the matrix's own Schmidt triple, hence at most its entropy (Schmidt triple by an eigen-solver).
// 3. The plane's average at rho is log2 3 - 1/3, the run's one-copy price (runs/mc-ladder/frames.json),
//    and twice it is the run's mean-field price.
// 4. On the curve (t^2, 1, 1)/(t^2 + 2) the gap vanishes at t = 1 and t = 2 and is positive at t = sqrt 2.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { gap, planeBound, planeOnMatrix, planePrice, CONTACTS, gapOnCurve } from "../../manycopy/web/js/plane.mjs";
import { symEig, shannon } from "../../manycopy/web/js/num.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const frames = JSON.parse(readFileSync(join(root, "runs/mc-ladder/frames.json"), "utf8"));

test("the gap is never negative, and zero only at the four contacts", () => {
  const K = 600;
  for (let i = 0; i <= K; i++) for (let j = 0; i + j <= K; j++) {
    const mu = [i / K, j / K, (K - i - j) / K];
    const g = gap(mu);
    assert.ok(g >= -1e-14, `gap at ${mu}`);
    if (g < 1e-9) assert.ok(CONTACTS.some((c) => c.every((x, k) => Math.abs(x - mu[k]) < 1e-12)), `unexpected zero at ${mu}`);
  }
  for (const c of CONTACTS) assert.ok(Math.abs(gap(c)) < 1e-14);
});

test("the plane on random pure pairs", () => {
  let seed = 12345;
  const rnd = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648 - 0.5; };
  for (let k = 0; k < 2000; k++) {
    let M = Array.from({ length: 3 }, () => [rnd(), rnd(), rnd()]);
    const nrm = Math.sqrt(M.flat().reduce((a, x) => a + x * x, 0));
    M = M.map((r) => r.map((x) => x / nrm));
    const MMt = [0, 1, 2].map((i) => [0, 1, 2].map((j) => M[i].reduce((a, x, l) => a + x * M[j][l], 0)));
    const mu = symEig(MMt).values.map((x) => Math.max(0, x));
    assert.ok(planeOnMatrix(M) <= planeBound(mu) + 1e-12);
    assert.ok(planeOnMatrix(M) <= shannon(mu) + 1e-12);
  }
});

test("the plane's price is the run's one-copy price", () => {
  assert.ok(Math.abs(planePrice() - (Math.log2(3) - 1 / 3)) < 1e-15);
  assert.ok(Math.abs(planePrice() - frames.qutrit.one_copy) < 1e-12);
  assert.ok(Math.abs(2 * planePrice() - frames.qutrit.mean_field) < 1e-12);
});

test("the curve of the proof", () => {
  assert.ok(Math.abs(gapOnCurve(1)) < 1e-14 && Math.abs(gapOnCurve(2)) < 1e-14);
  assert.ok(gapOnCurve(Math.SQRT2) > 1e-4);
  for (let k = 1; k < 400; k++) assert.ok(gapOnCurve(k / 50) >= -1e-14);
});
