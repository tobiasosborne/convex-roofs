// view-meanfield.mjs: drawing and interaction for demos 3 and 4. No mathematics: every number comes
// from meanfield.mjs.
import { el, rich, clear, size, path, linear, logScale, widthOf } from "./svg.mjs";
import { fx, sig } from "./fmt.mjs";
import { pairPrices, GAP_FLOOR, GAP_ZERO, eightRung, compareWindow, tellingFour, windowWords } from "./meanfield.mjs";

// ── Demo 3 ─────────────────────────────────────────────────────────────────────────────────────────
const N_MIN = 2, N_MAX = 1024;
const ZERO = GAP_ZERO; // a gap at most this is an analytic zero (meanfield.mjs)
const nOf = (u) => Math.round(N_MIN * Math.pow(N_MAX / N_MIN, u));

export function initMeanfield(root) {
  const $ = (id) => root.querySelector("#" + id);
  const st = { J: -1, u: +$("mf-n").value, m: +$("mf-m").value };
  const draw = () => {
    const n = nOf(st.u);
    const P = pairPrices(st.J, st.m, n);
    $("mf-ferro").setAttribute("aria-pressed", String(st.J === -1));
    $("mf-anti").setAttribute("aria-pressed", String(st.J === 1));
    $("mf-n-out").textContent = String(n);
    $("mf-m-out").textContent = fx(st.m, 2);
    drawPrices($("v-mf-bars").querySelector("svg"), P);
    drawGap($("v-mf-plot").querySelector("svg"), st, n);
    const target = `the prescribed state <i>σ</i> = (<i>I</i> ${st.m < 0 ? "−" : "+"} ${fx(Math.abs(st.m), 2)}<i>Z</i>)/2`;
    const zero = P.gap <= ZERO;
    $("mf-cap").innerHTML = st.J === -1
      ? `<b>Fig. 4</b>  The ferromagnet at <i>n</i> = ${n}, with ${target}. A single power <i>σ</i><sup>⊗<i>n</i></sup> pays ${fx(P.single, 4)}. The mixture of “all up” with weight (1 + <i>m</i>)/2 = ${fx(P.parts[0].w, 3)} and “all down” with weight (1 − <i>m</i>)/2 = ${fx(P.parts[1].w, 3)} has average one-site state <i>σ</i> and pays ${fx(P.mixture, 4)}, the true minimum ${fx(P.exact, 4)} at every <i>n</i>. Below: the gap is zero (bottom row), under the proved bound.`
      : `<b>Fig. 4</b>  The antiferromagnet at <i>n</i> = ${n}, with ${target}. Here the single power <i>σ</i><sup>⊗<i>n</i></sup> is already the best mixture, ${fx(P.mixture, 4)}; the true minimum is ${fx(P.exact, 5)}, ${zero ? "the same: the gap is zero (bottom row)" : `lower by ${sig(P.gap, 3)}`}. Below: that gap at a sample of sizes <i>n</i> (dots; zero gaps on the bottom row) and the proved bound, of order 1/<i>n</i>.`;
  };
  $("mf-ferro").addEventListener("click", () => { st.J = -1; draw(); });
  $("mf-anti").addEventListener("click", () => { st.J = 1; draw(); });
  $("mf-n").addEventListener("input", () => { st.u = +$("mf-n").value; draw(); });
  $("mf-m").addEventListener("input", () => { st.m = +$("mf-m").value; draw(); });
  return draw;
}

function drawPrices(svg, P) {
  const W = widthOf(svg), narrow = W < 460, lab = narrow ? 118 : 190, x0 = lab + 10, x1 = W - 70;
  const rows = [
    { name: narrow ? "one power" : "one product power", v: P.single, cls: "f1" },
    { name: narrow ? "mixture of powers" : "best mixture of powers", v: P.mixture, cls: "f4" },
    { name: narrow ? "true minimum" : "true minimum, n sites", v: P.exact, cls: "accfill" },
  ];
  const H = 26 + rows.length * 34 + 26;
  clear(size(svg, W, H));
  const X = linear(-1, 1, x0, x1);
  rows.forEach((r, i) => {
    const y = 22 + i * 34;
    el("text", { x: lab, y: y + 5, "text-anchor": "end", class: "ink", text: r.name }, svg);
    const a = Math.min(X(0), X(r.v)), b = Math.max(X(0), X(r.v));
    el("rect", { x: a, y: y - 9, width: Math.max(1.5, b - a), height: 18, class: r.cls }, svg);
    el("text", { x: W - 4, y: y + 5, "text-anchor": "end", class: "serif ink", text: fx(r.v, 4) }, svg);
  });
  const yA = 22 + rows.length * 34 - 4;
  el("path", { d: `M${X(0)} 8V${yA}`, class: "axis" }, svg);
  el("path", { d: `M${x0} ${yA}H${x1}`, class: "axis" }, svg);
  for (const v of [-1, 0, 1]) el("text", { x: X(v), y: yA + 16, "text-anchor": "middle", class: "small", text: fx(v, 0) }, svg);
  el("text", { x: x1, y: yA + 30, "text-anchor": "end", class: "small", text: "energy per site" }, svg);
  svg.setAttribute("viewBox", `0 0 ${W} ${yA + 36}`);
}

