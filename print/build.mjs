#!/usr/bin/env node
// print/build.mjs — the PDFs of convex-roofs, from the HTML of print/build/print/<doc>.html.
// Adapted from ~/Projects/PicoGPT.jl/print/build.mjs (one renderer: HTML → Paged.js → Chromium → PDF).
//
//   node print/build.mjs <doc> …          dictionary | nodes | summary | plan | overview |
//                                         rebit-paper | rebit-summary | algorithm-summary |
//                                         manycopy-paper | native-fixture
//   node print/build.mjs --all            every document whose HTML exists (overview only if it does)
//
// Flags: --proof (page PNGs + contact sheet)  --strict (warnings fail)  --keep-open
//        --root=DIR (default print/build: serves DIR, opens DIR/print/<doc>.html)
//        --out=DIR (default print/out)  --work=DIR (default print/.work)
//
// Steps per document:
//   1. Serve the build directory on a throwaway localhost port.
//   2. Chromium (Playwright's, from ~/.cache/ms-playwright) opens /print/<doc>.html, waits for its
//      fonts, injects Paged.js 0.4.3 and paginate.js, and runs the Previewer on the page's own HTML
//      and CSS. Passes repeat (fresh page load) until cross-reference page numbers and the
//      reductions of too-wide displays stop changing.
//   3. Checks. Errors always fail (exit status 1); warnings go to .work/<doc>/report.json and
//      fail under --strict.
//   4. page.pdf (CSS page size); pdf-lib adds the outline, metadata, PageMode /UseOutlines.
//   5. pdffonts: every face embedded, and every face one of the house faces (no fallback).
//   6. --proof: pdftoppm (110 dpi) pages, ImageMagick contact sheet (spreads, 8 pages a row).

import { spawnSync, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';
import { PDFDict, PDFDocument, PDFName, PDFNumber, PDFNull, PDFHexString, PDFString } from 'pdf-lib';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '..');
const args = process.argv.slice(2);
const flag = (f) => args.includes(`--${f}`);
const opt = (k, d) => args.find((a) => a.startsWith(`--${k}=`))?.split('=').slice(1).join('=') ?? d;
const BUILD = path.resolve(opt('root', path.join(HERE, 'build')));
const OUTDIR = path.resolve(opt('out', path.join(HERE, 'out')));
const WORKDIR = path.resolve(opt('work', path.join(HERE, '.work')));
const STRICT = flag('strict');
const TOLERANT = flag('tolerant'); // proofs while sources are in flux: unresolved references and Temml errors become warnings
const DOCS = ['dictionary', 'nodes', 'summary', 'plan', 'overview', 'rebit-paper', 'rebit-summary', 'algorithm-summary', 'manycopy-paper', 'book-notes'];
const OPTIONAL = new Set(['overview', 'rebit-paper', 'rebit-summary', 'algorithm-summary', 'manycopy-paper', 'book-notes']); // built by --all only if their HTML exists
const PROJECT = 'Convex roofs';

const t0 = Date.now();
const log = (...m) => console.log(`\x1b[2m[pdf ${((Date.now() - t0) / 1000).toFixed(1).padStart(6)}s]\x1b[0m`, ...m);
class BuildError extends Error {}
const rel = (p) => path.relative(process.cwd(), p) || p;

// ── which documents ───────────────────────────────────────────────────────────────
let docs = args.filter((a) => !a.startsWith('--'));
if (flag('all')) {
	docs = DOCS.filter((d) => !OPTIONAL.has(d) || fs.existsSync(path.join(BUILD, 'print', `${d}.html`)));
}
if (!docs.length) {
	console.error('usage: node print/build.mjs <doc>… | --all [--proof] [--strict] [--keep-open] [--root=DIR] [--out=DIR]');
	process.exit(2);
}
if (docs.includes('nodes')) {
	const file = path.join(BUILD, 'print', 'nodes.report.json');
	const families = fs.existsSync(file) && JSON.parse(fs.readFileSync(file, 'utf8')).families;
	if (families?.length) docs = docs.flatMap((d) => d === 'nodes' ? families : [d]);
}
docs = [...new Set(docs)];
if (flag('list')) { console.log(docs.join('\n')); process.exit(0); }

