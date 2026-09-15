# ECIR 2027 Submission 75 — 再構成案と期待スコア（Step 1: 設計）

作成: 2026-09-15（JST）。対象: round-12 build（mirror main.pdf 549772cd…）。
前提: 探索結果は `C:\dev\odds-shift-slippage-dev\_diag_mlp_2026-09-15\AXIS_SEARCH_2026-09-15.md` の「使ってよい言い方」だけを使う。T1〜T6・C1 の結果で変わる数値は abstract に入れない（未確定値は `TBD:` と記す）。
スコアは査読レンズの主観的見立て（1〜5）であり、採択を保証しない。

---

## 0. 教授コメントへの対応方針

| コメント | 現状（round 12） | 全案共通の対応 |
|---|---|---|
| 論文で何を言いたいか、アブストを強化 | abstract は数値の列挙が中心。主張文が1つに定まらない | 冒頭2文で「問題」と「主張」を言い切る。数値は2個以内に絞る |
| 何が貢献か | Contributions 3項目が「分解」「上限」「修復手順」の寄せ集め | 貢献を「問題 → 解決 → 証明（命題 or 実験）」の対応表で示す |
| どの問題をどう解決したか | 問題設定が Intro 中盤に埋もれる | Intro 第2段落に Problem statement を独立させる |
| どう証明したか | 命題と実験の役割分担が不明瞭。Prop. 2 は自明、Lemma 1 は主因でない | 「命題で示すこと」と「実験で示すこと」を分け、各貢献に証拠の種類を明記 |
| Discussion はあるが Conclusion がない | Conclusion は Discussion 内の1段落 | 独立した §7 Conclusion を置く（4〜5文） |

---

## 1. 現状の評価（round 12）

| 観点 | 現状 | 根拠 |
|---|---|---|
| Abstract | 2 | 主張より数値が先に出る。問題と解決の対応が読めない |
| 貢献の明確さ | 2 | 3項目の関係と優先順位が不明 |
| 新規性 | 2 | Elkan、prior 補正、per-label calibration は既知。差分の言語化が弱い |
| 引用されうる度合い | 2 | 引用される概念（名前付きの現象・手順）が定着していない |
| 実験 | 4 | 数値誤記ゼロ、双子比較、seeds、deployment protocol |
| 命題 | 2 | Prop. 2 は2行、Lemma 1 は主因でない、ceiling は上限でない |
| 証明 | 2 | 証明が主張を支える形になっていない |
| 学術的価値 | 3 | 実務上の落とし穴の測定として価値はある |
| トレンド適合 | 3 | 不均衡・calibration・評価の信頼性は ECIR の関心と合う |
| **査読レンズ（R1 実験 / R2 IR新規性 / R3 理論）** | **3 / 2 / 3** | 監査結果 |

---

## 2. 案の一覧

| 案 | 一言でいう主張 | 中心の証拠 | 新しい実験 |
|---|---|---|---|
| **A. 実現シフト案** | 重みが約束したシフトと学習器が実現したシフトの差が top-K を壊す。差は同じ cap の双子で測る | T4、双子比較、MULAN 5 学習器 | T4（実行中）、C1（事前登録） |
| **B. 修復可能性案** | per-label の事後補正で直せる部分と直せない部分を命題で分け、実験で量る | 分離可能写像の命題群、ladder、margin 対照 | 追加なし（C1 は任意） |
| **C. 最小改稿案** | 主張は現行のまま。文言・abstract・貢献・Conclusion を直す | 現行の全実験 | なし |

推奨: **A と B の統合（A+B）**。A を主張の軸、B を「どう証明したか」の骨格にする。

---

## 3. 期待スコア比較（1〜5、見立て）

