exec(open("ana3.py").read().split("for sc in")[0])
for n, base in (("acwtu_s1_sp","tunk_s1_sp"),("acwtu_s1_ob","tunk_s1_ob"),("acwtu_s1_sp","amem2tu_s1_sp"),("acwtu_s1_ob","amem2tu_s1_ob"),
                ("cwarp_s1_sp_creep","wm2_s1_sp_creep"),("cwarp_s1_ob_creep","wm2_s1_ob_creep")):
    if R.get(n) and len(R[n]) >= 20: print("===", n, len(R[n])); pair(R[base], R[n], f"{base} → {n}")
def ok(rs): return np.mean([r["result"]=="ok" for r in rs]), np.mean([r["result"]=="wrong" for r in rs]), len(rs)
for sc in ("sp","ob"):
    D={}
    for n in ("drand","drandtu","drandam","drandcw"):
        for r in R.get(f"{n}_s1_{sc}",[]): D.setdefault((n,r["cond"]),[]).append(r)
    for k,v in sorted(D.items()):
        e=[r for r in v if r["nudge_at"]<24]; l=[r for r in v if r["nudge_at"]>=24]
        print(sc,k,"all %.2f wr %.2f n=%d"%ok(v),"| early %.2f wr %.2f n=%d"%ok(e),"| late %.2f wr %.2f n=%d"%ok(l))
