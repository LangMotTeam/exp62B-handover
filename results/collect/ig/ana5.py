import json, numpy as np
R = {}
for h in ("nii1", "aloha"):
    for k, v in json.load(open(f"{h}.json")).items():
        if len(v) > len(R.get(k, [])): R[k] = v
# 見た後の最初の判断 → 掴む前の最後の判断で、向かう物が入れ替わったか（正→誤 / 誤→正）、入れ替わった時刻。見なかったエピソードも、step 24・49 の時点で同じことを見る
for sc in ("sp", "ob"):
  for n in (f"wm2_s1_{sc}_creep", f"stop_s1_full_{sc}_creep", f"abl_s1_noig_{sc}_creep", f"stop_s1_noig_{sc}_creep"):
    rs = R.get(n, [])[:183 if sc == "sp" else 153]
    if not rs: continue
    cw = wc = m = 0; ts = []; res = {"ok": 0, "wrong": 0, "timeout": 0}
    for r in rs:
        L = r["looks"] or []
        if not L: continue
        ds = [d for d in r["dec"] if d["step"] > L[0]["t1"]]
        if not ds: continue
        m += 1
        a0 = ds[0]["pick_bowl"] == r["who"]
        fl = [d for d in ds if (d["pick_bowl"] == r["who"]) != a0]
        if a0 and fl: cw += 1; ts.append(fl[0]["step"]); res[r["result"]] = res.get(r["result"], 0) + 1
        if (not a0) and fl: wc += 1
    print(f"{n:26s} 見たエピソード {m}: 正→誤 {cw/m:.3f}（時刻 中央 {np.median(ts) if ts else -1:.0f}、結果 {res}） 誤→正 {wc/m:.3f}")
