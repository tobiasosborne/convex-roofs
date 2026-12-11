// build.mjs: writes the single self-contained page print/out/artifacts/manycopy-explainer.html from
// manycopy/web/index.html, and the data module manycopy/web/js/data.mjs from runs/mc-*/.
//
// Question: one self-contained HTML file for the explainer "Copies are sites" (wave 6), to the
// contract of rebit/web/build.mjs and print/check/single.mjs: scripts inline, house fonts inline as
// subset WOFF2, no other external resource.
// Command (from the repo root):  node manycopy/web/build.mjs          (data, then the page)
//                                node manycopy/web/build.mjs data     (only js/data.mjs)
//
// What it does:
// (1) js/data.mjs is written from the run files named in DATA below (and only from them): every number
//     the page shows that is not computed in the browser comes from there. The test
//     test/manycopy/data.test.mjs regenerates it and compares.
// (2) every url("…/design/fonts/web/X.woff2") in index.html becomes a data: URI of X subset by
//     pyftsubset (.venv/bin/pyftsubset) to the characters the page can show.
// (3) the module graph of js/app.mjs is inlined as one module script. Each module is wrapped in a
//     function that returns its exports, so names cannot collide:
//         const __m_ladder = (() => { …module body, `export ` removed… ; return { a, b }; })();
//     and an import line `import { a, b as c } from "./ladder.mjs";` becomes
//         const { a, b: c } = __m_ladder;
//     Only these two import forms and `export function|const|let|class` are supported; anything else
//     is refused. The test test/manycopy/build.test.mjs checks that every maths module appears in the
//     built page verbatim (but for the word `export`).
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, rmSync, statSync, existsSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join, resolve, basename } from "node:path";
import { fileURLToPath } from "node:url";
import { tmpdir } from "node:os";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "../..");
const OUT = join(root, "print/out/artifacts/manycopy-explainer.html");
const UNICODES = [
  "U+0020-007E", "U+00A0-00FF", "U+0391-03C9", "U+03D5", "U+2002-2027", "U+2030-2033", "U+2070-209F",
  "U+2102", "U+210F", "U+2113", "U+2190-21FF", "U+2200-22FF", "U+2308-230B", "U+25A1", "U+25CB", "U+25CF",
  "U+27E8-27E9",
].join(",");

// ── (1) the data module ────────────────────────────────────────────────────────────────────────────
function readJSON(rel) { return JSON.parse(readFileSync(join(root, rel), "utf8")); }
// an integer field as its exact digits (JSON.parse would round integers beyond 2^53)
function exactInt(rel, key) {
  const m = readFileSync(join(root, rel), "utf8").match(new RegExp(`"${key}"\\s*:\\s*(-?\\d+)\\s*[,}\\n]`));
  if (!m) throw new Error(`build: integer field ${key} not found in ${rel}`);
  return m[1];
}
function gitRev() {
  try { return execFileSync("git", ["-C", root, "rev-parse", "--short", "HEAD"], { encoding: "utf8" }).trim(); }
  catch { return "unknown"; }
}

// Each entry: the file it reads and the fields it keeps. Nothing is typed by hand.
export function collectData() {
  const lad = readJSON("runs/mc-ladder/examples.json");
  const frames = readJSON("runs/mc-ladder/frames.json");
  const mf = readJSON("runs/mc-meanfield/checks.json");
  const bos = readJSON("runs/mc-bosons/exact.json");
  const d = {
    ladder: {
      source: "runs/mc-ladder/examples.json", commit: lad.commit,
      s: lad.house.s, rows: lad.house.rows, three: lad.house.three_copies,
      fair: lad.fair_bit,
    },
    qutritSearch: qutritRows(frames),
    meanfield: {
      source: "runs/mc-meanfield/checks.json", commit: mf.base_commit,
      pair: mf.pair_ZZ.map((r) => ({ n: r.sites, e: r.ground_energy_density, bound: r.sharp_full_trace_norm_bound })),
      codes: mf.binary_ladders,
      bell: {
        q: mf.bell_insertion.q, E: exactInt("runs/mc-meanfield/checks.json", "input_dimension_power_of_two"), L: mf.bell_insertion.L,
        log2B: mf.bell_insertion.log2_formation_saving_lower_bound_bits,
        exponent: exactInt("runs/mc-meanfield/checks.json", "exact_dyadic_lower_bound_negative_exponent"),
      },
    },
    bosons: bosonRows(bos),
  };
  const renyi = renyiData();
  if (renyi) d.renyi = renyi;
  const fluct = fluctData();
  if (fluct) d.fluct = fluct;
  return d;
}

