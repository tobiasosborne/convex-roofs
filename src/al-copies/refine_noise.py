"""Reprice the winning trained field on a finer exceptional-coordinate grid."""
import json,time
from common import OUT
from local_noise import ceiling
from bounds import iv,low
def refine(row,nu=181,nt=640):
    tic=time.perf_counter();price=ceiling(row['b'],row['local'],nu,nt)
    # The archived L is already outward, including its previous price.
    L=[low(iv.mpf(x)+row['penalty']-price) for x in row['L']]
    return dict(row,penalty=price,L=L,grid=[nu,nt],seconds=time.perf_counter()-tic)
if __name__=='__main__':
    rows=json.loads((OUT/'noise-fit.json').read_text())
    i=max(range(len(rows)),key=lambda i:rows[i]['L'][-1])
    result=refine(rows[i]);result['parent_index']=i
    (OUT/'noise-refined.json').write_text(json.dumps([result],indent=2)+'\n')
    print(result['penalty'],result['L'],result['seconds'],flush=True)

