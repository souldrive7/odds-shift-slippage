## 判定（EasyChair 上の提出パッケージ）: weak reject 寄りの borderline（採択見込みは低め）

6 レンズの平均は 2.33 です。3 点は擁護役（AC）とパッケージ整合性（PKG）の 2 つだけでした。PKG の問題は 10-03 に差し替えれば大半が消えます。科学面の 4 レンズはすべて 2 点で、同じ一本の筋を突いています。「realized shift」「ceiling」「two regimes」「pays only where」という名前と、その定義・参照モデルが食い違っている点です。今の EasyChair 版は、09-15 版で直した理論の誤記（Prop. 2 の "unrealizable"、Remark 1、証明への参照先、"Three controls"）をまだ含んでいます。そのため 09-15 版より一段悪い状態です。

| レンズ | 点数 | 最も強い理由（要旨） |
|---|---|---|
| R1-experiments | 2 | Fig. 2B の参照モデルが明示されていない。cap が saturation を消すのは構成上の帰結。23%/32% は単一 run |
| R2-IR-recsys | 2 | Instacart の学習器がすべて repeat-purchase の baseline に負ける。CTR 再較正・logQ・IPS の文献がない |
| R3-theory | 2 | b_j は F^w−F^0 ではない。Lemma 1 では saturation を説明できない。ceiling が上限になっていない |
| CE-matrix | 2 | "Two regimes produce it" に反例がある（Instacart c=5）。根拠が supplement に偏っている |
| AC-defensibility | 3 | 少数割合という headline は booster に固有。MLP は 98%/113% |
| PKG-consistency | 3 | ミラーの main.pdf と EasyChair PDF が別版。"Section 6" の参照先が壊れている |

### 最も強い reject 理由（1つだけ）と最小の変更

**理由**: Contribution 2 と Fig. 2 の「機構」は、名前どおりの量を測っていません。
- **x 軸**: "realized / intended shift (median bj/ln wj)"（p.8）の b_j は、weighted モデルだけから出す prevalence-matching offset です。Santander の同じ 5 label で直接推定（logit S − logit N）すると、中央値は 0.98 ではなく 0.77 です。label 2 では b_j=4.85 に対し、実際のずれは 0.06 nat しかありません。
- **y 軸**: capped arm の評価基準が、同じ cap の unweighted 双子ではなく uncapped の LGBM-0 になっています。同じ cap 同士で比べると、Santander c=5 は "near 100%" ではなく 84%（XGBoost は 83%）です。Instacart c=5 は −18%、つまり inversion で悪化しますが、図から外されています。
- **説明の筋**: 同じ Instacart c=5 では、cap が効く label は 0 で、saturation も 0% です。それでも b_j の中央値は 3.17、ln w の中央値は 7.0 です。p.2 の "Two regimes produce it" では説明できません。

理論（R3-1、R3-6）、実験（R1-1、R1-9）、主張の整合（CE-F1）の 3 方向から同じ図が崩れます。

**最小の変更**
1. b_j を "prevalence-matching offset" に改名し、"realized" を Fig. 2 の軸・caption・C2 から外す。→ 文言のみ
2. Fig. 2B の caption に参照モデル（"its uncapped unweighted model"）を明記し、"near 100%" を削る。→ 文言のみ
3. p.2 の "Two regimes produce it" を「cap も saturation もない有限 round の未実現」を含む書き方にする。Instacart c=5 の予算に余裕がある点を既存マクロで 1 句書く（ISmdsFivebPriorMedian 3.17、IcapLnwMedian 7.0）。→ 文言のみ
4. 同じ cap の双子基準の割合（84/83/−18%）と、直接推定の中央値（0.77）を印字する。→ 新しい数値が必要（既存 JSON から導く派生マクロ。学習は不要。09-26 まで）

### 提出パッケージ固有の問題（EasyChair PDF とミラーの食い違い）