| 観点 | 現状 | C 最小 | A 実現シフト | B 修復可能性 | **A+B 統合** |
|---|---|---|---|---|---|
| Abstract | 2 | 3 | 4 | 4 | **4** |
| 貢献の明確さ | 2 | 3 | 4 | 4 | **4** |
| 新規性 | 2 | 2 | 3 | 3 | **3** |
| 引用されうる度合い | 2 | 2 | 3 | 3 | **3〜4** |
| 実験 | 4 | 4 | 4〜5 | 4 | **4〜5** |
| 命題 | 2 | 2 | 2〜3 | 4 | **3〜4** |
| 証明 | 2 | 2〜3 | 3 | 4 | **3〜4** |
| 学術的価値 | 3 | 3 | 3〜4 | 3〜4 | **4** |
| トレンド適合 | 3 | 3 | 3〜4 | 3 | **3〜4** |
| R1 / R2 / R3 | 3 / 2 / 3 | 3.5 / 2 / 3 | 3.5 / 2.5〜3 / 3 | 3 / 2.5 / 3.5 | **3.5 / 2.5〜3 / 3.5** |
| 平均 | 2.7 | 2.8 | 3.0〜3.2 | 3.0 | **3.2〜3.3** |

注意:
- R2（IR 新規性・testbed）は、どの案でも 3 を超えにくい。C1 が事前登録どおりに決着すれば A 系で 3 に届く見込み。
- A は T4 の判定が不利なら「実現シフト」の軸が弱まる。B は新しい実験に依存しないので下振れが小さい。A+B は B が下支えになる。

---

## 4. 案 A+B（推奨）の設計

### 4.1 リサーチクエスチョンと主張

- **RQ**: per-label class weight を使った one-vs-rest top-K ranker で、解析的な補正はなぜ順位を戻せず、どの補正なら何を戻せるのか。
- **主張（1文）**: 有限の学習器は重みが約束した log-odds シフトを実現せず（odds-shift slippage）、そのうち label 内の並びを保つ部分だけが per-label の事後補正で戻り、並びの破壊と飽和による同点は原理的に戻らない。

### 4.2 問題 → 解決 → 証明の対応表（本文 §1 末尾に表として置く）

| 問題 | 解決 | 証明の種類 |
|---|---|---|
| P1. 重みは ln w_j のシフトを約束するが、実際の損失を説明しない | slippage を「約束したシフトと実現したシフトの差」と定義し、同じ cap の双子で測る | 実験（matched pairs、T4） |
| P2. 解析的補正（Elkan、He 2014）がいつ正しいか分からない | 補正が順位を戻す条件を示す | 命題（Cor. 2 を定理として整理）＋実験（5 学習器で、飽和なしなら戻り、飽和ありなら戻らない） |
| P3. 事後補正で何が直り何が直らないか分からない | 分離可能な写像の限界を示す: label 内 AUC は不変、同点は解けない、dead label は prior fallback が必要 | 命題（Remark 1、AUC 不変性、Remark 2）＋実験（ladder、margin 対照、dead-label 対照） |
| P4. 実務は重みを使うべきか | 同じ正則化・同じ修復の双子と比べる | 実験（9/11 で双子が上、2 件同等）＋C1（事前登録） |

### 4.3 命題の再構成（証明は Supplement、主張は本文）

| 番号 | 内容 | 現行との関係 | 役割 |
|---|---|---|---|
| Prop. 1 | Elkan の odds shift と、順位が入れ替わる条件 | 現行 Prop. 1 | 約束されたシフトの定義 |
| **Thm. 1（新設、既存結果の統合）** | 解析的補正が unweighted の順位を回復する必要十分に近い条件: 残差 F^w − F^0 − ln w_j が行内で label に依らないこと。cap 下では ln w_j ≤ 2Tηc が必要 | 現行 Cor. 2 ＋ Prop. 2 | P2 の証明 |
| **Prop. 2（新設、既存 Remark の格上げ）** | 分離可能な写像の限界: (i) 共通の写像は行内の順位を変えない、(ii) per-label の単調写像は label 内 AUC を変えない、(iii) 保存値が同一の cell は label ごとに一律にしか並べられない | 現行 Remark 1 ＋ AUC 不変の記述 ＋ 飽和の記述 | P3 の「直らない部分」の証明 |
| Prop. 3 | dead-label takeover: identity fallback では min(m, K) 枠を占有し、prior fallback で消える | 現行 Remark 2 | P3 の実務上の境界 |
| 観察（命題にしない） | 飽和は leaf 最適値ではなく大きな Newton step で生じる。margin は 4.7e8 nat に達する | 現行 Lemma 1 を格下げ | 機構の説明 |

