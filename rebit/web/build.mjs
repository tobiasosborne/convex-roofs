// build.mjs: writes the single-file page print/out/artifacts/rebit-roof.html from rebit/web/.
//
// Question: one self-contained HTML file for "The roof on a circle", to the contract of
// waves/wave-04.md ("The single-file pages"): scripts inline, house fonts inline as subset WOFF2,
// no other external resource.
// Command (from the repo root):  node rebit/web/build.mjs
//
// What it does: (1) every url("…/design/fonts/web/X.woff2") in roof.html becomes a data: URI of X
// subset by pyftsubset (.venv/bin/pyftsubset) to the characters the page can show; (2) the module
// script js/app.mjs and its import js/roof.mjs are inlined as one module: roof.mjs verbatim except
// the word `export` at the start of a line, app.mjs without its import line. The test
// test/rebit/web/roof.test.mjs checks that the inlined maths is roof.mjs.
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, rmSync, statSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { tmpdir } from "node:os";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "../..");
const out = join(root, "print/out/artifacts/rebit-roof.html");
const UNICODES = [
  "U+0020-007E", "U+00A0-00FF", "U+0391-03C9", "U+2010-2027", "U+2032-2033", "U+2070-209F",
  "U+2190-2193", "U+2202", "U+2212", "U+2218", "U+221A", "U+2223", "U+2248", "U+2260-2265", "U+27E8-27E9",
].join(",");

export function inlineMaths(src) { return src.replace(/^export /gm, ""); }
export function inlineApp(src) { return src.replace(/^import .*\n/gm, ""); }

function build() {
  let html = readFileSync(join(here, "roof.html"), "utf8");
  const tmp = mkdtempSync(join(tmpdir(), "roof-fonts-"));
  const pyft = join(root, ".venv/bin/pyftsubset");
  html = html.replace(/url\("([^"]*design\/fonts\/web\/([^"/]+\.woff2))"\)/g, (_, rel, name) => {
    const src = resolve(here, rel), dst = join(tmp, name);
    execFileSync(pyft, [src, `--unicodes=${UNICODES}`, "--layout-features=*", "--flavor=woff2", `--output-file=${dst}`]);
    return `url("data:font/woff2;base64,${readFileSync(dst).toString("base64")}")`;
  });
  rmSync(tmp, { recursive: true, force: true });

  const maths = inlineMaths(readFileSync(join(here, "js/roof.mjs"), "utf8"));
  const app = inlineApp(readFileSync(join(here, "js/app.mjs"), "utf8"));
  const code = `${maths}\n${app}`;
  if (/<\/script/i.test(code)) throw new Error("build: a script contains </script");
  const tag = '<script type="module" src="js/app.mjs"></script>';
  if (!html.includes(tag)) throw new Error("build: roof.html no longer loads js/app.mjs as expected");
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

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) build();
