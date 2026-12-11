"""Which numbers does explore/large-n/susy.md quote?  Builds every table of the note from the
data files in runs/large-n-susy/ (no number in the note is typed by hand).

From the repository root:
    .venv/bin/python -B src/large-n-susy/tables.py
Writes runs/large-n-susy/tables.md.
"""
import collections
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RUNS = ROOT / 'runs/large-n-susy'


def load(name):
    p = RUNS / name
    return json.loads(p.read_text()) if p.exists() else None


def f(x, n=4):
    return f'{x:.{n}f}'


def one_copy(lines):
    d = load('one_copy.json')
    if d is None:
        return
    cal = d['calibration']
    lines.append('### T1. Legendre form in the limit against Belinschi–Collins–Nechita\n')
    lines.append(f'{len(cal)} pairs (k,t); largest |min_K[z_-(K)+log2 Z(K)] - L_k(a)| = '
                 f'{max(abs(r["legendre_min"] - r["bcn"]) for r in cal):.1e}.\n')
    lines.append('| k | t | a(k,t) | Legendre minimum | L_k(a) | level gap of optimal K | log2((k-1)a/(1-a)) |')
    lines.append('|---|---|---|---|---|---|---|')
    for r in cal:
        kap = np.array(r['kappa_opt'])
        vals = np.sort(kap)
        gap = vals[-1] - vals[0]
        lines.append(f'| {r["k"]} | {r["t"]} | {f(r["a"])} | {f(r["legendre_min"], 6)} | '
                     f'{f(r["bcn"], 6)} | {f(gap)} | {f(r["kappa_gap_pred"])} |')
    dos = d['dos']
    lines.append(f'\n### T2. Density of states and lower edge of T_K, k = {dos["k"]}, t = {dos["t"]}, '
                 f'K = diag{tuple(dos["kappa"])}\n')
    h = dos['histogram']
    lines.append(f'Predicted lower edge z_-(K) = {f(dos["edge_pred"], 6)}. Histogram at m = {h["m"]} '
                 f'(D = {h["D"]}, seed {h["seed"]}), 40 bins: summed |empirical - predicted| bin mass = '
                 f'{f(h["l1_distance"], 3)}.\n')
    lines.append('| m | D | mean of lambda_min(T_K) - z_-(K) over 3 seeds | spread (std) |')
    lines.append('|---|---|---|---|')
    g = collections.defaultdict(list)
    for r in dos['edges']:
        g[(r['m'], r['D'])].append(r['diff'])
    for (m, D), v in sorted(g.items()):
        lines.append(f'| {m} | {D} | {f(np.mean(v))} | {f(np.std(v))} |')
    lines.append('\n### T3. One-copy minimum m_1(V) by local search, and the minimiser as a ground state\n')
    lines.append('| k | t | m | D | m_1(V) (3 seeds) | limit L_k(a) | max |Legendre value - m_1| | min ground-state overlap | max spread of local minima |')
    lines.append('|---|---|---|---|---|---|---|---|---|')
    g = collections.defaultdict(list)
    for r in d['minimum']:
        g[(r['k'], r['t'], r['m'], r['D'])].append(r)
    for key, rs in sorted(g.items()):
        lines.append(f'| {key[0]} | {key[1]} | {key[2]} | {key[3]} | '
                     f'{", ".join(f(r["m1"]) for r in rs)} | {f(rs[0]["limit"])} | '
                     f'{max(abs(r["legendre_value"] - r["m1"]) for r in rs):.1e} | '
                     f'{min(r["ground_overlap"] for r in rs):.9f} | '
                     f'{f(max(r["spread_of_local_minima"] for r in rs), 3)} |')


def ef(lines):
    d = load('ef_bounds.json')
    if d is None:
        return
    lines.append('\n### T4. Formation of the flat state at one copy: two-sided numerical bounds\n')
    lines.append('| k | t | m | D | seed | m_1(V) | lower (feasible H) | upper (ensemble) | rounds | atoms |')
    lines.append('|---|---|---|---|---|---|---|---|---|---|')
    for r in d['rows']:
        lines.append(f'| {r["k"]} | {f(r["t"], 3)} | {r["m"]} | {r["D"]} | {r["seed"]} | {f(r["m1"])} | '
                     f'{f(r["lower"])} | {f(r["upper"])} | {r["rounds"]} | {r["atoms"]} |')


