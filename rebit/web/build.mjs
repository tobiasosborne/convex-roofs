// build.mjs: writes the single-file pages print/out/artifacts/rebit-roof.html, rebit-bosons.html and
// rebit-cooling.html from rebit/web/.
//
// Question: one self-contained HTML file for each of "The roof on a circle", "Bosons on a circle" and
// "Cooling",
// to the contract of
// waves/wave-04.md ("The single-file pages"): scripts inline, house fonts inline as subset WOFF2,
// no other external resource.
// Command (from the repo root):  node rebit/web/build.mjs [roof|bosons|cooling|site]   (no argument: all four)
//
// What it does: (1) every url("…/design/fonts/web/X.woff2") in roof.html becomes a data: URI of X
// subset by pyftsubset (.venv/bin/pyftsubset) to the characters the page can show; (2) the page's
// module script and the maths modules it imports are inlined as one module: each maths module verbatim
// except the word `export` at the start of a line, the page script without its import lines.
//   roof.html   = js/roof.mjs + js/app.mjs
//   bosons.html = js/roof.mjs + js/bosons.mjs + js/bosons-costs.mjs + js/bosons-app.mjs
//   cooling.html = js/roof.mjs + js/cooling.mjs + js/cooling-app.mjs   (cooling.mjs imports from roof.mjs,
//                  so its import line is dropped too: `bare`)
// The tests test/rebit/web/roof.test.mjs, bosons.test.mjs and cooling.test.mjs check that the inlined
// maths is the modules they test.
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, rmSync, statSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { tmpdir } from "node:os";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "../..");
const PAGES = [
  { src: "roof.html", out: "rebit-roof.html", maths: ["js/roof.mjs"], app: "js/app.mjs" },
  { src: "bosons.html", out: "rebit-bosons.html", maths: ["js/roof.mjs", "js/bosons.mjs", "js/bosons-costs.mjs", "js/bosons-view.mjs"], app: "js/bosons-app.mjs" },
  { src: "cooling.html", out: "rebit-cooling.html", maths: ["js/roof.mjs", "js/cooling.mjs"], app: "js/cooling-app.mjs", bare: ["js/cooling.mjs"] },
  // the front page: two versions, print/out/site/index.html and rebit-site.html, by its own builder
  { src: "site.html", out: "rebit-site.html", build: async () => (await import("./js/site-build.mjs")).buildSite() },
];
const UNICODES = [
  "U+0020-007E", "U+00A0-00FF", "U+0391-03C9", "U+2010-2027", "U+2032-2033", "U+2070-209F",
  "U+2190-2193", "U+2202", "U+2212", "U+2218", "U+221A", "U+2223", "U+2248", "U+2260-2265", "U+27E8-27E9",
].join(",");

export function inlineMaths(src) { return src.replace(/^export /gm, ""); }
export function inlineApp(src) { return src.replace(/^import .*\n/gm, ""); }

function build(page) {
  const out = join(root, "print/out/artifacts", page.out);
  let html = readFileSync(join(here, page.src), "utf8");
  const tmp = mkdtempSync(join(tmpdir(), "roof-fonts-"));
  const pyft = join(root, ".venv/bin/pyftsubset");
  html = html.replace(/url\("([^"]*design\/fonts\/web\/([^"/]+\.woff2))"\)/g, (_, rel, name) => {
    const src = resolve(here, rel), dst = join(tmp, name);
    execFileSync(pyft, [src, `--unicodes=${UNICODES}`, "--layout-features=*", "--flavor=woff2", `--output-file=${dst}`]);
    return `url("data:font/woff2;base64,${readFileSync(dst).toString("base64")}")`;
  });
  rmSync(tmp, { recursive: true, force: true });

  const maths = page.maths.map((f) => {
    const m = inlineMaths(readFileSync(join(here, f), "utf8"));
    return page.bare && page.bare.includes(f) ? inlineApp(m) : m;
  });
  const app = inlineApp(readFileSync(join(here, page.app), "utf8"));
  const code = `${maths.join("\n")}\n${app}`;
  if (/<\/script/i.test(code)) throw new Error("build: a script contains </script");
  const tag = `<script type="module" src="${page.app}"></script>`;
  if (!html.includes(tag)) throw new Error(`build: ${page.src} no longer loads ${page.app} as expected`);
  html = html.replace(tag, () => `<script type="module">\n${code}</script>`);

  // the contract: nothing external but these
  const ext = [...html.matchAll(/(?:src|href)\s*=\s*"(?!data:|#)([^"]+)"|url\("(?!data:)([^"]+)"\)/g)].map((m) => m[1] || m[2]);
  if (ext.length) throw new Error("build: external resources left: " + ext.join(", "));
  mkdirSync(dirname(out), { recursive: true });
  writeFileSync(out, html);
  const size = statSync(out).size;
  if (size > 16 * 1024 * 1024) throw new Error(`build: ${size} bytes, over 16 MB`);
  console.log(`wrote ${out} (${(size / 1024).toFixed(0)} KiB)`);
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const only = process.argv[2];
  const todo = PAGES.filter((p) => !only || p.src === `${only}.html`);
  if (!todo.length) throw new Error(`build: no page called ${only}`);
  for (const page of todo) page.build ? await page.build() : build(page);
}
