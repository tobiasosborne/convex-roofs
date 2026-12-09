// app.mjs: the drawing and the interaction of "The roof on a circle". All mathematics is in
// roof.mjs; this file only asks it questions and draws the answers.
//
// Revision r2 (after reviews/critic-web-roof-r1.md): the atoms of the answer are one set of marks
// across all views, named by their angle in multiples of π, and pointing at one lights it in every
// view; the disc carries the mixture; plate 3 draws f itself with the plane under the roof; plate 4
// is their difference on the same vertical scale.
import { EXAMPLES, trigCost, mixCost, fourier, buildHull, roofAt, eigenMix, contacts, wrap, TAU } from "./roof.mjs";

{
  const DEG = 4;            // coefficients up to cos 4θ, sin 4θ
  const NH = 360;           // samples of the curve for the hull (a multiple of KCH)
  const KCH = 12;           // draw every KCH-th chord of a ruled strip
  const AZ0 = -0.62, EL0 = -0.4;
  const $ = (id) => document.getElementById(id);
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const darkMQ = matchMedia("(prefers-color-scheme: dark)");

  const S = {
    key: "sq", last: "sq",
    a: [0, 0, 0, 0, 0], b: [0, 0, 0, 0, 0],
    cost: null, hull: null, sol: null, rival: null,
    extra: [], everywhere: false, tie: false,   // contacts of the plane the mixture leaves unused
    m: { x: 0.45, y: 0.3 },            // a plain chord of cos²θ, off centre
    az: AZ0, el: EL0,
    tween: null,
    hov: null,                          // { t, atom } : the angle pointed at, and the atom if any
    showRival: false,
    atom3: [],                          // screen positions of the atoms in plate 1
  };

  // ── numbers in words and figures ──────────────────────────────────────────────────────────
  const MINUS = "−";
  const fmt = (v, d = 3) => { const s = Math.abs(v).toFixed(d); return (v < 0 && +s !== 0 ? MINUS : "") + s; };
  // an angle in multiples of π, the one unit of the page
  const piFmt = (t) => { let u = Math.round((wrap(t) / Math.PI) * 100) / 100; if (u >= 2) u = 0; return u === 0 ? "0" : u === 1 ? "π" : `${u.toFixed(2).replace(/0$/, "")}π`; };
  const SUP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
  const pow10 = (e) => "10" + String(e).split("").map((c) => SUP[c]).join("");
  const angDist = (s, t) => Math.abs(Math.atan2(Math.sin(s - t), Math.cos(s - t)));

  const NOTES = { sq: "chords only", c3: "a flat triangle", c4: "a flat square", q4: "chords and a face", ent: "not a polynomial" };

  function formulaHTML() {
    const th = "<i>θ</i>";
    if (S.key === "ent") return `<i>f</i>(${th}) = <i>h</i><sub>2</sub>(cos²(${th}/2)), the binary entropy of the outcome of a <i>Z</i> measurement`;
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
    S.tween = null;
    setCost(trigCost(S.a.slice(), S.b.slice()));
    syncControls(false);
  });
  if (matchMedia("(min-width: 721px)").matches) $("coefbox").open = true;

  function syncControls(moveSliders = true) {
    exList.querySelectorAll("button[data-k]").forEach((b) => { if (b.dataset.k !== "mine") b.setAttribute("aria-pressed", String(b.dataset.k === S.key)); });
    $("mine").hidden = S.key !== null;
    rows.forEach((r, n) => {
      const v = S[r.part][r.l], el = $("c" + n);
      if (moveSliders) el.value = v;
      el.setAttribute("aria-valuetext", fmt(v, 2));
    });
    $("formula").innerHTML = formulaHTML();
    const lastLabel = EXAMPLES[S.last] ? EXAMPLES[S.last].label : "";
    $("coef-note").textContent =
      S.key === "ent" ? "The entropy is not a polynomial: these are its terms up to 4θ. Moving a slider replaces it by them."
      : S.key === null ? `Your own cost, edited from ${lastLabel}. Pick an example above to go back.`
      : "";
  }

  function setExample(k) {
    const E = EXAMPLES[k], next = E.make();
    S.key = k; S.last = k;
    const co = next.kind === "trig" ? { a: next.a, b: next.b } : fourier(next, DEG);
    for (let l = 0; l <= DEG; l++) { S.a[l] = co.a[l] || 0; S.b[l] = l ? co.b[l] || 0 : 0; }
    syncControls(true);
    S.hov = null;
    if (S.cost && !reduced.matches) {
      const from = S.cost, t0 = performance.now(), dur = 320;
      S.tween = { to: next };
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
    // the strips' shared scale, locked per cost: room for the lowest plane met by states with
    // |m| <= 0.75, capped at 1.25 ranges of f (f - plane <= max f - min plane then fits plate 4;
    // steeper planes, near the rim, are clipped and say so)
    let pmin = lo;
    for (let q = 0; q < 12; q++) {
      const t = (TAU * q) / 12, P = roofAt(cost, 0.75 * Math.cos(t), 0.75 * Math.sin(t), S.hull).plane;
      pmin = Math.min(pmin, P.a - Math.hypot(P.b1, P.b2));
    }
    S.planeMin = pmin;
    solveAndDraw();
  }

  function solveAndDraw() {
    S.sol = roofAt(S.cost, S.m.x, S.m.y, S.hull);
    S.rival = eigenMix(S.cost, S.m.x, S.m.y);
    readContacts();
    if (S.hov && S.hov.atom != null) S.hov = null;   // the atoms have moved
    request();
  }

  // Every point where the plane touches f. Those the mixture leaves unused are drawn hollow; when
  // they and the atoms surround m (four or more of them, m strictly inside), many mixtures tie.
  function readContacts() {
    const sol = S.sol;
    S.extra = []; S.everywhere = false; S.tie = false;
    if (sol.kind !== "face" && sol.kind !== "chord") return;
    const span = Math.max(S.fRange[1] - S.fRange[0], 1e-6);
    const C = contacts(S.cost, sol.plane, 1e-7 * span);
    if (C.length > 8) { S.everywhere = true; return; }
    S.extra = C.filter((t) => !sol.atoms.some((A) => angDist(A.t, t) < 1e-3));
    if (C.length >= 4) {
      const v = C.map((t) => [Math.cos(t), Math.sin(t)]);
      S.tie = v.every((a, n) => { const b = v[(n + 1) % v.length]; return (b[0] - a[0]) * (S.m.y - a[1]) - (b[1] - a[1]) * (S.m.x - a[0]) > 1e-9; });
    }
  }

  let pending = false;
  function request() { if (!pending) { pending = true; requestAnimationFrame(() => { pending = false; drawAll(); }); } }
  function setHov(h) {
    const same = (!h && !S.hov) || (h && S.hov && h.atom === S.hov.atom && Math.abs(h.t - S.hov.t) < 1e-9);
    if (!same) { S.hov = h; request(); }
  }
  // the nearest atom to angle t, if within tol radians
  const atomNear = (t, tol) => {
    let best = null;
    S.sol.atoms.forEach((A, n) => { const d = angDist(A.t, t); if (d < tol && (!best || d < best.d)) best = { d, n }; });
    return best ? best.n : null;
  };

  // ── the state m: drag the ring in the disc, click (or tap) anywhere in it, or arrow keys ─
  function setM(x, y) {
    const r = Math.hypot(x, y);
    if (r > 1) { x /= r; y /= r; }
    S.m = { x, y };
    solveAndDraw();
  }
  const discGeom = { cx: 0, cy: 0, R: 1 };
  {
    const el = $("v-disc"), hd = $("handle");
    const toM = (e) => { const b = el.getBoundingClientRect(); return [(e.clientX - b.left - discGeom.cx) / discGeom.R, -(e.clientY - b.top - discGeom.cy) / discGeom.R]; };
    let drag = null, tap = null;
    el.addEventListener("pointerdown", (e) => {
      const onHandle = e.target === hd;
      if (e.pointerType === "touch" && !onHandle) { tap = { id: e.pointerId, x: e.clientX, y: e.clientY }; return; }
      const p = toM(e);
      if (!onHandle && Math.hypot(...p) > 1) return;   // outside the disc: not a state; leave m where it is
      el.setPointerCapture(e.pointerId);
      drag = { id: e.pointerId, off: onHandle ? [S.m.x - p[0], S.m.y - p[1]] : [0, 0] };
      if (!onHandle) setM(...p);
      setHov(null);
    });
    el.addEventListener("pointermove", (e) => {
      if (drag && drag.id === e.pointerId) { const p = toM(e); setM(p[0] + drag.off[0], p[1] + drag.off[1]); return; }
      if (e.pointerType !== "mouse") return;
      const [x, y] = toM(e), r = Math.hypot(x, y), t = wrap(Math.atan2(y, x));
      const n = r > 0.7 ? atomNear(t, 16 / (discGeom.R * Math.max(r, 0.7))) : null;
      setHov(n != null ? { t: S.sol.atoms[n].t, atom: n } : r > 0.86 && r < 1.25 ? { t, atom: null } : null);
    });
    const end = (e) => {
      if (tap && tap.id === e.pointerId && e.type === "pointerup" && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 10) { const p = toM(e); if (Math.hypot(...p) <= 1) setM(...p); }
      tap = null;
      if (drag && drag.id === e.pointerId) drag = null;
    };
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
    el.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse" && !drag) setHov(null); });
    el.addEventListener("keydown", (e) => {
      const d = e.shiftKey ? 0.1 : 0.02, k = { ArrowLeft: [-d, 0], ArrowRight: [d, 0], ArrowUp: [0, d], ArrowDown: [0, -d] }[e.key];
      if (k) { e.preventDefault(); setM(S.m.x + k[0], S.m.y + k[1]); }
    });
  }

  // ── plate 1: turn it; double-click or "Reset view" to come back ──────────────────────────
  {
    const el = $("v-roof");
    let last = null;
    el.addEventListener("pointerdown", (e) => { el.setPointerCapture(e.pointerId); last = [e.clientX, e.clientY]; S.tween3 = null; });
    el.addEventListener("pointermove", (e) => {
      if (last && el.hasPointerCapture(e.pointerId)) {
        turn((e.clientX - last[0]) * 0.008, e.pointerType === "touch" ? 0 : (e.clientY - last[1]) * 0.008);
        last = [e.clientX, e.clientY];
        return;
      }
      if (e.pointerType !== "mouse") return;
      const b = el.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top;
      let best = null;
      S.atom3.forEach((p, n) => { const d = Math.hypot(p[0] - x, p[1] - y); if (d < 16 && (!best || d < best.d)) best = { d, n }; });
      setHov(best ? { t: S.sol.atoms[best.n].t, atom: best.n } : null);
    });
    const up = () => (last = null);
    el.addEventListener("pointerup", up);
    el.addEventListener("pointercancel", up);
    el.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") setHov(null); });
    el.addEventListener("dblclick", resetView);
    el.addEventListener("keydown", (e) => {
      const k = { ArrowLeft: [-0.08, 0], ArrowRight: [0.08, 0], ArrowUp: [0, -0.06], ArrowDown: [0, 0.06] }[e.key];
      if (k) { e.preventDefault(); turn(...k); }
      if (e.key === "Home" || e.key === "0") { e.preventDefault(); resetView(); }
    });
    $("reset").addEventListener("click", resetView);
  }
  function turn(da, de) {
    S.az += da;
    S.el = Math.max(-1.35, Math.min(1.05, S.el + de));
    request();
  }
  function resetView() {
    // the shortest way back to the opening angle
    const az1 = AZ0 + TAU * Math.round((S.az - AZ0) / TAU);
    if (reduced.matches) { S.az = az1; S.el = EL0; request(); return; }
    const a0 = S.az, e0 = S.el, t0 = performance.now(), dur = 420, tok = {};
    S.tween3 = tok;
    const step = (now) => {
      if (S.tween3 !== tok) return;
      const u = Math.min(1, (now - t0) / dur), k = 1 - (1 - u) ** 3;
      S.az = a0 + (az1 - a0) * k; S.el = e0 + (EL0 - e0) * k; request();
      if (u < 1) requestAnimationFrame(step); else S.tween3 = null;
    };
    requestAnimationFrame(step);
  }

  // ── plates 3 and 4: point at an angle ────────────────────────────────────────────────────
  const stripGeom = {};
  for (const id of ["v-cost", "v-gap"]) {
    const el = $(id);
    const at = (e) => {
      const g = stripGeom[id], b = el.getBoundingClientRect();
      if (!g) return null;
      const x = e.clientX - b.left;
      if (x < g.ml - 8 || x > g.ml + g.pw + 8) return null;
      const t = wrap((TAU * Math.min(Math.max(x - g.ml, 0), g.pw)) / g.pw);
      const n = atomNear(t, (12 / g.pw) * TAU);
      return n != null ? { t: S.sol.atoms[n].t, atom: n } : { t, atom: null };
    };
    el.addEventListener("pointermove", (e) => { if (e.pointerType === "mouse") setHov(at(e)); });
    el.addEventListener("pointerdown", (e) => setHov(at(e)));
    el.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") setHov(null); });
  }
  {
    const rv = $("r-rival");
    rv.addEventListener("pointerenter", () => { S.showRival = true; request(); });
    rv.addEventListener("pointerleave", () => { S.showRival = false; request(); });
  }

  // ── shared reading of the solution ───────────────────────────────────────────────────────
  const corners = () => {
    const sol = S.sol, { faces, th, N } = S.hull;
    if (sol.kind === "face" && sol.face != null && faces[sol.face]) return faces[sol.face].v.map((j) => th[j]);
    // two atoms at opposite corners of a flat face with four or more corners (m on its diagonal,
    // e.g. the centre for cos 4θ): m is inside that face, and the face is the piece to show
    if (sol.atoms.length === 2) {
      const tol = (1.5 * TAU) / N;
      for (const Fc of faces) {
        if (Fc.v.length < 4) continue;
        const ix = sol.atoms.map((A) => Fc.v.findIndex((j) => angDist(th[j], A.t) < tol));
        const d = Math.abs(ix[0] - ix[1]);
        if (ix[0] >= 0 && ix[1] >= 0 && d !== 1 && d !== Fc.v.length - 1) return Fc.v.map((j) => th[j]);
      }
    }
    return null;
  };
  const dotR = (w, rmax) => Math.max(2.4, rmax * Math.sqrt(w));
  const hovAtom = () => (S.hov && S.hov.atom != null ? S.hov.atom : -1);

  // ── 1. the roof, from below (canvas) ─────────────────────────────────────────────────────
  function drawRoof() {
    const box = $("v-roof"), cv = box.querySelector("canvas");
    const W = box.clientWidth, H = box.clientHeight, dpr = Math.min(2, window.devicePixelRatio || 1);
    if (!W || !H) return;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    const g = cv.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, W, H);
    const serif = getComputedStyle(document.body).fontFamily;
    const sans = getComputedStyle(document.querySelector("figure h2")).fontFamily;

    const { X, Y, H: F, tris, edges, N } = S.hull;
    const [flo, fhi] = S.fRange, span = Math.max(fhi - flo, 1e-9), HZ = 0.95;
    const Z = (f) => ((f - flo) / span - 0.5) * HZ;
    const zTop = 0.5 * HZ + 0.14, zFloor = -0.5 * HZ - 0.3;
    const ca = Math.cos(S.az), sa = Math.sin(S.az), cb = Math.cos(S.el), sb = Math.sin(S.el);
    const s = Math.min(W * 0.42, H / 2.25), cx = W / 2 + 10, cy = H * 0.5;
    const P = (x, y, z) => { const x1 = x * ca - y * sa, y1 = x * sa + y * ca; return [cx + s * x1, cy - s * (z * cb + y1 * sb), y1 * cb - z * sb]; };
    // directions in the world: toward the viewer, and the light (from the viewer's upper left)
    const toW = (r, t, u) => [r * ca + t * sa, -r * sa + t * ca, u];
    const tv = toW(0, -cb, sb), up = toW(0, sb, cb), rt = toW(1, 0, 0);
    let L = [0, 1, 2].map((i) => -0.5 * rt[i] + 0.55 * up[i] + 1.0 * tv[i]);
    const nl = Math.hypot(...L); L = L.map((v) => v / nl);

    const pts = Array.from({ length: N }, (_, j) => P(X[j], Y[j], Z(F[j])));
    const prims = [];
    // roof triangles, each carrying the chords and face edges that lie on it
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
      prims.push({ d, kind: "tri", v: [pts[i], pts[k], pts[j]], shade, lines });
    }
    const edgeFlat = new Map(edges.map((e) => [e.i * N + e.j, e.flat]));
    // the cylinder: four seams, at θ = 0, 0.5π, π, 1.5π, from the curve up to the ring
    const seams = [0, 1, 2, 3].map((q) => (q * N) / 4);
    for (const j of seams) {
      const a = pts[j], b = P(X[j], Y[j], zTop);
      prims.push({ d: (a[2] + b[2]) / 2 + 0.02, kind: "seam", a, b });
    }
    for (let j = 0; j < N; j++) {
      const a = pts[j], b = pts[(j + 1) % N];
      prims.push({ d: (a[2] + b[2]) / 2 - 0.015, kind: "curve", a, b });
    }
    prims.sort((p, q) => q.d - p.d);

    // ghost of the whole curve, seen faintly through the roof where it is hidden
    g.lineWidth = 1; g.strokeStyle = alpha(C["ink-3"], 0.5); g.setLineDash([2, 3]);
    g.beginPath(); pts.forEach((p, j) => (j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.closePath(); g.stroke();
    g.setLineDash([]);
    // the ring on which the cylinder ends
    g.lineWidth = 0.6; g.strokeStyle = alpha(C["ink-3"], 0.55);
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
          g.strokeStyle = alpha(C.accent, faceEdge ? 0.95 : 0.5); g.lineWidth = faceEdge ? 1.1 : 0.7;
          g.beginPath(); g.moveTo(pts[i][0], pts[i][1]); g.lineTo(pts[j][0], pts[j][1]); g.stroke();
        }
      } else if (p.kind === "seam") {
        g.strokeStyle = alpha(C["ink-3"], 0.8); g.lineWidth = 0.7;
        g.beginPath(); g.moveTo(p.a[0], p.a[1]); g.lineTo(p.b[0], p.b[1]); g.stroke();
      } else {
        g.strokeStyle = C.ink; g.lineWidth = 1.7;
        g.beginPath(); g.moveTo(p.a[0], p.a[1]); g.lineTo(p.b[0], p.b[1]); g.stroke();
      }
    }

    // the floor: the disc of states; the state, its plumb line, its point on the roof
    g.strokeStyle = alpha(C["ink-3"], 0.8); g.lineWidth = 0.7; g.setLineDash([1.5, 3]);
    g.beginPath(); for (let j = 0; j <= 120; j++) { const t = (TAU * j) / 120, p = P(Math.cos(t), Math.sin(t), zFloor); j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]); } g.stroke();
    g.setLineDash([]);
    const sol = S.sol, mz = Z(sol.value), ha = hovAtom();
    const m0 = P(S.m.x, S.m.y, zFloor), m1 = P(S.m.x, S.m.y, mz);
    const atomsP = sol.atoms.map((A) => ({ p: P(Math.cos(A.t), Math.sin(A.t), Z(S.cost.f(A.t))), w: A.w, t: A.t }));
    S.atom3 = atomsP.map((A) => A.p);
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
    atomsP.forEach((A, n) => {
      const r = dotR(A.w, 6.5);
      g.fillStyle = n === ha ? C.accent : C.ink; g.strokeStyle = C.paper; g.lineWidth = 1.5;
      g.beginPath(); g.arc(A.p[0], A.p[1], r, 0, TAU); g.stroke(); g.fill();
      if (n === ha) { g.strokeStyle = C.accent; g.lineWidth = 1; g.beginPath(); g.arc(A.p[0], A.p[1], r + 4, 0, TAU); g.stroke(); }
    });
    // where the plane also touches f, unused by this mixture: hollow
    for (const t of S.extra) {
      const p = P(Math.cos(t), Math.sin(t), Z(S.cost.f(t)));
      g.fillStyle = C.paper; g.strokeStyle = C.ink; g.lineWidth = 1.5;
      g.beginPath(); g.arc(p[0], p[1], 4, 0, TAU); g.fill(); g.stroke();
    }
    if (S.hov && S.hov.atom == null) {
      const t = S.hov.t, p = P(Math.cos(t), Math.sin(t), Z(S.cost.f(t)));
      g.strokeStyle = C.ink; g.lineWidth = 1.2; g.beginPath(); g.arc(p[0], p[1], 4.5, 0, TAU); g.stroke();
    }
    g.fillStyle = C["ink-2"]; g.beginPath(); g.arc(m0[0], m0[1], 2.4, 0, TAU); g.fill();
    g.fillStyle = C.accent; g.strokeStyle = C.paper; g.lineWidth = 2;
    g.beginPath(); g.arc(m1[0], m1[1], 4.2, 0, TAU); g.stroke(); g.fill();

    // labels on the things they name
    const halo = (txt, x, y, col, align = "left") => { g.textAlign = align; g.lineWidth = 4; g.strokeStyle = C.paper; g.strokeText(txt, x, y); g.fillStyle = col; g.fillText(txt, x, y); };
    g.textBaseline = "middle";
    g.font = `italic 15px ${serif}`;
    halo("m", m0[0] + 7, m0[1] + 2, C["ink-2"]);
    // the seams' angles, at the ring
    g.font = `italic 12.5px ${serif}`;
    seams.forEach((j, q) => { const p = P(X[j], Y[j], zTop); halo(q === 0 ? "θ = 0" : ["", "0.5π", "π", "1.5π"][q], p[0], p[1] - 9, C["ink-2"], "center"); });
    // the curve: mid-arc, at the right, clear of the atoms and of m
    const clear = (p, r) => atomsP.every((A) => Math.hypot(A.p[0] - p[0], A.p[1] - p[1]) > r) && Math.hypot(m1[0] - p[0], m1[1] - p[1]) > r && Math.hypot(m0[0] - p[0], m0[1] - p[1]) > r + 20;
    let jl = -1;
    pts.forEach((p, j) => { if (p[0] < W - 60 && clear(p, 36) && (jl < 0 || p[0] > pts[jl][0])) jl = j; });
    if (jl >= 0) { g.font = `italic 15px ${serif}`; halo("f(θ)", pts[jl][0] + 9, pts[jl][1] + 2, C.ink); }
    // the floor
    g.font = `500 11.5px ${sans}`;
    let jf = 0, fl = [];
    for (let j = 0; j < 72; j++) { const t = (TAU * j) / 72, p = P(Math.cos(t), Math.sin(t), zFloor); fl.push(p); if (p[1] > fl[jf][1]) jf = j; }
    halo("disc of states", fl[jf][0], Math.min(fl[jf][1] + 11, H - 8), C["ink-3"], "center");
    // the roof: a visible point of the surface far from the state
    g.font = `600 13px ${sans}`;
    let best = null;
    for (let q = 0; q < 12; q++) {
      const t = (TAU * q) / 12, x = 0.42 * Math.cos(t), y = 0.42 * Math.sin(t);
      const R = roofAt(S.cost, x, y, S.hull), p = P(x, y, Z(R.value));
      const dist = Math.hypot(p[0] - m1[0], p[1] - m1[1]) - Math.abs(p[2]) * 40;
      if (!best || dist > best.dist) best = { p, dist };
    }
    if (best) halo("roof", best.p[0], best.p[1], C.accent, "center");

    // the scale of f: a vertical rule beside the cylinder, where it is furthest left on screen
    let tl = 0, xl = Infinity;
    for (let q = 0; q < 72; q++) { const t = (TAU * q) / 72, p = P(1.2 * Math.cos(t), 1.2 * Math.sin(t), 0); if (p[0] < xl) { xl = p[0]; tl = t; } }
    const at = (f) => P(1.2 * Math.cos(tl), 1.2 * Math.sin(tl), Z(f));
    const r0 = at(flo), r1 = at(fhi), sx = Math.max(r0[0], 30);
    g.strokeStyle = C["ink-2"]; g.lineWidth = 0.8;
    g.beginPath(); g.moveTo(sx, r0[1]); g.lineTo(sx, r1[1]); g.stroke();
    const ticks = [[flo, 2], [fhi, 2]];
    if (flo < -0.05 * span && fhi > 0.05 * span && Math.min(-flo, fhi) > 0.18 * span) ticks.push([0, 0]);
    g.font = `500 11.5px ${sans}`;
    for (const [v, dgt] of ticks) {
      const y = at(v)[1];
      g.beginPath(); g.moveTo(sx - 4, y); g.lineTo(sx, y); g.stroke();
      halo(fmt(v, dgt), sx - 7, y, C["ink-2"], "right");
    }
    g.font = `italic 14px ${serif}`;
    halo("f", sx, r1[1] - 12, C["ink-2"], "center");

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

  // ── 2. the disc, cut into pieces, with the cheapest mixture on its rim (svg) ─────────────
  const pt = (p) => `${p[0].toFixed(2)},${p[1].toFixed(2)}`;
  function drawDisc() {
    const box = $("v-disc"), W = box.clientWidth, H = box.clientHeight;
    const pad = W < 380 ? 44 : 54;
    const R = Math.max(40, Math.min(W / 2 - pad, H / 2 - pad + 8)), cx = W / 2, cy = H / 2 + 2;
    Object.assign(discGeom, { cx, cy, R });
    const xy = (t, r = 1) => [cx + R * r * Math.cos(t), cy - R * r * Math.sin(t)];
    const { th, edges, faces } = S.hull, sol = S.sol, ha = hovAtom();
    let s = "";
    // the pieces: other flat faces in paper-2, chord families as hairlines
    for (const Fc of faces) s += `<polygon points="${Fc.v.map((j) => pt(xy(th[j]))).join(" ")}" fill="var(--paper-2)" stroke="var(--ink)" stroke-width="0.9" stroke-linejoin="round"/>`;
    let d = "";
    for (const e of edges) if (!e.flat && (e.j - e.i) % KCH === 0) d += `M${pt(xy(th[e.i]))}L${pt(xy(th[e.j]))}`;
    s += `<path d="${d}" fill="none" stroke="var(--ink-3)" stroke-width="0.7" opacity="0.75"/>`;
    // the piece under m
    const cs = corners();
    if (cs) s += `<polygon points="${cs.map((t) => pt(xy(t))).join(" ")}" fill="var(--accent-tint)" stroke="var(--accent)" stroke-width="2" stroke-linejoin="round"/>`;
    else if (sol.atoms.length === 2) s += `<line x1="${xy(sol.atoms[0].t)[0]}" y1="${xy(sol.atoms[0].t)[1]}" x2="${xy(sol.atoms[1].t)[0]}" y2="${xy(sol.atoms[1].t)[1]}" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/>`;
    else if (sol.atoms.length === 3) s += `<polygon points="${sol.atoms.map((A) => pt(xy(A.t))).join(" ")}" fill="var(--accent-tint)" stroke="var(--accent)" stroke-width="2" stroke-linejoin="round"/>`;
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="var(--ink)" stroke-width="1.3"/>`;
    // the rival, while its line in the readout is pointed at: the diameter through m
    if (S.showRival && sol.kind !== "point") {
      const [A, B] = S.rival.atoms.map((Q) => xy(Q.t));
      s += `<line x1="${A[0]}" y1="${A[1]}" x2="${B[0]}" y2="${B[1]}" stroke="var(--ink-2)" stroke-width="1" stroke-dasharray="3 3"/>`;
      for (const Q of S.rival.atoms) { const p = xy(Q.t); s += `<circle cx="${p[0]}" cy="${p[1]}" r="${dotR(Q.w, Math.max(9, R * 0.085))}" fill="none" stroke="var(--ink-2)" stroke-width="1.2"/>`; }
    }
    // quarter ticks with their angles, unless an atom's label is there
    for (let q = 0; q < 4; q++) {
      const t = (q * Math.PI) / 2, a = xy(t, 1), b = xy(t, 1 + 6 / R);
      s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--ink)" stroke-width="1"/>`;
      if (sol.atoms.some((A) => angDist(A.t, t) < 0.42) || S.extra.some((u) => angDist(u, t) < 0.42)) continue;
      const lp = xy(t, 1 + 16 / R), anchor = q === 0 ? "start" : q === 2 ? "end" : "middle", dy = q === 1 ? -2 : q === 3 ? 10 : 4;
      s += `<text class="serif" x="${lp[0] + (q === 0 ? -4 : q === 2 ? 4 : 0)}" y="${lp[1] + dy}" text-anchor="${anchor}" font-size="12.5" font-style="italic">${q === 0 ? "θ = 0" : ["", "0.5π", "π", "1.5π"][q]}</text>`;
    }
    // the axes, as a small key in the corner: z to the right, x up
    {
      const kx = 6, ky = H - 10;
      s += `<path d="M${kx},${ky}h26M${kx + 22},${ky - 3}l4,3l-4,3M${kx},${ky}v-26M${kx - 3},${ky - 22}l3,-4l3,4" fill="none" stroke="var(--ink-2)" stroke-width="0.9" stroke-linejoin="round"/>`;
      s += `<text class="serif" x="${kx + 31}" y="${ky + 4}" font-size="13" font-style="italic">z</text>`;
      s += `<text class="serif" x="${kx}" y="${ky - 33}" text-anchor="middle" font-size="13" font-style="italic">x</text>`;
    }
    // the hovered angle, if it is not an atom
    if (S.hov && S.hov.atom == null) {
      const a = xy(S.hov.t, 1), b = xy(S.hov.t, 1 + 10 / R), lp = xy(S.hov.t, 1 + 22 / R);
      s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--ink)" stroke-width="1.4"/>`;
      s += `<text x="${lp[0]}" y="${lp[1] + 4}" text-anchor="middle" font-size="11.5">${piFmt(S.hov.t)}</text>`;
    }
    // the mixture: spokes from m, dots on the rim, each labelled with its probability and angle
    const mp = [cx + R * S.m.x, cy - R * S.m.y], rmax = Math.max(9, R * 0.085);
    if (sol.atoms.length > 2) for (const A of sol.atoms) { const p = xy(A.t); s += `<line x1="${mp[0]}" y1="${mp[1]}" x2="${p[0]}" y2="${p[1]}" stroke="var(--ink-2)" stroke-width="0.9"/>`; }
    const byAngle = sol.atoms.map((A, n) => ({ ...A, n })).sort((p, q) => p.t - q.t);
    byAngle.forEach((A, n) => {
      const prev = byAngle[(n + byAngle.length - 1) % byAngle.length];
      const close = prev !== A && angDist(A.t, prev.t) < 0.5;
      A.out = close && A.w <= prev.w ? 30 : 0;
    });
    for (const A of byAngle) {
      const p = xy(A.t), r = dotR(A.w, rmax), on = A.n === ha;
      s += `<circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="${on ? "var(--accent)" : "var(--ink)"}" stroke="var(--paper)" stroke-width="1.5"/>`;
      if (on) s += `<circle cx="${p[0]}" cy="${p[1]}" r="${r + 4}" fill="none" stroke="var(--accent)" stroke-width="1"/>`;
      const c = Math.cos(A.t), sn = Math.sin(A.t), off = rmax + 9 + A.out, lp = xy(A.t, 1 + off / R);
      const anchor = c > 0.35 ? "start" : c < -0.35 ? "end" : "middle";
      const dy = sn > 0.35 ? -10 : sn < -0.35 ? 10 : -2;
      s += `<text class="serif num" x="${lp[0]}" y="${lp[1] + dy}" text-anchor="${anchor}" font-size="14" fill="var(--ink)">${sol.kind === "point" ? "pure" : A.w.toFixed(2)}</text>`;
      s += `<text x="${lp[0]}" y="${lp[1] + dy + 14}" text-anchor="${anchor}" font-size="11.5"${on ? ' fill="var(--ink)"' : ""}>${piFmt(A.t)}</text>`;
    }
    // the plane's other contacts: corners the mixture leaves unused, hollow, with their angle
    for (const t of S.extra) {
      const p = xy(t), c = Math.cos(t), sn = Math.sin(t), lp = xy(t, 1 + 14 / R);
      s += `<circle cx="${p[0]}" cy="${p[1]}" r="4.5" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.5"/>`;
      s += `<text x="${lp[0]}" y="${lp[1] + (sn > 0.35 ? -4 : sn < -0.35 ? 12 : 4)}" text-anchor="${c > 0.35 ? "start" : c < -0.35 ? "end" : "middle"}" font-size="11.5">${piFmt(t)}</text>`;
    }
    // m, with its ring: the handle to drag
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="12" fill="none" stroke="var(--ink-2)" stroke-width="1"/>`;
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="4.2" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.6"/>`;
    const lx = S.m.x > 0.55 ? mp[0] - 16 : mp[0] + 16, la = S.m.x > 0.55 ? "end" : "start";
    s += `<text class="serif" x="${lx}" y="${mp[1] - 10}" text-anchor="${la}" font-size="15" font-style="italic" fill="var(--ink)">m</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
    const hd = $("handle");
    hd.style.left = `${mp[0]}px`; hd.style.top = `${mp[1]}px`;
  }

  // ── 3 and 4. the cost around the circle, and the cost minus the plane (svg) ─────────────
  const niceStep = (v) => { const p = 10 ** Math.floor(Math.log10(v)); for (const k of [1, 2, 2.5, 5, 10]) if (k * p >= v * 0.999) return k * p; return 10 * p; };
  const M = 480;
  function stripFrame(id) {
    const box = $(id), W = box.clientWidth, H = box.clientHeight;
    const ml = 44, mr = 14, mt = id === "v-gap" ? 22 : 14, mb = id === "v-gap" ? 40 : 28, pw = W - ml - mr, ph = H - mt - mb;
    stripGeom[id] = { ml, pw };
    return { box, W, H, ml, mr, mt, mb, pw, ph, X: (t) => ml + (pw * t) / TAU };
  }
  const axisTicks = [[0, "0"], [Math.PI / 2, "0.5π"], [Math.PI, "π"], [1.5 * Math.PI, "1.5π"], [TAU, "2π"]];
  function hoverLine(fr, y0, y1, label) {
    if (!S.hov || S.hov.atom != null) return "";
    const x = fr.X(S.hov.t);
    let s = `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y1}" stroke="var(--ink-2)" stroke-width="0.8"/>`;
    if (label) s += `<text x="${Math.min(Math.max(x, fr.ml + 30), fr.ml + fr.pw - 30)}" y="${y0 - 2}" text-anchor="middle" font-size="11.5">${label}</text>`;
    return s;
  }
  function atomLine(fr, y0, y1) {
    const ha = hovAtom();
    if (ha < 0) return "";
    const x = fr.X(S.sol.atoms[ha].t);
    return `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y1}" stroke="var(--accent)" stroke-width="0.8" stroke-dasharray="2 3"/>`;
  }

  let scaleK = 1;   // pixels per unit of f, shared by plates 3 and 4
  function drawCost() {
    const fr = stripFrame("v-cost"), { box, W, H, ml, mt, pw, ph, X } = fr;
    const [flo, fhi] = S.fRange, D = Math.max(fhi - flo, 1e-6);
    const lo = flo - Math.min(Math.max((flo - S.planeMin) / D, 0.3), 1.25) * D, hi = fhi + 0.12 * D;   // room for the plane below f, at most 1.25 ranges of f
    scaleK = ph / (hi - lo);
    const Y = (v) => mt + ph * (1 - (v - lo) / (hi - lo));
    const sol = S.sol, Pl = sol.plane, cost = S.cost, pure = sol.kind === "point";
    const fs = [], ys = [];
    for (let j = 0; j <= M; j++) { const t = (TAU * j) / M; fs.push([X(t), Y(cost.f(t))]); ys.push([X(t), Y(Pl.a + Pl.b1 * Math.cos(t) + Pl.b2 * Math.sin(t))]); }
    const path = (a) => a.map((p, j) => (j ? "L" : "M") + p[0].toFixed(2) + "," + p[1].toFixed(2)).join("");
    const cid = "clip-cost";
    let s = `<defs><clipPath id="${cid}"><rect x="${ml}" y="${mt - 2}" width="${pw}" height="${ph + 4}"/></clipPath></defs>`;
    // value ticks
    const vt = [[flo, 2], [fhi, 2]];
    if (flo < 0 && fhi > 0 && Math.min(-flo, fhi) > 0.2 * D) vt.push([0, 0]);
    for (const [v, dg] of vt) {
      s += `<line x1="${ml - 4}" y1="${Y(v)}" x2="${ml + pw}" y2="${Y(v)}" stroke="var(--rule-2)" stroke-width="0.8"/>`;
      s += `<text class="serif num" x="${ml - 8}" y="${Y(v) + 4}" text-anchor="end" font-size="12.5">${fmt(v, dg)}</text>`;
    }
    s += atomLine(fr, mt, H - 26);
    if (!pure) {
      // the gap between the cost and the plane, which plate 4 draws
      s += `<path d="${path(fs)}${path(ys.slice().reverse()).replace(/^M/, "L")}Z" fill="var(--ink)" opacity="0.07" clip-path="url(#${cid})"/>`;
      s += `<path d="${path(ys)}" fill="none" stroke="var(--accent)" stroke-width="1.4" clip-path="url(#${cid})"/>`;
    }
    s += `<path d="${path(fs)}" fill="none" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round"/>`;
    // the angle axis
    const yb = mt + ph;
    s += `<line x1="${ml}" y1="${yb + 6}" x2="${ml + pw}" y2="${yb + 6}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
    for (const [t, lab] of axisTicks) {
      s += `<line x1="${X(t)}" y1="${yb + 6}" x2="${X(t)}" y2="${yb + 10}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
      s += `<text class="serif" x="${X(t)}" y="${yb + 22}" text-anchor="middle" font-size="12.5" font-style="italic">${lab}</text>`;
    }
    // labels on the curves: f at its highest point; the plane where the gap is widest
    let jf = 0; fs.forEach((p, j) => { if (p[1] < fs[jf][1]) jf = j; });
    const fx = Math.min(Math.max(fs[jf][0], ml + 16), ml + pw - 16);
    s += `<text class="serif" x="${fx}" y="${Math.max(fs[jf][1] - 6, 11)}" text-anchor="middle" font-size="15" font-style="italic" fill="var(--ink)">f</text>`;
    if (!pure) {
      let jg = -1;
      ys.forEach((p, j) => { if (p[1] < mt + ph - 4 && p[1] > mt + 14 && p[0] > ml + 60 && p[0] < ml + pw - 60 && (jg < 0 || p[1] - fs[j][1] > ys[jg][1] - fs[jg][1])) jg = j; });
      if (jg >= 0) {
        s += `<text x="${ys[jg][0]}" y="${ys[jg][1] - 7}" text-anchor="middle" font-size="12" fill="var(--ink-2)">the plane at m</text>`;
      }
    }
    // the mixture's states, on the curve; the plane's other contacts hollow
    for (const t of S.extra) s += `<circle cx="${X(t)}" cy="${Y(cost.f(t))}" r="4" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.5"/>`;
    const ha = hovAtom();
    sol.atoms.forEach((A, n) => {
      const p = [X(A.t), Y(cost.f(A.t))], on = n === ha;
      s += `<circle cx="${p[0]}" cy="${p[1]}" r="${dotR(A.w, 6.5)}" fill="${on ? "var(--accent)" : "var(--ink)"}" stroke="var(--paper)" stroke-width="1.5"/>`;
    });
    if (S.hov && S.hov.atom == null) {
      const t = S.hov.t;
      s += hoverLine(fr, mt + 8, yb + 6, "");
      s += `<circle cx="${X(t)}" cy="${Y(cost.f(t))}" r="3.5" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.3"/>`;
      s += `<text class="serif num" x="${X(t) + (X(t) > ml + pw - 120 ? -8 : 8)}" y="${Y(cost.f(t)) - 8}" text-anchor="${X(t) > ml + pw - 120 ? "end" : "start"}" font-size="12.5">${piFmt(t)}: <tspan font-style="italic">f</tspan> = ${fmt(cost.f(t), 3)}</text>`;
    }
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }

  function drawGap() {
    const fr = stripFrame("v-gap"), { box, W, H, ml, mt, pw, ph, X } = fr;
    const sol = S.sol, Pl = sol.plane, cost = S.cost;
    const top = ph / scaleK;                 // the same pixels per unit as plate 3
    const Y = (v) => mt + ph * (1 - v / top);
    const yb = Y(0);
    let s = "";
    const ha = hovAtom();
    if (sol.kind === "point") {
      s += `<line x1="${ml}" y1="${yb}" x2="${ml + pw}" y2="${yb}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
      s += `<text class="serif" x="${ml + pw / 2}" y="${mt + ph / 2}" text-anchor="middle" font-size="14.5" font-style="italic" fill="var(--ink-2)">On the circle no proof is needed: m is itself a pure state.</text>`;
    } else {
      const gs = [];
      let gmax = 0;
      for (let j = 0; j <= M; j++) { const t = (TAU * j) / M, v = cost.f(t) - Pl.a - Pl.b1 * Math.cos(t) - Pl.b2 * Math.sin(t); gs.push([t, v]); gmax = Math.max(gmax, v); }
      const cid = "clip-gap";
      s += `<defs><clipPath id="${cid}"><rect x="${ml}" y="${mt}" width="${pw}" height="${ph + 2}"/></clipPath></defs>`;
      const step = niceStep(top / 2.2);
      for (let v = step; v < top * 0.98; v += step) {
        s += `<line x1="${ml - 4}" y1="${Y(v)}" x2="${ml + pw}" y2="${Y(v)}" stroke="var(--rule-2)" stroke-width="0.8"/>`;
        s += `<text class="serif num" x="${ml - 8}" y="${Y(v) + 4}" text-anchor="end" font-size="12.5">${fmt(v, step < 0.1 ? 2 : step < 1 ? 1 : 0)}</text>`;
      }
      s += `<text class="serif num" x="${ml - 8}" y="${yb + 4}" text-anchor="end" font-size="12.5">0</text>`;
      s += atomLine(fr, mt, yb);
      let d = "";
      gs.forEach(([t, v], j) => { d += (j ? "L" : "M") + X(t).toFixed(2) + "," + Y(Math.max(v, -top * 0.02)).toFixed(2); });
      s += `<path d="${d}L${X(TAU)},${yb}L${X(0)},${yb}Z" fill="var(--ink)" opacity="0.07" clip-path="url(#${cid})"/>`;
      s += `<line x1="${ml}" y1="${yb}" x2="${ml + pw}" y2="${yb}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
      s += `<path d="${d}" fill="none" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round" clip-path="url(#${cid})"/>`;
      if (gmax > top) s += `<text x="${ml + pw}" y="${mt - 8}" text-anchor="end" font-size="11.5">↑ rises above this scale</text>`;
      // the label rides just above the lowest hump that leaves it room
      const half = 62 / pw * M, best = { y: -Infinity, x: 0 };
      for (let j = Math.ceil(half); j <= M - half; j += 4) {
        let h = 0;
        for (let q = Math.floor(j - half); q <= j + half; q++) h = Math.max(h, gs[q][1]);
        const y = Y(Math.min(h, top)) - 8;
        if (y > mt + 12 && y > best.y) { best.y = y; best.x = X(gs[j][0]); }
      }
      if (best.y > -Infinity) s += `<text class="serif" x="${best.x}" y="${best.y}" text-anchor="middle" font-size="14" font-style="italic" fill="var(--ink)">f − plane ≥ 0</text>`;
    }
    // the angle axis: the atoms' angles, then the quarter marks where there is room
    const aX = sol.atoms.map((A) => X(A.t)).concat(S.extra.map(X));
    for (const [t, lab] of axisTicks) {
      s += `<line x1="${X(t)}" y1="${yb}" x2="${X(t)}" y2="${yb + 4}" stroke="var(--ink-3)" stroke-width="0.8"/>`;
      if (sol.kind !== "point" && aX.some((x) => Math.abs(x - X(t)) < 34)) continue;   // a point has no angle label of its own
      s += `<text class="serif" x="${X(t)}" y="${yb + 30}" text-anchor="middle" font-size="12.5" font-style="italic">${lab}</text>`;
    }
    sol.atoms.forEach((A, n) => {
      const x = X(A.t), on = n === ha;
      s += `<circle cx="${x}" cy="${yb}" r="${dotR(A.w, 6.5)}" fill="${on ? "var(--accent)" : "var(--ink)"}" stroke="var(--paper)" stroke-width="1.5"/>`;
      if (sol.kind !== "point") s += `<text x="${x}" y="${yb + 30}" text-anchor="middle" font-size="11.5"${on ? ' fill="var(--ink)"' : ""}>${piFmt(A.t)}</text>`;
    });
    for (const t of S.extra) {
      s += `<circle cx="${X(t)}" cy="${yb}" r="4" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.5"/>`;
      s += `<text x="${X(t)}" y="${yb + 30}" text-anchor="middle" font-size="11.5">${piFmt(t)}</text>`;
    }
    s += hoverLine(fr, mt, yb, "");
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }

  // ── the readout ──────────────────────────────────────────────────────────────────────────
  function drawReadout() {
    const sol = S.sol, { x, y } = S.m, r = Math.hypot(x, y);
    // "pure" only where the answer is the pure state itself (not merely near the rim)
    $("r-m").innerHTML = sol.kind === "point"
      ? `<i>m</i> = e<sup><i>i</i>·${piFmt(Math.atan2(y, x))}</sup>, pure`
      : r >= 0.9995 ? `<i>m</i> = ${r.toFixed(4)} e<sup><i>i</i>·${piFmt(Math.atan2(y, x))}</sup>`   // near the rim, not on it
      : `<i>m</i> = ${fmt(x, 3)} ${y < 0 ? MINUS : "+"} ${Math.abs(y).toFixed(3)}<i>i</i>`;
    $("r-val").textContent = fmt(sol.value, 4);
    const n = sol.atoms.length, cs = corners();
    let mixTxt;
    if (sol.kind === "point") mixTxt = "none needed: <i>m</i> is pure";
    else if (cs && cs.length > 3) mixTxt = `a flat face with ${cs.length} corners${S.tie ? "; many mixtures tie" : ""}`;
    else if (n === 3) mixTxt = "three pure states, on a flat triangle";
    else if (n === 2) mixTxt = "two pure states, on a chord";
    else mixTxt = `${n} pure states`;
    $("r-mix").innerHTML = mixTxt;
    drawCaptions();
    // the rival: one sentence, its cost and how far above the roof that is
    const rv = S.rival.value, more = rv - sol.value;
    const who = r < 1e-9 ? "Mixing |0⟩ and |1⟩ equally" : "Mixing the two eigenstates of <i>m</i>";
    $("r-rival").innerHTML = sol.kind === "point" ? "" :
      `${who} instead costs ${fmt(rv, 4)}, ${more > 5e-5 ? `which is ${fmt(more, 4)} more than the roof` : "the same as the roof"}.`;
    const e = sol.err;
    $("cert").innerHTML = sol.kind === "point" ? "on the circle the roof is <i>f</i> itself"
      : `at this <i>m</i> they agree to within ${e < 1e-15 ? pow10(-15) : pow10(Math.ceil(Math.log10(e)))}${sol.kind === "sampled" ? " (sampled hull only)" : ""}`;
  }

  // the captions of plates 2-4 say what the dots are, and when the plane touches more than the mixture uses
  const CAP = {
    disc: "Its ends are the pure states to mix (dot area: probability).",
    cost: "It touches <i>f</i> exactly at the mixture’s states; the shaded gap is what plate 4 draws.",
    gap: "The cost minus that plane: never below zero, zero at the mixture’s states.",
  };
  function drawCaptions() {
    const k = S.extra.length, n = S.sol.atoms.length + k;
    let disc = CAP.disc, cost = CAP.cost, gap = CAP.gap;
    if (S.everywhere) {
      cost = "Here it touches <i>f</i> all the way round, so every mixture with average point <i>m</i> costs the same; the shaded gap is what plate 4 draws.";
      gap = "The cost minus that plane: zero all the way round.";
    } else if (k) {
      disc = "The filled dots are the pure states this mixture uses (dot area: probability); the hollow ones are corners it leaves unused.";
      cost = `It touches <i>f</i> at ${["", "one", "two", "three", "four", "five", "six", "seven", "eight"][n]} points, all the dots; the mixture shown uses the filled ones` +
        (S.tie ? ". Any mixture of the dotted states with average point <i>m</i> costs the same: many mixtures tie." : ".") +
        " The shaded gap is what plate 4 draws.";
      gap = "The cost minus that plane: never below zero, and zero at every dot, filled or hollow.";
    }
    $("cap-disc").innerHTML = disc; $("cap-cost").innerHTML = cost; $("cap-gap").innerHTML = gap;
  }

  function drawAll() {
    if (!S.sol) return;
    drawRoof(); drawDisc(); drawCost(); drawGap(); drawReadout();
  }

  // ── theme ────────────────────────────────────────────────────────────────────────────────
  const themeBtn = $("theme");
  const isDark = () => { const t = document.documentElement.dataset.theme; return t ? t === "dark" : darkMQ.matches; };
  const syncTheme = () => { themeBtn.textContent = isDark() ? "Light" : "Dark"; readColours(); request(); };
  themeBtn.addEventListener("click", () => { document.documentElement.dataset.theme = isDark() ? "light" : "dark"; syncTheme(); });
  darkMQ.addEventListener("change", syncTheme);
  new MutationObserver(syncTheme).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  const sizer = new ResizeObserver(() => request());
  for (const id of ["v-roof", "v-disc", "v-cost", "v-gap"]) sizer.observe($(id));

  // ── start: cos²θ, a state on a plain chord ──────────────────────────────────────────────
  readColours();
  syncTheme();
  setExample("sq");
  if (document.fonts) document.fonts.ready.then(request);
  // for the page's own screenshots and tests: put m somewhere, point at an atom
  window.roofPage = { setM, setExample, point: (n) => { S.hov = n == null ? null : { t: S.sol.atoms[n].t, atom: n }; request(); }, rival: (v) => { S.showRival = v; request(); } };
}
