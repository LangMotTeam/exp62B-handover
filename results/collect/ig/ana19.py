exec(open("ana18.py").read().split("def ok")[0].split("for n, base")[0])
def ok(rs): return np.mean([r["result"]=="ok" for r in rs]), np.mean([r["result"]=="wrong" for r in rs]), len(rs)
for sc in ("sp","ob"):
    D={}
    for n in ("drand","drandtu","drandam","drandcw"):
        for r in R.get(f"{n}_s1_{sc}",[]): D.setdefault((n,r["cond"]),[]).append(r)
    for k,v in sorted(D.items()):
        e=[r for r in v if r["nudge_at"]<24]; l=[r for r in v if r["nudge_at"]>=24]
        print(sc,k,"all %.2f wr %.2f n=%d"%ok(v),"| early %.2f wr %.2f n=%d"%ok(e),"| late %.2f wr %.2f n=%d"%ok(l))
    bi={(r["task"],r["ep"]):r for r in D[("drand","belief_ig")]}
    for n in ("drandtu","drandam","drandcw"):
        if (n,"belief_ig") in D: pair(D[("drand","belief_ig")], D[(n,"belief_ig")], f"{sc} drand(既知) → {n}")
    if ("drandtu","belief_ig") in D and ("drandam","belief_ig") in D: pair(D[("drandtu","belief_ig")], D[("drandam","belief_ig")], f"{sc} drandtu → drandam")
