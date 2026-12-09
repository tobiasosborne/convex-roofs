// app.mjs: the drawing and the interaction of "The roof on a circle". All mathematics is in
// roof.mjs; this file only asks it questions and draws the answers.
import { EXAMPLES, trigCost, mixCost, fourier, buildHull, roofAt, TAU } from "./roof.mjs";

{
  const DEG = 4;            // coefficients up to cos 4θ, sin 4θ
  const NH = 360;           // samples of the curve for the hull (a multiple of KCH)
  const KCH = 6;            // draw every KCH-th chord of a ruled strip
  const $ = (id) => document.getElementById(id);
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const darkMQ = matchMedia("(prefers-color-scheme: dark)");

  const S = {
    key: "q4", fromEnt: false,
    a: [0, 0, 0, 0, 0], b: [0, 0, 0, 0, 0],
    cost: null, hull: null, sol: null,
    m: { x: 0.2, y: 0.32 },
    az: -0.62, el: -0.4,
    tween: null,
  };

  // ── numbers in words and figures ──────────────────────────────────────────────────────────
  const MINUS = "−";
  const fmt = (v, d = 3) => { const s = Math.abs(v).toFixed(d); return (v < 0 && +s !== 0 ? MINUS : "") + s; };
  const deg = (t) => `${Math.round((t * 180) / Math.PI) % 360}°`;
  const SUP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
  const pow10 = (e) => "10" + String(e).split("").map((c) => SUP[c]).join("");
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

  function formulaHTML() {
    const th = "<i>θ</i>";
    if (S.key === "ent") return `<i>f</i>(${th}) = <i>h</i><sub>2</sub>((1 + cos ${th})/2), the entropy of a <i>Z</i> measurement`;
    if (S.key === "sq") return `<i>f</i>(${th}) = cos²${th} = ½ + ½ cos 2${th}`;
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
  const rgb = (hex) => { const h = hex.replace("#", ""); return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16)); };
  const mix = (h1, h2, s) => { const p = rgb(h1), q = rgb(h2); return `rgb(${p.map((v, i) => Math.round(v + (q[i] - v) * s)).join(",")})`; };
  const alpha = (hex, a) => `rgba(${rgb(hex).join(",")},${a})`;

  // ── the controls ─────────────────────────────────────────────────────────────────────────
  const exList = $("examples");
  exList.innerHTML = Object.entries(EXAMPLES).map(([k, E]) =>
    `<li><button type="button" data-k="${k}" aria-pressed="false">${E.label}<span class="k">${k === "q4" ? "degree 4" : k === "ent" ? "not a polynomial" : ""}</span></button></li>`).join("");
  exList.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) setExample(b.dataset.k); });

  const rows = [];
  for (let l = 0; l <= DEG; l++) {
    rows.push({ l, part: "a", label: l === 0 ? "constant" : `cos ${l > 1 ? l : ""}<i>θ</i>` });
    if (l) rows.push({ l, part: "b", label: `sin ${l > 1 ? l : ""}<i>θ</i>` });
  }
  $("coef").innerHTML = rows.map((r, n) =>
    `<tr><th scope="row"><label for="c${n}">${r.label}</label></th><td><input type="range" id="c${n}" min="-1" max="1" step="0.01" data-n="${n}"></td><td class="val num" id="cv${n}"></td></tr>`).join("");
  $("coef").addEventListener("input", (e) => {
    const n = +e.target.dataset.n, r = rows[n];
    if (S.key === "ent") S.fromEnt = true;
    S.key = null;
    S[r.part][r.l] = +e.target.value;
    S.tween = null;
    setCost(trigCost(S.a.slice(), S.b.slice()));
    syncControls(false);
  });

  function syncControls(moveSliders = true) {
    exList.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.k === S.key)));
    rows.forEach((r, n) => {
      const v = S[r.part][r.l];
      if (moveSliders) $("c" + n).value = v;
      $("cv" + n).textContent = fmt(v, 2);
    });
    $("formula").innerHTML = formulaHTML();
    $("coef-note").textContent =
      S.key === "ent" ? "The entropy is not a polynomial: these are its terms up to 4θ. Moving a slider replaces it by them."
      : S.fromEnt && S.key === null ? "Now the entropy’s terms up to 4θ, edited: a polynomial."
      : "";
  }

  function setExample(k) {
    const E = EXAMPLES[k], next = E.make();
    S.key = k; S.fromEnt = false;
    const co = next.kind === "trig" ? { a: next.a, b: next.b } : fourier(next, DEG);
    for (let l = 0; l <= DEG; l++) { S.a[l] = co.a[l] || 0; S.b[l] = l ? co.b[l] || 0 : 0; }
    syncControls(true);
    if (S.cost && !reduced.matches) {
      const from = S.cost, t0 = performance.now(), dur = 320;
      S.tween = { from, to: next, t0, dur };
      const step = (now) => {
        if (!S.tween || S.tween.to !== next) return;
        const u = Math.min(1, (now - t0) / dur), e = 1 - (1 - u) ** 3;
        if (u >= 1) { S.tween = null; setCost(next); return; }
        setCost(mixCost(from, next, e));
        requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    } else setCost(next);
  }

  function setCost(cost) {
    S.cost = cost;
    S.hull = buildHull(cost, NH);
    let lo = Infinity, hi = -Infinity;
    for (const h of S.hull.H) { lo = Math.min(lo, h); hi = Math.max(hi, h); }
    S.fRange = [lo, hi];
    solveAndDraw();
  }

  function solveAndDraw() {
    S.sol = roofAt(S.cost, S.m.x, S.m.y, S.hull);
    request();
  }

  let pending = false;
  function request() { if (!pending) { pending = true; requestAnimationFrame(() => { pending = false; drawAll(); }); } }

  // ── the state m: drag in either disc, or the arrow keys ──────────────────────────────────
  function setM(x, y) {
    const r = Math.hypot(x, y);
    if (r > 1) { x /= r; y /= r; }
    S.m = { x, y };
    solveAndDraw();
  }
  const discGeom = {};
  function bindDisc(id) {
    const el = $(id);
    const toM = (e) => { const g = discGeom[id], b = el.getBoundingClientRect(); return [(e.clientX - b.left - g.cx) / g.R, -(e.clientY - b.top - g.cy) / g.R]; };
    el.addEventListener("pointerdown", (e) => { el.setPointerCapture(e.pointerId); setM(...toM(e)); });
    el.addEventListener("pointermove", (e) => { if (el.hasPointerCapture(e.pointerId)) setM(...toM(e)); });
    el.addEventListener("keydown", (e) => {
      const d = e.shiftKey ? 0.1 : 0.02, k = { ArrowLeft: [-d, 0], ArrowRight: [d, 0], ArrowUp: [0, d], ArrowDown: [0, -d] }[e.key];
      if (k) { e.preventDefault(); setM(S.m.x + k[0], S.m.y + k[1]); }
    });
  }
  bindDisc("v-tiles"); bindDisc("v-ens");

  {
    const el = $("v-roof");
    let last = null;
    el.addEventListener("pointerdown", (e) => { el.setPointerCapture(e.pointerId); last = [e.clientX, e.clientY]; });
    el.addEventListener("pointermove", (e) => {
      if (!last || !el.hasPointerCapture(e.pointerId)) return;
      turn((e.clientX - last[0]) * 0.008, (e.clientY - last[1]) * 0.008);
      last = [e.clientX, e.clientY];
    });
    el.addEventListener("pointerup", () => (last = null));
    el.addEventListener("keydown", (e) => {
      const k = { ArrowLeft: [-0.08, 0], ArrowRight: [0.08, 0], ArrowUp: [0, -0.06], ArrowDown: [0, 0.06] }[e.key];
      if (k) { e.preventDefault(); turn(...k); }
    });
  }
  function turn(da, de) {
    S.az += da;
    S.el = Math.max(-1.35, Math.min(1.05, S.el + de));
    request();
  }

  // ── shared reading of the solution ───────────────────────────────────────────────────────
  const corners = () => {
    const sol = S.sol;
    if (sol.kind === "face" && sol.face != null && S.hull.faces[sol.face]) return S.hull.faces[sol.face].v.map((j) => S.hull.th[j]);
    return null;
  };
  const dotR = (w, rmax) => Math.max(2.2, rmax * Math.sqrt(w));

  // ── 1. the roof, from below (canvas) ─────────────────────────────────────────────────────
  function drawRoof() {
    const box = $("v-roof"), cv = box.querySelector("canvas");
    const W = box.clientWidth, H = box.clientHeight, dpr = Math.min(2, window.devicePixelRatio || 1);
    if (!W || !H) return;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    const g = cv.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, W, H);

    const { th, X, Y, H: F, tris, edges, N } = S.hull;
    const [flo, fhi] = S.fRange, span = Math.max(fhi - flo, 1e-9), HZ = 0.95;
    const Z = (f) => ((f - flo) / span - 0.5) * HZ;
    const zTop = 0.5 * HZ + 0.14, zFloor = -0.5 * HZ - 0.3;
    const ca = Math.cos(S.az), sa = Math.sin(S.az), cb = Math.cos(S.el), sb = Math.sin(S.el);
    const s = Math.min(W * 0.46, H / 2.2), cx = W / 2, cy = H * 0.5;
    const P = (x, y, z) => { const x1 = x * ca - y * sa, y1 = x * sa + y * ca; return [cx + s * x1, cy - s * (z * cb + y1 * sb), y1 * cb - z * sb]; };
    // directions in the world: toward the viewer, and the light (from the viewer's upper left)
    const toW = (r, t, u) => [r * ca + t * sa, -r * sa + t * ca, u];
    const tv = toW(0, -cb, sb), up = toW(0, sb, cb), rt = toW(1, 0, 0);
    let L = [0, 1, 2].map((i) => -0.5 * rt[i] + 0.55 * up[i] + 1.0 * tv[i]);
    const nl = Math.hypot(...L); L = L.map((v) => v / nl);

    const pts = Array.from({ length: N }, (_, j) => P(X[j], Y[j], Z(F[j])));
    const prims = [];
    // roof triangles, each carrying the chords and face edges that lie on it
    const drawn = new Set();
    for (const T of tris) {
      const [i, k, j] = T.v;
      const A = [X[i], Y[i], Z(F[i])], B = [X[k], Y[k], Z(F[k])], Cc = [X[j], Y[j], Z(F[j])];
      const u = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], v = [Cc[0] - A[0], Cc[1] - A[1], Cc[2] - A[2]];
      let n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
      const nn = Math.hypot(...n); n = n.map((q) => q / nn);
      const facing = n[0] * tv[0] + n[1] * tv[1] + n[2] * tv[2];
      if (facing < 0) n = n.map((q) => -q);
      const shade = Math.max(0, n[0] * L[0] + n[1] * L[1] + n[2] * L[2]);
      const lines = [];
      for (const [p, q] of [[i, k], [k, j], [i, j]]) {
        const gap = Math.min(q - p, N - (q - p));
        if (gap < 2) continue;
        lines.push([p, q, p * N + q]);
      }
      const d = (pts[i][2] + pts[k][2] + pts[j][2]) / 3;
      prims.push({ d, kind: "tri", v: [pts[i], pts[k], pts[j]], shade, flat: T.flat, lines });
    }
    const edgeFlat = new Map(edges.map((e) => [e.i * N + e.j, e.flat]));
    // the cylinder: hairlines from the curve up to a ring, every 4 degrees
    const fence = Math.round(N / 90);
    for (let j = 0; j < N; j += fence) {
      const a = pts[j], b = P(X[j], Y[j], zTop);
      prims.push({ d: (a[2] + b[2]) / 2 + 0.02, kind: "fence", a, b });
    }
    for (let j = 0; j < N; j++) {
      const a = pts[j], b = pts[(j + 1) % N];
      prims.push({ d: (a[2] + b[2]) / 2 - 0.015, kind: "curve", a, b });
    }
    prims.sort((p, q) => q.d - p.d);

    // ghost of the whole curve, seen faintly through the roof where it is hidden
    g.lineWidth = 1; g.strokeStyle = alpha(C["ink-3"], 0.55); g.setLineDash([2, 3]);
    g.beginPath(); pts.forEach((p, j) => (j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.closePath(); g.stroke();
    g.setLineDash([]);
    // the ring on which the cylinder ends
    g.lineWidth = 0.6; g.strokeStyle = alpha(C["ink-3"], 0.6);
    g.beginPath(); for (let j = 0; j <= 120; j++) { const t = (TAU * j) / 120, p = P(Math.cos(t), Math.sin(t), zTop); j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]); } g.stroke();

    g.lineJoin = "round"; g.lineCap = "round";
    for (const p of prims) {
      if (p.kind === "tri") {
        const [a, b, c] = p.v;
        g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.lineTo(c[0], c[1]); g.closePath();
        g.fillStyle = mix(C.paper, C.accent, 0.1 + 0.3 * p.shade);
        g.globalAlpha = 0.93; g.fill(); g.globalAlpha = 1;
        g.strokeStyle = g.fillStyle; g.lineWidth = 0.6; g.stroke(); // close hairline seams
        for (const [i, j, key] of p.lines) {
          const flat = edgeFlat.get(key);
          const strip = !flat && (j - i) % KCH === 0;
          const faceEdge = flat && !isInnerFaceEdge(i, j);
          if (!strip && !faceEdge) continue;
          g.strokeStyle = alpha(C.accent, faceEdge ? 0.95 : 0.55); g.lineWidth = faceEdge ? 1.1 : 0.7;
          g.beginPath(); g.moveTo(pts[i][0], pts[i][1]); g.lineTo(pts[j][0], pts[j][1]); g.stroke();
        }
      } else if (p.kind === "fence") {
        g.strokeStyle = alpha(C["ink-3"], 0.45); g.lineWidth = 0.6;
        g.beginPath(); g.moveTo(p.a[0], p.a[1]); g.lineTo(p.b[0], p.b[1]); g.stroke();
      } else {
        g.strokeStyle = C.ink; g.lineWidth = 1.7;
        g.beginPath(); g.moveTo(p.a[0], p.a[1]); g.lineTo(p.b[0], p.b[1]); g.stroke();
      }
    }

    // the state: on the floor (the disc of states), its plumb line, its point on the roof
    g.strokeStyle = alpha(C["ink-3"], 0.8); g.lineWidth = 0.7; g.setLineDash([1.5, 3]);
    g.beginPath(); for (let j = 0; j <= 120; j++) { const t = (TAU * j) / 120, p = P(Math.cos(t), Math.sin(t), zFloor); j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]); } g.stroke();
    g.setLineDash([]);
    const sol = S.sol, mz = Z(sol.value);
    const m0 = P(S.m.x, S.m.y, zFloor), m1 = P(S.m.x, S.m.y, mz);
    const atomsP = sol.atoms.map((A) => ({ p: P(Math.cos(A.t), Math.sin(A.t), Z(S.cost.f(A.t))), w: A.w, t: A.t }));
    g.strokeStyle = C["ink-2"]; g.lineWidth = 0.8;
    g.beginPath(); g.moveTo(m0[0], m0[1]); g.lineTo(m1[0], m1[1]); g.stroke();
    // the piece of roof over m, in the accent
    g.strokeStyle = C.accent; g.lineWidth = 2;
    const cs = corners();
    if (cs) {
      g.fillStyle = alpha(C.accent, 0.16);
      g.beginPath(); cs.forEach((t, n) => { const p = P(Math.cos(t), Math.sin(t), Z(S.cost.f(t))); n ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]); }); g.closePath(); g.fill(); g.stroke();
    } else if (atomsP.length > 1) {
      g.beginPath(); atomsP.forEach((A, n) => (n ? g.lineTo(A.p[0], A.p[1]) : g.moveTo(A.p[0], A.p[1]))); if (atomsP.length > 2) g.closePath(); g.stroke();
    }
    for (const A of atomsP) { g.fillStyle = C.ink; g.beginPath(); g.arc(A.p[0], A.p[1], dotR(A.w, 6), 0, TAU); g.fill(); }
    g.fillStyle = C["ink-2"]; g.beginPath(); g.arc(m0[0], m0[1], 2.4, 0, TAU); g.fill();
    g.fillStyle = C.accent; g.strokeStyle = C.paper; g.lineWidth = 2;
    g.beginPath(); g.arc(m1[0], m1[1], 4.2, 0, TAU); g.stroke(); g.fill();

    // labels on the things they name
    g.font = `italic 15px ${getComputedStyle(document.body).fontFamily}`;
    g.textBaseline = "middle";
    const halo = (txt, x, y, col, align = "left") => { g.textAlign = align; g.lineWidth = 4; g.strokeStyle = C.paper; g.strokeText(txt, x, y); g.fillStyle = col; g.fillText(txt, x, y); };
    halo("m", m0[0] + 7, m0[1] + 2, C["ink-2"]);
    // the curve: its lowest point on screen
    let jl = 0; pts.forEach((p, j) => { if (p[1] > pts[jl][1]) jl = j; });
    halo("f(θ)", pts[jl][0] + 9, pts[jl][1] + 12, C.ink);
    // the roof: a visible point of the surface far from the state
    g.font = `600 13px ${getComputedStyle(document.querySelector("figure h2")).fontFamily}`;
    let best = null;
    for (let q = 0; q < 12; q++) {
      const t = (TAU * q) / 12, x = 0.42 * Math.cos(t), y = 0.42 * Math.sin(t);
      const R = roofAt(S.cost, x, y, S.hull), p = P(x, y, Z(R.value));
      const dist = Math.hypot(p[0] - m1[0], p[1] - m1[1]) - Math.abs(p[2]) * 40;
      if (!best || dist > best.dist) best = { p, dist };
    }
    if (best) halo("roof", best.p[0], best.p[1], C.accent, "center");

    function isInnerFaceEdge(i, j) {
      // an edge inside a merged flat face (the diagonal of the square) is not drawn
      for (const Fc of S.hull.faces) {
        const v = Fc.v, a = v.indexOf(i), b = v.indexOf(j);
        if (a < 0 || b < 0) continue;
        const d = Math.abs(a - b);
        if (d !== 1 && d !== v.length - 1) return true;
      }
      return false;
    }
  }

  // ── 2. the disc, cut into pieces (svg) ───────────────────────────────────────────────────
  function discFrame(id, pad) {
    const box = $(id), W = box.clientWidth, H = box.clientHeight;
    const R = Math.max(40, Math.min(W / 2 - pad - (id === "v-tiles" ? 24 : 0), H / 2 - pad + 4)), cx = W / 2, cy = H / 2 + 4;
    discGeom[id] = { cx, cy, R };
    return { box, W, H, R, cx, cy, xy: (t, r = 1) => [cx + R * r * Math.cos(t), cy - R * r * Math.sin(t)] };
  }
  const pt = (p) => `${p[0].toFixed(2)},${p[1].toFixed(2)}`;

  function drawTiles() {
    const { box, W, H, R, cx, cy, xy } = discFrame("v-tiles", 26);
    const { th, edges, faces, N } = S.hull;
    let s = "";
    for (const Fc of faces) s += `<polygon points="${Fc.v.map((j) => pt(xy(th[j]))).join(" ")}" fill="var(--rule-2)" stroke="var(--ink)" stroke-width="1" stroke-linejoin="round"/>`;
    let d = "";
    for (const e of edges) if (!e.flat && (e.j - e.i) % KCH === 0) d += `M${pt(xy(th[e.i]))}L${pt(xy(th[e.j]))}`;
    s += `<path d="${d}" fill="none" stroke="var(--ink-3)" stroke-width="0.7" opacity="0.8"/>`;
    // the piece under m
    const sol = S.sol, cs = corners();
    if (cs) s += `<polygon points="${cs.map((t) => pt(xy(t))).join(" ")}" fill="var(--accent-tint)" stroke="var(--accent)" stroke-width="2" stroke-linejoin="round"/>`;
    else if (sol.atoms.length === 2) s += `<line x1="${xy(sol.atoms[0].t)[0]}" y1="${xy(sol.atoms[0].t)[1]}" x2="${xy(sol.atoms[1].t)[0]}" y2="${xy(sol.atoms[1].t)[1]}" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/>`;
    else if (sol.atoms.length === 3) s += `<polygon points="${sol.atoms.map((A) => pt(xy(A.t))).join(" ")}" fill="var(--accent-tint)" stroke="var(--accent)" stroke-width="2"/>`;
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="var(--ink)" stroke-width="1.3"/>`;
    // quarter ticks, and where θ = 0 is
    for (let q = 0; q < 4; q++) { const a = xy((q * Math.PI) / 2, 1), b = xy((q * Math.PI) / 2, 1 + 7 / R); s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--ink)" stroke-width="1"/>`; }
    s += `<text class="serif" x="${cx + R + 10}" y="${cy + 4}" font-size="13" font-style="italic">θ = 0</text>`;
    const mp = [cx + R * S.m.x, cy - R * S.m.y];
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="5" fill="var(--ink)" stroke="var(--paper)" stroke-width="2"/>`;
    s += `<text class="serif" x="${mp[0] + 9}" y="${mp[1] - 8}" font-size="15" font-style="italic" fill="var(--ink)">m</text>`;
    box.querySelector("svg").innerHTML = s;
    box.querySelector("svg").setAttribute("viewBox", `0 0 ${W} ${H}`);
  }

  // ── 3. the cheapest mixture (svg) ────────────────────────────────────────────────────────
  function drawEnsemble() {
    const { box, W, H, R, cx, cy, xy } = discFrame("v-ens", 46);
    const sol = S.sol, mp = [cx + R * S.m.x, cy - R * S.m.y], rmax = Math.max(9, R * 0.12);
    let s = `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="var(--ink-3)" stroke-width="0.8"/>`;
    for (const A of sol.atoms) { const p = xy(A.t); s += `<line x1="${mp[0]}" y1="${mp[1]}" x2="${p[0]}" y2="${p[1]}" stroke="var(--ink-2)" stroke-width="0.9"/>`; }
    const byAngle = sol.atoms.map((A) => ({ ...A })).sort((p, q) => p.t - q.t);
    byAngle.forEach((A, n) => {
      const prev = byAngle[(n + byAngle.length - 1) % byAngle.length];
      const close = n > 0 || byAngle.length > 1 ? Math.abs(Math.atan2(Math.sin(A.t - prev.t), Math.cos(A.t - prev.t))) < 0.45 && prev !== A : false;
      A.out = close && A.w <= prev.w ? 34 : 0;
    });
    for (const A of byAngle) {
      const p = xy(A.t), r = dotR(A.w, rmax);
      s += `<circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="var(--ink)" stroke="var(--paper)" stroke-width="1.5"/>`;
      if (sol.atoms.length > 1 || A.w < 1) {
        const c = Math.cos(A.t), sn = Math.sin(A.t), off = rmax + 10 + A.out, lp = xy(A.t, 1 + off / R);
        const anchor = c > 0.35 ? "start" : c < -0.35 ? "end" : "middle";
        const dy = sn > 0.35 ? -8 : sn < -0.35 ? 12 : 0;
        s += `<text class="serif num" x="${lp[0]}" y="${lp[1] + dy}" text-anchor="${anchor}" font-size="14" fill="var(--ink)">${A.w.toFixed(2)}</text>`;
        s += `<text x="${lp[0]}" y="${lp[1] + dy + 14}" text-anchor="${anchor}" font-size="11.5">${deg(A.t)}</text>`;
      }
    }
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="4.5" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.5"/>`;
    s += `<text class="serif" x="${mp[0] + 9}" y="${mp[1] - 8}" font-size="15" font-style="italic" fill="var(--ink)">m</text>`;
    box.querySelector("svg").innerHTML = s;
    box.querySelector("svg").setAttribute("viewBox", `0 0 ${W} ${H}`);
  }

  // ── 4. the certificate (svg) ─────────────────────────────────────────────────────────────
  const niceCeil = (v) => { const p = 10 ** Math.floor(Math.log10(v)); for (const k of [1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) if (k * p >= v * 0.999) return k * p; return 10 * p; };
  function drawDual() {
    const box = $("v-dual"), W = box.clientWidth, H = box.clientHeight;
    const ml = 36, mr = 14, mt = 24, mb = 34, pw = W - ml - mr, ph = H - mt - mb;
    const sol = S.sol, P = sol.plane, cost = S.cost;
    const M = 480, gs = [];
    let gmax = 0;
    for (let j = 0; j <= M; j++) { const t = (TAU * j) / M, v = cost.f(t) - P.a - P.b1 * Math.cos(t) - P.b2 * Math.sin(t); gs.push([t, v]); gmax = Math.max(gmax, v); }
    const top = niceCeil(Math.max(gmax, 1e-6));
    const X = (t) => ml + (pw * t) / TAU, Y = (v) => mt + ph * (1 - v / top);
    let d = "", jmax = 0;
    gs.forEach(([t, v], j) => { d += (j ? "L" : "M") + X(t).toFixed(2) + "," + Y(Math.max(v, -top * 0.02)).toFixed(2); if (v > gs[jmax][1]) jmax = j; });
    let s = `<path d="${d}L${X(TAU)},${Y(0)}L${X(0)},${Y(0)}Z" fill="var(--rule-2)" opacity="0.7"/>`;
    s += `<line x1="${ml}" y1="${Y(0)}" x2="${ml + pw}" y2="${Y(0)}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
    s += `<path d="${d}" fill="none" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round"/>`;
    // the angle axis
    const ticks = [[0, "0"], [Math.PI / 2, "π/2"], [Math.PI, "π"], [1.5 * Math.PI, "3π/2"], [TAU, "2π"]];
    for (const [t, lab] of ticks) {
      s += `<line x1="${X(t)}" y1="${Y(0)}" x2="${X(t)}" y2="${Y(0) + 5}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
      s += `<text class="serif" x="${X(t)}" y="${Y(0) + 20}" text-anchor="middle" font-size="13" font-style="italic">${lab}</text>`;
    }
    s += `<text class="serif num" x="${ml - 8}" y="${Y(0) + 4}" text-anchor="end" font-size="12.5">0</text>`;
    s += `<text class="serif num" x="${ml - 8}" y="${Y(top) + 4}" text-anchor="end" font-size="12.5">${fmt(top, top < 0.1 ? 3 : top < 1 ? 2 : 1)}</text>`;
    s += `<line x1="${ml - 4}" y1="${Y(top)}" x2="${ml}" y2="${Y(top)}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
    // the atoms: where it touches zero
    const rmax = 7;
    for (const A of sol.atoms) {
      s += `<circle cx="${X(A.t)}" cy="${Y(0)}" r="${dotR(A.w, rmax)}" fill="var(--ink)" stroke="var(--paper)" stroke-width="1.5"/>`;
    }
    // the label sits by the highest point of the curve
    const [tm, vm] = gs[jmax], lx = Math.min(Math.max(X(tm), ml + 90), ml + pw - 90), ly = Math.max(Y(vm) - 9, mt - 6);
    const poly = S.cost.kind === "trig";
    s += `<text class="serif" x="${lx}" y="${ly}" text-anchor="middle" font-size="14.5" font-style="italic" fill="var(--ink)">f − y<tspan font-size="10.5" dy="3">W</tspan><tspan dy="-3"> − e ${poly ? "= |q|²" : "≥ 0"}</tspan></text>`;
    box.querySelector("svg").innerHTML = s;
    box.querySelector("svg").setAttribute("viewBox", `0 0 ${W} ${H}`);
  }

  // ── the readout ──────────────────────────────────────────────────────────────────────────
  function drawReadout() {
    const sol = S.sol, { x, y } = S.m;
    $("r-m").innerHTML = `<i>m</i> = ${fmt(x, 2)} ${y < 0 ? MINUS : "+"} ${Math.abs(y).toFixed(2)}<i>i</i>`;
    $("r-val").textContent = fmt(sol.value, 4);
    const n = sol.atoms.length, cs = corners();
    let mixTxt;
    if (sol.kind === "point") mixTxt = "m is pure: itself";
    else if (cs && cs.length > 3) mixTxt = `on a flat face with ${cs.length} corners; many mixtures tie`;
    else if (n === 3) mixTxt = "three pure states, on a flat triangle";
    else if (n === 2) mixTxt = "two pure states, on a chord";
    else mixTxt = `${n} pure states`;
    $("r-mix").textContent = mixTxt;
    const e = sol.err;
    $("r-how").textContent = sol.kind === "point" ? "On the circle the roof is f itself." :
      `Upper and lower bounds agree to ${e < 1e-15 ? pow10(-15) : pow10(Math.ceil(Math.log10(e)))}${sol.kind === "sampled" ? " (sampled hull only)" : ""}.`;
  }

  function drawAll() {
    if (!S.sol) return;
    drawRoof(); drawTiles(); drawEnsemble(); drawDual(); drawReadout();
  }

  // ── theme ────────────────────────────────────────────────────────────────────────────────
  const themeBtn = $("theme");
  const isDark = () => { const t = document.documentElement.dataset.theme; return t ? t === "dark" : darkMQ.matches; };
  const syncTheme = () => { themeBtn.textContent = isDark() ? "Light" : "Dark"; readColours(); request(); };
  themeBtn.addEventListener("click", () => { document.documentElement.dataset.theme = isDark() ? "light" : "dark"; syncTheme(); });
  darkMQ.addEventListener("change", syncTheme);
  new MutationObserver(syncTheme).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  const sizer = new ResizeObserver(() => request());
  for (const id of ["v-roof", "v-tiles", "v-ens", "v-dual"]) sizer.observe($(id));

  // ── start: the generic quartic, a state inside a flat triangle's neighbourhood ───────────
  readColours();
  syncTheme();
  setExample("q4");
  if (document.fonts) document.fonts.ready.then(request);
}
