#!/usr/bin/env node
// print/single.mjs — one document as ONE self-contained HTML file, for the advisor to publish.
//
//   node print/single.mjs <doc> [--no-subset]      → print/out/artifacts/<doc>.html
//
// Input: the renderer's print/build/print/<doc>.html (run the renderer first; bin/roofs-pdf
// --single does both). The page is the web reading of the document (print/styles/screen.css, not
// print.css), built to the contract of waves/wave-04.md "The single-file pages":
//   - one file: the stylesheets inlined (@import resolved), the house fonts inlined as WOFF2 data
//     (the text faces subset to the page's characters by print/subset_fonts.py; the maths face
//     whole), the figures already inline SVG, the two scripts (theme toggle, eqtags.js) inline;
//   - <title> of two to four words: the front matter's `pagetitle`, else the short title;
//   - every colour a custom property on :root, redefined for dark under
//     @media (prefers-color-scheme: dark) :root:not([data-theme="light"]) and :root[data-theme="dark"]
//     (print/styles/tokens.css already is so; figures use var(--…) by render.mjs);
//   - an explicit body background; usable at phone width (screen.css: 16 px gutter at least).
// It is checked by print/check/single.mjs (run by bin/roofs-pdf --single); this script only builds.
//
// Hooks for later (print/FORMAT.md "Figures"): a figure with data-web (an interactive page) or
// data-film (a film) is shown here as its static picture; swapping in the live page or the video
// player is phase 2.

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '..');
const BUILD = path.join(HERE, 'build');
const STYLES = path.join(HERE, 'styles');
const FONTS = path.join(REPO, 'design', 'fonts', 'web');
const OUT = path.join(HERE, 'out', 'artifacts');

const args = process.argv.slice(2);
const doc = args.find((a) => !a.startsWith('--'));
const subsetFonts = !args.includes('--no-subset');
if (!doc) { console.error('usage: node print/single.mjs <doc> [--no-subset]'); process.exit(2); }
const fail = (m) => { console.error(`✗ single ${doc}: ${m}`); process.exit(1); };

const src = path.join(BUILD, 'print', `${doc}.html`);
if (!fs.existsSync(src)) fail(`${path.relative(REPO, src)} does not exist (run node print/render/render.mjs --doc ${doc})`);
const page = fs.readFileSync(src, 'utf8');
const article = page.match(/<article\b[\s\S]*<\/article>/)?.[0];
if (!article) fail('no <article> in the rendered page');

// ── the title: two to four words ─────────────────────────────────────────────────────
function frontMatterValue(key) {
	const m = article.match(/data-source="([^"]+)"/);
	if (!m) return null;
	const file = path.join(REPO, m[1]);
	if (!fs.existsSync(file)) return null;
	const fm = fs.readFileSync(file, 'utf8').match(/^---\n([\s\S]*?)\n---/)?.[1] ?? '';
	const v = fm.match(new RegExp(`^${key}:\\s*(.+)$`, 'm'))?.[1]?.trim();
	return v ? v.replace(/^"(.*)"$/, '$1').replace(/^'(.*)'$/, '$1') : null;
}
const shorttitle = article.match(/data-shorttitle="([^"]*)"/)?.[1] ?? '';
const title = (frontMatterValue('pagetitle') ?? shorttitle).replace(/&amp;/g, '&');
// an optional description for the artifact host's search (front matter `pagesearch:`), set right after the title
const pagesearch = frontMatterValue('pagesearch');
const words = title.trim().split(/\s+/).length;
if (words < 2 || words > 4) fail(`the page title "${title}" has ${words} words; give the source a \`pagetitle:\` of two to four words`);

// ── CSS: screen.css with its imports, fonts as data ──────────────────────────────────
function inlineCss(file, seen = new Set()) {
	if (seen.has(file)) return '';
	seen.add(file);
	let css = fs.readFileSync(file, 'utf8');
	css = css.replace(/@import\s+url\(\s*["']?([^"')]+)["']?\s*\)\s*;/g, (_, f) => inlineCss(path.resolve(path.dirname(file), f), seen));
	return css;
}
let css = inlineCss(path.join(STYLES, 'screen.css'));
const fontFiles = [...new Set([...css.matchAll(/url\(\s*["']?\.\.\/fonts\/([^"')]+\.woff2)["']?\s*\)/g)].map((m) => m[1]))];
const work = path.join(HERE, '.work', doc, 'single');
fs.rmSync(work, { recursive: true, force: true });
fs.mkdirSync(work, { recursive: true });
const fontData = new Map();
const isMath = (f) => /math/i.test(f);
if (subsetFonts) {
	const chars = path.join(work, 'chars.txt');
	// every character the page can show: its text (entities decoded) and the CSS's generated text
	const text = article.replace(/<[^>]+>/g, ' ').replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
		.replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(+d)).replace(/&nbsp;/g, ' ').replace(/&[a-z]+;/g, ' ');
	const generated = [...css.matchAll(/content:\s*"([^"]*)"/g)].map((m) => m[1]).join(' ');
	fs.writeFileSync(chars, text + generated + 'LightDarkSwitchtothemeConvexroofs');
	const text_faces = fontFiles.filter((f) => !isMath(f)).map((f) => path.join(FONTS, f));
	const out = execFileSync(path.join(REPO, '.venv', 'bin', 'python'), [path.join(HERE, 'subset_fonts.py'), chars, work, ...text_faces], { encoding: 'utf8' });
	for (const l of out.trim().split('\n')) { const [n] = l.split('\t'); fontData.set(n, fs.readFileSync(path.join(work, n))); }
}
for (const f of fontFiles) if (!fontData.has(f)) fontData.set(f, fs.readFileSync(path.join(FONTS, f)));
css = css.replace(/url\(\s*["']?\.\.\/fonts\/([^"')]+\.woff2)["']?\s*\)/g, (_, f) => `url("data:font/woff2;base64,${fontData.get(f).toString('base64')}")`);
css = css.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\n{2,}/g, '\n');

