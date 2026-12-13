#!/usr/bin/env python
"""Export the anonymous mirror of this repository for double-anonymous review (ECIR 2027).

The mirror is built as an ALLOWLIST: only the files named below are copied, so nothing that carries the
author's identity, the public release history or the other paper versions can travel by omission (audit
round 2, R3/R5). The shipped documents are then rewritten by exact, counted string replacements, the
registered files' copies are redacted and recorded in prereg/prereg_redaction.txt (deviation C58 (10)), the
compiled ECIR PDFs are added, a manifest is written, and `check_release_safety.py --anonymous` scans the
whole tree (PDF text included) for identifying tokens. Any leftover fails the export.

Mirror v11 (the rewrite guard): every rewrite of every shipped file is recorded, by class and count, and every shipped
file whose bytes differ from the committed file is listed with both hashes in REDACTIONS.txt at the mirror's root (the
registered files under prereg/ stay in prereg/prereg_redaction.txt). After the manifest the export checks itself
(verify_export): every shipped file equals the committed file or is listed in one of the two records with both hashes
matching; the files of class G0 (the timestamped files, every file whose committed SHA-256 is printed in another shipped
file or in the PDFs, and an explicit list) are byte-identical to the commit; the plan digest every result JSON records
equals the registered file's; the stamped files' hashes are those prereg/timestamps/README.md prints. The scan adds the
comparison with the public repository's commit history. Any failure stops the export.

Usage (from the repository root):

    python scripts/export_anonymous_mirror.py --out <dir> [--anon-url URL] [--with-pdfs] [--no-git]
    python scripts/export_anonymous_mirror.py --verify <dir>

--out         destination directory (must not exist, or must be a previous export of this script)
--anon-url    the anonymous.4open.science URL, substituted for the GitHub URL where a URL is needed
--with-pdfs   include publications/ecir/{main,supplement}.pdf (build them with make_ecir.sh first)
--no-git      do not initialise a git repository with a single anonymous commit in <dir>
--verify      run the self-check and the anonymity scan on an existing export (or a copy of one) against this
              repository's HEAD; nothing is written

Exit code 0 only when every step passed.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = ".anonymous_mirror"
GITHUB_URL = "https://github.com/souldrive7/odds-shift-slippage"

# ---------------------------------------------------------------- the allowlist
ALLOW_PREFIXES = (
    "code/",
    "prereg/",  # the plans Table S-P of the supplement names; without them the register cannot be checked
    "src/",
    "tests/",
    "publications/shared/figures/",
    "artifacts/results/canonical/",
    "artifacts/results/regpop/",  # R-POP (PREREG_v3_rpop): the result files behind Supp. Table S-R
    # mirror v2 (2026-09-29): the opened factorial analyses (their SHA-256 are the inputs factorial_display.json lists),
    # the C55 (6) and C64 diagnostics and the PREREG_v10 outputs, from which Table 1, Fig. 1 and the body macros regenerate
    "artifacts/results/factorial/",
    # PREREG_v16 (deviation C126): the sealed analyses of the re-partitioned replicates, the two pilot gates and the two
    # checkpoint manifests; deviation C126 prints their SHA-256, so they ship byte-identical (G0 (2))
    "artifacts/results/resplit/",
)
ALLOW_FILES = {
    # deviation C36 points a reader at this log; without it the claim cannot be checked
    "artifacts/results/capsel_invocations.log",
    # deviations C113 (4) and C117 (1): the factorial's analysis invocation history, every line with its machine and source
    "artifacts/results/factorial_invocations_history.log",
    # REPRODUCE.md tells a reviewer to run this one; it names no machine and no local path
    "scripts/check_capsel_arrays.py",
    # deviation C39 names this gate; it reads only result files and generated macros
    "scripts/check_claims.py",
    "README.md",
    "DATA.md",
    "REPRODUCE.md",
    "LICENSE",
    "requirements.txt",
    "pyproject.toml",
    "publications/shared/make_tables.py",
    "publications/shared/verify_numbers.py",
    "publications/shared/tex2txt.py",
    "publications/shared/make_fig1.py",
    "publications/shared/make_fig_regime.py",
    "publications/shared/make_fig_mulan.py",
    "publications/shared/make_fig_regime_twin.py",
    "publications/shared/make_fig2.py",
    "data/PRIMARY_ARRAYS.sha256",
    "data/instacart/SHA256SUMS_raw.txt",
    "data/instacart/results/eda.json",
    "docs/dead_label_survey.md",  # the implementation survey behind Supplement Table S7
    "data/santander/customer_ids/customer_ids_te.npz.report.json",  # the T3 guard report (hashes and counts only)
    "scripts/build_primary_arrays.py",
    "scripts/check_result_provenance.py",
    # deviation C58 (10): the display the factorial's macros, tables and figures are generated from (Supp. S8, Tables S-F to S-I)
    "scripts/make_factorial_display.py",
    "scripts/make_crossed_display.py",  # PREREG_v11-v13: the extension's display macros (crossed_numbers.tex)
    "scripts/make_halves_display.py",
    "scripts/make_seed_display.py",  # PREREG_v15: a second learner seed at the registered cells (seed_numbers.tex, Supp. Table S-AA)
    "scripts/make_resplit_display.py",  # PREREG_v16: the re-partitioned replicates (resplit_numbers.tex, Supp. Table S-RS); tests/test_resplit.py imports it
    "scripts/forensic_v13.py",  # C79
    # mirror v2: the rest of the submitted body's display chain (Table 1, Fig. 1, Fig. 2, the diagnostic and calsel macros)
    # and the scripts the shipped tests load
    "scripts/compact_table1.py",
    "scripts/make_fig_forest.py",
    "scripts/make_calsel_display.py",
    "scripts/make_diagnostic_displays.py",
    "scripts/make_label_diagnostic_table.py",
    "scripts/make_slippage_diagnostic_table.py",
    "scripts/make_slippage_macros.py",
    "scripts/make_margin_sensitivity_table.py",
    # deviation C113 (5): the seed-check merge C98 (1) names, and the display scripts of C99 and C106 (their outputs ship already)
    "scripts/merge_seed_checks.py",
    "scripts/make_halves_macros.py",
    "scripts/make_keep_interval_macros.py",
    "scripts/make_keep_facts_macros.py",  # deviation C118: the sizes behind the two keeps, the first-tree counts' denominators
    "scripts/make_default_cost_macros.py",
    "scripts/make_margin_summary_macros.py",  # deviation C110 (2)
    # deviation C115: the body's verdict table; since B9 (--layout plain) Table 2, tab_verdict_plain_body.tex, .json and
    # tab_verdict_plain_macros.tex (the default layout writes B8.0.2's tab_verdict_ladder_body.tex, shipped but not typeset)
    "scripts/make_verdict_ladder_table.py",
    # deviation C116: the hand wording of the analysis day (C42 (e), (g)), which prereg/timestamps/ dates; no rewrite touches it
    "docs/ecir_capsel_hand_wording.md",
    "publications/shared/make_fig_configmap.py",
    "publications/shared/make_fig1_slippage.py",
    "publications/shared/make_fig_capsel.py",
    "publications/shared/make_fig_capsweep.py",
    "publications/shared/make_fig_mechanism.py",
    "publications/shared/make_fig_scope.py",
}
ALLOW_GLOBS = ("data/*/*/*/run_meta.json",)
# Paths that must never appear in the mirror, whatever the allowlist says (asserted after the copy).
NEVER = (
    "CITATION.cff",
    ".zenodo.json",
    "RELEASE_CHECKLIST.md",
    "REPORT.md",
    "SHA256SUMS.txt",  # the repository manifest; the mirror writes its own
    ".github/*",
    "docs/audit_response*",
    "docs/ecir_plan.md",
    "docs/handoff*",
    "publications/README.md",
    "publications/arxiv/*",
    "publications/full-paper/*",
    "publications/ecir/*.tex",
    "publications/ecir/*.py",
    "publications/ecir/*.sh",
    "publications/ecir/submission/*",
    "scripts/export_*",
    "scripts/check_release_safety.py",
    "scripts/transfer_arrays.ps1",
    "scripts/receive_arrays.py",
    "scripts/pack_arrays_for_zenodo.py",
    "tex/*",
)
# tests of what the mirror does not ship (the export, the LaTeX build gates, the abstract extractor), left out of the
# "tests/" prefix: their fixtures hold the very tokens the anonymous scan catches (2026-09-29)
SKIP_FILES = {
    "tests/test_anonymous_mirror.py", "tests/test_build_gates.py", "tests/test_make_abstract.py",
    # mirror v11: a test of the title's copies in files the mirror does not ship; its comments name the submission system
    "tests/test_pipeline_names.py",
    # mirror v11: the schematic of an earlier layout and its preview. No shipped PDF uses them (no ECIR source inputs
    # the file), and their one label is the prose phrase the scan now rejects
    "publications/shared/figures/fig0_schematic.tex",
    "publications/shared/figures/fig0_schematic_preview.png",
    # mirror v11: the wide decomposition figure of an earlier layout (make_fig1.py without --ecir). No shipped PDF
    # uses it, its bar label prints that phrase, and the mirror's make_fig1.py would regenerate it with another label
    "publications/shared/figures/fig1_decomposition_mechanism.pdf",
    "publications/shared/figures/fig1_decomposition_mechanism.png",
}

PKG, PKG_ANON = "oddslip", "wtslip"  # the released package name is searchable; the mirror ships it under a neutral name

# ---------------------------------------------------------------- mirror v11: the rewrite guard
# G0: never rewritten. The export stops if the shipped bytes of one of these differ from the committed file.
#   (1) the four files the OpenTimestamps proofs date (prereg/timestamps/README.md prints their SHA-256);
#   (2) computed at export time (hash_cited): every shipped file whose committed SHA-256, in full or as a prefix of 16
#       or more hexadecimal digits, is printed in another shipped text file or in the text of the two PDFs;
#   (3) the explicit list below: code fixed by a registration commit and shipped byte-identical, the hash ledgers and
#       the invocation logs.
# The registered files prereg/*.md are exempt from (2): their rewrites are recorded with both hashes (G1). PREREG_v2 is
# both registered and stamped; it stays byte-identical by (1).
STAMPED = (
    "prereg/PREREG_v2_capsel.md",
    "docs/ecir_capsel_hand_wording.md",
    "code/capsel_draw_slippage.py",
    "code/capsel_secondary_metrics.py",
)
G0_EXPLICIT = (
    "code/mulan_factorial.py",  # its SHA-256 prints in the supplement
    "scripts/make_calsel_display.py",  # byte-identical to its registration commit (PREREG_v10)
    "code/factorial_calsel.py",  # byte-identical to its registration commit (PREREG_v10)
    "data/PRIMARY_ARRAYS.sha256",
    "data/instacart/SHA256SUMS_raw.txt",
    "artifacts/results/capsel_invocations.log",
    "artifacts/results/factorial_invocations_history.log",
)
STAMP_README = "prereg/timestamps/README.md"
# G1: rewritten only with a record. Every shipped file that differs from the committed file is listed in RECORD_ALL
# (prereg/*.md: in REDACTION_RECORD, whose format the supplement and a test rely on).
RECORD_ALL = "REDACTIONS.txt"
PDFS = ("publications/ecir/main.pdf", "publications/ecir/supplement.pdf")

# ---------------------------------------------------------------- rewrites: (file, old, new, expected count)
# An optional fifth element names the class of the replaced text for the records; without it rewrite_label(old) does.
EXACT: list[tuple] = [
    (
        "README.md",
        "This repository holds the code, the result files and the LaTeX source of\n\n"
        "> **Odds-Shift Slippage in One-vs-Rest Rankers: Diagnosing and Repairing Reweighting-Induced Top-$K$ Errors**\n"
        "> Akifumi Goto ([0009-0004-8305-6436](https://orcid.org/0009-0004-8305-6436)),\n"
        "> Graduate School of Data Science, Shiga University, Hikone, Japan.\n"
        "> 2026. arXiv preprint (identifier to be added).\n"
        "> Code and results archived on Zenodo under the concept DOI [10.5281/zenodo.22719148](https://doi.org/10.5281/zenodo.22719148) (all versions; v0.4.0: [10.5281/zenodo.22719149](https://doi.org/10.5281/zenodo.22719149)).\n",
        "This repository holds the code, the result files and the compiled PDFs of\n\n"
        "> **Does a Class Weight Pay? A Matched-Twin Audit of Weighted Configurations in Boosted One-vs-Rest Top-K Ranking**\n"
        "> Anonymous submission to ECIR 2027.\n\n"
        # mirror v11 (T6), the reviewer's first screen: the quick links (the result files of the registered audit first),
        # the integrity command, one command that regenerates the verdict table, and the guide to prereg/ -- all within the
        # first 30 lines (a test counts them); the TL;DR follows (README_TLDR), the library block moves down
        "**Reviewer quick links:** [main paper](publications/ecir/main.pdf) · [online supplement](publications/ecir/supplement.pdf) · "
        "[reviewer's path: every display of the paper](#reviewers-path-the-submitted-papers-displays) · "
        "[result files](artifacts/results/factorial/) (the registered audit; the diagnostics: [canonical](artifacts/results/canonical/)) · "
        "[plans and deviations](prereg/README.md) · [reproduction map](REPRODUCE.md) · [data and provenance](DATA.md) · "
        "[integrity ledger](SHA256SUMS.txt) · [what this mirror redacts](REDACTIONS.txt)\n\n"
        "**Check it yourself** (no training and no data download; from the repository root):\n\n"
        "```bash\n"
        "sha256sum -c SHA256SUMS.txt                                             # every shipped file is intact\n"
        "pip install -r requirements.txt                                         # the pinned versions\n"
        "python scripts/make_verdict_ladder_table.py --layout plain --out <dir>  # Table 2, the registered verdicts: regenerated\n"
        "                                                                        # from artifacts/results/factorial/ and checked\n"
        "```\n\n"
        "How the plans, the deviations log and the time stamps fit together, and which plans have no third-party time\n"
        "anchor: [`prereg/README.md`](prereg/README.md). Every other display of the paper: [\"Reviewer's path\"](#reviewers-path-the-submitted-papers-displays) below.\n",
        1,
    ),
    (
        "README.md",
        "| Version | Where | Format |\n|---|---|---|\n"
        "| Canonical (arXiv) | [`publications/arxiv/`](publications/arxiv/) | acmart, 10 pages incl. references + supplement |\n"
        "| ECIR 2027 submission | [`publications/ecir/`](publications/ecir/) | LNCS, 12 pages + references, anonymised |\n"
        "| Archived long version | [`publications/full-paper/`](publications/full-paper/) | acmart, 14 + 7 pages, frozen |\n"
        "| Anonymous review mirror | exported by `scripts/export_anonymous_mirror.py` (an allowlist of this tree plus the two ECIR PDFs) | review-only; superseded by this repository after notification |\n\n"
        "See [`publications/README.md`](publications/README.md) for how the three share one set of numbers and\n"
        "figures. The recipe is packaged as a small library:\n",
        "The submitted PDFs are `publications/ecir/main.pdf` (12 pages + references) and\n"
        "`publications/ecir/supplement.pdf`; every result number in them is a macro of `publications/shared/figures/numbers.tex`\n"
        "or a cell of a generated table body, regenerated from the result files by `publications/shared/make_tables.py`\n"
        "(the typed exceptions are listed in `REPRODUCE.md`). The recipe is also packaged as a small library (its section below).\n",
        1,
    ),
    (
        "README.md",
        "code rather than from a result file: seven macros, named under Verify below. `make_bundle.sh` refuses\n"
        "to pack the arXiv upload if the number gate fails (a plain `pdflatex` run does not call the gate).\n",
        "code rather than from a result file: seven macros, named under Verify below. `publications/shared/verify_numbers.py`\n"
        "is the gate: it regenerates the macro file and every table body and fails if the macro file differs.\n",
        1,
    ),
    (
        "README.md",
        "publications/arxiv/       main.tex, supplement.tex, make_bundle.sh -- the canonical (arXiv) version\n"
        "publications/ecir/        main.tex, supplement.tex (+ supplement_extra.tex, the ECIR-only S8), make_ecir.sh,\n"
        "                          make_abstract.py -- the anonymised LNCS version for ECIR 2027\n"
        "publications/full-paper/  main.tex, supplement.tex -- the archived long version (frozen)\n"
        "publications/shared/      figures/ (numbers.{tex,json}, every tab_*.tex, every fig*.pdf) shared by all versions\n",
        "publications/ecir/        main.pdf, supplement.pdf -- the submitted PDFs (the LaTeX sources are not in this mirror)\n"
        "publications/shared/      figures/ (numbers.{tex,json}, every tab_*.tex, every fig*.pdf) the PDFs are generated from\n",
        1,
    ),
    (
        "README.md",
        "            verify_numbers.py (the number gate, run over every version)\n",
        "            verify_numbers.py (the number gate), tex2txt.py (flattens a .tex source with the macros expanded)\n",
        1,
    ),
    (
        "README.md",
        "docs/       dead_label_survey.md, the implementation survey behind Supplement Table S7\n"
        "tests/      test_oddslip.py, test_topk_metrics.py\n"
        "scripts/    check_release_safety.py (the scan this repository is exported through), export_anonymous_mirror.py\n"
        "            (the allowlist export for double-anonymous review), build_primary_arrays.py, check_result_provenance.py\n",
        "docs/       dead_label_survey.md, the implementation survey behind Supplement Table S7\n"
        "tests/      test_oddslip.py, test_topk_metrics.py\n"
        "scripts/    build_primary_arrays.py (the array ledger), check_result_provenance.py (its check)\n",
        1,
    ),
    (
        "README.md",
        "REPORT.md       a stub; that map now lives in REPRODUCE.md only\n"
        "RELEASE_CHECKLIST.md  the pre-push checks and their expected output\n"
        "requirements.txt      the pinned versions the result JSON is byte-identical under\n"
        "CITATION.cff, LICENSE  citation metadata; MIT, code and documentation only\n"
        "SHA256SUMS.txt  hash of every other file in this repository\n",
        "requirements.txt      the pinned versions the result JSON is byte-identical under\n"
        "LICENSE         MIT, code and documentation only\n"
        "REDACTIONS.txt  every file of this mirror that differs from the development repository's commit, with both hashes\n"
        "SHA256SUMS.txt  hash of every other file in this mirror (the export marker aside)\n",
        1,
    ),
    (
        "README.md",
        "To rebuild the PDFs:\n\n"
        "```bash\n"
        "python publications/shared/verify_numbers.py                    # macro file and table bodies (all versions)\n"
        "(cd publications/shared && python make_fig1.py && python make_fig_regime.py && python make_fig2.py && python make_fig_mulan.py)\n"
        "cd publications/arxiv                                           # or full-paper / ecir\n"
        "for doc in main supplement; do\n"
        "  pdflatex $doc && bibtex $doc && pdflatex $doc && pdflatex $doc\n"
        "done\n"
        "```\n\n"
        "The supplement is built too because it travels with the upload as an ancillary PDF.\n"
        "`make_bundle.sh` runs the gate and both of those builds itself (not the figure scripts — the figure\n"
        "PDFs are shipped), packs the arXiv upload\n"
        "(`main.tex`, `main.bbl`, the figures and table bodies `main.tex` actually pulls in, and the compiled\n"
        "supplement as the ancillary file `anc/supplement.pdf`), and compiles the packed copy standalone as a\n"
        "check. The ECIR version is built by `publications/ecir/make_ecir.sh` (same gate, the freeze check against\n"
        "the arXiv macros, the 12-page check, the anonymity checks, the submission copies).\n\n"
        "## Citation and license\n\n"
        "AI tools (Claude, Codex) were used for coding, language editing and manuscript review, as disclosed in the paper's\n"
        "Acknowledgments; every analysis, number and citation was produced or verified by the author.\n\n"
        "Every release is archived on Zenodo under the concept DOI [10.5281/zenodo.22719148](https://doi.org/10.5281/zenodo.22719148); v0.4.0 is [10.5281/zenodo.22719149](https://doi.org/10.5281/zenodo.22719149), and v0.4.1 (the arXiv text) is [10.5281/zenodo.22721960](https://doi.org/10.5281/zenodo.22721960).\n\n"
        "See `CITATION.cff`. Code and documentation are under the MIT license (`LICENSE`); the datasets keep\n"
        "their own terms.\n",
        "To regenerate the numbers and figures behind the PDFs (the LaTeX sources are not part of this mirror):\n\n"
        "```bash\n"
        "python publications/shared/verify_numbers.py                    # macro file diffed; table bodies checked by the second sha256sum -c\n"
        "(cd publications/shared && python make_fig1.py && python make_fig_regime.py && python make_fig2.py && python make_fig_mulan.py)\n"
        "```\n\n"
        "## License\n\n"
        "Code and documentation are under the MIT license (`LICENSE`); the datasets keep their own terms.\n",
        1,
    ),
    (
        "REPRODUCE.md",
        "- **Not shipped, build them yourself.** `main.pdf`, `supplement.pdf` and `main.bbl`.\n",
        "- **Shipped compiled, not rebuildable here.** `publications/ecir/main.pdf` and `publications/ecir/supplement.pdf`;\n"
        "  the LaTeX sources and `main.bbl` are not in this mirror.\n",
        1,
    ),
    (
        "REPRODUCE.md",
        "It also replaces the old `REPORT.md`, which described the same mapping in a second place and drifted\n"
        "away from this one. `REPORT.md` is now a stub pointing here, and `supplement.tex` names this file.\n",
        "The supplement names this file as the map from each of its tables to the result file behind it.\n",
        1,
    ),
    (
        "REPRODUCE.md",
        "cd ../arxiv                  # the canonical version; full-paper/ and ecir/ build the same way\n"
        "pdflatex main       && bibtex main       && pdflatex main       && pdflatex main\n"
        "pdflatex supplement && bibtex supplement && pdflatex supplement && pdflatex supplement\n"
        "```\n\n"
        "The class is `acmart` (`sigconf,nonacm`) and the bibliography style is `ACM-Reference-Format`, so a\n"
        "TeX installation carrying `acmart` is required; `main.bbl` is not shipped, which is why `bibtex` is\n"
        "not optional. `make_bundle.sh` runs the same steps for both documents and packs the arXiv upload:\n"
        "`main.tex`, `main.bbl`, only the `figures/` files that `main.tex` actually pulls in, and the compiled\n"
        "supplement as the ancillary file `anc/supplement.pdf`. The ECIR version (`publications/ecir/`, class `llncs`,\n"
        "style `splncs04`) is built by `publications/ecir/make_ecir.sh`, which runs the number gate, the freeze check\n"
        "against the arXiv macros, both documents, the 12-page check on the body, the anonymity checks on the sources\n"
        "and the PDF text, and writes the submission copies with their SHA-256.\n\n"
        "The supplement is numbered independently of the main text: sections S1–S7, Tables S1–S18, Fig. S1 (arXiv\n"
        "version); sections S1–S9, Tables S1–S39, the lettered Tables S-D to S-AB (among them S-L, the repair ladder; S-D, the first registered draws; S-P, the register of plans; S-E, the evidence map; S-R, the popularity check) and Figs. S1–S8 (ECIR version, which inlines the S8 results and the S9 proofs).\n",
        "```\n\n"
        "The LaTeX sources are not part of this mirror; the compiled PDFs are under `publications/ecir/`. The number\n"
        "gate `verify_numbers.py` regenerates `figures/numbers.tex` and every table body from the result files, in place, and fails\n"
        "if the macro file differs; `sha256sum -c SHA256SUMS.txt` run afterwards checks the table bodies.\n\n"
        "The supplement is numbered independently of the main text: sections S1–S9, Tables S1–S39, the lettered Tables S-D to S-AB\n"
        "(among them S-L, the repair ladder; S-D, the first registered draws; S-P, the register of plans; S-E, the evidence map;\n"
        "S-R, the popularity check) and Figs. S1–S8 (S8 holds the four-metric, repeat-purchase, raw-margin, wide-grid, XGBoost,\n"
        "Instacart-twin, MLP-seed, longer-training and Corel16k results, the registered factorial and its extensions; S9 the proofs).\n",
        1,
    ),
    (
        "REPRODUCE.md",
        "| The MULAN dose-response summary (Table 2 of the arXiv version; the ECIR version prints the public-pair counts in Table 3 and Section 4) and Supp. Tables S11–S16 (every cell) |",
        "| The MULAN dose-response cells: the public-pair counts of the main text (`\\nnMulanShip…`; Table 3 and Section 4), the public-benchmark paragraph of Supp. S8 and Supp. Tables S11–S16 (every cell) |",
        1,
    ),
    (
        "REPRODUCE.md",
        "| The \"cal. pos.\" column of the MULAN table (arXiv version; median calibration positives per label) |",
        "| The median calibration positives per label of the MULAN datasets (`tab_mulan_compact_body.tex`, not typeset in the submitted PDFs) |",
        1,
    ),
    ("REPRODUCE.md", "`n_fit` column of the MULAN table (arXiv version).", "`n_fit` column of `tab_mulan_compact_body.tex`.", 1),
    ("DATA.md", "(37 at the arXiv release; the ECIR revision adds", "(37 in an earlier version of this repository; the later runs add", 1),
    # mirror v11 (T2): release names, the package's version number, session file names, machine and transfer wording,
    # and the library's identifiers in the README's prose (the identifiers themselves stay in the code and the result files)
    ("publications/shared/make_tables.py", "v0.4.1", "an earlier version", 3, "a release name"),
    ("code/odds_share_draws.py", "frozen at v0.4.1.", "frozen at an earlier version.", 1, "a release name"),
    ("REPRODUCE.md", "**not cited by v3**", "**not cited by the paper**", 1, "a release name"),
    ("REPRODUCE.md", "at the v3 release (the released commit)", "in an earlier version", 1, "a release name"),
    ("pyproject.toml", 'version = "0.5.0"', 'version = "0.0.0"', 1, "the package's version number"),
    (f"src/{PKG_ANON}/__init__.py", '__version__ = "0.5.0"', '__version__ = "0.0.0"', 1, "the package's version number"),
    ("artifacts/results/regpop/TRANSCRIPTS_SHA256.txt", "session_9d3ae40b-0e38-4e29-aba6-2f3983747151.jsonl", "transcript_1", 1, "the file name of a session transcript"),
    ("artifacts/results/regpop/TRANSCRIPTS_SHA256.txt", "subagents/agent-a56018c06a548dd8b.jsonl", "transcript_2", 1, "the file name of a session transcript"),
    ("artifacts/results/regpop/TRANSCRIPTS_SHA256.txt", "tool-results/b3vap6p1e.txt", "transcript_3", 1, "the file name of a session transcript"),
    ("artifacts/results/regpop/TRANSCRIPTS_SHA256.txt", "tool-results/bx98mxgdq.txt", "transcript_4", 1, "the file name of a session transcript"),
    ("REPRODUCE.md", "on a university compute server (GPU), plus the released seed retrained on that server's CPU",
     "on a second machine (GPU), plus the released seed retrained on that machine's CPU", 1, "a description of a machine"),
    ("REPRODUCE.md", "(the Drive copy `transfer/aw_to_eb/eb_instacart_w0.py`; not part of this repository): `python eb_instacart_w0.py --code",
     "(kept with the run records; not part of this repository): `python <wrapper>.py --code", 1, "a transfer path between machines"),
    ("README.md", "top-K loss it explains (`odds_shift_share`) and how\n  much is slippage.",
     "top-K loss it explains (the share field of the returned dictionary) and how\n  much is slippage.", 1, "an identifier of the library in prose"),
    ("README.md", "`calibrate_shared`, `dead_labels`, `elkan_inversion`, `odds_shift`,\n`map_at_k`, `logit` and `sigmoid`.",
     "`calibrate_shared`, `dead_labels`, `elkan_inversion`, the function that applies the shift,\n`map_at_k`, `logit` and `sigmoid`.", 1,
     "an identifier of the library in prose"),
    ("DATA.md", "(34 lines at the arXiv release)", "(34 lines before the later ladders were added)", 1),
    ("DATA.md", "They come from the author's thesis\n   pipeline", "They come from an earlier training\n   pipeline", 1,
     "a phrase about where the training pipeline comes from"),
    ("README.md", "come from scripts of the author's thesis pipeline", "come from scripts of an earlier training pipeline", 1,
     "a phrase about where the training pipeline comes from"),
    ("REPRODUCE.md", "the same data at the LNCS text width with 7-8 pt fonts; the arXiv figures are untouched", "the same data at the LNCS text width with 7-8 pt fonts", 1),
    ("publications/shared/make_fig_regime_twin.py", "The arXiv figure (make_fig_regime.py) is untouched.", "The wide figure (make_fig_regime.py) is untouched.", 1),
    ("publications/shared/make_tables.py", "docs/dead_label_survey_20260907.md\n    # in the thesis repository)", "docs/dead_label_survey.md)", 1,
     "a reference to a file outside this repository"),
    ("publications/shared/make_tables.py", "See docs/audit_20260910_gates.md, Gate 2.", "See the H7 note in REPRODUCE.md.", 1,
     "a reference to a file that is not shipped"),
    ("LICENSE", "Copyright (c) 2026 Akifumi Goto", "Copyright (c) 2026 The Authors", 1, "an author's name"),
    ("pyproject.toml", 'authors = [{ name = "Akifumi Goto" }]', 'authors = [{ name = "Anonymous" }]', 1, "an author's name"),
    ("pyproject.toml", '\n[project.urls]\nRepository = "https://github.com/souldrive7/odds-shift-slippage"\n', "\n", 1, "the repository URL"),
    (
        "publications/shared/verify_numbers.py",
        ")  # every version (full-paper, arxiv, ecir, ...) shares numbers.tex",
        ")  # every paper version shares numbers.tex (no .tex source in the anonymous mirror: the macro check is vacuous there)",
        1,
    ),
    # audit round 11 (D3): the mirror ships no .tex source and is not a git checkout
    (
        "README.md",
        "python publications/shared/verify_numbers.py   # regenerate the numbers, then check the prose\n",
        "python publications/shared/verify_numbers.py   # regenerate the macro file and compare it byte for byte\n",
        1,
    ),
    (
        "README.md",
        "so a stale table body is caught by the `git status --porcelain publications/shared/figures` check below, not by\n   the gate.\n",
        "so a stale table body is caught by running `sha256sum -c SHA256SUMS.txt` again afterwards, not by\n   the gate.\n",
        1,
    ),
    (
        "README.md",
        "3. The prose of both files is scanned for hand-typed result numbers.\n",
        "3. The prose of both files is scanned for hand-typed result numbers.\n\n"
        "This mirror ships no `.tex` source, so steps 2 and 3 have nothing to check here.\n",
        1,
    ),
    (
        "README.md",
        "After the gate has run, `git status --porcelain publications/shared/figures` should be empty: that is the statement\n",
        "After the gate has run, `sha256sum -c SHA256SUMS.txt` should still pass: that is the statement\n",
        1,
    ),
    # locale hint (2026-09-15): the verdict lines are ASCII; the comment named the author's console encoding
    (
        "code/gate_check.py",
        "  # the verdict lines are Japanese; a CP932 console must not garble them",
        "  # a non-UTF-8 console must not garble the verdict lines",
        1,
        "a locale hint",
    ),
]
# Global rewrites over every shipped Markdown file: version-neutral wording (the anonymity scan catches what they miss).
GLOBAL_MD: list[tuple[str, str]] = [
    ("the source of the arXiv Fig. 2 point", "the source of the wide-format Fig. 2 point"),
    ("the source of the arXiv Fig. 2 points", "the source of the wide-format Fig. 2 points"),
    ("The arXiv `make_fig_regime.py`", "The wide-format `make_fig_regime.py`"),
    ("Fig. 2 of the first version", "the wide-format Fig. 2"),
    ("odds-shift", "promised-shift"),  # the coined phrase of the first version's title
    ("the arXiv v1 file", "the first version's file"),
    ("2f24467", "an early commit"),
    ("the arXiv release", "the first release"),
    # prereg/deviations.md records the two workstations by their local names and one local path
    (r"environment `C:\dev\msc-thesis\.venv`", "its virtual environment"),
    # prereg/deviations.md (C42 (b)) names the conference build script, which the mirror does not ship
    ("`publications/ecir/make_ecir.sh`", "the build script"),
    # prereg/PREREG_v3_rpop.md pins its inputs under the local training directories
    (r"Santander (C:\dev\msc-thesis\experiments\santander_product_proxy\)", "Santander (its training output directory)"),
    (r"Instacart (C:\dev\msc-thesis\experiments\instacart_product\)", "Instacart (its training output directory)"),
    # mirror v2: the local input folder of R-POP's Instacart W0 arm (backticked form first)
    (r"`C:\dev\regpop_inputs\instacart_weighted_bfa0_mds5\`", "a local read-only folder"),
    ("C:\\dev\\regpop_inputs\\instacart_weighted_bfa0_mds5\\", "a local read-only folder"),
    ("the Drive copy", "the transfer copy"),
    # mirror v2: no sentence says that an earlier public version or its title exists
    ("without the coined compound of the first public version's title, which the anonymity check screens only in its "
     "two-word form;", "without an identifying compound;"),
    ("without the coined compound of the first public version's title, which", "without the coined compound, which"),
    # mirror v3 (audit F3): the rest of that clause, the pre-push hook sentence, the ledger's snapshot and the P4 heading
    ("a pre-push hook refuses every ref except `main` and release tags on the public remote (the review branch and its tags "
     "stay on the private remote until the review ends)", "a pre-push hook limits the refs that can be pushed"),
    ("described its time by reference to a public snapshot", "described its time by reference to a snapshot"),
    ("the P4 heading no longer uses the compound of the first public title", "the P4 heading no longer uses an identifying compound"),
    ("in which the coined phrase of the first version's title and time-zone abbreviations are", "in which identifying phrases and time-zone abbreviations are"),
    # mirror v2: the survey quotes a third-party write-up; the quotations ship translated
    ('"\u5358\u7d14\u306b binary classification \u00d7 24 \u3068\u8003\u3048\u308b"', '"simply treat it as 24 binary classifications" (translated)'),
    ('"\u9867\u5ba2\u6bce\u306b\u78ba\u7387\u306e\u9ad8\u3044\u4e0a\u4f4d7\u3064\u306eproduct\uff08\u524d\u6708\u5229\u7528\u5206\u306f\u9664\u304f\uff09\u3092submit"', '"submit, per customer, the seven most probable products (excluding those held the previous month)" (translated)'),
    # mirror v2: the diagnostics' fallback folder was named after a workstation (the mirror keeps them at the top level)
    ("eb_diagnostics", "diagnostics"),
    ("The build (publications/ecir/make_ecir.sh) reads", "The build script reads"),
    ("the ECIR revision", "this submission"),
    ("ECIR revision", "this submission"),
    # mirror v11 (T2): the submission system's name (prereg/deviations.md; recorded there), the possessive forms first
    ("the EasyChair", "the submission system's"),
    ("The EasyChair", "The submission system's"),
    ("EasyChair", "the submission system"),
    ("arXiv version", "first version"),
    ("ECIR version", "submitted version"),
    # deviation C116 (4): rows C112-C114 of prereg/deviations.md name the build script unquoted (after the two forms above)
    ("publications/ecir/make_ecir.sh", "the build script"),
    # deviation C125 (10) names the build script by its bare file name
    ("Gates: make_ecir.sh (all checks passed)", "Gates: the build script (all checks passed)"),
    # deviation C127 (6) names the build script by its bare file name once more (after the C125 form above)
    ("make_ecir.sh (all checks)", "the build script (all checks)"),
    # mirror v15 (audit m5, m9): REPRODUCE.md points at the working record and the invocation log the mirror does not ship
    ("rules in `docs/ecir_plan.md` and `prereg/PREREG_v1.md`", "rules in `prereg/ECIR_PLAN_T1-T7_excerpt.md` (the excerpt shipped here) and `prereg/PREREG_v1.md`"),
    ("appends one line to `artifacts/results/factorial_invocations.log`", "appends one line to `artifacts/results/factorial_invocations.log` (the mirror ships its history, `factorial_invocations_history.log`)"),
]
# Written into the mirror as its own .gitignore (the repository's carries version-specific comments).
GITIGNORE = "*.npz\n*.npy\n__pycache__/\n.venv/\n*.pyc\n"

# ---------------------------------------------------------------- deviation C58 (10): the shipped copies of the registered files
# The committed registrations are never edited. The mirror ships a redacted copy of each prereg/*.md: the coined phrase
# of the first version's title (GLOBAL_MD: "promised-shift"), the package name, the workstation names and, here, every
# time-zone abbreviation (UTC excepted; the scan's pattern) replaced by "local time" ("12:00 JST" -> "12:00 local time",
# "(JST)" -> "(local time)"). prereg_redaction.txt in the mirror lists, per file, the SHA-256 of the committed original
# (git show HEAD:<path>, the hash Supp. Table S-P prints) and of the shipped copy, and what was replaced, by the class
# of the token (the record ships in the mirror, so it never spells a token out) with its replacement and count.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_release_safety import TIMEZONE_ABBREVIATIONS  # noqa: E402

PREREG_PREFIX = "prereg/"

# mirror v3 (audit F2, re-audit R1-R3): the shipped registered copies give every clock time in UTC; a local clock time
# next to the UTC time Supp. Table S-P prints for the same commit would give the offset exactly. Calendar dates stay as
# committed (the supplement prints calendar dates too, so moving them would contradict the plans' own dated events).
# Local time was UTC+9 throughout; the commit times are git's.
PREREG_UTC: list[tuple[str, str, str, int]] = [
    ("prereg/PREREG_v1.md", "| Time (JST) |", "| Time (UTC) |", 1),
    ("prereg/PREREG_v1.md", "| 09-15 18:03 |", "| 09-15 09:03 |", 1),
    ("prereg/PREREG_v1.md", "| 09-15 19:16 |", "| 09-15 10:16 |", 1),
    ("prereg/PREREG_v1.md", "| 09-15 20:07 |", "| 09-15 11:07 |", 1),
    ("prereg/PREREG_v1.md", "| 09-15 23:11 |", "| 09-15 14:11 |", 1),
    ("prereg/PREREG_v1.md", "| 09-15 23:47 |", "| 09-15 14:47 |", 1),
    ("prereg/PREREG_v1.md", "| 09-15 19:31 |", "| 09-15 10:31 |", 1),
    ("prereg/PREREG_v1.md", "2026-09-24 23:59 JST", "2026-09-24 14:59 UTC", 1),
    ("prereg/PREREG_v1.md", "(first result 09-15 20:07)", "(first result 09-15 11:07 UTC)", 1),
    ("prereg/PREREG_v4_factorial.md", "2026-10-01 12:00 JST", "2026-10-01 03:00 UTC", 1),
    ("prereg/PREREG_v5_factorial.md", "2026-10-02 12:00 JST", "2026-10-02 03:00 UTC", 1),
    ("prereg/PREREG_v6_factorial.md", "2026-10-02 12:00 JST", "2026-10-02 03:00 UTC", 1),
    ("prereg/PREREG_v8_factorial.md", "12:00 JST;", "03:00 UTC;", 1),
    ("prereg/PREREG_v9_factorial.md", "12:00 JST;", "03:00 UTC;", 1),
    ("prereg/PREREG_v10_calsel.md", "2026-10-02 12:00 JST", "2026-10-02 03:00 UTC", 1),
    # mirror v15 (audit M1): a local clock time printed next to its UTC time gives the offset away; UTC only
    ("prereg/deviations.md", "2026-10-01 20:00 JST (11:00 UTC)", "2026-10-01 11:00 UTC", 1),
    ("prereg/deviations.md", "Opened at 07:4x UTC on 2026-10-03 (16:4x JST)", "Opened at 07:4x UTC on 2026-10-03", 1),
    ("prereg/deviations.md", "the author's approval of 11:1x JST", "the author's approval of 02:1x UTC", 1),
    ("prereg/deviations.md", "(q) 2026-09-21 local time (the new result files carry 2026-09-20 UTC)", "(q) 2026-09-20 UTC (the date the new result files carry)", 1),
    ("prereg/PREREG_v12_folds.md", "complete by 2026-10-02 06:00 JST (21:00 UTC on\n2026-10-01)", "complete by 2026-10-01 21:00 UTC", 1),
    ("prereg/PREREG_v13_halves.md", "Kill: stage 2 not finished by 2026-10-01 06:00 JST", "Kill: stage 2 not finished by 2026-09-30 21:00 UTC", 1),
    ("prereg/PREREG_v13_halves.md", "2026-10-01 06:00 JST for (b)", "2026-09-30 21:00 UTC for (b)", 1),
]
# mirror v11 (T2): a release name in the registered copies, exact and counted, recorded like every other replacement
PREREG_EXACT: list[tuple] = [
    ("prereg/deviations.md", "frozen at v0.4.1 and was not recomputed", "frozen at an earlier version and was not recomputed", 1, "a release name"),
    ("prereg/deviations.md", "(v0.4.1 macros;", "(the macros of an earlier version;", 1, "a release name"),
    # the excerpt of the working record (T1-T7 and their amendment): the entry of the registration names the release
    ("prereg/ECIR_PLAN_T1-T7_excerpt.md", "the v0.4.1 macros stay unchanged", "the macros of an earlier version stay unchanged", 1, "a release name"),
]
# mirror v3 (audit F4): a plan amended after registration; Table S-P prints the hash as registered
REGISTERED_AS = {"prereg/PREREG_v3_rpop.md": "147063e"}


def apply_prereg_utc(out: Path, redactions: "Redactions", only: "set[str] | None" = None) -> int:
    """Step 3 (after EXACT): the PREREG_UTC rewrites, exact and counted, recorded in the redaction record."""
    done = 0
    for rel, old, new, n in PREREG_UTC:
        if only is not None and rel not in only:
            continue
        f = out / rel
        s = f.read_text(encoding="utf-8")
        c = s.count(old)
        if c != n:
            raise SystemExit(f"[export_anonymous_mirror] {rel}: expected {n} occurrence(s) of {old!r}, found {c}")
        f.write_text(s.replace(old, new), encoding="utf-8", newline="\n")
        record_redaction(redactions, rel, "a local time, given in UTC", new, c)
        done += c
    return done


PDF_DATE_RE = re.compile(rb"/(CreationDate|ModDate)(\s*)\(D:(\d{14})([+-])(\d{2})'(\d{2})'\)")


def normalise_pdf_dates(out: Path, keep: set[str], redactions: "Redactions | None" = None) -> int:
    """mirror v3 (audit F1): a figure PDF's /CreationDate or /ModDate with a local offset is rewritten to the same instant
    in UTC ("Z"), padded with spaces after the string so that every byte offset (the xref table) is unchanged. The two
    submission PDFs (keep) are built with a UTC date and matched against their checksums; they are left alone.
    Mirror v11: each rewritten date is recorded (redactions), so the figure PDFs appear in REDACTIONS.txt."""
    from datetime import datetime, timedelta

    fixed = 0
    for f in sorted(out.rglob("*.pdf")):
        rel = f.relative_to(out).as_posix()
        if rel in keep:
            continue
        b = f.read_bytes()

        def sub(m: "re.Match[bytes]") -> bytes:
            key, ws, stamp, sign, hh, mm = m.groups()
            if hh == b"00" and mm == b"00":
                return m.group(0)
            local = datetime.strptime(stamp.decode(), "%Y%m%d%H%M%S")
            off = timedelta(hours=int(hh), minutes=int(mm)) * (1 if sign == b"+" else -1)
            new = b"/" + key + ws + b"(D:" + (local - off).strftime("%Y%m%d%H%M%S").encode() + b"Z)"
            return new + b" " * (len(m.group(0)) - len(new))

        b2, c = PDF_DATE_RE.subn(sub, b)
        if b2 != b:
            assert len(b2) == len(b)
            f.write_bytes(b2)
            fixed += 1
            if redactions is not None:
                changed = sum(1 for m in PDF_DATE_RE.finditer(b) if not (m.group(5) == b"00" and m.group(6) == b"00"))
                record_redaction(redactions, rel, "a PDF date with a local offset", "the same instant in UTC, padded to the same length", changed)
        if re.search(rb"D:\d{14}[+-](?!00'00')\d{2}'\d{2}'", b2):
            raise SystemExit(f"[export_anonymous_mirror] {rel}: a PDF date with a local offset is left")
    return fixed
TIMEZONE_RE = re.compile(r"\b(?:" + "|".join(TIMEZONE_ABBREVIATIONS) + r")\b")
TIMEZONE_REPLACEMENT = "local time"
REDACTION_RECORD = "prereg/prereg_redaction.txt"  # the path the supplement names (deviation C58 (10) paragraph)
Redactions = dict[str, dict[tuple[str, str], int]]  # {shipped path: {(class of the token, replacement): count}}
REWRITE_EXTS = (".md", ".py", ".json", ".ipynb", ".txt", ".toml", ".cfg", ".yml", ".yaml")


# ================================================================ the TL;DR of the mirror's README
# README_TLDR is the one paragraph of the mirror's README that restates the paper: the sentences of the abstract of
# deviation C124 (B9's 199-word abstract; C118-C120's until then), with the paper's closing statement on the diagnostics.
# Do not type a result number here. The numbers of the default-start lead come in as format fields, read at export
# time from the shipped publications/shared/figures/default_cost_numbers.tex (the export fails if that file or one of
# the macros is missing):
#     {n_settings}   \nFxDefaultMapLeadNSettings   the number of settings, in words ("eight")
#     {tuned_min}    \nFxDefaultMapLeadTunedMin    the smallest median lead among the tuned settings
#     {tuned_max}    \nFxDefaultMapLeadTunedMax    the largest
#     {instacart}    \nFxDefaultMapLeadIc          Instacart's fixed cell
# A literal brace in the text must be doubled ({{ }}), as str.format requires. The paragraph ends with a blank line.
TLDR_FIELDS = {
    "n_settings": "FxDefaultMapLeadNSettings",
    "tuned_min": "FxDefaultMapLeadTunedMin",
    "tuned_max": "FxDefaultMapLeadTunedMax",
    "instacart": "FxDefaultMapLeadIc",
}
TLDR_NUMBERS = "publications/shared/figures/default_cost_numbers.tex"
README_TLDR = (
    "**TL;DR.** In a boosted one-vs-rest top-K ranker a per-label class weight comes with a configuration: a start (the\n"
    "initial score), a leaf-step cap and a tree count. A self-registered audit (`prereg/`; the filing order is the\n"
    "supplement's Table S-P) compares each weighted ranker with an unweighted twin, the same learner tuned and calibrated\n"
    "alike, in seven dataset-learner settings and one fixed, untuned Instacart cell, on five overlapping subsamples of one\n"
    "training set. A registered rule keeps the weight only if it wins on one utility fixed in advance (MAP@7 or\n"
    "rare-tercile recall@7) and is within the margin or ahead on the other. Started at the default (each label's prior\n"
    "log-odds), the weight was dropped in all {n_settings} settings; the twin's median MAP@7 lead was {tuned_min} to\n"
    "{tuned_max} (Instacart: {instacart}). Started at the weighted prior, the weight was kept only on bibtex and Instacart;\n"
    "in neither did it lead an unweighted control started alike, at the compared cap and trees (bibtex: cap 2). Analyses\n"
    "filed after the results kept an unweighted model in both, although on bibtex, at the tuned configurations, the draws\n"
    "were unresolved and the weight was ahead on MAP@7 on both training halves. The draws show stability, not\n"
    "significance; none shows that a class weight cannot help. The finite-booster diagnostics (class-weight slippage, a\n"
    "step-budget bound) mark where a weight's shift cannot be realized; they do not predict the verdict.\n\n"
)
README_SHOWS = (
    "## What the paper shows\n\n"
    "The submission's claims, their evidence classes and their limits are stated in `publications/ecir/main.pdf`\n"
    "(Section 2 defines the labels, Sections 3 and 7 give the claims and their limits) and, claim by claim, in the\n"
    "supplement's Table S-E; this README does not restate them. The\n"
    "registered plans and every deviation are in `prereg/` (start with `prereg/README.md`; `prereg/prereg_redaction.txt`\n"
    "lists what this mirror's copies of them redact, and `REDACTIONS.txt` does the same for every other file), and the\n"
    "order of filing is the supplement's Table S-P. Table S-P's caption places `prereg/deviations.md`\n"
    "in the development repository released on de-anonymization; this mirror ships its redacted copy. The repository\n"
    "also holds the single-run diagnostic\n"
    "studies the supplement cites, with their result files under `artifacts/results/canonical/`.\n\n"
    "prereg/timestamps/: Bitcoin-anchored OpenTimestamps proofs (blocks of 2026-09-21 UTC) of PREREG_v2, two of its\n"
    "draw-diagnostic scripts and the analysis day's hand wording, dating them before PREREG_v2's draw results were read\n"
    "(its first results: Table S-P, row P39). PREREG_v4 to PREREG_v15 have no third-party time anchor; `prereg/README.md`\n"
    "says what their order rests on.\n\n"
)


def tldr_fields(mirror_root: Path) -> "dict[str, str]":
    """The format fields of README_TLDR, read from the shipped default_cost_numbers.tex (never typed in this script).
    SystemExit when the file or one of the macros is missing."""
    f = mirror_root / TLDR_NUMBERS
    if not f.is_file():
        raise SystemExit(f"[export_anonymous_mirror] {TLDR_NUMBERS} is missing: the README's TL;DR reads its numbers from it")
    macros = dict(re.findall(r"\\newcommand\{\\n([A-Za-z]+)\}\{([^}]*)\}", f.read_text(encoding="utf-8")))
    absent = [m for m in TLDR_FIELDS.values() if m not in macros]
    if absent:
        raise SystemExit(f"[export_anonymous_mirror] {TLDR_NUMBERS} does not define {', '.join(absent)}")
    return {field: macros[macro] for field, macro in TLDR_FIELDS.items()}


LIBRARY_HEADING = f"## The `{PKG}` library\n\n"  # the development README's heading (the package rewrite follows)


def relocate_library_block(p: Path, redactions: "Redactions | None" = None) -> bool:
    """Mirror v11 (T6): the README's two code blocks of the library (pip install; the three calls) leave the first
    screen and go under the library's own section, unchanged. Each anchor must be found exactly once."""
    s = p.read_text(encoding="utf-8")
    head, mid = "```bash\npip install -e .", "```python\n"
    if s.count(head) != 1 or s.count(LIBRARY_HEADING) != 1:
        sys.stderr.write("[export_anonymous_mirror] README.md: the library's code blocks or its section heading are not unique\n")
        return False
    i = s.index(head)
    j = s.find(mid, i)
    k = s.find("```\n\n", j + len(mid)) if j > 0 else -1
    if j < 0 or k < 0 or s.index(LIBRARY_HEADING) < k:
        sys.stderr.write("[export_anonymous_mirror] README.md: the library's code blocks are not where the export expects them\n")
        return False
    block = s[i:k + len("```\n\n")]
    s = s[:i] + s[k + len("```\n\n"):]
    at = s.index(LIBRARY_HEADING) + len(LIBRARY_HEADING)
    p.write_text(s[:at] + block + s[at:], encoding="utf-8", newline="\n")
    if redactions is not None:
        record_redaction(redactions, "README.md", "the library's code blocks at the top of the page", "(moved under the library's section, unchanged)", 1)
    return True


