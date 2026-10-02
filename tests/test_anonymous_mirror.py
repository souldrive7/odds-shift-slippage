"""Tests of the anonymous mirror's time-zone gate and of the registered files' redaction record (deviation C58 (10)):
scripts/check_release_safety.py --anonymous and scripts/export_anonymous_mirror.py, on fixture strings and a temporary
git repository. The real export is not run (it needs a clean tree and writes a mirror); the functions the export calls
are tested one by one.
"""

from __future__ import annotations

import hashlib
import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str):
    p = ROOT / "scripts" / f"{name}.py"
    if not p.is_file():
        pytest.skip(f"scripts/{name}.py is not part of this tree", allow_module_level=True)
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


crs = _load("check_release_safety")
ex = _load("export_anonymous_mirror")


def _anon_scan(path: Path) -> list[tuple[str, int, str]]:
    """scan_file in --anonymous mode (the module's flags set and restored)."""
    was = (crs.ANONYMOUS, crs.ACTIVE_ALLOWLIST)
    crs.ANONYMOUS, crs.ACTIVE_ALLOWLIST = True, crs.ANON_ALLOWLIST
    try:
        return crs.scan_file(path)
    finally:
        crs.ANONYMOUS, crs.ACTIVE_ALLOWLIST = was


def test_timezone_pattern_of_the_anonymous_scan(tmp_path):
    pat = dict(crs.ANON_PATTERNS)["timezone"]
    for hit in ("12:00 JST", "(JST)", "09:00 PST", "at 1 GMT", "CEST", "the BST value"):
        assert pat.search(hit), hit
    for miss in ("12:00 UTC", "TEST FASTEST", "jst", "PSTX", "the ESTimate", "AEST2"):
        assert not pat.search(miss), miss
    assert "UTC" not in crs.TIMEZONE_ABBREVIATIONS and "JST" in crs.TIMEZONE_ABBREVIATIONS
    p = tmp_path / "note.md"
    p.write_text("Filed: 2026-09-24 (JST), before the runs.\nTimes in UTC.\n", encoding="utf-8")
    assert _anon_scan(p) == [("timezone", 1, "JST")]
    # the plain scan (the public repository, not anonymous) does not apply it
    assert crs.scan_file(p) == []


def test_quoted_macro_stem_is_exempt_but_the_word_is_not(tmp_path):
    p = tmp_path / "x.py"
    p.write_text('CLAIM = "Thesis"  # macro stem\nthe thesis pipeline\nmsc-thesis\n', encoding="utf-8")
    hits = _anon_scan(p)
    assert (1 not in {ln for _, ln, _h in hits}) and ("identity", 2, "thesis") in hits and ("identity", 3, "msc-thesis") in hits


def test_display_script_is_shipped_and_passes_the_anonymous_scan(tmp_path):
    rel = "scripts/make_factorial_display.py"
    assert rel in ex.ALLOW_FILES and ex.allowed(rel) and not ex.never(rel)
    assert "scripts/export_anonymous_mirror.py" not in ex.ALLOW_FILES and ex.never("scripts/export_anonymous_mirror.py")
    assert _anon_scan(ROOT / rel) == []


def test_redact_timezones_keeps_the_sentence_grammatical():
    assert ex.redact_timezones("Cut-off for training: 2026-10-01 12:00 JST; a setting with fewer") == ("Cut-off for training: 2026-10-01 12:00 local time; a setting with fewer", 1)
    assert ex.redact_timezones("Filed: 2026-09-23 (JST), before any of the metrics") == ("Filed: 2026-09-23 (local time), before any of the metrics", 1)
    assert ex.redact_timezones("| Item | Time (JST) |\nafter 23:59 JST are not reported") == ("| Item | Time (local time) |\nafter 23:59 local time are not reported", 2)
    assert ex.redact_timezones("Times are UTC. PREREG_v4 at 22:00 UTC.") == ("Times are UTC. PREREG_v4 at 22:00 UTC.", 0)
    assert ex.rewrite_label("odds-shift") == "an identifying phrase" and ex.rewrite_label("the arXiv release") == "a version-specific phrase"


