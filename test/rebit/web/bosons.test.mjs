// bosons.test.mjs: the page's own mathematics (rebit/web/js/bosons.mjs and roof.mjs, the code the page
// "Bosons on a circle" inlines) against runs/rebit/rb-bosons/levels.json and exact.json.
// Command (from the repo root):  node --test test/rebit/web/bosons.test.mjs
//
// 1. Levels: at every N <= 24 of levels.json, the page's level agrees with the data's level within
//    2e-7 (the data's brackets are at most 9.2e-8 wide), and the page's own certificate (dual lower
//    bound against a feasible state's energy) is below 1e-8. Points: the full specification grid at
//    N = 2, 3, 4 and 6, and the seven sample points of levels.json at every other N <= 24. The roof
//    column of levels.json is compared with roof.mjs at the same points (1e-9).
// 2. Statement 1 of nodes/rb-bosons.md both ways: the G of a mixture of condensates is its Toeplitz
//    matrix; 2^N Γ of a mixture equals the matrices printed in exact.json (N = 2, 3, 4).
// 3. Statement 4 (bo-gap as a checkerboard): the page's minimiser at cos²θ, m = 0, is exact.json's G
//    for N = 2, 3, 4 (1e-6) with its energy; for every N <= 24 the level is -1/(N-1) (even) or -1/N
//    (odd) and the zero pattern of G is the stated one; the roof mixture's moments are exact.json's.
// 4. The cost operators have the right circle symbol (condensate expectation = f(θ) at 37 angles; the
//    harmonic operator was also compared once, at N = 4, with the average of (Z+iX)^{⊗d} over d-sets
//    built in the full tensor product, scratch/rebit-web-bosons/harm.py); the harmonic
//    cos kθ at N = k, m = 0 has level -2^{k-1}; the levels rise with N and stay below the roof.
// 5. The built page print/out/artifacts/rebit-bosons.html inlines bosons.mjs, bosons-costs.mjs,
//    bosons-view.mjs and roof.mjs verbatim.
// 6. The page's behaviour, through bosons-view.mjs (critique r1, reviews/critic-web-bosons-r1.md):
//    (a) the entropy has its own words: at m = i, N = 2 the two matrices coincide, the entropy roof is
//        one bit and the yield per pair zero, and the page says that this gap is not the shape of a
//        matrix; the lede limits the "constant along diagonals" argument to the polynomial costs;
//    (b) remembered levels are keyed by the exact state (cos 4θ, N = 4: m = i then m = 0.999996i),
//        "pure" is said exactly when the solver is on the rim, a press outside the disc is ignored and
//        only a drag of the ring clamps; (c) a selected entry is checked against N (N = 8 → 2);
//    (d) the paired strips at the two-boson centre read 2, 0, 2 and 1, 1, 1; plate 3 puts every level
//        at its height; the experiment's counts at N = 3 are 1 and 2, each with probability 1/2.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { EXAMPLES, buildHull, roofAt } from "../../../rebit/web/js/roof.mjs";
import { costOperator, levelAt, toG, toeplitz, mixtureState, condensate, energy, minBosons, aw, circBasis, onRim } from "../../../rebit/web/js/bosons.mjs";
import { stateKey, discPress, discDrag, validSel, cellOf, rowCol, diagonal, counts, words, levelsPlan } from "../../../rebit/web/js/bosons-view.mjs";
import { OPERATORS } from "../../../rebit/web/js/bosons-costs.mjs";
import { inlineMaths } from "../../../rebit/web/build.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const RUNS = join(root, "runs/rebit/rb-bosons");
const BUILT = join(root, "print/out/artifacts/rebit-bosons.html");
const levels = JSON.parse(readFileSync(join(RUNS, "levels.json"), "utf8"));
const exact = JSON.parse(readFileSync(join(RUNS, "exact.json"), "utf8"));
const TAU = 2 * Math.PI;

const ops = {};
const opFor = (key, N) => (ops[key + N] ||= costOperator(OPERATORS[key], N));
const hulls = {};
const roofFor = (key, mx, my) => { const h = (hulls[key] ||= { cost: EXAMPLES[key].make() }); h.hull ||= buildHull(h.cost, 360); return roofAt(h.cost, mx, my, h.hull); };

