"""Tests of the anonymous mirror's time-zone gate and of the registered files' redaction record (deviation C58 (10)):
scripts/check_release_safety.py --anonymous and scripts/export_anonymous_mirror.py, on fixture strings and a temporary
git repository. The real export is not run (it needs a clean tree and writes a mirror); the functions the export calls
are tested one by one.
"""

from __future__ import annotations

import hashlib
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytest.skip("the anonymous review mirror was retired after the ECIR 2027 notification; scripts/export_anonymous_mirror.py is kept for the record only", allow_module_level=True)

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
    assert "file: prereg/PREREG_x.md\n" in pre and '  replaced: a time-zone abbreviation -> "local time" x 1\n' in pre and "file: README.md" not in pre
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
    named.add(ex.TLDR_NUMBERS)  # the README's TL;DR reads its numbers from this shipped macro file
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
        # the one thing the scan may still report is the placeholder the paper branch has to fill (it stops the export)
        assert [h for h in _anon_scan(guides / rel) if h[0] != "todo_marker"] == [], rel
    assert ex.guide_hits(guides) == []


def _todo_rows(text: str) -> list[str]:
    return [line for line in text.splitlines() if "TODO(lead)" in line]


def test_no_placeholder_is_left_in_the_guides_and_a_placeholder_would_stop_an_export(guides, tmp_path):
    """T6 left one table row of the exporter's README text for the paper branch (the first-tree label counts); B8.0 filled it.
    No guide carries a marker now, and the anonymous scan still fails on one, so a placeholder cannot reach a reviewer."""
    readme = (guides / "README.md").read_text(encoding="utf-8")
    assert _todo_rows(readme) == [] and "python scripts/make_keep_facts_macros.py --out <dir>" in readme
    assert all(not _todo_rows((guides / rel).read_text(encoding="utf-8")) for rel in ("REPRODUCE.md", "DATA.md", "prereg/README.md"))
    assert [h[0] for h in _scan_text(tmp_path, "| TODO(lead): a row | to fill |\n")] == ["todo_marker"]
    assert _scan_text(tmp_path, "a TODO(v3) line reserves a macro; a todo list\n") == []


def test_the_first_screen_of_the_mirror_readme(guides):
    """T6: within the first 30 lines a reviewer finds the title, the result files of the registered audit, the
    integrity command, one command that regenerates the verdict table and the guide to prereg/; the library's code
    blocks are below, under the library's own section."""
    lines = (guides / "README.md").read_text(encoding="utf-8").splitlines()
    top = "\n".join(lines[:30])
    assert lines[0] == "# Class-Weight Slippage" and lines[4].startswith("> **Does a Class Weight Pay?") and lines[5] == "> Anonymous submission to ECIR 2027."
    for needle in ("[result files](artifacts/results/factorial/)", "(artifacts/results/canonical/)", "sha256sum -c SHA256SUMS.txt",
                   "python scripts/make_verdict_ladder_table.py --layout plain --out <dir>", "(prereg/README.md)", "(REDACTIONS.txt)", "**TL;DR.**",
                   "[reviewer's path: every display of the paper](#reviewers-path-the-submitted-papers-displays)", "[\"Reviewer's path\"](#reviewers-path-the-submitted-papers-displays) below."):  # Z14 (C4 MAJOR 2)
        assert needle in top, needle
    # mirror v12 (B9): the first screen's command regenerates the typeset Table 2, not the earlier layout's ladder
    assert "python scripts/make_verdict_ladder_table.py --out <dir>" not in top
    assert "pip install -e ." not in "\n".join(lines[:60])
    text = "\n".join(lines)
    section = text.index(f"## The `{ex.PKG_ANON}` library")
    assert text.count("pip install -e .") == 1 and text.index("pip install -e .") > section
    assert text.count(f"from {ex.PKG_ANON} import predict_rank_loss") == 1 and text.index(f"from {ex.PKG_ANON} import") > section
    assert f"python -m pytest tests/test_{ex.PKG_ANON}.py tests/test_topk_metrics.py -q" in text[section:]
    assert text.index("## What you can and cannot re-run") < text.index("## Reviewer's path") < text.index("## Running the tests") < text.index("## Verify the paper's numbers")


