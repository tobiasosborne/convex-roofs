# Algorithm 1, prover round 5: from one pure state with noise to what users bring

Advisor's brief (Claude Fable 5.2), 2026-12-10. `nodes/al-copies.md` (round 4) is with its
reviewers (F: Statements 1–5; G: Statements 6–10); do not change it until they report. This round
is a new node, **`nodes/al-noise.md`** (code `src/al-noise/`, tests `test/al-noise/`, runs
`runs/al-noise/`), depending on `al-copies` and `al-lower`.

Where `d = 20` stands (gold: width ≤ 0.05 bit or 2 %; silver: ≤ 0.2 bit or 10 %): rotated symmetric
states and a neighbourhood of them, gold to silver; random states of rank ≤ 8 gold, rank ≤ 16
silver; **one random pure state with 1 %, 5 %, 20 % white noise: gold** (Statement 9 of
`al-copies`: a rank-one field whose price over all pure states reduces to the Schmidt
probabilities). Open: random rank 32 and above, and the generic full-rank draw, whose interval is
now `[0.0389, 0.5567]` (the coder grew the ensemble to 10 457 atoms; the upper end is settling
near 0.55, the solver's unproved estimate is 0.53; so there the whole gap is the lower end).

The states people will bring to a package are mostly of one kind: **a few dominant components
and a full-rank remainder** (an experimental target state with noise, a thermal state at low
temperature, a ground space with a small admixture). Statement 9 handles one component with white
noise. Generalise it, in this order:

1. **Several dominant components.** A field of rank `k` on the dominant subspace: by `al-lower`,
   Statement 5, `e(cI + BB†) = −c + min over unit u of e(|Bu⟩⟨Bu|)`, and each inner price is a
   Schmidt problem in `d − 1` variables (Statement 9's enclosure). The outer minimum is over a
   sphere of `2(k − 1)` real dimensions: enclose it (a net with a Lipschitz bound, the cap tree
   of `al-lower` Statement 14, or something better: is the inner price concave or otherwise
   structured in `u`?). Or: price the polynomial of `al-copies` on the dominant subspace and
   extend the field to the full space (Statement 8's linear extension and its hypothesis). Decide
   which is right, prove it, and run: random states of rank `k = 2, 3, 4, 8` at `d = 20` mixed
   with 1 %, 5 %, 20 % white noise. Target: gold.
2. **Noise that is not white.** Replace `I/d²` by an arbitrary full-rank remainder (a random
   full-rank state, a product state, local depolarising or dephasing noise applied to the pure
   state, which is what experiments have). The lower end only needs `⟨ξ|ρ|ξ⟩` and the same
   conjugate; the upper end needs a preparation that uses the noise that is there (Statement 9's
   twirled product preparations used white noise specifically: what replaces them?). Run the
   same ladder with local depolarising noise of strength 1 %, 5 %, 20 % on each side.
3. **Thermal states.** `ρ = e^{−βH}/Z` for a random two-body `H` on `20 × 20`, at temperatures
   where the ground state has weight 0.99, 0.9, 0.5, 0.1. Where does gold end, and what takes
   over (at high temperature the state is separable or nearly so: which certificate shows an
   upper end near zero, and is zero provable there, e.g. by the separable ball around the
   identity)?
4. **The upper end near separability.** For weakly entangled full-rank states the atoms are
   nearly product and the ensemble needs many of them (the generic draw needed 10⁴). Is there a
   structured preparation, in the spirit of your twirled products, that uses the separable part
   of the state explicitly: write `ρ = (1 − s) σ_sep + s ρ'` with as much separable weight as can
   be found (the best separable approximation), then `E_F(ρ) ≤ s·U(ρ')`? How good is that on the
   generic draw compared with 0.557, and how fast?
5. **One paragraph of plain assessment for the user:** for which states of two 20-level systems
   can a package promise gold today, silver, or only a wide interval; and the single most
   valuable missing theorem.

House rules as before (plain language, self-contained, proved / cited / measured kept apart;
"validated in binary64 under the stated rounding model" for floating-point intervals; lower ends
rounded down and upper ends up; "Is this the natural form?"; "For the coder, now"). No commits;
one run at a time within `bin/light` unless a run needs more.
