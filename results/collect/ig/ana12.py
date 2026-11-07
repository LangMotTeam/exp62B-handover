exec(open("ana3.py").read().split("for sc in")[0])
for n, base in (("amem2_s1_sp_creep","wm2_s1_sp_creep"),("amem2_s1_ob_creep","wm2_s1_ob_creep"),("amem2tu_s1_sp","wm2_s1_sp"),("amem2tu_s1_ob","wm2_s1_ob"),
                ("amem2tu_s1_sp","tunk_s1_sp"),("amem2tu_s1_ob","tunk_s1_ob"),("bgr_s1_sp_creep","wm2_s1_sp_creep"),("bgr_s1_ob_creep","wm2_s1_ob_creep")):
    if R.get(n) and len(R[n]) >= 20: print("===", n); pair(R[base], R[n], f"{base} → {n}")
