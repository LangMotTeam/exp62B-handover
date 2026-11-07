# 関連研究サーベイ：「What Moved? Selecting Language-Free Play Plans by World-Model Surprise」(IROS 2027 投稿向け)

調査日：2026-10-21。arXiv API、学会ページ、Web 検索で書誌を確認した。BibTeX は `survey_refs.bib` にある。確認できなかった項目には `note = {UNVERIFIED}` を付けた。

---

## (a) 新規性の評価（要約）

**結論：中核のアイデアを先取りした論文は見つからなかった。** 中核のアイデアとは次の 3 点の組み合わせである。(i) 言語も報酬も RL も使わず、(ii) 行動条件付き世界モデルで自己運動を説明し尽くした後に残るサプライズを「選好（preference）」とし、(iii) play から学んだ潜在プランを EFE（risk + habit）で選ぶ。これを同時に行う論文は、2026 年 10 月時点で確認できなかった。ただし、構成要素ごとに近い先行研究は多い。査読者からは「既存部品の組み合わせ」と言われる危険がある。

**新しいと言える点**
1. **サプライズを外受容的な「目標指定」に使う点**：既存研究ではサプライズ/予測誤差を、(a) 探索報酬（ICM, Plan2Explore, CEE-US）、(b) 故障・異常検知（PATCH, Foresight, Ward+ ICRA'26）、(c) 自他弁別（Lanillos ECAI'20）、(d) イベント分節や物理違反の検出（Aakur CVPR'19, Garrido 2025）に使ってきた。「サプライズの空間位置を、行動選択の preferred outcome に変換する」使い方は見当たらない。
2. **play prior を habit 項とする EFE によるプラン選択**：GLean（Matsumoto & Tani 2020）と Han+ (Nat. Commun. 2024) は「習慣 prior ＋ 目標事後推論」を理論・小規模ロボットで扱った。ただし目標は外部から与えられていた。Fujii & Murata (RA-L 2025) と Yokozawa+ (2025) は実ロボットで EFE を使ったが、目標は goal 観測で与えている。本研究は「目標を観測から自動で立てる」点と「VLA 規模の play prior」という点が新しい。
3. **言語指示やメモリでは解けない設定を示した点**："the moved one" と指示しても失敗し（0.28）、pre-event フレームを与えても失敗する（0.37）。これは、VLA/VLM が時間的な変化の推論やメモリを苦手とする最近の報告（MemoryVLA, MIKASA, μVLA, VLM-SubtleBench, VLM4D）と合っている。

**リスク（脅威度の高い順）**
- **PATCH (Zhou+ 2026, arXiv 2606.16690)**：action chunk で条件付けた**パッチ単位の潜在イノベーション**を使い、「ロボット自身の運動で説明できない残差」を蓄積して外乱を局在化する。サプライズ計算の部分は本研究とほぼ同じ発想である。違いは用途で、PATCH は実行を一時停止して回復するために使い、目標設定には使わない。**必ず引用し、差分を明記する。**
- **Event-Driven Proactive Assistive Manipulation (Liu+ 2026, arXiv 2603.23950)**：人の操作の前後スナップショットから状態変化を読み取り、VLM で目標を推論して能動的に手伝う。「変化を目標にする」という問題設定は近い。違いは 3 点で、VLM と事前定義のプリミティブを使うこと、play prior や世界モデルを使わないこと、自己運動との分離をしないこと。
- **ITPS (Wang+ ICRA 2025) / DynaGuide (Du & Song NeurIPS 2025) / GPC (Qi+ RA-L 2025) / V-GPS / FOREWARN / RoboMonkey**：「生成方策のサンプルを外部スコアで選ぶ」という枠組みはすでに確立している。特に ITPS は point goal と L2 距離を使っており、本研究の risk 項（p* との距離）と形式がほぼ同じである。**新規性は「p* をどう得るか（サプライズ）」と「habit 項による EFE 解釈」に置くべきで、選択の仕組みそのものを新規性として主張してはいけない。**
- **GLean (Matsumoto & Tani 2020)、Han+ 2024**：habit prior と goal-directed 推論を組み合わせる理論は先行している。−λ log p(z) を habit 項と呼ぶなら、これらの引用は必須である。
- **WatchAct (Li+ 2026)**：LIBERO 上で「人の行動履歴に基づく操作」を評価するベンチマーク。言語指示は付くが、「人が何をしたかから目標を読む」という動機は重なる。
- **HULC++ / VAPO**：play データから affordance（どこで握るか）を学ぶ。本研究の object prior（play でグリッパが閉じた位置の MDN）とほぼ同じ発想なので、新規性として主張しないこと。

