# Computation provenance and replication inventory (from records; 2026-09-16)

Built by a read-only records agent, then key items spot-checked by the lead session (marked LEAD-VERIFIED).
Sources: docs/ecir_plan.md (PLAN), prereg/deviations.md (DEV), REPRODUCE.md (REP), supplement.tex (SUPP), EB reports on Drive
(G:\マイドライブ\06_研究\00_msc_Thesis\transfer\eb_reports\), the AW session transcript
<user-profile>\.claude\projects\c--dev-odds-shift-slippage\4d91a960-3607-4cc1-9b30-c82235b31133.jsonl (TX, by UTC timestamp),
AW scratchpad of that session (SCR), logs in C:\dev\msc-thesis\experiments\logs_ecir27\, TRANSFER.json manifests.
Machines: AW (this machine, owns commits since 2026-09-12 09:32), EB (second machine; was the main machine until 2026-09-12; had no ecir27 code before 2026-09-15), university GPU pod (third machine).

## Machine roles
- EB was the main machine until 2026-09-12 (commit 8dfd49d diff lines 19-24; msc-thesis two-pc-offload SKILL.md:8-11). The arXiv-era analysis chains ran on EB (msc-thesis docs/handoff_arxiv_v3_plan_20260907.md:358-366).
- AW received EB's trained arrays on 2026-09-12 09:46-09:51 (PLAN:42-46). EB had no ecir27 worktree before 9141e6b on 09-15 (eb_survey:100-106; eb_phase2_status.md:4-5).
- LEAD-VERIFIED: AW holds 59 GB of Instacart arrays in C:\dev\msc-thesis\experiments\instacart_product\outputs_matched_pair (unweighted, weighted, *_mds*, *_sub*, unweighted_t200/400/600) -> the handoff statement "Instacart only on the second machine" is stale.

