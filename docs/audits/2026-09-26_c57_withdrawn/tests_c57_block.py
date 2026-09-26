

# C57 (2026-09-26): PREREG_v5 (b), Instacart's weighted arm from the default start, cancelled before it was run ----------

IC_V4 = "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm "


@pytest.fixture(scope="module")
def c57_cases(templates, tmp_path_factory):
    """v6_same and v6_diff as they will be run: bookmarks, the milder weight and N0, and a W0-only Instacart analysis."""
    work = tmp_path_factory.mktemp("fxd_c57")
    out = {}
    for case in ("v6_same_c57", "v6_diff_c57"):
        fd.write_inputs(fd.mock_results(case, work, templates), work / case / "inputs")
        loaded, inputs = fd.load_results(work / case / "inputs", {})
        v6, v6_inputs = fd.load_v6(work / case / "inputs", {})
        rec = fd.render(loaded, inputs | v6_inputs, work / case, figures=False, v6=v6)
        out[case] = {"dir": work / case, "record": rec, "s": rec["sentences"]}
    return out


def test_c57_layout_falls_back_to_prereg_v4s_instacart_cell(c57_cases):
    for case, c in c57_cases.items():
        rec, s = c["record"], c["s"]
        # bookmarks stays (PREREG_v5 (a)); Instacart holds W0 only; the arm is recorded as not run
        assert rec["prereg_v5"] == {"plan": fd.PLAN_V5, "settings": [*(x.key for x in fd.SETTINGS), "mulan_bookmarks"], "instacart_arms": ["w0"]}, case
        assert rec["instacart_default_start"] == fd.C57_NOT_RUN
        # PREREG_v4 section 6's Instacart sentence in C45's forms, never PREREG_v5's two-start form, never "incomplete"
        assert s[C + "Ic"] == IC_V4 + "led its twin in every draw."
        assert s[C + "RareIcLead"] == "On rare-tercile recall@7 on " + IC_V4[3:] + "led its twin in every draw."
        assert not any(k.startswith("IcW") and not k.startswith("IcWzero") for k in s) and "from the default start" not in s[C + "Ic"]
        # the verdict decides Instacart from the weighted prior only; C53's default-start clause runs over the seven factorial settings
        assert rec["keep_verdict"]["verdicts"]["instacart"] == {"w0": "kept"}
        assert s["KeepVerdict"] == KEEP_HEAD + DEF + "keeps the twin in every setting" + PRI + "keeps the weight on Instacart and the twin elsewhere."
        # the kept column: an en dash in Instacart's default-start slot; both default-start category columns dashed
        cat = (c["dir"] / "tab_factorial_categories_body.tex").read_text(encoding="utf-8")
        assert r"Instacart & \mbox{--} & \mbox{--} & \multicolumn{2}{c}{fixed cell: R2 / R2} & {\scriptsize \mbox{--}/W0} & \mbox{--} \\" in cat
        assert "not run, C57" in fd.KEPT_COMMENT and fd.KEPT_COMMENT in cat
        body = (c["dir"] / "tab_factorial_body.tex").read_text(encoding="utf-8")
        assert r"Instacart & fixed & \mbox{--} & \mbox{--} & R2" in body and r"{\scriptsize \mbox{--}/W0} \\" in body


def test_c57_instacart_never_meets_the_second_start_sentences_condition(c57_cases):
    # v6_same_c57: W0 leads its twin and N0 on Instacart (R2), no factorial W0 is P; with W, C51 (2) printed the
    # second sentence (test_v6_mocks_same_verdicts_and_n0_r2); without it, Instacart has no default-start comparison
    s = c57_cases["v6_same_c57"]["s"]
    assert s["InterpStart"] == "From its weighted prior the weight led its twin on Instacart; on Instacart it led a twin also started at that prior in every draw."
    assert fd.INTERP_START_DEPENDS not in s["AbstractInterp"]
    # a factorial P setting whose W at B* is H still prints it (Santander LightGBM), with Instacart in the P list
    cells = _v6_cells(spec={("santander_lgbm", "w0", "Bstar", "map"): "R2", ("instacart", "w0", "fixed", "map"): "R2"}, n0="R3")
    assert fd.sentences(cells)["InterpStart"] == ("From its weighted prior the weight led its twin on Santander LightGBM and Instacart; on Instacart it stayed "
                                                  "within the margin of a twin also started at that prior in every draw. " + fd.INTERP_START_DEPENDS)
    # N0 cannot stand in for the missing default-start comparison, whatever its category
    for n0 in ("R2", "R1", "R3", "incomplete", None):
        st = fd.sentences(_v6_cells(spec={("instacart", "w0", "fixed", "map"): "R2"}, n0=n0))["InterpStart"]
        assert not st.endswith(fd.INTERP_START_DEPENDS), n0


