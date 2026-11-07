# exp62B 引き継ぎ — Claude への指示

このレポジトリは eiplL の実験 62B を引き継ぐためのものです。
新しい PC では、62B を元にした新しい研究を始めます。62B の方策の重みは新しい PC には無く、62B の評価は回し直せません。
元の PC（assimilation2）で 2026-10-11〜11-07 に Claude と進めた研究を引き継ぎます。
作業を始める前に、この文書と `docs/02_paper.md`・`docs/06_todo.md` を読んでください。

## 必ず守ること（ユーザの指示）

1. **報告・返答・質問はすべて日本語で書く。** 途中経過、バックグラウンド処理の通知、最終まとめも含みます。コード・コマンド・パスはそのままでかまいません。
2. **論文は英語版と日本語版を必ず両方直す。**
   - 英語版: `main_ieee.tex`・`sections_ieee/`
   - 日本語版: `main_ieee_ja.tex`・`sections_ieee_ja/`
   - 図: `figures/overview_ieee.tex` は `\ovt{英}{日}` で両方の文字を持つ。
3. **Overleaf は push の前に必ず pull する。** 共同で編集しているためです。
   - 正本は `~/overleaf_exp62B`（Overleaf の git）です。このレポジトリの `paper_snapshot/` は控えなので、編集しないでください。
4. **ページ数**: 参考文献込みで 8 ページ以内（ICDL 2026。6 ページ + 有料 2 ページ）。
   - 直したら英日ともビルドし、9 ページ目が空であることを確認する（`tools/ieee_build.sh`）。
5. **eiplL（`LangMotTeam/eiplL`）は main にだけ push する。**
   - `experiment/*` のブランチは見ない・触らない。他のメンバーの作業です。
   - push の前に `git fetch && git rebase origin/main` をする。
   - `git add` はパスを明示して行う。eiplL には `.gitignore` が無く、`__pycache__` や重みが混ざりやすいためです。
   - ckpt は commit しない。
6. **62B で新しい実験を勝手に始めない。** 2026-11-05 に「ここまでの結果で論文にまとめる」と決まっています。
   - 実験を足すのは、ユーザが明示的に頼んだとき（査読対応など）だけ。
   - 回す前に、何を何本回し、何時間かかるかを伝えて了承を得る。
7. **手元の PC で重い処理を回すときは、メモリの上限を付ける。** VS Code と Claude が落ちないようにするためです。
   - 先に `free -h` で空きを確認する。
   - `systemd-run --user --scope -q -p MemoryMax=24G -p MemorySwapMax=0 <cmd>` で実行する。
   - 大きなログやファイルを丸ごと読まず、`tail`・`grep` で絞る。
8. **研究方針の約束**
   - 強化学習は使わない。行動は推論時に EFE で選ぶ。
   - 「印（赤丸）の方策」の案は中止済み。
   - 目標を方策に与える形は、画像上の 2 次元の点（クリック）とする。実機の観点から、目標画像を方策に直接入れるのは不可。
   - 論文の「目標画像」は、q(g) に入れる証拠としての使い方であり、方策の入力ではない。

## 元の PC から持ってきたメモリ

元の PC の Claude のメモリのうち、62B に関わるものを `claude_memory/` に置いています。
新しい PC の Claude のメモリに入れるときは、`~/.claude/projects/<作業ディレクトリ名>/memory/` に写し、`MEMORY.md` に 1 行ずつ索引を足してください。
メモリの中身は書いた時点の事実です。パス・ホスト名・ファイル名は、使う前に今もあるか確かめてください。
特に `nii0`・`nii1`・`aloha`・`assimilation2` は元の PC からの ssh 名なので、新しい PC から届くとは限りません。

## コード・データの場所

