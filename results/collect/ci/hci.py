# 主な比較の、シードを含めた階層ブートストラップ 95% 区間（シードを取り直し、その中で場面ごとにエピソードを取り直す）
import json, sys, numpy as np
sys.argv = ["x"]; import ps
R = {}
for h in ("nii0", "nii1", "aloha"):
    ps.merge(R, json.load(open(f"{h}.json")))
ps.alias(R)
# 400 ステップ（bud_*）は collect の外なので ig/ の抽出から足す
for h in ("nii1", "aloha"):
    for k, v in json.load(open(f"../ig/{h}.json")).items():
        if k.startswith("bud_") and len(v) > len(R.get(k, [])):
            R[k] = [{kk: r.get(kk) for kk in ps.KEEP} | {"looked": len(r.get("looks") or []), "cond": "belief_ig"} for r in v]
SUF = {"s1": "", "s2": "_s2", "s3": "_s3"}
SC = {"sp": "spatial", "ob": "object"}
def nm(kind, s, sc, creep):
    c = "_creep" if creep else ""
    if kind.startswith("play:"):
        return f"exp62B_play_objft{SUF[s]}_{SC[sc]}|{kind[5:]}"
    return kind.format(s=s, sc=sc, c=c)
def tab(n, creep):
    return ps.table(R[n], creep) if n in R else None
def cmp(A, B, creep, lab, n_boot=4000, seed=0):
    per = {}
    for s in ("s1", "s2", "s3"):
        for sc in ("sp", "ob"):
            a, b = tab(nm(A, s, sc, creep), creep), tab(nm(B, s, sc, creep), creep)
            if a is None or b is None:
                print(f"  （{lab}: {s} {sc} が無い: {nm(A, s, sc, creep) if a is None else nm(B, s, sc, creep)}）"); continue
            ks = sorted(set(a) & set(b))
            per.setdefault(s, []).append((np.array([a[k][0] for k in ks], float), np.array([b[k][0] for k in ks], float),
                                          np.array([a[k][1] for k in ks], float), np.array([b[k][1] for k in ks], float)))
    seeds = sorted(per)
    def stat(sel, idx):     # 成功の差、違う物の差
        ds, dw = [], []
        for s, ii in zip(sel, idx):
            for (a, b, wa, wb), j in zip(per[s], ii):
                ds.append((b[j] - a[j]).mean()); dw.append((wb[j] - wa[j]).mean())
        return np.mean(ds), np.mean(dw)
    base = stat(seeds, [[np.arange(len(x[0])) for x in per[s]] for s in seeds])
    rng = np.random.default_rng(seed); bs = []
    for _ in range(n_boot):
        sel = [seeds[i] for i in rng.integers(len(seeds), size=len(seeds))]
        bs.append(stat(sel, [[rng.integers(len(x[0]), size=len(x[0])) for x in per[s]] for s in sel]))
    bs = np.array(bs)
    lo, hi = np.percentile(bs, [2.5, 97.5], axis=0)
    n = sum(len(x[0]) for s in seeds for x in per[s])
    print(f"{lab:46s} n={n:5d} シード {len(seeds)}  成功の差 {base[0]:+.3f} [{lo[0]:+.3f}, {hi[0]:+.3f}]  違う物の差 {base[1]:+.3f} [{lo[1]:+.3f}, {hi[1]:+.3f}]")
print("=== 突然の移動（有効なエピソード）: B − A ===")
for A, B, lab in (("play:habit", "play:fuse_nll", "習慣 → WM の驚き"), ("play:fuse_nll", "wm2_{s}_{sc}", "WM の驚き → 完全版"),
                  ("wm2_{s}_{sc}", "play:oracle", "完全版 → 正解"), ("play:habit", "wm2_{s}_{sc}", "習慣 → 完全版")):
    cmp(A, B, False, lab)
print("=== 徐々の移動: B − A（B = 完全版）===")
for A, lab in (("old_{s}_habit_{sc}_creep", "習慣"), ("old_{s}_fuse_{sc}_creep", "WM の驚き（確認フレーム）"), ("old_{s}_belief_{sc}_creep", "信念"),
               ("old_{s}_belrf_{sc}_creep", "信念 + 計画の推論"), ("abl_{s}_nolook_{sc}_creep", "見る行動なし"), ("abl_{s}_noig_{sc}_creep", "α = 0"),
               ("abl_{s}_nohab_{sc}_creep", "λ = 0")):
    cmp(A, "wm2_{s}_{sc}_creep", True, lab)
cmp("bud_{s}_noig_{sc}_creep", "bud_{s}_full_{sc}_creep", True, "400 ステップ: α = 0 → 完全版")
print("=== 追加 ===")
for A, lab in (("rev_{s}_{sc}_creep_rand", "ランダムな仮説"), ("sens_{s}_ref0_{sc}_creep", "計画の推論なし"), ("old_{s}_lookrf_{sc}_creep", "手で決めた証拠"),
               ("old_{s}_a0rf_{sc}_creep", "手で決めた証拠 α=0")):
    cmp(A, "wm2_{s}_{sc}_creep", True, lab)