削除・格下げ: 「oracle ceiling が上限」の記述、「slippage has two parts」、Lemma 1 を原因とする引用3か所、Prop. 2 の cap sweep を検証と呼ぶ表現（実装チェックへ）。

### 4.4 Abstract 草案（英語、約 210 語、未確定値なし）

> Top-K recommenders built as one-vs-rest rankers usually counter label imbalance with a per-label positive-class weight. Elkan's identity promises that such a weight shifts each label's log-odds by ln w_j, so the standard analytic correction — the same one used after negative downsampling in CTR prediction — should restore the unweighted ranking. We show that it does not, and explain why. A finite learner realizes a different shift than the one the weight promises; we call the gap odds-shift slippage and measure it on matched pairs of models that differ only in the weights, referenced to an unweighted twin trained with the same step cap. We prove that the analytic correction restores the ranking only when the realized residual is constant across labels within a row, which a capped booster cannot satisfy for large weights, and that no per-label post-hoc map can repair order destroyed within a label or cells tied by saturation. On Santander the weight takes MAP@7 from 0.808 to 0.117; the analytic correction returns 5% of the loss, while per-label isotonic regression with an explicit prior fallback for labels without calibration positives returns 97%, and the identity fallback turns the same repair into a loss. Across 11 MULAN benchmarks and five learners, the correction works where scores do not saturate and fails where they do. Against same-cap unweighted twins, the weight did not improve the calibrated ranking.

（日本語要旨: 問題 → 主張 → 定義 → 証明した2点 → 主要数値2つ → 一般化 → 実務上の結論。Instacart の 32% と T 系の数値は入れていない。）

### 4.5 Contributions 草案（英語）

1. **Problem and definition.** We identify why the analytic correction for class weights fails in top-K ranking and define odds-shift slippage as the gap between the promised shift ln w_j and the realized shift, measured against a same-cap unweighted twin.
2. **When correction works (Theorem 1).** We give the condition under which the analytic correction restores the unweighted ranking and show it is violated by capped boosters with large weights and by saturated uncapped ones; experiments on two libraries and five MULAN learners match the condition.
3. **What post-hoc repair can and cannot fix (Propositions 2–3).** Per-label monotone maps recover the order-preserving part of slippage, cannot recover within-label order loss or saturation ties, and require a prior fallback for labels without calibration positives; the ladder quantifies each part.
4. **Practical control.** Against unweighted twins with the same cap and the same repair, the label-specific weight did not help; a pre-registered downsampling contrast (TBD: C1 結果) tests whether the failure is specific to weighting.

### 4.6 節構成（12 ページ内）

| 節 | 内容 | 目安 |
|---|---|---|
| §1 Introduction | 背景 → 問題（P1〜P4）→ 本研究の主張 → 問題・解決・証明の対応表 → 貢献 | 1.5 p |
| §2 Setup and Theory | 記法、Prop. 1、Thm. 1、Prop. 2、Prop. 3（証明スケッチ、完全証明は Supp.） | 2 p |
| §3 Slippage on matched pairs | Santander/Instacart、双子基準の実現シフト（T4）、飽和の観察 | 2.5 p |
| §4 What repair recovers | ladder、margin 対照、dead-label、同じ修復での双子比較 | 2 p |
| §5 Generality | MULAN 5 学習器、C1（TBD）、選択規則 | 1.5 p |
| §6 Related Work | Elkan/Saerens/He 2014/logQ/Caplin/Byrd&Lipton/per-label calibration との差分を明示 | 1 p |
| §7 Discussion | Recipe、Limitations（testbed、row bootstrap、Instacart baseline） | 1 p |
| **§8 Conclusion（新設）** | 下記 | 0.3 p |

### 4.7 Conclusion 草案（英語、独立節）