def _git(repo: Path, *args: str) -> str:
    env_email = "anonymous@anonymous.invalid"  # the mirror's own placeholder committer (a reserved TLD, allowlisted by the scan)
    return subprocess.run(["git", "-c", "user.name=test", f"-c", f"user.email={env_email}", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def test_prereg_redaction_record_on_a_temporary_repository(tmp_path):
    repo = tmp_path / "repo"
    (repo / "prereg").mkdir(parents=True)
    text = ("PREREG_x - a plan\nFiled: 2026-09-23 (JST), before any metric was computed.\n"
            "Cut-off for training: 2026-10-01 12:00 JST; reported: the odds-shift share over draws 0-5.\nTimes below are UTC.\n")
    (repo / "prereg" / "PREREG_x.md").write_text(text, encoding="utf-8", newline="\n")
    (repo / "prereg" / "plain.md").write_text("Nothing to replace here. 22:00 UTC.\n", encoding="utf-8", newline="\n")
    _git(repo, "init", "-q")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "plans")
    committed = hashlib.sha256(text.encode("utf-8")).hexdigest()
    assert ex.committed_sha256("prereg/PREREG_x.md", repo) == committed
    # the mirror: the copy, then the exporter's rewrite steps in their order
    out = tmp_path / "mirror"
    (out / "prereg").mkdir(parents=True)
    for name in ("PREREG_x.md", "plain.md"):
        (out / "prereg" / name).write_bytes((repo / "prereg" / name).read_bytes())
    redactions: dict = {}
    ex.apply_global_rewrites(out, redactions)
    ex.apply_package_rewrites(out, redactions)
    ex.neutralise_machine_names(out, redactions)
    assert ex.redact_prereg(out, redactions) == ["prereg/PREREG_x.md"]
    shipped = (out / "prereg" / "PREREG_x.md").read_text(encoding="utf-8")
    assert "JST" not in shipped and "odds-shift" not in shipped
    assert "Filed: 2026-09-23 (local time), before" in shipped and "12:00 local time; reported: the promised-shift share" in shipped and "Times below are UTC." in shipped
    assert (out / "prereg" / "plain.md").read_text(encoding="utf-8") == "Nothing to replace here. 22:00 UTC.\n"
    assert redactions == {"prereg/PREREG_x.md": {("a time-zone abbreviation", "local time"): 2, ("an identifying phrase", "promised-shift"): 1}}
    rec_path = ex.write_redaction_record(out, redactions, repo)
    assert rec_path == out / "prereg" / "prereg_redaction.txt"
    rec = rec_path.read_text(encoding="utf-8")
    assert f"file: prereg/PREREG_x.md\n  sha256_committed: {committed}\n  sha256_shipped: {hashlib.sha256(shipped.encode('utf-8')).hexdigest()}\n" in rec
    assert '  replaced: a time-zone abbreviation -> "local time" x 2\n' in rec and '  replaced: an identifying phrase -> "promised-shift" x 1\n' in rec
    assert "file: prereg/plain.md\n" in rec and "replaced: nothing (the shipped copy equals the committed file)" in rec
    assert committed != hashlib.sha256(shipped.encode("utf-8")).hexdigest()
    # the record and the shipped copy pass the anonymous scan (the record names token classes, never a token)
    assert _anon_scan(rec_path) == [] and _anon_scan(out / "prereg" / "PREREG_x.md") == []


def test_the_committed_registered_files_hash_as_deviation_c58_lists_them():
    """C58 (10) lists the first 16 hex digits of each committed plan file; committed_sha256 reproduces them."""
    want = {"prereg/PREREG_v1.md": "f4cc12e1091e9a97", "prereg/PREREG_v2_capsel.md": "75c75c5076e38918", "prereg/PREREG_v3_rpop.md": "bcab5c190961f8e3",
            "prereg/PREREG_v3_rpop_ADDENDUM_instacart.md": "5a3dd655be16f8a3", "prereg/PREREG_v4_factorial.md": "b8d81adc46bc86f5",
            "prereg/PREREG_v5_factorial.md": "fe408c48e81b3f27", "prereg/PREREG_v6_factorial.md": "6afb702f30db257e"}
    if not all((ROOT / rel).is_file() for rel in want):
        pytest.skip("the registered files are not part of this tree")
    try:
        got = {rel: ex.committed_sha256(rel, ROOT)[:16] for rel in want}
    except subprocess.CalledProcessError:
        pytest.skip("not a git checkout")
    assert got == want


# ---------------------------------------------------------------- mirror v11: the rewrite guard (G0/G1), the records, the self-check
def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


STAMPED_FIXTURE = ("code/stamped.py",)
EXPLICIT_FIXTURE = ("data/LEDGER.sha256",)


def _fixture_export(tmp_path: Path):
    """A temporary repository with one commit and a mirror of it written by the exporter's own steps:
    a rewritten guide (README.md), a renamed package file, a registered plan, a result JSON that records the plan's
    digest, a file whose hash another file prints (G0 by hash), a stamped file and an explicit G0 file."""
    repo = tmp_path / "repo"
    plan = "PREREG_x - a plan\nFiled: 2026-09-23 (JST).\n"
    cited = "def f():\n    return 1  # the ECIR revision\n"
    stamped = "STAMPED = 1\n"
    files = {
        "README.md": "# Title\nBuilt for the old layout.\nSee the plan.\n",
        "code/plain.py": "x = 1\n",
        "code/cited.py": cited,
        "code/stamped.py": stamped,
        "data/LEDGER.sha256": "00ff  some/array.npz\n",
        "docs/notes.md": f"The analysis code is code/cited.py ({_sha(cited)[:16]}).\n",
        "prereg/PREREG_x.md": plan,
        "prereg/timestamps/README.md": f"| `stamped.py.ots` | `code/stamped.py` | `{_sha(stamped)}` |\n",
        "artifacts/results/r.json": '{"plan": {"path": "prereg/PREREG_x.md", "commit": "0000000", "sha256": "%s"}, "v": 1}\n' % _sha(plan),
        "artifacts/results/named.json": '{"analysis": {"plan": "prereg/PREREG_x.md"}}\n',
        f"src/{ex.PKG}/core.py": f"NAME = '{ex.PKG}'\n",
        f"src/{ex.PKG}/same.py": "y = 2\n",
    }
    for rel, text in files.items():
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text, encoding="utf-8", newline="\n")
    _git(repo, "init", "-q")
    _git(repo, "config", "core.autocrlf", "false")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "tree")
    out = tmp_path / "mirror"
    for rel in files:
        dst = out / rel.replace(f"src/{ex.PKG}/", f"src/{ex.PKG_ANON}/")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes((repo / rel).read_bytes())
    (out / ex.MARKER).write_text("written by the export\n", encoding="utf-8", newline="\n")
    redactions: dict = {}
    assert ex.apply_exact_rewrites(out, redactions, [("README.md", "Built for the old layout.", "Built for the submission.", 1, "a layout phrase")])
    ex.apply_package_rewrites(out, redactions)
    ex.redact_prereg(out, redactions)
    return repo, out, redactions, files