**推奨する位置付け**：「サプライズ駆動の目標指定」（新）＋「play prior からの EFE プラン選択」（既存部品を新しい問題に適用）＋「言語/VLM/メモリでは解けない "what moved" 課題」（問題提起）。この 3 本柱で書くのがよい。

---

## (b) カテゴリ別の論文

凡例：**関係** = 本研究との関係。⚠ = 新規性への脅威。

### 1. Play からの学習・潜在プラン・タスク非依存データ

| 論文 | 会議・年 | 概要 | 関係 |
|---|---|---|---|
| Lynch et al., "Learning Latent Plans from Play" (Play-LMP) | CoRL 2019 | 遠隔操作の play データから潜在プラン z（posterior/prior）と z で条件付けた方策を学ぶ。目標画像で条件付ける。 | 本研究の z 構造の直接の祖先。違いは、目標画像を使わず prior から z をサンプルして EFE で選ぶ点。 |
| Lynch & Sermanet, "Language Conditioned Imitation Learning over Unstructured Data" (MCIL) | RSS 2021 | 言語ラベルが 1% 未満の play から言語条件付き方策を学ぶ。 | 「言語で目標を与える」路線の代表。本研究は言語を完全に排除する。 |
| Mees et al., "CALVIN" | RA-L 2022 | play データによる言語条件付き長期タスクのベンチマーク。 | play 研究の標準環境。LIBERO を選んだ理由を書く際に言及する。 |
| Mees et al., "What Matters in Language Conditioned Robotic Imitation Learning over Unstructured Data" (HULC) | RA-L 2022 | 階層的な潜在プランと言語条件付けで CALVIN の SOTA を達成。 | 潜在プラン系の発展形。 |
| Mees et al., "Grounding Language with Visual Affordances over Unstructured Data" (HULC++) | ICRA 2023 | play から学んだ視覚 affordance で到達位置を決め、局所方策に切り替える。 | ⚠ object prior と発想が近い（play 由来の「操作位置」prior）。 |
| Borja-Diaz et al., "Affordance Learning from Play for Sample-Efficient Policy Learning" (VAPO) | ICRA 2022 | play でグリッパが閉じた位置から自己教師で affordance を学ぶ。 | ⚠ 「play でグリッパが閉じた所」を affordance 教師にする点が本研究の object prior とほぼ同じ。必ず引用する。 |
| Rosete-Beas et al., "Latent Plans for Task-Agnostic Offline RL" (TACO-RL) | CoRL 2022 | play の潜在プラン空間の上で offline RL の高位方策を学ぶ。 | 「潜在プランを選ぶ」点は同じだが、報酬と RL を使う。本研究は RL を使わない。 |
| Cui et al., "From Play to Policy" (C-BeT) | ICLR 2023 | 未整理の play データから、目標条件付きの多峰行動を BeT で生成する。 | play からの条件付き生成。条件は目標観測。 |
| Shafiullah et al., "Behavior Transformers" (BeT) | NeurIPS 2022 | k-means で離散化した多峰行動を学ぶ。 | 多峰な habit 方策の例。 |
| Lee et al., "Behavior Generation with Latent Actions" (VQ-BeT) | ICML 2024 | VQ による潜在行動で多峰行動を生成する。 | 同上。 |
| Wang et al., "MimicPlay" | CoRL 2023 | 人の play 動画から潜在プランを学び、ロボット方策を誘導する。 | 潜在プランの別形態。 |
| Chen, Bahl, Pathak, "PlayFusion" | CoRL 2023 | 事後に言語を付けた play から、拡散モデルと離散ボトルネックでスキルを学ぶ。 | 言語ラベル依存。 |
| Liu et al., "LIBERO" | NeurIPS 2023 D&B | 生涯学習用の操作ベンチマーク（Spatial/Object/Goal/Long）。 | 実験環境。 |
| Ye et al., "Latent Action Pretraining from Videos" (LAPA) | ICLR 2025 | ラベルなし動画から潜在行動を学んで VLA を事前学習する。 | 「ラベルなしデータの活用」という文脈で軽く言及する。 |

