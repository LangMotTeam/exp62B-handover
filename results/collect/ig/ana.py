import json, numpy as np, sys
from math import comb
R = {}
for h in ("nii0", "nii1", "aloha"):
    for k, v in json.load(open(f"{h}.json")).items():
        if len(v) > len(R.get(k, [])): R[k] = v
def mcn(b, c):
    n = b + c; k = min(b, c)
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)
def H(q):
    q = np.asarray(q, float); return float(-(q * np.log(q + 1e-12)).sum())
def qat(hist, t):
    c = [x for x in hist if x["t"] <= t]
    return c[-1]["q"] if c else (hist[0]["q"] if hist else None)
creep = sys.argv[1] == "creep"
sfx = "_creep" if creep else ""
def valid(r):
    if creep: return True
    m = r["moved"]; w = r["who"]
    return bool(m) and m[w] >= 0.04 and all(m[o] <= 0.01 for o in range(len(m)) if o != w)
names = lambda s, sc: {"W280": f"wm2_{s}_{sc}{sfx}", "N280": f"abl_{s}_noig_{sc}{sfx}", "W400": f"bud_{s}_full_{sc}{sfx}", "N400": f"bud_{s}_noig_{sc}{sfx}"}
agg = {c: [] for c in ("W280", "N280", "W400", "N400")}
for s in ("s1", "s2", "s3"):
    for sc in ("sp", "ob"):
        for c, n in names(s, sc).items():
            if n in R: agg[c] += [dict(r, _k=(s, sc, r["task"], r["ep"])) for r in R[n] if valid(r)]
print("=== 結果の内訳（", "徐々" if creep else "突然・有効", "）")
for c, rs in agg.items():
    if not rs: continue
    res = np.array([r["result"] for r in rs])
    nl = np.array([len(r["looks"] or []) for r in rs]); ls = np.array([sum(l["t1"] - l["t0"] for l in (r["looks"] or [])) for r in rs])
    fl = [r["looks"][0]["t0"] for r in rs if r["looks"]]
    g = [r["grasp"]["step"] for r in rs if r.get("grasp")]
    print(f"{c} n={len(rs)} 成功 {np.mean(res=='ok'):.3f} 違う物 {np.mean(res=='wrong'):.3f} 時間切れ {np.mean(res=='timeout'):.3f} 他 {np.mean(~np.isin(res,['ok','wrong','timeout'])):.3f}"
          f" | 見た回数 {nl.mean():.2f} 見た割合 {np.mean(nl>0):.2f} 見たステップ {ls.mean():.1f} 初めに見た時 {np.median(fl) if fl else -1:.0f} 掴んだ時(中央) {np.median(g):.0f}"
          f" | 成功の時間(中央) {np.median([r['steps'] for r in rs if r['result']=='ok']):.0f}")
    # 結果ごとの見たステップ
    print("    結果ごとの見たステップ: " + "  ".join(f"{k} {ls[res==k].mean():.1f}" for k in ("ok", "wrong", "timeout") if (res == k).any()))
for A, B in (("N280", "W280"), ("N400", "W400"), ("W280", "W400"), ("N280", "N400")):
    a = {r["_k"]: r for r in agg[A]}; b = {r["_k"]: r for r in agg[B]}
    ks = sorted(set(a) & set(b))
    if not ks: continue
    M = {}
    for k in ks: M[(a[k]["result"], b[k]["result"])] = M.get((a[k]["result"], b[k]["result"]), 0) + 1
    print(f"--- {A} → {B} n={len(ks)}: " + "  ".join(f"{x}→{y} {v}" for (x, y), v in sorted(M.items()) if x != y))
    # 時間切れで失った分: 成功→時間切れ のエピソードの見たステップ
    lost = [k for k in ks if a[k]["result"] == "ok" and b[k]["result"] == "timeout"]
    if lost:
        print(f"    {A}成功→{B}時間切れ {len(lost)}: {B}の見たステップ {np.mean([sum(l['t1']-l['t0'] for l in (b[k]['looks'] or [])) for k in lost]):.1f}  {A}の成功の時間 {np.mean([a[k]['steps'] for k in lost]):.0f}")
# 計画の選び方を情報利得が変えたか（α=1）
for c in ("W280", "W400"):
    ch = tot = 0; chb = 0
    for r in agg[c]:
        for d in r["dec"]:
            if d.get("eig") is None: continue
            G = np.array(d["G"]); e = np.array(d["eig"]); tot += 1
            k0 = int(np.argmin(G + e))
            ch += k0 != int(np.argmin(G)); chb += d["cand_bowls"][k0] != d["cand_bowls"][int(np.argmin(G))]
    print(f"{c}: 情報利得で選んだ計画が変わった判断 {ch}/{tot} = {ch/max(tot,1):.3f}、向かう物が変わった {chb/max(tot,1):.3f}")
# 見る判断: G_look と G_best の差、eig の寄与
for c in ("W280", "N280"):
    xs = []
    for r in agg[c]:
        for d in r["dec"]:
            L = d.get("look")
            if L: xs.append((L["G_best"] - L["Gpost"], L["eig"], bool(d.get("looking"))))
    xs = np.array(xs, float)
    if len(xs):
        lk = xs[:, 2] > 0
        print(f"{c}: 見るか判断 {len(xs)} 回、見た {lk.mean():.3f}。G_best−Gpost 中央 {np.median(xs[:,0]):.3f}、eig 中央 {np.median(xs[:,1]):.3f}"
              f"（eig だけで見る側に倒れた: {np.mean((xs[:,0] - 0.2 < 0) & (xs[:,0] - 0.2 + xs[:,1] > 0)):.3f}）")
# 予測した情報利得と、実際に見た区間での不確かさの減り方・正しい物の確率の変化
for c in ("W280", "W400"):
    P = []
    for r in agg[c]:
        looks = r["looks"] or []
        for d in r["dec"]:
            if d.get("looking") and d.get("look"):
                L = [l for l in looks if l["t0"] == d["step"]]
                if not L or not r["hist"]: continue
                q0, q1 = qat(r["hist"], L[0]["t0"]), qat(r["hist"], L[0]["t1"])
                # 正しい物 = 動かした物に一番近い仮説点は分からないので、pstar_right の代わりに argmax が終わりに当たったかを使う
                P.append((d["look"]["eig"], H(q0) - H(q1), H(q0), max(q0), max(q1)))
    P = np.array(P)
    if len(P):
        print(f"{c}: 見た {len(P)} 回。予測 eig 平均 {P[:,0].mean():.3f}、実際の不確かさの減り {P[:,1].mean():.3f}（中央 {np.median(P[:,1]):.3f}）、"
              f"見る前の不確かさ {P[:,2].mean():.3f}、最大の確率 {P[:,3].mean():.3f} → {P[:,4].mean():.3f}、相関 {np.corrcoef(P[:,0], P[:,1])[0,1]:.2f}")