// ── serve ─────────────────────────────────────────────────────────────────────────
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.otf': 'font/otf' };
function serve(dir) {
	const server = http.createServer((req, res) => {
		const u = decodeURIComponent(new URL(req.url, 'http://x').pathname);
		let f = path.join(dir, path.normalize(u).replace(/^(\.\.[/\\])+/, ''));
		if (!f.startsWith(dir)) { res.writeHead(403).end(); return; }
		if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
		if (!fs.existsSync(f)) { res.writeHead(404).end('not found'); return; }
		res.writeHead(200, { 'content-type': MIME[path.extname(f)] ?? 'application/octet-stream', 'cache-control': 'no-store' });
		fs.createReadStream(f).pipe(res);
	});
	return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve(server)));
}

// ── paginate one document ─────────────────────────────────────────────────────────
async function paginate(browser, base, doc, ctx) {
	const context = await browser.newContext({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: 1, colorScheme: 'light', reducedMotion: 'reduce', locale: 'en-GB' });
	const page = await context.newPage();
	const errors = [];
	const consoleLines = [];
	page.on('pageerror', (e) => errors.push(`page error: ${e.message}`));
	page.on('console', (m) => {
		const t = m.text();
		if (m.type() === 'error') errors.push(/Layout repeated/.test(t) ? `Paged.js layout loop: ${t}` : `console error: ${t}`);
		else if (m.type() === 'warning') consoleLines.push(t);
	});
	page.on('requestfailed', (r) => errors.push(`request failed: ${r.url()} (${r.failure()?.errorText})`));
	page.on('response', (r) => { if (r.status() >= 400) errors.push(`HTTP ${r.status()}: ${r.url()}`); });

	const pass = async (opts, k) => {
		errors.length = 0;
		consoleLines.length = 0;
		await page.goto(`${base}/print/${doc}.html`, { waitUntil: 'load', timeout: 120000 });
		await page.evaluate(() => document.fonts.ready.then(() => null));
		if (errors.length) throw new BuildError(`the page reported errors before pagination:\n  ${errors.join('\n  ')}`);
		await page.addScriptTag({ path: path.join(HERE, 'node_modules', 'pagedjs', 'dist', 'paged.js') });
		await page.addScriptTag({ path: path.join(HERE, 'render', 'eqtags.js') });
		await page.addScriptTag({ path: path.join(HERE, 'paginate.js') });
		const r = await page.evaluate((o) => window.__roofsPaginate(o), { ...opts, tolerant: TOLERANT });
		if (r.error) throw new BuildError(r.error);
		if (!r.pages) throw new BuildError('Paged.js produced no pages.');
		if (errors.length) throw new BuildError(`errors during pagination:\n  ${errors.join('\n  ')}`);
		log(`${doc}: pass ${k}: ${r.pages} pages in ${(r.ms / 1000).toFixed(1)} s${Object.keys(r.defer ?? {}).length ? `; floats ${JSON.stringify(r.defer)}` : ''}`);
		r.passes = k;
		return r;
	};
	// a reference earns a page number when its target is on another spread (page 1 is a recto)
	const spread = (p) => Math.floor(p / 2);
	const decide = (x) => Object.fromEntries(Object.entries(x).filter(([, v]) => v.target && spread(v.page) !== spread(v.target)).map(([k, v]) => [k, String(v.target)]));
	const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
	let opts = { xpages: {}, scales: {}, defer: {}, promote: [] };
	const seen = new Set([JSON.stringify(opts)]);
	let result = await pass(opts, 1);
	for (let k = 2; ; k++) {
		const next = { xpages: decide(result.xrefs), scales: result.scales, defer: result.defer ?? {}, promote: result.promote };
		if (same(next, opts)) break;
		const state = JSON.stringify(next);
		if (seen.has(state)) throw new BuildError(`page references, display sizes or figures repeat a previous layout at pass ${k}`);
		seen.add(state);
		opts = next;
		result = await pass(opts, k);
	}
	// Paged.js notes ("Unable to layout item") — whether anything was lost is the audit's job
	for (const l of consoleLines) ctx.note(`paged.js: ${l.slice(0, 200)}`);
	const d = result.diagnostics;
	for (const w of d.warnings) ctx.warn(w);
	for (const e of d.errors) ctx.error(e);
	for (const n of d.notes ?? []) ctx.note(n);
	for (const n of ctx.notes) if (!/^paged\.js:/.test(n)) log(`${doc}: ${n}`);
	// a display too wide even at 85 % in the margin: the build fails and names its source line
	for (const dsp of result.displays) if (dsp.fail) ctx.error(`${sourceLine(dsp)}: display ${dsp.id} on p. ${dsp.page} is too wide even in the margin: it would have to be set at ${dsp.need} % (the least allowed is 85 %); break it in the source: ${dsp.tex.slice(0, 80)}`);
	if (ctx.errors.length) {
		// --keep-failed: the pages as they came out, to look at (never in print/out/). Not by
		// default: printing costs as much memory as the layout, and the node collection is near
		// bin/light's 6 GB
		let kept = '';
		if (flag('keep-failed')) {
			const failed = path.join(WORKDIR, doc, `${doc}.failed.pdf`);
			fs.mkdirSync(path.dirname(failed), { recursive: true });
			fs.writeFileSync(failed, await page.pdf({ preferCSSPageSize: true, printBackground: true, tagged: true, outline: false, displayHeaderFooter: false }));
			kept = ` (the pages: ${rel(failed)})`;
		}
		throw new BuildError(`layout errors${kept}:\n  ${ctx.errors.join('\n  ')}`);
	}
	// Chromium only exports destinations used by a link on this page. Sibling volumes
	// can cite a node or equation that has no incoming link in its own volume.
	if (doc.startsWith('nodes-')) {
		result.destinations = await page.evaluate(() => {
			const dests = [];
			for (const el of document.querySelectorAll('.pagedjs_pages section.node[id], .pagedjs_pages section.node [id]')) {
				if (el.closest('svg') || el.dataset.splitFrom) continue;
				const pg = el.closest('.pagedjs_page');
				dests.push([el.id, +pg.dataset.pageNumber - 1, el.getBoundingClientRect().top - pg.getBoundingClientRect().top]);
			}
			return dests;
		});
	}
	const raw = await page.pdf({ preferCSSPageSize: true, printBackground: true, tagged: true, outline: false, displayHeaderFooter: false });
	if (flag('keep-open')) { log('--keep-open: browser left running; Ctrl-C to quit'); await new Promise(() => {}); }
	await context.close();
	return { raw, result, opts };
}

