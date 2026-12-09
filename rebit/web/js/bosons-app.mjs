// bosons-app.mjs: the drawing and the interaction of "Bosons on a circle". All mathematics is in
// bosons.mjs (the levels and the matrices) and roof.mjs (the roof and its cheapest mixture, as on the
// first page); this file only asks them questions and draws the answers.
import { EXAMPLES, trigCost, fourier, buildHull, roofAt, wrap, TAU } from "./roof.mjs";
import { costOperator, levelAt, toG, toeplitz, minBosons } from "./bosons.mjs";
import { OPERATORS } from "./bosons-costs.mjs";

{
  const DEG = 4, NMAX = 24, NH = 360;
  const $ = (id) => document.getElementById(id);
  const darkMQ = matchMedia("(prefers-color-scheme: dark)");

  const S = {
    key: "sq", last: "sq",
    a: [0, 0, 0, 0, 0], b: [0, 0, 0, 0, 0],
    spec: OPERATORS.sq, cost: null, hull: null, costId: "sq",
    m: { x: 0.5, y: 0 },
    N: 8,
    roof: null, lev: null, G: null, T: null,
    series: [], seriesFor: "",
    hov: null,              // { j, l } : the entry pointed at in plate 1
    hovN: null,             // the N pointed at in plate 2
  };

  // ── numbers ─────────────────────────────────────────────────────────────────────────────
  const MINUS = "−";
  const fmt = (v, d = 4) => { const s = Math.abs(v).toFixed(d); return (v < 0 && +s !== 0 ? MINUS : "") + s; };
  const cfmt = (re, im, d = 3) => {
    const a = Math.abs(re) < 0.5 * 10 ** -d ? 0 : re, b = Math.abs(im) < 0.5 * 10 ** -d ? 0 : im;
    if (b === 0) return fmt(a, d);
    if (a === 0) return `${fmt(b, d)}<i>i</i>`;
    return `${fmt(a, d)} ${b < 0 ? MINUS : "+"} ${Math.abs(b).toFixed(d)}<i>i</i>`;
  };
  const piFmt = (t) => { let u = Math.round((wrap(t) / Math.PI) * 100) / 100; if (u >= 2) u = 0; return u === 0 ? "0" : u === 1 ? "π" : `${u.toFixed(2).replace(/0$/, "")}π`; };
  const SUB = { 0: "₀", 1: "₁", 2: "₂", 3: "₃", 4: "₄", 5: "₅", 6: "₆", 7: "₇", 8: "₈", 9: "₉", "-": "₋" };
  const sub = (n) => String(n).split("").map((c) => SUB[c]).join("");
  const SUP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
  const pow10 = (e) => "10" + String(e).split("").map((c) => SUP[c]).join("");

  const NOTES = { sq: "the checkerboard", c3: "a flat triangle", c4: "a flat square", q4: "chords and a face", ent: "not a polynomial" };
  const OPNOTE = {
    sq: "For the bosons: <i>Z</i>⊗<i>Z</i>, averaged over pairs.",
    c3: "For the bosons: read off diagonal 3 of <i>G</i>; needs 3 bosons.",
    c4: "For the bosons: read off diagonal 4 of <i>G</i>; needs 4 bosons.",
    q4: "For the bosons: frequency <i>d</i> read off diagonal <i>d</i>; needs 4 bosons.",
    ent: "For the bosons: the entanglement yield of Statement 9.",
    edit: "For the bosons: frequency <i>d</i> read off diagonal <i>d</i> of <i>G</i>.",
  };

  function formulaHTML() {
    const th = "<i>θ</i>";
    if (S.key === "ent") return `<i>f</i>(${th}) = <i>h</i><sub>2</sub>(cos²(${th}/2)), the entropy of a <i>Z</i> measurement`;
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
    `<li><button type="button" data-k="${k}" aria-pressed="false">${E.label}<span class="k">${NOTES[k]}</span></button></li>`).join("") +
    `<li id="mine" hidden><button type="button" data-k="mine" aria-pressed="true">your cost<span class="k">edited</span></button></li>`;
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
    $("opnote").innerHTML = OPNOTE[S.key || "edit"];
    const lastLabel = EXAMPLES[S.last] ? EXAMPLES[S.last].label : "";
    $("coef-note").textContent =
      S.key === "ent" ? "The entropy is not a polynomial: these are its terms up to 4θ. Moving a slider replaces it by them."
      : S.key === "sq" ? "Moving a slider keeps the cost but changes the bosons’ operator to the one that reads each frequency off its diagonal."
      : S.key === null ? `Your own cost, edited from ${lastLabel}. Pick an example above to go back.`
      : "";
  }

  function setExample(k) {
    const E = EXAMPLES[k], cost = E.make();
    S.key = k; S.last = k;
    const co = cost.kind === "trig" ? { a: cost.a, b: cost.b } : fourier(cost, DEG);
    for (let l = 0; l <= DEG; l++) { S.a[l] = co.a[l] || 0; S.b[l] = l ? co.b[l] || 0 : 0; }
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

  // levels, remembered per (cost, N, m)
  const opCache = new Map(), levCache = new Map();
  const opFor = (N) => { const k = S.costId + "#" + N; if (!opCache.has(k)) { if (opCache.size > 400) opCache.clear(); opCache.set(k, costOperator(S.spec, N)); } return opCache.get(k); };
  const mKey = () => `${S.m.x.toFixed(5)},${S.m.y.toFixed(5)}`;
  function levelFor(N) {
    const k = `${S.costId}#${N}#${mKey()}`;
    if (!levCache.has(k)) { if (levCache.size > 3000) levCache.clear(); levCache.set(k, levelAt(opFor(N), N, S.m.x, S.m.y)); }
    return levCache.get(k);
  }

  function solve() {
    S.roof = roofAt(S.cost, S.m.x, S.m.y, S.hull);
    S.lev = levelFor(S.N);
    S.G = toG(S.lev.Gamma, S.N);
    S.T = toeplitz(S.roof.atoms, S.N);
    // plate 2: the lowest level first (it fixes the vertical scale), then the rest, a few per frame
    const id = `${S.costId}#${mKey()}`;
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

  // the checkerboard of plate 3: cos²θ (Z⊗Z) at m = 0, for the current N
  const chkCache = new Map();
  function checker(N) {
    if (!chkCache.has(N)) {
      const L = levelAt(costOperator(OPERATORS.sq, N), N, 0, 0);
      chkCache.set(N, { L, G: toG(L.Gamma, N) });
    }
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
  // one matrix as dots: area the size of the entry, a hand for its phase; threads along the diagonals
  function drawMatrix(id, M, N, colour, opts = {}) {
    const box = $(id), { g, W, H } = canvasFor(box);
    const lab = opts.labels === false ? 4 : 20, s = Math.min(W, H) - lab - 2, cell = s / (N + 1), x0 = lab, y0 = lab;
    geom[id] = { x0, y0, cell, N };
    const cx = (l) => x0 + (l + 0.5) * cell, cy = (j) => y0 + (j + 0.5) * cell;
    // frame
    g.strokeStyle = C.rule; g.lineWidth = 0.8;
    g.strokeRect(x0 + 0.5, y0 + 0.5, s - 1, s - 1);
    // ribbons: each diagonal drawn as one band through its dots, as wide as the dots it joins; a
    // matrix constant along its diagonals is a set of straight stripes, any other is beads on a string
    const rad = (j, l) => 0.5 * cell * dotFrac(Math.hypot(M.re[j][l], M.im[j][l]));
    const hd = S.hov && opts.hover ? S.hov.l - S.hov.j : null;
    g.fillStyle = colour;
    for (let d = -N; d <= N && opts.ribbons !== false; d++) {
      const j0 = Math.max(0, -d), j1 = Math.min(N, N - d);
      g.globalAlpha = (d === hd ? 2 : 1) * (colour === C.accent ? 0.2 : 0.13);
      for (let j = j0; j < j1; j++) {
        const r1 = rad(j, j + d), r2 = rad(j + 1, j + 1 + d);
        if (r1 < 0.35 && r2 < 0.35) continue;
        const ax = cx(j + d), ay = cy(j), bx = cx(j + 1 + d), by = cy(j + 1), k = Math.SQRT1_2;
        // the band between two circles along the direction (1, 1)/√2: normals (1, -1)/√2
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
    // dots
    for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) {
      const re = M.re[j][l], im = M.im[j][l], v = Math.hypot(re, im);
      const r = 0.5 * cell * dotFrac(v);
      if (r < 0.35) continue;
      const x = cx(l), y = cy(j);
      const lit = S.hov && opts.hover && S.hov.j === j && S.hov.l === l;
      g.beginPath(); g.arc(x, y, Math.max(r, 0.9), 0, TAU); g.fillStyle = colour; g.fill();
      if (lit) { g.beginPath(); g.arc(x, y, Math.max(r, 2) + 3, 0, TAU); g.strokeStyle = colour; g.lineWidth = 1.2; g.stroke(); }
      if (r > 3.2) {
        const a = Math.atan2(im, re), w = Math.max(1.1, Math.min(2.2, cell * 0.09));
        g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r - w * 0.3) * Math.cos(a), y - (r - w * 0.3) * Math.sin(a));
        g.strokeStyle = C.paper; g.lineWidth = w; g.lineCap = "round"; g.stroke();
      }
    }
    // the count of bosons in |+> along the top and the side: 0, the middle, N
    if (opts.labels !== false) {
      g.font = `500 10.5px ${getComputedStyle(document.body).getPropertyValue("--sans")}`;
      g.fillStyle = C["ink-3"]; g.textAlign = "center"; g.textBaseline = "alphabetic";
      const marks = [...new Set([0, Math.floor(N / 2), N])];
      for (const k of marks) { g.fillText(String(k), cx(k), y0 - 6); }
      g.textAlign = "right"; g.textBaseline = "middle";
      for (const k of marks) g.fillText(String(k), x0 - 5, cy(k));
    }
  }

  function drawMatrices() {
    const N = S.N;
    $("mat-n").textContent = `N = ${N}`;
    drawMatrix("v-G", S.G, N, C.ink, { hover: true });
    drawMatrix("v-T", S.T, N, C.accent, { hover: true });
    // the note under the matrices: the entry pointed at, or what the picture says
    const note = $("matnote");
    if (S.hov) {
      const { j, l } = S.hov, d = l - j;
      note.innerHTML = `Row ${j}, column ${l}, diagonal <i>l</i> − <i>j</i> = ${d < 0 ? MINUS + -d : d}. The bosons: <i>G</i> = ${cfmt(S.G.re[j][l], S.G.im[j][l])}. ` +
        `The mixture: <i>c</i>${sub(d)} = ${cfmt(S.T.re[j][l], S.T.im[j][l])}, the same all along its diagonal.`;
    } else {
      const gap = S.roof.value - S.lev.value;
      note.innerHTML = Math.hypot(S.m.x, S.m.y) > 1 - 1e-9
        ? "On the rim only one state has this <i>m</i>: the condensate itself. The two matrices are the same, and so are level and roof."
        : gap < 5e-7
          ? "Here the bosons can do no better than a mixture of condensates: the level is the roof."
          : `The bosons’ matrix is not constant along its diagonals, and that is how they pay ${fmt(gap, 4)} less. Their dots grow toward the corners, where a condensate has almost nothing.`;
    }
    const key = $("key");
    if (!key.dataset.done || key.dataset.theme !== C.ink) {
      key.dataset.done = "1"; key.dataset.theme = C.ink;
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

  // hover on the matrices: an entry, lit in both
  for (const id of ["v-G", "v-T"]) {
    const el = $(id);
    el.addEventListener("pointermove", (e) => {
      const q = geom[id]; if (!q) return;
      const b = el.getBoundingClientRect(), l = Math.floor((e.clientX - b.left - q.x0) / q.cell), j = Math.floor((e.clientY - b.top - q.y0) / q.cell);
      const h = j >= 0 && l >= 0 && j <= q.N && l <= q.N ? { j, l } : null;
      if (JSON.stringify(h) !== JSON.stringify(S.hov)) { S.hov = h; request(); }
    });
    el.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse" && S.hov) { S.hov = null; request(); } });
    // a tap reads an entry too (touch has no hover); a second tap on it lets go
    el.addEventListener("click", (e) => {
      const q = geom[id]; if (!q || e.pointerType === "mouse") return;
      const b = el.getBoundingClientRect(), l = Math.floor((e.clientX - b.left - q.x0) / q.cell), j = Math.floor((e.clientY - b.top - q.y0) / q.cell);
      S.hov = j >= 0 && l >= 0 && j <= q.N && l <= q.N && !(S.hov && S.hov.j === j && S.hov.l === l) ? { j, l } : null; request();
    });
  }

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
    // the cheapest mixture: spokes from m to its condensates, dots on the rim
    if (sol.atoms.length > 1) for (const A of sol.atoms) { const p = xy(A.t); s += `<line x1="${mp[0]}" y1="${mp[1]}" x2="${p[0]}" y2="${p[1]}" stroke="var(--accent)" stroke-width="1.2"/>`; }
    for (const A of sol.atoms) { const p = xy(A.t); s += `<circle cx="${p[0]}" cy="${p[1]}" r="${dotR(A.w, 8)}" fill="var(--accent)" stroke="var(--paper)" stroke-width="1.4"/>`; }
    // the axes key: z to the right, x up
    s += `<text class="serif" x="${cx + R + 9}" y="${cy + 4}" font-size="12.5" font-style="italic">z</text>`;
    s += `<text class="serif" x="${cx}" y="${cy - R - 10}" text-anchor="middle" font-size="12.5" font-style="italic">x</text>`;
    // m, with its ring
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="11" fill="none" stroke="var(--ink-2)" stroke-width="1"/>`;
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="4" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.6"/>`;
    const lx = S.m.x > 0.4 ? mp[0] - 15 : mp[0] + 15, la = S.m.x > 0.4 ? "end" : "start";
    s += `<text class="serif" x="${lx}" y="${mp[1] - 9}" text-anchor="${la}" font-size="14" font-style="italic" fill="var(--ink)">m</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
    const hd = $("handle");
    hd.style.left = `${mp[0]}px`; hd.style.top = `${mp[1]}px`;
  }
  {
    const el = $("v-disc"), hd = $("handle");
    const toM = (e) => { const b = el.getBoundingClientRect(); return [(e.clientX - b.left - discGeom.cx) / discGeom.R, -(e.clientY - b.top - discGeom.cy) / discGeom.R]; };
    let drag = null, tap = null;
    el.addEventListener("pointerdown", (e) => {
      const onHandle = e.target === hd;
      if (e.pointerType === "touch" && !onHandle) { tap = { id: e.pointerId, x: e.clientX, y: e.clientY }; return; }
      el.setPointerCapture(e.pointerId);
      const p = toM(e);
      drag = { id: e.pointerId, off: onHandle ? [S.m.x - p[0], S.m.y - p[1]] : [0, 0] };
      if (!onHandle) setM(...p);
    });
    el.addEventListener("pointermove", (e) => { if (drag && drag.id === e.pointerId) { const p = toM(e); setM(p[0] + drag.off[0], p[1] + drag.off[1]); } });
    const end = (e) => {
      if (tap && tap.id === e.pointerId && e.type === "pointerup" && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 10) setM(...toM(e));
      tap = null;
      if (drag && drag.id === e.pointerId) drag = null;
    };
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
    el.addEventListener("keydown", (e) => {
      const d = e.shiftKey ? 0.1 : 0.02, k = { ArrowLeft: [-d, 0], ArrowRight: [d, 0], ArrowUp: [0, d], ArrowDown: [0, -d] }[e.key];
      if (k) { e.preventDefault(); setM(S.m.x + k[0], S.m.y + k[1]); }
    });
  }

  // ── plate 2: the level against 1/N, and the roof (svg) ──────────────────────────────────
  const levGeom = { X: null, lo: 2 };
  function drawLevels() {
    const box = $("v-lev"), W = box.clientWidth, H = box.clientHeight;
    const ml = 58, mr = 18, mt = 34, mb = 30, pw = W - ml - mr, ph = H - mt - mb;
    const lo = minBosons(S.spec), roof = S.roof.value, nref = Math.min(NMAX, lo + 2);
    // the vertical scale, fixed per cost and state: from the roof down a little past the level at
    // the third N; the few lower levels of the smallest N sit on the floor, with their values
    const gref = roof - (S.series[nref] ?? S.lev.value);
    let ymin = roof - 1.15 * gref, ymax = roof + 0.14 * gref;
    if (gref < 1e-6) { const h = 0.05 * Math.max(1, Math.abs(roof)); ymin = roof - h; ymax = roof + h; }
    const X = (N) => ml + pw * (N === Infinity ? 0 : (1 / N) / 0.5), Y0 = (v) => mt + ph * (1 - (v - ymin) / (ymax - ymin));
    const floor = mt + ph, Y = (v) => Math.min(floor, Y0(v));
    levGeom.X = X; levGeom.lo = lo;
    let s = "";
    // the top axis: N
    s += `<line x1="${ml}" y1="${mt - 10}" x2="${ml + pw}" y2="${mt - 10}" stroke="var(--rule)" stroke-width="0.8"/>`;
    for (const N of [Infinity, 24, 12, 8, 6, 4, 3, 2]) {
      if (N !== Infinity && N < lo) continue;
      const x = X(N);
      s += `<line x1="${x}" y1="${mt - 13}" x2="${x}" y2="${mt - 10}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
      s += `<text x="${x}" y="${mt - 17}" text-anchor="middle" font-size="11">${N === Infinity ? "∞" : N}</text>`;
    }
    s += `<text class="serif" x="${ml - 10}" y="${mt - 17}" text-anchor="end" font-size="12.5" font-style="italic">N</text>`;
    // the roof: a red line all the way to infinitely many bosons
    const yr = Y(roof);
    s += `<line x1="${X(Infinity)}" y1="${yr}" x2="${ml + pw}" y2="${yr}" stroke="var(--accent)" stroke-width="1.6"/>`;
    s += `<circle cx="${X(Infinity)}" cy="${yr}" r="3.4" fill="var(--paper)" stroke="var(--accent)" stroke-width="1.6"/>`;
    s += `<text x="${ml - 8}" y="${yr + 4}" text-anchor="end" font-size="12" fill="var(--accent)" class="num">${fmt(roof, 3)}</text>`;
    s += `<text x="${ml + pw}" y="${yr - 7}" text-anchor="end" font-size="12" fill="var(--accent)">roof</text>`;
    // the levels: dots, joined thinly
    let d = "";
    for (let N = lo; N <= NMAX; N++) if (S.series[N] != null) d += `${d ? "L" : "M"}${X(N).toFixed(2)},${Y(S.series[N]).toFixed(2)}`;
    s += `<path d="${d}" fill="none" stroke="var(--ink-3)" stroke-width="0.9"/>`;
    for (let N = lo; N <= NMAX; N++) {
      if (S.series[N] == null) continue;
      const v = S.series[N], x = X(N), on = N === S.N, hv = N === S.hovN;
      if (Y0(v) > floor + 0.5) {
        s += `<path d="M${x - 4},${floor - 5}h8l-4,6z" fill="var(--ink)"/>`;
        s += `<text x="${x}" y="${floor + 16}" text-anchor="middle" font-size="11" class="num">${fmt(v, 2)}</text>`;
      } else s += `<circle cx="${x}" cy="${Y(v)}" r="${on ? 4.2 : 2.6}" fill="var(--ink)"/>`;
      if (hv && !on) s += `<circle cx="${x}" cy="${Y(v)}" r="7" fill="none" stroke="var(--ink-3)" stroke-width="1"/>`;
    }
    // the chosen N: its level, and the gap to the roof
    const xn = X(S.N), yn = Y(S.lev.value), right = xn < ml + pw * 0.6, dx = right ? 12 : -12, anchor = right ? "start" : "end";
    s += `<circle cx="${xn}" cy="${yn}" r="8" fill="none" stroke="var(--ink)" stroke-width="1.2"/>`;
    if (yn - yr > 34) {
      s += `<line x1="${xn}" y1="${yr + 3}" x2="${xn}" y2="${yn - 10}" stroke="var(--ink-2)" stroke-width="1" stroke-dasharray="2 3"/>`;
      s += `<text x="${xn + dx * 0.6}" y="${(yr + yn) / 2 + 4}" text-anchor="${anchor}" font-size="12" class="num">${fmt(S.roof.value - S.lev.value, 4)} below the roof</text>`;
    }
    if (yn - yr > 18 && yn < floor - 1) s += `<text x="${ml - 8}" y="${yn + 4}" text-anchor="end" font-size="12" class="num" fill="var(--ink)">${fmt(S.lev.value, 3)}</text>`;
    s += `<text x="${xn + dx}" y="${Math.min(floor - 8, yn + 18)}" text-anchor="${anchor}" font-size="12">level, <tspan class="serif" font-style="italic">N</tspan> = ${S.N}</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }
  {
    const el = $("v-lev");
    const nAt = (e) => {
      if (!levGeom.X) return null;
      const b = el.getBoundingClientRect(), x = e.clientX - b.left;
      let best = null;
      for (let N = levGeom.lo; N <= NMAX; N++) { const d = Math.abs(levGeom.X(N) - x); if (d < 14 && (!best || d < best.d)) best = { d, N }; }
      return best ? best.N : null;
    };
    el.addEventListener("pointermove", (e) => { if (e.pointerType !== "mouse") return; const n = nAt(e); if (n !== S.hovN) { S.hovN = n; request(); } });
    el.addEventListener("pointerleave", () => { if (S.hovN != null) { S.hovN = null; request(); } });
    el.addEventListener("click", (e) => { const n = nAt(e); if (n != null) setN(n); });
  }

  // ── plate 3: the checkerboard, and how many bosons read 1 ──────────────────────────────
  const binom = (n, k) => { let c = 1; for (let i = 1; i <= k; i++) c = (c * (n - k + i)) / i; return c; };
  function drawChecker() {
    const N = S.N, { L, G } = checker(N);
    $("chk-l").innerHTML = `${fmt(L.value, 4)} at <i>N</i> = ${N}`;
    drawMatrix("v-C", G, N, C.ink, { hover: false, ribbons: false });
    // the count of bosons reading 1 under Z: the checkerboard state against the condensates at ±π/2
    const box = $("v-count"), W = box.clientWidth, H = box.clientHeight;
    const ml = 8, mr = 8, mt = 44, mb = 34, pw = W - ml - mr, ph = H - mt - mb;
    const pop = Array.from({ length: N + 1 }, (_, b) => Math.max(0, L.Gamma[b][b]));
    const bin = Array.from({ length: N + 1 }, (_, b) => binom(N, b) / 2 ** N);
    const top = Math.max(...pop, ...bin);
    const bw = pw / (N + 1), X = (b) => ml + (b + 0.5) * bw, Y = (p) => mt + ph * (1 - p / top);
    let s = `<line x1="${ml}" y1="${mt + ph}" x2="${ml + pw}" y2="${mt + ph}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
    for (let b = 0; b <= N; b++) if (pop[b] > 1e-9) s += `<rect x="${X(b) - bw * 0.32}" y="${Y(pop[b])}" width="${bw * 0.64}" height="${mt + ph - Y(pop[b])}" fill="var(--ink)"/>`;
    let d = "";
    for (let b = 0; b <= N; b++) d += `${b ? "L" : "M"}${X(b).toFixed(2)},${Y(bin[b]).toFixed(2)}`;
    s += `<path d="${d}" fill="none" stroke="var(--accent)" stroke-width="1.3"/>`;
    for (let b = 0; b <= N; b++) s += `<circle cx="${X(b)}" cy="${Y(bin[b])}" r="${Math.min(3, bw * 0.22)}" fill="var(--accent)"/>`;
    for (const b of [...new Set([0, Math.floor(N / 2), N])]) s += `<text x="${X(b)}" y="${mt + ph + 15}" text-anchor="middle" font-size="11">${b}</text>`;
    s += `<text x="${ml + pw / 2}" y="${H - 4}" text-anchor="middle" font-size="11">bosons that read 1 under <tspan class="serif" font-style="italic">Z</tspan></text>`;
    const hb = Math.floor(N / 2), xl = X(N % 2 ? hb + 1 : hb) + bw * 0.32 + 6;
    s += `<text x="${xl}" y="${mt + 14}" font-size="12" fill="var(--ink)">the bosons:</text>`;
    s += `<text x="${xl}" y="${mt + 28}" font-size="12" fill="var(--ink)">${N % 2 ? "half, give or take one" : "exactly half"}</text>`;
    s += `<text x="${ml}" y="${mt - 22}" font-size="12" fill="var(--accent)">the mixture of condensates:</text>`;
    s += `<text x="${ml}" y="${mt - 8}" font-size="12" fill="var(--accent)">each boson reads 1 by a coin toss</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }
  $("showchk").addEventListener("click", () => { if (S.key !== "sq") setExample("sq"); setM(0, 0); $("f-mat").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }); });

  // ── the readout ─────────────────────────────────────────────────────────────────────────
  function drawReadout() {
    const { x, y } = S.m, r = Math.hypot(x, y);
    $("r-m").innerHTML = r > 1 - 5e-4 ? `on the rim, <i>θ</i> = ${piFmt(Math.atan2(y, x))}` : `<i>m</i> = ${cfmt(x, y, 3)}`;
    $("r-roof").textContent = fmt(S.roof.value, 4);
    $("r-lev").innerHTML = `${fmt(S.lev.value, 4)} <span style="font-size:14px;color:var(--ink-2)">at <i>N</i> = ${S.N}</span>`;
    const gap = S.roof.value - S.lev.value;
    $("r-save").innerHTML = gap < 5e-7 ? "The bosons can do no better than the condensates here."
      : `The bosons pay ${fmt(gap, 4)} less than any mixture of condensates.`;
    $("nval").innerHTML = `<i>N</i> = ${S.N}`;
    const e = Math.max(S.lev.err, S.roof.err || 0);
    $("cert").innerHTML = S.lev.rim ? "on the rim the level is the condensate’s cost itself"
      : `at this <i>m</i> and <i>N</i> they agree to within ${e < 1e-15 ? pow10(-15) : pow10(Math.ceil(Math.log10(e)))}`;
  }

  function drawAll() {
    if (!S.lev) return;
    drawDisc(); drawMatrices(); drawLevels(); drawChecker(); drawReadout();
  }

  // ── theme ────────────────────────────────────────────────────────────────────────────────
  const themeBtn = $("theme");
  const isDark = () => { const t = document.documentElement.dataset.theme; return t ? t === "dark" : darkMQ.matches; };
  const syncTheme = () => { themeBtn.textContent = isDark() ? "Light" : "Dark"; readColours(); request(); };
  themeBtn.addEventListener("click", () => { document.documentElement.dataset.theme = isDark() ? "light" : "dark"; syncTheme(); });
  darkMQ.addEventListener("change", syncTheme);
  new MutationObserver(syncTheme).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  const sizer = new ResizeObserver(() => request());
  for (const id of ["v-disc", "v-G", "v-T", "v-lev", "v-C", "v-count"]) sizer.observe($(id));

  // ── start: cos²θ, eight bosons, m = 1/2: a chord, and a real matrix ─────────────────────────────────
  if (matchMedia("(min-width: 721px)").matches) $("coefbox").open = false;
  readColours();
  syncTheme();
  setExample("sq");
  if (document.fonts) document.fonts.ready.then(request);
  // for the page's own screenshots and tests
  window.bosonsPage = { setM, setN, setExample, point: (j, l) => { S.hov = j == null ? null : { j, l }; request(); }, state: () => S };
}
