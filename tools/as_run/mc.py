import sys,json
from scipy.stats import binomtest
d=sys.argv[1]; pairs=[p.split(":") for p in sys.argv[2:]]
R={}
import glob
for f in glob.glob(d+"/*.jsonl"):
    for l in open(f):
        r=json.loads(l); R[(r["cond"],r["task"],r["ep"])]=r
ks=sorted({(t,e) for c,t,e in R})
def val(k):
    r=next(R[(c,)+k] for c in ("habit","fuse_nll","fuse_obj") if (c,)+k in R and R[(c,)+k].get("moved"))
    w=r["who"]; return r["moved"][w]>=0.04 and r["moved"][1-w]<=0.01
ks=[k for k in ks if val(k)]
for a,b in pairs:
    x=sum(R[(a,)+k]["result"]=="ok" and R[(b,)+k]["result"]!="ok" for k in ks)
    y=sum(R[(b,)+k]["result"]=="ok" and R[(a,)+k]["result"]!="ok" for k in ks)
    print(f"{d.split('/')[-1]} {a} vs {b}: {x}/{y} p={binomtest(x,x+y).pvalue:.1e}")
