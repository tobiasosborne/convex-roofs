// view-chain.mjs: drawing and interaction for demo 9 (the infinite chain). No mathematics: every number
// comes from chain.mjs.
import { el, rich, clear, size, path, linear, logScale, widthOf } from "./svg.mjs";
import { fx } from "./fmt.mjs";
import { pairs, windowEntropy, prepAtoms, prepMean, drawBlocks, drawDensities } from "./chain.mjs";
import { Fhouse } from "./num.mjs";
import { chord } from "./ladder.mjs";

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
    $("ch-cap").innerHTML = `<b>Fig. 13</b>  Alice’s qubits on a line (site 1 is just right of the middle mark); each arc is a Bell pair, of a kind drawn at random; Bob’s qubits are all |0⟩. The window ${st.win === "centred" ? `[${signed(1 - st.m)}, ${st.m}]` : `[1, ${st.m}]`} cuts ${w.cuts} pairs (accent), so Alice’s entropy there is ${w.cuts} bits over ${w.length} sites: density ${fx(w.density, 3)}. Below: the density for every radius up to ${MMAX}; the ring is the window above.${st.kind === "shell" && st.win === "centred" ? ` In the shell from ${shellStart(st.m)} the density peaks at ${shellStart(st.m)}/${2 * shellStart(st.m) - 1} (radius ${2 * shellStart(st.m) - 1}) and is 0 at radius ${3 * shellStart(st.m) - 1}.` : ""} The cost of this state is 0, and the theorem bounds the least <i>upper</i> density: a single preparation may swing.`;
  };
  $("ch-shell").addEventListener("click", () => { st.kind = "shell"; draw(); });
  $("ch-reflect").addEventListener("click", () => { st.kind = "reflect"; draw(); });
  $("ch-centred").addEventListener("click", () => { st.win = "centred"; draw(); });
  $("ch-onesided").addEventListener("click", () => { st.win = "one-sided"; draw(); });
  $("ch-m").addEventListener("input", () => { st.m = +$("ch-m").value; draw(); });
  const drawPrep = initPrep(root);
  return () => { draw(); drawPrep(); };
}

function shellStart(m) { let s = 1; while (3 * s - 1 < m) s *= 3; return s; }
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

// ── preparations of the house chain at s = 0.6 ───────────────────────────────────────────────────────
const S_PREP = 0.6, T_DIAL = Math.PI / 4, L_PREP = 240, DRAWS = 5;
// what each preparation draws, with its probabilities A from chain.mjs (fixed settings, not the live §1 dial)
const PREP = {
  chord: { by: "chord draws", what: (A) => `each rung the chord ray <i>u</i> or <i>v</i> of §1, with probabilities ${fx(A[0].w, 1)} and ${fx(A[1].w, 1)}` },
  bell: { by: "Bell-sign draws", what: (A) => `each rung Φ<sup>+</sup> with probability (1 + <i>s</i>)/2 = ${fx(A[0].w, 1)} or Φ<sup>−</sup> with probability (1 − <i>s</i>)/2 = ${fx(A[1].w, 1)}` },
  dial: { by: "dialled pairs", what: (A) => `rungs 1–2, 3–4, … each one of the four two-rung atoms of the §1 dial at <i>s</i> = 0.6, <i>t</i> = π/4, with respective probabilities ${A.map((a) => fx(a.w, 2)).join(", ")}` },
};
function initPrep(root) {
  const $ = (id) => root.querySelector("#" + id);
  const st = { kind: "chord", seed: 1 };
  const draw = () => {
    for (const k of Object.keys(PREP)) $("pr-" + k).setAttribute("aria-pressed", String(st.kind === k));
    const runs = Array.from({ length: DRAWS }, (_, i) => {
      const blocks = drawBlocks(st.kind, S_PREP, T_DIAL, L_PREP, 1000 * st.seed + i);
      return { blocks, dens: drawDensities(st.kind, S_PREP, T_DIAL, blocks, L_PREP) };
    });
    const ec = Fhouse(S_PREP), mean = prepMean(st.kind, S_PREP, T_DIAL);
    drawStrip($("v-prep-strip").querySelector("svg"), st.kind, runs[0].blocks);
    drawPrepPlot($("v-prep").querySelector("svg"), runs, mean, ec);
    const last = runs[0].dens[L_PREP - 1];
    $("pr-read").innerHTML =
      `<div><dt>Cost <i>E</i><sub>C</sub> = <i>F</i>(0.6)</dt><dd class="val acc">${fx(ec, 4)}</dd></div>` +
      `<div><dt>This preparation, mean per rung</dt><dd class="val">${fx(mean, 4)}</dd></div>` +
      `<div><dt>This draw, first ${L_PREP} rungs</dt><dd class="val">${fx(last, 4)}</dd></div>`;
    const P = PREP[st.kind], A = prepAtoms(st.kind, S_PREP, T_DIAL).atoms;
    const flat = A.every((a) => Math.abs(a.cost - ec) < 1e-12), w0 = chord(S_PREP).u[0] ** 2;
    $("pr-cap").innerHTML = `<b>Fig. 13b</b>  The house state at <i>s</i> = 0.6 on every rung, prepared by ${P.by}: ${P.what(A)}. Every preparation here has the same average, <i>ρ<sub>s</sub></i> on each rung independently. Above: the first rungs of one draw. Below: Alice’s entropy per rung on the first <i>m</i> rungs, for ${DRAWS} draws (the first drawn heavier, the others thin); dashed, the preparation’s mean ${fx(mean, 4)}, which almost every draw approaches; accent, the cost ${fx(ec, 4)}. ${flat ? `Each chord ray has Schmidt weights ${fx(w0, 1)} and ${fx(1 - w0, 1)}, so entropy exactly <i>F</i>(0.6): every draw, the mean and the cost lie on one line. On the house support formation is additive at every block length, <i>F<sub>n</sub></i> = <i>n</i> <i>F</i>(<i>s</i>) (<span class="nd">mc-ladder</span>, Statement 9), so the cost is <i>F</i>(0.6), and independent chord draws attain the least density: a minimiser.` : `This preparation pays ${fx(mean - ec, 4)} per rung more than the least.`}`;
  };
  for (const k of Object.keys(PREP)) $("pr-" + k).addEventListener("click", () => { st.kind = k; draw(); });
  $("pr-again").addEventListener("click", () => { st.seed += 1; draw(); });
  return draw;
}

