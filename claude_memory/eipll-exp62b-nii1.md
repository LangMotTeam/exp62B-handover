---
name: eipll-exp62b-nii1
description: "Theme B (exp62, 驚きで計画し直す) runs on nii1 from xvla-base; env/data/config layout there"
metadata:
  node_type: memory
  type: project
  originSessionId: bece3486-2203-496a-9dbc-81e4dfc21b39
  modified: 2026-10-11T06:28:11.196Z
---

Theme B of eiplL exp62 (surprise-triggered replanning, HANDOFF_exp62B_surprise.md) runs on ssh host `nii1` (user assimilation1, RTX 4090 24 GB, 16 cores, 60 GB RAM). Set up 2026-10-11.

- User chose to start from **xvla-base, not the exp41b 60k ckpt** (41b ckpt is on the suzuki machine only). So absolute success rates are not comparable to exp60/61 or other themes; theme B compares replan modes within one ckpt.
- Config `experiments/config/20261011_libero_s2_ctxB_wm_base.py` (batch 2 × accum 16 to fit 24 GB; anneal_calls scaled). `EIPL_BASE_CKPT=none` opt-in in `20261008_libero_gate_pblang.py`.
- Repo clone: `~/work/eiplL` (do NOT touch `~/work/code/eiplL`, someone else's dirty checkout). Env: `~/work/venvs/eiplL` (conda **Python 3.12** — requirements.txt freeze and vendored lerobot need 3.12; install with `pip install --no-deps -r`, freeze has internal conflicts). LIBERO via `.pth` to `~/work/code/LIBERO`; extra deps bddl/easydict/gym.
- Data: `~/work/data/libero_hdf5`, stage `~/work/data/libero_replay_stage`; setup scripts/logs in `~/work/outputs/setup/`.
- LIBERO-Plus env not built (not theme B's main eval; run with EIPL_SKIP_PLUS=1).

Related: [[eipll-main-only]]
