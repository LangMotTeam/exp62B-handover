exec(open("ana3.py").read().split("for sc in")[0])
for s in ("s1","s2","s3"):
  for sc in ("sp","ob"):
    for suf in ("", "_creep"):
      W, T, O = R.get(f"wm2_{s}_{sc}{suf}"), R.get(f"tunk_{s}_{sc}{suf}"), R.get(f"tons_{s}_{sc}{suf}")
      if W and O and len(O) >= 50:
        print(f"=== {s} {sc}{suf}"); pair(W, O, "時刻を知る → 始まりを周辺化")
        if T: pair(T, O, "知らない → 始まりを周辺化")