// ── pdf-lib: outline and metadata ───────────────────────────────────────────────────
async function finish(raw, result, outFile, base) {
	const pdf = await PDFDocument.load(raw, { updateMetadata: false });
	const pages = pdf.getPages();
	if (pages.length !== result.pages) throw new BuildError(`Chromium printed ${pages.length} pages but Paged.js laid out ${result.pages} (a page box overflows the sheet).`);
	const { height: H } = pages[0].getSize();
	const ctx = pdf.context;
	if (result.destinations) {
		const key = PDFName.of('Dests');
		const dests = pdf.catalog.lookupMaybe(key, PDFDict) ?? ctx.obj({});
		for (const [id, page, y] of result.destinations) {
			const name = PDFName.of(id);
			if (!dests.has(name)) dests.set(name, ctx.obj([pages[page].ref, 'XYZ', PDFNull, Math.max(0, Math.min(H, H - y * 0.75)), PDFNull]));
		}
		pdf.catalog.set(key, dests);
		// A PDF reader can follow a relative GoToR action with the volumes side by side.
		const prefix = base + '/print/';
		for (const page of pages) for (const ref of page.node.Annots()?.asArray() ?? []) {
			const annotation = ctx.lookup(ref, PDFDict);
			const action = annotation.lookupMaybe(PDFName.of('A'), PDFDict);
			const uri = action?.get(PDFName.of('URI'))?.decodeText?.();
			if (!uri?.startsWith(prefix)) continue;
			const match = /^(nodes-[a-z0-9]+)\.html#(.+)$/.exec(uri.slice(prefix.length));
			if (match) annotation.set(PDFName.of('A'), ctx.obj({
				S: 'GoToR', F: PDFString.of(match[1] + '.pdf'), D: PDFName.of(decodeURIComponent(match[2])),
			}));
		}
	}
	const outlinesRef = ctx.nextRef();
	const make = (items, parentRef) => {
		const refs = items.map(() => ctx.nextRef());
		items.forEach((it, k) => {
			const top = H - it.y * 0.75; // CSS px from the page top → PDF points from the bottom
			const dict = ctx.obj({
				Title: PDFHexString.fromText(it.title),
				Parent: parentRef,
				Dest: [pages[Math.min(it.page, pages.length - 1)].ref, PDFName.of('XYZ'), PDFNull, PDFNumber.of(Math.max(0, Math.min(H, top + 6))), PDFNull]
			});
			if (k > 0) dict.set(PDFName.of('Prev'), refs[k - 1]);
			if (k < items.length - 1) dict.set(PDFName.of('Next'), refs[k + 1]);
			if (it.children?.length) {
				const kids = make(it.children, refs[k]);
				dict.set(PDFName.of('First'), kids[0]);
				dict.set(PDFName.of('Last'), kids[kids.length - 1]);
				dict.set(PDFName.of('Count'), PDFNumber.of(-it.children.length)); // closed
			}
			ctx.assign(refs[k], dict);
		});
		return refs;
	};
	const tree = result.outline;
	if (tree.length) {
		const top = make(tree, outlinesRef);
		ctx.assign(outlinesRef, ctx.obj({ Type: 'Outlines', First: top[0], Last: top[top.length - 1], Count: PDFNumber.of(top.length) }));
		pdf.catalog.set(PDFName.of('Outlines'), outlinesRef);
	}
	pdf.catalog.set(PDFName.of('PageMode'), PDFName.of('UseOutlines'));
	pdf.catalog.set(PDFName.of('PageLayout'), PDFName.of('TwoPageRight'));
	pdf.catalog.set(PDFName.of('ViewerPreferences'), ctx.obj({ DisplayDocTitle: true }));
	const when = process.env.SOURCE_DATE_EPOCH ? new Date(+process.env.SOURCE_DATE_EPOCH * 1000) : new Date();
	const m = result.meta;
	pdf.setTitle(m.title || PROJECT, { showInWindowTitleBar: true });
	pdf.setSubject(`${PROJECT}: ${m.shorttitle || m.doc || ''}`.replace(/: $/, ''));
	pdf.setKeywords(['convex roof', 'entanglement', 'quantum states', 'convex analysis']);
	pdf.setCreator('print/build.mjs: HTML (pandoc, Temml), Paged.js 0.4.3, headless Chromium, pdf-lib');
	pdf.setProducer('convex-roofs print');
	pdf.setLanguage('en-GB');
	pdf.setCreationDate(when);
	pdf.setModificationDate(when);
	fs.mkdirSync(path.dirname(outFile), { recursive: true });
	fs.writeFileSync(outFile, await pdf.save({ useObjectStreams: false }));
}