### 2. 能動的推論（Active Inference）・期待自由エネルギー（EFE）

| 論文 | 会議・年 | 概要 | 関係 |
|---|---|---|---|
| Friston et al., "Active Inference: A Process Theory" | Neural Computation 2017 | EFE による方策選択の標準的な定式化。習慣（habit）prior を含む。 | EFE = risk + ambiguity と habit 項の理論的根拠。 |
| Millidge, Tschantz, Buckley, "Whence the Expected Free Energy?" | Neural Computation 2021 | EFE の導出と、他の目的関数との関係を批判的に検討する。 | EFE の近似（risk のみ）を正当化する際に引用。 |
| Matsumoto & Tani, "Goal-Directed Planning for Habituated Agents by Active Inference Using a VRNN" (GLean) | Entropy 2020 | 経験軌道から潜在 prior（習慣）を学び、目標を満たす潜在変数を推論して計画する。prior が探索を習慣の範囲内に留める。 | ⚠ 「habit prior の中で目標を満たすプランを探す」という考え方は本研究と同じ。違いは、目標が与えられていること、規模が小さいこと、サプライズを使わないこと。必須の引用。 |
| Han, Doya, Li, Tani, "Synergizing habits and goals with variational Bayes" | Nature Communications 2024 | 意図変数 z について、習慣は文脈からの prior、目標指向は目標条件付きの事後推論、という統一理論。 | ⚠ 本研究の G(z) の habit 項を理論的に支える。目標は外から与えられる。 |
| Fountas et al., "Deep active inference agents using Monte-Carlo methods" | NeurIPS 2020 | MCTS と深層生成モデルで EFE を近似する。 | 深層 AIF の代表。 |
| Tschantz et al., "Reinforcement Learning through Active Inference" | arXiv 2020 | 学習したモデルで EFE を最大化して RL タスクを解く。 | 背景。 |
| Mazzaglia et al., "Contrastive Active Inference" | NeurIPS 2021 | 対照学習で EFE を計算し、画像目標の操作課題に適用する。 | 背景。 |
| Mazzaglia et al., "The Free Energy Principle for Perception and Action: A Deep Learning Perspective" | Entropy 2022 | 深層学習の観点から AIF を整理したサーベイ。 | 背景。 |
| Lanillos et al., "Active Inference in Robotics and Artificial Agents: Survey and Challenges" | arXiv 2021 | ロボティクスにおける AIF のサーベイ。 | 背景（1 本だけ引用するならこれ）。 |
| Shin et al., "Prior Preference Learning from Experts" | Neurocomputing 2022 | エキスパートデータから preference prior を学ぶ。 | 「preference をデータから得る」別の手法。本研究は観測時のサプライズから得る。 |
| Schneider et al., "Active Inference for Robotic Manipulation" | RLDM 2022 | 疎報酬の操作タスクで情報探索的な AIF を使う。 | 操作への AIF 適用の例。 |
| Fujii, Isomura, Murata, "Real-World Robot Control Based on Contrastive Deep AIF with Demonstrations" | IEEE Access 2024 | デモと対照学習を組み合わせた深層 AIF で、実ロボットの到達を行う。 | 実ロボット AIF の先行例。目標は観測で与える。 |
| Fujii & Murata, "Real-World Robot Control by Deep AIF With a Temporally Hierarchical World Model" | RA-L 2025（arXiv 2512.01924） | 階層的な世界モデル、VQ で圧縮した行動モデル、抽象世界モデルを使い、実ロボットの操作で EFE による行動選択を行う。目標指向と探索を切り替えられる。 | ⚠ 2025 年の最も近い AIF 操作研究。違いは、目標の与え方、VLA/play prior を使わないこと、外部イベントを扱わないこと。必須の引用。 |
| Yokozawa et al., "Deep AIF with Diffusion Policy and Multiple Timescale World Model" | arXiv 2025 | 拡散方策で候補行動を生成し、世界モデルで EFE を評価して選ぶ（ナビゲーション）。 | ⚠ 「生成方策の候補を EFE で選ぶ」という構造は同じ。違いは、ナビゲーションであること、目標が与えられていること、サプライズを目標にしないこと。必須の引用。 |
| Taniguchi et al., "World Models and Predictive Coding for Cognitive and Developmental Robotics" | Advanced Robotics 2023 | 世界モデルと予測符号化をロボティクスの観点から整理したサーベイ。 | 背景。 |

