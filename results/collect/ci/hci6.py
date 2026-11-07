exec(open("hci4.py").read().split('print("=== 押す時刻が決まっている')[0].replace('"amem2tu", "amtons"', '"amem2tu", "amtons", "am3"'))
def p1(A,B,creep,lab):
    up=dn=n=sa=sb=wa=wb=0
    for sc in ("sp","ob"):
        a,b=tab(nm(A,"s1",sc,creep),creep),tab(nm(B,"s1",sc,creep),creep)
        if a is None or b is None: print("  無い",A,B,sc); continue
        ks=set(a)&set(b); m=len(ks)
        x=sum(b[k][0] for k in ks)/m-sum(a[k][0] for k in ks)/m
        print(f"   {sc}: n={m} 成功 {sum(a[k][0] for k in ks)/m:.3f}→{sum(b[k][0] for k in ks)/m:.3f}  違う物 {sum(a[k][1] for k in ks)/m:.3f}→{sum(b[k][1] for k in ks)/m:.3f}")
    pooled(A,B,creep,lab)
for A,B,cr,lab in (("amtons_{s}_{sc}","am3tons_{s}_{sc}",False,"急: A2+周辺化 → A3+周辺化"),("tons_{s}_{sc}","am3tons_{s}_{sc}",False,"急: 周辺化 → A3+周辺化"),("am3tons_{s}_{sc}","wm2_{s}_{sc}",False,"急: A3+周辺化 → 既知"),
                   ("amtons_{s}_{sc}_creep","am3tons_{s}_{sc}_creep",True,"緩: A2+周辺化 → A3+周辺化"),("tons_{s}_{sc}_creep","am3tons_{s}_{sc}_creep",True,"緩: 周辺化 → A3+周辺化"),("wm2_{s}_{sc}_creep","am3tons_{s}_{sc}_creep",True,"緩: 既知 → A3+周辺化"),("tunk_{s}_{sc}_creep","am3tons_{s}_{sc}_creep",True,"緩: 不明 → A3+周辺化"),
                   ("drandam_{s}_{sc}:belief_ig","drandam3_{s}_{sc}:belief_ig",False,"でたらめ: A2 → A3"),("drand_{s}_{sc}:belief_ig","drandam3_{s}_{sc}:belief_ig",False,"でたらめ: 既知 → A3")):
    print("==",lab); p1(A,B,cr,lab)