test("levels.json: the page's level at every N <= 24, within 2e-7, each with a certificate below 1e-8", () => {
  const sample = new Set(levels.sample.map(([r, j]) => `${r},${j}`));
  const worst = {}, worstErr = {};
  let n = 0;
  for (const row of levels.levels) {
    if (row.N > 24) continue;
    if (![2, 3, 4, 6].includes(row.N) && !sample.has(`${row.r},${row.j}`)) continue;
    const phi = (TAU * row.j) / 48, mx = row.r * Math.cos(phi), my = row.r * Math.sin(phi);
    const L = levelAt(opFor(row.cost, row.N), row.N, mx, my);
    const d = Math.abs(L.value - row.level);
    worst[row.cost] = Math.max(worst[row.cost] || 0, d);
    worstErr[row.cost] = Math.max(worstErr[row.cost] || 0, L.err);
    assert.ok(d <= 2e-7, `${row.cost} N=${row.N} r=${row.r} j=${row.j}: page ${L.value}, data ${row.level} [${row.low}, ${row.high}]`);
    assert.ok(L.err < 1e-8, `${row.cost} N=${row.N} r=${row.r} j=${row.j}: certificate ${L.err}`);
    n++;
  }
  assert.ok(n > 9000, `compared ${n} levels`);
  console.log(`# compared ${n} levels; largest |page - data| ${JSON.stringify(worst)}; largest certificate ${JSON.stringify(worstErr)}`);
});

test("levels.json: its roof column is the roof of roof.mjs (1e-9)", () => {
  for (const row of levels.levels) {
    if (row.N !== 4 && !(row.N === 3 && row.cost === "c3")) continue;
    const phi = (TAU * row.j) / 48, R = roofFor(row.cost, row.r * Math.cos(phi), row.r * Math.sin(phi));
    assert.ok(Math.abs(R.value - row.roof) < (row.cost === "ent" ? 1e-8 : 1e-9), `${row.cost} r=${row.r} j=${row.j}: ${R.value} vs ${row.roof}`);
  }
});

// "2 \sqrt{6}c_{-1}" -> { k: 2√6, d: -1 };  "3" -> { k: 3, d: 0 } with c_0 = 1 understood on the diagonal
function parseEntry(s) {
  const m = s.replace(/\s+/g, "").match(/^(\d+)?(?:\\sqrt\{(\d+)\})?(?:c_\{(-?\d+)\})?$/);
  assert.ok(m, `cannot read entry ${s}`);
  return { k: (m[1] ? +m[1] : 1) * (m[2] ? Math.sqrt(+m[2]) : 1), d: m[3] === undefined ? 0 : +m[3] };
}
const frac = (s) => { const [p, q] = String(s).split("/"); return q ? +p / +q : +p; };
const atomsA = [{ t: 0.3, w: 0.5 }, { t: 2.1, w: 0.3 }, { t: 4.4, w: 0.2 }];

test("Statement 1: a mixture of condensates has G = its Toeplitz matrix; 2^N Γ is exact.json's matrix", () => {
  for (const N of [2, 3, 4, 7, 12, 24]) {
    const G = toG(mixtureState(atomsA, N), N), T = toeplitz(atomsA, N);
    for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) {
      assert.ok(Math.abs(G.re[j][l] - T.re[j][l]) < 1e-9 && Math.abs(G.im[j][l] - T.im[j][l]) < 1e-9, `N=${N} (${j},${l})`);
    }
  }
  for (const N of [2, 3, 4]) {
    const num = exact.matrices[N].gamma_numerator;
    for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) {
      const { k, d } = parseEntry(num[j][l]);
      // Statement 1: entry (j, l) of 2^N Γ is 2^N a_j a_l c_{l-j}
      const want = 2 ** N * aw(N, j) * aw(N, l);
      assert.ok(Math.abs(k - want) < 1e-12, `N=${N} (${j},${l}) size ${k} vs ${want}`);
      assert.equal(d, l - j, `N=${N} (${j},${l}) diagonal`);
    }
  }
});