### 3. 世界モデルのサプライズ・予測誤差（知覚、イベント検出、自他弁別）

| 論文 | 会議・年 | 概要 | 関係 |
|---|---|---|---|
| **Zhou et al., "PATCH: Action-Chunk-Conditioned Latent Patch Innovation Monitoring"** | arXiv 2026-06 | action chunk で条件付けたパッチ潜在の予測残差のうち、ロボット自身の運動で説明できない部分を蓄積して局所外乱を検出し、実行を停止・回復する。 | ⚠⚠ **サプライズ計算の部分は最も近い。** 違いは、本研究がそれを「目標（p*）」に変換して EFE で play プランを選ぶ点。PATCH は外乱を「避けるべきリスク」として扱い、本研究は「向かうべき目標」として扱う。この対比は論文中で強調できる。 |
| Zhang et al., "Foresight: Failure Detection ... with Action-Conditioned World Model Latents" | arXiv 2026-06 | V-JEPA 2-AC の潜在で長期タスクの失敗を検出する。 | WM 潜在を使った監視。 |
| Ward et al., "Foundational World Models Accurately Detect Bimanual Manipulator Failures" | ICRA 2026 | Cosmos トークナイザ潜在上の確率的世界モデルの不確かさと共形予測で異常を検出する。 | 「確率的 WM の NLL を異常スコアにする」点が共通。 |
| Lanillos, Pages, Cheng, "Robot self/other distinction: AIF meets NNs learning in a mirror" | ECAI 2020 | 予測誤差の蓄積で「自分が生成した感覚か」を判定する。 | 「自己運動の説明除去」の理論的な先行例。 |
| Chen et al., "Proprioceptive-visual correspondence enables self-other distinction in humanoid robots" | arXiv 2026 | 固有感覚と視覚の対応から自他弁別と自己モデルを学ぶ。 | 2026 年の自他弁別研究。 |
| Choi et al., "Contingency-Aware Exploration in RL" | ICLR 2019 | 行動から予測できる（制御可能な）画像領域を注意で発見する。 | 「自分が制御できる部分とそれ以外」を分ける古典。 |
| Pathak et al., "Curiosity-driven Exploration by Self-supervised Prediction" (ICM) | ICML 2017 | 逆モデルの特徴空間での予測誤差を内発報酬にする。 | サプライズを RL の報酬に使う代表例。本研究は RL を使わない。 |
| Sekar et al., "Planning to Explore via Self-Supervised World Models" | ICML 2020 | アンサンブルの不一致を情報利得として探索する。 | 同上（epistemic 項）。 |
| Sancaktar et al., "Curious Exploration via Structured World Models" (CEE-US) | NeurIPS 2022 | 構造化世界モデルの不確かさで物体との相互作用を探索し、ゼロショットで計画する。 | 同上。 |
| Garrido et al., "Intuitive physics understanding emerges from self-supervised pretraining on natural videos" | arXiv 2025 | V-JEPA の予測サプライズで物理法則の違反を検出する。 | 「サプライズによる違反/変化検出」の最近の代表例。 |
| Aakur & Sarkar, "A Perceptual Prediction Framework for Self Supervised Event Segmentation" | CVPR 2019 | 予測誤差のピークをイベント境界とする。 | サプライズ＝イベントという考え方の起源。 |
| Seitzer et al., "On the Pitfalls of Heteroscedastic Uncertainty Estimation" (β-NLL) | ICLR 2022 | β-NLL 損失を提案。 | 手法の部品として引用。 |
| Zhou et al., "DINO-WM" | ICML 2025 | 凍結した DINOv2 パッチ特徴の上に世界モデルを学び、目標画像へ計画する。 | 「凍結エンコーダ特徴の上の行動条件付き WM」の先行例。 |
| Assran et al., "V-JEPA 2" | arXiv 2025 | 自己教師の動画モデルと行動条件付き版（AC）による計画。 | 同上。 |
| Hafner et al., "DreamerV3" | arXiv 2023（Nature 2025） | 潜在世界モデルで RL を行う。 | 背景（任意）。 |

