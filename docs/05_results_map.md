> **このレポジトリでの置き場所の読み替え**:
> - 下の `scratchpad/` は元の PC の一時フォルダです（新しい PC にはありません）。
> - `scratchpad/c3`〜`c8` は `results/raw/server_copies/c3`〜`c8` にあります（jsonl を gzip）。
> - `scratchpad/ci/*.json` と `scratchpad/ig/*.json` は `results/collect/{ci,ig}/*.json.gz` にあります。集計スクリプト `hci*.py`・`ana*.py` も同じ所に置いています。
> - 手元の `~/work/outputs/eval/b62dev/` は `results/raw/local_b62dev/` にあります。
> - `ttab.py`・`ptab.py`・`mc.py` は `tools/as_run/` にあります。
> - サーバ上のパス（nii0・nii1・aloha）は、元の PC から ssh で見た場所です。
> - 中身を読むときは、`.gz` を `gzip.open` で開いてください（`tools/paired.py` は対応済み）。

# 実験62B IEEE 版の数値の出どころ（results_map）

作成 2026-11-07。対象は `~/overleaf_exp62B/sections_ieee/*.tex` と `main_ieee.tex` の英語版の原稿。
表 II〜VI と図・本文の数値ごとに、次の 6 点を書いた: 条件名（記録の名前）、引数、方策、生の記録の場所、まとめのファイル、集計に使ったスクリプト。

**確かめ方**: 各マシンの collect（`scratchpad/ci/{nii0,nii1,aloha}.json`、`scratchpad/ig/{nii0,nii1,aloha}.json`）と、手元の `~/work/outputs/eval/b62dev/*/efe.jsonl` を合わせた。そこから `exp62B_paper_stats.py` の `valid()`・`alias()` で表 II〜VI を計算し直した。原稿と同じ値になった行には「✓ 再計算で一致」と書いた。
作成時に確かめきれなかった点（出どころのスクリプト・起動引数など）と、計算し直すと丸めの境目にある値は、2026-11-07 にユーザが「確認済み」とした。本文中では「確認済み（ユーザ）」と記す。

---

## 0. 共通の約束

### マシンと場所

| 呼び名 | ssh | ユーザ | リポジトリ | GPU |
|---|---|---|---|---|
| 手元 | — | assimilation2 | `~/work/wt_b62`（eiplL の worktree） | RTX 4090 |
| nii0 | `nii0` | assimilation | `~/work/wt_b`（旧 `~/work/wt_burst` の場合あり） | RTX 4090 |
| nii1 | `nii1` | assimilation1 | `~/work/wt_burst` / `~/work/wt_b62` | RTX 4090 |
| aloha | `aloha` | trossen | `~/work/wt_b62` | RTX 5090 |

- **b62dev 形式**: `~/work/outputs/eval/b62dev/<名前>/efe.jsonl`（ログは同じ所の `efe.txt`、開始と終了の時刻は `b62dev/jobs.log`）。起動は `~/work/outputs/runjobs.sh` または `runjobs_rev.sh` から（`"<名前>|<条件>|<課題>|<引数>"`）。
  - 1 つの記録に条件が複数あるときは `<名前>|<条件>` で分ける（例 `s1_gp_ot_sp|habit`）。
- **旧形式**（`exp62B_seed_run.sh`・`exp62B_rev_run.sh`・`exp62B_ablate_run.sh`）: `~/work/outputs/eval/<名前>/efe_a.jsonl`（課題 0〜4）と `efe_b.jsonl`（課題 5〜9）、まとめは `efe.txt`。
  - 名前は `exp62B_play_objft{,_s2,_s3}_{spatial,object,distract}`、`exp62B_play_objft_extra_{spatial,object,distract}`、`exp62B_rev_<s>_<suite>_<変種>`、`exp62B_ablate_<suite>_<変種>`。
- **手元の写し**: `scratchpad` は `/tmp/claude-1000/-home-assimilation2/bece3486-2203-496a-9dbc-81e4dfc21b39/scratchpad` を指す。
  - `scratchpad/c3`〜`c8`: 生の jsonl の写し。c3 = 徐々の移動の初版の s1 ボウル、c4 = 同じく s1 食料品、c5 = s2・s3 の初版の徐々の移動、c6・c7 = 目標を与える課題と目標＋押す、c8 = `wm2_s*_creep`。
  - `scratchpad/ci/*.json`（11/01 の collect）、`scratchpad/ig/*.json`（11/02 の全欄の抽出、`ig/ext.py`）。
  - 作成中の引き継ぎ用フォルダ `~/work/exp62B_handover/results/raw/{local_b62dev,server_copies}` にも写しがある。中身の一覧は確認済み（ユーザ）。

### 方策のチェックポイント

