# Deviations and clarifications (ECIR 2027 submission, branch `ecir27`)

Listed for the registrations in `docs/ecir_plan.md` (T1–T7: 189925a, amendment cdb6844) and `prereg/PREREG_v1.md`.
Each entry states what differed from the registered text, when, and whether any result was affected.

| # | Item | What differed | Recorded | Effect on results |
|---|---|---|---|---|
| 1 | T1 | Configs w1p/wrp run with `torch.set_flush_denormal(True)`: transient subnormal floats slowed an epoch from 61 s to 932 s | amendment cdb6844 (before any T1 result) | registered before results; no hyperparameter changed |
| 2 | AW hardware | Corrected CPU machine checks and four bugchecks on AW (found 2026-09-15); every AW computation was to run twice | amendment cdb6844 | motivates the verification runs V0–V2 |
| 3 | Double computation | Relaxed by the author (09-15 evening) "when other work has priority": main-text candidates twice, supplement-only results and V0–V2 once | 8edf50f | T1 Santander prior-initialized MLP computed once; T1 Instacart, T4, T5, T6 computed twice with identical results |
| 4 | T2 | Moved to EB (the machine that trained the released Instacart pair), environment `C:\dev\msc-thesis\.venv` | amendment cdb6844 | pending |
| 5 | T3 | Guard strengthened: besides equal Y_te/Y_va, one retrained label must reproduce its canonical test column byte for byte | 93e6d09 | stricter than registered |
| 6 | T6 | The code breaks ties between caps in favour of the smaller cap; the registration named no tie rule | 94eac34 (code) | none: the validation MAP@7 values of the five caps are distinct on every learner |
| 7 | T4 | Operational definitions fixed in code: cells strictly inside (0, 1) in both float32 arms; per-label median, then median over labels; shares on the 70% evaluation split from the committed cap-sweep and twin-bootstrap files; XGBoost and Instacart have twins at c ∈ {0.3, 1, 5} only | 94eac34 | consistent with the registered text |
| 8 | T1 | The AW chain stopped once before the ladder (a path lookup error in the chain script) and resumed on the same arrays | chain logs; 8bcb266 | none: training and selection had finished and were verified identical |
| 9 | T1 | The two learning rates gave identical validation MAP@7 (0.05534593961487538); the registered tie rule selected 1e-3 | 8bcb266 | as registered |
| 10 | T1b | Not run: T1 outcome (b), as the amendment allows | 8bcb266 | none |
| 11 | T5b | A 20-label smoke test (24% of cells at 1.0) was seen before the full run | PREREG_v1 §0 | reported with the flag "prior information seen" |
| 12 | V0 | The Santander cap sweep recomputed on EB lacks the twin blocks of the arXiv v1 file (EB holds no twin arrays); all common numbers are identical | EB report 2026-09-15 | the twin blocks are checked by V1 on AW |