def rewrite_readme_summaries(p: Path, redactions: "Redactions | None" = None) -> bool:
    """Replace, in the mirror's README, the preprint's TL;DR paragraph with its two figure lines, and its "What the paper
    shows" section, by README_TLDR (its number fields filled from the shipped macro file) and README_SHOWS. Each span
    must be found exactly once."""
    s = p.read_text(encoding="utf-8")
    spans = [("**TL;DR.**", "![MULAN dose-response](publications/shared/figures/fig3_mulan_collapse.png)\n\n", README_TLDR.format(**tldr_fields(p.parent))),
             ("## What the paper shows\n", "## Layout\n", README_SHOWS)]
    for start, end, new in spans:
        if s.count(start) != 1 or s.count(end) != 1:
            sys.stderr.write(f"[export_anonymous_mirror] README.md: the span {start!r} .. {end!r} is not unique\n")
            return False
        i, j = s.index(start), s.index(end)
        j = j + len(end) if end.startswith("![") else j
        s = s[:i] + new + s[j:]
        if redactions is not None:
            record_redaction(redactions, "README.md", "a summary of an earlier version of the paper", new, 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    return True


def redact_timezones(text: str) -> tuple[str, int]:
    """Every time-zone abbreviation of the scan's list replaced by "local time"; the text and the count."""
    return TIMEZONE_RE.subn(TIMEZONE_REPLACEMENT, text)


def rewrite_label(old: str) -> str:
    """The class of a rewritten token, for the redaction record (never the token itself)."""
    low = old.lower()
    if "odds-shift" in low or "odds shift" in low:
        return "an identifying phrase"
    if "c:\\" in low or "c:/" in low:
        return "a local path"
    if "make_ecir" in low:
        return "the build script's name"
    if "easychair" in low:
        return "the submission system's name"
    return "a version-specific phrase"


def record_redaction(redactions: Redactions, rel: str, label: str, new: str, count: int) -> None:
    """One class of replacement in one shipped file (mirror v11: every path, not only prereg/; the records decide
    which file they list)."""
    if count:
        by = redactions.setdefault(rel, {})
        by[(label, new)] = by.get((label, new), 0) + count


def committed_sha256(rel: str, root: Path = ROOT) -> str:
    """SHA-256 of the file as committed at HEAD (git show), the hash deviation C58 (10) and Supp. Table S-P list."""
    data = subprocess.run(["git", "-C", str(root), "show", f"HEAD:{rel}"], check=True, capture_output=True).stdout
    return hashlib.sha256(data).hexdigest()


# ---------------------------------------------------------------- mirror v11: the records and the self-check
def dev_path(rel: str) -> str:
    """The development repository's path of a shipped file (the package folder and its test are renamed in the mirror)."""
    return rel.replace(f"src/{PKG_ANON}/", f"src/{PKG}/").replace(f"test_{PKG_ANON}.py", f"test_{PKG}.py")


def committed_hashes(rels: "list[str]", root: Path = ROOT, rev: str = "HEAD") -> "dict[str, str | None]":
    """{shipped path: SHA-256 of the committed blob at rev, or None when the commit holds no such file}; one
    `git cat-file --batch` for all of them (the bytes are git's, so a checkout's line-ending conversion cannot hide)."""
    rels = list(rels)
    if not rels:
        return {}
    feed = "".join(f"{rev}:{dev_path(r)}\n" for r in rels).encode("utf-8")
    buf = subprocess.run(["git", "-C", str(root), "cat-file", "--batch"], input=feed, check=True, capture_output=True).stdout
    got: dict[str, str | None] = {}
    pos = 0
    for rel in rels:
        nl = buf.index(b"\n", pos)
        head = buf[pos:nl].decode("utf-8", errors="replace")
        pos = nl + 1
        if head.endswith(" missing"):
            got[rel] = None
            continue
        _oid, kind, size = head.rsplit(" ", 2)
        data = buf[pos:pos + int(size)]
        pos += int(size) + 1
        got[rel] = hashlib.sha256(data).hexdigest() if kind == "blob" else None
    return got


def in_prereg_record(rel: str) -> bool:
    """The files REDACTION_RECORD lists: the Markdown files directly under prereg/."""
    return rel.startswith(PREREG_PREFIX) and rel.endswith(".md") and "/" not in rel[len(PREREG_PREFIX):]


def written_by_export() -> "dict[str, str]":
    """Files of the mirror that are no copy of a committed file, with the reason the record prints."""
    w = {
        MARKER: "the export's marker file",
        ".gitignore": "the mirror's own (the development repository's file carries version-specific comments)",
        ".gitattributes": "the mirror's own (every file is checked out byte for byte)",
        "SHA256SUMS.txt": "the mirror's manifest, written last; its hash is not recorded because it lists this file",
        RECORD_ALL: "this file",
        REDACTION_RECORD: "the record of the registered files",
    }
    for name in PDFS:
        w[name] = "compiled from the LaTeX sources, which are not shipped; not a tracked file of the development repository"
    return w


def _shown(new: str) -> str:
    """How a record prints a replacement: short single-line texts quoted, passages described (never a long quotation)."""
    if not new.strip():
        return "(removed)"
    if "\n" in new.strip() or len(new) > 100:
        return f"(a passage written for the mirror, {len(new)} characters)"
    return f'"{new.strip()}"'


def shipped_files(out: Path) -> "list[str]":
    return sorted(p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file() and ".git" not in p.relative_to(out).parts)


def write_redactions_record(out: Path, redactions: Redactions, root: Path = ROOT, rev: str = "HEAD") -> Path:
    """REDACTIONS.txt at the mirror's root: every shipped file whose bytes differ from the committed file (prereg/*.md
    aside: REDACTION_RECORD), with both hashes and the replacements by class and count, and the files the export writes
    itself. Written after every rewrite and before the manifest. A differing file without a recorded replacement is
    listed as such, and verify_export then stops the export."""
    files = [r for r in shipped_files(out) if r not in ("SHA256SUMS.txt", RECORD_ALL)]
    committed = committed_hashes(files, root, rev)
    written = written_by_export()
    lines = [
        "# Every file of this mirror whose bytes differ from the file committed in the development repository at the",
        "# commit the mirror was exported from. Per file: the SHA-256 of the committed file and of the shipped file, and",
        "# what was replaced (the class of the replaced text -> its replacement x count; a passage written for the mirror",
        "# is described, not quoted). The registered files directly under prereg/ are listed the same way in",
        f"# {REDACTION_RECORD}.",
        "#",
        f"# Every shipped file that is listed neither here nor in {REDACTION_RECORD} is byte-identical to the",
        "# development repository's commit. The export checks this for every file and stops otherwise; it also stops",
        "# if a file whose SHA-256 is printed anywhere else in this mirror or in the two PDFs, a timestamped file, a hash",
        "# ledger or an invocation log differs from the commit by a single byte.",
        "#",
        "# Exceptions by construction (section 2): the two compiled PDFs under publications/ecir/, SHA256SUMS.txt,",
        "# .gitattributes, .gitignore, the marker file, this file and the record of the registered files are written by",
        "# the export and are no copy of a committed file. README.md, REPRODUCE.md and DATA.md are committed files in",
        "# which the passages about other versions of the paper, the build and the layout are replaced; they are listed",
        "# in section 1 with both hashes, like every other rewritten file. The package folder src/" + PKG_ANON + "/ and its test",
        "# tests/test_" + PKG_ANON + ".py are committed under the package's original name; sha256_committed is that file's.",
        "",
        "## 1. Shipped files that differ from the committed file",
        "",
    ]
    n_listed = 0
    for rel in files:
        if rel in written or in_prereg_record(rel):
            continue
        have = sha256(out / rel)
        if committed[rel] == have:
            continue
        n_listed += 1
        lines += [f"file: {rel}", f"  sha256_committed: {committed[rel] or '(none: not a file of the commit)'}", f"  sha256_shipped: {have}"]
        if dev_path(rel) != rel:
            lines.append("  renamed: the committed path carries the package's original name")
        reps = redactions.get(rel, {})
        if reps:
            lines += [f"  replaced: {label} -> {_shown(new)} x {c}" for (label, new), c in sorted(reps.items())]
        else:
            lines.append("  replaced: NOT RECORDED")
        lines.append("")
    lines += ["## 2. Files written by the export (no copy of a committed file)", ""]
    for rel in sorted(written):
        if not (out / rel).exists() and rel not in ("SHA256SUMS.txt", RECORD_ALL):
            continue
        lines.append(f"file: {rel}")
        if rel not in ("SHA256SUMS.txt", RECORD_ALL):
            lines.append(f"  sha256_shipped: {sha256(out / rel)}")
        lines += [f"  written: {written[rel]}", ""]
    path = out / RECORD_ALL
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"[export_anonymous_mirror] {RECORD_ALL}: {n_listed} rewritten file(s) outside the registered files")
    return path