def test_the_numbering_of_the_final_paper_in_the_guides(guides):
    """T6, mirror v13 (revision ZERO; v12 was B9): Table 1 = the four models by weight and start (no generator), Table 2 = the registered
    verdicts as a decision table (make_verdict_ladder_table.py --layout plain), Table 3 = the calibration readings under the
    deployment protocol; two main-text figures in their plain modes; B9's sections (3 the audit, 3.1 after the results, 3.2
    robustness, 4 the diagnostics, 7 Limitations); the stale section, figure, table and proposition numbers are gone."""
    readme = (guides / "README.md").read_text(encoding="utf-8")
    repro = (guides / "REPRODUCE.md").read_text(encoding="utf-8")
    flat_readme, flat_repro = " ".join(readme.split()), " ".join(repro.split())
    for needle in ("| Table 1 (the four models by weight and start, with the names used in the text:", "| Table 2 (the registered verdicts as a decision table:",
                   "| Table 3 (calibrating only the weighted ranker can reverse a comparison:",
                   "`\\ndepNraw`, `\\ndepSraw`, `\\ndepSelkan`, `\\ndepSplIsoPrior`, `\\ndepNplIsoPrior` (Santander)",
                   "`\\ndepINraw`, `\\ndepISraw`, `\\ndepISelkan`, `\\ndepISplIsoPrior`, `\\ndepINplIsoPrior` (Instacart)",
                   "`artifacts/results/canonical/{santander,instacart}_deploy.json`",
                   "`python scripts/make_verdict_ladder_table.py --layout plain --out <dir>`", "`tab_verdict_plain_body.tex`, its sidecar `.json` and `tab_verdict_plain_macros.tex`",
                   "`python scripts/make_fig_forest.py --plain --in artifacts/results/factorial --out <dir>`",
                   "`python publications/shared/make_fig_configmap.py --plain --out-dir <dir>`",
                   "make_verdict_ladder_table.py --layout plain (Table 2)", "make_fig_forest.py --plain (Fig. 1)", "make_fig_configmap.py --plain (the submission's Fig. 2)",
                   "(Section 3.1, 'After the Results: The Two Keeps Revisited';", "the tuned start-matched control N0 on seven settings",
                   "N0's selected caps on corel5k and bookmarks and their counts print in Section 3.1 of the main text, all twelve in Supp. S8",
                   "(Section 4, 'In the audit's draws'; Supp. Tables S-K, S-O)", "(Sections 3 and 3.1)", "(Section 3.2, Robustness;",
                   "(Section 3.2: the one keep a doubled rare-tercile margin drops;", "The complementary-halves sentence (Section 3.2)",
                   "(Sections 3.1 and 3.2; Supp. S8)", "the factorial sentences of Section 3 (", "(abstract; deviations C106, C110 (1), C118;",
                   "(Section 2 defines the labels, Sections 3 and 7 give the claims and their limits)",
                   "its field `main_tex_clauses` reads \"skipped: no main.tex ...\" here",
                   "it has no output folder and rewrites", "this script does not create `<dir>`", "`scripts/forensic_v13.py` reads the prediction arrays"):
        assert needle in flat_readme, needle
    for stale in ("Table 1 (the registered verdicts", "compact_table1.py (Table 1)", "three main-text figures", "python scripts/forensic_v13.py",
                  "the counts print in Supp. S8)", "threshold of Figure 2", "Table 1, Fig. 1, Fig. 2",
                  # B8.0.2's numbering and generators (mirror v11)
                  "Table 1 (what is compared", "Table 2 (the registered verdicts in words", "Table 3 (the calibration readings", "`\\nwhatifIdeal`",
                  "{santander,instacart}_{ladder,whatif}.json", "`tab_verdict_ladder_body.tex` and its sidecar", "python scripts/make_verdict_ladder_table.py --out",
                  "make_fig_forest.py --in artifacts", "make_fig_configmap.py --out-dir", "make_verdict_ladder_table.py (Table 2)", "make_fig_forest.py (Fig. 1)",
                  "the tuned same-start twin", "Section 6 of the main text", "(Section 6", "(Section 9", "(Sections 6 and 9)", "Sections 1, 6 and 10",
                  "Sections 2, 7 and 9", "Sections 6, 9 and 10", "abstract, Section 1;"):
        assert stale not in flat_readme, stale
    for needle in ("typesets two figures and three tables",
                   "Fig. 1 = `scripts/make_fig_forest.py --plain` (`fig_forest_plain.pdf`)", "`make_fig_configmap.py --plain` (`fig_configmap_plain.pdf`)",
                   "Table 2 (the registered verdicts: which model the rule keeps) = `scripts/make_verdict_ladder_table.py --layout plain` (`tab_verdict_plain_body.tex`",
                   "python make_fig_configmap.py --plain # -> figures/fig_configmap_plain.pdf",
                   "Table 3 of the main text, Santander columns (`\\ndepNraw`", "Table 3 of the main text, Instacart columns (`\\ndepINraw`", "(70 files;",
                   "main text Section 3 (the earlier registered stage); Supp. Table S-D and Supp. Fig. S8", "macros `\\nStartWzero...UncIc` / `...FiveIc` |",
                   "the public-pair counts of the main text (`\\nnMulanShip…`; Table 3 and Section 4)",
                   "the lettered Tables S-D to S-AB", "Figs. S1–S8", "## Recomputing a result file of the registered factorial",
                   "python code/mulan_factorial.py --fetch-only --data-dir <cache> --datasets enron", "The map covers `artifacts/results/canonical/` only."):
        assert needle in flat_repro, needle
    for stale in ("MAIN TEXT Fig", "Sec. 4 cap sweep", "Sec. 5, Fig. 3", "Proposition 3 of the main text", "two figures and one table", "(54 files",
                  "ECIR Fig. 1", "ECIR Fig. 3", "candidate for ECIR Fig. 2", "threshold of Figure 2", "abstract's split", "Figs. S1–S3", "recipe step 5",
                  "university", "transfer/", "arXiv", "the first release",
                  # B8.0.2's numbering (mirror v11): Table 3 on the test-split ladders, the first registered draws in Section 6
                  "Table 3 of the main text, Santander columns (`\\nNraw`", "Table 3 of the main text, Instacart columns (`\\nINraw`",
                  "the Santander shifted twin (`\\nwhatifIdeal`)", "the Instacart shifted twin (`\\nIwhatifIdeal`)", "main text Section 6 (the first registered draws)",
                  "Sections 5 and 6", "Sections 3 to 5", "(`tab_verdict_ladder_body.tex`); Table 3", "(`fig_forest_ecir.pdf`); Fig. 2", "Section 7)",
                  "the Fig. 1 caption"):
        assert stale not in flat_repro, stale
    # no main-text pointer in the short "Sec. N" form is left: B9's pointers are spelled "Section N" (or name the supplement)
    assert re.findall(r"\bSec\. \d", repro) == []
    # every table row of the map has the header's five cells (the row that was broken over two lines is one line again)
    rows = [line for line in repro.splitlines() if line.startswith("| ") and "$RUN" in line or line.startswith("| C41, descriptive")]
    assert rows and all(line.rstrip().endswith("|") for line in rows)


