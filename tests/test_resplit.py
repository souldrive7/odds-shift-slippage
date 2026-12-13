"""PREREG_v16 (a1): 5x2 cross-validation re-partitioned replicates on the four benchmarks (code before the plan).

Synthetic data only: the split (disjointness, sizes, determinism with the seed), the selection inside each replicate, the
aggregation over replicates (categorize's rule, the 5x2cv F statistic against a hand computation), the pilot gate's
comparison, the command-line guards and the macro writer.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(ROOT / "scripts"))
import factorial_analysis as fa  # noqa: E402
import make_resplit_display as disp  # noqa: E402
import mulan_factorial as mf  # noqa: E402
import mulan_resplit as mr  # noqa: E402
import resplit_analysis as ra  # noqa: E402
from capsel_draws import categorize  # noqa: E402

CKPT = [60, 120, 180, 240]  # reaches every planted cell of factorial_analysis's synthetic arrays


# ---- the split ---------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("n", [7, 10, 1702, 5000, 7395])
def test_halves_disjoint_sized_and_seeded(n: int) -> None:
    for r in range(mr.N_PAIRS):
        a, b = mr.resplit_halves(n, r)
        assert len(a) == n // 2 and len(b) == n - n // 2
        assert np.intersect1d(a, b).size == 0 and np.array_equal(np.sort(np.concatenate([a, b])), np.arange(n))
        assert np.array_equal(np.concatenate([a, b]), np.random.default_rng(100 + r).permutation(n))  # the seed 100 + r
        a2, b2 = mr.resplit_halves(n, r)
        assert np.array_equal(a, a2) and np.array_equal(b, b2)  # deterministic
        tr_a, te_a = mr.replicate_rows(n, f"rep{r}A")
        tr_b, te_b = mr.replicate_rows(n, f"rep{r}B")
        assert np.array_equal(tr_a, a) and np.array_equal(te_a, b) and np.array_equal(tr_b, b) and np.array_equal(te_b, a)
    if n >= 1702:
        firsts = [mr.resplit_halves(n, r)[0] for r in range(mr.N_PAIRS)]
        assert all(not np.array_equal(np.sort(firsts[i]), np.sort(firsts[j])) for i in range(5) for j in range(i + 1, 5))


def test_replicate_names_and_configs() -> None:
    assert mr.REPLICATES == ra.REPLICATES == tuple(f"rep{r}{h}" for r in range(5) for h in "AB")
    assert len(mr.CONFIGS_V16) == 24 and set(mr.CONFIGS_V16) == {f"fx_{a}_c{c}_full" for a in ("w", "w0", "n", "n0") for c in mf.CAPS}
    assert mr.PLAN_V16 == ra.PLAN_V16 == "prereg/PREREG_v16_resplit.md"
    with pytest.raises(ValueError):
        mr.parse_replicate("rep5A")
    with pytest.raises(ValueError):
        mr.resplit_halves(10, 5)


def test_prepare_replicate_rows_and_record() -> None:
    x_tr, y_tr, x_te, y_te, names = mf.synthetic_dataset()
    x, y = mr.pool(x_tr, y_tr, x_te, y_te)
    assert np.array_equal(x[: len(x_tr)], x_tr) and np.array_equal(y[len(x_tr) :], y_te)
    for rep in ("rep0A", "rep2B"):
        d = mr.prepare_replicate(x, y, names, rep, len(x_tr))
        tr, te = mr.replicate_rows(len(x), rep)
        fit, va = mf.split_train_file(len(tr))  # the registered 60/40 rule inside the training half
        assert np.array_equal(d.x_te, x[te]) and np.array_equal(d.y_te, y[te])
        assert np.array_equal(d.x_fit, x[tr][fit]) and np.array_equal(d.y_va, y[tr][va])
        assert len(d.x_fit) == len(tr) * 3 // 5
        rows_tr = set(tr.tolist())
        assert rows_tr.isdisjoint(te.tolist())  # training (fit + validation) and test rows disjoint
        assert d.split["replicate"] == rep and d.split["resplit_seed"] == 100 + int(rep[3]) and d.split["n_pooled"] == len(x)
        assert d.split["perm_seed"] == 42 and d.split["fit_idx_sha256"] == mf.hashlib.sha256(fit.astype(np.int64).tobytes()).hexdigest()


def test_sizes_match_the_design() -> None:
    s = mr.replicate_sizes(5000, 4500)  # corel5k: 4,500 train + 500 test rows
    assert (s["half_A"], s["fit_rows_repA"], s["val_rows_repA"], s["registered_fit_rows"]) == (2500, 1500, 1000, 2700)


def test_trainer_writes_the_layout_and_resumes(tmp_path: Path) -> None:
    pytest.importorskip("lightgbm")  # the trainer fits LightGBM; the [test] extra does not install it
    x_tr, y_tr, x_te, y_te, names = mf.synthetic_dataset()
    x, y = mr.pool(x_tr, y_tr, x_te, y_te)
    data = mr.prepare_replicate(x, y, names, "rep1B", len(x_tr))
    d = tmp_path / "synthetic" / "rep1B" / "fx_n0_c5_full"
    mf.run_config("fx_n0_c5_full", data, d, dataset="synthetic", files={}, load_sec=0.0, n_jobs=1, machine_code=None, allow_uncommitted=True, plan=mr.PLAN_V16)
    meta = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))
    assert meta["arm"] == "n0" and meta["boost_from_average"] is False and meta["split"]["replicate"] == "rep1B"
    assert {p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file()} == {"run_meta.json"} | {f"T{k}/{f}" for k in mf.CHECKPOINTS for f in ("predictions.npz", "run_meta.json")}
    assert mr.replicate_done(tmp_path, "synthetic", "rep1B", ("fx_n0_c5_full",))


# ---- the pilot gate ---------------------------------------------------------------------------------------------


def test_pilot_gate_compares_content_hashes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("lightgbm")  # the trainer fits LightGBM; the [test] extra does not install it
    """The pilot passes when the recomputed checkpoints equal the hashes a registered analysis records, and does not pass when one
    hash differs."""
    x_tr, y_tr, x_te, y_te, names = mf.synthetic_dataset()
    data = mf.prepare(x_tr, y_tr, x_te, y_te, names)
    monkeypatch.setattr(mf, "load_dataset", lambda data_dir, name: (data, {}))
    reg = tmp_path / "registered" / "fx_n_c2_full"
    mf.run_config("fx_n_c2_full", data, reg, dataset="synthetic", files={}, load_sec=0.0, n_jobs=1, machine_code=None, allow_uncommitted=False)
    hashes = {f"fx_n_c2_full/T{k}": mr.content_sha256(reg / f"T{k}")[0] for k in mf.CHECKPOINTS}
    labels = mr.content_sha256(reg / "T60")[1]
    exp = tmp_path / "mulan_synthetic_factorial.json"
    exp.write_text(json.dumps({"inputs": {"arrays_content_sha256": hashes, "labels_sha256": labels}}), encoding="utf-8")
    rep = mr.pilot("enron", ["fx_n_c2_full"], tmp_path / "cache", tmp_path / "out", n_jobs=1, expected=[exp])
    assert rep["passed"] and rep["n_identical"] == rep["n_compared"] == len(mf.CHECKPOINTS)
    hashes["fx_n_c2_full/T600"] = "0" * 64
    exp.write_text(json.dumps({"inputs": {"arrays_content_sha256": hashes, "labels_sha256": labels}}), encoding="utf-8")
    rep = mr.pilot("enron", ["fx_n_c2_full"], tmp_path / "cache", tmp_path / "out", n_jobs=1, expected=[exp])
    assert not rep["passed"] and rep["n_identical"] == len(mf.CHECKPOINTS) - 1


def test_double_computation_compares_every_checkpoint(tmp_path: Path) -> None:
    pytest.importorskip("lightgbm")  # the trainer fits LightGBM; the [test] extra does not install it
    x_tr, y_tr, x_te, y_te, names = mf.synthetic_dataset()
    x, y = mr.pool(x_tr, y_tr, x_te, y_te)
    data = mr.prepare_replicate(x, y, names, "rep4A", len(x_tr))
    for run in ("run1", "run2"):
        mf.run_config("fx_w_c2_full", data, tmp_path / run / "enron" / "rep4A" / "fx_w_c2_full", dataset="enron", files={}, load_sec=0.0, n_jobs=1,
                      machine_code=None, allow_uncommitted=True, plan=mr.PLAN_V16)
    c = mr.compare_roots(tmp_path / "run1", tmp_path / "run2", ["enron"])
    assert c["identical_all"] and c["n_identical"] == len(mf.CHECKPOINTS)
    assert mr.main(["--datasets", "enron", "--out-root", str(tmp_path / "run1"), "--compare-root", str(tmp_path / "run2"), "--manifest", str(tmp_path / "m.json")]) == 0
    assert json.loads((tmp_path / "m.json").read_text(encoding="utf-8"))["n_checkpoints"] == len(mf.CHECKPOINTS)
    shutil.rmtree(tmp_path / "run2" / "enron" / "rep4A" / "fx_w_c2_full" / "T600")
    c = mr.compare_roots(tmp_path / "run1", tmp_path / "run2", ["enron"])
    assert not c["identical_all"] and c["only_first"] == ["enron/rep4A/fx_w_c2_full/T600"]


def test_sealed_analysis_prints_no_result(synthetic_result: tuple[Path, dict], tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                          capsys: pytest.CaptureFixture[str]) -> None:
    root, _ = synthetic_result
    monkeypatch.setattr(fa, "LOG", tmp_path / "invocations.log")
    monkeypatch.setattr(fa, "plan_guard", lambda **k: {"path": ra.PLAN_V16, "commit": "0" * 40, "sha256": "0" * 64})
    monkeypatch.setattr(ra, "provenance", lambda *a, **k: {"machine_code": "A"})
    capsys.readouterr()
    out1, out2 = tmp_path / "enron_resplit.json", tmp_path / "second" / "enron_resplit.json"
    base = ["--dataset", "enron", "--arrays", str(root), "--machine-code", "A", "--checkpoints", ",".join(map(str, CKPT))]
    assert ra.main([*base, "--out", str(out1)]) == 0
    console = capsys.readouterr().out
    assert "R1" not in console and "delta" not in console and "selection" not in console and "+0." not in console
    log = out1.with_name("enron_resplit.log").read_text(encoding="utf-8")
    assert "selection w:" in log and "rep0A: w_vs_n Bstar" in log
    assert json.loads(out1.read_text(encoding="utf-8"))["summaries"]["w_vs_n"]["Bstar"]["map_at_k"]["decision"]["category"].startswith("R1")
    assert ra.main([*base, "--out", str(out2)]) == 0
    assert ra.main(["--compare", str(out1), str(out2)]) == 0


# ---- the command lines ------------------------------------------------------------------------------------------


def test_trainer_command_line(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list = []
    monkeypatch.setattr(mr, "run_replicates", lambda datasets, reps, configs, *a, **k: calls.append((list(datasets), list(reps), list(configs))))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out"), "--n-jobs", "2"]
    assert mr.main([*base, "--machine-code", "A", "--datasets", "bibtex,enron"]) == 0
    assert calls == [(["bibtex", "enron"], list(mr.REPLICATES), list(mr.CONFIGS_V16))]
    for bad in (["--machine-code", "A", "--datasets", "bookmarks"],  # outside the four benchmarks
                ["--machine-code", "A", "--configs", "fx_w_c2_h0"],  # a row draw
                ["--machine-code", "A", "--replicates", "rep5A"],
                ["--datasets", "enron"],  # no machine code
                ["--machine-code", "A", "--datasets", "enron", "--n-jobs", "1"]):  # not the registered thread setting
        with pytest.raises(SystemExit):
            mr.main([*base, *bad])
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": ""})  # the plan not yet committed
    with pytest.raises(SystemExit):
        mr.main([*base, "--machine-code", "B", "--datasets", "corel5k"])
    assert len(calls) == 1


def test_analysis_refuses_before_the_plan_is_committed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(fa, "LOG", tmp_path / "invocations.log")  # not the tracked log
    monkeypatch.setattr(fa, "plan_guard", lambda **k: (_ for _ in ()).throw(SystemExit("refused: plan absent")))
    with pytest.raises(SystemExit):
        ra.main(["--dataset", "enron", "--arrays", str(tmp_path), "--machine-code", "A", "--out", str(tmp_path / "x.json")])
    assert "plan=prereg/PREREG_v16_resplit.md" in (tmp_path / "invocations.log").read_text(encoding="utf-8")
    assert not (tmp_path / "x.json").exists()


# ---- aggregation ------------------------------------------------------------------------------------------------


def test_categorize_over_is_categorize_for_five() -> None:
    rng = np.random.default_rng(0)
    for _ in range(400):
        n = int(rng.integers(1, 6))
        pts = (rng.normal(0.004, 0.01, n)).tolist()
        se = rng.uniform(0.0005, 0.006, n)
        ci95 = [[p - 1.96 * s, p + 1.96 * s] for p, s in zip(pts, se)]
        ci90 = [[p - 1.645 * s, p + 1.645 * s] for p, s in zip(pts, se)]
        assert ra.categorize_over(pts, ci95, ci90, 0.005, n_planned=5) == categorize(pts, ci95, ci90, 0.005)


def test_categorize_over_ten_replicates() -> None:
    pts = list(np.linspace(0.010, 0.030, 10))
    ci = [[p - 0.004, p + 0.004] for p in pts]
    got = ra.categorize_over(pts, ci, ci, 0.005)
    assert got["category"] == "R1 stable twin advantage" and got["b"] == 0.0
    lit = categorize(pts, ci, ci, 0.005)  # the literal call treats ten as "not five": b = range, suffix (n = 10)
    assert lit["category"] == "R4 directional twin advantage (n = 10)"
    nine = ra.categorize_over(pts[:9], ci[:9], ci[:9], 0.005)
    assert nine["category"].endswith("(n = 9)") and nine["b"] == pytest.approx(pts[8] - pts[0])
    assert ra.categorize_over(pts[:2], ci[:2], ci[:2], 0.005)["category"] == "incomplete"


def test_f_5x2cv_hand_computed() -> None:
    # pairs (p_i1, p_i2): (1, 3), (2, 2), (0, 2), (1, 1), (3, 1)
    # sum p^2 = 1 + 9 + 4 + 4 + 0 + 4 + 1 + 1 + 9 + 1 = 34; pbar = 2, 2, 1, 1, 2; s^2 = 2, 0, 2, 0, 2 -> sum 6; F = 34 / 12
    pts = {f"rep{i}{h}": float(v) for i, pair in enumerate(((1, 3), (2, 2), (0, 2), (1, 1), (3, 1))) for h, v in zip("AB", pair)}
    f = ra.f_5x2cv(pts)
    assert f["F"] == pytest.approx(34 / 12, abs=1e-12) and f["sum_sq"] == 34 and f["sum_s2"] == 6 and f["df"] == [10, 5]
    from scipy.special import betainc

    F = 34 / 12
    assert f["p"] == pytest.approx(betainc(5 / 2, 10 / 2, 5 / (5 + 10 * F)), rel=1e-10)  # F(10, 5) upper tail via I_x(d2/2, d1/2)
    # scaled differences leave F unchanged; equal estimates in every pair: undefined; nine replicates: not computed
    assert ra.f_5x2cv({k: 0.01 * v for k, v in pts.items()})["F"] == pytest.approx(F)
    assert ra.f_5x2cv({k: 0.003 for k in pts})["F"] is None
    del pts["rep4B"]
    assert ra.f_5x2cv(pts)["F"] is None


@pytest.fixture(scope="module")
def synthetic_result(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    root = tmp_path_factory.mktemp("resplit") / "synthetic"
    ra.write_synthetic_replicates(root, CKPT)
    return root, ra.analyse_resplit("synthetic", root, CKPT)


def test_selection_inside_each_replicate(synthetic_result: tuple[Path, dict]) -> None:
    """Every replicate selects on its own validation rows with the registered rule: the planted cells of
    factorial_analysis's synthetic arrays, for every arm (N0 = a copy of W0, so W0's cells)."""
    _, res = synthetic_result
    assert res["complete"] and res["replicates_analysed"] == list(ra.REPLICATES)
    for rep in ra.REPLICATES:
        sel = res["per_replicate"][rep]["selection"]
        for arm, scen in (("w", "weighted"), ("w0", "weighted"), ("n", "twin_lead"), ("n0", "weighted")):
            for b in ra.BUDGETS:
                assert (sel[arm][b]["cap"], sel[arm][b]["checkpoint"]) == fa.EXPECTED_SELECTION[scen][b], (rep, arm, b)
        cells = res["per_replicate"][rep]["compared_cells"]
        assert cells["w0_vs_n0"]["Bstar"]["twin"].startswith("fx_n0_") and cells["w_vs_n"]["Bstar"]["twin"].startswith("fx_n_")


def test_aggregation_and_f_over_replicates(synthetic_result: tuple[Path, dict]) -> None:
    _, res = synthetic_result
    for c in ra.CONTRASTS:
        for b in ra.BUDGETS:
            for m, key in ra.METRICS.items():
                s = res["summaries"][c][b][m]
                vals = [res["per_replicate"][r]["contrasts"][c][b][key]["point"] for r in ra.REPLICATES]
                assert s["values"] == vals and s["median"] == pytest.approx(float(np.median(vals)))
                ci95 = [res["per_replicate"][r]["contrasts"][c][b][key]["ci95"] for r in ra.REPLICATES]
                ci90 = [res["per_replicate"][r]["contrasts"][c][b][key]["ci90"] for r in ra.REPLICATES]
                assert s["decision"] == ra.categorize_over(vals, ci95, ci90, ra.EPS[m])
                assert s["f_5x2cv"] == ra.f_5x2cv(dict(zip(ra.REPLICATES, vals)))
    assert res["summaries"]["w_vs_n"]["Bstar"]["map_at_k"]["decision"]["category"] == "R1 stable twin advantage"
    assert res["summaries"]["w_vs_n"]["Bstar"]["map_at_k"]["f_5x2cv"]["F"] > 1
    z = res["summaries"]["w0_vs_n0"]["Bstar"]["map_at_k"]
    assert z["decision"]["category"] == "R3 practically equivalent" and z["f_5x2cv"]["F"] is None
    assert res["keep_over_replicates"] == {"w_vs_n": "twin", "w0_vs_n": "twin", "w0_vs_n0": "twin"}
    assert res["label"].startswith("planned after the results; re-partitioned replicates (training and test rows disjoint within each pair)")


def test_missing_replicate_is_reported_not_filled(synthetic_result: tuple[Path, dict], tmp_path: Path) -> None:
    root, _ = synthetic_result
    part = tmp_path / "synthetic"
    shutil.copytree(root, part)
    shutil.rmtree(part / "rep2B" / "fx_n0_c5_full" / "T180")
    res = ra.analyse_resplit("synthetic", part, CKPT)
    assert not res["complete"] and list(res["missing"]) == ["rep2B"] and "rep2B" not in res["per_replicate"]
    s = res["summaries"]["w_vs_n"]["Bstar"]["map_at_k"]
    assert s["decision"]["category"].endswith("(n = 9)") and s["f_5x2cv"]["F"] is None


# ---- the macro writer -------------------------------------------------------------------------------------------


def test_macro_writer(tmp_path: Path) -> None:
    r = disp.build(*disp.mock(tmp_path / "a"))
    tex = (tmp_path / "a" / "out" / "resplit_numbers.tex").read_text(encoding="utf-8")
    names = re.findall(r"^\\newcommand\{\\(\w+)\}", tex, flags=re.M)
    assert all(n.startswith("nRs") and n.isalpha() for n in names) and len(names) == len(set(names))
    assert len(names) == 7 + 4 * 3 * 2 + 4 * 3 * 2 * 2 * 6 + 2  # counts, keeps, per-cell numbers, two sentences
    for m in (r"\newcommand{\nRsReplicates}{10}", r"\newcommand{\nRsKeepSame}{12}", r"\newcommand{\nRsCatSame}{48}",
              r"\newcommand{\nRsMedBibtexWzNBsMap}{\ensuremath{-0.0120}}", r"\newcommand{\nRsFBibtexWzNBsMap}{6.50}", r"\newcommand{\nRsPBibtexWzNBsMap}{0.024}"):
        assert m in tex, m
    body = r["body_sentence"]
    assert "re-partitioned replicates (training and test rows disjoint within each pair)" in body and body.count(r"\Supp{") == 1
    for w in disp.BANNED:
        assert w not in (body + r["limit_sentence"]).lower()
    # outcome-neutral: the sentence is the same whatever the counts
    r2 = disp.build(*disp.mock(tmp_path / "b", flip=True))
    assert r2["body_sentence"] == body and r2["summary"]["n_keeps_same"] == 11 and r2["summary"]["n_categories_same"] == 44
    tab = (tmp_path / "a" / "out" / "tab_resplit_body.tex").read_text(encoding="utf-8")
    rows = [ln for ln in tab.splitlines() if ln.endswith(r"\\") and not ln.startswith(r"\multicolumn")]
    assert len(rows) == 24 and all(ln.count("&") == 11 for ln in rows)


def test_display_selftest() -> None:
    disp.selftest()
