---
name: exp62b-active-inference-direction
description: "Theme B direction since 2026-10-16 — language-free play learning + EFE action selection, no RL, mark policy dropped"
metadata:
  node_type: memory
  type: project
  originSessionId: bece3486-2203-496a-9dbc-81e4dfc21b39
  modified: 2026-10-16T03:36:38.524Z
---

Since 2026-10-16, the user set theme B (exp62B, nii1) on a new direction:
- **Dropped:** the mark-cued policy (red circle on agentview). The user said 「印の方策学習はいったん忘れてください」.
- **Goal:** a learning setup where active-inference behavior (going to look when uncertain) emerges naturally.
- **No reinforcement learning:** the user said 「強化学習は使いたくないです」. Actions are chosen at inference time by minimizing expected free energy (EFE) with learned models.
- **Training data:** LIBERO demos are treated as language-free play data, Play-LMP style.
  - PB = latent plan, with `pb_source='play'` in `policies/XVLA/play_plan.py`.
  - The posterior reads future states; the prior is a mixture of Gaussians over the image and state.
- **Wrist WM:** relearned with variance (`exp62B_actwm.py --nll`, β-NLL), so surprise is −log p. Chained prediction is checked with the `chain` command.

**First gate:** do prior samples from the same scene produce candidates heading to both bowls?

**Why:** the user wants surprise minimization to cover both perception and action without window-based inference and without RL.

**How to apply:** do not propose RL or the mark policy again. Frame later steps as model learning plus EFE selection over habit (play prior) candidates.

**Compute (2026-10-16):** the user allowed both nii0 and nii1 for this research.
- nii0 setup: worktree `~/work/wt_b` (detached, origin/main); venv `~/.venv/eipl312`, where I added bitsandbytes 0.47.0.
- nii0 log: `~/work/outputs/setup/exp62B_nii0.log`.
- nii0 cannot ssh to nii1, so data is relayed through this machine (ssh nii1 tar | ssh nii0 tar).
- Play variant `20261016_exp62B_play_moved.py` adds the moved-bowl demos (`local/exp62B_moved_none_fps10`).
- Reason: LIBERO spatial has only one target bowl per scene, so 4-suite-only play data likely cannot give both-bowl candidates.

Related: [[eipll-exp62b-nii1]], [[eipll-exp62a-nii0]], [[eipll-main-only]]