def test_c57_default_start_clause_runs_over_the_factorial_settings():
    # the weight kept from the default start in all seven factorial settings: "in every setting" means those seven
    # (C53: the settings with a comparison from that start); Instacart appears only in the weighted-prior clause
    seven = (*(s.key for s in fd.SETTINGS), "mulan_bookmarks")
    spec = {(k, "w", "Bstar", m): "R2" for k in seven for m in fd.METRIC_KEYS} | {("instacart", "w0", "fixed", "*"): "R2"}
    cells = _grid(spec, bookmarks=True)
    assert fd.keep_verdicts(cells, fd.layout_of_cells(cells))["instacart"] == {"w0": "kept"}
    assert _keep(spec, bookmarks=True) == DEF + "keeps the weight in every setting" + PRI + "keeps the weight on Instacart and the twin elsewhere."
    # an undecided Instacart W0 is named in the weighted-prior clause only
    assert _keep({("instacart", "w0", "fixed", "map"): "incomplete"}, bookmarks=True) == (
        DEF + "keeps the twin in every setting" + PRI + "keeps the twin on both Santander learners and the five benchmarks, and it is undecided on Instacart.")


def test_c57_refuses_instacart_w(c57_cases, cases, tmp_path):
    # the command line never shows Instacart's W, not even as incomplete
    with pytest.raises(SystemExit):
        fd.main(["--in", str(c57_cases["v6_same_c57"]["dir"] / "inputs"), "--out", str(tmp_path / "flag"), "--no-figures", "--with-instacart-w"])
    assert not (tmp_path / "flag" / "factorial_display.json").exists()
    # a real (not synthetic) Instacart analysis that holds arm w is refused; the synthetic PREREG_v5 mocks still load
    src = cases["hybrid"]["dir"] / "inputs"
    real = tmp_path / "real"
    shutil.copytree(src, real)
    ic = json.loads((real / "instacart_factorial.json").read_text(encoding="utf-8"))
    assert "w" in ic["summaries"]["fixed"] and ic.pop("synthetic_mock") is True
    (real / "instacart_factorial.json").write_text(json.dumps(ic), encoding="utf-8")
    loaded, _ = fd.load_results(real, {})
    with pytest.raises(SystemExit, match="C57"):
        fd.collect(loaded)
    assert fd.layout_of(fd.load_results(src, {})[0]).ic_arms == ("w", "w0")
    # a W0-only real analysis (PREREG_v4's, as run) loads as before
    ic0 = json.loads((c57_cases["v6_diff_c57"]["dir"] / "inputs" / "instacart_factorial.json").read_text(encoding="utf-8"))
    ic0.pop("synthetic_mock")
    assert fd.layout_of({"instacart": ic0}).ic_arms == ("w0",)


@pytest.mark.parametrize("case", ["v6_same_c57", "v6_diff_c57"])
def test_c57_verdict_matrix_and_figure_build(c57_cases, case, tmp_path):
    pytest.importorskip("matplotlib")
    cells = _all_cells(c57_cases[case]["dir"] / "inputs")
    lay = fd.layout_of_cells(cells)
    ic = dict(fd.verdict_rows(cells, lay))[fd.IC_LABEL]
    assert set(ic) == {("w0", "B60", m) for m in fd.METRIC_KEYS}  # the default-start half of the row prints "none"
    w, h = fd.draw_verdicts(cells, tmp_path, fd.keep_verdicts(cells, lay), fd.mild_verdicts(cells))
    assert abs(w - 12.2) < 0.05 and 4.5 <= h <= 6.0
    assert fd.ic_arm_in(("w", "B60"), lay) is None and fd.ic_arm_in(fd.INSTACART_PANEL, lay) == "w0"
    fd.draw_figure(cells, tmp_path, "fig_factorial_map_ecir", ("map",))
    assert (tmp_path / "fig_factorial_map_ecir.pdf").stat().st_size > 5000