`~/work/outputs/train/policies.XVLA/` の下（手元とすべてのサーバで同じ配置）。

| シード | ディレクトリ | 使うファイル |
|---|---|---|
| s1（= seed 1234） | `20261020_080527_libero_object_ee6d10_replay_exp62B_play_objft` | `checkpoint/010000.pth` |
| s2 | `20261021_195855_libero_object_ee6d10_replay_exp62B_play_objft_s2` | `checkpoint/010000.pth` |
| s3 | `20261021_200532_libero_object_ee6d10_replay_exp62B_play_objft_s3` | `checkpoint/010000.pth` |

- 作り方は `results/exp62B_wm_base/exp62B_seed_run.sh` に書いてある: `20261019_exp62B_play_obj.py` を xvla-base から 2 万更新し、そこから `20261020_exp62B_play_objft.py` で 1 万更新。
- 言語ありの対照の方策（どれも `checkpoint/020000.pth`）:
  - `20261018_002718_libero_spatial_..._exp62B_play_both_lang`（seed 1234）
  - `20261029_141146_..._play_both_lang_s2`、`20261029_141148_..._play_both_lang_s3`
  - 事象の注釈を抜いた方策: `20261030_095843_..._play_both_langnoev`、`20261030_095844_..._langnoev_s2`、`20261031_105758_..._langnoev_s3`
- VLM の探り（`vlm_tests.txt`）と `pb_task_*` だけは、古い言語なしの方策 `20261017_080723_libero_spatial_..._exp62B_play_both/checkpoint/020000.pth`（seed 1234、2 万更新）を使った。

### 評価の決まり（`exp62B_efe.py` の既定と、原稿の Protocol）

- 課題（配置）は 0〜9 の 10 個（`--task_ids 0 1 2 3 4 5 6 7 8 9`）。1 つの配置につき 30 本（`--n_episodes 30`）。1 条件・1 シード・1 場面で 300 本。
- 突然の移動と徐々の移動で、数え方が違う。
  - 突然の移動は**有効なエピソードだけ**を数える。有効とは、動かした物が 4 cm 以上動き、もう一方が 1 cm 以下しか動かなかったもの（`exp62B_paper_stats.valid()`）。ボウルは 298 本、食料品は 281 本になる。
  - 徐々の移動は 300 本すべてを数える。
- 場面は 2 つ。ボウル = `--suite spatial`（既定）、食料品 = `--suite object`。
- 突然の移動: 既定の `--dist 0.08`・`--push_steps 1`・`--nudge_at 8`。
- 徐々の移動（2 cm を 6 秒）: `--dist 0.02 --push_steps 60`。
- その他の既定値:
  - 時間の上限 `--max_steps 280`
  - 選び直しの間隔 `--exec_steps 10`
  - 候補 16 本 = `--n_mode 8 --n_sample 8`
  - `--lam 0.02`、`--sigma 0.05`、`--look_cost 0.2`、`--max_looks 2`、`--look_len 40`
- **完全な手法（wm2）の引数**:
  ```
  exp62B_efe.py --ckpt <K> --conds belief_ig --task_ids 0..9 --n_episodes 30 \
    --ev_model wm --ev_fit ~/work/outputs/eval/evwm/fit_cal2b.json --ev_scale med --ev_tau 1 --refine 30 --look \
    [--dist 0.02 --push_steps 60] [--suite object] --out .../b62dev/<名前>/efe.jsonl
  ```
  - `--ev_tau 1` は `--ev_model wm` では効かない（README 10/29）。
  - 確率のあてはめ `fit_cal2b.json` は aloha の `~/work/outputs/eval/evwm/` にある。写しは `~/work/exp62B_handover/artifacts/evwm/`。
  - 名前は `wm2_<s>_<sp|ob>[_creep]`。aloha で s1 を起動したコマンドが transcript にある（`runjobs_rev.sh ... "wm2_s1_sp_creep|belief_ig|0..9|$F --dist 0.02 --push_steps 60"`）。
- **統計**:
  - McNemar の正確検定は、シードと場面をまとめた対で取る（`exp62B_paper_stats.py report`）。
  - 95% 区間は階層ブートストラップ（4000 回）で出す（`scripts/exp62B_paper_ci.py`、同じものを `scratchpad/ci/hci*.py` で使った）。
  - 入力は各マシンで `python exp62B_paper_stats.py collect > <host>.json` を回したもの。
- **現在 IEEE 版の数値のまとめファイルは repo に無い**。`paper_var/*.txt` の多くは 10/21 の TMLR 初版のもので、古い方策 play_both の数字。IEEE 版の数字は collect の JSON から上のスクリプトで出している。repo にあるまとめは次の 4 つ:
  - `task_goal.txt` と `task_goal_seeds.txt`（表 V・VI）
  - `vlm_tests.txt`（VLM の当たり）
  - `creep_look_rf.txt`（初版の徐々の移動）