// the gap against n on a log scale, with a separate row for gaps that are exactly zero (no log of 0)
function drawGap(svg, st, nNow) {
  const W = widthOf(svg), H = 236, x0 = 54, x1 = W - 24, y0 = 12, y1 = H - 66, yZ = H - 44;
  clear(size(svg, W, H));
  const X = logScale(N_MIN, N_MAX, x0, x1), Y = logScale(GAP_FLOOR, 2, y1, y0);
  el("path", { d: `M${x0} ${y0}V${y1}`, class: "axis" }, svg);
  el("path", { d: `M${x0} ${yZ + 10}H${x1}`, class: "axis" }, svg);
  el("path", { d: `M${x0} ${yZ}H${x1}`, class: "rule dashed" }, svg);
  el("text", { x: x0 - 7, y: yZ + 4, "text-anchor": "end", class: "small", text: "0" }, svg);
  for (const v of [1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1]) {
    el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg);
    rich(svg, x0 - 7, Y(v) + 4, v === 1 ? ["1"] : ["10", { t: `−${-Math.round(Math.log10(v))}`, sup: true }], { "text-anchor": "end", class: "small" });
  }
  for (const v of [2, 8, 32, 128, 512]) {
    el("path", { d: `M${X(v)} ${yZ + 10}v4`, class: "axis" }, svg);
    el("text", { x: X(v), y: yZ + 27, "text-anchor": "middle", class: "small", text: String(v) }, svg);
  }
  el("text", { x: x1, y: yZ + 41, "text-anchor": "end", class: "small", text: "sites n (a sample of sizes)" }, svg);
  const ns = [];
  for (let n = 2; n <= N_MAX; n = n < 32 ? n + 1 : Math.ceil(n * 1.12)) ns.push(n);
  const yOf = (g) => (g <= ZERO ? yZ : Y(Math.max(GAP_FLOOR, g)));
  const bound = ns.map((n) => [X(n), Y(Math.max(GAP_FLOOR, pairPrices(st.J, st.m, n).bound))]);
  el("path", { d: path(bound), class: "leg dashed" }, svg);
  el("text", { x: X(40), y: Y(pairPrices(st.J, st.m, 40).bound) - 8, class: "ink small", text: "proved bound" }, svg);
  for (const n of ns) el("circle", { cx: X(n), cy: yOf(pairPrices(st.J, st.m, n).gap), r: 2.2, class: "f4" }, svg);
  const g6 = pairPrices(st.J, st.m, 6).gap;
  const allZero = ns.every((n) => pairPrices(st.J, st.m, n).gap <= ZERO);
  if (allZero) el("text", { x: (x0 + x1) / 2, y: yZ - 8, "text-anchor": "middle", class: "t4 small", text: "true gap: 0 at every n of the sample" }, svg);
  else el("text", { x: X(6), y: g6 <= ZERO ? yZ - 8 : Y(g6) + 20, class: "t4 small", text: "true gap" }, svg);
  el("circle", { cx: X(nNow), cy: yOf(pairPrices(st.J, st.m, nNow).gap), r: 5, class: "hollow" }, svg);
  el("path", { d: `M${X(nNow)} ${y0}V${yZ + 10}`, class: "rule" }, svg);
}

// ── Demo 4 ─────────────────────────────────────────────────────────────────────────────────────────
export function initWindow(root) {
  const $ = (id) => root.querySelector("#" + id);
  const E = eightRung();
  const four = tellingFour(E);
  let sel = new Set([0, 1, 2]);
  const svg = $("v-window").querySelector("svg");
  const toggle = (j) => { sel.has(j) ? sel.delete(j) : sel.add(j); draw(); };
  const draw = () => {
    drawWindow(svg, E, sel, toggle);
    const C = compareWindow(E, [...sel]);
    const Ww = windowWords(E, [...sel]);
    const same = C.diff < 1e-12;
    const two = (a, b, d) => `<span class="pair"><span>upper ${fx(a, d)}</span><span>lower ${fx(b, d)}</span></span>`;
    $("win-read").innerHTML =
      `<div><dt>Rungs chosen</dt><dd class="val">${C.k}</dd></div>` +
      `<div><dt>Their state</dt><dd class="val ${same ? "" : "acc"}">${C.k === 0 ? "—" : same ? "the same" : "differs"}</dd></div>` +
      `<div><dt>Alice’s entropy</dt><dd class="val">${two(C.S[0], C.S[1], 3)}</dd></div>` +
      `<div><dt>Correlation <i>T</i></dt><dd class="val">${two(C.T[0], C.T[1], 3)}</dd></div>`;
    $("win-cap").innerHTML = `<b>Fig. 5</b>  Upper ladder: the code state. Lower ladder: the same after Hadamards on the rungs marked H. Tap rungs (or focus one and press Enter) to choose a window. ` +
      (C.k === 0 ? "" : same ? `On these ${C.k} rungs the two ladders are in the same state${C.product ? ", " + C.k + " independent fair bits" : ""}: no matrix entry differs by more than 10<sup>−15</sup>.` : `On these ${C.k} rungs the states differ: some matrix entry differs by ${fx(C.diff, 4)}.`) +
      (C.k === 4 && Ww.even && Ww.words.length === 8 ? ` The code shows only the ${Ww.words.length} words of even parity here (${Ww.words.join(", ")}), each ${Ww.counts[0]} times: a parity check of the code lives on these four rungs, so Alice’s entropy there is ${fx(C.S[0], 0)} in the upper ladder, against ${fx(C.S[1], 0)} in the lower.` : "");
    for (const [id, set] of [["win-3", [0, 1, 2]], ["win-4", four], ["win-all", [0, 1, 2, 3, 4, 5, 6, 7]], ["win-clear", []]]) {
      const on = set && set.length === sel.size && set.every((j) => sel.has(j));
      $(id).setAttribute("aria-pressed", String(on));
    }
  };
  $("win-3").addEventListener("click", () => { sel = new Set([0, 1, 2]); draw(); });
  $("win-4").addEventListener("click", () => { sel = new Set(four); draw(); });
  $("win-all").addEventListener("click", () => { sel = new Set([0, 1, 2, 3, 4, 5, 6, 7]); draw(); });
  $("win-clear").addEventListener("click", () => { sel = new Set(); draw(); });
  return draw;
}

