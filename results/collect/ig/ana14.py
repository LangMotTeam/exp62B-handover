exec(open("ana3.py").read().split("for sc in")[0])
import collections
for n in ("wm2_s1_sp_creep","bgr_s1_sp_creep","wm2_s1_ob_creep","bgr_s1_ob_creep"):
    c=collections.Counter()
    for r in R[n]:
        if r["result"]!="wrong" or not r["dec"]: continue
        bows=[d["pick_bowl"] for d in r["dec"]]
        if r["who"] not in bows: c["never_target"]+=1; continue
        # 最後に who を選んでいた後の最初の乗り換え
        i=max(j for j,b in enumerate(bows) if b==r["who"])
        if i==len(bows)-1: c["last_pick_target(grasp went wrong)"]+=1; continue
        d=r["dec"][i+1]; G=np.array(d["G"]); cb=np.array(d["cand_bowls"])
        q=d.get("q"); 
        has=(cb==r["who"]).any()
        c["switch: cand_to_target_exists" if has else "switch: no_cand_to_target"]+=1
    print(n, dict(c))
