"""Collect the best independent ends for each exact fixture, preserving source files."""
import json,tempfile,os
from pathlib import Path
from noise_data import OUT,ROOT,save
def read(p):return json.loads(Path(p).read_text())
def interval(lo,up):
    L,lf=max(lo);U,uf=min(up)
    if not 0<=L<=U:raise ArithmeticError((L,U,lf,uf))
    w=U-L
    return dict(L=L,U=U,width=w,grade='gold' if w<=max(.05,.02*U) else 'silver' if w<=max(.2,.10*U) else 'wide',
                lower_record=lf,upper_record=uf)
def collect():
    ladders=[]
    rem=read(OUT/'remainders.json')['rows']
    for k in (1,2,3,4,8):
        for loc in (False,True):
            for t in (.01,.05,.2):
                lo=[(0.,'nonnegativity')];up=[]
                for name in (f'upper-{k}.json',f'orbit-{k}.json'):
                    row=next(q for q in read(OUT/name)['rows'] if q['local']==loc and q['noise']==t)
                    up.append((row['U'],name))
                if k==1:
                    kind='local' if loc else 'white';q=next(x for x in rem if x['kind']==kind and x['noise']==t)
                    lo.append((q['L'],'remainders.json'));up.append((q['U'],'remainders.json'))
                    if loc:lo.append((read(OUT/'trained-local.json')['L'][[.01,.05,.2].index(t)],'trained-local.json'))
                    else:
                        q=next(x for x in read(ROOT/'runs/al-copies/fullrank.json') if x['noise']==t)
                        lo.append((q['L'],'../al-copies/fullrank.json'))
                else:
                    for mask in [f'field-k{k}-*.json',f'cover-{k}-*.json',f'atlas-{k}-*.json',
                                 f'coherent-k{k}-*.json',f'refit-coherent-k{k}-*.json',f'fit-{k}-*.json']:
                        for path in OUT.glob(mask):
                            r=read(path);rows=r.get('rows',[r]);source=path.name
                            for row in rows:
                                for q in row.get('endpoints',[row]):
                                    if q.get('local')==loc and q.get('noise')==t:lo.append((q['L'],source))
                ladders.append(dict(rank=k,noise=t,channel='local' if loc else 'white',**interval(lo,up)))
    therm=[]
    for orig in read(OUT/'thermal.json')['rows']:
        t=orig['target'];lo=[(orig['L'],'thermal.json')];up=[(orig['U'],'thermal.json')]
        if isinstance(t,float):
            for q in read(OUT/'thermal-truncation.json')['rows']:
                if q['target']==t:lo.append((max(0.,q['full_L']),'thermal-truncation.json'))
            for q in read(OUT/'thermal-preparations.json')['rows']:
                if q['target']==t:up.append((q['U'],'thermal-preparations.json'))
            for mask in [f'thermal-{t}-coherent-*.json',f'metric-thermal-{t}-*.json',f'refit-thermal-{t}-*.json']:
                for file in OUT.glob(mask):
                    for row in read(file)['rows']:
                        if 'endpoints' in row:lo.append((max(0.,row['endpoints'][0]['L']),file.name))
                        else:lo.append((max(0.,row['L']),file.name))
        therm.append(dict(target=t,beta=orig['beta'],ground=orig['ground'],**interval(lo,up)))
    other=[]
    for q in rem:
        k=q['kind'];t=q['noise'];lo=[(q['L'],'remainders.json')];up=[(q['U'],'remainders.json')]
        if k in ('white','local'):
            r=next(r for r in ladders if (r['rank'],r['channel'],r['noise'])==(1,k,t))
            lo.append((r['L'],r['lower_record']));up.append((r['U'],r['upper_record']))
        if k=='dephasing':lo.append((read(OUT/'trained-dephasing.json')['L'][[.01,.05,.2].index(t)],'trained-dephasing.json'))
        other.append(dict(kind=k,noise=t,**interval(lo,up)))
    generic=read(OUT/'generic-packed.json')
    inherited=read(ROOT/'runs/al-fast/coder20_u_curve.json')['result']
    result=dict(reference_commit='de75c4f',dimension=20,noise=ladders,thermal=therm,thermal_ball_interpolation=read(OUT/'thermal-hot.json'),
                remainders=other,mixed_remainders=read(OUT/'other-ladders.json')['rows'],
                generic=dict(seed=20281610,lower_record='../al-fast/coder20_u_curve.json',upper_record='generic-packed.json',
                        L=inherited['L'],U=generic['U'],width=generic['U']-inherited['L'],grade='wide'))
    save('portfolio.json',result)
    return result
def plot(res):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    fig,axes=plt.subplots(1,2,figsize=(8.8,3.8),sharey=True,layout='constrained')
    for ax,kind,title in zip(axes,['white','local'],['White replacement','Independent local depolarization']):
        for t,color,off in zip((.01,.05,.2),['#176a63','#39689b','#9c4c24'],[-.2,0,.2]):
            rr=[r for r in res['noise'] if r['noise']==t and r['channel']==kind]
            x=np.arange(len(rr))+off;lo=[r['L'] for r in rr];hi=[r['U'] for r in rr]
            ax.vlines(x,lo,hi,color=color,linewidth=2.4,label=f'{100*t:g}%')
            ax.scatter(x,lo,marker='_',s=48,color=color);ax.scatter(x,hi,marker='_',s=48,color=color)
        ax.set_xticks(range(5),[1,2,3,4,8]);ax.set_xlabel('Rank before noise');ax.set_title(title,fontsize=11)
        ax.grid(axis='y',alpha=.18);ax.spines[['top','right']].set_visible(False)
    axes[0].set_ylabel('Validated formation interval (bits)');axes[0].legend(frameon=False,loc='lower left')
    fig.savefig(OUT/'noise-ladder.png',dpi=180);plt.close(fig)
if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=OUT) as tmp:
        os.environ['MPLCONFIGDIR']=tmp;plot(collect())