// ── fonts in the written PDF ─────────────────────────────────────────────────────────
// Every face must be embedded and be a house face: a family whose file is in the build's fonts
// directory (design/fonts/web). Anything else (DejaVu, Liberation, …) is Chromium's fallback for
// a glyph or a family the stylesheet did not provide.
function houseFaces() {
	const dirs = [path.join(BUILD, 'fonts'), path.join(ROOT, 'design', 'fonts', 'web')].filter((d) => fs.existsSync(d));
	const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
	const names = new Set();
	for (const d of dirs) for (const f of fs.readdirSync(d, { recursive: true })) if (/\.(woff2?|otf|ttf)$/i.test(f)) names.add(norm(path.basename(f).replace(/[-_].*$/, '').replace(/\.\w+$/, '')));
	return [...names].filter((n) => n.length >= 4);
}
// which characters a stray face set, and where (mutool trace), so the message names the glyph
function strayChars(file, face) {
	let out;
	try { out = execFileSync('mutool', ['trace', file], { encoding: 'utf8', maxBuffer: 512 << 20, stdio: ['ignore', 'pipe', 'ignore'] }); } catch { return ''; }
	const chars = new Map();
	let page = 0, inFace = false;
	for (const line of out.split('\n')) {
		const pm = line.match(/<page number="(\d+)"/);
		if (pm) page = +pm[1];
		const sm = line.match(/<span font="([^"]+)"/);
		if (sm) inFace = sm[1].replace(/^[A-Z]{6}\+/, '') === face;
		else if (/<\/span>/.test(line)) inFace = false;
		const g = inFace && line.match(/<g unicode="([^"]*)"/);
		if (g) { const c = g[1].replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"'); if (!chars.has(c)) chars.set(c, new Set()); chars.get(c).add(page); }
	}
	if (!chars.size) return '';
	return ` for ${[...chars].slice(0, 12).map(([c, ps]) => `“${c}” U+${(c.codePointAt(0) ?? 0).toString(16).toUpperCase().padStart(4, '0')} (p. ${[...ps].slice(0, 5).join(', ')}${ps.size > 5 ? ', …' : ''})`).join(', ')}`;
}
function checkFonts(file, ctx) {
	let out;
	try { out = execFileSync('pdffonts', [file], { encoding: 'utf8' }); } catch (e) { throw new BuildError(`pdffonts failed (poppler-utils needed): ${e.message}`); }
	const rows = out.split('\n').slice(2).filter(Boolean);
	const house = houseFaces();
	const fonts = rows.map((r) => {
		const name = r.slice(0, 37).trim();
		const yn = r.slice(37).trim().split(/\s+/).filter((c) => c === 'yes' || c === 'no');
		return { name, emb: yn[0] === 'yes' };
	});
	const bad = fonts.filter((f) => !f.emb).map((f) => f.name);
	if (bad.length) ctx.error(`fonts not embedded: ${[...new Set(bad)].join(', ')}`);
	const families = [...new Set(fonts.map((f) => f.name.replace(/^[A-Z]{6}\+/, '')))].sort();
	const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
	const strays = families.filter((f) => !house.some((h) => norm(f).startsWith(h)));
	if (strays.length) ctx.error(`fallback faces in the PDF (a family or glyph the house faces do not supply): ${strays.map((f) => `${f}${strayChars(file, f)}`).join('; ')}`);
	if (!families.length) ctx.error('no fonts in the PDF');
	return families;
}

