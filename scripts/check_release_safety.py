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
deviation C58 (10)), and PDF files are scanned through pdftotext. Mirror v11 adds: release names and the package's
version number, the submission system's name, transfer folders and session-transcript file names, the prose phrase
of an earlier title in its space form (matched over the whole text, so also across a line break of a PDF), and any
hexadecimal token of seven or more digits that is a prefix of a commit of the public repository's history.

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
    # mirror v11: strings an external review of mirror v10 found, each replaced by the exporter and kept out by these.
    # Release names of the package and of the paper's versions, and the exporter's own earlier replacement text.
    (
        "release_name",
        re.compile(r"\bv0\.\d+\.\d+\b|\bthe v\d+ release\b|\bcited by v\d+\b|\b\d+ before this submission\b", re.IGNORECASE),
    ),
    # The package's version number: the mirror ships 0.0.0 (the released number leads to the public package).
    ("package_version", re.compile(r"(?:__version__|\bversion) = \"(?!0\.0\.0\")\d[^\"]*\"")),
    # The submission system's name, a transfer folder between the two workstations, and the file names of a session
    # transcript (the mirror names them transcript_1 .. transcript_4).
    (
        "process_name",
        re.compile(
            r"easychair|transfer/(?:aw|eb|ws[ab])_to_(?:aw|eb|ws[ab])|session_[0-9a-f]{8}-[0-9a-f]{4}|subagents/agent-|tool-results/",
            re.IGNORECASE,
        ),
    ),
    # A placeholder the exporter's text leaves for the paper branch to fill; it must never reach a reviewer.
    ("todo_marker", re.compile(r"TODO\(lead\)")),
]
# --anonymous patterns matched against the whole text of a file rather than line by line, so that a phrase wrapped over
# a line break (the PDFs' text above all) is seen. The prose phrase shared with an earlier title, in its space form
# (the hyphenated form is in "identity"); "log-odds shift" is ordinary vocabulary, also when "log-" ends the line before.
ANON_TEXT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("prose_phrase", re.compile(r"(?<!log-)(?<!log-\n)odds\s+shift", re.IGNORECASE)),
]
# In --anonymous mode only third-party hosts stay allowlisted.
ANON_ALLOWLIST: tuple[str, ...] = tuple(a for a in ALLOWLIST if not any(t in a for t in ("shiga", "0009-0004", "souldrive7")))

# --anonymous, mirror v11: the public repository's commit history. A commit of that history printed in the mirror (in
# full or as a prefix of seven or more hexadecimal digits) would lead a search engine from the mirror to the named
# repository, so the scan fails on any. The history is the union of `git rev-list` over PUBLIC_REFS (the public main
# branch and the two release tags); the list is carried here so that the scan does not depend on the objects being
# present, and public_commits() adds whatever `git rev-list` returns when they are (tests compare the two).
PUBLIC_REFS: tuple[str, ...] = (
    "d179237a808b02bea6c7bf7282f3fd1dc4dd9399",  # the public main branch
    "366b1e0defb26817bc66187021057fb0d885ae3c",  # the first release tag
    "5ca000fe34878ced08979d014ae5deaeb6ca9901",  # the second release tag
)
PUBLIC_COMMITS: tuple[str, ...] = (
    "02f45c4958a12e6f996c97a96b3ad1db1c0b2010", "09009ce6f824708d54250ae6378cde99cc6ef941", "0ad61349c25808464b43a72c1749ab17d841f792",
    "12b0fcd32ca6df0cf17077bfb10b364422aecc09", "1fc50114f28e29e8badb2b6f4db143c9ad347525", "2a2cd9eed426b727115833a82bce72dc710c3bf4",
    "2f24467e7930a43e73df0ed1fa1b98db3301e5ed", "366b1e0defb26817bc66187021057fb0d885ae3c", "38060077814dfec03abc61cc7e9abc6532f0db56",
    "3a8fe936a71c03436ed876ffe7545d8c843c13ef", "3aa0e51094853a0dfed0bfdd171612d2de6cfa7d", "4301866d16e8a6e7b23e36502eea408d4efc398d",
    "45f54f7a469af21085b5d0fd61c437c5f3bd3690", "4b7a85dfde1a989bf594621f52fc2d541678379e", "5ca000fe34878ced08979d014ae5deaeb6ca9901",
    "6162b162ca08b0d8f2f9f60d6a4e66441173fe93", "711fcbe45483631468be28d196ccf276576500aa", "7f23d8c00967a73cbdbf1a470eddfcdf52c205c6",
    "8b301e39a29042d287083e9ae2bcc99c1925f695", "8dfd49d0afc70c5543905b60d8ffb65e55c88ac3", "90eb27c5bea56eb2b64024e799451c8988bf44d1",
    "9334bbab17f1fd55baa748691e94d9759d51fe9c", "9b1c1a1442575138e23e82f97c705f6046bf9aa5", "9b6bbfd11415fd2f9834bf6f9b552cd51fa5a497",
    "aa07b73784d92763e3213f92d246a063927bfcb9", "ad875e0e717ce1106f26049a981d64fad8109ac1", "af21208b2b92b17eee0c8412f9e75e3fa17d5ea7",
    "c0eaddf6463941772f4f4e1391cf454b322bd59c", "c33c1bf39c9b583bcb23b879b309886337126c78", "c735e6a59adcd3f2e76739c202ae05572552aa3e",
    "c95965dfbfe144843f701f2de6056b51dde8d28f", "cd7d93f41c096ef161f2aa2b04a81b15395d1317", "d179237a808b02bea6c7bf7282f3fd1dc4dd9399",
    "d8d6b3ed587701e10c2016004a954ffa793c6922", "e688cc50eece11fa5934b25ca0060b9f126e635a", "f054ffb9cbd68352f46711878dc647f0185a992c",
    "f22a34e20ac6d228ac0fa6be6b158b41a9e7c7be", "fe707528f995b7f4cb66445415e111bd83a8247e",
)
COMMIT_TOKEN_RE = re.compile(r"(?<![0-9a-f])[0-9a-f]{7,40}(?![0-9a-f])")


