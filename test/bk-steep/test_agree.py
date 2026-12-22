"""Do the two certificate programs agree?  Compares runs/bk-steep/intervals.json and exact.json; imports neither program.
Command: bin/light -- .venv/bin/pytest -q test/bk-steep/test_agree.py"""
import json, pathlib, re
from fractions import Fraction as Fr
R = pathlib.Path(__file__).resolve().parents[2]
a, b = (json.loads((R / 'runs/bk-steep' / f).read_text()) for f in ('intervals.json', 'exact.json'))

def meet(x, y):
    x, y = [[Fr(v) for v in z] for z in (x, y)]
    assert x[0] <= x[1] and y[0] <= y[1] and max(x[0], y[0]) <= min(x[1], y[1]), (x, y)

def test_verdicts():
    assert a['verdicts'] and all(v is True for v in a['verdicts'].values())
    assert b['all_certified'] is True and all(v is True for v in b['verdict'].values())
    assert not a['missing'] and not a['not_certified']

def test_large_m():
    ms = sorted(set(a['large_m']) & set(b['C']), key=int)
    assert [int(m) for m in ms] == list(range(47, 401))
    for m in ms:
        meet(a['large_m'][m]['q'], b['C'][m]['q*']); meet(a['large_m'][m]['c'], b['C'][m]['c*'])
        meet(a['large_m'][m]['slope_over_ln2'], b['C'][m]['2(ln m-c*)/ln2'])

def test_small_m():
    for m in range(2, 47):
        meet(a['small_m'][str(m)]['pi_over_ln2'], b['pi_m/ln2 (m<=46)'][str(m)]['value'])
        if m > 2: meet(a['small_m'][str(m)]['q'], b['tie (m<=46)'][str(m)]['q*'])

def test_no_shared_code():
    names = {d: {p.stem for p in (R / 'src/bk-steep' / d).glob('*.py')} for d in ('intervals', 'exact')}
    for d, o in (('intervals', 'exact'), ('exact', 'intervals')):
        for p in (R / 'src/bk-steep' / d).glob('*.py'):
            used = set(re.findall(r'^\s*(?:from|import)\s+(\w+)', p.read_text(), re.M))
            assert not used & (names[o] - names[d]), (p, used)
            if d == 'exact': assert not used & {'mpmath', 'numpy', 'scipy'}
