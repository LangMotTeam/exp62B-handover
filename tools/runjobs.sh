#!/bin/bash
# exp62B_efe.py の評価をまとめて回す（手元・サーバ共通、元は ~/work/outputs/runjobs.sh）。
# 使い方: runjobs.sh <eiplL の場所> <python> <並列数> "<名前>|<条件>|<課題>|<追加の引数>" ...
#   共通の引数は環境変数 A、1 課題あたりのエピソード数は NEP（既定 30 → 10 課題で 300 本）、方策は K（--ckpt を追加の引数で上書き可）。
#   出力: $OUT/<名前>/efe.jsonl（既定 OUT=~/work/outputs/eval/b62dev）、開始・終了は $OUT/jobs.log。
#   GPU 1 本あたり約 8.5 GB → 24 GB の GPU では並列 2 まで。起動前に nvidia-smi で空きを確認すること。
#   追加の引数に $HOME や ~ を書かない（絶対パスで）。
REPO=$1; PY=$2; NP=$3; shift 3
K=${K:-$HOME/work/outputs/train/policies.XVLA/20261020_080527_libero_object_ee6d10_replay_exp62B_play_objft/checkpoint/010000.pth}
O=${OUT:-$HOME/work/outputs/eval/b62dev}; mkdir -p $O
cd $REPO/experiments/config/scripts
export PYTHONPATH=$REPO/utils MUJOCO_GL=egl HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
run() { IFS='|' read N C T X <<< "$1"; mkdir -p $O/$N; echo "$(date '+%F %T') START $N" >> $O/jobs.log
  $PY exp62B_efe.py --ckpt $K --suite spatial --conds $C --task_ids $T --n_episodes ${NEP:-30} $A $X --out $O/$N/efe.jsonl > $O/$N/efe.txt 2>&1
  echo "$(date '+%F %T') END $N" >> $O/jobs.log; }
i=0
for j in "$@"; do run "$j" & i=$((i+1)); if [ $i -ge $NP ]; then wait -n; i=$((i-1)); fi; done
wait; echo "$(date '+%F %T') ALL_DONE" >> $O/jobs.log
