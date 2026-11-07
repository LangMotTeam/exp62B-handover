"""実験62B（査読対応、2026-10-29）: 論文の表の数（wm2・EFE の項を外す実験・感度・対照）を、エピソードごとの記録から出す。

collect: そのマシンの ~/work/outputs/eval/b62dev/<名前>/efe.jsonl を、表に要る欄だけの JSON（名前 → 記録の並び）にまとめて標準出力へ。
report:  collect の JSON（複数のマシンの分）を合わせて、
  - 行ごと・シードごとの成功・違う物・時間切れ・見た割合（突然の移動は有効なエピソードだけ: 動かした物が 4 cm 以上、他方が 1 cm 以下。
    徐々の移動は全部）、シードの平均 ± 標準偏差
  - 対にした比較（同じ (配置, エピソード)）: シードと場面をまとめた McNemar の正確検定、成功の差の階層ブートストラップ
    （シードを取り直し、その中でエピソードを取り直す）の 95% 区間
名前の決まり: wm2_<s>_<sp|ob>[_creep]、abl_<s>_<項>_<sp|ob>[_creep]、sens_<s>_<設定>_<sp|ob>_creep、rev_<s>_<sp|ob>[_creep]_<対照>。

使い方: python exp62B_paper_stats.py collect > nii0.json
        python exp62B_paper_stats.py report nii0.json nii1.json aloha.json [--seeds s1 s2 s3]
"""
import argparse
import glob
import json
import os
import sys
from math import comb

import numpy as np

KEEP = ("task", "ep", "who", "moved", "result", "cond")


def collect():
    """b62dev の全部の行。1 つの記録に条件が複数あれば「名前|条件」に分ける。"""
    out = {}
    for d in sorted(glob.glob(os.path.expanduser("~/work/outputs/eval/b62dev/*"))):
        n = os.path.basename(d)
        f = os.path.join(d, "efe.jsonl")
        if "fail" in n or not os.path.exists(f):
            continue
        rs = [{k: r.get(k) for k in KEEP} | {"looked": len(r.get("looks") or [])} for r in map(json.loads, open(f))]
        conds = sorted({r["cond"] for r in rs})
        for c in conds:
            out[n if len(conds) == 1 else f"{n}|{c}"] = [r for r in rs if r["cond"] == c]
    # 突然の移動の主表・切り分け（exp62B_seed_run.sh・exp62B_rev_run.sh・exp62B_ablate_run.sh の出力、配置 0〜4 と 5〜9 の 2 つに分けて保存）
    for d in sorted(glob.glob(os.path.expanduser("~/work/outputs/eval/exp62B_play_objft*")) + sorted(glob.glob(os.path.expanduser("~/work/outputs/eval/exp62B_rev_s*")))
                    + sorted(glob.glob(os.path.expanduser("~/work/outputs/eval/exp62B_ablate_*")))):
        rs = [{k: r.get(k) for k in KEEP} | {"looked": len(r.get("looks") or [])}
              for f in sorted(glob.glob(os.path.join(d, "*.jsonl"))) for r in map(json.loads, open(f))]
        for c in sorted({r["cond"] for r in rs}):
            out[f"{os.path.basename(d)}|{c}"] = [r for r in rs if r["cond"] == c]
    json.dump(out, sys.stdout)


# 論文の初版（10/21〜23）の徐々の移動の行は名前の決まりが違う。s2・s3: 習慣・正解 = s<k>_<sp|ob>_ho|habit・|oracle、
# 確認フレーム = s<k>_*_fuse、確率をためる = *_belief、+ 計画の推論 = *_belrf、+ 見る（初版の全部）= *_lookrf（s3 ボウルは *_look_rf）、
# α 0 = *_a0rf。s1 はボウル c3_<条件>_<a|b>、食料品 g_<条件>_<a|b>（a = 配置 0〜4、b = 5〜9、別のマシンで半分ずつ）。
# 新しい決まり（old_<s>_<行>_<sp|ob>_creep）に読み替える。
def alias(R):
    def cat(*ns):
        return sum((R[n] for n in ns), []) if all(n in R for n in ns) else None
    for s in ("s1", "s2", "s3"):
        for sc in ("sp", "ob"):
            m = {k: [[f"{s}_{sc}_{v}"]] for k, v in (("fuse", "fuse"), ("belief", "belief"), ("belrf", "belrf"), ("lookrf", "lookrf"), ("a0rf", "a0rf"))}
            m["habit"], m["oracle"] = [[f"{s}_{sc}_ho|habit"]], [[f"{s}_{sc}_ho|oracle"]]
            m["lookrf"].append([f"{s}_{sc}_look_rf"])
            if s == "s1":
                p = "c3" if sc == "sp" else "g"
                ho = (lambda c: [f"c3_{c}_a", f"c3_{c}_b"]) if sc == "sp" else (lambda c: [f"g_ho_a|{c}", f"g_ho_b|{c}"])
                m["habit"].append(ho("habit"))
                m["oracle"].append(ho("oracle"))
                m["fuse"].append([f"{p}_fuse_a", f"{p}_fuse_b"])
                m["belief"].append([f"{p}_belief_a", f"{p}_belief_b"])
            for k, cands in m.items():
                for ns in cands:
                    rs = cat(*ns)
                    if rs is not None and len(rs) >= 300:
                        R[f"old_{s}_{k}_{sc}_creep"] = rs
                        break


def valid(r, creep):
    if creep:
        return True
    m = r.get("moved")
    return bool(m) and m[r["who"]] >= 0.04 and m[1 - r["who"]] <= 0.01


