import json, numpy as np
R = {}
for h in ("nii0", "nii1", "aloha"):
    for k, v in json.load(open(f"{h}.json")).items():
        if len(v) > len(R.get(k, [])): R[k] = v
# 見ている区間の中で、最大の確率が 0.8/0.9/0.95 を超えるまでのステップ、終わりの argmax が見る前と変わったか
for c, pat in (("W280", "wm2_{s}_{sc}_creep"), ("N280", "abl_{s}_noig_{sc}_creep")):
    T = {0.8: [], 0.9: [], 0.95: []}; flip = []; n = 0; eig_traj = []
    for s in ("s1", "s2", "s3"):
        for sc in ("sp", "ob"):
            for r in R.get(pat.format(s=s, sc=sc), []):
                for d in r["dec"]:
                    if d.get("eig") is not None: eig_traj.append(np.ptp(d["eig"]))
                for l in r["looks"] or []:
                    hs = [x for x in r["hist"] if l["t0"] <= x["t"] <= l["t1"]]
                    if not hs: continue
                    n += 1
                    for th in T:
                        hit = [x["t"] - l["t0"] for x in hs if max(x["q"]) >= th]
                        T[th].append(hit[0] if hit else np.nan)
                    q0 = [x for x in r["hist"] if x["t"] <= l["t0"]][-1]["q"]
                    flip.append(int(np.argmax(q0)) != int(np.argmax(hs[-1]["q"])))
    print(c, "見た区間", n, " argmax が変わった", f"{np.mean(flip):.3f}")
    for th, v in T.items():
        v = np.array(v, float)
        print(f"   最大の確率 ≥ {th}: 到達 {np.mean(~np.isnan(v)):.3f}、到達までのステップ 中央 {np.nanmedian(v):.0f} / 75% {np.nanpercentile(v,75):.0f} / 90% {np.nanpercentile(v,90):.0f}")
    print("   軌道ごとの eig の幅（候補間の差）: 0 の割合", f"{np.mean(np.array(eig_traj) < 1e-9):.3f}", "最大", f"{np.max(eig_traj):.3f}")
