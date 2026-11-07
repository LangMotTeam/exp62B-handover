import json,glob,collections
from scipy.stats import binomtest
def L(d):
    R=collections.defaultdict(dict)
    for f in glob.glob(f"c6/{d}/*.jsonl"):
        for l in open(f):
            r=json.loads(l); R[r["cond"]][(r["task"],r["ep"])]=r
    return R
def summ(R):
    for c,D in R.items():
        n=len(D); res=collections.Counter(r["result"] for r in D.values())
        bc=[ (r.get("belief0") or {}).get("q") for r in D.values()]
        pr=[r.get("pstar_right") for r in D.values() if r.get("pstar_right") is not None]
        lk=sum(1 for r in D.values() if r.get("looks"))
        print(f"  {c:10s} n={n} succ={res['ok']/n:.2f} res={dict(res)} pstar_right={sum(pr)/max(1,len(pr)):.2f}({len(pr)}) look={lk/n:.2f}")
    return R
def mc(A,B):
    b01=b10=0
    for k in A.keys()&B.keys():
        x=A[k]["result"]=="ok"; y=B[k]["result"]=="ok"; b01+=y and not x; b10+=x and not y
    return f"{b01}/{b10} p={binomtest(b01,b01+b10).pvalue:.2g}" if b01+b10 else "-"
X={}
for d in ["s1_task_sp_ho","s1_task_sp_img","s1_task_sp_none","s1_task_ob_ho","s1_task_ob_img","s1_task_ob_none","lang_task_sp","pb_task_sp_img"]:
    print(d); X[d]=summ(L(d))
for t in "sp","ob":
    H=X[f"s1_task_{t}_ho"]
    for d in ["img","none"]:
        B=X[f"s1_task_{t}_{d}"]["belief_ig"]
        print(t,d,"vs habit",mc(H["habit"],B),"vs oracle",mc(H["oracle"],B))
P=X["pb_task_sp_img"]; print("pb img vs habit",mc(P["habit"],P["belief_ig"]),"vs oracle",mc(P["oracle"],P["belief_ig"]))
Lg=X["lang_task_sp"]["habit"]; print("lang vs s1 img",mc(Lg,X["s1_task_sp_img"]["belief_ig"]),"lang vs pb img",mc(Lg,P["belief_ig"]))