def spectra(lines):
    d = load('two_copy_spectra.json')
    if d is None:
        return
    lines.append('\n### T5. Two-copy spectra of T_K: lowest eigenvalues, bulk quantiles, sector weight '
                 '(means over 3 seeds)\n')
    lines.append('Columns: lowest two eigenvalues on V⊗V̄; lowest on V⊗V̄ ⊖ Z ("massive"); lowest on '
                 'V⊗V; lowest on the free proxy V1⊗V̄2; median and 5 % quantile on the massive sector and '
                 'on V1⊗V̄2; weight of the V⊗V̄ ground state in Z and on the Bell vector; Bell Rayleigh '
                 'quotient.\n')
    lines.append('| k | t | K | D | low VV̄ | massive low | VV low | V1V̄2 low | massive med / q05 | V1V̄2 med / q05 | ground in Z | ground on Bell | Bell value |')
    lines.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    g = collections.defaultdict(list)
    for r in d['rows']:
        g[(r['k'], r['t'], r['K'], r['D'])].append(r)
    for key, rs in sorted(g.items()):
        def mlow(name, i=0):
            return np.mean([r[name]['low'][i] for r in rs])

        def mq(name, j):
            return np.mean([r[name]['quantiles'][j] for r in rs])
        lines.append(
            f'| {key[0]} | {key[1]} | {key[2]} | {key[3]} | {f(mlow("VVbar"), 3)}, {f(mlow("VVbar", 1), 3)} | '
            f'{f(mlow("VVbar_perp"), 3)} | {f(mlow("VV"), 3)} | {f(mlow("V1V2bar"), 3)} | '
            f'{f(mq("VVbar_perp", 4), 3)} / {f(mq("VVbar_perp", 2), 3)} | '
            f'{f(mq("V1V2bar", 4), 3)} / {f(mq("V1V2bar", 2), 3)} | '
            f'{f(np.mean([r["ground_weight_in_Z"] for r in rs]), 3)} | '
            f'{f(np.mean([r["ground_overlap_bell"] for r in rs]), 3)} | '
            f'{f(np.mean([r["bell_rayleigh"] for r in rs]), 3)} |')
    lim = d['limits']
    lines.append('\nLimit of minus the Bell value, t + (1-t)/k^2: ' +
                 ', '.join(f'(k,t) = ({key}): {f(v["bell_weight"])}' for key, v in lim.items()) + '.')
    # largest bulk discrepancy massive vs V1V2bar at the largest D
    worst = 0.0
    for key, rs in g.items():
        if key[3] < 24:
            continue
        for r in rs:
            a = np.array(r['VVbar_perp']['quantiles'][1:-1])
            b = np.array(r['V1V2bar']['quantiles'][1:-1])
            worst = max(worst, float(np.abs(a - b).max()))
    lines.append(f'Largest difference between inner quantiles (1 %–99 %) of the massive sector and of '
                 f'V1⊗V̄2, over all K and seeds with D ≥ 24: {f(worst, 4)}.')
    vv = max(abs(np.mean([r['VV']['low'][0] for r in rs]) - np.mean([r['V1V2']['low'][0] for r in rs]))
             for key, rs in g.items() if key[3] >= 16)
    lines.append(f'Largest difference (seed means) between the lowest eigenvalue on V⊗V and on V1⊗V2 '
                 f'(independent, no conjugate), over all K with D ≥ 16: {f(vv, 4)}.')


