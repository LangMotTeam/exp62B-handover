import json, numpy as np
from math import comb
R = {}
for h in ("nii0", "nii1", "aloha"):
    for k, v in json.load(open(f"{h}.json")).items():
        if len(v) > len(R.get(k, [])): R[k] = v
def mcn(b, c):
    n = b + c; k = min(b, c)
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)
def summ(rs):
    res = np.array([r["result"] for r in rs]); ls = [sum(l["t1"] - l["t0"] for l in (r["looks"] or [])) for r in rs]
    g = [r["grasp"]["step"] for r in rs if r.get("grasp")]
    return f"成功 {np.mean(res=='ok'):.3f} 違う物 {np.mean(res=='wrong'):.3f} 時間切れ {np.mean(res=='timeout'):.3f} 見た割合 {np.mean([bool(r['looks']) for r in rs]):.2f} 見たステップ {np.mean(ls):.1f} 掴んだ時 {np.median(g):.0f}"
def pair(A, B, lab):
    a = {(r["task"], r["ep"]): r for r in A}; b = {(r["task"], r["ep"]): r for r in B}
    ks = sorted(set(a) & set(b))
    sa = [a[k]["result"] == "ok" for k in ks]; sb = [b[k]["result"] == "ok" for k in ks]
    up = sum((not x) and y for x, y in zip(sa, sb)); dn = sum(x and (not y) for x, y in zip(sa, sb))
    wa = [a[k]["result"] == "wrong" for k in ks]; wb = [b[k]["result"] == "wrong" for k in ks]
    print(f"  {lab}: n={len(ks)}  成功 {np.mean(sa):.3f} → {np.mean(sb):.3f}（{up}/{dn}, p={mcn(up, dn):.2g}）  違う物 {np.mean(wa):.3f} → {np.mean(wb):.3f}")
    print(f"     前: {summ([a[k] for k in ks])}\n     後: {summ([b[k] for k in ks])}")
    return ks
for sc in ("sp", "ob"):
    print(f"=== {sc} ===")
    W, N = R[f"wm2_s1_{sc}_creep"], R[f"abl_s1_noig_{sc}_creep"]
    SW, SN = R.get(f"stop_s1_full_{sc}_creep", []), R.get(f"stop_s1_noig_{sc}_creep", [])
    if SW: pair(W, SW, "情報利得あり: 40 ステップ見る → 途中でやめる")
    if SN: pair(N, SN, "情報利得なし: 40 ステップ見る → 途中でやめる")
    if SW and SN: pair(SN, SW, "途中でやめる: 情報利得なし → あり")
    pair(N, W, "参考（従来）: 情報利得なし → あり")
