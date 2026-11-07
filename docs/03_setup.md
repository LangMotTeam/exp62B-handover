# 新しい PC の環境構築

元の PC の環境は次のとおりです。パッケージの一覧は `docs/pip_freeze_local.txt` にあります。

- GPU: RTX 4090（24 GB）
- Python 3.12.15
- torch 2.8.0+cu128、numpy 1.26.0、transformers 4.57.0、robosuite 1.4.0、mujoco 3.2.5

eiplL の `CLAUDE.md` にある環境の注意も必ず読んでください。

- `pip install -e .` をしない。
- torch は GPU の compute capability に合わせる。RTX 5090 は cu128 が必要です。
- `requirements.txt` は `--no-deps` で入れる。

## 1. コード

```bash
mkdir -p ~/work && cd ~/work
git clone git@github.com:LangMotTeam/eiplL.git eiplL          # main。62B の最後の変更は 54015d4
git clone https://github.com/Lifelong-Robot-Learning/LIBERO.git LIBERO && (cd LIBERO && git checkout 8f1084e)
git clone https://git.overleaf.com/6ad7e34bd72db1d3c7fa1238 ~/overleaf_exp62B   # Overleaf の git 認証トークンが要る
```

- eiplL の `.git` は約 490 MB あります。過去に重みが commit されたためです。
- eiplL は main だけを使います（`experiment/*` は触らない）。

## 2. venv

```bash
python3.12 -m venv ~/work/venvs/eiplL312
~/work/venvs/eiplL312/bin/pip install torch==2.8.0 torchvision --index-url https://download.pytorch.org/whl/cu128
~/work/venvs/eiplL312/bin/pip install --no-deps -r ~/work/eiplL/requirements.txt   # torch 系の行は外してから
# 足りない物は docs/pip_freeze_local.txt の版で個別に入れる
echo ~/work/LIBERO > ~/work/venvs/eiplL312/lib/python3.12/site-packages/libero_repo.pth
```

LIBERO の設定ファイル `~/.libero/config.yaml` は、元の PC では次の内容でした。パスは新しい PC に合わせてください。

```yaml
assets: ~/work/LIBERO/libero/libero/assets
bddl_files: ~/work/LIBERO/libero/libero/bddl_files
benchmark_root: ~/work/LIBERO/libero/libero
datasets: ~/work/data/LIBERO-datasets
init_states: ~/work/LIBERO/libero/libero/init_files
```

評価は `MUJOCO_GL=egl HF_HUB_OFFLINE=1` で動かします（`tools/runjobs.sh` が設定します）。

## 3. Hugging Face のモデル（`~/.cache/huggingface/hub`）

| モデル | 用途 | 大きさ |
|---|---|---|
| `lerobot/xvla-base` | X-VLA の土台（方策の読み込みに要る） | 3.3 GB |
| `Qwen/Qwen2.5-VL-7B-Instruct` | 表 II の VLM の対照 | 16 GB |
| `Qwen/Qwen3-VL-8B-Instruct` | 表 VI の指示文の対照（8bit） | 17 GB |

最初の 1 回は `HF_HUB_OFFLINE` を付けずに読み込むか、`huggingface-cli download` で落としておきます。
Qwen は 24 GB の GPU では方策と同居できません。元の環境では aloha（RTX 5090、32 GB）で回しました。

## 4. 小さな部品（このレポジトリに入っている）

```bash
bash ~/work/exp62B_handover/tools/install_artifacts.sh
```

次の物を、eiplL のスクリプトが前提とする場所に置きます。

| 置き先 | 中身 |
|---|---|
| `~/work/outputs/actwm/` | WM 8 個（手首 / 全体 × ボウル / 食料品 × 行動あり / なし、先読み 2、β-NLL） |
| `~/work/outputs/objprior/` | 物の候補（play でグリッパを閉じた位置の混合ガウス） |
| `~/work/outputs/eval/evwm/` | 証拠の較正 |
| `~/work/outputs/train/policies.XVLA/<各 ckpt>/` | ckpt の付属ファイル（`ds_meta.pkl`・`setting.json`・`pb_label*`） |