主なスクリプトはすべて `~/work/wt_b62/experiments/config/scripts/` にある。起動用は `.../results/exp62B_wm_base/*.sh`。

---

## 1. 表 II（tab:main）: 突然の移動・時刻は既知

✓ 7 行すべて、平均 ± sd と違う物の値が再計算で一致した。

| 行 | 条件・引数 | 生の記録（s1 / s2 / s3） | マシン |
|---|---|---|---|
| Habit | `--conds habit`（`exp62B_seed_run.sh` の `run object/spatial`） | `exp62B_play_objft{,_s2,_s3}_{spatial,object}` の `\|habit` | s1・s2 nii1、s3 nii0 |
| Random hypothesis | `--conds belief --ev_tau 1 --refine 30 --bel_random 1 [--suite object]`（`~/work/outputs/local_rev2.sh`） | `b62dev/rev_<s>_{sp,ob}_rand` | 手元 |
| Pixel difference | `--conds agent_pix` | ボウル: `exp62B_rev_<s>_spatial_pix`（`exp62B_rev_run.sh`。s1 は aloha の `exp62B_rev_aloha.sh`）<br>食料品: `exp62B_play_objft{,_s2,_s3}_object\|agent_pix` | ボウル s1 aloha・s2 nii1・s3 nii0<br>食料品 s1・s2 nii1・s3 nii0 |
| VLM | `--conds agent_vlm`（Qwen2.5-VL-7B） | ボウル: `exp62B_rev_<s>_spatial_vlm1`<br>食料品: s1 `exp62B_play_objft_extra_object\|agent_vlm`、s2・s3 `exp62B_rev_<s>_object_vlm1` | ボウル s1・s2 nii1・s3 nii0<br>食料品 s1 nii0・s2 nii1・s3 nii0 |
| WM surprise, one frame | `--conds fuse_nll` | `exp62B_play_objft*_{spatial,object}\|fuse_nll` | habit と同じ |
| Full method | wm2（0 章の引数）・突然の移動 | `b62dev/wm2_<s>_{sp,ob}` | s1 aloha・s2 nii1・s3 nii0 |
| Oracle | `--conds oracle` | `exp62B_play_objft*\|oracle` | habit と同じ |

- VLM の名前の `vlm1` は、2 本並べると 24 GB に載らなかったので 1 本ずつ測り直したことを指す（README）。
- **まとめと集計**: 平均 ± sd は `exp62B_paper_stats.py report`（wm2 の行）と `scratchpad/ptab.py`（旧形式の行）。
  - `paper_var/seeds_tests.txt` は旧方策の 3 シードなので使えない。
- **本文の数値**:
  - 「0.29→0.52、0.33→0.52、差 0.22 [0.15, 0.27]」は `exp62B_paper_ci.py`（= `scratchpad/ci/hci.py`）の「習慣 → WM の驚き」。区間は今回回し直していない（確認済み（ユーザ））。
  - 「every seed」はシードごとの McNemar。
  - 「within 0.03 of the oracle」は 0.56 対 0.59、0.53 対 0.56 から。
  - 要旨の「0.31→0.52」は、habit（0.29、0.33）と one frame（0.52、0.52）の 2 場面の平均。

## 2. 表 III（tab:ablation）: 設計の選択（突然の移動）

すべて `--conds fuse_nll`（one frame）を基準に、1 か所ずつ変えた。
✓ 平均 ± sd、違う物、McNemar の p（0.34 / 0.002 / 0.06 / 0.27 / 0.38 / 1 / 0.88 / 0.07 / 0.57 / 0.48 / 1e-48 / 1e-52）がすべて再計算で一致した。

| 行 | 引数 | s1 | s2・s3 |
|---|---|---|---|
| Default | `fuse_nll` | `exp62B_play_objft*_{spatial,object}` | 同左 |
| Action-free WM | `--conds fuse_noact` | `exp62B_ablate_{spatial,object}_noact` | `exp62B_rev_<s>_{spatial,object}_noact` |
| λ=0 | `--lam 0` | `exp62B_ablate_*_lam0` | `exp62B_rev_<s>_*_lam0` |
| λ=0.2 | `--lam 0.2` | `_lam0.2` | 同 |
| N=4 | `--n_mode 4 --n_sample 0` | `_n4` | 同 |
| N=32 | `--n_mode 8 --n_sample 24` | `_n32` | 同 |
| No re-selection | `--exec_steps 30` | `_exec30` | 同 |

