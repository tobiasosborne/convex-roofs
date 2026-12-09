// bosons-costs.mjs: which N-boson operator the page "Bosons on a circle" uses for each example cost.
//
// A cost on the circle has many N-boson versions (nodes/rb-bosons.md, "Why the representative
// matters"); these are the ones of runs/rebit/rb-bosons/levels.json, so the page and the data compute
// the same levels. The coefficients repeat waves/wave-04-tasks/_numerics-spec.md; the test checks
// that each operator's value on every real condensate is the example's f(θ) (roof.mjs, EXAMPLES).
export const OPERATORS = {
  sq: { op: "zz" },
  c3: { op: "harm", a: [0, 0, 0, 1], b: [] },
  c4: { op: "harm", a: [0, 0, 0, 0, 1], b: [] },
  q4: { op: "harm", a: [0, 0.1, 0.4, 0.5, 0.6], b: [0, 0, 0.3, -0.2, 0.25] },
  ent: { op: "ent" },
};