def read_record(path: Path) -> "dict[str, dict]":
    """A record parsed: {file: {"sha256_committed", "sha256_shipped", "sha256_as_registered", "replaced": [...], "written"}}."""
    rec: dict[str, dict] = {}
    cur: dict | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("file: "):
            cur = rec.setdefault(line[6:].strip(), {"replaced": []})
        elif cur is not None and line.startswith("  ") and ": " in line:
            key, _, val = line.strip().partition(": ")
            if key == "replaced":
                cur["replaced"].append(val)
            elif key.startswith("sha256_"):
                cur[key] = val.split()[0]
            else:
                cur[key] = val
    return rec


HASH_TOKEN_RE = re.compile(r"(?<![0-9a-f])[0-9a-f]{16,64}(?![0-9a-f])")
BINARY_EXTS = (".pdf", ".png", ".npz", ".npy", ".ots", ".jpg", ".gz", ".zip")


def _pdf_texts(out: Path) -> "dict[str, str | None]":
    """pdftotext of the two submission PDFs that are present ({path: text or None when pdftotext failed})."""
    from check_release_safety import _pdf_text

    return {name: _pdf_text(out / name) for name in PDFS if (out / name).exists()}


def hash_cited(out: Path, committed: "dict[str, str | None]", pdf_texts: "dict[str, str | None]") -> "dict[str, str]":
    """G0 (2): {shipped file: where its committed SHA-256 is printed}, for every shipped file whose committed hash, in
    full or as a prefix of 16 or more hexadecimal digits, occurs in ANOTHER shipped text file or in the PDFs' text. The
    manifest and the two records are not sources (they list hashes by design)."""
    tokens: dict[str, list[tuple[str, str]]] = {}  # first 16 digits -> [(token, source)]
    sources: list[tuple[str, str]] = []
    for rel in shipped_files(out):
        if rel in ("SHA256SUMS.txt", RECORD_ALL, REDACTION_RECORD) or rel.lower().endswith(BINARY_EXTS):
            continue
        try:
            sources.append((rel, (out / rel).read_text(encoding="utf-8")))
        except (OSError, UnicodeDecodeError):
            continue
    sources += [(f"{name} (text)", text) for name, text in pdf_texts.items() if text]
    for src, text in sources:
        for m in HASH_TOKEN_RE.finditer(text):
            tokens.setdefault(m.group(0)[:16], []).append((m.group(0), src))
    cited: dict[str, str] = {}
    for rel, digest in committed.items():
        if not digest:
            continue
        for tok, src in tokens.get(digest[:16], ()):
            if src != rel and digest.startswith(tok):
                cited[rel] = src
                break
    return cited


