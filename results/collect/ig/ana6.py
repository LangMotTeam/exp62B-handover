exec(open("ana3.py").read().split("for sc in")[0])
for sc in ("sp", "ob"):
    print(f"=== {sc} ===")
    W, N = R[f"wm2_s1_{sc}_creep"], R[f"abl_s1_noig_{sc}_creep"]
    for lab, n in (("途中でやめる", f"stop_s1_full_{sc}_creep"), ("腕を除く", f"selfm_s1_full_{sc}_creep"), ("腕を除く + 途中でやめる", f"selfmstop_s1_full_{sc}_creep")):
        if R.get(n): pair(W, R[n], f"wm2 → {lab}")
    if R.get(f"stop_s1_noig_{sc}_creep"): pair(N, R[f"stop_s1_noig_{sc}_creep"], "情報利得なし → 途中でやめる")