> Class weights promise an odds shift that finite learners do not deliver. We defined this gap as odds-shift slippage, proved that the analytic correction restores a top-K ranking only when the realized residual is label-independent within a row and that per-label post-hoc maps cannot repair within-label order loss or saturation ties, and measured each part on matched pairs across two recommendation benchmarks, two boosting libraries and five MULAN learners. The practical answer is to estimate marginals without label-specific weights; where weights are kept, apply per-label calibration with an explicit prior fallback before the top-K decision and do not rely on the analytic correction. Open questions are whether the same slippage appears under per-label sampling (TBD: C1) and in neural retrieval models trained with importance weights.

---

## 5. 案 A・B・C の要点（比較用）

### 案 A（実現シフト案）
- 主張: slippage は学習器の性質であり、双子基準で測ると補正の成否を説明できる。
- 強み: 実験の厚みがそのまま主張になる。C1 と組むと R2 に効く。
- 弱み: T4 が不利なら軸が揺らぐ。命題の弱さは残る。

### 案 B（修復可能性案）
- 主張: 事後補正で直る部分と直らない部分を、命題で分けて実験で量る。
- 強み: 教授の「どう証明したか」に最も直接に答える。新しい実験が不要で下振れが小さい。
- 弱み: 命題の中身（AUC 不変、共通写像）は初等的で、R3 が「自明」と言う余地がある。IR 新規性は伸びにくい。

### 案 C（最小改稿案）
- 主張は現行のまま。abstract、貢献の書き方、Conclusion 独立、文言修正（A1〜A10）だけ。
- 強み: 最も安全で工数が小さい。
- 弱み: スコアの伸びは小さい（平均 2.8 程度）。

---

## 6. 残るリスク（全案共通）

- R2: Instacart の学習器が repeat-purchase baseline 0.303 を下回る。「診断研究であり最良モデルの競争ではない」と Intro と Limitations で先に明言する。
- T4・C1 の結果が不利な場合: 事前登録済みであることを明記し、該当主張を限定して残す。
- Thm. 1 の「必要十分に近い」は、厳密な必要条件にならない。本文では十分条件と、cap 下の必要条件（ln w_j ≤ 2Tηc）に分けて書く。
- 12 ページ制限: 表（問題・解決・証明）と新しい命題の分、Supplement 参照文と Fig. 2A の説明を削る。

---

## 7. 承認いただきたい点（Step 1 → Step 2 へ進む条件）

1. 採用案: A+B 統合 / A / B / C
2. Abstract 草案の方向（問題 → 主張 → 証明 → 数値 → 実務上の結論）でよいか
3. Thm. 1 と Prop. 2 の新設（既存結果の統合・格上げ）でよいか
4. §8 Conclusion の独立でよいか

承認後、Step 2 として各節の段落要旨（1行ずつ）のアウトラインを作成する。本文には触れない。

---

## 8. 追加探索（先行研究の隙間、2026-09-15、6 エージェント）