**Status 2026-10-17 night (README 62B bullets, commit c2f395c):**
- Paired demos (carry the moved / unmoved bowl) gave a balanced habit.
- Wrist surprise misses when the moved bowl is off-camera (~40% of episodes). The agentview WM (`wm_agent_h2_act_nll.pt`) brings p* accuracy to 0.94.
- On the nii0 20k model, success was: habit 0.34, oracle 0.64, fuse_nll 0.57 (McNemar p=0.0002).
- Remaining for a paper: more episodes and seeds, a language-conditioned baseline, and an epistemic (go-look) term.
- 10/18 時点: seed 2 でも再現（融合 0.48 対 習慣 0.27、p=1e-10）。言語ありの対照（指示文「動かされた方」）は指示文だけ 0.28、+融合 0.59（p=9e-19）→ 言語では見分けられない。「見に行く」（手首だけ、exp62B_epi.py）は手首の証拠が 0.6〜0.7 止まりで保留。時間切れ（2〜3 割）は遅さでなく、つかみ損ね。commit 5bcd426。
- 10/19: 追加実験①〜③すべて完了（24cdf60）。記憶あり方策は習慣 0.37・融合 0.52 で、記憶なし+WM 融合 0.59 に届かない。次は論文執筆の相談待ち。
- 10/19 夜: シード 3 も再現（3 シード平均 習慣 0.29 / 融合 0.52、まとめて p=2e-34、3c17b0f）。案 B = LIBERO object（対の物、`--suite object`、a63d1b3）を nii1 で学習中（exp62B_play_obj、10/20 朝に評価）。案アで論文の限界として書く方針。
- 10/20: 案 B の結果（f8cf92a）: 食料品では違う方を運ぶ回 0.28→0.07（p=6e-12）だが成功 0.22→0.27 は有意でない（つかむ・入れる動作が下手）。同じ方策でボウルは 0.26→0.48。ユーザの指示で ① 食料品寄りの追加学習（nii1、exp62B_play_objft、1 万更新、評価まで自動、FT_DONE）と ③ 軽いイ = play でグリッパを閉じた位置から物の候補を学び驚きを絞る fuse_obj（exp62B_objprior.py、nii0 で評価中、OBJP_DONE は ~/work/outputs/setup/exp62B_nii0.log）。
- 10/21: ①② 完了（0e263f5）。追加学習（objft）で食料品 習慣 0.32→融合 0.62（p=4e-17）、ボウル 0.30→0.52。fuse_obj は妨害ありで 0.28→0.38（p=3e-4）、妨害なしは変わらず。論文の芯は 2 場面 + VLM・画像差分の対照 + 3 シード。残り: objft のシード、objft で fuse_obj。
- 2026-10-21 夜: 成功率の改善と「情報を取りに行く」項に着手。手元の PC（assimilation2、4090）で開発評価: worktree `~/work/wt_b62`（origin/main から detached、未 commit の変更あり）、ckpt/WM/物の候補は nii1 から `~/work/outputs/` に同じ配置で写した（物の候補は手元の numpy 用に変換し直した）。評価のフォルダは `~/work/outputs/eval/b62dev/`（full.sh, full.log）。GPU は 1 本 8.5 GB なので同時に 2 本まで。
  - 失敗の調べ: ボウルは手が押す前の場所へ行き空をつかむ。食料品はかごの縁に落とす。ボウルの縁を持つ指の開き（0.004）は空つかみ（0.002）とほぼ同じで、指の開きでは見分けられない（--regrasp は逆効果）。
  - 計画の推論 --refine 30（G を z で勾配降下）: 途中経過でボウル 0.55→0.60。
  - 証拠の記録 --ev_log: 全体カメラは動いている物をはっきり区別するが、手首カメラは腕が動くと区別できない → 計画で変わる情報がほぼ無く、情報利得の項はほぼ 0。ゆっくり押す場面 --push_steps 30 では確率をためる belief が効く見込み。
- 2026-10-22: 計算資源は nii0・nii1・aloha（5090、`~/work/wt_b62` を手元から rsync、venv `~/work/venvs/eiplL312`）・手元の PC の 4 台（nii2 は無い）。分散評価は `~/work/outputs/runjobs.sh <REPO> <PY> <並列数> "名前|条件|課題" ...`（共通引数は環境変数 A）、出力 `~/work/outputs/eval/b62dev/`。
  - 主表の評価は 3 シードとも完了（VLM 食料品 0.37 vs WM 0.62、物の候補は妨害ありで 3 シードとも有意）。切り分け: 選び直し必須、行動を入れない WM でも差なし（主体感の主張は弱める）。
  - 情報を取りに行く項: 手を止めると長い間隔の比較で両カメラとも小さな動きを見分けられる → 「止めて見る」候補（--look、2 手先の EFE）。じわじわ押す場面（--dist 0.02 --push_steps 60）で 100 回: 見る版 0.55 vs 一回で決める 0.46（p=0.24）。300 回の分散評価中（c3_*）。
  - 2026-10-22 15:20: 「開始時の姿勢に戻って見る」（--look --look_home 1、a40073c）でじわじわ押す場面のボウル 0.61（止めて見ない 0.52 p=0.002、一回で決める 0.40 p=8e-8）。食料品・一瞬で押す場面・α=0 を 4 台で評価中（g_*, i_look_*, a0_look）。runjobs.sh のジョブは "名前|条件|課題|追加の引数"。起動前に GPU が空いているか必ず確認（重ねて OOM にした）。
  - 2026-10-22 18:00: シード 3 ボウルで 止めて見る + --refine 30 が 0.71（止めて見ない 0.52、p=2e-9）。全シード × 2 場面で look+refine / belief+refine を評価中（s{1,2,3}_{sp,ob}_{lookrf,belrf}）。runjobs の追加引数に $HOME は使えない（絶対パスで）。pkill -f のパターンが自分のコマンド行に入ると自分を殺す（何度もやった）。
  - 2026-10-22 22:40: 全評価完了・main 523ffd1（README と `paper_var/creep_look_rf.txt`）。最終の設定 = 止めて見る + --refine 30。3 シード × 2 場面: 一回で決める 0.40 → 確率をためる 0.48 → +推論 0.52 → +見る(α=0) 0.55 → +α 0.56（α の上乗せは p=0.35、効くのは 2 手先の期待値で見るかを決めること）。押さない場面でも下がらない。論文は「2 手先の EFE で見る・動くを選ぶ」を主張の中心に、α は切り分けとして書く方針（ユーザーに説明済み、異論なし）。
  - 2026-10-23 05:30: 方針追加「play で学んだ方策に目標を与えたら通常の LIBERO と同等、かつ柔軟」。目標の出どころ（出来事・目標画像・指示文）を同じ q(g) に入れる（--goal task --goal_src image|instr_som、main c25a02d、Overleaf f56765d の Q6）。目標画像は 3 シードで正解位置と同等（0.85 対 0.87）、言語ありの方策 0.58 より上。指示文は Qwen 7B の物選び精度で頭打ち（ボウル 59%）。目標を与えたら驚きは追跡だけ（--ev_w 0 既定）、見る観測模型は --look_pmove 0.1。Qwen は 24GB 機では方策と同居できない → aloha（32GB）で回す。pkill -f は自分のコマンド行にも当たるので注意。
