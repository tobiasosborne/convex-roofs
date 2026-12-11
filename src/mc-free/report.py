"""What intervals and pair diagnostics survived the tests? Numerical, rounded out.
From repo root: bin/light -- .venv/bin/python -B src/mc-free/report.py
"""
from itertools import groupby
import json
from math import floor, ceil
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT/'runs/mc-free'


def interval(lower, upper):
    if lower > upper:
        raise ValueError("invalid interval")
    return f"{floor(lower*10000)/10000:.4f} to {ceil(upper*10000)/10000:.4f}"


def main():
    data = json.loads((RUN/'prices.json').read_text())
    rows = data['rows']
    checks = json.loads((RUN/'words.json').read_text())
    prior = json.loads((ROOT/'runs/large-n-susy/ef_bounds.json').read_text())['rows']
    pairs = [p for r in rows for p in r['pair_search']]
    out = ['# Numerical qubit runs', '',
           'Built by `bin/light -- .venv/bin/python -B src/mc-free/report.py` at `'+
           subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'],
                                   cwd=ROOT, text=True).strip()+'`.',
           'Sources are `prices.json`, `words.json` and `../large-n-susy/ef_bounds.json`.',
           'Each row contains two draws. The columns give separate intervals for the first draw',
           'and the second draw, in bits. Endpoints are rounded out after floating-point calculation.',
           '', '| t | m | D | First F₁ | First F₂/2 | Second F₁ | Second F₂/2 |',
           '|---:|---:|---:|---:|---:|---:|---:|']
    for (m, d), group in groupby(rows, lambda r: (r['m'], r['D'])):
        a, b = group
        text = f"| {a['t']:g} | {m} | {d} |"
        for r in (a, b):
            text += ' '+interval(r['lower'], r['upper'])+' |'
            text += ' '+interval(r['lower_pair']/2, r['upper_pair']/2)+' |'
        out.append(text)
    out.extend(['', '## Previous numerical ranges on matching draws', '',
                '| m | D | Seed | Column search | Full field cover |',
                '|---:|---:|---:|---:|---:|'])
    for a in prior:
        if a['k'] == 2 and a['D'] >= 5:
            b, = (r for r in rows if r['m'] == a['m'] and r['D'] == a['D']
                  and r['seed'] == 1000*r['m']+34+a['seed'])
            out.append(f"| {b['m']} | {b['D']} | {b['seed']} | "+
                       interval(a['lower'], a['upper'])+' | '+interval(b['lower'], b['upper'])+' |')
    out.extend(['', '## Checks', '',
                f"- {len(rows)} draws and {len(pairs)} pair starts, "
                f"{sum(p['status'] != 0 for p in pairs)} pair optimiser warnings.",
                f"- {sum(r['axis_norm'] <= 1 for r in rows)} draws pass the axis test.",
                f"- {sum(r['boxes']['finished'] for r in rows)} full covers reached the target.",
                f"- Largest one-copy interval width {max(r['upper']-r['lower'] for r in rows):.9g}.",
                f"- Worst frame residual {max(r['frame']['residual'] for r in rows):.6g}.",
                f"- Selected frame runs with iteration warnings {[r['seed'] for r in rows if r['frame']['status']]}.",
                f"- Largest final pair impurity {max(p['impurity'] for p in pairs):.6g}.",
                f"- Smallest raw pair bill minus the two fitted prices {min(p['bill'] for p in pairs):.6g}.",
                f"- Worst word moment error {max(r['max_moment_error'] for r in checks['checks']):.6g}.",
                ''])
    (RUN/'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()
