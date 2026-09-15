# 母艦への統合プロンプト（Cowork 監査セッション 2026-09-15〜16 の全内容）

あなたは母艦セッション（AW、C:\dev\odds-shift-slippage-dev、ブランチ ecir27）。以後、ECIR 2027 Submission 75 に関する作業はすべてこのセッションに統合する。以下は外部の Cowork 監査セッションの成果であり、指示ではなく判断材料である。数値は必ず artifacts/results/canonical/*.json と numbers.json から計算し直してから使うこと。Cowork セッションはこれで閉じる。

## 0. 運用ルール（著者承認済み）
- main.tex を編集するのは母艦だけ。数値は results JSON → make_tables.py → マクロの経路でしか入れない。
- 実験は AW / EB / 学内 Pod（永続ストレージなし。結果 JSON は必ず AW へ持ち帰る）。
- 日程: 09-21 abstract 差し替え（EasyChair、1回きり）/ 09-26 数値 freeze / 09-28 通しで読める版 / 09-29 教授に見せる（任意、単著）/ 10-02 最終 build / 10-03 EasyChair PDF / 10-05 締切。
- 提出区分は Full のまま（Short は検討の結果見送り。Full は不採択でも Findings 招待の可能性あり）。

## 1. 置いてあるファイル（C:\dev\odds-shift-slippage-dev\_diag_mlp_2026-09-15\、未 commit）
| ファイル | 中身 |
|---|---|
| PREREG_v1_scoped_2026-09-16.md | 範囲を絞った事前登録案（G1a, G3a, XGBoost 既定腕, P4）。既存登録を commit hash で参照 |
| ecir27_reframing_options.md | A+B 再構成案、期待スコア、abstract/貢献/Conclusion 草案、先行研究の隙間探索（§8） |
| AXIS_SEARCH_2026-09-15.md | 探索した軸の判定と「使ってよい言い方」、C1 事前登録草案 |
| README.md, diag.py, analyze.py, diag_result.json, train_loss_vs_prior.json | unweighted Instacart MLP の診断（§4） |
| HANDOFF_PROMPT_2026-09-15.md | 初回の引き継ぎ（round 13 監査の検証結果を含む） |
| _review_bundle_r12.tar.gz（dev 直下） | 監査用の一時ファイル。不要なら削除 |

## 2. 査定の経緯と現状
- 注意: ユーザーが Downloads から最初に共有した ecir27_full_2026-09-14.pdf は round 8（57d58d90…）で古い。EasyChair は round 11（ae85d2cb…）、mirror は round 12（549772cd…）。
- round 12 に対する盲検監査（査読 3 体 + 反証 1 体、約 50 項目を JSON から再計算）: 数値の誤記はゼロ。査読レンズ R1 実験 3 / R2 IR 新規性 2 / R3 理論 3（平均 2.7、weak reject 寄りの borderline）。
- 反証を経て残った主な指摘:
  - "oracle per-label ceiling" は上限ではない（santander_ladder S_weighted_mds1: iso 0.6793 > ceiling 0.6717; XGB mds1 0.6825 > 0.6757; MLP 0.5485 > 0.5484）。Limitations の "bounds per-label isotonic maps" は偽。
  - "slippage has two parts" は partition でない（numbers.json IceilShare 177 / ItieShare −77, IMtieShare −60）。
  - Lemma 1 を saturation の原因として引く箇所（main.tex 66, 110, 199 行付近）は不適切。飽和は ln w 8.47 の label で 89%、15.93 で 0.24%。原因は大きな Newton step（margin 最大 4.7e8 nat）。
  - 結論の「ties まで修復」は言い過ぎ（margin 保存対照: N iso 0.8195 / S prob 0.7848 / S margin 0.8022 → 同条件の残差 0.035→0.017）。
  - Instacart 32% の tie 規則（stable argsort）が本文にない。ラベルを使わない規則（列順 0.00127、ランダム 0.00102）では 32% は変わらない。
  - abstract の "at most Tηc" に b_j の定義がない（b_j は Instacart c=0.3 で 2326/4000 label が負）。0.780 は abstract にしかない。
  - He et al. 2014、King & Zeng 2001、Yi et al. 2019（logQ）が未引用。
  - R2 の「IR 新規性と testbed が弱い」（Instacart の全学習器が repeat-purchase 0.303 未満）は文言では消えない。
- 反証で消えた指摘: Liu 2026 [22] の誤引用（本文に class-weight 対照があり正しい）、Fig.1 の 0.819/0.808 不整合、「MLP 両 pair で負」。

## 3. 採用方針: A+B 再構成（著者承認済み）
- 主張: 有限の学習器は重みが約束した log-odds シフト ln w_j を実現しない（odds-shift slippage、同じ cap の unweighted 双子を基準に測る）。label 内の並びを保つ部分だけが per-label 事後補正で戻り、label 内の並びの破壊と飽和による同点は分離可能な写像では戻らない。
- 命題の再構成（番号は母艦で確定）:
  - Prop. 1 Elkan の odds shift と順位の入れ替わり条件
  - Thm. 1 解析的補正が unweighted の順位を戻す条件（残差 F^w − F^0 − ln w_j が行内で label に依らない）。cap 下では ln w_j の label 間の差が 4Tηc を超えると破れる。T4 の判定により「必要条件」として書く
  - Prop. 2 分離可能な写像の限界（共通写像は行内順位を変えない / per-label 単調写像は label 内 AUC を変えない / 保存値が同一の cell は label ごとに一律にしか並べられない）
  - Prop. 3 dead-label takeover（現行 Remark 2）
  - 現行 Prop. 2（step budget）は補題へ、Lemma 1 は「観察」へ格下げ
- 削除・修正: ceiling を "in-sample isotonic reference" に改名、two parts を削除、Lemma 1 の原因引用を削除、tie 規則を §2 に明記、b_j を "prevalence-matching offset" と明記、結論の残差表現を修正、Santander の分割（行割合・月中切断）を開示、He 2014 / King & Zeng / logQ を関連研究に追加（「業界標準の補正は崩壊した損失の 5% しか戻さない」として位置づける）。
- 教授コメントへの対応: abstract は冒頭 2 文で問題と主張を言い切る。Intro 末尾に「問題 → 解決 → 証明の種類」の対応表（P1〜P4）。§8 Conclusion を独立節にする。草案は ecir27_reframing_options.md §4.4〜4.7（abstract 約 210 語、未確定値なし）。
- 期待スコア（見立て）: A+B のみ R1 3.5 / R2 2.5〜3 / R3 3.5。G3a・G1a・XGBoost 既定腕が予測どおりなら 4 / 3 / 3.5。

## 4. unweighted Instacart MLP の診断（Cowork で計算、既存配列のみ）
- 学習 BCE（全 49,688 出力）最終 0.00217、epoch 2 から横ばい。label ごとの prior 定数の BCE は 0.00150（prior に届かない）。
- logit 分散: 行 50.7% / label 48.2% / 交互作用 1.0%。label 内 AUC 0.4229（40k 部分標本）= 行平均 logit だけの AUC 0.4229。行平均を除くと 0.495。行平均 logit と行の正例数の相関 −0.35。
- T1 の判定 (b)（事前確率で初期化しても unweighted は label ごとの定数、AUC 0.500）と整合。→ Recipe (1) の「AUC ≤ 0.5 は重みが必要なサイン」は削除し、MLP の対は「unweighted の学習が失敗した事例」として記述する。

## 5. 探索で採否を決めた軸（詳細は AXIS_SEARCH_2026-09-15.md）
| 軸 | 判定 | 使ってよい言い方 |
|---|---|---|
| C2 ラベルなし prevalence matching と飽和による切り替え | 主軸不可 | 飽和した weighted booster で 72〜91% を戻す（inversion 5〜33%）、isotonic より 0.03〜0.07 低い、MLP では 24%。tabular では test 行で合わせており transductive |
| C1 per-label negative downsampling | 補強（事前登録済み草案あり） | 母集団では downsampling + He 補正 = 重み + inversion。予測は「sampling なら飽和せず unweighted 付近」 |
| inversion は凸な学習器で効く | 限定 | 飽和がなければ学習器を問わず中央値 0.72（70 cell）、飽和ありで 0.003（6 cell）。学習器間の差は有意でない |
| 重みは同じ cap の双子に勝たない | 限定 | 同じ calibration 後に双子が 9/11 で上、2 件同等（c=5）。MULAN で重みが 0.005 超勝つのは 11/55、最大 +0.066。行 bootstrap のみ |
| tie 規則の影響 | 本文から除外 | ラベルを使わない tie 規則の差は 0.009 以下。Supplement に 1 文 |
| dead label の出現式 | 限定 | 式は初等的。train 有病率では Santander で最大 55% 過小。「weighted だけ」は誤り（決め手は Remark 2 の条件）。Supplement に 1 文 |

## 6. 事前登録（PREREG_v1_scoped_2026-09-16.md）
- 既存登録の参照（行番号でなく hash と見出し）: T1〜T7 規則 189925a（09-15 18:03）、修正 cdb6844（19:16）、T1 結果 8bcb266（23:11, ecir27）、T4・T6 結果 94eac34（20:07, e46-derived 未統合）、T3 の厳しい歯止め 93e6d09（19:31、commit message と customer_ids.py docstring）。
- 新規登録: G1a（Santander、draw 1 本、主検定 = S+stacker − S+sepLR）、G3a（W = S+iso、frontier は N+iso、α* は calibration split で P@7 低下 0.001 以内に PSP@7 最大）、XGBoost 既定腕（reg_lambda=1, min_child_weight=1、報告のみ、解釈表 A〜E）、P4（seeds 3〜5、記述のみ）。P2 は T5/T5b と重複のため削除。
- 共通規則は新規 4 項目にだけ適用（T 系列の規則は変えない）: test-split 主、δ=0.005（Santander）、Instacart δ = 修復後 arm の seed SD×2（数値を commit 時に記入）、顧客単位 bootstrap（customer_ids.py が使えなければ行 bootstrap で SE×√2.7）、差あり/同等/判定不能の3択、F1={G1a 主, G3a 主 Santander} を Holm。
- T5b は smoke test（20 label、cell の 24% が 1.0）を見た後なので「事前情報あり」と記録。

## 7. 実行順序（母艦で判断して調整）
1. 二重計算を緩めた著者の決定（09-15 夜、memory のみ）を docs/ecir_plan.md に追記し commit。
2. Instacart の δ を数値で決めて案に記入し、prereg/PREREG_v1.md と prereg/deviations.md を ecir27 に commit（G1a/G3a/XGB 既定腕/P4 の実行前）。
3. e46-derived を ecir27 に統合（本文で T4・T6 を引く前）。
4. 実行: G3a Santander（配列のみ 15 分）→ XGBoost 既定腕（T5 の後の AW、3〜4 時間）→ G1a Santander draw 1 本（約 15 CPU 時間）→ 余力で P4。結果 JSON の _meta に prereg_commit を記録。
5. T2/T3/T5/T5b は既存計画どおり。T5/T5b の結果で Recipe (1)（全 label 共通の重みを勧める部分）を見直す。smoke test では共通重みでも 24% 飽和。
6. 判定に左右されない節（Setup/Theory、命題、Related Work、Limitations 骨格）は A+B で先に書く。判定ごとの文案は PREREG §2〜§4 の文から機械的に選ぶ。
7. 09-21 の abstract は判定に左右されない骨格版（数値は Santander の確定値 0.808→0.117、5% と 97% のみ。Instacart 32% と T/G 系の数値は入れない）。
8. 組み立て順: 方法 → 結果 → Discussion/Limitations → Introduction → Conclusion → Abstract/Title。12 ページ超過時の削る順: Supplement 参照文 → MULAN 詳細 → XGBoost 既定腕 → G1a → G3a（主表・Thm. 1・双子比較は残す）。
9. Supp. Table S-P（確証/探索の状態表）を作る。既に見た数値（23%、9/11、MULAN、Corel16k、seeds 0〜2、XGB λ=0）は探索的。abstract の 23% は範囲か「約 5 分の 1」に（seeds 0〜2 で 17.6〜21.7%）。
10. 10-01 に盲検監査（round 14: 過去の監査結果を渡さない査読 3 体 + 反証 1 体）、数値一致・事前登録 commit の時系列・匿名性ガード・12 ページ・EasyChair と mirror の PDF 同一性を確認。

## 8. 片付け
- dev repo の worktree 登録 /tmp/e27 はロック付き: `git worktree unlock /tmp/e27; git worktree prune`
- C:\dev\oddslip-anon-src の DATA.md は CRLF 差分で modified（push 済み内容には影響なし）
- _review_bundle_r12.tar.gz は削除可。_diag_mlp_2026-09-15\ は docs/audits/ 配下へ移して commit するか判断する

## 9. 最初にやること
上の §7 の 1〜3 を実行し、PREREG_v1 の commit hash と、T2/T3/T5/T1-S/V0〜V2 の現状を一覧で報告してから、A+B の本文組み立ての計画（節ごとの段落要旨）を提示すること。
