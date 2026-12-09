// cooling-app.mjs: the drawing and the interaction of "Cooling". All mathematics is in cooling.mjs
// (the spread at a temperature, the cold limit, the von Mises law) and roof.mjs (the roof and its
// plane, as on the first page); this file only asks them questions and draws the answers.
import { EXAMPLES, trigCost, buildHull, wrap, TAU } from "./roof.mjs";
import { costGrid, fitGibbs, densityAt, coldLimit, nearest, arcMasses, leadingGap, vonMises, WELLS } from "./cooling.mjs";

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
    hov: null,                // index of the contact pointed at
  };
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
    S.key = k;
    exList.querySelectorAll("button[data-k]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.k === k)));
    $("formula").innerHTML = FORMULA[k];
    S.cost = COSTS[k].make();
    S.G = costGrid(S.cost, 8192);
    S.Gs = costGrid(S.cost, 4096);
    S.hull = buildHull(S.cost, 360);
    solveState();
  }

  const slider = $("tslider");
  slider.addEventListener("input", () => { stopAnim(); setLt(+slider.value); });
  function setLt(lt) {
    S.lt = Math.max(LT_COLD, Math.min(LT_HOT, lt));
    slider.value = S.lt;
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
    for (const c of S.cold.contacts) if (c.t > TAU - 1e-9) c.t = 0;
    S.ts = S.cold.contacts.map((c) => c.t);
    S.idx = nearest(S.G, S.ts);
    S.idxS = nearest(S.Gs, S.ts);
    const R = S.cold.roof.value, out = [];
    let b = null;
    for (const lt of SWEEP) {
      const t = 10 ** lt, F = fitGibbs(S.Gs, x, y, t, b, 1e-9);
      b = F.b;
      out.push({ lt, tau: t, b: F.b, gapP: F.value - R, gapC: F.meanCost - R, masses: arcMasses(S.Gs, F.w, S.ts, S.idxS) });
    }
    S.sweep = out;
    if (S.hov != null && S.hov >= S.ts.length) S.hov = null;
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

  // ── plate 1: the spread on the circle (svg) ───────────────────────────────────────────────
  const circGeom = { cx: 0, cy: 0, R: 1 };
  const dotR = (w, rmax) => Math.max(2.6, rmax * Math.sqrt(w));
  const PCAP = 1000;
  function drawCirc(sm) {
    const box = $("v-circ"), W = box.clientWidth, H = box.clientHeight;
    const L = Math.max(24, Math.min(W, H) * 0.14), pad = L + 16, R = Math.max(40, Math.min(W, H) / 2 - pad), cx = W / 2, cy = H / 2;
    Object.assign(circGeom, { cx, cy, R });
    const xy = (t, r = 1) => [cx + R * r * Math.cos(t), cy - R * r * Math.sin(t)];
    const C = S.cold, mp = [cx + R * S.m.x, cy - R * S.m.y];
    let s = "";
    // the piece of the roof that m is in
    const used = C.contacts.filter((c) => c.w > 0 || c.hi > 0);
    if (C.tie || C.roof.atoms.length >= 3) {
      const poly = (C.tie ? C.contacts : C.roof.atoms).map((c) => xy(c.t)).sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx));
      s += `<polygon points="${poly.map((p) => p.join(",")).join(" ")}" fill="var(--accent-tint)" stroke="var(--accent)" stroke-width="1.2" stroke-linejoin="round"/>`;
    } else if (C.roof.atoms.length === 2) {
      const [a, b] = C.roof.atoms.map((A) => xy(A.t));
      s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--accent)" stroke-width="1.4"/>`;
    }
    // the spread: a band outward from the rim, length log(1 + p) on a fixed scale
    const len = (p) => L * Math.min(1, Math.log1p(p) / Math.log1p(PCAP));
    const outer = sm.map(({ th, p }) => xy(th, 1 + len(p) / R));
    const inner = sm.map(({ th }) => xy(th, 1)).reverse();
    s += `<path d="M${outer.map((p) => p.join(",")).join("L")}Z M${inner.map((p) => p.join(",")).join("L")}Z" fill="var(--ink)" fill-opacity="0.13" fill-rule="evenodd"/>`;
    s += `<path d="M${outer.map((p) => p.map((v) => v.toFixed(2)).join(",")).join("L")}Z" fill="none" stroke="var(--ink)" stroke-width="1" stroke-linejoin="round"/>`;
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="var(--ink)" stroke-width="1.2"/>`;
    for (let q = 0; q < 4; q++) {
      const t = (q * Math.PI) / 2, a = xy(t, 1), b = xy(t, 1 - 6 / R);
      s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--ink)" stroke-width="1"/>`;
    }
    // where the spread ends up: the contacts, sized by the weight cooling selects
    C.contacts.forEach((c, j) => {
      const p = xy(c.t), on = S.hov === j, r = c.w > 0 ? dotR(c.w, 9) : 3.4;
      s += c.w > 0 ? `<circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="var(--accent)" stroke="var(--paper)" stroke-width="1.4"/>`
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
    void used;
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
      if (e.pointerType !== "touch") hoverAngle(Math.atan2(-(e.clientY - el.getBoundingClientRect().top - circGeom.cy), e.clientX - el.getBoundingClientRect().left - circGeom.cx), Math.hypot(...toM(e)) > 0.75);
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
    let s = "";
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
    s += `<text x="${ml + 4}" y="${Y(1) - 5}" font-size="11">uniform</text>`;
    // the contacts
    S.cold.contacts.forEach((c, j) => {
      const x = X(c.t), on = S.hov === j;
      s += `<line x1="${x}" y1="${Y(0)}" x2="${x}" y2="${mt - 4}" stroke="${on ? "var(--accent)" : "var(--rule)"}" stroke-width="1"/>`;
      s += c.w > 0 ? `<circle cx="${x}" cy="${Y(0)}" r="${dotR(c.w, 6)}" fill="var(--accent)" stroke="var(--paper)" stroke-width="1.2"/>`
        : `<circle cx="${x}" cy="${Y(0)}" r="3" fill="var(--paper)" stroke="var(--accent)" stroke-width="1.2"/>`;
      s += `<text x="${x}" y="${mt - 8}" text-anchor="middle" font-size="11"${on ? ' style="fill:var(--accent)"' : ""}>${piFmt(c.t)}</text>`;
    });
    // infinitely hot: the von Mises law with the same mean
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

  // ── plates 3 and 4 share the temperature axis: hot at the left, cold at the right ──────────
  const tGeom = { ml: 0, pw: 1 };
  const tX = (lt, ml, pw) => ml + (pw * (LT_HOT - lt)) / (LT_HOT - LT_COLD);
  function tAxis(ml, pw, y0) {
    let s = `<line x1="${ml}" y1="${y0}" x2="${ml + pw}" y2="${y0}" stroke="var(--ink)" stroke-width="1"/>`;
    for (let e = LT_HOT; e >= LT_COLD; e--) {
      const x = tX(e, ml, pw);
      s += `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y0 + 5}" stroke="var(--ink)" stroke-width="1"/>`;
      s += `<text x="${x}" y="${y0 + 18}" text-anchor="middle" font-size="11">${pow10svg(e)}</text>`;
    }
    s += `<text class="serif" x="${ml - 12}" y="${y0 + 18}" text-anchor="end" font-size="12.5" font-style="italic">τ</text>`;
    return s;
  }
  function nowLine(ml, pw, y0, y1) {
    const x = tX(S.lt, ml, pw);
    return `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y1}" stroke="var(--ink-2)" stroke-width="1"/>`;
  }

  function drawPrice() {
    const box = $("v-price"), W = box.clientWidth, H = box.clientHeight;
    const ml = 46, mr = 64, mt = 18, mb = 30, pw = W - ml - mr, ph = H - mt - mb;
    Object.assign(tGeom, { ml, pw });
    const sw = S.sweep, H0 = S.cold.H, ok = S.cold.ok;
    const vals = sw.flatMap((r) => [r.gapP, r.gapC]).filter((v) => v > 0);
    const emin = Math.floor(Math.log10(Math.max(1e-12, Math.min(...vals)))), emax = Math.ceil(Math.log10(Math.max(...vals)));
    const Y = (v) => mt + ph * (1 - (Math.log10(Math.max(v, 10 ** emin)) - emin) / (emax - emin));
    let s = tAxis(ml, pw, mt + ph);
    for (let e = emin; e <= emax; e++) {
      const y = Y(10 ** e);
      s += `<line x1="${ml - 4}" y1="${y}" x2="${ml}" y2="${y}" stroke="var(--ink)" stroke-width="1"/>`;
      s += `<text x="${ml - 7}" y="${y + 4}" text-anchor="end" font-size="11">${pow10svg(e)}</text>`;
    }
    s += `<line x1="${ml}" y1="${mt}" x2="${ml}" y2="${mt + ph}" stroke="var(--ink)" stroke-width="1"/>`;
    const line = (key, from = 0) => sw.slice(from).filter((r) => r[key] > 0).map((r, n) => `${n ? "L" : "M"}${tX(r.lt, ml, pw).toFixed(1)},${Y(r[key]).toFixed(1)}`).join("");
    // the node's leading terms, where they make sense (small τ, positive)
    if (ok) {
      let d = "", n = 0;
      for (const r of sw) { if (r.tau > 0.05) continue; const v = leadingGap(r.tau, H0); if (v > 0) d += `${n++ ? "L" : "M"}${tX(r.lt, ml, pw).toFixed(1)},${Y(v).toFixed(1)}`; }
      s += `<path d="${d}" fill="none" stroke="var(--accent)" stroke-width="5" stroke-opacity="0.28" stroke-linecap="round" stroke-dasharray="1 9"/>`;
    }
    s += `<path d="${line("gapC")}" fill="none" stroke="var(--ink-2)" stroke-width="1.1"/>`;
    s += `<path d="${line("gapP")}" fill="none" stroke="var(--ink)" stroke-width="1.7"/>`;
    // labels at the cold end, on the lines
    const last = sw[sw.length - 1], xe = ml + pw + 6;
    let yP = Y(last.gapP), yC = Y(last.gapC);
    if (yC - yP < 26) yC = yP + 26;
    s += `<text x="${xe}" y="${yP + 4}" font-size="11.5" style="fill:var(--ink)">price</text>`;
    s += `<text x="${xe}" y="${yC - 2}" font-size="11.5">average</text><text x="${xe}" y="${yC + 11}" font-size="11.5">cost</text>`;
    if (ok) s += `<text x="${tX(-1.6, ml, pw)}" y="${Y(leadingGap(0.025, H0)) - 12}" font-size="11" style="fill:var(--accent)">the node’s leading terms</text>`;
    // now
    s += nowLine(ml, pw, mt, mt + ph);
    const nowP = S.fit.value - S.cold.roof.value, nowC = S.fit.meanCost - S.cold.roof.value, xn = tX(S.lt, ml, pw);
    if (nowP > 0) s += `<circle cx="${xn}" cy="${Y(nowP)}" r="3.6" fill="var(--ink)" stroke="var(--paper)" stroke-width="1.2"/>`;
    if (nowC > 0) s += `<circle cx="${xn}" cy="${Y(nowC)}" r="3" fill="var(--ink-2)" stroke="var(--paper)" stroke-width="1.2"/>`;
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
  }

  function drawWts() {
    const box = $("v-wts"), W = box.clientWidth, H = box.clientHeight;
    const ml = 40, mr = 92, mt = 18, mb = 30, pw = W - ml - mr, ph = H - mt - mb;
    const C = S.cold, sw = S.sweep, n = C.contacts.length;
    const top = Math.min(1, Math.max(0.5, ...C.contacts.map((c) => c.hi), ...sw.flatMap((r) => r.masses)) * 1.05);
    const Y = (v) => mt + ph * (1 - v / top);
    let s = tAxis(ml, pw, mt + ph);
    for (const v of [0, 0.25, 0.5, 0.75, 1].filter((v) => v <= top + 1e-9)) {
      s += `<line x1="${ml - 4}" y1="${Y(v)}" x2="${ml}" y2="${Y(v)}" stroke="var(--ink)" stroke-width="1"/>`;
      s += `<text x="${ml - 7}" y="${Y(v) + 4}" text-anchor="end" font-size="11">${v === 0 ? "0" : v.toFixed(2).replace(/0$/, "")}</text>`;
    }
    s += `<line x1="${ml}" y1="${mt}" x2="${ml}" y2="${mt + ph}" stroke="var(--ink)" stroke-width="1"/>`;
    // the cold end: τ → 0, the tie bars and the selected weights
    const xc = ml + pw + 16;
    s += `<text x="${xc}" y="${mt + ph + 18}" text-anchor="middle" font-size="11">0</text>`;
    s += `<line x1="${xc}" y1="${mt + ph}" x2="${xc}" y2="${mt + ph + 5}" stroke="var(--ink)" stroke-width="1"/>`;
    s += `<line x1="${ml + pw}" y1="${mt + ph}" x2="${xc}" y2="${mt + ph}" stroke="var(--ink)" stroke-width="1" stroke-dasharray="2 3"/>`;
    if (C.tie) {
      const seen = new Set();
      for (const c of C.contacts) {
        const k = `${c.lo.toFixed(4)}|${c.hi.toFixed(4)}`;
        if (seen.has(k)) continue;
        seen.add(k);
        s += `<line x1="${xc}" y1="${Y(c.lo)}" x2="${xc}" y2="${Y(c.hi)}" stroke="var(--accent-tint)" stroke-width="6" stroke-linecap="round"/>`;
        s += `<line x1="${xc}" y1="${Y(c.lo)}" x2="${xc}" y2="${Y(c.hi)}" stroke="var(--accent)" stroke-width="0.8"/>`;
      }
    }
    // lines: the probability near each contact, hot to cold
    const order = C.contacts.map((_, j) => j).sort((a, b) => (S.hov === a) - (S.hov === b));
    for (const j of order) {
      const on = S.hov === j;
      const d = sw.map((r, k) => `${k ? "L" : "M"}${tX(r.lt, ml, pw).toFixed(1)},${Y(r.masses[j]).toFixed(1)}`).join("");
      s += `<path d="${d}" fill="none" stroke="${on ? "var(--accent)" : "var(--ink)"}" stroke-width="${on ? 2 : 1.3}"/>`;
    }
    // labels at the cold end, nudged apart
    const labs = C.contacts.map((c, j) => ({ j, y: Y(c.w), c })).sort((a, b) => a.y - b.y);
    for (let k = 1; k < labs.length; k++) if (labs[k].y - labs[k - 1].y < 13) labs[k].y = labs[k - 1].y + 13;
    for (const L of labs) {
      const on = S.hov === L.j, c = L.c;
      s += `<circle cx="${xc}" cy="${Y(c.w)}" r="${c.w > 0 ? 3.6 : 3}" fill="${c.w > 0 ? "var(--accent)" : "var(--paper)"}" stroke="${c.w > 0 ? "var(--paper)" : "var(--accent)"}" stroke-width="1.2"/>`;
      s += `<text x="${xc + 9}" y="${L.y + 4}" font-size="11"${on ? ' style="fill:var(--accent)"' : ""}>${piFmt(c.t)}  ${wFmt(c.w)}</text>`;
    }
    // now
    s += nowLine(ml, pw, mt, mt + ph);
    const xn = tX(S.lt, ml, pw);
    S.masses.forEach((v, j) => { s += `<circle cx="${xn}" cy="${Y(v)}" r="3.2" fill="${S.hov === j ? "var(--accent)" : "var(--ink)"}" stroke="var(--paper)" stroke-width="1.2"/>`; });
    const svg = box.querySelector("svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = s;
    Object.assign(wGeom, { ml, pw, xc, Y, top });
  }
  const wGeom = { ml: 0, pw: 1 };
  // pointing in plates 3-4: set τ by a press or drag (mouse), or a tap (touch); hover a line in plate 4
  for (const id of ["v-price", "v-wts"]) {
    const el = $(id);
    let drag = null, tap = null;
    const ltAt = (e) => { const b = el.getBoundingClientRect(); return LT_HOT - ((e.clientX - b.left - tGeom.ml) / tGeom.pw) * (LT_HOT - LT_COLD); };
    el.addEventListener("pointerdown", (e) => {
      if (e.pointerType === "touch") { tap = { id: e.pointerId, x: e.clientX, y: e.clientY }; return; }
      el.setPointerCapture(e.pointerId); drag = e.pointerId; stopAnim(); setLt(ltAt(e));
    });
    el.addEventListener("pointermove", (e) => {
      if (drag === e.pointerId) { setLt(ltAt(e)); return; }
      if (id === "v-wts" && e.pointerType !== "touch") {
        const b = el.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top, lt = ltAt(e);
        if (x > wGeom.ml + wGeom.pw + 4) {           // the cold column: nearest selected weight
          let best = null, bd = 10;
          S.cold.contacts.forEach((c, j) => { const d = Math.abs(wGeom.Y(c.w) - y); if (d < bd) { bd = d; best = j; } });
          return setHov(best);
        }
        const r = S.sweep.reduce((p, q) => (Math.abs(q.lt - lt) < Math.abs(p.lt - lt) ? q : p));
        let best = null, bd = 10;
        r.masses.forEach((v, j) => { const d = Math.abs(wGeom.Y(v) - y); if (d < bd) { bd = d; best = j; } });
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

  // ── the readout and the captions ─────────────────────────────────────────────────────────
  function drawReadout() {
    const { x, y } = S.m, C = S.cold, R = C.roof.value;
    $("r-m").innerHTML = `<i>m</i> = ${cfmt(x, y, 3)}<span class="only-phone">, <i>τ</i> = ${tauFmt(S.lt)}</span>`;
    $("tval").innerHTML = `<i>τ</i> = ${tauFmt(S.lt)}`;
    $("r-roof").textContent = fmt(R, 4);
    $("r-price").innerHTML = `${fmt(S.fit.value, 4)} <span class="small">${fmt(S.fit.value - R, 4)} above</span>`;
    const used = C.contacts.filter((c) => c.w > 0);
    const list = used.map((c) => `${wFmt(c.w)} at ${piFmt(c.t)}`).join(", ");
    const cost = `Its average cost is ${fmt(S.fit.meanCost, 4)}, ${fmt(S.fit.meanCost - R, 4)} above the roof.`;
    $("r-note").innerHTML = C.tie
      ? `${cost} Cooled, it ends on all ${used.length} corners of the flat ${C.contacts.length === 4 ? "square" : "face"}: ${list}. At <i>τ</i> = 0 a whole family of mixtures ties; the temperature picks this one.`
      : `${cost} Cooled, it ends on the roof’s mixture, ${used.length === 1 ? "one pure state" : used.length === 2 ? "two pure states" : "three pure states"}: ${list}.`;
    $("wts-cap").innerHTML = C.tie
      ? `The probability near each corner (the nearest red dot) as the circle cools. Here the plane under the roof touches the cost at ${C.contacts.length} corners, more than a mixture needs: at <i>τ</i> = 0 every weight in the pale bars is part of a cheapest mixture. Cooling picks the dots, the most even weights once each corner counts as wide as its well: <b style="font-weight:400;font-style:italic">narrower wells win less</b>.`
      : `The probability near each red dot (whichever is nearest) as the circle cools. Here the roof’s mixture is the only cheapest one, and the spread ends on it, with its weights (right, <i>τ</i> = 0). Pick <i>cos 4θ</i> or the unequal wells for a tie.`;
    const e = Math.max(S.fit.err, 1e-16);
    $("cert").innerHTML = `here the fitted average point misses <i>m</i> by ${e < 1e-15 ? "less than " + pow10(-15) : "about " + pow10(Math.ceil(Math.log10(e)))}`;
  }

  function drawAll() {
    if (!S.fit) return;
    const sm = samples();
    drawCirc(sm); drawUnr(sm); drawPrice(); drawWts(); drawReadout();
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
  window.coolingPage = { setM, setLt, setExample, hover: setHov, state: () => S };
}