function drawWindow(svg, E, sel, toggle) {
  const W = widthOf(svg), narrow = W < 460;
  const x0 = narrow ? 8 : 112, x1 = W - (narrow ? 8 : 112), H = narrow ? 270 : 236;
  clear(size(svg, W, H));
  const n = E.n, step = (x1 - x0) / n;
  const xs = Array.from({ length: n }, (_, j) => x0 + (j + 0.5) * step);
  const ladders = [{ y: narrow ? 44 : 36, name: "code state" }, { y: narrow ? 168 : 140, name: "after Hadamards" }];
  const h = 44;
  // window shading
  for (const j of sel) el("rect", { x: xs[j] - step / 2 + 2, y: ladders[0].y - 22, width: step - 4, height: ladders[1].y + h + 12 - (ladders[0].y - 22), class: "acc-tint" }, svg);
  const full = compareWindow(E, [...Array(n).keys()]);
  ladders.forEach((L, k) => {
    el("path", { d: `M${x0} ${L.y}H${x1}M${x0} ${L.y + h}H${x1}`, class: "leg" }, svg);
    xs.forEach((x) => {
      el("path", { d: `M${x} ${L.y}V${L.y + h}`, class: "rung" }, svg);
      el("circle", { cx: x, cy: L.y, r: 3.2, class: "dot" }, svg);
      el("circle", { cx: x, cy: L.y + h, r: 3.2, class: "dot" }, svg);
    });
    if (k === 1) for (const j of E.had) {
      el("rect", { x: xs[j] - 8, y: L.y + h / 2 - 9, width: 16, height: 18, class: "fpaper" }, svg);
      el("rect", { x: xs[j] - 8, y: L.y + h / 2 - 9, width: 16, height: 18, class: "axis" }, svg);
      el("text", { x: xs[j], y: L.y + h / 2 + 5, "text-anchor": "middle", class: "ink small", text: "H" }, svg);
    }
    const label = `${L.name}: all of Alice ${fx(full.S[k], 0)} bits`;
    if (narrow) el("text", { x: x0, y: L.y - 26 + (k ? 0 : 0), class: "ink small", text: label }, svg);
    else {
      el("text", { x: x0 - 12, y: L.y + 4, "text-anchor": "end", class: "ink small", text: "Alice" }, svg);
      el("text", { x: x0 - 12, y: L.y + h + 4, "text-anchor": "end", class: "ink small", text: "Bob" }, svg);
      el("text", { x: x1 + 12, y: L.y + h / 2 - 4, class: "ink small", text: L.name }, svg);
      el("text", { x: x1 + 12, y: L.y + h / 2 + 12, class: "small", text: `Alice: ${fx(full.S[k], 0)} bits` }, svg);
    }
  });
  xs.forEach((x, j) => {
    el("text", { x, y: ladders[1].y + h + 26, "text-anchor": "middle", class: sel.has(j) ? "acc small" : "small", text: String(j + 1) }, svg);
    const g = el("g", { tabindex: 0, role: "checkbox", "aria-checked": String(sel.has(j)), "aria-label": `rung ${j + 1}${E.had.includes(j) ? ", Hadamard in the lower ladder" : ""}` }, svg);
    el("rect", { x: x - step / 2, y: ladders[0].y - 22, width: step, height: ladders[1].y + h + 34 - (ladders[0].y - 22), class: "hit" }, g);
    g.addEventListener("click", () => toggle(j));
    g.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(j); refocus(svg, j); } });
  });
}

function refocus(svg, j) {
  const gs = svg.querySelectorAll("g[role=checkbox]");
  if (gs[j]) gs[j].focus();
}
