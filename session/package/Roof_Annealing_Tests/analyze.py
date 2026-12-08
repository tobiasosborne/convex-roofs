"""Report cross-seed errors and render the figure. Paths are relative to the extracted package."""
import argparse,json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def stats(values):
    return dict(zip(('min','median','max'),map(float,np.quantile(values,[0,.5,1]))))


def height_weight(row,index):
    # The unnormalized Laplace weight is height / sqrt(det H).
    logh=np.log(row['laplace_weights'])+np.array([.5*sum(np.log(h)) for h in row['curvatures']])
    h=np.exp(logh-logh.max())
    return float(h[index]/h.sum())


def summary(group):
    cold=[d['levels'][-1] for d in group]; w=np.array(group[0]['true_weights'])
    return dict(
        seeds=[d['seed'] for d in group], temperatures=[s['tau'] for s in group[0]['levels']],
        worst_matched_ray_distance=stats([max(s['mode_errors']) for s in cold]),
        max_basin_weight_error=stats([max(abs(np.array(s['basin_weights'])-w)) for s in cold]),
        max_refit_weight_error=stats([max(abs(np.array(s['refit_weights'])-w)) for s in cold]),
        first_ray_basin_weight=stats([s['basin_weights'][0] for s in cold]),
        first_ray_gaussian_weight=stats([s['laplace_weights'][0] for s in cold]),
        first_ray_normalized_height=stats([height_weight(s,0) for s in cold]),
        first_ray_width_exponent=stats([np.polyfit(np.log([s['tau'] for s in d['levels'][-5:]]),
                  np.log([s['first_rms_radius'] for s in d['levels'][-5:]]),1)[0] for d in group]),
        maxmin_depth_over_tau_log_slope=stats([np.polyfit(np.log([1/s['tau'] for s in d['levels'][-5:]]),
                  [np.ptp(s['peak_values'])/s['tau'] for s in d['levels'][-5:]],1)[0] for d in group]),
        covariance_rank=[s['inferred_hull_rank'] for s in cold],
        covariance_distinct_ray_candidates=[s['hull_proposals'] for s in cold],
        largest_cov_only_missed_distance=stats([max(s['cov_truth_nearest']) for s in cold]),
        subspace_error_degrees_at_true_rank=stats([s['subspace_angle_deg'] for s in cold]),
        independent_marginal_error=stats([s['rho_validation'] for s in cold]),
        largest_decoy_hull_distance=None if cold[0]['decoy_hull_residual'] is None else max(s['decoy_hull_residual'] for s in cold),
        first_to_highest_peak_height_ratio=stats([float(np.exp(-np.ptp(s['peak_values'])/s['tau'])) for s in cold])
          if group[0]['case']=='flat6' else None)


def draw(groups,path):
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'})
    fig,ax=plt.subplots(1,2,figsize=(10.2,4.0),layout='constrained')
    regular='#17618b';flat='#ac5426';slate='#5d6175';green='#117667'
    def series(axis,group,fun,color,label,style='-'):
        rows=[[s for s in d['levels'] if s['tau']<=.018] for d in group]
        t=np.array([s['tau'] for s in rows[0]])
        y=np.array([[fun(s) for s in row] for row in rows])
        axis.plot(t,np.median(y,axis=0),style,marker='o',ms=3.0,lw=2,color=color,label=label)
        axis.fill_between(t,y.min(axis=0),y.max(axis=0),color=color,alpha=.16,lw=0)
        axis.set_xscale('log');axis.set_xlim(.023,1.9e-6)
        axis.set_xticks([1e-2,1e-3,1e-4,1e-5]);axis.grid(axis='y',alpha=.16)
        axis.set_xlabel('Temperature '+r'$\tau$'+'  (cooling to the right)')
    a,b=ax
    series(a,groups['six3'],lambda s:s['first_rms_radius'],regular,'Quadratic minimum')
    series(a,groups['flat6'],lambda s:s['first_rms_radius'],flat,'Quartic minimum')
    a.set_yscale('log');a.set_ylabel('RMS trace distance from peak')
    a.set_title('How quickly does the peak narrow?',loc='left',fontweight='bold',fontsize=12)
    a.legend(frameon=False,loc='lower left',fontsize=9)
    series(b,groups['flat6'],lambda s:s['basin_weights'][0],green,'Integrated basin mass')
    series(b,groups['flat6'],lambda s:s['laplace_weights'][0],flat,'Gaussian Hessian estimate')
    series(b,groups['flat6'],lambda s:height_weight(s,0),slate,'Normalized peak height')
    b.axhline(.28,lw=1.1,color='#262626',ls='--',label='Exact ensemble weight')
    b.set_ylim(-.035,1.04);b.set_ylabel('Weight assigned to the flat ray')
    b.set_title('Which estimate recovers its weight?',loc='left',fontweight='bold',fontsize=12)
    b.legend(frameon=False,loc='upper right',fontsize=8,ncol=2,columnspacing=.8)
    fig.savefig(path,dpi=190,bbox_inches='tight');plt.close(fig)


def analyze(retained,pruned,out):
    groups={case:[json.loads(p.read_text()) for p in sorted(retained.glob(case+'_*_*.json'))]
            for case in ('variance4','six3','flat6')}
    report={k:summary(v) for k,v in groups.items()}
    for c in json.loads((retained/'certificates.json').read_text()):
        report[c['case']].setdefault('certified_roof_gaps',[]).append(c['upper_gap_float'])
    raw=[json.loads(p.read_text())['levels'][-1] for p in sorted(pruned.glob('flat6_*_*.json'))]
    report['pruned_flat']={'final_mode_counts':[s['modes'] for s in raw],
                           'independent_marginal_errors':stats([s['rho_validation'] for s in raw])}
    out.mkdir(exist_ok=True,parents=True)
    (out/'summary.json').write_text(json.dumps(report,indent=2))
    draw(groups,out/'Annealing_Recovery.png')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--retained',type=Path,default=Path('results/retained'))
    p.add_argument('--pruned',type=Path,default=Path('results/pruned_flat'))
    p.add_argument('--out',type=Path,default=Path('.'))
    a=p.parse_args()
    analyze(a.retained,a.pruned,a.out)