def test_the_readme_names_exactly_the_tests_that_need_git(guides):
    """T5: the tests that run a trainer to completion carry the skip for a tree without .git, and the mirror's README
    lists exactly those."""
    marked = set()
    for path in sorted((ROOT / "tests").glob("test_*.py")):
        src = path.read_text(encoding="utf-8")
        for m in re.finditer(r"^@(?:v6t\.)?needs_git\ndef (test_\w+)\(", src, flags=re.M):
            marked.add(f"tests/{path.name}::{m.group(1)}")
    assert marked == set(ex.GIT_TESTS) and len(ex.GIT_TESTS) == 9
    readme = (guides / "README.md").read_text(encoding="utf-8")
    assert "9 tests run a trainer to completion" in readme and all(f"- `{t}`\n" in readme for t in ex.GIT_TESTS)
    # the two LaTeX-source checks also skip in a download (mirror v14 audit, m12): the README names them and the total of 11
    assert "Two more tests read the paper's LaTeX sources" in readme and "11 skipped tests" in readme
    for t in (
        "tests/test_factorial_display.py::test_c63_print_locations_and_unchanged_registered_text",
        "tests/test_verdict_ladder_table.py::test_plain_layout_checks_the_main_text_clauses",
    ):
        path, name = t.split("::")
        assert f"def {name}(" in (ROOT / path).read_text(encoding="utf-8") and f"`{t}`" in readme
    assert (ROOT / ".git").exists(), "this test file is not shipped: it runs in a checkout"