def _finish(repo: Path, out: Path, redactions: dict) -> None:
    """The records and the manifest, in the export's order."""
    ex.write_redaction_record(out, redactions, repo)
    ex.write_redactions_record(out, redactions, repo)
    with (out / "SHA256SUMS.txt").open("w", encoding="utf-8", newline="\n") as f:
        for rel in ex.shipped_files(out):
            if rel not in ("SHA256SUMS.txt", ex.MARKER):
                f.write(f"{ex.sha256(out / rel)}  {rel}\n")


def _verify(repo: Path, out: Path):
    return ex.verify_export(out, repo, stamped=STAMPED_FIXTURE, g0_explicit=EXPLICIT_FIXTURE)


def test_every_rewrite_is_recorded_and_the_self_check_passes(tmp_path):
    repo, out, redactions, files = _fixture_export(tmp_path)
    _finish(repo, out, redactions)
    # record_redaction keeps every path now; the registered file stays in its own record, in the old format
    assert set(redactions) == {"README.md", f"src/{ex.PKG_ANON}/core.py", "prereg/PREREG_x.md"}
    pre = (out / ex.REDACTION_RECORD).read_text(encoding="utf-8")
    assert "file: prereg/PREREG_x.md\n" in pre and '  replaced: a time-zone abbreviation -> "local time" x 1\n' in pre and "README.md" not in pre
    rec = ex.read_record(out / ex.RECORD_ALL)
    text = (out / ex.RECORD_ALL).read_text(encoding="utf-8")
    assert "listed neither here nor in prereg/prereg_redaction.txt is byte-identical" in " ".join(text.split()).replace("# ", "")
    assert rec["README.md"]["sha256_committed"] == _sha(files["README.md"]) and rec["README.md"]["sha256_shipped"] == ex.sha256(out / "README.md")
    assert rec["README.md"]["replaced"] == ['a layout phrase -> "Built for the submission." x 1']
    renamed = f"src/{ex.PKG_ANON}/core.py"
    assert rec[renamed]["sha256_committed"] == _sha(files[f"src/{ex.PKG}/core.py"]) and "renamed" in rec[renamed]
    assert rec[renamed]["replaced"] == [f'the package name -> "{ex.PKG_ANON}" x 1']
    # identical files are not listed; the files the export writes are, as such
    assert "code/plain.py" not in rec and f"src/{ex.PKG_ANON}/same.py" not in rec and "prereg/PREREG_x.md" not in rec
    assert all("written" in rec[w] for w in (ex.MARKER, "SHA256SUMS.txt", ex.RECORD_ALL, ex.REDACTION_RECORD))
    assert ex.PKG not in text  # the record never prints the package's original name
    errors, counts = _verify(repo, out)
    assert errors == []
    # 12 files of the commit + the marker, the manifest and the two records
    assert counts["files"] == 16 and counts["written"] == 4 and counts["recorded"] == 3 and counts["identical"] == 9
    assert counts["hash_cited"] == 2 and counts["g0"] == 3 and counts["stamped"] == 1  # cited.py and stamped.py by hash; the ledger by the list
    assert (counts["plan_digests"], counts["plan_named_only"], counts["plan_mismatches"]) == (1, 1, 0)
    assert _anon_scan(out / ex.RECORD_ALL) == []


