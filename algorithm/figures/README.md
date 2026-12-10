# `algorithm/figures/`: the five pictures of the algorithm summary (CR 9)

One script writes all five SVGs at the A4 working measure, in the `series` palette, with the
drawing kit of `rebit/figures/figkit.py`.

| figure | one idea | data |
|---|---|---|
| `certificate.svg` | a certificate is a preparation above and a field below; the width is the gap at the atoms | computed in the script from the closed rebit roof |
| `polynomial.svg` | a polynomial under the entropy term, and what it gives away | computed in the script |
| `board.svg` | twenty-five intervals at local dimension 20 | `runs/al-copies/frontier.json`, `runs/al-noise/portfolio.json`; rows of `nodes/al-lower.md` and `nodes/al-race.md` copied in the script with their source |
| `frontier.svg` | the width against rank and against noise | the same files |
| `open-gap.svg` | the generic full-rank state: upper end against atoms, lower end, the ceiling of the family | `runs/al-fast/coder20_u_curve.json`, `runs/al-noise/portfolio.json` |

Remake and check (repo root):

```sh
bin/light -- .venv/bin/python algorithm/figures/make_figures.py && bin/light -- node algorithm/figures/preview.mjs
bin/roofs-pdf algorithm-summary --single --proof
```

Colours: ink = the cost and the atoms; blue = the field, the lower side; vermilion = the width;
ochre = gold grade, grey = silver, open = wide. The script is deterministic and asserts what it
draws (the fields stay under the cost, the polynomials under the entropy term, the preparations
have the stated mean).