| # | 食い違い | EasyChair 側 | ミラー側 | 影響 | 解消手段 | 新しい数値 |
|---|---|---|---|---|---|---|
| K1 | ミラーの main.pdf が別版なのに、README が "The submitted PDFs are publications/ecir/main.pdf" と書いている（AC-F7、PKG-F1） | abstract "0.784 if labels"、"removes for that learner"、p.2 "Two regimes produce it"、p.4 "describes the fixed point a boosted ensemble approaches"、p.12 "Three controls argue against under-fitting" | "0.784 (0.780 with the calibrator fitted on the validation period)"、"a measured residual rather than a cause. Two mechanisms we can bound feed it"、"for boosting it is a heuristic"、"Two controls" | 査読者が別の本文を読む。あるいは「著者は投稿版の誤りを知っている」と読まれる | 10-03 に最新 PDF を EasyChair に差し替え、abstract 欄も同期する。両方の SHA-256 を記録する | 不要 |
| K2 | 証明の参照先 "the derivations are in the online supplement (Section 6)"（p.3）が、本文 6 章の Discussion か supplement S6 の MULAN 表に着地する。証明は S9（R3-10、CE-F8、AC-F3、PKG-F2） | `\cref{sec:discussion}` | "(Supp. S9)" で修正済み | abstract は "We prove" と言うのに、証明が見つからない | 差し替えで消える | 不要 |
| K3 | supplement S5 の "the text of Section 4 of the main text quotes the D = 3, e = 1 rows" と、README の "What the paper shows" にある synthetic study が、本文に存在しない。"synthetic" は 0 件（CE-F8、AC-F3、PKG-F4） | 言及なし | 言及なし（supplement と README だけにある） | 孤立した主張で、別原稿の残骸に見える | S5 の文を「supplement のみ」に直し、README の見出しから外す | 不要 |
| K4 | supplement S7 が all-product MLP について "meets the two conditions of Corollary 2" と書くが、本文 p.2–3 は "an association rather than a proven condition"（R3-10、PKG-F9） | Cor. 2 の条件は残差の 1 つだけ | supplement.tex:313 に残っている | 証明済みか経験則かで、本文と supplement が矛盾して見える | "both conditions of Figure 2B" に直す | 不要 |
| K5 | Remark 2 "every one-vs-rest calibrator returns a constant or raises" に対し、引用先の Table S7 には "MAPIE TopLabelCalibrator identity"、"venn-abers one-vs-rest absent class dropped" がある（PKG-F3、AC-F8） | p.5 | 同文 | 引用した表と本文が食い違う | 「MAPIE は top-label で identity、venn-abers は class を落とす」を 1 句で足す | 不要 |
| K6 | Santander の capped 双子（0.829 vs 0.829）が別マシンでの再学習であることが本文にない（PKG-F5） | caveat なし | "(on a second machine)" あり（0.111 vs 0.117 は supplement のみ） | "matched pairs that differ only in the weights" の枠組みが揺らぐ | 差し替えで一部消える | 不要 |
| K7 | Limitations の √r / 10r の数値（0.688、0.036、0.806、0.772、34.8%）に対応する表と参照が、supplement のどこにもない（PKG-F6） | p.12 | 同じ | 本文の数値で唯一、表に辿れない | Table S4 か S25 に行を足し、本文に参照を付ける | 不要（既存マクロ SsqrtRaw 等） |
| K8 | Table 1 caption "(Supp. Table S3) ... the two boosted pairs" の Table S3 は Santander のみ。Instacart の 0.007 は S7 の本文にしかない（PKG-F8） | p.5 | 同じ | 参照が片方の対にしか届かない | "Supp. Table S3 and S7" | 不要 |
| K9 | README と supplement の abstract で「手入力の数値」の例外リストが食い違う（PKG-F10） | – | README "body rows of Table S7"、supplement "code-base count in the Table S7 caption" | macro のみという規律の宣言が自己矛盾に見える | 両方に同じリストを書く | 不要 |

### 致命傷・重大な指摘（優先度順の表）