// ── the page ─────────────────────────────────────────────────────────────────────────
const toggle = `(function () {
  var root = document.documentElement, key = "roofs-theme";
  try { var saved = localStorage.getItem(key); if (saved === "light" || saved === "dark") root.setAttribute("data-theme", saved); } catch (e) {}
  function dark() { var t = root.getAttribute("data-theme"); return t ? t === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches; }
  function label(b) { var d = dark(); b.textContent = d ? "Light" : "Dark"; b.setAttribute("aria-label", d ? "Switch to the light theme" : "Switch to the dark theme"); }
  document.addEventListener("DOMContentLoaded", function () {
    var b = document.querySelector(".theme-toggle");
    if (b) { b.hidden = false; label(b); b.addEventListener("click", function () {
      var next = dark() ? "light" : "dark"; root.setAttribute("data-theme", next);
      try { localStorage.setItem(key, next); } catch (e) {} label(b); }); }
    if (window.roofsSpreadTags) { window.roofsSpreadTags(document); var t; window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(function () { window.roofsSpreadTags(document); }, 100); }); }
  });
})();`;
const eqtags = fs.readFileSync(path.join(HERE, 'render', 'eqtags.js'), 'utf8').replace(/^\/\/.*\n/gm, '');
// hooks (FORMAT.md "Figures"): a figure's data-web / data-film / data-url travel in the markup;
// the live page or the film player replaces the picture here in phase 2, not yet
// links: the page is one file, so a link may only point inside it (#id of an element here) or
// be an absolute address. A link to another document of the project (nodes.html#rf-duality,
// dictionary.html#…), or to an id this page lacks, keeps its text and its class and loses its
// href: <a class="ref ref-node" href="nodes.html#x">x</a> → <span class="ref ref-node">x</span>.
const ids = new Set([...article.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));
let unlinked = 0;
const body = article.replace(/<a\b([^>]*)>([\s\S]*?)<\/a>/g, (all, attrs, inner) => {
	const href = attrs.match(/\shref="([^"]*)"/)?.[1];
	if (href === undefined) return all;
	if (/^[a-z][a-z0-9+.-]*:/i.test(href)) return all;                       // https:, mailto:, …
	if (href.startsWith('#') && ids.has(decodeURIComponent(href.slice(1)))) return all;
	unlinked++;
	return `<span${attrs.replace(/\s(href|target|rel)="[^"]*"/g, '')}>${inner}</span>`;
});
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const html = `<!doctype html>
<html lang="en" data-direction="series">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="generator" content="convex-roofs print/single.mjs (pandoc, Temml, inline SVG)">
<title>${esc(title)}</title>${pagesearch ? `\n<meta name="claude:search" content="${esc(pagesearch).replace(/"/g, '&quot;')}">` : ''}
<style>
${css}
html, body { margin: 0; }
body { background: var(--c-paper); color: var(--c-ink); }
.site-main { overflow-wrap: anywhere; }
.doc figure.figure .figure-art { overflow-x: auto; }
</style>
<script>
${eqtags}
${toggle}
</script>
</head>
<body class="site">
<header class="site-head">
<span class="site-name">Convex roofs</span>
<button class="theme-toggle" type="button" hidden>Dark</button>
</header>
<main class="site-main">
${body}
</main>
</body>
</html>
`;
fs.mkdirSync(OUT, { recursive: true });
const out = path.join(OUT, `${doc}.html`);
fs.writeFileSync(out, html);
const kb = Math.round(fs.statSync(out).size / 1024);
console.log(`single ${doc}: wrote ${path.relative(process.cwd(), out)} (${kb} kB, title "${title}", ${fontFiles.length} faces${subsetFonts ? ', text faces subset' : ''}${unlinked ? `, ${unlinked} link(s) to other documents kept as text` : ''})`);
