#!/bin/bash
# 査読対応（2026-11-07、ローカル）: 「max q < 0.9 なら見る」閾値の対照。表 IV の完全な手法（wm2 の設定、徐々の押し）に --look_thresh 0.9
B="--ev_model wm --ev_fit /home/assimilation2/work/outputs/eval/evwm/fit_cal2b.json --ev_scale med --ev_tau 1 --refine 30 --look --look_thresh 0.9 --dist 0.02 --push_steps 60"
TR=/home/assimilation2/work/outputs/train/policies.XVLA
K1=$TR/20261020_080527_libero_object_ee6d10_replay_exp62B_play_objft/checkpoint/010000.pth
K2=$TR/20261021_195855_libero_object_ee6d10_replay_exp62B_play_objft_s2/checkpoint/010000.pth
K3=$TR/20261021_200532_libero_object_ee6d10_replay_exp62B_play_objft_s3/checkpoint/010000.pth
J=()
for s in 1 2 3; do eval K=\$K$s
  J+=("thr_s${s}_sp_creep|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K" "thr_s${s}_ob_creep|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K --suite object")
done
until ! pgrep -f look_sched_local.sh > /dev/null; do sleep 60; done
A="" ~/work/outputs/runjobs.sh /home/assimilation2/work/wt_b62 /home/assimilation2/work/venvs/eiplL312/bin/python 2 "${J[@]}"
