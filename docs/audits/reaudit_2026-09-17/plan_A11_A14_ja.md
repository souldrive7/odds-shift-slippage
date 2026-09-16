

---
---

# 再監査（2026-09-17）: 検証済みの最新情報に基づく監査の結果と再構築案 C″

## A11. 再監査の方法と、それまでの計画にあった誤り

**方法:**
1. 検証済みの事実表（scratchpad\reaudit\FACT_BASE_2026-09-16.md）と、計算を担った機械の台帳（provenance_inventory.md）を先に作った。
2. 読み取り専用の監査 5 体に、この 2 つを起点として監査させた。担当は B1 証拠と統計、B2 登録と来歴、B3 匿名性と arXiv 版との重なり、B4 IR 分野での新規性、B5 AC の視点とページ数・制約。
3. 反証役 3 体（R-A 登録、R-B 数値とビルド、R-C 匿名性）が、指摘を原本で反証しにいった。
4. 要点は私自身が git・JSON・公開ページで再確認した。

**それまでの計画（A0〜A10）にあった誤り（検証済み）:**
1. **ECIR 2027 の規定の誤引用。** 「同じタイトル・アブストを避ける」「数日前の arXiv 投稿は非推奨」は、Reproducibility と IR-for-Good の募集要項にある文言で、Full Paper の要項にはない。Full Paper の要項が定めるのは次のとおり。
   - arXiv 版があっても投稿してよい。
   - 自分の技術報告は引用せず、二重盲検を損なわないよう努める。
   - タイトルとアブストは論文の内容を代表していること（bidding に使われる）。
   - 付録もページ上限に含み、超過は desk reject。
2. **有病率 offset「88%」を主役にしていた。**
   - cap なしの Santander では、24 ラベル中 15 ラベルの offset が探索上限 40 に張り付いている。
   - offset は評価行を含むテスト行のスコアから決めている。
   - 配備プロトコルでの値も、抽出を変えた反復もない。
   - cap をかけると raw より悪くなる。
3. **A6 で配列の場所を逆に書いていた。** Instacart の twin の配列は AW にあり、EB にはない（EB は twin の配列を 1 つも持っていない）。
4. **「2 台で再現」「arXiv 期の結果を 2 台目で再計算」は記録と合わない。** twin 系の結果は AW だけで 2 回計算された。AW と EB の両方で計算されたのは、santander_tail_utility、santander_nonseparable_repair（旧版）、santander_whatif の 3 ファイルだけ。
5. **「9/2/0 の区間は登録前に計算した」は不正確。** 組ごとの区間は 73ef212（09-13）で作られたが、9/2/0 の集計が現れるのは 7b2aa13（09-16 06:23 JST）で、登録計画と T4/T6 の結果より後。MULAN の分割も 7b2aa13 が初出だが、S-P は 554e68c としている。
6. **A7.6 の行数は、足し合わせると 457 ではなく 429。**
7. **A7.3 のアブスト案はビルドが通らない。** `{\nNraw}` と書いた箇所と、エスケープされていない `%` があり、make_abstract.py が失敗する。
8. **「すべての cap で」は誤り。** cap ありの重み付き設定 15 のうち twin があるのは 11 で、XGB の選択 cap c=2 には twin がない。
9. **「cap ありでの損失の過大予測は Thm 1(b) と整合」は c=5 を説明できない。** c=5 では 2Tηc を超えるラベルがないのに、割合は 182%。

## A12. 検証済みの問題（反証パスを通過したもの）

### P0-S 投稿と匿名性（09-21 まで）
- **S1 EasyChair の現在の登録内容（09-14 版）が論文を代表していない（bidding 要件に反する）。**
  - タイトルに "Diagnosing and Repairing" が入っている。
  - アブストは arXiv 版と最長 29〜51 語が一致し、58〜63% の語が 4 語以上の一致区間に含まれる。
  - "odds-shift or class-weight slippage" を含む。
  - → 新しいタイトル・アブスト・キーワードに差し替える。
- **S2 本文の "(odds-shift)"（main.tex:59, 70）を削除する。** この語で検索すると、公開 GitHub（著者名・所属・ORCID 入り）が 1 位に出る。
- **S3 査読用 URL の "oddslip" を差し替えるか、09-21 までに決める。** 検索すると GitHub が 2 位に出る。4open の ID を変えると行長が変わる。パッケージ名 oddslip はミラーに残る。

