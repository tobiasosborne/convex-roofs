// meanfield.test.mjs: demos 3 and 4 (manycopy/web/js/meanfield.mjs) against runs/mc-meanfield/checks.json
// and independent computations. Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. Demo 3 at m = 0, J = +1 reproduces the run's ground energy densities (-1/(n-1) even, -1/n odd) and
//    its sharp bound at all eight sizes; the gap never exceeds the bound for n = 2..1024 on a grid of m.
// 2. The envelope formula equals the exact dual of the linear programme (n <= 14, 41 values of m, both signs),
//    and a brute force over all 2^n strings with their exact mean for n <= 10 (every law with mean nm is a
//    mixture of two magnetisations, so the dual check is complete; the brute force checks the energy formula).
// 3. The ferromagnet: a single power pays J m^2, the mixture -1, exact at every n (the brief's false lead).
// 4. Demo 4: the code has the run's size, minimum weight and entropies (m = 3: 16 words, weight 4, 4 bits
//    against 8, T = 4 against 0; m = 5: 65536 words, weight 8); every window of at most three rungs is the
//    same product in both ladders; some four rungs tell them apart.
// 6. The best mixture's components: for J = −1 "all up" and "all down" with weights (1 ± m)/2, whose mean
//    Z-value is m; for J = +1 the single power. At m = ±1 the gap is zero to rounding (the plot's zero row).
// 7. The words of the code on a window: on the telling four only the 8 words of even parity, each twice; on
//    every window of three rungs all 8 words, each twice (uniform letters).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { pairPrices, pairExactDual, rmCode, minWeight, eightRung, compareWindow, tellingFour, popcount, windowWords } from "../../manycopy/web/js/meanfield.mjs";
import * as MF from "../../manycopy/web/js/meanfield.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const run = JSON.parse(readFileSync(join(root, "runs/mc-meanfield/checks.json"), "utf8"));
const frac = (s) => { const [a, b] = String(s).split("/").map(Number); return b ? a / b : a; };

test("pair interaction: the run's energies and bounds", () => {
  for (const r of run.pair_ZZ) {
    const P = pairPrices(1, 0, r.sites);
    assert.ok(Math.abs(P.exact - frac(r.ground_energy_density)) < 1e-15, `n = ${r.sites}`);
    assert.ok(Math.abs(P.mixture - frac(r.product_minimum)) < 1e-15);
    assert.ok(Math.abs(P.bound - Number(r.sharp_full_trace_norm_bound)) < 1e-12);
  }
  for (const J of [1, -1]) for (let n = 2; n <= 1024; n++) for (let i = -10; i <= 10; i++) {
    const P = pairPrices(J, i / 10, n);
    assert.ok(P.gap >= -1e-14 && P.gap <= P.bound + 1e-14, `J=${J} n=${n} m=${i / 10}`);
  }
});

test("pair interaction: envelope = exact dual = brute force", () => {
  for (const J of [1, -1]) for (let n = 2; n <= 14; n++) for (let i = -20; i <= 20; i++) {
    const m = i / 20;
    assert.ok(Math.abs(pairPrices(J, m, n).exact - pairExactDual(J, m, n)) < 1e-12);
  }
  // brute force: every string's energy from the pair sum, every pair of strings mixed to mean m exactly
  for (const J of [1, -1]) for (let n = 2; n <= 10; n++) {
    const E = [], Z = [];
    for (let w = 0; w < 1 << n; w++) {
      const z = Array.from({ length: n }, (_, i) => (w >> i & 1 ? -1 : 1));
      let e = 0;
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) e += J * z[i] * z[j];
      E.push(e / ((n * (n - 1)) / 2)); Z.push(z.reduce((a, b) => a + b, 0) / n);
    }
    for (const m of [-0.7, 0, 0.3, 0.55]) {
      let best = Infinity;
      for (let a = 0; a < E.length; a++) for (let b = 0; b < E.length; b++) {
        if (Z[a] > m || Z[b] < m) continue;
        const w = Z[b] === Z[a] ? 0 : (m - Z[a]) / (Z[b] - Z[a]);
        if (Z[a] === Z[b] && Z[a] !== m) continue;
        best = Math.min(best, (1 - w) * E[a] + w * E[b]);
      }
      assert.ok(Math.abs(best - pairPrices(J, m, n).exact) < 1e-12, `J=${J} n=${n} m=${m}`);
    }
  }
});

test("the ferromagnet needs a mixture of powers", () => {
  for (const n of [2, 7, 64, 1000]) {
    const P = pairPrices(-1, 0, n);
    assert.equal(P.single, 0);
    assert.equal(P.mixture, -1);
    assert.ok(Math.abs(P.exact + 1) < 1e-15);
  }
  assert.throws(() => pairPrices(2, 0, 4));
  assert.throws(() => pairPrices(1, 0, 1));
});

