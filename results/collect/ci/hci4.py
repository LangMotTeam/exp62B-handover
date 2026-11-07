exec(open("hci2.py").read().split("for creep in")[0].replace('"tunk_", "tons_", "blind"', '"tunk_", "tons_", "blind", "amem2tu", "amtons"'))
import json
for h in ("nii0", "nii1", "aloha"):
    for k, v in json.load(open(f"../ig/{h}.json")).items():
        if k.startswith("drand"):
            for c in ("habit", "belief_ig"):
                rs = [r for r in v if r.get("cond") == c]
                if rs and len(rs) > len(R.get(k + ":" + c, [])):
                    R[k + ":" + c] = [{kk: r.get(kk) for kk in ps.KEEP} | {"looked": len(r.get("looks") or [])} for r in rs]
print("=== 押す時刻が決まっている（急）")
for A, B, lab in (("tunk_{s}_{sc}", "amem2tu_{s}_{sc}", "不明 → A"), ("tons_{s}_{sc}", "amem2tu_{s}_{sc}", "周辺化 → A"),
                  ("tunk_{s}_{sc}", "amtons_{s}_{sc}", "不明 → A+周辺化"), ("tons_{s}_{sc}", "amtons_{s}_{sc}", "周辺化 → A+周辺化"),
                  ("amem2tu_{s}_{sc}", "amtons_{s}_{sc}", "A → A+周辺化"), ("amtons_{s}_{sc}", "wm2_{s}_{sc}", "A+周辺化 → 既知"),
                  ("play:habit", "amtons_{s}_{sc}", "習慣 → A+周辺化")):
    cmp(A, B, False, lab); pooled(A, B, False, lab)
print("=== 押す時刻がでたらめ")
for A, B, lab in (("drand_{s}_{sc}:habit", "drand_{s}_{sc}:belief_ig", "習慣 → 既知"), ("drand_{s}_{sc}:belief_ig", "drandam_{s}_{sc}:belief_ig", "既知 → 不明+A"),
                  ("drand_{s}_{sc}:habit", "drandam_{s}_{sc}:belief_ig", "習慣 → 不明+A"), ("drandtu_{s}_{sc}:belief_ig", "drandam_{s}_{sc}:belief_ig", "不明 → 不明+A"),
                  ("drandton_{s}_{sc}:belief_ig", "drandam_{s}_{sc}:belief_ig", "周辺化 → 不明+A"), ("drandam_{s}_{sc}:belief_ig", "drandamton_{s}_{sc}:belief_ig", "A → A+周辺化"),
                  ("drand_{s}_{sc}:belief_ig", "drandcw_{s}_{sc}:belief_ig", "既知 → 既知+C")):
    cmp(A, B, False, lab); pooled(A, B, False, lab)
