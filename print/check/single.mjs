#!/usr/bin/env node
// print/check/single.mjs — checks a single-file page against the contract of waves/wave-04.md
// ("The single-file pages"), mechanically. Exit status 1 if any rule fails.
//
//   node print/check/single.mjs <file.html> …        (default: every print/out/artifacts/*.html)
//
// Rules, each reported by number:
//   1 one file, under 16 MB
//   2 a <title> of two to four words
//   3 no external resource: every src/href/url()/@import is a fragment (#…) or a data: URI; scripts
//     inline, or from cdnjs.cloudflare.com, cdn.jsdelivr.net/npm/ or unpkg.com with an exact
//     version; stylesheets only from fonts.googleapis.com; and, loaded in Chromium, the page makes
//     no request but to itself and data:
//   4 every colour is a custom property on :root: no colour literal (#hex, rgb(), hsl(), a named
//     colour) in any other declaration, style attribute or SVG presentation attribute
//   5 dark mode: @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {…} } and
//     :root[data-theme="dark"] {…}, each redefining every colour property of the light :root
//   6 an explicit background on body (in the CSS, and computed: not transparent), and it changes
//     in dark mode
//   7 phone width (360 px and 390 px): no sideways scroll, and the text keeps a gutter of 16 px
//   8 no font fell back: every face in use is loaded from the page
//   9 every link resolves inside the file: an href is #id of an element of the page, or an
//     absolute address (https:, mailto:); a relative link (nodes.html#x, #missing) fails

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { chromium } from 'playwright';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PRINT = path.resolve(HERE, '..');
let files = process.argv.slice(2).filter((a) => !a.startsWith('--'));
if (!files.length) {
	const dir = path.join(PRINT, 'out', 'artifacts');
	files = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.html')).map((f) => path.join(dir, f)) : [];
}
if (!files.length) { console.error('single.mjs: no file to check'); process.exit(2); }

const CDN = /^https:\/\/(cdnjs\.cloudflare\.com\/ajax\/libs\/[^/]+\/\d+\.\d+\.\d+\/|cdn\.jsdelivr\.net\/npm\/[^/@]+(?:\/[^/@]+)?@\d+\.\d+\.\d+\/|unpkg\.com\/[^/@]+(?:\/[^/@]+)?@\d+\.\d+\.\d+\/)/;
const FONTS_CSS = /^https:\/\/fonts\.googleapis\.com\/css2?\?/;
const NAMED = 'black|white|red|green|blue|yellow|orange|purple|gray|grey|silver|maroon|navy|teal|olive|lime|aqua|fuchsia|pink|brown|gold|beige|ivory|tan|khaki|crimson|indigo|violet|cyan|magenta|coral|salmon|tomato|orchid|plum|lavender|linen|wheat|snow|azure|chocolate|sienna|peru|firebrick|darkred|darkblue|darkgreen|lightgray|lightgrey|darkgray|darkgrey|whitesmoke|ghostwhite|floralwhite|oldlace|seashell|mintcream|honeydew|aliceblue';
const COLOUR_LIT = new RegExp(`#[0-9a-fA-F]{3,8}\\b|\\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color)\\(|\\b(?:${NAMED})\\b`, 'i');
const COLOUR_PROPS = /^(color|background(-color)?|border(-(top|right|bottom|left|block|inline)(-(start|end))?)?(-color)?|outline(-color)?|fill|stroke|stop-color|flood-color|lighting-color|text-decoration(-color)?|text-emphasis-color|column-rule(-color)?|caret-color|accent-color|box-shadow|text-shadow|scrollbar-color|-webkit-text-fill-color|-webkit-text-stroke(-color)?)$/i;