test("the eight-rung ladders", () => {
  const rec = run.binary_ladders.find((r) => r.sites === 8);
  const E = eightRung();
  assert.equal(E.code.length, rec.code_size);
  assert.equal(minWeight(E.code), rec.minimum_nonzero_weight);
  const all = compareWindow(E, [0, 1, 2, 3, 4, 5, 6, 7]);
  assert.ok(Math.abs(all.S[0] - rec.alice_entropy_bits) < 1e-12);
  assert.ok(Math.abs(all.S[1] - rec.flat_alice_entropy_bits) < 1e-12);
  assert.ok(Math.abs(all.T[0] - rec.total_correlation_bits) < 1e-12 && Math.abs(all.T[1]) < 1e-12);
  // self-dual: every two codewords meet in an even number of ones
  for (const a of E.code) for (const b of E.code) assert.equal(popcount(a & b) % 2, 0);
  let k3 = 0;
  for (let a = 0; a < 8; a++) for (let b = a + 1; b < 8; b++) for (let c = b + 1; c < 8; c++) {
    const C = compareWindow(E, [a, b, c]);
    assert.ok(C.diff < 1e-15 && C.product, `window ${a}${b}${c}`);
    k3++;
  }
  assert.equal(k3, 56);
  assert.equal(rec.largest_guaranteed_product_marginal, 3);
  const four = tellingFour(E);
  assert.ok(four && compareWindow(E, four).diff > 0.01);
  const rec32 = run.binary_ladders.find((r) => r.sites === 32);
  const C5 = rmCode(5);
  assert.equal(C5.code.length, rec32.code_size);
  assert.equal(minWeight(C5.code), rec32.minimum_nonzero_weight);
  assert.equal(Math.log2(C5.code.length), rec32.alice_entropy_bits);
});

test("the mixture's components and the zero gap", () => {
  for (const m of [-1, -0.37, 0, 0.5, 1]) {
    const P = pairPrices(-1, m, 9);
    assert.equal(P.parts.length, 2);
    assert.ok(Math.abs(P.parts[0].w - (1 + m) / 2) < 1e-15 && Math.abs(P.parts[1].w - (1 - m) / 2) < 1e-15);
    assert.ok(Math.abs(P.parts.reduce((a, x) => a + x.w * x.z, 0) - m) < 1e-15);
    assert.deepEqual(pairPrices(1, m, 9).parts, [{ z: m, w: 1 }]);
  }
  for (const m of [-1, 1]) for (let n = 2; n <= 1024; n = n < 32 ? n + 1 : Math.ceil(n * 1.12)) {
    const g = pairPrices(1, m, n).gap;
    assert.ok(Number.isFinite(g) && Math.abs(g) <= 1e-12, `n=${n} m=${m}`);
  }
});

test("the code's words on a window", () => {
  const E = eightRung(), four = tellingFour(E), W = windowWords(E, four);
  assert.equal(W.words.length, 8);
  assert.ok(W.even && W.counts.every((c) => c === 2));
  for (let a = 0; a < 8; a++) for (let b = a + 1; b < 8; b++) for (let c = b + 1; c < 8; c++) {
    const T = windowWords(E, [a, b, c]);
    assert.equal(T.words.length, 8);
    assert.ok(T.counts.every((x) => x === 2));
  }
});

test("Fig. 4: the log scale holds every positive gap, and the zero row holds only analytic zeros", () => {
  const { GAP_FLOOR, GAP_ZERO } = MF;
  // every size the slider gives (n = round(2·512^u)) and every m on the 0.01 grid
  const ns = new Set();
  for (let i = 0; i <= 2000; i++) ns.add(Math.round(2 * Math.pow(512, i / 2000)));
  for (let n = 2; n <= 1024; n = n < 32 ? n + 1 : Math.ceil(n * 1.12)) ns.add(n); // the plotted sample
  let least = Infinity, at = null;
  for (const J of [1, -1]) for (let i = -100; i <= 100; i++) {
    const m = i / 100;
    for (const n of ns) {
      const g = pairPrices(J, m, n).gap;
      const analyticZero = J === -1 || Math.abs(i) === 100;
      assert.equal(g <= GAP_ZERO, analyticZero, `J=${J} m=${m} n=${n} gap=${g}`);
      if (!analyticZero && g < least) { least = g; at = [J, Math.abs(m), n]; }
    }
  }
  assert.ok(least >= GAP_FLOOR);
  assert.deepEqual(at, [1, 0.99, 1024]);
  assert.ok(Math.abs(least - 1559 / 81840000) < 1e-15); // the critic’s exact value (m² − exact loses ~10⁻¹⁶)
});
