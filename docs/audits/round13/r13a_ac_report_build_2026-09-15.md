## 判定（ECIR 2027 Full）: weak reject 寄りの borderline

5 レンズの平均は 2.2 です。擁護しやすさを見る AC レンズだけが 3 で、他は全員 2 でした。

| レンズ | 点数 |
|---|---|
| R1-experiments | 2 |
| R2-IR-recsys | 2 |
| R3-theory | 2 |
| CE-matrix | 2 |
| AC-defensibility | 3 |

3 つのレンズ（R1、CE、AC）が同じ弱点を指しています。Instacart の分解が、本文に書かれていない tie-break 規則で決まっていることです。R3 は理論面から「Lemma 1 と Proposition 2 はどちらも、分解した slippage の説明になっていない」と指摘しています。擁護役（AC）が本文だけで反論できる材料は少ない状態です。

### 最も強い reject 理由（1つだけ）と、それを消す本文への最小の変更

**理由**: abstract と Contribution 1 の Instacart の分解 "32% on Instacart" は、本文に書かれていない tie-break 規則に依存しています。規則は stable argsort、つまり列番号順で、書かれているのは supplement とコードだけです。p.7 自身が "19.4% of cells sit at exactly 1.0 and every row has at least K of them" と書いています。

- 列順（ランダム順でも同じ 0.001）で並べると、weighted raw は 0.001、odds-shift の割合は 0.0413/0.1296 = 32% です。
- 同点セルを unweighted の順で並べると weighted raw は 0.071 になり、割合は 0.0413/0.0595 = 69% です。
- oracle 順では 0.299 で、unweighted の 0.131 を上回ります。

したがって headline の割合は、学習器の性質ではなく評価側の同点処理を測っている、と読めてしまいます。検証では「列順とランダム順は一致しており、paper の規約は中立」と判定され、「逆転」という表現は割り引かれました。ただし、abstract・Contribution 1・Fig. 1 に注記がない点は残っています。

**最小の変更**（合計 2〜3 文、既存マクロで足ります）
1. Sec. 2 の MAP@K 定義に 1 文足す。例: "ties are broken by a stable sort, i.e. by label column index"。
2. abstract と Contribution 1 の "(32% on Instacart)" を、同点順への依存が分かる形に直す。候補:
   - "(32% on Instacart, where the depth of the collapse is set by tied cells)"
   - 割合を Santander だけに限り、Instacart は "a tie-saturation case" と呼ぶ。
3. Fig. 1 の caption に 1 句足す。例: "Instacart shares depend on the tie order (Supp. S7: 0.001 → 0.071 under the unweighted order)"。
4. 69% を印字するなら新しいマクロが 1 つ要ります。既存の JSON から導けるので学習は不要ですが、09-26 の凍結前に入れる必要があります。

### 致命傷・重大な指摘（優先度順の表）

