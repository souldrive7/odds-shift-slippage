import io, os, shutil, json
os.chdir(r"C:/dev/capsel_run_2026-09-24/fable_stage1")
A = 'agents'; O = 'out'
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8').write(s)
hdr_common = "Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.\n\n"
files = {
 '01_BASELINE_MANIFEST.md': ("# 01 Baseline manifest", """**Source:** W0-01 Preservation Lead (`agents/w0_01_preservation/BASELINE.md`, `baseline.json`); verified by the integrator against its own read-only checks at start (HEAD, worktree list, sealed-folder mtimes agree).

**Integrator digest**
- Repository C:/dev/odds-shift-slippage, branch ecir27, HEAD 816b81a, clean; remotes dev (private) and origin (public); 9 tags; 27 local branches.
- Draft 13 = C:/dev/oss-d13 (branch d13, 627d2d7, clean); SHA-256 of main.tex, fx_text.tex, supplement.tex, supplement_extra.tex, main.pdf, supplement.pdf recorded; mock PDFs (d13_2026-09-25) recorded.
- 33 worktrees; 6 carry uncommitted changes (c57_2026-09-26/wt 6 lines; ecir27-held 4; ecir27-rpop 11; fx-run-v5 1; scratchpad wt_audit 3 staged; scratchpad wt_b 22). All are user assets: not cleaned, stashed or touched by Stage 1.
- prereg/*.md SHA-256 and git blob shas recorded; unregistered drafts (C55, C56, C57, PREREG_v7) hashed.
- Sealed folders: existence and mtime only. No worktree was created; Stage 1 wrote only under fable_stage1/.
- Re-verification procedure: section "Re-verification procedure" below; run at the end of Stage 1 (result recorded in 00_EXECUTIVE_SUMMARY).

""", 'w0_01_preservation/BASELINE.md'),
 '02_OUTCOME_BLIND_BOUNDARY.md': ("# 02 Outcome-blind boundary", """**Source:** W0-02 Outcome-Blindness Guardian (`agents/w0_02_boundary/BOUNDARY.md`, `boundary.json`). Applied by the integrator to `packs/COMMON_RULES.md` (corrections N3, N4) and given to every later agent.

**Integrator digest**
- Three classes: 14 CONTENT_ALLOWED, 12 METADATA_ONLY, 9 FORBIDDEN entries, each with reason and source record.
- Sealed: every PREREG_v4-v6 output except the four PREREG_v4 MULAN benchmarks (opened 2026-09-24 22:00 UTC, source Supp. Table S-P row P46); this includes the PREREG_v6 (a) sqrt-weight runs on those benchmarks. `fx_display_real_partial/` forbidden (name and time suggest the real benchmark display). The Drive folder eb_results/factorial/ is forbidden in full (opened and sealed files share prefixes). `fx_logs/` queue and console logs are metadata-only; `analysis_*.log` and `*.json` forbidden.
- Exposure audit: no record of any sealed result being opened up to 816b81a. Trained-but-unscored assets U1-U10 listed, DO NOT SCORE (Santander uncapped N0 only after registration).
- Flags: N1 C54 (3)'s "23:55 UTC (before any factorial result)" postdates the 22:00 opening -> correction deviation; N2 `fx_queue_aw.sh:51-52` will print the XGBoost selected configurations (a selection result) into queue_aw.out and the watcher repeats it -> author decision (17_DECISION_REQUESTS); N7 the Guardian's own name-only search walked C:/dev/oss-* and fx-run* with sealed folders excluded (no file opened; recorded as a near miss).
- Incidents during Stage 1: none (folder `incidents/` empty at the time of writing).

""", 'w0_02_boundary/BOUNDARY.md'),
 '03_ASSET_MANIFEST.md': ("# 03 Asset manifest (non-experiment assets; experiment runs are in docs/audits/2026-09-26_inventory/)", """**Source:** W0-03 Asset Cartographer (`agents/w0_03_assets/ASSETS.md`; machine-readable `03_ASSET_MANIFEST.json` = `assets.json`, 89 rows: 80 assets A-001..A-080 and 9 unused-evidence rows B-001..B-009). Experiment runs: the reconciled inventory (RECONCILED.md, refutation_claude.md) is referenced, verified to exist, not redone.

**Integrator digest**
- Coverage: registrations and deviations; manuscript sources and builds (ECIR, arXiv, full-paper, IBIS); bibliography (d13 .bib 64 keys, ecir27 .bib 58: 6 keys only in d13); git topology and Drive VERSIONS.md commit map; 13 dated review rounds; the 09-26 packages; the working folder grouped by function; msc-thesis; Drive thesis folders. NOT ACCESSED: EB directly; IBIS poster content; thesis chapter text; hash comparison of the working-folder copies vs committed copies (by name only).
- Evidence draft 13 does not use: B-001 registered PREREG_v2 secondaries never printed; B-002 W0 cap-invariance (W at c=5 equals W0); B-003 T=300/600 rare-recall gap; B-004 MULAN XGBoost at w=r no saturated cell; B-005 S8:372 mislabels registered secondaries (paper error; correction deviation); B-006 full-data rare recall by start; B-007 arXiv version carries "odds-shift" (never import); B-008 IBIS posters; B-009 thesis chapters.
- Duplicates: none by hash; DELETE_PROPOSED: none. Dispositions per row (KEEP / REFRAME / MOVE_TO_SUPPLEMENT / DEFER / ARCHIVE_CANDIDATE).

""", 'w0_03_assets/ASSETS.md'),
 '04_ECIR_CORPUS_AND_STYLE.md': ("# 04 ECIR corpus and style", """**Source:** W1-10 ECIR Corpus Analyst (`agents/w1_10_ecir_corpus/ECIR_CORPUS.md`, `ecir_corpus.json`: 194 broad rows 2024-2026, 28 deep rows), plus the earlier 19-paper display survey (`capsel_run_2026-09-24/displays_2026-09-25/ecir_display_survey.md`, cited not redone).

**Integrator digest**
- Official requirements re-checked 2026-09-26 (URLs and dates in the report): 12 pages + references; appendices count and precede the references; over-length desk-rejected; single-file submission (EasyChair field not re-checked, rests on 09-21 screenshots); double-blind; reviewers bid on title and abstract; authorship frozen after submission; no rebuttal; Findings by invitation; nothing about supplements; the call names no review criteria (the newest public form is ECIR 2020). LNCS author instructions (2026-08-28): Alt Text for figures at camera-ready; no colour in text, tables or equations.
- Corpus: no accepted 2024-2026 paper studies class-weighted training; none of 28 full texts cites a preregistration; one has a standalone limitations section; 16 use labelled RQs (answer in the heading/caption is the strongest pattern); both recent Best Papers show a mechanism or worked example as Fig. 1 on page 2 or 4; median page split intro 1.6 / related 1.3 / method 2.5 / setup+results 5.8 / conclusion 0.7. Evaluation/diagnostic papers are over-represented in Findings.
- Draft 13 vs corpus: related work 0.28 pages (below every surveyed paper); no page-2 mechanism figure; the registration table has no counterpart.
- Assessment axes fixed (Originality; Research quality; Contribution/significance; Relevance to IR; Clarity/organization; Reproducibility; Claim-evidence consistency) mapped to call sentences, the ECIR 2020 form and rubric.md. The -3..+3 overall scale is an assumption.
- Top structural devices to adopt: answer-bearing RQ headings; page-2 mechanism example; contributions separated from findings; 12 ranked in the report with source papers.

""", 'w1_10_ecir_corpus/ECIR_CORPUS.md'),
 '05_LITERATURE_NOVELTY_MAP.md': ("# 05 Literature and novelty map", """**Source:** W1-09 Literature and Novelty Auditor (`agents/w1_09_literature/NOVELTY.md`); references verified on primary/catalogue pages; UNVERIFIED items excluded from the ruling. Theory-side novelty check in `agents/w1_07_theory/THEORY.md` agrees.

**Integrator digest**
- Ruling: category (2), elements known, the combination and its operation in boosted one-vs-rest top-K ranking new. Known: ln w population shift (Elkan 2001; Saerens 2002); post-hoc offset / logit adjustment (Menon 2021); loss-calibration test of a weighted learner (Caplin, Martin & Marx 2022; JET 2025 missing from the bib); weights fading in training (Byrd & Lipton 2019; Kini 2021); start = best constant (Friedman 2001; Buhlmann & Hothorn 2007); restricted steps (Zhang & Yu 2005). Not found: per-label realized shift against a matched twin; in merged OvR top-K lists; the T*eta*c bound against ln w_j; Theorem 1(c) prevalence order; keep/drop audit against an identically calibrated twin.
- The start rule is public (docs, LightGBM issue #6807, XGBoost PR #12549 merged 2026-09-11): never claim it as a discovery. XGBoost 3.2.0's automatic intercept equals the weighted prior only for w = n_-/n_+ (packs/FABLE_NOTES N-01; THEORY.md).
- Terms: keep "class-weight slippage" with a disambiguating clause (statistics sense = a location shift; finance sense matches); alternatives "realization gap", "shift shortfall". "Promised shift" and "shifted twin" occur only in the author's preprint (anonymity fingerprint; decision request).
- Citation errors in draft 13: main.tex:78, :188 (misattributed), :80, :112, :260, :262 (smaller); references.bib:149 and RW_audit.md:358 misdescribe Caplin et al. Missing (ranked): Caplin JET 2025, Kini 2021, Zhang & Yu 2005, Prentice & Pyke 1979, Rifkin & Klautau 2004, Buhlmann & Hothorn 2007, Drummond & Holte 2000, Zadrozny-Langford-Abe 2003, Ferrari Dacrema 2019, Manmatha 2001.

""", 'w1_09_literature/NOVELTY.md'),
 '06_DRAFT13_ACCEPTANCE_AUDIT.md': ("# 06 Draft 13 acceptance audit", """**Source:** W1-05 Current-Draft Auditor (`agents/w1_05_draft_audit/AUDIT.md`), on draft 13 (627d2d7) and the sentence guide (47 units; the guide uses U10 twice and skips U29; the audit names the Section 2 notation paragraph U10b).

**Integrator digest**
- Nine independent blind reviews of drafts 11-13: overall -1, clarity 2; rewrites move clarity to 3 in paired tests only. Presentation alone has not moved the verdict.
- Two evidence-level reject reasons, amplified by the layout: the start thesis rests on one Instacart cell (fixed uncapped 60-tree cell; result known at filing; twin leads W0 at the selected cap; repeat-purchase baseline beats every model), and start is confounded with weight on 6 of 7 settings. The registered start sentence prints three times before the scope caveat.
- Draft 13 conforms to its registrations only if C55 is filed (unfiled); restoring omitted registered text costs ~18 lines. Registration text 61-68 lines; ~24 movable to the supplement, ~40 locked.
- Page pressure: 2.2 free lines or a spill on full-layout mocks; cheapest space Fig. 3 (+13-16), Table 2 (~14), PREREG_v2 paragraph (~7), five sentence cuts; ~8 blank lines at the foot of p.2.
- Computed-not-observed 83% (:183); "reversed two verdicts" (:202) overstates; the float32 objection is answered only in the supplement. Ledger: 22 KEEP, 21 REFRAME, 2 MOVE_TO_SUPPLEMENT, 2 DEFER, 5 cut candidates.

""", 'w1_05_draft_audit/AUDIT.md'),
 '07_CLAIM_EVIDENCE_MATRIX.md': ("# 07 Claim-evidence matrix", """**Source:** W1-06 Claim-Evidence Auditor (`agents/w1_06_claim_evidence/CLAIMS.md`; machine-readable `07_CLAIM_EVIDENCE_MATRIX.json` = `claims.json`, 86 rows: Matrix A 71 draft-13 claims, Matrix B 15 rows for the redesign's central claim). Evidence tiers T1-T4 as in packs/COMMON_RULES section 5.

**Integrator digest**
- Matrix A verdicts: 43 keep, 22 limit (limited wording given), 6 defer (registered templates), 0 remove.
- The start story outruns its own controls (every uncapped W0 lead is against the twin at its worst cap; W0 cap-invariant; W = W0 at c = 5; Santander N0 flips with the protocol). main.tex:82 is unregistered and should be rewritten; the registered start sentence (C46 (4)) can only be moved or accompanied.
- Slippage changes sign between the metric-level (draft 13) and score-level (redesign) definitions; the uncapped score-level measure is float32-censored.
- Scored evidence unused: calibration interaction; raw twin beats calibrated W in 30 of 30 cells; per-draw slippage at c = 2; G1a stacker; T = 300/600 rare gap; test-split start control (W0 ahead 4 of 5).
- Undelivered/misstated registration items: C55 cited as filed; C46 (6) AUC diagnostic not implemented; C54 (2) Conclusion slot missing; S8:372 and main.tex:253 mislabel registered secondaries; PREREG_v4/v6 0(iv) inexact.
- Matrix B: parts (1)(2)(4)(7) supported now at T2/T3 (+ R-POP T1); parts (3)(5)(6) need the sealed factorial; closable without training only by printing stored values or author-approved unregistered analyses of stored arrays.
- Top 5 gaps and the biggest concern (the registered start sentence prints under S-A/S-C and cannot be reworded after unsealing) are carried to 16_RISK_REGISTER and 17_DECISION_REQUESTS.

""", 'w1_06_claim_evidence/CLAIMS.md'),
 '08_PREREG_ANCHOR_MAP.md': ("# 08 Preregistration anchor map", """**Source:** W0-04 Preregistration Guardian (`agents/w0_04_prereg/ANCHORS.md`, `anchors.json` 73 anchors, `build_anchors.py`). Registered documents unchanged (hashes in 01).

**Integrator digest**
- Ledger: PREREG_v1-v6 and C1-C54, C56 registered; C55 draft (print-location policy); C57 draft withdrawn; PREREG_v7 (E3) withdrawn, never to be registered; a dated withdrawal note and a correction deviation are pending.
- Draft 13 already breaks registrations for OPENED results: PREREG_v2 section 12's R1 and start-control R3 sentences paraphrased at main.tex:226 ("led" = R4 wording) in commits a0e54b8/176b104 after the PREREG_v2 results were opened; Recipe step 2's registered verdict and W0 qualifier deleted; T4 and T5/T6 Recipe consequences removed; supplement_extra.tex:372, :394, :410, :412 still claim the main text prints them -> restore or file C59.
- Draft 13's factorial layout breaks filed rules until C55 is filed (C54 (3) Introduction utilities sentence; C51 (3) Conclusion budget and utilities sentences; C49 (2)/PREREG_v6 6 (a)(b) statements in Section 6; Table 3 marks W/W0/N per C51 (4) and codes per C46 (2)); main.tex:219, :271 cite C55 as filed.
- A diagnostic table cannot replace the body's category table (PREREG_v5, PREREG_v6 6 (a)(b), C49 (1)).
- Code gap before opening: make_factorial_display.py:172-176 reads Instacart's weighted arm only from instacart_factorial.json; PREREG_v5 writes instacart_w_factorial.json; without a merge the Instacart two-start sentence, C51 (2)'s condition and the default-start keep verdict silently fall back.
- C54 (3) is inexact twice (timestamp after the opening; the utilities sentence never printed in the Introduction).
- Proposed pre-opening order: C57 withdrawal note -> C58 corrections (K1-K24) -> Grill -> C55 worded for the chosen Table 3 form -> C59 or restore -> code fixes (Instacart merge; [FX]/placeholder build gate; empty-S8 gate; Conclusion slot for 6 (d); abstract length gate; C46 (6) diagnostic) -> Supp. Table S-P rows -> SHA256SUMS alone.
- Section 5: 15 hard constraints for any restructure with anchor IDs; section 6: 24 risks with file:line.

""", 'w0_04_prereg/ANCHORS.md'),
}
os.makedirs(O, exist_ok=True)
for name, (title, digest, src) in files.items():
    body = rd(os.path.join(A, src))
    wr(os.path.join(O, name), f"{title}\n\n{hdr_common}{digest}---\n\n## Full report (verbatim, {src})\n\n{body}")
    print('wrote', name, len(body))
shutil.copyfile(os.path.join(A, 'w0_03_assets/assets.json'), os.path.join(O, '03_ASSET_MANIFEST.json'))
shutil.copyfile(os.path.join(A, 'w1_06_claim_evidence/claims.json'), os.path.join(O, '07_CLAIM_EVIDENCE_MATRIX.json'))
for j in ['03_ASSET_MANIFEST.json', '07_CLAIM_EVIDENCE_MATRIX.json']:
    json.load(open(os.path.join(O, j), encoding='utf-8')); print('json ok', j)
