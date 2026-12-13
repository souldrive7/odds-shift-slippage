# Adversarial check of the PREREG_v8 draft (2026-09-26 23:21 UTC)

The checker (a general-purpose subagent, Fable 5.1) returned its report as text (the harness refused the file write,
as for the v7 check). The integrator transcribed it verbatim to report.md in this folder from the hand-back message.
Inputs as checked: PREREG_v8_factorial_DRAFT.md SHA-256 143d35b2d1732883..., fx_queue_eb_v8.sh 2b47847fb2b88d86...,
the uncommitted diff of code/mulan_factorial.py and code/factorial_analysis.py on ecir27 02cc7fe.

Disposition by the integrator (2026-09-26 23:4x UTC), all applied to the draft, the code comments and the queue
before the author was asked to approve:
- P0 V8-1 (mechanism overstated): 0 (vii), section 2, 6 (a) key and 6 (d) reworded to the leaf-rate condition
  ((2 - c)/4 positives), "a label's first tree can revert to its prior"; code comments and the selftest docstring
  say the same and no longer generalize from one synthetic label.
- P1 V8-2, V8-11 (0 (ii) exactness, the P list, the twin's cells): 0 (ii) rewritten as proposed.
- P1 V8-3 (0 (iv) "all opened"): corrected (uncapped and the draws never scored).
- P1 V8-4, V8-13 (6 (b) prints in Supp. S8; sentences vs table): adopted.
- P1 V8-5 (6 (c) in C54 (1)'s form, one clause): adopted.
- P1 V8-6 (W0 per-leaf statement; "stops" unverified): reworded; the cap-0.7 observation kept as "seen once".
- P1 V8-7 (table shape): column group "W0 vs N0" after the weighted-prior columns, en dash in Instacart's rows,
  the existing Instacart row kept, N0's means in the supplement only, section 2's table authoritative for "moved".
- P1 V8-8 (confound paragraph): 6 (e) as proposed.
- P1 V8-9 (print rules not implemented): section 8 commits the display code and mocks before the opening record.
- P1 V8-10 (XGBoost reason): as proposed.
- P2 V8-12 to V8-19: title, "sentences", C60 (8), 19:16 UTC, "never scored on the draws' test rows", "(n = k)" per
  cell and mark order, C57 (3), the rule list: all applied.
- P2 V8-20 (run_meta check in the fixed mode): implemented (fixed_run_meta_check; differences reported, never
  refused) and named in section 2.
- P2 V8-21 (queue): cells_of() case form, positional b60/bstar tags, W0 cell existence check before training.