def test_self_check_stops_on_an_unrecorded_difference(tmp_path):
    repo, out, redactions, _files = _fixture_export(tmp_path)
    (out / "code/plain.py").write_text("x = 2\n", encoding="utf-8", newline="\n")  # a rewrite no step recorded
    (out / "stray.txt").write_text("not a file of the commit\n", encoding="utf-8", newline="\n")
    _finish(repo, out, redactions)
    assert "  replaced: NOT RECORDED" in (out / ex.RECORD_ALL).read_text(encoding="utf-8")
    errors, _ = _verify(repo, out)
    assert any(e.startswith("code/plain.py: differs from the committed file but") for e in errors)
    assert any(e.startswith("stray.txt: not a file of the commit") for e in errors)
    # the same difference with the record written before it: listed in no record
    repo2, out2, red2, _ = _fixture_export(tmp_path / "second")
    _finish(repo2, out2, red2)
    (out2 / "code/plain.py").write_text("x = 3\n", encoding="utf-8", newline="\n")
    errors, _ = _verify(repo2, out2)
    assert errors == ["code/plain.py: differs from the committed file and is listed in no record"]
    # a record whose hash is not the shipped file's
    (out2 / "code/plain.py").write_text("x = 1\n", encoding="utf-8", newline="\n")
    (out2 / "README.md").write_text("# Title\nBuilt otherwise.\n", encoding="utf-8", newline="\n")
    errors, _ = _verify(repo2, out2)
    assert errors == [f"README.md: the hashes in {ex.RECORD_ALL} do not match the committed and the shipped file"]


def test_g0_files_are_never_rewritten_even_with_a_record(tmp_path):
    # G0 by a printed hash: docs/notes.md prints 16 digits of code/cited.py's committed hash; a recorded rewrite of it stops the export
    repo, out, redactions, _files = _fixture_export(tmp_path)
    ex.apply_global_rewrites(out, redactions)  # "the ECIR revision" -> "this submission" in code/cited.py, recorded
    assert "this submission" in (out / "code/cited.py").read_text(encoding="utf-8") and "code/cited.py" in redactions
    _finish(repo, out, redactions)
    errors, counts = _verify(repo, out)
    assert errors == ["code/cited.py: a G0 file (its SHA-256 is printed in docs/notes.md) differs from the committed file; G0 files are never rewritten"]
    assert counts["recorded"] == 4
    # G0 by the timestamps and by the explicit list
    repo, out, redactions, _files = _fixture_export(tmp_path / "second")
    assert ex.apply_exact_rewrites(out, redactions, [("code/stamped.py", "STAMPED = 1", "STAMPED = 2", 1, "a test"), ("data/LEDGER.sha256", "00ff", "00fe", 1, "a test")])
    _finish(repo, out, redactions)
    errors, _ = _verify(repo, out)
    assert "code/stamped.py: a G0 file (a timestamped file) differs from the committed file; G0 files are never rewritten" in errors
    assert "data/LEDGER.sha256: a G0 file (on the explicit list) differs from the committed file; G0 files are never rewritten" in errors
    assert f"code/stamped.py: its SHA-256 is not the one {ex.STAMP_README} prints" in errors
    # a G0 file that is not shipped is an error of the real export (require_g0) and none when a test says so
    (out / "data/LEDGER.sha256").unlink()
    _finish(repo, out, redactions)
    errors, _ = _verify(repo, out)
    assert "data/LEDGER.sha256: a G0 file (on the explicit list) is not shipped" in errors
    errors, _ = ex.verify_export(out, repo, stamped=STAMPED_FIXTURE, g0_explicit=EXPLICIT_FIXTURE, require_g0=False)
    assert not any("LEDGER" in e for e in errors)


