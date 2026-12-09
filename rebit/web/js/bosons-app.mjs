// bosons-app.mjs: the drawing and the interaction of "Bosons on a circle". All mathematics is in
// bosons.mjs (the levels and the matrices) and roof.mjs (the roof and its cheapest mixture, as on the
// first page); what the page says, and how it reads a press or a selection, is in bosons-view.mjs
// (tested in Node). This file only asks them questions and draws the answers.
import { EXAMPLES, trigCost, fourier, buildHull, roofAt, TAU } from "./roof.mjs";
import { costOperator, levelAt, toG, toeplitz, minBosons, degree } from "./bosons.mjs";
import { OPERATORS } from "./bosons-costs.mjs";
import { fmt, shortC, stateKey, discPress, discDrag, cellOf, rowCol, validSel, diagonal, counts, words, opNote, coefNote, levelsPlan, zoomFactor, zoomLabel } from "./bosons-view.mjs";

{
  const DEG = 4, NMAX = 24, NH = 360;
  const $ = (id) => document.getElementById(id);
  const darkMQ = matchMedia("(prefers-color-scheme: dark)");

  const S = {
    key: "sq", last: "sq",
    a: [0, 0, 0, 0, 0], b: [0, 0, 0, 0, 0],
    spec: OPERATORS.sq, cost: null, hull: null, costId: "sq",
    m: { x: 0, y: 0 },
    N: 2,
    roof: null, lev: null, G: null, T: null, W: null,
    series: [], seriesFor: "",
    sel: { d: 0, t: 0 },    // the diagonal shown in the strips (and its place t), pinned by a click, tap or key
    hov: null,              // a diagonal previewed by the mouse
    hovN: null,             // the N previewed in plate 3
    expN: 2,                // the experiment's own number of bosons
  };
  const MINUS = "−";
  const SUB = { 0: "₀", 1: "₁", 2: "₂", 3: "₃", 4: "₄", 5: "₅", 6: "₆", 7: "₇", 8: "₈", 9: "₉", "-": "₋" };
  const sub = (n) => String(n).split("").map((c) => SUB[c]).join("");
  const SUP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
  const pow10 = (e) => "10" + String(e).split("").map((c) => SUP[c]).join("");
  const isEnt = () => S.key === "ent";

  function formulaHTML() {
    const th = "<i>θ</i>";
    if (S.key === "ent") return `<i>f</i>(${th}) = <i>h</i><sub>2</sub>(cos²(${th}/2)), the entanglement of the pair cos(${th}/2)|00⟩ + sin(${th}/2)|11⟩`;
    if (S.key === "sq") return `<i>f</i>(${th}) = cos²${th}`;
    const terms = [];
    for (let l = 0; l <= DEG; l++) {
      for (const [c, fn] of [[S.a[l], "cos"], [l ? S.b[l] : 0, "sin"]]) {
        if (Math.abs(c) < 0.005) continue;
        const arg = l === 0 ? "" : ` ${fn} ${l > 1 ? l : ""}${th}`;
        const mag = l > 0 && Math.abs(Math.abs(c) - 1) < 0.005 ? "" : Math.abs(c).toFixed(2).replace(/0$/, "");
        terms.push({ neg: c < 0, body: (mag + arg).trim() });
      }
    }
    if (!terms.length) return `<i>f</i>(${th}) = 0`;
    return `<i>f</i>(${th}) = ` + terms.map((t, n) => (n ? (t.neg ? ` ${MINUS} ` : " + ") : t.neg ? MINUS : "") + t.body).join("");
  }

  // ── colours from the page's custom properties (canvas needs resolved values) ─────────────
  let C = {};
  function readColours() {
    const cs = getComputedStyle(document.documentElement);
    for (const k of ["paper", "paper-2", "ink", "ink-2", "ink-3", "rule", "rule-2", "accent", "accent-tint"]) C[k] = cs.getPropertyValue("--" + k).trim();
  }

  // ── the controls ─────────────────────────────────────────────────────────────────────────
  const exList = $("examples");
  exList.innerHTML = Object.entries(EXAMPLES).map(([k, E]) =>
    `<li><button type="button" data-k="${k}" aria-pressed="false">${E.label}</button></li>`).join("") +
    `<li id="mine" hidden><button type="button" data-k="mine" aria-pressed="true">your cost</button></li>`;
  exList.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b && b.dataset.k !== "mine") setExample(b.dataset.k); });

  const rows = [];
  for (let l = 0; l <= DEG; l++) {
    rows.push({ l, part: "a", label: l === 0 ? "constant" : `cos ${l > 1 ? l : ""}<i>θ</i>` });
    if (l) rows.push({ l, part: "b", label: `sin ${l > 1 ? l : ""}<i>θ</i>` });
  }
  $("coef").innerHTML = rows.map((r, n) =>
    `<tr><th scope="row"><label for="c${n}">${r.label}</label></th><td><input type="range" id="c${n}" min="-1" max="1" step="0.01" data-n="${n}"></td></tr>`).join("");
  $("coef").addEventListener("input", (e) => {
    const n = +e.target.dataset.n, r = rows[n];
    if (S.key) S.last = S.key;
    S.key = null;
    S[r.part][r.l] = +e.target.value;
    const a = S.a.slice(), b = S.b.slice();
    setCost(trigCost(a, b), { op: "harm", a, b }, "edit:" + a.join(",") + "|" + b.join(","));
    syncControls(false);
  });

  function syncControls(moveSliders = true) {
    exList.querySelectorAll("button[data-k]").forEach((b) => { if (b.dataset.k !== "mine") b.setAttribute("aria-pressed", String(b.dataset.k === S.key)); });
    $("mine").hidden = S.key !== null;
    rows.forEach((r, n) => {
      const v = S[r.part][r.l], el = $("c" + n);
      if (moveSliders) el.value = v;
      el.setAttribute("aria-valuetext", fmt(v, 2));
    });
    $("formula").innerHTML = formulaHTML();
    $("opnote").innerHTML = opNote(S.key, degree(S.spec));
    $("coef-note").innerHTML = coefNote(S.key, EXAMPLES[S.last] ? EXAMPLES[S.last].label : "");
  }

  function setExample(k) {
    const E = EXAMPLES[k], cost = E.make();
    S.key = k; S.last = k;
    const co = cost.kind === "trig" ? { a: cost.a, b: cost.b } : fourier(cost, DEG);
    for (let l = 0; l <= DEG; l++) { S.a[l] = co.a[l] || 0; S.b[l] = l ? co.b[l] || 0 : 0; }
    S.spec = OPERATORS[k];
    syncControls(true);
    setCost(cost, OPERATORS[k], k);
  }

  function setCost(cost, spec, id) {
    S.cost = cost; S.spec = spec; S.costId = id;
    S.hull = buildHull(cost, NH);
    const lo = minBosons(spec);
    $("nslider").min = lo; $("nmin").textContent = lo;
    if (S.N < lo) S.N = lo;
    $("nslider").value = S.N;
    solve();
  }

  // ── the state ──────────────────────────────────────────────────────────────────────────
  function setM(x, y) {
    const r = Math.hypot(x, y);
    if (r > 1) { x /= r; y /= r; }
    S.m = { x, y };
    solve();
  }
  function setN(N) {
    N = Math.max(minBosons(S.spec), Math.min(NMAX, Math.round(N)));
    if (N === S.N) return;
    S.N = N; $("nslider").value = N;
    solve();
  }
  $("nslider").addEventListener("input", (e) => setN(+e.target.value));

  // levels, remembered per (cost, N, m), with m exactly as given
  const opCache = new Map(), levCache = new Map();
  const opFor = (N) => { const k = S.costId + "#" + N; if (!opCache.has(k)) { if (opCache.size > 400) opCache.clear(); opCache.set(k, costOperator(S.spec, N)); } return opCache.get(k); };
  function levelFor(N) {
    const k = stateKey(S.costId, N, S.m.x, S.m.y);
    if (!levCache.has(k)) { if (levCache.size > 3000) levCache.clear(); levCache.set(k, levelAt(opFor(N), N, S.m.x, S.m.y)); }
    return levCache.get(k);
  }

  function solve() {
    // a selection made at another N is checked before anything is drawn
    S.sel = validSel(S.sel, S.N);
    S.hov = S.hov ? validSel(S.hov, S.N) : null;
    S.roof = roofAt(S.cost, S.m.x, S.m.y, S.hull);
    S.lev = levelFor(S.N);
    S.G = toG(S.lev.Gamma, S.N);
    S.T = toeplitz(S.roof.atoms, S.N);
    S.W = words({ ent: isEnt(), N: S.N, x: S.m.x, y: S.m.y, rim: S.lev.rim, roof: S.roof.value, level: S.lev.value });
    // plate 3: the first levels at once, then the rest, a few per frame
    const id = stateKey(S.costId, "all", S.m.x, S.m.y);
    if (S.seriesFor !== id) {
      S.seriesFor = id; S.series = [];
      const lo = minBosons(S.spec);
      for (let N = lo; N <= Math.min(NMAX, lo + 2); N++) S.series[N] = levelFor(N).value;
      S.series[S.N] = S.lev.value;
      fillSeries(id);
    } else S.series[S.N] = S.lev.value;
    request();
  }
  let filling = null;
  function fillSeries(id) {
    if (filling) cancelAnimationFrame(filling);
    const step = () => {
      filling = null;
      if (S.seriesFor !== id) return;
      const t0 = performance.now();
      let more = false;
      for (let N = minBosons(S.spec); N <= NMAX; N++) {
        if (S.series[N] != null) continue;
        if (performance.now() - t0 > 10) { more = true; break; }
        S.series[N] = levelFor(N).value;
      }
      request();
      if (more) filling = requestAnimationFrame(step);
    };
    filling = requestAnimationFrame(step);
  }

  // the experiment of plate 1: cos²θ (Z⊗Z over pairs) at m = 0
  const chkCache = new Map();
  function checker(N) {
    if (!chkCache.has(N)) chkCache.set(N, levelAt(costOperator(OPERATORS.sq, N), N, 0, 0));
    return chkCache.get(N);
  }

  // ── drawing, once per frame ─────────────────────────────────────────────────────────────
  let queued = false;
  function request() { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; drawAll(); }); } }

  // the size of a dot for an entry of size v (0 to 1: area proportional; beyond 1: slowly, so that the
  // corners of G, which can be thousands, stay inside their cell)
  const dotFrac = (v) => (v <= 1 ? 0.44 * Math.sqrt(v) : 0.44 + 0.4 * Math.log10(v) / (Math.log10(v) + 1.2));

  function canvasFor(box) {
    const cv = box.querySelector("canvas"), W = box.clientWidth, H = box.clientHeight, dpr = Math.min(3, window.devicePixelRatio || 1);
    if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
    const g = cv.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, W, H);
    return { g, W, H };
  }
  const geom = {};
  const shown = () => S.hov || S.sel;
  // one matrix as dots: area the size of the entry, a hand for its phase; bands along the diagonals
  function drawMatrix(id, M, N, colour) {
    const box = $(id), { g, W, H } = canvasFor(box);
    const lab = W < 200 ? 14 : 20, s = Math.min(W, H) - lab - 2, cell = s / (N + 1), x0 = lab, y0 = lab;
    geom[id] = { x0, y0, cell, N };
    const cx = (l) => x0 + (l + 0.5) * cell, cy = (j) => y0 + (j + 0.5) * cell;
    g.strokeStyle = C.rule; g.lineWidth = 0.8;
    g.strokeRect(x0 + 0.5, y0 + 0.5, s - 1, s - 1);
    // each diagonal drawn as one band through its dots, as wide as the dots it joins: a matrix
    // constant along its diagonals is a set of straight stripes, any other is beads on a string
    const rad = (j, l) => 0.5 * cell * dotFrac(Math.hypot(M.re[j][l], M.im[j][l]));
    const sh = shown(), hd = sh.d, here = rowCol(sh);
    g.fillStyle = colour;
    for (let d = -N; d <= N; d++) {
      const j0 = Math.max(0, -d), j1 = Math.min(N, N - d);
      g.globalAlpha = (d === hd ? 2 : 1) * (colour === C.accent ? 0.2 : 0.13);
      for (let j = j0; j < j1; j++) {
        const r1 = rad(j, j + d), r2 = rad(j + 1, j + 1 + d);
        if (r1 < 0.35 && r2 < 0.35) continue;
        const ax = cx(j + d), ay = cy(j), bx = cx(j + 1 + d), by = cy(j + 1), k = Math.SQRT1_2;
        g.beginPath();
        g.moveTo(ax + r1 * k, ay - r1 * k); g.lineTo(bx + r2 * k, by - r2 * k);
        g.lineTo(bx - r2 * k, by + r2 * k); g.lineTo(ax - r1 * k, ay + r1 * k); g.closePath(); g.fill();
      }
      if (d === hd) {
        g.globalAlpha = 0.9; g.strokeStyle = colour; g.lineWidth = 1;
        g.beginPath(); g.moveTo(cx(j0 + d) - cell * 0.45, cy(j0) - cell * 0.45); g.lineTo(cx(j1 + d) + cell * 0.45, cy(j1) + cell * 0.45); g.stroke();
      }
    }
    g.globalAlpha = 1;
    for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) {
      const re = M.re[j][l], im = M.im[j][l], v = Math.hypot(re, im);
      const r = 0.5 * cell * dotFrac(v);
      const x = cx(l), y = cy(j);
      if (j === here.j && l === here.l) { g.beginPath(); g.arc(x, y, Math.max(r, 2) + 3, 0, TAU); g.strokeStyle = colour; g.lineWidth = 1.2; g.stroke(); }
      if (r < 0.35) continue;
      g.beginPath(); g.arc(x, y, Math.max(r, 0.9), 0, TAU); g.fillStyle = colour; g.fill();
      if (r > 3.2) {
        const a = Math.atan2(im, re), w = Math.max(1.1, Math.min(2.2, cell * 0.09));
        g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r - w * 0.3) * Math.cos(a), y - (r - w * 0.3) * Math.sin(a));
        g.strokeStyle = C.paper; g.lineWidth = w; g.lineCap = "round"; g.stroke();
      }
    }
    // the count of bosons in |+> along the top and the side: 0, the middle, N
    g.font = `500 10.5px ${getComputedStyle(document.body).getPropertyValue("--sans")}`;
    g.fillStyle = C["ink-2"]; g.textAlign = "center"; g.textBaseline = "alphabetic";
    const marks = [...new Set([0, Math.floor(N / 2), N])];
    for (const k of marks) g.fillText(String(k), cx(k), y0 - 6);
    g.textAlign = "right"; g.textBaseline = "middle";
    for (const k of marks) g.fillText(String(k), x0 - 4, cy(k));
  }

  function drawMatrices() {
    const N = S.N, W = S.W;
    $("mat-n").textContent = `N = ${N}`;
    $("sub-g").innerHTML = W.subG; $("sub-t").innerHTML = W.subT;
    drawMatrix("v-G", S.G, N, C.ink);
    drawMatrix("v-T", S.T, N, C.accent);
    // the paired strips: the shown diagonal of each, as numbers, with the two costs
    const sh = shown(), d = sh.d, gd = diagonal(S.G, d), td = diagonal(S.T, d);
    $("d-name").innerHTML = `<i>l</i> − <i>j</i> = ${d < 0 ? MINUS + -d : d}${d === 0 ? `<span class="only-desk">, the main diagonal</span>` : ""}`;
    $("d-prev").disabled = d <= -N; $("d-next").disabled = d >= N;
    // each column of the strip is one group (display: contents on a laptop, a wrapping block on a phone)
    let h = `<span class="col labs"><span class="lab ix"></span><span class="lab g">The bosons · ${W.levelShort} <i class="num">${fmt(S.lev.value, 4)}</i></span><span class="lab t">The mixture · ${W.roofShort} <i class="num">${fmt(S.roof.value, 4)}</i></span></span>`;
    gd.forEach((e, t) => {
      const on = t === sh.t ? " on" : "";
      h += `<span class="col"><span class="ix${on}">${e.j},${e.l}</span><span class="g${on}">${shortC(e.re, e.im)}</span><span class="t${on}">${shortC(td[t].re, td[t].im)}</span></span>`;
    });
    const cells = $("cells");
    if (cells.innerHTML !== h) cells.innerHTML = h;
    $("matnote").innerHTML = S.W.matnote + ` On diagonal ${d < 0 ? MINUS + -d : d} the mixture’s entry is <i>c</i>${sub(d)}, the same all along it.`;
    const key = $("key");
    if (key.dataset.theme !== C.ink) {
      key.dataset.theme = C.ink;
      const dot = (v, a = 0) => {
        const r = 7 * dotFrac(v), w = 1.3;
        return `<svg width="18" height="18" viewBox="-9 -9 18 18"><circle r="${Math.max(r, 0.9)}" fill="var(--ink-2)"/>${r > 3 ? `<line x1="0" y1="0" x2="${(r - 0.4) * Math.cos(a)}" y2="${-(r - 0.4) * Math.sin(a)}" stroke="var(--paper)" stroke-width="${w}" stroke-linecap="round"/>` : ""}</svg>`;
      };
      key.innerHTML = `<span>Dot area: the entry’s size</span>` +
        [[0.1, "0.1"], [1, "1"], [10, "10"], [1000, "1000"]].map(([v, t]) => `<span style="display:inline-flex;align-items:center;gap:3px">${dot(v)}${t}</span>`).join("") +
        `<span>(above 1, more slowly).</span><span>Hand: the phase,</span><span style="display:inline-flex;align-items:center;gap:3px">${dot(1, 0)}positive,</span>` +
        `<span style="display:inline-flex;align-items:center;gap:3px">${dot(1, Math.PI)}negative.</span>`;
    }
  }

  // the matrices: the mouse previews a diagonal, a click or tap chooses it, the arrow keys move it
  const cellAt = (id, e) => {
    const q = geom[id]; if (!q || q.N !== S.N) return null;
    const b = $(id).getBoundingClientRect(), l = Math.floor((e.clientX - b.left - q.x0) / q.cell), j = Math.floor((e.clientY - b.top - q.y0) / q.cell);
    return j >= 0 && l >= 0 && j <= S.N && l <= S.N ? cellOf(j, l) : null;
  };
  const same = (a, b) => (a && b ? a.d === b.d && a.t === b.t : a === b);
  for (const id of ["v-G", "v-T"]) {
    const el = $(id);
    el.addEventListener("pointermove", (e) => { if (e.pointerType !== "mouse") return; const h = cellAt(id, e); if (!same(h, S.hov)) { S.hov = h; request(); } });
    el.addEventListener("pointerleave", () => { if (S.hov) { S.hov = null; request(); } });
    el.addEventListener("click", (e) => { const h = cellAt(id, e); if (h) { S.sel = h; S.hov = null; request(); } });
    el.addEventListener("keydown", (e) => {
      const k = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
      if (!k) return;
      e.preventDefault(); moveSel(k[0], k[1]);
    });
  }
  function moveSel(dd, dt) {
    const d = Math.max(-S.N, Math.min(S.N, S.sel.d + dd));
    S.sel = validSel({ d, t: S.sel.t + dt }, S.N); S.hov = null; request();
  }
  $("d-prev").addEventListener("click", () => moveSel(-1, 0));
  $("d-next").addEventListener("click", () => moveSel(1, 0));

  // ── the disc of states (svg) ──────────────────────────────────────────────────────────────
  const discGeom = { cx: 0, cy: 0, R: 1 };
  const dotR = (w, rmax) => Math.max(2.4, rmax * Math.sqrt(w));
  function drawDisc() {
    const box = $("v-disc"), W = box.clientWidth, H = box.clientHeight;
    const pad = 30, R = Math.max(30, Math.min(W, H) / 2 - pad), cx = W / 2, cy = H / 2;
    Object.assign(discGeom, { cx, cy, R });
    const xy = (t, r = 1) => [cx + R * r * Math.cos(t), cy - R * r * Math.sin(t)];
    const sol = S.roof, mp = [cx + R * S.m.x, cy - R * S.m.y];
    let s = `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="var(--ink)" stroke-width="1.2"/>`;
    for (let q = 0; q < 4; q++) {
      const t = (q * Math.PI) / 2, a = xy(t, 1), b = xy(t, 1 + 5 / R);
      s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--ink)" stroke-width="1"/>`;
    }
    if (sol.atoms.length > 1) for (const A of sol.atoms) { const p = xy(A.t); s += `<line x1="${mp[0]}" y1="${mp[1]}" x2="${p[0]}" y2="${p[1]}" stroke="var(--accent)" stroke-width="1.2"/>`; }
    for (const A of sol.atoms) { const p = xy(A.t); s += `<circle cx="${p[0]}" cy="${p[1]}" r="${dotR(A.w, 8)}" fill="var(--accent)" stroke="var(--paper)" stroke-width="1.4"/>`; }
    s += `<text class="serif" x="${cx + R + 9}" y="${cy + 4}" font-size="12.5" font-style="italic">z</text>`;
    s += `<text class="serif" x="${cx}" y="${cy - R - 10}" text-anchor="middle" font-size="12.5" font-style="italic">x</text>`;
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="11" fill="none" stroke="var(--ink-2)" stroke-width="1"/>`;
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="4" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.6"/>`;
    const lx = S.m.x > 0.4 ? mp[0] - 15 : mp[0] + 15, la = S.m.x > 0.4 ? "end" : "start";
    s += `<text class="serif ink" x="${lx}" y="${mp[1] - 9}" text-anchor="${la}" font-size="14" font-style="italic">m</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
    const hd = $("handle");
    hd.style.left = `${mp[0]}px`; hd.style.top = `${mp[1]}px`;
  }
  {
    // as on page 1: a press outside the disc is ignored; only a drag of the ring clamps to the rim
    const el = $("v-disc"), hd = $("handle");
    const toM = (e) => { const b = el.getBoundingClientRect(); return [(e.clientX - b.left - discGeom.cx) / discGeom.R, -(e.clientY - b.top - discGeom.cy) / discGeom.R]; };
    let drag = null, tap = null;
    el.addEventListener("pointerdown", (e) => {
      const onHandle = e.target === hd;
      if (e.pointerType === "touch" && !onHandle) { tap = { id: e.pointerId, x: e.clientX, y: e.clientY }; return; }
      const p = toM(e), to = discPress(p, onHandle);
      if (!to) return;
      el.setPointerCapture(e.pointerId);
      drag = { id: e.pointerId, off: onHandle ? [S.m.x - p[0], S.m.y - p[1]] : [0, 0] };
      if (!onHandle) setM(...to);
    });
    el.addEventListener("pointermove", (e) => { if (drag && drag.id === e.pointerId) { const p = toM(e); setM(...discDrag([p[0] + drag.off[0], p[1] + drag.off[1]])); } });
    const end = (e) => {
      if (tap && tap.id === e.pointerId && e.type === "pointerup" && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 10) { const to = discPress(toM(e), false); if (to) setM(...to); }
      tap = null;
      if (drag && drag.id === e.pointerId) drag = null;
    };
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
    el.addEventListener("keydown", (e) => {
      const d = e.shiftKey ? 0.1 : 0.02, k = { ArrowLeft: [-d, 0], ArrowRight: [d, 0], ArrowUp: [0, d], ArrowDown: [0, -d] }[e.key];
      if (k) { e.preventDefault(); setM(...discDrag([S.m.x + k[0], S.m.y + k[1]])); }
    });
  }

  // ── plate 3: the level against 1/N, every level at its height, and an enlargement ─────────────
  const levGeom = {};
  function drawLevelPanel(id, { lo, from, ymin, ymax, roof, main, zoom, plan }) {
    const box = $(id), W = box.clientWidth, H = box.clientHeight, W_ = S.W;
    const ml = 58, mr = 18, mt = 40, mb = 14, pw = W - ml - mr, ph = H - mt - mb;
    const X = (N) => ml + pw * (N === Infinity ? 0 : from / N), Y = (v) => mt + ph * (1 - (v - ymin) / (ymax - ymin));
    levGeom[id] = { X, from };
    let s = "";
    // the top axis: N
    s += `<line x1="${ml}" y1="${mt - 12}" x2="${ml + pw}" y2="${mt - 12}" stroke="var(--rule)" stroke-width="0.8"/>`;
    let lastX = -1e9;
    for (const N of [Infinity, 24, 16, 12, 10, 8, 6, 5, 4, 3, 2]) {
      if (N !== Infinity && N < from) continue;
      const x = X(N);
      if (Math.abs(x - lastX) < 18) continue;
      lastX = x;
      s += `<line x1="${x}" y1="${mt - 15}" x2="${x}" y2="${mt - 12}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
      s += `<text x="${x}" y="${mt - 19}" text-anchor="middle" font-size="11">${N === Infinity ? "∞" : N}</text>`;
    }
    s += `<text class="serif" x="${ml - 10}" y="${mt - 19}" text-anchor="end" font-size="12.5" font-style="italic">N</text>`;
    // the roof
    const yr = Y(roof);
    s += `<line x1="${X(Infinity)}" y1="${yr}" x2="${ml + pw}" y2="${yr}" stroke="var(--accent)" stroke-width="1.6"/>`;
    s += `<circle cx="${X(Infinity)}" cy="${yr}" r="3.4" fill="var(--paper)" stroke="var(--accent)" stroke-width="1.6"/>`;
    s += `<text class="acc num" x="${ml - 8}" y="${yr + 4}" text-anchor="end" font-size="12">${fmt(roof, 3)}</text>`;
    s += `<text class="acc" x="${ml + pw}" y="${yr - 7}" text-anchor="end" font-size="12">${W_.roofShort}</text>`;
    // the enlarged region, outlined in the main panel
    if (main && zoom) {
      const x1 = X(zoom.from), ya = Y(zoom.ymax), yb = Y(zoom.ymin);
      s += `<rect x="${ml - 3}" y="${ya}" width="${x1 - ml + 6}" height="${yb - ya}" fill="none" stroke="var(--ink-2)" stroke-width="0.8" stroke-dasharray="3 2"/>`;
      s += `<text x="${ml - 3}" y="${yb + 13}" font-size="11">enlarged: <tspan class="serif" font-style="italic">N</tspan> ≥ ${zoom.from}</text>`;
    }
    // the label's factor is measured on the drawing: the two panels' plot heights differ on a phone
    if (!main) s += `<text x="${ml + pw}" y="${H - 4}" text-anchor="end" font-size="11">enlarged: <tspan class="serif" font-style="italic">N</tspan> ≥ ${from}, heights ×${zoomLabel(zoomFactor(plan, $("v-lev").clientHeight - mt - mb, ph))}</text>`;
    // the levels
    let d = "";
    for (let N = from; N <= NMAX; N++) if (S.series[N] != null) d += `${d ? "L" : "M"}${X(N).toFixed(2)},${Y(S.series[N]).toFixed(2)}`;
    s += `<path d="${d}" fill="none" stroke="var(--ink-3)" stroke-width="0.9"/>`;
    for (let N = from; N <= NMAX; N++) {
      if (S.series[N] == null) continue;
      const x = X(N), y = Y(S.series[N]);
      s += `<circle cx="${x}" cy="${y}" r="${N === S.N ? 4.2 : 2.6}" fill="var(--ink)"/>`;
      if (N === S.hovN && N !== S.N) s += `<circle cx="${x}" cy="${y}" r="7" fill="none" stroke="var(--ink-2)" stroke-width="1"/>`;
    }
    // the chosen N: its level, and its distance to the roof
    if (S.N >= from) {
      const xn = X(S.N), yn = Y(S.lev.value), right = xn < ml + pw * 0.55, dx = right ? 12 : -12, anchor = right ? "start" : "end";
      s += `<circle cx="${xn}" cy="${yn}" r="8" fill="none" stroke="var(--ink)" stroke-width="1.2"/>`;
      if (yn - yr > 34) {
        s += `<line x1="${xn}" y1="${yr + 3}" x2="${xn}" y2="${yn - 10}" stroke="var(--ink-2)" stroke-width="1" stroke-dasharray="2 3"/>`;
        s += `<text class="num" x="${xn + dx * 0.6}" y="${(yr + yn) / 2 + 4}" text-anchor="${anchor}" font-size="12">${fmt(S.roof.value - S.lev.value, 4)} below</text>`;
      }
      if (Math.abs(yn - yr) > 16) s += `<text class="ink num" x="${ml - 8}" y="${yn + 4}" text-anchor="end" font-size="12">${fmt(S.lev.value, 3)}</text>`;
      const ly = yn + 18 > mt + ph ? yn - 12 : yn + 18;
      s += `<text class="ink" x="${xn + dx}" y="${ly}" text-anchor="${anchor}" font-size="12">${W_.levelShort}, <tspan class="serif" font-style="italic">N</tspan> = ${S.N}</text>`;
    }
    // the lowest value on the scale
    if (main) {
      const vmin = Math.min(...S.series.filter((v) => v != null)), yv = Y(vmin);
      if (Math.abs(yv - yr) > 16 && Math.abs(yv - Y(S.lev.value)) > 16) s += `<text class="num" x="${ml - 8}" y="${yv + 4}" text-anchor="end" font-size="12">${fmt(vmin, 3)}</text>`;
    }
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }
  function drawLevels() {
    const lo = minBosons(S.spec), roof = S.roof.value, plan = levelsPlan(S.series, lo, roof, NMAX);
    $("lev-title").textContent = S.W.levTitle; $("lev-cap").innerHTML = S.W.levCaption;
    const zbox = $("v-zoom"), wasHidden = zbox.hidden;
    zbox.hidden = !plan.zoom; zbox.parentElement.classList.toggle("one", !plan.zoom);
    if (wasHidden !== zbox.hidden) { request(); }
    drawLevelPanel("v-lev", { lo, from: lo, ymin: plan.ymin, ymax: plan.ymax, roof, main: true, zoom: plan.zoom });
    if (plan.zoom) drawLevelPanel("v-zoom", { lo, from: plan.zoom.from, ymin: plan.zoom.ymin, ymax: plan.zoom.ymax, roof, main: false, zoom: plan.zoom, plan });
  }
  for (const id of ["v-lev", "v-zoom"]) {
    const el = $(id);
    const nAt = (e) => {
      const q = levGeom[id]; if (!q) return null;
      const b = el.getBoundingClientRect(), x = e.clientX - b.left;
      let best = null;
      for (let N = q.from; N <= NMAX; N++) { const d = Math.abs(q.X(N) - x); if (d < 14 && (!best || d < best.d)) best = { d, N }; }
      return best ? best.N : null;
    };
    // the mouse only previews; a click or tap chooses
    el.addEventListener("pointermove", (e) => { if (e.pointerType !== "mouse") return; const n = nAt(e); if (n !== S.hovN) { S.hovN = n; request(); } });
    el.addEventListener("pointerleave", () => { if (S.hovN != null) { S.hovN = null; request(); } });
    el.addEventListener("click", (e) => { const n = nAt(e); if (n != null) setN(n); });
  }

  // ── plate 1: the experiment ──────────────────────────────────────────────────────────────
  const binomP = (n, k) => { let c = 1; for (let i = 1; i <= k; i++) c = (c * (n - k + i)) / i; return c / 2 ** n; };
  const pFmt = (p) => (Math.abs(p - 1) < 5e-7 ? "1" : Math.abs(p - 0.5) < 5e-7 ? "½" : p.toFixed(2));
  function drawExperiment() {
    const N = S.expN, L = checker(N);
    const pop = Array.from({ length: N + 1 }, (_, b) => Math.max(0, L.Gamma[b][b]));
    const out = counts(pop);
    $("exp-n").innerHTML = `<i>N</i> = ${N}`;
    $("exp-minus").disabled = N <= 2; $("exp-plus").disabled = N >= NMAX;
    const outs = out.map((o) => `${o.b}`).join(" or ");
    const ink = isDark() ? "white" : "black";
    $("exp-text").innerHTML = N === 2
      ? `Two bosons share the one-particle state <i>m</i> = 0: measure <i>Z</i> on either one alone and it reads 0 or 1 like a fair coin. Prepare them in two ways. <span style="color:var(--accent)">In red, a mixture of condensates</span>: both bosons in (|0⟩ + |1⟩)/√2, or both in (|0⟩ − |1⟩)/√2, half the time each. The two coins then fall independently, and the product of the two readings (±1) averages to zero. <b style="font-weight:400">In ${ink}, the bosons’ cheapest state</b> (|01⟩ + |10⟩)/√2: always one of each, so the product is −1, every time. The cost cos²<i>θ</i> is the mean of that product, <i>Z</i>⊗<i>Z</i>; no mixture of condensates pays less than 0, and the bosons pay −1.`
      : `${N} bosons, still with <i>m</i> = 0: each alone is a fair coin. Count how many read 1. <span style="color:var(--accent)">In red, a mixture of condensates</span>: ${N} independent fair coins, so any count from 0 to ${N}. <b style="font-weight:400">In ${ink}, the bosons’ cheapest state</b>: ${out.length === 1 ? `exactly ${out[0].b}, every time` : out.every((o) => Math.abs(o.p - out[0].p) < 1e-6) ? `${outs}, each with probability ${pFmt(out[0].p)}` : out.map((o) => `${o.b} with probability ${pFmt(o.p)}`).join(", ")}. The cost is the mean of <i>Z</i>⊗<i>Z</i> over the ${N * (N - 1) / 2} pairs: the coins can pay no less than 0; the bosons, by always balancing, pay less.`;
    $("exp-tally").innerHTML = `Mean of <i>Z</i>⊗<i>Z</i> over pairs: <b>the bosons <span id="chk-l">${fmt(L.value, 4)}</span></b> · <b class="acc">the mixture 0.0000</b> (the roof).`;
    const box = $("v-count"), W = box.clientWidth, H = box.clientHeight;
    const ml = 44, mr = 10, mt = 70, mb = 34, pw = W - ml - mr, ph = H - mt - mb;
    const bin = Array.from({ length: N + 1 }, (_, b) => binomP(N, b));
    const bw = pw / (N + 1), X = (b) => ml + (b + 0.5) * bw, Y = (p) => mt + ph * (1 - p);
    let s = "";
    for (const p of [0, 0.5, 1]) {
      s += `<line x1="${ml}" y1="${Y(p)}" x2="${ml + pw}" y2="${Y(p)}" stroke="var(--rule${p ? "-2" : ""})" stroke-width="0.8"/>`;
      s += `<text class="num" x="${ml - 6}" y="${Y(p) + 4}" text-anchor="end" font-size="11">${p === 0.5 ? "½" : p}</text>`;
    }
    s += `<text x="${ml - 6}" y="${mt - 14}" font-size="11">probability</text>`;
    for (const o of out) {
      const x = X(o.b), y = Y(o.p);
      s += `<rect x="${x - bw * 0.3}" y="${y}" width="${bw * 0.6}" height="${mt + ph - y}" fill="var(--ink)"/>`;
      s += `<text class="ink num" x="${x}" y="${y - 6}" text-anchor="middle" font-size="12">${pFmt(o.p)}</text>`;
    }
    let d = "";
    for (let b = 0; b <= N; b++) d += `${b ? "L" : "M"}${X(b).toFixed(2)},${Y(bin[b]).toFixed(2)}`;
    s += `<path d="${d}" fill="none" stroke="var(--accent)" stroke-width="1.3"/>`;
    for (let b = 0; b <= N; b++) s += `<circle cx="${X(b)}" cy="${Y(bin[b])}" r="${Math.min(3.2, bw * 0.22)}" fill="var(--accent)" stroke="var(--paper)" stroke-width="1"/>`;
    if (N <= 4) for (let b = 0; b <= N; b++) if (!out.some((o) => o.b === b)) s += `<text class="acc num" x="${X(b) + 7}" y="${Y(bin[b]) - 6}" font-size="11.5">${pFmt(bin[b])}</text>`;
    const step = N <= 12 ? 1 : N <= 18 ? 2 : 4;
    for (let b = 0; b <= N; b++) if (b % step === 0 || b === N) s += `<text class="num" x="${X(b)}" y="${mt + ph + 15}" text-anchor="middle" font-size="11">${b}</text>`;
    s += `<text x="${ml + pw / 2}" y="${H - 4}" text-anchor="middle" font-size="11">how many of the ${N} read 1</text>`;
    // the key, above the plot, so that no label meets a bar
    s += `<rect x="${ml}" y="${10}" width="10" height="10" fill="var(--ink)"/><text class="ink" x="${ml + 16}" y="${19}" font-size="12">the bosons’ cheapest state</text>`;
    s += `<circle cx="${ml + 5}" cy="${33}" r="3.2" fill="var(--accent)"/><line x1="${ml - 2}" y1="33" x2="${ml + 12}" y2="33" stroke="var(--accent)" stroke-width="1.3"/><text class="acc" x="${ml + 16}" y="${37}" font-size="12">a mixture of condensates: ${N} fair coins</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }
  $("exp-minus").addEventListener("click", () => { S.expN = Math.max(2, S.expN - 1); request(); });
  $("exp-plus").addEventListener("click", () => { S.expN = Math.min(NMAX, S.expN + 1); request(); });
  $("showchk").addEventListener("click", () => {
    if (S.key !== "sq") setExample("sq");
    S.sel = { d: 0, t: 0 }; S.hov = null;
    S.N = S.expN; $("nslider").value = S.N;
    setM(0, 0);
    $("f-mat").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  });

  // ── the readout ─────────────────────────────────────────────────────────────────────────
  function drawReadout() {
    const W = S.W;
    $("r-m").innerHTML = W.state;
    $("r-roof-l").textContent = W.roofLabel; $("r-lev-l").textContent = W.levelLabel;
    $("r-roof").textContent = fmt(S.roof.value, 4);
    $("r-lev").innerHTML = `${fmt(S.lev.value, 4)} <span class="at">at <i>N</i> = ${S.N}</span>`;
    $("r-save").innerHTML = W.save;
    $("nval").innerHTML = `<i>N</i> = ${S.N}`;
    const e = Math.max(S.lev.err, S.roof.err || 0);
    $("cert").innerHTML = S.lev.rim ? `on the rim the ${W.levelShort} is the condensate’s own`
      : `at this <i>m</i> and <i>N</i> they agree to within ${e < 1e-15 ? pow10(-15) : pow10(Math.ceil(Math.log10(e)))}`;
  }

  function drawAll() {
    if (!S.lev) return;
    drawReadout(); drawMatrices(); drawLevels(); drawDisc(); drawExperiment();
  }

  // ── theme ────────────────────────────────────────────────────────────────────────────────
  const themeBtn = $("theme");
  const isDark = () => { const t = document.documentElement.dataset.theme; return t ? t === "dark" : darkMQ.matches; };
  const syncTheme = () => { themeBtn.textContent = isDark() ? "Light" : "Dark"; readColours(); request(); };
  themeBtn.addEventListener("click", () => { document.documentElement.dataset.theme = isDark() ? "light" : "dark"; syncTheme(); });
  darkMQ.addEventListener("change", syncTheme);
  new MutationObserver(syncTheme).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  const sizer = new ResizeObserver(() => request());
  for (const id of ["v-disc", "v-G", "v-T", "v-lev", "v-zoom", "v-count"]) sizer.observe($(id));

  // ── start: the experiment's two bosons, cos²θ at m = 0 ─────────────────────────────────────────
  if (matchMedia("(min-width: 721px)").matches) $("coefbox").open = false;
  readColours();
  syncTheme();
  setExample("sq");
  if (document.fonts) document.fonts.ready.then(request);
  // for the page's own screenshots and tests
  window.bosonsPage = {
    setM, setN, setExample,
    point: (j, l) => { S.sel = j == null ? { d: 0, t: 0 } : cellOf(j, l); request(); },
    setExpN: (n) => { S.expN = n; request(); },
    state: () => S,
  };
}