test("Statement 4: the checkerboard of bo-gap, exact for N = 2, 3, 4, and its pattern and level to N = 24", () => {
  for (const N of [2, 3, 4]) {
    const L = levelAt(opFor("sq", N), N, 0, 0), G = toG(L.Gamma, N), want = exact.matrices[N].checkerboard;
    assert.ok(Math.abs(L.value - frac(exact.matrices[N].energy)) < 1e-9, `N=${N}: level ${L.value}`);
    for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) {
      assert.ok(Math.abs(G.re[j][l] - frac(want[j][l])) < 1e-6 && Math.abs(G.im[j][l]) < 1e-6, `N=${N} (${j},${l}): ${G.re[j][l]} vs ${want[j][l]}`);
    }
    const R = roofFor("sq", 0, 0), T = toeplitz(R.atoms, N);
    exact.matrices[N].roof_moments.forEach((c, d) => assert.ok(Math.abs(T.re[0][d] - c) < 1e-9 && Math.abs(T.im[0][d]) < 1e-9, `roof moment c_${d}`));
  }
  for (let N = 2; N <= 24; N++) {
    const L = levelAt(opFor("sq", N), N, 0, 0), G = toG(L.Gamma, N);
    assert.ok(Math.abs(L.value - (N % 2 ? -1 / N : -1 / (N - 1))) < 1e-9, `N=${N}: level ${L.value}`);
    for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) {
      const on = N % 2 ? (j - l) % 2 === 0 : j % 2 === 0 && l % 2 === 0;
      const v = Math.hypot(G.re[j][l], G.im[j][l]);
      assert.ok(on ? v > 1e-3 : v < 1e-6 * (1 + Math.abs(G.re[0][0])), `N=${N} (${j},${l}) = ${v}, expected ${on ? "nonzero" : "zero"}`);
    }
  }
});

test("cost operators: condensate expectation is f(θ); cos kθ at N = k, m = 0 has level -2^(k-1); levels rise to the roof", () => {
  for (const key of ["sq", "c3", "c4", "q4"]) {
    const f = EXAMPLES[key].make();
    for (const N of [4, 9, 24]) {
      const H = opFor(key, N);
      for (let q = 0; q < 37; q++) { const t = 0.17 * q; const v = condensate(N, t); let e = 0; for (let i = 0; i <= N; i++) for (let j = 0; j <= N; j++) e += v[i] * H[i][j] * v[j]; assert.ok(Math.abs(e - f.f(t)) < 1e-10, `${key} N=${N} θ=${t}`); }
    }
  }
  for (const k of [2, 3, 4]) {
    const a = new Array(k + 1).fill(0); a[k] = 1;
    const L = levelAt(costOperator({ op: "harm", a, b: [] }, k), k, 0, 0);
    assert.ok(Math.abs(L.value + 2 ** (k - 1)) < 1e-9, `cos ${k}θ: ${L.value}`);
  }
  for (const key of Object.keys(OPERATORS)) {
    for (const [mx, my] of [[0.2, -0.1], [0.5, 0.6], [-0.3, 0.05]]) {
      const R = roofFor(key, mx, my);
      let prev = -Infinity;
      for (let N = minBosons(OPERATORS[key]); N <= 24; N += 1) {
        const L = levelAt(opFor(key, N), N, mx, my).value;
        assert.ok(L >= prev - 1e-8 && L <= R.value + 1e-8, `${key} N=${N} at ${mx}+${my}i: ${L} (previous ${prev}, roof ${R.value})`);
        prev = L;
      }
    }
  }
});

test("the circular basis is unitary", () => {
  for (const N of [2, 5, 24]) {
    const W = circBasis(N);
    for (let b = 0; b <= N; b++) for (let c = 0; c <= N; c++) {
      let re = 0, im = 0;
      for (let j = 0; j <= N; j++) { re += W.re[j][b] * W.re[j][c] + W.im[j][b] * W.im[j][c]; im += W.re[j][b] * W.im[j][c] - W.im[j][b] * W.re[j][c]; }
      assert.ok(Math.abs(re - (b === c ? 1 : 0)) < 1e-10 && Math.abs(im) < 1e-10, `N=${N} (${b},${c})`);
    }
  }
});

test("the built page inlines bosons.mjs, bosons-costs.mjs, bosons-view.mjs and roof.mjs verbatim", (t) => {
  if (!existsSync(BUILT)) { t.skip("print/out/artifacts/rebit-bosons.html not built (node rebit/web/build.mjs)"); return; }
  const html = readFileSync(BUILT, "utf8");
  for (const f of ["bosons.mjs", "bosons-costs.mjs", "bosons-view.mjs", "roof.mjs"]) {
    assert.ok(html.includes(inlineMaths(readFileSync(join(root, "rebit/web/js", f), "utf8"))), `the built page's ${f} differs: rebuild it`);
  }
});