def test_hash_cited_needs_sixteen_digits_in_another_file(tmp_path):
    out = tmp_path / "m"
    out.mkdir()
    a, b = "alpha\n", "beta\n"
    (out / "a.txt").write_text(a, encoding="utf-8", newline="\n")
    (out / "b.txt").write_text(b, encoding="utf-8", newline="\n")
    committed = {"a.txt": _sha(a), "b.txt": _sha(b), "self.md": None}
    (out / "self.md").write_text(f"a.txt is {_sha(a)[:15]} (15 digits: no citation); b.txt is {_sha(b)[:16]}.\n", encoding="utf-8", newline="\n")
    assert ex.hash_cited(out, committed, {}) == {"b.txt": "self.md"}
    # a file that prints its own hash does not cite itself; the manifest and the records are no sources; the PDF text is one
    committed["self.md"] = "f" * 64
    (out / "self.md").write_text("f" * 64 + "\n", encoding="utf-8", newline="\n")
    (out / "SHA256SUMS.txt").write_text(f"{_sha(a)}  a.txt\n", encoding="utf-8", newline="\n")
    (out / ex.RECORD_ALL).write_text(f"file: a.txt\n  sha256_committed: {_sha(a)}\n", encoding="utf-8", newline="\n")
    assert ex.hash_cited(out, committed, {}) == {}
    assert ex.hash_cited(out, committed, {"publications/ecir/main.pdf": f"Table S-P ... {_sha(a)[:16]} ..."}) == {"a.txt": "publications/ecir/main.pdf (text)"}


def test_plan_digests_of_result_json_against_the_record(tmp_path):
    repo, out, redactions, files = _fixture_export(tmp_path)
    _finish(repo, out, redactions)
    assert ex.plan_digests(out) == (1, 1, [])
    # a digest that is neither the committed nor the registered hash of the plan it names
    (out / "artifacts/results/bad.json").write_text('{"plan": {"path": "prereg/PREREG_x.md", "sha256": "%s"}}' % ("a" * 64), encoding="utf-8")
    (out / "artifacts/results/other.json").write_text('{"plan": "prereg/PREREG_x.md", "prereg_sha256": "%s"}' % ("b" * 64), encoding="utf-8")
    (out / "artifacts/results/unknown.json").write_text('{"plan": {"path": "prereg/PREREG_y.md", "sha256": "%s"}}' % ("c" * 64), encoding="utf-8")
    n, named, bad = ex.plan_digests(out)
    assert (n, named) == (4, 1) and len(bad) == 3
    assert any(b.startswith("artifacts/results/bad.json: the recorded digest of prereg/PREREG_x.md (aaaaaaaaaaaaaaaa...)") for b in bad)
    assert any(b.startswith("artifacts/results/other.json: the recorded digest of prereg/PREREG_x.md (bbbbbbbbbbbbbbbb...)") for b in bad)
    assert any(b.startswith("artifacts/results/unknown.json: records a digest of prereg/PREREG_y.md, which") for b in bad)
    errors, counts = _verify(repo, out)
    assert counts["plan_mismatches"] == 3 and len([e for e in errors if "digest of prereg/" in e]) == 3
    # the hash as registered of a plan amended later is accepted too
    rec = {"prereg/PREREG_x.md": {"sha256_committed": "d" * 64, "sha256_as_registered": "b" * 64, "replaced": []}}
    n, named, bad = ex.plan_digests(out, rec)
    assert n == 4 and len(bad) == 3 and not any("other.json" in b for b in bad)


def test_committed_hashes_follow_the_package_rename(tmp_path):
    repo, _out, _red, files = _fixture_export(tmp_path)
    got = ex.committed_hashes([f"src/{ex.PKG_ANON}/core.py", "code/plain.py", "no/such/file.py", "code"], repo)
    assert got == {f"src/{ex.PKG_ANON}/core.py": _sha(files[f"src/{ex.PKG}/core.py"]), "code/plain.py": _sha("x = 1\n"), "no/such/file.py": None, "code": None}
    assert ex.dev_path(f"tests/test_{ex.PKG_ANON}.py") == f"tests/test_{ex.PKG}.py" and ex.dev_path("code/plain.py") == "code/plain.py"
    assert ex.in_prereg_record("prereg/deviations.md") and not ex.in_prereg_record("prereg/timestamps/README.md") and not ex.in_prereg_record("prereg/prereg_redaction.txt")


def test_the_g0_lists_name_shipped_files_that_no_exact_rewrite_touches():
    g0 = set(ex.STAMPED) | set(ex.G0_EXPLICIT)
    assert len(ex.STAMPED) == 4 and "prereg/PREREG_v2_capsel.md" in ex.STAMPED
    assert all(ex.allowed(rel) and not ex.never(rel) for rel in g0)
    assert g0.isdisjoint({e[0] for e in ex.EXACT}) and g0.isdisjoint({e[0] for e in ex.PREREG_UTC}) and g0.isdisjoint({s[0] for s in ex.GUIDE_SPANS})
    if all((ROOT / rel).is_file() for rel in g0) and (ROOT / ex.STAMP_README).is_file():
        readme = (ROOT / ex.STAMP_README).read_text(encoding="utf-8")
        assert all(ex.sha256(ROOT / rel) in readme for rel in ex.STAMPED)