PLAN_PATH_RE = re.compile(r"^prereg/[A-Za-z0-9_.-]+\.md$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
PLAN_DIGEST_KEYS = ("prereg_sha256", "plan_sha256")  # sibling-key variants; the shipped files use {"path", "commit", "sha256"}


def plan_digests(out: Path, rec: "dict[str, dict] | None" = None, subdirs: "tuple[str, ...]" = ("",)) -> "tuple[int, int, list[str]]":
    """Every plan digest the shipped result JSON records, against REDACTION_RECORD: (digests checked, JSON files that
    name a plan without a digest, mismatches). A digest is a dict {"path": "prereg/<plan>.md", "sha256": <64 hex>}
    (the form the analyses write under "plan"), or a key prereg_sha256 / plan_sha256 beside a string that names the
    plan. It must equal sha256_committed or sha256_as_registered of that plan in the record. rec and subdirs let a
    test run the same check on the development tree (the record built from the commit, the result folders only)."""
    import json

    if rec is None:
        rec = read_record(out / REDACTION_RECORD) if (out / REDACTION_RECORD).exists() else {}
    checked = 0
    named_only = 0
    bad: list[str] = []

    def judge(src: str, plan: str, digest: str) -> None:
        nonlocal checked
        checked += 1
        want = {rec.get(plan, {}).get("sha256_committed"), rec.get(plan, {}).get("sha256_as_registered")} - {None}
        if plan not in rec:
            bad.append(f"{src}: records a digest of {plan}, which {REDACTION_RECORD} does not list")
        elif digest not in want:
            bad.append(f"{src}: the recorded digest of {plan} ({digest[:16]}...) is neither its committed nor its registered hash")

    for f in sorted(q for sub in subdirs for q in (out / sub).rglob("*.json")):
        rel = f.relative_to(out).as_posix()
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        before = checked
        names_plan = False
        stack = [doc]
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                plans = [v for v in o.values() if isinstance(v, str) and PLAN_PATH_RE.match(v)]
                names_plan = names_plan or bool(plans)
                if isinstance(o.get("path"), str) and PLAN_PATH_RE.match(o["path"]) and isinstance(o.get("sha256"), str) and HEX64_RE.match(o["sha256"]):
                    judge(rel, o["path"], o["sha256"])
                for key in PLAN_DIGEST_KEYS:
                    if isinstance(o.get(key), str) and HEX64_RE.match(o[key]):
                        if len(plans) == 1:
                            judge(rel, plans[0], o[key])
                        else:
                            bad.append(f"{rel}: the key {key} stands beside {len(plans)} plan names; cannot tell which plan it digests")
                stack.extend(o.values())
            elif isinstance(o, list):
                stack.extend(o)
        if names_plan and checked == before:
            named_only += 1
    return checked, named_only, bad


# mirror v11 (T2): words the reviewer's guides must not print although other shipped files may. The identifiers of the
# earlier title's family stay in the code and in the result files (they are keys of hashed files), but not in the prose
# of the two README files; the institution word stays where the supplement and the deviations log print it, but not
# in the guides the exporter rewrites.
GUIDE_RULES = (
    (("README.md", "prereg/README.md"), re.compile(r"odds_shift|odds_share|oddsShare"), "an identifier of the earlier title's family"),
    (("README.md", "REPRODUCE.md", "DATA.md", "prereg/README.md"), re.compile(r"university", re.IGNORECASE), "the word for the institution"),
)


def guide_hits(out: Path) -> "list[str]":
    """The GUIDE_RULES violations of an export, one line each."""
    hits = []
    for files, pat, what in GUIDE_RULES:
        for rel in files:
            p = out / rel
            if not p.exists():
                continue
            for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                for m in pat.finditer(line):
                    hits.append(f"{rel}:{i}: {what} ({m.group(0)}) must not appear in this guide")
    return hits


def verify_export(out: Path, root: Path = ROOT, rev: str = "HEAD", stamped: "tuple[str, ...]" = STAMPED,
                  g0_explicit: "tuple[str, ...]" = G0_EXPLICIT, require_g0: bool = True) -> "tuple[list[str], dict]":
    """The export's self-check (PLAN section 2.1, checks 1-4; check 5, the public history, is the scan's):
    1. every shipped file equals the committed file, or is listed in one of the two records with both hashes matching
       and at least one recorded replacement, or is a file the export writes and RECORD_ALL lists as such;
    2. every plan digest a result JSON records equals the registered file's (plan_digests);
    3. every G0 file is byte-identical to the committed file;
    4. the stamped files' hashes are those prereg/timestamps/README.md prints.
    Returns (errors, counts). Nothing is written."""
    errors: list[str] = []
    files = shipped_files(out)
    committed = committed_hashes(files, root, rev)
    have = {rel: sha256(out / rel) for rel in files}
    written = written_by_export()
    rec_all = read_record(out / RECORD_ALL) if (out / RECORD_ALL).exists() else None
    rec_pre = read_record(out / REDACTION_RECORD) if (out / REDACTION_RECORD).exists() else {}
    if rec_all is None:
        return [f"{RECORD_ALL} is missing"], {}
    n_same = n_recorded = n_written = 0
    for rel in files:
        if rel in written:
            n_written += 1
            entry = rec_all.get(rel)
            if entry is None or "written" not in entry:
                errors.append(f"{rel}: written by the export but not listed as such in {RECORD_ALL}")
            elif "sha256_shipped" in entry and entry["sha256_shipped"] != have[rel]:
                errors.append(f"{rel}: its hash differs from the one {RECORD_ALL} records")
            continue
        rec, name = (rec_pre, REDACTION_RECORD) if in_prereg_record(rel) else (rec_all, RECORD_ALL)
        entry = rec.get(rel)
        if committed[rel] is None:
            errors.append(f"{rel}: not a file of the commit and not a file the export writes")
            continue
        if entry is not None and (entry.get("sha256_committed") != committed[rel] or entry.get("sha256_shipped") != have[rel]):
            errors.append(f"{rel}: the hashes in {name} do not match the committed and the shipped file")
            continue
        if have[rel] == committed[rel]:
            n_same += 1
            if entry is not None and name == RECORD_ALL:
                errors.append(f"{rel}: listed in {RECORD_ALL} although it equals the committed file")
            continue
        if entry is None:
            errors.append(f"{rel}: differs from the committed file and is listed in no record")
        elif not [r for r in entry["replaced"] if not r.startswith(("NOT RECORDED", "nothing"))]:
            errors.append(f"{rel}: differs from the committed file but {name} records no replacement")
        else:
            n_recorded += 1
    for name, rec in ((RECORD_ALL, rec_all), (REDACTION_RECORD, rec_pre)):
        for rel in rec:
            if rel not in have and rel not in ("SHA256SUMS.txt", RECORD_ALL):
                errors.append(f"{rel}: listed in {name} but not shipped")
    # G0
    pdf_texts = _pdf_texts(out)
    for name, text in pdf_texts.items():
        if text is None:
            errors.append(f"{name}: pdftotext unavailable or failed, so the hashes printed in the PDF cannot be collected")
    cited = {rel: src for rel, src in hash_cited(out, committed, pdf_texts).items() if not in_prereg_record(rel)}
    g0: dict[str, str] = {rel: f"its SHA-256 is printed in {src}" for rel, src in cited.items()}
    for rel in g0_explicit:
        g0[rel] = "on the explicit list"
    for rel in stamped:
        g0[rel] = "a timestamped file"
    for rel, why in sorted(g0.items()):
        if rel not in have:
            if require_g0:
                errors.append(f"{rel}: a G0 file ({why}) is not shipped")
        elif have[rel] != committed[rel]:
            errors.append(f"{rel}: a G0 file ({why}) differs from the committed file; G0 files are never rewritten")
    # the stamped files against the timestamps README
    stamp_readme = out / STAMP_README
    shipped_stamped = [rel for rel in stamped if rel in have]
    stamped_ok = 0
    if shipped_stamped:
        text = stamp_readme.read_text(encoding="utf-8") if stamp_readme.exists() else ""
        for rel in shipped_stamped:
            if have[rel] not in text:
                errors.append(f"{rel}: its SHA-256 is not the one {STAMP_README} prints")
            else:
                stamped_ok += 1
    # plan digests
    n_digest, n_named, bad = plan_digests(out)
    errors += bad
    # the guides' own rules
    errors += guide_hits(out)
    counts = {"files": len(files), "identical": n_same, "recorded": n_recorded, "written": n_written, "g0": len([r for r in g0 if r in have]),
              "hash_cited": len(cited), "stamped": len(shipped_stamped), "stamped_ok": stamped_ok, "plan_digests": n_digest, "plan_named_only": n_named,
              "plan_mismatches": len(bad)}
    return errors, counts


def report_verification(out: Path, root: Path = ROOT) -> bool:
    """verify_export with its report on stdout/stderr; True when it passed."""
    errors, counts = verify_export(out, root)
    if counts:
        print(f"[export_anonymous_mirror] self-check (1): {counts['files']} files = {counts['identical']} identical to the commit + "
              f"{counts['recorded']} rewritten with a record + {counts['written']} written by the export")
        print(f"[export_anonymous_mirror] self-check (2): plan digests in result JSON: {counts['plan_digests'] - counts['plan_mismatches']} of "
              f"{counts['plan_digests']} equal the registered file's ({counts['plan_named_only']} more JSON files name a plan without a digest)")
        print(f"[export_anonymous_mirror] self-check (3): G0 files {counts['g0']} (of them {counts['hash_cited']} by a printed hash, "
              f"{counts['stamped']} timestamped), all identical to the commit: {not any('G0 file' in e for e in errors)}")
        print(f"[export_anonymous_mirror] self-check (4): stamped files whose SHA-256 {STAMP_README} prints: "
              f"{counts['stamped_ok']} of {counts['stamped']}")
        print("[export_anonymous_mirror] self-check (5), the public commit history: part of the anonymity scan (its 'public history' line)")
    for e in errors:
        sys.stderr.write(f"[export_anonymous_mirror] self-check FAILED: {e}\n")
    return not errors


def apply_exact_rewrites(out: Path, redactions: Redactions, exact: "list[tuple] | None" = None, only: "set[str] | None" = None) -> bool:
    """Step 3: the EXACT rewrites, each with its expected count (a mismatch fails the export), each recorded.
    only: restrict to these files (a test exports the guide documents alone)."""
    for entry in EXACT if exact is None else exact:
        rel, old, new, n = entry[:4]
        if only is not None and rel not in only:
            continue
        label = entry[4] if len(entry) > 4 else rewrite_label(old)
        p = out / rel
        if not p.exists():
            sys.stderr.write(f"[export_anonymous_mirror] {rel}: an exact rewrite names a file that is not shipped\n")
            return False
        s = p.read_text(encoding="utf-8")
        c = s.count(old)
        if c != n:
            sys.stderr.write(f"[export_anonymous_mirror] {rel}: expected {n} occurrence(s), found {c}: {old[:80]!r}\n")
            return False
        p.write_text(s.replace(old, new), encoding="utf-8", newline="\n")
        record_redaction(redactions, rel, label, new, c)
    return True


def apply_global_rewrites(out: Path, redactions: Redactions) -> None:
    """Step 3: the GLOBAL_MD phrase rewrites over every shipped text file (whitespace-tolerant), counted."""
    for old, new in GLOBAL_MD:
        hits = 0
        pat = re.compile(r"\s+".join(map(re.escape, old.split())))  # whitespace-tolerant: line-wrapped phrases too
        for p in sorted(q for q in out.rglob("*") if q.is_file() and q.suffix in REWRITE_EXTS):
            s = p.read_text(encoding="utf-8")
            s2, c = pat.subn(new, s)
            if c:
                hits += c
                p.write_text(s2, encoding="utf-8", newline="\n")
                record_redaction(redactions, p.relative_to(out).as_posix(), rewrite_label(old), new, c)
        print(f"[export_anonymous_mirror] global rewrite {old!r}: {hits} occurrence(s)")


TITLE_PHRASES = (("Odds-Shift Slippage", "Class-Weight Slippage"), ("Odds-shift slippage", "Class-weight slippage"), ("odds-shift slippage", "class-weight slippage"))


def apply_package_rewrites(out: Path, redactions: Redactions) -> int:
    """Step 3b: the package name (searchable; it leads to the named public repository) and the title phrase; the
    number of files touched."""
    pkg_hits = 0
    for p in sorted(out.rglob("*")):
        if p.is_file() and p.suffix in (".md", ".py", ".toml", ".cfg", ".txt", ".ipynb", ".yml", ".yaml"):
            rel = p.relative_to(out).as_posix()
            s_pkg = p.read_text(encoding="utf-8")
            record_redaction(redactions, rel, "the package name", PKG_ANON, s_pkg.count(PKG) + s_pkg.count(PKG.upper()))
            s_new = s_pkg.replace(PKG, PKG_ANON).replace(PKG.upper(), PKG_ANON.upper())
            for phrase, repl in TITLE_PHRASES:
                record_redaction(redactions, rel, "an identifying phrase", repl, s_new.count(phrase))
                s_new = s_new.replace(phrase, repl)
            if s_new != s_pkg:
                pkg_hits += 1
                p.write_text(s_new, encoding="utf-8", newline="\n")
    return pkg_hits


MACHINE_NAMES = (
    (r"workstation A \(EB\)", "workstation A"),
    (r"workstation B \(AW\)", "workstation B"),
    (r"\bEB\b \(workstation A\)", "workstation A"),
    (r"\bAW\b \(workstation B\)", "workstation B"),
    (r"\bEB\b", "workstation A"),
    (r"\bAW\b", "workstation B"),
)


def neutralise_machine_names(out: Path, redactions: Redactions) -> int:
    """Step 3c: the local machine names, only in the registration files and only as whole words; files touched."""
    machine_hits = 0
    for rel in ("prereg/deviations.md", "prereg/PREREG_v1.md", "prereg/PREREG_v2_capsel.md", "prereg/ECIR_PLAN_T1-T7_excerpt.md",
                "prereg/PREREG_v16_resplit.md"):  # mirror v15 (audit m1)
        f = out / rel
        if f.exists():
            t = f.read_text(encoding="utf-8")
            t2 = t
            for _pat, _rep in MACHINE_NAMES:
                t2, c = re.subn(_pat, _rep, t2)
                record_redaction(redactions, rel, "a workstation name", _rep, c)
            if t2 != t:
                machine_hits += 1
                f.write_text(t2, encoding="utf-8", newline="\n")
    return machine_hits


OFFSET_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})([+-])(\d{2}):(\d{2})")
TOKEN_RE = re.compile(r"[\w./*-]*[_/.][\w./*-]*")
MACHINE_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9])(aw|eb)(?![A-Za-z0-9])")
MACHINE_TOKEN = {"aw": "wsB", "eb": "wsA"}  # the MACHINE_NAMES map: AW = workstation B, EB = workstation A
# The prose phrase shared with an earlier title (space form; the hyphenated form is GLOBAL_MD's). "log-odds shift" is
# ordinary vocabulary and stays; a phrase wrapped over a line break keeps its break.
PROSE_PHRASES = (
    (re.compile(r"promised odds(\s+)shift"), r"promised\1shift"),
    (re.compile(r"(?<![Ll]og-)odds(\s+)shift"), r"promised\1shift"),
    (re.compile(r"(?<![Ll]og-)Odds(\s+)shift"), r"Promised\1shift"),
)
PROSE_EXTS = (".md", ".py", ".json", ".ipynb")  # mirror v11: code comments, docstrings and the strings of one result file too


