// bosons-view.mjs: the parts of the page "Bosons on a circle" that decide what it says and how it reads
// input, with no drawing and no DOM, so that test/rebit/web/bosons.test.mjs can run them in Node.
//
//   stateKey   the key of a remembered level: the cost, N and the state's coordinates exactly as given
//              (no rounding: two different states never share an answer)
//   discPress  what a press in the disc of states does: inside the disc it moves m there, outside it
//              is ignored; only a drag of the ring clamps to the rim (as on page 1)
//   validSel   the selected diagonal of plate 2, checked against N (a stale selection never survives a
//              change of N)
//   diagonal   the entries of one diagonal of a matrix, in order
//   words      every sentence and label that depends on the cost, the state and the answer. The
//              entropy has its own: its N-boson rule (the yield per pair of rb-bosons Statement 9)
//              changes with N and is below the entropy even on a condensate, so the polynomial costs'
//              argument ("the bosons win only by matrices that are not constant along diagonals") is
//              not said of it.
//              At m = ±1 the pairs are |00⟩ or |11⟩, products: yield and entropy roof are both
//              zero (Statement 9, rb-formation), and the page says so instead of "below".
//   levelsPlan the scales of plate 3: every level at its true height, and an enlargement of the
//              crowded approach to the roof when it would otherwise be squeezed
//   zoomFactor how much the enlargement magnifies heights, from the two drawn plot heights
//   counts     the outcomes of the Z count in the experiment, with their probabilities
//
// The page inlines this file verbatim (rebit/web/build.mjs strips only the word `export`); it imports
// nothing: whether m is on the rim is the solver's own answer (levelAt(...).rim, bosons.mjs onRim).

