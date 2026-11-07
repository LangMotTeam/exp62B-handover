#!/bin/bash
# 表 IV の「完全な手法」（徐々の押し 2 cm / 60 ステップ、事象の時刻は既知、2 段の証拠、計画の推論、2 手先の EFE で見る）を
# 3 シード × 2 場面（ボウル = spatial、食料品 = object）× 300 本で回す例。追加の引数 X に対照のフラグを足せば同じ場面で比べられる
# （例: X="--look_sched 10" = 決まった時刻に 1 回見る、X="--look_thresh 0.9" = max q < 0.9 なら見る）。
# 手元で回すときは systemd-run でメモリ上限を付ける:
#   free -h && systemd-run --user --scope -q -p MemoryMax=24G -p MemorySwapMax=0 bash tools/run_full_method.sh <名前の頭>
P=${1:-full}; X=${X:-}
REPO=${EIPL_REPO:-$HOME/work/eiplL}; PY=${PY:-$HOME/work/venvs/eiplL312/bin/python}
TR=$HOME/work/outputs/train/policies.XVLA
B="--ev_model wm --ev_fit $HOME/work/outputs/eval/evwm/fit_cal2b.json --ev_scale med --ev_tau 1 --refine 30 --look --dist 0.02 --push_steps 60 $X"
K1=$TR/20261020_080527_libero_object_ee6d10_replay_exp62B_play_objft/checkpoint/010000.pth
K2=$TR/20261021_195855_libero_object_ee6d10_replay_exp62B_play_objft_s2/checkpoint/010000.pth
K3=$TR/20261021_200532_libero_object_ee6d10_replay_exp62B_play_objft_s3/checkpoint/010000.pth
J=()
for s in 1 2 3; do eval K=\$K$s
  J+=("${P}_s${s}_sp_creep|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K" "${P}_s${s}_ob_creep|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K --suite object")
done
A="" bash "$(dirname "$0")/runjobs.sh" $REPO $PY ${NP:-2} "${J[@]}"
