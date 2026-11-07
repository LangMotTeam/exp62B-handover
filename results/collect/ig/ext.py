# 各エピソードを小さな行に: 結果・時間・見た区間・各判断の G/eig/look・確率の履歴
import glob, json, os, sys
out = {}
for d in sorted(glob.glob(os.path.expanduser("~/work/outputs/eval/b62dev/*"))):
    n = os.path.basename(d)
    if not (n.startswith(("wm2_s", "abl_s")) and ("noig" in n or "nolook" in n or n.startswith("wm2")) or n.startswith(("bud_", "stop_s", "selfm", "rend", "keep", "tunk_", "blind", "tons_", "amem", "bgr", "cwarp", "abc", "undo", "drand", "acw", "amtons", "am3"))):
        continue
    f = os.path.join(d, "efe.jsonl")
    if not os.path.exists(f):
        continue
    rows = []
    for r in map(json.loads, open(f)):
        rows.append({k: r.get(k) for k in ("cond", "nudge_at", "task", "ep", "who", "moved", "result", "steps", "looks", "grasp", "pstar_right")}
                    | {"dec": [{k: x.get(k) for k in ("step", "pick", "pick_bowl", "cand_bowls", "G", "eig", "q", "look", "looking")} for x in r.get("decisions") or []],
                       "hist": [{"t": h["t"], "q": h["q"]} for h in (r.get("belief") or {}).get("hist", [])],
                       "pts": (r.get("belief") or {}).get("pts")})
    out[n] = rows
json.dump(out, sys.stdout)
