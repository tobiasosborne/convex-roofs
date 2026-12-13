// node --test print/render/test/   — the renderer on its fixtures (print/render/fixtures/).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { renderDoc, renderCollection, printDocument, buildAll, MathError, docMacros } from '../render.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FX = path.resolve(HERE, '..', 'fixtures');
const dag = new Map([['fx-alpha', 'accepted'], ['fx-beta', 'accepted']]);
const nodes = renderCollection(path.join(FX, 'nodes'), { mdRoot: FX, dag });
const alpha = nodes.nodes.find((n) => n.name === 'fx-alpha');
const beta = nodes.nodes.find((n) => n.name === 'fx-beta');
const strip = (h) => h.replace(/<math[\s\S]*?<\/math>/g, '<math/>');

test('collection follows _order.json and its status wins over the file', () => {
	assert.deepEqual(nodes.nodes.map((n) => n.name), ['fx-beta', 'fx-alpha']);
	assert.match(beta.html, /<section class="node" id="fx-beta" data-status="accepted" data-status-file="draft"[^>]*>/);
	assert.match(beta.html, /<span class="status-file" data-status="draft">/);
	assert.ok(nodes.warnings.some((w) => /status in dag.md is "accepted", the file says "draft"/.test(w)));
	assert.match(nodes.html, /<article class="doc" data-doc="nodes" data-shape="journal" data-shorttitle="Theory nodes">/);
	assert.match(nodes.html, /<p class="idbox">CR 3<\/p>/);
	assert.match(nodes.html, /<nav class="contents"/);
});