function qutritRows(frames) {
  // the two-qutrit search of mc-ladder Statement 12, as the run records it
  const q = frames.qutrit;
  return {
    source: "runs/mc-ladder/frames.json", commit: frames.commit,
    runs: q.runs.length, best_all: q.best_all, best_nonproduct_start: q.best_nonproduct_start,
    mean_field: q.mean_field, one_copy: q.one_copy, conditional_entropy_lower: q.conditional_entropy_lower,
    fang_conditional_lower: q.fang_conditional_lower, max_barycentre_error: q.max_barycentre_error,
  };
}

function bosonRows(bos) {
  // Bell joint and sum yields at two sites, N = 1..4 (exact strings), from mc-bosons' run
  const rows = [];
  for (const [N, rec] of Object.entries(bos.particle_counts)) {
    const w = rec.house_pure_schmidt_weight?.["1/2"];
    if (!w) continue;
    rows.push({ N: Number(N), joint: w.columns, whole: w.whole, sum: w.sum, dims: rec.house_ambient_dimensions });
  }
  return { source: "runs/mc-bosons/exact.json", commit: bos.commit, coefficientOrder: bos.coefficient_order, rows };
}

// mc-renyi and mc-fluct are filled in when their demos are built (see the README, "Unfinished").
// mc-renyi: per local dimension d = 3..8, the two-copy grid (floating-point evaluations of proved bounds,
// the search in its own field), the certified purity optimum zeta_2 as an exact fraction, the trial
// threshold, the trial branch's stability crossing, and the p = infinity family.
function renyiData() {
  const lp = readJSON("runs/mc-renyi/ppt_lp.json");
  const tb = readJSON("runs/mc-renyi/trial_branch.json");
  const readme = readFileSync(join(root, "runs/mc-renyi/README.md"), "utf8");
  const rev = (readme.match(/Revision `([0-9a-f]+)`/) || [])[1] || null;
  const perD = [];
  for (let d = 3; d <= 8; d++) {
    const f = `runs/mc-renyi/twocopy_d${d}.json`, x = readJSON(f);
    const z = lp.certificates.find((c) => c.d === d && c.n === 2);
    const t = tb.rows.find((r) => r.d === d);
    perD.push({
      d, source: f, k: x.k, zeta2: z.zeta, pT: x.trial_threshold_closed, ps: t.spinodal_p_s,
      firstGrid: x.first_grid_p_with_binding_witness,
      pinf: { t: x.pinf_instability.t, S: x.pinf_instability.S_inf },
      rows: x.rows.map((r) => ({
        p: r.p, lower: r.lower, upper: r.upper, kind: r.lower_kind, exact: r.exact,
        b2lo: r.b2_lo, b2hi: r.b2_hi, search: r.best_found, trial: r.trial_closed,
        hess: typeof r.hess_min_normal === "number" ? r.hess_min_normal : null,
      })),
    });
  }
  return { source: "runs/mc-renyi/", revision: rev, lpSource: "runs/mc-renyi/ppt_lp.json", branchSource: "runs/mc-renyi/trial_branch.json", perD };
}

// mc-fluct: the numerical exclusion radii (two copies), the soft example, the wedge mode counts and
// the rank-two example's thresholds.
function fluctData() {
  const c = readJSON("runs/mc-fluct/checks.json"), r = readJSON("runs/mc-fluct/revision.json");
  return {
    source: "runs/mc-fluct/checks.json", commit: c.commit, revSource: "runs/mc-fluct/revision.json", revCommit: r.commit,
    smooth: c.smooth.map((x) => ({ case: x.case, radius: x.radius_radians, minNormal: x.min_normal_coefficient })),
    soft: { angle: c.soft_example.angle, gain: c.soft_example.gain_bits_per_pair, coefficient: c.soft_example.coefficient },
    wedge: c.wedge.map((w) => ({ d: w.d, mult: w.multiplicities, threshold: w.local_threshold, crossing: w.pairing_crossing })),
    flags: { threshold: r.flags.threshold, fieldEnd: r.flags.field_end },
  };
}

export function dataModule(d = collectData()) {
  const head = "// data.mjs: written by manycopy/web/build.mjs from runs/mc-*/ (do not edit by hand).\n" +
    "// Command (from the repo root): node manycopy/web/build.mjs data\n";
  return `${head}export const DATA = ${JSON.stringify(d, null, 1)};\n`;
}

function writeData() {
  const path = join(here, "js/data.mjs");
  writeFileSync(path, dataModule());
  console.log(`wrote ${path}`);
}

