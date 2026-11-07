exec(open("ana3.py").read().split("for sc in")[0])
for sc in ("sp", "ob"):
    print(f"=== {sc} ===")
    W, N = R[f"wm2_s1_{sc}_creep"], R[f"abl_s1_noig_{sc}_creep"]
    for lab, n in (("終点で測る", f"rend_s1_full_{sc}_creep"), ("終点 + 途中でやめる", f"rendstop_s1_full_{sc}_creep")):
        if R.get(n): pair(W, R[n], f"wm2 → {lab}")