def test_the_tldr_reads_its_numbers_from_the_shipped_macro_file(tmp_path):
    figures = tmp_path / "publications" / "shared" / "figures"
    figures.mkdir(parents=True)
    with pytest.raises(SystemExit, match="default_cost_numbers.tex is missing"):
        ex.tldr_fields(tmp_path)
    macros = "% a comment\n\\newcommand{\\nFxDefaultMapLeadNSettings}{eight}\n\\newcommand{\\nFxDefaultMapLeadTunedMin}{0.0102}\n\\newcommand{\\nFxDefaultMapLeadTunedMax}{0.0234}\n"
    (figures / "default_cost_numbers.tex").write_text(macros, encoding="utf-8")
    with pytest.raises(SystemExit, match="does not define FxDefaultMapLeadIc"):
        ex.tldr_fields(tmp_path)
    (figures / "default_cost_numbers.tex").write_text(macros + "\\newcommand{\\nFxDefaultMapLeadIc}{0.0315}\n", encoding="utf-8")
    fields = ex.tldr_fields(tmp_path)
    assert fields == {"n_settings": "eight", "tuned_min": "0.0102", "tuned_max": "0.0234", "instacart": "0.0315"}
    assert "On {n_settings} settings: {tuned_min} to {tuned_max}; Instacart {instacart}.".format(**fields) == "On eight settings: 0.0102 to 0.0234; Instacart 0.0315."
    # the constant as it stands formats without error (no stray brace), and the real macro file gives every field
    assert ex.README_TLDR.format(**fields).startswith("**TL;DR.** ") and ex.README_TLDR.endswith("\n\n")
    if (ROOT / ex.TLDR_NUMBERS).is_file():
        assert set(ex.tldr_fields(ROOT)) == set(ex.TLDR_FIELDS)


def test_the_library_block_moves_only_when_its_anchors_are_unique(tmp_path):
    p = tmp_path / "README.md"
    block = "```bash\npip install -e .   # the library\n```\n\n```python\nfrom x import y\n```\n\n"
    p.write_text("# T\n\nIntro.\n\n" + block + "Next paragraph.\n\n" + ex.LIBRARY_HEADING + "The library.\n", encoding="utf-8", newline="\n")
    red: dict = {}
    assert ex.relocate_library_block(p, red)
    assert p.read_text(encoding="utf-8") == "# T\n\nIntro.\n\nNext paragraph.\n\n" + ex.LIBRARY_HEADING + block + "The library.\n"
    assert list(red["README.md"].values()) == [1]
    p.write_text("# T\n\n" + ex.LIBRARY_HEADING + block, encoding="utf-8", newline="\n")  # the blocks already below the heading
    assert not ex.relocate_library_block(p)
    p.write_text("# T\n\n" + block + block + ex.LIBRARY_HEADING, encoding="utf-8", newline="\n")  # two candidates
    assert not ex.relocate_library_block(p)