// ── proof images ───────────────────────────────────────────────────────────────────
function proof(file, doc, work) {
	const have = (b) => spawnSync('sh', ['-c', `command -v ${b}`]).status === 0;
	if (!have('pdftoppm') || !have('montage')) throw new BuildError('--proof needs pdftoppm (poppler) and montage (ImageMagick)');
	const dir = path.join(work, 'pages');
	fs.rmSync(dir, { recursive: true, force: true });
	fs.mkdirSync(dir, { recursive: true });
	execFileSync('pdftoppm', ['-r', '110', '-png', file, path.join(dir, 'p')]);
	// pdftoppm pads to the page count's digits; make the names p-NNN.png whatever the count
	for (const f of fs.readdirSync(dir)) { const m = f.match(/^p-(\d+)\.png$/); if (m) fs.renameSync(path.join(dir, f), path.join(dir, `p-${m[1].padStart(3, '0')}.png`)); }
	const tdir = path.join(work, 'thumbs');
	fs.rmSync(tdir, { recursive: true, force: true });
	fs.mkdirSync(tdir, { recursive: true });
	execFileSync('pdftoppm', ['-r', '40', '-png', file, path.join(tdir, 't')]);
	const thumbs = fs.readdirSync(tdir).filter((f) => f.endsWith('.png')).sort().map((f) => path.join(tdir, f));
	// spreads: page 1 is a recto, so one blank before it; 8 pages (4 spreads) a row
	const blank = path.join(work, 'blank.png');
	execFileSync('convert', [thumbs[0], '-fill', '#6b6e75', '-colorize', '100', blank]);
	const sheet = path.join(work, 'contact.png');
	execFileSync('montage', [blank, ...thumbs, '-tile', '8x', '-geometry', '+1+10', '-background', '#6b6e75', sheet]);
	fs.rmSync(tdir, { recursive: true, force: true });
	fs.rmSync(blank);
	fs.copyFileSync(sheet, path.join(OUTDIR, `${doc}-contact.png`));
	const first = fs.readdirSync(dir).filter((f) => f.endsWith('.png')).sort()[0];
	fs.copyFileSync(path.join(dir, first), path.join(OUTDIR, `${doc}-p001.png`));
	log(`${doc}: proof → ${rel(dir)}/ (${thumbs.length} pages), ${rel(path.join(OUTDIR, `${doc}-contact.png`))}, ${rel(path.join(OUTDIR, `${doc}-p001.png`))}`);
}

