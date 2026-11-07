exec(open("ana3.py").read().split("for sc in")[0])
for n, base in (("cwarp_s1_sp_creep","wm2_s1_sp_creep"),("cwarp_s1_ob_creep","wm2_s1_ob_creep"),
                ("cwarptu_s1_sp","tunk_s1_sp"),("cwarptu_s1_ob","tunk_s1_ob"),
                ("drand_s1_sp","wm2_s1_sp"),("drand_s1_ob","wm2_s1_ob")):
    if R.get(n) and len(R[n]) >= 20: print("===", n, len(R[n])); pair(R[base], R[n], f"{base} → {n}")
