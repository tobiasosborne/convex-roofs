# Task: Efetov's supersymmetry method for the many-copy minimum (Opus, exploration)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06-report.md`,
`NORTHSTAR.md` (the user's bar), `nodes/mc-largen.md` (accepted; Statements 1–4, 7 and 11 above
all), `reviews/mc-largen-r2.md`, `explore/large-n/predictions.md` (the first large-N exploration:
replicas, the planar limit, Page's curve; it did not use the method of this task), and
`nodes/mc-ladder.md` Statement 3a (the plane criterion).

## Why this task exists

Wave 6 closed with one statement that meets the user's bar ("an application of rigorous large-N
theory that delivers a nontrivial statement about `E_C`"): almost-sure bounds on `E_C` of the
flat state on a Haar-random subspace. It left open whether such states bind at all at a fixed
rank fraction (`mc-largen` Statement 11). The advisor had written that `E_C` "is a minimum over
preparations with a product target, closer to a ground-state problem in a disordered system than
to a Page curve". The user, 2026-12-11:

> erm, did we try the susy method? that is tailor made for such probs

> yea, efetov

We did not. **Your job: say what Efetov's supersymmetry method (averaging a resolvent over the
disorder by a superintegral, without replicas; the nonlinear sigma model; its zero mode and its
massive modes) computes for the many-copy problem on a random support, derive predictions from
it, test them on a laptop, and name the statement a prover should attack, with the rigorous
theorems it would rest on.** Everything is heuristic unless proved, and marked so: "prediction
(heuristic)", "tested numerically (sizes, seeds, tolerance)", "refuted", "proved (where)". A
prediction that fails its test is a result.

## Setting

`V ⊂ A ⊗ B`, `dim A = k` fixed, `dim B = m → ∞`, `dim V = D = t·k·m` with `t` fixed; `W` the
Haar-random isometry onto `V`, `P_V = W W†`. The flat state is `P_V / D`. `m_n(V)` is the minimum
entanglement entropy (bits, Alice against Bob) of a unit vector in the `n`-copy support; `F_n` is
the formation of the `n`-copy flat state; `E_C = lim F_n / n`. The `n`-copy support is `V^{⊗n}`;
the conjugate pair `V ⊗ V̄` is the setting of Hayden–Winter and Hastings.

## Leads from the advisor (written in one sitting, unreviewed; each may be false, and if one is, say so with the counterexample)

**L1. The Legendre form turns the entropy minimum into a ground-state energy.** For a density
matrix `σ` on Alice's side, `S(σ) = min_K [ Tr σK + log₂ Tr 2^{−K} ]` over Hermitian `K`, with
the minimum at `K = −log₂ σ`. Hence

    m_n(V) = min_K [ λ_min( T_K ) + log₂ Tr 2^{−K} ],     T_K = (W^{⊗n})† (K ⊗ 1) W^{⊗n},

`K` ranging over Hermitian matrices on Alice's `n` sites, a set of fixed dimension. For each `K`
the first term is the ground-state energy of a random Hamiltonian, which is what Efetov's method
is for (density of states, its edge, isolated levels). At one copy `T_K` is the compression of
`K ⊗ 1` by a projection that is free from it in the limit, and the formula should reproduce
Belinschi–Collins–Nechita (the node's `L_k(a)`): check this first; it calibrates everything.

**L2. Formation of the flat state in the same language.** By the duality behind the plane
criterion, and L1 applied vector by vector,

    F_n = max { tr H :  H Hermitian on the n-copy support,  H ≤ T_K + log₂ Tr 2^{−K} · 1  for all K },

`tr` the normalised trace. Scalar `H` gives `m_n`. Sums of one-site `H` tested against sums of
one-site `K` give mean field; binding is the failure of the one-site optimum against entangled
`K`. So `E_F(flat_V) − m_1(V)` and the binding are both questions about the operator (not scalar)
lower envelope of the family `T_K + log Z(K)`.

**L3. Two copies are operators, and the Bell vector is the diffuson.** A vector of `V ⊗ V̄` is an
operator `X = P_V X P_V` on `A ⊗ B`; its cost is the entropy of the operator-Schmidt coefficients
of `X` across Alice against Bob. Rank-one `X` are the product vectors; `X = P_V` is the Bell
vector, with weight `t` on `1_A ⊗ 1_B`. In these terms `T_K` acts as `Φ ↦ Σ K_{ab,cd} T_{ac} Φ
T_{bd}†` with `T_{ac} = W†(E_{ac} ⊗ 1)W`: a product of a "retarded" and an "advanced" factor. In
Efetov's theory such a product has a zero mode forced by unitarity (the diffuson; the Ward
identity is conservation of probability) and a gap to everything else. Here: the zero mode is the
Bell vector (and `k² − 1` cousins `X = P_V (c ⊗ 1) P_V`, `c` traceless), the Ward identity is
`W†W = 1`, and for the Bell plane `K = −|Bell⟩⟨Bell|` the map is the transfer operator of the
random channel with Kraus blocks `W_a`, whose gap is the random-quantum-expander statement.
Is "Hastings' violation is the diffuson" exact? Is the rest of the spectrum of `T_K`, for every
`K`, what the saddle point (free probability in the minimal tensor product) says?

