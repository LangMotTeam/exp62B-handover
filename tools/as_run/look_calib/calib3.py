exec(open('/tmp/claude-1000/-home-assimilation2/bece3486-2203-496a-9dbc-81e4dfc21b39/scratchpad/calib2.py').read().split("for sc in 'sp','ob':")[0])
F=load(f'{R0}/wm2_s*_sp_creep'); S={(r['seed'],r['task'],r['ep']):r for r in load(f'{H}/sched_s*_sp_creep')}
C=collections.Counter()
for r in F:
    a=assign(r)
    if not ((a==0).any() and (a==1).any()) or r.get('looks'): continue
    d=r['decisions'][0]; m,o=qm(d['q'],a,r['who']); s=S[(r['seed'],r['task'],r['ep'])]
    k='right' if m>o else 'wrong'
    C[k,'n']+=1; C[k,'full_wrong']+=r['result']=='wrong'; C[k,'sched_wrong']+=s['result']=='wrong'; C[k,'full_ok']+=r['result']=='ok'; C[k,'sched_ok']+=s['result']=='ok'
    # G_look vs G_best margin
    C[k,'margin']+=d['look']['G_look']-d['look']['G_best']; C[k,'eig']+=d['look']['eig']
for k in ('right','wrong'):
    n=C[k,'n']; print(f'skipped bowls, step-10 belief {k}: n={n} full ok {C[k,"full_ok"]/n:.2f} wrong {C[k,"full_wrong"]/n:.2f} | step10-look ok {C[k,"sched_ok"]/n:.2f} wrong {C[k,"sched_wrong"]/n:.2f} | mean G_look-G_best {C[k,"margin"]/n:.2f} eig {C[k,"eig"]/n:.2f}')
