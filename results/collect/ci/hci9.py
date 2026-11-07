exec(open("hci6.py").read().split("for A,B,cr,lab in")[0])
for A,B,lab in (("tunk_{s}_{sc}_creep","amem2tu_{s}_{sc}_creep","緩: 不明 → A"),("wm2_{s}_{sc}_creep","amem2tu_{s}_{sc}_creep","緩: 既知 → A"),("play:habit","amem2tu_{s}_{sc}_creep","緩: 習慣 → A")):
    cmp(A,B,True,lab); pooled(A,B,True,lab)
for A,B,lab in (("play:habit","amem2tu_{s}_{sc}","急: 習慣 → A"),("amem2tu_{s}_{sc}","wm2_{s}_{sc}","急: A → 既知")):
    cmp(A,B,False,lab); pooled(A,B,False,lab)
