"""Release-safety scanner for the public repository.

Identity-agnostic: this file contains no personal path or institution as a literal. It detects
the *categories* of information that should not leak into a release:

  - any e-mail address
  - any personal user-profile path (a Windows Users profile dir, or a POSIX home / WSL mount)
  - any academic / institutional domain (*.ac.<cc>, *.edu)
  - any ORCID iD
  - any GitHub / GitLab user or org URL

ALLOWLIST exempts the author's own public identifiers (the paper is not anonymous) and the
third-party hosts the paper cites.

--anonymous (the anonymous mirror for double-anonymous review, written by export_anonymous_mirror.py):
the author's own identifiers are no longer allowlisted, a token list catches the name, affiliation,
handle, ORCID, DOIs, submission ids, machine names and tool names, a second pattern catches wording
that names another public version of the paper, a third catches time-zone abbreviations (UTC excepted;
deviation C58 (10)), and PDF files are scanned through pdftotext.

Usage:
    python scripts/check_release_safety.py             # scan repo root
    python scripts/check_release_safety.py --anonymous --root <mirror>
    python scripts/check_release_safety.py --root .    # explicit root
    python scripts/check_release_safety.py --verbose   # print every match

Exit code 0 on clean, 1 on any non-allowlisted match.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("windows_user", re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s\"']+", re.IGNORECASE)),
    ("posix_home", re.compile(r"/(?:home|mnt/c/Users)/[A-Za-z][\w.-]*")),
    ("academic_domain", re.compile(r"\b[\w.-]+\.(?:ac\.[a-z]{2}|edu)\b", re.IGNORECASE)),
    ("orcid", re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[\dX]\b")),
    ("code_host_user", re.compile(r"\b(?:github|gitlab)\.com/[\w.-]+", re.IGNORECASE)),
]

ALLOWLIST: tuple[str, ...] = (
    # author's own public identifiers (intentional; the preprint is not anonymous)
    "s6025131@st.shiga-u.ac.jp",
    "st.shiga-u.ac.jp",
    "shiga-u.ac.jp",
    "0009-0004-8305-6436",  # the author's ORCID iD, printed on the paper
    "orcid.org/0009-0004-8305-6436",
    "github.com/souldrive7",
    "@anonymous.invalid",  # the placeholder committer of the anonymous mirror (reserved TLD, not an address)
    '"thesis"',  # the quoted macro stem of the factorial's headline sentence (\nFxThesis...) in scripts/make_factorial_display.py; the word alone stays caught
    # third-party public references cited by the paper or used by the code
    "raw.githubusercontent.com/tsoumakas",  # MULAN benchmark mirror
    "github.com/tsoumakas",  # MULAN upstream
    "github.com/takuomatsubara",  # WGBoost reference implementation
    "github.com/microsoft",  # LightGBM
    "github.com/dmlc",  # XGBoost
    "kaggle.com",  # Santander benchmark host
    "download.pytorch.org",
    # public code repositories cited in docs/dead_label_survey.md (implementation survey)
    "github.com/xmc-aalto",  # Ullah et al. 2025 calibration code
    "github.com/boschresearch",  # I-Max (Patel et al. 2021)
    "github.com/ttvand",  # Kaggle Santander 2nd-place solution
    "github.com/kweonwooj",  # Kaggle Santander reproduction
    "github.com/yaxinus",  # Kaggle Santander solution
    "github.com/apryor6",  # Kaggle Santander solution
)

TEXT_EXTS = {
    ".py",
    ".ipynb",  # JSON, and an executed notebook carries absolute paths in its cell outputs
    ".md",
    ".json",
    ".csv",
    ".txt",
    ".bib",
    ".tex",
    ".sh",
    ".ps1",
    ".yml",
    ".yaml",
    ".toml",
    ".cfg",
    ".ini",
    ".cff",
    ".sha256",
    ".log",
    ".aux",
    ".out",
    ".bbl",
    ".blg",
}
SKIP_DIRS = {"__pycache__", ".git", ".venv", "node_modules", ".mypy_cache"}

# Time-zone abbreviations (UTC excepted): a locale hint in --anonymous mode; export_anonymous_mirror.py replaces them in
# the shipped copies of the registered files, and scripts/check_build_gates.py bans them from the paper's body.
TIMEZONE_ABBREVIATIONS: tuple[str, ...] = (
    "JST", "KST", "HKT", "SGT", "IST", "AEST", "AEDT", "ACST", "AWST", "NZST", "NZDT",
    "EST", "EDT", "CST", "CDT", "MST", "MDT", "PST", "PDT", "AKST", "AKDT", "HST",
    "GMT", "BST", "WET", "WEST", "CET", "CEST", "EET", "EEST", "MSK",
)

# --anonymous: tokens that identify the author, the public release or the tools, and wording that names
# another public version of the paper. Third-party arXiv ids ("arXiv 2411.04276") are not matched; arXiv DOIs
# (10.48550/arXiv.*) are, because the arXiv version's own DOI has that form and the mirror cites none.
ANON_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "identity",
        re.compile(
            r"goto|akifumi|shiga|souldrive7|s6025131|0009-0004|10\.5281|2271914[89]|22721960|8069900|2609\.13810|10\.48550/arxiv"
            r"|anthropic|claude|codex|openai|msc-thesis|\"?\bthesis\b(?! sentence)\"?|alienware|expertbook|zenodo|github\.com/souldrive7"
            r"|reweighting-induced|slippage in one-vs-rest rankers|oddslip|odds-shift",  # the arXiv title, its running head and the package name
            re.IGNORECASE,
        ),
    ),
    (
        "version_leak",
        re.compile(
            r"arxiv (?:release|version|upload|text|macros|preprint|ancillary|figures?|bundle|source)|arxiv v\d|first (?:release|public release)|canonical \(arxiv\)|publications/arxiv"
            r"|(?m:^[0-9a-f]{7} *&)"  # a development commit hash in a Table S-P row
            r"|publications/full-paper|ecir revision|make_bundle\.sh|make_ecir\.sh|CITATION\.cff|\.zenodo\.json",
            re.IGNORECASE,
        ),
    ),
    # deviation C58 (10): a time-zone abbreviation is a locale hint; the mirror's copies of the registered files replace
    # them (export_anonymous_mirror.py). UTC is the paper's convention and stays. Whole words, case-sensitive.
    ("timezone", re.compile(r"\b(?:" + "|".join(TIMEZONE_ABBREVIATIONS) + r")\b")),
]
# In --anonymous mode only third-party hosts stay allowlisted.
ANON_ALLOWLIST: tuple[str, ...] = tuple(a for a in ALLOWLIST if not any(t in a for t in ("shiga", "0009-0004", "souldrive7")))


ACTIVE_ALLOWLIST: tuple[str, ...] = ALLOWLIST
ANONYMOUS = False


def _allowlisted(matched_text: str) -> bool:
    low = matched_text.lower()
    return any(a in low for a in ACTIVE_ALLOWLIST)


def _pdf_text(path: Path) -> str | None:
    try:
        r = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    except OSError:
        return None
    return r.stdout if r.returncode == 0 else None


def scan_file(path: Path) -> list[tuple[str, int, str]]:
    if path.suffix.lower() == ".pdf":
        text = _pdf_text(path)
        if text is None:
            return [("pdf", 0, "pdftotext unavailable or failed: PDF text not scanned")]
    else:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except (OSError, UnicodeDecodeError):
            return []
    findings: list[tuple[str, int, str]] = []
    patterns = PATTERNS + ANON_PATTERNS if ANONYMOUS else PATTERNS
    for i, line in enumerate(text.splitlines(), start=1):
        for name, pat in patterns:
            for m in pat.finditer(line):
                hit = m.group(0)
                if _allowlisted(hit):
                    continue
                findings.append((name, i, hit if len(hit) <= 200 else hit[:200] + "..."))
    return findings


def is_ignored(path: Path, root: Path) -> bool:
    return subprocess.run(
        ["git", "-C", str(root), "check-ignore", "--no-index", "-q", "--", str(path.relative_to(root))],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    ).returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Release-safety / PII scanner.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--anonymous", action="store_true", help="scan an anonymous mirror: identity tokens, version leaks, PDF text")
    args = parser.parse_args()
    global ANONYMOUS, ACTIVE_ALLOWLIST
    if args.anonymous:
        ANONYMOUS = True
        ACTIVE_ALLOWLIST = ANON_ALLOWLIST
    root: Path = args.root.resolve()
    if not root.is_dir():
        sys.stderr.write(f"[check_release_safety] root not found: {root}\n")
        return 1
    n_scanned = n_dirty = total = 0
    for path in sorted(root.rglob("*")):
        if path.is_dir() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if is_ignored(path, root):
            continue
        if path.suffix.lower() not in TEXT_EXTS and not (ANONYMOUS and path.suffix.lower() == ".pdf"):
            continue
        n_scanned += 1
        findings = scan_file(path)
        if findings:
            n_dirty += 1
            total += len(findings)
            sys.stderr.write(
                f"[check_release_safety] {path.relative_to(root)}: {len(findings)} match(es)\n"
            )
            if args.verbose:
                for name, lineno, snippet in findings:
                    sys.stderr.write(f"  L{lineno}  [{name}]  {snippet}\n")
    if n_dirty:
        sys.stderr.write(
            f"[check_release_safety] FAIL: {total} match(es) in {n_dirty} of {n_scanned} text file(s).\n"
        )
        return 1
    sys.stdout.write(f"[check_release_safety] OK: 0 matches across {n_scanned} text file(s).\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