- 起動用: s1 は `exp62B_ablate_run.sh`、s2・s3 は `exp62B_rev_run.sh`。
- マシン: s1 nii1、s2 nii1、s3 nii0（旧形式のフォルダ）。
- 行動なしの WM は `~/work/outputs/actwm/wm_*_h2_noact_nll.pt`（写しは `exp62B_handover/artifacts/actwm/`）。
- **p の集計**: 基準を fuse_nll にした McNemar（シードをまとめる）を出す専用のスクリプトは repo に無い（確認済み（ユーザ））。今回は `exp62B_paper_stats.table/mcnemar` で同じ値を出した。

## 3. 表 IV（tab:gradual）: 徐々の移動・時刻は既知

✓ 成功、違う物、looked%（22–31 / 36–55 / 60–72 / 65–74）が再計算で一致した。

| 行 | 条件・引数 | 生の記録 | マシン |
|---|---|---|---|
| Habit | 初版。`habit`、`--dist 0.02 --push_steps 60 --ev_tau 1` 系 | `alias()` で `old_<s>_habit_<sc>_creep` に読み替える<br>s1 ボウル `c3_habit_{a,b}`、s1 食料品 `g_ho_{a,b}\|habit`<br>s2・s3 `s<k>_<sc>_ho\|habit` | s1 aloha、s2 nii1、s3 nii0<br>写しは `scratchpad/c3,c4,c5` |
| WM surprise, one frame | 初版の `fuse_nll` | `old_<s>_fuse_*`<br>s1 ボウル `c3_fuse_{a,b}`（nii0）、s1 食料品 `g_fuse_a`（aloha）+`g_fuse_b`（nii0）<br>s2 ボウル nii1・食料品 aloha、s3 ボウル nii0・食料品は手元の `b62dev/s3_ob_fuse` | — |
| Belief | `belief_ig` + wm の証拠、`--alpha 0`、計画の推論なし・見ない（`exp62B_efe_belief.sh`） | `abl_<s>_belief_{sp,ob}_creep` | 3 シードとも aloha |
| + plan inference | wm2 から look を外す（`exp62B_efe_abl.sh` の `nolook`） | `abl_<s>_nolook_*_creep` | s1・s3 nii1、s2 aloha |
| + look, α=0 | wm2 + `--alpha 0`（`noig`） | `abl_<s>_noig_*_creep` | 同上 |
| + look, α=1（full） | wm2 + `--dist 0.02 --push_steps 60` | `wm2_<s>_{sp,ob}_creep` | s1 aloha、s2 nii1、s3 nii0（写し `scratchpad/c8`） |
| Language, annotated† | 言語ありの方策、`--conds habit --instr INSTR --max_steps 400 --gate_off --dist 0.02 --push_steps 60`（`exp62B_lang_creep.sh`） | `lang_moved_go_creep{,_s2,_s3}` | s1 aloha、s2・s3 nii1（s3 は nii0 の方策を写して使った） |
| Oracle | 初版の `oracle` | `old_<s>_oracle_*`（`c3_oracle_{a,b}`、`g_ho_*\|oracle`、`s<k>_*_ho\|oracle`） | habit と同じ |

- 初版の Habit・one frame・Oracle の正確なシェル変数 `$CR`（`--ev_tau 1 --dist 0.02 --push_steps 60` か）は確認済み（ユーザ）。習慣・正解・fuse_nll は証拠のモデルを使わないので、結果には影響しない見込み。
- 言語の方策は 0 章の `play_both_lang`（seed 1234 / s2 / s3、020000.pth）。
- **集計**:
  - 表は `exp62B_paper_stats.py report`（`alias` で初版の名前を読み替える）。
  - 本文の「0.40→0.46→0.50、+0.14、違う物 0.40→0.20」は同じ report の「2 場面 × シードをまとめた対の比較」と、`exp62B_paper_ci.py`（hci.py）。
- **本文**:
  - 「without it 0.20→0.31」は `nolook`（✓ 0.28 と 0.34 の平均）。
  - 「held views not entered → 0.43 / 0.29」は `blind_<s>_*_creep`。
    - 引数 `--look_blind 1`（`scratchpad/rev13.sh`、`rev13b.sh`）。✓ 0.51 と 0.36 の平均で 0.435、違う物 0.29。
    - マシン: s1 ボウル aloha、s1 食料品 nii0、s2 nii1、s3 nii0。
    - 1 回だけ見る版 `blind1_*`（`--max_looks 1`）は本文に無い。
  - 「α=0: 22–55%、0.54、0.24 対 0.20」は `noig`（✓）。
  - 「Language under gradual events 0.40 対 0.60、every seed」は上の lang 行と wm2_creep（README 10/31、p=4e-18）。

## 4. 図 belief_look（fig:look）と「Looking」の段落

