exec(open('/tmp/claude-1000/-home-assimilation2/bece3486-2203-496a-9dbc-81e4dfc21b39/scratchpad/calib2.py').read().split("for sc in 'sp','ob':")[0])
for sc in 'sp','ob':
  F=load(f'{R0}/wm2_s*_{sc}_creep'); S={(r['seed'],r['task'],r['ep']):r for r in load(f'{H}/sched_s*_{sc}_creep')}; T={(r['seed'],r['task'],r['ep']):r for r in load(f'{H}/thr_s*_{sc}_creep')}
  C=collections.Counter()
  for r in F:
    a=assign(r); both=(a==0).any() and (a==1).any(); k=(r['seed'],r['task'],r['ep'])
    g=('both' if both else 'missing', 'looked' if r.get('looks') else 'skip')
    C[g,'n']+=1
    for nm,R in (('full',r),('sched',S[k]),('thr',T[k])):
        C[g,nm+'ok']+=R['result']=='ok'; C[g,nm+'wr']+=R['result']=='wrong'
  for g in sorted({k[0] for k in C}):
    n=C[g,'n']; print(sc,g,n, ' '.join(f"{nm} ok {C[g,nm+'ok']/n:.2f} wr {C[g,nm+'wr']/n:.2f}" for nm in ('full','sched','thr')))
