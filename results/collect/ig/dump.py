import json, numpy as np, os
k = 0.01; gam = {'a_chk': 0.0316, 'w_chk': 0.0562, 'a_mov': 0.01, 'w_mov': 0.0}
for n in ("dump_stop_s1_ob", "dump_full_s1_ob"):
    print("=====", n)
    for r in map(json.loads, open(os.path.expanduser(f"~/work/outputs/eval/b62dev/{n}/efe.jsonl"))):
        dm = r.get("evdump") or []
        print(f"-- task {r['task']} ep {r['ep']} who {r['who']} {r['result']} steps {r['steps']} looks {[(l['t0'], l['t1']) for l in r['looks'] or []]} grasp {r.get('grasp')}")
        hist = {h["t"]: h["q"] for h in r["belief"]["hist"]}
        for x in dm:
            t = x["t"]
            if t % 6 and t not in (24, 26): continue
            if t > 130: break
            p = np.array(x["p"]); tr = x.get("true")
            ci = int(np.argmin(np.linalg.norm(p[:, :2] - np.array(tr)[None, :2], axis=1))) if tr else -1
            s = []
            for cam, c in x["cam"].items():
                g = gam[f"{cam}_{'chk' if x['chk'] else 'mov'}"]
                D = c["D"]
                ll = ["  -  " if v is None else f"{g * 0.5 * (v[0] * k / (1 + k) - v[1] * D * np.log1p(k)):+.2f}({v[1]})" for v in c["g"]]
                s.append(f"{cam}:{' '.join(ll)}")
            q = hist.get(t)
            print(f"   t={t:3d} 正={ci} still={int(bool(x['chk']))} q={q} | " + " | ".join(s) + f" | p={np.round(p[:, :2], 3).tolist()}")