def test_the_development_tree_records_registered_plan_digests():
    """The dev-side form of the export's plan-digest check: every digest a result JSON records equals the committed
    (or, for a plan amended later, the registered) hash of the plan it names."""
    plans = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "prereg").glob("*.md")) if (ROOT / "prereg").is_dir() else []
    if not plans or not (ROOT / "artifacts" / "results").is_dir():
        pytest.skip("the registered files or the result files are not part of this tree")
    try:
        committed = ex.committed_hashes(plans, ROOT)
        rec = {rel: {"sha256_committed": h, "replaced": []} for rel, h in committed.items() if h}
        for rel, commit in ex.REGISTERED_AS.items():
            data = subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{rel}"], check=True, capture_output=True).stdout
            rec[rel]["sha256_as_registered"] = hashlib.sha256(data).hexdigest()
    except (subprocess.CalledProcessError, OSError):
        pytest.skip("not a git checkout")
    n, _named, bad = ex.plan_digests(ROOT, rec, ("artifacts/results", "data", "publications/shared/figures"))
    assert bad == [] and n >= 89


def test_public_history_tokens_fail_the_anonymous_scan(tmp_path):
    hits = crs.public_commit_hits
    assert len(crs.PUBLIC_COMMITS) == 38 and len(set(crs.PUBLIC_COMMITS)) == 38 and set(crs.PUBLIC_REFS) <= set(crs.PUBLIC_COMMITS)
    full = crs.PUBLIC_REFS[0]
    assert hits(f"at commit {full}.") == [full] and hits(f"({full[:7]})") == [full[:7]] and hits(f"git={full[:12]} x") == [full[:12]]
    assert hits(f"v0.0.0-3-g{full[:9]}") == [full[:9]]  # the letter g is no hexadecimal digit
    assert hits(f"commit {full[:6]} is too short") == [] and hits("commit 0123abc and deadbeef12 are not public") == []
    assert hits(full + "ab") == []  # 42 digits: not a commit name
    # two public commits begin with seven or more decimal digits: a number is not a commit name, a bare token is
    digits = sorted(c for c in crs.PUBLIC_COMMITS if c[:7].isdigit())
    assert [c[:7] for c in digits] == ["3806007", "4301866"]
    assert hits("map = 0.4301866, n = 4301866.5, v = 3806007.25") == []
    assert hits("see 4301866.") == ["4301866"] and hits("rows 38060077814") == ["38060077814"] and hits("rows 38060077815") == []
    p = tmp_path / "note.md"
    p.write_text(f"Fixed in {full[:8]} (an early commit).\nNothing here: 1234567.\n", encoding="utf-8")
    assert _anon_scan(p) == [("public_commit", 1, full[:8])]
    assert crs.scan_file(p) == []  # the plain scan of the public repository does not apply it
    commits, from_git = crs.public_commits(ROOT)
    if from_git:  # the objects are present: the carried list is exactly git's answer
        assert commits == frozenset(crs.PUBLIC_COMMITS)
    commits, from_git = crs.public_commits(tmp_path)  # no repository: the carried list
    assert commits == frozenset(crs.PUBLIC_COMMITS) and from_git is False


# ---------------------------------------------------------------- mirror v11 (T2): the string classes of the external review
def _scan_text(tmp_path: Path, text: str, name: str = "x.md") -> list[tuple[str, int, str]]:
    p = tmp_path / name
    p.write_text(text, encoding="utf-8", newline="\n")
    return _anon_scan(p)


