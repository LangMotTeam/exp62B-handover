exec(open("hci6.py").read().split("for A,B,cr,lab in")[0])
for A,B,cr,lab in (("tunk_{s}_{sc}_creep","amem2tu_{s}_{sc}_creep",True,"緩: 不明 → A2"),("tunk_{s}_{sc}_creep","am3tu_{s}_{sc}_creep",True,"緩: 不明 → A3"),("wm2_{s}_{sc}_creep","amem2tu_{s}_{sc}_creep",True,"緩: 既知 → A2"),("wm2_{s}_{sc}_creep","am3tu_{s}_{sc}_creep",True,"緩: 既知 → A3"),
                   ("amem2tu_{s}_{sc}","am3tu_{s}_{sc}",False,"急: A2 → A3"),("tunk_{s}_{sc}","am3tu_{s}_{sc}",False,"急: 不明 → A3")):
    print("==",lab); p1(A,B,cr,lab)