### P0-T 論文に印字された誤り
- **T1** main.tex:219 は、Table S-P が「登録前に見た結果を探索的と表示し、逸脱を列挙している」と書くが、S-P はどちらもしていない。
- **T2** main.tex:164 の「60 ラウンドだから比較できない」は、自分たちの反例と矛盾する。
- **T3** main.tex:66 は Hu 2008 と Abdollahpouri 2017 を「逆人気度の重み付け」と誤って特徴付けている。XGBoost の文書も片方の分岐しか引いていない。
- **T4** supplement_extra.tex:141 の「Instacart の twin 実行はペアの配列をビット単位で再現」は誤り。実際に行ったのは、コピーした配列のハッシュ照合。
- **T5** supplement_extra.tex:315 は XGB-default を「no rule」と書くが、登録済みの読み方の規則（A–E）がある。
- **T6** main.tex:224 の "was never ahead" と「少数派」に範囲の限定がない。
  - 正しくは「cap ありで、区間で上回ったことがない」。
  - Instacart MLP では、較正後の重み付き 0.081 が twin 0.056 を 3 seed すべてで上回る（twin 自体は学習に失敗）。
  - 「少数派」は cap なしに限る。
- **T7** S-P の aca0c96 の行は P4 を "not run" と書くが、P4 の結果は報告済み。

### P1-R 登録の整合性
- **R1 T2:** 登録の帰結は「Instacart の割合を tie の注記付きでアブストに残す」。7b2aa13 で消え、逸脱記録がない。付録 255 は "main text" と言い換えている。
- **R2 T4:** "pays only where" を 7b2aa13 でアブストから削除したが、逸脱記録がない。Fig. 2 を差し替えるなら C20 も必要になる。
- **R3 T6:** 報告しているギャップの値は、登録前（73ef212）から numbers.tex にあった。テスト期間の raw の順位からも選択結果は予測できた。この事前情報を開示する。
- **R4 T4/T6:** スクリプトは結果と同じコミット（94eac34）で初めてコミットされた。
- **R5 twin 系の結果の登録状態:**
  - Santander の twin: コードが結果より先にあり、v0.4.1 で公開済み、登録はない。
  - Instacart・XGB の twin: 09-12 の日付入り計画に載っていたが、判定規則はない。
  - 組ごとの区間: 点推定を見た後に計算した。
  - 9/2/0 の集計: 結果を見た後に選んだ（登録後）。
  - → S-P を「Registered / Not registered（日付付き）/ Chosen after the results」の 3 区分にし、main.tex:219 を書き直す。
- **R6 T1:** 本文に lr 3e-4 の記述がない。Santander 側の T1 は「付録のみ」と登録したのに報告されていない。AUC トリガーの削除は分岐 (a) の処置なのに、記録上は (b)。
- **R7 G1a:** 登録した解釈文が印字されていない。現行アブストは +0.020 を "supported" の語なしで載せており、PREREG §1 に反する。
- **R8 G3a:** 本文は "inconclusive"、登録の文言は "indeterminate"。F2（Instacart）は登録されたが実行しておらず、そのことも開示していない。
- **R9 S-P の記載漏れ:** 6503ae2（C19 の追加）などの行がなく、MULAN 分割のコミットも誤っている。ミラーは計画ファイルと deviations.md を含めないので、査読者はハッシュを照合できない。
- **R10 機械の記述:**
  - "second machine" が AW・EB・大学ポッドの 3 台を指している。
  - 11 設定のうち 5 設定（Santander c=0.7/2、Instacart の全 cap）は、比較する 2 つの腕が別の機械で学習された。
  - Santander c=0.3/1/5 は両腕とも AW なので、付録の "twins on a second machine" は誤り。
  - REPRODUCE.md:112 の「1 台の CPU で計測」も誤り。
  - → 名前を中立に統一する（workstation A/B、university compute server）。
- **R11 P4:** 登録時に付けた「期待値は draws 0–2 を見て形成した」というラベルがない。見出しの 23% は 6 回の抽出の最大値 22.9% より大きい。「約 1/5」は抽出の範囲に結びつけて書く。