### 8.1 候補と判定
| ID | 内容 | 新規性 | 理論上の健全性 | 実現性（09-26 freeze） | 判定 |
|---|---|---|---|---|---|
| G1a | 行依存（非分離）calibrator（stacker）で、重みの損傷が「符号化の歪み（直せる）」か「情報の喪失（直せない）」かを判定 | 一部既知（Li 2019 ECML-PKDD、Kull 2019、Rahimi 2020）。損傷の判定に使う点は新規 | 片側検定になりやすい。双子にも同じ stacker を適用必須。失敗を「情報喪失」と断定しない | 6〜8 h + 計算 1.5 h（AW） | **採用（二方向で事前登録）** |
| G1b | BCTS（Alexandari 2020）の intercept 段を ladder に追加 | ほぼ既存の組み替え | 健全、結果は offset と Platt の間に収まる | 3 h + 50 min | Supplement の1行 |
| G2a | 同じ約束シフトを重み・downsampling・init_score オフセット・focal で与える | 一部既知（Kini 2021 VS-loss、Menon 2021） | **オフセット腕は双子＋定数の恒等式**。focal は約束シフトなし | 12〜16 h | **不採用**（downsampling は C1 で既に扱う） |
| G2b | 正則化グリッド（λ2、min_sum_hessian）＋ XGBoost 既定設定の腕 | 機構は既知 | 「消える」予測は誤りの可能性（λ は実現シフトも縮める）。**既定設定腕は査読防御として必須**（現行 XGB は reg_lambda=0, min_child_weight=1e-3） | 4 h + 3 h | **既定設定腕のみ必須** |
| G3a | 重みは tail 効用（PSP@K、coverage）を買うか。unweighted＋推論時 reranking（p·w^α、p/propensity）との P@K–PSP@K frontier 比較 | 理論は既知（Jain 2016、Wydmuch 2021、Schultheis 2022/2023/2024）。GBDT OvR で学習時の重みと推論時の reranking を比べ、slippage で差を説明する点は新規 | 健全。unweighted が較正済みなら reranking 優位は理論から予想される | 6〜8 h + 1.5 h（AW） | **採用（IR 関連性の柱）** |
| G3b | Instacart explore-only 再採点 / EURLex-4K | testbed として新規、概念の新規性は低い | dead label が支配しやすい | explore-only 3 h / EURLex 10〜14 h + 数時間×腕 | explore-only は G3a の予備。EURLex は不採用 |

### 8.2 狙う隙間（主張文案）
Prior work either (i) corrects a trained score assuming the promised shift was realized (Elkan; He et al. 2014; logit adjustment), (ii) derives inference-time optimal top-K rules assuming calibrated marginals (Jain 2016; Wydmuch 2021; Schultheis 2022–2024), or (iii) calibrates per label. None measures whether a training-time weight realizes its shift in a finite learner, whether the resulting damage is recoverable by separable or only by non-separable post-hoc maps, or whether training-time weighting buys any tail utility that inference-time reranking of an unweighted model does not.

### 8.3 追加実験（事前登録、二方向）
- **G1a**: 腕 = S raw / S+per-label iso / S+stacker / N raw / N+stacker（stacker は calibration split で学習、入力 = 行内の全 label logit ＋ 飽和フラグ）。判定: S+stacker − S+iso の区間が 0 を含まない → 「非分離写像で直る損傷がある」。N+stacker ≥ S+stacker → 「重みは情報を失わせた」。どちらの結果も報告。
- **G3a**: 腕 = S raw / S+iso / N raw / N+reranking（α∈[0,1]、Jain propensity A=0.55, B=1.5）/ popularity。指標 = MAP@7、P@7、PSP@7、coverage@7、tail recall。判定: 重み付きの点が N+reranking の frontier の内側（区間外で劣後）→ 「重みは tail 効用を買わない」。外側 → 「重みは特徴利用を変える」と報告し、abstract を条件付きにする。
- **XGBoost 既定設定腕**: reg_lambda=1, min_child_weight=1 の Santander pair。実現シフト、飽和、inversion の戻り率を報告（予測は登録しない）。
- C1（per-label downsampling）は既存の事前登録案のまま。

### 8.4 期待スコア（見立て）
| 構成 | R1 / R2 / R3 | 平均 |
|---|---|---|
| A+B のみ | 3.5 / 2.5〜3 / 3.5 | 3.2〜3.3 |
| A+B + G3a + G1a + XGB 既定腕（結果が予測どおり） | 4 / 3 / 3.5 | 3.4〜3.5 |
| 同上（結果が予測に反する、事前登録で限定して報告） | 3.5 / 2.5〜3 / 3.5 | 3.2〜3.3 |

### 8.5 日程（要点）
09-16 事前登録確定（G1a、G3a、C1、XGB 既定腕）→ 09-17〜19 実装と実行（AW）→ 09-20 G3a の結果で abstract の条件付けを判断 → 09-21 abstract 差し替え（G1a・G3a の数値は入れない）→ 09-26 数値 freeze → 10-02 最終 build。遅れたら削る順: Instacart 版 G3a → Instacart 版 G1b → T3 → G3a 全体。C1 と A+B の改稿は削らない。
