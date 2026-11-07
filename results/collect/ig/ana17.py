exec(open("ana3.py").read().split("for sc in")[0])
import collections
for sc in ("sp","ob"):
    B=[r for r in R[f"drand_s1_{sc}"] if r["cond"]=="belief_ig"]
    for lo,hi in ((8,24),(24,41)):
        b=[r for r in B if lo<=r["nudge_at"]<hi]
        pr=np.mean([bool(r["pstar_right"]) for r in b])
        # 最後の q で who が最大か
        qr=np.mean([ (np.argmax(r["hist"][-1]["q"]) if r["hist"] else -1)==np.argmin([np.linalg.norm(np.array(p[:2])) for p in r["pts"]]) for r in b]) if False else None
        c=collections.Counter(r["result"] for r in b)
        gb=[r for r in b if r["grasp"]]
        # 掴んだ物が押された物か / 掴んだ時刻 vs nudge
        gw=collections.Counter(("grasp_who" if r["grasp"]["bowl"]==r["who"] else "grasp_other", r["grasp"]["step"]<r["nudge_at"]+10, r["result"]) for r in gb)
        print(sc, lo, hi, "pstar_right", round(pr,2), dict(c))
        for k,v in sorted(gw.items()): print("    ", k, v)