### P1-C 主張と物語
- **C1 有病率 offset は主役にしない。** 本文に残すなら注記を付ける。
- **C2 符号の反転は記述的な結果として書く。** Santander の cap あり 8/8 は過大予測、Instacart の c≤1 は過小予測、c=5 は Thm 1(b) では説明できない。
- **C3 「twin がある 11 設定」と範囲を限定する。** XGB の選択 cap には twin がない。
- **C4 較正器を揃えないと判定が逆転するのは Santander c=5 だけ。** LGBM と XGB の、互いに相関した 2 設定。「結果を見た後に選んだ比較」と明記する。
- **C5 再現の範囲を正確に書く。**
  - 抽出を 3 回変えて再現したのは cap なしの twin の先行だけ（Santander +0.030/+0.031/+0.028、Instacart +0.025/+0.026/+0.026）。
  - 公表したペアの値（+0.036 / +0.025）は、抽出での値の範囲外。
  - cap ありは各 1 run で、2 つの腕が別の機械で学習された設定を含む。
- **C6 Thm 1(a) は十分条件にすぎない。** Wang 2026 との並行性を定理の直後に書く。
- **C7 IR の枠組みを構造として入れる。**
  - RCut（Yang 2001）を起点にする。
  - Table 2 を、使う情報量で分類した梯子にする。
  - 「ラベル別マップ自体は新規ではない」という差分の 1 文を入れる。
  - 引用: Callan 1995、Montague & Aslam 2001、Nottelmann & Fuhr 2003、Si & Callan 2003、Yang 2001、Yan 2022、Bai 2023、Qaraei 2021（いずれも Crossref で確認済み）。
  - Wydmuch 2021 は G3a の根拠にしない。Schultheis 2022 は注意点としてだけ引く。
- **C8 回復割合は raw の twin が基準。** 同じ較正器で比べた差も並べて示す。
- **C9 identity fallback が popularity を下回るのは、ブースターでは LGBM（テスト分割）だけ。** MLP と WGB も下回る。
- **C10 P-TopFreq の 0.303 は、4 つの変種のうち評価行で選んだ最良値。** 素の P-TopFreq は 0.292。
- **C11 Instacart のスタッカーは equivalent だが、95% 区間は 0 未満。** C3 = −0.0069。
- **C12 arXiv 版との差を明確にする。**
  - 主張の中心を「比較プロトコルとその判定」に置く。
  - 新しい証拠を前面に出す。
  - arXiv 版の言い回しを避ける（導入の第 1 文は arXiv 版と 37 語が同一）。

### P1-B ビルド・ページ・日程
- **B1 アブストの書き方。** マクロは `$\nX$` か `\nX{}` で書き、`%` はエスケープする。英単語で書いた数は検査をすり抜けるので、該当する数もマクロにする。
- **B2 ページの範囲。** 使える量は 514–516 スロット、本文が p.12 で終わる範囲は (469, 515]。C″ は約 500 を目標にし、削る候補を 25 スロット以上と、足し戻す候補を用意する。
- **B3 相互参照とミラー。** derive_supplement.py:100 などの相互参照、エクスポーターのアンカーと ALLOW_FILES を直す。エクスポートは最終ビルドの後に行う。
- **B4 スキャナーのパターンを追加する。** `odds.?shift.slippage`、`oddslip`（PDF）、単独の `arXiv`（例外付き）、`first version`、`v0.4.x`。REPRODUCE.md:126/129/136/192 にある "arXiv Fig. 2" 系の記述も直す。
- **B5 verify_numbers.py の不具合（P2）。** ALLOW を結合するときに set を使うので結果が実行ごとに変わり、部分文字列による例外判定も広すぎる。

### 消せない残存リスク（受け入れる）
- 公開済み v0.4.1 タグに残る ECIR 原稿と README の行。
- ECIR に触れたコミット件名。
- Zenodo の zip。
- GitHub README の著者情報と、トピック語で検索すると GitHub に到達すること。
- パッケージ名 oddslip。
- cap ありの比較が各 1 run であること。
- 結合ランカーとの比較がないこと。