// ── 6. the page's behaviour (critique r1) ─────────────────────────────────────────────────────
const wordsAt = (key, N, x, y) => {
  const L = levelAt(opFor(key, N), N, x, y), R = roofFor(key, x, y);
  return { L, R, W: words({ ent: key === "ent", N, x, y, rim: L.rim, roof: R.value, level: L.value }) };
};

test("r1 block 1: the entropy has its own words; at m = i, N = 2 the matrices coincide, roof 1, yield 0", () => {
  const { L, R, W } = wordsAt("ent", 2, 0, 1);
  assert.ok(L.rim, "m = i is on the rim");
  assert.ok(Math.abs(R.value - 1) < 1e-9 && Math.abs(L.value) < 1e-12, `roof ${R.value}, yield ${L.value}`);
  const G = toG(L.Gamma, 2), T = toeplitz(R.atoms, 2);
  for (let j = 0; j <= 2; j++) for (let l = 0; l <= 2; l++) assert.ok(Math.hypot(G.re[j][l] - T.re[j][l], G.im[j][l] - T.im[j][l]) < 1e-9, `(${j},${l})`);
  assert.equal(W.roofLabel, "Entropy roof");
  assert.equal(W.levelLabel, "Yield per pair");
  assert.match(W.matnote, /not the shape of a matrix/);
  assert.doesNotMatch(W.matnote + W.save, /so are level and roof|level and roof agree|can do no better/);
  assert.match(W.save, /1\.0000 bits per pair, but 2 copies yield only 0\.0000/);
  assert.match(W.levTitle, /yield per pair/i);
  assert.match(W.levCaption, /Statement 9/);
  // the polynomial costs keep the common-operator story, and at their rim level = roof
  for (const key of ["sq", "c3", "c4", "q4"]) {
    const P = wordsAt(key, 4, 0, 1);
    assert.ok(Math.abs(P.L.value - P.R.value) < 1e-9, `${key} at the rim`);
    assert.match(P.W.matnote, /so are level and roof/);
    assert.equal(P.W.levelLabel, "Level");
  }
  // the page's text limits the argument to the polynomial costs
  const html = readFileSync(join(root, "rebit/web/bosons.html"), "utf8").replace(/\s+/g, " ");
  assert.match(html, /That is the whole story for the polynomial costs/);
  assert.match(html, /The entropy is different/);
});

test("r1 block 2: exact state keys, one rim test, page 1's hit test", () => {
  // the critic's sequence: cos 4θ, N = 4, m = i, then m = 0.999996i, through a cache keyed as the page keys it
  const cache = new Map();
  const at = (x, y) => { const k = stateKey("c4", 4, x, y); if (!cache.has(k)) cache.set(k, levelAt(opFor("c4", 4), 4, x, y)); return cache.get(k); };
  const rim = at(0, 1), near = at(0, 0.999996), cold = levelAt(opFor("c4", 4), 4, 0, 0.999996), R = roofFor("c4", 0, 0.999996);
  assert.notEqual(stateKey("c4", 4, 0, 1), stateKey("c4", 4, 0, 0.999996));
  assert.ok(Math.abs(rim.value - 1) < 1e-12 && rim.rim);
  assert.ok(!near.rim && Math.abs(near.value - cold.value) < 1e-12, `near the rim: ${near.value}, cold ${cold.value}`);
  assert.ok(near.value <= R.value + 1e-9, `level ${near.value} above its roof ${R.value}`);
  // keys keep every digit: states differing in the 12th decimal are different states
  assert.notEqual(stateKey("sq", 8, 0.123456789012, 0), stateKey("sq", 8, 0.123456789013, 0));
  // "pure" exactly when the solver says rim
  for (const [x, y] of [[1, 0], [0.6, 0.8], [Math.cos(1), Math.sin(1)], [0.9997, 0], [0.7, 0.7], [0.999, 0.01], [0, 0.999996]]) {
    const { L, W } = wordsAt("q4", 4, x, y);
    assert.equal(L.rim, onRim(x, y));
    assert.equal(/pure/.test(W.state), L.rim, `${x}+${y}i: "${W.state}", rim ${L.rim}`);
    assert.equal(/level and roof agree/.test(W.save), L.rim);
  }
  // a press outside the disc is ignored; inside it moves m; only the ring's drag clamps to the rim
  assert.equal(discPress([1.2, 0.9], false), null);
  assert.equal(discPress([-1.3, -1.3], false), null);
  assert.deepEqual(discPress([0.3, -0.4], false), [0.3, -0.4]);
  const c = discPress([1.2, 0.9], true);
  assert.ok(Math.abs(Math.hypot(...c) - 1) < 1e-15);
  assert.ok(Math.abs(Math.hypot(...discDrag([3, 4])) - 1) < 1e-15);
});

