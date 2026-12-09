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
	const UNDERFULL = 0.22;          // report pages whose text stops this far (fraction) above the foot
	const PROJECT = 'Convex roofs';  // the verso running head (roofs.cls \journalname)

	const diag = { errors: [], warnings: [], notes: [] };
	const displays = {};             // data-pg-disp → { id, tex, page, over, how, scale }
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
	function prepare(root, opts) {
		// what must never reach the PDF
		for (const a of root.querySelectorAll('a.ref.unresolved')) (opts.tolerant ? diag.warnings : diag.errors).push(`unresolved reference: “${plain(a) || a.getAttribute('href') || '?'}”${a.closest('[id]') ? ` (in #${a.closest('[id]').id})` : ''}`);
		for (const m of root.querySelectorAll('.math-error')) (opts.tolerant ? diag.warnings : diag.errors).push(`maths error (Temml): ${(m.dataset.tex ?? m.textContent).slice(0, 100)}${m.closest('section[id]') ? ` (in #${m.closest('section[id]').id})` : ''}`);
		// block displays: one unit per display (the numbered .equation, or the bare <math>)
		let k = 0;
		for (const m of root.querySelectorAll('math[display="block"]')) {
			const unit = m.closest('.equation') ?? m;
			if (unit.dataset.pgDisp) continue;
			unit.dataset.pgDisp = String(k);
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
	}

	// ── a word is never divided across a page turn (PicoGPT) ─────────────────────────
	class RoofsWords extends window.Paged.Handler {
		onBreakToken(breakToken, overflow) {
			if (!breakToken || !overflow || !breakToken.node || breakToken.node.nodeType !== 3 || !breakToken.offset) return;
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
			const r0 = unit.getBoundingClientRect();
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
			let total = 0;
			for (let i = 0; i < 4 && e > 0.75; i++) {
				total += e;
				unit.style[verso ? 'marginLeft' : 'marginRight'] = `${-total}px`;
				unit.classList.add('pg-extended', verso ? 'pg-extended--verso' : 'pg-extended--recto');
				e = excess();
			}
			const id = where(unit) || `display ${k}`;
			const src = unit.closest('[data-source]')?.dataset.source ?? '';
			const rec = { id, tex: texOf(unit), src: texSrc(unit), source: src, page: n, over: +(total / PX_PER_PT).toFixed(1), room: +(room / PX_PER_PT).toFixed(1) };
			if (total > room + 0.75 || e > 0.75) {
				// does not fit even in the margin: the next pass sets it at this size
				const f0 = +(unit.dataset.pgScale || 1);
				const f = Math.floor(f0 * Math.min(0.99, (r0.width + Math.max(0, room)) / (r0.width + total + e)) * 0.99 * 1000) / 1000;
				needScale[k] = Math.max(MIN_SCALE, f);
				rec.how = 'too wide';
				if (f < MIN_SCALE) { rec.fail = true; rec.need = Math.round(f * 100); unit.dataset.pgFail = '1'; }
			} else rec.how = total > 0.75 ? `extended ${rec.over} pt into the outer margin` : 'fits after reduction';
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
				if (r.right > B.right + 0.5 || r.left < B.left - 0.5) say(diag.errors, `p. ${n}: ${tag} in ${what(el)} runs off the page`);
				else if (r.right > A.right + 1.5 && !el.closest('.pg-extended')) say(diag.warnings, `p. ${n}: ${tag} in ${what(el)} runs ${pt(r.right - A.right)} into the right margin`);
				else if (r.left < A.left - 1.5 && !el.closest('.pg-extended')) say(diag.warnings, `p. ${n}: ${tag} in ${what(el)} runs ${pt(A.left - r.left)} into the left margin`);
			}
			// inline maths that runs past the measure (not a display): a warning
			for (const m of area.querySelectorAll('math:not([display="block"])')) {
				if (m.closest('.pg-display')) continue;
				const r = m.getBoundingClientRect();
				if (r.left < A.right - 1 && r.right > A.right + 1.5) say(diag.warnings, `p. ${n}: inline formula in ${what(m)} runs ${pt(r.right - A.right)} into the margin: ${texOf(m.parentElement ?? m).slice(0, 60)}`);
			}
			// holes: text that stops well above the foot of a page the document continues past
			const next = pages[pages.indexOf(pg) + 1];
			if (next) {
				// the page's opener: down the first branch, past the continuations of split blocks
				let first = null, forced = false;
				for (let e = next.querySelector('.pagedjs_page_content > div')?.firstElementChild; e; e = e.firstElementChild) {
					if (e.dataset.splitFrom) continue;
					first = first ?? e;
					const bb = e.dataset.breakBefore || getComputedStyle(e).breakBefore;
					if (/^(page|left|right|recto|verso)$/.test(bb) || e.dataset.previousBreakAfter === 'page' || e.dataset.previousBreakAfter === 'right' || e.dataset.previousBreakAfter === 'left') { forced = true; break; }
					if (!/^(SECTION|ARTICLE|DIV|HEADER|NAV)$/.test(e.tagName)) break;
				}
				if (!forced && !pg.classList.contains('pagedjs_blank_page')) {
					let bottom = A.top;
					for (const el of area.querySelectorAll('p, li, h1, h2, h3, h4, tr, .pg-display, hr, dd, dt, figure, figcaption')) {
						const r = el.getBoundingClientRect();
						if (r.height && r.left < A.right - 1) bottom = Math.max(bottom, r.bottom);
					}
					const gap = (A.bottom - bottom) / A.height;
					if (gap > UNDERFULL) diag.warnings.push(`p. ${n}: page ${Math.round(gap * 100)} % empty at the foot (next page opens with ${first ? `“${(first.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 40)}”` : '?'})`);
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
.pg-extended { max-width: none !important; }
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

			window.Paged.registerHandlers(RoofsWords, RoofsPageTop, RoofsPages);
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
			audit();
			return {
				pages: flow.total,
				ms: performance.now() - t0,
				meta,
				outline: outline(),
				xrefs: xrefs(),
				displays: Object.values(displays),
				scales: { ...(opts.scales ?? {}), ...needScale },
				diagnostics: diag,
				fonts: [...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family.replace(/"/g, '')} ${f.style} ${f.weight}`)
			};
		} catch (e) {
			return { error: `${e.message}\n${(e.stack || '').split('\n').slice(0, 6).join('\n')}` };
		}
	};
})();