const MINUS = "−";
// m = ±1 on the rim: Im m = sin θ is zero to the rim test's own tolerance (bosons.mjs RIM_TOL)
const PRODUCT_TOL = 1e-12;
export const fmt = (v, d = 4) => { const s = Math.abs(v).toFixed(d); return (v < 0 && +s !== 0 ? MINUS : "") + s; };
export const cfmt = (re, im, d = 3) => {
  const a = Math.abs(re) < 0.5 * 10 ** -d ? 0 : re, b = Math.abs(im) < 0.5 * 10 ** -d ? 0 : im;
  if (b === 0) return fmt(a, d);
  if (a === 0) return `${fmt(b, d)}<i>i</i>`;
  return `${fmt(a, d)} ${b < 0 ? MINUS : "+"} ${Math.abs(b).toFixed(d)}<i>i</i>`;
};
const wrapA = (t) => ((t % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
export const piFmt = (t) => { let u = Math.round((wrapA(t) / Math.PI) * 100) / 100; if (u >= 2) u = 0; return u === 0 ? "0" : u === 1 ? "π" : `${u.toFixed(2).replace(/0$/, "")}π`; };
const SUPD = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
// a short number for a strip cell: three significant figures, powers of ten above 10^4
export function shortNum(v) {
  if (Math.abs(v) < 5e-4) return "0";
  const a = Math.abs(v), sgn = v < 0 ? MINUS : "";
  if (a >= 1e4) { const e = Math.floor(Math.log10(a)), m = a / 10 ** e; return `${sgn}${m.toFixed(1)}·10${String(e).split("").map((c) => SUPD[c]).join("")}`; }
  const d = a >= 99.95 ? 0 : a >= 9.995 ? 1 : a >= 0.9995 ? 2 : 3;
  return sgn + a.toFixed(d);
}
export const shortC = (re, im) => {
  const r = Math.abs(re) < 5e-4 ? 0 : re, i = Math.abs(im) < 5e-4 ? 0 : im;
  if (i === 0) return shortNum(r);
  if (r === 0) return `${shortNum(i)}<i>i</i>`;
  return `${shortNum(r)}${i < 0 ? MINUS : "+"}${shortNum(Math.abs(i))}<i>i</i>`;
};

export const stateKey = (costId, N, x, y) => `${costId}#${N}#${x},${y}`;

// p = [x, y] in units of the disc's radius; onHandle: the press began on the ring around m.
// Returns the new m, or null to leave m where it is.
export function discPress(p, onHandle) {
  const r = Math.hypot(p[0], p[1]);
  if (!onHandle) return r <= 1 ? [p[0], p[1]] : null;
  return r > 1 ? [p[0] / r, p[1] / r] : [p[0], p[1]];
}
// a drag of the ring: clamps to the rim
export const discDrag = (p) => { const r = Math.hypot(p[0], p[1]); return r > 1 ? [p[0] / r, p[1] / r] : [p[0], p[1]]; };

// A selection of plate 2 is a diagonal d = l − j and a place t along it (t = min(j, l)).
export const cellOf = (j, l) => ({ d: l - j, t: Math.min(j, l) });
export const rowCol = (s) => ({ j: s.t + Math.max(0, -s.d), l: s.t + Math.max(0, s.d) });
export function validSel(s, N) {
  if (!s || !Number.isInteger(s.d) || !Number.isInteger(s.t)) return { d: 0, t: 0 };
  const d = Math.abs(s.d) <= N ? s.d : 0;
  return { d, t: Math.max(0, Math.min(N - Math.abs(d), s.t)) };
}
// the entries of diagonal d of a complex matrix {re, im} of size N + 1, as [{ j, l, re, im }]
export function diagonal(M, d) {
  const n = M.re.length, out = [];
  for (let t = 0; t + Math.abs(d) < n; t++) { const { j, l } = rowCol({ d, t }); out.push({ j, l, re: M.re[j][l], im: M.im[j][l] }); }
  return out;
}

// The outcomes of counting the bosons in |1⟩ (a Z measurement on each), from the populations p[b]:
// [{ b, p }] for every count with probability above 1e-6.
export const counts = (pop) => pop.map((p, b) => ({ b, p })).filter((o) => o.p > 1e-6);

// What the page says. ctx: { ent (the entropy cost), N, x, y (m), rim (the solver's answer),
// roof, level, key (the example, or null when edited), last (the example it was edited from) }.
export function words(ctx) {
  const { ent, N, x, y, rim, roof, level } = ctx;
  const gap = roof - level, r = Math.hypot(x, y), same = gap < 5e-7;
  const W = {};
  W.state = rim ? (piFmt(Math.atan2(y, x)) === "0" ? "<i>m</i> = 1, pure" : `<i>m</i> = e<sup><i>i</i>·${piFmt(Math.atan2(y, x))}</sup>, pure`)
    : r >= 0.9995 ? (piFmt(Math.atan2(y, x)) === "0" ? `<i>m</i> = ${r.toFixed(4)}` : `<i>m</i> = ${r.toFixed(4)} e<sup><i>i</i>·${piFmt(Math.atan2(y, x))}</sup>`)
      : `<i>m</i> = ${cfmt(x, y, 3)}`;
  W.roofLabel = ent ? "Entropy roof" : "Roof";
  W.levelLabel = ent ? "Yield per pair" : "Level";
  W.roofShort = ent ? "entropy roof" : "roof";
  W.levelShort = ent ? "yield per pair" : "level";
  W.levTitle = ent ? "The yield per pair rises toward the entropy roof" : "The level rises to the roof";
  W.levCaption = ent
    ? `The least yield per pair at <i>m</i> for every <i>N</i>, drawn against 1/<i>N</i>, so that infinitely many pairs sit at the left edge; the red line is the entropy roof. Statement 9 of <i>rb-bosons</i> proves that the yield approaches it, within a bound of order (log <i>N</i>)/<i>N</i>, and that it never falls from <i>N</i> to 2<i>N</i>, 3<i>N</i>, …; between neighbouring <i>N</i> the dots are computed values. Click or tap a dot to choose its <i>N</i>.`
    : `The bosons’ least cost at <i>m</i> for every <i>N</i>, drawn against 1/<i>N</i>, so that infinitely many bosons sit at the left edge. The red line is the roof. Adding a boson can only raise the level: the state of <i>N</i> + 1 bosons, with one forgotten, is a state of <i>N</i>. Click or tap a dot to choose its <i>N</i>.`;
  W.subG = ent ? "The state of <i>N</i> pairs with this <i>m</i> and the least yield per pair." : "The least cost of <i>N</i> bosons with this <i>m</i>: the level.";
  W.subT = ent ? "The same <i>m</i>, the entropy roof: constant along every diagonal." : "The same <i>m</i>, the roof: constant along every diagonal.";

  if (!ent) {
    W.save = rim ? "On the rim the only preparation is the condensate: level and roof agree."
      : same ? "The bosons can do no better than the condensates here."
        : `The bosons pay ${fmt(gap, 4)} less than any mixture of condensates.`;
    W.matnote = rim ? "On the rim only one state has this <i>m</i>: the condensate itself. The two matrices are the same, and so are level and roof."
      : same ? "Here the bosons can do no better than a mixture of condensates: the level is the roof."
        : `The bosons’ matrix is not constant along its diagonals, and that is how they pay ${fmt(gap, 4)} less: along some diagonal its numbers change, while the mixture repeats one number all along each.`;
  } else if (rim && Math.abs(y) < PRODUCT_TOL) {
    // m = 1 or −1: every pair is |00⟩ or |11⟩, a product state (sin θ = Im m = 0)
    const ket = x > 0 ? "|00⟩" : "|11⟩";
    W.save = `Every pair is ${ket}, a product state: there is no entanglement to extract. Yield per pair and entropy roof are both zero, at every <i>N</i> (Statement 9).`;
    W.matnote = `On the rim only one preparation has this <i>m</i>: the condensate, drawn twice, ${N} copies of the product pair ${ket}. The matrices agree, and yield per pair and entropy roof are both zero.`;
  } else if (rim && fmt(roof, 4) === fmt(level, 4)) {
    // near m = ±1 on the rim: a little entanglement, and yield and roof the same to the digits shown
    W.save = `The only preparation is the condensate itself. Its entanglement, ${fmt(roof, 4)} bits per pair, and the yield of ${N} copies per pair agree to the four places shown.`;
    W.matnote = `On the rim only one preparation has this <i>m</i>: the condensate, drawn twice. The matrices agree; this close to the product pairs |00⟩ and |11⟩ the yield per pair and the entropy roof agree to four places.`;
  } else {
    W.save = rim ? `The only preparation is the condensate itself. Its entanglement is ${fmt(roof, 4)} bits per pair, but ${N} copies yield only ${fmt(level, 4)} per pair: the gap is the finite number of copies.`
      : same ? "Here the least yield per pair is the entropy roof."
        : `The least yield per pair at <i>N</i> = ${N} is ${fmt(gap, 4)} below the entropy roof.`;
    W.matnote = rim ? `On the rim only one preparation has this <i>m</i>: the condensate, drawn twice. The matrices agree, and still the yield per pair, ${fmt(level, 4)}, is below the entropy roof, ${fmt(roof, 4)}. That gap is not the shape of a matrix: the entropy is measured on the pairs by a rule that changes with <i>N</i>, and ${N} copies of one entangled pair yield less than ${N} times its entanglement.`
      : same ? "Both are zero here: on the line <i>x</i> = 0 a mixture of |00⟩ and |11⟩ holds no entanglement."
        : `For the entropy the gap has two sources: the pairs’ matrix need not be constant along its diagonals, and at finite <i>N</i> even one condensate yields less than its entanglement. Statement 9 bounds the two together by a term of order (log <i>N</i>)/<i>N</i>.`;
  }
  return W;
}

// Rail notes: the cost on the circle, and the rule that measures it on the bosons.
export function opNote(key, degree) {
  if (key === "ent") return "Here a boson is a pair of qubits held by Alice and Bob, |0⟩ = |00⟩ and |1⟩ = |11⟩, so the state at <i>θ</i> is the pair cos(<i>θ</i>/2)|00⟩ + sin(<i>θ</i>/2)|11⟩, with entanglement <i>f</i>(<i>θ</i>) bits: none at <i>θ</i> = 0 and π, where it is the product |00⟩ or |11⟩. The cost of <i>N</i> pairs is the entanglement Alice can extract from them by measuring the symmetry type of her <i>N</i> qubits, per pair (<i>rb-bosons</i>, Statement 9): a different rule at each <i>N</i>, never more than <i>f</i>(<i>θ</i>) on a condensate and at small <i>N</i> much less.";
  if (key === "sq") return "On the bosons: <i>Z</i>⊗<i>Z</i>, averaged over pairs; on a condensate it is cos²<i>θ</i>.";
  return `On the bosons: the operator that reads frequency <i>d</i> off diagonal <i>d</i> of <i>G</i>, averaged over sets of ${degree}; on a condensate it is <i>f</i>(<i>θ</i>). Needs ${degree} bosons.`;
}
export function coefNote(key, lastLabel) {
  if (key === "ent") return "The entropy is not a polynomial: these sliders are its terms up to 4<i>θ</i>. Moving one replaces the entropy by that polynomial, and the yield per pair by the operator that reads each frequency off its diagonal.";
  if (key === "sq") return "Moving a slider changes two things at once: the function on the circle, and the rule that measures it on the bosons, from <i>Z</i>⊗<i>Z</i> to the operator that reads each frequency off its diagonal. Both change the level.";
  if (key === null) return `Your own cost, edited from ${lastLabel}. The bosons now measure it by the operator that reads each frequency off its diagonal. Pick an example above to go back.`;
  return "Moving a slider changes the function on the circle; the bosons keep measuring it by the operator that reads each frequency off its diagonal.";
}

// Plate 3's scales. series[N] = level (or undefined while computing), lo = the fewest bosons.
// Returns { ymin, ymax, zoom } with every computed level and the roof inside [ymin, ymax]; zoom (or
// null) = { from, ymin, ymax } enlarges N >= from when those levels would fill less than a
// quarter of the main plot's height.
export function levelsPlan(series, lo, roof, nmax) {
  const vals = [];
  for (let N = lo; N <= nmax; N++) if (series[N] != null) vals.push(series[N]);
  const low = Math.min(roof, ...vals), high = Math.max(roof, ...vals);
  let span = high - low;
  if (span < 1e-6) { const h = 0.05 * Math.max(1, Math.abs(roof)); return { ymin: roof - h, ymax: roof + h, zoom: null }; }
  const ymin = low - 0.06 * span, ymax = high + 0.1 * span;
  span = ymax - ymin;
  let zoom = null;
  const from = Math.max(lo + 2, 8);
  if (from <= nmax - 4) {
    const zv = [];
    for (let N = from; N <= nmax; N++) if (series[N] != null) zv.push(series[N]);
    if (zv.length) {
      const zl = Math.min(roof, ...zv), zh = Math.max(roof, ...zv), zs = Math.max(zh - zl, 1e-9);
      if (zs < 0.25 * span) zoom = { from, ymin: zl - 0.12 * zs, ymax: zh + 0.18 * zs };
    }
  }
  return { ymin, ymax, zoom };
}

// The enlargement of heights in plate 3's second panel: pixels per unit there over pixels per unit in
// the main panel, from the two plot heights as drawn (they differ on a phone), and its label.
export const zoomFactor = (plan, mainHeight, zoomHeight) =>
  (zoomHeight / (plan.zoom.ymax - plan.zoom.ymin)) / (mainHeight / (plan.ymax - plan.ymin));
export const zoomLabel = (f) => (f >= 10 ? String(Math.round(f)) : f.toFixed(1));