// ── the source line of a display ─────────────────────────────────────────────────────
// The display's TeX as written (its annotation) is looked up in its source file (data-source on
// the article or the node section), whitespace and \label ignored: "file:line".
function sourceLine(dsp) {
	// the display's line in the file it was rendered from; for a converted file (print/build/md/),
	// its line in the .tex the converter read (front matter `source:`), which is where it is fixed
	const find = (rel) => {
		const file = rel ? path.join(ROOT, rel) : null;
		if (!file || !fs.existsSync(file)) return null;
		const text = fs.readFileSync(file, 'utf8');
		const want = (dsp.src || '').replace(/\\label\{[^}]*\}/g, '').replace(/\s+/g, '').slice(0, 40);
		if (!want) return null;
		const map = [];
		let squeezed = '';
		for (let i = 0; i < text.length; i++) if (!/\s/.test(text[i])) { map.push(i); squeezed += text[i]; }
		const k = squeezed.indexOf(want);
		return k < 0 ? null : `${rel}:${text.slice(0, map[k]).split('\n').length}`;
	};
	const here = find(dsp.source);
	const file = dsp.source ? path.join(ROOT, dsp.source) : null;
	const orig = file && fs.existsSync(file) ? fs.readFileSync(file, 'utf8').match(/^---\n[\s\S]*?^source:\s*"?([^"\n]+)"?\s*$/m)?.[1] : null;
	if (orig && orig !== dsp.source) return find(orig) ?? `${orig} (converted: ${here ?? dsp.source})`;
	return here || dsp.source || '(source unknown)';
}