def public_commits(repo: Path | None = None) -> tuple[frozenset[str], bool]:
    """The public history as a set of 40-digit commit names: the carried list, united with `git rev-list` of PUBLIC_REFS
    in repo (default: this repository) when the objects are present. The flag says whether git answered."""
    repo = Path(__file__).resolve().parent.parent if repo is None else repo
    try:
        r = subprocess.run(["git", "-C", str(repo), "rev-list", *PUBLIC_REFS], capture_output=True, text=True)
    except OSError:
        return frozenset(PUBLIC_COMMITS), False
    if r.returncode != 0:
        return frozenset(PUBLIC_COMMITS), False
    return frozenset(PUBLIC_COMMITS) | {line.strip() for line in r.stdout.splitlines() if line.strip()}, True


def _by_prefix(commits) -> dict[str, tuple[str, ...]]:
    by: dict[str, tuple[str, ...]] = {}
    for c in sorted(commits):
        by[c[:7]] = by.get(c[:7], ()) + (c,)
    return by


PUBLIC_BY_PREFIX: dict[str, tuple[str, ...]] = _by_prefix(PUBLIC_COMMITS)  # main() refreshes it from public_commits()


def public_commit_hits(line: str) -> list[str]:
    """Hexadecimal tokens of seven or more digits in the line that are a prefix of a public commit's name. A token of
    decimal digits only that is the integer or the fractional part of a decimal number (a digit and a point beside it)
    is a number, not a commit name, and is skipped."""
    hits = []
    for m in COMMIT_TOKEN_RE.finditer(line):
        tok = m.group(0)
        cands = PUBLIC_BY_PREFIX.get(tok[:7])
        if not cands or not any(c.startswith(tok) for c in cands):
            continue
        if tok.isdigit():
            a, b = m.start(), m.end()
            if (a >= 2 and line[a - 1] == "." and line[a - 2].isdigit()) or (b + 1 < len(line) and line[b] == "." and line[b + 1].isdigit()):
                continue
        hits.append(tok)
    return hits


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
        if ANONYMOUS:
            findings += [("public_commit", i, tok) for tok in public_commit_hits(line)]
    if ANONYMOUS:
        for name, pat in ANON_TEXT_PATTERNS:
            for m in pat.finditer(text):
                findings.append((name, text.count("\n", 0, m.start()) + 1, " ".join(m.group(0).split())))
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
    global ANONYMOUS, ACTIVE_ALLOWLIST, PUBLIC_BY_PREFIX
    if args.anonymous:
        ANONYMOUS = True
        ACTIVE_ALLOWLIST = ANON_ALLOWLIST
        commits, from_git = public_commits()
        PUBLIC_BY_PREFIX = _by_prefix(commits)
        sys.stdout.write(
            f"[check_release_safety] public history: {len(commits)} commit(s) "
            f"({'git rev-list and the carried list' if from_git else 'the carried list only: git rev-list of the public refs failed'})\n"
        )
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
        # --anonymous also reads the PDFs' text and the files without an extension (LICENSE, the dot files, the marker)
        if path.suffix.lower() not in TEXT_EXTS and not (ANONYMOUS and path.suffix.lower() in (".pdf", "")):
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
