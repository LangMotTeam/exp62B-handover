import json,glob,numpy as np
F="figdata/"
ok=lambda r: r.get("moved") and r["moved"][r["who"]]>=0.04 and r["moved"][1-r["who"]]<=0.01
def load(pat,cond=None):
    d={}
    for f in glob.glob(pat):
        for l in open(f):
            r=json.loads(l)
            if cond and r["cond"]!=cond: continue
            d[(r["task"],r["ep"])]=r
    return d
def sw(d,valid=None):
    ks=[k for k in d if valid is None or k in valid]
    return np.mean([d[k]["result"]=="ok" for k in ks]),np.mean([d[k]["result"]=="wrong" for k in ks]),len(ks)
SD={"s1":"","s2":"_s2","s3":"_s3"}
def base(sd,s): return F+("exp62B_play_objft_extra_distract/*.jsonl" if (sd,s)==("s1","distract") else f"exp62B_play_objft{SD[sd]}_{s}/*.jsonl")
def extra(sd,s): return F+(f"exp62B_play_objft_extra_{s}/*.jsonl" if sd=="s1" else f"exp62B_play_objft{SD[sd]}_{s}/*.jsonl")
print("== abrupt (valid-filtered)")
for s,t in (("spatial","sp"),("object","ob"),("distract",None)):
    rows={}
    for sd in SD:
        H=load(base(sd,s),"habit"); V={k for k,r in H.items() if ok(r)}
        src={"habit":(base(sd,s),"habit"),"fuse_nll":(base(sd,s),"fuse_nll"),"agent_pix":(extra(sd,s) if sd=="s1" and s=="spatial" else base(sd,s),"agent_pix"),
             "fuse_obj":(extra(sd,s),"fuse_obj"),"agent_vlm":(extra(sd,s),"agent_vlm"),"oracle":(base(sd,s),"oracle")}
        if t: src["lookrf"]=(f"c5/{sd}_i_{t}_lookrf/*.jsonl",None)
        for c,(p,cc) in src.items():
            d=load(p,cc)
            if d: rows.setdefault(c,[]).append((sd,)+sw(d,V))
    print("--",s)
    for c,v in rows.items():
        a=np.array([x[1] for x in v]); w=np.array([x[2] for x in v])
        print(f"  {c:10s} " + " ".join(f"{x[0]}:{x[1]:.2f}/{x[2]:.2f}({x[3]})" for x in v) + f"  mean {a.mean():.2f}±{a.std(ddof=1) if len(a)>1 else 0:.2f} wrong {w.mean():.2f}")