def _to_utc(m: re.Match) -> str:
    from datetime import datetime, timedelta, timezone

    y, mo, d, h, mi, se, sign, oh, om = m.groups()
    off = timedelta(hours=int(oh), minutes=int(om)) * (1 if sign == "+" else -1)
    t = datetime(int(y), int(mo), int(d), int(h), int(mi), int(se), tzinfo=timezone(off)).astimezone(timezone.utc)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def redact_offsets_and_tokens(out: Path, redactions: Redactions) -> tuple[int, int]:
    """Mirror v2, over every shipped .md and .txt: timestamps with a non-zero UTC offset rewritten in UTC (an offset is a
    locale hint), and the workstation abbreviations inside file and folder names (fx_queue_eb.sh -> fx_queue_wsA.sh); the
    counts. Result JSON is never touched (its hashes are cited)."""
    n_off = n_tok = 0
    for p in sorted(q for q in out.rglob("*") if q.is_file() and q.suffix in (".md", ".txt")):
        rel = p.relative_to(out).as_posix()
        t = p.read_text(encoding="utf-8")
        t2, c1 = OFFSET_RE.subn(lambda m: m.group(0) if m.group(8) == "00" and m.group(9) == "00" else _to_utc(m), t)
        c1 = sum(1 for m in OFFSET_RE.finditer(t) if not (m.group(8) == "00" and m.group(9) == "00"))
        record_redaction(redactions, rel, "a local UTC offset", "the same time in UTC", c1)
        c2 = 0

        def _tok(m: re.Match) -> str:
            nonlocal c2
            new, k = MACHINE_TOKEN_RE.subn(lambda x: MACHINE_TOKEN[x.group(1)], m.group(0))
            c2 += k
            return new

        t3 = TOKEN_RE.sub(_tok, t2)
        record_redaction(redactions, rel, "a workstation name", "wsA/wsB", c2)
        if t3 != t:
            p.write_text(t3, encoding="utf-8", newline="\n")
        n_off += c1
        n_tok += c2
    return n_off, n_tok


