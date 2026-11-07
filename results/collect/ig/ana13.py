exec(open("ana3.py").read().split("for sc in")[0])
def flip(rs):
    n=0; m=0
    for r in rs:
        if r["result"]!="wrong" or not r["hist"]: continue
        q=r["hist"][-1]["q"]; pts=r["pts"]
        # 正しい物を信じていたのに違う物: 最後の q の最大の仮説が who に近いか（moved の大きい方は who）
        m+=1
        dec=r["dec"]
        if dec and max(q)>0.9:
            bows=[d["pick_bowl"] for d in dec]
            if r["who"] in bows and bows[-1]!=r["who"]: n+=1
    return n, m, len(rs)
for n in ("wm2_s1_sp_creep","bgr_s1_sp_creep","wm2_s1_ob_creep","bgr_s1_ob_creep"):
    print(n, flip(R[n]))
# bgr での罰の効き: 最後の判断で選んだ候補の種類
import collections
for n in ("wm2_s1_sp_creep","bgr_s1_sp_creep"):
    c=collections.Counter(d["pick"][:4] for r in R[n] for d in r["dec"]); print(n, c.most_common(6))