### 4. 生成方策のテスト時選択・ステアリング

| 論文 | 会議・年 | 概要 | 関係 |
|---|---|---|---|
| Nakamoto et al., "Steering Your Generalists" (V-GPS) | CoRL 2024 | offline RL で学んだ価値関数で VLA の行動サンプルを再ランク付けする。 | ⚠ 「サンプルして選ぶ」枠組みの代表。本研究は価値も報酬も使わない。 |
| Wu et al., "From Foresight to Forethought" (FOREWARN) | arXiv 2025（RSS 2025 とされるが未確認） | 潜在世界モデルで候補プランの未来を想像し、VLM で評価して選ぶ。 | ⚠ WM で選ぶ点は同じ。違いは、評価器が VLM＋言語であること。 |
| Wang et al., "Inference-Time Policy Steering through Human Interactions" (ITPS) | ICRA 2025 | 人の point/sketch/物理補正で拡散方策のサンプリングを偏らせる。point goal は L2 距離で評価する。 | ⚠⚠ risk 項（p* との距離）と形式がほぼ同じ。違いは、目標点を人が明示的に指すこと。本研究はサプライズから自動で推定する。必ず比較して述べる。 |
| Du & Song, "DynaGuide" | NeurIPS 2025 | 外部ダイナミクスモデルの勾配で拡散方策をガイドし、特定の物体を好むように誘導する。 | ⚠ 「外部 WM で事前学習済み方策を物体選好へ誘導する」点が近い。目標は目標観測で与える。 |
| Qi et al., "Inference-Time Enhancement of Generative Robot Policies via Predictive World Modeling" (GPC) | RA-L 2025 | 行動条件付き WM で拡散方策の提案をランク付けし、最適化する。 | 同上（報酬が必要）。 |
| Wang, Verghese, Schneider, "Latent Policy Steering" | arXiv 2025 | オプティカルフローで事前学習した WM で、候補行動を選ぶ。 | 同上。 |
| Kwok et al., "RoboMonkey" | CoRL 2025 | VLA のテスト時のサンプリングと VLM 検証器によるスケーリング。 | 同上。 |
| Attarian et al., "Update-Free On-Policy Steering via Verifiers" (UF-OPS) | arXiv 2026 | ロールアウトから学んだ成功検証器で方策を誘導する。 | 2026 年の動向。 |
| Zhang & Shah, "VERITAS: Visual Verification Enables Inference-time Steering" | arXiv 2026 | 勾配を使わない視覚検証器による生成器-検証器方式。 | 同上。 |
| Yuan, Wu, Bajcsy, "When to Act, Ask, or Learn" | RSS 2026 | 共形予測で校正した VLM 検証器で、実行・質問・学習を切り替える。 | 曖昧なときに質問するという発想。本研究は質問せずに観測から決める。 |
| Wan et al., "No Free Checker: A Survey of Verifiers for Robot Policies" | arXiv 2026 | ロボット方策の検証器を体系的にまとめたサーベイ。 | このパラグラフ全体をまとめて引用するのに便利。 |
| Chi et al., "Diffusion Policy" | RSS 2023 / IJRR | 多峰な行動生成。 | 背景。 |

