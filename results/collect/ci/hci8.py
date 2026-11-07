exec(open("hci6.py").read().split("for A,B,cr,lab in")[0].replace('"am3"', '"am3", "cwarp", "acw", "bgr"'))
for A,B,cr,lab in (("wm2_{s}_{sc}_creep","cwarp_{s}_{sc}_creep",True,"緩: wm2 → C"),("amem2tu_{s}_{sc}","acwtu_{s}_{sc}",False,"急不明: A → A+C"),("tunk_{s}_{sc}","cwarptu_{s}_{sc}",False,"急不明: 不明 → C"),
                   ("wm2_{s}_{sc}_creep","bgr_{s}_{sc}_creep",True,"緩: wm2 → B")):
    print("==",lab); p1(A,B,cr,lab)
import numpy as np
for n in ("amem2tu_s1_sp","acwtu_s1_sp","amem2tu_s1_ob","acwtu_s1_ob","wm2_s1_sp_creep","cwarp_s1_sp_creep"):
    if n in R: print(n, "looked", np.mean([r["looked"]>0 for r in R[n]]))