// ── one document ────────────────────────────────────────────────────────────────────
async function build(browser, base, doc) {
	const work = path.join(WORKDIR, doc);
	fs.mkdirSync(work, { recursive: true });
	// nothing of an earlier run is left to be taken for this one's
	for (const f of [`${doc}.failed.pdf`, 'pages']) fs.rmSync(path.join(work, f), { recursive: true, force: true });
	const outFile = path.join(OUTDIR, `${doc}.pdf`);
	const ctx = {
		errors: [], warnings: [], notes: [],
		error(m) { this.errors.push(m); },
		warn(m) { this.warnings.push(m); },
		note(m) { this.notes.push(m); }
	};
	const report = { doc, built: new Date().toISOString(), ok: false, pages: 0, errors: ctx.errors, warnings: ctx.warnings, notes: ctx.notes, displays: [], fonts: [] };
	const writeReport = () => fs.writeFileSync(path.join(work, 'report.json'), JSON.stringify(report, null, 1));
	try {
		if (doc === 'nodes') throw new BuildError('missing node families in nodes.report.json; rerun the renderer on nodes');
		const html = path.join(BUILD, 'print', `${doc}.html`);
		if (!fs.existsSync(html)) throw new BuildError(`${rel(html)} does not exist (run the renderer: node print/render/render.mjs --all)`);
		// the renderer's report of this document (print/render/render.mjs writes it beside the HTML,
		// and removes both before each render, so it is never older than the page): its warnings
		// are this build's warnings, its unresolved references and Temml errors its errors
		const rp = path.join(BUILD, 'print', `${doc}.report.json`);
		if (!fs.existsSync(rp)) throw new BuildError(`${rel(rp)} does not exist: the HTML was not written by the current renderer (run node print/render/render.mjs --doc ${doc})`);
		if (fs.statSync(rp).mtimeMs + 5000 < fs.statSync(html).mtimeMs) throw new BuildError(`${rel(rp)} is older than ${rel(html)}: rerun the renderer`);
		{
			const r = JSON.parse(fs.readFileSync(rp, 'utf8'));
			const unresolved = [...new Set(r.unresolved ?? [])];
			const mathErrors = r.mathErrors ?? [];
			if (unresolved.length) (TOLERANT ? ctx.warn : ctx.error).call(ctx, `${unresolved.length} unresolved reference(s) in the renderer's report ${rel(rp)}: ${unresolved.slice(0, 8).join('; ')}${unresolved.length > 8 ? '; …' : ''}`);
			if (mathErrors.length) (TOLERANT ? ctx.warn : ctx.error).call(ctx, `${mathErrors.length} Temml error(s) in the renderer's report: ${mathErrors.slice(0, 5).map((u) => (typeof u === 'string' ? u : JSON.stringify(u))).join('; ')}`);
			for (const w of r.warnings ?? []) if (!/^(.*: )?unresolved reference/.test(w) && !/Temml error \(tolerated\)/.test(w)) ctx.warn(`renderer: ${w}`);
			for (const n of r.notes ?? []) ctx.note(`renderer: ${n}`);
		}
		if (ctx.errors.length) throw new BuildError(ctx.errors.join('\n  '));
		const { raw, result, opts } = await paginate(browser, base, doc, ctx);
		report.pages = result.pages;
		report.passes = result.passes;
		report.floats = opts.defer;
		report.promoted = opts.promote;
		report.outline = result.outline;
		report.displays = result.displays;
		report.scales = opts.scales;
		report.xpages = opts.xpages;
		report.webfonts = result.fonts;
		// wide displays (DESIGN.md §6): extended into the margin, silently (OVERFLOW-html.md lists
		// them); set smaller, to no less than 85 %, with a report line; below 85 %, an error that
		// names the source line
		report.scaled = [];
		for (const dsp of result.displays) {
			const at = sourceLine(dsp);
			if (dsp.fail) continue; // failed in paginate() already
			else if (/too wide/.test(dsp.how)) ctx.error(`${at}: display ${dsp.id} on p. ${dsp.page} did not settle (${dsp.how}): ${dsp.tex.slice(0, 80)}`);
			else if (dsp.scale) {
				const message = `${at}: p. ${dsp.page}: display ${dsp.id} ${dsp.how}`;
				report.scaled.push(message);
				ctx.warn(message);
			}
		}
		const recorded = new Set(result.displays.filter(d => d.scale && d.scale === opts.scales[d.key]).map(d => d.key));
		for (const key of Object.keys(opts.scales)) if (!recorded.has(key))
			ctx.error(`missing final size report for reduced display ${key}`);
		await finish(raw, result, outFile, base);
		report.fonts = checkFonts(outFile, ctx);
		let text = '';
		try { text = execFileSync('pdftotext', [outFile, '-'], { encoding: 'utf8', maxBuffer: 64 << 20 }); } catch (e) { ctx.error(`pdftotext failed: ${e.message}`); }
		if (text.trim().length < 200) ctx.error('the PDF text layer is empty or nearly so');
		const odd = text.match(/[\uE000-\uF8FF]/g);
		if (odd) ctx.warn(`the PDF text layer has ${odd.length} private-use characters (U+${odd[0].codePointAt(0).toString(16).toUpperCase()})`);
		if (ctx.errors.length) { fs.renameSync(outFile, path.join(work, `${doc}.failed.pdf`)); throw new BuildError(ctx.errors.join('\n  ')); }
		report.kb = Math.round(fs.statSync(outFile).size / 1024);
		if (flag('proof')) proof(outFile, doc, work);
		report.ok = !(STRICT && ctx.warnings.length);
		writeReport();
		log(`${doc}: wrote ${rel(outFile)}: ${result.pages} pages, ${report.kb} kB; ${ctx.warnings.length} warning(s); fonts: ${report.fonts.join(', ')}`);
		for (const w of ctx.warnings) console.warn(`\x1b[33m  ! ${doc}: ${w}\x1b[0m`);
		if (STRICT && ctx.warnings.length) throw new BuildError(`--strict: ${ctx.warnings.length} warning(s) (list: ${rel(path.join(work, 'report.json'))})`);
		return report;
	} catch (e) {
		if (!(e instanceof BuildError)) ctx.error(`${e.message}\n${(e.stack || '').split('\n').slice(1, 5).join('\n')}`);
		else if (!ctx.errors.includes(e.message)) ctx.error(e.message);
		report.ok = false;
		writeReport();
		console.error(`\n\x1b[31m✗ ${doc}: PDF build failed:\x1b[0m ${e.message}\n  (report: ${rel(path.join(work, 'report.json'))})\n`);
		return report;
	}
}

