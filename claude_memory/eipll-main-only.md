---
name: eipll-main-only
description: eiplL (LangMotTeam/eiplL) work goes to main only; never touch experiment/* branches
metadata:
  node_type: memory
  type: feedback
  originSessionId: a92ba51a-a80b-46a7-a26d-a61b834859e6
  modified: 2026-10-11T05:46:27.177Z
---

For LangMotTeam/eiplL, commit/push to `main` only, and do not checkout, modify, or push `experiment/*-work` branches.

**Why:** User instruction (2026-10-11): "mainを更新対象にし、ブランチには触らないように". Other members' work lives on those branches.

**How to apply:** Pull/rebase on main before pushing; `git add` explicit paths only (repo has no .gitignore). Theme A (exp62, 身体の文脈) runs on host `nii0` (ssh alias, user assimilation, RTX 4090 24GB). See [[eipll-exp62a-nii0]].