test("r1 block 3: a selection is checked against N (the bottom-right entry at N = 8, then N = 2)", () => {
  const s8 = cellOf(8, 8);
  assert.deepEqual(s8, { d: 0, t: 8 });
  const s2 = validSel(s8, 2), { j, l } = rowCol(s2);
  assert.ok(j <= 2 && l <= 2, `(${j},${l}) at N = 2`);
  assert.deepEqual(validSel(cellOf(0, 8), 2), { d: 0, t: 0 });   // diagonal 8 does not exist at N = 2
  assert.deepEqual(validSel(cellOf(1, 2), 2), { d: 1, t: 1 });   // a valid selection is kept
  for (let N = 2; N <= 24; N++) for (const s of [cellOf(24, 0), cellOf(0, 24), cellOf(13, 17), null, { d: 0.5, t: 1 }]) {
    const v = validSel(s, N), rc = rowCol(v);
    assert.ok(rc.j >= 0 && rc.l >= 0 && rc.j <= N && rc.l <= N, `N=${N}`);
  }
});

test("r1 findings 4-6: paired strips 2,0,2 and 1,1,1; every level at its height; the experiment's counts", () => {
  const L = levelAt(opFor("sq", 2), 2, 0, 0), R = roofFor("sq", 0, 0);
  const g = diagonal(toG(L.Gamma, 2), 0).map((e) => e.re), t = diagonal(toeplitz(R.atoms, 2), 0).map((e) => e.re);
  [2, 0, 2].forEach((v, i) => assert.ok(Math.abs(g[i] - v) < 1e-6, `G diagonal ${g}`));
  [1, 1, 1].forEach((v, i) => assert.ok(Math.abs(t[i] - v) < 1e-9, `T diagonal ${t}`));
  // plate 3 at cos 4θ, m = 0: N = 4 and 5 are -8 and -3.58 and must not share a height
  const series = [];
  for (let N = 4; N <= 24; N++) series[N] = levelAt(opFor("c4", N), N, 0, 0).value;
  const plan = levelsPlan(series, 4, roofFor("c4", 0, 0).value, 24);
  for (let N = 4; N <= 24; N++) assert.ok(series[N] >= plan.ymin && series[N] <= plan.ymax, `N=${N}: ${series[N]} outside [${plan.ymin}, ${plan.ymax}]`);
  assert.ok(plan.zoom && plan.zoom.from === 8, "the approach to the roof is enlarged");
  for (let N = 8; N <= 24; N++) assert.ok(series[N] >= plan.zoom.ymin && series[N] <= plan.zoom.ymax);
  // the experiment: three bosons at m = 0 read 1 or 2, each with probability 1/2; two bosons always 1
  for (const [N, want] of [[2, [[1, 1]]], [3, [[1, 0.5], [2, 0.5]]], [4, [[2, 1]]]]) {
    const G3 = levelAt(opFor("sq", N), N, 0, 0).Gamma, out = counts(G3.map((r, b) => r[b]));
    assert.equal(out.length, want.length, `N=${N}: ${JSON.stringify(out)}`);
    out.forEach((o, i) => assert.ok(o.b === want[i][0] && Math.abs(o.p - want[i][1]) < 1e-6, `N=${N}: ${JSON.stringify(out)}`));
  }
});

// ── 7. critique r2 (reviews/critic-web-bosons-r2.md): the product endpoints, the matrix caption, the
//    enlargement label ────────────────────────────────────────────────────────────────────────────
import * as view from "../../../rebit/web/js/bosons-view.mjs";