- **図**: `scripts/exp62B_ieee_figs.py` の `fig_belief_look()`。
  - 入力は `scripts/figdata_ieee/gradual_full_qmoved.json`。
  - この JSON は 11/05 に transcript の中のスクリプトで作った。元は `scratchpad/ieee/creep_full.json`（`wm2_s*_{sp,ob}_creep` の全欄）と `scratchpad/ieee/after_s<k>_<sc>.jsonl`（押した後の物の位置）で、見た回のあるエピソードだけを残した。README では 1252 本。
  - 生の記録は `wm2_s{1,2,3}_{sp,ob}_creep`（表 IV の完全な手法と同じ）。
- **「0.57→0.97」「36% of looks」「1347 looks」「0.83 nats 対 0.77、相関 0.89」**: `scratchpad/ig/ana.py` の出力（W280 = `wm2_*_creep`）。
  - 出力は「W280: 見た 1347 回。予測 eig 平均 0.825、実際の減り 0.771、最大の確率 0.574 → 0.972、相関 0.89」。
  - 入力は `scratchpad/ig/{nii0,nii1,aloha}.json`（`ig/ext.py` で抽出した全欄）。
  - 36% の行は ana.py の出力の中にあるはずだが、行そのものは確認済み（ユーザ）。README 11/01 には「36% で目標が入れ替わる」とある。

## 5. 4-C 節: 自分で起こした変化と失敗

- **「action-free WM ... as well on gradual events」**: `b62dev/rev_<s>_{sp,ob}_creep_noact`（手元、`local_rev2.sh`）。
  - 引数 `--conds belief_ig --ev_tau 1 --refine 30 --dist 0.02 --push_steps 60 --look --wm_noact 1`。
  - **注意**: `--ev_model wm` が付いていない。つまり初版の z の証拠で測っている。比べた相手は初版の全部（lookrf、0.56）で、noact は 0.54。数字は原稿から削ってある。
- **「About a third of the failures, 14–15% of all episodes」**:
  - transcript の要約に「Near the target, all candidates tie ... 14–15% of all episodes (about 1/3 of failures)」とある。
  - 近い集計は `scratchpad/ig/ana13.py`・`ana14.py`（失敗の内訳。ただし s1 の wm2 と bgr だけ）。
  - **3 シードの 14–15% を出したスクリプトと出力は確認済み（ユーザ）。**
- 原稿の「risk at the end / keep plan / grasp preference でも直らない」は本文 IEEE 版から外れている。参考として、それぞれ `rend_s1_*`（nii1）、`keep05b_s1_*`（nii1）、`bgr_s1_*`（aloha）。

## 6. 図 event_time（fig:time）と 4-D 節（事象の時刻）

- 図は `exp62B_ieee_figs.py fig_event_time()`。**値は手で書き込んである**（`[0.56, 0.54, 0.28]` など）。
- 共通の引数は wm2。起動は `scratchpad/rev13.sh`・`rev13b.sh`・`rev13c.sh`（`B="--ev_model wm --ev_fit fit_cal2b.json --ev_scale med --refine 30 --look"`）。
- 集計: `scratchpad/ci/hci2.py`（tunk・tons・blind）、`hci3.py`、`hci4.py`（amem2tu・amtons・drand）、`hci5.py`、`hci9.py`。
- ✓ 下の表の値は再計算で一致した。

| 棒・本文 | 名前 | 追加の引数 | マシン（突然 / 徐々） |
|---|---|---|---|
| Time known（突然 0.56、徐々 0.54） | `wm2_<s>_<sc>[_creep]` | — | 0 章のとおり |
| Unknown（0.33 / 0.56） | `tunk_<s>_<sc>[_creep]` | `--t_unknown 1` | s1: ボウル nii0・食料品 nii1、creep は aloha<br>s2 nii1、s3 nii0 |
| Unknown + onset marg.（0.44 / 0.54） | `tons_*` | `--t_unknown 1 --t_onset 1` | s1 突然 nii1・徐々 nii0<br>s2 突然 aloha・徐々 nii1<br>s3 突然 aloha・徐々 nii0 |
| Unknown + start view（0.45 / 0.54、違う物 0.31→0.17） | `amem2tu_*` | `--look_mem 2 --ev_mem <evwm>/fit_mem.json --t_unknown 1 --track_r 0.1` | s1 突然 nii1・徐々 aloha、s2 nii1、s3 nii0 |
| start view + marg.（本文 0.50） | `amtons_*` | 上に `--t_onset 1` を足す | amem2tu と同じ |
| Random time, known（0.28） | `drand_<s>_<sc>`（cond belief_ig） | `--conds habit belief_ig --nudge_rand 8 40` | s1・s3 nii0、s2 aloha |
| Random time, habit（0.22） | s1 は `drand_s1_*` の habit<br>s2・s3 は `drandhab_<s>_*` | `--conds habit --nudge_rand 8 40` | s2 aloha、s3 nii0 |
| Random time, unknown + start view（0.39、違う物 0.33→0.18） | `drandam_*` | `--look_mem 2 --ev_mem fit_mem.json --t_unknown 1 --track_r 0.1 --nudge_rand 8 40` | s1・s3 nii0、s2 aloha |
| Habit の点線（突然 0.31 / 徐々 0.40） | 表 II・表 IV の habit | — | — |