| # | 指摘 | 該当箇所 | なぜ落ちるか | 最小の修正 | 新しい数値が必要か | 09-15 版での状態 | 出典レンズ |
|---|---|---|---|---|---|---|---|
| 1 | b_j が「realized shift」と呼ばれているが、F^w−F^0 ではない。同じ 5 label で 0.98 と 0.77 に分かれ、supplement の「読む label 集合が違う」という説明は誤り。Fig. 2B の x 軸は saturation のない label だけで計算しており、caption にその記載がない | p.7 "The prevalence-matching shift bj equals ln wj on the labels whose cells never saturate (median bj / ln wj = 0.98 over 5 of 24 labels)"。p.8 Fig. 2B 軸。Supp. S7 "they read different label sets"。Fig. S1 "holds exactly" | Contribution 2 と Fig. 2B の "realized" が測っていない量に立っている。Instacart の直接推定は 0.51（R3 の 0.22 は再現しなかった） | b_j を改名し、S7 の説明と Fig. S1 caption を直す。Fig. 2B caption に label の選別を明記する。直接推定を併記する | 改名だけなら不要。直接推定の印字は要（派生マクロ） | 残存 | R3-1, R1-9 |
| 2 | Fig. 2B の capped arm の基準が uncapped の LGBM-0。同じ cap の双子基準では Santander c=5 が 84%、XGBoost が 83%、Instacart c=5 が −18%（除外されている） | p.8 caption "near 100% sits Santander LightGBM at c=5 ... Omitted: two Instacart caps with no loss to return"。make_fig_regime.py@fa3e901 l.86 | 「pays only where」を支える正例の値が変わる。不利な arm は基準の選び方で消えている | 基準を明記し、"near 100%" を削る。双子基準の値を併記するか、Instacart c=5 を図に入れる | 明記だけなら不要。双子基準の値は要 | 残存（09-15 版は基準名を足しただけ） | R1-1 |
| 3 | "Two regimes produce it" に反例がある。Instacart c=5 は cap が効く label が 0、saturation も 0% なのに、b_j 3.17 対 ln w 7.0 で、inversion により 0.215 から 0.202 に悪化する。c=2 も同様。Fig. 2A は構成上成り立つ上限を「確認」しているだけ | p.2 Intro、C2、p.7 "Proposition 2 holds at every cap on both datasets (Figure 2A)"、p.8 "Every realized shift stays inside the step budget"。Supp. "a loss the budget bounds but does not explain" | 論文が名指しする機構では、論文自身の slippage が説明できない。Fig. 2A は証拠にならない | 「有限 round での未実現」を第 3 の源として書く。Fig. 2A は実装チェックと呼ぶ。c=2、c=5 での予算の余裕を既存マクロで書く | 不要 | 一部修正（"Two mechanisms we can bound feed it" になったが、第 3 の源と余裕は未記載） | CE-F1, R3-6, AC-F4 |
| 4 | Prop. 2 の結論 "If T ηc < ln wj the intended shift is unrealizable" が、証明中の \|F^w−F^0\| ≤ 2Tηc と Cor. 2 の "ln wj ≤ 2T ηc" に矛盾する。abstract "realizes a log-odds shift of at most Tηc" は b_j についての上限でしかない | p.4 Prop. 2、Cor. 2。abstract p.1。C2 p.2 | 理論の headline が別の量を上限で押さえている | Prop. 2 を「b_j ≤ Tηc、F^w−F^0 ≤ 2Tηc」と書き分ける。abstract と C2 を "no prevalence-matching shift reaches" に直す | 不要 | 一部修正（Prop. 2 は修正済み。abstract.txt と main.tex の abstract は "realizes a log-odds shift of at most Tηc" のまま） | R3-5 |
| 5 | Lemma 1 を saturation の原因として引いているが、min_child_samples=20 の既定値では leaf 最適値は 12.98 nat 以下で、float32 の閾値 17.33 に届かない。実際の margin は 4.7e8 nat。[4] は boosting の固定点を支持しない | p.4 "describes the fixed point a boosted ensemble approaches when it fits the weighted objective well [4]"。p.2 "(Lemma 1)"。p.12 | 説明の機構が数値と合わない。本当の機構は、上限のない Newton step と考えられる | 固定点の文と [4] の引用を削る。Newton leaf 値の 1 文に置き換える。Intro と Limitations の "(Lemma 1)" を外す | 不要 | 一部修正（"for boosting it is a heuristic" に弱めたが、Intro の原因としての引用は残る） | R3-2 |
| 6 | "oracle ceiling" が上限になっていない。Table 1 の MLP w=r で 0.549 > 0.548。squared loss の isotonic を全 test 行に当てはめた値で、評価行も違う。"residue above that ceiling" という分割は測られた分割ではない | p.12 "The oracle ceiling bounds per-label isotonic maps"。p.2 C1 "a residue above that ceiling"。p.5 Table 1 | 自分の表に反証がある | "in-sample per-label isotonic reference" に改名し、"bounds" を削る。3% は「その参照との差」と書く | 不要 | 残存 | R3-3 |
| 7 | 97% と "tie residue" は raw の 0.808 を基準にしている。同じ条件（0.819）なら 95%。margin を保存して tie をすべて解いても 0.802 対 0.819 で、0.017 残る。within-label AUC 0.824 → 0.793 の識別損失を名指ししていない | p.7 "the last 3% lies above that ceiling and is consistent with the saturated cells (the tie residue; Supp. S7)"。Supp. Table S21 | Instacart は校正後、Santander は raw と、基準が二重になっている。tie では説明できない残差がある | 3% を「tie と within-label の識別損失」と書き直し、0.802 vs 0.819 を引く | 不要 | 悪化（09-15 版で p.7 の 0.819 と AUC の文を削った） | R1-4 |
| 8 | Instacart の分解 32%/68% の大半は float32 の同点順で決まる。unweighted の順に並べ替えると loss の 54% が戻り、oracle 順は 0.299。margin の対照は Santander にしかない。Fig. 1 の slippage は分割されていない 1 本のバー | abstract "(32% on Instacart)"。p.7 "mostly a tie-breaking artefact of saturation"。Fig. 1 "−0.088 = 68% of the loss" | headline の割合が評価側の保存形式と tie 規則を測っていると読まれる | abstract の 32% に同点依存を注記する。Fig. 1 caption に "54% returned by re-ordering ties (Supp. S7)" を足す | 注記は不要（既存マクロ ItieShareUnw）。Instacart の margin 対の実行は要 | 残存 | R2-6, AC-F2 |
| 9 | 少数割合という headline は booster に固有。MLP では 98%/113% で、slippage は +2%/−13%。符号付きの残差であることを定義していない。"measures how far ... was realized" は残差にできることを超えている | abstract、p.2 C1 "the decomposition measures how far a training weight's intended shift was realized"、p.9、p.12 Conclusion。core.py:85 | "When Weighted Odds Fail" が一般論に読める。「分解」が加法的な分割になっていない | abstract と Conclusion に "98% and 113% for the MLP pairs" の 1 句を足す。slippage を signed residual として 1 回定義し、"measures how far" を削る | 不要（ModdsShare、IModdsShare） | 一部修正（"a measured residual rather than a cause" を追加。"measures how far" と abstract は残る） | CE-F3, AC-F1, R3-4 |
| 10 | IR 位置づけの欠落: (a) CTR の negative downsampling 後の再較正・logQ・IPS を議論していない（grep 0 件）。(b) LTR や softmax と比較していない旨の限定文もない。(c) 露出や coverage を測っていない。(d) Instacart の全学習器が repeat-purchase の 0.303 未満。本文の 0.303 は recency 版で、純粋な count は 0.292 | p.11 Related Work、p.2、p.7 "not the best next-basket model"、p.12 | IR の査読者には「既知の補正の感度に新しい名前を付けただけ」「競争力のない学習器での現象」と読まれる | Related Work に 3〜4 文と引用を足し、差分を明示する。Limitations に「joint ranker と露出指標は比較していない」の 1 文。"each user's own purchase counts" を recency 版と明記する。abstract の範囲を絞る | 文言だけなら不要。NBR 学習器・LTR・露出指標を足すなら要（凍結に間に合わない） | 残存（09-15 版は "Two controls" への修正のみ） | R2-2, R2-3, R2-4, R2-1, CE-F7 |

