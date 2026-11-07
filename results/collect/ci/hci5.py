exec(open("hci4.py").read().split('print("=== 押す時刻が決まっている')[0])
for A, B, lab in (("wm2_{s}_{sc}_creep", "amtons_{s}_{sc}_creep", "既知 → A+周辺化"), ("tons_{s}_{sc}_creep", "amtons_{s}_{sc}_creep", "周辺化 → A+周辺化"),
                  ("tunk_{s}_{sc}_creep", "amtons_{s}_{sc}_creep", "不明 → A+周辺化")):
    cmp(A, B, True, lab); pooled(A, B, True, lab)
