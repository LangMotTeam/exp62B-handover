"""exp62B_efe.py の結果（efe.jsonl、.gz も可）の集計と、対応のある McNemar 検定（シードをまとめる）。

使い方:
  python tools/paired.py summ  <dir>...                 # 条件ごとの成功率・違う物の率・見た割合
  python tools/paired.py pair  <A の glob> <B の glob>   # 同じ (シード, 課題, エピソード) どうしで比べる
例:
  python tools/paired.py pair 'results/raw/server_copies/c8/wm2_s*_sp_creep' '~/work/outputs/eval/b62dev/sched_s*_sp_creep'
対は「ディレクトリ名の s<数字>」+ 課題 + エピソード番号で取る。条件（cond）が複数あるときは --cond で選ぶ。
std は ddof=1（論文と同じ）。"""
import argparse, collections, glob, gzip, json, os, re
import numpy as np
from scipy.stats import binomtest


def load(d, cond=None):
    R = collections.defaultdict(dict)
    for f in glob.glob(os.path.join(os.path.expanduser(d), "*.jsonl*")):
        op = gzip.open if f.endswith(".gz") else open
        for l in op(f, "rt"):
            r = json.loads(l)
            if cond is None or r["cond"] == cond:
                R[r["cond"]][(r["task"], r["ep"])] = r
    return R


def seed_of(d):
    m = re.search(r"_s(\d+)_", os.path.basename(d.rstrip("/")) + "_")
    return m.group(1) if m else d


def stats(D):
    n = len(D); res = collections.Counter(r["result"] for r in D.values())
    look = sum(1 for r in D.values() if r.get("looks"))
    return n, res["ok"] / n, res["wrong"] / n, look / n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("summ", "pair"))
    ap.add_argument("args", nargs="+")
    ap.add_argument("--cond", default=None)
    a = ap.parse_args()
    if a.cmd == "summ":
        for d in a.args:
            for c, D in load(d, a.cond).items():
                n, s, w, lk = stats(D)
                print(f"{d}  {c:12s} n={n} succ={s:.3f} wrong={w:.3f} looked={lk:.2f}")
        return
    ga, gb = (sorted(glob.glob(os.path.expanduser(g))) for g in a.args[:2])
    A = {seed_of(d): load(d, a.cond) for d in ga}; B = {seed_of(d): load(d, a.cond) for d in gb}
    b01 = b10 = 0; sa, sb = [], []
    for s in sorted(A.keys() & B.keys()):
        (ca, DA), = A[s].items() if len(A[s]) == 1 else [(a.cond, A[s][a.cond])]
        (cb, DB), = B[s].items() if len(B[s]) == 1 else [(a.cond, B[s][a.cond])]
        ks = DA.keys() & DB.keys()
        x = sum(DA[k]["result"] == "ok" and DB[k]["result"] != "ok" for k in ks)
        y = sum(DB[k]["result"] == "ok" and DA[k]["result"] != "ok" for k in ks)
        b10 += x; b01 += y
        na, ssa, wa, la = stats(DA); nb, ssb, wb, lb = stats(DB); sa.append(ssa); sb.append(ssb)
        print(f"seed {s}: A succ={ssa:.3f} wrong={wa:.3f} looked={la:.2f} (n={na}) | B succ={ssb:.3f} wrong={wb:.3f} looked={lb:.2f} (n={nb}) | 対 {len(ks)}")
    p = binomtest(b01, b01 + b10).pvalue if b01 + b10 else float("nan")
    print(f"A {np.mean(sa):.3f}±{np.std(sa, ddof=1) if len(sa) > 1 else 0:.3f}  B {np.mean(sb):.3f}±{np.std(sb, ddof=1) if len(sb) > 1 else 0:.3f}")
    print(f"McNemar（シードをまとめる）: B だけ成功 {b01} / A だけ成功 {b10}, p={p:.3g}")


if __name__ == "__main__":
    main()