### 5. 言語や画像以外による目標指定、意図推定、VLM の変化検出の弱さ

| 論文 | 会議・年 | 概要 | 関係 |
|---|---|---|---|
| **Liu et al., "Event-Driven Proactive Assistive Manipulation with Grounded Vision-Language Planning"** | arXiv 2026-03 | イベントモニタで人の操作の前後スナップショットを取り、VLM で状態変化から目標を推論して能動的に支援する。 | ⚠⚠ 「明示的な指示なしに、観測した変化から目標を立てる」という問題設定は最も近い。違いは、VLM とプリミティブを使うこと、play prior・WM・自己運動の分離を使わないこと。本研究の VLM ベースラインがこの方式の限界を示す。 |
| Bajcsy et al., "Learning Robot Objectives from Physical Human Interaction" | CoRL 2017 | 人の物理的な介入を目的関数パラメータの観測として扱う。 | 「物理的な働きかけで意図を伝える」先駆け。本研究は人がロボットではなく物体を押す。 |
| Losey et al., "Physical Interaction as Communication" | IJRR 2022 | 同上を発展させた論文。 | 同上。 |
| Lin et al., "Gesture-Informed Robot Assistance via Foundation Models" (GIRAF) | CoRL 2023 | 指差しなどの指示ジェスチャを基盤モデルで解釈する。 | 非言語の参照。本研究は「動かす」という参照。 |
| Sundaresan et al., "RT-Sketch" | CoRL 2024（arXiv 2403.02709） | 手描きスケッチで目標を指定する。 | 言語や画像以外の目標指定の例。 |
| Gu et al., "RT-Trajectory" | ICLR 2024（arXiv 2311.01977） | 軌跡スケッチで目標を指定する。 | 同上。 |
| Patel & Chernova, "Proactive Robot Assistance via Spatio-Temporal Object Modeling" | CoRL 2022 | 物体移動の時空間パターンから先回りして支援する。 | 「物体の移動から意図を読む」発想。 |
| Ghose et al., "I've Changed My Mind" | RA-L 2025 | 人の目標が途中で変わることを検出して適応する。 | 途中で変わる目標という点が共通。 |
| Ghose et al., "BALI: Open-Ended Goal Inference through Actions and Language" | HRI 2026 | 行動と言語から開かれた目標を推論する。 | 意図推定の文脈。 |
| Li et al., "WatchAct" | arXiv 2026-06 | 人の行動動画と LIBERO タスクを組み合わせたベンチマーク。 | ⚠ 「人が何をしたか」に基づく操作という動機が重なる（言語指示あり）。 |
| Kim et al., "VLM-SubtleBench" | ICLR 2026 | 画像ペアの微細な違いの比較推論で、VLM は人間に大きく劣る。 | VLM ベースラインが失敗する根拠。 |
| Zhou et al., "VLM4D" | ICCV 2025 | 時空間の運動推論で、VLM は人間に大きく劣る。 | 同上。 |
| Rahmanzadehgervi et al., "Vision language models are blind" | ACCV 2024（arXiv 2407.06581） | 単純な視覚判断でも VLM は失敗する。 | 同上。 |
| Bai et al., "Qwen2.5-VL Technical Report" | arXiv 2025 | VLM ベースラインとして使ったモデル。 | ベースライン。 |

