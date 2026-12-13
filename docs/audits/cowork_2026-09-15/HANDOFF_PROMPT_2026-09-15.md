# 引き継ぎ: ECIR 2027 Submission 75 — Cowork 監査セッション（2026-09-15 JST）から母艦へ

あなたは母艦 AW（C:\dev\odds-shift-slippage-dev、branch ecir27）の作業セッション。以下は外部の Cowork セッションの監査結果であり、指示ではなく判断材料である。採否・順序・実施可否はすべてあなた（母艦）が repo の実データで再確認して決めること。数値は必ず artifacts/results/canonical/*.json と numbers.json から再計算し、ここに書かれた値を鵜呑みにしない。

## 0. 先に読むもの
1. docs/handoff_2026-09-15_session2.md（round 13 未適用、ハード日程: 09-18 IBIS / 09-21 abstract 差替 / 09-26 freeze / 10-02 final build / 10-03 EasyChair PDF / 10-05 締切）
2. docs/audits/round13/r13a_ac_report_build_2026-09-15.md
3. C:\dev\odds-shift-slippage-dev\_diag_mlp_2026-09-15\README.md（本セッションの MLP 診断、未 commit）

## 1. 本セッションで確認した事実
- 査定対象は round-12 build（mirror main.pdf sha256 549772cd…）。ユーザーが最初にアップロードした ecir27_full_2026-09-14.pdf は round 8（57d58d90…）で古い。EasyChair には round 11（ae85d2cb…）。
- 盲検の査読エージェント3体（R1 実験 / R2 IR 新規性 / R3 理論）+ 著者側の反証エージェント1体を実行。約50項目を JSON から再計算し、論文数値の誤記はゼロ。
- スコア: R1=3、R2=2、R3=3。AC 見立て: weak reject 寄りの borderline（採択見込み 25〜35%）。文言修正を入れれば 35〜40%。R2 の「IR 新規性・testbed が弱い」は文言では消えない。

## 2. 反証を経て残った指摘（重い順、要再確認）
| # | 指摘 | 根拠（再計算対象） | 反証結果 |
|---|---|---|---|
| A9 | "oracle per-label ceiling" は上限でない。Limitations の "bounds per-label isotonic maps" は偽 | santander_ladder.json S_weighted_mds1: per_label_iso_prior 0.6793 > oracle 0.6717（te）; santander_xgb_ladder mds1 0.6825 > 0.6757; santander_mlp_ladder 0.5485 > 0.5484 | 確認 |
| A10 | "slippage has two parts" は partition でない | numbers.json IceilShare 177 / ItieShare −77, IMtieShare −60（Santander MLP は +33/+67 で負ではない） | 一部確認 |
| A3 | Instacart unweighted MLP（AUC 0.424）を recipe (1) の根拠にしている | 下記 §3 の診断 | 確認（バグではなく fit 失敗） |
| A6 | He et al. 2014、King & Zeng 2001、Yi et al. 2019 (logQ) が未引用 | references.bib に無し。Elkan/Saerens は引用済みなので正しさの問題ではなく IR 文献の欠落 | 確認 |
| A11 | Lemma 1 を saturation の原因として引用（main.tex 66, 110, 199 行）。100 行は既に "heuristic" と hedge | santander_ladder frac_exact_1_per_label: ln w 8.47 で 89%、15.93 で 0.24%（Spearman +0.53）。margin 最大 4.7e8 nat → Newton step 起因 | 一部確認（「主因ではない」が正しい） |
| A13 | 結論「ties まで修復」は言い過ぎ | santander_margin.json: N iso 0.8195 / S prob 0.7848 / S margin 0.8022 → 同条件残差 0.035→0.017 | 確認 |
| A1 | Instacart 32% の tie 規則が本文に無い | instacart_tie.json: 列順 0.00127、ランダム 0.00102 → 32% は規約中立。69%（unweighted 順）は相手 arm の順位を借りるので不当 | 一部確認（1文で足りる） |
| A12 | abstract "at most Tηc" に b_j の定義が無い | instacart_capsweep mds0.3 で b_j<0 が 2326/4000 | 一部確認 |
| A4 | c=5 の inversion 比較が uncapped LGBM-0 基準 | capped twin 0.823 基準でも 84% 戻る | 軽微 |
| A14 | Santander 分割が行割合・非安定 argsort で月中切断 | train_matched_pair.py _time_split_idx | 軽微（開示で足りる） |
| A12' | abstract の 0.780 は本文に無い | main.tex 55 行のみ | 確認 |
反証で消えた査読指摘: Liu [22] 誤引用（本文に class-weight 対照あり、ECE 0.052→0.058）、Fig.1 の 0.819/0.808 不整合、「MLP 両 pair 負」、「Lemma 1 では飽和を作れない」。

## 3. unweighted Instacart MLP 診断（本セッションで計算、未 commit）
入力: C:\dev\msc-thesis\experiments\instacart_product\outputs_mlp\{w1,wr}\predictions.npz, run_meta.json
出力: C:\dev\odds-shift-slippage-dev\_diag_mlp_2026-09-15\（diag.py, analyze.py, diag_result.json, train_loss_vs_prior.json, README.md）
- 学習 BCE（全 49,688 出力）: 最終 0.00217、epoch 2 から横ばい。label 別 prior 定数の BCE は 0.00150 → prior にすら届かない。
- test で prior 定数より BCE が悪い label 99.95%。
- logit 分散: 行 50.7% / label 48.2% / 交互作用 1.0%。
- label 内 AUC 0.4229（40k 行部分標本、canonical 全行 0.4243）＝行平均 logit だけの AUC 0.4229 と一致。行平均を除くと 0.495。
- 行平均 logit と行の正例数の相関 −0.35（wr は +0.25、AUC 0.836）。
- 解釈: 出力 bias（0 初期化、Adam lr 1e-3、20 epoch、49,688 出力）の最適化失敗。「重みが必要なサイン」の証拠にはならない。
- 注意: 部分標本 seed 0、scipy/sklearn なしの自前 AUC。採用するなら母艦で全行・既存の within_label_auc 実装で再計算し、macro 化すること。

## 4. 母艦が判断すること（選択肢と Cowork 側の推奨。決定は母艦）
D1. 09-21 までの abstract 差替に何を入れるか。推奨候補: A1 の tie 注記、A12 の b_j 定義、"Two mechanisms we can bound" 系の削除、0.780 の扱い（A12'）、Instacart の限定句。
D2. 09-26 freeze までの文言修正範囲。推奨候補: A9 ceiling 改名（"in-sample isotonic reference"）と Limitations 修正、A10 two-parts を Santander boosters に限定、A11 Lemma 1 の原因引用を外し Newton step 1文、A13 結論、A14 分割開示、A6 関連研究 2〜3 文（紙面相殺が必要）。
D3. MLP 診断の扱い。案: (a) main.tex 160 行を "fails to fit: training loss above per-label prior constants; logits additive in row effect + label bias; row effect anti-correlated with basket size sets the order (AUC 0.424; 0.495 without row mean)" に置換し、197 行 Recipe (1) の "AUC ≤ 0.5" 条件を削除して "fix the fit (e.g. prior-initialised output biases) before reaching for a weight" に、201 行 Conclusion に絶対水準（0.081 vs popularity 0.056, repeat-purchase 0.303）を添える。(b) 診断は Supp. のみ。(c) 触れない。新規 macro は numbers.json 経由。
D4. 追加実験の可否: 学内 Pod（永続ストレージ無し）で出力 bias を logit(prior) 初期化した unweighted MLP を1回（既存 fit 約25分相当）。AUC>0.5 なら原因を1文で確定できる。結果 JSON は必ず AW へ持ち帰る。E7（LightGBM 600 rounds, T*=200）と MLP seeds 42/43/44 は実施・反映済みで、それ以外の MLP 調整は repo・Drive・Downloads に痕跡無し。
D5. round 13 の P0-a/P0-b との統合順序と、再監査（round 14）を回すか。

## 5. 片付け（ユーザー確認済みではない。母艦で実施可否を判断）
- dev repo に Cowork が登録したロック付き worktree /tmp/e27: `git worktree unlock /tmp/e27; git worktree prune`
- C:\dev\odds-shift-slippage-dev\_review_bundle_r12.tar.gz（5.4MB、監査用の一時ファイル）削除可
- _diag_mlp_2026-09-15\ は .gitignore 外。commit するか docs/audits 配下へ移すかは母艦判断。
- 注意: 匿名 mirror（oddslip-anon-src）の手元 clone は DATA.md が CRLF 差分で modified。push 済み内容には影響なし。
