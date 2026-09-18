"""Names that several scripts must agree on (added 2026-09-19 after two silent mismatches).

1. The per-setting result file of the selected-cap replication: capsel_draws.py (via the runbook), the figure,
   fill_case_sentences.py and make_tables.py must read and write the same file names.
2. The paper title: the printed title, the PDF metadata title, the EasyChair title and the title the anonymous
   mirror writes into its README must be the same text.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_capsel_result_file_names_agree():
    settings = {"santander_lgbm", "santander_xgb", "instacart"}
    expected = {f"{s}_capsel_draws.json" for s in settings}
    fig = set(re.findall(r'"([a-z_]+_capsel_draws\.json)"', _read("publications/shared/make_fig_capsel.py")))
    runbook = set(re.findall(r"canonical/([a-z_]+_capsel_draws\.json)", _read("docs/ecir_capsel_analysis_runbook.md")))
    fill = set(re.findall(r'\("([a-z_]+)", "[A-Za-z]+", "[^"]+"\)', _read("code/fill_case_sentences.py")))
    tables = re.search(r"CAPSEL = \{([^}]*)\}", _read("publications/shared/make_tables.py")).group(1)
    assert fig == expected, fig
    assert runbook == expected, runbook
    assert fill == settings, fill
    assert set(re.findall(r'"([a-z_]+)":', tables)) == settings
    assert "santander_capsel_draws.json" not in _read("code/capsel_draws.py")


def test_titles_agree():
    tex = _read("publications/ecir/main.tex")
    printed = re.search(r"\\title\{(.+)\}", tex).group(1).replace("$K$", "K")
    pdftitle = re.search(r"pdftitle=\{(.+?)\}\}", tex).group(1)
    easychair = _read("publications/ecir/submission/title.txt").strip()
    mirror = re.search(r'"> \*\*(When Weighted Odds Fail.+?)\*\*\\n"', _read("scripts/export_anonymous_mirror.py")).group(1)
    assert printed == pdftitle == easychair == mirror, (printed, pdftitle, easychair, mirror)
