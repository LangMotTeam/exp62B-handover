#!/bin/bash
# このレポジトリの artifacts/ を、eiplL のスクリプトが前提とする場所（~/work/outputs/...）へ置く。
# 方策の重み（各 3.4 GB）は入っていないので、docs/03_setup.md の手順で別に持ってくる。
set -e; H=$(cd "$(dirname "$0")/.." && pwd); O=$HOME/work/outputs
mkdir -p $O/actwm $O/objprior $O/eval/evwm
cp -n $H/artifacts/actwm/*.pt $O/actwm/
cp -n $H/artifacts/objprior/* $O/objprior/
cp -n $H/artifacts/evwm/*.json $O/eval/evwm/
mkdir -p $O/train/policies.XVLA && cp -rn $H/artifacts/ckpt_meta/* $O/train/policies.XVLA/   # ds_meta.pkl・setting.json など（重み以外）
echo "置いた: $O/actwm $O/objprior $O/eval/evwm"
TR=$O/train/policies.XVLA
for c in 20261011_182239_libero_spatial_ee6d10_replay_libero_s2_ctxB_wm_base/checkpoint/020000.pth \
         20261020_080527_libero_object_ee6d10_replay_exp62B_play_objft/checkpoint/010000.pth \
         20261021_195855_libero_object_ee6d10_replay_exp62B_play_objft_s2/checkpoint/010000.pth \
         20261021_200532_libero_object_ee6d10_replay_exp62B_play_objft_s3/checkpoint/010000.pth; do
  [ -f $TR/$c ] && echo "あり: $c" || echo "無い（別に持ってくる）: $c"
done
