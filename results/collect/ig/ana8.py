exec(open("ana3.py").read().split("for sc in")[0])
for sc in ("sp", "ob"):
    print(f"=== {sc} ===")
    W = R[f"wm2_s1_{sc}_creep"]
    for lab, n in (("続ける κ=0.5（直す前）", f"keep05_s1_full_{sc}_creep"), ("続ける κ=0.5（直した）", f"keep05b_s1_full_{sc}_creep")):
        if R.get(n): pair(W, R[n], f"wm2 → {lab}")