def rewrite_prose_phrases(out: Path, redactions: Redactions, protected: "set[str] | frozenset[str]" = frozenset()) -> int:
    """Mirror v2: the prose phrase shared with an earlier title, in Markdown. Mirror v11: also in .py, .json and .ipynb
    (comments, docstrings, the verdict strings of one result file), never in a protected (G0) file: the scan then
    reports the phrase there and the export stops. Identifiers (keys of the result files, function and macro names)
    have no space and keep their names. The count."""
    hits = 0
    for p in sorted(q for q in out.rglob("*") if q.is_file() and q.suffix in PROSE_EXTS):
        rel = p.relative_to(out).as_posix()
        if rel in protected:
            continue
        t = p.read_text(encoding="utf-8")
        t2 = t
        for pat, new in PROSE_PHRASES:
            t2, c = pat.subn(new, t2)
            record_redaction(redactions, rel, "an identifying phrase", new.replace(r"\1", " "), c)
            hits += c
        if t2 != t:
            p.write_text(t2, encoding="utf-8", newline="\n")
    return hits


# Mirror v11 (T5): the tests that run a trainer to completion. A trainer records the repository's commit through git
# (code/run_provenance.py), so these carry a skip for a tree without .git and the README names them. A test compares
# this list with the markers in the test files.
GIT_TESTS = (
    "tests/test_instacart_factorial.py::test_draw_pair_fits_what_it_says",
    "tests/test_instacart_factorial.py::test_v5_draw_fits_what_it_says_and_run_meta_is_the_completion_record",
    "tests/test_instacart_factorial.py::test_v6_n0_fits_what_it_says_and_records_its_plan",
    "tests/test_instacart_factorial.py::test_v11_capped_cell_fits_what_it_says_and_records_its_plan",
    "tests/test_santander_v6.py::test_trainer_runs_the_v6_arms_with_checkpoints_and_records_the_plan",
    "tests/test_santander_v9.py::test_trainer_runs_n0_started_at_margin_zero",
    "tests/test_santander_v11.py::test_trainer_runs_v11_n0_with_first_tree_record",
    "tests/test_v12_folds.py::test_fold_guard_and_run",
    "tests/test_v15_seed.py::test_santander_trainer_v15_guards",
)
TESTS_NOTE = (
    "## Running the tests\n\n"
    "`python -m pytest tests -q` (after `pip install -r requirements.txt`) runs the suite on synthetic data and on the\n"
    "shipped result files. It trains toy models only and adds no file to this tree apart from Python's `__pycache__`\n"
    "folders, so `sha256sum -c SHA256SUMS.txt` passes afterwards as before. " + f"{len(GIT_TESTS)} tests" + " run a trainer to completion, and a\n"
    "trainer records the commit of the repository through git; in a downloaded copy, which has no `.git` folder, they are\n"
    "skipped:\n\n" + "".join(f"- `{t}`\n" for t in GIT_TESTS) + "\n"
    "Two more tests read the paper's LaTeX sources, which are not shipped, and skip as well\n"
    "(`tests/test_factorial_display.py::test_c63_print_locations_and_unchanged_registered_text` and\n"
    "`tests/test_verdict_ladder_table.py::test_plain_layout_checks_the_main_text_clauses`), so a downloaded copy reports\n"
    "11 skipped tests.\n\n"
)

