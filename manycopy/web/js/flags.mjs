// flags.mjs: demo 10, the flag construction (mc-ladder Statement 5, mc-meanfield Statement 4).
// No drawing code.
//
// omega_p: with probability p prepare alpha, otherwise beta, and give Alice an orthogonal flag. Two copies
// show one of four flag words; reading the flags costs nothing (Statement 5), so
//   b_2(omega_p) = p^2 b_2(alpha) + (1 - p)^2 b_2(beta) + p (1 - p) Delta,
// with Delta = E_F(alpha) + E_F(beta) - E_F(alpha ⊗ beta). Savings are per site (per rung).
export function flagWords(p) {
  if (!(p >= 0 && p <= 1)) throw new RangeError("flagWords: p in [0, 1]");
  return [
    { word: "αα", prob: p * p, saves: "2 b₂(α) per block" },
    { word: "αβ", prob: p * (1 - p), saves: "Δ per block" },
    { word: "βα", prob: (1 - p) * p, saves: "Δ per block" },
    { word: "ββ", prob: (1 - p) * (1 - p), saves: "2 b₂(β) per block" },
  ];
}

// the two-copy binding per site, from the flag words (each block has two sites)
export function b2Flag(p, b2a, b2b, Delta) {
  const W = flagWords(p);
  return (W[0].prob * 2 * b2a + (W[1].prob + W[2].prob) * Delta + W[3].prob * 2 * b2b) / 2;
}

// the unconditional lower bound, in units of Delta: b_2 >= p (1 - p) Delta, largest (1/4) at p = 1/2
export function lowerBound(p) { return b2Flag(p, 0, 0, 1); }
