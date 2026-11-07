# exp62B 引き継ぎ: 世界モデルの驚きを目標にする言語なし play 方策

eiplL の実験 62B（テーマ B）の研究を引き継ぐためのレポジトリです。
新しい PC では、この実験を元にした**新しい研究**を始めます（2026-11-07 ユーザ）。62B の方策の重みは新しい PC へ移しません。
コードの本体は `LangMotTeam/eiplL` の main にあります。このレポジトリには次の物を入れています。

- 研究と論文の今の状態
- 決めてきたことと、その理由
- 実験の再現手順
- 小さな学習済みの部品と、生の評価結果
- Claude が作業を引き継ぐための指示とメモリ

状態は 2026-11-07 時点です。

- 論文: IEEE ICDL 2026 向け。参考文献込みで 8 ページ。英語版と日本語版の両方があります。
- 正本: Overleaf（`https://git.overleaf.com/6ad7e34bd72db1d3c7fa1238`）。
- コード: eiplL の main、commit `54015d4` 時点。

## 研究の要約

二つの同じボウルの片方を人がそっと押すと、「この押した方を運んで」という意味になります。
しかし、今の画面だけを見てもどちらのことかはわかりません。
ロボットは運ぶ課題そのものは決まっていて、どの物を運ぶかだけを推論します。
手がかりは、自分の予測の誤差（驚き）だけです。言語・報酬・強化学習は使いません。

- **習慣**: ラベルのないデモから play 方策（X-VLA）を学びます。潜在の計画 z の事前分布から、計画の候補を出します。
- **何が動いたか**: ロボットの画像特徴を予測する世界モデル（WM）を使います。カメラは手首と全体の 2 つで、β-NLL で学習しています。自分の動きでは説明できない変化が「驚き」です。驚きを、物の仮説ごとの尤度比として信念 q(g) にためます。
- **選ぶ**: 期待自由エネルギー（EFE）で、習慣の計画から 1 つを選びます。選好は「q が指す物に手が届く」です。上位の候補の z は、デコーダ越しに勾配で修正します（計画の推論）。
- **止まって見る**: 物を動かさない観測行動の「look」も候補に入れます。look では始まりの姿勢に戻って止まります。見るかどうかは、2 手先の EFE で決めます。中身は、ベイズ決定の preposterior value に情報利得と手間を足したものです。
- **時刻が不明でもよい**: look のときに始まりの画面と比べる「開始画面の証拠」を使えば、事象の時刻を知らなくても済みます。

主な結果は LIBERO のボウル（spatial）と食料品（object）の 2 場面で、3 シード、1 シード 1 場面あたり 300 本です。

- 急な押し: 成功率は習慣 0.31 → 0.52。違う物を運ぶ率は 1/3 になります。画素差や VLM（Qwen2.5-VL-7B）での目標選びより上です。
- 2 cm がじわじわ動く押し: 止まって見ると、違う物の率が半分になります（表 IV）。
- 開始画面の証拠: 事象の時刻が不明でも、時刻既知とほぼ同じ成功率になります。押す時刻がでたらめな場合は、時刻既知を上回ります。
- 目標画像・指示文も同じ q(g) に入れられます（表 V・VI）。

数値と実験の対応は `docs/05_results_map.md` にまとめています。

## 構成

| 場所 | 中身 |
|---|---|
| `CLAUDE.md` | Claude への引き継ぎ指示。守ること、作業の流れ、今の作業 |
| `docs/01_research.md` | 研究の流れ、決めたこととその理由、うまくいかなかったこと |
| `docs/02_paper.md` | 論文の状態・書き方の約束・査読対応の記録・ビルドとページの調整 |
| `docs/03_setup.md` | 新しい PC の環境構築（eiplL・venv・LIBERO・HF のモデル・重み） |
| `docs/04_experiments.md` | 評価の回し方、完全な手法のフラグ、対照、解析、計算機の使い方 |
| `docs/05_results_map.md` | 論文の各表の数値 ↔ フラグ・ckpt・生の結果・集計ファイル |
| `docs/06_todo.md` | 残っている作業 |
| `docs/pip_freeze_local.txt` | 動いている venv（Python 3.12、torch 2.8.0+cu128）のパッケージ一覧 |
| `artifacts/` | WM（8 個 × 32 MB）・物の候補・証拠の較正 JSON・方策の ckpt の付属ファイル・重みの md5 |
| `results/collect/` | サーバごとの結果をまとめた collect（`ci`・`ig`）と、それを集計したスクリプト |
| `results/raw/` | 生の評価結果（`efe.jsonl.gz`）。`local_b62dev/` は手元の PC の分、`server_copies/cN/` はサーバから写した分 |
| `tools/` | `runjobs.sh`（評価の並列実行）・`run_full_method.sh`・`paired.py`（集計と McNemar）・`ieee_build.sh`・`install_artifacts.sh`、`as_run/`（実際に使った起動スクリプト） |
| `claude_memory/` | 元の PC の Claude のメモリのうち、62B に関わるもの |
| `paper_snapshot/` | Overleaf の 2026-11-07 時点の控え（commit 43f5b5a）。**正は Overleaf** |

## 新しい PC で始める

```bash
git clone git@github.com:LangMotTeam/<このレポジトリ>.git ~/work/exp62B_handover
git clone git@github.com:LangMotTeam/eiplL.git ~/work/eiplL      # main（54015d4 以降）
git clone https://git.overleaf.com/6ad7e34bd72db1d3c7fa1238 ~/overleaf_exp62B   # Overleaf の git トークンが要る
# 環境構築: docs/03_setup.md
bash ~/work/exp62B_handover/tools/install_artifacts.sh    # WM などを ~/work/outputs/ へ置く
```

方策の重み（各 3.4 GB × 4）は git に入れておらず、新しい PC へも移しません（ユーザの判断）。
62B の評価をそのまま回し直すことは、新しい PC ではできません。重みの置き場所は `docs/03_setup.md` に記録しています。
このレポジトリの生の結果（`results/`）があれば、論文の数値の集計や検定はやり直せます。

Claude で続けるときは、まず `CLAUDE.md` を読ませてください。
