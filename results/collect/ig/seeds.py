exec(open("ana3.py").read().split("for sc in")[0])
rng=np.random.default_rng(0)
def get(n, cond=None):
    return {(r["task"],r["ep"]):r for r in R.get(n,[]) if cond is None or r.get("cond")==cond}
def comp(A, B, lab, seeds=("s1","s2","s3"), condA=None, condB=None):
    print("==", lab)
    cl={}  # (seed,sc,task) -> list of (sa,sb,wa,wb)
    for sc in ("sp","ob"):
        for s in seeds:
            a=get(A.format(s=s,sc=sc),condA); b=get(B.format(s=s,sc=sc),condB); ks=sorted(set(a)&set(b))
            if not ks: print(f"   {s} {sc}: なし"); continue
            x=np.array([[a[k]["result"]=="ok", b[k]["result"]=="ok", a[k]["result"]=="wrong", b[k]["result"]=="wrong"] for k in ks],float)
            print(f"   {s} {sc}: n={len(ks)} 成功 {x[:,0].mean():.3f}→{x[:,1].mean():.3f}  違う物 {x[:,2].mean():.3f}→{x[:,3].mean():.3f}")
            for k,row in zip(ks,x): cl.setdefault((s,sc,k[0]),[]).append(row)
    for sc in ("sp","ob",None):
        keys=[k for k in cl if sc is None or k[1]==sc]
        if not keys: continue
        arr=[np.array(cl[k]) for k in keys]; allx=np.concatenate(arr)
        d=allx[:,1]-allx[:,0]; dw=allx[:,3]-allx[:,2]
        bs=[];bw=[]
        for _ in range(4000):
            idx=rng.integers(len(arr),size=len(arr)); y=np.concatenate([arr[i] for i in idx]); bs.append((y[:,1]-y[:,0]).mean()); bw.append((y[:,3]-y[:,2]).mean())
        print(f"   [{sc or '全体'}] n={len(allx)} 成功 {allx[:,0].mean():.3f}→{allx[:,1].mean():.3f} 差 {d.mean():+.3f} [{np.percentile(bs,2.5):+.3f},{np.percentile(bs,97.5):+.3f}]  違う物差 {dw.mean():+.3f} [{np.percentile(bw,2.5):+.3f},{np.percentile(bw,97.5):+.3f}]")
comp("tunk_{s}_{sc}","amem2tu_{s}_{sc}","押す時刻が決まっている・知らない: 今まで → A")
comp("wm2_{s}_{sc}","amem2tu_{s}_{sc}","時刻既知 → 時刻不明+A")
comp("drand_{s}_{sc}","drandam_{s}_{sc}","でたらめな時刻: 既知 → 不明+A", condA="belief_ig", condB="belief_ig")
