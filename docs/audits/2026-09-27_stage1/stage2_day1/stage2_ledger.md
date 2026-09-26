# Stage 2 ledger (session scratch; for the S-P rows and the handoff)
| commit | time (UTC) | file | sha256 (16) | content |
|---|---|---|---|---|
| 62bfe56 | 2026-09-26 07:08 | docs/audits/2026-09-27_stage1/ | - | Stage 1 record copied (88 files + README) |
| e55c10c | 2026-09-26 07:15 | prereg/deviations.md | 6a1aa40bf4124b7f | C57: the two withdrawn drafts (PREREG_v7/E3; the cancellation draft) -> S-P row P54 |
| f5cb446 | 2026-09-26 07:27 | prereg/deviations.md | 84b0a45969d015b2 | C58: the correction deviation (11 items) -> S-P row P55 |
| d5a9564 | 2026-09-26 07:40 | prereg/deviations.md | 9ff644a8d16ee682 | C55: print locations, numeric category table, C55 (6) diagnostic (gate = opening), margin table, none-H form, name map -> S-P row P56 |
| e3e433c (stage2-code) | 2026-09-26 07:50 | code/factorial_slippage_diagnostic.py, scripts/make_slippage_diagnostic_table.py, tests/... | - | C55 (6) diagnostic code + synthetic tests (gate met; to merge into stage2/ecir27) |
| d350ddf (stage2) | 2026-09-26 07:44 | merge d13 + ecir27 | - | stage2 branch = draft-13 tree + records; manifest regenerated |
| 1067c21 | 2026-09-26 07:56 | prereg/deviations.md | f1476592727dab4b | C59: the opened registrations' print locations and the unrecorded draft changes -> S-P row P57 |
| bae17c3 (stage2-code) | 2026-09-26 08:0x | scripts/make_margin_sensitivity_table.py, code/factorial_auc_diagnostic.py, tests | - | C55 (7) margin table + C46 (6) AUC diagnostic (synthetic tests) |
| (stage2, uncommitted) | 2026-09-26 | publications/ecir/supplement_extra.tex | - | S-P rows P54-P57 inserted; P41 to P57 reference; commit with the gates code |