test('step tags come from the nesting; qed steps in small capitals', () => {
	const h = strip(alpha.html);
	const tags = [...h.matchAll(/<div class="step( qed)?"(?: id="([^"]*)")? data-level="(\d)"><span class="step-tag">(.*?)<\/span><div/g)]
		.map((m) => [m[2] ?? '', m[3], m[4]]);
	assert.deepEqual(tags, [
		['fx-alpha-s1', '1', '⟨1⟩1.'],
		['fx-alpha-s1-1', '2', '⟨2⟩1.'],
		['', '2', '⟨2⟩<span class="sc">qed</span>.'],
		['fx-alpha-s2', '1', '⟨1⟩2.'],
		['', '1', '⟨1⟩<span class="sc">qed</span>.'],
	]);
	assert.match(h, /<span class="pf-label">Proof:<\/span> By/);
	assert.match(h, /<a class="ref ref-step" href="#fx-alpha-s1-1">⟨2⟩1<\/a>/);
	assert.match(h, /<span class="qed-mark" aria-hidden="true"><\/span><\/div>/);
});

test('equations are numbered per node; align lines get \\tag; refs resolve', () => {
	const h = alpha.html;
	assert.match(strip(h), /<div class="equation numbered" id="fx-alpha-eq-witness"><math\/><span class="eqno">\(1\)<\/span><\/div>/);
	// the align: lines 1 and 3 numbered (2), (3); the \nonumber line not
	const tags = [...h.matchAll(/<mtext class="tml-tag">\((\d+)\)<\/mtext>/g)].map((m) => +m[1]);
	assert.deepEqual(tags, [2, 3]);
	assert.match(h, /<span class="eq-anchor" id="fx-alpha-eq-two"><\/span>/);
	assert.match(h, /<a class="ref ref-eq" href="#fx-alpha-eq-witness">\(1\)<\/a> and <a class="ref ref-eq" href="#fx-alpha-eq-two">\(2\)<\/a>/);
	// the annotation keeps the TeX as written (with \label and \nonumber, without \tag); pandoc
	// 3.1.3 keeps the newline after the opening $$ in the maths, so the TeX may start with it
	assert.match(h, /<annotation encoding="application\/x-tex">\n?\\begin\{align\}\na &amp;= b \\label\{eq-two\}\\\\\nc &amp;= d \\nonumber/);
	assert.doesNotMatch(h, /annotation[^>]*>[^<]*\\tag\{/);
	// the second node starts again at (1), with its own ids
	assert.match(strip(beta.html), /id="fx-beta-eq-witness"><math\/><span class="eqno">\(1\)<\/span>/);
	assert.equal(alpha.counts.numbered, 3);
});

test('a reference to a label of another node: @node:label', () => {
	assert.match(beta.html, /<a class="ref ref-eq ref-other" data-node="fx-alpha" href="#fx-alpha-eq-two">\(2\)<\/a>/);
	assert.match(beta.html, /<a class="ref unresolved" data-ref="fx-alpha:eq-nothing">/);
});

test('a bare label of another node resolves across the collection (LaTeX labels were global)', () => {
	assert.match(beta.html, /<a class="ref ref-eq ref-other" data-node="fx-alpha" href="#fx-alpha-eq-two">\(2\)<\/a> again/);
	assert.ok(!beta.unresolved.includes('eq-two'));
});

test('ids are unique across the collection', () => {
	const ids = [...nodes.html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
	const dup = ids.filter((x, k) => ids.indexOf(x) !== k);
	assert.deepEqual(dup, []);
});

test('hypotheses, usehyp, statements, remarks, check', () => {
	const h = strip(alpha.html);
	assert.match(h, /<div class="hyp" id="fx-alpha-H1"><span class="hyp-tag">H1<\/span><div class="hyp-body">/);
	assert.match(h, /<strong class="usehyp"><a href="#fx-alpha-H1">H1<\/a>–<a href="#fx-alpha-H2">H2<\/a><\/strong>/);
	assert.match(h, /<div class="statement">\n<p><span class="env-label">Statement<\/span> <span class="env-title">\(Graph, witnesses and optimal laws of /);
	assert.match(h, /<div class="remark">\n<p><span class="env-label">Remark<\/span>\. A remark/);
	assert.match(h, /<div class="check">\n<p><span class="env-label">Check<\/span>\. The numbers agree/);
	assert.match(h, /<p class="continued">and the maximum is attained/);
});

test('an unresolved reference is marked and reported', () => {
	assert.match(alpha.html, /<a class="ref unresolved" data-ref="eq-missing">@eq-missing<\/a>/);
	// a hypothesis cited but not stated: bold, unlinked, a warning (as \usehyp in LaTeX)
	assert.match(beta.html, /<strong class="usehyp"><span class="unlinked">H7<\/span><\/strong>/);
	assert.ok(beta.warnings.some((w) => /hypothesis H7 is cited but not stated/.test(w)));
	assert.ok(alpha.unresolved.includes('eq-missing'));
	assert.ok(alpha.warnings.some((w) => /unresolved reference eq-missing/.test(w)));
	// a node id that is neither a file nor a row of dag.md
	assert.match(alpha.html, /<a class="ref ref-node unresolved" data-ref="fx-absent">fx-absent<\/a>/);
});

test('document: sections numbered, refs, node and dictionary links, title block', () => {
	const r = printDocument('summary', { mdRoot: FX });
	const h = strip(r.html);
	assert.match(h, /<h2 id="sec-question"><span class="secno">1<\/span> The question<\/h2>/);
	assert.match(h, /<h3 id="a-subsection"><span class="secno">1\.1<\/span> A subsection<\/h3>/);
	assert.match(h, /<a class="ref ref-sec" href="#sec-tools">§2<\/a>/);
	assert.match(h, /<a class="ref ref-eq" href="#eq-sum">\(1\)<\/a>/);
	assert.match(h, /<a class="ref ref-node" href="nodes.html#fx-alpha">fx-alpha<\/a>/);
	assert.match(h, /<a class="ref ref-dict" href="dictionary.html#roof">roof<\/a>/);
	assert.match(h, /<a class="ref ref-dict unresolved" data-ref="nope">nope<\/a>/);
	assert.match(h, /<p class="idbox">CR 2<\/p>\n<p class="dateline">Version 2 · 8 December 2026<\/p>/);
	assert.match(h, /<h1 class="title" id="title">Convex roofs as measures, operators and bosons<\/h1>\n<p class="subtitle">Summary of the current state<\/p>\n<hr class="title-rule">/);
	assert.match(r.page, /^<!doctype html>\n<html lang="en" data-direction="series">/);
	assert.match(r.page, /<link rel="stylesheet" href="..\/styles\/print.css">/);
	assert.doesNotMatch(r.page, /<script|https?:\/\//);
	assert.equal(r.counts.numbered, 2);
});

// bad.md holds two formulas Temml refuses: `$\frac{1}{$` (pandoc reads it as maths: the opening $
// is followed and the closing $ preceded by a non-space) and `$\nosuchmacro$`. Both are reported.
test('a formula Temml refuses is a build error naming document and formula', () => {
	assert.throws(() => renderDoc(path.join(FX, 'bad.md'), { mdRoot: FX }), (e) => {
		assert.ok(e instanceof MathError);
		assert.match(e.message, /^bad: Temml: .*\\frac\{1\}\{/);
		assert.match(e.message, /^bad: Temml: .*\\nosuchmacro/m);
		assert.match(e.message, /formula: \\frac\{1\}\{$/m);
		assert.match(e.message, /formula: \\nosuchmacro$/m);
		assert.equal(e.errors.length, 2);
		return true;
	});
});

test('--tolerant turns it into span.math-error and a warning', () => {
	const r = renderDoc(path.join(FX, 'bad.md'), { mdRoot: FX, tolerant: true });
	assert.match(r.body, /<span class="math-error" data-tex="\\frac\{1\}\{">/);
	assert.match(r.body, /<span class="math-error" data-tex="\\nosuchmacro">/);
	assert.ok(r.warnings.some((w) => /Temml error/.test(w)));
	assert.deepEqual(r.mathErrors.map((x) => x.tex), ['\\frac{1}{', '\\nosuchmacro']);
});

test('front-matter macros are read and merged', () => {
	assert.deepEqual(docMacros("---\nid: x\nmacros:\n  '\\src': '\\mathrm{src}'\n  \"\\\\v\": \"\\\\mathbf{#1}\"\ntitle: t\n---\n"), { '\\src': '\\mathrm{src}', '\\v': '\\mathbf{#1}' });
	assert.match(alpha.html, /<mi mathvariant="normal">src<\/mi>|<mtext>src<\/mtext>|<mi>src<\/mi>/);
});

test('--all writes the print documents and report.json', () => {
	const out = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-render-test-'));
	const md = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-render-md-'));
	fs.cpSync(FX, md, { recursive: true });
	fs.rmSync(path.join(md, 'bad.md'));
	const rep = buildAll({ mdRoot: md, outRoot: out, dag });
	assert.ok(rep.ok);
	for (const d of ['dictionary', 'nodes', 'summary']) assert.ok(fs.existsSync(path.join(out, 'print', `${d}.html`)), d);
	const j = JSON.parse(fs.readFileSync(path.join(out, 'print', 'report.json'), 'utf8'));
	assert.equal(j.docs.nodes.numberedDisplays, 4);
	assert.ok(j.unresolved.length >= 2);
	assert.ok(fs.readdirSync(path.join(out, 'fonts')).some((f) => f.endsWith('.woff2')));
});

test('family pages keep DAG order, local links and cross-family equation targets', (t) => {
	const root = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-families-'));
	t.after(() => fs.rmSync(root, { recursive: true, force: true }));
	const dir = path.join(root, 'md', 'nodes');
	fs.mkdirSync(dir, { recursive: true });
	const order = ['aa-two', 'bb-one', 'aa-one'];
	fs.writeFileSync(path.join(dir, '_order.json'), JSON.stringify(order));
	for (const id of order) {
		const body = id === 'aa-two' ? 'See [aa-one]{.node}, [bb-one]{.node} and @bb-one:eq-value.'
			: '$$\nx=1\n$$ {#eq-value}';
		fs.writeFileSync(path.join(dir, id + '.md'), `---\nid: ${id}\ntitle: ${id}\n---\n\n${body}\n`);
	}
	const print = path.join(root, 'print');
	buildAll({ mdRoot: path.dirname(dir), outRoot: root, only: ['nodes'], dag: new Map(order.map((id) => [id, 'draft'])) });
	assert.deepEqual(JSON.parse(fs.readFileSync(path.join(print, 'nodes.report.json'))).families, ['nodes-aa', 'nodes-bb']);
	const aa = fs.readFileSync(path.join(print, 'nodes-aa.html'), 'utf8');
	assert.deepEqual([...aa.matchAll(/<section class="node" id="([^"]+)"/g)].map(([, id]) => id), ['aa-two', 'aa-one']);
	assert.match(aa, /class="ref ref-node" href="#aa-one"/);
	assert.match(aa, /href="nodes-bb\.html#bb-one"/);
	assert.match(aa, /href="nodes-bb\.html#bb-one-eq-value">\(1\)/);
	assert.match(fs.readFileSync(path.join(print, 'nodes-bb.html'), 'utf8'), /id="bb-one-eq-value"/);
});

test('a node restated in its own file answers to both ids (FORMAT.md, deviation 9)', (t) => {
	const root = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-restated-'));
	t.after(() => fs.rmSync(root, { recursive: true, force: true }));
	const dir = path.join(root, 'md', 'nodes');
	fs.mkdirSync(dir, { recursive: true });
	// what the converter writes for nodes/aa-one.tex whose head is \nodehead{aa-one-2}
	fs.writeFileSync(path.join(dir, '_order.json'), JSON.stringify([{ id: 'aa-one-2', status: 'accepted', restates: 'aa-one' }, { id: 'bb-one', status: 'draft' }]));
	fs.writeFileSync(path.join(dir, 'aa-one-2.md'), '---\nid: "aa-one-2"\nrestates: "aa-one"\ntitle: "Two"\nstatus: "accepted"\n---\n\n*Restates [aa-one]{.node}.*\n');
	fs.writeFileSync(path.join(dir, 'bb-one.md'), '---\nid: "bb-one"\ntitle: "One"\n---\n\nSee [aa-one]{.node} and [aa-one-2]{.node}.\n');
	const print = path.join(root, 'print');
	buildAll({ mdRoot: path.dirname(dir), outRoot: root, only: ['nodes'], dag: new Map([['aa-one', 'rejected'], ['aa-one-2', 'accepted'], ['bb-one', 'draft']]) });
	const aa = fs.readFileSync(path.join(print, 'nodes-aa.html'), 'utf8');
	assert.match(aa, /<section class="node" id="aa-one-2" data-status="accepted"(?! data-status-file)[^>]*>\n<header class="nodehead" id="aa-one">/);
	assert.match(aa, /class="ref ref-node" href="#aa-one"/);
	const bb = fs.readFileSync(path.join(print, 'nodes-bb.html'), 'utf8');
	assert.match(bb, /href="nodes-aa\.html#aa-one"/);
	assert.match(bb, /href="nodes-aa\.html#aa-one-2"/);
	assert.doesNotMatch(aa + bb, /unresolved|absent/);
});

// FORMAT.md, deviation 10: Unicode super- and subscripts the code face lacks, in inline code
test('inline code: sub- and superscripts the code face lacks become <sub>/<sup>', (t) => {
	const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-codescripts-'));
	t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
	const md = path.join(dir, 'cs-one.md');
	fs.writeFileSync(md, [
		'---', 'id: "cs-one"', 'title: "Scripts in code"', '---', '',
		'Norm `‖·‖₁`, order `λ₁ < λ₂`, `ε₂(c) = h₂(x)`, part `λ_max(W)₊`, power `tr σ_ψⁿ`,',
		'`u = 2⁻⁵³`, `10⁻¹²`, kept `r²` and `2³`; text λ₁ outside code is not code.', '',
		'| bound | value |', '|---|---|', '| `‖ρ^Γ‖₁` | 1 |', '',
	].join('\n'));
	const h = renderDoc(md, { mdRoot: dir }).body;
	assert.match(h, /<code>‖·‖<sub>1<\/sub><\/code>/);
	assert.match(h, /<code>λ<sub>1<\/sub> &lt; λ<sub>2<\/sub><\/code>/);
	assert.match(h, /<code>ε<sub>2<\/sub>\(c\) = h<sub>2<\/sub>\(x\)<\/code>/);
	assert.match(h, /<code>λ_max\(W\)<sub>\+<\/sub><\/code>/);
	assert.match(h, /<code>tr σ_ψ<sup>n<\/sup><\/code>/);
	// a run with one character the face lacks is set whole: ⁻⁵³ → −53 (U+2212, as NFKC)
	assert.match(h, /<code>u = 2<sup>−53<\/sup><\/code>/);
	assert.match(h, /<code>10<sup>−12<\/sup><\/code>/);
	// runs the face can set are left as they are
	assert.match(h, /<code>r²<\/code>/);
	assert.match(h, /<code>2³<\/code>/);
	assert.match(h, /text λ₁ outside/);
	assert.match(h, /<td[^>]*><code>‖ρ\^Γ‖<sub>1<\/sub><\/code><\/td>/);
	assert.doesNotMatch(h, /<code>[^<]*[₀-₉₊₋ⁿ]/);
});

test('inline code rule: fenced code blocks and program output are left untouched', (t) => {
	const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-codeblock-'));
	t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
	const md = path.join(dir, 'cs-two.md');
	fs.writeFileSync(md, [
		'---', 'id: "cs-two"', 'title: "Blocks"', '---', '',
		'```', 'x₁ = 2⁻⁵³ + yⁿ', '```', '',
		'``` {.output src="runs/x.txt"}', 'ε₂ = 0.5', '```', '',
	].join('\n'));
	const h = renderDoc(md, { mdRoot: dir }).body;
	assert.match(h, /<pre><code>x₁ = 2⁻⁵³ \+ yⁿ\n?<\/code><\/pre>/);
	assert.match(h, /<pre class="output"[^>]*><code>ε₂ = 0\.5\n?<\/code><\/pre>/);
	assert.doesNotMatch(h, /<sub>|<sup>/);
});
