---
name: exp62b-paper-overleaf
description: 62B 論文は ~/overleaf_exp62B（push 前に pull）。2026-11-05 に TMLR から IEEE 系（RO-MAN / ICDL）へ変更
metadata:
  node_type: memory
  type: project
  originSessionId: bece3486-2203-496a-9dbc-81e4dfc21b39
  modified: 2026-11-04T23:38:24.300Z
---

62B の論文は Overleaf、手元 clone は `~/overleaf_exp62B`。push 前に必ず pull。英語（`sections/`）と日本語（`sections_ja/`）を両方更新する。

- 2026-10-22: IROS → TMLR（tmlr.sty）に変更。
- 2026-11-05: ユーザ「TMLRは厳しいと思うので、IEEE系（ROMAN/ICDL）をターゲットにします」。IEEEtran 会議形式・短い本文に作り直す。TMLR 版は残しておく。

- IEEE 版は `main_ieee.tex`・`sections_ieee/`（日本語 `main_ieee_ja.tex`・`sections_ieee_ja/`）。TMLR 版 main.tex も残す。ICDL 2026 の規定: 参考文献込み 6 ページ、1 ページ 15,000 円で +2 ページ（最大 8）、single-blind、締切 3〜4 月。ユーザは 8 ページまで使う意向（11/05）。手元ビルドは scratchpad の `ieee_build.sh`。

**Why:** TMLR の採択は厳しいとユーザが判断。
**How to apply:** 体裁・分量・ストーリーは IEEE 会議（RO-MAN / ICDL）向けにする。関連研究も発達・HRI の文脈（[[exp62b-paper-wrapup]]）。
