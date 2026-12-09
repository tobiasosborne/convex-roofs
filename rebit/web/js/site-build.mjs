// site-build.mjs: builds the front page of the rebit from rebit/web/site.html, in two versions.
//
// Question: one front page that links the paper, the summary, the three pages, the film and the node volume
// (waves/wave-04.md, "Site"), (1) for reading from the repository, every link a relative path, and (2) as one
// self-contained file for publishing, every link a published address.
// Command (from the repo root):  node rebit/web/build.mjs site
// Writes:  print/out/site/index.html   and   print/out/artifacts/rebit-site.html
// Reads:   rebit/web/site.html, js/site.mjs, the house fonts, rebit/figures/png/roof-hull-*.png, and from
//          print/out/ the film, its captions and the PDFs (their page counts are read with pdfinfo, the
//          film's length with ffprobe: no count is typed by hand).

// ── The published addresses. The paper is not yet published: when it is, put its address here. ──────────
export const PAPER = "https://claude.ai/artifact/XxZ1GFa3TXT2d3dbvLXH85"; // the published paper
export const PUBLISHED = {
  summary: "https://claude.ai/artifact/8GWao67ubH1gLeCg7gHtVx",
  roof: "https://claude.ai/artifact/SpGhMRVxyyhJLW1aBAGqq7",
  bosons: "https://claude.ai/artifact/KpJLq4rJJc8bATinKoCyxR",
  cooling: "https://claude.ai/artifact/DZ6dgAcKhUveh9xaKaY5xg",
};
// ── The same things in the repository, relative to print/out/site/. ──────────────────────────────────────
export const LOCAL = {
  summary: "../artifacts/rebit-summary.html",
  "summary.pdf": "../rebit-summary.pdf",
  roof: "../artifacts/rebit-roof.html",
  bosons: "../artifacts/rebit-bosons.html",
  cooling: "../artifacts/rebit-cooling.html",
  paper: "../artifacts/rebit-paper.html",
  "paper.html": "../artifacts/rebit-paper.html",
  "paper.pdf": "../rebit-paper.pdf",
  nodes: "../nodes-rb.pdf",
  "film.full": "../rebit-film.mp4",
  "film.vtt": "../rebit-film.vtt",
};
const FILM_SMALL = "print/out/rebit-film-small.mp4"; // the copy embedded in the published file
const FILM_LIMIT = 4 * 1024 * 1024;                  // embedded only under this size; else a still and a sentence
const POSTER_AT = 70;                                // seconds: the disc cut into a triangle and chords, no caption burnt in

import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, rmSync, statSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { tmpdir } from "node:os";

const web = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const root = resolve(web, "../..");
const OUT_LOCAL = join(root, "print/out/site/index.html");
const OUT_SINGLE = join(root, "print/out/artifacts/rebit-site.html");
const UNICODES = [
  "U+0020-007E", "U+00A0-00FF", "U+0391-03C9", "U+2009", "U+200A", "U+202F", "U+2010-2027", "U+2032-2033",
  "U+2190-2193", "U+2212", "U+27E8-27E9",
].join(",");

const b64 = (buf) => Buffer.from(buf).toString("base64");
const run = (cmd, args) => execFileSync(cmd, args, { encoding: "utf8" });
const pdfPages = (rel) => {
  const m = run("pdfinfo", [join(root, rel)]).match(/^Pages:\s+(\d+)/m);
  if (!m) throw new Error(`site: no page count for ${rel}`);
  return Number(m[1]);
};
const seconds = (rel) => Number(run("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", join(root, rel)]).trim());
const minsec = (s) => `${Math.floor(Math.round(s) / 60)}:${String(Math.round(s) % 60).padStart(2, "0")}`;

// keep one block of each pair; the inner pair (paper/nopaper) first, as it sits inside published
function blocks(html, keep) {
  for (const [a, b] of [["paper", "nopaper"], ["local", "published"]]) {
    html = html.replace(new RegExp(`<!--(${a}|${b})-->([\\s\\S]*?)<!--/\\1-->`, "g"), (_, k, body) => (keep.has(k) ? body : ""));
  }
  return html;
}
function fill(html, slots) {
  html = html.replace(/\{\{([a-z.]+)\}\}/g, (all, k) => {
    if (!(k in slots)) throw new Error(`site: no value for {{${k}}}`);
    return slots[k];
  });
  return html;
}