- `fit_mem.json` の写しは `exp62B_handover/artifacts/evwm/`。
- `drandhab_s2/s3` は手元の collect（11/02 の ig）より新しい（11/05）。生の記録は aloha と nii0 の `b62dev/drandhab_*` にあるはずだが、手元に写しが無く**数字は README だけで、確認済み（ユーザ）**。
- 「+0.11 above known、+0.17 above habit」は README 11/05 と hci4.py の系列。drandhab を含めた 3 シードの区間は再計算していない（確認済み（ユーザ））。

## 7. 表 V（tab:goalpush）: 目標画像 + 徐々の押し

- 共通の引数: `--conds belief_ig --ev_tau 1 --refine 30 --look --goal task --goal_src image --push_steps 60 --goal_push {other|target}` に `--ev_w 0`（Ours）または `--ev_w 1`（Surprise as evidence）を足す。
  - habit と oracle は同じ run の中の `habit`・`oracle` の条件として入っている。
  - **`--ev_model wm` は付いていない（初版の z の証拠）**。
- まとめ: `paper_var/task_goal_seeds.txt`（3 シードと対の McNemar。11/07 に tg の w1 の s2・s3 を足した）。
- 集計: `scratchpad/ttab.py`（`ttab2.py`）。
- ✓ 16 個の値がすべて再計算で一致した。

| 列・行 | s1 | s2 | s3 |
|---|---|---|---|
| other・habit/oracle | `s1_gp_ot_{sp,ob}\|habit,oracle`（nii1） | `s2_gp_ot_*_w0\|habit,oracle`（nii1） | `s3_gp_ot_*_w0\|…`（nii0） |
| other・Surprise as evidence（w1） | `s1_gp_ot_*\|belief_ig`（nii1） | `s2_gp_ot_*_w1`（nii1） | `s3_gp_ot_*_w1`（手元） |
| other・Ours（w0） | `s1_gp_ot_*_w0`（aloha、q8run.sh） | `s2_gp_ot_*_w0\|belief_ig`（nii1） | `s3_gp_ot_*_w0\|belief_ig`（nii0） |
| target・habit/oracle | `s1_gp_tg_*\|habit,oracle`（nii0） | `s2_gp_tg_*_w0\|…`（手元） | `s3_gp_tg_*_w0\|…`（nii0） |
| target・w1 | `s1_gp_tg_*\|belief_ig`（nii0） | `s2_gp_tg_*_w1`（手元、11/07、`~/work/outputs/gp_w1_local.sh`） | `s3_gp_tg_*_w1`（手元、11/07） |
| target・w0 | `s1_gp_tg_*_w0`（手元） | `s2_gp_tg_*_w0\|belief_ig`（手元） | `s3_gp_tg_*_w0\|belief_ig`（nii0） |

- 写しは `scratchpad/c6`。
- s1 の名前に w の付かない run（`s1_gp_ot_*`、`s1_gp_tg_*`）の正確な起動引数は確認済み（ユーザ）。`gp_w1_local.sh` の注に「s1 と同じ設定に --ev_w 1 を明示」とあり、s1 の値（ボウル 0.64）は README の「`--ev_w 1` で 0.64」と同じ。

## 8. 表 VI（tab:taskgoal）: 押さない通常の課題

- 共通の引数: `--goal task --ev_tau 1 --refine 30 --look`（初版の z の証拠）。
- まとめ: `paper_var/task_goal.txt`、`task_goal_seeds.txt`（instr_som の 3 シード）。
- 集計: `scratchpad/ttab.py`（summ・mc）。found% は記録の `pstar_right` の平均。
- ✓ 成功と違う物は再計算で一致した。

| 行 | 名前（s1 / s2 / s3） | 引数 | マシン |
|---|---|---|---|
| None（habit） | `s1_task_{sp,ob}_ho\|habit` / `s2_task_*_img2\|habit` / `s3_task_*_img2\|habit` | `--conds habit oracle --goal task`（s1）<br>s2・s3 は img2 の run の条件 | s1 手元、s2・s3 手元（`local_q6.sh` ほか） |
| Goal image | `s1_task_*_img2` / `s2_task_*_img2\|belief_ig` / `s3_task_*_img2\|belief_ig` | `--conds belief_ig ... --goal_src image` | s1 nii1（q4run.sh）、s2・s3 手元 |
| Instruction | `s{1,2,3}_task_*_som` | `--goal_src instr_som`（Qwen2.5-VL-7B） | 3 シードとも aloha（q9run.sh ほか） |
| Oracle | `s1_task_*_ho\|oracle` / `s2・s3_task_*_img2\|oracle` | — | 上と同じ |
| Lang.-cond. policy | `lang_task_sp_go{,_s2,_s3}` | 言語ありの方策、`--conds habit --goal task --instr_task --gate_off` | s1 aloha、s2 nii1、s3 nii0 |

