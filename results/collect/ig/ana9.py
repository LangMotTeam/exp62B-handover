exec(open("ana3.py").read().split("for sc in")[0])
print(sorted(k for k in R if k.startswith(("tunk","blind","wm2","abl")) and ("nolook" in k or not k.startswith("abl"))))
for s in ("s1","s2","s3"):
  for sc in ("sp","ob"):
    for suf in ("_creep", ""):
      W = R.get(f"wm2_{s}_{sc}{suf}"); T = R.get(f"tunk_{s}_{sc}{suf}")
      if W and T and len(T) >= 100: print(f"=== {s} {sc}{suf}"); pair(W, T, "時刻を知る → 知らない")
    W = R.get(f"wm2_{s}_{sc}_creep"); NL = R.get(f"abl_{s}_nolook_{sc}_creep")
    for lab in ("blind", "blind1"):
      B = R.get(f"{lab}_{s}_{sc}_creep")
      if W and B and len(B) >= 100:
        print(f"=== {s} {sc} {lab}"); pair(W, B, f"見る → {lab}")
        if NL: pair(NL, B, f"見ない(nolook) → {lab}")