- **コード**: eiplL の main。62B のスクリプトは `experiments/config/scripts/exp62B_*.py` です。
  - 評価の本体は `exp62B_efe.py`。信念は `exp62B_belief.py`、WM の学習は `exp62B_actwm.py`、証拠の較正は `exp62B_evfit.py`・`exp62B_memfit.py` です。
  - 学習の config は `experiments/config/2026101*_exp62B_*.py` です。
  - 論文の数値と実験の対応は `docs/05_results_map.md` にあります。eiplL の `paper_var/*.txt` の大半は TMLR 初版の古い方策の数字なので、注意してください。
  - 経緯の詳細は `experiments/config/README.md` の「実験62B」節（7226 行目〜）にあります。とても長いので `grep` で読んでください。
  - eiplL の環境の注意は eiplL の `CLAUDE.md` にあります。`pip install -e .` をしない、torch は GPU に合わせる、など。
- **パスの前提**: スクリプトは `~/work/outputs/...` の配置を前提にしています。WM・物の候補・ckpt の場所は `exp62B_efe.py` の 57〜68 行に書かれています。`tools/install_artifacts.sh` がこの配置を作ります。
- **重み**: 方策 3 シードと特徴の符号化器は git に入っておらず、新しい PC へも移していません（ユーザの判断、2026-11-07）。置き場所の記録は `docs/03_setup.md`、md5 は `artifacts/ckpt_md5.txt` にあります。新しい研究で必要になったら、ユーザに相談してください。

## 作業の流れ

- **評価を回す**: `tools/runjobs.sh`（並列 2 まで。24 GB の GPU で 1 本 8.5 GB）を使う。完全な手法の例は `tools/run_full_method.sh` です。
  - 1 シード × 1 場面 × 300 本で約 50 分かかります（RTX 4090）。
  - 起動前に `nvidia-smi` で GPU が空いているか確かめる（重ねて OOM にしたことがある）。
- **集計**: `python tools/paired.py summ <dir>` と `python tools/paired.py pair '<A の glob>' '<B の glob>'` を使う。
  - 論文の数値はシード平均 ± 標準偏差（ddof=1）。
  - 検定は対応のある McNemar で、3 シードをまとめて行う。
  - 本文の地の文には p 値を書かない。「変わらない」は「有意でない（p>0.05）」の意味です。
- **論文を直す**:
  - `git pull` → 英日を編集 → `tools/ieee_build.sh main_ieee.tex ieee` と `tools/ieee_build.sh main_ieee_ja.tex ieee_ja` でビルド → 8 ページか確認 → commit → `git pull` → `git push`。
  - 図を直したら、PDF を画像にして目で確かめる（`pdftoppm -r 300` で切り出す）。

## 落とし穴（実際に踏んだもの）

- `pkill -f <パターン>` は、そのパターンを含む自分のコマンド行にも当たって自分を殺す。何度もやりました。
- `runjobs.sh` の追加の引数に `$HOME` や `~` を書くと展開されない。絶対パスで書く。
- `ieee_build.sh` の 2 つ目の引数は接尾辞そのもの。日本語版に `_ja` と書くと `build__ja` になり、古い PDF を見てしまう。`ieee_ja` と書く。
- ページを詰めるとき、最後の参考文献（Tani の本、4 行）がまとめて次のページに送られる。前のページを少し削っても効かないことがある。
- 本文の数値を変えたら、要旨・はじめに・結論にある同じ数値も直す。

## 今の作業（2026-11-07 時点）

詳細は `docs/06_todo.md` にあります。

- 査読対応の対照実験 2 種を、元の PC で回している最中でした。どちらも表 IV の完全な手法と同じ場面で、3 シード × 2 場面です。
  - 「決まった時刻（ステップ 10）に必ず 1 回見る」: `--look_sched 10`、出力は `sched_*`
  - 「max q < 0.9 なら見る」: `--look_thresh 0.9`、出力は `thr_*`
- 結果が出たら、完全な手法（`results/raw/server_copies/c8/wm2_*`）と対で比べる。そのうえで、表 IV か IV-C 節の「Instrumental and epistemic value」の段落に英日とも足す。8 ページに収め、eiplL の `paper_var` にも記録する。
