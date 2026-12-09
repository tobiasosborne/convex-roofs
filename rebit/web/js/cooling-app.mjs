// cooling-app.mjs: the drawing and the interaction of "Cooling". All mathematics is in cooling.mjs
// (the spread at a temperature, the cold limit, the von Mises law) and roof.mjs (the roof and its
// plane, as on the first page); this file only asks them questions and draws the answers.
import { EXAMPLES, trigCost, buildHull, wrap, TAU } from "./roof.mjs";
import { costGrid, fitGibbs, densityAt, coldLimit, hullsOf, nearest, arcMasses, leadingGap, vonMises, WELLS, peakWidth } from "./cooling.mjs";

{
  const $ = (id) => document.getElementById(id);
  const darkMQ = matchMedia("(prefers-color-scheme: dark)");
  const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
  const LT_HOT = 1, LT_COLD = -4, RMAX = 0.95;
  const SWEEP = Array.from({ length: 41 }, (_, i) => LT_HOT - ((LT_HOT - LT_COLD) * i) / 40);

  const COSTS = {
    ...EXAMPLES,
    wells: { label: WELLS.label, make: () => trigCost(WELLS.a) },
  };
  const NOTES = { sq: "chords only", c3: "a flat triangle", c4: "a flat square: ties", q4: "chords and a face", ent: "not a polynomial", wells: "narrow and wide" };
  const FORMULA = {
    sq: "<i>f</i>(<i>θ</i>) = cos²<i>θ</i>",
    c3: "<i>f</i>(<i>θ</i>) = cos 3<i>θ</i>",
    c4: "<i>f</i>(<i>θ</i>) = cos 4<i>θ</i>",
    q4: "<i>f</i>(<i>θ</i>) = 0.1 cos <i>θ</i> + 0.4 cos 2<i>θ</i> + 0.3 sin 2<i>θ</i> + 0.5 cos 3<i>θ</i> − 0.2 sin 3<i>θ</i> + 0.6 cos 4<i>θ</i> + 0.25 sin 4<i>θ</i>",
    ent: "<i>f</i>(<i>θ</i>) = <i>h</i><sub>2</sub>(cos²(<i>θ</i>/2)), the entropy of a <i>Z</i> measurement",
    wells: "<i>f</i>(<i>θ</i>) = sin²2<i>θ</i> (1 + 0.6 cos 2<i>θ</i>): zero at the four quarter angles, the wells at 0 and π twice as narrow",
  };

  const S = {
    key: "sq", cost: null, G: null, Gs: null, hull: null,
    m: { x: 0.35, y: 0.2 },
    lt: -1.5,                 // log10 of the temperature
    cold: null, ts: [], idx: null, idxS: null,
    sweep: null,              // [{ lt, tau, b, gapP, gapC, masses }]
    fit: null, masses: [],
    hov: null,                // index of the contact pointed at (mouse)
    pin: null,                // index of the contact chosen (tap, click, keyboard)
    back: null,               // the reader's m before "compare at the centre"
  };
  const focusJ = () => (S.hov != null ? S.hov : S.pin);
  const tau = () => 10 ** S.lt;

  // ── numbers ───────────────────────────────────────────────────────────────────────────────
  const MINUS = "−";
  const fmt = (v, d = 4) => { const s = Math.abs(v).toFixed(d); return (v < 0 && +s !== 0 ? MINUS : "") + s; };
  const cfmt = (re, im, d = 3) => {
    const a = Math.abs(re) < 0.5 * 10 ** -d ? 0 : re, b = Math.abs(im) < 0.5 * 10 ** -d ? 0 : im;
    if (b === 0) return fmt(a, d);
    if (a === 0) return `${fmt(b, d)}<i>i</i>`;
    return `${fmt(a, d)} ${b < 0 ? MINUS : "+"} ${Math.abs(b).toFixed(d)}<i>i</i>`;
  };
  const piFmt = (t) => { let u = Math.round((wrap(t) / Math.PI) * 100) / 100; if (u >= 2) u = 0; return u === 0 ? "0" : u === 1 ? "π" : `${u.toFixed(2).replace(/0$/, "")}π`; };
  const SUP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
  const pow10 = (e) => (e === 0 ? "1" : e === 1 ? "10" : "10" + String(e).split("").map((c) => SUP[c]).join(""));
  // in the figures the label face has no superscript digits: raise them by hand
  const pow10svg = (e) => (e === 0 ? "1" : e === 1 ? "10" : `10<tspan dy="-5" font-size="8.5">${String(e).replace("-", MINUS)}</tspan>`);
  const tauFmt = (lt) => { const t = 10 ** lt; return t >= 1 ? t.toFixed(t >= 9.95 ? 0 : 1) : t >= 0.01 ? t.toFixed(3) : t >= 0.001 ? t.toFixed(4) : t.toExponential(1).replace("e-", " × 10⁻").replace(/⁻(\d)/, (_, d) => "⁻" + SUP[d]); };
  const wFmt = (w) => (w < 0.005 && w > 0 ? "<0.01" : w.toFixed(2));

  // ── the controls ─────────────────────────────────────────────────────────────────────────
  const exList = $("examples");
  exList.innerHTML = Object.entries(COSTS).map(([k, E]) =>
    `<li${k === "wells" ? ' class="sixth"' : ""}><button type="button" data-k="${k}" aria-pressed="false">${E.label}<span class="k">${NOTES[k]}</span></button></li>`).join("");
  exList.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) setExample(b.dataset.k); });

  function setExample(k) {
    // the unequal wells open at the centre, where symmetry makes the comparison fair; the caption
    // of plate 4 offers the way back to the reader's own m
    if (k === "wells" && S.key !== "wells" && Math.hypot(S.m.x, S.m.y) > 1e-9) { S.back = { ...S.m }; S.m = { x: 0, y: 0 }; }
    else if (k !== "wells") S.back = null;
    S.key = k; S.pin = null;
    exList.querySelectorAll("button[data-k]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.k === k)));
    $("formula").innerHTML = FORMULA[k];
    S.cost = COSTS[k].make();
    S.G = costGrid(S.cost, 8192);
    S.Gs = costGrid(S.cost, 4096);
    S.hull = hullsOf(S.cost, buildHull(S.cost, 360));
    solveState();
  }

  const slider = $("tslider");
  // the slider reads "coldness", −log10 τ, so that hot is at the left and cold at the right, as on
  // the temperature axes of plates 3 and 4 and in the order of the two buttons (← heat, cool →)
  slider.addEventListener("input", () => { stopAnim(); setLt(-slider.value); });
  function setLt(lt) {
    S.lt = Math.max(LT_COLD, Math.min(LT_HOT, lt));
    slider.value = -S.lt;
    slider.setAttribute("aria-valuetext", "τ = " + tauFmt(S.lt));
    solveNow();
  }

  // cool slowly (or heat): about five seconds across the scale; at once if motion is reduced
  let anim = null;
  function stopAnim() { if (anim) cancelAnimationFrame(anim); anim = null; }
  function sweepTo(target) {
    stopAnim();
    if (reduced()) { setLt(target); return; }
    let last = performance.now();
    const step = (now) => {
      const dt = Math.min(64, now - last); last = now;
      const d = target - S.lt, s = Math.sign(d) * Math.min(Math.abs(d), (dt / 1000) * 1.0);
      setLt(S.lt + s);
      anim = Math.abs(target - S.lt) > 1e-9 ? requestAnimationFrame(step) : null;
    };
    anim = requestAnimationFrame(step);
  }
  $("coolbtn").addEventListener("click", () => sweepTo(LT_COLD));
  $("heatbtn").addEventListener("click", () => sweepTo(LT_HOT));

  // ── the computations ─────────────────────────────────────────────────────────────────────
  function setM(x, y) {
    const r = Math.hypot(x, y);
    if (r > RMAX) { x *= RMAX / r; y *= RMAX / r; }
    S.m = { x, y };
    solveState();
  }

  // On a new cost or state: the cold limit, and the whole sweep of temperatures (plates 3 and 4).
  function solveState() {
    const { x, y } = S.m;
    S.cold = coldLimit(S.cost, x, y, S.hull);
    for (const c of S.cold.contacts) if (TAU - c.t < 1e-6) c.t = 0;
    S.cold.contacts.sort((p, q) => p.t - q.t);
    S.ts = S.cold.contacts.map((c) => c.t);
    S.idx = nearest(S.G, S.ts);
    S.idxS = nearest(S.Gs, S.ts);
    const R = S.cold.certified ? S.cold.roof.value : S.cold.roof.lower, out = [];
    let b = null;
    for (const lt of SWEEP) {
      const t = 10 ** lt, F = fitGibbs(S.Gs, x, y, t, b, 1e-9);
      b = F.b;
      out.push({ lt, tau: t, b: F.b, gapP: F.value - R, gapC: F.meanCost - R, masses: arcMasses(S.Gs, F.w, S.ts, S.idxS) });
    }
    S.sweep = out;
    if (S.hov != null && S.hov >= S.ts.length) S.hov = null;
    if (S.pin != null && S.pin >= S.ts.length) S.pin = null;
    solveNow();
  }
  // On a new temperature: the spread itself, started from the nearest temperature of the sweep.
  function solveNow() {
    const near = S.sweep.reduce((p, q) => (Math.abs(q.lt - S.lt) < Math.abs(p.lt - S.lt) ? q : p));
    S.fit = fitGibbs(S.G, S.m.x, S.m.y, tau(), near.b);
    S.masses = arcMasses(S.G, S.fit.w, S.ts, S.idx);
    request();
  }

  // The density sampled for drawing: a uniform grid plus fine points inside each narrow peak.
  function samples() {
    const t = tau(), pts = [];
    for (let j = 0; j <= 1440; j++) pts.push((TAU * j) / 1440);
    for (const c of S.cold.contacts) {
      const sg = Math.sqrt(t / Math.max(c.g2, 1e-3));
      if (8 * sg > 0.03) continue;
      for (let j = -120; j <= 120; j++) pts.push(wrap(c.t + (8 * sg * j) / 120));
    }
    pts.sort((p, q) => p - q);
    return pts.map((th) => ({ th, p: densityAt(S.cost, S.fit, th, t) }));
  }

  // ── colours (resolved, for the few places that need them) ────────────────────────────────
  let queued = false;
  function request() { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; drawAll(); }); } }

  // ── the arc of each contact: every angle belongs to the nearest contact (as plate 4 counts) ──
  const fwd = (a, b) => wrap(b - a);
  function arcOf(j) {
    const n = S.ts.length, t = S.ts[j];
    if (n < 2) return [t - Math.PI, t + Math.PI];
    const prev = S.ts[(j - 1 + n) % n], next = S.ts[(j + 1) % n];
    return [t - fwd(prev, t) / 2, t + fwd(t, next) / 2];
  }
  // the density on [lo, hi] (lo < hi, unwrapped), finely inside the peak
  function arcSamples(lo, hi) {
    const t = tau(), pts = [];
    for (let j = 0; j <= 600; j++) pts.push(lo + ((hi - lo) * j) / 600);
    for (const c of S.cold.contacts) {
      const sg = Math.sqrt(t / Math.max(c.g2, 1e-3));
      for (const k of [-1, 0, 1]) {
        const tc = c.t + k * TAU;
        if (tc < lo || tc > hi || 8 * sg > (hi - lo)) continue;
        for (let q = -120; q <= 120; q++) { const u = tc + (8 * sg * q) / 120; if (u > lo && u < hi) pts.push(u); }
      }
    }
    pts.sort((p, q) => p - q);
    return pts.map((th) => ({ th, p: densityAt(S.cost, S.fit, th, t) }));
  }
  const NUM = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight"];
  const word = (n) => NUM[n] || String(n);

  // ── plate 1: the spread on the circle (svg) ───────────────────────────────────────────────
  const circGeom = { cx: 0, cy: 0, R: 1 };
  const dotR = (w, rmax) => Math.max(2.6, rmax * Math.sqrt(w));
  const PCAP = 1000;
  function drawCirc(sm) {
    const box = $("v-circ"), W = box.clientWidth, H = box.clientHeight;
    const L = Math.max(24, Math.min(W, H) * 0.14), pad = L + 16, R = Math.max(40, Math.min(W, H) / 2 - pad), cx = W / 2, cy = H / 2;
    Object.assign(circGeom, { cx, cy, R });
    const xy = (t, r = 1) => [cx + R * r * Math.cos(t), cy - R * r * Math.sin(t)];
    const C = S.cold, mp = [cx + R * S.m.x, cy - R * S.m.y], F = focusJ();
    let s = "";
    // the piece of the roof that m is in
    if (C.certified && (C.tie || C.roof.atoms.length >= 3)) {
      const poly = (C.tie ? C.contacts : C.roof.atoms).map((c) => xy(c.t)).sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx));
      s += `<polygon points="${poly.map((p) => p.join(",")).join(" ")}" fill="var(--accent-tint)" stroke="var(--accent)" stroke-width="1.2" stroke-linejoin="round"/>`;
    } else if (C.certified && C.roof.atoms.length === 2) {
      const [a, b] = C.roof.atoms.map((A) => xy(A.t));
      s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--accent)" stroke-width="1.4"/>`;
    }
    // the spread: a band outward from the rim, length log(1 + p) on a fixed scale
    const len = (p) => L * Math.min(1, Math.log1p(p) / Math.log1p(PCAP));
    const band = (pts, closed) => {
      const outer = pts.map(({ th, p }) => xy(th, 1 + len(p) / R)), inner = pts.map(({ th }) => xy(th, 1)).reverse();
      return closed ? `M${outer.map((p) => p.join(",")).join("L")}Z M${inner.map((p) => p.join(",")).join("L")}Z` : `M${outer.concat(inner).map((p) => p.map((v) => v.toFixed(2)).join(",")).join("L")}Z`;
    };
    s += `<path d="${band(sm, true)}" fill="var(--ink)" fill-opacity="0.13" fill-rule="evenodd"/>`;
    // the arc of the contact in focus: its share of the spread, shaded
    if (F != null && S.ts.length > 1) {
      const [lo, hi] = arcOf(F);
      s += `<path d="${band(arcSamples(lo, hi), false)}" fill="var(--accent)" fill-opacity="0.32" stroke="none"/>`;
      let d = ""; for (let q = 0; q <= 80; q++) { const p = xy(lo + ((hi - lo) * q) / 80); d += `${q ? "L" : "M"}${p[0].toFixed(1)},${p[1].toFixed(1)}`; }
      s += `<path d="${d}" fill="none" stroke="var(--accent)" stroke-width="3"/>`;
    }
    s += `<path d="M${sm.map(({ th, p }) => xy(th, 1 + len(p) / R).map((v) => v.toFixed(2)).join(",")).join("L")}Z" fill="none" stroke="var(--ink)" stroke-width="1" stroke-linejoin="round"/>`;
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="var(--ink)" stroke-width="1.2"/>`;
    for (let q = 0; q < 4; q++) {
      const t = (q * Math.PI) / 2, a = xy(t, 1), b = xy(t, 1 - 6 / R);
      s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--ink)" stroke-width="1"/>`;
    }
    // where the spread ends up: the contacts, sized by the weight cooling selects (hollow: none)
    const drawW = C.wOk;
    C.contacts.forEach((c, j) => {
      const p = xy(c.t), on = F === j, full = drawW && c.w > 0, r = full ? dotR(c.w, 9) : 3.4;
      s += full ? `<circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="var(--accent)" stroke="var(--paper)" stroke-width="1.4"/>`
        : `<circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="var(--paper)" stroke="var(--accent)" stroke-width="1.4"/>`;
      if (on) s += `<circle cx="${p[0]}" cy="${p[1]}" r="${r + 5}" fill="none" stroke="var(--accent)" stroke-width="1.2"/>`;
      const lp = xy(c.t, 1 - 20 / R), anc = Math.cos(c.t) > 0.3 ? "end" : Math.cos(c.t) < -0.3 ? "start" : "middle";
      s += `<text x="${lp[0]}" y="${lp[1] + 4}" text-anchor="${anc}" font-size="11.5"${on ? ' style="fill:var(--accent)"' : ""}>${piFmt(c.t)}</text>`;
    });
    // the axes key
    s += `<text class="serif" x="${cx + R + L + 10}" y="${cy + 4}" font-size="12.5" font-style="italic">z</text>`;
    s += `<text class="serif" x="${cx}" y="${cy - R - L - 10}" text-anchor="middle" font-size="12.5" font-style="italic">x</text>`;
    // m and its ring
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="11" fill="none" stroke="var(--ink-2)" stroke-width="1"/>`;
    s += `<circle cx="${mp[0]}" cy="${mp[1]}" r="4" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.6"/>`;
    const lx = S.m.x > 0.3 ? mp[0] - 15 : mp[0] + 15, la = S.m.x > 0.3 ? "end" : "start";
    s += `<text class="serif" x="${lx}" y="${mp[1] - 9}" text-anchor="${la}" font-size="14" font-style="italic" style="fill:var(--ink)">m</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
    const hd = $("handle");
    hd.style.left = `${mp[0]}px`; hd.style.top = `${mp[1]}px`;
  }
  {
    const el = $("v-circ"), hd = $("handle");
    const toM = (e) => { const b = el.getBoundingClientRect(); return [(e.clientX - b.left - circGeom.cx) / circGeom.R, -(e.clientY - b.top - circGeom.cy) / circGeom.R]; };
    const inDisc = (p) => Math.hypot(p[0], p[1]) <= 1;
    let drag = null, tap = null;
    el.addEventListener("pointerdown", (e) => {
      const onHandle = e.target === hd, p = toM(e);
      if (e.pointerType === "touch" && !onHandle) { tap = { id: e.pointerId, x: e.clientX, y: e.clientY }; return; }
      if (!onHandle && !inDisc(p)) return;          // a click outside the disc leaves m where it is
      el.setPointerCapture(e.pointerId);
      drag = { id: e.pointerId, off: onHandle ? [S.m.x - p[0], S.m.y - p[1]] : [0, 0] };
      if (!onHandle) setM(...p);
    });
    el.addEventListener("pointermove", (e) => {
      if (drag && drag.id === e.pointerId) { const p = toM(e); setM(p[0] + drag.off[0], p[1] + drag.off[1]); return; }
      if (e.pointerType !== "touch") { const p = toM(e); hoverAngle(Math.atan2(p[1], p[0]), Math.hypot(...p) > 0.75); }
    });
    el.addEventListener("pointerleave", () => setHov(null));
    const end = (e) => {
      if (tap && tap.id === e.pointerId && e.type === "pointerup" && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 10) { const p = toM(e); if (inDisc(p)) setM(...p); }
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
  function setHov(j) { if (S.hov !== j) { S.hov = j; request(); } }
  function setPin(j) { if (S.pin !== j) { S.pin = j; request(); } }
  function hoverAngle(t, near = true) {
    if (!near) return setHov(null);
    let best = null, bd = 0.12;
    S.ts.forEach((u, j) => { const d = Math.abs(Math.atan2(Math.sin(t - u), Math.cos(t - u))); if (d < bd) { bd = d; best = j; } });
    setHov(best);
  }

  // ── plate 2: the density unrolled (svg) ────────────────────────────────────────────────────
  const niceUp = (v) => { const e = 10 ** Math.floor(Math.log10(v)), r = v / e; return (r <= 1 ? 1 : r <= 2 ? 2 : r <= 2.5 ? 2.5 : r <= 5 ? 5 : 10) * e; };
  const unrGeom = { ml: 0, pw: 1 };
  let vmCache = { key: "", vm: null };
  function drawUnr(sm) {
    const box = $("v-unr"), W = box.clientWidth, H = box.clientHeight;
    const ml = 44, mr = 14, mt = 22, mb = 30, pw = W - ml - mr, ph = H - mt - mb;
    Object.assign(unrGeom, { ml, pw });
    const pmax = Math.max(...sm.map((d) => d.p)), ymax = niceUp(Math.max(2, pmax * 1.04));
    const X = (t) => ml + (pw * t) / TAU, Y = (v) => mt + ph * (1 - Math.min(v, ymax) / ymax);
    const F = focusJ(), C = S.cold;
    let s = "";
    // the area of the contact in focus: its share of the spread (it may wrap past 2π)
    if (F != null && S.ts.length > 1) {
      const [lo, hi] = arcOf(F), pts = arcSamples(lo, hi);
      for (const k of [-1, 0, 1]) {
        const seg = pts.map(({ th, p }) => ({ th: th + k * TAU, p })).filter(({ th }) => th >= 0 && th <= TAU);
        if (seg.length < 2) continue;
        s += `<path d="M${X(seg[0].th).toFixed(2)},${Y(0)}${seg.map(({ th, p }) => `L${X(th).toFixed(2)},${Y(p).toFixed(2)}`).join("")}L${X(seg[seg.length - 1].th).toFixed(2)},${Y(0)}Z" fill="var(--accent)" fill-opacity="0.3"/>`;
      }
    }
    // axes
    s += `<line x1="${ml}" y1="${Y(0)}" x2="${ml + pw}" y2="${Y(0)}" stroke="var(--ink)" stroke-width="1"/>`;
    for (let q = 0; q <= 4; q++) {
      const x = X((q * Math.PI) / 2);
      s += `<line x1="${x}" y1="${Y(0)}" x2="${x}" y2="${Y(0) + 5}" stroke="var(--ink)" stroke-width="1"/>`;
      s += `<text class="serif" x="${x}" y="${Y(0) + 19}" text-anchor="middle" font-size="12" font-style="italic">${["0", "0.5π", "π", "1.5π", "2π"][q]}</text>`;
    }
    s += `<line x1="${ml}" y1="${Y(1)}" x2="${ml + pw}" y2="${Y(1)}" stroke="var(--rule)" stroke-width="1" stroke-dasharray="2 3"/>`;
    if (Y(0) - Y(1) >= 12) s += `<text x="${ml - 6}" y="${Y(1) + 4}" text-anchor="end" font-size="11">1</text>`;
    s += `<text x="${ml - 6}" y="${Y(0) + 4}" text-anchor="end" font-size="11">0</text>`;
    s += `<text x="${ml - 6}" y="${Y(ymax) + 4}" text-anchor="end" font-size="11">${ymax >= 10 ? ymax.toFixed(0) : String(ymax)}</text>`;
    s += `<line x1="${ml - 3}" y1="${Y(ymax)}" x2="${ml}" y2="${Y(ymax)}" stroke="var(--ink)" stroke-width="1"/>`;
    s += `<text x="${ml + pw - 2}" y="${Y(1) - 5}" text-anchor="end" font-size="11">uniform</text>`;
    // the contacts
    C.contacts.forEach((c, j) => {
      const x = X(c.t), on = F === j, full = C.wOk && c.w > 0;
      s += `<line x1="${x}" y1="${Y(0)}" x2="${x}" y2="${mt - 4}" stroke="${on ? "var(--accent)" : "var(--rule)"}" stroke-width="1"/>`;
      s += full ? `<circle cx="${x}" cy="${Y(0)}" r="${dotR(c.w, 6)}" fill="var(--accent)" stroke="var(--paper)" stroke-width="1.2"/>`
        : `<circle cx="${x}" cy="${Y(0)}" r="3" fill="var(--paper)" stroke="var(--accent)" stroke-width="1.2"/>`;
      s += `<text x="${x}" y="${mt - 8}" text-anchor="middle" font-size="11"${on ? ' style="fill:var(--accent)"' : ""}>${piFmt(c.t)}</text>`;
    });
    // infinitely hot: the von Mises law with the same mean, labelled where it is highest
    const vk = `${S.m.x.toFixed(6)},${S.m.y.toFixed(6)}`;
    if (vmCache.key !== vk) vmCache = { key: vk, vm: vonMises(S.m.x, S.m.y) };
    const vm = vmCache.vm;
    let d = "";
    for (let j = 0; j <= 360; j++) { const t = (TAU * j) / 360; d += `${j ? "L" : "M"}${X(t).toFixed(1)},${Y(vm.p(t)).toFixed(1)}`; }
    s += `<path d="${d}" fill="none" stroke="var(--ink-2)" stroke-width="1.3" stroke-dasharray="1 3.5" stroke-linecap="round"/>`;
    // the density
    const pts = sm.map(({ th, p }) => `${X(th).toFixed(2)},${Y(p).toFixed(2)}`);
    s += `<path d="M${X(0)},${Y(0)}L${pts.join("L")}L${X(TAU)},${Y(0)}Z" fill="var(--ink)" fill-opacity="0.08"/>`;
    s += `<path d="M${pts.join("L")}" fill="none" stroke="var(--ink)" stroke-width="1.4" stroke-linejoin="round"/>`;
    // labels: the von Mises curve (away from the peaks when they are tall), the width of a peak, the focus's area
    {
      const phi = wrap(vm.phi), vx = X(phi), vy = Math.max(mt + 26, Y(vm.p(phi)) - 8);
      const anc = vx < ml + 90 ? "start" : vx > ml + pw - 150 ? "end" : "middle";
      s += `<text x="${vx}" y="${vy}" text-anchor="${anc}" font-size="11">infinite-temperature limit</text>`;
    }
    if (tau() <= 0.01 && C.contacts.length) {
      // the tallest peak: its width, with the hypothesis it needs; where the page cannot tell, nothing
      const top = sm.reduce((p, q) => (q.p > p.p ? q : p));
      const c = C.contacts.reduce((p, q) => (Math.abs(Math.atan2(Math.sin(q.t - top.th), Math.cos(q.t - top.th))) < Math.abs(Math.atan2(Math.sin(p.t - top.th), Math.cos(p.t - top.th))) ? q : p));
      const P = peakWidth(c, tau());
      // beside the peak, on whichever side the label (at most about 165 px) fits; else flush with the right edge
      const x = X(c.t), LW = 165, right = x + 8 + LW <= W - 2 || x - 8 - LW < 2, lx = x + 8 + LW <= W - 2 ? x + 8 : right ? W - 2 - LW : x - 8;
      const lab = !P ? null : P.notParabola ? `well not a parabola:<tspan x="${lx}" dy="13">the node does not say how wide</tspan>`
        : `peak about √(τ/g″) = ${P.width.toFixed(3)} wide`;
      if (lab) s += `<text x="${lx}" y="${mt + 40}" text-anchor="${right ? "start" : "end"}" font-size="11">${lab}</text>`;
    }
    if (F != null && S.masses.length > 1) {
      const x = X(S.ts[F]), right = x < ml + pw - 120;
      s += `<text x="${x + (right ? 8 : -8)}" y="${mt + 12}" text-anchor="${right ? "start" : "end"}" font-size="11.5" style="fill:var(--accent)">shaded area ${S.masses[F].toFixed(3)}</text>`;
    }
    if (pmax > ymax) s += `<text x="${ml + pw}" y="${mt + 10}" text-anchor="end" font-size="11">peaks run off the top</text>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }
  {
    const el = $("v-unr");
    el.addEventListener("pointermove", (e) => {
      if (e.pointerType === "touch") return;
      const b = el.getBoundingClientRect(), t = ((e.clientX - b.left - unrGeom.ml) / unrGeom.pw) * TAU;
      hoverAngle(t, t >= -0.1 && t <= TAU + 0.1);
    });
    el.addEventListener("pointerleave", () => setHov(null));
  }

  // ── plates 3 and 4 share the temperature scale: hot at the left, cold at the right ─────────
  // Each plate keeps its own margins (geom) and reads a press through the inverse of its own scale.
  const tX = (lt, g) => g.ml + (g.pw * (LT_HOT - lt)) / (LT_HOT - LT_COLD);
  const ltOfX = (x, g) => LT_HOT - ((x - g.ml) / g.pw) * (LT_HOT - LT_COLD);
  function tAxis(g, y0) {
    let s = `<line x1="${g.ml}" y1="${y0}" x2="${g.ml + g.pw}" y2="${y0}" stroke="var(--ink)" stroke-width="1"/>`;
    for (let e = LT_HOT; e >= LT_COLD; e--) {
      const x = tX(e, g);
      s += `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y0 + 5}" stroke="var(--ink)" stroke-width="1"/>`;
      s += `<text x="${x}" y="${y0 + 18}" text-anchor="middle" font-size="11">${pow10svg(e)}</text>`;
    }
    s += `<text class="serif" x="${g.ml - 12}" y="${y0 + 18}" text-anchor="end" font-size="12.5" font-style="italic">τ</text>`;
    s += `<text x="${g.ml}" y="${y0 + 30}" font-size="10.5">hot</text><text x="${g.ml + g.pw}" y="${y0 + 30}" text-anchor="end" font-size="10.5">cold</text>`;
    return s;
  }
  const nowLine = (g, y0, y1) => { const x = tX(S.lt, g); return `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y1}" stroke="var(--ink-2)" stroke-width="1"/>`; };
  const pGeom = { ml: 46, pw: 1 }, wGeom = { ml: 40, pw: 1 };
  const message = (box, text) => { const svg = box.querySelector("svg"); svg.setAttribute("viewBox", `0 0 ${box.clientWidth} ${box.clientHeight}`); svg.innerHTML = `<text x="8" y="40" font-size="12.5">${text}</text>`; };

  // Is the average cost τ/2 above the roof at the coldest computed temperature (to 5 %)? Measured, not stated.
  const halfTau = () => { const r = S.sweep[S.sweep.length - 1]; return S.cold.certified && Math.abs(r.gapC / (r.tau / 2) - 1) < 0.05; };

  function drawPrice() {
    const box = $("v-price"), W = box.clientWidth, H = box.clientHeight;
    if (!S.cold.certified) return message(box, "The roof is not resolved at this m: nothing is drawn.");
    const ml = 46, mr = W < 500 ? 98 : 124, mt = 18, mb = 38, pw = W - ml - mr, ph = H - mt - mb;
    Object.assign(pGeom, { ml, pw });
    const sw = S.sweep, H0 = S.cold.H, ok = S.cold.ok;
    const vals = sw.flatMap((r) => [r.gapP, r.gapC]).filter((v) => v > 0);
    const emin = Math.floor(Math.log10(Math.max(1e-12, Math.min(...vals)))), emax = Math.ceil(Math.log10(Math.max(...vals)));
    const Y = (v) => mt + ph * (1 - (Math.log10(Math.max(v, 10 ** emin)) - emin) / (emax - emin));
    let s = tAxis(pGeom, mt + ph);
    for (let e = emin; e <= emax; e++) {
      const y = Y(10 ** e);
      s += `<line x1="${ml - 4}" y1="${y}" x2="${ml}" y2="${y}" stroke="var(--ink)" stroke-width="1"/>`;
      s += `<text x="${ml - 7}" y="${y + 4}" text-anchor="end" font-size="11">${pow10svg(e)}</text>`;
    }
    s += `<line x1="${ml}" y1="${mt}" x2="${ml}" y2="${mt + ph}" stroke="var(--ink)" stroke-width="1"/>`;
    const line = (key) => sw.filter((r) => r[key] > 0).map((r, n) => `${n ? "L" : "M"}${tX(r.lt, pGeom).toFixed(1)},${Y(r[key]).toFixed(1)}`).join("");
    // the node's prediction for the cold price, where it applies (quadratic wells, small τ)
    if (ok) {
      let d = "", n = 0, first = null;
      for (const r of sw) { if (r.tau > 0.05) continue; const v = leadingGap(r.tau, H0); if (v > 0) { d += `${n++ ? "L" : "M"}${tX(r.lt, pGeom).toFixed(1)},${Y(v).toFixed(1)}`; first ||= [tX(r.lt, pGeom), Y(v)]; } }
      s += `<path d="${d}" fill="none" stroke="var(--accent)" stroke-width="5" stroke-opacity="0.28" stroke-linecap="round" stroke-dasharray="1 9"/>`;
      if (first) {
        // a key in the empty corner under the curves (hot, small gaps)
        const kx = ml + 10, ky = mt + ph - 44;
        s += `<line x1="${kx}" y1="${ky - 4}" x2="${kx + 22}" y2="${ky - 4}" stroke="var(--accent)" stroke-width="5" stroke-opacity="0.28" stroke-linecap="round" stroke-dasharray="1 9"/>`;
        s += `<text x="${kx + 28}" y="${ky}" font-size="11" style="fill:var(--accent)">cold price prediction</text>`;
        s += `<text x="${kx + 28}" y="${ky + 13}" font-size="10.5">the node, quadratic wells${S.cold.roof.atoms.length === 2 && !S.cold.tie ? ";" : ""}</text>`;
        if (S.cold.roof.atoms.length === 2 && !S.cold.tie) s += `<text x="${kx + 28}" y="${ky + 26}" font-size="10.5">on a chord its τ term is numerical</text>`;
      }
    }
    s += `<path d="${line("gapC")}" fill="none" stroke="var(--ink-2)" stroke-width="1.1"/>`;
    s += `<path d="${line("gapP")}" fill="none" stroke="var(--ink)" stroke-width="1.7"/>`;
    // labels at the cold end, on the lines
    const last = sw[sw.length - 1], xe = ml + pw + 6;
    let yP = Y(last.gapP), yC = Y(last.gapC);
    if (yC - yP < 30) yC = yP + 30;
    s += `<text x="${xe}" y="${yP + 4}" font-size="11.5" style="fill:var(--ink)">price</text><text x="${xe}" y="${yP + 17}" font-size="10.5">above roof</text>`;
    s += `<text x="${xe}" y="${yC + 2}" font-size="11.5">average cost</text><text x="${xe}" y="${yC + 15}" font-size="10.5">${halfTau() ? "≈ τ/2 (measured)" : "above roof"}</text>`;
    // now
    s += nowLine(pGeom, mt, mt + ph);
    const nowP = S.fit.value - S.cold.roof.value, nowC = S.fit.meanCost - S.cold.roof.value, xn = tX(S.lt, pGeom);
    if (nowP > 0) s += `<circle cx="${xn}" cy="${Y(nowP)}" r="3.6" fill="var(--ink)" stroke="var(--paper)" stroke-width="1.2"/>`;
    if (nowC > 0) s += `<circle cx="${xn}" cy="${Y(nowC)}" r="3" fill="var(--ink-2)" stroke="var(--paper)" stroke-width="1.2"/>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }

  // Contacts whose curves coincide (the square's centre: all four) are drawn and labelled as one group.
  function groups() {
    const C = S.cold.contacts, out = [];
    C.forEach((c, j) => {
      const g = out.find((G) => { const k = G[0]; return Math.abs(C[k].w - c.w) < 1e-3 && S.sweep.every((r) => Math.abs(r.masses[k] - r.masses[j]) < 2e-3); });
      if (g) g.push(j); else out.push([j]);
    });
    return out;
  }

  function drawWts() {
    const box = $("v-wts"), W = box.clientWidth, H = box.clientHeight;
    const C = S.cold, sw = S.sweep, n = C.contacts.length;
    if (!C.certified) return message(box, "The roof is not resolved at this m: nothing is drawn.");
    // the end labels take two lines, number first, so that they fit in the margin (at 320 px too)
    const narrow = W < 500, ml = 40, mr = narrow ? 112 : 128, mt = 18, mb = 38, pw = W - ml - mr, ph = H - mt - mb, F = focusJ();
    Object.assign(wGeom, { ml, pw });
    const top = Math.min(1, Math.max(0.5, ...C.contacts.map((c) => c.hi), ...sw.flatMap((r) => r.masses)) * 1.05);
    const Y = (v) => mt + ph * (1 - v / top);
    let s = tAxis(wGeom, mt + ph);
    for (const v of [0, 0.25, 0.5, 0.75, 1].filter((v) => v <= top + 1e-9)) {
      s += `<line x1="${ml - 4}" y1="${Y(v)}" x2="${ml}" y2="${Y(v)}" stroke="var(--ink)" stroke-width="1"/>`;
      s += `<text x="${ml - 7}" y="${Y(v) + 4}" text-anchor="end" font-size="11">${v === 0 ? "0" : v.toFixed(2).replace(/0$/, "")}</text>`;
    }
    s += `<line x1="${ml}" y1="${mt}" x2="${ml}" y2="${mt + ph}" stroke="var(--ink)" stroke-width="1"/>`;
    // the cold end, τ → 0: each contact's own column (its range over the tied mixtures, and the selected weight)
    const xc0 = ml + pw + 14, step = narrow ? 6 : 7, colX = (j) => xc0 + (C.tie ? j * step : 0), xLab = xc0 + (C.tie ? (n - 1) * step : 0) + (narrow ? 8 : 10);
    s += `<text x="${xc0 + (C.tie ? ((n - 1) * step) / 2 : 0)}" y="${mt + ph + 18}" text-anchor="middle" font-size="11">0</text>`;
    s += `<line x1="${ml + pw}" y1="${mt + ph}" x2="${xc0 + (C.tie ? (n - 1) * step : 0) + 3}" y2="${mt + ph}" stroke="var(--ink)" stroke-width="1" stroke-dasharray="2 3"/>`;
    if (C.tie) C.contacts.forEach((c, j) => {
      const x = colX(j), on = F === j;
      s += `<line x1="${x}" y1="${Y(c.lo)}" x2="${x}" y2="${Y(c.hi)}" stroke="var(--accent-tint)" stroke-width="3.5" stroke-linecap="round"/>`;
      s += `<line x1="${x}" y1="${Y(c.lo)}" x2="${x}" y2="${Y(c.hi)}" stroke="var(--accent)" stroke-width="${on ? 1.6 : 0.8}"/>`;
    });
    // lines: the probability near each contact, hot to cold (the focus drawn last, in red)
    const order = C.contacts.map((_, j) => j).sort((a, b) => (F === a) - (F === b));
    for (const j of order) {
      const on = F === j;
      const d = sw.map((r, k) => `${k ? "L" : "M"}${tX(r.lt, wGeom).toFixed(1)},${Y(r.masses[j]).toFixed(1)}`).join("");
      s += `<path d="${d}" fill="none" stroke="${on ? "var(--accent)" : "var(--ink)"}" stroke-width="${on ? 2.2 : 1.3}"/>`;
    }
    // the selected weights (only once checked), labelled by group, nudged apart
    if (C.wOk) {
      C.contacts.forEach((c, j) => {
        s += `<circle cx="${colX(j)}" cy="${Y(c.w)}" r="${c.w > 0 ? 3.6 : 3}" fill="${c.w > 0 ? "var(--accent)" : "var(--paper)"}" stroke="${c.w > 0 ? "var(--paper)" : "var(--accent)"}" stroke-width="1.2"/>`;
      });
      const gap = 26, labs = groups().map((G) => ({ G, y: Y(C.contacts[G[0]].w) })).sort((a, b) => a.y - b.y);
      for (let k = 1; k < labs.length; k++) if (labs[k].y - labs[k - 1].y < gap) labs[k].y = labs[k - 1].y + gap;
      // each two-line label carries its contact (data-j) and its band of height, read by pointing (either line)
      wGeom.labs = labs.map((L) => ({ j: L.G[0], top: L.y - 6, bottom: L.y + 20 }));
      for (const L of labs) {
        const on = L.G.includes(F), c = C.contacts[L.G[0]], many = L.G.length > 1;
        const num = many ? `${c.w === 0.25 || Math.abs(c.w - 0.25) < 5e-5 ? "¼" : wFmt(c.w)} each` : wFmt(c.w);
        const what = many ? `${word(L.G.length)} ${C.tie ? "corners" : "points"}` : piFmt(c.t);
        const txt = `${num}<tspan x="${xLab}" dy="13" font-size="10.5">${many ? what : "at " + what}</tspan>`;
        s += `<text x="${xLab}" y="${L.y + 4}" font-size="11" data-j="${L.G[0]}"${on ? ' style="fill:var(--accent)"' : ""}>${txt}</text>`;
      }
    } else { wGeom.labs = []; s += `<text x="${xLab}" y="${mt + 12}" font-size="11">not computed</text>`; }
    // now
    s += nowLine(wGeom, mt, mt + ph);
    const xn = tX(S.lt, wGeom);
    S.masses.forEach((v, j) => { s += `<circle cx="${xn}" cy="${Y(v)}" r="3.2" fill="${F === j ? "var(--accent)" : "var(--ink)"}" stroke="var(--paper)" stroke-width="1.2"/>`; });
    if (F != null && S.masses.length > 1) {
      const v = S.masses[F], right = xn < ml + pw - 60;
      s += `<text x="${xn + (right ? 7 : -7)}" y="${Y(v) - 7}" text-anchor="${right ? "start" : "end"}" font-size="11.5" style="fill:var(--accent)">${v.toFixed(3)}</text>`;
    }
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
    Object.assign(wGeom, { Y, xc0, colX, xLab });
  }
  // pointing in plates 3-4: set τ by a press or drag (mouse), or a tap (touch), each through its own
  // scale; hovering a line in plate 4 lights its contact
  for (const [id, g] of [["v-price", pGeom], ["v-wts", wGeom]]) {
    const el = $(id);
    let drag = null, tap = null;
    const ltAt = (e) => ltOfX(e.clientX - el.getBoundingClientRect().left, g);
    el.addEventListener("pointerdown", (e) => {
      if (e.pointerType === "touch") { tap = { id: e.pointerId, x: e.clientX, y: e.clientY }; return; }
      el.setPointerCapture(e.pointerId); drag = e.pointerId; stopAnim(); setLt(ltAt(e));
    });
    el.addEventListener("pointermove", (e) => {
      if (drag === e.pointerId) { setLt(ltAt(e)); return; }
      if (id === "v-wts" && e.pointerType !== "touch" && S.cold.certified && wGeom.Y) {
        const b = el.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top, lt = ltAt(e);
        let best = null, bd = 10;
        // the cold end: each point's own dot, by its column and its height (at the square's centre all
        // four heights coincide); a label (either of its two lines) by its own contact, not by the height of
        // a dot (labels are nudged apart, so a label's second line can sit at another point's height)
        const lab = e.target.closest && e.target.closest("text[data-j]");
        if (lab) best = +lab.dataset.j;
        else if (x >= wGeom.xLab - 3) (wGeom.labs || []).forEach((L) => {
          const d = y >= L.top && y <= L.bottom ? 0 : Math.min(Math.abs(y - L.top), Math.abs(y - L.bottom));
          if (d < bd) { bd = d; best = L.j; }
        });
        else if (x > wGeom.ml + wGeom.pw + 4) S.cold.contacts.forEach((c, j) => {
          const d = Math.hypot(wGeom.colX(j) - x, wGeom.Y(c.w) - y);
          if (d < bd) { bd = d; best = j; }
        });
        else {
          const r = S.sweep.reduce((p, q) => (Math.abs(q.lt - lt) < Math.abs(p.lt - lt) ? q : p));
          r.masses.forEach((v, j) => { const d = Math.abs(wGeom.Y(v) - y); if (d < bd) { bd = d; best = j; } });
        }
        setHov(best);
      }
    });
    el.addEventListener("pointerleave", () => { if (id === "v-wts") setHov(null); });
    const end = (e) => {
      if (tap && tap.id === e.pointerId && e.type === "pointerup" && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 10) { stopAnim(); setLt(ltAt(e)); }
      tap = null; if (drag === e.pointerId) drag = null;
    };
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
  }

  // ── the readout, the list of points and the captions ──────────────────────────────────────
  const atomsEl = $("r-atoms");
  atomsEl.addEventListener("click", (e) => { const b = e.target.closest("button[data-j]"); if (b) setPin(S.pin === +b.dataset.j ? null : +b.dataset.j); });
  atomsEl.addEventListener("pointerover", (e) => { const b = e.target.closest("button[data-j]"); if (b && e.pointerType === "mouse") setHov(+b.dataset.j); });
  atomsEl.addEventListener("pointerout", (e) => { if (e.pointerType === "mouse" && !atomsEl.contains(e.relatedTarget)) setHov(null); });
  atomsEl.addEventListener("focusin", (e) => { const b = e.target.closest("button[data-j]"); if (b && b.matches(":focus-visible")) setPin(+b.dataset.j); });
  let atomsKey = "";
  function drawAtoms() {
    const C = S.cold, F = focusJ();
    const key = C.certified && C.wOk && C.contacts.length > 1 ? C.contacts.map((c) => `${c.t.toFixed(6)}:${c.w.toFixed(4)}`).join("|") : "";
    if (key !== atomsKey) {
      atomsKey = key;
      atomsEl.innerHTML = key ? C.contacts.map((c, j) => `<button type="button" data-j="${j}" aria-pressed="false" aria-label="The point at ${piFmt(c.t)}: cold weight ${wFmt(c.w)}"><span class="dot${c.w > 0 ? "" : " hollow"}"></span>${piFmt(c.t)} <span class="w">${wFmt(c.w)}</span></button>`).join("") : "";
    }
    atomsEl.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(+b.dataset.j === F)));
  }

  const narrowSum = () => S.cold.contacts.filter((c) => c.g2 > 6).reduce((a, c) => a + c.w, 0);
  function drawReadout() {
    const { x, y } = S.m, C = S.cold, R = C.roof.value;
    $("r-m").innerHTML = `<i>m</i> = ${cfmt(x, y, 3)}`;
    $("tval").innerHTML = `<i>τ</i> = ${tauFmt(S.lt)}`;
    if (!C.certified) {
      $("r-roof").innerHTML = `${fmt(C.roof.lower, 4)} to ${fmt(C.roof.upper, 4)}`;
      $("r-price").innerHTML = fmt(S.fit.value, 4);
      $("r-note").innerHTML = "Here the page could not make its two bounds on the roof agree (a mixture, and a plane below the cost): it shows both, and draws no cold limit.";
    } else {
      $("r-roof").textContent = fmt(R, 4);
      $("r-price").innerHTML = `${fmt(S.fit.value, 4)} <span class="small">${fmt(S.fit.value - R, 4)} above</span>`;
      const used = C.contacts.filter((c) => c.w > 0), hollow = C.contacts.length - used.length;
      const list = used.map((c) => `${wFmt(c.w)} at ${piFmt(c.t)}`).join(", ");
      const cost = `Its average cost is ${fmt(S.fit.meanCost, 4)}, ${fmt(S.fit.meanCost - R, 4)} above the roof.`;
      $("r-note").innerHTML = !C.wOk ? `${cost} The weights cooling selects could not be checked here, and are not drawn.`
        : C.tie ? `${cost} Cooled, it ends on all ${word(used.length)} corners of the flat ${C.contacts.length === 4 ? "square" : "face"}: ${list}. At <i>τ</i> = 0 a whole family of mixtures ties; the temperature picks this one.`
        : `${cost} Cooled, it ends on the roof’s mixture, ${used.length === 1 ? "one pure state" : `${word(used.length)} pure states`}: ${list}.${hollow ? ` The hollow ${hollow === 1 ? "dot is a point" : "dots are points"} the plane touches that ${hollow === 1 ? "ends" : "end"} with no weight: <i>m</i> is on a side of the face.` : ""}`;
    }
    $("circ-cap").innerHTML = `The cheapest spread with average point <i>m</i> at this temperature, drawn outward from the circle:
      the longer, the denser. Cooled, it gathers onto the red dots, the <i>atoms</i> of a cheapest mixture (dot area: weight, but never smaller than a visible dot;
      some cheapest mixture never needs more than three). In red, the piece of the roof that <i>m</i> is in. Drag the ring.`;
    const onKink = C.contacts.some((c) => c.well === "kink"), nearKink = C.contacts.some((c) => c.well !== "kink" && Number.isFinite(c.kinkDist) && !peakWidth(c, tau()));
    $("unr-cap").innerHTML = `Its density, 1 for the uniform spread. Cold, a peak at each atom, about √(<i>τ</i>/<i>g</i>″) wide if the
      well is a parabola at the bottom${onKink ? " (the entropy’s wells at 0 and π are not, and there the node gives no width)"
        : nearKink ? " (close to the entropy’s kinks at 0 and π the page cannot check that here, and gives no width)" : ""}.
      <b class="idea">An atom’s weight is the area under its peak, not its height</b>: pick an atom to shade its share.`;
    $("price-cap").innerHTML = `Above the roof as the circle cools (hot left, cold right; both scales logarithmic): the price, which is
      the average cost plus <i>τ</i> times the spread’s distance from uniform, and the average cost alone. The price closes like
      ½<i>τ</i> log(1/<i>τ</i>) (the node, Statement 3, for wells that are parabolas at the bottom)${C.ok ? `; dotted red, the node’s prediction with its second term${C.roof.atoms.length === 2 && !C.tie ? " (on a chord that term is numerical)" : ""}` : ""}. Click, drag or tap to set <i>τ</i>.`;
    const back = S.back ? ` <button type="button" class="linkbtn" data-act="back">Back to <i>m</i> = ${cfmt(S.back.x, S.back.y, 2)}</button>` : "";
    const atCentre = Math.hypot(x, y) < 1e-9;
    const compare = S.key === "wells" && !atCentre ? ` <button type="button" class="linkbtn" data-act="centre">Compare at the centre</button>` : "";
    const rule = `Cooling picks, among all the cheapest mixtures, the weights of least Σ <i>w<sub>j</sub></i> log(<i>w<sub>j</sub></i>/<i>A<sub>j</sub></i>),
      where <i>A<sub>j</sub></i> is the width of the well at point <i>j</i>: the most even weights, once each point is measured against its own
      width (the node’s Statement 4, for <i>m</i> inside the polygon and wells that are parabolas at the bottom). A broad well admits more
      probability than a narrow one at the same cost; the fixed mean decides how much of that preference the mixture can use.`;
    let wells = "";
    if (S.key === "wells" && C.tie && C.wOk) {
      const nar = narrowSum();
      wells = atCentre ? ` Here, at the centre, symmetry makes the comparison fair: the narrow wells at 0 and π get ${nar.toFixed(3)} together, the broad ones ${(1 - nar).toFixed(3)}.${back}`
        : ` Off the centre the mean has its say as well: here the narrow wells get ${nar.toFixed(3)} together, the broad ones ${(1 - nar).toFixed(3)}.${compare}`;
    }
    $("wts-cap").innerHTML = !C.certified ? "The roof is not resolved at this <i>m</i>, so the page draws no cold limit."
      : C.tie
      ? `The probability near each point (every angle counts for the nearest) as the circle cools. Here the plane under the roof touches the cost at ${word(C.contacts.length)} points, more than a mixture needs: at <i>τ</i> = 0 every weight in a point’s pale bar (right, one bar per point, left to right in angle) belongs to some cheapest mixture. ${rule}${wells}`
      : `The probability near each red dot (every angle counts for the nearest) as the circle cools. Here the roof’s mixture is the only cheapest one, and the spread ends on it, with its weights (right, <i>τ</i> = 0). Pick <i>cos 4θ</i> or the unequal wells for a tie.`;
    const e = Math.max(S.fit.err, 1e-16);
    $("cert").innerHTML = `here the fitted average point misses <i>m</i> by ${e < 1e-15 ? "less than " + pow10(-15) : "about " + pow10(Math.ceil(Math.log10(e)))}`;
  }
  $("wts-cap").addEventListener("click", (e) => {
    const b = e.target.closest("button[data-act]");
    if (!b) return;
    if (b.dataset.act === "centre") { S.back = { ...S.m }; setM(0, 0); }
    else if (b.dataset.act === "back" && S.back) { const m = S.back; S.back = null; setM(m.x, m.y); }
  });

  function drawAll() {
    if (!S.fit) return;
    const sm = samples();
    drawCirc(sm); drawUnr(sm); drawPrice(); drawWts(); drawReadout(); drawAtoms();
  }

  // ── theme ────────────────────────────────────────────────────────────────────────────────
  const themeBtn = $("theme");
  const isDark = () => { const t = document.documentElement.dataset.theme; return t ? t === "dark" : darkMQ.matches; };
  const syncTheme = () => { themeBtn.textContent = isDark() ? "Light" : "Dark"; request(); };
  themeBtn.addEventListener("click", () => { document.documentElement.dataset.theme = isDark() ? "light" : "dark"; syncTheme(); });
  darkMQ.addEventListener("change", syncTheme);

  const sizer = new ResizeObserver(() => request());
  for (const id of ["v-circ", "v-unr", "v-price", "v-wts"]) sizer.observe($(id));

  // ── start: cos²θ, m = 0.35 + 0.2i (the node's data), τ = 0.03: two bumps on a chord ─────────
  slider.value = S.lt;
  setExample("sq");
  setLt(S.lt);
  syncTheme();
  if (document.fonts) document.fonts.ready.then(request);
  // for the page's own screenshots and tests
  window.coolingPage = { setM, setLt, setExample, hover: setHov, pin: setPin, state: () => S, geom: () => ({ price: { ...pGeom }, wts: { ...wGeom, Y: undefined, colX: undefined } }) };
}