## A13. 再構築案 C″（A7 の C′ を、A11・A12 に合わせて置き換えたもの。承認対象）

### A13.1 主張の中心と筋
- **主張の中心:** 重みを残すかどうかは、同じ cap・同じ較正器の twin と比べて決めなければならない。そう比べると、重み付きモデルは区間で上回らなかった。cap なしでは、較正後の twin の先行が抽出 3 回すべてで再現した。
- **測定器:** 符号付き分解。約束項は訓練前に計算でき、符号は領域によって変わる（記述的な結果）。
- **理論:**
  - Thm 1(a) は十分条件で、Wang 2026 と並行する。
  - Thm 1(b) はステップ予算、Thm 1(c) は人気順。
  - Prop. 2 は separable な写像の限界、Prop. 3 は dead-label の規則。
- **登録した検定:** 登録どおりの文言で報告する。T1–T6、G1a（supported / equivalent）、G3a（indeterminate）、XGB-default（reading D）、P4（範囲）。
- **MULAN:** 探索的な外部再現（8/55、学習器に依存）。分割が 1 回だけであることを開示する。
- **IR:** RCut と結果統合の系譜に位置づける。正規化を揃えて比べるのは、fusion 実験の作法と同じ。

### A13.2 タイトル（D1）
1. **推奨:** When Weighted Odds Fail: Measuring Class-Weight Slippage in One-vs-Rest Top-K Ranking（grill の第 2 案）。
2. **代替:** 比較プロトコルを前に出す案（例: When Weighted Odds Fail: Judging Class Weights against Matched Twins in One-vs-Rest Top-K Ranking）。

トピック語で検索すると、どちらのタイトルでも GitHub に到達する（B3、R-C）。したがってタイトルは内容で選ぶ。

### A13.3 アブスト草案
257 語。arXiv 版との重なりを計測済み（4 語以上の一致 0 件、最長一致 3 語）。実装時はマクロ・`\%`・`$\ln w_j$` を使い、約 240 語に詰める。

> A one-vs-rest top-K recommender merges scores fitted label by label, so its lists depend on how those scores compare across labels. Up-weighting each label's positives distorts that scale at training time, on Elkan's promise of a log-odds offset ln w_j that serving can subtract. Against unweighted twins that match each weighted LightGBM, XGBoost or MLP ranker in everything but w_j, on Santander product-recommendation and Instacart next-basket data, we call the signed difference between the cost the promise predicts and the cost the trained ranker pays class-weight slippage. In the uncapped Santander stress case the weighted ranker's MAP@7 falls to [\nSraw] against its twin's [\nNraw], and the promised offset predicts only about a fifth of the drop ([\nIoddsShare]% on Instacart, where tied scores set the depth); with leaf steps capped, every Santander setting loses less than predicted. Subtracting ln w_j recovers [\nelkanShare]% of the uncapped drop, whereas isotonic calibration per label recovers [\ndepSrepairShare]% when fitted on validation data, provided that labels with no calibration positives fall back to their training prevalence. Keeping a weight must be judged against a twin with the same cap and calibrator: calibrated against a raw twin, the weight looks better at the largest Santander cap, but under matched cap and calibrator it was ahead beyond its interval in none of [\nnTwinCompare] settings (three model-dataset pairs, one run each; the twin was ahead by [\nScapSelTwinGapPoint] and [\nIScapSelTwinGapPoint] at the validation-selected Santander and Instacart caps), and the calibrated uncapped twin led in every train-row draw. Across [\nnMulan] public multi-label datasets under [\nnLearners] learners, failures recur but remain learner- and dataset-dependent.

**grill のブロックとの対応:**
| grill のブロック | 扱い |
|---|---|
| ① stress case | 保持 |
| ② 約 1/5 | 保持（P4 の登録どおり） |
| ③ 5% / 97% / 96% | 96% だけ残す。配備プロトコルの値なので注記が要らない。97% は本文へ（D2） |
| ④ +0.015 / +0.036 | 保持。XGB には twin がないことを明記 |
| ⑤ 9/2/0 | 「区間で上回ったことがない（入れ子、各 1 run）」に変更。9/2 の内訳は Table 1 と Fig. 2 へ（D2） |
| MULAN の 1 文 | 保持 |
| T2 の登録 | Instacart の割合を tie の注記付きで戻す（D9） |
| スタッカー・定理の文・共通重み・ライブラリ | 本文へ（D2） |