// ── (3) the bundler ────────────────────────────────────────────────────────────────────────────────
const IMPORT = /^import\s*\{([^}]*)\}\s*from\s*"(\.\/[^"]+)";\s*$/;
const IMPORT_NS = /^import\s*\*\s*as\s+(\w+)\s+from\s*"(\.\/[^"]+)";\s*$/;
const modId = (file) => "__m_" + basename(file, ".mjs").replace(/[^A-Za-z0-9_]/g, "_");

export function exportsOf(src) {
  const names = [];
  for (const line of src.split("\n")) {
    let m;
    if ((m = line.match(/^export\s+(?:async\s+)?function\*?\s+([A-Za-z_$][\w$]*)/))) names.push(m[1]);
    else if ((m = line.match(/^export\s+(?:const|let|var|class)\s+([A-Za-z_$][\w$]*)/))) names.push(m[1]);
    else if (/^export\b/.test(line)) throw new Error(`build: unsupported export form: ${line}`);
  }
  return names;
}
export function importsOf(src) {
  const out = [];
  for (const line of src.split("\n")) {
    let m;
    if ((m = line.match(IMPORT))) out.push({ line, names: m[1], from: m[2] });
    else if ((m = line.match(IMPORT_NS))) out.push({ line, ns: m[1], from: m[2] });
    else if (/^import\b/.test(line)) throw new Error(`build: unsupported import form: ${line}`);
  }
  return out;
}
export function stripExport(src) { return src.replace(/^export /gm, ""); }

function wrapModule(file, src) {
  let body = stripExport(src);
  for (const im of importsOf(src)) {
    const id = modId(im.from);
    const repl = im.ns ? `const ${im.ns} = ${id};`
      : `const { ${im.names.split(",").map((s) => s.trim()).filter(Boolean).map((s) => s.replace(/\s+as\s+/, ": ")).join(", ")} } = ${id};`;
    body = body.replace(im.line, () => repl);
  }
  const names = exportsOf(src);
  return `const ${modId(file)} = (() => {\n${body}\nreturn { ${names.join(", ")} };\n})();\n`;
}

export function bundle(entry) {
  const order = [];
  const seen = new Set();
  const visit = (file) => {
    if (seen.has(file)) return;
    seen.add(file);
    const src = readFileSync(join(here, "js", file), "utf8");
    for (const im of importsOf(src)) visit(im.from.replace(/^\.\//, ""));
    order.push({ file, src });
  };
  visit(entry);
  const ids = new Set();
  for (const { file } of order) {
    const id = modId(file);
    if (ids.has(id)) throw new Error(`build: two modules map to ${id}`);
    ids.add(id);
  }
  return { order, code: order.map(({ file, src }) => wrapModule(file, src)).join("\n") };
}

// ── (2) fonts, and the page ────────────────────────────────────────────────────────────────────────
function build() {
  let html = readFileSync(join(here, "index.html"), "utf8");
  const tmp = mkdtempSync(join(tmpdir(), "manycopy-fonts-"));
  const pyft = join(root, ".venv/bin/pyftsubset");
  html = html.replace(/url\("([^"]*design\/fonts\/web\/([^"/]+\.woff2))"\)/g, (_, rel, name) => {
    const src = resolve(here, rel), dst = join(tmp, name);
    execFileSync(pyft, [src, `--unicodes=${UNICODES}`, "--layout-features=*", "--flavor=woff2", `--output-file=${dst}`]);
    return `url("data:font/woff2;base64,${readFileSync(dst).toString("base64")}")`;
  });
  rmSync(tmp, { recursive: true, force: true });

  const { code } = bundle("app.mjs");
  if (/<\/script/i.test(code)) throw new Error("build: a script contains </script");
  const tag = `<script type="module" src="js/app.mjs"></script>`;
  if (!html.includes(tag)) throw new Error("build: index.html no longer loads js/app.mjs as expected");
  html = html.replace(tag, () => `<script type="module">\n${code}</script>`);

  const ext = [...html.matchAll(/(?:src|href)\s*=\s*"(?!data:|#|https:)([^"]+)"|url\("(?!data:)([^"]+)"\)/g)].map((m) => m[1] || m[2]);
  if (ext.length) throw new Error("build: external resources left: " + ext.join(", "));
  mkdirSync(dirname(OUT), { recursive: true });
  writeFileSync(OUT, html);
  const size = statSync(OUT).size;
  if (size > 16 * 1024 * 1024) throw new Error(`build: ${size} bytes, over 16 MB`);
  console.log(`wrote ${OUT} (${(size / 1024).toFixed(0)} KiB, revision ${gitRev()})`);
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const what = process.argv[2];
  writeData();
  if (what !== "data") build();
}
export { OUT, existsSync };