- 10/23 17:00: 指示文 Qwen3-VL-8B 8bit CoT 3 シード ボウル 0.64±0.04（Qwen2.5 0.48）、食料品 0.74（差なし）、論文 Q6 反映。LIBERO-Goal goalft 10k（nii0 none / nii1 lang）: 習慣 16/200、正解位置 42/200、目標画像 29/200、指示文あり方策 19/200 → 方策が弱いのが律速。次は lang 条件の評価経路と学習不足の切り分け。
- 10/23 夜: LIBERO-Goal の律速は方策の実行ではなく z の推論。デモの z（同じ配置）88/100、配置が違うと 21/100、z に誤差 0.7 でも 85。目標画像で条件づけた z の事前分布（exp62B_gcprior.py）は 46/200 で頭打ち。次の案（ユーザに提示中）: 目標画像を方策に直接入れる GCBC か、z を物に相対的な表現にして学び直す。
- 10/24: ゲートの経路（推論の既定）の PB は行動をほぼ変えない（点の入れ替え 0.0000、z 1 mm）。指示文ありの方策はマスク無しの経路（`--pb_mode full` / `--gate_off`）で LIBERO-Goal 64/100（前の 12% はゲートの経路で測った誤り）。点の方策は full_pb_tokens でマスク無しの経路へ（ptfull、nii1）。
- 10/24: テーマ A・C はいったん終了（ユーザ）。aloha（RTX 5090）も 62B に使ってよい。整理済み: aloha は LIBERO-90 の展開・変換・e67_stage を削除（空き 451 GB）、nii0 はテーマ A の途中の ckpt を削除（最後の ckpt は残す、空き 543 GB）。他人の物（fruit-waseda 等）は触らない。
- 10/24 夕: 論文の言語ありの対照はゲートの経路（指示文が空）で測っていた誤り。マスク無しの経路（exp62B_efe.py --gate_off、82fa947）で play_both_lang: 元の課題 0.92（論文 0.58）、「動かされた方」0.68（論文 0.28）→ 論文の言語との比較の主張は崩れる（a8e33b6）。進行中: pttext 30k（nii0、明日昼）、ptimg = 点を段 3 のトークンに足す（nii1、4bb19e8、今夜）。aloha の ckpt の ds_meta.pkl は numpy 2 → sys.modules の別名で変換（元は ds_meta.np2.pkl）。