# The README's "Reviewer's path". Numbering of the paper (mirror v13, revision ZERO; v12 was B9): Fig. 1 = the per-draw forest
# (make_fig_forest.py --plain), Fig. 2 = the realized share by start and cap (make_fig_configmap.py --plain), Table 1 = the
# four models by weight and start (hand-written, no generator), Table 2 = the registered verdicts as a decision table
# (make_verdict_ladder_table.py --layout plain), Table 3 = the calibration readings under the deployment protocol.
# Sections: 3 the audit and its answer (3.1 after the results, 3.2 robustness), 4 the diagnostics, 5 Recipe, 7 Limitations.
REVIEWER_PATH = """## Reviewer's path: the submitted paper's displays

No command below trains a model; each reads shipped result files. Write to a scratch folder `<dir>` (create it first:
`mkdir -p <dir>`) and compare with `publications/shared/figures/` (`cmp` or `diff`): the tables, macro files and figure
PDFs come out byte for byte, with the two exceptions noted under the table.

| Submitted element | Shipped inputs | Command (from the repository root) |
|---|---|---|
| Table 1 (the four models by weight and start, with the names used in the text: W, W0, the twin N, the start-matched control N0; the same-cap reference R is defined in Section 4) | none: the table is typed by hand in the paper's LaTeX source, which is not shipped | no generator |
| Table 2 (the registered verdicts as a decision table: per setting and start the model the rule keeps, the utilities on which it was ahead and the MAP@7 median; the start-matched control; the two keeps of the weight revisited after the results; `tab_verdict_plain_body.tex`, its sidecar `.json` and `tab_verdict_plain_macros.tex`, the caption's list of the settings compared at cap 2) | `artifacts/results/factorial/*_factorial.json` (25 analyses), `artifacts/results/factorial/crossed/`, and the shipped `factorial_numbers.tex`, `tab_factorial_table2_body.tex`, `crossed_numbers.tex`, `keep_facts_numbers.tex`, `tab_crossed_supp.tex`, `tab_halves_bibtex_supp.tex` | `python scripts/make_verdict_ladder_table.py --layout plain --out <dir>` (it checks every category, kept model and median against those files and refuses on a mismatch; without `--layout plain` it writes `tab_verdict_ladder_body.tex`, the verdict table of an earlier layout, shipped but not typeset) |
| Table 3 (calibrating only the weighted ranker can reverse a comparison: the uncapped LightGBM pairs on Santander and Instacart under the deployment protocol; the counts over the public pairs) | `artifacts/results/canonical/{santander,instacart}_deploy.json`, `artifacts/results/canonical/mulan_dose_response.json` (the public pairs) | `python publications/shared/verify_numbers.py` (below) regenerates `numbers.tex`; the table's cells are its macros `\\ndepNraw`, `\\ndepSraw`, `\\ndepSelkan`, `\\ndepSplIsoPrior`, `\\ndepNplIsoPrior` (Santander) and `\\ndepINraw`, `\\ndepISraw`, `\\ndepISelkan`, `\\ndepISplIsoPrior`, `\\ndepINplIsoPrior` (Instacart), the nine counts `\\nnMulanShip{Raw,Inv,Cal}{TwinAhead,Within,WeightAhead}` (the public pairs), and in its caption `\\nnMulanTwinCells`; the table itself is set by hand over these macros |
| Figure 1 (the registered audit, draw by draw: each draw's difference, both models calibrated) | the same 25 analyses | `python scripts/make_fig_forest.py --plain --in artifacts/results/factorial --out <dir>` (writes `fig_forest_plain.pdf` and `.png`; without `--plain`, `fig_forest_ecir.*`, the figure of an earlier layout) |
| Figure 2 (the realized share of the promised shift by start and leaf-step cap) | `artifacts/results/canonical/`: `twin_realized_shift*.json`, `capsel_extra.json`, `instacart_start_control*.json`, `*_capsweep.json`, and the shipped `numbers.tex` (the values the text prints are checked against it) | `python publications/shared/make_fig_configmap.py --plain --out-dir <dir>` (writes `fig_configmap_plain.pdf`, `.png` and the `.json` sidecar; without `--plain`, `fig_configmap_ecir.*`, the figure of an earlier layout) |
| Supp. Table S-AB (the category table); the factorial sentences of Section 3 (`factorial_numbers.tex`: the rule and the settings with a start-matched control; `tab_factorial_table2_body.tex`) | the same 25 analyses (their SHA-256 are listed under `inputs` in `publications/shared/figures/factorial_display.json`) | `python scripts/make_factorial_display.py --in artifacts/results/factorial --out <dir> --mild-to-conclusion --abstract-free-words 144`, then `python scripts/compact_table1.py --figures <dir>` |
| The slippage and label diagnostics (Section 4, 'In the audit's draws'; Supp. Tables S-K, S-O) | `artifacts/results/factorial/*_slippage_c55_6.json`, `artifacts/results/factorial/label_c64/` | `python scripts/make_diagnostic_displays.py --open-dir artifacts/results/factorial --figures-dir <dir>` |
| The extensions filed after the results (Section 3.1, 'After the Results: The Two Keeps Revisited'; Supp. S8, the PREREG_v11-v13 tables) | `artifacts/results/factorial/crossed/` (20 analyses: the tuned start-matched control N0 on seven settings and the capped Instacart cell), `artifacts/results/factorial/halves/` (30 analyses: the complementary training halves), `artifacts/results/factorial/forensic/forensic_v13.json` (C79) | `python scripts/make_crossed_display.py --in artifacts/results/factorial/crossed --out <dir>` reproduces every macro of `crossed_numbers.tex` except the twelve first-tree counts (`FirstTreeConstBstar`, `NzeroCapBstar`), which the script reads with `--n0-root` from the N0 training outputs' `run_meta.json` (not shipped; N0's selected caps on corel5k and bookmarks and their counts print in Section 3.1 of the main text, all twelve in Supp. S8); `python scripts/make_halves_display.py --in artifacts/results/factorial/halves --out <dir> --prefix <prefix>` with `<prefix>` one of `mulan_bibtex_v13_halves_`, `mulan_corel16k_v13_halves_`, `mulan_corel5k_v13_halves_`, `mulan_enron_v13_halves_`, `santander_lgbm_v12_folds_` writes `tab_halves_supp.tex`, which equals the shipped `tab_halves_{bibtex,corel16k,corel5k,enron,sant}_supp.tex` for that prefix. `forensic_v13.json` is shipped as computed: `scripts/forensic_v13.py` reads the prediction arrays and `run_meta.json` files of the training runs, which are not shipped, so it cannot be re-run here |
| The sizes behind the two keeps (Sections 3 and 3.1) and the denominators of the first-tree label counts (Supp. S8; deviation C118; `keep_facts_numbers.tex`) | `artifacts/results/factorial/mulan_bibtex_n0_bstar_factorial.json`, `crossed/mulan_bibtex_v11_n0twin.json`, `crossed/mulan_bibtex_v11_n0_vs_n.json`, `halves/mulan_bibtex_v13_halves_bstar_w0_vs_n0.json`, `calsel/calsel_mulan_bibtex.json`, and `first_tree/first_tree_counts.json` (labels in all, labels fitted and labels whose first tree was constant, on corel5k and bookmarks: a summary of the N0 training outputs' `run_meta.json`, which are not shipped; it records their SHA-256) | `python scripts/make_keep_facts_macros.py --out <dir>` (it checks each value against the category or the macro the paper already prints) |
| A second learner seed at the registered cells (Section 3.2, Robustness; Supp. Table S-AA, the PREREG_v15 paragraph) | `artifacts/results/factorial/seed/` (six fixed-cell analyses of Santander LightGBM under random_state 2 and the benchmarks' byte-identity comparisons with the registered files) | `python scripts/make_seed_display.py --in artifacts/results/factorial/seed --registered artifacts/results/factorial --bench artifacts/results/factorial/seed/mulan_v15_seed_check_all.json --out <dir>` reproduces `seed_numbers.tex` and `tab_seed_supp.tex` |
| The re-partitioned replicates on the four benchmarks (Section 3.2, Robustness, one sentence; Section 7, one sentence; Supp. Table S-RS and the PREREG_v16 paragraph; opened by deviation C126) | `artifacts/results/resplit/` (the four sealed analyses, one per benchmark, with their logs; the two pilot-gate files; the two checkpoint manifests) and the registered analyses in `artifacts/results/factorial/` | `python scripts/make_resplit_display.py --in artifacts/results/resplit --registered artifacts/results/factorial --out <dir>` reproduces `resplit_numbers.tex`, `tab_resplit_body.tex`, `resplit_display.json` and `resplit_summary.md` |
| The default-start MAP@7 lead: range and Instacart's value (abstract; deviations C106, C110 (1), C118; `default_cost_numbers.tex`, which also holds the count of settings beyond the margin in every draw, printed in the abstract until C118) | `artifacts/results/factorial/*_factorial.json` (B* of the seven tuned settings, Instacart's fixed cell) and the shipped `factorial_numbers.tex` | `python scripts/make_default_cost_macros.py --out <dir>` (it checks every median against the macro `factorial_numbers.tex` prints) |
| The margin-grid sentence (Section 3.2: the one keep a doubled rare-tercile margin drops; deviation C110 (2); `margin_summary_numbers.tex`) | `artifacts/results/factorial/margin_sensitivity/margin_sensitivity.json` | `python scripts/make_margin_summary_macros.py --out <dir>` |
| The complementary-halves sentence (Section 3.2) and the keep-interval counts (Supp. Table S-E; deviation C99) | `artifacts/results/factorial/halves/` and the registered analyses `mulan_bibtex_factorial.json`, `instacart_factorial.json` | `python scripts/make_halves_macros.py --out <dir>` and `python scripts/make_keep_interval_macros.py --out <dir>` reproduce `halves_numbers.tex` and `keep_interval_numbers.tex` (without `--out` they write over the shipped files) |
| Calibrated re-selection and the serving adjustment (Sections 3.1 and 3.2; Supp. S8) | `artifacts/results/factorial/calsel/` | `python scripts/make_calsel_display.py artifacts/results/factorial/calsel/calsel_*.json --out-dir <dir>` (this script does not create `<dir>`: `mkdir -p <dir>` first) |
| Every other number (`numbers.tex`) | `artifacts/results/canonical/` | `python publications/shared/verify_numbers.py` (below; it has no output folder and rewrites `publications/shared/figures/numbers.tex`, `numbers.json` and every `tab_*.tex` in place) |

The first exception: the median ln w_j of the two Santander settings needs the training runs' `run_meta.json` (`--prior-meta`),
which are not shipped, so two macros the paper does not print, the uncompacted numeric table's ln w column and one layout
comment come out empty or different; every macro and table cell the paper prints is identical. `--abstract-free-words 144`
reproduces the shipped file byte for byte; it sets only two word-count macros that the paper does not print (they
count an earlier abstract and enter no display). The test `tests/test_factorial_display.py` also reads these analyses.

The second exception: the verdict table's sidecar `tab_verdict_plain_body.json` records the outcome of the script's
check of the paper's LaTeX source, which this mirror does not ship: its field `main_tex_clauses` reads "skipped: no
main.tex ..." here and "ok" in the shipped file; the table body and its macro file are identical.

""" + TESTS_NOTE
GUIDE_SPANS = (
    ("README.md",
     "every result number in them is a macro of `publications/shared/figures/numbers.tex`\n"
     "or a cell of a generated table body, regenerated from the result files by `publications/shared/make_tables.py`\n"
     "(the typed exceptions are listed in `REPRODUCE.md`).",
     "their result numbers are macros or table cells generated under `publications/shared/figures/`: `numbers.tex` from\n"
     "`artifacts/results/canonical/` by `publications/shared/make_tables.py`, and the factorial, diagnostic and calsel macros\n"
     "and Table 2 (the registered verdicts) from `artifacts/results/factorial/` (\"Reviewer's path\" below; the typed exceptions are listed in `REPRODUCE.md`)."),
    ("README.md", "python -m pytest tests -q   # 8 tests",
     "python -m pytest tests/test_wtslip.py tests/test_topk_metrics.py -q   # the library's tests (the full suite needs requirements.txt)"),
    ("README.md", "## Verify the paper's numbers in one minute\n", REVIEWER_PATH + "## Verify the paper's numbers in one minute\n"),
    ("README.md",
     "            make_fig1.py (Fig. 1), make_fig_regime.py (Fig. 2), make_fig_mulan.py (Fig. 3), make_fig2.py (Supp. Fig. S1);\n"
     "            --ecir on the first three writes the LNCS-width variants (fig*_ecir.pdf) the submitted version uses\n",
     "            make_fig_configmap.py --plain (the submission's Fig. 2); make_fig1.py, make_fig2.py, make_fig_capsel.py and the\n"
     "            rest draw the supplement's figures and those of an earlier layout (REPRODUCE.md, \"Build the paper\")\n"),
    ("README.md", "tests/      test_wtslip.py, test_topk_metrics.py",
     "tests/      the test suite (\"Running the tests\" above)"),
    ("README.md", "scripts/    build_primary_arrays.py (the array ledger), check_result_provenance.py (its check)",
     "scripts/    build_primary_arrays.py (the array ledger), check_result_provenance.py (its check);\n"
     "            make_verdict_ladder_table.py --layout plain (Table 2), make_fig_forest.py --plain (Fig. 1),\n"
     "            make_factorial_display.py + compact_table1.py (Supp. Table S-AB and the factorial macros),\n"
     "            make_diagnostic_displays.py and make_calsel_display.py (the body's diagnostic and calsel macros)\n"
     "artifacts/results/factorial/  the opened factorial analyses and their diagnostics (inputs of the lines above)\n"
     "prereg/     the registered plans, the deviations log and their records (prereg/README.md)"),
    ("README.md",
     "(cd publications/shared && python make_fig1.py && python make_fig_regime.py && python make_fig2.py && python make_fig_mulan.py)",
     "(cd publications/shared && python make_fig1.py && python make_fig_regime.py && python make_fig2.py && python make_fig_mulan.py)  # earlier-layout and supplement figures\n"
     "# the submitted body's Table 2, Fig. 1, Fig. 2 and the factorial macros: \"Reviewer's path\" above"),
    # mirror v11: the REPRODUCE preface and its figure lines are now written for the submitted version in the development
    # file itself (REPRODUCE.md, "Build the paper"), so the spans that used to correct them here are gone
)


def rewrite_reviewer_guides(out: Path, redactions: "Redactions | None" = None) -> bool:
    """Mirror v2: README's statements about where the numbers come from, the test command, the layout and a
    "Reviewer's path" table for the submitted body's displays; REPRODUCE's figure map. Each span must occur once."""
    for rel, old, new in GUIDE_SPANS:
        p = out / rel
        t = p.read_text(encoding="utf-8")
        if t.count(old) != 1:
            sys.stderr.write(f"[export_anonymous_mirror] {rel}: expected one {old[:70]!r}, found {t.count(old)}\n")
            return False
        p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
        if redactions is not None:
            record_redaction(redactions, rel, "a passage of the reviewer's guide (numbering, commands, layout)", new, 1)
    return True


def redact_prereg(out: Path, redactions: Redactions) -> list[str]:
    """Step 3d (deviation C58 (10)): the time-zone abbreviations in the shipped copies of prereg/*.md; the files touched."""
    touched = []
    prereg = out / "prereg"
    for p in sorted(prereg.glob("*.md")) if prereg.is_dir() else []:
        rel = p.relative_to(out).as_posix()
        t2, c = redact_timezones(p.read_text(encoding="utf-8"))
        if c:
            p.write_text(t2, encoding="utf-8", newline="\n")
            touched.append(rel)
            record_redaction(redactions, rel, "a time-zone abbreviation", TIMEZONE_REPLACEMENT, c)
    return touched


