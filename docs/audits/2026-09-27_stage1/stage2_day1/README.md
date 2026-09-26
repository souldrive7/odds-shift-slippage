# Stage 2, day 1 (2026-09-26): the pre-opening records and code

Filed on 2026-09-26 (all times UTC), before any Santander, bookmarks or Instacart result of PREREG_v4-v6 was opened; no sealed path was read by this session or its agents.

| what | where | commit |
|---|---|---|
| Stage 1 record | docs/audits/2026-09-27_stage1/ | 62bfe56 (ecir27) |
| C57 withdrawal note | prereg/deviations.md | e55c10c, 07:15, hash 6a1aa40bf4124b7f (S-P P54) |
| C58 correction deviation | prereg/deviations.md | f5cb446, 07:27, hash 84b0a45969d015b2 (P55) |
| C55 print locations, numeric category table, C55 (6)-(9) | prereg/deviations.md | d5a9564, 07:40, hash 9ff644a8d16ee682 (P56) |
| C59 opened registrations' print locations | prereg/deviations.md | 1067c21, 07:56, hash f1476592727dab4b (P57) |
| C55 (6) diagnostic code + tests | code/factorial_slippage_diagnostic.py, scripts/make_slippage_diagnostic_table.py | e3e433c (stage2-code) |
| C55 (7) margin table, C46 (6) AUC diagnostic | scripts/make_margin_sensitivity_table.py, code/factorial_auc_diagnostic.py | bae17c3 (stage2-code) |
| Instacart W merge, C55 (8) form, 6 (d) slot, build gates, mirror redaction | scripts/, publications/ecir/ | 78dcfe9 (stage2) |
| S-P rows P54-P57 | publications/ecir/supplement_extra.tex | 8390558 (stage2) |
| Fig. 1 design C candidate (opened data only) | publications/shared/make_fig1_slippage.py, figures/fig1_slippage_* | a8e825c (stage2) |
| stage2 = draft 13 (627d2d7) + ecir27 records + stage2-code | branch stage2 | 1988db1 |

Files here: the four deviation rows as filed and their filing scripts; the read-only verification reports behind C58 (c58_verification.md) and C59 (c59_facts.md); the blind title-test design (title_test_design.md; not run); the Fig. 1 design C report with its reader-test protocol (fig1_design_c_report.md; not run); the session ledger. User-profile paths were replaced by a placeholder.

Known inexactness to correct in the next record (proposed for the opening record): C58 (10) says the committed plan files are "unchanged since each was registered"; PREREG_v3_rpop.md carries a dated deviation section appended on 2026-09-23 08:24 UTC (939dc4d), as the plan provides, after its registration (147063e, hash ea27279241f23422 = S-P P36); the hash C58 lists (bcab5c190961f8e3) is the amended file's.
