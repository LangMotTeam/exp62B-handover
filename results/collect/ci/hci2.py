# 査読対応 1・3 の比較の階層区間（ig/ の抽出から）。valid と表は ps のものを使う
import json, sys, numpy as np
exec(open("hci.py").read().replace("for h in (\"nii1\", \"aloha\"):", "for h in (\"nii0\", \"nii1\", \"aloha\"):").split('print("=== 突然の移動')[0].replace('k.startswith("bud_")', 'k.startswith(("bud_", "tunk_", "tons_", "blind"))'))
def pooled(A, B, creep, lab):
    up = dn = n = 0; sa = sb = wa = wb = 0
    for s in ("s1","s2","s3"):
        for sc in ("sp","ob"):
            a, b = tab(nm(A, s, sc, creep), creep), tab(nm(B, s, sc, creep), creep)
            if a is None or b is None: continue
            for k in set(a) & set(b):
                n += 1; sa += a[k][0]; sb += b[k][0]; wa += a[k][1]; wb += b[k][1]
                up += (not a[k][0]) and b[k][0]; dn += a[k][0] and not b[k][0]
    from math import comb
    m = min(up, dn); p = min(1, 2*sum(comb(up+dn, i) for i in range(m+1))/2**(up+dn))
    print(f"   pooled n={n} 成功 {sa/n:.3f}→{sb/n:.3f} ({up}/{dn}, p={p:.2g}) 違う物 {wa/n:.3f}→{wb/n:.3f}")
for creep in (False, True):
    c = "_creep" if creep else ""
    print(f"=== {'徐々' if creep else '突然（有効）'} ===")
    for A, B, lab in (("wm2_{s}_{sc}"+c, "tunk_{s}_{sc}"+c, "時刻を知る → 知らない"), ("wm2_{s}_{sc}"+c, "tons_{s}_{sc}"+c, "時刻を知る → 始まりを周辺化"),
                      ("tunk_{s}_{sc}"+c, "tons_{s}_{sc}"+c, "知らない → 周辺化")):
        cmp(A, B, creep, lab); pooled(A, B, creep, lab)
print("=== 見ない待機（徐々）===")
for A, B, lab in (("wm2_{s}_{sc}_creep", "blind_{s}_{sc}_creep", "見る → 見たものを使わない（2 回）"), ("abl_{s}_nolook_{sc}_creep", "blind_{s}_{sc}_creep", "見ない → 使わない（2 回）"),
                  ("wm2_{s}_{sc}_creep", "blind1_{s}_{sc}_creep", "見る → 使わない（1 回）"), ("abl_{s}_nolook_{sc}_creep", "blind1_{s}_{sc}_creep", "見ない → 使わない（1 回）")):
    cmp(A, B, True, lab); pooled(A, B, True, lab)