### A13.4 Table 1
RQ の番号は節の順にする。grill の番号との対応は脚注に書く（D5）。

| RQ | 答え |
|---|---|
| RQ1 約束シフトは損失をどれだけ予測し、どんな符号の残差が残るか | cap なしのブースターは約束より大きく失う（\noddsShare% / \nIoddsShare%。Santander は \nnOddsShareDraws 回の抽出で約 1/5）。cap ありの Santander は約束より少なく失う。符号は一定しない（記述的） |
| RQ2 配信時の正規化は何を戻すか | ln w_j の減算は少ない（\nelkanShare%）。per-label isotonic は、明示的な prior fallback があれば大半を戻す（\nrepairShare%）。保存値のタイと dead label が、あらゆるラベル別マップの上限を決める（Prop. 2–3） |
| RQ3 ln w_j の減算で順序はいつ戻るか | 行ごとに一定の残差があれば十分（Thm 1(a)、Wang 2026 参照）。cap ありでは最大の cap でだけ役立った |
| RQ4 重みを残すのはいつか | 同じ cap・同じ較正器の twin に配備指標で勝つときだけ（推奨。比較はテスト分割で行った）。twin がある \nnTwinCompare 設定で、区間で上回った例はない |

### A13.5 図表
- **Fig. 1:** 滝グラフのラベルを付け替え、符号付きにする。ECIR 用の分岐だけを変更する。
- **Table 2:** 使う情報量の順に並べた梯子にする。
  - raw の twin を基準にした割合と、同じ較正器での差を並べる。
  - 有病率 offset の行には注記を付ける。
  - Instacart MLP の列は付録へ移し、付録 159/215/218/253 も直す。
- **Fig. 2:** 案 B と案 C の下書きを比べて決める（停止条件 5）。
  - C の行: twin がある 11 設定と、「cap なし・抽出 3 回」の組。
  - C の印: raw 対 raw、同じ較正器、較正器の不一致（Santander c=5 は「結果を見た後に選んだ比較」と注記）。
  - C を採るなら、T4 の図は付録へ移し、C20 を先に記録する。
- **Fig. 3:** 軸ラベルの重なりを直す（ECIR 用の分岐だけ）。開示を追加する: データセットごとに、訓練行と較正行の分割を seed 42 で 1 回だけ行ったこと。

### A13.6 節構成と行数の予算
本文 約 455 行 ＋ オーバーヘッド 45 ≈ 500 スロット。本文が p.12 で終わる範囲は (469, 515]。

| 節 | 内容 | 行 |
|---|---|---|
| p.1 | アブスト（導入が 8–10 行入る） | — |
| §1 Introduction | RCut と結果統合の系譜、文書の 2 分岐、twin と定義、RQ、差分とスコープ | 38 |
| Table 1 ＋ 貢献 | — | 12 ＋ 10 |
| §2 The promise, the instrument, the theory | 記法、Prop. 1 / Cor. 1、Eq. 1、twin の役割と登録状態、Thm 1 ＋ Wang、Prop. 2–3 | 76 |
| §3 RQ1 | stress case と T2 の注記、cap ありでの符号、割合 ≠ 修復可能性、Instacart の位置づけ | 50 ＋ Fig. 1 22 |
| §4 RQ2 | 梯子、dead-label、スタッカー 2–3 文（登録どおりの文言）、P@7 の伸びしろ | 28 ＋ Table 2 22 |
| §5 RQ3 ＋ RQ4 | cap、Fig. 2、11 設定の判定（記述的・入れ子・各 1 run）、較正器の不一致（事後）、T6（事前情報を開示）、抽出 3 回での再現、ノイズの目安、G3a indeterminate、共通重み | 48 ＋ Fig. 2 22 |
| §6 公開ベンチマーク（探索的） | — | 12 ＋ Fig. 3 20 |
| §7 Related Work | IR の系譜 | 36 |
| §8 Discussion | 手順、スコープ文、Limitations | 40 |
| §9 Conclusion | — | 6 |