test("r2 finding 1: at m = ±1 the pairs are products; the entropy words are true at every rim point", () => {
  // m = 1 and m = -1 exactly as the disc's arrow keys reach them (the critic's route)
  for (const N of [2, 3, 4, 8]) for (const [x, ket] of [[1, "|00⟩"], [-1, "|11⟩"]]) {
    const { L, R, W } = wordsAt("ent", N, x, 0);
    assert.ok(L.rim && Math.abs(L.value) < 1e-12 && Math.abs(R.value) < 1e-12, `m = ${x}, N = ${N}: yield ${L.value}, roof ${R.value}`);
    const text = W.save + " " + W.matnote;
    assert.doesNotMatch(text, /entangled|below|less than|yield only/, `m = ${x}, N = ${N}: "${text}"`);
    assert.match(text, /product/);
    assert.ok(text.includes(ket), `m = ${x} names ${ket}`);
    assert.match(text, /both zero/);
  }
  // every rim point: where yield and roof print the same, nothing says one is below the other
  for (const N of [2, 4, 12]) for (const t of [0, 1e-9, 1e-6, 1e-3, 0.01, 0.3, Math.PI / 2, 2, Math.PI - 1e-3, Math.PI, Math.PI + 1e-6, -0.01]) {
    const x = Math.cos(t), y = Math.sin(t), { L, R, W } = wordsAt("ent", N, x, y), text = W.save + " " + W.matnote;
    assert.ok(L.rim);
    if (view.fmt(R.value, 4) === view.fmt(L.value, 4)) assert.doesNotMatch(text, /below|yield only|less than/, `θ = ${t}, N = ${N}: "${text}"`);
    else assert.ok(R.value > L.value, `θ = ${t}: the yield is below the roof`);
  }
  // the rule's note does not call every pair entangled; the footer qualifies "less than"
  assert.match(view.opNote("ent"), /none at <i>θ<\/i> = 0 and π/);
  const foot = readFileSync(join(root, "rebit/web/bosons.html"), "utf8").replace(/\s+/g, " ").split('<footer')[1];
  assert.doesNotMatch(foot, /gives a condensate less than its entanglement/);
  assert.match(foot, /\|00⟩ and \|11⟩/);
});

test("r2 finding 9: the matrix caption says what the drawing shows, at every N", () => {
  // the drawn matrices are the rescaled G and T: a condensate is all ones in modulus, corners included
  for (const [key, x, y, Ns] of [["sq", 0, 0, [2, 3, 4, 5, 6, 8, 10, 12]], ["sq", 0.2, 0, [2, 4, 8, 12]], ["c4", 0, 0, [4, 6, 8]], ["c3", 0.3, 0.4, [3, 5, 8]]]) for (const N of Ns) {
    const { L, R, W } = wordsAt(key, N, x, y);
    assert.ok(R.value - L.value > 1e-4, `${key}, N = ${N}: a saving`);
    assert.doesNotMatch(W.matnote, /corner|almost nothing/, `${key}, N = ${N}`);
    // what the caption claims: some diagonal of the bosons' matrix changes along it, the mixture's never does
    assert.match(W.matnote, /not constant along its diagonals/);
    const G = toG(L.Gamma, N), T = toeplitz(R.atoms, N), spread = (M, d) => { const e = diagonal(M, d); return Math.max(...e.map((a) => Math.hypot(a.re - e[0].re, a.im - e[0].im))); };
    let gmax = 0, tmax = 0;
    for (let d = -N; d <= N; d++) { gmax = Math.max(gmax, spread(G, d)); tmax = Math.max(tmax, spread(T, d)); }
    assert.ok(gmax > 1e-3 && tmax < 1e-9, `${key}, N = ${N}: G spread ${gmax}, T spread ${tmax}`);
  }
});

test("r2 finding 10: the enlargement label is the ratio of the drawn heights, at every width", () => {
  assert.equal(typeof view.zoomFactor, "function", "bosons-view.mjs exports zoomFactor");
  const series = [];
  for (let N = 4; N <= 24; N++) series[N] = levelAt(opFor("c4", N), N, 0, 0).value;
  const plan = levelsPlan(series, 4, roofFor("c4", 0, 0).value, 24), z = plan.zoom;
  // plot heights (panel height − 54) of the critic's phone (249, 219) and desktop (299, 299) panels, and others
  for (const [hm, hz, want] of [[195, 165, "7.4"], [245, 245, "8.7"], [120, 300, null], [400, 90, null]]) {
    const f = view.zoomFactor(plan, hm, hz);
    const dMain = hm * (series[24] - series[8]) / (plan.ymax - plan.ymin), dZoom = hz * (series[24] - series[8]) / (z.ymax - z.ymin);
    assert.ok(Math.abs(f - dZoom / dMain) < 1e-12, `${hm}/${hz}: factor ${f}, drawn ${dZoom / dMain}`);
    if (want) assert.equal(view.zoomLabel(f), want);
  }
});
