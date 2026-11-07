# 実験の回し方

## 評価のスクリプト

評価の本体は eiplL の `experiments/config/scripts/exp62B_efe.py` です。
1 回の呼び出しで、複数の条件（`--conds`）を同じ場面・同じ乱数で回します。そのため、条件どうしの結果はエピソードごとに対になっています。

| `--conds` | 中身 |
|---|---|
| `habit` | 習慣（事前分布のサンプルから 1 つ選ぶ） |
| `oracle` | 正解の物の位置を目標にする |
| `fuse_nll` | WM の驚き（手首 + 全体）の 1 フレームで p* を決める。表 II の "WM surprise, one frame" |
| `agent_pix` / `fuse_pix` | 画素差の山を p* にする |
| `agent_vlm` | Qwen2.5-VL-7B に前後の画像を見せて、動いた物を答えさせる |
| `fuse_obj` | 物の候補の近くの驚きだけを見る |
| `fuse_noact` | 行動を入れない WM |
| `belief` | 信念 q(g) にためる |
| `belief_ig` | 信念 + 2 手先の EFE（`--look` と組み合わせる）。**完全な手法** |
| `probe` | 記録用 |

主なフラグは次のとおりです。全部は `python exp62B_efe.py -h` で見られます。

| フラグ | 意味 |
|---|---|
| `--suite spatial\|object` | ボウル / 食料品の場面 |
| `--task_ids 0 … 9 --n_episodes 30` | 1 シード 1 場面あたり 300 本 |
| `--dist 0.08 --push_steps 1` | 急な押し（既定） |
| `--dist 0.02 --push_steps 60` | 徐々の押し（2 cm を 6 秒） |
| `--max_steps 280` | 既定。言語の対照だけ 400 |
| `--ev_model wm --ev_fit …/fit_cal2b.json --ev_scale med --ev_tau 1` | WM の予測分布の尤度比を証拠にする（較正済み） |
| `--refine 30` | 計画の推論 |
| `--look` | 止まって見る候補を足す |
| `--alpha` | 情報利得の重み。既定 1、α=0 の切り分けで使う |
| `--look_cost 0.2` | 見る手間の重み |
| `--look_mem 2 --ev_mem …/fit_mem.json` | 開始画面の証拠（時刻不明、IV-D 節） |
| `--look_sched N` | 対照: ステップ N 以後の最初の選び直しで必ず 1 回見る |
| `--look_thresh τ` | 対照: max q < τ なら見る |
| `--goal task --goal_src image\|instr_som --goal_push none\|target\|other --ev_w 0\|1` | 指定された目標（表 V・VI） |
| `--n_cand N` | 仮説の数を増やす（Scaling） |
| `--wm_noact 1` | 行動なしの WM に差し替える |
| `--lam` | 習慣の重み λ（既定 0.02） |
| `--gate_off` | 言語ありの方策をマスク無しの経路で評価する（言語の対照では必須） |

**完全な手法**（表 IV）は次のとおりです。

```
--conds belief_ig --ev_model wm --ev_fit ~/work/outputs/eval/evwm/fit_cal2b.json --ev_scale med --ev_tau 1 --refine 30 --look --dist 0.02 --push_steps 60
```

方策は objft の 3 シード、`checkpoint/010000.pth` です。生の結果は `results/raw/server_copies/c8/wm2_s{1,2,3}_{sp,ob}_creep/` にあります。

## 回し方

```bash
# 例: 完全な手法 3 シード × 2 場面
free -h
systemd-run --user --scope -q -p MemoryMax=24G -p MemorySwapMax=0 bash tools/run_full_method.sh full
# 例: 同じ場面で対照
X="--look_sched 10" bash tools/run_full_method.sh sched
```

- `tools/runjobs.sh` は `"<名前>|<条件>|<課題>|<追加の引数>"` を並列に回します。
  - 進み具合は `$OUT/jobs.log`（START/END 行）と `wc -l $OUT/<名前>/efe.jsonl` で見ます。
  - 300 行で 1 本が終わりです。
- 所要時間: RTX 4090 で 1 本（300 エピソード）約 50 分、並列 2。3 シード × 2 場面 = 6 本で約 2.5 時間です。
- GPU メモリ: 1 本約 8.5 GB。VLM（Qwen）を使う条件は 24 GB では足りないので、32 GB 以上の GPU で回します。

## 集計と検定

```bash
python tools/paired.py summ 'results/raw/server_copies/c8/wm2_s1_sp_creep'
python tools/paired.py pair 'results/raw/server_copies/c8/wm2_s*_sp_creep' '~/work/outputs/eval/b62dev/sched_s*_sp_creep'
```

- 結果の 1 行は 1 エピソードです。主なフィールドは次のとおりです。
  - `result`: `ok` / `wrong`（違う物を運んだ） / `timeout`
  - `looks`: 見た回数・時刻の一覧。空なら見ていない
  - `pstar_right`、`belief`、`decisions` など
- 論文の数値:
  - 成功率は `ok/n`、違う物の率は `wrong/n`。
  - シード平均 ± 標準偏差（ddof=1）。
  - 検定は、同じ（シード, 課題, エピソード）の対で数えた McNemar を 3 シードまとめて行う（二項検定）。
- `paper_var/*.txt`（eiplL）の大半は、TMLR 初版の古い方策（play_both）の数字です。IEEE 版で使えるのは `task_goal*.txt`・`vlm_tests.txt`・`creep_look_rf.txt` だけです。
- IEEE 版の数値は、生の記録から eiplL の `scripts/exp62B_paper_stats.py`（`valid()`・`alias()`）・`exp62B_paper_ci.py` で計算し直せます。表ごとの対応は `docs/05_results_map.md` を見てください。
- 急な押しは、有効なエピソードだけを数えます。有効とは、押した物が 4 cm 以上動き、もう一方が 1 cm 以下だったものです（ボウル 298 本・食料品 281 本）。徐々の押しは 300 本すべてを数えます。
- `tools/as_run/ttab.py`・`ptab.py`・`mc.py`、`results/collect/` の `hci*.py`・`ana*.py` は、元の PC で使っていた使い捨ての集計です（パスは元の PC の scratchpad 前提）。

## 計算機（元の PC から見た ssh 名、2026-11-07）

| 名前 | GPU | 備考 |
|---|---|---|
| assimilation2（元の PC） | RTX 4090 24 GB、RAM 60 GB | VS Code と Claude が同居しているので、メモリ上限を付ける |
| nii1（assimilation1） | RTX 4090 24 GB | 62B の学習データ・全 ckpt がある |
| nii0（assimilation） | RTX 4090 24 GB | nii1 へは ssh できない（元の PC が中継していた） |
| aloha（trossen） | RTX 5090 32 GB | Qwen の条件はここで回した。venv は `~/work/venvs/eiplL312` |

- 11/07 時点で、ユーザは ssh のサーバを別の実験に使っています。62B の計算は手元の PC で回していました。
- サーバを使ってよいかは、毎回ユーザに確認してください。

## 新しい実験を始める前に

62B は「論文にまとめる段階」です（11/05 決定）。実験を足すのは、ユーザが頼んだときだけにしてください。
頼まれたら、次のことを日本語で伝えて了承を得てから回します。

- 何を、何本（シード × 場面 × 300 本）回すか
- 何時間かかるか
- どの計算機で回すか