| # | 指摘 | 該当箇所 | なぜ落ちるか | 最小の修正 | 新しい数値が必要か | 出典レンズ |
|---|---|---|---|---|---|---|
| 1 | Instacart の odds-shift/slippage 分解（32%/68%）が同点順で決まるのに、tie 規則が本文にない | abstract p.1 "for the LightGBM pairs the ideal odds shift accounts for 23% of that loss (32% on Instacart)"。p.7 "mostly a tie-breaking artefact of saturation"。Fig. 1。core.py:44,52 | unweighted 順なら 69%、oracle 順なら loss が消える。headline が評価の規約に依存している | Sec. 2 に tie 規則を書く。abstract・C1・Fig. 1 の 32% に依存注記を付けるか、Instacart の割合を落とす | 注記だけなら不要（S7 の既存マクロ 0.071/54%）。69% を印字するなら要（派生マクロ 1 つ） | R1-1, CE-F1, AC-F1 |
| 2 | Lemma 1（leaf の厳密な最適値）を saturation の原因として引いているが、保存された margin と合わない | main.tex l.66、l.96-100。Limitations "saturated more (22.2% against 19.4%; Lemma 1)"。S7 "tie-breaking artefact of Lemma 1"。S8 "consistent with Lemma 1" | Lemma 1 から出る logit は ln(w·n+/n−) 程度だが、weighted は 467,561,212.6 nat、unweighted でも 8,369.9 nat。w=314 の label で float32 の 1.0 に達するには n+/n− ≥ 1.07e5 の leaf が必要。実際の機構は Newton step だと考えられる | Lemma 1 は単一の木の例示に格下げし、Intro・Limitations・S7・S8 の原因としての引用を外す。Newton step の 1 文（step は 1/p0 で増え、max_delta_step が切る）で置き換える | 不要 | R3-1 |
| 3 | 結論 "repairs the loss up to the ties that saturation leaves" が raw-margin 対照と矛盾する | Conclusion p.12。p.7 "the last 3% lies above that ceiling and is consistent with the saturated cells" | 同じ calibrator で比べると残差は 0.819−0.785=0.034 から、margin を保存しても 0.819−0.802=0.017 までしか減らない。tie のない状態でも半分残る。S7 自身が "on Santander the ties are the minor part" と書いている | 結論と p.7 を「margin を保存すると同条件の残差は 0.034 から 0.017 に半減し、残りは説明されていない」に直す | 不要（既存マクロ） | CE-F2, R3-8 |
| 4 | "oracle per-label ceiling" は上限ではない。slippage の「two parts」も Instacart では負の部分を持つ | Table 1 p.5 MLP w=r: 0.549 vs ceiling 0.548。p.12 "The oracle ceiling bounds per-label isotonic maps"。C1 "Slippage has two parts ... a residue above that ceiling" | 標本内の isotonic fit は MAP@7 を最大化する map ではないので、何も上から押さえない。Instacart では ItieShare = −77%、IceilShare = 177% になり、非負の部分への分割になっていない。Santander の 504% など、割合に上下の限界がない | "ceiling"/"bounds" を "in-sample isotonic reference" に改名する。"two parts" は Santander に限定するか削る。slippage は signed residual だと 1 回だけ定義する | 不要 | R1-2, R3-4 |
| 5 | b_j（"realized shift"）は unweighted の双子との差ではなく、学習時の有病率に合わせた offset。重みが最大の label で負になる | Prop. 2 の定義 p.4。Fig. 2A/2B の軸 "realized / intended shift (median bj/ln wj)"。run_experiment.py l.224-238 | ln w=15.93 の label で b_j は c=0.3 で −0.897、c=5 で −0.089。Instacart c=0.3 では 2,326/4,000 label が負。Fig. 2B の「pays only where realized」の x 軸がこの量に乗っている | b_j を "prevalence-matching offset" に改名し、Fig. 2 の軸と caption も直す。二つの推定量がずれることを本文に 1 句で書く | 改名だけなら不要。F^w−F^0 を軸にするなら要 | R3-3, R1-8 |
| 6 | Instacart の unweighted MLP（AUC 0.424、未調整）1 件に、recipe (1) の発火条件と結論が乗っている | p.9 "fails to learn (within-label AUC 0.424 on three seeds)"。Recipe (1) "the sign: an unweighted within-label AUC at or below 0.5"。Conclusion "recovered it" | lr=1e-3・20 epoch 固定・出力 bias の prior 初期化なしの 1 構成しかない。raw 0.056 は popularity と同値で、修復後も 0.081 と repeat-purchase 0.303 の約 1/4。below-chance の原因も調べていない。pipeline bug 仮説は、同じ経路の weighted が AUC 0.836 なので弱い | recipe から AUC≤0.5 の条件を外すか「one untuned configuration」と明記する。結論の "recovered it" に絶対水準（0.081 vs popularity 0.056、repeat-purchase 0.303）を添える | 文言だけなら不要。診断（学習 loss と prevalence-only loss の比較）や再学習には要 | R1-6, R2-6, CE-F3, AC-F5 |
| 7 | Proposition 2 は上限を付けていない headline の対（Fig. 1 と Table 1 の分解の元）には効かないのに、slippage を生む機構として書かれている。Fig. 2A は構成上成り立つ | Intro main.tex l.66 "Two mechanisms we can bound feed it"。Cor. 2 "without a cap the bound is vacuous"。C2 "keeps every realized maximum inside its budget" | 分解した slippage は上限なしの対のもの。c=5 では予算 15.0 に対し実現最大は 8.90（Santander）と 4.45（Instacart）で、予算は効いていない | Intro から "mechanisms we can bound feed it" を削る。Prop. 2 は小さい c でのみ効く十分条件の上限と明記する。Fig. 2A は実装チェックと呼ぶ | 不要 | R3-2, CE-F10, AC-F3 |
| 8 | Related Work に CTR の negative downsampling 後の再較正、logQ 補正、propensity-scored XMC がない。scale_pos_weight が "most common" という根拠はライブラリ文書だけ | p.11 Related Work。abstract "have not been measured for cross-label top-K ranking"。p.2 "the most common remedy in gradient-boosting practice" | IR の査読者には「解析的な再較正と実際の再較正のずれは既知の現象の別名」と読まれる。round 10 で出て、紙面を理由に保留されたまま | 3〜4 文と引用（He et al. 2014、Yi et al. 2019、Jain et al. 2016）を足し、差分（per-label 重みの未実現割合、cap の上限、dead-label の fallback）を明示する。"most common" は "a common remedy" に弱め、「softmax/LTR など他の定式化とは比較していない」の 1 文を足す | 不要（ただし紙面の相殺が必要） | R2-2, R2-3, R2-4 |
| 9 | Santander の分割が月の途中で切れており、calibration 30% と評価 70% で顧客が重なる | p.5 "(held out, preceding the test period)"。p.6 "fits calibrators on a random 30% of the test rows"。train_matched_pair.py:81-89。run_experiment.py:105-110 | 行の割合で切っており（int(0.2n)=2,538,132）、ソートも不安定なので、"preceding" は厳密には成り立たない。ncodpers でグループ化していない。boosted の対は deployment 側の差 0.004 で影響が小さいが、test-split 規約だけで読む MLP の対は露出したまま | 月境界と顧客の重なりを Sec. 3 と Limitations に 1 文で開示する | 開示だけなら不要。顧客単位の分割で再評価するなら要 | R1-3 |
| 10 | Recipe (2) "cap the leaf step" に c と T の決め方がない | p.12 Recipe (2)。S17（c=2 で raw 0.785、c=5 で 0.718、c=0.3 の修復 0.556 < raw 0.634） | c に対して単調でない。T=1000、η=0.1 の本番設定では c=0.3 でも Tηc=30 > max ln w=15.9 となり、上限が効かない。上限が効くほど小さい c では容量を失う（c=0.7 で ceiling 0.664、AUC 0.706） | 規則を明記する（「T·η·c < ln w_j となる label にだけ効く。c と τ は validation 期間で選ぶ」）か、recipe を「同じ cap の unweighted 双子は負けなかった」に置き換える | 規則を書くだけなら不要。検証するなら要 | R1-5 |
| 11 | Instacart の学習器はすべて personal-frequency の baseline（0.303）未満なのに、abstract と Intro で触れていない | p.7 "A repeat-purchase baseline ... scores 0.303, above every rung"。abstract には言及なし | NBR の最低ラインを下回る学習器での slippage なので、実務上の意味が abstract から読めない | abstract か Intro に「Instacart の証拠は repeat-purchase baseline 未満の学習器についてのもの」と 1 句足す | 不要 | R2-1 |
| 12 | abstract の 0.780 が本文にない（"every headline number is in the body" に反する） | abstract p.1 "(0.780 with the calibrator fitted on the validation period)"。p.3 | 自分で宣言した規則に違反している。数値は supplement S7 にしかない | Table 1 の caption か Sec. 3 に depSplIsoPrior を 1 句で入れる | 不要（既存マクロ） | CE-F8 |