export function buildSite() {
  let src = readFileSync(join(web, "site.html"), "utf8");
  const tmp = mkdtempSync(join(tmpdir(), "roof-site-"));
  try {
    // fonts, subset to what the page can show, and the figure: inline in both versions
    const pyft = join(root, ".venv/bin/pyftsubset");
    src = src.replace(/url\("([^"]*design\/fonts\/web\/([^"/]+\.woff2))"\)/g, (_, rel, name) => {
      const dst = join(tmp, name);
      execFileSync(pyft, [resolve(web, rel), `--unicodes=${UNICODES}`, "--layout-features=*", "--flavor=woff2", `--output-file=${dst}`]);
      return `url("data:font/woff2;base64,${b64(readFileSync(dst))}")`;
    });
    src = src.replace(/src="(\.\.\/figures\/png\/[^"]+\.png)"/g, (_, rel) => `src="data:image/png;base64,${b64(readFileSync(resolve(web, rel)))}"`);
    // the script
    const tag = '<script type="module" src="js/site.mjs"></script>';
    if (!src.includes(tag)) throw new Error("site: site.html no longer loads js/site.mjs as expected");
    const code = readFileSync(join(web, "js/site.mjs"), "utf8");
    if (/<\/script/i.test(code)) throw new Error("site: the script contains </script");
    src = src.replace(tag, () => `<script type="module">\n${code}</script>`);

    // the film: its length, a still, the captions
    const full = seconds("print/out/rebit-film.mp4"), small = seconds(FILM_SMALL);
    if (Math.abs(full - small) > 0.5) throw new Error(`site: the two films differ in length (${full} s, ${small} s)`);
    const poster = join(tmp, "poster.jpg");
    execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", String(POSTER_AT), "-i", join(root, FILM_SMALL), "-frames:v", "1", "-vf", "scale=960:-2", "-q:v", "5", poster]);
    const posterURI = `data:image/jpeg;base64,${b64(readFileSync(poster))}`;
    const trackURI = `data:text/vtt;base64,${b64(readFileSync(join(root, "print/out/rebit-film.vtt")))}`;
    const common = {
      "film.length": minsec(full),
      "film.poster": posterURI,
      "film.track": trackURI,
      "pages.paper": String(pdfPages("print/out/rebit-paper.pdf")),
      "pages.summary": String(pdfPages("print/out/rebit-summary.pdf")),
      "pages.nodes": String(pdfPages("print/out/nodes-rb.pdf")),
    };

    // (1) for the repository: relative links, the full film by reference (captions inline, since a browser
    //     will not load a caption file beside a page opened from disk)
    const local = fill(blocks(src, new Set(["local", "paper"])), { ...common, ...LOCAL, "film.src": LOCAL["film.full"] });
    mkdirSync(dirname(OUT_LOCAL), { recursive: true });
    writeFileSync(OUT_LOCAL, local);

    // (2) one file: published addresses, the small film inline if it is small enough
    let single = blocks(src, new Set(["published", PAPER ? "paper" : "nopaper"]));
    const filmBytes = statSync(join(root, FILM_SMALL)).size;
    if (filmBytes >= FILM_LIMIT) {
      single = single.replace(/<video[\s\S]*?<\/video>/, `<img src="{{film.poster}}" width="960" height="540" alt="A still of the film: the disc cut into a triangle and chords.">
              <p>The film (${(filmBytes / 1048576).toFixed(1)} MB) is too large to include here; it is in the repository as <code>print/out/rebit-film.mp4</code>.</p>`);
    }
    single = fill(single, { ...common, ...PUBLISHED, paper: PAPER ?? "", "film.src": `data:video/mp4;base64,${b64(readFileSync(join(root, FILM_SMALL)))}` });
    // the contract: nothing external but the links themselves
    const allowed = new Set([...Object.values(PUBLISHED), ...(PAPER ? [PAPER] : [])]);
    for (const m of single.matchAll(/<(\w+)\b[^>]*?\s(?:src|href|poster)="([^"]*)"/g)) {
      const [, el, v] = m;
      if (v.startsWith("data:") || v.startsWith("#")) continue;
      if (el === "a" && allowed.has(v)) continue;
      throw new Error(`site: <${el}> refers to ${v.slice(0, 80)}`);
    }
    if (/url\("(?!data:)/.test(single)) throw new Error("site: a url() that is not data:");
    mkdirSync(dirname(OUT_SINGLE), { recursive: true });
    writeFileSync(OUT_SINGLE, single);

    for (const [out, html] of [[OUT_LOCAL, local], [OUT_SINGLE, single]]) {
      if (/\{\{|<!--\/?(local|published|paper|nopaper)-->/.test(html)) throw new Error(`site: ${out} has an unfilled slot or block`);
      const size = statSync(out).size;
      if (size > 16 * 1024 * 1024) throw new Error(`site: ${out} is ${size} bytes, over 16 MB`);
      console.log(`wrote ${out} (${(size / 1024).toFixed(0)} KiB)`);
    }
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
}
