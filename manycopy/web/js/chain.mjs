// chain.mjs: demo 9, windows on an infinite ladder (mc-infinite, "A boundary can cost a full bit per
// site" and the shell pairing). No drawing code.
//
// Sites j in Z; radius r(j) = j for j >= 1 and 1 - j for j <= 0. Bob's qubits are all |0>; Alice's are
// paired, each pair in an independent uniformly random Bell vector, so every draw is pure, the mean is
// the product of (I/2) ⊗ |0><0| on every rung, and the cost is zero. Alice's entropy on a window is the
// number of pairs with exactly one end inside it (one bit each).
//   reflected: site j with site 1 - j (the same radius on the two sides);
//   shells:    on each side separately, for s = 3^k, radius s + i with radius 2s + i, 0 <= i < s.
// Windows: centred [1 - m, m] (length 2m) or one-sided [1, m] (length m).

export function partnerRadius(kind, r) {
  if (!(Number.isInteger(r) && r >= 1)) throw new RangeError("partnerRadius: r is a positive integer");
  if (kind === "reflect") return { side: "other", r };
  if (kind !== "shell") throw new RangeError("partnerRadius: kind is 'reflect' or 'shell'");
  let s = 1;
  while (3 * s - 1 < r) s *= 3;
  return { side: "same", r: r < 2 * s ? r + s : r - s };
}

// list the pairs among sites of radius <= R, as [j, k] with j < k (site indices in Z)
export function pairs(kind, R) {
  const site = (side, r) => (side > 0 ? r : 1 - r);
  const out = [];
  for (let r = 1; r <= R; r++) {
    for (const side of [1, -1]) {
      const p = partnerRadius(kind, r);
      const j = site(side, r);
      const k = p.side === "other" ? site(-side, p.r) : site(side, p.r);
      if (j < k) out.push([j, k]);
    }
  }
  return out;
}

// Alice's entropy on a window, by counting cut pairs directly
export function windowEntropy(kind, windowKind, m) {
  if (!(Number.isInteger(m) && m >= 1)) throw new RangeError("windowEntropy: m is a positive integer");
  const [lo, hi] = windowKind === "centred" ? [1 - m, m] : windowKind === "one-sided" ? [1, m] : (() => { throw new RangeError("windowKind"); })();
  const R = 3 * m + 3; // every partner of a site of radius <= m has radius < 3m + 3
  let cuts = 0;
  for (const [j, k] of pairs(kind, R)) {
    const a = j >= lo && j <= hi, b = k >= lo && k <= hi;
    if (a !== b) cuts++;
  }
  return { cuts, length: hi - lo + 1, density: cuts / (hi - lo + 1) };
}

// the closed form of mc-infinite for the shells: cuts per side min(m - s + 1, 3s - 1 - m) for s <= m < 3s
export function shellCutsPerSide(m) {
  let s = 1;
  while (3 * s - 1 < m) s *= 3;
  return Math.min(m - s + 1, 3 * s - 1 - m);
}