def _git_show(rev_path: str) -> bytes:
    try:
        return subprocess.run(["git", "-C", str(ROOT), "show", rev_path], check=True, capture_output=True).stdout
    except (subprocess.CalledProcessError, OSError):
        pytest.skip(f"git cannot show {rev_path} here")


EXCERPT = "prereg/ECIR_PLAN_T1-T7_excerpt.md"


def test_the_plan_excerpt_quotes_the_two_registration_commits_verbatim():
    """T3: the rules T1-T7 are, byte for byte, the entry commit 189925a added to the working record, and the amendment
    the entry commit cdb6844 added, except the one replacement the excerpt states (a local path)."""
    text = (ROOT / EXCERPT).read_text(encoding="utf-8")
    blocks = re.findall(r"```text\n(.*?)```", text, flags=re.S)
    assert len(blocks) == 2
    rules, amendment = blocks
    at_rules, at_amendment = _git_show("189925a:docs/ecir_plan.md"), _git_show("cdb6844:docs/ecir_plan.md")
    before = _git_show("189925a~1:docs/ecir_plan.md").decode("utf-8")
    assert rules.startswith("- 2026-09-15 PRE-REGISTRATION OF THE PRE-FREEZE EXPERIMENTS") and rules.rstrip().endswith("Supplement only, no rule.")
    assert rules in at_rules.decode("utf-8") and rules in at_amendment.decode("utf-8") and rules not in before
    # the amendment: verbatim after undoing the one stated replacement
    stated = "its virtual environment"
    assert amendment.count(stated) == 1 and f'replaced by the words "{stated}"' in " ".join(text.split())
    restored = amendment.replace(stated, "C:\\dev\\" + "msc-" + "thesis\\.venv")
    assert restored in at_amendment.decode("utf-8") and restored not in at_rules.decode("utf-8")
    assert (rules + restored) in at_amendment.decode("utf-8")  # the two entries follow one another in the record
    for letter in ("T1", "T2", "T3", "T4", "T5", "T6", "T7"):
        assert f"  - {letter} " in rules, letter
    # the two digests the header prints are those of the whole record at the two commits (Table S-P, rows P04 and P05)
    for data in (at_rules, at_amendment):
        assert hashlib.sha256(data).hexdigest()[:16] in text
    supp = ROOT / "publications" / "ecir" / "supplement_extra.tex"
    if supp.is_file():
        rows = supp.read_text(encoding="utf-8")
        assert f"P04 & 2026-09-15 09:03 & docs/ecir\\_plan.md & {hashlib.sha256(at_rules).hexdigest()[:16]} &" in rows
        assert f"P05 & 2026-09-15 10:16 & docs/ecir\\_plan.md & {hashlib.sha256(at_amendment).hexdigest()[:16]} &" in rows
        for row in ("P02", "P04", "P05", "P19", "P21", "P23", "P25", "P27"):
            assert re.search(rf"^{row} & [0-9: -]+ & docs/ecir\\_plan\.md & ", rows, flags=re.M), row
            assert row in text


