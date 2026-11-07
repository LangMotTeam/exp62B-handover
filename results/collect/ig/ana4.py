import json, numpy as np
R = {}
for h in ("nii1", "aloha"):
    for k, v in json.load(open(f"{h}.json")).items():
        if len(v) > len(R.get(k, [])): R[k] = v
# 見終わった時点と、最後の判断で向かった物が正しいか。掴んだ物が正しいか
for sc in ("sp", "ob"):
  for n in (f"wm2_s1_{sc}_creep", f"stop_s1_full_{sc}_creep", f"abl_s1_noig_{sc}_creep", f"stop_s1_noig_{sc}_creep"):
    rs = R.get(n, [])[:183 if sc == "sp" else 153]
    first = []; last = []; gr = []; endq = []; tl = []
    for r in rs:
        ds = r["dec"]
        if not ds: continue
        L = r["looks"] or []
        if L:
            t1 = L[0]["t1"]; aft = [d for d in ds if d["step"] > t1]
            if aft: first.append(aft[0]["pick_bowl"] == r["who"]); tl.append(t1)
        last.append(ds[-1]["pick_bowl"] == r["who"])
        if r.get("grasp"): gr.append(r["grasp"]["bowl"] == r["who"])
    print(f"{n:28s} 見た後の最初の判断が正しい {np.mean(first):.3f}(n={len(first)}, 見終わり中央 {np.median(tl) if tl else -1:.0f})  最後の判断 {np.mean(last):.3f}  掴んだ物が正しい {np.mean(gr):.3f}(n={len(gr)})")
