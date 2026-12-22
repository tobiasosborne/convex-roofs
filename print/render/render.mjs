#!/usr/bin/env node
// render.mjs — house Markdown → HTML for convex-roofs (print/PLAN.md, part B).
// Adapted from PicoGPT.jl web/src/lib/server/book.js (same owner).
//
//   pandoc (+ house.lua) → HTML fragment with <tex-m>/<tex-d> markers → maths by Temml
//   (MathML, annotate: true, throwOnError: true) → <article> / <section class="node">.
//
// API (for the site, delegate F):
//   renderDoc(mdPath, opts)      -> {html, meta, toc, warnings, unresolved, mathErrors, counts}
//   renderCollection(mdDir, opts)-> {html, meta, toc, warnings, unresolved, mathErrors, counts, nodes:[…]}
//   printDocument(name, opts)    -> {html (standalone page), …}   (one print document)
//   buildAll(opts)               -> report                         (what the CLI --all does)
//
// CLI:  node print/render/render.mjs --all [--tolerant] [--md DIR] [--out DIR]
//       node print/render/render.mjs --doc <name> [--tolerant]      (or --only a,b,…: just those)
//   Each document's HTML print/build/print/<doc>.html and report <doc>.report.json are removed
//   before it is rendered, so a failed render never leaves an older page to be built.
//         <name>: nodes | dictionary | summary | plan | overview   (converted from .tex: print/build/md/)
//                 rebit-summary | rebit-paper | algorithm-summary | manycopy-paper | native-fixture     (native house Markdown: DOCS[name].src)

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import temml from 'temml';

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const PRINT = path.resolve(HERE, '..');
export const REPO = path.resolve(PRINT, '..');
export const BUILD = path.join(PRINT, 'build');
const FILTER = path.join(HERE, 'house.lua');

// ── macros: print/macros.js (delegate A), else the stub built from nodes/macros.tex ──
async function loadMacros() {
	const main = path.join(PRINT, 'macros.js');
	const file = fs.existsSync(main) ? main : path.join(HERE, 'macros-stub.js');
	const mod = await import(pathToFileURL(file).href);
	return { MACROS: mod.MACROS ?? mod.default ?? {}, source: path.relative(REPO, file) };
}
const { MACROS, source: MACRO_SOURCE } = await loadMacros();
export { MACROS, MACRO_SOURCE };

// ── the printed documents ──────────────────────────────────────────────────
// CR numbers as in design/specimens/build_print.py (CR 4 is the survey report, not printed here);
// the rebit documents take the next two (waves/wave-04.md, ruling 3).
// A document with `src` is native house Markdown (no .tex behind it): rendered from that file,
// relative to the repository; the others come from the converter's output in print/build/md/.
export const DOCS = {
	dictionary: { docnumber: 'CR 1', shorttitle: 'Dictionary', shape: 'journal' },
	summary: { docnumber: 'CR 2', shorttitle: 'Summary of the current state', shape: 'working' },
	nodes: { docnumber: 'CR 3', shorttitle: 'Theory nodes', shape: 'journal' },
	plan: { docnumber: 'CR 5', shorttitle: 'Argument plan', shape: 'working' },
	overview: { docnumber: 'CR 6', shorttitle: 'Overview', shape: 'working' },
	'rebit-paper': { docnumber: 'CR 7', shorttitle: 'Convex roofs on a circle', shape: 'journal', src: 'rebit/paper.md' },
	'rebit-summary': { docnumber: 'CR 8', shorttitle: 'The rebit in brief', shape: 'working', src: 'rebit/summary.md' },
	'algorithm-summary': { docnumber: 'CR 9', shorttitle: 'Certified intervals in brief', shape: 'working', src: 'algorithm/summary.md' },
	'manycopy-paper': { docnumber: 'CR 10', shorttitle: 'Many copies as a lattice', shape: 'journal', src: 'manycopy/paper.md' },
	'book-notes': { docnumber: 'CR 11', shorttitle: 'Short proofs about roofs', shape: 'working', src: 'explore/book/BOOK.md' },
	// the test document of the native format (print/test/fixtures/native/); never built by --all
	'native-fixture': { docnumber: 'CR 0', shorttitle: 'Native format fixture', shape: 'working', src: 'print/test/fixtures/native/fixture.md', test: true },
	// the test document of the page-layout rules (print/test/fixtures/layout/); never built by --all
	'layout-fixture': { docnumber: 'CR 0', shorttitle: 'Layout fixture', shape: 'journal', src: 'print/test/fixtures/layout/layout.md', test: true },
};
/** The documents `--all` builds, in order: the converted ones, then the native ones whose source exists. */
export const ALL_DOCS = ['nodes', 'dictionary', 'summary', 'plan', 'overview', 'rebit-paper', 'rebit-summary', 'algorithm-summary', 'manycopy-paper', 'book-notes'];
export const isNative = (name) => !!DOCS[name]?.src;

export class FigureError extends Error {
	constructor(doc, problems) {
		super(problems.map((p) => `${doc}: figure: ${p}`).join('\n'));
		this.name = 'FigureError';
	}
}

export class MathError extends Error {
	constructor(doc, errors) {
		super(errors.map((e) => `${doc}: Temml: ${e.message}\n    formula: ${e.tex}`).join('\n'));
		this.name = 'MathError';
		this.doc = doc;
		this.errors = errors;
	}
}