**L4. The zero-mode sector carries no weight.** `mc-largen` Statement 7: in any ensemble of the
flat state on a `D²`-dimensional support, the weight of rays in a fixed `j`-dimensional subspace
is at most `j / D²`. With continuity of the entropy, vectors that are cheap only because they
lean on a sector of dimension `o(D² / log² D)` cannot lower `F_2` to leading order. So the
binding of the flat state on `V ⊗ V̄` is decided by the massive sector:

    is  min { S(Ψ) : Ψ ∈ V ⊗ V̄,  Ψ ⊥ the k² zero-mode vectors }  ≥  2 m_1(V) − o(1) ?

and on `V ⊗ V` (no invariant vector at all) the same question without the restriction. State the
lemma properly, with its constants, and prove it or break it.

**L5. What the method should predict.** (i) For each fixed `n`, `m_n(V)/n` and `F_n/n` converge
almost surely to deterministic functions of `(k, t)` defined inside free probability (edges of
`K`-compressions in the `n`-fold minimal tensor product), once the zero-mode sector is set aside.
(ii) Either the massive sector is additive, `F_2 = 2F_1 − o(1)`: then Haar flat states do not
bind at two copies although their minimum violates additivity by up to a bit, and "the violation
has no weight" is the theorem; or there is a cheap branch in the bulk, and the binding is of
order one with a formula. Both would meet the user's bar. Say which the calculation predicts and
with what confidence. (iii) What is `E_F(flat_V) − m_1(V)` at one copy? The frame of vectors
`P_V(φ ⊗ e)` gives `E_F(flat_V) ≤ L_k(t)` roughly, the minimum is `L_k(a)`; L2 should give the
limit.

**L6. Rigorous counterparts, from the advisor's memory, each to be verified against the source
read locally (fetch into `refs/`):** Efetov, "Supersymmetry in Disorder and Chaos" and the 1983
review; Zirnbauer's colour–flavour transformation (the form of the method for Haar unitaries);
Fyodorov on counting critical points with supersymmetry; strong convergence in tensor
representations (Bordenave–Collins; Magee–de la Salle; Chen–Garza-Vargas–Tropp–van Handel;
Parraud on tensors of random and deterministic matrices; Collins–Male for deterministic
matrices in the defining representation); the gap of random quantum channels (Hastings on
random unitaries as expanders; González-Guillén–Junge–Nechita; Lancien–Pérez-García);
Collins–Fukuda–Nechita on the Bell input for conjugate random channels; Fukuda–Nechita on
additivity rates. The known obstacle: `W` enters `T_K` at fourth order at two copies, so this is
not the textbook sigma model, and existing strong-convergence theorems may not cover
deterministic matrices `K ⊗ 1` next to a tensor power of one Haar unitary. Say exactly what is
covered and what is not.

## What to deliver

`explore/large-n/susy.md` (house Markdown, the register of `rebit/summary.md`: picture and plain
statement first; the reader knows no field theory, so every notion is defined in a sentence with
its smallest example), code in `src/large-n-susy/`, tests in `test/large-n-susy/`, data in
`runs/large-n-susy/`. Sections:

1. **The method on one page.** What a superintegral buys (the normalisation is one, so the
   average over the disorder can be taken first); the saddle point; zero mode and massive modes.
   Smallest worked example chosen from this problem: the density of states and lower edge of
   `T_K` at one copy.
2. **One copy.** L1 against Belinschi–Collins–Nechita, numerically and by formula. Then L2:
   bounds on `E_F(flat_V)` from both sides at small sizes (a feasible `H` below; an explicit
   ensemble above), and the predicted limit.
3. **Two copies.** Spectrum of `T_K` on `V ⊗ V̄` and `V ⊗ V` for entangled `K`: the zero-mode
   sector, the gap, the bulk edge against the saddle-point value. The decisive cheap experiment
   is L4's question: minimise the entropy over the massive sector (local search, many starts) at
   `k = 2, 3`, several `t`, growing `m`, and compare with `2 m_1(V)`; report the scaling in `m`,
   not one size.
4. **Predictions**, numbered, each with: the statement in plain words and one formula; the
   argument, marked heuristic; the test and its outcome; what a proof needs; difficulty.
5. **The statement to prove**, written as a theorem with hypotheses, and the list of theorems
   from the literature it would rest on, each with what it covers and where it stops.
6. "Unresolved / failed", "References fetched".

**You may write only:** `explore/large-n/susy.md`, `src/large-n-susy/`, `test/large-n-susy/`,
`runs/large-n-susy/`, `scratch/large-n-susy/`, and new folders under `refs/`. Do not commit.

Write the file early (sections and the list of predictions first) and extend it. About three
hours. **When you stop:** reply in 5–15 lines: which leads are right, which are false and why;
the predictions in order with how each test fared; the statement you would send to the prover;
anything in the accepted node that this shows to be wrong or misdescribed.