def massive(lines):
    d = load('massive_min.json')
    if d is None:
        return
    lines.append('\n### T6. Least entanglement entropy on two copies against twice the one-copy minimum\n')
    lines.append('Columns: 2 m_1(V); differences (search minimum − 2 m_1) on the massive sector of '
                 'V⊗V̄, on all of V⊗V̄, on V⊗V; on V1⊗V̄2 the difference to m_1(V1)+m_1(V2); weight of the '
                 'one-copy product minimiser in Z; entropy of the Bell vector. Three seeds per row, listed.\n')
    lines.append('| k | t | m | D | 2 m_1 | massive − 2m_1 | full VV̄ − 2m_1 | VV − 2m_1 | V1V̄2 − sum | product weight in Z | Bell entropy |')
    lines.append('|---|---|---|---|---|---|---|---|---|---|---|')
    g = collections.defaultdict(list)
    for r in d['rows']:
        g[(r['k'], r['t'], r['m'], r['D'])].append(r)
    for key, rs in sorted(g.items()):
        lines.append(
            f'| {key[0]} | {key[1]} | {key[2]} | {key[3]} | {", ".join(f(2 * r["m1"], 3) for r in rs)} | '
            f'{", ".join(f(r["VVbar_massive"]["best"] - 2 * r["m1"], 3) for r in rs)} | '
            f'{", ".join(f(r["VVbar_full"]["best"] - 2 * r["m1"], 1) for r in rs)} | '
            f'{", ".join(f(r["VV"]["best"] - 2 * r["m1"], 1) for r in rs)} | '
            f'{", ".join(f(r["V1V2bar"]["best"] - r["m1"] - r["m1_second"], 1) for r in rs)} | '
            f'{", ".join(f(r["VVbar_massive"]["product_weight_in_Z"], 3) for r in rs)} | '
            f'{f(np.mean([r["bell_entropy"] for r in rs]), 3)} |')
    # most negative differences anywhere
    neg = min(min(r['VVbar_full']['best'] - 2 * r['m1'], r['VV']['best'] - 2 * r['m1'],
                  r['V1V2bar']['best'] - r['m1'] - r['m1_second'],
                  r['VVbar_massive']['best'] - 2 * r['m1']) for r in d['rows'])
    lines.append(f'\nMost negative difference in any row and any of the four searches: {neg:.2e} '
                 f'({len(d["rows"])} samples).')
    # scaling of the massive excess: fit delta = c * D^(-p) per (k,t)
    lines.append('\nScaling of the massive excess (mean over seeds) with D, least-squares fit of '
                 'log(excess) against log D:\n')
    lines.append('| k | t | D values | mean excess | fitted exponent p (excess ~ D^-p) | mean product weight in Z × D |')
    lines.append('|---|---|---|---|---|---|')
    h = collections.defaultdict(list)
    for (k, t, m, D), rs in sorted(g.items()):
        h[(k, t)].append((D, np.mean([r['VVbar_massive']['best'] - 2 * r['m1'] for r in rs]),
                          np.mean([r['VVbar_massive']['product_weight_in_Z'] * D for r in rs])))
    for (k, t), v in sorted(h.items()):
        Ds = np.array([x[0] for x in v])
        ex = np.array([x[1] for x in v])
        ok = ex > 0
        p = -np.polyfit(np.log(Ds[ok]), np.log(ex[ok]), 1)[0] if ok.sum() >= 2 else float('nan')
        lines.append(f'| {k} | {t} | {", ".join(str(x) for x in Ds)} | {", ".join(f(x, 3) for x in ex)} | '
                     f'{f(p, 2)} | {", ".join(f(x[2], 2) for x in v)} |')
    # copy entanglement of minimisers
    ce = [r['VVbar_full']['copy_entanglement'] for r in d['rows']] + [r['VV']['copy_entanglement'] for r in d['rows']]
    lines.append(f'\nLargest entanglement between the two copies (entropy of the singular values of Phi) of '
                 f'the best vector found on all of V⊗V̄ or V⊗V: {max(ce):.1e} bits (products have 0).')


def main():
    lines = ['# Tables for explore/large-n/susy.md',
             '',
             'Generated by `src/large-n-susy/tables.py` from the JSON files in this folder. Numerical '
             '(floating point), sizes and seeds as stated in each JSON file.', '']
    one_copy(lines)
    ef(lines)
    spectra(lines)
    massive(lines)
    (RUNS / 'tables.md').write_text('\n'.join(lines) + '\n')
    print('wrote', RUNS / 'tables.md')


if __name__ == '__main__':
    main()
