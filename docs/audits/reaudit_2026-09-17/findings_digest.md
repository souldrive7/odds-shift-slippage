# Re-audit B1-B5 findings digest (2026-09-17). Status: pending refutation passes R-A (registration), R-B (numeric/build), R-C (anonymity) unless marked LEAD-VERIFIED.

## Cross-cutting corrections already verified by the lead session
- ECIR 2027 Full Paper CfP has NO "same title/abstract" or "days before" clause (LEAD-VERIFIED; B3 says those sentences are on the Reproducibility and IR-for-Good calls — pending R-C).
- Label-free offset: 15/24 labels at bisection bound 40 on uncapped Santander; fitted on all test-row scores (LEAD-VERIFIED). Not a headline.
- Pooled 9/2/0 macros and MULAN split macros first appear at 7b2aa13 (09-16 06:23 JST), after registration (LEAD-VERIFIED). S-P attributes MULAN split to 554e68c (wrong).
- main.tex:219 misdescribes Table S-P (LEAD-VERIFIED). G3a "inconclusive" (main) vs "indeterminate" (registered) (LEAD-VERIFIED).
- Plan A6 wrongly said Instacart twin arrays only on EB; they are on AW (LEAD-VERIFIED).

## B1 evidence (P0 current paper)
F01 main.tex:224 "never ahead": c=5 point estimates favour weight; Instacart MLP calibrated weighted 0.081 > twin 0.056 in 3/3 seeds.
F02 "minority" without "uncapped" (Conclusion, Table 1 RQ1).
F03 main.tex:164 "60 rounds" causal clause contradicted.
F04 supplement_extra.tex:141 "bit for bit" false (hash check of copied arrays; run_meta 2026-09-07).
F05 S-P does not label pre-registration twin intervals / tally.
C′ P0: A10/A8 two-machine wording; "under caps over-predicts" unscoped (Instacart c<=1 under-predicts); RQ3 "only when" (Thm 1(a) sufficient only); "every tested cap" (11 of 15 capped settings have twins; XGB selected c=2 none); "never beat" unscoped.
P1: nesting/single-run/cross-machine pairs (5 of 11 settings pair arms from different machines); T6 rule on raw validation MAP, registered after per-cap gaps known, best calibrated cap c=5 tie; "tuning favoured the weight" wrong; label-free offset transductive/no deployment/below raw under caps; three-draw replication only uncapped (Santander +0.030/+0.031/+0.028; Instacart +0.025/+0.026/+0.026; released +0.036 outside range); stacker Instacart equivalent (C4 95% CI below 0; C3 -0.0069); Instacart MLP 113% twin fails; T2 abstract rule; MULAN single partition.
P2/P3: 97% protocol; P@7 headroom; P-TopFreq four variants; "+0.000"; "second machine" 3 machines; nInvHurts point estimates (3 changes <=0.003); nCapNegSlip includes Instacart c=5 ~0; c=5 not implied by Thm 1(b); one-run 0.117 depth; row-set mixing; headline share 0.234 above all six P4 draws (max 0.229); identity < popularity only LGBM test-split.

## B2 registration/provenance
Registered items: T1 partial (lr 3e-4 missing; Santander T1 unreported); T2 abstract consequence broken, no deviation; T4 "pays only where" removed from abstract at 7b2aa13, no deviation; T6 twin gaps known at 73ef212 before registration; G1a interpretive sentences not printed; G3a F2 not run/unstated; XGB-default "no rule" vs reading rule; P4 "retrained on six" (three trained); PREREG §1/§6 labelling promise unkept.
Non-registered classification with dated S-P rows: 2f24467 (Santander twins, code before results, v0.4.1); d4a45ab (dated plan: Instacart twins before training; XGB pair while training); 73ef212 (intervals after point estimates); 7b2aa13 (pooled tally, MULAN split, T2/T4 abstract removals — chosen after results); calibrator-mismatch comparison and new counts = chosen after results.
Proposed S-P caption: "Registered / Not registered (dated) / Chosen after the results".
Proposed main.tex:219 replacement sentence (see agent text).
Machine naming: workstation A (EB), workstation B (AW), university compute server (pod); never "independent".
Disclosure fixes: supplement_extra.tex:40,141,159,162,255,331,344,359; supplement.tex:278 (derive_supplement.py); REPRODUCE.md:112,126,155,159,164-173; README.md:265-266.
Deviation gaps: C21 (T2), C22 (T4), T1 notes, T4/T6 prior-information flags, T4/T6 scripts committed with results, G1a/G3a/XGB-default wording, P4 label, register lag rows (7b2aa13, 6503ae2, 92cbfe8, b53eb3d), V1/V2 undocumented, mirror lacks plans/deviations.
Answer to author: two-machine premise contradicted for twins; recomputation cannot change classification; honest label "descriptive, not registered, with dates" + fix main.tex:219 and S-P caption.