const firstWord = (s) => (s ?? '').replace(/[*_`]/g, '').trim().split(/[\s,;.(]+/)[0]?.toLowerCase() ?? '';
const escHtml = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const unescape = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');

function pandocBin() {
	if (process.env.PANDOC) return process.env.PANDOC;
	return 'pandoc';
}

// ── front matter: the `macros:` map (pandoc would read its values as Markdown) ──
export function frontMatter(src) {
	const m = src.match(/^---\r?\n([\s\S]*?)\r?\n(?:---|\.\.\.)\s*(?:\r?\n|$)/);
	return m ? m[1] : '';
}

function yamlScalar(v) {
	v = v.trim();
	if (v.startsWith("'")) return v.slice(1, v.lastIndexOf("'")).replace(/''/g, "'");
	if (v.startsWith('"')) return JSON.parse(v.slice(0, v.lastIndexOf('"') + 1));
	return v.replace(/\s+#.*$/, '');
}

export function docMacros(src) {
	const fm = frontMatter(src);
	const out = {};
	const lines = fm.split(/\r?\n/);
	const k = lines.findIndex((l) => /^macros:\s*$/.test(l));
	if (k < 0) {
		const inline = fm.match(/^macros:\s*\{(.*)\}\s*$/m);
		if (inline) for (const part of inline[1].split(/,(?=\s*['"\\])/)) {
			const kv = part.match(/^\s*('(?:[^']|'')*'|"(?:[^"\\]|\\.)*"|[^:]+):\s*(.*)$/);
			if (kv) out[yamlScalar(kv[1])] = yamlScalar(kv[2]);
		}
		return out;
	}
	for (const l of lines.slice(k + 1)) {
		if (!/^\s+\S/.test(l)) break;
		if (/^\s*#/.test(l)) continue;
		const kv = l.match(/^\s+('(?:[^']|'')*'|"(?:[^"\\]|\\.)*"|[^:\s][^:]*):\s*(.*)$/);
		if (!kv) continue;
		out[yamlScalar(kv[1])] = yamlScalar(kv[2]);
	}
	return out;
}

// ── maths ───────────────────────────────────────────────────────────────────
function makeTex(docName, macros, opts, errors, warnings) {
	return function tex(src, display, original) {
		try {
			let out = temml.renderToString(src, {
				displayMode: display,
				macros: { ...macros },
				throwOnError: true,
				annotate: true,
				wrap: display ? 'none' : 'tex',
			});
			if (!display) out = splitInline(out, src, macros) ?? out;
			// U+203E (overline) is not in Schola Math; U+00AF (macron) is, and draws the same bar
			// (waves/wave-04.md, ruling 2). Only the MathML is changed, never the TeX annotation.
			out = out.replace(/(<annotation\b[\s\S]*?<\/annotation>)|\u203E/g, (m, ann) => ann ?? '\u00AF');
			if (original !== undefined && original !== src) {
				// the annotation carries the TeX as written, not the numbered copy given to Temml
				out = out.replace(/(<annotation encoding="application\/x-tex">)[\s\S]*?(<\/annotation>)/,
					(_, a, b) => a + escHtml(original).replace(/"/g, '&quot;') + b);
			}
			return out;
		} catch (e) {
			const err = { doc: docName, tex: original ?? src, message: e.message.split('\n')[0] };
			errors.push(err);
			if (opts.tolerant) warnings.push(`Temml error (tolerated): ${err.message} in ${err.tex}`);
			return `<span class="math-error" data-tex="${escHtml(original ?? src)}">${escHtml(original ?? src)}</span>`;
		}
	};
}

// ── inline formulae break where TeX breaks them ─────────────────────────────────────
// Chromium never breaks a line inside one <math>, and Temml leaves out its soft breaks when it
// annotates. So an inline formula is cut, as TeX would allow, after each top-level relation and
// binary operator (Temml's wrap: 'tex' finds them) into several <math> elements with a break
// opportunity (<wbr>) between: the first carries the semantics and the whole TeX annotation, the
// rest are <math class="math-cont">. An operator that ends a piece keeps its infix spacing.
function topLevel(inner, tag) {
	// the top-level <tag>…</tag> children of inner, or null if inner holds anything else
	const out = [];
	let i = 0;
	const open = new RegExp(`^<${tag}\\b[^>]*>`);
	while (i < inner.length) {
		const m = inner.slice(i).match(open);
		if (!m) return null;
		let depth = 0, j = i;
		const re = new RegExp(`<(/?)${tag}\\b[^>]*>`, 'g');
		re.lastIndex = i;
		let t;
		while ((t = re.exec(inner))) {
			depth += t[1] ? -1 : 1;
			if (!depth) { j = re.lastIndex; break; }
		}
		if (depth) return null;
		out.push(inner.slice(i, j));
		i = j;
	}
	return out;
}
function splitInline(annotated, src, macros) {
	let wrapped;
	try {
		wrapped = temml.renderToString(src, { displayMode: false, macros: { ...macros }, throwOnError: true, annotate: false, wrap: 'tex' });
	} catch { return null; }
	const m = wrapped.match(/^<math>([\s\S]*)<\/math>$/);
	if (!m) return null;
	const pieces = topLevel(m[1], 'mrow');
	if (!pieces || pieces.length < 2) return null;
	const ann = annotated.match(/<annotation encoding="application\/x-tex">[\s\S]*?<\/annotation>/)?.[0];
	if (!ann) return null;
	const infix = (p, k) => (k < pieces.length - 1 ? p.replace(/<mo>([^<]*)<\/mo>((?:<mspace[^>]*><\/mspace>|<mspace[^>]*\/>)*)<\/mrow>$/, '<mo form="infix">$1</mo>$2</mrow>') : p);
	return pieces.map((p, k) => (k === 0
		? `<math><semantics><mrow>${infix(p, k)}</mrow>${ann}</semantics></math>`
		: `<math class="math-cont">${infix(p, k)}</math>`)).join('<wbr>');
}

function renderMath(html, tex) {
	html = html.replace(/<tex-d data-src="([^"]*)">([\s\S]*?)<\/tex-d>/g,
		(_, orig, body) => tex(unescape(body), true, unescape(orig)));
	html = html.replace(/<tex-m>([\s\S]*?)<\/tex-m>/g, (_, body) => tex(unescape(body), false));
	// inline maths and the punctuation after it do not part at a line break
	html = html.replace(/(<math\b(?![^>]*display="block")[^>]*>(?:(?!<\/math>)[\s\S])*<\/math>)([.,;:!?)]+)/g,
		'<span class="math-punct">$1$2</span>');
	return html;
}

// ── pandoc ──────────────────────────────────────────────────────────────────
let indexFile = null;
function writeIndex(index) {
	// the filter reads the index from a file: one per process, under print/build/.render/
	const dir = path.join(BUILD, '.render');
	fs.mkdirSync(dir, { recursive: true });
	const f = path.join(dir, `index-${process.pid}-${(indexFile = (indexFile ?? 0) + 1)}.json`);
	fs.writeFileSync(f, JSON.stringify(index));
	process.once('exit', () => { try { fs.rmSync(f); } catch {} });
	return f;
}

function runPandoc(mdPath, meta) {
	const args = ['--from', 'markdown+smart', '--to', 'html5', '--wrap=none', '--lua-filter', FILTER];
	for (const [k, v] of Object.entries(meta)) if (v !== undefined && v !== null && v !== '') args.push('-M', `${k}=${v}`);
	args.push(mdPath);
	try {
		return execFileSync(pandocBin(), args, { encoding: 'utf8', maxBuffer: 256 << 20, stdio: ['ignore', 'pipe', 'pipe'] });
	} catch (e) {
		throw new Error(`pandoc failed on ${mdPath}:\n${e.stderr || e.message}`);
	}
}

/** The rows of dag.md: Map id -> first word of the status cell. Cells are split at unescaped `|`. */
export function dagRows(dagPath = path.join(REPO, 'dag.md')) {
	const rows = new Map();
	if (!fs.existsSync(dagPath)) return rows;
	for (const line of fs.readFileSync(dagPath, 'utf8').split('\n')) {
		const m = line.match(/^\|\s*([a-z]{2}-[a-z0-9-]+)(?:\s*★)?\s*\|/);
		if (!m) continue;
		const cells = line.trim().replace(/^\|/, '').replace(/\|$/, '').split(/(?<!\\)\|/).map((c) => c.trim());
		rows.set(m[1], cells.length >= 4 ? firstWord(cells[3]) : '');
	}
	return rows;
}
export const dagIds = (dagPath) => [...dagRows(dagPath).keys()];

export function dictIds(dictMd) {
	if (!dictMd || !fs.existsSync(dictMd)) return null;
	const src = fs.readFileSync(dictMd, 'utf8');
	const ids = new Set();
	for (const m of src.matchAll(/\{([^{}\n]*)\}/g)) for (const id of m[1].matchAll(/(?:^|\s)#([\w:.-]+)/g)) ids.add(id[1]);
	return [...ids];
}

function makeIndex(mdRoot) {
	const nodesDir = path.join(mdRoot, 'nodes');
	const present = fs.existsSync(nodesDir) ? fs.readdirSync(nodesDir).filter((f) => f.endsWith('.md')).map((f) => f.slice(0, -3)) : [];
	// a node restated in its own file answers to its old id too (print/FORMAT.md, deviation 9)
	for (const o of readOrder(path.join(nodesDir, '_order.json')) ?? []) if (o.restates && !present.includes(o.restates)) present.push(o.restates);
	const index = { present, dag: dagIds() };
	const dict = dictIds(path.join(mdRoot, 'dictionary.md'));
	if (dict) index.dict = dict;
	return index;
}

const cachedIndex = new Map();
function indexPath(mdRoot, opts) {
	if (opts.indexPath) return opts.indexPath;
	if (opts.index) return writeIndex(opts.index);
	const key = path.resolve(mdRoot);
	if (!cachedIndex.has(key)) cachedIndex.set(key, writeIndex(makeIndex(mdRoot)));
	return cachedIndex.get(key);
}

function guessMdRoot(mdPath) {
	const dir = path.dirname(path.resolve(mdPath));
	return path.basename(dir) === 'nodes' ? path.dirname(dir) : dir;
}

// ── one Markdown file ───────────────────────────────────────────────────────
/**
 * Render one house-Markdown file to an HTML fragment.
 * opts: {tolerant, kind:'node'|'doc', nodeHref:'#%s', dictHref:'dictionary.html#%s', mdRoot, index, name,
 *        status (status that wins over the file's, for nodes)}
 * Returns {html, body, meta, toc, warnings, unresolved, mathErrors, counts}. For a node, html is the
 * <section class="node">; for a document, the <article class="doc">.
 * Throws MathError on a formula Temml refuses (unless opts.tolerant).
 */
export function renderDoc(mdPath, opts = {}) {
	const src = fs.readFileSync(mdPath, 'utf8');
	const mdRoot = opts.mdRoot ?? guessMdRoot(mdPath);
	const isNode = opts.kind ? opts.kind === 'node' : /^id:\s*\S/m.test(frontMatter(src));
	const name = opts.name ?? path.basename(mdPath, '.md');
	const docName = isNode ? `nodes/${name}` : name;
	const nodeHref = opts.nodeHref ?? (isNode || name === 'nodes' ? '#%s' : 'nodes.html#%s');
	const dictHref = opts.dictHref ?? (name === 'dictionary' ? '#%s' : 'dictionary.html#%s');
	let out = runPandoc(mdPath, {
		kind: isNode ? 'node' : 'doc',
		nodehref: nodeHref,
		dicthref: dictHref,
		index: indexPath(mdRoot, opts),
	});
	const mm = out.match(/<!--DOCMETA (.*?)-->\n?/);
	const meta = mm ? JSON.parse(mm[1]) : {};
	// an empty Lua table is encoded as {}: lists are normalised here
	for (const k of ['warnings', 'toc']) if (!Array.isArray(meta[k])) meta[k] = [];
	out = out.replace(/<!--DOCMETA .*?-->\n?/, '');
	out = out.replace(/<p><!--CONT-->\s*/g, '<p class="continued">');

	const warnings = [...(meta.warnings ?? [])].map((w) => `${docName}: ${w}`);
	const unresolved = (meta.warnings ?? []).filter((w) => /^unresolved reference/.test(w)).map((w) => w.replace(/^unresolved reference (to (node|dictionary entry) )?/, ''));
	const macros = { ...MACROS, ...docMacros(src), ...(opts.macros ?? {}) };
	const mathErrors = [];
	const tex = makeTex(docName, macros, opts, mathErrors, warnings);
	let body = renderMath(out, tex);
	const fix = (s) => (s ? renderMath(s, tex) : s);
	meta.titleHtml = fix(meta.titleHtml);
	meta.subtitleHtml = fix(meta.subtitleHtml);
	meta.depends = fix(meta.depends);
	meta.statusNote = fix(meta.statusNote);
	for (const t of meta.toc ?? []) t.html = fix(t.html);
	if (mathErrors.length && !opts.tolerant) throw new MathError(docName, mathErrors);
	const figProblems = [];
	body = inlineFigures(body, mdPath, figProblems);
	if (figProblems.length) {
		if (!opts.tolerant) throw new FigureError(docName, figProblems);
		for (const p of figProblems) warnings.push(`${docName}: figure (tolerated): ${p}`);
	}
	const xr = (h) => resolveXrefs(h ?? '', { ...opts, mdRoot, nodeHref, self: isNode ? (opts.name ?? name) : null, selfTargets: meta.targets }, warnings, unresolved, docName);
	body = xr(body);
	if (meta.depends) meta.depends = xr(meta.depends);

	const counts = { ...(meta.counts ?? {}), math: (body.match(/<math\b(?! class="math-cont")/g) ?? []).length + countMath(meta) };
	if (isNode && !Array.isArray(meta.targets)) rememberTargets(mdPath, meta.targets);
	const res = { body, meta, toc: meta.toc ?? [], warnings, notes: [], unresolved, mathErrors, counts, name, docName, src: mdPath, docKey: opts.docKey };
	if (opts.registry && !isNode) resolveAcrossNodes(res, opts.registry, nodeHref, opts.xrefHref);
	res.html = isNode ? nodeSection(res, opts) : docArticle(res, opts);
	return res;
}

// ── figures: the SVG file inlined into the HTML ─────────────────────────────────
// A figure's file is found relative to the Markdown file, else relative to the repository.
// The SVG is inlined (so it shows in print and on the web, and in the single-file page): its
// XML prolog, comments and metadata go; every id gets the figure's id as prefix (two figures may
// both say id="p1"); its <style> rules are scoped to it; a colour that is a house token (the light
// value of a --c-* or --cat-* property in print/styles/tokens.css) becomes var(--…), so the figure
// follows dark mode and the page keeps every colour in a custom property. Any other colour is a
// figure error (the build fails, unless --tolerant).
let TOKEN_COLOURS = null;
export function tokenColours() {
	if (TOKEN_COLOURS) return TOKEN_COLOURS;
	TOKEN_COLOURS = new Map();
	const css = fs.readFileSync(path.join(PRINT, 'styles', 'tokens.css'), 'utf8');
	const root = css.match(/(^|\n):root \{([\s\S]*?)\n\}/);
	for (const m of (root?.[2] ?? '').matchAll(/(--(?:c|cat|seq|div)[\w-]*):\s*(#[0-9a-fA-F]{6})\b/g)) {
		const hex = m[2].toLowerCase();
		if (!TOKEN_COLOURS.has(hex)) TOKEN_COLOURS.set(hex, m[1]);
	}
	return TOKEN_COLOURS;
}

// the faces of the figure style (design/figures/roofsfig.py) → the page's font stacks
const FIG_FONTS = {
	'league spartan': 'var(--font-sans)', 'roofs sans': 'var(--font-sans)',
	'tex gyre schola': 'var(--font-serif)', 'roofs serif': 'var(--font-serif)',
	'tex gyre schola math': 'var(--font-math)', 'roofs math': 'var(--font-math)',
	'courier prime': 'var(--font-mono)', 'roofs mono': 'var(--font-mono)',
};

export function findFigure(src, mdPath, sourcePath = null) {
	// beside the Markdown file; beside the file it was converted or copied from (front matter
	// `source:`, so a native node copied into print/build/md/nodes/ keeps its relative paths);
	// the repository root
	const bases = [path.dirname(path.resolve(mdPath))];
	if (sourcePath) bases.push(path.dirname(path.resolve(REPO, sourcePath)));
	bases.push(REPO);
	for (const base of bases) {
		const f = path.resolve(base, src);
		if (fs.existsSync(f)) return f;
	}
	return null;
}

export function inlineSvg(text, figId, problems = []) {
	const colours = tokenColours();
	const foreign = new Set();
	let s = text.replace(/<\?xml[\s\S]*?\?>/g, '').replace(/<!DOCTYPE[\s\S]*?>/gi, '').replace(/<!--[\s\S]*?-->/g, '')
		.replace(/<metadata[\s\S]*?<\/metadata>/g, '').trim();
	if (!/^<svg\b/.test(s)) { problems.push(`${figId}: the file is not an SVG`); return ''; }
	// <title> elements go (a page has one title, in its head; an inlined SVG's own would be a
	// second): the figure's first title becomes the accessible name of the picture, aria-label
	const svgTitle = s.match(/<title\b[^>]*>([\s\S]*?)<\/title>/)?.[1]?.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim() ?? '';
	s = s.replace(/<title\b[^>]*>[\s\S]*?<\/title>\s*/g, '').replace(/<title\b[^>]*\/>/g, '');
	// ids
	const ids = new Set([...s.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));
	const pre = (id) => (ids.has(id) ? `${figId}-${id}` : id);
	s = s.replace(/(\sid=")([^"]+)"/g, (_, a, id) => `${a}${pre(id)}"`)
		.replace(/url\(\s*#([^)\s]+)\s*\)/g, (_, id) => `url(#${pre(id)})`)
		.replace(/((?:xlink:)?href=")#([^"]+)"/g, (_, a, id) => `${a}#${pre(id)}"`);
	// <style>: scope every selector to this figure
	s = s.replace(/(<style\b[^>]*>)([\s\S]*?)(<\/style>)/g, (_, a, css, b) => a +
		css.replace(/<!\[CDATA\[|\]\]>/g, '').replace(/([^{}]+)\{/g, (__, sel) => sel.split(',').map((x) => `svg[data-fig="${figId}"] ${x.trim()}`).join(', ') + ' {') + b);
	// colours: tokens → var(--…); presentation attributes move into the style attribute
	const tok = (hex) => {
		const h = hex.length === 4 ? '#' + [...hex.slice(1)].map((c) => c + c).join('').toLowerCase() : hex.toLowerCase();
		const v = colours.get(h);
		if (!v) { foreign.add(h); return hex; }
		return `var(${v})`;
	};
	s = s.replace(/<(?![\/!?])([\w:-]+)((?:\s+[\w:-]+="[^"]*")*)\s*(\/?)>/g, (all, tag, attrs, close) => {
		let style = '';
		attrs = attrs.replace(/\s(fill|stroke|stop-color|flood-color|color)="(#[0-9a-fA-F]{3,6})"/g, (_, k, hex) => { style += `${k}: ${tok(hex)}; `; return ''; });
		attrs = attrs.replace(/\sstyle="([^"]*)"/, (_, st) => { style += st.replace(/#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b/g, tok); return ''; });
		return `<${tag}${attrs}${style ? ` style="${style.trim()}"` : ''}${close ? ' /' : ''}>`;
	});
	s = s.replace(/<style\b[^>]*>[\s\S]*?<\/style>/g, (st) => st.replace(/#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b/g, tok));
	// text: the house figure style keeps labels as SVG text (svg.fonttype none) in the families'
	// own names; on the page they are the stacks of the house faces, so no glyph falls back
	const fam = (list) => {
		const first = list.split(',')[0].trim().replace(/^['"]|['"]$/g, '').toLowerCase();
		const v = FIG_FONTS[first];
		if (!v) { problems.push(`${figId}: text in a face that is not a house face: ${list.trim()}`); return list; }
		return v;
	};
	s = s.replace(/font-family:\s*([^;"]+)/g, (_, list) => `font-family: ${fam(list)}`)
		.replace(/\sfont-family="([^"]+)"/g, (_, list) => ` style="font-family: ${fam(list)}"`);
	// the root: its printed width is the most it is ever shown at; its height follows the viewBox
	s = s.replace(/^<svg\b([^>]*)>/, (_, attrs) => {
		const w = attrs.match(/\swidth="([^"]+)"/)?.[1];
		if (!/\sviewBox=/.test(attrs)) problems.push(`${figId}: the SVG has no viewBox (it cannot be scaled to the measure)`);
		attrs = attrs.replace(/\s(width|height)="[^"]*"/g, '');
		const st = attrs.match(/\sstyle="([^"]*)"/)?.[1] ?? '';
		attrs = attrs.replace(/\sstyle="[^"]*"/, '');
		attrs = attrs.replace(/\saria-label="[^"]*"/, '');
		const label = svgTitle ? ` aria-label="${escHtml(unescape(svgTitle))}"` : '';
		return `<svg${attrs} data-fig="${figId}" class="fig-svg" role="img"${label} style="${w ? `max-width: ${w}; ` : ''}${st}">`;
	});
	if (foreign.size) problems.push(`${figId}: colours that are not house tokens: ${[...foreign].join(', ')} (draw with the palette of print/styles/tokens.css)`);
	return s;
}

function inlineFigures(html, mdPath, problems) {
	const source = frontMatter(fs.readFileSync(mdPath, 'utf8')).match(/^source:\s*(.+)$/m)?.[1];
	const sourcePath = source ? yamlScalar(source) : null;
	return html.replace(/<roofs-svg data-src="([^"]*)" data-fig="([^"]*)"><\/roofs-svg>/g, (_, srcEsc, fig) => {
		const src = unescape(srcEsc);
		const file = findFigure(src, mdPath, sourcePath);
		if (!file) { problems.push(`${fig}: file not found: ${src} (looked beside ${path.relative(REPO, mdPath)}${sourcePath ? `, beside ${sourcePath}` : ''} and in the repository root)`); return `<span class="figure-missing">${escHtml(src)}</span>`; }
		if (!/\.svg$/i.test(file)) { problems.push(`${fig}: ${src}: only SVG figures are supported`); return ''; }
		return inlineSvg(fs.readFileSync(file, 'utf8'), fig, problems);
	});
}

// ── references to a label of another node: `@node:label` ─────────────────────
const nodeTargetCache = new Map();   // path of the node's .md -> {mtime, targets}

/** The targets (local id -> {text, kind, href}) of a node, from a render of that node. */
export function nodeTargets(mdRoot, node) {
	const file = path.join(mdRoot, 'nodes', `${node}.md`);
	if (!fs.existsSync(file)) return null;
	const mtime = fs.statSync(file).mtimeMs;
	const hit = nodeTargetCache.get(file);
	if (hit && hit.mtime === mtime) return hit.targets;
	const r = renderDoc(file, { mdRoot, kind: 'node', name: node, tolerant: true, noXref: true });
	return r.meta.targets;
}

function rememberTargets(file, targets) {
	if (fs.existsSync(file)) nodeTargetCache.set(file, { mtime: fs.statSync(file).mtimeMs, targets });
}

function resolveXrefs(html, opts, warnings, unresolved, docName) {
	if (opts.noXref) return html;
	return html.replace(/<a class="ref xref" data-xref="([^"]+)" data-mode="(\w+)">[^<]*<\/a>/g, (all, ref, mode) => {
		const k = ref.indexOf(':');
		const node = ref.slice(0, k), label = ref.slice(k + 1);
		const t = (opts.self === node ? opts.selfTargets : null) ?? nodeTargets(opts.mdRoot, node);
		const target = t && !Array.isArray(t) ? t[label] : null;
		if (!target) {
			warnings.push(`${docName}: unresolved reference ${ref}`);
			unresolved.push(ref);
			return `<a class="ref unresolved" data-ref="${escHtml(ref)}">@${escHtml(ref)}</a>`;
		}
		const anchor = target.href.replace(/^#/, '');
		const href = opts.xrefHref ? opts.xrefHref(node, anchor) : opts.nodeHref.replace('%s', anchor);
		const text = mode === 'SuppressAuthor' && target.kind === 'eq' ? target.text.replace(/[()]/g, '') : target.text;
		return `<a class="ref ref-${target.kind} ref-other" data-node="${escHtml(node)}" href="${escHtml(href)}">${escHtml(text)}</a>`;
	});
}

/**
 * Labels were global in the LaTeX collection: a node may cite another node's equation by its bare
 * label. An unresolved @label is looked up in every node of the registry (Map node -> targets);
 * if exactly one node has it, the reference goes there.
 */
export function resolveAcrossNodes(r, registry, nodeHref = '#%s', xrefHref = null) {
	if (!registry || !r.unresolved.length) return r;
	const fix = (h) => h.replace(/<a class="ref unresolved" data-ref="([^"]+)">[^<]*<\/a>/g, (all, ref) => {
		const key = unescape(ref);
		const cands = [key, key.replace(/^(eq|sec):/, '$1-')];
		const hits = [];
		for (const [node, t] of registry) {
			if (node === r.name || !t || Array.isArray(t)) continue;
			for (const c of cands) if (t[c]) { hits.push([node, t[c]]); break; }
		}
		if (hits.length !== 1) return all;
		const [node, target] = hits[0];
		const anchor = target.href.replace(/^#/, '');
		const href = xrefHref ? xrefHref(node, anchor) : nodeHref.replace('%s', anchor);
		const k = r.unresolved.indexOf(key);
		if (k >= 0) r.unresolved.splice(k, 1);
		const w = r.warnings.findIndex((x) => x.endsWith(`unresolved reference ${key}`));
		// resolved exactly (one node has the label): a note, not a warning
		if (w >= 0) r.warnings.splice(w, 1);
		(r.notes ??= []).push(`${r.docName}: ${key} is a label of ${node}, cited without its node; linked there`);
		return `<a class="ref ref-${target.kind} ref-other" data-node="${escHtml(node)}" href="${escHtml(href)}">${escHtml(target.text)}</a>`;
	});
	r.body = fix(r.body);
	if (r.html) r.html = fix(r.html);
	return r;
}

function countMath(meta) {
	let n = 0;
	for (const k of ['titleHtml', 'subtitleHtml', 'depends']) n += ((meta[k] ?? '').match(/<math\b(?! class="math-cont")/g) ?? []).length;
	return n;
}

// ── nodes ───────────────────────────────────────────────────────────────────


function nodeSection(r, opts) {
	const m = r.meta;
	const id = m.id ?? r.name;
	const fileStatus = firstWord(m.status);
	const status = opts.status ? firstWord(opts.status) : fileStatus;
	r.status = status;
	r.fileStatus = fileStatus;
	const differs = opts.status && fileStatus && fileStatus !== status;
	if (differs) r.warnings.push(`nodes/${id}: status in dag.md is "${status}", the file says "${fileStatus}"`);
	const notInDag = opts.inDag === false;
	const statusDd = `<dd class="status" data-status="${escHtml(status)}">${escHtml(status || 'unknown')}` +
		(differs ? ` <span class="status-file" data-status="${escHtml(fileStatus)}">(the node file says ${escHtml(fileStatus)})</span>` : '') +
		(m.statusNote ? ` <span class="status-note">${m.statusNote}</span>` : '') +
		(notInDag ? ' <span class="status-note">(not a row of <code>dag.md</code>)</span>' : '') + '</dd>';
	const dep = (m.companion ? `<dt>Companion of</dt><dd class="companion"><a class="ref ref-node" href="${escHtml((opts.nodeHref ?? '#%s').replace('%s', m.companion))}">${escHtml(m.companion)}</a></dd>` : '') +
		(m.depends ? `<dt>Depends on</dt><dd class="depends">${m.depends}</dd>` : '');
	return `<section class="node" id="${escHtml(id)}" data-status="${escHtml(status)}"${differs ? ` data-status-file="${escHtml(fileStatus)}"` : ''}${notInDag ? ' data-in-dag="false"' : ''} data-source="${escHtml(path.relative(REPO, r.src))}">\n` +
		// a restatement in the file of the node it restates (print/FORMAT.md, deviation 9): the
		// head also answers to the old id, so links to the restated node land here
		`<header class="nodehead"${m.restates && m.restates !== id ? ` id="${escHtml(m.restates)}"` : ''}><span class="node-id">${escHtml(id)}</span>` +
		`<h2 class="node-title" id="${escHtml(id)}-title">${m.titleHtml ?? escHtml(id)}</h2>` +
		`<dl class="node-meta"><dt>Status</dt>${statusDd}${dep}</dl></header>\n` +
		r.body.trim() + '\n</section>';
}

/** _order.json in any of the shapes [id…], [{id,status}…], [[id,status]…], {order:[…]}, {id:status}. */
export function readOrder(file) {
	if (!fs.existsSync(file)) return null;
	let data = JSON.parse(fs.readFileSync(file, 'utf8'));
	if (data && !Array.isArray(data)) data = data.order ?? data.nodes ?? Object.entries(data).map(([id, status]) => ({ id, status }));
	return data.map((x) => (typeof x === 'string' ? { id: x } : Array.isArray(x) ? { id: x[0], status: x[1] } : { id: x.id, status: x.status, ...(x.restates ? { restates: x.restates } : {}) }));
}

/**
 * Render the node collection: every <id>.md in mdDir (the nodes directory), in the order of
 * mdDir/_order.json, the status from _order.json winning over the file's own.
 */
export function renderCollection(mdDir, opts = {}) {
	const mdRoot = opts.mdRoot ?? path.dirname(path.resolve(mdDir));
	const files = fs.readdirSync(mdDir).filter((f) => f.endsWith('.md')).sort();
	const ids = files.map((f) => f.slice(0, -3));
	const order = readOrder(path.join(mdDir, '_order.json'));
	const warnings = [];
	let seq;
	if (order) {
		seq = order.filter((o) => ids.includes(o.id));
		for (const id of ids) if (!order.some((o) => o.id === id)) {
			warnings.push(`nodes: ${id}.md is not in _order.json; set at the end`);
			seq.push({ id });
		}
	} else {
		warnings.push('nodes: no _order.json; nodes in alphabetical order');
		seq = ids.map((id) => ({ id }));
	}
	const dag = opts.dag ?? dagRows();
	for (const o of seq) {
		const d = dag.get(o.id);
		o.inDag = dag.size ? dag.has(o.id) : o.in_dag;
		if (d && firstWord(o.status) !== d) {
			if (o.status !== undefined) warnings.push(`nodes: _order.json gives ${o.id} the status "${o.status}", dag.md says "${d}"; dag.md used`);
			o.status = d;
		}
	}
	const nodes = [];
	const mathErrors = [];
	for (const o of seq) {
		try {
			const r = renderDoc(path.join(mdDir, `${o.id}.md`), { ...opts, kind: 'node', mdRoot, status: o.status, inDag: o.inDag, name: o.id, nodeHref: opts.nodeHref ?? '#%s' });
			nodes.push(r);
		} catch (e) {
			if (e instanceof MathError) { mathErrors.push(...e.errors); continue; }
			throw e;
		}
	}
	if (mathErrors.length) throw new MathError('nodes', mathErrors);
	const registry = new Map(nodes.map((n) => [n.name, n.meta.targets]));
	for (const n of nodes) resolveAcrossNodes(n, registry, opts.nodeHref ?? '#%s', opts.xrefHref);
	return collectionPage(nodes, { ...opts, registry, warnings });
}

function collectionPage(nodes, opts, family = '') {
	const warnings = [...opts.warnings, ...nodes.flatMap((n) => n.warnings)];
	const notes = nodes.flatMap((n) => n.notes ?? []);
	const meta = {
		title: family ? `Theory nodes · ${family}` : 'Theory nodes',
		subtitle: 'Convex roofs as measures, operators and bosons',
		date: opts.date ?? new Date().toISOString().slice(0, 10),
		doc: 'nodes',
		count: nodes.length,
	};
	const toc = nodes.map((n) => ({ level: 2, id: n.meta.id ?? n.name, text: n.meta.title, html: n.meta.titleHtml, status: n.status, fileStatus: n.fileStatus }));
	const res = {
		name: 'nodes', docName: 'nodes', meta, toc, nodes, warnings, notes, registry: opts.registry,
		orderWarnings: opts.warnings,
		unresolved: nodes.flatMap((n) => n.unresolved.map((u) => `${n.name}: ${u}`)),
		mathErrors: nodes.flatMap((n) => n.mathErrors),
		counts: sumCounts(nodes.map((n) => n.counts)),
	};
	const intro = '<p class="collection-intro">Each section is one node of the node graph (<code>dag.md</code>); ' +
		'the status shown is the one in <code>dag.md</code>. Nothing is proved unless its status is <em>accepted</em>. ' +
		'Notation: the dictionary.</p>';
	res.body = intro + '\n' + nodes.map((n) => n.html).join('\n');
	res.html = docArticle(res, { ...opts, contents: nodesContents(toc) });
	return res;
}

// Keep the full set of labels for resolution, then partition complete node sections.
// The combined HTML remains the target of existing links from other documents.
function familyPages(collection, opts) {
	const byFamily = new Map(), owners = new Map();
	for (const node of collection.nodes) {
		const family = node.name.split('-')[0];
		if (!byFamily.has(family)) byFamily.set(family, []);
		byFamily.get(family).push(node);
		for (const [, id] of node.html.matchAll(/\sid="([^"]+)"/g)) owners.set(id, family);
	}
	const pages = new Map();
	for (const [family, members] of byFamily) {
		const nodes = members.map((node) => ({ ...node, html: node.html.replace(/(<a\b[^>]*?\shref=")#([^"]+)"/g,
			(link, prefix, id) => owners.has(id) && owners.get(id) !== family ? `${prefix}nodes-${owners.get(id)}.html#${id}"` : link) }));
		const page = collectionPage(nodes, { ...opts, warnings: pages.size ? [] : collection.orderWarnings, date: collection.meta.date }, family);
		page.page = standalone(page);
		pages.set(`nodes-${family}`, page);
	}
	return pages;
}

function sumCounts(list) {
	const out = {};
	for (const c of list) for (const [k, v] of Object.entries(c ?? {})) out[k] = (out[k] ?? 0) + v;
	return out;
}

function nodesContents(toc) {
	return '<nav class="contents" aria-label="Contents"><h2 class="contents-title no-outline">Contents</h2><ol class="contents-nodes">' +
		toc.map((t) => `<li><a href="#${escHtml(t.id)}"><span class="node-id">${escHtml(t.id)}</span> <span class="toc-title">${t.html ?? escHtml(t.text ?? '')}</span></a>` +
			` <span class="status" data-status="${escHtml(t.status ?? '')}">${escHtml(t.status ?? '')}</span></li>`).join('') +
		'</ol></nav>';
}

/**
 * The contents list of an ordinary document. `want` is the front matter's `toc:`: true sets the
 * list, false never does; unset (a converted document whose source did not say), the list is set
 * when the document has three or more numbered sections.
 */
export function docContents(toc, want = null) {
	const items = toc.filter((t) => t.level <= 3);
	if (want === false || !items.length) return '';
	if (want !== true && items.filter((t) => t.level === 2 && t.num).length < 3) return '';
	let h = '<nav class="contents" aria-label="Contents"><h2 class="contents-title no-outline">Contents</h2><ol class="contents-sections">';
	let open = false;
	for (const t of items) {
		const a = `<a href="#${escHtml(t.id)}">${t.num ? `<span class="secno">${escHtml(t.num)}</span> ` : ''}${t.html}</a>`;
		if (t.level === 2) {
			if (open) { h += '</ol></li>'; open = false; }
			h += `<li>${a}`;
			const next = items[items.indexOf(t) + 1];
			if (next && next.level === 3) { h += '<ol>'; open = true; } else h += '</li>';
		} else if (open) h += `<li>${a}</li>`;
	}
	if (open) h += '</ol></li>';
	return h + '</ol></nav>';
}

// ── the title block ─────────────────────────────────────────────────────────
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

export function datelineParts(meta) {
	const text = [meta.date, meta.title].filter(Boolean).join(' ');
	let date = null;
	const iso = (meta.date ?? '').match(/(\d{4})-(\d{2})-(\d{2})/);
	if (iso) date = `${+iso[3]} ${MONTHS[+iso[2] - 1]} ${iso[1]}`;
	else {
		const long = (meta.date ?? '').match(/(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{4})/);
		if (long) date = `${+long[1]} ${long[2]} ${long[3]}`;
	}
	let version = meta.version ?? null;
	if (!version) {
		const v = text.match(/[Vv]ersion\s*(\d+)/) ?? (meta.date ?? '').match(/\(v(\d+)\b/);
		if (v) version = v[1];
	}
	return { date, version };
}

function cleanTitle(html, version) {
	if (!html) return html;
	return version ? html.replace(/,?\s*\(?[Vv]ersion\s*\d+\)?\s*$/, '') : html;
}

function titleBlock(r, info) {
	const m = r.meta;
	const { date, version } = datelineParts(m);
	let title = cleanTitle(m.titleHtml ?? escHtml(m.title ?? info.shorttitle), version);
	let subtitle = m.subtitleHtml ?? (m.subtitle ? escHtml(m.subtitle) : null);
	if (!subtitle && title.includes(': ')) {
		// "Argument plan: convex roofs as …" → title "Argument plan", subtitle "Convex roofs as …"
		const k = title.indexOf(': ');
		const head = title.slice(0, k), tail = title.slice(k + 2);
		if (!/<[^>]*$/.test(head)) {
			title = head;
			subtitle = tail.charAt(0).toUpperCase() + tail.slice(1);
		}
	}
	const parts = [];
	if (r.name === 'nodes') parts.push(`${m.count} node${m.count === 1 ? '' : 's'}`);
	else if (version) parts.push(`Version ${version}`);
	if (date) parts.push(date);
	return '<header class="titleblock">\n' +
		`<p class="idbox">${escHtml(info.docnumber)}</p>\n` +
		`<p class="dateline">${parts.map(escHtml).join(' · ')}</p>\n` +
		`<h1 class="title" id="title">${title}</h1>\n` +
		(subtitle ? `<p class="subtitle">${subtitle}</p>\n` : '') +
		'<hr class="title-rule">\n</header>';
}

function docArticle(r, opts) {
	const name = r.docKey ?? opts.docKey ?? r.meta.doc ?? r.name;
	const info = DOCS[name] ?? { docnumber: r.meta.docnumber ?? '', shorttitle: r.meta.shorttitle ?? r.meta.title ?? name, shape: 'working' };
	if (r.meta.docnumber && DOCS[name] && r.meta.docnumber.replace(/\s+/g, ' ') !== info.docnumber) {
		r.warnings.push(`${name}: front matter docnumber "${r.meta.docnumber}" differs from ${info.docnumber}; ${info.docnumber} used`);
	}
	const shorttitle = r.meta.shorttitle ?? info.shorttitle;
	const wt = String(r.meta.wantToc ?? '').trim().toLowerCase();
	const want = /^(true|yes|on|1)$/.test(wt) ? true : /^(false|no|off|0)$/.test(wt) ? false : null;
	if (wt && want === null) r.warnings.push(`${name}: front matter toc: "${r.meta.wantToc}" is neither true nor false; ignored`);
	const contents = opts.contents ?? docContents(r.toc ?? [], want);
	const source = r.src ? ` data-source="${escHtml(path.relative(REPO, r.src))}"` : '';
	return `<article class="doc" data-doc="${escHtml(name)}" data-shape="${info.shape}" data-shorttitle="${escHtml(shorttitle)}"${source}>\n` +
		titleBlock(r, info) + '\n' + (contents ? contents + '\n' : '') + r.body.trim() + '\n</article>';
}

// ── print documents ─────────────────────────────────────────────────────────
function standalone(r) {
	const name = r.docKey ?? r.meta.doc ?? r.name;
	const info = DOCS[name] ?? {};
	const title = `${info.docnumber ?? ''} ${(r.meta.title ?? info.shorttitle ?? name).replace(/<[^>]+>/g, '')}`.trim();
	return '<!doctype html>\n<html lang="en" data-direction="series">\n<head>\n<meta charset="utf-8">\n' +
		'<meta name="viewport" content="width=device-width, initial-scale=1">\n' +
		`<title>${escHtml(title)}</title>\n` +
		'<meta name="generator" content="convex-roofs print/render (pandoc + Temml)">\n' +
		'<link rel="stylesheet" href="../styles/print.css">\n</head>\n<body>\n' + r.html + '\n</body>\n</html>\n';
}

/** Render one print document by name from mdRoot (default print/build/md). */
export function printDocument(name, opts = {}) {
	const mdRoot = opts.mdRoot ?? path.join(BUILD, 'md');
	let r;
	if (name === 'nodes') r = renderCollection(path.join(mdRoot, 'nodes'), { ...opts, mdRoot });
	else if (isNative(name)) {
		// native house Markdown: the source itself; references to nodes resolve against the
		// collection in mdRoot (the converter copies native nodes/rb-*.md there too)
		const src = path.join(REPO, DOCS[name].src);
		if (!fs.existsSync(src)) throw new Error(`${name}: the source ${DOCS[name].src} does not exist`);
		r = renderDoc(src, { ...opts, mdRoot, kind: 'doc', name, docKey: name });
	} else r = renderDoc(path.join(mdRoot, `${name}.md`), { ...opts, mdRoot, kind: 'doc', name });
	r.page = standalone(r);
	return r;
}

function copyAssets(outRoot, warnings) {
	const styles = path.join(PRINT, 'styles');
	const sOut = path.join(outRoot, 'styles');
	fs.mkdirSync(sOut, { recursive: true });
	if (fs.existsSync(styles)) {
		for (const f of fs.readdirSync(styles).filter((f) => f.endsWith('.css'))) fs.copyFileSync(path.join(styles, f), path.join(sOut, f));
		if (!fs.existsSync(path.join(styles, 'print.css'))) warnings.push('print/styles/print.css does not exist yet (delegate D)');
	} else warnings.push('print/styles/ does not exist yet (delegate D): the print pages have no stylesheet');
	const fonts = path.join(REPO, 'design', 'fonts', 'web');
	const fOut = path.join(outRoot, 'fonts');
	fs.mkdirSync(fOut, { recursive: true });
	for (const f of fs.readdirSync(fonts).filter((f) => f.endsWith('.woff2'))) fs.copyFileSync(path.join(fonts, f), path.join(fOut, f));
}

/** What `--all` does. Returns the report (also written to <out>/print/report.json). */
export function buildAll(opts = {}) {
	const mdRoot = opts.mdRoot ?? path.join(BUILD, 'md');
	const outRoot = opts.outRoot ?? BUILD;
	const outDir = path.join(outRoot, 'print');
	fs.mkdirSync(outDir, { recursive: true });
	const report = {
		generated: new Date().toISOString(), tolerant: !!opts.tolerant, macros: MACRO_SOURCE,
		mdRoot: path.relative(REPO, mdRoot), docs: {}, warnings: [], unresolved: [], mathErrors: [], ok: true,
	};
	copyAssets(outRoot, report.warnings);
	let registry = null;
	// --only: just these documents are written and reported; the collection is still rendered
	// first (not written) when another document is asked for, because its labels resolve theirs
	const only = opts.only ? opts.only.filter((n) => DOCS[n]) : null;
	const list = only ? (only.some((n) => n !== 'nodes') && !only.includes('nodes') ? ['nodes', ...only] : only) : ALL_DOCS;
	const order = list.slice().sort((a, b) => (a === 'nodes' ? -1 : b === 'nodes' ? 1 : 0));
	const stale = (name) => {
		// an output of an earlier run is never left to be read as this run's
		for (const f of [`${name}.html`, `${name}.report.json`]) fs.rmSync(path.join(outDir, f), { force: true });
		if (name === 'nodes') for (const f of fs.readdirSync(outDir)) {
			if (/^nodes-[a-z0-9]+\.(?:html|report\.json)$/.test(f)) fs.rmSync(path.join(outDir, f));
		}
	};
	const writePage = (name, r, extra = {}) => {
		fs.writeFileSync(path.join(outDir, `${name}.html`), r.page);
		fs.writeFileSync(path.join(outDir, `${name}.report.json`), JSON.stringify({
			doc: name, generated: report.generated, warnings: r.warnings, notes: r.notes ?? [],
			unresolved: r.unresolved.map((u) => `${name}: ${u}`), mathErrors: r.mathErrors, ...extra,
		}, null, 1) + '\n');
	};
	for (const name of order) {
		const wanted = !only || only.includes(name);
		const exists = name === 'nodes' ? fs.existsSync(path.join(mdRoot, 'nodes'))
			: isNative(name) ? fs.existsSync(path.join(REPO, DOCS[name].src)) : fs.existsSync(path.join(mdRoot, `${name}.md`));
		if (!exists) {
			if (wanted) stale(name);
			if (wanted && name !== 'overview' && !isNative(name)) report.warnings.push(`${name}: no Markdown in ${path.relative(REPO, mdRoot)}; not built`);
			else if (wanted && only && isNative(name)) report.warnings.push(`${name}: the source ${DOCS[name].src} does not exist; not built`);
			continue;
		}
		const entry = { file: `print/${name}.html` };
		if (wanted) stale(name);
		try {
			const r = printDocument(name, { ...opts, mdRoot, registry });
			if (name === 'nodes') registry = r.registry;
			if (!wanted) continue;
			const families = name === 'nodes' ? familyPages(r, opts) : null;
			if (families) for (const [volume, page] of families) writePage(volume, page);
			writePage(name, r, families ? { families: [...families.keys()] } : {});
			Object.assign(entry, {
				ok: true,
				counts: r.counts,
				maths: r.counts.math,
				numberedDisplays: r.counts.numbered ?? 0,
				warnings: r.warnings,
				unresolved: r.unresolved,
				mathErrors: r.mathErrors,
			});
			if (name === 'nodes') entry.nodes = r.nodes.map((n) => ({ id: n.name, status: n.status, fileStatus: n.fileStatus, counts: n.counts, unresolved: n.unresolved, mathErrors: n.mathErrors.length }));
			report.warnings.push(...r.warnings);
			report.unresolved.push(...r.unresolved.map((u) => `${name}: ${u}`));
			report.mathErrors.push(...r.mathErrors);
		} catch (e) {
			if (!wanted) { report.warnings.push(`${name} (rendered for its labels only): ${e.message.split('\n')[0]}`); continue; }
			report.ok = false;
			entry.ok = false;
			entry.error = e.message;
			if (e instanceof MathError) report.mathErrors.push(...e.errors);
			else if (e instanceof FigureError) report.warnings.push(e.message);
			else report.warnings.push(`${name}: ${e.message}`);
		}
		report.docs[name] = entry;
	}
	fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
	return report;
}

// ── CLI ─────────────────────────────────────────────────────────────────────
function main(argv) {
	const opts = { tolerant: argv.includes('--tolerant') };
	const val = (flag) => { const k = argv.indexOf(flag); return k >= 0 ? argv[k + 1] : undefined; };
	if (val('--md')) opts.mdRoot = path.resolve(val('--md'));
	if (val('--out')) opts.outRoot = path.resolve(val('--out'));
	if (val('--only')) opts.only = val('--only').split(',').map((x) => x.trim()).filter(Boolean);
	if (argv.includes('--all')) {
		const rep = buildAll(opts);
		for (const [name, d] of Object.entries(rep.docs)) {
			if (d.ok) console.log(`ok   ${name}: ${d.maths} formulas, ${d.numberedDisplays} numbered displays, ${d.unresolved.length} unresolved, ${d.warnings.length} warnings`);
			else console.error(`FAIL ${name}:\n${d.error}`);
		}
		for (const w of rep.warnings) console.warn(`\x1b[33mwarn\x1b[0m ${w}`);
		console.log(`report: ${path.relative(process.cwd(), path.join(opts.outRoot ?? BUILD, 'print', 'report.json'))}`);
		return rep.ok ? 0 : 1;
	}
	const doc = val('--doc') ?? (opts.only ? null : undefined);
	if (doc || opts.only) {
		// one document (or --only a,b): rendered as --all renders it (the collection's labels in
		// force), its HTML and its report written, stale ones removed
		const rep = buildAll({ ...opts, only: opts.only ?? [doc] });
		let ok = rep.ok;
		for (const [name, d] of Object.entries(rep.docs)) {
			if (d.ok) console.log(`ok   ${name}: ${d.maths} formulas, ${d.unresolved.length} unresolved, ${d.warnings.length} warnings`);
			else console.error(`FAIL ${name}:\n${d.error}`);
		}
		for (const n of opts.only ?? [doc]) if (!rep.docs[n]) { ok = false; console.error(`FAIL ${n}: not built`); }
		for (const w of rep.warnings) console.warn(`\x1b[33mwarn\x1b[0m ${w}`);
		return ok ? 0 : 1;
	}
	console.error('usage: node print/render/render.mjs --all [--tolerant] [--md DIR] [--out DIR]\n       node print/render/render.mjs --doc <name> | --only <a,b,…> [--tolerant]');
	return 2;
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) process.exit(main(process.argv.slice(2)));