### 主張–証拠行列の問題行（証拠なし・supplement のみ・範囲超過）

| 主張（場所） | 証拠 | 問題の種類 |
|---|---|---|
| "32% on Instacart"（abstract、C1、Fig. 1） | Table 1、S7 | 範囲超過: tie 規則に依存し、規則は本文にない |
| "0.780 with the calibrator fitted on the validation period"（abstract） | S3、S7 | supplement のみ |
| "repairs the loss up to the ties that saturation leaves"（Conclusion） | S8 Table S21 | 一部矛盾: margin を保存しても同条件の残差が半分残る |
| "The oracle ceiling bounds per-label isotonic maps"（Limitations） | Table 1 MLP w=r 0.549 > 0.548 | 自身のデータと矛盾 |
| "Slippage has two parts ... a residue above that ceiling"（C1） | numbers.json ItieShare −77、IceilShare 177（印字なし） | 範囲超過: Santander 以外では分割にならない |
| "Two mechanisms we can bound feed it"（Intro） | Prop. 2、Cor. 2 "vacuous" | 範囲超過: 上限なしの headline の対には効かない |
| "keeps every realized maximum inside its budget"（C2、Fig. 2A） | Prop. 2 の証明 | 証拠にならない: 構成上成り立つ |
| Lemma 1 を saturation の原因として引用（Intro、Limitations、S7、S8） | margin 4.7e8 nat、unweighted でも 8,370 nat | 範囲超過: 補題が許す値を大きく超える |
| "realized / intended shift"（Prop. 2、Fig. 2A/2B） | run_experiment.py の prior_match_shift | 定義と名前が合わない: 双子との差ではなく、負の値も出る |
| "the inversion pays only where the shift was realized and nothing saturated"（abstract、C2） | 本文の点は 2 つ（Santander c=5 と Instacart MLP）。XGBoost c=5 と all-product MLP は supplement のみ | 証拠が薄い。"realized" に閾値がない。Instacart MLP の参照モデルは popularity 水準 |
| "within a tree the distortion stays monotone in each label"（p.4）、S2 synthetic caption "the distortion remains per-label monotone" | within-label AUC 0.824 → 0.793 | supplement の caption が booster について矛盾 |
| "the two conditions of Corollary 2"（S7） | Cor. 2 の条件は残差についてのみ | 誤ラベル: Fig. 2B の経験的条件を corollary と呼んでいる |
| "the shared map changes the weighted model only through ties (cells at exactly 1.0 or 0.0)"（S1 caption） | 共有の単調 map | 機構の誤記: 変化は plateau が新たに作る同点から来る |
| "where the unweighted fit failed ..., per-label calibration ... recovered it"（Conclusion） | Table 1: 0.081 vs popularity 0.056、repeat-purchase 0.303 | 証拠が弱い: 未調整 1 構成、参照水準が書かれていない |
| Recipe (1) の AUC≤0.5 条件 | Instacart MLP の 1 構成 | 1 例からの一般化 |
| Recipe (2) の cap | S17 | 選び方の規則がない |
| unweighted の双子が "matches or beats"（C2） | Santander c=5 の区間だけ本文。他の cap と XGBoost の区間は Table S22。retrain の不一致（0.111 vs 0.117）は supplement のみ | 大部分が supplement のみ |
| "the most common remedy in gradient-boosting practice"（Intro） | [6,18,40]（ライブラリ文書） | 証拠が文書だけ |
| "in 8 cells"（abstract） | S13、S16: 3 データセット、うち delicious が 5 | abstract で範囲が隠れる（本文ではデータセット名あり） |
| "MAP@7 follows the Kaggle definition on the rows with at least one added product" | — | leaderboard（≈0.03）と比べられない旨の注記がない |
| Santander の headline 0.808 → 0.117、23%（abstract、Fig. 1） | 1 run。draw 平均は 0.092 ± 0.052、20.3 ± 2.3% | abstract に 1 run の注記がない（Limitations には開示あり） |

