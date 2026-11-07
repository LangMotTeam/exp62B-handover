---
name: local-memory-care
description: ローカル PC のメモリ不足で VS Code を落とさない。手元で回すときは systemd-run で MemoryMax を付ける、重い処理はサーバ
metadata:
  type: feedback
---
ローカル PC で VS Code がメモリ不足で落ちないように注意する（2026-10-24 ユーザ指示）。

**Why:** VS Code と Claude Code の拡張・複数の claude が同じ PC で動いている（60 GB、スワップ 2 GB）。落ちるとセッションが止まる。
**How to apply:** 学習・評価・大きな読み込みは nii0 / nii1（研究室サーバ）で回し、ローカルでは走らせない。コマンドの出力は tail / grep で絞り、大きなファイルやログを丸ごと読まない。見張りのループや tmux のセッションは使い終わったら止める。ローカルで回すときは必ず systemd-run でメモリの上限を付ける（2026-10-24 ユーザ指示）: `systemd-run --user --scope -p MemoryMax=16G -p MemorySwapMax=0 <cmd>`（上限を超えたらその処理だけが落ち、VS Code は守られる。--user で動くことを確認済み）。先に `free -h` で空きも確かめる。[[eipll-exp62b-nii1]]
