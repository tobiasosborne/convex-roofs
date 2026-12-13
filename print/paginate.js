// print/paginate.js — runs inside headless Chromium on print/build/print/<doc>.html, with Paged.js
// 0.4.3 (window.Paged) already loaded. Adapted from ~/Projects/PicoGPT.jl/print/paginate.js.
//
//   window.__roofsPaginate({ xpages, scales }) → { pages, ms, meta, outline, xrefs, displays,
//                                                  scales, diagnostics } | { error }
//
// It paginates the page's own HTML and CSS with the Paged.js Previewer and adds:
//
//   1. Running heads and folios (design/DESIGN.md §5), drawn as DOM on each page after it is
//      laid out: verso = folio at the outer corner, the project name centred; recto = the short
//      title (in the node collection: the node in force) centred, folio at the outer corner.
//      The first page has no head and a centred folio at the foot.
//   2. Wide displays, by the rule of design/DESIGN.md §6 (the advisor's ruling of 2026-12-09):
//      a display wider than its measure extends into the outer margin, up to the page edge less
//      GAP; a display wider still is set smaller to fit, to no less than MIN_SCALE (85 %), with a
//      line in the build report (the build passes `scales` back in, so the reduction is in force
//      before the page is laid out). One that would need less than 85 % is marked `fail`: the
//      build fails and names its source line (the source must break the display).
//   3. The first block on a page loses its top margin; a word is not divided across a page turn.
//   4. Cross-reference page numbers: a reference to a node, section or dictionary entry whose
//      target is on another spread gets "(p. N)". build.mjs repeats passes until they settle.
//   5. An audit: text or a display lost off a page, text in the margins, holes, unresolved
//      references, maths errors, fonts that failed to load, duplicate ids.
(() => {
	const PX_PER_PT = 96 / 72;
	const PX_PER_MM = 96 / 25.4;
	const GAP = 18 * PX_PER_PT;      // a display stops this far (0.25 in) short of the trimmed edge
	const MIN_SCALE = 0.85;          // the smallest size a display may be set at (DESIGN.md §6)
	const UNDERFULL = 0.30;          // report pages whose text stops this far (fraction) above the foot
	const PROJECT = 'Convex roofs';  // the verso running head (roofs.cls \journalname)

	const diag = { errors: [], warnings: [], notes: [] };
	const displays = {};             // data-pg-disp → { id, tex, page, over, how, scale }
	const promote = new Set();        // inline formulae wider than a full line
	const needScale = {};            // data-pg-disp → factor the next pass must apply
	let META = {};                   // the article's data-* (doc, shorttitle, …)
	const pageNo = (el) => +(el.closest('.pagedjs_page')?.dataset.pageNumber ?? 0);
	const plain = (el) => {
		const c = el.cloneNode(true);
		c.querySelectorAll('annotation, .secno, .pg-xpage').forEach((n) => n.remove());
		return c.textContent.replace(/\s+/g, ' ').trim();
	};
	// the TeX as written in the source (the first formula of the unit), for finding its line
	const texSrc = (unit) => unit.querySelector('annotation[encoding="application/x-tex"]')?.textContent ?? '';
	const texOf = (unit) => [...unit.querySelectorAll('annotation[encoding="application/x-tex"]')].map((a) => a.textContent.trim()).join(' | ') || plain(unit).slice(0, 80);
	// the display's own id, else the nearest step/section/node that has one (not Paged.js's page ids)
	const where = (el) => {
		if (el.id) return el.id;
		const parts = [];
		for (let e = el.parentElement; e && !e.matches('article, .pagedjs_page'); e = e.parentElement) if (e.id && !parts.length) parts.push(e.id);
		return parts[0] ?? '';
	};
	// a length custom property of the page geometry (print/styles/page-<shape>.css), in px
	const lengthVar = (host, name, fallbackPt) => {
		const probe = document.createElement('div');
		probe.style.cssText = `position:absolute;visibility:hidden;width:var(${name}, ${fallbackPt}pt)`;
		host.appendChild(probe);
		const w = probe.getBoundingClientRect().width;
		probe.remove();
		return w || fallbackPt * PX_PER_PT;
	};
	const twoSided = () => (getComputedStyle(document.querySelector('.pagedjs_page') ?? document.documentElement).getPropertyValue('--pg-twoside').trim() || '1') !== '0';

	// ── the pre-pass, on the unpaginated document ─────────────────────────────────────
	function setSuperscripts(root) {
		// In the source an exponent may already be a string of raised Unicode
		// characters. Set it in the current face as a superscript when printing.
		const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
		const exponents = /[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ᵀ]+/g;
		const raised = [];
		for (let t; (t = walker.nextNode());) {
			if (t.data.search(exponents) >= 0 && !t.parentElement.closest('math, svg, sup')) raised.push(t);
		}
		for (const t of raised) {
			const fragment = document.createDocumentFragment();
			let end = 0;
			for (const m of t.data.matchAll(exponents)) {
				const sup = document.createElement('sup');
				sup.textContent = m[0].normalize('NFKC');
				fragment.append(t.data.slice(end, m.index), sup);
				end = m.index + m[0].length;
			}
			fragment.append(t.data.slice(end));
			t.replaceWith(fragment);
		}
	}

	const statement = '.statement, .theorem, .lemma, .proposition, .corollary, .definition';
	const isProof = (el) => el?.matches('.proof') || (el?.matches('p') &&
		/^(?:proof|idea of the proof)\.?$/i.test(el.firstElementChild?.matches('em,strong') ? el.firstElementChild.textContent.trim() : ''));

	function prepareProofs(root) {
		// The square belongs to the last line. Give its final text block the
		// square's depth before measuring; place the ink on its last fragment.
		for (const [i, mark] of [...root.querySelectorAll('.proof > .qed-mark')].entries()) {
			let end = mark.previousElementSibling;
			while (end?.matches('div:not(.equation), section, ul, ol, li, blockquote') && end.lastElementChild) end = end.lastElementChild;
			if (!end) continue;
			end.dataset.pgProofEnd = String(i);
			mark.remove();
		}
		for (const fig of root.querySelectorAll('figure')) {
			if (!fig.previousElementSibling?.matches(statement)) continue;
			const figures = [fig];
			let proof = fig.nextElementSibling;
			while (proof?.matches('figure')) {
				figures.push(proof);
				proof = proof.nextElementSibling;
			}
			if (!isProof(proof)) continue;
			while (proof.nextElementSibling?.matches('.equation, p.continued')) proof = proof.nextElementSibling;
			proof.after(...figures);
		}
	}

	function prepareInlineMath(root, opts) {
		// The screen HTML offers breaks at TeX operators for narrow phones.
		// In print the complete source formula (and terminal punctuation)
		// travels as one inline box, even when Paged.js rebuilds a paragraph.
		for (const k of opts.promote ?? []) promote.add(k);
		let inlineIndex = 0;
		for (const first of root.querySelectorAll('math:not([display="block"]):not(.math-cont)')) {
			const group = document.createElement('span');
			group.className = 'pg-inline';
			const key = `inline-${inlineIndex++}`;
			group.dataset.pgInline = key;
			if (promote.has(key)) {
				group.classList.add('pg-display', 'pg-promoted');
				group.dataset.pgDisp = key;
				if (opts.scales?.[key]) {
					group.dataset.pgScale = String(opts.scales[key]);
					group.style.fontSize = `${100 * opts.scales[key]}%`;
				}
			}
			const unit = first.closest('.math-punct') ?? first;
			unit.before(group);
			group.append(unit);
			while (group.nextSibling?.nodeName === 'WBR') {
				const br = group.nextSibling, part = br.nextSibling;
				const math = part?.matches?.('math.math-cont') ? part : part?.querySelector?.(':scope > math.math-cont');
				if (!math) break;
				const row = first.querySelector('semantics > mrow') ?? first;
				row.append(...math.firstElementChild.childNodes);
				br.remove();
				if (part !== math) { math.remove(); group.append(...part.childNodes); }
				part.remove();
			}
		}
	}

	function prepare(root, opts) {
		prepareProofs(root);
		if (root.dataset.doc === 'nodes') setSuperscripts(root);
		// In a narrow print column, read one question at a time. Move each
		// source cell intact and repeat the column labels alongside its answers.
		for (const table of root.querySelectorAll('.compact-table > table')) {
			const headers = [...(table.tHead?.rows[0]?.cells ?? [])];
			const rows = [...table.tBodies].flatMap((body) => [...body.rows]);
			// Only plain rectangular tables have one unambiguous label per cell.
			if (headers.length < 2 || table.tHead.rows.length !== 1 || table.tFoot || !rows.length ||
				table.querySelector('[colspan], [rowspan]') || rows.some((row) => row.cells.length !== headers.length)) continue;
			const groups = document.createDocumentFragment();
			for (const row of rows) {
				const cells = [...row.cells];
				const group = document.createElement('table');
				if (row === rows[0]) {
					if (table.id) group.id = table.id;
					if (table.caption) group.append(table.caption);
				}
				const title = group.createTHead().insertRow();
				title.append(headers[0].cloneNode(true), cells[0]);
				const body = group.createTBody();
				for (let i = 1; i < cells.length; i++) {
					const label = headers[i].cloneNode(true);
					label.scope = 'row';
					body.insertRow().append(label, cells[i]);
				}
				groups.append(group);
			}
			table.replaceWith(groups);
		}
		prepareInlineMath(root, opts);
		// what must never reach the PDF
		for (const a of root.querySelectorAll('a.ref.unresolved')) (opts.tolerant ? diag.warnings : diag.errors).push(`unresolved reference: “${plain(a) || a.getAttribute('href') || '?'}”${a.closest('[id]') ? ` (in #${a.closest('[id]').id})` : ''}`);
		for (const m of root.querySelectorAll('.math-error')) (opts.tolerant ? diag.warnings : diag.errors).push(`maths error (Temml): ${(m.dataset.tex ?? m.textContent).slice(0, 100)}${m.closest('section[id]') ? ` (in #${m.closest('section[id]').id})` : ''}`);
		// block displays: one unit per display (the numbered .equation, or the bare <math>)
		let k = 0;
		for (const m of root.querySelectorAll('math[display="block"]')) {
			const unit = m.closest('.equation') ?? m;
			if (unit.dataset.pgDisp) continue;
			unit.dataset.pgDisp = String(k);
			if (unit.previousElementSibling?.tagName === 'P') unit.dataset.pgLead = '1';
			unit.classList.add('pg-display');
			const f = opts.scales?.[k];
			if (f) {
				for (const mm of unit.matches('math') ? [unit] : unit.querySelectorAll('math[display="block"]')) mm.style.fontSize = `${(f * 100).toFixed(2)}%`;
				unit.dataset.pgScale = String(f);
			}
			k++;
		}
		// running-head material
		for (const s of root.querySelectorAll('section.node[id]')) s.dataset.pgRh = s.id;
		// cross-references that may carry a page number
		let xi = 0;
		for (const a of root.querySelectorAll('a.ref-node[href^="#"], a.ref-sec[href^="#"], a.ref-dict[href^="#"]')) {
			const i = String(xi++);
			a.dataset.xi = i;
			const p = opts.xpages?.[i];
			if (!p) continue;
			const span = document.createElement('span');
			span.className = 'pg-xpage';
			span.textContent = ` (p. ${p})`;
			a.after(span);
		}
		// The reference keys above belong to the source order, on every pass.
		placeFigures(root, opts.defer);
	}

	// Each move names a real gap in the original sibling list. A statement and
	// its proof, and a lead-in, display and continuation have no gap between them.
	const floatPlans = new Map();
	const barrier = 'h1, h2, h3, h4, h5, h6, figure, section, nav, header, .nodehead, .footnotes';
	function placeFigures(root, previous = {}) {
		let serial = 0;
		const moves = [];
		for (const fig of root.querySelectorAll('figure.figure[id]')) {
			const siblings = [...fig.parentElement.children];
			const index = siblings.indexOf(fig);
			const slots = new Map();
			for (const direction of [-1, 1]) {
				for (let k = direction; siblings[index + k]; k += direction) {
					const block = siblings[index + k];
					if (block.matches(barrier)) break;
					block.dataset.pgBlock ??= String(serial++);
					const right = direction > 0 ? block.nextElementSibling : block;
					if (right?.matches('.equation, .pg-display, p.continued') || isProof(right)) continue;
					slots.set(k, block.dataset.pgBlock);
				}
			}
			floatPlans.set(fig.id, slots);
			const k = previous[fig.id];
			if (slots.has(k)) moves.push([fig, siblings[index + k], k]);
		}
		for (const [fig, anchor, k] of moves) {
			if (k > 0) anchor.after(fig);
			else anchor.before(fig);
			diag.notes.push(`figure ${fig.id} floats ${k > 0 ? 'past' : 'before'} ${Math.abs(k)} block(s) of its text`);
		}
	}

	const FLOAT_HOLE = 0.12;
	function footSpace(content) {
		const A = content.getBoundingClientRect();
		let bottom = A.top;
		for (const el of content.querySelectorAll('p, li, h1, h2, h3, h4, tr, .pg-display, hr, dd, dt, figure, pre, svg, img, .qed-mark, .nodehead, nav')) {
			// A block can have another fragment in the invisible overflow column.
			// Taking the union of its boxes would credit the blank foot as content.
			for (const r of el.getClientRects()) {
				if (r.height && r.left < A.right - 1 && r.right > A.left) bottom = Math.max(bottom, r.bottom);
			}
		}
		return {height: A.height, gap: A.bottom - bottom};
	}
	function opener(content) {
		let block = content.querySelector(':scope > div')?.firstElementChild;
		while (block?.firstElementChild && (block.matches('article, section, div:not([class])') ||
			(block.dataset.splitFrom && block.matches('div:not(.equation), header, nav'))))
			block = block.firstElementChild;
		return block;
	}
	function forcedOpener(content) {
		const forced = /^(page|left|right|recto|verso)$/;
		for (let e = content.querySelector(':scope > div')?.firstElementChild; e; e = e.firstElementChild) {
			if (e.dataset.splitFrom) continue;
			if (forced.test(e.dataset.breakBefore || getComputedStyle(e).breakBefore) || forced.test(e.dataset.previousBreakAfter)) return true;
			if (!e.matches('section, article, div, header, nav')) break;
		}
		return false;
	}
	function floats(previous = {}) {
		const out = {...previous};
		const pages = [...document.querySelectorAll('.pagedjs_page_content')];
		const figures = [...document.querySelectorAll('.pagedjs_pages figure.figure[id]')];
		for (let i = 1; i < pages.length; i++) {
			const {height, gap} = footSpace(pages[i - 1]);
			if (gap / height <= FLOAT_HOLE || forcedOpener(pages[i])) continue;
			const first = opener(pages[i]);
			if (!first) continue;
			if (first.matches('figure.figure[id]')) {
				const plan = floatPlans.get(first.id);
				const old = previous[first.id] ?? 0;
				if (!plan || old < 0 || (old > 0 && gap / height <= UNDERFULL)) continue;
				const next = [...plan.keys()].find(k => k > old);
				if (next !== undefined) out[first.id] = next;
			} else if (gap / height > UNDERFULL && first.dataset.pgBlock && !first.dataset.splitFrom) {
				// Bring a nearby figure ahead of the kept block if the complete
				// illustration and caption fit in the unused space in this section.
				for (const fig of figures) {
					if (out[fig.id] || pageNo(fig) < i + 1 || pageNo(fig) > i + 2) continue;
					const plan = floatPlans.get(fig.id);
					const slot = [...plan].find(([k, id]) => k < 0 && id === first.dataset.pgBlock);
					const m = getComputedStyle(fig);
					if (slot && fig.getBoundingClientRect().height + parseFloat(m.marginTop) + parseFloat(m.marginBottom) <= gap) {
						out[fig.id] = slot[0];
						break;
					}
				}
			}
		}
		return out;
	}

	function beforeBlock(block, overflow, rendered) {
		const before = document.createRange();
		before.setStart(rendered, 0);
		before.setEndBefore(block);
		if (!before.toString().trim() && !before.cloneContents().querySelector('img, svg, math')) return;
		const range = overflow.cloneRange();
		range.setStartBefore(block);
		return range;
	}

	function overflowElement(range) {
		const c = range.startContainer;
		const node = c.nodeType === Node.ELEMENT_NODE ? c.childNodes[range.startOffset] ?? c : c;
		return node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement;
	}

	function strandedTitle(el, cut) {
		const env = el.closest('.step, ' + statement);
		if (!env || env.dataset.splitFrom) return;
		const p = env.firstElementChild;
		const title = env.matches('.step') ? env.querySelector(':scope > .step-tag') :
			p?.querySelector(':scope > .env-title') ?? p?.querySelector(':scope > .env-label');
		if (!title) return;
		const body = document.createRange();
		body.setStartAfter(title);
		body.setEnd(cut.startContainer, cut.startOffset);
		const kept = body.cloneContents();
		kept.querySelectorAll('.pf-label').forEach(label => label.remove());
		if (!kept.textContent.replace(/^[.\s]+/, '') && !kept.querySelector('math, img, svg')) return env;
	}

	class RoofsKeepInline extends window.Paged.Handler {
		onOverflow(overflow, rendered) {
			if (!overflow) return;
			const el = overflowElement(overflow);
			const block = strandedTitle(el, overflow) ?? el.closest('.pg-inline');
			if (block) return beforeBlock(block, overflow, rendered);
		}
	}

	// A table row is never divided (break-inside: avoid, §B of print.css). Paged.js looks for the
	// break at the first node that starts below the foot of the page and keeps everything before
	// it. A row that ends just above the foot is kept, but once the table is cut after it, the
	// table's closing rule (border-bottom, collapsed) is set under it and crosses the foot by a
	// fraction of a point; the row then overflows into the next column, off the page, and is lost
	// from the PDF (al-fast, al-race: the row at a page turn of a compact table, ending 0.1 px above
	// the foot). The same happens to a row that itself crosses the foot. The break goes before the
	// first row that, with its table's closing rule, does not end above the foot.
	function crossingRow(overflow, rendered, bounds) {
		if (!bounds) return;
		const rules = new Map();
		const rule = (table) => {
			if (!rules.has(table)) rules.set(table, parseFloat(getComputedStyle(table).borderBottomWidth) || 0);
			return rules.get(table);
		};
		for (const tr of rendered.querySelectorAll('tr')) {
			const table = tr.closest('table');
			if (!table || tr.getBoundingClientRect().bottom + rule(table) <= bounds.bottom) continue;
			// only a row before the cut (a row after it goes to the next page anyway)
			const at = document.createRange();
			at.selectNode(tr);
			if (at.compareBoundaryPoints(Range.START_TO_START, overflow) >= 0) return;
			return tr;
		}
	}

	class RoofsTables extends window.Paged.Handler {
		onOverflow(overflow, rendered, bounds) {
			if (!overflow) return;
			const crossing = crossingRow(overflow, rendered, bounds);
			if (crossing) {
				// the question row and the first answer of a compact group go together, as below
				const table = crossing.closest('table');
				const first = table.tHead && !table.dataset.splitFrom && (crossing.parentElement === table.tHead || crossing === table.tBodies[0]?.rows[0]);
				return beforeBlock(first ? table : crossing, overflow, rendered);
			}
			const el = overflowElement(overflow);
			const table = el.closest('table');
			if (!table?.tHead || table.dataset.splitFrom) return;
			const row = table.tBodies[0]?.rows[0];
			if (!row || row.contains(el) || (row.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_PRECEDING))
				return beforeBlock(table, overflow, rendered);
		}
		renderNode(clone, source) {
			if (clone.nodeType !== 1) return;
			const table = clone.closest('table[data-split-from]');
			if (!table || table.tHead) return;
			const original = source.closest('table');
			if (!original?.tHead) return;
			for (const part of original.querySelectorAll(':scope > colgroup, :scope > thead')) {
				const copy = part.cloneNode(true);
				copy.dataset.pgRepeated = 'true';
				for (const el of [copy, ...copy.querySelectorAll('*')]) {
					for (const attr of ['id', 'data-id', 'data-ref', 'data-xi']) el.removeAttribute(attr);
				}
				table.insertBefore(copy, table.tBodies[0] ?? null);
			}
		}
	}

	// ── a word is never divided across a page turn (PicoGPT) ─────────────────────────
	class RoofsWords extends window.Paged.Handler {
		// Paged.js locates a rendered text child by substring in its source parent.
		// A short sibling such as " (" can match a much earlier sentence. Track
		// clone identity instead, including the offset of a resumed text node.
		sourceText = new WeakMap();
		onPageLayout(wrapper, start) { this.start = start; }
		renderNode(clone, source) {
			if (clone.nodeType === Node.TEXT_NODE) {
				this.sourceText.set(clone, { node: source, offset: source === this.start?.node ? this.start.offset : 0 });
			} else if (clone.hasChildNodes()) {
				const src = document.createTreeWalker(source, NodeFilter.SHOW_TEXT);
				const dst = document.createTreeWalker(clone, NodeFilter.SHOW_TEXT);
				for (let text; (text = dst.nextNode());) this.sourceText.set(text, { node: src.nextNode(), offset: 0 });
			}
		}
		onBreakToken(breakToken, overflow) {
			if (!breakToken || !overflow) return;
			const c = overflow.startContainer;
			const inText = c.nodeType === Node.TEXT_NODE;
			const at = inText ? c : c.childNodes[overflow.startOffset];
			const src = this.sourceText.get(at);
			if (src && (inText || breakToken.node !== src.node.parentNode || src.node.previousSibling)) {
				breakToken.node = src.node;
				breakToken.offset = src.offset + (inText ? overflow.startOffset : 0);
			}
			if (breakToken.node?.nodeType !== 3 || !breakToken.offset) return;
			if (overflow.startContainer.nodeType !== 3) return;
			const t = breakToken.node.textContent;
			const isW = (c) => !!c && /[\p{L}\p{N}­'’]/u.test(c);
			let o = breakToken.offset;
			if (!(isW(t[o - 1]) && isW(t[o]))) return;
			while (o > 0 && isW(t[o - 1])) o--;
			const delta = breakToken.offset - o;
			if (o === 0 || overflow.startOffset - delta < 0) return;
			overflow.setStart(overflow.startContainer, overflow.startOffset - delta);
			breakToken.offset = o;
		}
	}

	// ── the first block on a page sits at the head of the text block ───────────────────
	class RoofsPageTop extends window.Paged.Handler {
		onPageLayout(wrapper) { if (wrapper !== this.w) { this.w = wrapper; this.done = false; } }
		renderNode(clone) {
			if (this.done || !this.w || clone.nodeType !== 1) return;
			// only along the first branch of the page: every ancestor is its parent's first element
			for (let el = clone; el && el !== this.w; el = el.parentElement) if (el.previousElementSibling) { this.done = true; return; }
			if (!clone.dataset.splitFrom) clone.classList.add('pg-first');
			if (!/^(SECTION|ARTICLE|DIV|HEADER|NAV|MAIN)$/.test(clone.tagName) || clone.matches('.equation, .hyp, .statement')) this.done = true;
		}
	}

	// ── a display never starts a page alone after its lead-in line ─────────────────────
	// When the page breaks just before a display (a .pg-display unit) whose previous sibling is
	// the paragraph that leads into it ("… is closed (Fig. 4):"), the break moves back to the
	// start of that paragraph's last line, so the lead-in line goes over with its display. A
	// paragraph of two lines goes over whole (no single line left behind) unless it is the first
	// thing on the page, when nothing can be done and the break stays.
	const isDisplay = (n) => n?.nodeType === 1 && (n.matches('.pg-display') || !!n.querySelector?.(':scope > .pg-display:first-child'));
	function nextContent(c, o) {
		// the first node after the point (c, o) that is not white space, climbing out of ends
		let n;
		if (c.nodeType === 3) {
			if (c.textContent.slice(o).trim()) return null;
			n = c;
		} else if (c.childNodes[o]) n = c.childNodes[o];
		else n = c;
		const skip = (x) => x.nodeType === 3 ? !x.textContent.trim() : x.nodeType === 8;
		if (n === c) { while (n && !n.nextSibling) n = n.parentNode; n = n?.nextSibling; }
		else if (c.nodeType === 3) { while (n && !n.nextSibling) n = n.parentNode; n = n?.nextSibling; }
		while (n && skip(n)) { while (n && !n.nextSibling && skip(n)) n = n.parentNode; if (n && skip(n)) n = n.nextSibling; }
		return n;
	}
	// the starts of the lines of a rendered paragraph: [{node, offset} | {before: element}] per line
	function lineStarts(p) {
		const out = [];
		let lastTop = -Infinity;
		const push = (pos, rect) => {
			if (!rect || (!rect.width && !rect.height)) return;
			if (rect.top > lastTop + 3) { out.push(pos); lastTop = rect.top; }
			else lastTop = Math.max(lastTop, rect.top);
		};
		const walk = (el) => {
			for (const n of el.childNodes) {
				if (n.nodeType === 3) {
					const t = n.textContent;
					for (let i = 0; i < t.length; i++) {
						if (/\s/.test(t[i]) || (i > 0 && !/\s/.test(t[i - 1]))) continue;
						const r = document.createRange();
						r.setStart(n, i); r.setEnd(n, i + 1);
						push({ node: n, offset: i }, r.getClientRects()[0]);
					}
				} else if (n.nodeType === 1) {
					if (n.matches('math, .pg-inline, .math-punct, .eqno')) push({ before: n }, n.getClientRects()[0]);
					else walk(n);
				}
			}
		};
		walk(p);
		return out;
	}
	class RoofsKeepLeadIn extends window.Paged.Handler {
		onOverflow(overflow, rendered) {
			if (!overflow) return;
			const next = nextContent(overflow.startContainer, overflow.startOffset);
			if (!isDisplay(next)) return;
			const lead = next.previousElementSibling;
			if (!lead || lead.tagName !== 'P' || !rendered.contains(lead)) return;
			const lines = lineStarts(lead);
			if (!lines.length) return;
			let k = lines.length - 1;
			if (k === 1) k = 0;   // two lines: not split one and one
			const r = document.createRange();
			const at = lines[k];
			if (k === 0 && !lead.dataset.splitFrom) r.setStartBefore(lead);
			else if (at.before) r.setStartBefore(at.before);
			else r.setStart(at.node, at.offset);
			// nothing can go over if nothing of this page would stay before it
			const before = document.createRange();
			before.setStart(rendered, 0);
			before.setEnd(r.startContainer, r.startOffset);
			if (!before.toString().trim() && !before.cloneContents().querySelector('math, svg, img')) return;
			r.setEnd(overflow.endContainer, overflow.endOffset);
			const pn = +(lead.closest('.pagedjs_page')?.dataset.pageNumber ?? 0);
			diag.notes.push(`p. ${pn}: ${k === 0 ? 'the lead-in paragraph' : 'the last line of the lead-in'} before display ${where(next) || `${next.dataset.pgDisp}`} (after “…${plain(lead).slice(-36)}”) goes over with it`);
			return r;
		}
	}

	// ── a figure {width=wide}: into the outer margin, as a wide display ───────────────
	// Set when the figure is placed on its page (the side is known then), before the page is
	// measured, so the taller picture is laid out at its real height. It takes the outer margin
	// only as far as its drawn width needs, and stops GAP short of the trimmed edge.
	class RoofsWideFigures extends window.Paged.Handler {
		renderNode(clone, node) {
			if (clone.nodeType !== 1 || !clone.matches('figure.figure-wide') || clone.dataset.splitFrom) return;
			const pg = clone.closest('.pagedjs_page');
			const box = pg?.querySelector('.pagedjs_pagebox'), area = pg?.querySelector('.pagedjs_area');
			const svg = node.querySelector?.('svg.fig-svg');
			if (!box || !area || !svg) return;
			const B = box.getBoundingClientRect(), A = area.getBoundingClientRect(), F = clone.getBoundingClientRect();
			const outerLeft = twoSided() ? pg.classList.contains('pagedjs_left_page') : (A.left - B.left) > (B.right - A.right);
			const probe = document.createElement('div');
			probe.style.cssText = `position:absolute;visibility:hidden;width:${svg.style.maxWidth || '0px'}`;
			box.appendChild(probe);
			const natural = probe.getBoundingClientRect().width;
			probe.remove();
			const room = outerLeft ? (F.left - B.left) - GAP : (B.right - F.right) - GAP;
			const extra = Math.min(natural - F.width, room);
			if (!(extra > 0.75)) return;
			clone.style[outerLeft ? 'marginLeft' : 'marginRight'] = `${-extra}px`;
			clone.classList.add('pg-extended', outerLeft ? 'pg-extended--verso' : 'pg-extended--recto');
			clone.style.setProperty('--pg-measure', `${F.width}px`);
			clone.dataset.pgWide = `${(extra / PX_PER_PT).toFixed(1)} pt into the outer margin (${outerLeft ? 'left' : 'right'})`;
		}
		afterPageLayout(pageEl) {
			const A = pageEl.querySelector('.pagedjs_area')?.getBoundingClientRect();
			for (const f of pageEl.querySelectorAll('figure[data-pg-wide]')) if (A && f.getBoundingClientRect().left < A.right - 1) diag.notes.push(`p. ${pageEl.dataset.pageNumber}: figure ${f.id} ${f.dataset.pgWide}`);
		}
	}

	// ── running heads, folios, wide displays ───────────────────────────────────────────
	class RoofsPages extends window.Paged.Handler {
		constructor(chunker, polisher, caller) {
			super(chunker, polisher, caller);
			this.node = null;    // the node in force (collection)
			this.section = '';   // the h2 in force (other documents)
		}
		afterPageLayout(pageEl) {
			const box = pageEl.querySelector('.pagedjs_pagebox');
			const area = pageEl.querySelector('.pagedjs_area');
			const content = pageEl.querySelector('.pagedjs_page_content');
			if (!box || !area || !content) return;
			const n = +pageEl.dataset.pageNumber;
			const B = box.getBoundingClientRect();
			const A = area.getBoundingClientRect();
			if (this.twoside === undefined) {
				this.twoside = twoSided();
				this.sep = lengthVar(box, '--pg-headsep', 14);
				this.footskip = lengthVar(box, '--pg-footskip', 26);
			}
			// two-sided: the verso is the left page; one-sided (working): every page is a recto
			const verso = this.twoside && pageEl.classList.contains('pagedjs_left_page');
			// the outer margin: two-sided, the left of a verso and the right of a recto; one-sided,
			// the wider margin (the working page's 62 mm notes margin, on the left)
			const outerLeft = this.twoside ? verso : (A.left - B.left) > (B.right - A.right);
			// a page that breaks inside a <pre> before an indented line keeps the line end and the
			// indent ("\n  "): with pre-wrap that is one more, empty line, pushed into the overflow
			// column. The next page goes on from the next character, so the white space goes.
			for (const pre of content.querySelectorAll('pre')) {
				const w = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT);
				let last = null;
				for (let t = w.nextNode(); t; t = w.nextNode()) last = t;
				if (last && /\n\s*$/.test(last.textContent)) last.textContent = last.textContent.replace(/\s+$/, '');
			}
			window.roofsSpreadTags?.(content); // print/render/eqtags.js: align/gather numbers flush right
			widen(pageEl, content, A, B, outerLeft, n);

			const blank = pageEl.classList.contains('pagedjs_blank_page') || !content.textContent.trim();
			const nodes = [...content.querySelectorAll('section[data-pg-rh]:not([data-split-from])')].filter((s) => s.getBoundingClientRect().left < A.right - 1);
			const nodeHere = nodes.length ? nodes[0].dataset.pgRh : this.node;
			if (nodes.length) this.node = nodes[nodes.length - 1].dataset.pgRh;
			const heads = [...content.querySelectorAll('h2[id]:not([data-split-from]):not(.no-outline):not(.node-title)')];
			const secHere = heads.length ? plain(heads[0]) : this.section;
			if (heads.length) this.section = plain(heads[heads.length - 1]);
			if (blank) return;
			const folio = `<span class="pg-folio">${n}</span>`;
			const sep = this.sep, footskip = this.footskip;
			const el = document.createElement('div');
			el.style.left = `${A.left - B.left}px`;
			el.style.width = `${A.width}px`;
			if (n === 1) {
				el.className = 'pg-foot pg-foot--first';
				el.style.top = `${A.bottom - B.top + footskip - 9 * PX_PER_PT}px`;
				el.innerHTML = folio;
			} else {
				el.className = `pg-head pg-head--${verso ? 'verso' : 'recto'}`;
				el.style.bottom = `${B.bottom - A.top + sep - 3 * PX_PER_PT}px`;
				const doc = META.doc;
				let rh;
				if (verso) rh = `<span class="pg-rh">${PROJECT}</span>`;
				else if (doc === 'nodes' && nodeHere) rh = `<span class="pg-rh pg-rh--node"><span class="node-id">${nodeHere}</span></span>`;
				else rh = `<span class="pg-rh">${(META.shorttitle || secHere || '').replace(/</g, '&lt;')}</span>`;
				el.innerHTML = `${folio}${rh}`; // print.css: verso row (folio outer, left), recto row-reverse (folio outer, right)
			}
			box.appendChild(el);
		}
	}

	// A display wider than its measure: extend it into the outer margin (verso: to the left,
	// recto: to the right) by exactly the excess; if the page cannot give that much, ask the
	// next pass to set it smaller. Horizontal only: the page's vertical layout is unchanged.
	function widen(pageEl, content, A, B, verso, n) { // verso: the outer margin is on the left
		for (const unit of content.querySelectorAll('.pg-display')) {
			let r0 = unit.getBoundingClientRect();
			if (!r0.width || r0.left >= A.right - 1) continue; // in the overflow column: not on this page
			const k = unit.dataset.pgDisp;
			const room = verso ? (r0.left - B.left) - GAP : (B.right - r0.right) - GAP;
			const excess = () => {
				// how far the content sticks out of the unit's box, plus any overlap of the maths and its number
				const U = unit.getBoundingClientRect();
				let lo = U.left, hi = U.right;
				for (const c of unit.matches('math') ? [unit] : unit.children) {
					const rg = document.createRange();
					rg.selectNodeContents(c);
					const R = rg.getBoundingClientRect();
					if (R.width) { lo = Math.min(lo, R.left); hi = Math.max(hi, R.right); }
				}
				let over = (U.left - lo) + (hi - U.right);
				const no = unit.querySelector(':scope > .eqno');
				const m = unit.querySelector(':scope > math');
				if (no && m) {
					const rg = document.createRange();
					rg.selectNodeContents(m);
					const M = rg.getBoundingClientRect(), N = no.getBoundingClientRect();
					if (M.right > N.left - 4 && M.left < N.right) over += M.right - N.left + 6 * PX_PER_PT;
				}
				return over;
			};
			let e = excess();
			if (e <= 0.75 && !unit.dataset.pgScale) continue;
			// A proof's hanging indent also lies inside the text block. On a
			// recto use it for a wide display before reducing the point size,
			// just as the same strip is available towards the outer edge on a verso.
			if (!verso && e > room && unit.closest('section.node .step-body') && r0.left > A.left + 1) {
				unit.style.marginLeft = `${-Math.min(e - room, r0.left - A.left)}px`;
				r0 = unit.getBoundingClientRect();
				e = excess();
			}
			// A source inline may span a whole chain of inequalities. If it
			// cannot reach the minimum point size even on a line of its own,
			// center it within the safe sheet width. Both trim clearances hold.
			let inner = 0;
			const scale = +(unit.dataset.pgScale || 1);
			if (unit.matches('.pg-promoted') && (r0.width + e) * MIN_SCALE / scale > r0.width + room) {
				const property = verso ? 'marginRight' : 'marginLeft';
				const free = (verso ? B.right - r0.right : r0.left - B.left) - GAP;
				inner = Math.max(0, Math.min(e - room, free));
				unit.style[property] = `${parseFloat(unit.style[property] || '0') - inner}px`;
				r0 = unit.getBoundingClientRect();
				e = excess();
			}
			let total = 0;
			for (let i = 0; i < 4 && e > 0.75; i++) {
				total += e;
				unit.style[verso ? 'marginLeft' : 'marginRight'] = `${-total}px`;
				unit.classList.add('pg-extended', verso ? 'pg-extended--verso' : 'pg-extended--recto');
				e = excess();
			}
			const id = where(unit) || `no. ${k}`;
			const src = unit.closest('[data-source]')?.dataset.source ?? '';
			const rec = { key: k, id, tex: texOf(unit), src: texSrc(unit), source: src, page: n, over: +(total / PX_PER_PT).toFixed(1), room: +(room / PX_PER_PT).toFixed(1) };
			if (total > room + 0.75 || e > 0.75) {
				// does not fit even in the margin: the next pass sets it at this size
				const f0 = +(unit.dataset.pgScale || 1);
				const f = Math.floor(f0 * Math.min(0.99, (r0.width + Math.max(0, room)) / (r0.width + total + e)) * 0.99 * 1000) / 1000;
				needScale[k] = Math.max(MIN_SCALE, f);
				rec.how = 'too wide';
				if (f < MIN_SCALE) { rec.fail = true; rec.need = Math.round(f * 100); unit.dataset.pgFail = '1'; }
			} else rec.how = total > 0.75 ? `extended ${rec.over} pt into the outer margin` : 'fits after reduction';
			if (inner > 0) rec.how += `, also uses ${(inner / PX_PER_PT).toFixed(1)} pt towards the inner margin`;
			if (unit.dataset.pgScale) rec.how += `; set at ${Math.round(+unit.dataset.pgScale * 100)} %`, rec.scale = +unit.dataset.pgScale;
			displays[k] = rec;
		}
	}

	// ── the audit ───────────────────────────────────────────────────────────────────
	function audit() {
		const pages = [...document.querySelectorAll('.pagedjs_page')];
		const pt = (px) => `${(px / PX_PER_PT).toFixed(1)} pt`;
		// Ghosts (PicoGPT): a clone left in the invisible overflow column while the next page also
		// starts with it is removed; anything else out there is lost text (an error).
		pages.forEach((pg, i) => {
			const area = pg.querySelector('.pagedjs_page_content');
			const next = pages[i + 1];
			if (!area || !next) return;
			const A = area.getBoundingClientRect();
			for (const el of [...area.querySelectorAll('[data-ref]')]) {
				if (!el.isConnected || el.getBoundingClientRect().left < A.right - 1) continue;
				const ref = el.dataset.ref;
				if (ref && next.querySelector(`[data-ref="${ref}"], [data-split-from="${ref}"]`)) el.remove();
			}
		});
		for (const pg of pages) {
			const n = +pg.dataset.pageNumber;
			const area = pg.querySelector('.pagedjs_page_content');
			const box = pg.querySelector('.pagedjs_pagebox');
			if (!area || !box) continue;
			const A = area.getBoundingClientRect();
			const B = box.getBoundingClientRect();
			const seen = new Set();
			const say = (list, msg) => { if (!seen.has(msg)) { seen.add(msg); list.push(msg); } };
			const what = (el) => where(el) || `“${plain(el).slice(0, 40)}”`;
			const blocks = area.querySelectorAll('p, li, h1, h2, h3, h4, dt, dd, td, th, pre, img, svg, hr, .pg-display, .step-tag, .eqno, .hyp-tag, .idbox');
			for (const el of blocks) {
				if (el.parentElement?.closest('svg, math')) continue;
				const r = el.getBoundingClientRect();
				if (!r.width && !r.height) continue;
				const tag = el.matches('.pg-display') ? 'display' : el.tagName.toLowerCase();
				const inDisplay = el.parentElement?.closest('.pg-display');
				if (el.closest('[data-pg-fail]')) continue; // reported by build.mjs with its source line
				if (inDisplay) {
					// a part of a display (its number): judged with the display, by the page edge
					if (inDisplay.getBoundingClientRect().left < A.right - 1 && (r.right > B.right - GAP + 1 || r.left < B.left + GAP - 1)) say(diag.errors, `p. ${n}: ${tag} of display ${what(inDisplay)} runs within ${pt(Math.min(B.right - r.right, r.left - B.left))} of the trimmed edge (limit ${pt(GAP)})`);
					continue;
				}
				if (r.left >= A.right - 1) { say(diag.errors, `p. ${n}: ${tag} in ${what(el)} fell outside the page (lost): “${plain(el).slice(0, 50)}”`); continue; }
				if (r.bottom > A.bottom + 2 * PX_PER_PT) say(diag.errors, `p. ${n}: ${tag} in ${what(el)} runs ${pt(r.bottom - A.bottom)} below the text block`);
				if (el.matches('.pg-display') || el.closest('.pg-display')) {
					if (r.right > B.right - GAP + 1 || r.left < B.left + GAP - 1) say(diag.errors, `p. ${n}: display ${what(el)} runs within ${pt(Math.min(B.right - r.right, r.left - B.left))} of the trimmed edge (limit ${pt(GAP)})`);
					continue;
				}
				// text: past the page edge is lost; into the margin is a warning
				if (r.right > B.right + 0.5 || r.left < B.left - 0.5) say(diag.errors, `p. ${n}: ${tag} in ${what(el)} runs off the page (${r.left < B.left - 0.5 ? `${pt(B.left - r.left)} past the left edge` : `${pt(r.right - B.right)} past the right edge`})`);
				else if (r.right > A.right + 1.5 && !el.closest('.pg-extended')) say(diag.warnings, `p. ${n}: ${tag} in ${what(el)} runs ${pt(r.right - A.right)} into the right margin`);
				else if (r.left < A.left - 1.5 && !el.closest('.pg-extended')) say(diag.warnings, `p. ${n}: ${tag} in ${what(el)} runs ${pt(A.left - r.left)} into the left margin`);
			}
			// A formula wider than the line becomes an unbroken display on
			// the next pass, with exactly the usual margin and reduction rules.
			for (const group of area.querySelectorAll('.pg-inline:not(.pg-promoted)')) {
				const r = group.getBoundingClientRect();
				if (group.dataset.splitFrom || group.dataset.splitTo || group.getClientRects().length > 1)
					say(diag.errors, `p. ${n}: split inline formula: ${texOf(group)}`);
				// A table cell can use the margin (reported above). Judge its
				// inline content against the cell, and every box against the sheet.
				const cell = group.closest('td, th')?.getBoundingClientRect();
				const right = Math.min(B.right, Math.max(A.right, cell?.right ?? A.right));
				const left = Math.max(B.left, Math.min(A.left, cell?.left ?? A.left));
				if (r.left >= B.right || r.right <= B.left) say(diag.errors, `p. ${n}: inline formula outside the page: ${texOf(group)}`);
				else if (r.right > right + 1.5 || r.left < left - 1.5)
					promote.add(group.dataset.pgInline);
			}
			// holes: text that stops well above the foot of a page the document continues past
			const next = pages[pages.indexOf(pg) + 1];
			if (next) {
				const nextContent = next.querySelector('.pagedjs_page_content');
				// a display opening the page alone, its lead-in left on this one
				for (let e = next.querySelector('.pagedjs_page_content > div')?.firstElementChild; e; e = e.firstElementChild) {
					if (e.matches('[data-pg-lead]') && !e.dataset.splitFrom) { diag.warnings.push(`p. ${n + 1}: display ${where(e) || texOf(e).slice(0, 40)} opens the page, its lead-in line is on p. ${n}`); break; }
					if (!e.dataset.splitFrom && !/^(SECTION|ARTICLE|DIV)$/.test(e.tagName)) break;
					if (e.matches('.pg-display')) break;
				}
				if (!forcedOpener(nextContent) && !pg.classList.contains('pagedjs_blank_page')) {
					const {height, gap} = footSpace(area);
					const block = opener(nextContent);
					if (gap / height > UNDERFULL && block) {
						const label = block.id || block.dataset.id || plain(block).slice(0, 60);
						diag.warnings.push(`p. ${n}: page ${Math.round(100 * gap / height)} % empty at the foot before ${block.localName} “${label}”`);
					}
				}
			}
		}
		const ids = {};
		for (const el of document.querySelectorAll('.pagedjs_pages [id]')) if (!el.dataset.splitFrom) ids[el.id] = (ids[el.id] ?? 0) + 1;
		for (const [id, k] of Object.entries(ids)) if (k > 1) diag.warnings.push(`the id “${id}” occurs ${k} times: links to it are ambiguous`);
		for (const a of document.querySelectorAll('.pagedjs_pages a[href^="#"]')) {
			const id = decodeURIComponent(a.getAttribute('href').slice(1));
			if (id && !document.getElementById(id)) diag.warnings.push(`p. ${pageNo(a)}: link to #${id}, which is not in this document`);
		}
		for (const img of document.querySelectorAll('.pagedjs_pages img')) if (!img.complete || !img.naturalWidth) diag.errors.push(`p. ${pageNo(img)}: image failed to load: ${img.getAttribute('src')}`);
		for (const f of document.fonts) if (f.status === 'error') diag.errors.push(`font failed to load: ${f.family} ${f.style} ${f.weight}`);
	}

	// ── the outline and the cross-reference map ────────────────────────────────────────
	const at = (el) => {
		const pg = el.closest('.pagedjs_page');
		return { page: +pg.dataset.pageNumber - 1, y: el.getBoundingClientRect().top - pg.getBoundingClientRect().top };
	};
	function outline() {
		const hs = [...document.querySelectorAll('.pagedjs_pages :is(h1, h2, h3)[id]:not(.no-outline):not([data-split-from])')];
		const isTitle = (h) => h.matches('.title') || !!h.closest('.titleblock');
		const levels = [...new Set(hs.filter((h) => !isTitle(h)).map((h) => +h.tagName[1]))].sort();
		const out = [];
		const stack = [];
		for (const h of hs) {
			let title = plain(h);
			const node = h.closest('section.node[id]');
			if (h.matches('.node-title') && node) title = `${node.id} — ${title}`;
			const item = { title, ...at(h), children: [] };
			const lvl = isTitle(h) ? 0 : levels.indexOf(+h.tagName[1]);
			if (isTitle(h)) { out.push(item); stack.length = 0; continue; }
			while (stack.length && stack[stack.length - 1].lvl >= lvl) stack.pop();
			(stack.length ? stack[stack.length - 1].item.children : out).push(item);
			stack.push({ lvl, item });
		}
		return out;
	}
	function xrefs() {
		const out = {};
		for (const a of document.querySelectorAll('.pagedjs_pages a[data-xi]')) {
			if (out[a.dataset.xi] || a.dataset.splitFrom) continue;
			const t = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
			if (!t) continue;
			out[a.dataset.xi] = { page: pageNo(a), target: pageNo(t) };
		}
		return out;
	}

	window.__roofsPaginate = async (opts = {}) => {
		const t0 = performance.now();
		try {
			const root = document.querySelector('article.doc');
			if (!root) return { error: 'no <article class="doc"> on the page' };
			await document.fonts.ready;
			// fallbacks for the page furniture, before the document's own sheets (print.css styles it)
			const sheets = [{ [`${location.href}#paginate-fallback`]: `
.pg-head, .pg-foot { position: absolute; display: flex; align-items: baseline; justify-content: space-between; gap: 1em; white-space: nowrap; line-height: 1; font-size: 7pt; }
.pg-head--recto { flex-direction: row-reverse; }
.pg-foot--first { justify-content: center; }
.pg-rh { text-transform: uppercase; letter-spacing: 0.16em; overflow: hidden; text-overflow: ellipsis; }
` }];
			for (const el of document.querySelectorAll('link[rel="stylesheet"], style')) {
				if (el.tagName === 'LINK') {
					const r = await fetch(el.href);
					if (!r.ok) return { error: `stylesheet ${el.getAttribute('href')}: HTTP ${r.status}` };
					sheets.push({ [el.href]: await r.text() });
				} else if (el.textContent.trim()) sheets.push({ [`${location.href}#style-${sheets.length}`]: el.textContent });
			}
			// the page's sheet size: the unnamed @page of its shape (print/styles/page-<shape>.css),
			// linked by the document or, if it is not, added here (REPORT-D.md)
			if (!sheets.some((sh) => /\/page-[\w-]+\.css$/.test(Object.keys(sh)[0])) && root.dataset.shape) {
				const href = new URL(`../styles/page-${root.dataset.shape}.css`, location.href).href;
				const r = await fetch(href);
				if (!r.ok) return { error: `no page shape: ${href} (HTTP ${r.status}) for data-shape="${root.dataset.shape}"` };
				sheets.push({ [href]: await r.text() });
			}
			// the minimum the pagination itself needs
			sheets.push({ [`${location.href}#paginate`]: `
.pg-first { margin-top: 0 !important; }
.pg-head, .pg-foot { position: absolute; z-index: 2; }
.pg-xpage { white-space: nowrap; }
.doc .pg-inline { white-space: nowrap; break-inside: avoid; }
.doc .pg-promoted { display: block; text-align: center; }
.doc [data-pg-proof-end] { position: relative; padding-bottom: 0.65em; }
.doc [data-pg-proof-end] > .qed-mark { position:absolute; bottom:0; right:0; margin:0; }
.pg-extended { max-width: none !important; }
figure.pg-extended > figcaption { max-width: var(--pg-measure, 100%) !important; }
figure.pg-extended--verso > figcaption { margin-left: auto; }
` });
			prepare(root, opts);
			if (diag.errors.length) return { error: `the document is not printable:\n  ${diag.errors.join('\n  ')}` };
			const meta = META = { ...root.dataset, title: plain(root.querySelector('h1.title, h1') ?? document.querySelector('title') ?? root) };
			const html = root.outerHTML;
			document.querySelectorAll('link[rel="stylesheet"], style, script').forEach((el) => el.remove());
			document.body.innerHTML = '';
			const holder = document.createElement('div');
			holder.className = 'pagedjs_pages_holder';
			document.body.appendChild(holder);

			window.Paged.registerHandlers(RoofsKeepInline, RoofsTables, RoofsWords, RoofsPageTop, RoofsKeepLeadIn, RoofsWideFigures, RoofsPages);
			const previewer = new window.Paged.Previewer({ hyphenGlyph: '-' });
			// Paged.js's base styles give every split block a ::first-letter rule, which cuts a
			// paragraph-initial ligature in the text layer (PicoGPT): take it out.
			const polisherSetup = previewer.polisher.setup.bind(previewer.polisher);
			previewer.polisher.setup = () => {
				const sheet = polisherSetup();
				for (const st of document.querySelectorAll('style[data-pagedjs-inserted-styles]')) {
					const rules = st.sheet?.cssRules ?? [];
					for (let i = rules.length - 1; i >= 0; i--) if (rules[i].selectorText?.includes('::first-letter')) st.sheet.deleteRule(i);
				}
				return sheet;
			};
			const flow = await previewer.preview(html, sheets, holder);
			await document.fonts.ready;
			const proofEnds = new Map();
			for (const el of holder.querySelectorAll('[data-pg-proof-end]')) proofEnds.set(el.dataset.pgProofEnd, el);
			for (const end of proofEnds.values()) {
				const mark = document.createElement('span');
				mark.className = 'qed-mark';
				mark.setAttribute('aria-hidden', 'true');
				end.append(mark);
			}
			audit();
			return {
				pages: flow.total,
				ms: performance.now() - t0,
				meta,
				outline: outline(),
				xrefs: xrefs(),
				displays: Object.values(displays),
				scales: { ...(opts.scales ?? {}), ...needScale },
				defer: floats(opts.defer),
				promote: [...promote],
				diagnostics: diag,
				fonts: [...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family.replace(/"/g, '')} ${f.style} ${f.weight}`)
			};
		} catch (e) {
			return { error: `${e.message}\n${(e.stack || '').split('\n').slice(0, 6).join('\n')}` };
		}
	};
})();