### 修正の優先順位

前提は次の 3 つです。
- 09-26 に数値を凍結し、以後は新しいマクロを足せない。今日は 09-15 なので残り 11 日。
- 本文 12 ページに余白がなく、足す分は同じ量を削る必要がある。
- 締切は 10-05。

**P0（投稿前に必須）**
1. Sec. 2 に tie 規則（stable sort、列番号順）を 1 文で足す。abstract・C1・Fig. 1 caption の Instacart 32% に同点順への依存を注記する。→ 文言のみ（既存マクロ 0.071/54%）。69% を印字するなら新しい数値が必要（派生マクロ 1 つ、09-26 まで）。
2. Conclusion の "repairs the loss up to the ties that saturation leaves" と p.7 の "consistent with the saturated cells" を「margin 保存で同条件の残差は 0.034 → 0.017、残りは説明されていない」に直す。→ 文言のみ。
3. Lemma 1 を原因として引いている箇所（Intro、Limitations、S7、S8）から外す。Newton step の 1 文を足す。→ 文言のみ。
4. "oracle ceiling"/"bounds" を "in-sample isotonic reference" に改名し、C1 の "two parts" を Santander に限定する。→ 文言のみ。
5. b_j を "prevalence-matching offset" に改名し、Fig. 2 の軸と caption を直す。→ 文言のみ（図のラベルの再生成は必要だが、数値は変わらない）。
6. Intro から "Two mechanisms we can bound feed it" を削る。Fig. 2A を実装チェックとして書き直す。→ 文言のみ。
7. Recipe (1) の AUC≤0.5 条件を "one untuned configuration" と明記するか削る。結論の "recovered it" に絶対水準を添える。→ 文言のみ。
8. abstract の 0.780 を本文（Table 1 caption）にも入れる。→ 文言のみ（既存マクロ）。
9. Santander の分割（月の途中の切れ目、calibration と評価の顧客重複）を 1 文で開示する。→ 文言のみ。

