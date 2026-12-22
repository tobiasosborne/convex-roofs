"""Question: which matrices stand behind the lower ends of the noise and thermal tables?
Reruns the recorded recipes and keeps those matrices as runs/al-noise/logical-*.npz. A JSON record is
never rewritten: every number a recipe returns must equal the stored one, or this stops. Two things are
left out of the comparison: elapsed times, and in the coherent records the endpoints at noise zero, which
were written by an earlier version of the code's rounding allowance. Their drift is printed, and no
table row uses them (both thermal rows start from the metric record). replay.py prices the stored matrices without any search.
Command: nice -n 10 bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -B src/al-noise/store_fields.py <case> ...
Cases: the names in RECIPES; the two rank-eight and the 50% thermal ones take one to two minutes each."""
import json,sys
import noise_data
def agrees(new,old):
    """Every stored entry occurs, equal, in the rerun. The code may have gained keys since."""
    if isinstance(old,dict):return all(k=='seconds' or v is None or (k in new and agrees(new[k],v)) for k,v in old.items())
    if isinstance(old,list):return len(new)==len(old) and all(map(agrees,new,old))
    return new==old
def compare(name,value):
    new=json.loads(json.dumps(value));old=json.loads((noise_data.OUT/name).read_text())
    # Subset of the recorded rows is allowed: truncation saves after each rank.
    if name=='thermal-truncation.json':old['rows']=old['rows'][:len(new['rows'])]
    if name.startswith(('coherent','thermal-0')):
        drift=0.
        for a,b in zip(new['rows'],old['rows']):
            for x,y in zip(a['endpoints'],b['endpoints']):
                if x['noise']==0:drift=max(drift,abs(x['L']-y['L']));x.update(y)
        print(name,'largest drift of an endpoint at noise zero',drift)
    if not agrees(new,old):raise ArithmeticError(f'{name}: the rerun differs from the stored record')
    print(name,'reproduced exactly',flush=True)
def coherent(*a):
    import coherent as c;c.save=compare;c.run(*a)
def refit(name,*shifts):
    import tangent_refit as t;t.save=compare;t.run(name+'.json',list(shifts))
def metric(name):
    import thermal_metric as t;t.save=compare;t.run(name+'.json')
def atlas(*a):
    import atlas as t;t.save=compare;t.run(*a)
def cover(name,*a):
    import directions as t;compare(name+'.json',t.direct(*a,name))
def truncation():
    import truncate as t;t.save=compare;t.thermal([(3,6,10),(4,6,9),(6,6,7),(8,4,5)])
RECIPES={
 'atlas2':(atlas,2,1.55,65),
 'cover2':(cover,'cover-2-.9-1-.9-22',2,.9,1.,.9,22),
 'coherent2':(coherent,2,2,6,16,[1.6,2.7]),
 'coherent3':(coherent,3,1,6,10,[1.6,2.7]),
 'coherent4':(coherent,4,1,6,8,[1.6,2.7]),
 'coherent8':(coherent,8,1,5,6,[2.7,5.,8.],None,.35),
 'refit3':(refit,'coherent-k3-s2-j7-n12',2.1,4.),
 'refit4':(refit,'coherent-k4-s2-j7-n9',2.1,4.),
 'refit8':(refit,'coherent-k8-s1-j5-n6-scale0.35',5.),
 'metric90':(metric,'thermal-0.9-coherent-k4-s2-j7-n10'),
 'refit90':(refit,'thermal-0.9-coherent-k4-s2-j7-n10',4.),
 'metric50':(metric,'thermal-0.5-coherent-k8-s1-j5-n6'),
 'refit50':(refit,'thermal-0.5-coherent-k8-s1-j5-n6',2.),
 'truncation':(truncation,),
}
if __name__=='__main__':
    for case in sys.argv[1:]:
        f,*args=RECIPES[case];f(*args)
