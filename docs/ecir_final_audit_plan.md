# Final audit plan for the ECIR submission (run between 2026-09-24 and 2026-09-26)

The audits before the numbers freeze. Each is read-only; findings are refuted or confirmed by this session
before anything is edited, because most filed findings in earlier rounds did not survive that step. Nothing
here re-opens the pre-registration: a finding that would change a registered rule is recorded as a deviation
instead, and the rule stands.

## 0. Preconditions (before any audit runs)

- [ ] The three `*_capsel_draws.json` exist, written after T_a, with `after_cutoff: false`.
- [ ] `code/fill_case_sentences.py` has run; no `[UPPER-CASE]` placeholder is left in `main.tex`,
      `supplement_extra.tex` or `figures/tab_capsel_body.tex` (the build gate enforces this).
- [ ] `make_ecir.sh` passes **without** `ALLOW_PLACEHOLDER=1`, which also requires the real mirror slug.
- [ ] `pytest tests`, `check_release_safety.py`, `check_result_provenance.py`, `build_primary_arrays.py --check`.

## 1. Audit A — claims against evidence (the paper as submitted)

Scope: every claim in `main.tex`, every number resolved to a macro and its result file, the registered
sentences against `prereg/PREREG_v2_capsel.md` sections 10 and 12, the evidence hierarchy (replication
primary, initial-score control secondary, the 11-setting inventory descriptive, MULAN exploratory), and the
scope sentences (MAP@7 only; boosters started at the unweighted prior; two datasets).

Fails the audit if: a sentence states a result the category does not support, a registered consequence is
absent, a descriptive count is presented as confirmatory, or the abstract and the body disagree.

## 2. Audit B — numbers, macros and layout

Scope: every `\n...` macro used is defined and matches its result file; the decomposition arithmetic; the
capsel macros against the three JSONs; cross-references and float numbering; `main.log`/`supplement.log` for
overfull boxes above 5 pt; the body ending on page 12 and references starting on 13; no macro name in the PDF
text (the build gate covers this, the audit re-checks it); no hand-typed number or spelled-out count.

## 3. Audit C — anonymity and reproducibility of the upload

Scope: PDF metadata and URI annotations of both PDFs; the mirror export with `--with-pdfs` and its scan; the
mirror's PDFs matching `submission/SHA256SUMS.txt`; `prereg/` shipped; no commit of the public repository named
anywhere; `REPRODUCE.md` covering `capsel_draws.py`, `fill_case_sentences.py`, `check_capsel_arrays.py`,
`run_provenance.py` and the new trainer configs; the EasyChair fields matching the PDF.

## 4. Audit D — the registration story as a reviewer reads it

Scope: Table S-P rows against the files they name (hash, date, content); every "registered" claim in the text
against the plan that governs it; the disclosure of prior information (C22, C36); the deviations from C32 on and
anything the analysis run adds. One question decides this audit: can a reviewer, from the supplement alone,
tell what was fixed before the results and what was not?

## 5. Refutation step (this session, before editing)

For every finding: quote the text, check the artifact, and write CONFIRMED or REFUTED with the evidence. Apply
only what survives. Record in `docs/audits/` with the date. A finding that proposes changing a registered rule
or a case sentence is refused and recorded as refused, with the reason.

## 6. What the audits may not do

- Re-run or re-train anything (the cutoff is 2026-09-24 14:59:59 UTC).
- Choose a different decision category, margin, protocol or sentence.
- Move the analysis freeze, or re-open a draw that the plan's checks excluded.
- Add a result to the abstract that the registered wording does not carry.
