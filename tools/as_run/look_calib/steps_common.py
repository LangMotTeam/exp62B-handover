exec(open('/tmp/claude-1000/-home-assimilation2/bece3486-2203-496a-9dbc-81e4dfc21b39/scratchpad/calib2.py').read().split("for sc in 'sp','ob':")[0])
for sc in 'sp','ob':
    F={(r['seed'],r['task'],r['ep']):r for r in load(f'{R0}/wm2_s*_{sc}_creep')}
    for nm in ('sched','thr'):
        B={(r['seed'],r['task'],r['ep']):r for r in load(f'{H}/{nm}_s*_{sc}_creep')}
        ks=[k for k in F if k in B and F[k]['result']=='ok' and B[k]['result']=='ok']
        d=np.array([B[k]['steps']-F[k]['steps'] for k in ks])
        lk=np.array([bool(F[k].get('looks')) for k in ks])
        print(f"{sc} {nm}: both succeeded n={len(ks)} steps full {np.mean([F[k]['steps'] for k in ks]):.1f} vs {nm} {np.mean([B[k]['steps'] for k in ks]):.1f}, diff mean {d.mean():.1f} (median {np.median(d):.0f}); where full skipped: n={(~lk).sum()} diff {d[~lk].mean():.1f}; where full looked: diff {d[lk].mean():.1f}")