def table(rs, creep):
    """{(task, ep): (成功, 違う物, 見た)}。"""
    return {(r["task"], r["ep"]): (r["result"] == "ok", r["result"] == "wrong", r["looked"] > 0) for r in rs if valid(r, creep)}


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def boot(pairs_by_seed, n=2000, seed=0):
    """pairs_by_seed: [(A の成功 (m,), B の成功 (m,))]。B − A の成功率の差の 95% 区間（シード → エピソードの順に取り直す）。"""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        ds = []
        for i in rng.integers(len(pairs_by_seed), size=len(pairs_by_seed)):
            a, b = pairs_by_seed[i]
            j = rng.integers(len(a), size=len(a))
            ds.append(b[j].mean() - a[j].mean())
        out.append(np.mean(ds))
    return np.percentile(out, [2.5, 97.5])


def name(kind, s, scene, creep, var=None):
    sc = "_creep" if creep else ""
    if kind == "wm2":
        return f"wm2_{s}_{scene}{sc}"
    if kind == "rev":
        return f"rev_{s}_{scene}{sc}_{var}"
    return f"{kind}_{s}_{var}_{scene}{sc}"


def merge(R, d):
    """複数のマシンの collect を合わせる。同じ名前なら記録の多い方（途中で止めた写しより、全部そろった方）。"""
    for k, v in d.items():
        if len(v) > len(R.get(k, [])):
            R[k] = v


def report(paths, seeds):
    R = {}
    for p in paths:
        merge(R, json.load(open(p)))
    alias(R)

    def get(kind, var, s, scene, creep):
        n = name(kind, s, scene, creep, var)
        return table(R[n], creep) if n in R else None

    rows = [("wm2", None, "wm2（主手法）")] + [("abl", v, f"外す: {v}") for v in ("nolook", "noig", "nohab", "risk", "belief")] \
        + [("sens", v, f"感度: {v}") for v in ("sig03", "sig08", "lc01", "lc04", "a05", "a2", "lam01", "lam05", "ref0", "ref10", "tau05", "tau2")] \
        + [("rev", v, f"対照: {v}") for v in ("noact", "rand")] \
        + [("old", v, f"初版: {v}") for v in ("habit", "oracle", "fuse", "belief", "belrf", "a0rf", "lookrf")]
    for creep in (False, True):
        print(f"\n=== {'徐々の移動' if creep else '突然の移動（有効なエピソード）'} ===")
        for scene in ("sp", "ob"):
            print(f"--- {'ボウル' if scene == 'sp' else '食料品'} ---")
            base = {s: get("wm2", None, s, scene, creep) for s in seeds}
            for kind, var, label in rows:
                per, pairs, b_, c_ = [], [], 0, 0
                for s in seeds:
                    t = get(kind, var, s, scene, creep)
                    if t is None:
                        continue
                    v = np.array(list(t.values()), float)
                    per.append((s, len(v), v[:, 0].mean(), v[:, 1].mean(), v[:, 2].mean()))
                    if kind != "wm2" and base[s] is not None:
                        ks = sorted(set(t) & set(base[s]))
                        a = np.array([base[s][k][0] for k in ks], float)
                        b = np.array([t[k][0] for k in ks], float)
                        pairs.append((a, b))
                        b_ += int(((a == 0) & (b == 1)).sum())
                        c_ += int(((a == 1) & (b == 0)).sum())
                if not per:
                    continue
                su = np.array([p[2] for p in per])
                txt = f"{label:14s} 成功 {su.mean():.3f} ± {su.std(ddof=1) if len(su) > 1 else 0:.3f}  違う物 {np.mean([p[3] for p in per]):.3f}" \
                      f"  見た {min(p[4] for p in per):.2f}–{max(p[4] for p in per):.2f}  " + " ".join(f"{p[0]}:{p[2]:.3f}/{p[3]:.3f}(n={p[1]})" for p in per)
                if pairs:
                    lo, hi = boot(pairs)
                    txt += f"  | 対 wm2: 良くなった/悪くなった {b_}/{c_}, p={mcnemar(b_, c_):.2g}, 差 95% [{lo:+.3f}, {hi:+.3f}]"
                print(txt)
        # 2 つの場面をまとめた対の比較（徐々の移動の主な比較）
        print(f"--- 2 場面 × シードをまとめた対の比較（対 wm2） ---")
        for kind, var, label in rows[1:]:
            b_, c_, n_, sa, sb = 0, 0, 0, 0.0, 0.0
            wb, wc, wa, wbb = 0, 0, 0, 0
            for scene in ("sp", "ob"):
                for s in seeds:
                    t, a0 = get(kind, var, s, scene, creep), get("wm2", None, s, scene, creep)
                    if t is None or a0 is None:
                        continue
                    for k in set(t) & set(a0):
                        x, y = a0[k][0], t[k][0]
                        b_ += (not x) and y
                        c_ += x and (not y)
                        n_ += 1
                        sa += x
                        sb += y
                        u, v = a0[k][1], t[k][1]
                        wb += u and (not v)
                        wc += (not u) and v
                        wa += u
                        wbb += v
            if n_:
                print(f"{label:14s} n={n_} 成功 {sa / n_:.3f} → {sb / n_:.3f}  {b_}/{c_}  p={mcnemar(b_, c_):.2g}"
                      f"  | 違う物 {wa / n_:.3f} → {wbb / n_:.3f}  減った/増えた {wb}/{wc}  p={mcnemar(wb, wc):.2g}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("collect", "report"))
    ap.add_argument("files", nargs="*")
    ap.add_argument("--seeds", nargs="+", default=["s1", "s2", "s3"])
    a = ap.parse_args()
    collect() if a.mode == "collect" else report(a.files, a.seeds)


if __name__ == "__main__":
    main()