### 6. VLA モデルと、時間・メモリ推論の弱さ

| 論文 | 会議・年 | 概要 | 関係 |
|---|---|---|---|
| Brohan et al., "RT-2" | CoRL 2023 | Web 規模の VLM を行動トークンで微調整する。 | VLA の代表。 |
| Kim et al., "OpenVLA" | CoRL 2024 | オープンな 7B VLA。 | 同上。 |
| Black et al., "π0" | RSS 2025 | flow matching による VLA。 | 同上。 |
| Zheng et al., "X-VLA" | arXiv 2025 | ソフトプロンプトによるクロスエンボディメント VLA。 | 本研究のベース。 |
| Shi et al., "MemoryVLA" | ICLR 2026 | 知覚・認知メモリバンクで非マルコフな操作に対応する。 | メモリベースラインの強化版として比較候補。 |
| Fang et al., "SAM2Act" | ICML 2025 | SAM2 型のメモリバンクで空間メモリを要するタスクを解く。 | 同上。 |
| Cherepanov et al., "MIKASA" | arXiv 2025 | メモリ依存の操作ベンチマーク。 | VLA がメモリを苦手とする根拠。 |
| Cherepanov et al., "μVLA" | arXiv 2026 | 再帰メモリトークンで部分観測下の VLA を改善する。 | 同上（2026）。 |

### 7. 相互作用や play から学ぶ物体・affordance prior

| 論文 | 会議・年 | 概要 | 関係 |
|---|---|---|---|
| Borja-Diaz et al., VAPO | ICRA 2022 | 上述。play でグリッパが閉じた位置を affordance 教師にする。 | ⚠ object prior の直接の先行例。 |
| Mees et al., HULC++ | ICRA 2023 | 上述。 | ⚠ 同上。 |
| Mo et al., "Where2Act" | ICCV 2021 | 相互作用から、ピクセルごとの actionability を学ぶ。 | 相互作用由来の affordance の代表。 |
| Bahl et al., "Affordances from Human Videos as a Versatile Representation for Robotics" (VRB) | CVPR 2023 | 人の動画から接触点と軌跡の affordance を学ぶ。 | 同上。 |
| Bishop, "Mixture Density Networks" | Tech. Rep. 1994 | MDN の原典。 | 手法の部品。 |

---

## (c) Related Work の構成案（6 ページの IROS、約 30 本）

**段落 1：Play からの学習と潜在プラン**（7 本）
Play-LMP、MCIL、CALVIN、HULC、TACO-RL、C-BeT、MimicPlay（＋LIBERO は実験節で引用）。
→ 「これらは目標画像・言語・報酬で z を選ぶ。本研究は観測されたサプライズから目標を立て、prior からのサンプルを選ぶ」。

**段落 2：生成方策のテスト時ステアリング**（7 本）
V-GPS、FOREWARN、GPC、DynaGuide、ITPS、RoboMonkey、No Free Checker（サーベイ）。
→ 「価値・VLM・人の point/目標観測といったスコアが必要。本研究のスコアは EFE で、目標点は外部イベントのサプライズから自動的に得る。ITPS の point steering は p* が既知の場合に相当し、本研究の oracle p* ベースラインと対応する」。

**段落 3：能動的推論と habit/goal**（7 本）
Friston 2017、Millidge 2021、Lanillos survey 2021、GLean (Matsumoto & Tani 2020)、Han+ 2024、Fujii & Murata RA-L 2025、Yokozawa+ 2025。
→ 「habit prior と goal posterior の組み合わせは理論的に確立している。しかし実ロボットの AIF では preference（目標）を外部から与えるのが普通である。本研究は preference を世界モデルのサプライズで作る」。

