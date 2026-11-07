exec(open("hci2.py").read().split("for creep in")[0])
for A, B, lab in (("play:habit", "tunk_{s}_{sc}", "習慣 → 知らない"), ("play:habit", "tons_{s}_{sc}", "習慣 → 周辺化"), ("play:fuse_nll", "tons_{s}_{sc}", "WM の驚き（時刻既知）→ 周辺化")):
    cmp(A, B, False, lab); pooled(A, B, False, lab)