**削る候補（25 スロット以上）:**
- Thm 1 のスケッチを S9 へ（−8）
- Table 2 の AUC 行と repeat-purchase 行（−4）
- Fig. 1・Fig. 3 のキャプション（−6）
- XGB-default の数値（−3）
- T2 の詳細（−3）
- P@7 / NDCG を 1 行に（−3）

**足し戻す候補:** 97% の一節、MULAN 84/25（探索的）、T1 の 1 文、ノイズの目安。

### A13.7 承認単位と順序（B5 が修正した日程）
| 日付 | 単位 | 内容 |
|---|---|---|
| 09-17〜18 | U0 決定 | D1〜D12 |
| 09-17〜18 | U1 文章以外 | `_z` 修正、Fig. 3（ECIR）、C20・C21・C22 と S-P の行と 3 区分キャプション、機械名の方針、アブスト用マクロ（assert 付き）、Fig. 2 B/C の下書き（スクラッチパッド） |
| 09-19 | U2 = P1-T | タイトル、アブスト、キーワード、Table 1、main.tex:66/164/219 の修正。ビルドとアブストの 4-gram 重なり検査 |
| 09-20 | — | アブストの主張を JSON と再照合して固定 |
| 09-21 | — | EasyChair に貼り付け（最終として扱う）。slug を決める |
| 09-22 | U3 削減 | 削減を先に行い、相互参照（derive_supplement / supplement_extra）を同じコミットで直す |
| 09-23 | U4 追加 | §1–§5、Table 2、Fig. 2（決定案）、REPRODUCE の行 |
| 09-24 | U5 | すべての再集計マクロ。G3a F2 を「未実行」と開示するか（D12） |
| 09-25 | U6 | Related Work と bib、Discussion、Limitations、Conclusion |
| 09-26 | — | 数値の凍結 |
| 09-27 | U7 | 用語の移行（README とミラーのアンカー、パッケージの文言）、スキャナーのパターン、エクスポートの予行 |
| 09-28 | — | 読める稿 |
| 09-29 | — | 指導教員 |
| 09-30 | — | 第 16 ラウンド（ECIR 目線。事実表を起点にする） |
| 10-01 | — | エクスポートの予行 |
| 10-02 | — | 最終ビルド → エクスポート → 4open 更新 → ログアウト状態で確認 |
| 10-03 | — | アップロード |

**各単位で行う検証:** make_ecir.sh、check_result_provenance、build_primary_arrays --check、エクスポートの予行、CRLF の確認、pytest（ライブラリに触れた場合）。

manifest は別のターンで再生成する。push は dev にだけ行う。

## A14. ECIR 目線の最終査読（C″ を実行したと仮定）

| 評価軸 | 現状 | grill そのまま | C′（修正前） | C″ |
|---|---|---|---|---|
| 関連性 | 2.5 | 3 | 3.5 | 3.5–4 |
| 新規性 | 2.5 | 2.5 | 3 | 3 |
| 健全性 | 2.5 | 3 | 3 | 3.5 |
| 実験の質 | 3 | 3 | 3 | 3 |
| 意義 | 2 | 2.5 | 2.5–3 | 3 |
| 明確さ | 2 | 3 | 3 | 3.5 |
| 再現性 | 4.5 | 4.5 | 4.5 | 4.5 |
| P(accept) | 15–22% | 20–27% | 22–30% | **27–35%** |

- **残る最も強い却下理由:** 「実務上の結論は『同じ条件のアブレーションで比べよ』にすぎない。cap ありの差は各 1 run で小さく（+0.015 / +0.036、c=5 は区別できない）、データは 2 セット、結合ランカーとの比較もない。文書も既に注意を促している。」
- **C″ での答え:**
  1. 揃えずに比べると（raw の twin、別の cap）判定を誤ることを、実データで示す。
  2. cap なしでの twin の先行は、抽出 3 回 × 2 データですべて再現した。
  3. ライブラリ文書の 2 つの分岐の間に、ラベルをまたぐ top-K が抜け落ちることを示す。
  4. 登録どおりの文言で報告し、登録状態を正直に開示する。
- **受け入れる残余リスク:** 各 1 run、結合ランカーなし、公開 arXiv 版からトピック検索で著者に到達できること。