## B3 anonymity (pending R-C)
P0: EasyChair 09-14 abstract/title near-verbatim arXiv (51-word run) -> replace before 09-21; "(odds-shift)" in abstract/intro -> one search to GitHub with author name.
P1: "oddslip" slug in review URL (new 4open ID); mirror README ("# Odds-Shift Slippage", 176/229 lines = public README); mirror PDFs 09-15 build; REPRODUCE "arXiv Fig. 2"/"first version" wording + scanner gaps.
P2: package text; export_anonymous_mirror.py:106 hard-codes old title; no n-gram overlap check; C′ S2/S4/S5/S7 runs (rewrites proposed, 0 shared 4-grams); intro sentence 1 verbatim arXiv; supplement layout; unfixable public v0.4.1 tag/commit subjects naming ECIR.
Timing: mirror content refresh not required before 09-21 (robots Disallow /r/); EasyChair fields and slug decision are.

## B4 IR/novelty
All proposed citations exist (Crossref). Mischaracterized: Hu 2008, Abdollahpouri 2017 (main.tex:66); Wydmuch 2021 if cited for G3a; Schultheis 2022 only as caveat; Fürnkranz only for word "calibrated"; Qaraei WWW 2021 good for label-frequency rebalancing; Steck 2011 partial.
Wang 2026 parallel must sit next to Thm 1(a).
IR framing decorative unless Table 2 taxonomy + RCut anchor + normalization-matched protocol. Delta sentence proposed.
Ranking: (1) same cap + same normalization pitfall; (2) three-draw uncapped twin lead; (3) signed slippage by regime; (4) label-free offset body-only with caveats; (5) dead-label takeover rule; (6) G3a scope.
Self-inflicted pitfall: recovery shares measured against raw twin.
Differentiation from arXiv: new title/abstract, primary claim = comparison protocol + verdict, highlight new evidence (XGB pair, Instacart twins, intervals, mismatch reversal, draws, T6, registered tests, Thm 1(c), common weight, metrics); restore arXiv Cor. 1(c) as IR hook for G3a.
Scope sentences for softmax, LTR, logit adjustment tau, min-max/z-score, next-basket, downsampling.
Scores: current 15-20%; grill 20-26%; C′ 26-33%; C′ fixed 30-36%.

## B5 AC / pages / constraints
Probabilities: current 15-22%; grill 20-27%; C′ as written 22-30%; C′ after P0/P1 fixes 27-34%.
Strongest opponent: an ablation norm with single-run capped effects +0.015/+0.036, c=5 tie, replicated lead only uncapped, docs already warn.
Defender material to add: noise yardstick (draw SD +-0.001-0.003 vs +0.015/+0.036).
C′ inconsistencies (19 listed): A7.6 rows sum 429; "every tested cap"; mismatch unscoped; 88% lead; RQ3 only-when; RQ1 Thm 1(b) at c=5; "never beat"; XGB omitted; "misjudges"; "forecast"; D11 vs main.tex:219; A10/A8 two-machine; D9 vs C21; Table 2 MLP refs; Recipe hooks; Recipe (5) evidence; P4 text; S1 "only if"; D2/D8 vs grill.
Pages: measured 461 content slots + ~45 overhead; p.1 gains 8-10 intro lines (capacity 514-516); gate window (469, 515]; realistic C′ 470-536 -> needs >=25-slot cut list and re-add list.
Build: A7.3 `{\nNraw}` style fails make_abstract.py; \pm macros not in abstract; number words bypass verify_numbers; DESIGN substring exemption; \nobreak family flagged; proposed macros duplicate frozen SmdsTwoNminusSplIsoPrior; naming collisions; Fig. 1 labels shared with frozen path; Table 2 new body; title in 4 places.
Cross-refs: derive_supplement.py:100 Section map; Table 2 MLP refs (supplement_extra 159,215,218,253); Fig. 2 axis (259); T2 (255); Recipe (275,277); P4 (331); REPRODUCE/README stale lines; exporter ALLOW_FILES, anchors (:100/:106, :181/:203, :237-243, :266), clean tree, export after final build.
Schedule corrected: 09-17 decisions + _z + Fig. 3; 09-18 abstract/Table 1 macros + Fig. 2 drafts; 09-19 P1-T build; 09-20 check/freeze abstract; 09-21 EasyChair; 09-22 cuts first + C20/S-P + cross-refs same commit; 09-23 additions; 09-24 all macros; 09-25 RW/Discussion/Limitations/Conclusion; 09-26 freeze; 09-27 docs/exporter anchors; 09-28 draft; 09-29 supervisor; 09-30 round 16; 10-01 dry-run export; 10-02 final build + export + 4open update; 10-03 upload.
