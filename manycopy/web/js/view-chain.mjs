// view-chain.mjs: drawing and interaction for demo 9 (the infinite chain). No mathematics: every number
// comes from chain.mjs.
import { el, clear, size, path, linear, logScale, widthOf } from "./svg.mjs";
import { fx } from "./fmt.mjs";
import { pairs, windowEntropy } from "./chain.mjs";

const MMAX = 243;
const signed = (k) => (k < 0 ? "−" + -k : String(k));

export function initChain(root) {
  const $ = (id) => root.querySelector("#" + id);
  const st = { kind: "shell", win: "centred", m: +$("ch-m").value };
  const draw = () => {
    for (const [id, on] of [["ch-shell", st.kind === "shell"], ["ch-reflect", st.kind === "reflect"], ["ch-centred", st.win === "centred"], ["ch-onesided", st.win === "one-sided"]]) $(id).setAttribute("aria-pressed", String(on));
    $("ch-m-out").textContent = String(st.m);
    const w = windowEntropy(st.kind, st.win, st.m);
    drawLine($("v-chain").querySelector("svg"), st, w);
    drawDensity($("v-chain-plot").querySelector("svg"), st);
    $("ch-cap").innerHTML = `<b>Fig. 13</b>  Alice’s qubits on a line (site 1 is just right of the middle mark); each arc is a Bell pair, of a kind drawn at random; Bob’s qubits are all |0⟩. The window ${st.win === "centred" ? `[${signed(1 - st.m)}, ${st.m}]` : `[1, ${st.m}]`} cuts ${w.cuts} pairs (accent), so Alice’s entropy there is ${w.cuts} bits over ${w.length} sites: density ${fx(w.density, 3)}. Below: the density for every radius up to ${MMAX}; the ring is the window above. The cost of this state is 0, and the theorem bounds the least <i>upper</i> density: a single preparation may swing.`;
  };
  $("ch-shell").addEventListener("click", () => { st.kind = "shell"; draw(); });
  $("ch-reflect").addEventListener("click", () => { st.kind = "reflect"; draw(); });
  $("ch-centred").addEventListener("click", () => { st.win = "centred"; draw(); });
  $("ch-onesided").addEventListener("click", () => { st.win = "one-sided"; draw(); });
  $("ch-m").addEventListener("input", () => { st.m = +$("ch-m").value; draw(); });
  return draw;
}

function shownRadius(m) { let s = 1; while (3 * s - 1 < m) s *= 3; return Math.max(8, 3 * s - 1); }

function drawLine(svg, st, w) {
  const W = widthOf(svg), H = 150, x0 = 10, x1 = W - 10, base = H - 30;
  clear(size(svg, W, H));
  const R = shownRadius(st.m);
  const X = linear(-R + 0.5, R + 0.5, x0, x1);
  const [lo, hi] = st.win === "centred" ? [1 - st.m, st.m] : [1, st.m];
  el("rect", { x: X(lo - 0.5), y: 6, width: X(hi + 0.5) - X(lo - 0.5), height: base - 2, class: "acc-tint" }, svg);
  const hmax = base - 12;
  for (const [j, k] of pairs(st.kind, R)) {
    if (Math.abs(k) > R || Math.abs(j) > R + 1) continue;
    const a = X(j), b = X(k), mid = (a + b) / 2, h = Math.min(hmax, (b - a) * 0.55 + 4);
    const cut = (j >= lo && j <= hi) !== (k >= lo && k <= hi);
    el("path", { d: `M${a} ${base}C${a} ${base - h * 1.33},${b} ${base - h * 1.33},${b} ${base}`, class: cut ? "accline" : "axis" }, svg);
    void mid;
  }
  el("path", { d: `M${x0} ${base}H${x1}`, class: "leg" }, svg);
  if ((x1 - x0) / (2 * R) > 4) for (let j = -R + 1; j <= R; j++) el("circle", { cx: X(j), cy: base, r: 2, class: "dot" }, svg);
  el("path", { d: `M${X(0.5)} ${base - 6}V${base + 6}`, class: "leg" }, svg);
  el("text", { x: X(lo - 0.5), y: base + 18, "text-anchor": "middle", class: "small", text: signed(lo) }, svg);
  el("text", { x: X(hi + 0.5), y: base + 18, "text-anchor": "middle", class: "small", text: String(hi) }, svg);
  el("text", { x: x1, y: H - 1, "text-anchor": "end", class: "small", text: `sites ${signed(-R + 1)} … ${R}` }, svg);
  void w;
}

function drawDensity(svg, st) {
  const W = widthOf(svg), H = 184, x0 = 46, x1 = W - 18, y0 = 28, y1 = H - 38;
  clear(size(svg, W, H));
  const X = logScale(1, MMAX, x0, x1), Y = linear(0, 1, y1, y0);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [0, 0.5, 1]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: v === 0.5 ? "½" : String(v) }, svg); }
  for (const v of [1, 3, 9, 27, 81, 243]) { el("path", { d: `M${X(v)} ${y1}v4`, class: "axis" }, svg); el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: String(v) }, svg); }
  el("text", { x: x1, y: y1 + 31, "text-anchor": "end", class: "small", text: "window radius m (log scale)" }, svg);
  el("path", { d: `M${x0} ${Y(0.5)}H${x1}`, class: "rule" }, svg);
  const pts = [];
  for (let m = 1; m <= MMAX; m++) pts.push([X(m), Y(windowEntropy(st.kind, st.win, m).density)]);
  el("path", { d: path(pts), class: "leg" }, svg);
  el("text", { x: x1, y: 13, "text-anchor": "end", class: "ink small", text: "Alice’s entropy per site in the window" }, svg);
  el("circle", { cx: X(st.m), cy: Y(windowEntropy(st.kind, st.win, st.m).density), r: 5.5, class: "hollow" }, svg);
}