**段落 4：予測誤差・サプライズによる知覚**（7 本）
ICM、Plan2Explore（探索報酬としての用法）、Choi 2019（contingency）、Lanillos ECAI 2020（自他弁別）、Garrido 2025（違反検出）、PATCH 2026、Ward ICRA 2026（失敗検出）。
→ 「サプライズは報酬・監視・自他弁別に使われてきた。PATCH は本研究と同じく自己運動で説明できない局所残差を計算するが、回避すべきリスクとして扱う。本研究は向かうべき目標として扱う」。

**段落 5：非言語の目標指定と VLM/VLA の時間的推論の限界**（7 本）
Bajcsy 2017、GIRAF、RT-Sketch、Event-Driven Proactive Assistive Manipulation 2026、VLM-SubtleBench、MemoryVLA、SAM2Act（または MIKASA）。
→ 「"what moved" は言語で指定しにくく、VLM は変化の検出が苦手で、メモリ付き VLA は pre-event 情報を目標に変換できない。本研究の言語・VLM・メモリのベースラインがこれを裏付ける」。

**手法節で引用**：X-VLA、β-NLL、MDN、VAPO/HULC++（object prior）、DINO-WM（凍結特徴上の WM）、Qwen2.5-VL。

---

## (d) 査読者が求めそうな追加ベースライン・実験

1. **ITPS 型の point steering（oracle p* を使う版）を明示的に置く**：本研究の oracle p* と同等である。「サプライズによる p* 推定」と「EFE 選択」の寄与を分けて示す。
2. **PATCH/異常スコア型のサプライズ**：行動で条件付けない WM、または自己運動の説明除去をしない版（「全変化の argmax」）。これと比較して、行動条件付けの寄与を ablation で示す。pixel difference のベースラインがこれに近いので、カメラ視点やロボット腕の動きで pixel diff が壊れる場面を強調する。
3. **より強い VLM ベースライン**：Qwen2.5-VL-7B だけでは「VLM が弱すぎる」と言われる。GPT 系や Gemini 系の閉じた最先端モデル、マーカーや番号を付けた visual prompting（SoM 風）、多フレーム入力、CoT を試す。さらに「Event-Driven Proactive」方式（前後スナップショット＋VLM）を再現する。
4. **メモリ付き VLA**：MemoryVLA または SAM2Act+ 風の強いメモリ方策と比較する。少なくとも、履歴フレームを複数積む版を加える。
5. **habit 項 λ の掃引**：λ=0（risk のみ）と λ→∞（habit のみ）の間で性能と分布外行動率がどう変わるかを示し、EFE 解釈を実証する。GLean や Han+ の主張とも対応させる。
6. **再選択の頻度、候補数 K のスケーリング**：RoboMonkey や V-GPS の文脈から、サンプル数に対する性能曲線を求められる可能性が高い。
7. **DynaGuide/GPC 型の比較**：同じ WM で「目標観測へのガイダンス」をする版を作り、目標が観測では指定できない（どちらが動いたかは見た目では分からない）ことを示す。LIBERO-Spatial の同一ボウル設定はこの点で強い材料になる。
8. **外乱の種類の多様化**：distractor の動き、人の手が映り込む場合、2 物体が同時に動く場合、押し幅を 8cm より小さくした場合の感度。
9. **実ロボットでの検証**：IROS では、少数でも実機実験があると強い（実機がない場合は Limitations に明記する）。
10. **epistemic 項**：EFE に ambiguity/情報利得の項を入れない理由を説明するか、ablation を行う（Millidge 2021 や Fujii & Murata を引用する）。

---

## 補足：確認状況
- arXiv ID、著者、タイトル、日付は arXiv API で確認した（`survey_refs.bib` の全 arXiv 項目）。
- 会議名は arXiv の comment 欄や学会・出版社のページで確認した。FOREWARN の RSS 2025、RT-Sketch の CoRL 2024、RT-Trajectory の ICLR 2024、"VLMs are blind" の ACCV 2024、Losey の IJRR 2022、Taniguchi の Advanced Robotics 2023 は記憶に基づく部分が残るため、bib に `UNVERIFIED` を付けたか、arXiv 版として記載した。