function drawStrip(svg, kind, blocks) {
  const W = widthOf(svg), H = 92, x0 = 12, x1 = W - 12;
  clear(size(svg, W, H));
  const P = prepAtoms(kind, S_PREP, T_DIAL);
  const n = Math.max(8, Math.min(24, Math.floor((x1 - x0) / 26) & ~1));
  const step = (x1 - x0) / n, yA = 30, yB = 66;
  el("path", { d: `M${x0} ${yA}H${x1}M${x0} ${yB}H${x1}`, class: "leg" }, svg);
  for (let j = 0; j < n; j++) {
    const x = x0 + (j + 0.5) * step, k = Math.floor(j / P.block), a = P.atoms[blocks[k]];
    el("path", { d: `M${x} ${yA}V${yB}`, class: "rung" }, svg);
    el("circle", { cx: x, cy: yA, r: 2.8, class: "dot" }, svg);
    el("circle", { cx: x, cy: yB, r: 2.8, class: "dot" }, svg);
    if (j % P.block === 0) {
      const xm = P.block === 2 ? x + step / 2 : x;
      el("text", { x: xm, y: yA - 10, "text-anchor": "middle", class: "serif small ink", text: a.label }, svg);
      if (P.block === 2 && a.entangled) {
        const mid = (yA + yB) / 2;
        el("path", { d: `M${x} ${mid}C${x + 6} ${mid - 14},${x + step - 6} ${mid - 14},${x + step} ${mid}`, class: "c3" }, svg);
      }
    }
  }
  el("text", { x: x1, y: H - 4, "text-anchor": "end", class: "small", text: kind === "dial" ? "Number = pair drawn. Arc = entangled rungs." : "the atom drawn on each rung" }, svg);
}

function drawPrepPlot(svg, runs, mean, ec) {
  const W = widthOf(svg), H = 200, x0 = 46, x1 = W - 16, y0 = 14, y1 = H - 40;
  clear(size(svg, W, H));
  const X = logScale(1, L_PREP, x0, x1), Y = linear(0, 1.1, y1, y0);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [0, 0.5, 1]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: fx(v, 1) }, svg); }
  for (const v of [1, 10, 100, L_PREP]) { el("path", { d: `M${X(v)} ${y1}v4`, class: "axis" }, svg); el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: String(v) }, svg); }
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "rungs m in the window (log scale)" }, svg);
  el("path", { d: `M${x0} ${Y(mean)}H${x1}`, class: "leg dashed" }, svg);
  runs.slice().reverse().forEach((r, i) => {
    const first = i === runs.length - 1;
    el("path", { d: path(r.dens.map((v, m) => [X(m + 1), Y(v)])), class: first ? "leg" : "axis", "stroke-width": first ? 1.6 : 0.8 }, svg);
  });
  // the cost last, so that it stays visible where a minimiser's draws lie on it
  el("path", { d: `M${x0} ${Y(ec)}H${x1}`, class: "accline" }, svg);
  rich(svg, x1 - 4, Y(ec) + 16, ["cost ", { t: "E", it: true }, { t: "C", sub: true }], { "text-anchor": "end", class: "acc small" });
  el("text", { x: x0 + 6, y: y0 + 4, class: "small", text: "Alice’s entropy per rung" }, svg);
  // the mean's label last, so that its halo keeps it readable over the draws
  if (Math.abs(mean - ec) > 0.03) el("text", { x: x1 - 4, y: Y(mean) - 9, "text-anchor": "end", class: "ink small", text: "mean of this preparation" }, svg);
}