証拠の較正ファイルは 3 つです。

- `fit_cal2b.json`: 完全な手法の 2 段の証拠。
- `fit_mem.json`: 開始画面の証拠、`--look_mem` 用。
- `fit_warp.json`: 描き直しの案 C、論文では使っていない。

`ds_meta.pkl` には numpy の版の問題があります。aloha では numpy 2 用に変換した物を使い、元の物は `ds_meta.np2.pkl` として残しています。読めないときは、`sys.modules` に `numpy._core` の別名を入れて読み直してください。

## 5. 方策の重み（git に入っていない、各 3.4 GB、新しい PC へは移さない）

2026-11-07 のユーザの判断で、新しい PC へは移しません。新しい PC では 62B を元にした新しい研究を始めるためです。
以下は、必要になったときのための記録です。

| 用途 | ckpt（`~/work/outputs/train/policies.XVLA/` の下） |
|---|---|
| 特徴の符号化器（WM の入力の特徴、`exp62B_efe.py` の `ENC`） | `20261011_182239_libero_spatial_ee6d10_replay_libero_s2_ctxB_wm_base/checkpoint/020000.pth` |
| 論文の方策 シード 1（1234） | `20261020_080527_libero_object_ee6d10_replay_exp62B_play_objft/checkpoint/010000.pth` |
| 論文の方策 シード 2 | `20261021_195855_libero_object_ee6d10_replay_exp62B_play_objft_s2/checkpoint/010000.pth` |
| 論文の方策 シード 3 | `20261021_200532_libero_object_ee6d10_replay_exp62B_play_objft_s3/checkpoint/010000.pth` |
| objft の初期値（学び直すときだけ） | `20261019_151837_libero_spatial_ee6d10_replay_exp62B_play_obj/checkpoint/020000.pth` |

ボウル・食料品の両方の場面で、同じ objft の方策を使います。md5 は `artifacts/ckpt_md5.txt` にあります。

ある場所（2026-11-07 に確認）:

- nii1（`~/work/outputs/...`、ユーザ assimilation1）: 全部
- aloha（ユーザ trossen）: 全部
- nii0（ユーザ assimilation）: シード 2 以外
- 元の PC（assimilation2）: 全部

運び方は、新しい PC から届くかどうかで決まります。

- 研究室のサーバに ssh で届く場合:
  ```bash
  rsync -av --relative nii1:work/outputs/train/policies.XVLA/./20261020_080527_libero_object_ee6d10_replay_exp62B_play_objft ~/work/outputs/train/policies.XVLA/
  ```
  他の ckpt も同様に運び、そのあと `md5sum -c` で確かめます。
- 届かない場合: 誰かがサーバから外付けのディスクで運ぶか、限定公開の置き場（Hugging Face の private repo など）を経由します。外部に置くかどうかはユーザに確認してください。

## 6. 学習データ（学び直すときだけ）

LeRobot 形式で、nii1 の `~/.cache/huggingface/lerobot/local/` にあります。

| データ | 大きさ |
|---|---|
| `libero_{spatial,object,goal,10}_ee6d10_replay` | — |
| `exp62B_moved_none_fps10` | 9.5 GB |
| `exp62B_moved_other_none_fps10` | 9.4 GB |
| `exp62B_obj_moved_none_fps10` | 15 GB |
| `exp62B_obj_other_none_fps10` | 15 GB |

config は eiplL の `experiments/config/20261019_exp62B_play_obj.py` → `20261020_exp62B_play_objft.py` の順です。環境変数は `EIPL_PLAY_INIT`・`EIPL_SEED` を使います。

## 7. 動作確認

```bash
cd ~/work/exp62B_handover
NEP=2 OUT=/tmp/smoke X="" bash tools/run_full_method.sh smoke   # 6 本 × 20 エピソード。止めるなら 1 本目の efe.jsonl が出たところで
python tools/paired.py summ /tmp/smoke/smoke_s1_sp_creep
```

手元で回すときは `free -h` を確かめてから、`systemd-run --user --scope -q -p MemoryMax=24G -p MemorySwapMax=0` を付けてください。
