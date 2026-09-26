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
    assert ex.rewrite_label("odds-shift") == "the coined phrase of the first version's title" and ex.rewrite_label("the arXiv release") == "a version-specific phrase"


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
    assert redactions == {"prereg/PREREG_x.md": {("a time-zone abbreviation", "local time"): 2, ("the coined phrase of the first version's title", "promised-shift"): 1}}
    rec_path = ex.write_redaction_record(out, redactions, repo)
    assert rec_path == out / "prereg_redaction.txt"
    rec = rec_path.read_text(encoding="utf-8")
    assert f"file: prereg/PREREG_x.md\n  sha256_committed: {committed}\n  sha256_shipped: {hashlib.sha256(shipped.encode('utf-8')).hexdigest()}\n" in rec
    assert '  replaced: a time-zone abbreviation -> "local time" x 2\n' in rec and '  replaced: the coined phrase of the first version\'s title -> "promised-shift" x 1\n' in rec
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
