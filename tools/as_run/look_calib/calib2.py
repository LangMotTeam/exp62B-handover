import json,gzip,glob,os,collections,numpy as np
H=os.path.expanduser('~/work/outputs/eval/b62dev'); R0=os.path.expanduser('~/work/exp62B_handover/results/raw/server_copies/c8')
def load(pat):
    R=[]
    for d in sorted(glob.glob(pat)):
        s=int(d.split('_s')[1][0])
        for f in glob.glob(d+'/efe.jsonl*'):
            op=gzip.open if f.endswith('.gz') else open
            for l in op(f,'rt'): r=json.loads(l); r['seed']=s; R.append(r)
    return R
def assign(r, far=0.10):
    """各仮説を 2 つの候補物体のうち近い方に割り当てる（どちらからも far 以上なら -1）"""
    p=np.array(r['belief0']['pts'])[:,:2]; o=np.array(r['after'])[:,:2]
    d=np.linalg.norm(p[:,None]-o[None],axis=2); a=d.argmin(1); a[d.min(1)>far]=-1; return a
def qm(q,a,w): q=np.array(q); return q[a==w].sum(), q[(a!=w)&(a>=0)].sum()
for sc in 'sp','ob':
    F=load(f'{R0}/wm2_s*_{sc}_creep')
    A=[assign(r) for r in F]
    print('=====',sc,'eps',len(F),'moved obj has a hypothesis',np.mean([ (a==r['who']).any() for r,a in zip(F,A)]))
    # final belief: points at moved?
    fin=[qm(r['belief']['hist'][-1]['q'],a,r['who']) for r,a in zip(F,A)]
    print(' final: q(moved)>q(other) in',round(np.mean([m>o for m,o in fin]),3))
    # decisions with look option
    D=[]
    for r,a in zip(F,A):
        nl=0
        for k,d in enumerate(r['decisions']):
            if 'look' not in d or nl>=2: continue
            q=np.array(d['q']); m,o=qm(q,a,r['who'])
            conf=max(m,o)/(m+o) if m+o>0 else 0.5   # 2 物体についての確信度
            D.append(dict(first=k==0,conf=conf,right=m>o,look=d['looking'],seed=r['seed'],res=r['result']))
            nl+=d['looking']
    D=np.array([(x['first'],x['conf'],x['right'],x['look']) for x in D],dtype=float)
    for lab,M in (('first decision (step 10)',D[:,0]==1),('all decisions',np.ones(len(D),bool))):
        X=D[M]; print(' ',lab,'n',len(X))
        for lo,hi in ((0.5,0.7),(0.7,0.9),(0.9,0.99),(0.99,1.001)):
            Y=X[(X[:,1]>=lo)&(X[:,1]<hi)]
            if len(Y): print(f'    conf [{lo},{hi}): n={len(Y)} mean conf={Y[:,1].mean():.3f} correct={Y[:,2].mean():.2f} looked={Y[:,3].mean():.2f}')
        for lk in (1,0):
            Y=X[(X[:,3]==lk)&(X[:,1]>0.9)]
            if len(Y): print(f'    conf>0.9 & looked={lk}: n={len(Y)} mean conf={Y[:,1].mean():.3f} correct={Y[:,2].mean():.2f}')
    # wrong deliveries: belief right/wrong at end
    for name,R in (('full',F),('sched',load(f'{H}/sched_s*_{sc}_creep')),('thr',load(f'{H}/thr_s*_{sc}_creep'))):
        W=[r for r in R if r['result']=='wrong']
        bw=[ (lambda m,o: m<=o)(*qm(r['belief']['hist'][-1]['q'],assign(r),r['who'])) for r in W]
        print(f'  {name}: wrong {len(W)/len(R):.3f}; belief on wrong object at end in {np.mean(bw):.2f} of them | looks/ep {np.mean([len(r.get("looks") or []) for r in R]):.2f} | steps {np.mean([r["steps"] for r in R]):.0f}, successful {np.mean([r["steps"] for r in R if r["result"]=="ok"]):.0f}')
print('\n##### restricted to episodes where both candidate objects have a hypothesis')
for sc in 'sp','ob':
    F=load(f'{R0}/wm2_s*_{sc}_creep'); S=load(f'{H}/sched_s*_{sc}_creep'); Sd={(r['seed'],r['task'],r['ep']):r for r in S}
    rows=[]
    for r in F:
        a=assign(r)
        if not ((a==0).any() and (a==1).any()): continue
        d=r['decisions'][0]; m,o=qm(d['q'],a,r['who']); conf=max(m,o)/(m+o)
        fm,fo=qm(r['belief']['hist'][-1]['q'],a,r['who'])
        s=Sd[(r['seed'],r['task'],r['ep'])]
        rows.append((conf,m>o,bool(r.get('looks')),r['result'],fm>fo,s['result']))
    print('==',sc,'n',len(rows))
    X=rows
    for lo,hi in ((0.5,0.7),(0.7,0.9),(0.9,0.99),(0.99,1.001)):
        Y=[x for x in X if lo<=x[0]<hi]
        if Y: print(f'  step-10 conf [{lo},{hi}): n={len(Y)} mean conf={np.mean([y[0] for y in Y]):.3f} correct={np.mean([y[1] for y in Y]):.2f} looked={np.mean([y[2] for y in Y]):.2f}')
    for lk in (True,False):
        Y=[x for x in X if x[2]==lk]
        print(f'  looked={lk}: n={len(Y)} step-10 conf {np.mean([y[0] for y in Y]):.3f} correct {np.mean([y[1] for y in Y]):.2f} | final belief correct {np.mean([y[4] for y in Y]):.2f} | full ok {np.mean([y[3]=="ok" for y in Y]):.2f} wrong {np.mean([y[3]=="wrong" for y in Y]):.2f} | step10-look ok {np.mean([y[5]=="ok" for y in Y]):.2f} wrong {np.mean([y[5]=="wrong" for y in Y]):.2f}')
        Z=[x for x in Y if x[0]>0.9]
        if Z: print(f'     of which conf>0.9: n={len(Z)} mean conf {np.mean([z[0] for z in Z]):.3f} correct {np.mean([z[1] for z in Z]):.2f}')