以下の 11〜20 は表の上限を超えるため、重大度の順に 1 行ずつ示します（出典 → 09-15 版での状態）。
- 11: Recipe (2) "a cap removes the saturation ties" は Tηc ≤ 15 < 17.3 から構成上成り立つ。saturation しない条件も c の選び方の規則もない。→ R1-3、残存（ac #10）
- 12: headline の 23% は 3 draw（17.6、21.7、21.5%）のどれよりも大きい。T*=200 での Instacart の割合 24.1% は、本文にも supplement にもない。→ R1-2、残存。23% の置き換えは draw 平均なので既存マクロで足りる（文言のみ）。24.1% の印字には新しい数値が必要（派生マクロ）
- 13: Recipe (1) の共通重みと "AUC ≤ 0.5" の発火条件は未検証（1 例のみ）。結論 "recovered it" は 0.081 への上昇にすぎない（popularity 0.056、repeat-purchase 0.303）。→ R1-5、CE-F6、残存
- 14: fallback の新規性が弱い。どのライブラリも identity を返さず、exclusion の段が prior と同等以上（0.785 vs 0.784）。本文には exclusion の段も、prior を推す理由も出てこない。→ R2-8、R3-9、CE-F4、AC-F8、残存
- 15: 根拠の多くが supplement にあり、"not an appendix" と明記している（29 箇所の参照）。CFP では appendix がページに数えられる。→ CE-F2、AC-F6、残存
- 16: headline の修復値（0.784、Fig. 1 の 97%）は test-split（診断）規約で出したもの。30% の分割が顧客単位かどうか書いていない。→ R1-8、R2-10。abstract は一部修正（0.780 を追加）、Fig. 1 と分割の単位は残存
- 17: Remark 1 の母集団での主張に、十分統計量（s_ij が p_ij について増加）の仮定がない。Intro の "no per-label map ... can reorder" は言い過ぎ。→ R3-7。(i) は修正済み、(ii) は残存
- 18: MULAN の縮退セル（flags の定数スコア、genbase XGBoost 0.568）が分母と失敗例に入っている。MULAN のハイパーパラメータを記述していない。→ R1-7、残存
- 19: Fig. 1 の 1 行目のラベルが校正後の値を先に出すため、ウォーターフォールの足し算が合わないように見える。→ AC-F5、残存
- 20: 以下はまとめて残存。
  - Santander では top-7 への包含がほぼ飽和している。precision/recall が本文にない（R2-7）
  - abstract に重みの範囲と √r の結果がない（AC-F9）
  - 私的用語が多く、slippage の二分法が 2 種類ある（R2-9、AC-F10）