## Inventory (72 canonical files)
| File(s) | Produced on | Computations | Outcome | Record |
|---|---|---|---|---|
| santander_{ladder,bootstrap,deploy,calsize,tie,seeds}, santander_mlp_{ladder,whatif} | EB (inferred) | EB original 09-07..09 + EB V0 09-15 | V0 identical outside _meta, hashes agree | eb_phase2b:43; PLAN:545-549 |
| santander_whatif | EB | EB original + EB V0 + AW 09-15 | identical outside _meta | eb_phase2b:52; TX 2026-09-15T10:59:09Z |
| santander_capsweep | main blocks EB; twin blocks + retrain_check AW (twins_added_at 2026-09-11T23:25Z) | main EB twice; twin blocks AW twice (09-12 + V1) | V0 shared numbers identical, twin blocks absent on EB; V1 twin blocks identical, 13 diffs in retrain_check only | eb_to_aw_2026-09-16.md:8-22 (LEAD-VERIFIED :21); DEV:19 |
| instacart_{ladder,whatif,tie,capsweep,seeds,bootstrap,deploy,calsize}, instacart_mlp_{ladder,whatif} | EB | EB original + EB V0 | identical | eb_phase2b:111; PLAN:561-562 |
| mulan_dose_response, mulan_tau_select, leaf_check, synthetic_check, mulan_cal_stats | original host UNKNOWN | original + EB V0 | 26 elapsed_sec, /narrow_taus key, two enron distinct-score means differ; all MAP numbers identical | eb_phase2b:108-130; PLAN:553-560 |
| dead_label_frequency, gate_check, instacart_mlp_all_ladder_w1/_wr | EB (inferred) | once | never recomputed (not in V0) | eb_phase2b:28-39,89-105 |
| santander_metrics | AW | AW twice (V1) | identical | TX 2026-09-15T09:54:59Z |
| santander_margin | AW (pair retrained on AW 09-12) | analysis AW twice | identical; retrain vs EB arrays NOT identical | PLAN:74-79; SUPP:359 |
| santander_mlp_metrics, instacart_metrics, instacart_mlp_metrics, mulan_metrics, mulan_tau_select_wide | AW | once | never re-verified (computed during AW hardware-instability window 09-12..14) | PLAN:26,91-98,104-106 |
| instacart_ptopfreq | AW | AW twice (V2) | identical | TX 2026-09-15T16:41:18Z |
| santander_xgb_{ladder,whatif,capsweep,tie,bootstrap,deploy,metrics} | AW (pair trained once on AW) | AW twice (V1) | identical | TX 16:41:18Z |
| instacart_capsweep_twins | AW (twins trained on AW 09-13) | AW twice (V2) | identical | PLAN:119-123 |
| {santander,santander_xgb,instacart}_capsweep_twins_bootstrap | AW | AW twice | identical numbers (Instacart: 6 provenance fields differ) | TX 2026-09-15T16:41:18Z, 16:48:50Z |
| instacart_tuned_curve, instacart_t200_* | AW (600-round pair trained once on AW) | AW twice (V2) | identical | TX 16:41:18Z |
| instacart_mlp_seeds | seeds 43/44 on pod GPU; seed 42 retrained on pod CPU; released seed 42 from EB CPU | once | pod-CPU seed 42 vs released: weighted raw 0.00755 vs 0.00865, repaired 0.08130 vs 0.08116 | PLAN:124,228-230 (LEAD-VERIFIED) |
| santander_mlp_seeds | seeds 43/44 on pod GPU | once | — | PLAN:228-230 |
| mulan_dose_response_corel16k | pod CPU | once | — | PLAN:230-233 (LEAD-VERIFIED) |
| twin_realized_shift, cap_select_validation (T4, T6) | AW | AW twice | identical | PLAN:381-382 |
| instacart_mlp_prior_select/_ladder (T1) | AW | training + analysis AW twice | identical | PLAN:393-394 |
| santander_mlp_prior_ladder (T1 Santander) | AW | once | — | PLAN:413-415 |
| santander_common_ladder (T5) | AW | AW twice | identical | PLAN:408 |
| instacart_margin (T2) | EB (retrain byte-identical to the released Instacart pair) | EB twice (A=B) | AW only re-read | PLAN:438-445 |
| santander_custsplit (T3) | EB | EB twice | AW only re-read | PLAN:446-452 |
| instacart_common_ladder (T5b) | EB | EB twice | AW only re-compared | PLAN:483-485 |
| santander_tail_utility (G3a) | AW | AW twice + EB once | identical outside _meta (prereg_dir_commit differs, so not literally byte-identical) | PLAN:453-454,626-628; eb_g1a_g3a:36 |
| santander_nonseparable_repair (G1a Santander) | AW | AW twice + EB once (earlier version) + AW twice (committed C19 version) | decision, C4, CI, p, C* identical on EB; 12 OOF log-losses differ <=4.16e-08; EB never ran the C19 version | PLAN:463-464,626-630 |
| santander_xgb_default_summary | AW | AW twice | identical | PLAN:477-478 |
| twin_realized_shift_uncapped | AW | AW twice | identical | PLAN:522-524 |
| santander_odds_share_draws (P4) | EB (draws 3-5 trained on EB; draws 0-2 arrays trained on AW 09-08) | once on EB | draws 0-2 equal santander_seeds.json exactly | PLAN:619-625; eb_p4:54,58-73 |
| instacart_nonseparable_repair (G1a Instacart) | EB | EB twice | identical except new tie block | PLAN:644-668 |

## Answers
a. Twin-based results (Santander/XGB/Instacart twins, twin bootstraps, twin_realized_shift*, cap_select_validation): computed on AW only, each twice on AW (identical), never on EB. EB could not compute the Santander twins (no unweighted_mds arrays; eb_to_aw_2026-09-16.md:21).
   V0 = EB recomputation of arXiv v1 results against 5ca000f (25 result files; 20 identical, 5 with non-printed differences; not covering dead_label_frequency, gate_check, instacart_mlp_all_ladder_*). V1 = AW recomputation of Santander/XGBoost results produced on AW after 09-12 (santander_metrics, 7 XGB parts, twin bootstraps, Santander twin blocks; also margin/whatif checks). V2 = AW recomputation of Instacart results produced on AW after 09-12 that feed main-text macros (P-TopFreq, capped twins and intervals, 600-round control). V1/V2 scope and outcomes are recorded only in the session transcript, its scratchpad and msc-thesis logs, not in the repository.
