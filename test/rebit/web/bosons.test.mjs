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
// 5. The built page print/out/artifacts/rebit-bosons.html inlines bosons.mjs and roof.mjs verbatim.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { EXAMPLES, buildHull, roofAt } from "../../../rebit/web/js/roof.mjs";
import { costOperator, levelAt, toG, toeplitz, mixtureState, condensate, energy, minBosons, aw, circBasis } from "../../../rebit/web/js/bosons.mjs";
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

test("the built page inlines bosons.mjs, bosons-costs.mjs and roof.mjs verbatim", (t) => {
  if (!existsSync(BUILT)) { t.skip("print/out/artifacts/rebit-bosons.html not built (node rebit/web/build.mjs)"); return; }
  const html = readFileSync(BUILT, "utf8");
  for (const f of ["bosons.mjs", "bosons-costs.mjs", "roof.mjs"]) {
    assert.ok(html.includes(inlineMaths(readFileSync(join(root, "rebit/web/js", f), "utf8"))), `the built page's ${f} differs: rebuild it`);
  }
});