// ── a small CSS reader: declarations with the chain of preludes that hold them ──────────
function stripUrls(s) { return s.replace(/url\(\s*(["'])[\s\S]*?\1\s*\)|url\([^)]*\)/g, 'url()'); }
function cssDecls(css) {
	css = css.replace(/\/\*[\s\S]*?\*\//g, '');
	const out = [];
	const stack = [];
	let buf = '';
	for (let i = 0; i < css.length; i++) {
		const c = css[i];
		if (c === '"' || c === "'") { const j = css.indexOf(c, i + 1); buf += css.slice(i, j + 1); i = j; continue; }
		if (c === '{') { stack.push(buf.trim()); buf = ''; continue; }
		if (c === ';' || c === '}') {
			const d = buf.trim();
			if (d && stack.length) {
				const k = d.indexOf(':');
				if (k > 0) out.push({ prop: d.slice(0, k).trim(), value: d.slice(k + 1).trim(), ctx: [...stack] });
			}
			buf = '';
			if (c === '}') stack.pop();
			continue;
		}
		buf += c;
	}
	return out;
}

async function check(file, browser) {
	const fails = [];
	const notes = [];
	const fail = (rule, msg) => fails.push(`rule ${rule}: ${msg}`);
	const size = fs.statSync(file).size;
	if (size >= 16 * 1024 * 1024) fail(1, `${(size / 1048576).toFixed(1)} MB (limit 16 MB)`);
	const html = fs.readFileSync(file, 'utf8');

	// 2 title
	// the page's title is the one in <head>; an SVG's <title> (a tooltip, if any is left) is not
	const head = html.match(/<head[\s>][\s\S]*?<\/head>/i)?.[0] ?? '';
	const titles = [...head.matchAll(/<title>([\s\S]*?)<\/title>/g)];
	if (titles.length !== 1) fail(2, `${titles.length} <title> elements in <head>`);
	else {
		const n = titles[0][1].trim().split(/\s+/).filter(Boolean).length;
		if (n < 2 || n > 4) fail(2, `title "${titles[0][1].trim()}" has ${n} words`);
	}

	// 3 resources, by the text
	const styles = [...html.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/g)].map((m) => m[1]);
	const css = styles.join('\n');
	for (const m of html.matchAll(/<(script|link|img|iframe|video|audio|source|object|embed|image|use|a)\b([^>]*)>/gi)) {
		const tag = m[1].toLowerCase();
		for (const a of m[2].matchAll(/\s(src|href|xlink:href|data|poster|srcset)\s*=\s*"([^"]*)"/gi)) {
			const v = a[2].trim();
			if (!v || v.startsWith('#') || v.startsWith('data:')) continue;
			if (tag === 'a') continue; // a link the reader may follow is not a resource of the page
			if (tag === 'script' && CDN.test(v)) continue;
			if (tag === 'link' && FONTS_CSS.test(v) && /rel="stylesheet"/.test(m[2])) continue;
			fail(3, `<${tag} ${a[1]}="${v.slice(0, 80)}">`);
		}
	}
	for (const m of html.matchAll(/<link\b[^>]*rel="stylesheet"[^>]*>/gi)) if (!FONTS_CSS.test(m[0].match(/href="([^"]*)"/)?.[1] ?? '')) fail(3, `stylesheet link ${m[0].slice(0, 80)}`);
	if (/@import/.test(css)) fail(3, '@import in the CSS');
	// every url() of the CSS, a quoted one read whole (a data: URI may hold url(%23a) of its own)
	for (const m of css.matchAll(/url\(\s*(?:"([^"]*)"|'([^']*)'|([^)"']*))\s*\)/g)) {
		const u = (m[1] ?? m[2] ?? m[3] ?? '').trim();
		if (!/^(data:|#)/.test(u)) fail(3, `url(${u.slice(0, 60)}) in the CSS`);
	}
	for (const m of html.matchAll(/\sstyle="([^"]*)"/g)) for (const u of m[1].matchAll(/url\(\s*['"]?([^'")]+)/g)) if (!/^(data:|#)/.test(u[1].trim())) fail(3, `url(${u[1]}) in a style attribute`);

	// 9 links
	{
		const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));
		let bad9 = 0;
		for (const m of html.matchAll(/<a\b[^>]*\shref="([^"]*)"/gi)) {
			const h = m[1];
			if (/^[a-z][a-z0-9+.-]*:/i.test(h)) continue;
			if (h.startsWith('#') && h.length > 1 && ids.has(decodeURIComponent(h.slice(1)))) continue;
			if (bad9++ < 8) fail(9, `link href="${h.slice(0, 80)}" does not resolve inside the file`);
		}
		if (bad9 > 8) fail(9, `… and ${bad9 - 8} more such links`);
	}

	// 4 colours
	const decls = cssDecls(css);
	const lightRoot = new Set(), darkMedia = new Set(), darkAttr = new Set();
	let bad4 = 0;
	for (const d of decls) {
		const v = stripUrls(d.value);
		const sel = d.ctx[d.ctx.length - 1];
		const inMedia = d.ctx.slice(0, -1).join(' ');
		if (d.prop.startsWith('--')) {
			if (!COLOUR_LIT.test(v)) continue;
			if (/^:root$/.test(sel) && !inMedia) lightRoot.add(d.prop);
			else if (sel === ':root:not([data-theme="light"])' && /prefers-color-scheme:\s*dark/.test(inMedia)) darkMedia.add(d.prop);
			else if (sel === ':root[data-theme="dark"]' && !inMedia) darkAttr.add(d.prop);
			else if (!/^@font-face$/.test(sel)) { fail(4, `colour property ${d.prop} defined outside :root and its two dark blocks (in ${[...d.ctx].join(' › ')})`); bad4++; }
			continue;
		}
		if (/^@font-face$/.test(sel)) continue;
		if (COLOUR_LIT.test(v) && (COLOUR_PROPS.test(d.prop) || /#[0-9a-f]{3,8}\b|rgba?\(|hsla?\(/i.test(v))) {
			if (bad4++ < 12) fail(4, `${sel} { ${d.prop}: ${d.value.slice(0, 60)} }`);
		}
	}
	for (const m of html.matchAll(/\sstyle="([^"]*)"/g)) {
		for (const part of m[1].split(';')) {
			const k = part.indexOf(':');
			if (k < 0) continue;
			const prop = part.slice(0, k).trim(), v = stripUrls(part.slice(k + 1));
			if (COLOUR_PROPS.test(prop) && COLOUR_LIT.test(v) && bad4++ < 12) fail(4, `style attribute ${prop}: ${v.trim().slice(0, 40)}`);
		}
	}
	for (const m of html.matchAll(/\s(fill|stroke|stop-color|flood-color|color|bgcolor)="([^"]*)"/g)) {
		if (COLOUR_LIT.test(m[2]) && bad4++ < 12) fail(4, `attribute ${m[1]}="${m[2]}"`);
	}

	// 5 dark mode
	if (!lightRoot.size) fail(5, 'no colour custom properties on :root');
	if (!darkMedia.size) fail(5, 'no @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { … } } block with colours');
	if (!darkAttr.size) fail(5, 'no :root[data-theme="dark"] { … } block with colours');
	const missM = [...lightRoot].filter((p) => !darkMedia.has(p)), missA = [...lightRoot].filter((p) => !darkAttr.has(p));
	if (darkMedia.size && missM.length) fail(5, `not redefined under prefers-color-scheme: dark: ${missM.join(', ')}`);
	if (darkAttr.size && missA.length) fail(5, `not redefined under [data-theme="dark"]: ${missA.join(', ')}`);

	// 6 body background, in the CSS
	if (!decls.some((d) => /(^|[\s,>])body\b/.test(d.ctx[d.ctx.length - 1]) && /^background(-color)?$/.test(d.prop))) fail(6, 'no background declared on body');

	// 3, 6, 7, 8 in Chromium
	const url = pathToFileURL(path.resolve(file)).href;
	for (const [width, scheme] of [[360, 'light'], [390, 'light'], [360, 'dark'], [1280, 'light']]) {
		const ctx = await browser.newContext({ viewport: { width, height: 800 }, colorScheme: scheme });
		const page = await ctx.newPage();
		const requests = [];
		page.on('request', (r) => { const u = r.url(); if (u !== url && !u.startsWith('data:')) requests.push(u); });
		const errors = [];
		page.on('pageerror', (e) => errors.push(e.message));
		await page.goto(url, { waitUntil: 'load' });
		await page.evaluate(() => document.fonts.ready.then(() => null));
		await page.waitForTimeout(150);
		const r = await page.evaluate(() => {
			const de = document.documentElement;
			const body = getComputedStyle(document.body).backgroundColor;
			const main = document.querySelector('article.doc') ?? document.body;
			const texts = [...main.querySelectorAll('p, li, h1, h2, h3, figcaption, td, th, dd, dt')];
			let left = Infinity, right = -Infinity;
			for (const t of texts) { const b = t.getBoundingClientRect(); if (b.width) { left = Math.min(left, b.left); right = Math.max(right, b.right); } }
			const failedFonts = [...document.fonts].filter((f) => f.status === 'error').map((f) => f.family);
			return { sw: de.scrollWidth, cw: de.clientWidth, body, left, right, failedFonts, loaded: [...document.fonts].filter((f) => f.status === 'loaded').length };
		});
		if (requests.length) fail(3, `the page requested ${requests.slice(0, 5).join(', ')}`);
		if (errors.length) fail(3, `script errors: ${errors.slice(0, 3).join('; ')}`);
		if (/rgba\(0, 0, 0, 0\)|transparent/.test(r.body)) fail(6, `body background is transparent (${scheme})`);
		notes.push(`${width}px ${scheme}: body ${r.body}, scroll ${r.sw}/${r.cw}, text ${Math.round(r.left)}–${Math.round(r.right)}, ${r.loaded} faces loaded`);
		if (width < 500) {
			if (r.sw > r.cw) fail(7, `${width} px (${scheme}): the page scrolls sideways (${r.sw} > ${r.cw})`);
			if (r.left < 16 - 0.5 || r.right > width - 16 + 0.5) fail(7, `${width} px: text from ${r.left.toFixed(1)} to ${r.right.toFixed(1)} px leaves less than a 16 px gutter`);
		}
		if (r.failedFonts.length) fail(8, `faces failed to load: ${r.failedFonts.join(', ')}`);
		if (width === 360) {
			if (scheme === 'light') notes.lightBody = r.body; else if (notes.lightBody === r.body) fail(6, 'the body background is the same in dark mode');
		}
		await ctx.close();
	}
	return { fails, notes, size };
}

const browser = await chromium.launch();
let bad = 0;
for (const f of files) {
	const { fails, notes, size } = await check(f, browser);
	const name = path.relative(process.cwd(), f);
	if (fails.length) {
		bad++;
		console.log(`\x1b[31m✗ ${name}\x1b[0m (${Math.round(size / 1024)} kB)`);
		for (const x of fails) console.log(`    ${x}`);
	} else console.log(`\x1b[32m✓ ${name}\x1b[0m (${Math.round(size / 1024)} kB): rules 1–9 hold`);
	for (const n of notes) console.log(`    \x1b[2m${n}\x1b[0m`);
}
await browser.close();
process.exit(bad ? 1 : 0);
