exec(open("ana3.py").read().split("for sc in")[0])
import collections
def split(n):
    d=collections.defaultdict(list)
    for r in R.get(n,[]): d[r["cond"]].append(r)
    return d
for sc in ("sp","ob"):
    D=split(f"drand_s1_{sc}"); print(sc, {k:len(v) for k,v in D.items()})
    if D.get("habit") and D.get("belief_ig"):
        pair(D["habit"], D["belief_ig"], f"drand {sc}: habit → belief_ig(時刻既知)")
        # nudge 時刻別
        for lo,hi in ((8,16),(16,24),(24,32),(32,41)):
            b=[r for r in D["belief_ig"] if lo<=r["nudge_at"]<hi]; h=[r for r in D["habit"] if lo<=r["nudge_at"]<hi]
            print(f"   nudge {lo}-{hi}: habit {np.mean([r['result']=='ok' for r in h]):.2f} (n={len(h)})  belief {np.mean([r['result']=='ok' for r in b]):.2f} 違う物 {np.mean([r['result']=='wrong' for r in b]):.2f} (n={len(b)})")