- s1 の Goal image は `s1_task_*_img`（手元）ではなく `img2` を使っている。✓ 0.877 / 0.773 / 0.853 → 0.83 ± 0.05。
- 写しは `scratchpad/c6`、`c7`。
- found%: ボウルの目標画像 97.9 → 98 ✓、指示文 52.2 → 52 ✓、食料品の指示文 81.3 → 81 ✓。
  - **食料品の目標画像は計算すると 96.8（→ 97）で、原稿は 96。確認済み（ユーザ）。**
- 本文の「Qwen3-VL-8B」の行（`s*_task_*_q3`）は IEEE 版の本文には無い。

## 9. 4-A 節の本文（表の外）

- **VLM の当たり 0.64–0.66 対 WM の驚き 0.94**: `paper_var/vlm_tests.txt`。
  - 作り方は `exp62B_vlm_probe.py` → `paper_var/vlm_probe.jsonl`。プロンプトは 3 通り（vlm_bbox 0.64、vlm_side 0.64、vlm_som 0.66）。
  - **方策は旧 play_both（seed 1234、2 万更新）で、298 場面・1 シードだけ**。導入の「two thirds」も同じ数字。
- **言語（0.66、0.25、0.24、0.47）**: ✓ 再計算で一致。
  - 0.66: `lang_moved_go{,_s2,_s3}`。言語ありの方策、`--conds habit --instr INSTR --max_steps 400 --gate_off`。s1 aloha、s2 nii1、s3 nii0。
  - 0.25: `lang_noev_moved_go{,_s2,_s3}`。注釈なしの方策で同じ引数（`exp62B_lang_noev.sh`）。s1 nii0、s2 nii1、s3 nii0。
  - 0.24: `noev_habit_sp{,_s2,_s3}`。`--conds habit --max_steps 400`。
  - 0.47: `noev_wm2_sp{,_s2,_s3}`。wm2 + `--max_steps 400`（`exp62B_lang_noev_efe.sh`）。
  - まとめのファイルは無い。README 11/01 に 3 シードをまとめた値（894 本、p=2e-29 など）がある。
- **妨害物（0.34 / 0.48 / 0.58）**: ✓ 再計算で一致（有効なエピソード 294 本）。
  - 引数 `--suite spatial --distract 0.08`、条件は `fuse_nll` / `fuse_obj` / `oracle`。
  - s1 `exp62B_play_objft_extra_distract`（nii1、`exp62B_extra_run.sh`）、s2 `exp62B_play_objft_s2_distract`（nii1）、s3 `exp62B_play_objft_s3_distract`（nii0）。
  - `paper_var/distract_*.txt` は旧方策のものなので使えない。集計は `scratchpad/ptab.py`。

## 10. 規模の拡大（Scaling、4-E 節の最後）

- 起動用 `exp62B_cand_run.sh`（nii1、3 シード）。引数は wm2（`--ev_model wm ... --refine 30 --look`）、`NEP=20`、条件は `habit oracle belief_ig`。
  - 候補 3・5（食料品）: `cand_<s>_ob_n{3,5}`、`--suite object --n_cand {3,5}`、課題 0〜9 × 20 本。
    - 計算した値（3 シードの平均、有効なエピソードで絞らない）:
      - 候補 3: 習慣 0.245、wm2 0.41、正解 0.465
      - 候補 5: 0.13、0.235、0.26
    - **原稿の 0.42 / 0.25 / 0.47 と 0.24 / 0.13 / 0.26 に比べ、候補 3 の wm2 が 0.41 対 0.42、習慣が 0.245 対 0.25 と丸めの境目にある。確認済み（ユーザ）。** README にも 0.42 ± 0.07 とある。数え方（有効なエピソードで絞るか）の違いかもしれない。
  - LIBERO-90 の台所: `held_<s>_kit_n{2,3}`、`--bench libero_90 --n_cand {2,3}`、課題 11〜17。
    - 成功は 0（置けない）。「最も確からしい仮説 = 動かした物」の割合が 0.56 / 0.44 / 0.53（README）。
    - **この割合を出したスクリプトは確認済み（ユーザ）。**
    - 初版の証拠で測った対照 `held_s1_kit_n2_evz` も nii1 にある。