def write_redaction_record(out: Path, redactions: Redactions, root: Path = ROOT) -> Path:
    """prereg/prereg_redaction.txt in the mirror (deviation C58 (10); the supplement names this path): per shipped registered file, the SHA-256 of the
    committed original and of the shipped copy, and the replaced tokens by class with their replacement and count; a
    copy shipped unchanged says so. Written after every rewrite, before the manifest, so that it is listed and scanned."""
    lines = [
        "# The registered files (prereg/) as shipped in this mirror (deviation C58 (10)). The committed originals are never",
        "# edited; each shipped copy replaces tokens that could identify the authors or their machines. Per",
        "# file: the SHA-256 of the original as committed (the hash the supplement's Table S-P prints) and of the shipped",
        "# copy, and what was replaced (the class of the token -> its replacement x count). Every other byte is unchanged.",
        "# A plan amended after its registration also lists its hash as registered (sha256_as_registered).",
        "# Two files of the folder are listed the same way although they are not registrations: README.md (a guide) and",
        "# ECIR_PLAN_T1-T7_excerpt.md (an excerpt of a working record; Table S-P prints no hash of either).",
        "",
    ]
    prereg = out / "prereg"
    for p in sorted(prereg.glob("*.md")) if prereg.is_dir() else []:
        rel = p.relative_to(out).as_posix()
        lines += [f"file: {rel}", f"  sha256_committed: {committed_sha256(rel, root)}", f"  sha256_shipped: {sha256(p)}"]
        if rel in REGISTERED_AS:  # amended after registration: Table S-P prints the hash as registered
            data = subprocess.run(["git", "-C", str(root), "show", f"{REGISTERED_AS[rel]}:{rel}"], check=True, capture_output=True).stdout
            lines.append(f"  sha256_as_registered: {hashlib.sha256(data).hexdigest()}  (Table S-P; the committed file adds a dated deviation section)")
        reps = redactions.get(rel, {})
        if reps:
            lines += [f'  replaced: {label} -> "{new}" x {c}' for (label, new), c in sorted(reps.items())]
        else:
            lines.append("  replaced: nothing (the shipped copy equals the committed file)")
        lines.append("")
    path = out / REDACTION_RECORD
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return path


def apply_rewrites(out: Path, redactions: Redactions, anon_url: str = "", only: "set[str] | None" = None,
                   protected: "set[str] | frozenset[str]" = frozenset()) -> bool:
    """Step 3 of the export, in its order: every rewrite of the copied tree, each recorded in redactions by class and
    count. False when a counted anchor does not match. only restricts the counted rewrites to the files named (a test
    exports the guide documents alone and reads the result); protected are the G0 files the prose-phrase step skips."""
    tag = "[export_anonymous_mirror]"
    # 3. exact, counted rewrites
    if not apply_exact_rewrites(out, redactions, only=only):
        return False
    # 3a. the mirror README's summaries describe the submission, not the earlier preprint (author's approval,
    # 2026-09-29): the preprint's TL;DR, its two figures and its "What the paper shows" section are replaced; the
    # library's code blocks leave the first screen (mirror v11)
    if not relocate_library_block(out / "README.md", redactions):
        return False
    if not rewrite_readme_summaries(out / "README.md", redactions):
        return False
    utc_hits = apply_prereg_utc(out, redactions, only)
    print(f"{tag} local times given in UTC in the registered copies: {utc_hits}")
    if not apply_exact_rewrites(out, redactions, PREREG_EXACT, only):
        return False
    apply_global_rewrites(out, redactions)
    # 3b. the package name: it is searchable and leads to the named public repository
    pkg_hits = apply_package_rewrites(out, redactions)
    print(f"{tag} package name and title phrase rewritten in {pkg_hits} file(s): {PKG} -> {PKG_ANON}")
    # 3c. the local machine names, only in the registration files and only as whole words
    machine_hits = neutralise_machine_names(out, redactions)
    print(f"{tag} machine names neutralised in {machine_hits} registration file(s)")
    # 3d. deviation C58 (10): the time-zone abbreviations in the shipped copies of the registered files
    touched = redact_prereg(out, redactions)
    print(f"{tag} time-zone abbreviations replaced in {len(touched)} registration file(s)")
    # 3d'. mirror v2: UTC offsets, workstation tokens in file names, the prose phrase, the reviewer guides
    n_off, n_tok = redact_offsets_and_tokens(out, redactions)
    n_prose = rewrite_prose_phrases(out, redactions, protected)
    print(f"{tag} UTC offsets rewritten: {n_off}; workstation tokens in names: {n_tok}; prose phrase: {n_prose}")
    if not rewrite_reviewer_guides(out, redactions):
        return False
    if anon_url:
        for p in sorted(out.rglob("*.md")) + sorted(out.rglob("*.py")) + sorted(out.rglob("*.toml")):
            s = p.read_text(encoding="utf-8")
            if GITHUB_URL in s:
                record_redaction(redactions, p.relative_to(out).as_posix(), "the repository URL", anon_url, s.count(GITHUB_URL))
                p.write_text(s.replace(GITHUB_URL, anon_url), encoding="utf-8", newline="\n")
    return True


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files"], check=True, capture_output=True, text=True).stdout
    return [line.strip() for line in out.splitlines() if line.strip()]


def allowed(rel: str) -> bool:
    if rel in SKIP_FILES:
        return False
    if rel in ALLOW_FILES or rel.startswith(ALLOW_PREFIXES):
        return True
    return any(fnmatch.fnmatch(rel, g) for g in ALLOW_GLOBS)


def never(rel: str) -> bool:
    return any(fnmatch.fnmatch(rel, pat) for pat in NEVER)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--anon-url", default="")
    ap.add_argument("--with-pdfs", action="store_true")
    ap.add_argument("--no-git", action="store_true")
    ap.add_argument("--verify", type=Path, help="check an existing export (or a copy) against this repository's HEAD and scan it; writes nothing")
    args = ap.parse_args()
    if (args.out is None) == (args.verify is None):
        ap.error("give exactly one of --out and --verify")
    if args.verify is not None:
        target = args.verify.resolve()
        if not (target / MARKER).exists():
            sys.stderr.write(f"[export_anonymous_mirror] {target} is not an export of this script (no {MARKER})\n")
            return 1
        ok = report_verification(target)
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_release_safety.py"), "--anonymous", "--root", str(target), "--verbose"])
        if not ok or r.returncode != 0:
            sys.stderr.write("[export_anonymous_mirror] verification FAILED\n")
            return 1
        print(f"[export_anonymous_mirror] verification OK: {target}")
        return 0
    out: Path = args.out.resolve()

    # 0. a clean working tree for the shipped files (the mirror must equal a commit)
    dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain"], check=True, capture_output=True, text=True).stdout
    dirty_shipped = [l for l in dirty.splitlines() if allowed(l[3:].strip().strip('"'))]
    if dirty_shipped:
        sys.stderr.write("[export_anonymous_mirror] uncommitted changes in shipped files:\n" + "\n".join(dirty_shipped) + "\n")
        return 1

    # 1. destination
    if out.exists():
        if not (out / MARKER).exists():
            sys.stderr.write(f"[export_anonymous_mirror] {out} exists and is not a previous export; refusing\n")
            return 1
        import os
        import stat

        def _force(func, path, _exc):  # Windows: git objects are read-only
            os.chmod(path, stat.S_IWRITE)
            func(path)

        shutil.rmtree(out, onerror=_force)
    out.mkdir(parents=True)
    (out / MARKER).write_text("written by scripts/export_anonymous_mirror.py\n", encoding="utf-8", newline="\n")

    # 2. copy the allowlist
    files = tracked_files()
    shipped = [f for f in files if allowed(f)]
    for rel in shipped:
        if never(rel):
            sys.stderr.write(f"[export_anonymous_mirror] allowlist and NEVER overlap: {rel}\n")
            return 1
        dst = out / rel.replace(f"src/{PKG}/", f"src/{PKG_ANON}/").replace(f"test_{PKG}.py", f"test_{PKG_ANON}.py")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dst)
    (out / ".gitignore").write_text(GITIGNORE, encoding="utf-8", newline="\n")
    print(f"[export_anonymous_mirror] copied {len(shipped)} of {len(files)} tracked files")

    # 2b. mirror v11: the files no rewrite may touch, known before the rewrites start (the self-check computes the set
    # again on the finished mirror; this one lets the prose-phrase step leave a G0 file alone, so that the scan names it)
    pdf_texts0: dict[str, str | None] = {}
    if args.with_pdfs:
        from check_release_safety import _pdf_text

        pdf_texts0 = {name: _pdf_text(ROOT / name) for name in PDFS if (ROOT / name).exists()}
    copied = shipped_files(out)
    protected = set(STAMPED) | set(G0_EXPLICIT) | {
        rel for rel in hash_cited(out, committed_hashes(copied), pdf_texts0) if not in_prereg_record(rel)}
    print(f"[export_anonymous_mirror] files no rewrite may touch (G0): {len(protected & set(copied))}")

    # 3. the rewrites, each recorded by class and count
    redactions: Redactions = {}  # what every shipped copy changed (deviation C58 (10); mirror v11: all paths)
    if not apply_rewrites(out, redactions, args.anon_url, protected=protected):
        return 1
    print("[export_anonymous_mirror] rewrites applied")
    # 3e. the record of the registered files' redaction (after every rewrite, before the manifest and the scan)
    rec = write_redaction_record(out, redactions)
    print(f"[export_anonymous_mirror] {rec.name}: {sum(1 for r in redactions if in_prereg_record(r))} registration file(s) with replacements")

    # 4. the PDFs
    if args.with_pdfs:
        for name in ("main.pdf", "supplement.pdf"):
            src = ROOT / "publications" / "ecir" / name
            if not src.exists():
                sys.stderr.write(f"[export_anonymous_mirror] missing {src} (run make_ecir.sh)\n")
                return 1
            dst = out / "publications" / "ecir" / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        # the PDFs are not tracked, so the dirty-tree guard cannot see them: compare them with the checksums of
        # the copies in publications/ecir/submission, which make_ecir.sh writes at the end of a build
        sums = ROOT / "publications" / "ecir" / "submission" / "SHA256SUMS.txt"
        if sums.exists():
            want = {}
            for line in sums.read_text(encoding="utf-8").splitlines():
                digest, _, fname = line.partition(" ")
                key = "main.pdf" if "_full_" in fname else "supplement.pdf" if "_supplement_" in fname else None
                if key:
                    want[key] = digest.strip()
            for name, digest in want.items():
                have = hashlib.sha256((out / "publications" / "ecir" / name).read_bytes()).hexdigest()
                if have != digest:
                    sys.stderr.write(
                        f"[export_anonymous_mirror] {name} does not match the submission copy in {sums.name}; "
                        "rebuild with make_ecir.sh before exporting\n"
                    )
                    return 1
            print(f"[export_anonymous_mirror] PDFs added and matched against {sums.name}")
        else:
            print("[export_anonymous_mirror] PDFs added (no submission checksums to compare with)")

    # 4b. check every file out byte for byte on any platform: with core.autocrlf=true a clone would rewrite LF as CRLF,
    # and SHA256SUMS.txt and the input hashes that factorial_display.json lists would then fail on the reviewer's machine
    (out / ".gitattributes").write_text(
        "# Check out every file byte for byte (the manifest and the listed input hashes are over these bytes).\n* -text\n",
        encoding="utf-8", newline="\n")

    pdf_fixed = normalise_pdf_dates(out, set(PDFS), redactions)
    print(f"[export_anonymous_mirror] PDF dates with a local offset rewritten to UTC: {pdf_fixed} file(s)")

    # 5. NEVER assertion over the output tree
    leaked = [str(p.relative_to(out)).replace("\\", "/") for p in out.rglob("*") if p.is_file() and never(str(p.relative_to(out)).replace("\\", "/"))]
    if leaked:
        sys.stderr.write("[export_anonymous_mirror] NEVER paths present:\n" + "\n".join(leaked) + "\n")
        return 1

    # 5b. mirror v11: the record of every shipped file that differs from the committed file (after the last rewrite)
    write_redactions_record(out, redactions)

    # 6. manifest
    entries = sorted(p for p in out.rglob("*") if p.is_file() and p.name not in {"SHA256SUMS.txt", MARKER} and ".git" not in p.parts)
    with (out / "SHA256SUMS.txt").open("w", encoding="utf-8", newline="\n") as f:
        for p in entries:
            f.write(f"{sha256(p)}  {p.relative_to(out).as_posix()}\n")
    print(f"[export_anonymous_mirror] manifest: {len(entries)} entries")

    # 6b. mirror v11: the self-check (records complete, G0 untouched, plan digests, stamped hashes)
    if not report_verification(out):
        sys.stderr.write("[export_anonymous_mirror] self-check FAILED\n")
        return 1

    # 7. the anonymity scan (identity tokens, version leaks, PDF text)
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_release_safety.py"), "--anonymous", "--root", str(out), "--verbose"])
    if r.returncode != 0:
        sys.stderr.write("[export_anonymous_mirror] anonymity scan FAILED\n")
        return 1

    # 8. references to files the mirror does not ship (a report, not a failure)
    # what a reference may point at, and what the mirror actually holds; membership decides,
    # so shipping one more file cannot turn this scan into a false report
    shipped = {q.relative_to(out).as_posix() for q in out.rglob("*") if q.is_file()}
    referable = re.compile(
        r"(?:docs/[A-Za-z0-9_.-]+(?:\.md)?|scripts/[A-Za-z0-9_]+\.py|RELEASE_CHECKLIST\.md|CITATION\.cff"
        r"|\.zenodo\.json|publications/README\.md|publications/(?:arxiv|full-paper)/[A-Za-z0-9_./-]*"
        r"|make_bundle\.sh|make_ecir\.sh|REPORT\.md|\.github/[A-Za-z0-9_./-]*)"
    )

    def _is_shipped(ref: str) -> bool:
        if ref in shipped:
            return True
        return any(t == ref or t.startswith(ref.rstrip("/") + "/") for t in shipped)

    for p in sorted(out.rglob("*.md")) + sorted(out.rglob("*.py")):
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in referable.finditer(line):
                if not _is_shipped(m.group(0)):
                    print(f"[export_anonymous_mirror] note: {p.relative_to(out).as_posix()}:{i} "
                          f"refers to an unshipped file: {m.group(0)}")

    # 9. one anonymous commit
    if not args.no_git:
        import os
        from datetime import datetime, timezone

        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+0000")  # UTC: a local offset is a locale hint
        env = {"GIT_AUTHOR_NAME": "Anonymous", "GIT_AUTHOR_EMAIL": "anonymous@anonymous.invalid", "GIT_COMMITTER_NAME": "Anonymous", "GIT_COMMITTER_EMAIL": "anonymous@anonymous.invalid",
               "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}

        e = {**os.environ, **env}
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=out, check=True, env=e)
        subprocess.run(["git", "config", "core.autocrlf", "false"], cwd=out, check=True, env=e)  # keep the LF bytes of the manifest
        subprocess.run(["git", "add", "-A"], cwd=out, check=True, env=e)
        subprocess.run(["git", "commit", "-q", "-m", "Anonymous mirror for review"], cwd=out, check=True, env=e)
        print("[export_anonymous_mirror] git: one anonymous commit on main")
    print(f"[export_anonymous_mirror] OK: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