b. Computed on BOTH machines: santander_tail_utility.json, santander_nonseparable_repair.json (earlier version), santander_whatif.json. No trained array was reproduced across machines except T2 on EB reproducing EB's own released Instacart pair byte-identically (same machine that trained it).
c. Same-machine double computation: AW: T4, T6, T1 Instacart, T5, G3a, G1a Santander, XGB-default summary, twin_realized_shift_uncapped, V1/V2 files; EB: T2, T3, T5b, G1a Instacart. Once: T1 Santander, XGB-default training, P4, V0/V1/V2 themselves.
d. Training: EB trained Santander canonical weighted/unweighted, weighted_mds0.7/2, Instacart weighted/unweighted and weighted_mds*, MLP w1/wr (both datasets), T2, T5b, P4 sub3-5. AW trained Santander weighted_mds0.3/1/5, sqrt, 10r, sub0-2 (09-08), Instacart sub0-2, Santander twins (09-12), E6 margin pair, XGBoost pair, Instacart twins (09-13), 600-round pair, T1, T5, XGB-default. Pod: MLP seeds 43/44 (GPU), Instacart seed-42 retrain (CPU), Corel16k.
e. Replications stated in PDFs: three train-row draws (main.tex:91,162,219; Supp. S7), P4 six draws (Supp. S8; no machine named), MLP seeds (main.tex:166; Supp. S28-S29 "second machine (GPU)" = pod), XGBoost, 600 rounds, T3. main.pdf names no machine; neither PDF mentions V0/V1/V2; Table S-P mentions "the second-machine recomputation of G1a and G3a" (true: EB).

## Contradictions and gaps (records)
1. docs/ecir_claim_matrix_2026-09-16.md:18,24,131 "second-machine recomputation of every arXiv-era result" does not hold (V0 covered 25 of 29 arXiv-era files, no twin blocks, and ran on EB, the machine that computed the originals).
2. "Second machine" denotes three different machines across the supplement and REPRODUCE.md: AW (SUPP:278 twins trained "on a second machine"; SUPP:359 / supplement_extra.tex:40 raw-margin arm; REP:126), EB (REP:164-173; PLAN:563; SUPP:663,678), and the university pod (supplement_extra.tex:159,162 MLP seeds; Corel16k). LEAD-VERIFIED for supplement_extra.tex:40,159,162 and arXiv supplement 285.
3. supplement_extra.tex:141 says the Instacart twin control has the same data, script, configuration and library as the Instacart pair "whose arrays it reproduces bit for bit" (LEAD-VERIFIED text). The recorded check in instacart_capsweep_twins.json retrain_check compared hashes of EB's original arrays copied to AW (PLAN:122-123 "the canonical Instacart weighted/unweighted arrays are identical to the local ones"); the uncapped pair was not retrained in that run. A byte-identical retrain of the Instacart pair does exist, but on EB in T2 (instacart_margin.json). The JSON note text (code/capsweep_twins.py:127-128, LEAD-VERIFIED) says "retrained on a second machine ... did not reproduce them bit for bit", generic text that contradicts the supplement sentence.
4. santander_capsweep.json:1082 note ("same machine ... lost") and code/capsweep_twins.py:3-5 are outdated.
5. docs/handoff_2026-09-12.md:54-56 partly wrong (weighted_mds0.7/2 trained on EB).
6. docs/handoff_2026-09-16_session_close.md:42-43 "Instacart only on the second machine" and :29-30 "arXiv identifier unassigned" are stale.
7. "Verified again on AW" for T2, T3, T5b, V0 and P4 meant re-reading/re-comparing EB's files, not recomputing.
8. PLAN:627 "byte-identical" for the EB G3a file overstates (prereg_dir_commit differs; body identical).
9. PLAN:559-560 attributes enron differences to "another machine", but the original MULAN host is not recorded.
10. V1/V2 undocumented in the repository.
11. Never re-verified AW files from 09-12..14: santander_mlp_metrics, instacart_metrics, instacart_mlp_metrics, mulan_metrics, mulan_tau_select_wide.
12. Commit cc599cb "computed once" vs PLAN:477 "twice" (XGB-default summary); DEV:10 lists only T1/T4/T5/T6 as double-computed.