def test_release_names_versions_and_process_names_fail_the_anonymous_scan(tmp_path):
    scan = lambda text, name="x.md": _scan_text(tmp_path, text, name)  # noqa: E731
    assert scan("its macros are frozen at v0.4.1.\n") == [("release_name", 1, "v0.4.1")]
    assert scan("added at the v3 release (the released commit)\nnot cited by v3:\n") == [("release_name", 1, "the v3 release"), ("release_name", 2, "cited by v3")]
    assert scan("70 files (37 before this submission, which adds\n") == [("release_name", 1, "37 before this submission")]
    assert scan("in an earlier version of this repository; PREREG_v3_rpop; Table S3; v = 0.41; the version 3 release notes\n") == []
    assert scan('version = "0.5.0"\n', "pyproject.toml") == [("package_version", 1, 'version = "0.5.0"')]
    assert scan('__version__ = "0.5.0"\n', "__init__.py") == [("package_version", 1, '__version__ = "0.5.0"')]
    assert scan('version = "0.0.0"\n__version__ = "0.0.0"\n"xgboost_version": xgb.__version__,\nrequires-python = ">=3.10"\n', "pyproject.toml") == []
    hits = scan("0000  session_9d3ae40b-0e38-4e29-aba6-2f3983747151.jsonl\n0000  subagents/agent-a56018c06a548dd8b.jsonl\n0000  tool-results/b3vap6p1e.txt\n", "T.txt")
    assert [(n, ln) for n, ln, _ in hits] == [("process_name", 1), ("process_name", 2), ("process_name", 3)]
    assert scan("0000  transcript_1\n0000  transcript_4\nthe R-POP session transcript snapshot\n", "T.txt") == []
    assert scan("go to EasyChair): the\n(the transfer copy `transfer/wsB_to_wsA/wsA_w0.py`)\n(`transfer/aw_to_eb/x.py`)\n") == [
        ("process_name", 1, "EasyChair"), ("process_name", 2, "transfer/wsB_to_wsA"), ("process_name", 3, "transfer/aw_to_eb")]
    assert scan("go to the submission system; a new transfer folder (wsA_results/calsel); wsB_to_wsA/v12/N0_CELLS.txt\n") == []


def test_the_prose_phrase_fails_the_anonymous_scan_also_across_a_line_break(tmp_path):
    scan = lambda text: _scan_text(tmp_path, text)  # noqa: E731
    assert scan("the ideal odds shift applied\n") == [("prose_phrase", 1, "odds shift")]
    assert scan("Proposition 1 (Odds Shift). The weighted\n") == [("prose_phrase", 1, "Odds Shift")]
    assert scan("line one\nthe promised odds\nshift on the twin\n") == [("prose_phrase", 2, "odds shift")]
    # ordinary vocabulary, also hyphenated over a line break as pdftotext prints it; identifiers have no space
    assert scan("a log-odds shift of ln w\nreads a positive-class weight as a log-\nodds shift of ln w\nLog-odds shift\n") == []
    assert scan("odds_shift_share, oddsShare, odds_share_draws.py, the odds of a shift\n") == []
    # the plain scan of the public repository does not apply it
    p = tmp_path / "plain.md"
    p.write_text("the ideal odds shift\n", encoding="utf-8")
    assert crs.scan_file(p) == []


def test_prose_phrase_rewrite_covers_code_and_json_and_skips_protected_files(tmp_path):
    out = tmp_path / "m"
    texts = {
        "a.md": "The odds shift and the log-odds shift.\nOdds shift, again; a promised odds\nshift here.\n",
        "code/b.py": '"""Undo the odds shift analytically."""\nx = odds_shift(1)  # ideal odds shift\n',
        "r/c.json": '{"G3": "the MLP reproduces the odds shift", "odds_shift_share": 0.5}\n',
        "n/d.ipynb": '{"cells": ["the textbook odds shift\\n"]}\n',
        "fig/e.tex": "\\node {odds shift};\n",  # not a prose extension: the scan, not the rewrite, deals with it
        "code/g0.py": "# ideal odds shift\n",
    }
    for rel, text in texts.items():
        (out / rel).parent.mkdir(parents=True, exist_ok=True)
        (out / rel).write_text(text, encoding="utf-8", newline="\n")
    redactions: dict = {}
    assert ex.rewrite_prose_phrases(out, redactions, {"code/g0.py"}) == 7
    read = lambda rel: (out / rel).read_text(encoding="utf-8")  # noqa: E731
    assert read("a.md") == "The promised shift and the log-odds shift.\nPromised shift, again; a promised\nshift here.\n"
    assert read("code/b.py") == '"""Undo the promised shift analytically."""\nx = odds_shift(1)  # ideal promised shift\n'
    assert read("r/c.json") == '{"G3": "the MLP reproduces the promised shift", "odds_shift_share": 0.5}\n'
    assert read("n/d.ipynb") == '{"cells": ["the textbook promised shift\\n"]}\n'
    assert read("fig/e.tex") == texts["fig/e.tex"] and read("code/g0.py") == texts["code/g0.py"]
    assert redactions == {
        "a.md": {("an identifying phrase", "promised shift"): 2, ("an identifying phrase", "Promised shift"): 1},
        "code/b.py": {("an identifying phrase", "promised shift"): 2},
        "r/c.json": {("an identifying phrase", "promised shift"): 1},
        "n/d.ipynb": {("an identifying phrase", "promised shift"): 1},
    }
    # what the rewrite leaves (the protected file, the .tex file) the scan reports
    assert _anon_scan(out / "code/g0.py") == [("prose_phrase", 1, "odds shift")] and _anon_scan(out / "fig/e.tex") == [("prose_phrase", 1, "odds shift")]
    assert all(_anon_scan(out / rel) == [] for rel in ("a.md", "code/b.py", "r/c.json", "n/d.ipynb"))