// ── the overflow list (design/specimens/OVERFLOW.md's rule, every case) ──────────────
function overflowList(reports) {
	const lines = ['# Displays wider than the measure, HTML build', '', `Written by print/build.mjs (${new Date().toISOString().slice(0, 16)}Z) after \`bin/roofs-pdf --all\`. The rule is in`,
		'`design/specimens/OVERFLOW.md`: a display wider than its measure extends into the outer margin; one wider still is',
		'set smaller, to no less than 85 %, and reported as a warning; one that would need less fails the build.',
		'Widths in pt past the measure.', ''];
	lines.push('| document | page | display | how | past the measure (pt) | formula |', '|---|---|---|---|---|---|');
	let any = false;
	for (const r of reports) for (const d of r.displays ?? []) {
		any = true;
		lines.push(`| ${r.doc} | ${d.page} | \`${d.id}\` | ${d.how} | ${d.over} | \`${d.tex.replace(/\|/g, '\\|').replace(/`/g, "'").slice(0, 90)}${d.tex.length > 90 ? '…' : ''}\` |`);
	}
	if (!any) lines.push('| — | — | — | none | — | — |');
	lines.push('', '| document | pages | displays extended | displays reduced |', '|---|---|---|---|');
	for (const r of reports) lines.push(`| ${r.doc} | ${r.ok ? r.pages : 'failed'} | ${(r.displays ?? []).filter((d) => !d.scale).length} | ${(r.displays ?? []).filter((d) => d.scale).length} |`);
	fs.writeFileSync(path.join(OUTDIR, 'OVERFLOW-html.md'), lines.join('\n') + '\n');
}

// ── main ──────────────────────────────────────────────────────────────────────────────
fs.mkdirSync(OUTDIR, { recursive: true });
if (!fs.existsSync(BUILD)) { console.error(`✗ ${rel(BUILD)} does not exist`); process.exit(1); }
const server = await serve(BUILD);
const base = `http://127.0.0.1:${server.address().port}`;
const reports = [];
try {
	for (const doc of docs) {
		// a browser of its own for each document: its memory is returned before the next one, and
		// a crash (the memory cap of bin/light) takes only this document down
		const browser = await chromium.launch({ args: ['--font-render-hinting=none', '--disable-lcd-text'] });
		try {
			log(`${doc}: paginating ${rel(path.join(BUILD, 'print', `${doc}.html`))}…`);
			reports.push(await build(browser, base, doc));
		} finally {
			await browser.close().catch(() => {});
		}
	}
} finally {
	server.close();
}
if (flag('all')) overflowList(reports);
console.log('');
for (const r of reports) console.log(`${r.ok ? '\x1b[32m✓' : '\x1b[31m✗'} ${r.doc.padEnd(11)}\x1b[0m ${r.ok ? `${r.pages} pages  ${rel(path.join(OUTDIR, `${r.doc}.pdf`))}` : `failed (${r.errors.length} error(s), ${r.warnings.length} warning(s))`}`);
process.exit(reports.every((r) => r.ok) ? 0 : 1);