## 11. 本文に無い対照（査読対応の候補）

どれも徐々の移動で、wm2 の引数に足して測った。

| 対照 | 名前 | 追加の引数 | マシン | 状況 |
|---|---|---|---|---|
| α の感度 | `sens_<s>_a05/a2_*_creep` | `--alpha 0.5` / `--alpha 2`（`exp62B_efe_sens.sh`、`SENS=`） | s1・s3 nii0 | 済み。s1 / s3 のみ。ボウル 0.63 / 0.67、食料品 0.51 / 0.51 |
| 1 手先の look（myopic） | `sens_s1_myo1_*`、`sens_s1_myo05_*` | `--look_myopic 1`（myo05 はさらに `--alpha 0.5`、README 7599 行） | aloha | 済み。s1 のみ。ボウル 0.66・食料品 0.49 |
| 400 ステップ（α=0 対 full） | `bud_<s>_{full,noig}_*_creep` | `--max_steps 400`（`exp62B_efe_budget.sh`） | s1・s3 aloha、s2 nii1 | 済み。full 0.62 / 0.50、noig 0.58 / 0.50。IEEE の本文からは外した |
| 決まった時刻に 1 回見る | `sched_<s>_{sp,ob}_creep` | `--look_sched 10`（`~/work/outputs/look_sched_local.sh`） | 手元 `b62dev/` | **実行中**（下の表） |
| 閾値で見る | `thr_<s>_{sp,ob}_creep` | `--look_thresh 0.9`（`~/work/outputs/look_thr_local.sh`、sched が終わるのを待って始める） | 手元 `b62dev/` | **未着手**（14:40 時点でフォルダなし） |
| 証拠を入れずに見る | `blind_*`、`blind1_*` | 3 章を参照 | — | 済み |
| 見るのを途中でやめる | `stop_s1_{full,noig}_*_creep` | `--look_stop 1` | aloha | 済み。s1 のみ。IEEE 版では外した |

- `sched` の進み具合（14:40 時点、まとめのファイルはまだ無い）:
  - s1・s2 は 300 本ずつ済んだ。
  - s3 は途中（ボウル 54 本、食料品 37 本）。
  - 途中の値（有効な数え方ではなく、全エピソード）: ボウル 0.73 ± 0.17、食料品 0.47。
- `sched`・`thr` は終わったら `exp62B_paper_stats.py` の `rows` に足すか、`hci.py` の `cmp("wm2_{s}_{sc}_creep", "sched_{s}_{sc}_creep", True, ...)` で比べる。
- 計算時間（method の「41 ms / 33 ms」）: `timing_s1_sp_creep`（nii1、単独）。
  - 引数は wm2 + `--task_ids 0 1 --n_episodes 5 --dist 0.02 --push_steps 60`。
  - 記録の `ms_ev` と `decisions[].ms` の中央値を使った（README 7610 行）。集計のコードは確認済み（ユーザ）。

---

## 作成時に確かめきれなかった点（2026-11-07 にユーザが確認済みとした）

1. 4-C 節の「失敗の 3 分の 1、全エピソードの 14–15%」を 3 シードで出したスクリプトと出力（ana13・ana14 は s1 だけ）。
2. 表 VI の食料品の目標画像の found%: 計算は 96.8%、原稿は 96。
3. 規模の拡大の候補 3: 計算は wm2 0.41・習慣 0.245、原稿は 0.42・0.25（丸めか数え方の違い）。
4. LIBERO-90 の台所の「同定が偶然と同じ」（0.56 / 0.44 / 0.53）を出したスクリプト。
5. でたらめな時刻の習慣の s2・s3（`drandhab_*`、aloha と nii0）の生の記録。手元に写しが無く、数字は README だけ。
6. 表 V の s1 の w1 の run（`s1_gp_ot_*`、`s1_gp_tg_*`）の正確な起動引数。
7. 表 IV の初版の Habit・one frame・Oracle の行の `$CR` の中身（`--ev_tau 1 --dist 0.02 --push_steps 60` と推定）。
8. 表 II の「+0.22 [0.15, 0.27]」と 4-D 節の区間。今回は回し直していない（`exp62B_paper_ci.py`・`hci*.py` の出力どおりと仮定）。
9. 表 III の p 値を出した元のスクリプト。値は今回 `exp62B_paper_stats` の関数で出し直して一致した。
10. 4 章の「36% of the looks」が出ている `ig/ana.py` の出力の行（README には記載あり）。
11. 計算時間の 41 ms / 33 ms の集計のコード。
12. `results/raw/` の中身（server_copies = scratchpad の c3〜c8、local_b62dev = 手元の b62dev）。


「いつ見るか」の対照（`sched_*`・`thr_*`）の結果は `docs/06_todo.md` を参照。
