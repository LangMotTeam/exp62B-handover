#!/bin/bash
# 表 V の「驚きを証拠に」×「目標を押す」のシード 2・3（2026-11-07、ローカル）。s1 と同じ設定に --ev_w 1 を明示
B="--ev_tau 1 --refine 30 --look --goal task --goal_src image --push_steps 60 --goal_push target --ev_w 1"
K2=/home/assimilation2/work/outputs/train/policies.XVLA/20261021_195855_libero_object_ee6d10_replay_exp62B_play_objft_s2/checkpoint/010000.pth
K3=/home/assimilation2/work/outputs/train/policies.XVLA/20261021_200532_libero_object_ee6d10_replay_exp62B_play_objft_s3/checkpoint/010000.pth
A="" ~/work/outputs/runjobs.sh /home/assimilation2/work/wt_b62 /home/assimilation2/work/venvs/eiplL312/bin/python 2 \
 "s2_gp_tg_sp_w1|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K2" \
 "s2_gp_tg_ob_w1|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K2 --suite object" \
 "s3_gp_tg_sp_w1|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K3" \
 "s3_gp_tg_ob_w1|belief_ig|0 1 2 3 4 5 6 7 8 9|$B --ckpt $K3 --suite object"