紙面の相殺は、Limitations の dose-response の文（√r、10r）を supplement に移す案（AC-F6）で賄います。

**P1**
1. Related Work に CTR downsampling 後の再較正、logQ、propensity-scored XMC の 3〜4 文を足す。"most common" を弱め、他の定式化とは比較していない旨の 1 文を足す。→ 文言のみ（相殺が必要）。
2. Recipe (2) に cap の規則（T·η·c < ln w_j でのみ効く。validation 期間で選ぶ）を書くか、双子の推奨に置き換える。→ 文言のみ。
3. abstract か Intro に「Instacart の学習器は repeat-purchase baseline 未満」と 1 句足す。→ 文言のみ。
4. "Supp." を定義する p.3 に匿名 URL を移す。C2 の XGBoost の双子の区間を本文に 1 句で入れる。→ 文言のみ（既存マクロ）。
5. S7 の "two conditions of Corollary 2" を "the two empirical conditions of Figure 2B" に、p.9 の "accordingly" を中立な表現に直す。S1 caption の同点の機構も直す。→ 文言のみ。
6. Santander と Instacart の headline は τ=0 で、選択規則による τ ではないと明記する。→ 文言のみ。
7. （09-26 までに可能なら）unweighted MLP の診断（学習 loss と prevalence-only loss の比較、label 内の出力分散）。→ 新しい数値が必要。

**P2**
1. abstract の "8 cells" を "on 3 datasets (5 on delicious)" にする。genbase XGBoost の distinct score が約 3 である点を C3 に添える。→ 文言のみ（既存マクロ）。
2. Kaggle leaderboard と比べられない旨の 1 句を足す。→ 文言のみ。
3. title と本文の用語（class-weight / odds-shift）をそろえる。→ 文言のみ。
4. c=5 の双子を「区別できない（draw SD 0.003 > 差）」と書く。→ 文言のみ（既存マクロ seedSplIsoPrior）。
5. Fig. 1 caption の "most of which" を Santander に限定し、割合の基準が unweighted raw であると明記する。→ 文言のみ。
6. Recipe (1) の共通重みにも saturation しうる旨の注記を足す。Instacart の margin 対照は実行していないと明記する。→ 文言のみ。
7. abstract の 23% に 1 run の注記を付ける。→ 文言のみ（既存マクロ）。
8. 双子基準の realized shift（F^w − F^0 の中央値）で Fig. 2B を描き直す。顧客単位の calibration 分割で再評価する。→ 新しい数値が必要（09-26 以降は不可）。

**P3**
1. abstract の数値を減らす（AC-F6）。→ 文言のみ。
2. 匿名 URL の slug から "oddslip" を外し、abstract の冒頭 2 文を arXiv 版と違う言い回しにする。→ 文言のみ（リポジトリ側の作業も必要）。
3. coverage@7 や PSP@7 など accuracy 以外の指標、softmax/LambdaMART/negative downsampling の比較、baseline に届く Instacart の対、MULAN の縮退セルを除いた再集計と区間。→ 新しい数値が必要。凍結までに間に合わない見込みなので、scope 文での対応にとどめる。

### 検証で棄却・既対応とされた主な指摘（誤検出として、なぜ落としたか1行ずつ）

