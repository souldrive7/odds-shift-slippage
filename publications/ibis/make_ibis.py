"""IBIS 2026 discussion-track one-page summary (Japanese), rendered from the generated macros.

Every result number comes from ../shared/figures/numbers.json (the arXiv v1 macros; nothing hand-typed), the two
figures are the shared arXiv figures, and the page is written as HTML and printed to A4 with the system browser
(Playwright, Edge channel). Usage:  python publications/ibis/make_ibis.py   -> ibis2026_summary.{html,pdf,png}
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "shared"
FIG = SHARED / "figures"
N = json.load(open(FIG / "numbers.json", encoding="utf-8"))

TITLE = "オッズシフトの滑り：ラベル別クラス重みが top-K 推薦順位を崩す条件と較正による修復"
AUTHOR = "Akifumi Goto（滋賀大学）"
CODE_URL = "https://github.com/souldrive7/odds-shift-slippage"


def n(key: str) -> str:
    v = str(N[key])
    return v.replace("\\,", "").replace("~", " ")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<title>IBIS 2026 発表概要</title>
<style>
@page { size: A4; margin: 11mm 14mm 10mm 14mm; }
html, body { margin: 0; padding: 0; }
body { font-family: "Yu Gothic Medium", "Yu Gothic", "Meiryo", "Noto Sans CJK JP", sans-serif; font-size: 9.0pt; line-height: 1.30; color: #111; }
h1 { font-size: 12.3pt; margin: 0 0 2pt 0; line-height: 1.3; letter-spacing: 0.01em; }
.auth { font-size: 9.5pt; margin: 0 0 4pt 0; color: #333; }
.abs { border-left: 3px solid #0072B2; padding: 2pt 7pt; margin: 0 0 5pt 0; background: #f3f7fb; }
.abs b { color: #0072B2; }
h2 { font-size: 10pt; margin: 4pt 0 2pt 0; color: #0072B2; border-bottom: 1px solid #b8cfe4; padding-bottom: 1pt; }
p { margin: 0 0 3pt 0; text-align: justify; }
.row { display: flex; gap: 8pt; align-items: flex-start; }
.col { flex: 1 1 0; min-width: 0; }
figure { margin: 2pt 0 0 0; }
figure img { width: 100%; display: block; }
figcaption { font-size: 7.6pt; color: #333; line-height: 1.35; margin-top: 1pt; }
table { border-collapse: collapse; font-size: 8.2pt; width: 100%; margin: 2pt 0 2pt 0; }
th, td { padding: 1.2pt 4pt; text-align: right; white-space: nowrap; }
th { border-bottom: 1px solid #333; font-weight: normal; }
td:first-child, th:first-child { text-align: left; }
tr.hd td { border-top: 1px solid #333; }
tr.last td { border-bottom: 1px solid #333; }
td.acc { font-weight: bold; color: #D55E00; }
td.bad { color: #D55E00; }
ol { margin: 0 0 0 16pt; padding: 0; }
ol li { margin: 0 0 1pt 0; }
.foot { font-size: 7.8pt; color: #444; margin-top: 3pt; border-top: 1px solid #ccc; padding-top: 2pt; }
.k { font-family: "Cambria Math", "Times New Roman", serif; }
</style></head><body>

<h1>{{TITLE}}</h1>
<p class="auth">{{AUTHOR}}</p>

<div class="abs"><b>概要</b>　多ラベル top-K 推薦では、ラベル別正例重みが one-vs-rest のラベル間尺度を崩す。重みが約束するシフトと実現されたシフトの差を「オッズシフトの滑り」と定式化し、逆変換はシフトが実現され飽和が無い時だけ効く。Santander の MAP@7 は無重み {{Nraw}} から重み付き {{Sraw}} へ落ち、逆変換後も {{Selkan}} だが、ラベル別等調回帰で {{SplIsoPrior}} へ戻る。MULAN {{nMulan}} データ × {{nLearners}} 学習器で再現する。</div>

<h2>1. 定式化：オッズシフトとその滑り</h2>
<p>ラベル <span class="k">j</span> の正例に重み <span class="k">w<sub>j</sub></span> を掛けた損失の最小化点は、Elkan の恒等式により対数オッズを <span class="k">ln w<sub>j</sub></span> だけシフトさせた確率である。ラベルごとに異なるシフトはラベル間の順序、すなわち precision@K の Bayes 最適解である周辺確率の順序を壊す（textbook odds shift）。有限の学習器が実際に実現するシフト <span class="k">b<sub>j</sub></span> はこれと一致せず、その差を<b>オッズシフトの滑り</b>と呼ぶ。重み付きモデルの top-K 損失は「理想シフトが説明する部分」と「滑り」に分解でき（図 1）、滑りはラベル別単調写像で回復できる部分と同点残差に分かれる。</p>

<h2>2. 主結果：Santander（{{nLabels}} 商品）と Instacart（{{InLabels}} 商品）の matched pair</h2>
<div class="row">
<div class="col">
<p>同一スクリプト・同一設定の LightGBM one-vs-rest を重みの有無だけ変えて学習する（表 1）。理想シフトが説明する損失は Santander で {{oddsShare}}%、Instacart で {{IoddsShare}}% にすぎず、残りは滑りである。解析的逆変換はほとんど戻さず、共有の較正写像も戻さない。ラベル別等調回帰に「較正陽性のないラベルは事前確率へ」という明示的なフォールバックを付けると、Santander では天井 {{Sceil}} に対して {{SplIsoPrior}}、Instacart では無重みモデルを上回る {{ISplIsoPrior}} に達する。恒等写像でのフォールバックは {{SplIsoId}} にとどまり、フォールバックの選択が死にラベルの「乗っ取り」と「修復」を分ける。</p>
<table>
<tr><th>MAP@7（test-split 30/70）</th><th>Santander</th><th>Instacart</th></tr>
<tr class="hd"><td>人気度（学習期間の出現率）</td><td>{{popMAP}}</td><td>{{IpopMAP}}</td></tr>
<tr><td>無重み N（raw）</td><td>{{Nraw}}</td><td>{{INraw}}</td></tr>
<tr><td>重み付き S（raw）</td><td class="bad">{{Sraw}}</td><td class="bad">{{ISraw}}</td></tr>
<tr><td>S ＋ 解析的逆変換（既知の <span class="k">w<sub>j</sub></span>）</td><td>{{Selkan}}</td><td>{{ISelkanAll}}</td></tr>
<tr><td>S ＋ ラベル別等調回帰（恒等フォールバック）</td><td>{{SplIsoId}}</td><td>—</td></tr>
<tr><td>S ＋ ラベル別等調回帰（事前確率フォールバック）</td><td class="acc">{{SplIsoPrior}}</td><td class="acc">{{ISplIsoPrior}}</td></tr>
<tr><td>S の飽和セル（確率が厳密に 1.0）</td><td>{{SsatOne}}%</td><td>{{ISsatOne}}%</td></tr>
<tr class="last"><td>理想シフトが説明する損失の割合</td><td>{{oddsShare}}%</td><td>{{IoddsShare}}%</td></tr>
</table>
</div>
<div class="col" style="flex: 0 0 41%;">
<figure><img src="../shared/figures/fig1a_decomposition_ecir.png" alt="loss decomposition">
<figcaption><b>図 1</b>　重み付きモデルの top-K 損失の分解。理想シフト（左）は損失の一部しか説明せず、残りが滑り。修復段（太字）はラベル別等調回帰＋事前確率フォールバック。目盛りは人気度（Santander）と個人購買頻度 P-TopFreq（Instacart）。</figcaption></figure>
</div>
</div>

<h2>3. 機構：ステップ予算と飽和</h2>
<p>勾配ブースティングでは葉ステップの上限 <span class="k">c</span>（<span class="k">max_delta_step</span>）の下で、<span class="k">T</span> 本の木と学習率 <span class="k">η</span> が実現できるシフトは <span class="k">Tηc</span> を超えない（命題 2）。上限付きの重み付きモデルは <span class="k">ln w<sub>j</sub></span> の一部しか実現せず、同じ上限を付けた無重みの双子と較正後に並ぶ（<span class="k">c</span> = 5 で {{SmdsFiveplIsoPrior}} 対 {{SmdsFiveNplIsoPrior}}）：得られた改善は重みではなく上限のものである。上限が無いと重み付きモデルは確率 1.0 に飽和し、飽和セルはラベル内で同点となる。同点は分離可能な写像では並べ替えられず、逆変換が有効なのは「シフトが実現され、かつ飽和が無い」領域に限られる。飽和のない MLP の pair では逆変換が損失の大半を戻す（Santander で {{ModdsShare}}%、Instacart で {{IModdsShare}}%）。</p>

<h2>4. 公開データでの再現：MULAN {{nMulan}} データ × {{nLearners}} 学習器</h2>
<div class="row">
<div class="col" style="flex: 0 0 45%;">
<figure><img src="../shared/figures/fig3_mulan_collapse_ecir.png" alt="MULAN collapse">
<figcaption><b>図 2</b>　{{nMulan}} データ（行）× {{nLearners}} 学習器（列）の MAP@K。青：無重み、橙：<span class="k">w = n<sub>−</sub>/n<sub>+</sub></span>、白丸：ラベル別等調回帰＋事前確率フォールバック後、灰目盛：人気度。網掛けは無重みの半分未満に崩れた {{nCollapseCells}}/{{nDoseCells}} セル。</figcaption></figure>
</div>
<div class="col">
<p>推奨重み <span class="k">w = n<sub>−</sub>/n<sub>+</sub></span> はラベルが少ない間は無害か軽微な害にとどまり、ラベルが多いデータで順位を崩す（{{nDoseCells}} セル中 {{nCollapseCells}} セルで無重みの半分未満）。既定の LightGBM で delicious は {{delRawWone}} → {{delRawWr}}、Corel5k は {{corelRawWone}} → {{corelRawWr}} と人気度を下回るまで落ちるが、ラベル別等調回帰＋事前確率フォールバックは {{delPlIsoPriorWr}} と {{corelPlIsoPriorWr}} へ戻す（無重みモデルを同じ較正器にかけた値以上）。共有写像は {{delPooledWr}} と {{corelPooledWr}} にとどまる。</p>
<h2 style="margin-top:4pt;">5. レシピ</h2>
<ol>
<li>周辺確率は無重みの proper loss で推定する。最適化に重みが要るなら全ラベル共通の重み（順位に中立）。</li>
<li>ラベル別の重みを残すなら、葉ステップに上限を付けるか生のマージンを保持する。</li>
<li>較正は学習期間内の保留分割で行う。</li>
<li>較正陽性のないラベルは恒等写像ではなく事前確率へ送る。</li>
<li>ラベル別か共有か、較正するか否かは較正分割内の交差検証で選ぶ。</li>
</ol>
</div>
</div>

<p class="foot">プレプリント：arXiv（投稿済み、ID 付与待ち）。コード・全結果ファイル・補足資料：<span class="k">{{CODE_URL}}</span>。数値はすべて公開結果ファイルから生成。</p>
</body></html>
"""


def main() -> None:
    html = TEMPLATE.replace("{{TITLE}}", TITLE).replace("{{AUTHOR}}", AUTHOR).replace("{{CODE_URL}}", CODE_URL)
    keys = set(re.findall(r"\{\{(\w+)\}\}", html))
    missing = [k for k in keys if k not in N]
    assert not missing, f"macros not in numbers.json: {missing}"
    for k in keys:
        html = html.replace("{{" + k + "}}", n(k))
    out_html = HERE / "ibis2026_summary.html"
    out_html.write_text(html, encoding="utf-8", newline="\n")
    print("wrote", out_html)
    if "--no-pdf" in sys.argv:
        return
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="msedge")
        page = browser.new_page()
        page.goto(out_html.as_uri())
        page.wait_for_load_state("networkidle")
        page.emulate_media(media="print")
        page.pdf(path=str(HERE / "ibis2026_summary.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
        page.set_viewport_size({"width": 794, "height": 1123})
        page.screenshot(path=str(HERE / "ibis2026_summary.png"), full_page=True)
        browser.close()
    print("wrote", HERE / "ibis2026_summary.pdf")


if __name__ == "__main__":
    main()