def test_the_prereg_readme_states_what_the_files_show():
    """T4: each factual statement of prereg/README.md, checked against the files it describes."""
    readme = (ROOT / "prereg" / "README.md").read_text(encoding="utf-8")
    flat = " ".join(readme.split())
    # 1. every Markdown file of the folder is named, and every file named exists
    for p in (ROOT / "prereg").glob("*.md"):
        assert p.name == "README.md" or f"`{p.name}`" in readme, p.name
    for name in re.findall(r"`((?:PREREG|ECIR_PLAN)[A-Za-z0-9_.-]+\.md)`", readme):
        assert (ROOT / "prereg" / name).is_file(), name
    assert not list((ROOT / "prereg").glob("PREREG_v7*")) and not list((ROOT / "prereg").glob("PREREG_v14*"))
    # 2. the proofs: four, of the PREREG_v2 stage, and of no other plan
    proofs = sorted(p.name for p in (ROOT / "prereg" / "timestamps").glob("*.ots"))
    assert proofs == sorted(Path(rel).name + ".ots" for rel in ex.STAMPED)
    assert "cover four files of the PREREG_v2 stage only" in flat and "PREREG_v4 to PREREG_v16 have no third-party time anchor" in flat
    # 3. the keep rule: item (5) of deviation C46, not PREREG_v4; row P43 of Table S-P
    rule = "keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin."
    assert rule in flat
    c46 = [line for line in (ROOT / "prereg" / "deviations.md").read_text(encoding="utf-8").splitlines() if line.startswith("| C46 |")]
    assert len(c46) == 1 and f"(5) Recipe with two registered utilities: {rule}" in c46[0]
    assert "keep the weight" not in (ROOT / "prereg" / "PREREG_v4_factorial.md").read_text(encoding="utf-8")
    assert "filed on 2026-09-24 at 15:20 UTC (Table S-P, row P43)" in flat
    supp = ROOT / "publications" / "ecir" / "supplement_extra.tex"
    if supp.is_file():
        assert re.search(r"^P43 & 2026-09-24 15:20 & prereg/deviations\.md & [0-9a-f]{16} & deviation C46:", supp.read_text(encoding="utf-8"), flags=re.M)
    # 5. the definition of the process words, word for word
    assert ("Reader panels, review reports, audits, blind tests and assessments named in these files are the authors' internal "
            "pre-submission checks (simulated reviews; no external peer review). 'Submitted' and 'the submission' refer to uploads of "
            "this same submission to the conference system before its deadline; labels such as B3.2 or B7.9 are internal revision names.") in flat
    # 6. the gap of the invocation history: none of the halves analyses, three of the seven calsel files
    log = (ROOT / "artifacts" / "results" / "factorial_invocations_history.log").read_text(encoding="utf-8")
    named = set(re.findall(r" out=(\S+)", log))
    halves = sorted(p.name for p in (ROOT / "artifacts" / "results" / "factorial" / "halves").glob("*.json"))
    calsel = sorted(p.name for p in (ROOT / "artifacts" / "results" / "factorial" / "calsel").glob("*.json"))
    assert len(halves) == 30 and not [h for h in halves if h in named]
    assert len(calsel) == 7 and len([c for c in calsel if c not in named]) == 4
    assert "30 analyses under `artifacts/results/factorial/halves/`" in flat and "four of the seven files under `artifacts/results/factorial/calsel/`" in flat
    import json

    plans, machines = set(), set()
    for folder, names in (("halves", halves), ("calsel", [c for c in calsel if c not in named])):
        for name in names:
            doc = json.loads((ROOT / "artifacts" / "results" / "factorial" / folder / name).read_text(encoding="utf-8"))
            plans.add((folder, doc["plan"]["path"]))
            machines.add(doc["provenance"]["machine_code"])
    assert plans == {("halves", "prereg/PREREG_v12_folds.md"), ("halves", "prereg/PREREG_v13_halves.md"), ("calsel", "prereg/PREREG_v10_calsel.md")}
    assert machines == {"A"}
    # no identifier of the earlier title's family in this guide
    assert not re.search(r"odds_shift|odds_share|oddsShare", readme)


def test_the_new_prereg_files_ship_redacted_and_recorded(guides):
    for rel in ("prereg/README.md", EXCERPT):
        assert ex.allowed(rel) and ex.in_prereg_record(rel) and _anon_scan(guides / rel) == [], rel
    shipped = (guides / EXCERPT).read_text(encoding="utf-8")
    assert "the macros of an earlier version stay unchanged" in shipped and "Double computation on workstation B" in shipped
    assert "T2 moves to workstation A, the machine that trained" in shipped and "T1b (workstation A)" in shipped and "T5b (workstation A)" in shipped
    committed = (ROOT / EXCERPT).read_text(encoding="utf-8")
    assert len(shipped.splitlines()) == len(committed.splitlines())  # tokens replaced, no line added or removed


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