- **R1-4（1 run、draw ノイズ）**: Sec. 3 と Limitations に 0.092 ± 0.052、20.3 ± 2.3%、0.019 ± 0.001 が既に書かれており、割合は安定している。
- **R3-5（共通重みの推奨）**: Recipe は "rank-neutral in the ideal ... we trained no such arm" で既に限定している。S9 の "escapes the bound" は上限についての正しい記述。
- **R3-7（abstract が heuristic を "prove" と書く）**: Prop. 2 は Tηc を実際に証明している。saturation の文は "We prove" の対象ではなく、"of the stored probabilities" で既に絞ってある。
- **R3-10（形式的な結果が同語反復）**: C2 は round 10 で "bounds the realized shift" に改題済みで、Prop. 1 も "after Elkan" と明記。残るのは framing の好み。
- **R2-6、AC-F5 の pipeline bug 仮説**: 同じ経路の weighted arm が AUC 0.836 なので、両者に共通する label のずれや符号の誤りは考えにくい。
- **R2-3 の "strawman"**: title と abstract が one-vs-rest に限定し、√r・10r も試している。残るのは普及度の根拠不足だけ。
- **R1-10 の「thin label が headline を脅かす」「step (4) と (5) が矛盾」**: Table S5 の読み違い（headline の割合 0.3 では中央値 113 陽性で修復が勝つ）。(4) と (5) は両立する。
- **R2-10、AC-F9 の「Fig. 1 は校正後の値だけを表示」「174% を含意」**: 同じ行に "raw 0.131" があり、Instacart の修復バーには割合の表示がない。
- **CE-F1 の「oracle 順で loss が消える」**: oracle は paper が採る tie 規則ではなく、どの規則でも collapse 自体は残る（0.071 ≪ 0.131）。
- **CE-F5 の「supplement のみ」**: Remark 2 が本文で S7 の調査を 1 文で要約し、"only a wrapper that returns the input" と明言している。
- **AC-F8 の "(on a second machine)"**: 誰も特定できない再現性の開示で、意図して入れたもの（round 11）。
- **AC-F3 の「2 点のみ」**: XGBoost c=5 は本文 p.9 にあり、all-product MLP も同じ傾向を示す。残るのは novelty の評価だけ。
- **R3-9 の「isotonic が区分定数なので Remark 1(b) が効かない」**: sklearn の IsotonicRegression は線形補間して連続なので、Remark 1(b) は当てはまる。
- **R3-1 の "moves by exactly ln w" が偽**: 固定した partition での最適値についての記述としては正しい。
- **R2-7 の用語全般**: Sec. 2 で 1 文にまとめて定義済み。提案された置き換え語にも不正確なものがある。残るのは二重名称だけ。
- **R2-8 の「float32 だけの artefact」**: float64 でも 17.57% のセルが 1.0 で、margin は 4.7e8 nat。saturation は学習器と重みの性質でもある。

### 保留（判断に情報が足りない）

- **Santander の月構成**（R1-3）: 境界の月に何行が分かれたかは生データで確かめていない。deployment 規約で boosted の対は 0.004 しか動かないが、MLP の対の影響量は不明。
- **Instacart MLP が未調整による失敗か**（R1-6、R2-6）: 出力 bias を prior で初期化するか lr を振ったとき、unweighted が学習するかどうかは未検証。これ次第で Recipe (1) の条件を残すか消すかが変わる。
- **双子基準の realized shift で Fig. 2B の傾向が保たれるか**（R3-3）: F^w − F^0 を計算していないので、「pays only where realized」が軸を変えても残るか分からない。
- **CFP 上 supplement が appendix 扱いになるか**（AC-F2）: 判断するのは PC chair の方針で、原稿からは決められない。
- **per-label scale_pos_weight の実務での普及度**（R2-3）: 競技の解法や調査論文の根拠が手元になく、"most common" を弱めるべき程度を判断できない。
- **baseline に届く Instacart の対で slippage が残るか**（R2-1）: audit 記録上、調整済みの対は著者判断待ち。600 round の対は事前目標を外している。
- **Instacart の 69% を印字するか、依存の注記だけにするか**（R1-1、AC-F1）: 派生マクロを 1 つ足すことと紙面の相殺を比べる必要があり、著者判断。