### 09-15 版の査定との差分

**09-15 版で修正済み。EasyChair 版にだけ残るもの（10-03 の差し替えで消える）**
- Prop. 2 の "unrealizable" と Tηc / 2Tηc の矛盾（R3-5）。本体は修正済み、abstract は未修正。
- 証明の参照先 "(Section 6)"（K2）
- Remark 1 の十分統計量の仮定（R3-7 (i)）
- "Three controls argue against under-fitting"（CE-F7）
- abstract に deployment 規約の 0.780 がない（R1-8 の一部）
- 双子の "(on a second machine)"（K6）
- Lemma 1 の固定点の断定（R3-2、一部）と "Two regimes produce it"（CE-F1、一部）。どちらも弱めただけで、残りの部分は残存。

**両方に残るもの（前回の査定でも指摘済み）**
- tie 依存の Instacart 32%（前回 #1、今回 #8）
- Lemma 1 と Newton step（#2 → 5）
- ceiling（#4 → 6）
- b_j の名前（#5 → 1）
- 未調整の Instacart MLP と "recovered it"（#6 → 13）
- Prop. 2 と Fig. 2A が構成上成り立つ（#7 → 3）
- CTR・logQ の文献（#8 → 10）
- cap の規則（#10 → 11）
- repeat-purchase の baseline（#11 → 10）
- S7 の "Corollary 2"（K4）
- MULAN の縮退セル、23% が 1 run であること