def test_files_left_out_of_the_mirror_in_v11():
    for rel in ("tests/test_pipeline_names.py", "publications/shared/figures/fig0_schematic.tex", "publications/shared/figures/fig0_schematic_preview.png",
                "publications/shared/figures/fig1_decomposition_mechanism.pdf", "publications/shared/figures/fig1_decomposition_mechanism.png"):
        assert rel in ex.SKIP_FILES and not ex.allowed(rel)
    assert ex.allowed("publications/shared/figures/fig1a_decomposition_ecir.pdf") and ex.allowed("tests/test_v12_folds.py")
    # no source of a shipped PDF inputs the two figures that are left out
    ecir = ROOT / "publications" / "ecir"
    if (ecir / "main.tex").is_file():
        for name in ("main.tex", "supplement.tex", "supplement_extra.tex"):
            src = (ecir / name).read_text(encoding="utf-8")
            assert "fig0_schematic" not in src and "fig1_decomposition_mechanism" not in src, name


GUIDE_DOCS = ("README.md", "REPRODUCE.md", "DATA.md")


def _export_text_files(tmp_path: Path) -> Path:
    """The exporter's rewrite step (apply_rewrites, the whole of step 3) on a copy of every file a counted anchor names
    and of the registered files, taken from the working tree: the guides as the mirror would ship them, without a
    full export. An anchor that no longer matches fails here, in the test suite, rather than at export time."""
    named = {e[0] for e in ex.EXACT} | {e[0] for e in ex.PREREG_UTC} | {e[0] for e in ex.PREREG_EXACT} | {s[0] for s in ex.GUIDE_SPANS} | set(GUIDE_DOCS)
    named |= {p.relative_to(ROOT).as_posix() for p in (ROOT / "prereg").glob("*.md")}
    out = tmp_path / "guides"
    for rel in sorted(named):
        src = ROOT / ex.dev_path(rel)
        if not src.is_file():
            pytest.skip(f"{rel} is not part of this tree")
        (out / rel).parent.mkdir(parents=True, exist_ok=True)
        (out / rel).write_bytes(src.read_bytes())
    redactions: dict = {}
    assert ex.apply_rewrites(out, redactions, "https://anonymous.4open.science/r/x"), "a counted rewrite anchor does not match the working tree"
    out.joinpath("redactions.keys").write_text("\n".join(sorted(redactions)), encoding="utf-8")
    return out


@pytest.fixture(scope="module")
def guides(tmp_path_factory) -> Path:
    return _export_text_files(tmp_path_factory.mktemp("guides"))


def test_every_counted_anchor_matches_and_the_guides_pass_the_scan(guides):
    recorded = set((guides / "redactions.keys").read_text(encoding="utf-8").split("\n"))
    assert set(GUIDE_DOCS) <= recorded and "prereg/deviations.md" in recorded and "LICENSE" in recorded
    for rel in GUIDE_DOCS + ("pyproject.toml", "LICENSE", "prereg/deviations.md", "artifacts/results/regpop/TRANSCRIPTS_SHA256.txt", f"src/{ex.PKG_ANON}/__init__.py"):
        assert _anon_scan(guides / rel) == [], rel
    assert ex.guide_hits(guides) == []


def test_the_readme_prose_of_an_export_names_no_identifier_of_the_earlier_title(guides):
    for rel in ("README.md", "prereg/README.md"):
        if not (guides / rel).exists():
            continue
        text = (guides / rel).read_text(encoding="utf-8")
        for token in ("odds_shift", "odds_share", "oddsShare"):
            assert token not in text, (rel, token)
    # the rule is checked by the export too, and it sees a violation
    (guides / "README.md").write_text((guides / "README.md").read_text(encoding="utf-8") + "\nreturns `odds_shift_share`\n", encoding="utf-8", newline="\n")
    try:
        assert ex.guide_hits(guides) == [f"README.md:{len((guides / 'README.md').read_text(encoding='utf-8').splitlines())}: an identifier of the earlier title's family (odds_shift) must not appear in this guide"]
    finally:
        text = (guides / "README.md").read_text(encoding="utf-8")
        (guides / "README.md").write_text(text[: text.rindex("\nreturns `odds_shift_share`\n")], encoding="utf-8", newline="\n")
