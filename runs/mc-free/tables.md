# Numerical qubit runs

Built by `bin/light -- .venv/bin/python -B src/mc-free/report.py` at `fd3cc82`.
Sources are `prices.json`, `words.json` and `../large-n-susy/ef_bounds.json`.
Each row contains two draws. The columns give separate intervals for the first draw
and the second draw, in bits. Endpoints are rounded out after floating-point calculation.

| t | m | D | First F₁ | First F₂/2 | Second F₁ | Second F₂/2 |
|---:|---:|---:|---:|---:|---:|---:|
| 0.5 | 5 | 5 | 0.1523 to 0.1532 | 0.0096 to 0.1532 | 0.1264 to 0.1274 | 0.0060 to 0.1274 |
| 0.5 | 6 | 6 | 0.1926 to 0.1935 | 0.0084 to 0.1935 | 0.2186 to 0.2195 | 0.0111 to 0.2195 |
| 0.5 | 8 | 8 | 0.2186 to 0.2196 | 0.0089 to 0.2196 | 0.2504 to 0.2514 | 0.0106 to 0.2514 |
| 0.25 | 12 | 6 | 0.6236 to 0.6246 | 0.4106 to 0.6246 | 0.6460 to 0.6470 | 0.4643 to 0.6470 |
| 0.25 | 16 | 8 | 0.6559 to 0.6569 | 0.4657 to 0.6569 | 0.6254 to 0.6263 | 0.4357 to 0.6263 |
| 0.25 | 24 | 12 | 0.6276 to 0.6285 | 0.4204 to 0.6285 | 0.6554 to 0.6564 | 0.4505 to 0.6564 |
| 0.1 | 30 | 6 | 0.8401 to 0.8410 | 0.7577 to 0.8410 | 0.8282 to 0.8292 | 0.7447 to 0.8292 |
| 0.1 | 60 | 12 | 0.8391 to 0.8401 | 0.7543 to 0.8401 | 0.8506 to 0.8516 | 0.7718 to 0.8516 |
| 0.06 | 50 | 6 | 0.9050 to 0.9059 | 0.9050 to 0.9059 | 0.9271 to 0.9280 | 0.9271 to 0.9280 |
| 0.06 | 100 | 12 | 0.9196 to 0.9206 | 0.9196 to 0.9206 | 0.9086 to 0.9096 | 0.8593 to 0.9096 |
| 0.04 | 100 | 8 | 0.9353 to 0.9363 | 0.9353 to 0.9363 | 0.9345 to 0.9355 | 0.9345 to 0.9355 |
| 0.04 | 150 | 12 | 0.9300 to 0.9309 | 0.9300 to 0.9309 | 0.9406 to 0.9416 | 0.9406 to 0.9416 |
| 0.04 | 200 | 16 | 0.9382 to 0.9391 | 0.9382 to 0.9391 | 0.9394 to 0.9403 | 0.9394 to 0.9403 |

## Previous numerical ranges on matching draws

| m | D | Seed | Column search | Full field cover |
|---:|---:|---:|---:|---:|
| 5 | 5 | 5075 | 0.1466 to 0.1614 | 0.1523 to 0.1532 |
| 5 | 5 | 5076 | 0.1272 to 0.1275 | 0.1264 to 0.1274 |
| 6 | 6 | 6075 | 0.1398 to 0.2304 | 0.1926 to 0.1935 |
| 6 | 6 | 6076 | 0.1935 to 0.2418 | 0.2186 to 0.2195 |
| 12 | 6 | 12075 | 0.6181 to 0.6324 | 0.6236 to 0.6246 |
| 12 | 6 | 12076 | 0.6389 to 0.6522 | 0.6460 to 0.6470 |

## Checks

- 26 draws and 364 pair starts, 0 pair optimiser warnings.
- 9 draws pass the axis test.
- 26 full covers reached the target.
- Largest one-copy interval width 0.000874932078.
- Worst frame residual 7.53202e-15.
- Selected frame runs with iteration warnings [8075].
- Largest final pair impurity 2.54295e-10.
- Smallest raw pair bill minus the two fitted prices -4.90591e-06.
- Worst word moment error 7.54952e-15.