**両方に残るが、今回初めて検証を通ったもの**
- Fig. 2B の基準モデル（#2）。前回は軸の名前だけを指摘していた。
- 同じ cap 同士の 95% と識別損失（#7）。前回は結論の文として指摘。09-15 版では本文の 0.819 の文を削ったため悪化している。
- Instacart c=5 の予算の余裕という反例（#3）
- b_j と直接推定が同じ label で食い違うこと（#1）。前回は保留だった。
- LTR・露出指標がない旨の限定文（#10）
- Fig. 1 のラベル順（19）
- Remark 2 と Table S7 の食い違い（K5）
- √r / 10r に表がない（K7）
- Table S3 の参照（K8）
- synthetic study への参照の残骸（K3）
- README の例外リスト（K9）

**新規（EasyChair パッケージ固有）**
- K1: ミラーの main.pdf が別版なのに、README が「投稿版」と呼んでいる。

**前回はあり、今回の入力にはないもの（検証を通らなかったのではなく、今回の入力に含まれていない）**
- MAP@K の tie 規則を本文に明記する件
- Santander の月の途中の切れ目と顧客の重複（今回は分割の単位が未記載という形でのみ残る）
- abstract の 0.780 が本文にない件。EasyChair 版の abstract には 0.780 がないので、この版には該当しない。差し替えた時点で再び発生する。
- b_j が負になる件

### 修正の優先順位 P0–P3

制約は次の 4 つです。
- 09-26 に数値を凍結する（派生マクロもこの日まで）。
- 本文 12 ページに余白がない（足す分は削る）。
- 10-03 に EasyChair の PDF を差し替える（abstract 欄は handoff の予定どおり 09-21 まで）。
- 締切は 10-05。

**P0（差し替え前に必須）**
1. 10-03 に最新ビルドをアップロードし、abstract 欄を同期する。README の "submitted PDFs" を差し替え後の SHA と一致させる（K1、K2、K6 などを一括で解消）。→ 文言のみ
2. abstract（main.tex と submission/abstract.txt）と C2 の "realizes a log-odds shift of at most Tηc" を、修正済みの Prop. 2 と同じ書き方にそろえる（#4）。→ 文言のみ
3. b_j を "prevalence-matching offset" に改名する。Fig. 2 の軸と caption、C2、S7 の「label 集合が違う」、Fig. S1 の "holds exactly" を直す。Fig. 2B に基準モデルと label の選別を明記し、"near 100%" を削る（#1、#2）。→ 文言のみ（図のラベルは再生成するが、数値は変わらない）
4. 同じ cap の双子基準の割合（84/83/−18%）と、直接推定の中央値（0.77）を派生マクロにする（#1、#2）。→ 新しい数値が必要（09-26 まで。学習は不要）
5. "Two mechanisms we can bound feed it" に第 3 の源（有限 round での未実現）を足す。Fig. 2A を「実装チェック」と書く（#3）。→ 文言のみ（既存マクロ ISmdsFivebPriorMedian など）
6. "oracle ceiling ... bounds" を改名し、C1 の "residue above that ceiling" を「参照との差」に直す（#6）。→ 文言のみ
7. p.7 の 3% を「tie と within-label の識別損失（margin を保存して 0.802 vs 0.819、AUC 0.824 vs 0.793）」に直す。09-15 版で削った同じ条件の文を短く戻す（#7）。→ 文言のみ
8. Lemma 1 の原因としての引用を Intro と Limitations から外し、Newton step の 1 文に置き換える（#5）。→ 文言のみ

**P1**
1. abstract と Conclusion に MLP の 98%/113% を 1 句で足す。slippage を signed residual と定義し、"measures how far ... was realized" を削る（#9）。→ 文言のみ
2. abstract の 32% と Fig. 1 caption に同点依存（54%）を注記する（#8）。→ 文言のみ（既存マクロ）
3. Recipe (2) に saturation しない条件 Tηc < 17.3 + |logit π̂j| を足す。c は規則で選んでいない（T と η に固有）と明記する（11）。→ 文言のみ
4. supplement 側を修正する: S5 の synthetic への参照、S7 の "Corollary 2"、README の synthetic 見出し、Remark 2 の MAPIE/venn-abers の 1 句、Table S3 の参照、README と supplement の例外リスト（K3–K5、K8、K9）。→ 文言のみ
5. Related Work に CTR 再較正・logQ・IPS の 3〜4 文を足し、Limitations に「joint ranker と露出指標は比較していない」を足す（#10）。→ 文言のみ（紙面の相殺が必要）
6. abstract の 23% を draw 平均の 20% にするか、1 run である旨を注記する。T*=200 での Instacart の割合 24% を併記する（12）。→ 23% の注記は文言のみ。24% は新しい数値が必要（派生マクロ、09-26 まで）

**P2**
1. √r / 10r の行を supplement の表に足し、本文に参照を付ける（K7）。→ 文言のみ（既存マクロ）
2. "recovered it" に絶対水準を添える。Recipe (1) の発火条件を「one untuned configuration」とする（13）。→ 文言のみ
3. Contribution 3 と Conclusion で、fallback を「手書き wrapper の落とし穴」と位置づけ、exclusion の段と prior を推す理由を 1 句で書く（14）。→ 文言のみ
4. "each user's own purchase counts" を recency の tie-break 版と明記する（#10 (d)）。→ 文言のみ
5. Fig. 1 の 1 行目は raw を先に出す（19）。30% の分割が顧客単位でないことを明記する（16）。→ 文言のみ（図は再生成するが、数値は変わらない）

**P3**
1. 用語（arm と twin、slippage の二分法）を統一する。MULAN での saturation を本文で定義する（20）。→ 文言のみ
2. Santander の precision/recall を本文に入れる。abstract に重みの範囲とデータセットの偏り（delicious 5）を書く（20）。→ 文言のみ（紙面次第）
3. MULAN の縮退セルに印を付け、ハイパーパラメータを記述する（18）。→ 文言のみ
4. Instacart の margin 保存の対、共通重みの arm、NBR・LTR の baseline、coverage 指標。→ 新しい数値が必要。凍結に間に合わないため、範囲を限定する文で対応する。

### 検証で棄却・既対応とされた主な指摘

- **R1-6（選択規則の検出力不足）**: birds と medical では raw 自体が選ばれており、害は厳密に 0。flags の −0.027 は拡張 grid の値。
- **R2-5（Recipe (1) は Lemma 1 から saturation する）**: "rank-neutral in the ideal ... we trained no such arm" で既に限定している（round 8）。
- **R3-8（Cor. 1(a) を recipe に使っている）**: 同じく round 8 で対応済み。S9 の "escapes the bound" は spread についての正しい記述。
- **CE-F5（"beyond the reach of any separable map" が Instacart の修復と矛盾）**: 本文が "only through its label-specific outputs gj(1)" と限定しており、矛盾しない。
- **CE-F9（ceiling を修復値が超える）**: caption が評価行の違いを明記しており、差は −0.000。Santander の差 0.0026 は評価行の違い（<0.001）より大きい。
- **PKG-F7（MLP の seed "at most 0.002"）**: 3 seed の範囲は 0.0016 で、上限として正しい。
- **R3-7 (iii)（isotonic は連続でない）**: Remark 1(b) は連続 map についての存在命題で、主張の範囲外。
- **AC-F3 の "S6 は S4 の誤り"、PKG-F8 の "Supp. S8 は Table S8"**: どちらの参照も正しく着地する。

### 保留

- **supplement が CFP 上 appendix とみなされるか**（CE-F2、AC-F6）: PC chair の方針次第で、原稿からは決められない。
- **abstract 欄を 09-21 以降に変更できるか**: EasyChair の設定次第です。変更できない場合、#4 の abstract 修正は PDF 側だけになり、欄と PDF の食い違いが新たに生じます。
- **Instacart の直接推定の値**（R3-1）: R3 の 0.22 は再現せず、検証では 0.51（284 label）。印字するなら label の選別規則を固定してから計算する。
- **双子基準や直接推定の軸でも「pays only where」の傾向が保たれるか**: 09-26 までに派生マクロで Fig. 2B を描き直してから判断する。
- **Instacart の unweighted MLP が失敗したのは未調整のためか**: 未検証で、Recipe (1) の発火条件を残すかどうかが決まる。
- **Instacart の margin 保存の対で分解が変わるか**: 学習が必要で、凍結前に回すかは著者判断。